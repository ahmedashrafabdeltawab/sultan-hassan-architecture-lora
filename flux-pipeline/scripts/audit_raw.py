#!/usr/bin/env python3
"""[provenance tool, optional] Phase-1 raw-image audit: measured dimensions vs
manifest, md5 duplicates, aHash near-duplicates, labeled contact sheet.
Portable paths via $SH_DATASET_ROOT or sibling 'Sultan_Hassan_FLUX_Dataset'.
Results already shipped in documentation/audit/ - re-running is optional."""
import csv, hashlib, os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.environ.get("SH_DATASET_ROOT") or os.path.join(os.path.dirname(PKG), "Sultan_Hassan_FLUX_Dataset")
RAW = os.path.join(ROOT, "images_raw")
rows = list(csv.DictReader(open(os.path.join(ROOT, "dataset_manifest.csv"), encoding="utf-8-sig")))

def ahash(img, n=8):
    g = img.convert("L").resize((n, n))
    px = list(g.getdata())
    m = sum(px) / len(px)
    return int("".join("1" if p > m else "0" for p in px), 2)

def ham(a, b): return bin(a ^ b).count("1")

recs = []
for r in rows:
    p = os.path.join(RAW, r["original_filename"])
    md5 = hashlib.md5(open(p, "rb").read()).hexdigest()
    with Image.open(p) as im:
        w, h = im.size
        recs.append({**r, "measured": f"{w}x{h}", "md5": md5, "ah": ahash(im)})

lines = ["id  manifest_res  measured_res  match  md5  file"]
for r in recs:
    ok = "YES" if r["original_resolution"].replace(" ", "") == r["measured"] else "NO"
    lines.append(f"{r['id']}  {r['original_resolution']}  {r['measured']}  {ok}  {r['md5'][:10]}  {r['original_filename']}")
lines += ["", "exact md5 duplicates:",
          "  " + (", ".join(f"{a['id']}=={b['id']}" for i, a in enumerate(recs) for b in recs[i+1:] if a["md5"] == b["md5"]) or "  none"),
          "", "near-duplicate candidates (aHash hamming <= 8):",
          "  " + (", ".join(f"{a['id']}~{b['id']}" for i, a in enumerate(recs) for b in recs[i+1:] if ham(a["ah"], b["ah"]) <= 8) or "  none")]
open(os.path.join(HERE, "audit_raw.txt"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))

cols, cell = 4, 400
rowsn = (len(recs) + cols - 1) // cols
sheet = Image.new("RGB", (cols * cell, rowsn * (cell + 28)), "white")
d = ImageDraw.Draw(sheet)
for i, r in enumerate(recs):
    with Image.open(os.path.join(RAW, r["original_filename"])) as im:
        im.thumbnail((cell - 8, cell - 8))
        x, y = (i % cols) * cell, (i // cols) * (cell + 28)
        sheet.paste(im.convert("RGB"), (x + 4, y + 24))
        d.text((x + 6, y + 4), f"{r['id']} {r['category']}", fill="black")
sheet.save(os.path.join(HERE, "audit_contact_sheet.png"))
print("contact sheet saved")
