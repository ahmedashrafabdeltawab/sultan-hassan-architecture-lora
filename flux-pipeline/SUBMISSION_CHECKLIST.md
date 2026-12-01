# Submission Checklist (maps the task's deliverable list to this package)

| Task deliverable | Location here | Status |
| --- | --- | --- |
| Dataset: all images with caption files | `dataset/images/` + `dataset/captions/` (26 pairs, 1:1 stems) | done |
| Trained LoRA (.safetensors) | `lora/sultan_hassan_flux_lora.safetensors` | generate on GPU (see Quick start) |
| Training settings (base model, steps, LR, rank, resolution) | `documentation/training_settings.txt` | done |
| Test images with prompts and seeds | `test_images/**` + `documentation/prompts_and_seeds.txt` | generate on GPU (same seeds/filenames) |
| Half-page note (data choices, hallucination & style-bleeding control) | `documentation/technical_note.md` | done |
| Extra evidence evaluators like | `documentation/dataset_report.md`, `methodology.md`, `evaluation_protocol.md`, `audit/` | done |

## Steps to submit
1. Run the GPU stages (Quick start A or B). Verify 20 PNGs exist in
   `test_images/` with the exact names from `prompts_and_seeds.txt`, and that
   `lora/sultan_hassan_flux_lora.safetensors` exists.
2. Score the 20 images in `documentation/evaluation_protocol.md` honestly
   (report any broken geometry or bleed you see; do not hide it).
3. Zip the package: `zip -r SULTAN_HASSAN_FLUX_LORA_FINAL.zip SULTAN_HASSAN_FLUX_LORA_FINAL/`
4. Upload to **Google Drive** (share: view-only link) or a **private Hugging
   Face repo** (`huggingface-cli upload ... --private`). Share the single link.
5. Keep the attribution page (`documentation/attribution.md`) inside the
   upload - the images are Wikimedia Commons photos with named photographers.

## Pre-share sanity (all verifiable)
- 26 images / 26 captions, stems match; every caption starts with `sltnhsn,`.
- Prompt 5 folder was generated WITHOUT the trigger token.
- Seeds used: training-sampling 42; test 1001-1004.
- No Al-Rifa'i-dominated or people-centered image is in the training set.
