#!/usr/bin/env python3
"""[provenance tool, optional] Rebuild dataset/images + dataset/captions from
raw photographs (needs $SH_DATASET_ROOT or sibling 'Sultan_Hassan_FLUX_Dataset'
with images_raw/). The package already ships the final 26-image training set,
so you normally do NOT need this. Documented crop boxes identical to shipped
dataset/crop_policy.json."""
import csv, json, os
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.environ.get("SH_DATASET_ROOT") or os.path.join(os.path.dirname(PKG), "Sultan_Hassan_FLUX_Dataset")
RAW = os.path.join(ROOT, "images_raw")
IMG = os.path.join(PKG, "dataset", "images")
CAP = os.path.join(PKG, "dataset", "captions")
EXCLUDE = {"003", "008"}
CAPTION_FIX = {"005": "sltnhsn, elevated exterior view of the Mosque-Madrasa of Sultan Hassan, massive stone complex, central dome, tall minarets, Mamluk architecture"}

def custom_box(i, W, H):
    if i == "001": return (0, 0, W, int(0.80 * H))
    if i == "005": return (int(0.215 * W), int(0.02 * H), int(0.80 * W), int(0.80 * H))
    if i == "006": return (0, 0, H, H)
    if i == "023": return (int(0.2333 * W), 0, int(0.90 * W), H)
    return None

rows = list(csv.DictReader(open(os.path.join(ROOT, "dataset_manifest.csv"), encoding="utf-8-sig")))
os.makedirs(IMG, exist_ok=True); os.makedirs(CAP, exist_ok=True)
policy, made = {}, 0
for r in rows:
    i = r["id"]
    if i in EXCLUDE: continue
    with Image.open(os.path.join(RAW, r["original_filename"])) as im:
        im = ImageOps.exif_transpose(im)
        W, H = im.size
        box = custom_box(i, W, H)
        if box is None:
            s = min(W, H)
            box = ((W - s) // 2, (H - s) // 2, (W - s) // 2 + s, (H - s) // 2 + s)
            kind = "center_square"
        else:
            kind = "custom"
        x0, y0, x1, y1 = box
        w, h = x1 - x0, y1 - y0
        s = min(w, h)
        sx, sy = x0 + (w - s) // 2, y0 + (h - s) // 2
        im.crop((sx, sy, sx + s, sy + s)).resize((1024, 1024), Image.LANCZOS).convert("RGB").save(
            os.path.join(IMG, r["original_filename"]), quality=92)
    policy[i] = {"kind": kind, "oriented_size": [W, H], "box": list(box)}
    open(os.path.join(CAP, os.path.splitext(r["original_filename"])[0] + ".txt"), "w").write(
        (CAPTION_FIX.get(i, r["caption"])) + "\n")
    made += 1
json.dump(policy, open(os.path.join(PKG, "dataset", "crop_policy.json"), "w"), indent=2)
print(f"wrote {made} training images + captions; excluded {sorted(EXCLUDE)}")
