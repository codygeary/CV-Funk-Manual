"""The Codon manual's front-page images, from the capture cache (panel-captures/codon/<slot>.png), as WebP in
public/codon/landing/: each instrument playing, its own picture cut from its MODEL screen (channel I's), each effect staged
at its best as VIEW shows it full screen (wide_shots' landing shots), and Fuzzy's eight pedals cut whole from VIEW's
picture of each circuit. A short hash of each image goes to src/data/codon/landing.json, so a changed image gets a new URL.

  python3 scripts/codon-landing.py
"""
import hashlib
import json
import os

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "panel-captures", "codon")
OUT = os.path.join(ROOT, "public", "codon", "landing")
WEB_QUALITY = 88
# Channel I's picture on a MODEL capture (1920 x 640, the screen at 2x), inside its outline.
INSTRUMENT_PICTURE = (10, 14, 742, 284)
INSTRUMENTS = ["ouros", "vega", "zephyr", "mala", "flute", "twang", "glass", "alloy"]
# Each effect full screen, staged at its best: VIEW's FX picture in its bezel (desktop captures, 1920 x 640).
EFFECTS = ["hotpot", "tridelay", "haze", "fuzzy", "tatami", "dusk", "volvox"]
# Fuzzy's circuits: the pedal on VIEW's picture of each (view-fx-fuzzy-<circuit>, 1920 x 640), inside the bezel.
FUZZY_CIRCUITS = ["splutter", "rasp", "sustainer", "kaleido", "roundhouse", "buzzsaw", "kaiju", "hornet"]
FUZZY_PEDAL = (290, 50, 690, 618)


VERSIONS = os.path.join(ROOT, "src", "data", "codon", "landing.json")
versions = {}


def save(im, name):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name + ".webp")
    im.save(path, "WEBP", quality=WEB_QUALITY, method=6)
    with open(path, "rb") as f:
        versions[name] = hashlib.sha1(f.read()).hexdigest()[:8]
    print(f"{os.path.relpath(path, ROOT)} {im.size[0]}x{im.size[1]}")


def main():
    for name in INSTRUMENTS:
        save(Image.open(os.path.join(CACHE, "landing-inst-" + name + ".png")).convert("RGB").crop(INSTRUMENT_PICTURE), "inst-" + name)
    for name in EFFECTS:
        save(Image.open(os.path.join(CACHE, "landing-fx-" + name + ".png")).convert("RGB"), "fx-" + name)
    # Harmony at work: channel II's Harmony view, both channels' lines moving over the chords.
    save(Image.open(os.path.join(CACHE, "landing-harmony.png")).convert("RGB"), "harmony")
    for name in FUZZY_CIRCUITS:
        save(Image.open(os.path.join(CACHE, "view-fx-fuzzy-" + name + ".png")).convert("RGB").crop(FUZZY_PEDAL), "fx-fuzzy-" + name)
    with open(VERSIONS, "w") as f:
        json.dump(versions, f, indent=1, sort_keys=True)
        f.write("\n")


if __name__ == "__main__":
    main()
