"""Generate the front cover, back cover and card-type icons for the book.

Run from class8-maths/book:   python assets/make_covers.py
Writes assets/cover.svg, assets/back-cover.svg and assets/icons/*.svg.

Motif: the spiral of Theodorus (right triangles with legs 1 and sqrt(n)),
computed exactly here, so the artwork is original and mathematically true.
"""
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NAVY = "#10294d"
NAVY2 = "#173a68"
TEAL = "#2bb3a3"
AMBER = "#f2a93b"
LIGHT = "#e8eef7"
SOFT = "#9fb6d6"
SANS = "Segoe UI, Arial, Helvetica, sans-serif"

# A4 at 10 units per mm
W, H = 2100, 2970


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size, fill=LIGHT, weight="normal", anchor="start", spacing=0, opacity=1):
    ls = f' letter-spacing="{spacing}"' if spacing else ""
    op = f' fill-opacity="{opacity}"' if opacity != 1 else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{SANS}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{ls}{op}>{esc(s)}</text>')


def theodorus(n_tri):
    """Vertices p1..p_{n+1} of the spiral (maths coordinates, y up)."""
    pts = [(1.0, 0.0)]
    for _ in range(n_tri):
        x, y = pts[-1]
        r = math.hypot(x, y)
        pts.append((x - y / r, y + x / r))   # step of length 1, perpendicular to OP
    return pts


def spiral_svg(cx, cy, scale, n_tri, labels=True, label_size=34, rot=0.0):
    pts = theodorus(n_tri)
    c, s = math.cos(rot), math.sin(rot)

    def P(p):
        x, y = p
        x, y = x * c - y * s, x * s + y * c
        return cx + scale * x, cy - scale * y

    out = []
    fills = [TEAL, AMBER, "#5d8fd6", "#ffffff"]
    ops = [0.55, 0.50, 0.45, 0.10]
    O = (cx, cy)
    for i in range(n_tri):
        a, b = P(pts[i]), P(pts[i + 1])
        k = i % 4
        out.append(f'<polygon points="{O[0]:.1f},{O[1]:.1f} {a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f}" '
                   f'fill="{fills[k]}" fill-opacity="{ops[k]}" stroke="{LIGHT}" stroke-width="3" '
                   f'stroke-linejoin="round"/>')
    if labels:
        for i in range(1, n_tri + 1):
            # label sqrt(i+1) just beyond the outer end of each hypotenuse
            x, y = P(pts[i])
            dx, dy = x - cx, y - cy
            d = math.hypot(dx, dy)
            lx, ly = x + dx / d * 52, y + dy / d * 52 + label_size * 0.35
            out.append(text(lx, ly, f"\u221a{i + 1}", label_size, fill=LIGHT, anchor="middle", opacity=0.85))
    # small right-angle marks at each outer vertex
    for i in range(n_tri):
        p, q = pts[i], pts[i + 1]
        r = math.hypot(*p)
        u = (-p[0] / r, -p[1] / r)               # towards O
        v = (q[0] - p[0], q[1] - p[1])           # along the unit leg
        m = 0.13
        a = P((p[0] + m * u[0], p[1] + m * u[1]))
        b = P((p[0] + m * u[0] + m * v[0], p[1] + m * u[1] + m * v[1]))
        e = P((p[0] + m * v[0], p[1] + m * v[1]))
        out.append(f'<polyline points="{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {e[0]:.1f},{e[1]:.1f}" '
                   f'fill="none" stroke="{LIGHT}" stroke-width="2.5" stroke-opacity="0.8"/>')
    return "\n".join(out)


def dot_grid(x0, y0, x1, y1, step, r=3.2, opacity=0.18):
    out = []
    y = y0
    while y <= y1:
        x = x0
        while x <= x1:
            out.append(f'<circle cx="{x}" cy="{y}" r="{r}"/>')
            x += step
        y += step
    return f'<g fill="{LIGHT}" fill-opacity="{opacity}">' + "".join(out) + "</g>"


def page(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" '
            f'viewBox="0 0 {W} {H}">\n'
            f'<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{NAVY2}"/><stop offset="1" stop-color="{NAVY}"/>'
            f'</linearGradient></defs>\n'
            f'<rect x="0" y="0" width="{W}" height="{H}" fill="{NAVY}"/>\n{body}\n</svg>\n')


def front_cover():
    b = []
    b.append(dot_grid(120, 120, 1980, 1820, 60))
    b.append(spiral_svg(1190, 930, 182, 16, labels=True, label_size=36, rot=0.35))
    # brand line at top
    b.append(text(160, 205, "FREEBIRDS EDU LAB", 46, fill=AMBER, weight="bold", spacing=9))
    # title block
    b.append(f'<rect x="160" y="1960" width="180" height="12" fill="{AMBER}"/>')
    b.append(text(150, 2190, "Class 8", 200, fill="#ffffff", weight="bold"))
    b.append(text(150, 2370, "Mathematics", 168, fill="#ffffff", weight="bold"))
    b.append(text(160, 2470, "CBSE Syllabus \u00b7 Concept Cards, Worked Examples and Practice", 50, fill=SOFT))
    # author block
    b.append(f'<line x1="160" y1="2580" x2="1940" y2="2580" stroke="{SOFT}" stroke-width="3" stroke-opacity="0.6"/>')
    b.append(text(160, 2680, "Dr. Ajit Kumar", 64, fill="#ffffff", weight="bold"))
    b.append(text(160, 2745, "Co-Founder, Freebirds Edu Lab", 38, fill=LIGHT))
    b.append(text(160, 2798, "Associate Professor of Mathematics, Shiv Nadar University", 38, fill=LIGHT))
    b.append(text(1940, 2745, "Freebirds Edu Lab", 52, fill=AMBER, weight="bold", anchor="end"))
    b.append(text(1940, 2798, "First Edition 2026", 38, fill=LIGHT, anchor="end"))
    return page("\n".join(b))


BLURB = [
    "Aligned to the CBSE syllabus, Class 8 Mathematics explains",
    "every topic in clear, original language. Each idea is broken",
    "into bite-sized cards: a short concept, worked examples solved",
    "step by step, and practice questions at three levels with full",
    "solutions. Exam tips and common-mistake alerts help students",
    "learn with confidence, at home or in the classroom.",
]


def back_cover():
    b = []
    b.append(dot_grid(120, 120, 1980, 2850, 60, opacity=0.12))
    b.append(spiral_svg(1560, 640, 112, 16, labels=False, rot=2.2))
    b.append(text(160, 205, "FREEBIRDS EDU LAB", 46, fill=AMBER, weight="bold", spacing=9))
    b.append(text(160, 420, "Class 8", 120, fill="#ffffff", weight="bold"))
    b.append(text(160, 545, "Mathematics", 104, fill="#ffffff", weight="bold"))
    b.append(f'<rect x="160" y="1240" width="180" height="12" fill="{AMBER}"/>')
    y = 1380
    for line in BLURB:
        b.append(text(160, y, line, 60, fill="#ffffff"))
        y += 92
    # what is inside
    y += 70
    items = ["Concept cards, one idea at a time",
             "Worked examples with numbered steps",
             "Three-level exercises with full solutions",
             "Chapter summaries and quick-check questions"]
    for it in items:
        b.append(f'<rect x="168" y="{y - 30}" width="26" height="26" fill="{TEAL}"/>')
        b.append(text(230, y, it, 46, fill=LIGHT))
        y += 72
    # about the author
    y += 80
    b.append(f'<line x1="160" y1="{y}" x2="1940" y2="{y}" stroke="{SOFT}" stroke-width="3" stroke-opacity="0.6"/>')
    y += 95
    b.append(text(160, y, "About the author", 46, fill=AMBER, weight="bold"))
    y += 75
    b.append(text(160, y, "Dr. Ajit Kumar is Co-Founder of Freebirds Edu Lab and Associate", 44, fill=LIGHT))
    y += 62
    b.append(text(160, y, "Professor of Mathematics at Shiv Nadar University.", 44, fill=LIGHT))
    # publisher strip + placeholders
    b.append(text(160, 2730, "Freebirds Edu Lab", 60, fill="#ffffff", weight="bold"))
    b.append(text(160, 2800, "[Website / contact to be added]", 40, fill=AMBER))
    b.append(f'<rect x="1440" y="2560" width="500" height="280" fill="#ffffff" fill-opacity="0.08" '
             f'stroke="{SOFT}" stroke-width="3" stroke-dasharray="14 10"/>')
    b.append(text(1690, 2690, "[ISBN / barcode", 38, fill=SOFT, anchor="middle"))
    b.append(text(1690, 2740, "to be added]", 38, fill=SOFT, anchor="middle"))
    return page("\n".join(b))


# ---------- card-type icons (48 x 48) ----------
ICON_COLORS = {
    "concept": "#1f5fa8", "diagram": "#5a6b7d", "theorem": "#6a3fa0",
    "activity": "#b8860b", "example": "#1e7d4f", "exercise": "#c4621a",
    "solution": "#127a7a", "summary": "#a3243b",
}


def icon(kind):
    c = ICON_COLORS[kind]
    g = []
    if kind == "concept":       # light bulb
        g.append('<circle cx="24" cy="20" r="10" fill="none" stroke="#fff" stroke-width="3"/>')
        g.append('<rect x="19" y="31" width="10" height="7" rx="1.5" fill="#fff"/>')
    elif kind == "diagram":     # triangle with right-angle mark
        g.append('<polygon points="12,36 36,36 12,12" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>')
        g.append('<polyline points="12,30 18,30 18,36" fill="none" stroke="#fff" stroke-width="2"/>')
    elif kind == "theorem":     # balance / equals sign in a box
        g.append('<rect x="12" y="12" width="24" height="24" rx="3" fill="none" stroke="#fff" stroke-width="3"/>')
        g.append('<line x1="17" y1="21" x2="31" y2="21" stroke="#fff" stroke-width="3"/>')
        g.append('<line x1="17" y1="28" x2="31" y2="28" stroke="#fff" stroke-width="3"/>')
    elif kind == "activity":    # hand-drawn pencil
        g.append('<polygon points="14,34 16,27 29,14 34,19 21,32" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>')
        g.append('<line x1="13" y1="36" x2="35" y2="36" stroke="#fff" stroke-width="2"/>')
    elif kind == "example":     # numbered steps
        for i, y in enumerate((15, 24, 33)):
            g.append(f'<circle cx="15" cy="{y}" r="3" fill="#fff"/>')
            g.append(f'<line x1="21" y1="{y}" x2="{35 - 4 * i}" y2="{y}" stroke="#fff" stroke-width="3"/>')
    elif kind == "exercise":    # question mark
        g.append('<path d="M17,18 a7,7 0 1 1 10,6 c-2,1 -3,2 -3,5 v2" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/>')
        g.append('<circle cx="24" cy="37" r="2.4" fill="#fff"/>')
    elif kind == "solution":    # tick
        g.append('<polyline points="13,25 21,33 35,15" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    elif kind == "summary":     # list with box
        g.append('<rect x="13" y="11" width="22" height="26" rx="2" fill="none" stroke="#fff" stroke-width="3"/>')
        for y in (19, 25, 31):
            g.append(f'<line x1="18" y1="{y}" x2="30" y2="{y}" stroke="#fff" stroke-width="2.5"/>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
            f'<rect x="0" y="0" width="48" height="48" rx="10" fill="{c}"/>' + "".join(g) + "</svg>\n")


def main():
    with open(os.path.join(HERE, "cover.svg"), "w", encoding="utf-8") as f:
        f.write(front_cover())
    with open(os.path.join(HERE, "back-cover.svg"), "w", encoding="utf-8") as f:
        f.write(back_cover())
    os.makedirs(os.path.join(HERE, "icons"), exist_ok=True)
    for k in ICON_COLORS:
        with open(os.path.join(HERE, "icons", f"{k}.svg"), "w", encoding="utf-8") as f:
            f.write(icon(k))
    words = " ".join(BLURB).split()
    print("blurb words:", len(words))


if __name__ == "__main__":
    main()
