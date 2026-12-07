#!/usr/bin/env python3
"""Collect execution-verified distillation trajectories (Stage 2).

This script is intentionally *not* run as part of Stage 1.  It reads
``benchmarks/distill_600/prompts_600.json`` and drives the existing Gate 3
harness with ``seeded-autonomous`` / ``deepseek-v4.1-flash``.  The harness owns
the isolated scratch mapset, the bounded execution, the healer, and the
``PERMANENT``/``WIND`` integrity checks; this script adds chunked checkpoints,
stricter verification, and ChatML export.

Retained cases must satisfy all of:

* ``status == "complete"``;
* ``pass_at_executed is True`` (exit 0 and at least one new map);
* semantic assertions were evaluated and ``pass_at_semantic is True``;
* non-empty and equal WIND hashes;
* the run-level PERMANENT hash is unchanged;
* ``final.py`` exists, parses, and uses ``grass.tools``.

The assistant target is ``final.py`` from the successful attempt, so a
Healer-repaired script is retained exactly as it executed.

Outputs:
    benchmarks/distill_600/train.jsonl
    benchmarks/distill_600/val.jsonl
    benchmarks/distill_600/execution_manifest.json
    benchmarks/distill_600/execution/          (harness artifacts)
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import math
import os
import random
import re
import shutil
import signal
import subprocess
import sys
import time
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from grass_agent.config import ExecutionConfig  # noqa: E402
from grass_agent.executor import Executor  # noqa: E402
from grass_agent.results import (  # noqa: E402
    ResultValidationError,
    case_dir,
    check_invariants,
    load,
    load_run_meta,
)

DISTILL_DIR = REPO_ROOT / "benchmarks" / "distill_600"
PROMPTS_PATH = DISTILL_DIR / "prompts_600.json"
EXPECTATIONS_PATH = DISTILL_DIR / "distill_expectations_600.json"
OUTPUT_ROOT = DISTILL_DIR / "execution"
TRAIN_PATH = DISTILL_DIR / "train.jsonl"
VAL_PATH = DISTILL_DIR / "val.jsonl"
MANIFEST_PATH = DISTILL_DIR / "execution_manifest.json"
REPORT_PATH = DISTILL_DIR / "gate3_report.md"
LOG_PATH = DISTILL_DIR / "collect.log"

DEFAULT_BASE_URL = "https://opencode.ai/zen/go/v1"
DEFAULT_MODEL = "deepseek-v4.1-flash"


def load_system_prompt() -> str:
    """Read ``code_generator.SYSTEM_PROMPT`` without importing its dependencies.

    The collector must run under the system ``python3`` for dry-runs and
    collection bookkeeping.  Importing ``code_generator`` pulls in the Ollama
    client, which is not installed in that interpreter, so extract the string
    literal with ``ast`` instead.
    """
    path = REPO_ROOT / "code_generator.py"
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "SYSTEM_PROMPT":
                    value = ast.literal_eval(node.value)
                    if isinstance(value, str) and value.strip():
                        return value
    raise RuntimeError(f"SYSTEM_PROMPT not found in {path}")


SYSTEM_PROMPT_TEXT = load_system_prompt()


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".part")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def atomic_write_json(path: Path, payload: dict) -> None:
    atomic_write_text(path, json.dumps(payload, indent=2, ensure_ascii=False) + "\n")


def load_prompts(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    cases = data.get("test_cases")
    if not isinstance(cases, list) or not cases:
        raise SystemExit(f"{path} has no test_cases")
    return cases


def resolve_dataset(explicit: str | None, grass_bin: str):
    if explicit:
        path = Path(explicit).expanduser().resolve()
        if not (path / "PERMANENT").is_dir():
            raise SystemExit(f"{path} has no PERMANENT mapset")
        return path
    try:
        detected = ExecutionConfig.detect_dataset(grass_bin).dataset_project
    except Exception:  # noqa: BLE001 - fall back to the conventional path
        detected = None
    if detected:
        return Path(detected).resolve()
    fallback = Path.home() / "grassdata" / "nc_basic_spm_grass7"
    if (fallback / "PERMANENT").is_dir():
        return fallback
    raise SystemExit("Could not resolve the dataset; pass --dataset")


def render_chatml(system: str, user: str, assistant: str) -> str:
    return (
        f"<|im_start|>system\n{system}<|im_end|>\n"
        f"<|im_start|>user\n{user}<|im_end|>\n"
        f"<|im_start|>assistant\n{assistant}<|im_end|>\n"
    )


def verify_script(script: str) -> tuple[bool, str]:
    if not script.strip():
        return False, "empty final.py"
    if "```" in script:
        return False, "markdown fence in final.py"
    if "<|im_start|>" in script or "<|im_end|>" in script:
        return False, "ChatML token in final.py"
    try:
        ast.parse(script)
    except SyntaxError as exc:
        return False, f"final.py syntax error: {exc}"
    if "from grass.tools import Tools" not in script:
        return False, "final.py does not import grass.tools.Tools"
    if "tools = Tools()" not in script:
        return False, "final.py does not construct Tools()"
    return True, ""


def verify_case(
    case: dict,
    output_root: Path,
    permanent_before: str,
    permanent_after: str,
) -> tuple[dict | None, str]:
    tc_id = case["id"]
    result = load(output_root, tc_id)
    if result is None:
        return None, "missing case_result.json"
    if result.status != "complete":
        return None, f"status={result.status}"
    if not result.pass_at_executed:
        return None, "pass_at_executed is false"
    if not result.semantic_evaluated:
        return None, "semantic assertions were not evaluated"
    if result.pass_at_semantic is not True:
        return None, "semantic assertions failed"
    if not result.wind_unchanged:
        return None, "WIND changed"
    if not result.wind_hash_before or not result.wind_hash_after:
        return None, "WIND hash missing"
    if result.wind_hash_before != result.wind_hash_after:
        return None, "WIND hashes differ"
    if not permanent_before or not permanent_after:
        return None, "PERMANENT hash missing"
    if permanent_before != permanent_after:
        return None, "PERMANENT changed"

    cdir = case_dir(output_root, tc_id)
    try:
        check_invariants(
            result,
            2,
            root=cdir,
            max_static_retries=2,
            max_runtime_retries=2,
        )
    except ResultValidationError as exc:
        return None, f"invariant failure: {exc}"

    final_name = result.final_script or "final.py"
    script_path = cdir / final_name
    if not script_path.is_file():
        return None, f"missing {final_name}"
    script = script_path.read_text(encoding="utf-8")
    ok, reason = verify_script(script)
    if not ok:
        return None, reason

    prompt = str(case.get("prompt", "")).strip()
    user = f"Task: {prompt}\n\nGenerate the Python script:"
    text = render_chatml(SYSTEM_PROMPT_TEXT, user, script)
    return {
        "id": tc_id,
        "category": case.get("category", ""),
        "tier": case.get("tier"),
        "target_dataset": "nc_basic_spm_grass7",
        "expected_tools": case.get("expected_tools"),
        "outputs": case.get("outputs"),
        "source_prompt": prompt,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT_TEXT},
            {"role": "user", "content": user},
            {"role": "assistant", "content": script},
        ],
        "text": text,
        "verification": {
            "pass_at_executed": True,
            "attempts": len(result.attempts),
            "healed": len(result.attempts) > 1,
            "wind_hash": result.wind_hash_after,
            "permanent_hash": permanent_after,
        },
    }, ""


def write_jsonl(path: Path, rows: list[dict]) -> None:
    text = "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)
    atomic_write_text(path, text)


def split_rows(rows: list[dict], train_limit: int) -> tuple[list[dict], list[dict], str]:
    """Deterministically reserve 10-12% for a stratified validation split.

    Validation rows are drawn proportionally from every ``(tier, category)``
    stratum after a seeded per-stratum shuffle.  This prevents a train cap from
    consuming an entire small stratum (for example, all edge cases) and keeps
    every category represented in both splits.  The validation target is at
    least 10% and at most 12% of the verified pool; a train cap can raise it
    within that band.  A single verified row goes to train.
    """
    if not rows:
        return [], [], "no verified rows"

    rng = random.Random(42)
    groups: dict[tuple, list[dict]] = defaultdict(list)
    for row in rows:
        groups[(row.get("tier"), row.get("category", ""))].append(row)

    keys = sorted(groups, key=lambda item: (str(item[0]), str(item[1])))
    for key in keys:
        rng.shuffle(groups[key])

    n_rows = len(rows)
    if n_rows == 1:
        return list(groups[keys[0]]), [], "single verified row; train only"

    min_val = max(1, math.ceil(n_rows * 0.10))
    max_val = max(min_val, int(n_rows * 0.12))
    if train_limit is not None:
        val_target = max(min_val, n_rows - train_limit)
    else:
        val_target = min_val
    val_target = min(max_val, max(min_val, val_target))
    val_target = min(val_target, n_rows - 1)

    # Proportional allocation with at least one row per stratum.
    raw = {key: len(groups[key]) * val_target / n_rows for key in keys}
    alloc = {key: max(1, math.floor(raw[key])) for key in keys}
    remaining = val_target - sum(alloc.values())
    if remaining > 0:
        order = sorted(
            keys,
            key=lambda key: (raw[key] - math.floor(raw[key]), len(groups[key])),
            reverse=True,
        )
        for index in range(remaining):
            alloc[order[index % len(order)]] += 1
    elif remaining < 0:
        order = sorted(
            keys,
            key=lambda key: (raw[key] - math.floor(raw[key]), len(groups[key])),
        )
        for _ in range(-remaining):
            for key in order:
                if alloc[key] > 1:
                    alloc[key] -= 1
                    break

    train: list[dict] = []
    val: list[dict] = []
    for key in keys:
        group = groups[key]
        take = min(alloc[key], len(group))
        val.extend(group[:take])
        train.extend(group[take:])

    policy = (
        f"deterministic stratified per-(tier,category) shuffle; "
        f"train={len(train)} val={len(val)} "
        f"(val_target={val_target}, min_val={min_val}, max_val={max_val}, "
        f"train_limit={train_limit}, "
        f"alloc={{{', '.join(f'{key}:{alloc[key]}' for key in keys)}}})"
    )
    return train, val, policy


def resolve_harness_python(explicit: str | None) -> str:
    """Prefer the repo virtualenv when the collector runs under system python3."""
    if explicit:
        return explicit
    venv_python = REPO_ROOT / ".venv" / "bin" / "python"
    if venv_python.is_file():
        return str(venv_python)
    return sys.executable


def build_command(
    args,
    case_ids: list[str],
) -> list[str]:
    cmd = [
        resolve_harness_python(args.harness_python),
        "-m",
        "benchmarks.run_gate3",
        "-s",
        str(Path(args.prompts).resolve()),
        "-k",
        ",".join(case_ids),
        "--pipeline",
        args.pipeline,
        "--model",
        args.model,
        "--provider",
        "openai-compat",
        "--base-url",
        args.base_url,
        "--api-key-env",
        args.api_key_env,
        "--num-ctx",
        str(args.num_ctx),
        "--timeout",
        str(args.timeout),
        "--doc-sections",
        args.doc_sections,
        "--semantic",
        "--expectations",
        str(EXPECTATIONS_PATH),
        "--resume",
        "--report-path",
        str(REPORT_PATH),
    ]
    if args.dataset:
        cmd.extend(["--dataset", str(Path(args.dataset).expanduser().resolve())])
    if args.grass_bin:
        cmd.extend(["--grass-bin", args.grass_bin])
    if args.max_retries is not None:
        cmd.extend(["--max-retries", str(args.max_retries)])
    return cmd


def run_chunk(args, case_ids: list[str], chunk_no: int) -> int:
    cmd = build_command(args, case_ids)
    env = dict(os.environ)
    env["GRASS_OUTPUT_EXEC_DIR"] = str(OUTPUT_ROOT)
    env["PYTHONPATH"] = str(REPO_ROOT) + (
        os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else ""
    )
    env.setdefault("GRASS_PROVIDER_TIMEOUT", str(args.provider_timeout))
    print(f"\n[chunk {chunk_no}] {len(case_ids)} cases")
    print(" ".join(cmd[:8]) + " ...")

    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    with LOG_PATH.open("a", encoding="utf-8") as log:
        log.write(
            f"\n\n===== chunk {chunk_no} {utc_now()} cases={len(case_ids)} =====\n"
        )
        log.flush()
        process = subprocess.Popen(
            cmd,
            cwd=str(REPO_ROOT),
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            errors="replace",
            start_new_session=True,
        )
        assert process.stdout is not None
        try:
            for line in process.stdout:
                print(line, end="")
                log.write(line)
            returncode = process.wait(timeout=args.chunk_timeout)
        except subprocess.TimeoutExpired:
            os.killpg(os.getpgid(process.pid), signal.SIGTERM)
            try:
                process.wait(timeout=30)
            except subprocess.TimeoutExpired:
                os.killpg(os.getpgid(process.pid), signal.SIGKILL)
                process.wait()
            print(
                f"\n[chunk {chunk_no}] timed out after {args.chunk_timeout}s",
                file=sys.stderr,
            )
            log.write(f"\n[chunk {chunk_no}] TIMEOUT\n")
            return 124
        finally:
            log.flush()
    print(f"[chunk {chunk_no}] exit={returncode} elapsed={time.monotonic() - started:.1f}s")
    return returncode


def main(argv: list[str] | None = None) -> int:
    global OUTPUT_ROOT, PROMPTS_PATH, EXPECTATIONS_PATH, REPORT_PATH
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompts", default=str(PROMPTS_PATH))
    parser.add_argument("--expectations", default=str(EXPECTATIONS_PATH))
    parser.add_argument("--output-root", default=str(OUTPUT_ROOT))
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL)
    parser.add_argument("--api-key-env", default="OPENCODE_API_KEY")
    parser.add_argument("--pipeline", default="seeded-autonomous")
    parser.add_argument("--dataset", default=None)
    parser.add_argument("--grass-bin", default=None)
    parser.add_argument(
        "--harness-python",
        default=None,
        help="Python interpreter for run_gate3 (default: .venv/bin/python if present)",
    )
    parser.add_argument("--num-ctx", type=int, default=16384)
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument("--provider-timeout", type=int, default=180)
    parser.add_argument("--doc-sections", default="all")
    parser.add_argument("--max-retries", type=int, default=None)
    parser.add_argument("--chunk-size", type=int, default=40)
    parser.add_argument("--chunk-timeout", type=int, default=14400)
    parser.add_argument(
        "--train-limit",
        type=int,
        default=510,
        help=(
            "Maximum training rows; validation receives a proportional 10-12%% "
            "stratified sample (default: 510)"
        ),
    )
    parser.add_argument("--skip-run", action="store_true", help="Only collect existing results")
    parser.add_argument("--recollect", action="store_true", help="Ignore an existing manifest and re-export")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--continue-on-error", action="store_true")
    args = parser.parse_args(argv)

    PROMPTS_PATH = Path(args.prompts).expanduser().resolve()
    EXPECTATIONS_PATH = Path(args.expectations).expanduser().resolve()
    OUTPUT_ROOT = Path(args.output_root).expanduser().resolve()
    REPORT_PATH = DISTILL_DIR / "gate3_report.md"

    if not PROMPTS_PATH.is_file():
        raise SystemExit(f"prompt suite not found: {PROMPTS_PATH}")
    if not EXPECTATIONS_PATH.is_file():
        raise SystemExit(f"expectations file not found: {EXPECTATIONS_PATH}")
    cases = load_prompts(PROMPTS_PATH)
    case_ids = [str(case["id"]) for case in cases]
    dataset = resolve_dataset(args.dataset, args.grass_bin or "grass")
    args.dataset = str(dataset)

    print(f"Prompt suite: {PROMPTS_PATH} ({len(cases)} cases)")
    print(f"Dataset: {dataset}")
    print(f"Harness output: {OUTPUT_ROOT}")

    if args.dry_run:
        print("First chunk command:")
        print(json.dumps(build_command(args, case_ids[: args.chunk_size]), indent=2))
        print("Environment: GRASS_OUTPUT_EXEC_DIR=" + str(OUTPUT_ROOT))
        return 0

    if not args.skip_run:
        if not os.environ.get(args.api_key_env, "").strip():
            raise SystemExit(
                f"{args.api_key_env} is not set; Stage 2 needs an active OpenCode Go key"
            )
        OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
        permanent_before = Executor.permanent_hash(dataset)
        print(f"PERMANENT before: {permanent_before}")
        for index in range(0, len(case_ids), args.chunk_size):
            chunk = case_ids[index : index + args.chunk_size]
            rc = run_chunk(args, chunk, index // args.chunk_size + 1)
            after = Executor.permanent_hash(dataset)
            if after != permanent_before:
                raise SystemExit(
                    "PERMANENT changed during the run; refusing to export trajectories"
                )
            if rc != 0 and not args.continue_on_error:
                raise SystemExit(
                    f"harness exited with {rc}; rerun the same command to resume"
                )
        permanent_after = Executor.permanent_hash(dataset)
    else:
        current = Executor.permanent_hash(dataset)
        existing_meta = load_run_meta(OUTPUT_ROOT)
        permanent_before = existing_meta.get("permanent_hash_before") or current
        permanent_after = existing_meta.get("permanent_hash_after") or current

    # Reuse a matching export when nothing changed.
    prompt_hash = sha256_file(PROMPTS_PATH)
    expectations_hash = sha256_file(EXPECTATIONS_PATH)
    if MANIFEST_PATH.is_file() and not args.recollect:
        try:
            previous = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            previous = {}
        if (
            previous.get("prompt_sha256") == prompt_hash
            and previous.get("expectations_sha256") == expectations_hash
            and previous.get("model") == args.model
            and previous.get("permanent_hash_after") == permanent_after
            and TRAIN_PATH.is_file()
            and VAL_PATH.is_file()
        ):
            print("Existing export matches this prompt suite, expectations, and dataset; nothing to do.")
            return 0

    verified: list[dict] = []
    exclusions: list[dict] = []
    for case in cases:
        row, reason = verify_case(case, OUTPUT_ROOT, permanent_before, permanent_after)
        if row is None:
            exclusions.append({"id": case.get("id"), "reason": reason})
        else:
            verified.append(row)

    train, val, split_policy = split_rows(verified, args.train_limit)
    train.sort(key=lambda row: row["id"])
    val.sort(key=lambda row: row["id"])
    write_jsonl(TRAIN_PATH, train)
    write_jsonl(VAL_PATH, val)

    run_meta = load_run_meta(OUTPUT_ROOT)
    if run_meta.get("wind_mutations") not in (None, 0):
        raise SystemExit(
            "run_summary reports WIND mutations; refusing to export trajectories"
        )
    manifest = {
        "generated_at": utc_now(),
        "prompt_suite": str(PROMPTS_PATH.relative_to(REPO_ROOT)),
        "prompt_sha256": prompt_hash,
        "expectations_file": str(EXPECTATIONS_PATH.relative_to(REPO_ROOT)),
        "expectations_sha256": expectations_hash,
        "semantic_assertions": True,
        "model": args.model,
        "base_url": args.base_url,
        "pipeline": args.pipeline,
        "num_ctx": args.num_ctx,
        "timeout_s": args.timeout,
        "doc_sections": args.doc_sections,
        "dataset": str(dataset),
        "permanent_hash_before": permanent_before,
        "permanent_hash_after": permanent_after,
        "permanent_unchanged": permanent_before == permanent_after,
        "wind_checked": run_meta.get("wind_checked"),
        "wind_mutations": run_meta.get("wind_mutations"),
        "leaked_scratch_dirs": run_meta.get("leaked_scratch_dirs"),
        "cases_total": len(cases),
        "verified": len(verified),
        "excluded": len(exclusions),
        "train": len(train),
        "val": len(val),
        "split_policy": split_policy,
        "exclusions": exclusions,
        "run_meta": run_meta,
    }
    atomic_write_json(MANIFEST_PATH, manifest)

    print(
        f"\nVerified {len(verified)}/{len(cases)} cases; "
        f"train={len(train)} val={len(val)} ({split_policy})"
    )
    if exclusions:
        print("Exclusions (first 10):")
        for entry in exclusions[:10]:
            print(f"  {entry['id']}: {entry['reason']}")
    print(f"Wrote {TRAIN_PATH}")
    print(f"Wrote {VAL_PATH}")
    print(f"Wrote {MANIFEST_PATH}")
    if not verified:
        print("ERROR: no execution-verified trajectories were retained.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nInterrupted; harness resume and the manifest remain available.", file=sys.stderr)
        sys.exit(130)
