#!/usr/bin/env python3
"""ai-toolkit expects image+caption pairs in ONE folder. This copies the
audited dataset (dataset/images + dataset/captions) into ./sh_dataset with
matching stems. Run from the package root before training."""
import os, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_I = os.path.join(ROOT, "dataset", "images")
SRC_C = os.path.join(ROOT, "dataset", "captions")
DST = os.path.join(os.getcwd(), "sh_dataset")
os.makedirs(DST, exist_ok=True)
n = 0
for img in sorted(os.listdir(SRC_I)):
    if not img.lower().endswith((".jpg", ".jpeg", ".png")):
        continue
    stem = os.path.splitext(img)[0]
    cap = stem + ".txt"
    assert os.path.exists(os.path.join(SRC_C, cap)), f"missing caption for {img}"
    shutil.copy2(os.path.join(SRC_I, img), os.path.join(DST, img))
    shutil.copy2(os.path.join(SRC_C, cap), os.path.join(DST, cap))
    n += 1
print(f"prepared {n} image+caption pairs in {DST}")
