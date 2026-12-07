#!/bin/bash
# Gate 3 5x40 sweep for the distilled Q4_K_M model, served by lincalc-04's V100
# over an SSH tunnel on 127.0.0.1:11435. GRASS runs locally.
set -u
REPO=/home/rhea/Downloads/grass-agent-opencode
cd "$REPO" || exit 1

export GRASS_OLLAMA_BASE_URL=http://127.0.0.1:11435
export OLLAMA_HOST=http://127.0.0.1:11435
LOG=benchmarks/distill_600/gate3_q4_k_m.log
: > "$LOG"

log() { echo "[$(date +%H:%M:%S)] $*" | tee -a "$LOG"; }

log "=== Gate 3 sweep start (model qwen2.5-coder-grass:7b-q4_K_M) ==="
nvidia_note="remote V100 via 127.0.0.1:11435"
log "inference: $nvidia_note ; GRASS: $(grass --version | head -1)"

for p in no-rag manual-kb planned autonomous seeded-autonomous; do
  OUT="benchmarks/distill_600/gate3_q4_k_m_${p}"
  log "RUN pipeline=$p -> $OUT"
  start=$(date +%s)
  GRASS_OUTPUT_EXEC_DIR="$OUT" .venv/bin/python -m benchmarks.run_gate3 \
    --suite benchmarks/benchmark_prompts_40.json \
    --expectations benchmarks/benchmark_expectations_40.json \
    --model qwen2.5-coder-grass:7b-q4_K_M \
    --pipeline "$p" \
    --num-ctx 16384 \
    --timeout 180 \
    --doc-sections all \
    --dataset /home/rhea/grassdata/nc_basic_spm_grass7 \
    --report-path "$OUT/gate3_report.md" \
    --clean 2>&1 | tee -a "$LOG"
  rc=${PIPESTATUS[0]}
  dur=$(( $(date +%s) - start ))
  log "DONE pipeline=$p rc=$rc elapsed=${dur}s"
  echo "$p|$rc|$dur" >> benchmarks/distill_600/gate3_q4_k_m_runs.tsv
done

log "=== ALL DONE ==="
