"""Generate all SVG diagrams for Chapter 10 (Ratio and Proportion II: maps, pie charts and inverse proportion).

Run from class8-maths:  python scripts/ch10_diagrams.py
Output: diagrams/ch10/ch10_figXX_<name>.svg  (checked by scripts/check_svgs.py 10), numbered in order of appearance.
Pie angles, map lengths, bar parts and graph points are computed from the chapter's numbers; key values are asserted.
"""
import math
import os
import sys
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(__file__))
from ch01_diagrams import INK, FONT, text, line, poly, circle  # shared drawing helpers
from ch06_diagrams import rect, ORANGE, GREY, BLUE, C1, C2, C3, C4

OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams", "ch10")
os.makedirs(OUT, exist_ok=True)
GREEN = "#3f6b2a"
C5 = "#f3e6b3"      # light yellow
FILLS = [C1, C2, C3, C4, C5]


def svg(name, w, h, body, title):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w)}" height="{int(h)}" '
           f'viewBox="0 0 {int(w)} {int(h)}" font-family="{FONT}">\n<title>{title}</title>\n'
           f'<rect x="0" y="0" width="{int(w)}" height="{int(h)}" fill="#ffffff"/>\n{body}</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", name)


def pt(cx, cy, r, deg):
    """Point on a circle; degrees anticlockwise from the 3 o'clock radius (maths convention)."""
    t = math.radians(deg)
    return cx + r * math.cos(t), cy - r * math.sin(t)


def sector(cx, cy, r, a0, a1, fill, color=INK):
    x0, y0 = pt(cx, cy, r, a0)
    x1, y1 = pt(cx, cy, r, a1)
    large = 1 if a1 - a0 > 180 else 0
    return (f'<path d="M {cx:.1f} {cy:.1f} L {x0:.1f} {y0:.1f} A {r} {r} 0 {large} 0 {x1:.1f} {y1:.1f} Z" '
            f'fill="{fill}" stroke="{color}" stroke-width="2"/>\n')


def angle_arc(cx, cy, r, a0, a1, color=ORANGE):
    x0, y0 = pt(cx, cy, r, a0)
    x1, y1 = pt(cx, cy, r, a1)
    large = 1 if a1 - a0 > 180 else 0
    return (f'<path d="M {x0:.1f} {y0:.1f} A {r} {r} 0 {large} 0 {x1:.1f} {y1:.1f}" fill="none" '
            f'stroke="{color}" stroke-width="1.8"/>\n')


def pie(cx, cy, r, items, show_deg=True, name_r=None, start=0):
    """items: list of (name, degrees). Names outside, degrees inside."""
    b, a = "", start
    assert sum(d for _, d in items) == 360
    for i, (nm, d) in enumerate(items):
        b += sector(cx, cy, r, a, a + d, FILLS[i % len(FILLS)])
        mid = a + d / 2
        if show_deg:
            tx, ty = pt(cx, cy, r * 0.62, mid)
            b += text(tx, ty, f"{d}°", 15, "middle", "bold")
        nx, ny = pt(cx, cy, name_r or r + 18, mid)
        c = math.cos(math.radians(mid))
        anchor = "start" if c > 0.25 else ("end" if c < -0.25 else "middle")
        b += text(nx, ny, nm, 15, anchor, "bold", BLUE)
        a += d
    return b


def arrow(x1, y1, x2, y2, color=INK, w=2):
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 11 * math.cos(a) + 5 * math.sin(a), y2 - 11 * math.sin(a) - 5 * math.cos(a))
    p2 = (x2 - 11 * math.cos(a) - 5 * math.sin(a), y2 - 11 * math.sin(a) + 5 * math.cos(a))
    return (line(x1, y1, x2, y2, w, color) +
            f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>\n')


# ---------------------------------------------------------------- fig01 ratio bar 3 : 2 : 1
def fig01():
    u, x0 = 50, 200
    parts = [("almonds", 3, C2, ORANGE), ("cashews", 2, C1, BLUE), ("raisins", 1, C3, GREEN)]
    b = ""
    for row, (k, y, lab) in enumerate([(1, 50, "1 batch"), (2, 160, "double batch")]):
        x = x0
        b += text(x0 - 16, y + 25, lab, 16, "end", "bold")
        for nm, n, fill, col in parts:
            for _ in range(n * k):
                b += rect(x, y, u, 50, fill=fill, sw=1.5, color=col)
                x += u
            seg = n * k * u
            b += text(x - seg / 2, y + (94 if seg < 100 else 72), f"{nm}: {n * k}", 15, "middle", "bold", col)
        b += text(x + 14, y + 25, f"{3 * k} : {2 * k} : {1 * k}", 17, "start", "bold")
    assert (6, 4, 2) == tuple(2 * n for _, n, _, _ in parts)
    svg("ch10_fig01_ratio-bar.svg", x0 + 12 * u + 110, 290, b,
        "Two bars of equal-sized blocks. One batch: 3 blocks of almonds, 2 of cashews and 1 of raisins, ratio 3 : 2 : 1. "
        "Double batch: 6, 4 and 2 blocks, ratio 6 : 4 : 2.")


# ---------------------------------------------------------------- fig02 map with RF and scale bar
def fig02():
    cm = 60                                    # px per map cm
    AB, BC, AC = 3.5, 4.2, 6.0
    A = (110, 330)
    C = (A[0] + AC * cm, A[1])
    bx = (AB ** 2 - BC ** 2 + AC ** 2) / (2 * AC)
    by = math.sqrt(AB ** 2 - bx ** 2)
    B = (A[0] + bx * cm, A[1] - by * cm)
    b = rect(30, 30, 560, 420, fill="#fbfaf3", sw=2)
    b += line(A[0], A[1], B[0], B[1], 2.5, GREY) + line(B[0], B[1], C[0], C[1], 2.5, GREY) + line(A[0], A[1], C[0], C[1], 2.5, GREY)
    for p, nm, dx, dy, anc in [(A, "Amargarh", -4, 24, "middle"), (B, "Bhimpur", 0, -22, "middle"), (C, "Chandpur", 4, 24, "middle")]:
        b += circle(p[0], p[1], 7, fill=ORANGE, w=1.5) + text(p[0] + dx, p[1] + dy, nm, 16, anc, "bold")
    b += text((A[0] + B[0]) / 2 - 40, (A[1] + B[1]) / 2, "3.5 cm", 15, "middle", "bold", BLUE)
    b += text((B[0] + C[0]) / 2 + 42, (B[1] + C[1]) / 2, "4.2 cm", 15, "middle", "bold", BLUE)
    b += text((A[0] + C[0]) / 2, A[1] + 22, "6 cm", 15, "middle", "bold", BLUE)
    # north arrow
    b += arrow(540, 120, 540, 60, INK) + text(540, 140, "N", 16, "middle", "bold")
    # scale bar: 3 cm = 60 km
    sx, sy = 70, 410
    for k in range(3):
        b += rect(sx + k * cm, sy, cm, 10, fill=INK if k % 2 == 0 else "#ffffff", sw=1.5)
    for k in range(4):
        b += text(sx + k * cm, sy - 14, str(20 * k), 14, "middle", "bold")
    b += text(sx + 3 * cm + 12, sy + 5, "km", 15, "start", "bold")
    b += text(570, 420, "RF  1 : 20,00,000", 16, "end", "bold", ORANGE)
    assert abs(math.dist(A, B) - AB * cm) < 1e-6 and abs(math.dist(B, C) - BC * cm) < 1e-6
    assert Fr(2000000, 100000) == 20
    svg("ch10_fig02_rf-map.svg", 620, 480, b,
        "A map with RF 1 : 20,00,000 and a scale bar from 0 to 60 km. Amargarh to Bhimpur is 3.5 cm, Bhimpur to "
        "Chandpur is 4.2 cm and Amargarh to Chandpur is 6 cm on the map.")


# ---------------------------------------------------------------- fig03 dividing 24 acres in 5 : 4 : 3
def fig03():
    u, x0, y0 = 50, 40, 90
    parts = [("wheat", 5, C2, ORANGE), ("mustard", 4, C5, "#8a6d00"), ("gram", 3, C3, GREEN)]
    b = line(x0, y0 - 30, x0 + 12 * u, y0 - 30, 1.5) + line(x0, y0 - 36, x0, y0 - 24, 1.5) + line(x0 + 12 * u, y0 - 36, x0 + 12 * u, y0 - 24, 1.5)
    b += text(x0 + 6 * u, y0 - 48, "24 acres = 12 equal parts, so 1 part = 2 acres", 16, "middle", "bold")
    x = x0
    for nm, n, fill, col in parts:
        for _ in range(n):
            b += rect(x, y0, u, 50, fill=fill, sw=1.5, color=col)
            b += text(x + u / 2, y0 + 25, "2", 15, "middle", "bold", col)
            x += u
        b += text(x - n * u / 2, y0 + 74, f"{nm}: {n} parts", 15, "middle", "bold", col)
        b += text(x - n * u / 2, y0 + 96, f"= {2 * n} acres", 15, "middle", "bold", col)
    assert 2 * 5 + 2 * 4 + 2 * 3 == 24
    svg("ch10_fig03_ratio-division.svg", x0 + 12 * u + 40, y0 + 120, b,
        "A bar for 24 acres cut into 12 equal parts of 2 acres. Wheat takes 5 parts (10 acres), mustard 4 parts "
        "(8 acres) and gram 3 parts (6 acres).")


# ---------------------------------------------------------------- fig04 triangle with angles 40, 60, 80
def fig04():
    A, B = (70, 300), (410, 300)
    a_, b_, c_ = 40, 60, 80
    AC = math.dist(A, B) * math.sin(math.radians(b_)) / math.sin(math.radians(c_))
    C = pt(A[0], A[1], AC, a_)
    b = poly([A, B, C], fill=C1, w=2.5)
    b += angle_arc(A[0], A[1], 40, 0, a_) + text(*pt(A[0], A[1], 62, a_ / 2), "40°", 15, "middle", "bold", ORANGE)
    b += angle_arc(B[0], B[1], 36, 180 - b_, 180) + text(*pt(B[0], B[1], 58, 180 - b_ / 2), "60°", 15, "middle", "bold", ORANGE)
    ang_ca = math.degrees(math.atan2(-(A[1] - C[1]), A[0] - C[0])) % 360   # direction C -> A
    ang_cb = math.degrees(math.atan2(-(B[1] - C[1]), B[0] - C[0])) % 360   # direction C -> B
    b += angle_arc(C[0], C[1], 30, ang_ca, ang_cb) + text(*pt(C[0], C[1], 52, (ang_ca + ang_cb) / 2), "80°", 15, "middle", "bold", ORANGE)
    b += text(A[0] - 14, A[1] + 6, "A", 17, "end", "bold") + text(B[0] + 14, B[1] + 6, "B", 17, "start", "bold")
    b += text(C[0], C[1] - 18, "C", 17, "middle", "bold")
    assert abs((ang_cb - ang_ca) - c_) < 1e-6
    b += text(480, 150, "angles in the ratio 2 : 3 : 4", 15, "start", "bold")
    b += text(480, 178, "1 part = 180° ÷ 9 = 20°", 15, "start", "normal")
    svg("ch10_fig04_triangle-angles.svg", 790, 340, b,
        "Triangle ABC drawn to scale with angle A = 40 degrees, angle B = 60 degrees and angle C = 80 degrees, in the "
        "ratio 2 : 3 : 4.")


# ---------------------------------------------------------------- fig05 budget pie
def fig05():
    items = [("Food ₹12,000", 120), ("Rent ₹9,000", 90), ("Education ₹6,000", 60), ("Transport ₹3,000", 30),
             ("Savings ₹6,000", 60)]
    b = pie(300, 220, 140, items, name_r=158)
    b += text(300, 30, "Monthly budget: ₹36,000", 17, "middle", "bold")
    assert [round(Fr(v, 36000) * 360) for v in (12000, 9000, 6000, 3000, 6000)] == [d for _, d in items]
    svg("ch10_fig05_budget-pie.svg", 620, 410, b,
        "Pie chart of a monthly budget of 36,000 rupees: food 12,000 (120 degrees), rent 9,000 (90 degrees), education "
        "6,000 (60 degrees), transport 3,000 (30 degrees), savings 6,000 (60 degrees).")


# ---------------------------------------------------------------- fig06 drawing a pie chart in steps
def fig06():
    r, cy = 85, 178
    b = ""
    cxs = [145, 425, 715]
    # step 1
    cx = cxs[0]
    b += circle(cx, cy, r, fill="#ffffff") + line(cx, cy, cx + r, cy, 2.5) + circle(cx, cy, 3, fill=INK, w=1)
    b += text(cx, 26, "Step 1: circle and a radius", 15, "middle", "bold", BLUE)
    # step 2
    cx = cxs[1]
    b += circle(cx, cy, r, fill="#ffffff") + sector(cx, cy, r, 0, 144, C1)
    b += angle_arc(cx, cy, 26, 0, 144) + text(*pt(cx, cy, 42, 72), "144°", 14, "middle", "bold", ORANGE)
    b += text(cx, 26, "Step 2: measure 144°", 15, "middle", "bold", BLUE)
    b += text(*pt(cx, cy, r + 18, 72), "Cricket", 15, "start", "bold", BLUE)
    # step 3
    cx = cxs[2]
    items = [("Cricket", 144), ("Football", 90), ("Kabaddi", 72), ("Badminton", 54)]
    b += pie(cx, cy, r, items)
    b += text(cx, 26, "Step 3: the other angles", 15, "middle", "bold", BLUE)
    assert [Fr(36, 10) * p for p in (40, 25, 20, 15)] == [d for _, d in items]
    svg("ch10_fig06_pie-steps.svg", 900, 310, b,
        "Drawing a pie chart in three steps. Step 1: a circle with one radius. Step 2: a 144 degree sector for cricket, "
        "measured with a protractor from that radius. Step 3: the finished chart with cricket 144, football 90, kabaddi "
        "72 and badminton 54 degrees.")


# ---------------------------------------------------------------- fig07 transport pie (for reading)
def fig07():
    items = [("Walk", 99), ("Bus", 135), ("Cycle", 81), ("Car", 45)]
    b = pie(260, 210, 140, items, name_r=158)
    b += text(260, 30, "How children come to school", 17, "middle", "bold")
    svg("ch10_fig07_transport-pie.svg", 520, 390, b,
        "Pie chart of how children come to school: walk 99 degrees, bus 135 degrees, cycle 81 degrees, car 45 degrees.")


# ---------------------------------------------------------------- fig08 inverse proportion table
def fig08():
    speeds = [20, 30, 40, 60, 80]
    times = [6, 4, 3, 2, Fr(3, 2)]
    x0, cw, y0, rh = 210, 90, 90, 46
    b = ""
    heads = ["Speed (km/h)", "Time (hours)", "Speed × time"]
    for r_, lab in enumerate(heads):
        b += rect(20, y0 + r_ * rh, x0 - 20, rh, fill=C1 if r_ < 2 else C3, sw=1.5)
        b += text(30, y0 + r_ * rh + rh / 2, lab, 15, "start", "bold")
    for i, (s, t) in enumerate(zip(speeds, times)):
        for r_, v in enumerate([s, t, s * t]):
            b += rect(x0 + i * cw, y0 + r_ * rh, cw, rh, fill="#ffffff" if r_ < 2 else C3, sw=1.5)
            v = "1.5" if v == Fr(3, 2) else str(v)
            b += text(x0 + i * cw + cw / 2, y0 + r_ * rh + rh / 2, v, 16, "middle", "bold")
    # arrows: 20 -> 40 is x2 (top), 6 -> 3 is x1/2 (below time row? draw at bottom)
    xa, xb = x0 + cw / 2, x0 + 2 * cw + cw / 2
    b += f'<path d="M {xa} {y0 - 6} Q {(xa + xb) / 2} {y0 - 50} {xb} {y0 - 6}" fill="none" stroke="{ORANGE}" stroke-width="2"/>\n'
    b += text((xa + xb) / 2, y0 - 46, "speed × 2  (20 → 40)", 16, "middle", "bold", ORANGE)
    yb = y0 + 3 * rh + 6
    b += f'<path d="M {xa} {yb} Q {(xa + xb) / 2} {yb + 46} {xb} {yb}" fill="none" stroke="{ORANGE}" stroke-width="2"/>\n'
    b += text((xa + xb) / 2, yb + 44, "time × ½  (6 → 3)", 16, "middle", "bold", ORANGE)
    assert all(s * t == 120 for s, t in zip(speeds, times))
    svg("ch10_fig08_inverse-table.svg", x0 + 5 * cw + 30, yb + 70, b,
        "Table for a 120 km journey: speeds 20, 30, 40, 60, 80 km/h take 6, 4, 3, 2, 1.5 hours. Speed times time is "
        "120 every time. Doubling the speed from 20 to 40 halves the time from 6 to 3.")


# ---------------------------------------------------------------- fig09 speed-time graph (inverse curve)
def fig09():
    ox, oy, sx, sy = 80, 340, 5, 42          # px per km/h, px per hour
    b = ""
    for v in range(0, 91, 10):
        b += line(ox + v * sx, oy, ox + v * sx, oy - 7 * sy, 0.6, "#cccccc")
        b += text(ox + v * sx, oy + 18, str(v), 14, "middle", "normal")
    for t in range(0, 8):
        b += line(ox, oy - t * sy, ox + 90 * sx, oy - t * sy, 0.6, "#cccccc")
        b += text(ox - 12, oy - t * sy, str(t), 14, "end", "normal")
    b += arrow(ox, oy, ox + 92 * sx + 10, oy) + arrow(ox, oy, ox, oy - 7 * sy - 20)
    b += text(ox + 45 * sx, oy + 44, "Speed (km/h)", 15, "middle", "bold")
    b += f'<text x="{ox - 46}" y="{oy - 3.5 * sy}" font-size="15" font-weight="bold" text-anchor="middle" ' \
         f'transform="rotate(-90 {ox - 46} {oy - 3.5 * sy})">Time (hours)</text>\n'
    pts = []
    v = 17.2
    while v <= 90:
        pts.append((ox + v * sx, oy - (120 / v) * sy))
        v += 0.5
    b += '<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="none" stroke="{ORANGE}" stroke-width="2.5"/>\n'
    for s, t in [(20, 6), (30, 4), (40, 3), (60, 2), (80, 1.5)]:
        assert s * t == 120
        b += circle(ox + s * sx, oy - t * sy, 5, fill=BLUE, w=1)
        b += text(ox + s * sx + 10, oy - t * sy - 14, f"({s}, {t:g})", 14, "start", "bold", BLUE)
    b += text(ox + 62 * sx, oy - 5.6 * sy, "speed × time = 120", 16, "middle", "bold", ORANGE)
    svg("ch10_fig09_speed-time-graph.svg", ox + 92 * sx + 40, oy + 60, b,
        "Graph of time against speed for a 120 km journey. The points (20, 6), (30, 4), (40, 3), (60, 2) and (80, 1.5) "
        "lie on a curve that falls steeply and then flattens; it is not a straight line.")


# ---------------------------------------------------------------- fig10 two tailors working together
def fig10():
    u, x0, y0 = 50, 60, 110
    b = text(x0 + 6 * u, 36, "The whole job = 12 equal parts", 16, "middle", "bold")
    for d in range(4):
        for k in range(3):
            x = x0 + (3 * d + k) * u
            mine = k < 2
            b += rect(x, y0, u, 54, fill=C1 if mine else C2, sw=1.5, color=BLUE if mine else ORANGE)
            b += text(x + u / 2, y0 + 27, "A" if mine else "B", 16, "middle", "bold", BLUE if mine else ORANGE)
        xm = x0 + (3 * d + 1.5) * u
        b += line(x0 + 3 * d * u, y0 - 14, x0 + 3 * (d + 1) * u, y0 - 14, 1.5)
        b += line(x0 + 3 * d * u, y0 - 20, x0 + 3 * d * u, y0 - 8, 1.5) + line(x0 + 3 * (d + 1) * u, y0 - 20, x0 + 3 * (d + 1) * u, y0 - 8, 1.5)
        b += text(xm, y0 - 32, f"day {d + 1}", 15, "middle", "bold")
    b += text(x0, y0 + 90, "A (alone: 6 days) does 2 parts a day.", 15, "start", "bold", BLUE)
    b += text(x0, y0 + 114, "B (alone: 12 days) does 1 part a day.", 15, "start", "bold", ORANGE)
    b += text(x0, y0 + 138, "Together: 3 parts a day, so 12 ÷ 3 = 4 days.", 15, "start", "bold")
    assert Fr(1, 6) + Fr(1, 12) == Fr(3, 12) and 12 // 3 == 4
    svg("ch10_fig10_work-together.svg", x0 + 12 * u + 60, y0 + 160, b,
        "A bar for the whole job cut into 12 equal parts and grouped into 4 days. Each day tailor A does 2 parts and "
        "tailor B does 1 part, so together they finish in 4 days.")


if __name__ == "__main__":
    for f in (fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08, fig09, fig10):
        f()
