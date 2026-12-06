#!/usr/bin/env bash
# A0 SMOKE TEST (khong phai tai lap): AMR-GNN @ b6b599c, E. faecium - vancomycin, 3 epoch, CPU.
# Chay tu bat ky dau; script tu cd ve ROOT. Dung: scripts/run_a0.sh <TRY_NN> [RUN_DIR]
#   vd: scripts/run_a0.sh try_01
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT" || exit 2
TRY="${1:?can ten try, vd try_01}"
RUN="${2:-runs/20261207_0243_A0_smoke}"
T="$RUN/$TRY"
PY=".venvs/amrgnn-b6b599c/bin/python"
UV=".tools/uv-env/bin/uv"
if [ -e "$T" ]; then echo "Da ton tai $T - dung try moi (moi lan thu mot thu muc rieng)"; exit 2; fi
mkdir -p "$T"

OVR=(
  data.input_dir=data/raw/data/extracted_unitigs
  data.antimicrobial=vancomycin
  data.labels=data/raw/data/ast_labels.csv
  data.whole_ids=data/raw/data/whole.ids
  data.train_ids=data/raw/data/train.ids
  data.val_ids=data/raw/data/val.ids
  data.predict_ids=data/raw/data/predict.ids
  adj_matrix.file_path_1=data/raw/data/fcgr_adj_matrix.csv
  adj_matrix.file_path_2=data/raw/data/snps_adj_matrix.csv
  trainer.model_checkpoint.dirpath="$T/ckpt"
  trainer.default_root_dir="$T/lightning_root"
  trainer.max_epochs=3
  trainer.accelerator=cpu
  trainer.devices=1
  trainer.seed=222
  hydra.run.dir="$T/hydra"
  hydra.job.chdir=false
)

{
  echo "# A0 smoke test (khong phai tai lap), $(date '+%Y-%m-%d %H:%M:%S')"
  echo "cwd=ROOT; PYTHONDONTWRITEBYTECODE=1"
  printf '%q ' "$PY" "$RUN/run_smoke.py" train "$T" "${OVR[@]}"; echo
} > "$T/command.txt"

# versions.txt
{
  echo "# pip freeze cua venv .venvs/amrgnn-b6b599c (uv pip freeze), $(date '+%Y-%m-%d %H:%M:%S')"
  "$UV" pip freeze --python "$PY" 2>&1
  echo "# ---"
  "$PY" -W ignore - <<'PYEOF'
import sys, platform, torch
print("python", sys.version.split()[0], "machine", platform.machine())
print("torch", torch.__version__, "mps.is_available", torch.backends.mps.is_available(), "(chay accelerator=cpu)")
PYEOF
  echo "amr-gnn HEAD: $(git -C external/amr-gnn rev-parse HEAD)"
  echo "REPO git status truoc train: [$(git -C external/amr-gnn status --short)]"
} > "$T/versions.txt" 2>&1

export PYTHONDONTWRITEBYTECODE=1
"$PY" "$RUN/run_smoke.py" train "$T" "${OVR[@]}" 2>&1 | tee "$T/stdout.log"
echo "${PIPESTATUS[0]}" > "$T/exit_code.txt"
"$PY" -W ignore "$RUN/run_smoke.py" finalize "$T"
