"""The Codon manual's front-page images, from the capture cache (panel-captures/codon/<slot>.png), as WebP in
public/codon/landing/: each instrument's own picture cut from its MODEL screen (channel I's half of the picture band),
and the effects' scenes as VIEW shows them full screen.

  python3 scripts/codon-landing.py
"""
import os

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "panel-captures", "codon")
OUT = os.path.join(ROOT, "public", "codon", "landing")
WEB_QUALITY = 88
# Channel I's picture on a MODEL capture (1640 x 640, the screen at 2x), inside its outline.
INSTRUMENT_PICTURE = (10, 14, 600, 282)
INSTRUMENTS = {"ouros": "inst-ouros", "vega": "inst-vega", "zephyr": "inst-zephyr", "mala": "inst-mala",
               "flute": "inst-flute", "twang": "inst-twang", "glass": "inst-glass", "alloy": "inst-alloy"}
# The effects full screen: VIEW's FX picture in its bezel, and Tri-Delay's page at rest.
EFFECTS = {"tridelay": "fx-delay-underwater", "hotpot": "view-fx-5", "haze": "view-fx-3", "tatami": "view-fx-4", "fuzzy": "view-fx-1"}
# Dusk's and Volvox's picture bands on their pages (desktop captures, 1920 x 640), the CODER card left out: panoramas under
# the others.
BANDS = {"dusk": ("fx-dusk-wash", (0, 0, 1512, 290)), "volvox": ("fx-volvox", (0, 0, 1512, 290))}


def save(im, name):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name + ".webp")
    im.save(path, "WEBP", quality=WEB_QUALITY, method=6)
    print(f"{os.path.relpath(path, ROOT)} {im.size[0]}x{im.size[1]}")


def main():
    for name, slot in INSTRUMENTS.items():
        save(Image.open(os.path.join(CACHE, slot + ".png")).convert("RGB").crop(INSTRUMENT_PICTURE), "inst-" + name)
    for name, slot in EFFECTS.items():
        save(Image.open(os.path.join(CACHE, slot + ".png")).convert("RGB"), "fx-" + name)
    for name, (slot, box) in BANDS.items():
        save(Image.open(os.path.join(CACHE, slot + ".png")).convert("RGB").crop(box), "fx-" + name)


if __name__ == "__main__":
    main()
