"""Generate all SVG diagrams for Chapter 2 (Powers and Exponents).

Run from class8-maths:  python scripts/ch02_diagrams.py
Output: diagrams/ch02/ch02_figXX_<name>.svg  (checked by scripts/check_svgs.py 02)
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ch01_diagrams import INK, FILLS, FONT, text, line, poly, circle  # shared drawing helpers

OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams", "ch02")
os.makedirs(OUT, exist_ok=True)
ORANGE = "#c9661a"
SUP = str.maketrans("0123456789-+", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺")


def p(base, exp):
    """'2', 5 -> '2⁵' using superscript characters."""
    return f"{base}{str(exp).translate(SUP)}"


def svg(name, w, h, body, title):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w)}" height="{int(h)}" '
           f'viewBox="0 0 {int(w)} {int(h)}" font-family="{FONT}">\n<title>{title}</title>\n'
           f'<rect x="0" y="0" width="{int(w)}" height="{int(h)}" fill="#ffffff"/>\n{body}</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", name)


def rect(x, y, w, h, fill="none", sw=2, color=INK):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{color}" stroke-width="{sw}"/>\n'


def arrow_down(x, y1, y2):
    return line(x, y1, x, y2 - 8, 2) + poly([(x, y2), (x - 6, y2 - 10), (x + 6, y2 - 10)], fill=INK, w=1)


# ---------------------------------------------------------------- fig01 doubling tree
def fig01():
    levels, sp, dy = 4, 34, 72
    left, top = 40, 40
    n_leaves = 2 ** levels
    pos = {}
    for k in range(n_leaves):
        pos[(levels, k)] = left + sp / 2 + k * sp
    for lev in range(levels - 1, -1, -1):
        for k in range(2 ** lev):
            pos[(lev, k)] = (pos[(lev + 1, 2 * k)] + pos[(lev + 1, 2 * k + 1)]) / 2
    body = ""
    for lev in range(levels):
        for k in range(2 ** lev):
            for c in (2 * k, 2 * k + 1):
                body += line(pos[(lev, k)], top + lev * dy, pos[(lev + 1, c)], top + (lev + 1) * dy, 1.6)
    for lev in range(levels + 1):
        for k in range(2 ** lev):
            body += circle(pos[(lev, k)], top + lev * dy, 9, fill=ORANGE if lev == 0 else INK, w=1,
                           color=ORANGE if lev == 0 else INK)
    lx = left + n_leaves * sp + 30
    for lev in range(levels + 1):
        label = "Start: 1 person" if lev == 0 else f"Hour {lev}: {2 ** lev} people = {p(2, lev)}"
        body += text(lx, top + lev * dy, label, 16, anchor="start")
    svg("ch02_fig01_doubling-tree.svg", lx + 250, top + levels * dy + 40, body,
        "A tree in which one person forwards a message to two people every hour: 1, 2, 4, 8 and 16 people")


# ---------------------------------------------------------------- fig02 savings bar chart
def fig02():
    X0, Y0, W, H = 90, 330, 600, 280          # origin of plot area (bottom-left)
    ymax, days = 1100, 10
    Y = lambda v: Y0 - v / ymax * H
    body = ""
    for v in range(0, ymax + 1, 200):
        body += line(X0, Y(v), X0 + W, Y(v), 1, color="#c8cfe0")
        body += text(X0 - 10, Y(v), str(v), 14, anchor="end")
    slot = W / days
    bw = slot * 0.34
    for d in range(1, days + 1):
        cx = X0 + (d - 0.5) * slot
        a, b = 100 * d, 2 ** d
        body += rect(cx - bw - 1, Y(a), bw, Y0 - Y(a), fill=FILLS[0], sw=1.5)
        body += rect(cx + 1, Y(b), bw, Y0 - Y(b), fill=ORANGE, sw=1.5, color=ORANGE)
        body += text(cx, Y0 + 18, str(d), 14)
    body += line(X0, Y0, X0 + W, Y0, 2) + line(X0, Y0, X0, Y0 - H - 10, 2)
    body += text(X0 + W / 2, Y0 + 44, "Day", 16, weight="bold")
    body += f'<text x="26" y="{Y0 - H / 2:.1f}" font-size="16" font-weight="bold" text-anchor="middle" dominant-baseline="central" transform="rotate(-90 26 {Y0 - H / 2:.1f})">Amount saved (₹)</text>\n'
    lx, ly = X0 + 20, 24
    body += rect(lx, ly - 8, 16, 16, fill=FILLS[0], sw=1.5)
    body += text(lx + 24, ly, "Scheme A: ₹100 more each day", 15, anchor="start")
    body += rect(lx + 300, ly - 8, 16, 16, fill=ORANGE, sw=1.5, color=ORANGE)
    body += text(lx + 324, ly, "Scheme B: doubles each day", 15, anchor="start")
    svg("ch02_fig02_savings-growth.svg", X0 + W + 30, Y0 + 64, body,
        "Bar chart for days 1 to 10. Scheme A grows by 100 rupees a day to 1000; Scheme B doubles from 2 to 1024 and passes A on day 10")


# ---------------------------------------------------------------- fig03 choice tree
def fig03():
    cols = [70, 210, 350, 490]
    top, gap = 60, 44
    leaves = [top + i * gap for i in range(8)]
    body = ""
    for i, q in enumerate(["Q1", "Q2", "Q3"]):
        body += text(cols[i + 1], 24, q, 16, weight="bold")
    # node y-positions per level
    ys = {3: leaves}
    for lev in (2, 1, 0):
        ys[lev] = [(ys[lev + 1][2 * k] + ys[lev + 1][2 * k + 1]) / 2 for k in range(2 ** lev)]
    labels = {0: ["Start"]}
    for lev in (1, 2, 3):
        labels[lev] = ["T" if k % 2 == 0 else "F" for k in range(2 ** lev)]
    for lev in range(3):
        for k, y in enumerate(ys[lev]):
            for c in (2 * k, 2 * k + 1):
                x1 = cols[lev] + (30 if lev == 0 else 14)
                body += line(x1, y, cols[lev + 1] - 14, ys[lev + 1][c], 1.6)
    body += rect(cols[0] - 30, ys[0][0] - 14, 60, 28, fill=FILLS[0], sw=2)
    body += text(cols[0], ys[0][0], "Start", 15, weight="bold")
    for lev in (1, 2, 3):
        for k, y in enumerate(ys[lev]):
            fill = FILLS[2] if labels[lev][k] == "T" else FILLS[3]
            body += circle(cols[lev], y, 14, fill=fill, w=2)
            body += text(cols[lev], y, labels[lev][k], 15, weight="bold")
    for k, y in enumerate(leaves):
        word = "".join("TF"[(k >> s) & 1] for s in (2, 1, 0))
        body += text(cols[3] + 36, y, word, 16, anchor="start")
    body += text(cols[3] + 36, leaves[-1] + 40, "8 ways = 2 × 2 × 2 = 2³", 16, anchor="start", weight="bold")
    svg("ch02_fig03_choice-tree.svg", 760, leaves[-1] + 66, body,
        "Tree diagram for answering three true-or-false questions: each question splits into T and F, giving 8 ways")


# ---------------------------------------------------------------- fig04 product law boxes
def fig04():
    b, gx = 40, 40
    body = ""
    y1, y2 = 50, 170
    for i in range(3):
        body += rect(gx + i * b, y1, b, b, fill=FILLS[0])
        body += text(gx + i * b + b / 2, y1 + b / 2, "2", 18, weight="bold")
    body += text(gx + 1.5 * b, y1 - 22, f"{p(2, 3)} (3 factors)", 16)
    body += text(gx + 3 * b + 30, y1 + b / 2, "×", 22, weight="bold")
    x2 = gx + 3 * b + 60
    for i in range(4):
        body += rect(x2 + i * b, y1, b, b, fill=FILLS[1])
        body += text(x2 + i * b + b / 2, y1 + b / 2, "2", 18, weight="bold")
    body += text(x2 + 2 * b, y1 - 22, f"{p(2, 4)} (4 factors)", 16)
    for i in range(7):
        body += rect(gx + i * b, y2, b, b, fill=FILLS[0] if i < 3 else FILLS[1])
        body += text(gx + i * b + b / 2, y2 + b / 2, "2", 18, weight="bold")
    body += text(gx + 7 * b + 20, y2 + b / 2, f"= {p(2, 7)} = {p(2, '3+4')}", 18, anchor="start", weight="bold")
    body += text(gx + 3.5 * b, y2 + b + 26, "3 + 4 = 7 factors of 2 in all", 16)
    body += arrow_down(gx + 3.5 * b, y1 + b + 12, y2 - 10)
    svg("ch02_fig04_product-law-boxes.svg", max(x2 + 4 * b + 40, gx + 7 * b + 160), y2 + b + 50, body,
        "Three boxes of 2 times four boxes of 2 give seven boxes of 2: 2 to the 3 times 2 to the 4 equals 2 to the 7")


# ---------------------------------------------------------------- fig05 power ladder (base 3)
def fig05():
    rows = [(4, "81"), (3, "27"), (2, "9"), (1, "3"), (0, "1"), (-1, "1/3"), (-2, "1/9")]
    bw, bh, gap = 200, 40, 26
    x, top = 120, 30
    body = ""
    for i, (e, v) in enumerate(rows):
        y = top + i * (bh + gap)
        fill = FILLS[0] if e > 0 else FILLS[1]
        body += rect(x, y, bw, bh, fill=fill, sw=2)
        body += text(x + bw / 2, y + bh / 2, f"{p(3, e)} = {v}", 18, weight="bold")
        if i < len(rows) - 1:
            body += arrow_down(x + bw / 2, y + bh + 2, y + bh + gap - 2)
            body += text(x + bw / 2 + 16, y + bh + gap / 2, "÷ 3", 15, anchor="start")
    yb = top + 4 * (bh + gap)
    body += text(x + bw + 30, yb + bh, "Keep dividing by 3:", 16, anchor="start", weight="bold")
    body += text(x + bw + 30, yb + bh + 26, "zero and negative", 16, anchor="start")
    body += text(x + bw + 30, yb + bh + 50, "exponents appear", 16, anchor="start")
    H = top + len(rows) * (bh + gap)
    svg("ch02_fig05_power-ladder.svg", x + bw + 240, H, body,
        "Ladder of powers of 3 from 3 to the 4 equals 81 down to 3 to the minus 2 equals one-ninth, dividing by 3 at each step")


# ---------------------------------------------------------------- fig06 place value with powers of 10
def fig06():
    exps = [4, 3, 2, 1, 0, -1, -2, -3]
    names = ["Ten thousands", "Thousands", "Hundreds", "Tens", "Ones", "Tenths", "Hundredths", "Thousandths"]
    cw, rh = 112, 40
    x0, y0 = 30, 20
    body = ""
    for i, (e, nm) in enumerate(zip(exps, names)):
        x = x0 + i * cw
        body += rect(x, y0, cw, rh, fill=FILLS[0] if e >= 0 else FILLS[1], sw=1.5)
        body += text(x + cw / 2, y0 + rh / 2, nm, 14, weight="bold")
        body += rect(x, y0 + rh, cw, rh, fill="#ffffff", sw=1.5)
        body += text(x + cw / 2, y0 + 1.5 * rh, p(10, e), 18, weight="bold")
    rows = [("30592", {4: 3, 3: 0, 2: 5, 1: 9, 0: 2}), ("7.408", {0: 7, -1: 4, -2: 0, -3: 8})]
    for r, (label, dg) in enumerate(rows):
        y = y0 + (2 + r) * rh
        for i, e in enumerate(exps):
            body += rect(x0 + i * cw, y, cw, rh, sw=1.5)
            if e in dg:
                body += text(x0 + i * cw + cw / 2, y + rh / 2, str(dg[e]), 20, weight="bold")
        body += text(x0 + 8 * cw + 16, y + rh / 2, label, 18, anchor="start")
    xd = x0 + 5 * cw
    body += line(xd, y0, xd, y0 + 4 * rh, 4, color=ORANGE)
    body += circle(xd, y0 + 3.75 * rh, 5, fill=ORANGE, w=1, color=ORANGE)
    body += text(xd, y0 + 4 * rh + 22, "decimal point", 15, weight="bold", fill=ORANGE)
    svg("ch02_fig06_place-value-powers.svg", x0 + 8 * cw + 100, y0 + 4 * rh + 44, body,
        "Place-value chart with columns 10 to the 4 down to 10 to the minus 3, showing the digits of 30592 and 7.408")


# ---------------------------------------------------------------- fig08 powers-of-ten scale
def fig_scale():
    lo, hi, d = -3, 12, 58
    X0, Y = 120, 110
    X = lambda e: X0 + (e - lo) * d
    W = X(hi) + 70
    body = line(X(lo) - 10, Y, X(hi) + 14, Y, 2.5)
    body += poly([(X(hi) + 24, Y), (X(hi) + 12, Y - 6), (X(hi) + 12, Y + 6)], fill=INK, w=1)
    for e in range(lo, hi + 1):
        body += line(X(e), Y - 7, X(e), Y + 7, 2)
        body += text(X(e), Y + 24, p(10, e), 15)
    body += text(X(lo) - 10, Y + 160, "Length in metres. Each step to the right is 10 times the one before.", 15, anchor="start")
    items = [("Ant (about 5 mm)", 5e-3, -1), ("Student (1.5 m)", 1.5, 1), ("Qutub Minar (73 m)", 73, -2),
             ("Mount Everest (8849 m)", 8849, 2), ("Earth's diameter (about 12,700 km)", 1.27e7, -1),
             ("Earth to Moon (about 3,84,000 km)", 3.84e8, 1), ("Earth to Sun (about 15 crore km)", 1.5e11, -2)]
    for name, val, lev in items:
        x = X(math.log10(val))
        ly = Y - 40 if lev == -1 else Y - 84 if lev == -2 else Y + 78 if lev == 1 else Y + 120
        y_start = Y - 8 if lev < 0 else Y + 34          # below-labels start under the tick labels
        body += line(x, y_start, x, ly + (10 if lev < 0 else -10), 1.2, extra='stroke-dasharray="4 3"')
        body += circle(x, Y, 6, fill=ORANGE, w=1, color=ORANGE)
        anchor = "middle"
        if x + 0.56 * 15 * len(name) / 2 > W - 10:
            anchor = "end"
        if x - 0.56 * 15 * len(name) / 2 < 10:
            anchor = "start"
        body += text(x, ly, name, 15, anchor=anchor)
    svg("ch02_fig08_powers-of-ten-scale.svg", W, Y + 180, body,
        "Scale of lengths from 10 to the minus 3 metres to 10 to the 12 metres marking an ant, a student, the Qutub Minar, "
        "Mount Everest, the Earth's diameter, the Earth-Moon distance and the Earth-Sun distance")


# ---------------------------------------------------------------- fig07 Indian vs international place value
def fig_charts():
    digits = "987654321"
    cw, rh = 62, 38
    x0 = 30
    body = ""

    def chart(y, groups, written, reading, title):
        nonlocal body
        body += text(x0, y - 26, title, 17, anchor="start", weight="bold")
        col = 0
        for gname, n, fill in groups:
            body += rect(x0 + col * cw, y, n * cw, rh, fill=fill, sw=1.5)
            body += text(x0 + (col + n / 2) * cw, y + rh / 2, gname, 15, weight="bold")
            col += n
        for i in range(9):
            e = 8 - i
            body += rect(x0 + i * cw, y + rh, cw, rh, sw=1.2)
            body += text(x0 + i * cw + cw / 2, y + 1.5 * rh, p(10, e), 15)
            body += rect(x0 + i * cw, y + 2 * rh, cw, rh, sw=1.2)
            body += text(x0 + i * cw + cw / 2, y + 2.5 * rh, digits[i], 20, weight="bold")
        body += text(x0, y + 3 * rh + 22, written, 18, anchor="start", weight="bold")
        body += text(x0 + 170, y + 3 * rh + 22, reading, 15, anchor="start")

    chart(50, [("Crores", 2, FILLS[0]), ("Lakhs", 2, FILLS[1]), ("Thousands", 2, FILLS[2]), ("Ones", 3, FILLS[4])],
          "98,76,54,321", "98 crore 76 lakh 54 thousand 3 hundred 21", "Indian system")
    chart(290, [("Millions", 3, FILLS[0]), ("Thousands", 3, FILLS[2]), ("Ones", 3, FILLS[4])],
          "987,654,321", "987 million 654 thousand 3 hundred 21", "International system")
    svg("ch02_fig07_indian-international.svg", x0 + 9 * cw + 140, 290 + 3 * 38 + 50, body,
        "The number 987654321 in the Indian place-value chart (crores, lakhs, thousands, ones) and the international chart (millions, thousands, ones)")


if __name__ == "__main__":
    for f in (fig01, fig02, fig03, fig04, fig05, fig06, fig_charts, fig_scale):
        f()
