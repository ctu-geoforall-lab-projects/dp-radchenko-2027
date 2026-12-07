# Follow-up: `qwen3.8:27b` autonomous reseed + no-thinking

Date: 2026-12-02 · Host: `lincalc-04.fsv.cvut.cz` (Tesla V100-PCIE-32GB) · Commit: `804a04e`
Model: `qwen3.8:27b` (id `aaee06c39dcf`, Q4_K_M, 27.3B) from `~/ollama-models`
Settings: `--num-ctx 16384 --timeout 180 --doc-sections all --pipeline autonomous`, 40 cases, `--clean`

| Run | Pass@1 | Pass@Executed | Pass@Semantic | Elapsed | PERMANENT | WIND | Leaked | tok/attempt |
|---|---|---|---|---|---|---|---|---|
| qwen3.8:27b autonomous (original, thinking) | 32/40 = 80.0% | 39/40 = 97.5% | 39/40 = 97.5% | 27m41s | OK | 0 | 0 | 401 |
| **qwen3.8:27b reseed (thinking)** | 34/40 = 85.0% | 37/40 = 92.5% | 37/40 = 92.5% | 30m36s | OK | 0 | 0 | 470 |
| **qwen3.8:27b no-thinking** | 31/40 = 77.5% | 39/40 = 97.5% | 39/40 = 97.5% | 21m12s | OK | 0 | 0 | 120 |
| qwen2.5-coder:32b autonomous (Dec 1) | 13/40 = 32.5% | 36/40 = 90.0% | 32/40 = 80.0% | 22m08s | OK | 0 | 0 | 128 |

`Pass@1` recomputed from `case_result.json` first attempts (executed and ≥1 new map). The
`11/40 = 27.5%` line inside `gate3_report.md` is the frozen Gate 2 constant, not a measurement.

## What the three 27B autonomous runs say

- **Reseed vs original:** 39/40 → 37/40 executed and semantic. Two cases moved, which is inside
  the sampling noise the harness warns about. The 97.5% figure is reproducible at the top end
  (2 of 3 runs), not a fluke, but not a stable guarantee either.
- **No-thinking vs thinking:** identical 39/40 accuracy at **21.2 min vs 27.7–30.6 min** — about
  30% less wall clock — with completion tokens dropping from 401–470 to 120 per attempt.
  For this model/pipeline, thinking bought no measurable accuracy.
- **Pass@1** is higher with thinking (32–34/40 vs 31/40), so reasoning does reduce first-attempt
  repair needs slightly, even when the final healed result is the same.

## Patch hygiene

`llm_provider.py` was patched at 5 `ollama_lib.chat()` call sites inside `OllamaProvider`
(`model=self.model` → `model=self.model, think=False`), used for run 2 only, then reverted with
`git checkout -- llm_provider.py`. After revert: `grep -c think=False` = 0, `git status --porcelain`
shows **0 modified files**, HEAD still `804a04e`.

## Integrity

- `PERMANENT` hash `7ee9b49d1126…` unchanged in both new runs.
- WIND mutations: 0 in both. Leaked scratch dirs: 0 in both. 40/40 cases each.
- `ollama-v100` stopped after the runs; GPU back to 1 MiB.

## Artifacts

- `benchmarks/gate3_v100_qwen3.8_27b_autonomous_reseed/` + `.log`
- `benchmarks/gate3_v100_qwen3.8_27b_autonomous_nothink/` + `.log`
- Local copy verified byte-identical to remote (688 files, SHA-256 manifest `12bbd959…`).
