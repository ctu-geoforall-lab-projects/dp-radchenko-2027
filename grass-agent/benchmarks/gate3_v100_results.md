# Gate 3 — V100 40-case matrix (3 models × 5 pipelines)

- Host: `lincalc-04.fsv.cvut.cz`, Tesla V100-PCIE-32GB
- Commit: `804a04e` (main)
- Suite: `benchmark_prompts_40.json` sha256 `fd502f40…`
- Expectations: `benchmark_expectations_40.json` sha256 `9d4de37b…`
- Settings: `--num-ctx 16384 --timeout 180 --doc-sections all`, 40 cases, 3 attempt tiers
- Runtime: image `grass-agent-tests:latest` (GRASS 8.5.0), ollama on GPU

**Metrics**: Pass@1 = first attempt executes AND creates ≥1 map (no repair). Pass@Executed = any attempt executes and creates maps. Pass@Semantic = declared assertions hold.

> The `Pass@1` row printed inside each `gate3_report.md` (11/40 = 27.5%) is a **frozen historical Gate 2 constant** (`GATE2_PASS_AT_1 = 0.275` in `grass_agent/reporting.py`), not a measurement of these runs. The Pass@1 values below are recomputed from `case_result.json` first attempts.

## `qwen2.5-coder:32b`

| Pipeline | Pass@1 | Pass@Executed | Pass@Semantic | Elapsed | PERMANENT | WIND | Leaked |
|---|---|---|---|---|---|---|---|
| no-rag | 17/40 = 42.5% | 28/40 = 70.0% | 25/40 = 62.5% | 14m35s | OK | 0 | 0 |
| manual-kb | 23/40 = 57.5% | 33/40 = 82.5% | 28/40 = 70.0% | 24m34s | OK | 0 | 0 |
| planned | 26/40 = 65.0% | 33/40 = 82.5% | 28/40 = 70.0% | 21m44s | OK | 0 | 0 |
| autonomous | 13/40 = 32.5% | 36/40 = 90.0% | 32/40 = 80.0% | 22m08s | OK | 0 | 0 |
| seeded-autonomous | 26/40 = 65.0% | 33/40 = 82.5% | 29/40 = 72.5% | 23m48s | OK | 0 | 0 |

## `qwen2.5-coder:7b`

| Pipeline | Pass@1 | Pass@Executed | Pass@Semantic | Elapsed | PERMANENT | WIND | Leaked |
|---|---|---|---|---|---|---|---|
| no-rag | 7/40 = 17.5% | 8/40 = 20.0% | 7/40 = 17.5% | 6m04s | OK | 0 | 0 |
| manual-kb | 23/40 = 57.5% | 25/40 = 62.5% | 21/40 = 52.5% | 7m03s | OK | 0 | 0 |
| planned | 17/40 = 42.5% | 24/40 = 60.0% | 16/40 = 40.0% | 15m12s | OK | 0 | 0 |
| autonomous | 9/40 = 22.5% | 18/40 = 45.0% | 14/40 = 35.0% | 9m34s | OK | 0 | 0 |
| seeded-autonomous | 16/40 = 40.0% | 25/40 = 62.5% | 20/40 = 50.0% | 13m55s | OK | 0 | 0 |

## `qwen2.5-coder:14b`

| Pipeline | Pass@1 | Pass@Executed | Pass@Semantic | Elapsed | PERMANENT | WIND | Leaked |
|---|---|---|---|---|---|---|---|
| no-rag | 14/40 = 35.0% | 21/40 = 52.5% | 18/40 = 45.0% | 10m13s | OK | 0 | 0 |
| manual-kb | 23/40 = 57.5% | 33/40 = 82.5% | 30/40 = 75.0% | 15m30s | OK | 0 | 0 |
| planned | 21/40 = 52.5% | 35/40 = 87.5% | 28/40 = 70.0% | 18m10s | OK | 1 | 0 |
| autonomous | 10/40 = 25.0% | 28/40 = 70.0% | 23/40 = 57.5% | 16m16s | OK | 0 | 0 |
| seeded-autonomous | 23/40 = 57.5% | 31/40 = 77.5% | 25/40 = 62.5% | 19m41s | OK | 0 | 0 |

## ±EXAMPLES ablation (`manual-kb`)

| Model | Doc sections | Pass@1 | Pass@Executed | Pass@Semantic | Elapsed |
|---|---|---|---|---|---|
| 32b | schema,description,notes,examples | 23/40 | 33/40 = 82.5% | 28/40 = 70.0% | 24m34s |
| 32b | schema,description,notes | 27/40 | 36/40 = 90.0% | 30/40 = 75.0% | 20m11s |
| 7b | schema,description,notes,examples | 23/40 | 25/40 = 62.5% | 21/40 = 52.5% | 7m03s |
| 7b | schema,description,notes | 16/40 | 26/40 = 65.0% | 19/40 = 47.5% | 11m04s |

Differences of 1–3 cases are inside sampling noise (unseeded decoding); the harness's own report states this caveat.

## Integrity

- `PERMANENT` content hash `7ee9b49d1126…` unchanged after **all 17 runs** (17/17).
- WIND mutations: **1** of 680 episodes — `bench_tc_24`, `14b`/`planned`, static-repair tier; the repaired script left the session region changed. Scratch mapset only; `PERMANENT` unaffected.
- Leaked scratch dirs: **0** across all runs.
- Episodes completed: **680/680**; no run aborted.
- Total GPU wall clock: 269m42s (≈4h30m).

