"""Bring Codon's screen captures into the manual (after the RNAtwine manual's make-web-images.py).

Codon's shot scripts (bench/wide_shots.sh, bench/slim_shots.sh in the Codon repo), in their manual mode, write each shot
as <name>.png and a manifest.json. This copies them to panel-captures/codon/ (a cache git ignores; names lower-cased, as
a slot name is), writes public/codon/captures-web/<name>.webp for each slot a page places (--all: every capture), no
wider than --max-width (and for each screen the page map lists, src/data/codon/menu-map.json), and records each image's file and pixel size in src/data/codon/image-ratios.json, which the
figures read. Only the WebP images go into the repo, about 46 KB a desktop screen. The manifest's captions go to
src/data/codon/captures.json (a caption in a page's front matter wins). With codon-capture-slots.json (npm run
codon:slots) present, the slots still without a capture and the captures no page uses are listed.

  python3 scripts/codon-images.py --from <dir>     copy a capture run in, then make the web images
  python3 scripts/codon-images.py                  after adding captures by hand
  python3 scripts/codon-images.py --force          redo web images already up to date

Needs Pillow. Nothing is deleted: web images whose PNG is gone are listed as stale.
"""
import argparse
import glob
import json
import os
import shutil

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "panel-captures", "codon")   # the full PNGs, git-ignored
DST = os.path.join(ROOT, "public", "codon", "captures-web")
RATIOS = os.path.join(ROOT, "src", "data", "codon", "image-ratios.json")
CAPTIONS = os.path.join(ROOT, "src", "data", "codon", "captures.json")
SLOTS = os.path.join(ROOT, "codon-capture-slots.json")
MENU_MAP = os.path.join(ROOT, "src", "data", "codon", "menu-map.json")
WEB_QUALITY = 88   # WebP quality: the screen's flat colors and small type stay clean


def slot_of(name):
    return os.path.splitext(os.path.basename(name))[0].lower()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--from", dest="src", help="a capture run's folder: its PNGs and manifest.json are copied in")
    ap.add_argument("--max-width", type=int, default=1640, help="the web images' widest (default 1640, a desktop shot's own)")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--all", action="store_true", help="a web image for every capture, not only the slots a page places")
    a = ap.parse_args()
    os.makedirs(SRC, exist_ok=True)
    os.makedirs(DST, exist_ok=True)

    captions = {}
    if a.src:
        for p in glob.glob(os.path.join(a.src, "*.png")):
            shutil.copy2(p, os.path.join(SRC, slot_of(p) + ".png"))
        man = os.path.join(a.src, "manifest.json")
        if os.path.exists(man):
            with open(man, encoding="utf-8") as f:
                for e in json.load(f).get("shots", []):
                    if e.get("caption"):
                        captions[slot_of(e["name"])] = {"caption": e["caption"]}
    if captions:
        with open(CAPTIONS, "w", encoding="utf-8") as f:
            json.dump(captions, f, indent=1, sort_keys=True)

    wanted = None
    if os.path.exists(SLOTS) and not a.all:
        with open(SLOTS, encoding="utf-8") as f:
            wanted = {s["name"] for s in json.load(f)["slots"]}
        if os.path.exists(MENU_MAP):   # the page map's screens too (MenuMap.astro)
            with open(MENU_MAP, encoding="utf-8") as f:
                wanted |= {s[0] for b in json.load(f)["buttons"].values() for s in b["screens"]}
    ratios = {}
    made = 0
    for p in sorted(glob.glob(os.path.join(SRC, "*.png"))):
        name = slot_of(p)
        if wanted is not None and name not in wanted:
            continue
        out = os.path.join(DST, name + ".webp")
        with Image.open(p) as im:
            w, h = im.size
            if a.force or not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(p):
                img = im.convert("RGB")
                if w > a.max_width:
                    img = img.resize((a.max_width, round(h * a.max_width / w)), Image.LANCZOS)
                img.save(out, "WEBP", quality=WEB_QUALITY, method=6)
                made += 1
        ratios[name] = {"file": name + ".webp", "w": w, "h": h}
    with open(RATIOS, "w", encoding="utf-8") as f:
        json.dump(ratios, f, indent=1, sort_keys=True)
    print(f"{len(glob.glob(os.path.join(SRC, '*.png')))} captures cached, {len(ratios)} in the manual, {made} web images made")

    stale = [os.path.basename(p) for p in glob.glob(os.path.join(DST, "*.webp")) if slot_of(p) not in ratios]
    if stale:
        print("web images no page places now (remove them):", ", ".join(sorted(stale)))
    if os.path.exists(SLOTS):
        with open(SLOTS, encoding="utf-8") as f:
            slots = {s["name"]: s for s in json.load(f)["slots"]}
        pending = [n for n in slots if n not in ratios]
        print(f"slots: {len(slots)}, pending {len(pending)}" + (": " + ", ".join(pending) if pending else ""))


if __name__ == "__main__":
    main()
