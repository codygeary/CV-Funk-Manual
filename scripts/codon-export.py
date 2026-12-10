"""A shareable copy of the Codon manual that opens from a folder, with no server and nothing online: the site built
with its base at the root, the Codon pages and the fonts they use copied out, every root link rewritten as a relative
one (a folder's link to its index.html, since a browser opening files shows a folder as a listing), and the whole
zipped. Double-click "Open the Codon manual.html" in the unzipped folder.

  python3 scripts/codon-export.py OUT_DIR        (writes OUT_DIR/codon-manual/ and OUT_DIR/codon-manual.zip)
"""
import os
import re
import shutil
import subprocess
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")
NAME = "codon-manual"
KEEP = ("codon", "fonts")   # all the Codon pages reach outside /codon/
START = "Open the Codon manual.html"
# A root link: in an attribute, a srcset, a CSS url() or a script string, starting at one of the kept folders.
ROOT_LINK = re.compile(r'(?<=["\'(\s,=])/((?:' + "|".join(KEEP) + r')/[^"\'()\s,]*)')
FOLDER_LINK = re.compile(r'(href=")((?!https?:|mailto:|#)[^"#?]*/)(#[^"]*)?"')


def relative(html, depth):
    up = "../" * depth

    def fix(m):
        path = m.group(1)
        if path.endswith("/"):
            path += "index.html"
        elif "#" in path and path.split("#")[0].endswith("/"):
            a, b = path.split("#", 1)
            path = a + "index.html#" + b
        return up + path
    html = ROOT_LINK.sub(fix, html)
    # The pages' own relative links to a folder (../generate/, ../fuzzy/#circuits) the same way.
    return FOLDER_LINK.sub(lambda m: m.group(1) + m.group(2) + "index.html" + (m.group(3) or "") + '"', html)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    out_dir = os.path.abspath(sys.argv[1])
    env = dict(os.environ, BASE="/")
    subprocess.run(["npm", "run", "build"], cwd=ROOT, env=env, check=True, stdout=subprocess.DEVNULL)
    site = os.path.join(out_dir, NAME)
    if os.path.exists(site):
        shutil.rmtree(site)
    for folder in KEEP:
        shutil.copytree(os.path.join(DIST, folder), os.path.join(site, folder))
    pages = 0
    for here, _, files in os.walk(os.path.join(site, "codon")):
        for f in files:
            if f.endswith(".html"):
                p = os.path.join(here, f)
                depth = os.path.relpath(p, site).count(os.sep)
                with open(p, encoding="utf-8") as fh:
                    html = fh.read()
                with open(p, "w", encoding="utf-8") as fh:
                    fh.write(relative(html, depth))
                pages += 1
    with open(os.path.join(site, START), "w", encoding="utf-8") as fh:
        fh.write('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=codon/index.html">'
                 '<title>Codon manual</title><a href="codon/index.html">Open the Codon manual</a>\n')
    zip_path = os.path.join(out_dir, NAME + ".zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for here, _, files in os.walk(site):
            for f in files:
                p = os.path.join(here, f)
                z.write(p, os.path.relpath(p, out_dir))
    size = os.path.getsize(zip_path) / 1e6
    print(f"{pages} pages in {site}\n{zip_path} {size:.1f} MB")


if __name__ == "__main__":
    main()
