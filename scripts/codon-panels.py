"""The Codon manual's panel images: the renders from scripts/codon-panels.sh with real screens in place of the blank
ones screenshot mode draws (it has no running module), as WebP for both themes.

Two sets come out of one render:
  public/codon/panel/  the panel page's images (its PanelMap), Codon's screen at rest, at 30 px an HP
  public/codon/hero/   the landing page's hero images, both modules at the render's full size, each screen a picture
                       chosen to show the module off

The screens' places come from src/data/codon/panel.json (written from the widgets' own layout by Codon's
bench/manual_data.cpp), the screens themselves from the capture cache (panel-captures/codon/<slot>.png).

  python3 scripts/codon-panels.py [--screen start] [--hero-codon view-fx-2] [--hero-slim slim-view-ridges-full]
"""
import argparse
import json
import os

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RENDERS = os.path.join(ROOT, "panel-captures", "codon-panels")
CACHE = os.path.join(ROOT, "panel-captures", "codon")
OUT_PANEL = os.path.join(ROOT, "public", "codon", "panel")
OUT_HERO = os.path.join(ROOT, "public", "codon", "hero")
PANEL = os.path.join(ROOT, "src", "data", "codon", "panel.json")
WEB_QUALITY = 90
PANEL_PX_PER_HP = 30          # the panel page's images: Codon 960 px wide, the Slim 480
HP_MM = 5.08


def shot(name):
    return Image.open(os.path.join(CACHE, name + ".png")).convert("RGB")


def with_screen(im, width_mm, screen, picture):
    """The render with `picture` in its screen's rectangle (mm to the render's pixels)."""
    k = im.size[0] / width_mm
    box = (round(screen["x"] * k), round(screen["y"] * k), round((screen["x"] + screen["w"]) * k), round((screen["y"] + screen["h"]) * k))
    out = im.copy()
    out.paste(picture.resize((box[2] - box[0], box[3] - box[1]), Image.LANCZOS), box[:2])
    return out


def save(im, folder, name):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, name + ".webp")
    im.save(path, "WEBP", quality=WEB_QUALITY, method=6)
    print(f"{os.path.relpath(path, ROOT)} {im.size[0]}x{im.size[1]}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--screen", default="start", help="the capture on Codon's screen in the panel page's images")
    ap.add_argument("--hero-codon", default="view-fx-2", help="the capture on Codon's screen in its hero image (VIEW's Tri-Delay: an effect's own page keeps its columns up)")
    ap.add_argument("--hero-slim", default="slim-view-ridges-full", help="the capture on the Slim's screen in its hero image")
    a = ap.parse_args()
    with open(PANEL, encoding="utf-8") as f:
        layout = json.load(f)
    codon_w, slim = layout["w"], layout["slim"]
    for theme in ("light", "dark"):
        src = os.path.join(RENDERS, theme, "CVfunkCodon", "Codon.png")
        if os.path.exists(src):
            im = Image.open(src).convert("RGB")
            panel = with_screen(im, codon_w, layout["screen"], shot(a.screen))
            hp = round(codon_w / HP_MM)
            panel = panel.resize((hp * PANEL_PX_PER_HP, round(panel.size[1] * hp * PANEL_PX_PER_HP / panel.size[0])), Image.LANCZOS)
            save(panel, OUT_PANEL, f"codon-{theme}")
            save(with_screen(im, codon_w, layout["screen"], shot(a.hero_codon)), OUT_HERO, f"codon-{theme}")
        else:
            print("no render:", src)
        src = os.path.join(RENDERS, theme, "CVfunkCodon", "CodonSlim.png")
        if os.path.exists(src):
            im = Image.open(src).convert("RGB")
            hp = round(slim["w"] / HP_MM)
            save(im.resize((hp * PANEL_PX_PER_HP, round(im.size[1] * hp * PANEL_PX_PER_HP / im.size[0])), Image.LANCZOS), OUT_PANEL, f"codon-slim-{theme}")
            save(with_screen(im, slim["w"], slim["screen"], shot(a.hero_slim)), OUT_HERO, f"codon-slim-{theme}")
        else:
            print("no render:", src)


if __name__ == "__main__":
    main()
