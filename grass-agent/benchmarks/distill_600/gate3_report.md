# Gate 3 Report — Semantic Validation & Stateful Healing

- **Model**: `deepseek-v4.1-flash`
- **Pipeline**: `seeded-autonomous`
- **Context**: `16384` (manual budget `7372` tokens)
- **GRASS**: `8.5.0`
- **Dataset**: `nc_basic_spm_grass7`
- **Suites**: prompts_600.json
- **Cases**: 40 completed of 40
- **Static tier**: limit (sum) 80, used 0, remaining 80
- **Runtime tier**: limit (sum) 80, used 4, remaining 76
- **Pilot expectations**: `f446a847a6ecff8ede0812383399d3f2b83a978c8bef4f0ff30f75b6b67955f8` (reviewed)
- **Resume**: no

## Gate 3 metrics

| Suite | Cases | Pass@Executed | Pass@Semantic | Semantic cases |
|---|---|---|---|---|
| `prompts_600.json` | 40 | 39/40 = 97.5% | 39/40 = 97.5% | 40 |
| **Overall** | 40 | 39/40 = 97.5% | 39/40 = 97.5% | 40 |

Execution→semantic gap over the semantic subset: 39/40 = 97.5% − 39/40 = 97.5% = **0.0 pp**.

## Pipeline diagnostics

| Metric | Value |
|---|---|
| Pipeline | `seeded-autonomous` |
| Context / manual budget | 16384 / 7372 tokens |
| Manual cards rendered | 40 |
| Manual budget failures | 0 |
| Context overflow events | 0 |
| Plan attempts | 0 |
| Plan repairs | 0 |
| Plan fallbacks | 0 |
| Replans | 0 |
| Shortlist shortfalls | 0 |
| ReAct turns | 40 |
| Tool calls | 40 |
| Duplicate tool calls | 1 |
| Layer inspections | 0 |
| Autonomous fallbacks | 26 |
| Seeded cards (Step 0) | 200 |
| Seeded layers (Step 0) | 58 |
| Tool swaps | 0 |

## Semantic failures

No semantic failures.

## Repair budget usage

| Tier | Limit (sum) | Used | Remaining | Cases exhausting tier |
|---|---|---|---|---|
| static | 80 | 0 | 80 | 0 |
| runtime | 80 | 4 | 76 | 1 |

## No-op duplicate detection

| Metric | Value |
|---|---|
| Duplicate candidates detected | 0 |
| Rejected before execution | 0 |
| Accepted duplicates executed | 0 |
| Cases resolved by parameter pivot | 1 |
| No-op attempts recorded | 0 |

## Per-case results

| Case | Tier | Category | Pass@Executed | Pass@Semantic | Attempts | Static used | Runtime used | Duplicates |
|---|---|---|---|---|---|---|---|---|
| `distill_tc_561` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_562` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_563` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_564` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_565` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_566` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_567` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_568` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_569` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_570` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_571` | 2 | multi_step | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_572` | 2 | multi_step | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_573` | 2 | multi_step | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_574` | 2 | multi_step | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_575` | 2 | edge_case | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_576` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_577` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_578` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_579` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_580` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_581` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_582` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_583` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_584` | 2 | multi_step | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_585` | 2 | multi_step | ✅ | ✅ | 2 | 0 | 1 | 0 |
| `distill_tc_586` | 2 | multi_step | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_587` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_588` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_589` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_590` | 2 | multi_step | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_591` | 2 | multi_step | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_592` | 1 | single_tool | ✅ | ✅ | 2 | 0 | 1 | 0 |
| `distill_tc_593` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_594` | 2 | edge_case | ❌ | ❌ | 3 | 0 | 2 | 0 |
| `distill_tc_595` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_596` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_597` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_598` | 1 | single_tool | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_599` | 2 | multi_step | ✅ | ✅ | 1 | 0 | 0 | 0 |
| `distill_tc_600` | 2 | multi_step | ✅ | ✅ | 1 | 0 | 0 | 0 |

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
- `pilot_suite_hash`: `1df82280485a2d01c4edb7e9936ff4eff7e69044aa1c2ef4295d8f9b32d47d91`
- `pilot_expectations_hash`: `f446a847a6ecff8ede0812383399d3f2b83a978c8bef4f0ff30f75b6b67955f8`

