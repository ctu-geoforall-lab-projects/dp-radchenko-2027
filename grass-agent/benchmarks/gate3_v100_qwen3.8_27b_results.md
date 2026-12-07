# Gate 3 — V100 40-case matrix, `qwen3.8:27b`

- Host: `lincalc-04.fsv.cvut.cz`, Tesla V100-PCIE-32GB
- Date: 2026-12-02
- Commit: `804a04e` (main)
- Model: `qwen3.8:27b`, id `aaee06c39dcf`, Q4_K_M, 27.3B params, 21.5 GB resident
- Suite: `benchmark_prompts_40.json` sha256 `fd502f40…`
- Expectations: `benchmark_expectations_40.json` sha256 `9d4de37b…`
- Settings: `--num-ctx 16384 --timeout 180 --doc-sections all`, 40 cases, 3 attempt tiers
- Runtime: `grass-agent-tests:latest` (GRASS 8.5.0), Ollama 0.40.16 on GPU

**Metrics**: Pass@1 = first attempt executes AND creates ≥1 map (no repair). Pass@Executed = any attempt executes and creates maps. Pass@Semantic = declared assertions hold. Pass@1 here is recomputed from `case_result.json`; the `Pass@1` line inside `gate3_report.md` is the frozen historical Gate 2 constant (27.5%), not a measurement.

| Pipeline | Pass@1 | Pass@Executed | Pass@Semantic | Elapsed | PERMANENT | WIND | Leaked |
|---|---|---|---|---|---|---|---|
| no-rag | 16/40 = 40.0% | 35/40 = 87.5% | 26/40 = 65.0% | 22m42s | OK | 0 | 0 |
| manual-kb | 24/40 = 60.0% | 33/40 = 82.5% | 32/40 = 80.0% | 28m54s | OK | 0 | 0 |
| planned | 25/40 = 62.5% | 34/40 = 85.0% | 32/40 = 80.0% | 39m59s | OK | 0 | 0 |
| autonomous | 32/40 = 80.0% | 39/40 = 97.5% | 39/40 = 97.5% | 27m41s | OK | 0 | 0 |
| seeded-autonomous | 30/40 = 75.0% | 36/40 = 90.0% | 36/40 = 90.0% | 36m16s | OK | 0 | 0 |
| **all** | **127/200 = 63.5%** | **177/200 = 88.5%** | **165/200 = 82.5%** | 155m32s | — | — | — |

## Model behaviour notes

- `qwen3.8:27b` advertises a thinking capability with default level `medium`. The harness does not pass `think`, so reasoning was active for every episode. Measured on a trivial JSON prompt: 89 chars of thinking / 28 eval tokens vs 6 tokens with `think=false`. Thinking is not disabled here, to keep settings identical to the Dec 1 matrix.
- Thinking adds latency but no evidence of timeout saturation: every run completed 40/40 cases within `--timeout 180`.

## Integrity

- `PERMANENT` hash `7ee9b49d1126…` unchanged in **5/5 runs**.
- WIND mutations: **0** of 200 episodes.
- Leaked scratch dirs: **0**.
- Episodes completed: **200/200**.

