#!/usr/bin/env python3
"""[provenance tool, optional] Re-download the 28 raw dataset images from
Wikimedia Commons using dataset_manifest.csv filenames. Portable: looks for a
sibling 'Sultan_Hassan_FLUX_Dataset' folder next to the package root, or uses
$SH_DATASET_ROOT. Not needed for training - the package already ships the
final 26-image training set."""
import csv, os, sys, time, urllib.request, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.environ.get("SH_DATASET_ROOT") or os.path.join(os.path.dirname(PKG), "Sultan_Hassan_FLUX_Dataset")
MANIFEST = os.path.join(ROOT, "dataset_manifest.csv")
OUT = os.path.join(ROOT, "images_raw")
UA = {"User-Agent": "SultanHassanAssessmentDataset/1.0 (ML assessment)"}

def main():
    if not os.path.exists(MANIFEST):
        sys.exit(f"manifest not found at {MANIFEST}; set SH_DATASET_ROOT or skip (optional tool)")
    os.makedirs(OUT, exist_ok=True)
    rows = list(csv.DictReader(open(MANIFEST, encoding="utf-8-sig")))
    log = []
    for r in rows:
        fn = r["original_filename"]
        dest = os.path.join(OUT, fn)
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            log.append(f"SKIP  {r['id']} {fn}")
            continue
        url = "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(fn)
        try:
            req = urllib.request.Request(url, headers=UA)
            data = urllib.request.urlopen(req, timeout=180).read()
            open(dest, "wb").write(data)
            log.append(f"OK    {r['id']} {fn} ({len(data)} bytes)")
        except Exception as e:
            log.append(f"FAIL  {r['id']} {fn} :: {e}")
        time.sleep(0.5)
    open(os.path.join(HERE, "download_log.txt"), "w").write("\n".join(log) + "\n")
    print("\n".join(log))

if __name__ == "__main__":
    main()
