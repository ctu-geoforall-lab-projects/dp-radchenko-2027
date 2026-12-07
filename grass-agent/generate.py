import argparse
import os
import re
import sys
from pathlib import Path

from code_generator import GrassCodeGenerator
from config import GenerationConfig
from llm_provider import OllamaProvider
from rag_retriever import GrassToolsRetriever

# The active Feature 004 pipelines plus the seeded ReAct variant. ``legacy`` is
# deliberately not offered: it exists only to keep historical artifacts usable.
PIPELINE_CHOICES = (
    "no-rag",
    "manual-kb",
    "planned",
    "autonomous",
    "seeded-autonomous",
)


def default_output_path(config: GenerationConfig, request: str) -> Path:
    slug = re.sub(r"[^a-z0-9]+", "_", request.lower()).strip("_") or "script"
    return Path(config.output_dir) / f"{slug}.py"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate grass.tools Python code from a natural language request."
    )
    parser.add_argument(
        "request",
        nargs="?",
        help="Natural language description of the GRASS task",
    )
    parser.add_argument(
        "-p",
        "--prompt",
        default=None,
        help="Task prompt (alternative to the positional request argument)",
    )
    parser.add_argument("-o", "--output", default=None, help="Output file path (default: generated/<slug>.py)")
    parser.add_argument("--model", default=None, help="Override the Ollama model")
    parser.add_argument(
        "--pipeline",
        choices=PIPELINE_CHOICES,
        default=None,
        help="Grounding pipeline (default: manual-kb; env GRASS_PIPELINE also works)",
    )
    parser.add_argument(
        "--dataset",
        default=None,
        help=(
            "GRASS project directory used for map inventory and autonomous "
            "layer inspection (default: auto-detect)"
        ),
    )
    parser.add_argument(
        "--num-ctx",
        type=int,
        default=None,
        help="Model context used for the documentation budget (default 16384)",
    )
    parser.add_argument(
        "--manual-context-tokens",
        type=int,
        default=None,
        help="Explicit documentation budget; default int(0.45 * num_ctx)",
    )
    parser.add_argument(
        "--doc-sections",
        default=None,
        help="Documentation sections: 'all' or a comma-separated subset of schema,description,notes,examples",
    )
    parser.add_argument(
        "--max-tool-calls",
        type=int,
        default=None,
        help="Maximum read-only ReAct tool calls in autonomous mode (1-12, default 6)",
    )
    parser.add_argument("--planner-model", default=None, help="Planner model (planned pipeline only)")
    parser.add_argument("--planner-timeout", type=int, default=None, help="Planner timeout in seconds (planned pipeline)")
    parser.add_argument(
        "--print",
        dest="print_only",
        action="store_true",
        help="Print code to stdout instead of writing a file",
    )
    return parser


def resolve_prompt(args: argparse.Namespace, parser: argparse.ArgumentParser) -> str:
    """Return the task from either the positional request or ``--prompt``."""
    if args.prompt and args.request and args.prompt != args.request:
        parser.error("provide the task either positionally or with --prompt, not both")
    prompt = args.prompt or args.request
    if not prompt or not prompt.strip():
        parser.error("a task prompt is required (positional or --prompt)")
    return prompt.strip()


def resolve_dataset(explicit: str | None) -> Path | None:
    """Resolve the GRASS project for inventory grounding.

    Precedence: ``--dataset`` > ``GRASS_DATASET_PROJECT`` > auto-detection.
    Returns ``None`` when no usable project exists; generation then proceeds
    without map-name grounding rather than failing.
    """
    if explicit:
        return Path(explicit).expanduser()
    env = os.environ.get("GRASS_DATASET_PROJECT")
    if env:
        return Path(env).expanduser()
    from grass_agent.config import DatasetNotFound, ExecutionConfig

    try:
        return Path(ExecutionConfig.detect_dataset().dataset_project)
    except DatasetNotFound:
        return None


def read_dataset_inventory(dataset_project: Path | None):
    """Read the dataset inventory, degrading to empty on any failure."""
    from grass_agent.inventory import MapInventory, read_inventory

    if dataset_project is None:
        return MapInventory()
    try:
        return read_inventory(dataset_project)
    except Exception:  # noqa: BLE001 - grounding must never be fatal
        return MapInventory()


def build_config(args: argparse.Namespace) -> GenerationConfig:
    """Merge CLI overrides over the environment-driven generation config."""
    config = GenerationConfig.from_env()
    if args.model:
        config.model = args.model
    if args.pipeline:
        config.pipeline = args.pipeline
    if args.num_ctx is not None:
        config.num_ctx = args.num_ctx
    if args.manual_context_tokens is not None:
        config.manual_context_tokens = args.manual_context_tokens
    if args.doc_sections:
        from grass_agent.manual_context import canonical_doc_sections

        config.doc_sections = canonical_doc_sections(args.doc_sections, strict=True)
    if args.max_tool_calls is not None:
        config.max_tool_calls = args.max_tool_calls
    if args.planner_model:
        config.planner_model = args.planner_model
    if args.planner_timeout is not None:
        config.planner_timeout = args.planner_timeout
    if config.pipeline not in PIPELINE_CHOICES:
        raise ValueError(
            f"unknown pipeline {config.pipeline!r}; choose from "
            + ", ".join(PIPELINE_CHOICES)
        )
    return config


def build_pipelines(config, provider, retriever, generator, dataset_project, inventory):
    """Construct the optional orchestrators selected by ``config.pipeline``."""
    autonomous = None
    agentic = None
    if config.pipeline in ("autonomous", "seeded-autonomous"):
        from grass_agent.autonomous import AutonomousPipeline

        autonomous = AutonomousPipeline(
            generator=generator,
            provider=provider,
            retriever=retriever,
            config=config,
            dataset_project=dataset_project,
            inventory=inventory,
            max_tool_calls=config.max_tool_calls,
            seeded=config.pipeline == "seeded-autonomous",
        )
    elif config.pipeline == "planned":
        from grass_agent.agentic import AgenticPipeline
        from grass_agent.planner import Planner

        planner = Planner(
            provider,
            model=config.planner_model or config.model,
            timeout=config.planner_timeout,
            retriever=retriever,
        )
        agentic = AgenticPipeline(
            config, provider, retriever, generator=generator, planner=planner
        )
    return autonomous, agentic


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    request = resolve_prompt(args, parser)

    try:
        config = build_config(args)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    dataset_project = resolve_dataset(args.dataset)
    inventory = read_dataset_inventory(dataset_project)
    inventory_block = inventory.format_block()

    provider = OllamaProvider(config)
    retriever = GrassToolsRetriever(config.rag_db_path)
    generator = GrassCodeGenerator(config, provider, retriever)
    autonomous, agentic = build_pipelines(
        config, provider, retriever, generator, dataset_project, inventory
    )

    print(f"Generating grass.tools code for: {request}")
    print(f"Pipeline: {config.pipeline}  Model: {config.model}")
    if dataset_project is not None:
        print(f"Dataset: {dataset_project}")
    elif config.pipeline in ("autonomous", "seeded-autonomous"):
        print(
            "Warning: no GRASS dataset found; autonomous layer inspection will "
            "fall back to manual cards only.",
            file=sys.stderr,
        )

    try:
        result = generator.generate_result(
            request,
            inventory_block=inventory_block,
            agentic_pipeline=agentic,
            inventory_maps=inventory,
            autonomous_pipeline=autonomous,
        )
        code = result.code
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    if generator.api_issues:
        print("API validation warnings:")
        for issue in generator.api_issues:
            print(f"  ! {issue}")

    if args.print_only:
        print(code)
        return 0

    output = Path(args.output) if args.output else default_output_path(config, request)
    output.parent.mkdir(parents=True, exist_ok=True)
    debug_header = generator.format_debug_header()
    output.write_text(f"{debug_header}\n{code.rstrip()}\n")
    print(f"Generated: {output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
