"""The Codon manual's front-page images, from the capture cache (panel-captures/codon/<slot>.png), as WebP in
public/codon/landing/: each instrument's own picture cut from its MODEL screen (channel I's half of the picture band),
the effects' scenes as VIEW shows them full screen, every one the same way, and Fuzzy's eight pedals cut whole from VIEW's
picture of each circuit.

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
# Each effect full screen: VIEW's FX picture in its bezel (desktop captures, 1920 x 640).
EFFECTS = {"hotpot": "view-fx-5", "tridelay": "view-fx-2", "haze": "view-fx-3", "tatami": "view-fx-4",
           "dusk": "view-fx-dusk", "volvox": "view-fx-volvox"}
# Fuzzy's circuits: the pedal on VIEW's picture of each (view-fx-fuzzy-<circuit>, 1920 x 640), inside the bezel.
FUZZY_CIRCUITS = ["splutter", "rasp", "sustainer", "kaleido", "roundhouse", "buzzsaw", "kaiju", "hornet"]
FUZZY_PEDAL = (290, 50, 690, 618)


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
    for name in FUZZY_CIRCUITS:
        save(Image.open(os.path.join(CACHE, "view-fx-fuzzy-" + name + ".png")).convert("RGB").crop(FUZZY_PEDAL), "fx-fuzzy-" + name)


if __name__ == "__main__":
    main()
