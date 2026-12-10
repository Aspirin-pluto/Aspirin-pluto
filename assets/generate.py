# -*- coding: utf-8 -*-
"""Generate the two profile cards (stats + languages) as standalone SVG files.
Numbers are edited in DATA below; rerun to refresh the cards."""
import math, pathlib

SERIF = "Georgia, 'Times New Roman', serif"
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
RED, INK, MUTED, LINE, HINT = "#B23A3A", "#2B2B2B", "#7A7A7A", "#E7E3DE", "#A8A29B"

DATA = {
    "stats": [("Repositories", "4"), ("Total commits", "100"),
              ("Languages", "3"), ("Papers", "1")],
    "langs": [("Python", 66.7, "#3572A5"), ("TeX", 33.3, "#3D6117")],
    "langs_note": "Primary language · 3 repositories",
}

def star(cx, cy, R, r, rot=0.0):
    pts = []
    for i in range(10):
        a = math.radians(-90 + i * 36 + rot)
        rad = R if i % 2 == 0 else r
        pts.append(f"{cx + rad * math.cos(a):.1f},{cy + rad * math.sin(a):.1f}")
    return " ".join(pts)

def seg_path(x, y, w, h, r, left=True, right=False):
    r = min(r, w / 2, h / 2)
    d = []
    if left:
        d.append(f"M{x + r:.1f},{y:.1f} H{x + w:.1f}")
        d.append(f"V{y + h:.1f} H{x + r:.1f}")
        d.append(f"A{r:.1f},{r:.1f} 0 0 1 {x:.1f},{y + h - r:.1f} V{y + r:.1f}")
        d.append(f"A{r:.1f},{r:.1f} 0 0 1 {x + r:.1f},{y:.1f} Z")
    elif right:
        d.append(f"M{x:.1f},{y:.1f} H{x + w - r:.1f}")
        d.append(f"A{r:.1f},{r:.1f} 0 0 1 {x + w:.1f},{y + r:.1f} V{y + h - r:.1f}")
        d.append(f"A{r:.1f},{r:.1f} 0 0 1 {x + w - r:.1f},{y + h:.1f} H{x:.1f} Z")
    else:
        d.append(f"M{x:.1f},{y:.1f} H{x + w:.1f} V{y + h:.1f} H{x:.1f} Z")
    return " ".join(d)

def stats_svg():
    rows, y0, dy = DATA["stats"], 84, 25
    body = []
    for i, (label, value) in enumerate(rows):
        y = y0 + i * dy
        body.append(f'<circle cx="27" cy="{y - 4}" r="3" fill="{RED}"/>')
        body.append(f'<text x="41" y="{y}" font-family="{SANS}" font-size="12.5" fill="{INK}">{label}</text>')
        body.append(f'<text x="330" y="{y}" text-anchor="end" font-family="{SANS}" font-size="12.5" '
                    f'font-weight="600" fill="{INK}">{value}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="500" height="176" viewBox="0 0 500 176" role="img" aria-label="Aspirin-pluto GitHub stats">
<rect x="0.5" y="0.5" width="499" height="175" rx="12" fill="#FFFFFF" stroke="{LINE}"/>
<text x="24" y="38" font-family="{SERIF}" font-size="16.5" font-weight="700" fill="{RED}">Aspirin-pluto's GitHub Stats</text>
<text x="24" y="57" font-family="{SANS}" font-size="10.5" fill="{MUTED}">Repositories, commits and published work</text>
<polygon points="{star(432, 100, 46, 18.5, 9)}" fill="none" stroke="#EFDADA" stroke-width="5" stroke-linejoin="round"/>
<polygon points="{star(428, 96, 46, 18.5, 9)}" fill="none" stroke="{RED}" stroke-width="2" stroke-linejoin="round"/>
{chr(10).join(body)}
</svg>'''

def langs_svg():
    W, H, X0, BW, BH, BAR_Y = 340, 176, 22, 296, 10, 74
    x = X0
    segs = DATA["langs"]
    paths = []
    for i, (name, pct, color) in enumerate(segs):
        w = BW * pct / 100.0
        last = i == len(segs) - 1
        paths.append(f'<path d="{seg_path(x, BAR_Y, w, BH, 5, left=(i == 0), right=last)}" fill="{color}"/>')
        x += w
    legend = []
    for i, (name, pct, color) in enumerate(segs):
        ly = 112 + i * 22
        legend.append(f'<circle cx="{X0 + 4}" cy="{ly - 4}" r="3.4" fill="{color}"/>')
        legend.append(f'<text x="{X0 + 16}" y="{ly}" font-family="{SANS}" font-size="12" fill="{INK}">{name} {pct:.2f}%</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Project languages">
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="#FFFFFF" stroke="{LINE}"/>
<text x="{X0}" y="38" font-family="{SERIF}" font-size="16.5" font-weight="700" fill="{RED}">Project Languages</text>
<text x="{X0}" y="57" font-family="{SANS}" font-size="10.5" fill="{MUTED}">{DATA["langs_note"]}</text>
{''.join(paths)}
{''.join(legend)}
<text x="{X0}" y="162" font-family="{SANS}" font-size="9.5" fill="{HINT}">Includes private repositories</text>
</svg>'''

out = pathlib.Path("assets"); out.mkdir(exist_ok=True)
(out / "stats.svg").write_text(stats_svg(), encoding="utf-8")
(out / "languages.svg").write_text(langs_svg(), encoding="utf-8")
(out / "generate.py").write_text(pathlib.Path("_gen.py").read_text(encoding="utf-8"), encoding="utf-8")
print("ok")
