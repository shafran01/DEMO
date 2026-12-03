"""Renders the type-system slide as a 16:9 JPG with the real fonts.
python3 slides/make_type_slide.py <folder with the Google font TTFs>
Needs: f1 Instrument Serif Italic, f2 Inter Regular, f3 Inter SemiBold,
f4 Inter Bold, f5 JetBrains Mono Bold, nyght-dark.ttf (in that folder).
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

GF = Path(sys.argv[1])
OUT = Path(__file__).resolve().parent / "type-system.jpg"
S = 2                      # render at 3840x2160
W, H = 1920, 1080
INK, PAPER, ASH, SMOKE, AMBER = (18, 17, 17), (253, 250, 250), (142, 137, 136), (38, 35, 35), (213, 143, 46)

f = lambda name, px: ImageFont.truetype(str(GF / name), px * S)
NYGHT, INSTR, INTER, INTER6, INTER7, MONO = "nyght-dark.ttf", "f1.ttf", "f2.ttf", "f3.ttf", "f4.ttf", "f5.ttf"

im = Image.new("RGB", (W * S, H * S), INK)
d = ImageDraw.Draw(im)


def text(x, y, s, font, fill, anchor="la", track=0.0):
    """x, y in slide px. track = letter-spacing in em."""
    x, y = x * S, y * S
    if not track:
        d.text((x, y), s, font=font, fill=fill, anchor=anchor)
        return font.getlength(s) / S
    sp = track * font.size
    total = sum(font.getlength(c) for c in s) + sp * (len(s) - 1)
    if anchor[0] == "r":
        x -= total
    for c in s:
        d.text((x, y), c, font=font, fill=fill, anchor="l" + anchor[1])
        x += font.getlength(c) + sp
    return (total + sp) / S


def line(y):
    d.rectangle([L * S, y * S, R * S, y * S + S - 1], fill=SMOKE)


L, R = 96, W - 96
# headline + side note
text(L, 112, "Four voices.", f(NYGHT, 112), PAPER)
sub = f(INSTR, 32)
text(R, 138, "Each font is a different speaker.", sub, ASH, anchor="ra")
text(R, 176, "Nobody borrows another one's voice.", sub, ASH, anchor="ra")

ROWS = [
    ("Shouts · Display", "Nyght Serif", "Dark 900 · tracking −2%", "Govern yourself first.", f(NYGHT, 96), PAPER, 0),
    ("Whispers · The human", "Instrument Serif", "Italic 400 · in the level color", "Someone made me coffee.", f(INSTR, 70), AMBER, 0),
    ("Explains · Copy", "Inter", "Regular 400 · Semibold 600 · Bold 700", "Body text, captions, labels, counters. Every small word.", f(INTER, 38), PAPER, 0),
    ("The machine · Campaign", "JetBrains Mono", "Bold 700 · uppercase · never in color", "CHOOSE YOUR COMMON ENEMY.", f(MONO, 46), PAPER, .04),
]
top, rh, col = 300, 152, 560
for i, (role, name, meta, spec, sf, col_fill, tr) in enumerate(ROWS):
    y = top + i * rh
    line(y)
    text(L, y + 36, role.upper(), f(INTER7, 15), ASH, track=.08)
    text(L, y + 62, name, f(INTER7, 32), PAPER)
    text(L, y + 106, meta, f(INTER, 19), ASH)
    text(col, y + rh / 2, spec, sf, col_fill, anchor="lm", track=tr)
line(top + 4 * rh)

# the rule
x, y = col, top + 4 * rh + 54
for j, (b, rest) in enumerate([("SMALL", "INTER"), ("ORDERS", "MONO"), ("FEELINGS", "INSTRUMENT"), ("IMPACT", "NYGHT")]):
    if j:
        x += text(x, y, "  ·  ", f(INTER6, 19), ASH)
    x += text(x, y, b, f(INTER7, 19), PAPER, track=.06)
    x += text(x, y, " = " + rest, f(INTER6, 19), ASH, track=.06)

im.save(OUT, quality=93)
im.resize((W, H), Image.LANCZOS).save(OUT.with_name("type-system-1920.jpg"), quality=93)
print(OUT, im.size)
