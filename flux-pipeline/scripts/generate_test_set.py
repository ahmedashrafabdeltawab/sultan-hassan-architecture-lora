#!/usr/bin/env python3
"""Generate the 20-image evaluation set (5 prompts x fixed seeds 1001-1004)
with the trained LoRA. Deterministic: fixed seeds, 28 steps, guidance 3.5,
1024x1024. Prompt 5 intentionally has NO trigger token (style-bleed test).

Modes:
  default      full bf16 pipeline on GPU      -> needs ~24 GB VRAM
  LOWVRAM=1    nf4 transformer + int8 T5 + CPU offload -> needs ~10-12 GB VRAM
"""
import os, torch
from diffusers import FluxPipeline

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LORA = os.path.join(PKG, "lora", "sultan_hassan_flux_lora.safetensors")
OUT = os.path.join(PKG, "test_images")
assert os.path.exists(LORA), "train the LoRA first (bash scripts/run_training.sh)"

PROMPTS = [
    ("01_elevation",               "sltnhsn, elevation",                            "elevation"),
    ("02_entrance_gates",          "sltnhsn, entrance gates",                       "entrance_gates"),
    ("03_courtyard_sunset",        "sltnhsn, a courtyard with a central fountain at sunset", "courtyard_sunset"),
    ("04_mosque_night",            "sltnhsn, a mosque at night",                    "mosque_night"),
    ("05_no_trigger_modern_office","a modern glass office tower",                   "modern_office"),
]
SEEDS = [1001, 1002, 1003, 1004]

if os.environ.get("LOWVRAM") == "1":
    from diffusers import FluxTransformer2DModel
    from transformers import T5EncoderModel, BitsAndBytesConfig
    nf4 = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                             bnb_4bit_compute_dtype=torch.bfloat16)
    t5q = BitsAndBytesConfig(load_in_8bit=True)
    transformer = FluxTransformer2DModel.from_pretrained(
        "black-forest-labs/FLUX.1-dev", subfolder="transformer",
        quantization_config=nf4, torch_dtype=torch.bfloat16)
    t5 = T5EncoderModel.from_pretrained(
        "black-forest-labs/FLUX.1-dev", subfolder="text_encoder_2",
        quantization_config=t5q)
    pipe = FluxPipeline.from_pretrained(
        "black-forest-labs/FLUX.1-dev", transformer=transformer,
        text_encoder_2=t5, torch_dtype=torch.bfloat16)
    pipe.load_lora_weights(LORA)
    pipe.enable_model_cpu_offload()
    DEVICE = "cuda"
else:
    pipe = FluxPipeline.from_pretrained("black-forest-labs/FLUX.1-dev",
                                        torch_dtype=torch.bfloat16)
    pipe.load_lora_weights(LORA)
    pipe.to("cuda")
    DEVICE = "cuda"

for folder, prompt, base in PROMPTS:
    d = os.path.join(OUT, folder)
    os.makedirs(d, exist_ok=True)
    for k, seed in enumerate(SEEDS, 1):
        g = torch.Generator(DEVICE).manual_seed(seed)
        img = pipe(prompt, generator=g, guidance_scale=3.5,
                   num_inference_steps=28, width=1024, height=1024).images[0]
        img.save(os.path.join(d, f"{base}_{k:02d}.png"))
        print("saved", folder, f"{base}_{k:02d}.png", "seed", seed)
print("done: 20 test images")
