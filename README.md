# 🕌 Sultan Hassan Architecture LoRA (Stable Diffusion 1.5 · FLUX pipeline)

![Diffusers](https://img.shields.io/badge/🤗-Diffusers-FFD21E)
![Stable Diffusion](https://img.shields.io/badge/Stable%20Diffusion-1.5-7B2CBF)
![LoRA](https://img.shields.io/badge/LoRA-rank%2016-2E7D32)
![ai-toolkit](https://img.shields.io/badge/ostris-ai--toolkit-black)
![GPU](https://img.shields.io/badge/trained%20on-Colab%20T4-F9AB00?logo=googlecolab&logoColor=white)

A **LoRA fine-tune** that teaches a diffusion model the architectural style of the **Mosque-Madrasa of Sultan Hassan, Cairo** (Mamluk, 1356–63). It covers the full pipeline: dataset sourcing and auditing, captioning, training, a fixed prompt/seed evaluation protocol and a **style-bleeding** check. Trigger token: **`sltnhsn`**.

## Results (SD 1.5 LoRA, trained)

20 test images = 5 prompts × 4 fixed seeds (1001–1004), all in [`sd15-lora/test_images/`](sd15-lora/test_images).

| `sltnhsn, elevation` | `sltnhsn, entrance gates` | `sltnhsn, courtyard … sunset` | `sltnhsn, a mosque at night` | `a modern glass office tower` (no trigger) |
|---|---|---|---|---|
| ![](sd15-lora/test_images/01_elevation/01_elevation_seed1001.png) | ![](sd15-lora/test_images/02_entrance_gates/02_entrance_gates_seed1001.png) | ![](sd15-lora/test_images/03_courtyard_sunset/03_courtyard_sunset_seed1001.png) | ![](sd15-lora/test_images/04_mosque_night/04_mosque_night_seed1001.png) | ![](sd15-lora/test_images/05_style_bleeding/05_style_bleeding_seed1001.png) |

The last column is the **style-bleeding control**. Without the trigger word, the model should still produce a modern tower and not Mamluk architecture.

## Pipeline

```
Wikimedia Commons photos ─► audit (resolution, duplicates, EXIF) ─► exclusions ─► deterministic 1024² crops
   ─► trigger-prefixed captions describing concrete architectural attributes (26 image/caption pairs)
   ─► LoRA training (ai-toolkit) ─► fixed prompts × seeds ─► evaluation sheet + style-bleeding control
```

| Setting (SD 1.5 run) | Value |
|---|---|
| Base model | `runwayml/stable-diffusion-v1-5` |
| LoRA rank / alpha | 16 / 16 (UNet only, text encoder frozen) |
| Steps · batch · LR | 800 · 1 · 1e-4 constant, AdamW-8bit, fp16, gradient checkpointing |
| Resolution | 512 (latents cached) |
| Caption dropout | 0.05 |
| Hardware | Google Colab **Tesla T4** (14.6 GB VRAM, 12.7 GB RAM) |
| Output | [`sd15-lora/lora/sultan_hassan_sd15_lora.safetensors`](sd15-lora/lora) (13 MB) |

### Why SD 1.5 and not FLUX?

The original target was **FLUX.1-dev**. On the free Colab runtime, FLUX (~23.8 GB) and SDXL (~14.2 GB) were killed with **exit code −9 (out of RAM)** while the model was loading, before any training happened. SD 1.5 was chosen as the T4-safe alternative ([note](sd15-lora/DATA_AND_MODEL_NOTE.txt)). The complete **FLUX pipeline** (config, scripts, Colab, local setup, documentation) is in [`flux-pipeline/`](flux-pipeline) and is ready to run on a ≥24 GB GPU. It has **not** been executed.

## Repository layout

```
├── dataset/                 # 26 audited 1024² crops + captions + crop_policy.json
├── sd15-lora/               # ✅ trained: LoRA weights, training config/log/env, 20 test images, Colab notebook
└── flux-pipeline/           # 🛠️ prepared FLUX.1-dev pipeline (not executed): scripts, ai-toolkit config,
                             #    methodology, dataset audit report, evaluation protocol, attribution
```

## Use the LoRA

```python
from diffusers import StableDiffusionPipeline
import torch

pipe = StableDiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5", torch_dtype=torch.float16).to("cuda")
pipe.load_lora_weights("sd15-lora/lora", weight_name="sultan_hassan_sd15_lora.safetensors")
image = pipe("sltnhsn, a courtyard with a central fountain at sunset",
             generator=torch.Generator("cuda").manual_seed(1001)).images[0]
```

## Data & licensing

Training images come from **Wikimedia Commons** under their respective Creative Commons licenses. Photographers are credited in [`flux-pipeline/documentation/attribution.md`](flux-pipeline/documentation/attribution.md), and the images keep their original licenses. Code is MIT ([`LICENSE-code`](LICENSE-code)).

## Author

**Ahmed Ashraf AbdelTawab**, AI Engineer · [LinkedIn](https://www.linkedin.com/in/ahmed-ashraf-aa00b5304) · [Kaggle](https://www.kaggle.com/ahmedashraf299)
