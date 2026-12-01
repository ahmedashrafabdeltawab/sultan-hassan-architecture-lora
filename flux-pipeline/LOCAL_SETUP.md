# Local Setup — train the Flux LoRA and generate the 20 test images on your own machine

## 0. BEFORE YOU START — GPU check (read this first)

Flux is a ~12B-parameter model. Local execution is only possible with an
**NVIDIA GPU** (CUDA). Check your VRAM first:

```bash
nvidia-smi --query-gpu=name,memory.total --format=csv
```

| VRAM | What works |
| --- | --- |
| **< 12 GB** | **Do NOT train locally.** Use the included `colab/Sultan_Hassan_Flux_LoRA_Colab.ipynb` (free T4) or rent a GPU. |
| 12 GB | Training works with the shipped config (`quantize: true` + `low_vram: true`, already set). Generation: use `LOWVRAM=1`. |
| 16 GB | Comfortable training; generation with `LOWVRAM=1`. |
| **24 GB (recommended)** | Training (you may set `low_vram: false` for speed) and default generation. |

Minimum recommended VRAM: **12 GB absolute minimum, 16 GB comfortable, 24 GB recommended.**
CPU-only or AMD/Intel GPUs / macOS: not supported for Flux training.
Expected time on a 16 GB laptop GPU: training ~1-3 h; generation ~30-60 min (LOWVRAM).

## 1. Operating system

- **Windows**: use **WSL2** (Ubuntu 22.04/24.04). Install with `wsl --install` in PowerShell (admin), reboot.
  Everything below runs inside the WSL terminal. (Native Windows usually works too but WSL2 is the tested path.)
- **Linux**: native, as-is.
- **macOS**: not supported (no CUDA) → use the Colab notebook instead.

## 2. System dependencies

```bash
sudo apt update && sudo apt install -y git python3.11 python3.11-venv python3-pip unzip
```

- **Python version: 3.10 or 3.11** (recommended 3.11). Avoid 3.13 for bitsandbytes wheel safety.
- **CUDA toolkit**: you do NOT need to install CUDA yourself if you use the pip wheels below; you DO need a recent **NVIDIA driver** (>= 530). The WSL2 driver comes from Windows Update automatically.

## 3. Hugging Face authentication (required - FLUX.1-dev is gated)

1. Create an account at https://huggingface.co
2. Open https://huggingface.co/black-forest-labs/FLUX.1-dev and click **Agree** to accept the license.
3. Create a token (Read is enough): https://huggingface.co/settings/tokens
4. Inside your venv (step 5) run `huggingface-cli login` and paste the token.

## 4. Get the package

Download `SULTAN_HASSAN_FLUX_LORA_FINAL.zip` from the workspace and:

```bash
unzip SULTAN_HASSAN_FLUX_LORA_FINAL.zip
cd SULTAN_HASSAN_FLUX_LORA_FINAL
```

## 5. Environment setup (venv + PyTorch CUDA)

```bash
python3.11 -m venv venv
source venv/bin/activate
pip install -U pip
pip install torch==2.4.1 --index-url https://download.pytorch.org/whl/cu121
pip install huggingface_hub
huggingface-cli login          # paste your token
python -c "import torch; print(torch.cuda.is_available(), torch.cuda.get_device_name(0))"
```

The last line must print `True <your GPU>`. If it prints `False`, stop here —
no CUDA runtime; use Colab instead.

## 6. Train the LoRA

```bash
bash scripts/run_training.sh
```

What it does: clones ostris/ai-toolkit into a temp dir, installs its
requirements (diffusers, transformers, accelerate, bitsandbytes, einops, ...),
builds `./sh_dataset` from `dataset/images` + `dataset/captions`
(26 pairs), writes the exact config `scripts/ai_toolkit_config.yaml`
(rank 16 / alpha 16, lr 1e-4, 1500 steps, adamw8bit, bf16, quantize+low_vram),
trains, and copies the final checkpoint to:

**`lora/sultan_hassan_flux_lora.safetensors`**   ← expected output #1

Disk: ~25 GB free needed (FLUX.1-dev weights download). RAM: >= 16 GB system RAM recommended.

## 7. Generate the 20 test images

```bash
python scripts/generate_test_set.py          # >= 24 GB VRAM
# or, for 10-16 GB GPUs:
LOWVRAM=1 python scripts/generate_test_set.py
```

Writes exactly 20 PNGs (seeds 1001-1004) to:

```
test_images/01_elevation/elevation_01..04.png
test_images/02_entrance_gates/entrance_gates_01..04.png
test_images/03_courtyard_sunset/courtyard_sunset_01..04.png
test_images/04_mosque_night/mosque_night_01..04.png
test_images/05_no_trigger_modern_office/modern_office_01..04.png
```

Prompt 5 is generated WITHOUT the trigger token, exactly as required.
The exact prompt/seed/filename contract is `documentation/prompts_and_seeds.txt`.

## 8. After the run

1. Fill `documentation/evaluation_protocol.md` from the 20 images (honestly).
2. Zip the folder and share via private Drive/HF per `SUBMISSION_CHECKLIST.md`.

## Troubleshooting

- **CUDA out of memory (training)**: keep `quantize: true` AND `low_vram: true`
  in `scripts/ai_toolkit_config.yaml` (both already true). If it still OOMs at
  12 GB, your GPU is below the minimum - use Colab.
- **CUDA out of memory (generation)**: use `LOWVRAM=1`.
- **Access to FLUX.1-dev denied**: license not accepted or not logged in (step 3).
- **bitsandbytes warnings on Windows-native**: prefer WSL2.
