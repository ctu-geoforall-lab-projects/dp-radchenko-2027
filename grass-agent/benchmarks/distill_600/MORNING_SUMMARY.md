# Morning summary — distilled GRASS model Gate 3

Date: 2026-12-03 · Host: `lincalc-04.fsv.cvut.cz` (Tesla V100-PCIE-32GB)
Harness: commit `804a04e`, image `grass-agent-tests:latest` (GRASS 8.5.0), dataset `nc_basic_spm_grass7`
40 cases per pipeline, `--num-ctx 16384 --timeout 180 --doc-sections all`, 3 attempt tiers.

## Models

| Label | Ollama tag | Quant | Size | Config note |
|---|---|---|---|---|
| untuned | `qwen2.5-coder:7b` | Q4_K_M | 4.7 GB | baseline (Dec 1 runs) |
| distilled Q4_K_M | `qwen2.5-coder-grass:7b-q4_K_M` | Q4_K_M | 4.7 GB | 2,776-char system prompt |
| distilled F16 | `qwen2.5-coder-grass:7b` | F16 | 15 GB | same prompt |
| qwen3.5 | `qwen3.5:9b` | Q4_K_M | 5.6 GB | **`think=false`** (patch reverted afterwards) |

## Per pipeline — Pass@Executed / Pass@Semantic

| Pipeline | untuned 7b | distilled Q4_K_M | distilled F16 | qwen3.5:9b |
|---|---|---|---|---|
| no-rag | 20.0% / 17.5% | **70.0% / 67.5%** | — | 22.5% / 12.5% |
| manual-kb | 62.5% / 52.5% | **80.0% / 62.5%** | — | 55.0% / 50.0% |
| planned | 60.0% / 40.0% | **77.5% / 60.0%** | — | 70.0% / 60.0% |
| autonomous | 45.0% / 35.0% | **80.0% / 75.0%** | 75.0% / 72.5% | 72.5% / 57.5% |
| seeded-autonomous | 62.5% / 50.0% | **80.0% / 72.5%** | — | 65.0% / 60.0% |

F16 was run on `autonomous` only (1×40), per the overnight plan.

## Per category — pooled over available pipelines

| Model | single_tool | multi_step | edge_case |
|---|---|---|---|
| untuned 7b | 62.4% / 50.6% | 33.8% / 20.0% | 57.1% / 54.3% |
| **distilled Q4_K_M** | **78.8% / 72.9%** | **76.2% / 60.0%** | **77.1% / 71.4%** |
| distilled F16 (autonomous only) | 70.6% / 70.6% | 75.0% / 68.8% | 85.7% / 85.7% |
| qwen3.5:9b | 74.1% / 68.2% | 41.2% / 26.2% | 51.4% / 48.6% |

## Reading

- The distillation's gain is concentrated where it should be: **multi_step +42 pp executed, +40 pp semantic** over the untuned model, and **no-rag +50 pp semantic** — the model no longer depends on retrieval to emit correct `grass.tools` calls.
- Q4_K_M and F16 are **indistinguishable within noise** on `autonomous` (80/40 vs 30/40 executed is 2 cases; semantic 30 vs 29). Quantization to Q4_K_M costs essentially nothing here.
- `qwen3.5:9b` is better than untuned on `planned`/`autonomous`, but clearly **weaker than the distilled 7B on multi_step** (41.2% vs 76.2% executed). Parameter count did not substitute for task-specific fine-tuning.
- Small-M model ranking on `single_tool` flatters qwen3.5 (74.1%), but it collapses on multi-step — the category breakdown, not the pooled average, is the informative view.

## Training run (for reference)

510 train / 58 val rows · 192 optimizer steps (3 epochs, batch 1, accum 8) · 30m48s + merge/convert = 33m20s
train_loss 0.2071 · eval_loss 0.2325 → **0.2086** (epoch 2) → 0.2306 (epoch 3)
The epoch-2/3 difference is ~0.7 SE on 58 val rows — not evidence of a real regression.

## Integrity

- `PERMANENT` `7ee9b49d11264d94…` unchanged in **11/11 runs** (5 q4_K_M, 1 f16, 5 qwen3.5).
- **0 leaked scratch dirs** everywhere.
- **2 WIND mutations** in `qwen3.5:9b`/`planned` (scratch mapset region left changed by generated scripts); all other runs 0.
- `llm_provider.py` `think=False` patch reverted: `0` modified files, HEAD `804a04e`.
- `ollama-v100` stopped; V100 at **1 MiB** used.

## Artifacts (local `benchmarks/distill_600/`)

- `gate3_q4_k_m_{no-rag,manual-kb,planned,autonomous,seeded-autonomous}/` (1,866 files, sha `c6a6072f…`)
- `gate3_f16_autonomous/` (361 files, sha `c3292825…`)
- `gate3_qwen3_5_9b_{5 pipelines}/` (1,855 files, sha `5fdc50f5…`)
- `model/adapter/` (161.5 MB `adapter_model.safetensors`, sha256 `169c70f8…`)
- `overnight.log`, `overnight_integrity.md`, `gate3_*_runs.tsv`
- Remaining on lincalc only: `model/merged_fp16/`, `qwen2.5-coder-grass-7b-f16.gguf` (15 GB)

## Caveats

1. **`qwen3.5:9b` ran with `think=false`.** The 5 × 40 `qwen3.8:27b` local-ceiling-baseline matrix ran with thinking **on** (default medium), so the two full matrices are not configuration-matched. A matched `think=false` `qwen3.8:27b` run exists for `autonomous` only (`gate3_v100_qwen3.8_27b_autonomous_nothink`, 39/40 executed and 39/40 semantic, 97.5%). Use that run for direct `qwen3.5:9b` comparisons; do not compare the thinking-on 27B matrix to the `think=false` 9B without this caveat.
2. The distilled artifact is **weights + the 2,776-char system prompt** (11 rules). Prompt and weights are not separable in these numbers.
3. F16 coverage is `autonomous` only — its category row is not comparable in sample size to the 5-pipeline models.
4. Generation is unseeded; differences of 1–3 cases are sampling noise.
