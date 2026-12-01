#!/usr/bin/env bash
# Reproducible Flux LoRA training on a GPU host (>=24 GB VRAM).
# Produces: lora/sultan_hassan_flux_lora.safetensors in the package root.
set -euo pipefail
PKG="$(cd "$(dirname "$0")/.." && pwd)"
WORK="$(mktemp -d)"
cd "$WORK"
git clone https://github.com/ostris/ai-toolkit.git
cd ai-toolkit
pip install -r requirements.txt
python "$PKG/scripts/prepare_ai_toolkit_folder.py"   # builds ./sh_dataset here
mkdir -p configs
cp "$PKG/scripts/ai_toolkit_config.yaml" configs/sultan_hassan_flux.yaml
python run.py configs/sultan_hassan_flux.yaml
# final checkpoint (step 1500) -> package lora/ folder
FINAL_CKPT="$(ls -t output/sultan_hassan_flux_lora/*.safetensors | head -1)"
mkdir -p "$PKG/lora"
cp "$FINAL_CKPT" "$PKG/lora/sultan_hassan_flux_lora.safetensors"
echo "LoRA saved to $PKG/lora/sultan_hassan_flux_lora.safetensors"
