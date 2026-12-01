# Evaluation Protocol (to be applied to the 20 generated images)

Score each image 1-5 per axis; record in the sheet below. Status: protocol is
final; scoring rows are intentionally blank — the sandbox has no GPU, so no
generated images exist here and no scores are fabricated.

## Axes
1. **Architectural vocabulary** — plain massive stone walls; vertical window
   bays; muqarnas portal; iwans; roofline cresting; Mamluk minaret/dome forms.
2. **Proportions** — portal height/width ratio; window-bay rhythm; minaret
   slenderness; courtyard scale; dome/minaret relationship; overall massing.
3. **Hallucination** — invented/broken arches, impossible windows, distorted
   minarets, duplicated elements, impossible geometry, random ornament.
4. **Style bleeding (triggered)** — absence of Moroccan/Ottoman/Gothic/Mughal
   or generic-fantasy-Islamic elements.
5. **Style bleeding (un-triggered, prompt 5 only)** — the modern glass tower
   must NOT acquire Mamluk cresting/muqarnas/stone-massing traits.

## Sheet
| File | Vocabulary | Proportions | Hallucination | Style bleed | Notes |
| --- | --- | --- | --- | --- | --- |
| 01_elevation/elevation_01.png |  |  |  |  |  |
| 01_elevation/elevation_02.png |  |  |  |  |  |
| 01_elevation/elevation_03.png |  |  |  |  |  |
| 01_elevation/elevation_04.png |  |  |  |  |  |
| 02_entrance_gates/entrance_gates_01.png |  |  |  |  |  |
| 02_entrance_gates/entrance_gates_02.png |  |  |  |  |  |
| 02_entrance_gates/entrance_gates_03.png |  |  |  |  |  |
| 02_entrance_gates/entrance_gates_04.png |  |  |  |  |  |
| 03_courtyard_sunset/courtyard_sunset_01.png |  |  |  |  |  |
| 03_courtyard_sunset/courtyard_sunset_02.png |  |  |  |  |  |
| 03_courtyard_sunset/courtyard_sunset_03.png |  |  |  |  |  |
| 03_courtyard_sunset/courtyard_sunset_04.png |  |  |  |  |  |
| 04_mosque_night/mosque_night_01.png |  |  |  |  |  |
| 04_mosque_night/mosque_night_02.png |  |  |  |  |  |
| 04_mosque_night/mosque_night_03.png |  |  |  |  |  |
| 04_mosque_night/mosque_night_04.png |  |  |  |  |  |
| 05_no_trigger_modern_office/modern_office_01.png | n/a | n/a |  | BLEED CHECK |  |
| 05_no_trigger_modern_office/modern_office_02.png | n/a | n/a |  | BLEED CHECK |  |
| 05_no_trigger_modern_office/modern_office_03.png | n/a | n/a |  | BLEED CHECK |  |
| 05_no_trigger_modern_office/modern_office_04.png | n/a | n/a |  | BLEED CHECK |  |

Pass criteria: triggered images should show Sultan Hassan vocabulary with no
foreign style as dominant read; prompt-5 images should read as a generic
modern tower with at most negligible stone-texture residue. Any broken or
impossible geometry is logged verbatim in Notes.
