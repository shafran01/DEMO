"""Bundles the game and the brand guide into single HTML files that work on
double-click (no server): CSS, Nyght Serif and the iris are embedded.
Run from the DEMO folder:  python3 build.py   →  dist/DEMO-game.html, dist/DEMO-brand.html
"""
import base64, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
DIST.mkdir(exist_ok=True)

MIME = {".woff2": "font/woff2", ".webp": "image/webp", ".png": "image/png"}


def data_uri(rel):
    p = ROOT / rel
    return f"data:{MIME[p.suffix]};base64," + base64.b64encode(p.read_bytes()).decode()


css = (ROOT / "brand.css").read_text()
css = re.sub(r"url\('(fonts/[^']+)'\)", lambda m: f"url('{data_uri(m.group(1))}')", css)

for src, out in [("index.html", "DEMO-game.html"), ("brand.html", "DEMO-brand.html")]:
    html = (ROOT / src).read_text()
    html = html.replace('<link rel="stylesheet" href="brand.css">', f"<style>\n{css}\n</style>")
    # every quoted assets/... path (img src, painting masks) becomes a data URI
    html = re.sub(r'(["\'])(assets/[^"\']+)\1', lambda m: m.group(1) + data_uri(m.group(2)) + m.group(1), html)
    html = html.replace('href="index.html"', 'href="DEMO-game.html"')
    (DIST / out).write_text(html)
    print(out, f"{len(html) / 1024:.0f} KB")

# hosted variant (claude.ai link): same page, minus buttons that would try to download files
game = (DIST / "DEMO-game.html").read_text()
game = game.replace("</style>", "  #dl, #card { display: none !important; } /* hosted page can't download files */\n</style>", 1)
(DIST / "DEMO-artifact.html").write_text(game.strip() + "\n")
print("DEMO-artifact.html ok")
