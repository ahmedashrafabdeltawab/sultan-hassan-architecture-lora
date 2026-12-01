# Methodology

## 1. Dataset reconstruction (why)
The user's local folder (~200 MB of raws) exceeded the assessment sandbox's
upload limit. Because `dataset_manifest.csv` records exact Wikimedia Commons
filenames, the identical 28 originals were re-downloaded from Commons
(`scripts/download_raw.py`). Everything downstream therefore operates on the
same pixels the user curated. The raw contact sheet, measured-resolution
table, and download log are preserved under `documentation/audit/`.

## 2. Audit (Phase 1)
- Integrity: manifest-vs-measured resolution match, MD5 duplicates, aHash
  near-duplicate screening — all scripted (`scripts/audit_raw.py`).
- Content: oriented contact sheets inspected frame-by-frame for subject
  (Sultan Hassan vs Al-Rifa'i), people, modern objects, watermarks.
- EXIF: five images carry orientation tag 6; all crops transpose EXIF first.
  (The user's pre-existing 1024 center crops on their PC were NOT used for
  training for this reason plus the contamination fixes below.)

## 3. Curation decisions (Phase 2)
- Excluded 003 (pedestrian crowd + Al-Rifa'i at focal point) and 008 (tourists
  centered in portal). Rationale: `audit/excluded.md`.
- Custom deterministic crop boxes for 001/005/006/023 to remove street-level
  buses/signs, road band, and street lamps while preserving architecture
  (`dataset/crop_policy.json`).
- Captions kept from the manifest (already descriptive, trigger-prefixed);
  single amendment on 005 to match post-crop content. No generic-praise
  language anywhere; no caption teaches people, neighbors, or artifacts.

## 4. Training strategy (Phases 3-4)
- Flux LoRA, rank 16 / alpha 16, lr 1e-4, adamw8bit, flowmatch noise scheduler,
  EMA (decay 0.99), bf16, batch 1, 1500 steps (~58 epochs), caption dropout
  0.05, gradient checkpointing, latent caching, 8-bit model quantization
  (+low_vram for <=16 GB GPUs); fixed sampling seed 42. Exact config:
  `scripts/ai_toolkit_config.yaml` (schema verified against ai-toolkit's
  current Flux example); runners: `scripts/run_training.sh` (>=24 GB GPU) and
  `colab/Sultan_Hassan_Flux_LoRA_Colab.ipynb` (free T4).
- Overfitting controls: low rank, step cap, diverse compositions, dropout,
  no augmentation (determinism first). Trigger `sltnhsn` in 100% of captions.
- **Execution status**: the sandbox has no GPU (2 CPU cores, 1.9 GB RAM). Flux
  cannot train/infer there; the run is prescribed, not faked. On a >=24 GB GPU
  the runner reproduces `lora/sultan_hassan_flux_lora.safetensors`.

## 5. Test set and evaluation (Phases 5-6)
- 5 prompts x fixed seeds 1001-1004 = 20 images, identical sampler settings
  (`scripts/generate_test_set.py`; contract in `prompts_and_seeds.txt`).
- Prompt 5 ("a modern glass office tower") deliberately omits the trigger to
  measure style bleeding in the un-triggered direction.
- Evaluation protocol (vocabulary, proportions, hallucination, style bleeding)
  with per-image score sheets: `evaluation_protocol.md`. Image-level scoring
  must be performed on the generated set; it is not pre-filled here.

## 6. Reproducibility chain
manifest → download_raw.py → audit_raw.py → make_training_set.py →
ai_toolkit_config.yaml / run_training.sh → generate_test_set.py.
Every stage is deterministic (fixed seeds, fixed boxes, no random augmentation).
