# Dataset Report — Sultan Hassan Flux LoRA

## Provenance
The assessment sandbox could not receive the user's local folder (upload size
limit). The dataset was therefore **reconstructed byte-for-byte from the
supplied `dataset_manifest.csv`**: all 28 originals were re-downloaded from
Wikimedia Commons via `Special:FilePath` using the manifest's exact filenames
(`scripts/download_raw.py`, log in `audit/download_log.txt`). Two files had
been renamed on Commons since curation and were located via the Commons API
(005 → `Egypt_(Cairo)_Mosque_and_Madrasa_of_Sultan_Hassan_(26307030590).jpg`,
011 → `By_ovedc_-_Mosque_of_Sultan_Hasan_-_05.jpg`); bytes were saved under the
manifest names so filenames stay 1:1 with the user's package.

## Counts and integrity
- Manifest rows: 28. Downloaded raws: 28/28.
- Measured pixel dimensions match the manifest **exactly for all 28** (`audit/audit_raw.txt`).
- MD5 exact duplicates: none. aHash near-duplicate candidates (hamming ≤ 8): none.
- Short side < 1024 px: none (026 was already excluded during upstream curation).
- EXIF orientation tag 6 (90° CW) found on 009, 010, 011, 029, 032. All training
  crops are EXIF-transposed first; without this those five would train sideways.

## Content audit (visual, from oriented contact sheets — `audit/*.png`)
- **Subject**: all 28 frames depict the Mosque-Madrasa of Sultan Hassan.
- **Al-Rifa'i Mosque**: present only in 003 (Ottoman dome + pencil minarets at
  the street's vanishing point) → 003 excluded from training.
- **People**: 003 (crowd, excluded), 008 (three tourists at frame centre,
  excluded). Tiny figures in 012/016/020/027 fall outside the crop window
  (verified geometrically). Residual negligible silhouettes at the very bottom
  edge of 018 only.
- **Modern objects**: 001 buses/road signs (removed by custom crop), 005 road
  band (removed), 006 street lamp (removed by left-aligned crop), 023 large
  lamp pole (removed by custom crop; one tiny distant lamp remains, negligible).
- **Watermarks / text overlays**: none detected. 006 has a mild lens-flare
  streak (accepted, photographic artifact).

## Final training set: 26 images
Excluded from training (kept in audit record only): **003, 008** — see
`audit/excluded.md`. Crops: 1024×1024, EXIF-corrected; default centered square;
documented custom boxes for 001/005/006/023 (`dataset/crop_policy.json`,
implemented in `scripts/make_training_set.py`). Captions: manifest captions,
one amendment (005: "Cairo skyline" dropped to match post-crop content).
Every caption begins with the trigger token `sltnhsn` and describes visible
architecture only — no generic praise phrases.

## Architectural coverage (final 26)
| Element | Images |
| --- | --- |
| Exterior facades / massing | 001, 005, 006 |
| Monumental entrance portal | 002, 011, 012 (+ carved detail 009, 010) |
| Courtyard | 004, 013, 016, 020 |
| Iwans | 017, 018, 020 |
| Minarets | 023, 024, 025 |
| Dome | 001, 005, 023, 025 |
| Interior spaces / details | 027, 028, 031, 032, 033 |
| Ornaments / ablaq / rosettes | 007, 009, 010, 021, 028 |
| Muqarnas | 011, 012, 021, 028 |
| Hanging lamps | 002, 020, 029, 030, 033 |
| Vertical window bays | 006, 021, 031 |
| Roofline cresting | 001, 005, 006, 023, 025 |
| Massive plain stone walls | pervasive |

Coverage is diverse across exterior, portal, courtyard, iwan, minaret/dome and
interior/ornament views; no single composition dominates (largest category,
interior details, is 5/26).

## Licensing
Sources and photographers as recorded in the manifest are listed in
`attribution.md`. Most are Wikimedia Commons uploads under free licenses;
verify each file's license page on Commons before any redistribution.
