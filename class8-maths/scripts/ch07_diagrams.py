"""Generate all SVG diagrams for Chapter 7 (Ratio and Proportion I).

Run from class8-maths:  python scripts/ch07_diagrams.py
Output: diagrams/ch07/ch07_figXX_<name>.svg  (checked by scripts/check_svgs.py 07)
Lengths are drawn to scale from the numbers used in the chapter; key numbers are asserted.
"""
import math
import os
import sys
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(__file__))
from ch01_diagrams import INK, FONT, text, line  # shared drawing helpers
from ch06_diagrams import rect, brace_h, brace_v, cell_grid, ORANGE, GREY, BLUE, C1, C2, C3

OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams", "ch07")
os.makedirs(OUT, exist_ok=True)
GREEN = "#3f6b2a"


def svg(name, w, h, body, title):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w)}" height="{int(h)}" '
           f'viewBox="0 0 {int(w)} {int(h)}" font-family="{FONT}">\n<title>{title}</title>\n'
           f'<rect x="0" y="0" width="{int(w)}" height="{int(h)}" fill="#ffffff"/>\n{body}</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", name)


def poly(pts, fill="none", color=INK, sw=2):
    P = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{P}" fill="{fill}" stroke="{color}" stroke-width="{sw}"/>\n'


def circ(cx, cy, r, fill="none", color=INK, sw=2):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{color}" stroke-width="{sw}"/>\n'


# ---------------------------------------------------------------- fig01 photo resize
def picture(x, y, w, h):
    """A simple house-and-sun picture drawn in unit coordinates, stretched to w x h."""
    X = lambda u: x + u * w
    Y = lambda v: y + v * h
    b = rect(x, y, w, h, fill="#f4f8fd", sw=2, color=BLUE)
    b += poly([(X(.2), Y(.55)), (X(.6), Y(.55)), (X(.6), Y(.92)), (X(.2), Y(.92))], fill=C2, color=ORANGE)
    b += poly([(X(.14), Y(.57)), (X(.4), Y(.28)), (X(.66), Y(.57))], fill="#e6b48a", color=ORANGE)
    b += poly([(X(.34), Y(.72)), (X(.46), Y(.72)), (X(.46), Y(.92)), (X(.34), Y(.92))], fill="#ffffff", color=ORANGE)
    # sun as an ellipse so that it stretches with the picture
    b += (f'<ellipse cx="{X(.8):.1f}" cy="{Y(.24):.1f}" rx="{.09 * w:.1f}" ry="{.12 * h:.1f}" fill="#f7e08a" '
          f'stroke="{ORANGE}" stroke-width="1.5"/>\n')
    return b


def fig01():
    u = 2.5                              # px per mm
    photos = [("Original", 40, 30, "40 mm × 30 mm", "ratio 4 : 3"),
              ("Print P", 80, 60, "80 mm × 60 mm", "both × 2: same shape"),
              ("Print Q", 70, 60, "70 mm × 60 mm", "both + 30 mm: shape changed")]
    x, base = 40, 60 + 60 * u
    b = ""
    for name, w, h, dims, note in photos:
        W, H = w * u, h * u
        b += picture(x, base - H, W, H)
        b += text(x + W / 2, base - H - 12, name, 16, "middle", "bold")
        b += text(x + W / 2, base + 26, dims, 15, "middle", "normal")
        b += text(x + W / 2, base + 50, note, 15, "middle", "bold", BLUE if "same" in note or "4 : 3" in note else ORANGE)
        x += W + 60
    assert Fr(40, 30) == Fr(80, 60) != Fr(70, 60)
    svg("ch07_fig01_photo-resize.svg", x - 20, base + 70, b,
        "An original photo 40 mm by 30 mm, print P 80 mm by 60 mm with the same shape, and print Q 70 mm by 60 mm "
        "whose shape has changed")


# ---------------------------------------------------------------- fig02 ratio bar model
def fig02():
    s, x0, y0 = 50, 120, 40
    b = text(x0 - 16, y0 + s / 2 + 6, "Boys", 16, "end", "bold", BLUE)
    for i in range(3):
        b += rect(x0 + i * s, y0, s, s, fill=C1, sw=2, color=BLUE)
    b += text(x0 - 16, y0 + 1.6 * s + s / 2 + 6, "Girls", 16, "end", "bold", ORANGE)
    for i in range(5):
        b += rect(x0 + i * s, y0 + 1.6 * s, s, s, fill=C2, sw=2, color=ORANGE)
    tx = x0 + 5 * s + 40
    notes = [("For every 3 boys there are 5 girls.", INK, "normal"),
             ("boys : girls = 3 : 5", BLUE, "bold"),
             ("girls : boys = 5 : 3", ORANGE, "bold"),
             ("Order matters!", INK, "normal")]
    for i, (t, c, wgt) in enumerate(notes):
        b += text(tx, y0 + 18 + i * 32, t, 16, "start", wgt, c)
    svg("ch07_fig02_ratio-bars.svg", tx + 340, y0 + 2.6 * s + 30, b,
        "Bar model: a row of 3 blue blocks for boys and a row of 5 orange blocks for girls; boys to girls is 3 : 5 "
        "and girls to boys is 5 : 3")


# ---------------------------------------------------------------- fig03 double number line
def fig03():
    u, x0, y1, y2 = 42, 60, 70, 170
    L = 14 * u
    b = line(x0, y1, x0 + L, y1, 2, BLUE) + line(x0, y2, x0 + L, y2, 2, ORANGE)
    b += text(x0 + L + 10, y1 + 6, "notebooks", 15, "start", "bold", BLUE)
    b += text(x0 + L + 10, y2 + 6, "cost (₹)", 15, "start", "bold", ORANGE)
    for k in (0, 4, 8, 12, 13):
        X = x0 + k * u
        col = INK if k != 13 else ORANGE
        b += line(X, y1 - 8, X, y1 + 8, 2, BLUE) + line(X, y2 - 8, X, y2 + 8, 2, ORANGE)
        b += text(X, y1 - 16, str(k), 16, "middle", "bold", BLUE)
        b += text(X, y2 + 30, str(37 * k), 16, "middle", "bold", col)
        if k:
            b += line(X, y1 + 12, X, y2 - 12, 1, GREY, 'stroke-dasharray="4 4"')
    b += text(x0 + 13 * u, y2 + 54, "13 notebooks cost ₹481", 15, "middle", "bold", ORANGE)
    b += text(x0 + 6 * u, y2 + 54, "1 notebook costs ₹296 ÷ 8 = ₹37", 15, "middle", "normal")
    assert 37 * 8 == 296 and 37 * 13 == 481
    svg("ch07_fig04_double-number-line.svg", x0 + L + 110, y2 + 75, b,
        "Double number line: notebooks 0, 4, 8, 12 and 13 on top, matching costs 0, 148, 296, 444 and 481 rupees below")


# ---------------------------------------------------------------- fig04 sharing bar
def fig04():
    s, x0, y0 = 90, 140, 70
    b = brace_h(x0, x0 + 5 * s, y0 - 14, "Profit ₹9,500 = 5 equal parts")
    for i in range(5):
        fill, col = (C1, BLUE) if i < 2 else (C2, ORANGE)
        b += rect(x0 + i * s, y0, s, 50, fill=fill, sw=2, color=col)
        b += text(x0 + i * s + s / 2, y0 + 31, "₹1,900", 15, "middle", "bold", col)
    b += brace_h(x0, x0 + 2 * s, y0 + 74, "Asha: 2 parts = ₹3,800", above=False, color=BLUE)
    b += brace_h(x0 + 2 * s, x0 + 5 * s, y0 + 74, "Firoz: 3 parts = ₹5,700", above=False, color=ORANGE)
    b += text(x0 - 14, y0 + 31, "2 : 3", 17, "end", "bold")
    assert 9500 / 5 == 1900 and 2 * 1900 == 3800 and 3 * 1900 == 5700
    svg("ch07_fig05_sharing-bar.svg", x0 + 5 * s + 50, y0 + 125, b,
        "A bar for a profit of 9,500 rupees split into 5 equal parts of 1,900 rupees; Asha gets 2 parts (3,800 rupees) "
        "and Firoz gets 3 parts (5,700 rupees)")


# ---------------------------------------------------------------- fig05 mixture bars
def fig05():
    s, x0 = 56, 150
    b = ""
    rows = [("Before", 60, 7, 2, False, "36 L, milk : water = 7 : 2"), ("After", 170, 7, 3, True, "40 L, milk : water = 7 : 3")]
    for name, y, mk, wt, add, note in rows:
        b += text(x0 - 16, y + 32, name, 16, "end", "bold")
        for i in range(mk + wt):
            milk = i < mk
            new = add and i == mk + wt - 1
            b += rect(x0 + i * s, y, s, 50, fill="#ffffff" if milk else (C3 if new else C1), sw=2,
                      color=GREY if milk else (GREEN if new else BLUE))
            b += text(x0 + i * s + s / 2, y + 31, "4 L", 15, "middle", "bold", INK if milk else (GREEN if new else BLUE))
        b += text(x0 + (mk + wt) * s + 20, y + 31, note, 15, "start", "normal")
    b += text(x0 + 3.5 * s, 50, "milk (7 parts, 28 L)", 15, "middle", "bold", INK)
    b += text(x0 + 9.5 * s, 160, "add 4 L", 15, "middle", "bold", GREEN)
    b += text(x0 + 8 * s, 50, "water", 15, "middle", "bold", BLUE)
    assert 36 * Fr(7, 9) == 28 and 28 * Fr(3, 7) == 12 and 12 - 8 == 4
    svg("ch07_fig06_mixture-bars.svg", x0 + 10 * s + 260, 250, b,
        "Before: 7 white blocks of milk and 2 blue blocks of water, each 4 litres, 36 litres in all. After: one green "
        "block of 4 litres of water is added, giving milk to water 7 : 3")


# ---------------------------------------------------------------- fig06 one square metre
def fig06():
    S, x0, y0 = 300, 90, 50
    b = cell_grid(x0, y0, 10, 10, S / 10, C1, BLUE)
    b += rect(x0, y0, S / 10, S / 10, fill=C2, sw=2, color=ORANGE)
    b += brace_h(x0, x0 + S, y0 - 14, "1 m = 100 cm")
    b += brace_v(y0, y0 + S, x0 - 14, "100 cm")
    tx = x0 + S + 40
    notes = [("Each small square:", INK, "normal"), ("10 cm × 10 cm = 100 cm²", ORANGE, "bold"),
             ("There are 10 × 10 = 100 of them.", INK, "normal"), ("1 m² = 100 × 100 cm²", INK, "normal"),
             ("= 10,000 cm²", BLUE, "bold")]
    for i, (t, c, wgt) in enumerate(notes):
        b += text(tx, y0 + 60 + i * 32, t, 16, "start", wgt, c)
    assert 10 * 10 * 100 == 10000 == 100 * 100
    svg("ch07_fig07_square-metre.svg", tx + 310, y0 + S + 30, b,
        "A square of side 1 metre (100 cm) divided into a 10 by 10 grid of small squares, each 10 cm by 10 cm "
        "(100 square cm); 1 square metre = 10,000 square cm")


# ---------------------------------------------------------------- fig07 thermometer scales
def fig07():
    k, top, xm = 3.0, 50, 330          # px per degree C; scale from 100 C (top) to -40 C
    Y = lambda c: top + (100 - c) * k
    b = rect(xm - 14, Y(100) - 10, 28, Y(-40) - Y(100) + 20, fill="#ffffff", sw=2, color=INK)
    b += rect(xm - 6, Y(37), 12, Y(-40) - Y(37) + 6, fill="#e8836b", sw=0, color="#e8836b")
    b += circ(xm, Y(-40) + 30, 22, fill="#e8836b", color=INK)
    b += text(xm - 60, top - 22, "°C", 18, "middle", "bold", BLUE)
    b += text(xm + 60, top - 22, "°F", 18, "middle", "bold", ORANGE)
    marks = [(100, "water boils"), (37, "body temperature"), (20, "room"), (0, "water freezes"), (-40, "same on both!")]
    for c, note in marks:
        f = Fr(9, 5) * c + 32
        fs = f"{float(f):g}"
        b += line(xm - 22, Y(c), xm - 14, Y(c), 2, BLUE) + line(xm + 14, Y(c), xm + 22, Y(c), 2, ORANGE)
        b += text(xm - 30, Y(c) + 6, f"{c}", 16, "end", "bold", BLUE)
        b += text(xm + 30, Y(c) + 6, fs, 16, "start", "bold", ORANGE)
        b += text(xm + 100, Y(c) + 6, note, 15, "start", "normal")
    b += text(40, Y(60), "F = 9/5 × C + 32", 16, "start", "bold")
    b += text(40, Y(60) + 28, "C = 5/9 × (F − 32)", 16, "start", "bold")
    assert Fr(9, 5) * 37 + 32 == Fr(986, 10) and Fr(9, 5) * -40 + 32 == -40
    svg("ch07_fig08_temperature-scales.svg", xm + 300, Y(-40) + 70, b,
        "A thermometer with a Celsius scale on the left and a Fahrenheit scale on the right: 100 C = 212 F (water boils), "
        "37 C = 98.6 F (body temperature), 20 C = 68 F, 0 C = 32 F (water freezes), -40 C = -40 F")


# ---------------------------------------------------------------- fig08 map with scale
def fig08():
    u, x0, y0 = 120, 90, 250
    RS, RK, SK = 3.5, 2.4, 2.1
    kx = (RK ** 2 - SK ** 2 + RS ** 2) / (2 * RS)
    ky = math.sqrt(RK ** 2 - kx ** 2)
    R, S, K = (x0, y0), (x0 + RS * u, y0), (x0 + kx * u, y0 - ky * u)
    assert abs(math.dist(R, K) / u - RK) < 1e-9 and abs(math.dist(S, K) / u - SK) < 1e-9
    b = rect(20, 20, RS * u + 150, 330, fill="#fbfaf3", sw=1.5, color=GREY)
    b += line(*R, *S, 3, BLUE) + line(*R, *K, 3, ORANGE) + line(*K, *S, 3, ORANGE)
    for (px, py), name, dx, dy, anc in ((R, "Rampur", 0, 30, "middle"), (S, "Sitapur", 0, 30, "middle"),
                                        (K, "Kheda", 0, -16, "middle")):
        b += circ(px, py, 7, fill=INK, color=INK)
        b += text(px + dx, py + dy, name, 16, anc, "bold")
    b += text((R[0] + S[0]) / 2, y0 - 14, "3.5 cm", 15, "middle", "bold", BLUE)
    mx, my = (R[0] + K[0]) / 2, (R[1] + K[1]) / 2
    b += text(mx - 14, my, "2.4 cm", 15, "end", "bold", ORANGE)
    mx, my = (S[0] + K[0]) / 2, (S[1] + K[1]) / 2
    b += text(mx + 14, my, "2.1 cm", 15, "start", "bold", ORANGE)
    # scale bar: 1 cm = 4 km
    sx, sy = 60, 320
    b += rect(sx, sy - 8, u, 8, fill=INK, sw=1, color=INK)
    b += text(sx + u + 12, sy, "1 cm on the map = 4 km", 15, "start", "bold")
    # north arrow
    nx, ny = RS * u + 130, 60
    b += poly([(nx, ny), (nx - 9, ny + 26), (nx + 9, ny + 26)], fill=INK, color=INK) + text(nx, ny + 46, "N", 16, "middle", "bold")
    svg("ch07_fig09_village-map.svg", RS * u + 190, 370, b,
        "Map with scale 1 cm = 4 km. Rampur and Sitapur are 3.5 cm apart on a straight road. A second route goes through "
        "Kheda: Rampur to Kheda 2.4 cm and Kheda to Sitapur 2.1 cm")


# ---------------------------------------------------------------- fig09 rectangles for 7A Q3
def fig09():
    u, gap, base = 10, 34, 170
    R = [("A", 12, 8), ("B", 18, 12), ("C", 16, 12), ("D", 9, 6), ("E", 14, 10)]
    x, b = 30, ""
    for name, w, h in R:
        b += rect(x, base - h * u, w * u, h * u, fill=C1 if name == "A" else "#ffffff", sw=2, color=BLUE)
        b += text(x + w * u / 2, base - h * u / 2 + 7, name, 18, "middle", "bold", BLUE)
        b += text(x + w * u / 2, base + 26, f"{w} cm × {h} cm", 15, "middle", "normal")
        x += w * u + gap
    svg("ch07_fig03_rectangles.svg", x, base + 45, b,
        "Five rectangles drawn to scale: A 12 cm by 8 cm (shaded), B 18 cm by 12 cm, C 16 cm by 12 cm, D 9 cm by 6 cm "
        "and E 14 cm by 10 cm")


# ---------------------------------------------------------------- fig10 flat plan
def fig10():
    u, x0, y0 = 60, 80, 70
    hw, bw, hh = 6, 4.5, 4
    b = rect(x0, y0, hw * u, hh * u, fill=C1, sw=3, color=BLUE)
    b += rect(x0 + hw * u, y0, bw * u, hh * u, fill=C2, sw=3, color=ORANGE)
    b += text(x0 + hw * u / 2, y0 + hh * u / 2 + 6, "Hall", 18, "middle", "bold", BLUE)
    b += text(x0 + (hw + bw / 2) * u, y0 + hh * u / 2 + 6, "Bedroom", 18, "middle", "bold", ORANGE)
    b += brace_h(x0, x0 + hw * u, y0 - 14, "6 cm")
    b += brace_h(x0 + hw * u, x0 + (hw + bw) * u, y0 - 14, "4.5 cm")
    b += brace_v(y0, y0 + hh * u, x0 - 14, "4 cm")
    b += text(x0 + (hw + bw) * u / 2, y0 + hh * u + 40, "Plan of a flat. Scale 1 : 100", 16, "middle", "bold")
    svg("ch07_fig10_flat-plan.svg", x0 + (hw + bw) * u + 40, y0 + hh * u + 60, b,
        "Plan of a flat at scale 1 : 100: a hall 6 cm by 4 cm next to a bedroom 4.5 cm by 4 cm")


if __name__ == "__main__":
    for f in (fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08, fig09, fig10):
        f()
