"""The logo range: same DEM, a different eye for each level.
Run from the DEMO folder:  python3 logo/make_eye_range.py
In:  logo/eyes/src/eye-01..04.webp (iris photos on black) + assets/iris.png (the original, eye 00)
Out: logo/eyes/eye-0N.png         transparent iris cutouts
     logo/range/demo-logo-0N.jpg  DEM + that eye, on ink
     logo/range/range.jpg         all five stacked
     assets/eye-0N.webp           small discs for the game
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC, EYES, RANGE, ASSETS = ROOT / "logo/eyes/src", ROOT / "logo/eyes", ROOT / "logo/range", ROOT / "assets"
NYGHT = Path.home() / "Downloads/nyght_serif/fonts/TTF/NyghtSerif-Dark.ttf"
INK, PAPER = (18, 17, 17), (253, 250, 250)
NAMES = {0: "original", 1: "the-pause", 2: "the-rewrite", 3: "the-window", 4: "the-free-things"}


def find_circle(im):
    """Centre + radius of the bright iris disc on a black ground."""
    g = im.convert("L").filter(ImageFilter.GaussianBlur(2))
    m = g.point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MinFilter(9))  # drop stray hairs
    a = np.asarray(m) > 0
    ys, xs = np.nonzero(a)
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    r = min(xs.max() - xs.min(), ys.max() - ys.min()) / 2
    return cx, cy, r * .985  # stay just inside the soft rim


def disc(im, cx, cy, r, d):
    crop = im.convert("RGB").crop((int(cx - r), int(cy - r), int(cx + r), int(cy + r))).resize((d, d), Image.LANCZOS)
    ss = 4
    m = Image.new("L", (d * ss, d * ss), 0)
    ImageDraw.Draw(m).ellipse((0, 0, d * ss - 1, d * ss - 1), fill=255)
    crop.putalpha(m.resize((d, d), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.6)))
    return crop


def wordmark(eye, size=900):
    font = ImageFont.truetype(str(NYGHT), size)
    ob = font.getbbox("O")
    o_h, o_w = ob[3] - ob[1], ob[2] - ob[0]
    d = int(o_h * 1.05)
    img = Image.new("RGBA", (int(font.getlength("DEM") + o_w + size * .2), int(size * 1.4)), (0, 0, 0, 0))
    ImageDraw.Draw(img).text((0, 0), "DEM", font=font, fill=PAPER + (255,))
    e = eye.resize((d, d), Image.LANCZOS)
    img.alpha_composite(e, (int(font.getbbox("DEM")[2] + size * .012), int(ob[1] + (o_h - d) / 2)))
    return img.crop(img.getbbox())


for p in (EYES, RANGE):
    p.mkdir(parents=True, exist_ok=True)

eyes = {0: disc(Image.open(ASSETS / "iris.png"), 512.5, 513, 384, 1024)}
for n in range(1, 5):
    im = Image.open(SRC / f"eye-0{n}.webp")
    cx, cy, r = find_circle(im)
    print(n, im.size, round(cx), round(cy), round(r))
    eyes[n] = disc(im, cx, cy, r, 1024)

marks = []
for n, e in eyes.items():
    e.save(EYES / f"eye-0{n}-{NAMES[n]}.png")
    e.resize((256, 256), Image.LANCZOS).save(ASSETS / f"eye-0{n}.webp", quality=88)
    mark = wordmark(e)
    marks.append(mark)
    c = Image.new("RGB", (3000, 1500), INK)
    w = int(3000 * .72); h = int(mark.height * w / mark.width)
    c.paste(mark.resize((w, h), Image.LANCZOS), ((3000 - w) // 2, (1500 - h) // 2), mark.resize((w, h), Image.LANCZOS))
    c.save(RANGE / f"demo-logo-0{n}-{NAMES[n]}.jpg", quality=94)

# the range, stacked
w = 1800
rows = [m.resize((w, int(m.height * w / m.width)), Image.LANCZOS) for m in marks]
gap = 110
H = sum(r.height for r in rows) + gap * (len(rows) + 1)
sheet = Image.new("RGB", (w + 2 * 300, H), INK)
y = gap
for r in rows:
    sheet.paste(r, (300, y), r); y += r.height + gap
sheet.save(RANGE / "range.jpg", quality=92)
print("done")
