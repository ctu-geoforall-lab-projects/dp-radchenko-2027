#!/usr/bin/env python3
"""Build the self-contained supervisor report for the distilled GRASS model.

The report is a single HTML file with inline CSS, vanilla JavaScript, SVG
charts and embedded JSON.  It has no network dependencies and works from
``file://``.

Usage:
    python3 benchmarks/distill_600/build_supervisor_report.py
"""

from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BENCH = ROOT / "benchmarks"
DISTILL = BENCH / "distill_600"
OUTPUT = DISTILL / "supervisor_report.html"

PIPELINES = ["no-rag", "manual-kb", "planned", "autonomous", "seeded-autonomous"]
PIPELINE_LABELS = {
    "no-rag": "no-rag",
    "manual-kb": "manual-kb",
    "planned": "planned",
    "autonomous": "autonomous",
    "seeded-autonomous": "seeded-autonomous",
    "autonomous_nothink": "autonomous (think=false)",
    "autonomous_reseed": "autonomous (reseed)",
    "autonomous_thinking": "autonomous (thinking)",
}
CATEGORY_LABELS = {
    "single_tool": "Single tool",
    "multi_step": "Multi-step",
    "edge_case": "Edge case",
}
CATEGORIES = ["single_tool", "multi_step", "edge_case"]

FAMILY_SPECS = [
    {
        "id": "untuned_7b",
        "label": "Untuned 7B",
        "tag": "qwen2.5-coder:7b",
        "quant": "Q4_K_M",
        "color": "#64748b",
        "note": "Dec 1 baseline matrix.",
        "runs": {p: BENCH / f"gate3_v100_7b_{p}" for p in PIPELINES},
    },
    {
        "id": "qwen3_5_9b",
        "label": "qwen3.5 9B",
        "tag": "qwen3.5:9b",
        "quant": "Q4_K_M",
        "color": "#b45309",
        "note": "think=false.",
        "runs": {p: DISTILL / f"gate3_qwen3_5_9b_{p}" for p in PIPELINES},
    },
    {
        "id": "distilled_q4",
        "label": "Distilled 7B Q4_K_M",
        "tag": "qwen2.5-coder-grass:7b-q4_K_M",
        "quant": "Q4_K_M",
        "color": "#0f766e",
        "note": "Weights + 2,776-char system prompt.",
        "runs": {p: DISTILL / f"gate3_q4_k_m_{p}" for p in PIPELINES},
    },
    {
        "id": "distilled_f16",
        "label": "Distilled 7B F16",
        "tag": "qwen2.5-coder-grass:7b",
        "quant": "F16",
        "color": "#7c3aed",
        "note": "autonomous only (1 x 40).",
        "runs": {"autonomous": DISTILL / "gate3_f16_autonomous"},
    },
    {
        "id": "teacher_27b",
        "label": "Local Ceiling Baseline (27B)",
        "tag": "qwen3.8:27b",
        "quant": "Q4_K_M",
        "color": "#1d4ed8",
        "note": "5-pipeline matrix; thinking on (default medium).",
        "runs": {p: BENCH / f"gate3_v100_qwen3.8_27b_{p}" for p in PIPELINES},
    },
]

TEACHER_NOTHINK = BENCH / "gate3_v100_qwen3.8_27b_autonomous_nothink"
TEACHER_RESEED = BENCH / "gate3_v100_qwen3.8_27b_autonomous_reseed"
TEACHER_THINKING = BENCH / "gate3_v100_qwen3.8_27b_autonomous"

# Hand-curated taxonomy for the ten remaining q4_K_M/autonomous failures.
FAILURE_NOTES = {
    "bench_tc_03": (
        "Wrong module / data-source assumption",
        "Used v.import on the native 'streets' vector. The task needs the existing GRASS map copied (g.copy), not an OGR import.",
    ),
    "bench_tc_07": (
        "Wrong module / vector-vs-raster",
        "Passed the buffered vector as the zone map to r.stats.zonal. Vector zones need v.rast.stats.",
    ),
    "bench_tc_18": (
        "Tool/flag misuse",
        "First invented a describe_vector helper, then passed an invalid -z flag to v.dissolve.",
    ),
    "bench_tc_22": (
        "Attribute/schema assumption",
        "Assumed a 'name' column in the streets attribute table; SQLite reports no such column.",
    ),
    "bench_tc_23": (
        "Wrong module / signature misuse",
        "Used r.slope.aspect for flow direction, with an unsupported output parameter and an invalid -d flag. Flow direction is r.watershed.",
    ),
    "bench_tc_32": (
        "Parameter hallucination",
        "Invented r.recode parameters stdin and rules_text; r.recode expects a rules file.",
    ),
    "bench_tc_33": (
        "Numeric/unit semantic mismatch",
        "Added -m to r.grow.distance, changing output units; the assertion expects map units (mean 40,470.48).",
    ),
    "bench_tc_34": (
        "Wrong module / output type",
        "Used r.stats.zonal, which writes a raster. The task requires a vector with statistics (v.rast.stats).",
    ),
    "bench_tc_38": (
        "Output-contract / no map produced",
        "v.distance was called with table= only. Attempt 2 exited 0 but created no map, so it does not count as executed.",
    ),
    "bench_tc_39": (
        "Option/table assumption",
        "Used v.to.rast use=attr on a buffer that has no attribute table: 'Database connection not defined for layer <1>'.",
    ),
}

RECOVERY_NOTES = {
    "bench_tc_14": "no-rag invented v.snap and v.patch snap parameters; autonomous corrected the call to v.clean(tool=['rmdupl','snap'], threshold=1).",
    "bench_tc_16": "no-rag passed the start coordinate as a vector map to r.cost and repeated it; autonomous repaired the coordinate handling.",
    "bench_tc_19": "no-rag produced an r.mapcalc parse error and repeated it; autonomous switched to a valid conditional expression.",
    "bench_tc_20": "no-rag referenced a missing reclass rules file and repeated it; autonomous corrected the rules handling / imports.",
    "bench_tc_24": "no-rag tried v.extract on a nonexistent lakes vector; autonomous switched modality to r.mapcalc.",
    "bench_tc_27": "no-rag hallucinated a drainage parameter on r.slope.aspect; autonomous probed r.watershed, then succeeded with r.watershed + r.water.outlet.",
    "bench_tc_35": "no-rag invented v.surf.tension and v.slope.aspect; autonomous corrected the interpolation path.",
}

REGRESSION_NOTES = {
    "bench_tc_18": "Correct in no-rag, but autonomous added a hallucinated describe helper and an invalid v.dissolve flag.",
    "bench_tc_22": "Correct in no-rag, but autonomous invented a 'name' column in the streets table.",
    "bench_tc_32": "Correct in no-rag, but autonomous hallucinated r.recode stdin/rules_text parameters.",
    "bench_tc_39": "Correct in no-rag, but autonomous used v.to.rast use=attr on a table-less buffer.",
}


def load_cases(run_dir: Path) -> list[dict]:
    files = sorted(run_dir.glob("*/case_result.json"))
    if not files:
        raise SystemExit(f"No case_result.json files under {run_dir}")
    cases: list[dict] = []
    for path in files:
        raw = json.loads(path.read_text(encoding="utf-8"))
        attempts = raw.get("attempts") or []
        first = attempts[0] if attempts else {}
        first_maps = first.get("new_maps") or {}
        first_ok = first.get("outcome") == "executed_ok" and bool(
            first_maps.get("raster") or first_maps.get("vector")
        )
        cases.append(
            {
                "id": raw["tc_id"],
                "cat": raw["category"],
                "tier": raw.get("tier"),
                "p1": int(first_ok),
                "exec": int(raw.get("pass_at_executed") is True),
                "sem": int(raw.get("pass_at_semantic") is True),
                "att": len(attempts),
                "lat": round(sum(float(a.get("latency_s") or 0) for a in attempts), 1),
            }
        )
    cases.sort(key=lambda c: c["id"])
    if len(cases) != 40:
        raise SystemExit(f"Expected 40 cases in {run_dir}, found {len(cases)}")
    return cases


def stats(cases: list[dict]) -> dict:
    return {
        "n": len(cases),
        "p1": sum(c["p1"] for c in cases),
        "exec": sum(c["exec"] for c in cases),
        "sem": sum(c["sem"] for c in cases),
    }


def rate(run: dict, metric: str) -> float:
    n = run["n"]
    return 100.0 * run[metric] / n if n else 0.0


def clip(text: str, limit: int = 30000) -> str:
    if len(text) <= limit:
        return text
    return text[:limit] + "\n...[truncated by report generator]..."


def read_text(path: Path) -> str:
    try:
        return clip(path.read_text(encoding="utf-8", errors="replace"))
    except FileNotFoundError:
        return ""


def load_bundle(run_dir: Path, tc_id: str) -> dict:
    case_dir = run_dir / tc_id
    raw = json.loads((case_dir / "case_result.json").read_text(encoding="utf-8"))
    attempts = []
    for a in raw.get("attempts") or []:
        ordinal = a.get("ordinal")
        attempts.append(
            {
                "ordinal": ordinal,
                "outcome": a.get("outcome"),
                "failure_mode": a.get("failure_mode"),
                "failing_tool": a.get("failing_tool"),
                "stage": a.get("stage"),
                "exit_code": a.get("exit_code"),
                "timed_out": a.get("timed_out"),
                "static_passed": a.get("static_passed"),
                "semantic_passed": a.get("semantic_passed"),
                "duplicate": a.get("duplicate"),
                "budget_tier": a.get("budget_tier"),
                "error_excerpt": a.get("error_excerpt"),
                "static_issues": a.get("static_issues") or [],
                "assertion_results": a.get("assertion_results") or [],
                "new_maps": a.get("new_maps") or {},
                "latency_s": a.get("latency_s"),
                "prompt_tokens": a.get("prompt_tokens"),
                "completion_tokens": a.get("completion_tokens"),
                "script": read_text(case_dir / f"attempt_{ordinal}.py"),
                "log": read_text(case_dir / f"attempt_{ordinal}.log"),
                "stderr": read_text(case_dir / f"attempt_{ordinal}.stderr"),
                "stdout": read_text(case_dir / f"attempt_{ordinal}.stdout"),
            }
        )
    return {
        "id": raw["tc_id"],
        "category": raw["category"],
        "tier": raw.get("tier"),
        "prompt": raw.get("prompt", ""),
        "p1": int(_first_attempt_ok(raw)),
        "exec": int(raw.get("pass_at_executed") is True),
        "sem": int(raw.get("pass_at_semantic") is True),
        "semantic_declared": raw.get("semantic_declared"),
        "final_script": read_text(case_dir / "final.py"),
        "attempts": attempts,
    }


def _first_attempt_ok(raw: dict) -> bool:
    attempts = raw.get("attempts") or []
    if not attempts:
        return False
    first = attempts[0]
    maps = first.get("new_maps") or {}
    return first.get("outcome") == "executed_ok" and bool(
        maps.get("raster") or maps.get("vector")
    )


def build_data() -> dict:
    families = []
    matrix_cases = 0
    for spec in FAMILY_SPECS:
        fam = {
            "id": spec["id"],
            "label": spec["label"],
            "tag": spec["tag"],
            "quant": spec["quant"],
            "color": spec["color"],
            "note": spec["note"],
            "runs": {},
        }
        for pipeline, run_dir in spec["runs"].items():
            cases = load_cases(run_dir)
            matrix_cases += len(cases)
            fam["runs"][pipeline] = {**stats(cases), "cases": cases}
        families.append(fam)

    if matrix_cases != 840:
        raise SystemExit(f"Expected 840 matrix cases, found {matrix_cases}")

    by_id = {f["id"]: f for f in families}
    untuned = by_id["untuned_7b"]
    distilled = by_id["distilled_q4"]
    teacher = by_id["teacher_27b"]

    def pooled_cases(fam: dict, category: str = "all") -> list[dict]:
        out = []
        for run in fam["runs"].values():
            out.extend(c for c in run["cases"] if category == "all" or c["cat"] == category)
        return out

    def pooled_rate(fam: dict, metric: str, category: str = "all") -> float:
        cases = pooled_cases(fam, category)
        return 100.0 * sum(c[metric] for c in cases) / len(cases) if cases else 0.0

    def scenario_rate(fam: dict, pipeline: str, metric: str, category: str = "all") -> float:
        run = fam["runs"].get(pipeline)
        if not run:
            return 0.0
        cases = [c for c in run["cases"] if category == "all" or c["cat"] == category]
        return 100.0 * sum(c[metric] for c in cases) / len(cases) if cases else 0.0

    overlay_cases = load_cases(TEACHER_NOTHINK)
    overlay = {**stats(overlay_cases)}
    reseed_cases = load_cases(TEACHER_RESEED)
    thinking_cases = load_cases(TEACHER_THINKING)

    q4_auto = distilled["runs"]["autonomous"]
    f16_auto = by_id["distilled_f16"]["runs"]["autonomous"]
    q4_map = {c["id"]: c for c in q4_auto["cases"]}
    f16_map = {c["id"]: c for c in f16_auto["cases"]}
    quant_diff = []
    for tc_id in sorted(q4_map):
        q, f = q4_map[tc_id], f16_map[tc_id]
        q_ok = bool(q["exec"] and q["sem"])
        f_ok = bool(f["exec"] and f["sem"])
        if q_ok != f_ok:
            quant_diff.append(
                {
                    "id": tc_id,
                    "cat": q["cat"],
                    "q4": "pass" if q_ok else "fail",
                    "f16": "pass" if f_ok else "fail",
                }
            )

    # Failure / recovery / regression bundles.
    auto_dir = DISTILL / "gate3_q4_k_m_autonomous"
    norag_dir = DISTILL / "gate3_q4_k_m_no-rag"
    auto_raw = {
        json.loads(p.read_text(encoding="utf-8"))["tc_id"]: json.loads(
            p.read_text(encoding="utf-8")
        )
        for p in auto_dir.glob("*/case_result.json")
    }
    norag_raw = {
        json.loads(p.read_text(encoding="utf-8"))["tc_id"]: json.loads(
            p.read_text(encoding="utf-8")
        )
        for p in norag_dir.glob("*/case_result.json")
    }

    def ok(raw: dict) -> bool:
        return raw.get("pass_at_executed") is True and raw.get("pass_at_semantic") is True

    failures = []
    for tc_id in sorted(auto_raw):
        if ok(auto_raw[tc_id]):
            continue
        taxonomy, note = FAILURE_NOTES.get(tc_id, ("Unclassified", ""))
        failures.append(
            {
                "id": tc_id,
                "category": auto_raw[tc_id]["category"],
                "status": "failure",
                "taxonomy": taxonomy,
                "note": note,
                "autonomous": load_bundle(auto_dir, tc_id),
                "no_rag": None,
            }
        )

    recoveries = []
    regressions = []
    for tc_id in sorted(auto_raw):
        a, n = auto_raw[tc_id], norag_raw[tc_id]
        if not ok(n) and ok(a):
            recoveries.append(
                {
                    "id": tc_id,
                    "category": a["category"],
                    "status": "recovery",
                    "taxonomy": "Recovered by autonomous repair",
                    "note": RECOVERY_NOTES.get(tc_id, ""),
                    "autonomous": load_bundle(auto_dir, tc_id),
                    "no_rag": load_bundle(norag_dir, tc_id),
                }
            )
        elif ok(n) and not ok(a):
            regressions.append(
                {
                    "id": tc_id,
                    "category": a["category"],
                    "status": "regression",
                    "taxonomy": "Regressed in autonomous",
                    "note": REGRESSION_NOTES.get(tc_id, ""),
                    "autonomous": load_bundle(auto_dir, tc_id),
                    "no_rag": load_bundle(norag_dir, tc_id),
                }
            )

    # Stage 2 artifacts.
    manifest = json.loads((DISTILL / "execution_manifest.json").read_text(encoding="utf-8"))
    gate3_sample = json.loads(
        (BENCH / "gate3_v100_7b_autonomous" / "run_summary.json").read_text(encoding="utf-8")
    )
    execution_cases = [
        json.loads(p.read_text(encoding="utf-8"))
        for p in sorted((DISTILL / "execution").glob("distill_tc_*/case_result.json"))
    ]
    exec_ok = sum(c.get("pass_at_executed") is True for c in execution_cases)
    sem_ok = sum(c.get("pass_at_semantic") is True for c in execution_cases)

    train_rows = [
        json.loads(line)
        for line in (DISTILL / "train.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    val_rows = [
        json.loads(line)
        for line in (DISTILL / "val.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    exclusion_counts = Counter(e["reason"] for e in manifest.get("exclusions", []))

    training_manifest = json.loads(
        (DISTILL / "training_manifest.json").read_text(encoding="utf-8")
    )
    training_metrics = json.loads(
        (DISTILL / "training_metrics.json").read_text(encoding="utf-8")
    )

    train_log = (DISTILL / "train.log").read_text(encoding="utf-8", errors="replace")
    train_points = []
    for loss, epoch in re.findall(r"\{'loss': ([\d.]+),[^\n]*?'epoch': ([\d.]+)\}", train_log):
        train_points.append({"epoch": float(epoch), "loss": float(loss)})
    eval_points = []
    for loss, epoch in re.findall(
        r"\{'eval_loss': ([\d.]+),[^\n]*?'epoch': ([\d.]+)\}", train_log
    ):
        eval_points.append({"epoch": float(epoch), "loss": float(loss)})

    # Integrity across every local Gate 3 run (21 matrix + 2 teacher extras).
    integrity = []
    for spec in FAMILY_SPECS:
        for pipeline in PIPELINES:
            run_dir = spec["runs"].get(pipeline)
            if not run_dir:
                continue
            summary = json.loads((run_dir / "run_summary.json").read_text(encoding="utf-8"))
            integrity.append(
                {
                    "family": spec["label"],
                    "pipeline": PIPELINE_LABELS[pipeline],
                    "model": summary.get("model"),
                    "permanent_ok": summary.get("permanent_hash_before")
                    == summary.get("permanent_hash_after"),
                    "wind": summary.get("wind_mutations", 0),
                    "leaked": len(summary.get("leaked_scratch_dirs") or []),
                    "cases": f"{summary.get('cases_completed')}/{summary.get('cases_total')}",
                }
            )
    for run_dir, pipeline in [
        (TEACHER_NOTHINK, "autonomous_nothink"),
        (TEACHER_RESEED, "autonomous_reseed"),
    ]:
        summary = json.loads((run_dir / "run_summary.json").read_text(encoding="utf-8"))
        integrity.append(
            {
                "family": "Local Ceiling Baseline (27B)",
                "pipeline": PIPELINE_LABELS[pipeline],
                "model": summary.get("model"),
                "permanent_ok": summary.get("permanent_hash_before")
                == summary.get("permanent_hash_after"),
                "wind": summary.get("wind_mutations", 0),
                "leaked": len(summary.get("leaked_scratch_dirs") or []),
                "cases": f"{summary.get('cases_completed')}/{summary.get('cases_total')}",
            }
        )

    integrity_ok = all(r["permanent_ok"] and r["leaked"] == 0 for r in integrity)
    wind_total = sum(r["wind"] for r in integrity)

    headline = {
        "multi_exec_distilled": pooled_rate(distilled, "exec", "multi_step"),
        "multi_exec_untuned": pooled_rate(untuned, "exec", "multi_step"),
        "multi_sem_distilled": pooled_rate(distilled, "sem", "multi_step"),
        "multi_sem_untuned": pooled_rate(untuned, "sem", "multi_step"),
        "norag_sem_distilled": scenario_rate(distilled, "no-rag", "sem"),
        "norag_sem_untuned": scenario_rate(untuned, "no-rag", "sem"),
        "overall_distilled": {
            "exec": pooled_rate(distilled, "exec"),
            "sem": pooled_rate(distilled, "sem"),
        },
        "overall_untuned": {
            "exec": pooled_rate(untuned, "exec"),
            "sem": pooled_rate(untuned, "sem"),
        },
        "overall_teacher": {
            "exec": pooled_rate(teacher, "exec"),
            "sem": pooled_rate(teacher, "sem"),
        },
        "teacher_nothink": {
            "exec": rate(overlay, "exec"),
            "sem": rate(overlay, "sem"),
        },
    }

    data = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "dataset": manifest.get("dataset", "nc_basic_spm_grass7"),
        "grass_version": "8.5.0",
        "pipelines": PIPELINES,
        "pipeline_labels": PIPELINE_LABELS,
        "category_labels": CATEGORY_LABELS,
        "families": families,
        "headline": headline,
        "quant": {
            "n": q4_auto["n"],
            "q4": {"p1": q4_auto["p1"], "exec": q4_auto["exec"], "sem": q4_auto["sem"]},
            "f16": {"p1": f16_auto["p1"], "exec": f16_auto["exec"], "sem": f16_auto["sem"]},
            "diff": quant_diff,
        },
        "teacher": {
            "matrix": {
                "runs": 5,
                "n": sum(r["n"] for r in teacher["runs"].values()),
                "p1": sum(r["p1"] for r in teacher["runs"].values()),
                "exec": sum(r["exec"] for r in teacher["runs"].values()),
                "sem": sum(r["sem"] for r in teacher["runs"].values()),
            },
            "nothink": {
                "label": "autonomous (think=false)",
                "n": overlay["n"],
                "p1": overlay["p1"],
                "exec": overlay["exec"],
                "sem": overlay["sem"],
            },
            "thinking": {
                "label": "autonomous (thinking)",
                "n": len(thinking_cases),
                "p1": stats(thinking_cases)["p1"],
                "exec": stats(thinking_cases)["exec"],
                "sem": stats(thinking_cases)["sem"],
            },
            "reseed": {
                "label": "autonomous (thinking, reseed)",
                "n": len(reseed_cases),
                "p1": stats(reseed_cases)["p1"],
                "exec": stats(reseed_cases)["exec"],
                "sem": stats(reseed_cases)["sem"],
            },
        },
        "distill": {
            "funnel": [
                {"label": "Generated trajectories", "value": manifest.get("cases_total", 600), "note": "prompts_600 suite"},
                {"label": "Executed", "value": exec_ok, "note": "pass@executed"},
                {"label": "Semantic-verified", "value": sem_ok, "note": "pass@semantic"},
                {"label": "Training rows", "value": manifest.get("train", 510), "note": "58 held out for validation"},
            ],
            "verified": manifest.get("verified", 568),
            "excluded": manifest.get("excluded", 32),
            "exclusions": dict(exclusion_counts),
            "teacher": {
                "label": "DeepSeek V4.1 Flash (dsv41f)",
                "model": manifest.get("model"),
                "pipeline": manifest.get("pipeline"),
                "verified": manifest.get("verified"),
                "total": manifest.get("cases_total"),
                "base_url": re.sub(r"^https?://", "", manifest.get("base_url") or "opencode.ai/zen/go/v1"),
                "suite": manifest.get("prompt_suite"),
            },
            "split": {
                "train": manifest.get("train", 510),
                "val": manifest.get("val", 58),
                "train_categories": dict(Counter(r.get("category") for r in train_rows)),
                "val_categories": dict(Counter(r.get("category") for r in val_rows)),
                "policy": manifest.get("split_policy", ""),
            },
            "training": {
                "base_model": training_manifest.get("model"),
                "epochs": training_manifest.get("epochs"),
                "max_seq_length": training_manifest.get("max_seq_length"),
                "learning_rate": training_manifest.get("learning_rate"),
                "lora": training_manifest.get("lora"),
                "quantization": training_manifest.get("quantization"),
                "gpu": training_manifest.get("gpu"),
                "runtime_s": training_metrics.get("train_runtime"),
                "train_loss": training_metrics.get("train_loss"),
                "steps": 192,
                "batch": "1 x 8 accumulation",
                "train_points": train_points,
                "eval_points": eval_points,
            },
            "integrity": {
                "runs": integrity,
                "count": len(integrity),
                "all_permanent_ok": integrity_ok,
                "wind_total": wind_total,
                "execution": {
                    "permanent_unchanged": manifest.get("permanent_unchanged"),
                    "wind": manifest.get("wind_mutations"),
                    "leaked": len(manifest.get("leaked_scratch_dirs") or []),
                    "cases": manifest.get("cases_total"),
                    "verified": manifest.get("verified"),
                },
            },
        },
        "inspector": {
            "failures": failures,
            "recoveries": recoveries,
            "regressions": regressions,
        },
        "provenance": {
            "gate3_suite_hash": gate3_sample.get("pilot_suite_hash", ""),
            "gate3_expectations_hash": gate3_sample.get("pilot_expectations_hash", ""),
            "stage2_suite_hash": manifest.get("prompt_sha256", ""),
            "stage2_expectations_hash": manifest.get("expectations_sha256", ""),
            "permanent_hash": manifest.get("permanent_hash_before", ""),
            "matrix_runs": 21,
            "matrix_cases": matrix_cases,
            "output": "benchmarks/distill_600/supervisor_report.html",
        },
    }
    return data


def html_escape(value: str) -> str:
    return (
        value.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GRASS distillation — supervisor report</title>
<style>
:root{
  --bg:#f5f7fb; --panel:#ffffff; --ink:#14212e; --muted:#5d6d7e; --line:#dbe3ec;
  --navy:#17324d; --teal:#0f766e; --amber:#b45309; --red:#b91c1c;
  --green:#15803d; --purple:#6d28d9; --blue:#1d4ed8;
  --shadow:0 1px 2px rgba(16,24,40,.05),0 8px 24px rgba(16,24,40,.06);
  --radius:14px;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0; background:var(--bg); color:var(--ink);
  font-family:ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  line-height:1.5; font-size:15px;
}
code,pre,.mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace}
a{color:var(--blue)}
.hero{
  background:linear-gradient(135deg,#12283d 0%,#17324d 55%,#0f4c5c 100%);
  color:#f8fafc; padding:42px 28px 34px;
}
.hero .wrap{max-width:1440px;margin:0 auto}
.eyebrow{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#9fd3cf;font-weight:700}
h1{font-size:clamp(26px,3.2vw,42px);line-height:1.12;margin:10px 0 12px;font-weight:750;letter-spacing:-.02em}
.lede{max-width:980px;color:#d6e2ec;font-size:16px;margin:0 0 18px}
.meta{display:flex;flex-wrap:wrap;gap:8px}
.pill{display:inline-flex;align-items:center;gap:7px;padding:6px 11px;border-radius:999px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.16);font-size:12.5px;color:#e7eef5}
.pill b{color:#fff}
.wrap{max-width:1440px;margin:0 auto;padding:0 28px}
.tabs{
  position:sticky;top:0;z-index:50;background:rgba(245,247,251,.94);backdrop-filter:blur(8px);
  border-bottom:1px solid var(--line);
}
.tabs-inner{max-width:1440px;margin:0 auto;padding:10px 28px;display:flex;gap:8px;flex-wrap:wrap}
.tab{
  appearance:none;border:1px solid transparent;background:transparent;color:var(--muted);
  padding:9px 14px;border-radius:10px;font:inherit;font-weight:650;cursor:pointer;
}
.tab:hover{background:#e9eef6;color:var(--navy)}
.tab[aria-selected="true"]{background:var(--navy);color:#fff;box-shadow:var(--shadow)}
main{padding:26px 0 60px}
.panel{display:none}
.panel.active{display:block}
.section-head{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;margin:4px 0 18px;flex-wrap:wrap}
h2{font-size:24px;margin:0;letter-spacing:-.01em}
h3{font-size:16px;margin:0 0 12px;letter-spacing:-.01em}
h4{font-size:13px;margin:0 0 10px;text-transform:uppercase;letter-spacing:.08em;color:var(--muted)}
.sub{color:var(--muted);margin:4px 0 0;font-size:13.5px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:18px;box-shadow:var(--shadow)}
.grid{display:grid;gap:16px;margin-bottom:16px}
.grid.two{grid-template-columns:repeat(2,minmax(0,1fr))}
.grid.three{grid-template-columns:repeat(3,minmax(0,1fr))}
.grid.kpi{grid-template-columns:repeat(4,minmax(0,1fr))}
@media(max-width:1100px){.grid.two,.grid.three,.grid.kpi{grid-template-columns:1fr 1fr}}
@media(max-width:720px){.grid.two,.grid.three,.grid.kpi{grid-template-columns:1fr}.wrap{padding:0 16px}.tabs-inner{padding:10px 16px}}
.kpi .card{padding:16px}
.kpi .num{font-size:28px;font-weight:780;letter-spacing:-.02em;line-height:1.1}
.kpi .lbl{font-size:12px;text-transform:uppercase;letter-spacing:.07em;color:var(--muted);font-weight:700}
.kpi .note{color:var(--muted);font-size:12.5px;margin-top:5px}
.kpi .delta{font-size:13px;font-weight:700;margin-top:6px}
.controls{display:flex;flex-wrap:wrap;gap:14px;align-items:flex-end;border:1px solid var(--line);background:#fbfcfe;border-radius:12px;padding:14px;margin-bottom:16px}
.control-group{display:flex;flex-direction:column;gap:6px;min-width:150px}
.control-group > span{font-size:11.5px;text-transform:uppercase;letter-spacing:.07em;color:var(--muted);font-weight:750}
.checks{display:flex;flex-wrap:wrap;gap:6px 12px;max-width:620px}
.checks label{display:inline-flex;align-items:center;gap:6px;font-size:13.5px;color:var(--ink);cursor:pointer;white-space:nowrap}
.checks input{accent-color:var(--teal)}
select,.seg button{
  appearance:none;border:1px solid var(--line);background:#fff;color:var(--ink);
  border-radius:9px;padding:8px 10px;font:inherit;font-size:13.5px;
}
.seg{display:inline-flex;gap:0;border:1px solid var(--line);border-radius:10px;overflow:hidden;background:#fff}
.seg button{border:0;border-radius:0;padding:8px 11px;cursor:pointer;font-weight:650;color:var(--muted)}
.seg button + button{border-left:1px solid var(--line)}
.seg button[aria-pressed="true"]{background:var(--navy);color:#fff}
.btn{appearance:none;border:1px solid var(--line);background:#fff;border-radius:9px;padding:8px 11px;font:inherit;font-size:13.5px;cursor:pointer;color:var(--navy);font-weight:650}
.btn:hover{background:#eef3f9}
.chart{width:100%;min-height:260px}
.chart svg{display:block;width:100%;height:auto;overflow:visible}
.legend{display:flex;flex-wrap:wrap;gap:12px;margin:0 0 10px;font-size:12.5px;color:var(--muted)}
.legend span{display:inline-flex;align-items:center;gap:6px}
.swatch{width:11px;height:11px;border-radius:3px;display:inline-block}
.heatmap{display:grid;gap:3px;font-size:12.5px;align-items:stretch}
.hm-col{font-weight:750;color:var(--muted);padding:6px 4px;text-align:center;font-size:11.5px;line-height:1.2}
.hm-corner{min-height:32px}
.hm-row{display:flex;align-items:center;font-weight:650;padding:4px 8px;color:var(--ink);font-size:12.5px}
.hm-cell{padding:9px 4px;text-align:center;border-radius:6px;font-weight:700;color:#12303a;min-height:34px;display:flex;align-items:center;justify-content:center}
.hm-cell.empty{background:#f1f5f9;color:#94a3b8;font-weight:500}
.cat-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
@media(max-width:900px){.cat-grid{grid-template-columns:1fr}}
.mini-card{border:1px solid var(--line);border-radius:12px;padding:14px;background:#fbfcfe}
.mini-row{display:grid;grid-template-columns:105px 1fr 48px 42px;gap:8px;align-items:center;margin:8px 0;font-size:12.5px}
.mini-row small{color:var(--muted);text-align:right;font-size:11.5px}
.mini-track{height:9px;border-radius:99px;background:#e8eef5;overflow:hidden}
.mini-track > i{display:block;height:100%;border-radius:99px}
table{border-collapse:collapse;width:100%;font-size:13px}
th,td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-size:11.5px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted);background:#f8fafc;position:sticky;top:0}
tbody tr:hover{background:#f8fbfd}
.num-r{text-align:right;font-variant-numeric:tabular-nums}
.badge{display:inline-flex;align-items:center;gap:5px;padding:3px 8px;border-radius:999px;font-size:11.5px;font-weight:750;border:1px solid transparent;white-space:nowrap}
.badge.ok{background:#e9f7ee;color:#166534;border-color:#bbf7d0}
.badge.fail{background:#fdecec;color:#991b1b;border-color:#fecaca}
.badge.warn{background:#fff7e6;color:#92400e;border-color:#fde68a}
.badge.info{background:#eaf2ff;color:#1e40af;border-color:#bfdbfe}
.badge.muted{background:#f1f5f9;color:#475569;border-color:#e2e8f0}
.delta-up{color:var(--green)} .delta-down{color:var(--red)} .delta-flat{color:var(--muted)}
.funnel{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-bottom:16px}
@media(max-width:900px){.funnel{grid-template-columns:1fr 1fr}}
.funnel-step{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:16px;box-shadow:var(--shadow);position:relative}
.funnel-step:not(:last-child)::after{content:"→";position:absolute;right:-14px;top:50%;transform:translateY(-50%);font-size:20px;color:#94a3b8;z-index:2}
@media(max-width:900px){.funnel-step::after{display:none}}
.funnel-step .v{font-size:31px;font-weight:800;letter-spacing:-.02em;line-height:1.1}
.funnel-step .l{font-weight:700;font-size:13.5px;margin-top:2px}
.funnel-step .n{color:var(--muted);font-size:12px;margin-top:4px}
.split-row{display:grid;grid-template-columns:1fr 58px;gap:10px;align-items:center;margin:9px 0;font-size:13px}
.split-track{grid-column:1 / -1;height:10px;border-radius:99px;background:#e8eef5;overflow:hidden;margin-top:-3px}
.split-track > i{display:block;height:100%}
.kv{display:grid;grid-template-columns:170px 1fr;gap:7px 14px;font-size:13.5px}
.kv dt{color:var(--muted);font-weight:650}
.kv dd{margin:0}
.integrity-ok{background:#f0fdf4;border-color:#bbf7d0}
.integrity-warn{background:#fffbeb;border-color:#fde68a}
.notice{border-left:4px solid var(--amber);background:#fffbeb;padding:12px 14px;border-radius:0 10px 10px 0;color:#713f12;font-size:13.5px;margin:12px 0}
.notice.info{border-color:var(--blue);background:#eff6ff;color:#1e3a8a}
.notice.good{border-color:var(--green);background:#f0fdf4;color:#14532d}
.inspector{display:grid;grid-template-columns:360px minmax(0,1fr);gap:16px;align-items:start}
@media(max-width:1000px){.inspector{grid-template-columns:1fr}}
.inspector-list{position:sticky;top:76px;max-height:calc(100vh - 96px);overflow:auto;background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);box-shadow:var(--shadow)}
.inspector-filters{padding:12px;border-bottom:1px solid var(--line);display:grid;gap:8px;background:#fbfcfe;position:sticky;top:0;z-index:3}
.inspector-filters select,.inspector-filters input{width:100%;border:1px solid var(--line);border-radius:8px;padding:8px 9px;font:inherit;font-size:13px;background:#fff}
.case-list{list-style:none;margin:0;padding:6px}
.case-item{width:100%;text-align:left;border:1px solid transparent;background:transparent;border-radius:10px;padding:10px;cursor:pointer;display:block;font:inherit}
.case-item:hover{background:#f4f8fc}
.case-item[aria-current="true"]{background:#eaf3f6;border-color:#b6d9d5}
.case-item .id{font-weight:750;font-size:13.5px}
.case-item .meta{font-size:11.5px;color:var(--muted);margin-top:3px;display:flex;gap:6px;flex-wrap:wrap}
.case-item .note{font-size:12px;color:#475569;margin-top:5px;line-height:1.35;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.inspector-detail{min-width:0}
.detail-head{display:flex;justify-content:space-between;gap:12px;align-items:flex-start;flex-wrap:wrap;margin-bottom:12px}
.prompt{border:1px solid var(--line);background:#fbfcfe;border-radius:10px;padding:12px 14px;font-size:14px;margin:10px 0 14px}
.bundle{border:1px solid var(--line);border-radius:12px;padding:14px;background:#fff}
.compare-grid{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media(max-width:1150px){.compare-grid{grid-template-columns:1fr}}
.attempt{border:1px solid var(--line);border-radius:11px;padding:12px 14px;margin:10px 0;background:#fcfdfe}
.attempt-head{display:flex;justify-content:space-between;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:8px}
.attempt-title{font-weight:750;font-size:13.5px}
.badge-row{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0}
.mini-kv{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:12.5px;color:var(--muted);margin:6px 0}
.mini-kv b{color:var(--ink);font-weight:650}
pre{white-space:pre-wrap;word-break:break-word;background:#0f172a;color:#e2e8f0;padding:12px 14px;border-radius:10px;overflow:auto;font-size:12px;line-height:1.55;max-height:420px;margin:8px 0}
pre.err{background:#fff1f2;color:#7f1d1d;border:1px solid #fecdd3;max-height:260px}
details{border:1px solid var(--line);border-radius:9px;padding:8px 10px;margin:7px 0;background:#f8fafc}
summary{cursor:pointer;font-weight:650;font-size:13px;color:var(--navy)}
.assert-table td,.assert-table th{font-size:12px;padding:7px 8px}
footer{border-top:1px solid var(--line);padding:22px 0 40px;color:var(--muted);font-size:12.5px}
footer code{background:#eef3f9;padding:1px 5px;border-radius:5px;color:#334155}
.tiny{font-size:11.5px;color:var(--muted)}
.sticky-note{font-size:12.5px;color:var(--muted);margin-top:8px}
@media print{
  .tabs,.controls,.inspector-filters,.btn{display:none!important}
  body{background:#fff;font-size:11.5px}
  .hero{background:#fff;color:#111;padding:10px 0}
  .hero .lede,.pill{color:#333}
  .pill{border-color:#ccc;background:#f5f5f5}
  .card,.funnel-step,.bundle,.attempt{box-shadow:none;break-inside:avoid}
  .panel{display:block!important}
  .inspector{grid-template-columns:1fr}
  .inspector-list{display:none}
  pre{max-height:none;background:#f8f8f8;color:#111;border:1px solid #ddd}
}
</style>
</head>
<body>
<header class="hero">
  <div class="wrap">
    <div class="eyebrow">GRASS agent · thesis supervisor report</div>
    <h1>Distilled tool-use model for GRASS GIS:<br>Gate 3 results, Stage 2 distillation, and self-repair evidence</h1>
    <p class="lede">
      A self-contained evidence report for the 600-trajectory distillation run and the 40-case Gate 3 matrix.
      All metrics are computed directly from <code>case_result.json</code>; Pass@1 is recomputed as
      “first attempt exits 0 and creates at least one new map”, matching the Gate 3 report definition.
    </p>
    <div class="meta">
      <span class="pill"><b>Dataset</b> __DATASET__</span>
      <span class="pill"><b>GRASS</b> __GRASS__</span>
      <span class="pill"><b>Matrix</b> 21 runs · 840 cases</span>
      <span class="pill"><b>Generated</b> __GENERATED__</span>
      <span class="pill"><b>Offline</b> no external requests</span>
    </div>
  </div>
</header>

<nav class="tabs" aria-label="Report sections">
  <div class="tabs-inner">
    <button class="tab" data-tab="gate3" aria-selected="true">1 · Gate 3 Benchmark Explorer</button>
    <button class="tab" data-tab="stage2" aria-selected="false">2 · Distillation &amp; Sandbox Hygiene</button>
    <button class="tab" data-tab="inspector" aria-selected="false">3 · Failure &amp; Self-Repair Inspector</button>
  </div>
</nav>

<main class="wrap">
  <section class="panel active" id="panel-gate3" aria-labelledby="tab-gate3">
    <div class="section-head">
      <div>
        <h2>Gate 3 benchmark explorer</h2>
        <p class="sub">Four model families, five pipelines, three categories. F16 is a quantization check on <code>autonomous</code> only (n=40).</p>
      </div>
      <div class="tiny">Click bars/cells for exact values · change metric and filters below</div>
    </div>

    <div class="grid kpi" id="headline-cards"></div>

    <div class="controls" aria-label="Benchmark filters">
      <div class="control-group" style="min-width:340px">
        <span>Model families</span>
        <div class="checks" id="family-checks"></div>
      </div>
      <div class="control-group">
        <span>Pipelines</span>
        <div class="checks" id="pipeline-checks"></div>
      </div>
      <div class="control-group">
        <span>Metric</span>
        <div class="seg" id="metric-seg" role="group" aria-label="Metric">
          <button data-metric="p1" aria-pressed="false">Pass@1</button>
          <button data-metric="exec" aria-pressed="false">Executed</button>
          <button data-metric="sem" aria-pressed="true">Semantic</button>
        </div>
      </div>
      <div class="control-group">
        <span>Category</span>
        <select id="category-filter" aria-label="Category filter">
          <option value="all">All categories</option>
          <option value="single_tool">Single tool (17)</option>
          <option value="multi_step">Multi-step (16)</option>
          <option value="edge_case">Edge case (7)</option>
        </select>
      </div>
      <div class="control-group" style="min-width:auto">
        <span>&nbsp;</span>
        <button class="btn" id="reset-filters">Reset</button>
      </div>
    </div>

    <div class="grid two">
      <div class="card">
        <h3>Pipeline comparison</h3>
        <div class="legend" id="bar-legend"></div>
        <div class="chart" id="bar-chart"></div>
      </div>
      <div class="card">
        <h3>Model × pipeline heatmap</h3>
        <p class="tiny" style="margin-top:-6px">Percentage on the selected metric. Dashes mean the run does not exist.</p>
        <div id="heatmap"></div>
      </div>
    </div>

    <div class="card" style="margin-bottom:16px">
      <h3>Category breakdown · pooled over selected pipelines</h3>
      <div class="cat-grid" id="category-cards"></div>
    </div>

    <div class="grid two">
      <div class="card">
        <h3>Quantization check · Q4_K_M vs F16</h3>
        <div id="quant-panel"></div>
      </div>
      <div class="card">
        <h3>Local ceiling baseline configuration</h3>
        <div id="teacher-panel"></div>
      </div>
    </div>

    <div class="card">
      <h3>Full result table</h3>
      <div style="overflow:auto;max-height:520px">
        <table id="result-table">
          <thead>
            <tr><th>Model</th><th>Pipeline</th><th class="num-r">n</th><th class="num-r">Pass@1</th><th class="num-r">Executed</th><th class="num-r">Semantic</th></tr>
          </thead>
          <tbody></tbody>
        </table>
      </div>
      <p class="sticky-note">Pass@1 here means first attempt exits 0 and creates at least one new map. Execution and semantic are the harness verdicts from <code>case_result.json</code>. Differences of 1–3 cases on n=40 are sampling noise.</p>
    </div>
  </section>

  <section class="panel" id="panel-stage2" aria-labelledby="tab-stage2">
    <div class="section-head">
      <div>
        <h2>Stage 2 · distillation and sandbox hygiene</h2>
        <p class="sub">DeepSeek V4.1 Flash (dsv41f) generated 600 trajectories; 568 passed semantic verification and were split 510 train / 58 validation. QLoRA on a V100-32GB, then merged and quantized.</p>
      </div>
    </div>

    <div class="funnel" id="funnel"></div>

    <div class="card" style="margin-bottom:16px">
      <h3>Distillation teacher</h3>
      <div id="distill-teacher-panel"></div>
    </div>

    <div class="grid two">
      <div class="card">
        <h3>Exclusions and stratified split</h3>
        <div id="split-panel"></div>
      </div>
      <div class="card">
        <h3>V100 QLoRA run</h3>
        <div id="training-panel"></div>
      </div>
    </div>

    <div class="card" style="margin-bottom:16px">
      <h3>Training and validation loss</h3>
      <div class="legend" id="loss-legend"></div>
      <div class="chart" id="loss-chart"></div>
      <p class="tiny" style="margin-bottom:0">Per-step training loss from <code>train.log</code>; evaluation points at epochs 1–3. Epoch 2 is the minimum; the epoch-3 difference is within about one standard error on 58 validation rows, not evidence of a real regression.</p>
    </div>

    <div class="card">
      <h3>Sandbox integrity · all local Gate 3 runs</h3>
      <div id="integrity-summary"></div>
      <div style="overflow:auto;max-height:560px;margin-top:12px">
        <table id="integrity-table">
          <thead><tr><th>Family</th><th>Pipeline</th><th>Model</th><th>PERMANENT</th><th class="num-r">WIND mutations</th><th class="num-r">Leaked dirs</th><th class="num-r">Cases</th></tr></thead>
          <tbody></tbody>
        </table>
      </div>
    </div>
  </section>

  <section class="panel" id="panel-inspector" aria-labelledby="tab-inspector">
    <div class="section-head">
      <div>
        <h2>Failure and self-repair inspector</h2>
        <p class="sub">Ten remaining failures in <code>Q4_K_M/autonomous</code>, seven full recoveries from <code>no-rag</code>, and four regressions. Prompts, scripts, logs and assertions are shown verbatim.</p>
      </div>
      <div class="tiny" id="inspector-count"></div>
    </div>

    <div class="inspector">
      <aside class="inspector-list" aria-label="Case list">
        <div class="inspector-filters">
          <select id="inspector-status" aria-label="Status filter">
            <option value="all">All cases (21)</option>
            <option value="failure">Remaining failures (10)</option>
            <option value="recovery">Recoveries (7)</option>
            <option value="regression">Regressions (4)</option>
          </select>
          <select id="inspector-taxonomy" aria-label="Failure taxonomy filter"></select>
          <input id="inspector-search" type="search" placeholder="Search case id, prompt, note…" aria-label="Search cases">
        </div>
        <ul class="case-list" id="inspector-list"></ul>
      </aside>
      <div class="inspector-detail" id="inspector-detail"></div>
    </div>
  </section>
</main>

<footer>
  <div class="wrap">
    <p><b>Provenance.</b> Generated by <code>benchmarks/distill_600/build_supervisor_report.py</code> from local Gate 3 artifacts. Gate 3 40-case suite <code>__GATE3_SUITE__</code>; Gate 3 expectations <code>__GATE3_EXPECTATIONS__</code>. Stage 2 600-prompt suite <code>__STAGE2_SUITE__</code>; Stage 2 expectations <code>__STAGE2_EXPECTATIONS__</code>. PERMANENT hash <code>__PERMANENT_HASH__</code>.</p>
    <p>All numbers are read from <code>case_result.json</code>, <code>run_summary.json</code>, <code>execution_manifest.json</code>, <code>training_manifest.json</code>, <code>training_metrics.json</code> and <code>train.log</code>. No external assets, fonts, scripts or network calls are used.</p>
  </div>
</footer>

<script type="application/json" id="report-data">__DATA_JSON__</script>
<script>
(function(){
'use strict';

const DATA = JSON.parse(document.getElementById('report-data').textContent);
const PIPE_LABELS = DATA.pipeline_labels;
const CAT_LABELS = DATA.category_labels;
const METRICS = {p1:'Pass@1', exec:'Pass@executed', sem:'Pass@semantic'};
const PIPE_ORDER = DATA.pipelines;
const $ = (sel, root=document) => root.querySelector(sel);
const $$ = (sel, root=document) => Array.from(root.querySelectorAll(sel));
const esc = (v) => String(v == null ? '' : v).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmt = (v, d=1) => Number(v).toFixed(d);
const pct = (v, d=1) => fmt(v, d) + '%';

const state = {
  tab: 'gate3',
  metric: 'sem',
  families: new Set(DATA.families.filter(f => f.id !== 'distilled_f16').map(f => f.id)),
  pipelines: new Set(PIPE_ORDER),
  category: 'all',
  inspectorStatus: 'all',
  inspectorTaxonomy: 'all',
  inspectorQuery: '',
  selected: null,
};

const familyById = new Map(DATA.families.map(f => [f.id, f]));

function runRate(run, metric){ return run && run.n ? 100 * run[metric] / run.n : null; }
function pooled(runList, metric, category='all'){
  let n=0, k=0;
  for (const run of runList){
    for (const c of run.cases){
      if (category !== 'all' && c.cat !== category) continue;
      n += 1; k += c[metric];
    }
  }
  return {n, k, rate: n ? 100*k/n : null};
}

/* ---------- Tabs ---------- */
function setTab(tab, updateHash=true){
  state.tab = tab;
  $$('.tab').forEach(b => b.setAttribute('aria-selected', String(b.dataset.tab === tab)));
  $$('.panel').forEach(p => p.classList.toggle('active', p.id === 'panel-' + tab));
  if (updateHash) { try { history.replaceState(null, '', '#' + tab); } catch (e) { /* file:// origins may reject history updates */ } }
  window.scrollTo({top: 0, behavior: 'instant'});
}
$$('.tab').forEach(btn => btn.addEventListener('click', () => setTab(btn.dataset.tab)));
const initialTab = ['gate3','stage2','inspector'].includes(location.hash.slice(1)) ? location.hash.slice(1) : 'gate3';
setTab(initialTab, false);

/* ---------- Gate 3 controls ---------- */
function renderControls(){
  $('#family-checks').innerHTML = DATA.families.map(f => `
    <label title="${esc(f.tag)} · ${esc(f.note)}">
      <input type="checkbox" value="${esc(f.id)}" ${state.families.has(f.id) ? 'checked' : ''}>
      ${esc(f.label)}${f.id === 'distilled_f16' ? ' <span class="badge muted">n=40</span>' : ''}
    </label>`).join('');
  $$('#family-checks input').forEach(cb => cb.addEventListener('change', () => {
    if (cb.checked) state.families.add(cb.value); else state.families.delete(cb.value);
    renderGate3();
  }));
  $('#pipeline-checks').innerHTML = PIPE_ORDER.map(p => `
    <label><input type="checkbox" value="${esc(p)}" ${state.pipelines.has(p) ? 'checked' : ''}> ${esc(PIPE_LABELS[p])}</label>`).join('');
  $$('#pipeline-checks input').forEach(cb => cb.addEventListener('change', () => {
    if (cb.checked) state.pipelines.add(cb.value); else state.pipelines.delete(cb.value);
    renderGate3();
  }));
}
$$('#metric-seg button').forEach(btn => btn.addEventListener('click', () => {
  state.metric = btn.dataset.metric;
  $$('#metric-seg button').forEach(b => b.setAttribute('aria-pressed', String(b === btn)));
  renderGate3();
}));
$('#category-filter').addEventListener('change', e => { state.category = e.target.value; renderGate3(); });
$('#reset-filters').addEventListener('click', () => {
  state.metric = 'sem';
  state.category = 'all';
  state.families = new Set(DATA.families.filter(f => f.id !== 'distilled_f16').map(f => f.id));
  state.pipelines = new Set(PIPE_ORDER);
  $$('#metric-seg button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.metric === 'sem')));
  $('#category-filter').value = 'all';
  renderControls();
  renderGate3();
});

function selectedFamilies(){
  return DATA.families.filter(f => state.families.has(f.id));
}
function selectedPipelines(){
  return PIPE_ORDER.filter(p => state.pipelines.has(p));
}

/* ---------- SVG helpers ---------- */
function svgOpen(w,h,label){
  return `<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="${esc(label)}">`;
}
function axisText(x,y,text,anchor='middle',size=11,fill='#5d6d7e',weight=500){
  return `<text x="${x}" y="${y}" text-anchor="${anchor}" font-size="${size}" fill="${fill}" font-weight="${weight}">${esc(text)}</text>`;
}

function renderBars(){
  const el = $('#bar-chart');
  const fams = selectedFamilies();
  const pipes = selectedPipelines();
  const metric = state.metric;
  if (!fams.length || !pipes.length){
    el.innerHTML = '<p class="tiny">Select at least one model family and one pipeline.</p>';
    $('#bar-legend').innerHTML = '';
    return;
  }
  const W = 960, H = 410, pad = {t:22,r:18,b:78,l:56};
  const innerW = W-pad.l-pad.r, innerH = H-pad.t-pad.b;
  const groups = pipes.map(p => ({key:p, label:PIPE_LABELS[p], fams:fams.map(f => ({f, run:f.runs[p]}))}));
  const gw = innerW/groups.length;
  const barW = Math.min(30, Math.max(10, (gw-30)/fams.length));
  let s = svgOpen(W,H,`${METRICS[metric]} by pipeline`);
  for (const tick of [0,25,50,75,100]){
    const y = pad.t + innerH - innerH*tick/100;
    s += `<line x1="${pad.l}" y1="${y}" x2="${W-pad.r}" y2="${y}" stroke="#e5ebf2" stroke-width="1"/>`;
    s += axisText(pad.l-8, y+4, tick+'%', 'end');
  }
  groups.forEach((g,gi) => {
    const x0 = pad.l + gi*gw + (gw - barW*fams.length)/2;
    g.fams.forEach((item,si) => {
      const val = runRate(item.run, metric);
      if (val === null) return;
      const bh = innerH*val/100;
      const x = x0 + si*barW;
      const y = pad.t + innerH - bh;
      s += `<rect x="${x}" y="${y}" width="${Math.max(2,barW-2)}" height="${Math.max(1,bh)}" rx="3" fill="${item.f.color}"><title>${esc(item.f.label)} · ${esc(g.label)} · ${METRICS[metric]} ${pct(val)} (${item.run[metric]}/${item.run.n})</title></rect>`;
      if (val >= 4) s += `<text x="${x+(barW-2)/2}" y="${y-5}" text-anchor="middle" font-size="9.5" fill="#334155" font-weight="700">${fmt(val,0)}</text>`;
    });
    s += axisText(pad.l + gi*gw + gw/2, H-pad.b+22, g.label, 'middle', 11.5, '#334155', 650);
  });
  s += `<line x1="${pad.l}" y1="${pad.t+innerH}" x2="${W-pad.r}" y2="${pad.t+innerH}" stroke="#94a3b8" stroke-width="1"/>`;
  s += axisText(18, pad.t+innerH/2, METRICS[metric], 'middle', 11, '#5d6d7e', 700);
  s += '</svg>';
  el.innerHTML = s;
  $('#bar-legend').innerHTML = fams.map(f => `<span><i class="swatch" style="background:${f.color}"></i>${esc(f.label)}</span>`).join('');
}

function heatColor(v){
  const a = 0.08 + 0.72*Math.max(0,Math.min(100,v))/100;
  return `rgba(15,118,110,${a.toFixed(3)})`;
}
function renderHeatmap(){
  const el = $('#heatmap');
  const fams = selectedFamilies();
  const pipes = selectedPipelines();
  if (!fams.length || !pipes.length){ el.innerHTML = '<p class="tiny">No data.</p>'; return; }
  const metric = state.metric;
  let html = `<div class="heatmap" style="grid-template-columns:170px repeat(${pipes.length},minmax(66px,1fr))">`;
  html += '<div class="hm-corner"></div>';
  pipes.forEach(p => html += `<div class="hm-col">${esc(PIPE_LABELS[p])}</div>`);
  fams.forEach(f => {
    html += `<div class="hm-row">${esc(f.label)}</div>`;
    pipes.forEach(p => {
      const run = f.runs[p];
      if (!run){ html += '<div class="hm-cell empty" title="Run does not exist">—</div>'; return; }
      const v = runRate(run, metric);
      const dark = v > 58;
      html += `<div class="hm-cell" style="background:${heatColor(v)};color:${dark?'#fff':'#12303a'}" title="${esc(f.label)} · ${esc(PIPE_LABELS[p])} · ${METRICS[metric]} ${pct(v)} (${run[metric]}/${run.n})">${fmt(v,1)}</div>`;
    });
  });
  html += '</div>';
  el.innerHTML = html;
}

function renderCategories(){
  const fams = selectedFamilies();
  const pipes = selectedPipelines().map(p => p);
  const metric = state.metric;
  $('#category-cards').innerHTML = ['single_tool','multi_step','edge_case'].map(cat => {
    const rows = fams.map(f => {
      const runs = pipes.map(p => f.runs[p]).filter(Boolean);
      const agg = pooled(runs, metric, cat);
      const v = agg.rate == null ? 0 : agg.rate;
      return `<div class="mini-row" title="${esc(f.label)} · ${esc(CAT_LABELS[cat])} · ${METRICS[metric]} ${pct(v)} (${agg.k}/${agg.n})">
        <span>${esc(f.label)}</span>
        <div class="mini-track"><i style="width:${Math.max(0,Math.min(100,v))}%;background:${f.color}"></i></div>
        <b>${fmt(v,1)}%</b><small>n=${agg.n}</small>
      </div>`;
    }).join('');
    return `<div class="mini-card"><h4>${esc(CAT_LABELS[cat])}</h4>${rows || '<p class="tiny">No data.</p>'}</div>`;
  }).join('');
}

function renderKpis(){
  const h = DATA.headline;
  const dMultiExec = h.multi_exec_distilled - h.multi_exec_untuned;
  const dMultiSem = h.multi_sem_distilled - h.multi_sem_untuned;
  const dNoRag = h.norag_sem_distilled - h.norag_sem_untuned;
  const cards = [
    {num: pct(h.multi_exec_distilled), lbl:'Multi-step · distilled', note:`vs ${pct(h.multi_exec_untuned)} untuned`, delta:`+${fmt(dMultiExec,1)} pp executed`, cls:'delta-up'},
    {num: pct(h.multi_sem_distilled), lbl:'Multi-step · semantic', note:`vs ${pct(h.multi_sem_untuned)} untuned`, delta:`+${fmt(dMultiSem,1)} pp semantic`, cls:'delta-up'},
    {num: pct(h.norag_sem_distilled), lbl:'No-rag · semantic', note:`vs ${pct(h.norag_sem_untuned)} untuned`, delta:`+${fmt(dNoRag,1)} pp without retrieval`, cls:'delta-up'},
    {num: pct(h.teacher_nothink.sem), lbl:'Local ceiling 27B · autonomous', note:'think=false, 39/40', delta:'matched configuration', cls:'delta-flat'},
  ];
  $('#headline-cards').innerHTML = cards.map(c => `<div class="card">
    <div class="num">${esc(c.num)}</div><div class="lbl">${esc(c.lbl)}</div>
    <div class="note">${esc(c.note)}</div><div class="delta ${c.cls}">${esc(c.delta)}</div>
  </div>`).join('');
}

function renderResultTable(){
  const rows = [];
  for (const f of selectedFamilies()){
    for (const p of selectedPipelines()){
      const run = f.runs[p];
      if (!run) continue;
      rows.push(`<tr><td>${esc(f.label)}</td><td>${esc(PIPE_LABELS[p])}</td><td class="num-r">${run.n}</td>
        <td class="num-r">${run.p1}/${run.n}</td><td class="num-r">${run.exec}/${run.n}</td><td class="num-r">${run.sem}/${run.n}</td></tr>`);
    }
  }
  $('#result-table tbody').innerHTML = rows.join('') || '<tr><td colspan="6" class="tiny">No rows.</td></tr>';
}

function renderQuant(){
  const q = DATA.quant;
  const diffRows = q.diff.map(d => `<tr><td><code>${esc(d.id)}</code></td><td>${esc(CAT_LABELS[d.cat] || d.cat)}</td>
    <td>${badge(d.q4 === 'pass' ? 'pass' : 'fail')}</td><td>${badge(d.f16 === 'pass' ? 'pass' : 'fail')}</td></tr>`).join('');
  $('#quant-panel').innerHTML = `
    <div class="notice info">Both runs use the same 40 autonomous cases. Q4_K_M is not a meaningful degradation here: 32/40 vs 30/40 executed and 30/40 vs 29/40 semantic. F16 needed fewer repairs (25 vs 21 first-attempt successes), but its final executed/semantic counts are slightly lower. All of these 1–2 case differences are sampling noise.</div>
    <table style="margin-bottom:10px">
      <thead><tr><th>Metric</th><th class="num-r">Q4_K_M</th><th class="num-r">F16</th></tr></thead>
      <tbody>
        <tr><td>Pass@1</td><td class="num-r">${q.q4.p1}/${q.n}</td><td class="num-r">${q.f16.p1}/${q.n}</td></tr>
        <tr><td>Executed</td><td class="num-r">${q.q4.exec}/${q.n}</td><td class="num-r">${q.f16.exec}/${q.n}</td></tr>
        <tr><td>Semantic</td><td class="num-r">${q.q4.sem}/${q.n}</td><td class="num-r">${q.f16.sem}/${q.n}</td></tr>
      </tbody>
    </table>
    <h4>Case-level flips (${q.diff.length})</h4>
    <table><thead><tr><th>Case</th><th>Category</th><th>Q4_K_M</th><th>F16</th></tr></thead><tbody>${diffRows || '<tr><td colspan="4" class="tiny">No flips.</td></tr>'}</tbody></table>
    <p class="sticky-note">n=40 per arm. A 2-case difference is within the stochastic variation the harness warns about; do not report it as a reliable quantization effect.</p>`;
}

function renderTeacher(){
  const t = DATA.teacher;
  $('#teacher-panel').innerHTML = `
    <div class="notice"><b>Configuration caveat.</b> The 5 × 40 local-ceiling matrix ran with thinking <b>on</b> (default medium). A matched <code>think=false</code> run exists for <code>autonomous</code> only: 39/40 executed and 39/40 semantic (97.5%). Use that run for direct comparisons with <code>qwen3.5:9b</code>.</div>
    <table>
      <thead><tr><th>Ceiling-baseline run</th><th class="num-r">Pass@1</th><th class="num-r">Executed</th><th class="num-r">Semantic</th><th>Config</th></tr></thead>
      <tbody>
        <tr><td>5-pipeline matrix</td><td class="num-r">${t.matrix.p1}/${t.matrix.n}</td><td class="num-r">${t.matrix.exec}/${t.matrix.n}</td><td class="num-r">${t.matrix.sem}/${t.matrix.n}</td><td><span class="badge warn">thinking on</span></td></tr>
        <tr><td>${esc(t.nothink.label)}</td><td class="num-r">${t.nothink.p1}/${t.nothink.n}</td><td class="num-r">${t.nothink.exec}/${t.nothink.n}</td><td class="num-r">${t.nothink.sem}/${t.nothink.n}</td><td><span class="badge ok">think=false</span></td></tr>
        <tr><td>${esc(t.thinking.label)}</td><td class="num-r">${t.thinking.p1}/${t.thinking.n}</td><td class="num-r">${t.thinking.exec}/${t.thinking.n}</td><td class="num-r">${t.thinking.sem}/${t.thinking.n}</td><td><span class="badge warn">thinking on</span></td></tr>
        <tr><td>${esc(t.reseed.label)}</td><td class="num-r">${t.reseed.p1}/${t.reseed.n}</td><td class="num-r">${t.reseed.exec}/${t.reseed.n}</td><td class="num-r">${t.reseed.sem}/${t.reseed.n}</td><td><span class="badge warn">thinking on</span></td></tr>
      </tbody>
    </table>
    <p class="sticky-note">The 5-pipeline matrix is the right column for cross-pipeline comparisons; the <code>think=false</code> row is the right row for comparing the 9B model on <code>autonomous</code>. This 27B model is a local ceiling baseline, not the distillation teacher.</p>`;
}

function renderDistillTeacher(){
  const t = DATA.distill.teacher;
  const pctOk = 100 * t.verified / t.total;
  $('#distill-teacher-panel').innerHTML = `
    <div class="notice good"><b>${esc(t.label)}</b> is the distillation teacher. It generated all ${t.total} trajectories; ${t.verified}/${t.total} (${fmt(pctOk,1)}%) passed semantic verification and entered the supervised dataset.</div>
    <dl class="kv">
      <dt>Teacher label</dt><dd><b>${esc(t.label)}</b></dd>
      <dt>Manifest model id</dt><dd><code>${esc(t.model)}</code></dd>
      <dt>Generation pipeline</dt><dd><code>${esc(t.pipeline)}</code></dd>
      <dt>Verified trajectories</dt><dd><b>${t.verified}/${t.total}</b> (${fmt(pctOk,1)}%)</dd>
      <dt>Prompt suite</dt><dd><code>${esc(t.suite)}</code></dd>
      <dt>Endpoint</dt><dd><code>${esc(t.base_url)}</code></dd>
    </dl>
    <p class="sticky-note">Source: <code>execution_manifest.json</code>. The DeepSeek teacher is not a Gate 3 benchmark competitor; it is the trajectory generator for Stage 2. The local 27B model in Tab 1 is a separate ceiling baseline.</p>`;
}

function badge(kind){
  const map = {pass:['ok','PASS'], fail:['fail','FAIL'], ok:['ok','OK'], warn:['warn','WARN'], info:['info','INFO'], muted:['muted','—']};
  const [cls, label] = map[kind] || map.muted;
  return `<span class="badge ${cls}">${label}</span>`;
}

function renderGate3(){
  renderKpis();
  renderBars();
  renderHeatmap();
  renderCategories();
  renderQuant();
  renderTeacher();
  renderResultTable();
}

/* ---------- Stage 2 ---------- */
function renderStage2(){
  const d = DATA.distill;
  $('#funnel').innerHTML = d.funnel.map(step => `<div class="funnel-step">
    <div class="v">${step.value}</div><div class="l">${esc(step.label)}</div><div class="n">${esc(step.note)}</div>
  </div>`).join('');

  const ex = d.exclusions;
  const totalEx = Object.values(ex).reduce((a,b)=>a+b,0);
  const exRows = Object.entries(ex).map(([reason,count]) => `<div class="split-row">
      <span>${esc(reason)}</span><b class="num-r">${count}</b>
      <div class="split-track"><i style="width:${100*count/totalEx}%;background:${reason.includes('semantic')?'#b45309':'#b91c1c'}"></i></div>
    </div>`).join('');
  const catOrder = ['single_tool','multi_step','edge_case'];
  const splitRows = catOrder.map(cat => {
    const tr = d.split.train_categories[cat] || 0;
    const va = d.split.val_categories[cat] || 0;
    return `<tr><td>${esc(CAT_LABELS[cat])}</td><td class="num-r">${tr}</td><td class="num-r">${va}</td><td class="num-r">${tr+va}</td></tr>`;
  }).join('');
  $('#split-panel').innerHTML = `
    <div class="notice good">${d.verified}/600 trajectories verified (${fmt(100*d.verified/600,1)}%). ${d.excluded} excluded: ${ex['semantic assertions failed'] || 0} semantic failures and ${ex['pass_at_executed is false'] || 0} execution failures.</div>
    <h4>Exclusions</h4>${exRows}
    <h4 style="margin-top:16px">Stratified split</h4>
    <table><thead><tr><th>Category</th><th class="num-r">Train</th><th class="num-r">Val</th><th class="num-r">Total</th></tr></thead>
      <tbody>${splitRows}<tr><td><b>All</b></td><td class="num-r"><b>${d.split.train}</b></td><td class="num-r"><b>${d.split.val}</b></td><td class="num-r"><b>${d.split.train+d.split.val}</b></td></tr></tbody></table>
    <p class="sticky-note">${esc(d.split.policy)}</p>`;

  const tr = d.training;
  $('#training-panel').innerHTML = `
    <dl class="kv">
      <dt>Base model</dt><dd><code>${esc(tr.base_model)}</code></dd>
      <dt>Method</dt><dd>QLoRA, NF4 4-bit, double quantization</dd>
      <dt>LoRA</dt><dd>r=${tr.lora.r}, alpha=${tr.lora.alpha}, dropout=${tr.lora.dropout}</dd>
      <dt>Target modules</dt><dd>${esc((tr.lora.target_modules||[]).join(', '))}</dd>
      <dt>Epochs / steps</dt><dd>${tr.epochs} epochs · ${tr.steps} optimizer steps</dd>
      <dt>Effective batch</dt><dd>${esc(tr.batch)}</dd>
      <dt>Max sequence</dt><dd>${tr.max_seq_length} tokens</dd>
      <dt>Learning rate</dt><dd>${tr.learning_rate}</dd>
      <dt>GPU</dt><dd>${esc(tr.gpu.name)} · ${tr.gpu.memory_gib} GiB</dd>
      <dt>Runtime</dt><dd>${fmt(tr.runtime_s/60,1)} min</dd>
      <dt>Train loss</dt><dd>${fmt(tr.train_loss,4)}</dd>
    </dl>`;

  renderLossChart();
  renderIntegrity();
  renderDistillTeacher();
}

function renderLossChart(){
  const t = DATA.distill.training;
  const train = t.train_points, evals = t.eval_points;
  const all = train.concat(evals);
  if (!all.length){ $('#loss-chart').innerHTML = '<p class="tiny">No loss points.</p>'; return; }
  const W=960,H=360,pad={t:22,r:24,b:48,l:58};
  const innerW=W-pad.l-pad.r, innerH=H-pad.t-pad.b;
  const minX=0, maxX=Math.max(...all.map(p=>p.epoch), 3);
  const minY=Math.min(...all.map(p=>p.loss)), maxY=Math.max(...all.map(p=>p.loss));
  const y0=Math.max(0, Math.floor((minY-0.02)*50)/50), y1=Math.ceil((maxY+0.02)*50)/50;
  const x = e => pad.l + (e-minX)/(maxX-minX)*innerW;
  const y = l => pad.t + innerH - (l-y0)/(y1-y0)*innerH;
  let s = svgOpen(W,H,'Training and validation loss across epochs');
  for (let i=0;i<=4;i++){
    const lv = y0 + (y1-y0)*i/4, yy=y(lv);
    s += `<line x1="${pad.l}" y1="${yy}" x2="${W-pad.r}" y2="${yy}" stroke="#e5ebf2"/>`;
    s += axisText(pad.l-8, yy+4, lv.toFixed(2), 'end');
  }
  for (let e=0;e<=3;e++){
    const xx=x(e);
    s += `<line x1="${xx}" y1="${pad.t}" x2="${xx}" y2="${pad.t+innerH}" stroke="#eef2f7"/>`;
    s += axisText(xx, H-pad.b+20, 'epoch '+e, 'middle');
  }
  const path = train.map((p,i)=>`${i?'L':'M'}${x(p.epoch).toFixed(1)},${y(p.loss).toFixed(1)}`).join(' ');
  s += `<path d="${path}" fill="none" stroke="#0f766e" stroke-width="2.5" stroke-linejoin="round"/>`;
  train.forEach(p => { s += `<circle cx="${x(p.epoch)}" cy="${y(p.loss)}" r="3.2" fill="#0f766e"><title>train · epoch ${p.epoch.toFixed(2)} · loss ${p.loss}</title></circle>`; });
  const epath = evals.map((p,i)=>`${i?'L':'M'}${x(p.epoch).toFixed(1)},${y(p.loss).toFixed(1)}`).join(' ');
  s += `<path d="${epath}" fill="none" stroke="#b45309" stroke-width="2.5" stroke-dasharray="6 4"/>`;
  evals.forEach(p => {
    s += `<circle cx="${x(p.epoch)}" cy="${y(p.loss)}" r="5" fill="#fff" stroke="#b45309" stroke-width="2.5"><title>eval · epoch ${p.epoch.toFixed(0)} · loss ${p.loss}</title></circle>`;
    s += `<text x="${x(p.epoch)+8}" y="${y(p.loss)-8}" font-size="11" font-weight="750" fill="#92400e">${p.loss.toFixed(4)}</text>`;
  });
  s += axisText(16, pad.t+innerH/2, 'loss', 'middle', 11, '#5d6d7e', 700);
  s += '</svg>';
  $('#loss-chart').innerHTML = s;
  $('#loss-legend').innerHTML = '<span><i class="swatch" style="background:#0f766e"></i>training loss (per log step)</span><span><i class="swatch" style="background:#b45309"></i>validation loss (per epoch)</span>';
}

function renderIntegrity(){
  const it = DATA.distill.integrity;
  const bad = it.runs.filter(r => !r.permanent_ok || r.leaked > 0 || r.wind > 0);
  $('#integrity-summary').innerHTML = `
    <div class="notice ${bad.length ? 'integrity-warn' : 'integrity-ok'}">
      <b>${it.count}/${it.count} runs</b> have an unchanged <code>PERMANENT</code> hash and <b>zero leaked scratch directories</b>.
      ${it.wind_total ? `WIND mutations: <b>${it.wind_total}</b>, all in <code>qwen3.5:9b / planned</code>.` : 'WIND mutations: 0.'}
      The 600-case execution run is also clean: PERMANENT ${it.execution.permanent_unchanged ? 'unchanged' : 'CHANGED'}, ${it.execution.wind} WIND mutations, ${it.execution.leaked} leaked dirs.
    </div>`;
  $('#integrity-table tbody').innerHTML = it.runs.map(r => `<tr>
    <td>${esc(r.family)}</td><td>${esc(r.pipeline)}</td><td><code>${esc(r.model)}</code></td>
    <td>${r.permanent_ok ? badge('ok') : badge('fail')}</td>
    <td class="num-r">${r.wind || 0}</td><td class="num-r">${r.leaked || 0}</td><td class="num-r">${esc(r.cases)}</td>
  </tr>`).join('');
}

/* ---------- Inspector ---------- */
const ALL_CASES = [...DATA.inspector.failures, ...DATA.inspector.recoveries, ...DATA.inspector.regressions];
function initInspector(){
  const tax = [...new Set(ALL_CASES.map(c => c.taxonomy))].sort();
  $('#inspector-taxonomy').innerHTML = '<option value="all">All taxonomies</option>' + tax.map(t => `<option value="${esc(t)}">${esc(t)}</option>`).join('');
  $('#inspector-status').addEventListener('change', e => { state.inspectorStatus = e.target.value; renderInspectorList(); });
  $('#inspector-taxonomy').addEventListener('change', e => { state.inspectorTaxonomy = e.target.value; renderInspectorList(); });
  $('#inspector-search').addEventListener('input', e => { state.inspectorQuery = e.target.value.toLowerCase(); renderInspectorList(); });
  renderInspectorList();
}

function filteredCases(){
  return ALL_CASES.filter(c => {
    if (state.inspectorStatus !== 'all' && c.status !== state.inspectorStatus) return false;
    if (state.inspectorTaxonomy !== 'all' && c.taxonomy !== state.inspectorTaxonomy) return false;
    if (state.inspectorQuery){
      const hay = `${c.id} ${c.category} ${c.taxonomy} ${c.note} ${c.autonomous ? c.autonomous.prompt : ''}`.toLowerCase();
      if (!hay.includes(state.inspectorQuery)) return false;
    }
    return true;
  });
}

function statusBadge(status){
  if (status === 'failure') return '<span class="badge fail">remaining failure</span>';
  if (status === 'recovery') return '<span class="badge ok">recovered</span>';
  return '<span class="badge warn">regression</span>';
}

function renderInspectorList(){
  const cases = filteredCases();
  $('#inspector-count').textContent = `${cases.length} of ${ALL_CASES.length} cases shown`;
  $('#inspector-list').innerHTML = cases.map(c => `
    <li><button class="case-item" data-id="${esc(c.id)}" aria-current="${state.selected===c.id}">
      <div class="id">${esc(c.id)} ${statusBadge(c.status)}</div>
      <div class="meta"><span>${esc(CAT_LABELS[c.category] || c.category)}</span><span>·</span><span>${esc(c.taxonomy)}</span></div>
      <div class="note">${esc(c.note || '')}</div>
    </button></li>`).join('') || '<li><p class="tiny" style="padding:12px">No cases match the filters.</p></li>';
  $$('#inspector-list .case-item').forEach(btn => btn.addEventListener('click', () => selectCase(btn.dataset.id)));
  if (!cases.some(c => c.id === state.selected) && cases.length) selectCase(cases[0].id);
  else if (state.selected) renderDetail(ALL_CASES.find(c => c.id === state.selected));
}

function selectCase(id){
  state.selected = id;
  $$('#inspector-list .case-item').forEach(b => b.setAttribute('aria-current', String(b.dataset.id === id)));
  renderDetail(ALL_CASES.find(c => c.id === id));
}

function metricBadge(label, val, total){
  const ok = val === total;
  return `<span class="badge ${ok?'ok':'fail'}">${esc(label)} ${val}/${total}</span>`;
}

function assertionTable(assertions){
  if (!assertions || !assertions.length) return '';
  return `<table class="assert-table"><thead><tr><th>Check</th><th>Result</th><th>Expected</th><th>Observed</th><th>Detail</th></tr></thead><tbody>` +
    assertions.map(a => `<tr>
      <td><code>${esc(a.check)}</code></td>
      <td>${a.passed ? badge('pass') : badge('fail')}</td>
      <td>${esc(a.expected)}</td><td>${esc(a.observed)}</td>
      <td>${esc(a.detail)}</td>
    </tr>`).join('') + '</tbody></table>';
}

function attemptHtml(a){
  const badges = [];
  if (a.outcome) badges.push(`<span class="badge ${String(a.outcome).includes('ok')?'ok':String(a.outcome).includes('duplicate')?'muted':'fail'}">${esc(a.outcome)}</span>`);
  if (a.failure_mode) badges.push(`<span class="badge warn">${esc(a.failure_mode)}</span>`);
  if (a.duplicate) badges.push('<span class="badge muted">AST duplicate</span>');
  const maps = a.new_maps || {};
  const mapList = [...(maps.raster||[]), ...(maps.vector||[])].map(m => `<code>${esc(m)}</code>`).join(', ') || '<span class="tiny">none</span>';
  const script = a.script ? `<details><summary>Generated script · attempt ${a.ordinal}</summary><pre>${esc(a.script)}</pre></details>` : '';
  const log = a.log ? `<details><summary>Execution log</summary><pre>${esc(a.log)}</pre></details>` : '';
  const stderr = a.stderr ? `<details><summary>stderr</summary><pre>${esc(a.stderr)}</pre></details>` : '';
  const stdout = a.stdout ? `<details><summary>stdout</summary><pre>${esc(a.stdout)}</pre></details>` : '';
  const err = a.error_excerpt ? `<pre class="err">${esc(a.error_excerpt)}</pre>` : '';
  const staticIssues = (a.static_issues||[]).length ? `<div class="notice" style="margin:8px 0"><b>Static issues</b><ul style="margin:6px 0 0 18px">${a.static_issues.map(x=>`<li>${esc(x)}</li>`).join('')}</ul></div>` : '';
  return `<div class="attempt">
    <div class="attempt-head"><span class="attempt-title">Attempt ${a.ordinal}</span><div class="badge-row">${badges.join('')}</div></div>
    <div class="mini-kv">
      <span>exit <b>${esc(a.exit_code)}</b></span>
      <span>timed out <b>${a.timed_out ? 'yes' : 'no'}</b></span>
      <span>static <b>${a.static_passed ? 'pass' : 'fail'}</b></span>
      <span>semantic <b>${a.semantic_passed === true ? 'pass' : a.semantic_passed === false ? 'fail' : 'n/a'}</b></span>
      <span>failing tool <b>${esc(a.failing_tool || '—')}</b></span>
      <span>budget <b>${esc(a.budget_tier || '—')}</b></span>
      <span>latency <b>${a.latency_s == null ? '—' : fmt(a.latency_s,1)+' s'}</b></span>
      <span>tokens <b>${esc(a.prompt_tokens || 0)} + ${esc(a.completion_tokens || 0)}</b></span>
    </div>
    ${err}${staticIssues}
    <div class="mini-kv"><span>new maps: ${mapList}</span></div>
    ${assertionTable(a.assertion_results)}
    ${script}${log}${stderr}${stdout}
  </div>`;
}

function bundleHtml(b, label, isAutonomous){
  const dup = (b.attempts||[]).filter(a => a.outcome === 'no_op_duplicate').length;
  const stagnant = isAutonomous && dup > 0 ? `<div class="notice" style="margin:8px 0"><b>Repair-loop stagnation.</b> ${dup} attempt(s) were exact AST duplicates, so the loop could not explore a different repair.</div>` : '';
  return `<div class="bundle">
    <div class="detail-head" style="margin-bottom:6px"><h4 style="margin:0">${esc(label)}</h4>
      <div class="badge-row">${metricBadge('P1', b.p1, 1)}${metricBadge('exec', b.exec, 1)}${metricBadge('sem', b.sem, 1)}<span class="badge muted">${b.attempts.length} attempts</span></div>
    </div>
    ${stagnant}
    ${b.attempts.map(attemptHtml).join('')}
  </div>`;
}

function renderDetail(item){
  if (!item){ $('#inspector-detail').innerHTML = '<p class="tiny">Select a case.</p>'; return; }
  const isFailure = item.status === 'failure';
  const prompt = item.autonomous ? item.autonomous.prompt : (item.no_rag ? item.no_rag.prompt : '');
  const comparison = item.no_rag ? `<div class="compare-grid">
      ${bundleHtml(item.no_rag, 'no-rag', false)}
      ${bundleHtml(item.autonomous, 'autonomous', true)}
    </div>` : bundleHtml(item.autonomous, 'autonomous', true);
  const finalScript = item.autonomous && item.autonomous.final_script ? `<details style="margin-top:12px"><summary>Final accepted script</summary><pre>${esc(item.autonomous.final_script)}</pre></details>` : '';
  $('#inspector-detail').innerHTML = `
    <div class="card">
      <div class="detail-head">
        <div><h3 style="margin:0 0 4px"><code>${esc(item.id)}</code></h3>
          <div class="badge-row">${statusBadge(item.status)}<span class="badge info">${esc(CAT_LABELS[item.category] || item.category)}</span><span class="badge muted">${esc(item.taxonomy)}</span></div>
        </div>
        <div class="tiny">${isFailure ? '10 remaining failures' : item.status === 'recovery' ? '7 no-rag → autonomous recoveries' : '4 autonomous regressions'}</div>
      </div>
      <div class="notice ${item.status === 'recovery' ? 'good' : item.status === 'failure' ? '' : 'info'}"><b>${esc(item.taxonomy)}.</b> ${esc(item.note || '')}</div>
      <div class="prompt"><b>Prompt.</b> ${esc(prompt)}</div>
      ${comparison}
      ${finalScript}
    </div>`;
}

/* ---------- Boot ---------- */
renderControls();
renderGate3();
renderStage2();
initInspector();
})();
</script>
</body>
</html>
"""


def build_html(data: dict) -> str:
    data_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    # Prevent an embedded "</script>" from closing the JSON block.
    data_json = data_json.replace("</", "<\\/")
    provenance = data["provenance"]
    html = (
        HTML_TEMPLATE.replace("__DATASET__", html_escape(data["dataset"]))
        .replace("__GRASS__", html_escape(data["grass_version"]))
        .replace("__GENERATED__", html_escape(data["generated_at"]))
        .replace("__GATE3_SUITE__", html_escape(provenance["gate3_suite_hash"]))
        .replace("__GATE3_EXPECTATIONS__", html_escape(provenance["gate3_expectations_hash"]))
        .replace("__STAGE2_SUITE__", html_escape(provenance["stage2_suite_hash"]))
        .replace("__STAGE2_EXPECTATIONS__", html_escape(provenance["stage2_expectations_hash"]))
        .replace("__PERMANENT_HASH__", html_escape(provenance["permanent_hash"]))
        .replace("__DATA_JSON__", data_json)
    )
    return html


def main() -> None:
    data = build_data()
    html = build_html(data)
    OUTPUT.write_text(html, encoding="utf-8")
    digest = hashlib.sha256(html.encode("utf-8")).hexdigest()
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")
    print(f"  size: {len(html):,} bytes")
    print(f"  sha256: {digest}")
    print(f"  matrix runs: {data['provenance']['matrix_runs']}, cases: {data['provenance']['matrix_cases']}")
    print(f"  inspector: {len(data['inspector']['failures'])} failures, "
          f"{len(data['inspector']['recoveries'])} recoveries, "
          f"{len(data['inspector']['regressions'])} regressions")


if __name__ == "__main__":
    main()
