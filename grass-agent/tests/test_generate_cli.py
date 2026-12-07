"""Contract tests for the ad-hoc ``generate.py`` CLI.

The CLI gained pipeline selection so a one-off prompt no longer has to be
wrapped in a benchmark suite. These tests pin the flag surface, prompt
resolution, environment precedence, and the autonomous wiring without touching
Ollama or GRASS.
"""

import importlib.util
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location(
    "generate_cli", REPO_ROOT / "generate.py"
)
generate = importlib.util.module_from_spec(SPEC)
sys.modules["generate_cli"] = generate
SPEC.loader.exec_module(generate)


# --------------------------------------------------------------------------
# Flag surface and prompt resolution
# --------------------------------------------------------------------------


def test_parser_accepts_pipeline_and_dataset_flags():
    args = generate.build_parser().parse_args(
        [
            "--prompt", "do the thing",
            "--pipeline", "autonomous",
            "--dataset", "/tmp/nc",
            "--max-tool-calls", "3",
            "--num-ctx", "8192",
        ]
    )
    assert args.prompt == "do the thing"
    assert args.pipeline == "autonomous"
    assert args.dataset == "/tmp/nc"
    assert args.max_tool_calls == 3
    assert args.num_ctx == 8192


def test_unknown_pipeline_is_rejected():
    with pytest.raises(SystemExit):
        generate.build_parser().parse_args(["x", "--pipeline", "legacy"])


def test_prompt_accepts_positional_or_flag():
    parser = generate.build_parser()
    assert generate.resolve_prompt(parser.parse_args(["do x"]), parser) == "do x"
    assert (
        generate.resolve_prompt(parser.parse_args(["--prompt", "do x"]), parser)
        == "do x"
    )


def test_missing_prompt_is_an_argument_error():
    parser = generate.build_parser()
    with pytest.raises(SystemExit):
        generate.resolve_prompt(parser.parse_args([]), parser)


def test_conflicting_prompts_are_an_argument_error():
    parser = generate.build_parser()
    with pytest.raises(SystemExit):
        generate.resolve_prompt(
            parser.parse_args(["positional", "--prompt", "different"]), parser
        )


# --------------------------------------------------------------------------
# Configuration precedence
# --------------------------------------------------------------------------


def test_pipeline_env_is_read_and_cli_wins(monkeypatch):
    monkeypatch.setenv("GRASS_PIPELINE", "no-rag")
    parser = generate.build_parser()

    from_env = generate.build_config(parser.parse_args(["--prompt", "x"]))
    assert from_env.pipeline == "no-rag"

    from_cli = generate.build_config(
        parser.parse_args(["--prompt", "x", "--pipeline", "autonomous"])
    )
    assert from_cli.pipeline == "autonomous"


def test_invalid_pipeline_env_exits_2(monkeypatch):
    monkeypatch.setenv("GRASS_PIPELINE", "legacy")
    assert generate.main(["--prompt", "x", "--print"]) == 2


def test_doc_sections_are_canonicalised(monkeypatch):
    monkeypatch.delenv("GRASS_DOC_SECTIONS", raising=False)
    args = generate.build_parser().parse_args(
        ["--prompt", "x", "--doc-sections", "examples"]
    )
    assert generate.build_config(args).doc_sections == "schema,examples"


# --------------------------------------------------------------------------
# Autonomous wiring
# --------------------------------------------------------------------------


class _DummyProvider:
    def __init__(self, config):
        self.config = config


class _DummyRetriever:
    def __init__(self, _path):
        pass


class _DummyResult:
    code = "print('ok')"


class _DummyInventory:
    def format_block(self):
        return "### Available Dataset Maps"


_DUMMY_INVENTORY = _DummyInventory()


class _DummyGenerator:
    def __init__(self, config, provider, retriever):
        self.config = config
        self.provider = provider
        self.retriever = retriever
        self.api_issues = []
        self.calls = []

    def generate_result(self, request, **kwargs):
        self.calls.append((request, kwargs))
        return _DummyResult()

    def format_debug_header(self):
        return "# debug"


def test_main_wires_the_autonomous_pipeline(monkeypatch, tmp_path, capsys):
    captured = {}

    class _DummyAutonomous:
        def __init__(self, **kwargs):
            captured.update(kwargs)

    monkeypatch.setattr(generate, "OllamaProvider", _DummyProvider)
    monkeypatch.setattr(generate, "GrassToolsRetriever", _DummyRetriever)
    monkeypatch.setattr(generate, "GrassCodeGenerator", _DummyGenerator)
    monkeypatch.setattr(generate, "resolve_dataset", lambda _explicit: tmp_path)
    monkeypatch.setattr(
        generate, "read_dataset_inventory", lambda _path: _DUMMY_INVENTORY
    )

    import grass_agent.autonomous as autonomous_mod

    monkeypatch.setattr(autonomous_mod, "AutonomousPipeline", _DummyAutonomous)

    code = generate.main(
        ["--prompt", "compute slope", "--pipeline", "autonomous", "--print"]
    )

    assert code == 0
    assert captured["config"].pipeline == "autonomous"
    assert captured["dataset_project"] == tmp_path
    assert captured["inventory"] is _DUMMY_INVENTORY
    assert captured["seeded"] is False
    assert "print('ok')" in capsys.readouterr().out


def test_seeded_autonomous_sets_the_seeded_flag(monkeypatch, tmp_path):
    captured = {}

    class _DummyAutonomous:
        def __init__(self, **kwargs):
            captured.update(kwargs)

    monkeypatch.setattr(generate, "OllamaProvider", _DummyProvider)
    monkeypatch.setattr(generate, "GrassToolsRetriever", _DummyRetriever)
    monkeypatch.setattr(generate, "GrassCodeGenerator", _DummyGenerator)
    monkeypatch.setattr(generate, "resolve_dataset", lambda _explicit: tmp_path)
    monkeypatch.setattr(
        generate, "read_dataset_inventory", lambda _path: _DUMMY_INVENTORY
    )

    import grass_agent.autonomous as autonomous_mod

    monkeypatch.setattr(autonomous_mod, "AutonomousPipeline", _DummyAutonomous)

    assert (
        generate.main(
            ["--prompt", "compute slope", "--pipeline", "seeded-autonomous", "--print"]
        )
        == 0
    )
    assert captured["seeded"] is True
