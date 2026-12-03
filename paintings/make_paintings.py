"""Cuts Sasha's ink paintings off the paper: white ink on a transparent ground,
so the game can tint each one in its level colour (CSS mask).
Run from the DEMO folder:  python3 paintings/make_paintings.py
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent
SRC, OUT = ROOT / "photos", ROOT.parent / "assets"

# name: (photo, crop box, regions to blank out in photo coords)
CUTS = {
    "pause":   ("fist.jpg",   (0, 400, 1400, 1780), []),
    "figure":  ("figure.jpg", (150, 540, 1480, 1630), [(0, 0, 340, 790)]),
    "eye":     ("glyphs.jpg", (140, 270, 740, 1040), []),
    "cup":     ("glyphs.jpg", (750, 390, 1420, 1250), []),
    "wall":    ("glyphs.jpg", (1415, 430, 1975, 1120), []),
}


def cut(photo, box, blanks):
    im = Image.open(SRC / photo).convert("L").crop(box)
    a = np.asarray(im).astype(float)
    # paper brightness varies with the lighting: compare each pixel to its local paper
    paper = np.asarray(im.filter(ImageFilter.MaxFilter(41)).filter(ImageFilter.GaussianBlur(40))).astype(float)
    ink = np.clip((paper - a) / np.maximum(paper * .62, 1), 0, 1)
    ink = np.clip((ink - .22) / .6, 0, 1) ** .85  # drop paper grain, keep dry-brush edges
    alpha = Image.fromarray((ink * 255).astype("uint8"))
    for b in blanks:  # strokes that belong to a neighbouring painting
        alpha.paste(0, (b[0] - box[0], b[1] - box[1], b[2] - box[0], b[3] - box[1]))
    out = Image.new("RGBA", im.size, (255, 255, 255, 0))
    out.putalpha(alpha)
    out = out.crop(alpha.point(lambda v: 255 if v > 40 else 0).getbbox())
    out.thumbnail((900, 900), Image.LANCZOS)
    return out


OUT.mkdir(exist_ok=True)
for name, (photo, box, blanks) in CUTS.items():
    img = cut(photo, box, blanks)
    img.save(OUT / f"paint-{name}.webp", quality=90)
    # preview on ink, the way the game shows it
    prev = Image.new("RGB", img.size, (18, 17, 17))
    prev.paste(img, (0, 0), img)
    prev.save(ROOT / f"preview-{name}.jpg", quality=85)
    print(name, img.size)
