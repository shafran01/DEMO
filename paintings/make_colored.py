"""Tints each painting cutout in its level colour, the way the game shows it.
Run from the DEMO folder:  python3 paintings/make_colored.py
Writes paintings/colored/: transparent PNGs, on-ink JPGs, and sheet.jpg.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
ASSETS, OUT = ROOT.parent / "assets", ROOT / "colored"
FONTS = ROOT.parent / "fonts"
INK = (18, 17, 17)

# (file, level, title, colour name, hex) — same as the game
LEVELS = [
    ("pause",  "01", "The Pause",       "Moss",  "#6B6A3A"),
    ("cup",    "02", "The Rewrite",     "Ochre", "#9C7A3C"),
    ("eye",    "03", "The Window",      "Amber", "#D58F2E"),
    ("figure", "04", "The Free Things", "Umber", "#86532A"),
    ("wall",   "05", "The Mission",     "Paper", "#FDFAFA"),
]


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def tint(name, hexc):
    a = Image.open(ASSETS / f"paint-{name}.webp").convert("RGBA").getchannel("A")
    out = Image.new("RGBA", a.size, rgb(hexc) + (0,))
    out.putalpha(a)
    return out


OUT.mkdir(exist_ok=True)
tiles = []
for name, n, title, cname, hexc in LEVELS:
    t = tint(name, hexc)
    slug = f"{n}-{name}-{cname.lower()}"
    t.save(OUT / f"{slug}.png")
    on_ink = Image.new("RGB", (t.width + 120, t.height + 120), INK)
    on_ink.paste(t, (60, 60), t)
    on_ink.save(OUT / f"{slug}-on-ink.jpg", quality=92)
    tiles.append((t, n, title, cname, hexc))

# contact sheet
W, H, PAD = 3000, 1100, 60
sheet = Image.new("RGB", (W, H), INK)
d = ImageDraw.Draw(sheet)
try:
    big = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 34)
    small = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 28)
except OSError:
    big = small = ImageFont.load_default()
cw = (W - PAD * 2) / len(tiles)
for i, (t, n, title, cname, hexc) in enumerate(tiles):
    x0 = PAD + i * cw
    box = int(cw - 60), 720
    im = t.copy()
    im.thumbnail(box, Image.LANCZOS)
    sheet.paste(im, (int(x0 + (cw - im.width) / 2), 90 + (box[1] - im.height) // 2), im)
    d.rectangle([x0 + 30, 860, x0 + cw - 30, 872], fill=rgb(hexc))
    d.text((x0 + 30, 900), f"{n}  {title.upper()}", font=big, fill=(253, 250, 250))
    d.text((x0 + 30, 950), f"{cname}  {hexc}", font=small, fill=rgb(hexc) if cname != "Paper" else (142, 137, 136))
sheet.save(OUT / "sheet.jpg", quality=92)
print("wrote", sorted(p.name for p in OUT.iterdir()))
