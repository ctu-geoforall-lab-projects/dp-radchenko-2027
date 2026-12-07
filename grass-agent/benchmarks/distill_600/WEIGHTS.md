# Distillation weight artifacts

Large model binaries are intentionally **not** stored in Git. This file records
the exact artifacts used for the reported Gate 3 runs, their filenames, sizes,
and SHA-256 checksums.

| Artifact | Filename | Size | SHA-256 |
|---|---|---|---|
| LoRA adapter | `benchmarks/distill_600/model/adapter/adapter_model.safetensors` | 161,533,192 bytes (154.0 MiB) | `169c70f8a385713c0bfc50a109f62247de953eb316649412dd2b31cd34b23309` |
| Q4_K_M GGUF | `qwen2.5-coder-grass-7b-q4_K_M.gguf` | 4,683,073,632 bytes (4.36 GiB) | `c2edfb23c51cebf6e9d27f79aadfc5a5a108b459b0c0cd32a88d066de6a79794` |

## Reproduction notes

- Base model: `Qwen/Qwen2.5-Coder-7B-Instruct`.
- Adapter: QLoRA, NF4 4-bit, r=16, alpha=32, dropout=0.05, 3 epochs. See
  `scripts/train_qlora_v100.py` and `training_manifest.json`.
- The Q4_K_M GGUF was produced from the merged F16 weights and is referenced by
  `Modelfile.q4` as `/models/qwen2.5-coder-grass-7b-q4_K_M.gguf`.
- The adapter directory is ignored via `.gitignore`
  (`benchmarks/distill_600/model/adapter/`), as are `*.gguf`,
  `model/merged_fp16/`, and temporary caches.
- The local copy of the GGUF used for this checksum was
  `~/Downloads/qwen2.5-coder-grass-7b-q4_K_M.gguf`; place it under the path
  expected by the Modelfile when recreating the Ollama model.

## Verification

```bash
sha256sum benchmarks/distill_600/model/adapter/adapter_model.safetensors
# 169c70f8a385713c0bfc50a109f62247de953eb316649412dd2b31cd34b23309

sha256sum qwen2.5-coder-grass-7b-q4_K_M.gguf
# c2edfb23c51cebf6e9d27f79aadfc5a5a108b459b0c0cd32a88d066de6a79794
```
