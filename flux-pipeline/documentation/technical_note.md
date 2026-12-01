# Technical Note — Sultan Hassan Flux LoRA (half-page summary)

**Dataset selection.** 28 curated Commons photographs of the Mosque-Madrasa of
Sultan Hassan were re-acquired via the manifest's exact filenames and verified
pixel-identical in resolution to the manifest (28/28). **Diversity** spans
facades, portal, courtyard, iwans, minarets, dome, interiors, muqarnas, lamps
and cresting, so the concept learns a vocabulary, not one view.
**Near-duplicates** were screened by aHash (none at hamming ≤ 8); upstream
curation had already reduced repeated courtyard/minaret views. Two images were
excluded after visual audit: 003 (pedestrian crowd with Al-Rifa'i's Ottoman
silhouette at the focal point) and 008 (tourists centered in the portal).

**Captioning.** Every caption starts with the trigger `sltnhsn` and describes
only visible architecture (stone massing, window bays, muqarnas portal, iwans,
cresting); generic praise was absent and none was introduced. One caption was
amended post-crop (005). **Trigger choice**: a single rare token avoids
collisions with FLUX's tokenizer vocabulary and isolates the concept.

**Training strategy.** LoRA rank 16/alpha 16 at lr 1e-4 (adamw8bit, EMA 0.99,
flowmatch, bf16, 8-bit quantized base, 1500 steps ≈ 58 epochs, sampling seed
42) keeps capacity low enough to
learn style without memorizing frames; caption dropout 0.05 and composition
diversity further oppose memorization. **Overfitting control** is structural:
step cap + low rank + diverse set; checkpoints every 500 steps allow picking
the last under-trained rather than over-fitted weight. **Hallucination
reduction** comes from clean, high-resolution, EXIF-corrected crops (broken
geometry in training data is a primary hallucination source) and from
excluding contaminated frames; residual risk (invented arches under novel
viewpoints) is expected and must be scored, not assumed away. **Style bleeding**
is evaluated two ways: triggered prompts checked for foreign vocabularies
(Ottoman/Moroccan/Gothic/Mughal), and the un-triggered prompt "a modern glass
office tower" checked for leaked Mamluk elements — with dropout 0.05 and a
16-rank adapter, some leakage at strong stylistic overlap is possible and
would be reported, not hidden.

**Environment honesty.** The assessment sandbox is CPU-only (2 cores, 1.9 GB
RAM): Flux cannot train or infer there. The exact config ships in `scripts/`
with two runners: `run_training.sh` + `generate_test_set.py` on a >=24 GB GPU,
or the self-contained `colab/Sultan_Hassan_Flux_LoRA_Colab.ipynb` on a free
Colab T4 (quantized), which reproduces the same dataset from Commons, trains
the LoRA and generates the 20-image fixed-seed test set.
