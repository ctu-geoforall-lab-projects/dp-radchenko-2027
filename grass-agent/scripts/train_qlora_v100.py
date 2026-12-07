#!/usr/bin/env python3
"""V100-specific QLoRA training for the GRASS distillation dataset (Stage 3).

Target host: ``lincalc-04`` (Tesla V100, ``sm_70``).  This script is created
now but is **not** executed by the Stage 1 run.  It configures:

* 4-bit NF4 quantization with fp16 compute (V100 has no native bf16);
* LoRA ``r=16``, ``alpha=32``, dropout 0.05, on every Qwen2.5 linear
  projection (q/k/v/o/gate/up/down);
* gradient checkpointing, batch size 1, gradient accumulation;
* ``max_seq_length=8192``, 3 epochs, cosine schedule, learning rate 2e-4;
* fp16 adapter merge and optional GGUF conversion for Ollama.

The training examples are the ChatML rows emitted by
``scripts/collect_distill_trajectories.py``.  Loss is computed on the assistant
script only; system and user tokens are masked with ``-100``.

Example on lincalc-04::

    python scripts/train_qlora_v100.py \
        --train-file benchmarks/distill_600/train.jsonl \
        --val-file benchmarks/distill_600/val.jsonl \
        --output-dir benchmarks/distill_600/model \
        --llama-cpp-dir ~/llama.cpp \
        --ollama-create

If the GPU is not a V100 the script refuses by default; pass
``--allow-non-v100`` only for a deliberate exception.  If 16 GB is too tight
for 8192-token examples, lower ``--max-seq-length`` rather than silently
switching to bf16.
"""

from __future__ import annotations

import argparse
import ast
import gc
import json
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MODEL = "Qwen/Qwen2.5-Coder-7B-Instruct"
DEFAULT_TRAIN = REPO_ROOT / "benchmarks" / "distill_600" / "train.jsonl"
DEFAULT_VAL = REPO_ROOT / "benchmarks" / "distill_600" / "val.jsonl"
DEFAULT_OUTPUT = REPO_ROOT / "benchmarks" / "distill_600" / "model"
DEFAULT_OLLAMA_MODEL = "qwen2.5-coder-grass:7b"

TARGET_MODULES = [
    "q_proj",
    "k_proj",
    "v_proj",
    "o_proj",
    "gate_proj",
    "up_proj",
    "down_proj",
]


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".part")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def atomic_write_json(path: Path, payload: dict) -> None:
    atomic_write_text(path, json.dumps(payload, indent=2, ensure_ascii=False) + "\n")


def read_jsonl(path: Path) -> list[dict]:
    rows: list[dict] = []
    with path.open(encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                raise SystemExit(f"{path}:{line_no}: invalid JSON: {exc}") from exc
            if not isinstance(row, dict):
                raise SystemExit(f"{path}:{line_no}: expected an object")
            rows.append(row)
    return rows


def split_messages(row: dict) -> tuple[str, str, str] | None:
    messages = row.get("messages")
    if isinstance(messages, list) and messages:
        system = next(
            (m.get("content", "") for m in messages if m.get("role") == "system"), ""
        )
        user = next(
            (m.get("content", "") for m in messages if m.get("role") == "user"), ""
        )
        assistant = next(
            (m.get("content", "") for m in messages if m.get("role") == "assistant"), ""
        )
        if assistant:
            return str(system), str(user), str(assistant)
    text = row.get("text")
    if isinstance(text, str) and text.strip():
        # Pre-rendered ChatML fallback: train on the whole sequence.
        return "", "", text
    return None


def render_chatml(system: str, user: str, assistant: str) -> str:
    return (
        f"<|im_start|>system\n{system}<|im_end|>\n"
        f"<|im_start|>user\n{user}<|im_end|>\n"
        f"<|im_start|>assistant\n{assistant}<|im_end|>\n"
    )


def format_prompt(system: str, user: str) -> str:
    return (
        f"<|im_start|>system\n{system}<|im_end|>\n"
        f"<|im_start|>user\n{user}<|im_end|>\n"
        f"<|im_start|>assistant\n"
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--train-file", default=str(DEFAULT_TRAIN))
    parser.add_argument("--val-file", default=str(DEFAULT_VAL))
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT))
    parser.add_argument("--max-seq-length", type=int, default=8192)
    parser.add_argument("--epochs", type=float, default=3.0)
    parser.add_argument("--lr", type=float, default=2e-4)
    parser.add_argument("--r", type=int, default=16)
    parser.add_argument("--alpha", type=int, default=32)
    parser.add_argument("--dropout", type=float, default=0.05)
    parser.add_argument("--batch-size", type=int, default=1)
    parser.add_argument("--grad-accum", type=int, default=8)
    parser.add_argument("--warmup-ratio", type=float, default=0.03)
    parser.add_argument("--logging-steps", type=int, default=10)
    parser.add_argument("--save-steps", type=int, default=100)
    parser.add_argument("--merge", dest="merge", action="store_true", default=True)
    parser.add_argument("--no-merge", dest="merge", action="store_false")
    parser.add_argument("--llama-cpp-dir", default=None)
    parser.add_argument("--gguf-out", default=None)
    parser.add_argument("--ollama-model", default=DEFAULT_OLLAMA_MODEL)
    parser.add_argument("--ollama-create", action="store_true")
    parser.add_argument("--require-gguf", action="store_true")
    parser.add_argument("--resume-from-checkpoint", default=None)
    parser.add_argument("--allow-non-v100", action="store_true")
    parser.add_argument("--local-files-only", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    return parser


@dataclass
class TrainConfig:
    model: str
    train_file: Path
    val_file: Path
    output_dir: Path
    max_seq_length: int
    epochs: float
    lr: float
    r: int
    alpha: int
    dropout: float
    batch_size: int
    grad_accum: int
    warmup_ratio: float
    logging_steps: int
    save_steps: int
    merge: bool
    llama_cpp_dir: Path | None
    gguf_out: Path | None
    ollama_model: str
    ollama_create: bool
    require_gguf: bool
    resume_from_checkpoint: str | None
    allow_non_v100: bool
    local_files_only: bool


def to_config(args) -> TrainConfig:
    return TrainConfig(
        model=args.model,
        train_file=Path(args.train_file).expanduser().resolve(),
        val_file=Path(args.val_file).expanduser().resolve(),
        output_dir=Path(args.output_dir).expanduser().resolve(),
        max_seq_length=args.max_seq_length,
        epochs=args.epochs,
        lr=args.lr,
        r=args.r,
        alpha=args.alpha,
        dropout=args.dropout,
        batch_size=args.batch_size,
        grad_accum=args.grad_accum,
        warmup_ratio=args.warmup_ratio,
        logging_steps=args.logging_steps,
        save_steps=args.save_steps,
        merge=args.merge,
        llama_cpp_dir=(
            Path(args.llama_cpp_dir).expanduser().resolve()
            if args.llama_cpp_dir
            else None
        ),
        gguf_out=(
            Path(args.gguf_out).expanduser().resolve() if args.gguf_out else None
        ),
        ollama_model=args.ollama_model,
        ollama_create=args.ollama_create,
        require_gguf=args.require_gguf,
        resume_from_checkpoint=args.resume_from_checkpoint,
        allow_non_v100=args.allow_non_v100,
        local_files_only=args.local_files_only,
    )


def require_training_deps():
    try:
        import torch
        import transformers
        import peft
        import bitsandbytes
        import accelerate
    except ImportError as exc:  # pragma: no cover - host-dependent
        raise SystemExit(
            "Missing training dependency: "
            f"{exc}. Install with: pip install torch transformers peft "
            "bitsandbytes accelerate safetensors sentencepiece"
        ) from exc
    return torch, transformers, peft, bitsandbytes, accelerate


class TokenizedDataset:
    """Minimal torch Dataset; avoids a datasets dependency."""

    def __init__(self, rows, tokenizer, max_seq_length: int):
        self.examples: list[dict] = []
        self.skipped = 0
        for row in rows:
            parts = split_messages(row)
            if parts is None:
                self.skipped += 1
                continue
            system, user, assistant = parts
            if system or user:
                prompt_text = format_prompt(system, user)
                completion_text = assistant + "<|im_end|>\n"
                prompt_ids = tokenizer(
                    prompt_text, add_special_tokens=False
                )["input_ids"]
                completion_ids = tokenizer(
                    completion_text, add_special_tokens=False
                )["input_ids"]
                input_ids = prompt_ids + completion_ids
                labels = [-100] * len(prompt_ids) + list(completion_ids)
            else:
                # Pre-rendered ChatML fallback; train on the full sequence.
                input_ids = tokenizer(
                    assistant, add_special_tokens=False
                )["input_ids"]
                labels = list(input_ids)
            if len(input_ids) > max_seq_length:
                self.skipped += 1
                continue
            self.examples.append(
                {
                    "input_ids": input_ids,
                    "labels": labels,
                    "attention_mask": [1] * len(input_ids),
                }
            )

    def __len__(self):
        return len(self.examples)

    def __getitem__(self, index):
        import torch

        item = self.examples[index]
        return {
            "input_ids": torch.tensor(item["input_ids"], dtype=torch.long),
            "labels": torch.tensor(item["labels"], dtype=torch.long),
            "attention_mask": torch.tensor(item["attention_mask"], dtype=torch.long),
        }


@dataclass
class CausalCollator:
    pad_token_id: int

    def __call__(self, features):
        import torch

        max_len = max(len(f["input_ids"]) for f in features)
        input_ids = torch.full(
            (len(features), max_len), self.pad_token_id, dtype=torch.long
        )
        labels = torch.full((len(features), max_len), -100, dtype=torch.long)
        attention = torch.zeros((len(features), max_len), dtype=torch.long)
        for row, feature in enumerate(features):
            length = len(feature["input_ids"])
            input_ids[row, :length] = feature["input_ids"]
            labels[row, :length] = feature["labels"]
            attention[row, :length] = feature["attention_mask"]
        return {
            "input_ids": input_ids,
            "labels": labels,
            "attention_mask": attention,
        }


def make_training_arguments(transformers, config: TrainConfig, has_eval: bool):
    kwargs: dict[str, Any] = {
        "output_dir": str(config.output_dir / "checkpoints"),
        "per_device_train_batch_size": config.batch_size,
        "per_device_eval_batch_size": 1,
        "gradient_accumulation_steps": config.grad_accum,
        "learning_rate": config.lr,
        "num_train_epochs": config.epochs,
        "lr_scheduler_type": "cosine",
        "warmup_ratio": config.warmup_ratio,
        "logging_steps": config.logging_steps,
        "save_steps": config.save_steps,
        "save_total_limit": 2,
        "fp16": True,
        "bf16": False,
        "gradient_checkpointing": True,
        "gradient_checkpointing_kwargs": {"use_reentrant": False},
        "optim": "paged_adamw_8bit",
        "max_grad_norm": 0.3,
        "report_to": "none",
        "remove_unused_columns": False,
        "dataloader_num_workers": 0,
        "seed": 42,
    }
    def build(extra: dict, drop_gc_kwargs: bool = False):
        local = dict(kwargs)
        if drop_gc_kwargs:
            local.pop("gradient_checkpointing_kwargs", None)
        return transformers.TrainingArguments(**local, **extra)

    if has_eval:
        # Transformers renamed this field; accept either API.  Older versions
        # also reject gradient_checkpointing_kwargs, so try both shapes.
        for extra, drop_gc in (
            ({"evaluation_strategy": "epoch"}, False),
            ({"eval_strategy": "epoch"}, False),
            ({"evaluation_strategy": "epoch"}, True),
            ({"eval_strategy": "epoch"}, True),
        ):
            try:
                return build(extra, drop_gc_kwargs=drop_gc)
            except TypeError:
                continue
        raise SystemExit("Could not construct TrainingArguments on this transformers version")
    try:
        return build({})
    except TypeError:
        return build({}, drop_gc_kwargs=True)


def train(config: TrainConfig, torch, transformers, peft, bitsandbytes):
    tokenizer = transformers.AutoTokenizer.from_pretrained(
        config.model,
        trust_remote_code=True,
        padding_side="right",
        local_files_only=config.local_files_only,
    )
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    tokenizer.padding_side = "right"

    bnb_config = transformers.BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_use_double_quant=True,
        bnb_4bit_compute_dtype=torch.float16,
    )
    model_kwargs = dict(
        quantization_config=bnb_config,
        device_map={"": 0},
        torch_dtype=torch.float16,
        trust_remote_code=True,
        local_files_only=config.local_files_only,
    )
    try:
        model = transformers.AutoModelForCausalLM.from_pretrained(
            config.model, attn_implementation="sdpa", **model_kwargs
        )
    except (TypeError, ValueError):
        model = transformers.AutoModelForCausalLM.from_pretrained(
            config.model, attn_implementation="eager", **model_kwargs
        )

    model.config.use_cache = False
    model = peft.prepare_model_for_kbit_training(
        model, use_gradient_checkpointing=True
    )
    try:
        model.gradient_checkpointing_enable(
            gradient_checkpointing_kwargs={"use_reentrant": False}
        )
    except TypeError:
        model.gradient_checkpointing_enable()
    if hasattr(model, "enable_input_require_grads"):
        model.enable_input_require_grads()

    lora_config = peft.LoraConfig(
        r=config.r,
        lora_alpha=config.alpha,
        lora_dropout=config.dropout,
        bias="none",
        task_type="CAUSAL_LM",
        target_modules=TARGET_MODULES,
    )
    model = peft.get_peft_model(model, lora_config)
    model.print_trainable_parameters()

    train_rows = read_jsonl(config.train_file)
    val_rows = read_jsonl(config.val_file) if config.val_file.is_file() else []
    train_dataset = TokenizedDataset(train_rows, tokenizer, config.max_seq_length)
    val_dataset = TokenizedDataset(val_rows, tokenizer, config.max_seq_length)
    if not len(train_dataset):
        raise SystemExit("No training examples fit max_seq_length")
    print(
        f"Train examples: {len(train_dataset)} (skipped {train_dataset.skipped}); "
        f"val examples: {len(val_dataset)} (skipped {val_dataset.skipped})"
    )
    if not len(val_dataset):
        print("WARNING: validation set is empty; evaluation will be disabled.", file=sys.stderr)

    training_args = make_training_arguments(
        transformers, config, has_eval=bool(len(val_dataset))
    )
    collator = CausalCollator(pad_token_id=tokenizer.pad_token_id)
    trainer = transformers.Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=val_dataset if len(val_dataset) else None,
        data_collator=collator,
    )
    train_result = trainer.train(
        resume_from_checkpoint=config.resume_from_checkpoint or None
    )
    adapter_dir = config.output_dir / "adapter"
    adapter_dir.mkdir(parents=True, exist_ok=True)
    model.save_pretrained(adapter_dir)
    tokenizer.save_pretrained(adapter_dir)
    trainer.save_state()
    metrics = dict(train_result.metrics or {})
    if len(val_dataset):
        try:
            metrics["eval"] = trainer.evaluate()
        except Exception as exc:  # noqa: BLE001 - metrics are evidence, not a gate
            print(f"WARNING: evaluation failed: {exc}", file=sys.stderr)
    atomic_write_json(config.output_dir / "training_metrics.json", metrics)
    print(f"Adapter saved to {adapter_dir}")
    return adapter_dir, tokenizer, metrics


def merge_adapter(config: TrainConfig, adapter_dir: Path, torch, transformers, peft):
    merged_dir = config.output_dir / "merged_fp16"
    print(f"Merging adapter into an fp16 base at {merged_dir}")
    base = transformers.AutoModelForCausalLM.from_pretrained(
        config.model,
        torch_dtype=torch.float16,
        device_map={"": "cpu"},
        trust_remote_code=True,
        low_cpu_mem_usage=True,
        local_files_only=config.local_files_only,
    )
    try:
        merged = peft.PeftModel.from_pretrained(
            base, str(adapter_dir), torch_dtype=torch.float16
        )
    except TypeError:
        merged = peft.PeftModel.from_pretrained(base, str(adapter_dir))
    merged = merged.merge_and_unload()
    merged.config.use_cache = True
    merged.save_pretrained(str(merged_dir), safe_serialization=True)
    tokenizer = transformers.AutoTokenizer.from_pretrained(
        str(adapter_dir), trust_remote_code=True, local_files_only=True
    )
    tokenizer.save_pretrained(str(merged_dir))
    del base, merged
    gc.collect()
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    print(f"Merged model saved to {merged_dir}")
    return merged_dir


def find_gguf_converter(llama_cpp_dir: Path | None) -> Path | None:
    if llama_cpp_dir is None:
        return None
    for name in ("convert_hf_to_gguf.py", "convert-hf-to-gguf.py"):
        candidate = llama_cpp_dir / name
        if candidate.is_file():
            return candidate
    return None


def convert_to_gguf(
    config: TrainConfig, merged_dir: Path, converter: Path | None
) -> Path | None:
    if converter is None:
        message = (
            "No llama.cpp GGUF converter found. Pass --llama-cpp-dir containing "
            "convert_hf_to_gguf.py, or set --require-gguf to fail instead of skipping."
        )
        if config.require_gguf:
            raise SystemExit(message)
        print(f"WARNING: {message}", file=sys.stderr)
        return None
    gguf_path = config.gguf_out or (config.output_dir / "qwen2.5-coder-grass-7b-f16.gguf")
    gguf_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        sys.executable,
        str(converter),
        str(merged_dir),
        "--outfile",
        str(gguf_path),
        "--outtype",
        "f16",
    ]
    print("Converting to GGUF: " + " ".join(cmd))
    completed = subprocess.run(cmd, cwd=str(converter.parent), text=True)
    if completed.returncode != 0:
        message = f"GGUF conversion failed with exit {completed.returncode}"
        if config.require_gguf:
            raise SystemExit(message)
        print(f"WARNING: {message}", file=sys.stderr)
        return None
    print(f"GGUF saved to {gguf_path}")
    return gguf_path


def load_system_prompt() -> str:
    """Read ``code_generator.SYSTEM_PROMPT`` without importing its dependencies.

    The Modelfile must carry the *same* system prompt the training rows used,
    otherwise Ollama serves the model an instruction it was never trained on
    and it falls back to base-model behaviour.
    """
    tree = ast.parse((REPO_ROOT / "code_generator.py").read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "SYSTEM_PROMPT":
                    return ast.literal_eval(node.value)
    raise SystemExit("SYSTEM_PROMPT not found in code_generator.py")


def write_modelfile(config: TrainConfig, gguf_path: Path | None) -> Path:
    if gguf_path is None:
        gguf_path = config.output_dir / "qwen2.5-coder-grass-7b-f16.gguf"
    try:
        relative = gguf_path.relative_to(config.output_dir)
        from_line = f"FROM ./{relative}"
    except ValueError:
        from_line = f"FROM {gguf_path}"
    modelfile = config.output_dir / "Modelfile"
    system = load_system_prompt()
    if '"""' in system:
        raise SystemExit("SYSTEM_PROMPT contains triple quotes; cannot embed in a Modelfile")
    content = (
        f"{from_line}\n"
        "PARAMETER temperature 0.1\n"
        "PARAMETER top_p 0.9\n"
        "PARAMETER num_ctx 16384\n"
        'PARAMETER stop "<|im_end|>"\n'
        f'SYSTEM """{system}"""\n'
    )
    atomic_write_text(modelfile, content)
    print(f"Modelfile written to {modelfile}")
    print(f"Create the Ollama model with: ollama create {config.ollama_model} -f {modelfile}")
    return modelfile


def print_environment(torch, transformers, peft, bitsandbytes):
    print(f"torch: {torch.__version__}")
    print(f"transformers: {transformers.__version__}")
    print(f"peft: {peft.__version__}")
    print(f"bitsandbytes: {getattr(bitsandbytes, '__version__', 'unknown')}")
    if not torch.cuda.is_available():
        raise SystemExit("CUDA is not available; this script requires the V100 host")
    capability = torch.cuda.get_device_capability(0)
    props = torch.cuda.get_device_properties(0)
    print(
        f"GPU: {props.name} capability={capability} "
        f"memory={props.total_memory / (1024 ** 3):.1f} GiB"
    )
    return capability, props


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    config = to_config(args)

    if args.dry_run:
        print(json.dumps({
            "model": config.model,
            "train_file": str(config.train_file),
            "val_file": str(config.val_file),
            "output_dir": str(config.output_dir),
            "max_seq_length": config.max_seq_length,
            "epochs": config.epochs,
            "learning_rate": config.lr,
            "lora": {"r": config.r, "alpha": config.alpha, "dropout": config.dropout, "target_modules": TARGET_MODULES},
            "quantization": {"load_in_4bit": True, "bnb_4bit_quant_type": "nf4", "compute_dtype": "float16"},
            "fp16": True,
            "merge": config.merge,
            "ollama_model": config.ollama_model,
        }, indent=2))
        return 0

    if not config.train_file.is_file():
        raise SystemExit(f"train file not found: {config.train_file}")
    if not config.val_file.is_file():
        print(f"WARNING: val file not found: {config.val_file}", file=sys.stderr)

    os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")
    torch, transformers, peft, bitsandbytes, _accelerate = require_training_deps()
    capability, props = print_environment(torch, transformers, peft, bitsandbytes)
    if capability != (7, 0) and not config.allow_non_v100:
        raise SystemExit(
            f"Expected a Tesla V100 (sm_70), found capability {capability}. "
            "Pass --allow-non-v100 to override."
        )
    if props.total_memory < 30 * (1024 ** 3):
        print(
            "WARNING: less than 30 GiB visible. 8192-token examples may OOM; "
            "reduce --max-seq-length if needed.",
            file=sys.stderr,
        )

    config.output_dir.mkdir(parents=True, exist_ok=True)
    started = utc_now()
    adapter_dir, tokenizer, metrics = train(
        config, torch, transformers, peft, bitsandbytes
    )

    merged_dir = None
    gguf_path = None
    modelfile = None
    if config.merge:
        merged_dir = merge_adapter(config, adapter_dir, torch, transformers, peft)
        converter = find_gguf_converter(config.llama_cpp_dir)
        gguf_path = convert_to_gguf(config, merged_dir, converter)
        modelfile = write_modelfile(config, gguf_path)
        if config.ollama_create:
            command = ["ollama", "create", config.ollama_model, "-f", str(modelfile)]
            print("Creating Ollama model: " + " ".join(command))
            completed = subprocess.run(command, text=True, cwd=str(config.output_dir))
            if completed.returncode != 0:
                print(
                    f"WARNING: ollama create failed with exit {completed.returncode}",
                    file=sys.stderr,
                )

    manifest = {
        "started_at": started,
        "completed_at": utc_now(),
        "model": config.model,
        "train_file": str(config.train_file),
        "val_file": str(config.val_file),
        "output_dir": str(config.output_dir),
        "adapter_dir": str(adapter_dir),
        "merged_dir": str(merged_dir) if merged_dir else None,
        "gguf": str(gguf_path) if gguf_path else None,
        "modelfile": str(modelfile) if modelfile else None,
        "ollama_model": config.ollama_model,
        "max_seq_length": config.max_seq_length,
        "epochs": config.epochs,
        "learning_rate": config.lr,
        "lora": {
            "r": config.r,
            "alpha": config.alpha,
            "dropout": config.dropout,
            "target_modules": TARGET_MODULES,
        },
        "quantization": {
            "load_in_4bit": True,
            "bnb_4bit_quant_type": "nf4",
            "bnb_4bit_compute_dtype": "float16",
            "bnb_4bit_use_double_quant": True,
        },
        "fp16": True,
        "bf16": False,
        "packages": {
            "torch": torch.__version__,
            "transformers": transformers.__version__,
            "peft": peft.__version__,
            "bitsandbytes": getattr(bitsandbytes, "__version__", "unknown"),
        },
        "gpu": {
            "name": props.name,
            "capability": list(capability),
            "memory_gib": round(props.total_memory / (1024 ** 3), 1),
        },
        "metrics": metrics,
    }
    atomic_write_json(config.output_dir / "training_manifest.json", manifest)
    print(f"Manifest written to {config.output_dir / 'training_manifest.json'}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nInterrupted; checkpoints remain in the output directory.", file=sys.stderr)
        sys.exit(130)
