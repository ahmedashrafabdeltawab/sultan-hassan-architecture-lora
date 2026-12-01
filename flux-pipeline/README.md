# Sultan Hassan Flux LoRA — Assessment Package

LoRA project for the architectural visual style of the **Mosque-Madrasa of
Sultan Hassan, Cairo** (Mamluk, 1356-63), prepared for a practical ML
assessment. Trigger token: **`sltnhsn`**.

## Structure
```
SULTAN_HASSAN_FLUX_LORA_FINAL/
├── dataset/
│   ├── images/            26 audited 1024x1024 EXIF-corrected training crops
│   ├── captions/          26 matching .txt captions (same stem), trigger-prefixed
│   └── crop_policy.json   deterministic per-image crop boxes
├── lora/                  -> lora/README.md (weights produced on GPU host)
├── LOCAL_SETUP.md         full local (laptop/WSL2) setup + VRAM requirements
├── SUBMISSION_CHECKLIST.md  deliverable map + share steps
├── test_images/           5 prompt folders x seeds 1001-1004 (placeholders)
├── documentation/
│   ├── training_settings.txt    exact parameter table + execution status
│   ├── prompts_and_seeds.txt    20-entry prompt/seed/filename contract
│   ├── dataset_report.md        full Phase-1/2 audit with measurements
│   ├── methodology.md           end-to-end pipeline decisions
│   ├── technical_note.md        half-page technical summary
│   ├── evaluation_protocol.md   scoring sheet for the 20 images
│   ├── attribution.md           photographers / Commons sources
│   └── audit/                   contact sheets, raw audit table, download log,
│                                exclusion rationale
└── scripts/
    ├── download_raw.py              reconstruct raws from Commons (manifest names)
    ├── audit_raw.py                 dimensions/duplicates/EXIF audit + contact sheet
    ├── make_training_set.py         crops + captions -> dataset/
    ├── prepare_ai_toolkit_folder.py image+caption pairing for trainer
    ├── ai_toolkit_config.yaml       exact Flux LoRA config (seed 42, 1500 steps)
    ├── run_training.sh              one-command reproducible training (GPU host)
    └── generate_test_set.py         one-command 20-image test set (GPU host)
└── colab/
    └── Sultan_Hassan_Flux_LoRA_Colab.ipynb  self-contained free-T4 path:
                           rebuilds the dataset from Commons, trains the LoRA,
                           generates the 20-image fixed-seed test set
```

## Execution status (honesty statement)
| Stage | Done in sandbox? | Where |
| --- | --- | --- |
| Dataset reconstruction + download (28/28) | yes | this package |
| Pixel/EXIF/duplicate/content audit | yes | documentation/ + audit/ |
| Curation (2 exclusions, 4 custom crops, 1 caption fix) | yes | dataset/ |
| Training config + runner | yes | scripts/ |
| **LoRA training (needs GPU)** | **no — no GPU in sandbox** | `scripts/run_training.sh` (>=24 GB) or colab notebook (free T4) |
| **20 test images** | **no — requires trained LoRA + GPU** | `scripts/generate_test_set.py` or colab notebook |
| Image-level evaluation | protocol final, scoring blank | documentation/evaluation_protocol.md |

Nothing is fabricated: no loss curves, no timings, no weights, no generated
images are claimed. The two GPU stages are fully prescribed and deterministic
(fixed seeds 42 / 1001-1004), so any reviewer with a suitable GPU reproduces
the identical artifacts.

## Quick start
Option A - your own GPU (see `LOCAL_SETUP.md` for the full local procedure,
VRAM table and troubleshooting):
```bash
bash scripts/run_training.sh        # -> lora/sultan_hassan_flux_lora.safetensors
python scripts/generate_test_set.py # -> test_images/** (20 PNGs); LOWVRAM=1 for 10-16 GB GPUs
```
Option B - no local GPU: open `colab/Sultan_Hassan_Flux_LoRA_Colab.ipynb` in
Google Colab, set a T4 runtime, run all cells (needs a HF account with the
FLUX.1-dev license accepted). It rebuilds the identical dataset from Commons,
trains the LoRA quantized, and writes the same 20 test filenames.
Then fill `documentation/evaluation_protocol.md` and share per
`SUBMISSION_CHECKLIST.md`.
