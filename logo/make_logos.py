"""Builds the DEMO logo files: Nyght Serif 'DEM' + the iris as the O.
Run from the DEMO folder:  python3 logo/make_logos.py
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "logo"
NYGHT = Path.home() / "Downloads/nyght_serif/fonts/TTF/NyghtSerif-Dark.ttf"
SANS = "/System/Library/Fonts/HelveticaNeue.ttc"  # stand-in for Inter (CRACY label)

INK, PAPER = (18, 17, 17), (253, 250, 250)

# iris: measured from assets/iris.png (1024px): centre (512, 513), radius ~387
iris_src = Image.open(ROOT / "assets/iris.png").convert("RGB")
CX, CY, R = 512.5, 513, 384


def iris_disc(d):
    """Iris cropped to a circle of diameter d, with a soft alpha edge."""
    box = (CX - R, CY - R, CX + R, CY + R)
    crop = iris_src.crop(tuple(int(round(v)) for v in box)).resize((d, d), Image.LANCZOS)
    ss = 4
    m = Image.new("L", (d * ss, d * ss), 0)
    ImageDraw.Draw(m).ellipse((0, 0, d * ss - 1, d * ss - 1), fill=255)
    m = m.resize((d, d), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
    crop.putalpha(m)
    return crop


def wordmark(fg, size=900, cracy=False):
    """Transparent RGBA wordmark, tightly cropped."""
    font = ImageFont.truetype(str(NYGHT), size)
    # where would a real O sit? use its box to place and size the iris
    o_left = font.getlength("DEM") + font.getbbox("O")[0]
    ob = font.getbbox("O")
    o_h = ob[3] - ob[1]
    o_w = ob[2] - ob[0]
    d = int(o_h * 1.05)  # a circle needs a touch of overshoot to look as tall as the caps
    W = int(font.getlength("DEM") + o_w + size * .2)
    H = int(size * 1.4)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    dr.text((0, 0), "DEM", font=font, fill=fg + (255,))
    m_right = font.getbbox("DEM")[2]
    ox = int(m_right + size * .012)  # optical gap: round letters sit closer
    oy = int(ob[1] + (o_h - d) / 2)
    disc = iris_disc(d)
    img.alpha_composite(disc, (ox, oy))
    if cracy:
        f2 = ImageFont.truetype(SANS, int(d * .072), index=10)  # Helvetica Neue Medium
        cx, cy = ox + d / 2, oy + d / 2
        dr.text((cx, cy), "CRACY", font=f2, fill=PAPER + (255,), anchor="mm")
    return img.crop(img.getbbox())


def place(mark, bg, canvas=(3000, 1500), scale=.72):
    c = Image.new("RGB", canvas, bg)
    w = int(canvas[0] * scale)
    h = int(mark.height * w / mark.width)
    m = mark.resize((w, h), Image.LANCZOS)
    c.paste(m, ((canvas[0] - w) // 2, (canvas[1] - h) // 2), m)
    return c


OUT.mkdir(exist_ok=True)
dark = wordmark(PAPER)
light = wordmark(INK)
cracy = wordmark(PAPER, cracy=True)

place(dark, INK).save(OUT / "demo-logo-dark.jpg", quality=95)
place(light, PAPER).save(OUT / "demo-logo-light.jpg", quality=95)
place(cracy, INK).save(OUT / "demo-logo-dark-cracy.jpg", quality=95)

# the O on its own — avatar / app icon / sticker
icon = Image.new("RGB", (1500, 1500), INK)
disc = iris_disc(1080)
icon.paste(disc, (210, 210), disc)
icon.save(OUT / "demo-mark-iris.jpg", quality=95)

# transparent PNGs for layouts and posters
dark.save(OUT / "demo-logo-white-transparent.png")
light.save(OUT / "demo-logo-black-transparent.png")
print("done")

# circular iris for the web (game + brand guide use it as the O)
iris_disc(800).save(ROOT / "assets/iris-disc.webp", quality=88)
