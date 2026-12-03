# DEMO — Where The Truth Lies

A campaign and a browser game by SASHKI (Sasha Shafran).

**▶ Play: https://shafran01.github.io/DEMO/**

> Everyone wants to know who governs them. Almost nobody asks who governs their anger, their envy, their complaints.

DEMO has four exercises in governing yourself. Then it offers you a mission: pick a political party (all made up) and make everyone hate it. You can play it, or abandon it and start your own party, built on what you love.

## Play

- **Easiest:** open `dist/DEMO-game.html` in any browser. Everything is embedded (fonts, paintings), so it also works offline.
- **From source:** run `python3 -m http.server 8417` in this folder and open http://localhost:8417. Opening `index.html` straight from the disk won't load the fonts, because browsers block local font files.

### The levels

| # | Exercise | Governing | Color |
|---|---|---|---|
| 01 | The Pause | anger | Moss |
| 02 | The Rewrite | complaining | Ochre |
| 03 | The Window | jealousy | Amber |
| 04 | The Free Things | ingratitude | Umber |
| 05 | The Mission | — | Ink |

### Presenter keys

`0` title · `1`–`4` jump to an exercise · `5` the mission.

## Files

| Path | What |
|---|---|
| `index.html` | The game (vanilla HTML/CSS/JS) |
| `brand.html` | Brand identity guide |
| `brand.css` | Shared tokens: colors, fonts |
| `fonts/` | Nyght Serif (SIL OFL 1.1) |
| `assets/` | Iris disc and ink painting cutouts |
| `logo/` | Logo JPG/PNG exports + `make_logos.py` |
| `paintings/` | Original painting photos + `make_paintings.py` (cuts them out) |
| `build.py` | Builds the standalone files in `dist/` |
| `deck-outline.md` | 8-slide deck content and project statement |

## Build

```bash
python3 build.py
```

This writes `dist/DEMO-game.html`, `dist/DEMO-brand.html` and `dist/DEMO-artifact.html` with every asset inlined.

If you change the paintings, regenerate the cutouts first (needs Pillow and numpy):

```bash
python3 paintings/make_paintings.py
```

## Brand

- **Type:** Nyght Serif (display) · Instrument Serif Italic (the human voice) · Inter (copy and all small text) · JetBrains Mono (the Campaign only).
- **Color:** Ink `#121111` and Paper `#FDFAFA`, plus one iris ring for each level. No blue, no red.
