# -*- coding: utf-8 -*-
"""Generate the two profile cards (stats + languages) as standalone SVG files."""
import math, pathlib

SERIF = "Georgia, 'Times New Roman', serif"
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
RED, INK, MUTED, LINE = "#B23A3A", "#2B2B2B", "#7A7A7A", "#E7E3DE"

def star(cx, cy, R, r, rot=0.0):
    pts = []
    for i in range(10):
        a = math.radians(-90 + i * 36 + rot)
        rad = R if i % 2 == 0 else r
        pts.append(f"{cx + rad * math.cos(a):.1f},{cy + rad * math.sin(a):.1f}")
    return " ".join(pts)

def stats_svg():
    rows = [("Repositories", "4"), ("Total commits", "100"),
            ("Languages", "3"), ("Papers", "1")]
    y0, dy = 104, 27
    body = []
    for i, (label, value) in enumerate(rows):
        y = y0 + i * dy
        body.append(f'<circle cx="31" cy="{y - 4}" r="3.2" fill="{RED}"/>')
        body.append(f'<text x="46" y="{y}" font-family="{SANS}" font-size="13.5" fill="{INK}">{label}</text>')
        body.append(f'<text x="418" y="{y}" text-anchor="end" font-family="{SANS}" font-size="13.5" '
                    f'font-weight="600" fill="{INK}">{value}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="200" viewBox="0 0 640 200" role="img" aria-label="Aspirin-pluto GitHub stats">
<rect x="0.5" y="0.5" width="639" height="199" rx="12" fill="#FFFFFF" stroke="{LINE}"/>
<text x="28" y="46" font-family="{SERIF}" font-size="19.5" font-weight="700" fill="{RED}">Aspirin-pluto's GitHub Stats</text>
<text x="28" y="68" font-family="{SANS}" font-size="11.5" fill="{MUTED}">Repositories, commits and published work</text>
<circle cx="61" cy="61" r="7" fill="none" stroke="#D8D2CB"/><text x="61" y="65" text-anchor="middle" font-family="{SANS}" font-size="9" fill="#A8A29B">?</text>
{chr(10).join(body)}
<polygon points="{star(556, 86, 58, 23, 9)}" fill="none" stroke="#EAD3D3" stroke-width="6" stroke-linejoin="round"/>
<polygon points="{star(551, 80, 58, 23, 9)}" fill="none" stroke="{RED}" stroke-width="2.4" stroke-linejoin="round"/>
</svg>'''

def langs_svg():
    W, H, X0, BW, BH = 450, 200, 28, 394, 12
    segs = [("Python", 66.7, "#3572A5"), ("TeX", 33.3, "#3D6117")]
    x = X0
    rects = []
    for name, pct, color in segs:
        w = BW * 3 * 0 + 0
        w = BW * pct / 100.0
        rects.append(f'<rect x="{x:.1f}" y="92" width="{w:.1f}" height="{BH}" fill="{color}"/>')
        x += w
    legend = []
    for i, (name, pct, color) in enumerate(segs):
        lx = X0 + i * 200
        legend.append(f'<circle cx="{lx + 4}" cy="150" r="3.6" fill="{color}"/>')
        legend.append(f'<text x="{lx + 16}" y="154" font-family="{SANS}" font-size="12.5" fill="{INK}">{name} {pct:.2f}%</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Project languages">
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="#FFFFFF" stroke="{LINE}"/>
<text x="{X0}" y="46" font-family="{SERIF}" font-size="19.5" font-weight="700" fill="{RED}">Project Languages</text>
<text x="{X0}" y="68" font-family="{SANS}" font-size="11.5" fill="{MUTED}">Primary language · 3 repositories</text>
<clipPath id="bar"><rect x="{X0}" y="92" width="{BW}" height="{BH}" rx="6"/></clipPath>
<g clip-path="url(#bar)">{''.join(rects)}</g>
{''.join(legend)}
<text x="{X0}" y="184" font-family="{SANS}" font-size="10.5" fill="#A8A29B">Includes private repositories</text>
</svg>'''

out = pathlib.Path("assets")
out.mkdir(exist_ok=True)
(out / "stats.svg").write_text(stats_svg(), encoding="utf-8")
(out / "languages.svg").write_text(langs_svg(), encoding="utf-8")
print("written", [p.name for p in out.iterdir()])
