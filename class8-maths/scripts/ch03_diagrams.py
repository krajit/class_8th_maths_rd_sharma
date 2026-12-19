"""Generate all SVG diagrams for Chapter 3 (The Story of Numbers and Number Systems).

Run from class8-maths:  python scripts/ch03_diagrams.py
Output: diagrams/ch03/ch03_figXX_<name>.svg  (checked by scripts/check_svgs.py 03)
All symbols (Egyptian, Babylonian, Mayan, Chinese rod) are our own simple drawings,
built from coordinates computed here.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ch01_diagrams import INK, FILLS, FONT, text, line, poly, circle  # shared drawing helpers

OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams", "ch03")
os.makedirs(OUT, exist_ok=True)
ORANGE = "#c9661a"
GREY = "#6b6b6b"


def svg(name, w, h, body, title):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w)}" height="{int(h)}" '
           f'viewBox="0 0 {int(w)} {int(h)}" font-family="{FONT}">\n<title>{title}</title>\n'
           f'<rect x="0" y="0" width="{int(w)}" height="{int(h)}" fill="#ffffff"/>\n{body}</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", name)


def rect(x, y, w, h, fill="none", sw=2, color=INK, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
            f'stroke="{color}" stroke-width="{sw}"{d}/>\n')


def path(d, fill="none", w=2, color=INK):
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>\n'


def ellipse(cx, cy, rx, ry, fill="none", w=2, color=INK):
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{color}" stroke-width="{w}"/>\n'


# ---------------------------------------------------------------- fig01 one-to-one matching
def goat(x, y):
    """A simple goat facing right, centred at (x, y)."""
    b = ellipse(x, y, 20, 11, fill=FILLS[0], w=2)
    b += circle(x + 22, y - 10, 7, fill=FILLS[0], w=2)
    b += line(x + 24, y - 17, x + 20, y - 25, 2)            # horn
    for dx in (-13, -6, 6, 13):
        b += line(x + dx, y + 9, x + dx, y + 24, 2)          # legs
    b += line(x - 20, y - 3, x - 27, y - 9, 2)               # tail
    return b


def fig01():
    n_goats, n_pebbles, sp, x0 = 5, 7, 82, 70
    gy, py = 105, 230
    body = text(x0 - 30, 50, "Goats that came back in the evening", 16, "start", "bold")
    for i in range(n_goats):
        body += goat(x0 + i * sp, gy)
    for i in range(n_pebbles):
        x = x0 + i * sp
        extra = i >= n_goats
        if not extra:
            body += line(x, gy + 26, x, py - 14, 1.6, extra='stroke-dasharray="5 4"')
        body += circle(x, py, 11, fill=ORANGE if extra else "#bdbdbd", w=2, color=ORANGE if extra else INK)
    body += text(x0 - 30, py + 40, "Pebbles kept in the morning: one for each goat", 16, "start", "bold")
    body += text(x0 + 5.5 * sp + 10, py - 40, "2 pebbles have no goat:", 16, "middle", "normal", ORANGE)
    body += text(x0 + 5.5 * sp + 10, py - 20, "2 goats are missing", 16, "middle", "bold", ORANGE)
    svg("ch03_fig01_one-to-one-matching.svg", x0 + 6 * sp + 90, py + 70, body,
        "Five returning goats matched one to one with seven pebbles; two pebbles are left over")


# ---------------------------------------------------------------- fig02 tally marks
def tally(x, y, n, sp=13, h=46):
    """Draw n tally marks starting at x; every fifth mark is a slash. Returns (svg, end_x)."""
    b = ""
    while n > 0:
        k = min(n, 5)
        sticks = min(k, 4)
        for i in range(sticks):
            b += line(x + i * sp, y, x + i * sp, y + h, 2.4)
        if k == 5:
            b += line(x - 6, y + h - 6, x + 3 * sp + 6, y + 6, 2.4, ORANGE)
        x += sticks * sp + (22 if k == 5 else 0)
        n -= k
    return b, x


def fig02():
    body = text(30, 30, "23 single marks: slow to count", 16, "start", "bold")
    for i in range(23):
        body += line(40 + i * 15, 55, 40 + i * 15, 101, 2.4)
    body += text(30, 145, "The same 23 marks in bundles of five", 16, "start", "bold")
    b, x_end = tally(40, 170, 23)
    body += b
    body += text(30, 250, "5 + 5 + 5 + 5 + 3 = 23", 18, "start", "bold", ORANGE)
    svg("ch03_fig02_tally-marks.svg", 430, 285, body,
        "Twenty-three tally marks written one by one, and again in four bundles of five plus three")


# ---------------------------------------------------------------- fig03 grouping 38 in tens and in fives
def dots_box(x, y, cols, rows, sp=16, r=5, fill=INK, box=True):
    b = ""
    if box:
        b += rect(x, y, cols * sp + 8, rows * sp + 8, fill=FILLS[1], sw=1.6)
    for i in range(rows):
        for j in range(cols):
            b += circle(x + 4 + sp / 2 + j * sp, y + 4 + sp / 2 + i * sp, r, fill=fill, w=1)
    return b


def fig03():
    body = ""
    # left panel: groups of ten
    lx, top = 40, 70
    body += text(lx, 35, "Grouping in tens", 18, "start", "bold")
    for k in range(3):
        body += dots_box(lx, top + k * 50, 5, 2)
    body += dots_box(lx + 120, top, 4, 2, box=False)
    body += text(lx + 120, top + 70, "8 loose", 16, "start")
    body += text(lx, top + 175, "38 = 3 tens + 8 ones", 17, "start", "bold", ORANGE)
    # right panel: groups of five, and one group of 5 fives
    rx = 400
    body += text(rx, 35, "Grouping in fives", 18, "start", "bold")
    body += dots_box(rx, top, 5, 5)
    body += text(rx + 44, top + 105, "25", 16)
    for k in range(2):
        body += dots_box(rx + 110, top + k * 38, 5, 1)
    body += text(rx + 154, top + 90, "5 and 5", 16)
    body += dots_box(rx + 225, top, 3, 1, box=False)
    body += text(rx + 249, top + 40, "3 loose", 16)
    body += text(rx, top + 175, "38 = 1 × 25 + 2 × 5 + 3 ones", 17, "start", "bold", ORANGE)
    body += line(370, 25, 370, top + 185, 1.2, GREY, 'stroke-dasharray="4 4"')
    svg("ch03_fig03_grouping-38.svg", 730, top + 200, body,
        "Thirty-eight dots grouped as three tens and eight ones, and as one twenty-five, two fives and three ones")


# ---------------------------------------------------------------- fig04 Roman numerals
def fig04():
    body = text(30, 30, "The seven Roman symbols", 18, "start", "bold")
    syms = [("I", 1), ("V", 5), ("X", 10), ("L", 50), ("C", 100), ("D", 500), ("M", "1000")]
    cw, x0, y0 = 74, 30, 50
    for i, (s, v) in enumerate(syms):
        x = x0 + i * cw
        body += rect(x, y0, cw, 42, fill=FILLS[0], sw=1.6) + rect(x, y0 + 42, cw, 40, sw=1.6)
        body += text(x + cw / 2, y0 + 21, s, 22, weight="bold") + text(x + cw / 2, y0 + 62, str(v), 18)
    body += text(30, 175, "The six subtractive pairs", 18, "start", "bold")
    pairs = [("IV", 4), ("IX", 9), ("XL", 40), ("XC", 90), ("CD", 400), ("CM", 900)]
    cw2, y1 = 86, 195
    for i, (s, v) in enumerate(pairs):
        x = x0 + i * cw2
        body += rect(x, y1, cw2, 42, fill=FILLS[1], sw=1.6) + rect(x, y1 + 42, cw2, 40, sw=1.6)
        body += text(x + cw2 / 2, y1 + 21, s, 22, weight="bold") + text(x + cw2 / 2, y1 + 62, str(v), 18)
    body += text(30, 310, "A smaller symbol written before a larger one is subtracted.", 16, "start")
    svg("ch03_fig04_roman-numerals.svg", x0 + 7 * cw + 30, 335, body,
        "Roman symbols I, V, X, L, C, D, M with values 1, 5, 10, 50, 100, 500, 1000 and the subtractive pairs")


# ---------------------------------------------------------------- fig05 Egyptian numerals
def eg_stroke(x, y, s=1.0):
    return line(x, y - 20 * s, x, y + 20 * s, 3)


def eg_arch(x, y, s=1.0):
    w, h = 11 * s, 20 * s
    return path(f"M {x-w:.1f} {y+h:.1f} L {x-w:.1f} {y-h+w:.1f} A {w:.1f} {w:.1f} 0 0 1 {x+w:.1f} {y-h+w:.1f} "
                f"L {x+w:.1f} {y+h:.1f}", w=3)


def eg_coil(x, y, s=1.0):
    pts = []
    for k in range(0, 181):
        t = k / 180 * 3.2 * math.pi
        r = (2 + 4.2 * t) * s
        pts.append((x + r * math.cos(t), y + r * math.sin(t)))
    d = "M " + " L ".join(f"{px:.1f} {py:.1f}" for px, py in pts)
    return path(d, w=2.4)


def eg_lotus(x, y, s=1.0):
    b = line(x, y + 22 * s, x, y - 6 * s, 2.6)
    b += path(f"M {x:.1f} {y-6*s:.1f} C {x-16*s:.1f} {y-10*s:.1f} {x-12*s:.1f} {y-24*s:.1f} {x-8*s:.1f} {y-26*s:.1f} "
              f"L {x:.1f} {y-16*s:.1f} L {x+8*s:.1f} {y-26*s:.1f} C {x+12*s:.1f} {y-24*s:.1f} {x+16*s:.1f} {y-10*s:.1f} {x:.1f} {y-6*s:.1f} Z",
              fill=FILLS[2], w=2.2)
    b += path(f"M {x:.1f} {y+10*s:.1f} Q {x+14*s:.1f} {y+4*s:.1f} {x+16*s:.1f} {y+14*s:.1f}", w=2)  # leaf
    return b


EG = [(eg_lotus, 1000, "lotus"), (eg_coil, 100, "coil of rope"), (eg_arch, 10, "heel bone"), (eg_stroke, 1, "stroke")]


def fig05():
    body = text(30, 30, "Our simple drawings of four Egyptian symbols", 18, "start", "bold")
    cw, x0, y0 = 150, 30, 50
    for i, (f, v, name) in enumerate(EG):
        x = x0 + i * cw
        body += rect(x, y0, cw, 80, fill=FILLS[0], sw=1.6) + rect(x, y0 + 80, cw, 56, sw=1.6)
        body += f(x + cw / 2, y0 + 40)
        body += text(x + cw / 2, y0 + 98, f"{v:,}", 18, weight="bold") + text(x + cw / 2, y0 + 120, name, 15)
    # example: 2,135
    y = 270
    body += text(30, 225, "2,135 written in Egyptian symbols:", 17, "start", "bold")
    x = 50
    counts = [2, 1, 3, 5]
    half = {eg_lotus: 18, eg_coil: 30, eg_arch: 13, eg_stroke: 6}   # half-widths of each drawn symbol
    for (f, v, _), c in zip(EG, counts):
        for _ in range(c):
            x += half[f]
            body += f(x, y, 0.9)
            x += half[f] + 10
        x += 18
    body += text(30, 325, "2 thousands + 1 hundred + 3 tens + 5 ones", 16, "start", "normal", ORANGE)
    svg("ch03_fig05_egyptian-numerals.svg", x0 + 4 * cw + 30, 350, body,
        "Egyptian symbols lotus 1000, coil 100, heel bone 10, stroke 1, and the number 2135 written with them")


# ---------------------------------------------------------------- fig06 counting board (abacus)
def fig06():
    vals = [1000, 100, 10, 1]
    digits = [2, 6, 1, 8]
    left, right, top, gap = 140, 420, 70, 80
    body = text(30, 30, "A counting board showing 2,618", 18, "start", "bold")
    for i, (v, d) in enumerate(zip(vals, digits)):
        y = top + 20 + i * gap
        body += line(left, y, right, y, 2.4)
        body += text(left - 15, y, f"{v:,}", 18, "end", "bold")
        x = left + 30
        if d >= 5:  # one counter in the space above the line = 5
            body += circle(x, y - 32, 11, fill=ORANGE, w=1.5, color=ORANGE)
            x += 34
        for k in range(d % 5):
            body += circle(x + k * 30, y, 11, fill=INK, w=1.5)
        note = {0: "2 thousands", 1: "5 + 1 = 6 hundreds", 2: "1 ten", 3: "5 + 3 = 8 ones"}[i]
        body += text(right + 20, y, note, 16, "start")
    body += circle(48, top + 3 * gap + 88, 11, fill=ORANGE, w=1.5, color=ORANGE)
    body += text(68, top + 3 * gap + 88, "A counter just above a line stands for 5 of that line.", 16, "start")
    svg("ch03_fig06_counting-board.svg", 660, top + 3 * gap + 115, body,
        "A counting board with lines for 1000, 100, 10 and 1 showing the number 2618")


# ---------------------------------------------------------------- fig07 Babylonian numerals
def wedge1(x, y):
    """Vertical wedge for 1, centred near (x, y)."""
    return poly([(x - 6, y - 10), (x + 6, y - 10), (x, y - 3)], fill=INK, w=1) + line(x, y - 3, x, y + 10, 2.4)


def wedge10(x, y):
    """Corner wedge for 10."""
    return poly([(x - 9, y), (x + 7, y - 10), (x + 2, y), (x + 7, y + 10)], fill=INK, w=1)


def baby_group(x, y, n):
    """Draw a number 1-59 as tens then ones (ones in rows of 3). Returns (svg, width)."""
    b, tens, ones = "", n // 10, n % 10
    for t in range(tens):
        b += wedge10(x + 10 + t * 18, y)
    x1 = x + tens * 18 + (8 if tens else 0)
    rows = [3] * (ones // 3) + ([ones % 3] if ones % 3 else [])
    if len(rows) == 1:
        offs = [0]
    elif len(rows) == 2:
        offs = [-11, 11]
    else:
        offs = [-22, 0, 22]
    for r, k in enumerate(rows):
        for j in range(k):
            b += wedge1(x1 + 8 + j * 14, y + offs[r])
    width = (x1 - x) + (max(rows) * 14 + 4 if rows else 0)
    return b, width


def fig07():
    body = text(30, 30, "Babylonian symbols (our simple drawing)", 18, "start", "bold")
    body += wedge1(50, 70) + text(70, 70, "= 1", 18, "start")
    body += wedge10(170, 70) + text(190, 70, "= 10", 18, "start")
    rows = [("59", [59], ["1s"]), ("83 = 1 sixty + 23", [1, 23], ["60s", "1s"]),
            ("3,723 = 1 × 3600 + 2 × 60 + 3", [1, 2, 3], ["3600s", "60s", "1s"])]
    y = 150
    for label, groups, places in rows:
        body += text(30, y - 48, label, 17, "start", "bold", ORANGE)
        x = 50
        for g, pl in zip(groups, places):
            b, w = baby_group(x, y, g)
            body += b
            body += rect(x - 6, y - 32, max(w, 30) + 12, 64, sw=1, color=GREY, dash="4 3")
            body += text(x + max(w, 30) / 2, y + 48, pl, 15, fill=GREY)
            x += max(w, 30) + 40
        y += 135
    svg("ch03_fig07_babylonian-numerals.svg", 470, y - 40, body,
        "Babylonian wedge symbols for 1 and 10, and the numbers 59, 83 and 3723 written in base 60")


# ---------------------------------------------------------------- fig08 Mayan numerals
def shell(x, y):
    b = ellipse(x, y, 18, 9, fill=FILLS[1], w=2)
    b += path(f"M {x-10} {y-6} Q {x-6} {y} {x-10} {y+6}", w=1.6)
    b += path(f"M {x} {y-9} Q {x+4} {y} {x} {y+9}", w=1.6)
    b += path(f"M {x+10} {y-6} Q {x+14} {y} {x+10} {y+6}", w=1.6)
    return b


def maya_digit(x, y, n):
    """Digit 0-19 centred at x, with its bottom at y. Returns (svg, height)."""
    if n == 0:
        return shell(x, y - 10), 22
    b, bars, dots = "", n // 5, n % 5
    yy = y
    for _ in range(bars):
        b += rect(x - 24, yy - 9, 48, 9, fill=INK, sw=1)
        yy -= 14
    if dots:
        for k in range(dots):
            b += circle(x + (k - (dots - 1) / 2) * 13, yy - 6, 5, fill=INK, w=1)
        yy -= 14
    return b, y - yy


def fig08():
    body = text(30, 30, "Mayan digits: dot = 1, bar = 5, shell = 0", 18, "start", "bold")
    samples = [0, 1, 4, 5, 7, 13, 19]
    for i, n in enumerate(samples):
        x = 60 + i * 80
        b, _ = maya_digit(x, 130, n)
        body += b + text(x, 155, str(n), 18, weight="bold")
    # stacked examples
    ex = [("47", [(2, "× 20"), (7, "× 1")]), ("365", [(1, "× 360"), (0, "× 20"), (5, "× 1")])]
    x0 = 70
    for title, levels in ex:
        top = 210
        body += text(x0 - 30, top, title, 18, "start", "bold", ORANGE)
        y = top + 30
        for d, lab in levels:
            y += 62
            b, _ = maya_digit(x0 + 30, y - 8, d)
            body += b + line(x0 - 20, y, x0 + 80, y, 1, GREY, 'stroke-dasharray="4 3"')
            body += text(x0 + 95, y - 22, lab, 16, "start")
        x0 += 290
    body += text(30, 470, "Higher places are written above lower places.", 16, "start")
    svg("ch03_fig08_mayan-numerals.svg", 620, 495, body,
        "Mayan dot and bar digits 0, 1, 4, 5, 7, 13, 19, and the numbers 47 and 365 written in stacked places")


# ---------------------------------------------------------------- fig09 Chinese rod numerals
def zong(x, y, n, h=34):
    """Zong form centred at x, bottom at y."""
    b = ""
    if n == 0:
        return b
    k = n if n <= 5 else n - 5
    xs = [x + (i - (k - 1) / 2) * 9 for i in range(k)]
    top = y - h if n <= 5 else y - h + 10
    for xx in xs:
        b += line(xx, top, xx, y, 3.2)
    if n > 5:
        b += line(x - 18, y - h + 2, x + 18, y - h + 2, 3.2)
    return b


def heng(x, y, n, w=36):
    """Heng form centred at x, bottom at y."""
    b = ""
    if n == 0:
        return b
    k = n if n <= 5 else n - 5
    for i in range(k):
        yy = y - 2 - i * 8
        b += line(x - w / 2, yy, x + w / 2, yy, 3.2)
    if n > 5:
        top = y - 2 - (k - 1) * 8
        b += line(x, top - 4, x, top - 26, 3.2)
    return b


def fig09():
    body = text(30, 30, "Chinese rod numerals", 18, "start", "bold")
    body += text(30, 62, "Zong form (for 1s, 100s, 10,000s ...)", 16, "start")
    for n in range(1, 10):
        x = 60 + (n - 1) * 62
        body += zong(x, 120, n) + text(x, 142, str(n), 16, weight="bold")
    body += text(30, 182, "Heng form (for 10s, 1000s ...)", 16, "start")
    for n in range(1, 10):
        x = 60 + (n - 1) * 62
        body += heng(x, 240, n) + text(x, 262, str(n), 16, weight="bold")
    body += text(30, 310, "6,072 in rod numerals (the 100s place is left blank):", 17, "start", "bold", ORANGE)
    places = [("1000s", 6, heng), ("100s", 0, zong), ("10s", 7, heng), ("1s", 2, zong)]
    for i, (lab, d, f) in enumerate(places):
        x = 90 + i * 90
        body += f(x, 380, d) + text(x, 405, lab, 15, fill=GREY)
        body += rect(x - 32, 335, 64, 52, sw=1, color=GREY, dash="4 3")
    svg("ch03_fig09_chinese-rod-numerals.svg", 610, 425, body,
        "Chinese rod numerals 1 to 9 in zong and heng forms, and the number 6072 with a blank hundreds place")


def text_sup(x, y, before, exp, size=16, anchor="middle", weight="normal", fill="#000000"):
    """Text ending in a real raised exponent (Unicode superscripts print too small)."""
    es = max(14, round(size * 0.8))
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'dominant-baseline="central" font-weight="{weight}" fill="{fill}">{before}'
            f'<tspan font-size="{es}" dy="{-0.38 * size:.1f}">{exp}</tspan></text>\n')


# ---------------------------------------------------------------- fig10 timeline of Indian numerals
def fig10():
    y0, x_lo, x_hi, y_lo, y_hi = 250, 120, 1060, -1100, 1750
    X = lambda yr: x_lo + (yr - y_lo) / (y_hi - y_lo) * (x_hi - x_lo)
    body = text(30, 28, "How the Indian numerals spread (positions drawn to scale by year)", 18, "start", "bold")
    body += line(x_lo, y0, x_hi, y0, 2.4) + poly([(x_hi + 12, y0), (x_hi, y0 - 6), (x_hi, y0 + 6)], fill=INK, w=1)
    for yr, lab in [(-1000, "1000 BCE"), (-500, "500 BCE"), (500, "500 CE"), (1000, "1000 CE"), (1500, "1500 CE")]:
        body += line(X(yr), y0 - 6, X(yr), y0 + 6, 2) + text(X(yr), y0 + 22, lab, 14, fill=GREY)
    body += line(X(0), y0 - 10, X(0), y0 + 10, 2.4) + text(X(0), y0 + 22, "BCE | CE", 14, fill=GREY)
    events = [
        (-1000, "c. 1000 BCE", "Vedic names for 10, 100,", ("1000, ... up to 10", "12"), -150),
        (250, "c. 250 CE", "Bakhshali manuscript:", "ten digits, 0 as a dot", 75),
        (499, "499 CE", "Aryabhata computes", "with the 10 digits", -75),
        (628, "628 CE", "Brahmagupta: rules", "for 0 as a number", 150),
        (825, "c. 825 CE", "Al-Khwarizmi's book", "on Hindu numerals", -150),
        (1202, "c. 1200 CE", "Fibonacci urges Europe", "to use them", 75),
        (1600, "1600s", "In use all over", "Europe", -75),
    ]
    for yr, when, l1, l2, dy in events:
        x = X(yr)
        body += circle(x, y0, 6, fill=ORANGE, w=1, color=ORANGE)
        ty = y0 + dy
        body += line(x, y0 + (8 if dy > 0 else -8), x, ty + (-30 if dy > 0 else 30), 1.2, GREY, 'stroke-dasharray="3 3"')
        body += text(x, ty - 18, when, 14, weight="bold") + text(x, ty, l1, 14) + (text_sup(x, ty + 21, l2[0], l2[1], 14) if isinstance(l2, tuple) else text(x, ty + 18, l2, 14))
    svg("ch03_fig10_numerals-timeline.svg", x_hi + 60, y0 + 190, body,
        "Timeline from 1000 BCE to the 1600s of key steps in the Indian number system and its spread")


# ---------------------------------------------------------------- fig11 base-2 and base-5 place-value charts
def chart(x, y, title, heads, vals, digits, result):
    cw = 92
    b = text(x, y, title, 17, "start", "bold")
    for i, (h, v, d) in enumerate(zip(heads, vals, digits)):
        cx = x + i * cw
        b += rect(cx, y + 18, cw, 38, fill=FILLS[0], sw=1.6) + text_sup(cx + cw / 2 - 4, y + 37, h[0], h[1], 18, weight="bold")
        b += rect(cx, y + 56, cw, 34, sw=1.6) + text(cx + cw / 2, y + 73, v, 16)
        b += rect(cx, y + 90, cw, 40, fill=FILLS[1], sw=1.6) + text(cx + cw / 2, y + 110, str(d), 20, weight="bold")
    b += text(x + len(heads) * cw + 20, y + 110, result, 17, "start", "bold", ORANGE)
    return b


def fig11():
    body = chart(30, 30, "Base 2 (binary): each place is 2 times the place on its right", [("2", "3"), ("2", "2"), ("2", "1"), ("2", "0")],
                 ["8", "4", "2", "1"], [1, 1, 0, 1], "1101 (base 2) = 8 + 4 + 0 + 1 = 13")
    body += chart(30, 210, "Base 5: each place is 5 times the place on its right", [("5", "3"), ("5", "2"), ("5", "1"), ("5", "0")],
                  ["125", "25", "5", "1"], [1, 2, 3, 4], "1234 (base 5) = 125 + 50 + 15 + 4 = 194")
    body += text(30, 375, "Digit row: how many of each place value.", 15, "start", fill=GREY)
    svg("ch03_fig11_base-place-value.svg", 840, 395, body,
        "Place-value charts for base 2 showing 1101 equals 13, and for base 5 showing 1234 equals 194")


if __name__ == "__main__":
    for f in (fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08, fig09, fig10, fig11):
        f()
