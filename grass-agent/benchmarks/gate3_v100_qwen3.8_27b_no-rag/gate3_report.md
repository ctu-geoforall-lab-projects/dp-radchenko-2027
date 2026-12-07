# Gate 3 Report — Semantic Validation & Stateful Healing

- **Model**: `qwen3.8:27b`
- **Pipeline**: `no-rag`
- **Context**: `16384` (manual budget `7372` tokens)
- **GRASS**: `8.5.0`
- **Dataset**: `nc_basic_spm_grass7`
- **Suites**: benchmark_prompts_40.json
- **Cases**: 40 completed of 40
- **Static tier**: limit (sum) 80, used 24, remaining 56
- **Runtime tier**: limit (sum) 80, used 21, remaining 59
- **Pilot expectations**: `9d4de37b7e02657aeda6bfa43a0f0884b9b9ad11776d4fb176eab0ddc6d48da4` (reviewed)
- **Resume**: no

## Gate 3 metrics

| Suite | Cases | Pass@Executed | Pass@Semantic | Semantic cases |
|---|---|---|---|---|
| `benchmark_prompts_40.json` | 40 | 35/40 = 87.5% | 26/40 = 65.0% | 40 |
| **Overall** | 40 | 35/40 = 87.5% | 26/40 = 65.0% | 40 |

Execution→semantic gap over the semantic subset: 35/40 = 87.5% − 26/40 = 65.0% = **22.5 pp**.

## Pipeline diagnostics

| Metric | Value |
|---|---|
| Pipeline | `no-rag` |
| Context / manual budget | 16384 / 7372 tokens |
| Manual cards rendered | 0 |
| Manual budget failures | 0 |
| Context overflow events | 0 |
| Plan attempts | 0 |
| Plan repairs | 0 |
| Plan fallbacks | 0 |
| Replans | 0 |
| Shortlist shortfalls | 0 |
| ReAct turns | 0 |
| Tool calls | 0 |
| Duplicate tool calls | 0 |
| Layer inspections | 0 |
| Autonomous fallbacks | 0 |
| Seeded cards (Step 0) | 0 |
| Seeded layers (Step 0) | 0 |
| Tool swaps | 0 |

## Semantic failures

| Case | Output | Check | Expected | Observed | Tolerance | Verdict |
|---|---|---|---|---|---|---|
| bench_tc_07 | bench_boundary_buffer | feature_count | 1 | — | — | ❌ |
| bench_tc_07 | bench_boundary_buffer | geometry_type | area | — | — | ❌ |
| bench_tc_07 | bench_boundary_buffer | required_columns | [cat] | — | — | ❌ |
| bench_tc_08 | bench_viewshed | value_range | [0, 1] | 89.7900390625–180.0 | — | ❌ |
| bench_tc_11 | bench_point_buffers | feature_count | 1 | — | — | ❌ |
| bench_tc_11 | bench_point_buffers | geometry_type | area | — | — | ❌ |
| bench_tc_23 | bench_flow_direction | non_null_count | 1 | — | — | ❌ |
| bench_tc_26 | bench_accumulation | non_null_count | 1 | — | — | ❌ |
| bench_tc_26 | bench_streams_raster | non_null_count | 1 | — | — | ❌ |
| bench_tc_27 | bench_basin | non_null_count | 1 | — | — | ❌ |
| bench_tc_32 | bench_steep_slope | non_null_count | 1 | — | — | ❌ |
| bench_tc_32 | bench_steep_slope | value_range | [0, 90] | — | — | ❌ |
| bench_tc_32 | bench_steep_slope | mean | 3.86452 | — | 5% | ❌ |
| bench_tc_32 | bench_steep | feature_count | 1 | — | — | ❌ |
| bench_tc_32 | bench_steep | geometry_type | area | — | — | ❌ |
| bench_tc_32 | bench_steep | required_columns | [cat] | — | — | ❌ |
| bench_tc_33 | bench_hospitals_raster | non_null_count | 1 | — | — | ❌ |
| bench_tc_33 | bench_distance | non_null_count | 1 | — | — | ❌ |
| bench_tc_33 | bench_distance | value_range | [0, 161506] | — | — | ❌ |
| bench_tc_33 | bench_distance | mean | 40470.5 | — | 5% | ❌ |
| bench_tc_35 | bench_interpolated_elevation | value_range | [0, 500] | 11.491304397583–5293.396484375 | — | ❌ |

| Check | Failures |
|---|---|
| mean | 2 |
| value_range | 4 |
| geometry_type | 3 |
| required_columns | 2 |
| feature_count | 3 |
| non_null_count | 7 |

## Repair budget usage

| Tier | Limit (sum) | Used | Remaining | Cases exhausting tier |
|---|---|---|---|---|
| static | 80 | 24 | 56 | 4 |
| runtime | 80 | 21 | 59 | 7 |

## No-op duplicate detection

| Metric | Value |
|---|---|
| Duplicate candidates detected | 1 |
| Rejected before execution | 1 |
| Accepted duplicates executed | 0 |
| Cases resolved by parameter pivot | 0 |
| No-op attempts recorded | 1 |

## Per-case results

| Case | Tier | Category | Pass@Executed | Pass@Semantic | Attempts | Static used | Runtime used | Duplicates |
|---|---|---|---|---|---|---|---|---|
| `bench_tc_01` | 1 | single_tool | ✅ | ✅ | 2 | 1 | 0 | 0 |
| `bench_tc_02` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `bench_tc_03` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `bench_tc_04` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `bench_tc_05` | 2 | multi_step | ✅ | ✅ | 2 | 1 | 0 | 0 |
| `bench_tc_06` | 2 | multi_step | ✅ | ✅ | 2 | 1 | 0 | 0 |
| `bench_tc_07` | 2 | multi_step | ✅ | ❌ | 3 | 0 | 2 | 0 |
| `bench_tc_08` | 1 | edge_case | ✅ | ❌ | 2 | 1 | 0 | 0 |
| `bench_tc_09` | 1 | edge_case | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `bench_tc_10` | 2 | multi_step | ✅ | ✅ | 3 | 2 | 0 | 0 |
| `bench_tc_11` | 2 | multi_step | ✅ | ❌ | 3 | 1 | 1 | 0 |
| `bench_tc_12` | 1 | single_tool | ✅ | ✅ | 2 | 1 | 0 | 0 |
| `bench_tc_13` | 1 | edge_case | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `bench_tc_14` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `bench_tc_15` | 1 | single_tool | ✅ | ✅ | 3 | 2 | 0 | 0 |
| `bench_tc_16` | 2 | edge_case | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `bench_tc_17` | 1 | single_tool | ✅ | ✅ | 2 | 1 | 0 | 0 |
| `bench_tc_18` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `bench_tc_19` | 1 | edge_case | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `bench_tc_20` | 1 | single_tool | ❌ | ❌ | 4 | 1 | 2 | 0 |
| `bench_tc_21` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `bench_tc_22` | 1 | single_tool | ❌ | ❌ | 3 | 0 | 2 | 0 |
| `bench_tc_23` | 1 | single_tool | ✅ | ❌ | 4 | 1 | 2 | 0 |
| `bench_tc_24` | 1 | edge_case | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `bench_tc_25` | 1 | single_tool | ✅ | ✅ | 3 | 1 | 1 | 0 |
| `bench_tc_26` | 2 | multi_step | ✅ | ❌ | 3 | 1 | 1 | 0 |
| `bench_tc_27` | 2 | multi_step | ✅ | ❌ | 3 | 1 | 1 | 0 |
| `bench_tc_28` | 2 | multi_step | ❌ | ❌ | 3 | 2 | 0 | 0 |
| `bench_tc_29` | 2 | multi_step | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `bench_tc_30` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `bench_tc_31` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `bench_tc_32` | 2 | multi_step | ✅ | ❌ | 3 | 1 | 1 | 0 |
| `bench_tc_33` | 2 | multi_step | ✅ | ❌ | 3 | 1 | 1 | 0 |
| `bench_tc_34` | 2 | multi_step | ❌ | ❌ | 5 | 2 | 2 | 1 |
| `bench_tc_35` | 2 | multi_step | ✅ | ❌ | 3 | 1 | 1 | 0 |
| `bench_tc_36` | 2 | multi_step | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `bench_tc_37` | 1 | single_tool | ❌ | ❌ | 3 | 0 | 2 | 0 |
| `bench_tc_38` | 2 | edge_case | ✅ | ✅ | 3 | 0 | 2 | 0 |
| `bench_tc_39` | 2 | multi_step | ✅ | ✅ | 2 | 1 | 0 | 0 |
| `bench_tc_40` | 2 | multi_step | ✅ | ✅ | 1 | 0 | 0 | 0 |

## Interpretation caveats

- **Semantic pass is not universal correctness.** It means the declared assertions passed, not that the geospatial result is globally correct.
- **Exit status is not correctness.** A script that runs cleanly may still produce the wrong map; Gate 3 separates the two verdicts for that reason.
- **Generation is stochastic.** A one- or two-case difference is within sampling noise and should not be reported as a reliable improvement.
- **Semantic assertions never trigger repair.** A semantic failure is measured and reported; it generates no repair prompt and consumes no tier.
- **Pilot expectations are independent.** Expected values come from human-reviewed reference scripts, never from candidate output.

## Gate 2 historical comparison

| Metric | Value |
|---|---|
| Gate 1 static validity (constitution IV) | 90.0% |
| Gate 2 Pass@1 | 11/40 = 27.5% |
| Gate 2 Pass@Healed | 13/40 = 32.5% |
| Healing gain (absolute) | +5.0 pp |
| Healing gain (relative) | +18.2% |

Gate 1 and Gate 2 are measured by **different harnesses**: Gate 1 asks whether a script parses and matches a schema, Gate 2 whether it executes; Gate 3 asks whether the produced maps satisfy declared assertions. `Pass@Healed` is a Gate 2 executability figure and is not on the same scale as Gate 3 semantics.

## Integrity evidence

| Check | Result |
|---|---|
| Persistent mapset unchanged | ✅ yes |
| Computational region (WIND) unchanged | ✅ yes |
| Leaked scratch directories | 0  |
| Accepted duplicate executions | 0 ✅ |
| Non-evaluated cases excluded from semantic rate | ✅ yes (none) |
| Report regenerated without model/GRASS | ✅ yes (persisted results only) |

- `permanent_hash_before`: `7ee9b49d11264d9497dd28358260dd5a7dccf719f2dbbc9a6c4d2b7fcd56630e`
- `permanent_hash_after`: `7ee9b49d11264d9497dd28358260dd5a7dccf719f2dbbc9a6c4d2b7fcd56630e`
- `pilot_suite_hash`: `fd502f40b9420f081adf99662e7da4c8a59e6a0a77635e2004234dc448af5e51`
- `pilot_expectations_hash`: `9d4de37b7e02657aeda6bfa43a0f0884b9b9ad11776d4fb176eab0ddc6d48da4`

