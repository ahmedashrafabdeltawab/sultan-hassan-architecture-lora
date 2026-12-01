# lora/

Expected artifact: **sultan_hassan_flux_lora.safetensors**

**Status: not present in this package copy.** The assessment sandbox is
CPU-only (verified: no CUDA device, 2 cores, 1.9 GB RAM), so Flux LoRA
training could not be executed here and no weights file is shipped or faked.

Produce it verbatim on a GPU host (>= 24 GB VRAM) with:

```bash
bash scripts/run_training.sh
```

which clones ostris/ai-toolkit, builds the training folder from
`dataset/`, trains with the exact settings in
`documentation/training_settings.txt` (seed 42, 1500 steps, rank 16), and
copies the final checkpoint to `lora/sultan_hassan_flux_lora.safetensors`.
