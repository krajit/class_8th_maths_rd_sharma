"""Generate all SVG diagrams for Chapter 13 (Algebra Play).

Run from class8-maths:  python scripts/ch13_diagrams.py
Output: diagrams/ch13/ch13_figXX_<name>.svg  (checked by scripts/check_svgs.py 13), numbered in order of appearance.
All numbers shown (pyramid bricks, calendar dates, grid totals, products) are computed here and asserted.
"""
import math
import os
import sys
from itertools import permutations

sys.path.insert(0, os.path.dirname(__file__))
from ch01_diagrams import INK, FONT, text, line, poly, circle  # shared drawing helpers
from ch06_diagrams import rect, ORANGE, GREY, BLUE, C1, C2, C3, C4

OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams", "ch13")
os.makedirs(OUT, exist_ok=True)
GREEN = "#3f6b2a"
MINUS = "\u2212"


def svg(name, w, h, body, title):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w)}" height="{int(h)}" '
           f'viewBox="0 0 {int(w)} {int(h)}" font-family="{FONT}">\n<title>{title}</title>\n'
           f'<rect x="0" y="0" width="{int(w)}" height="{int(h)}" fill="#ffffff"/>\n{body}</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", name)


def arrow(x1, y1, x2, y2, color=INK, w=2):
    out = line(x1, y1, x2, y2, w, color)
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 9 * math.cos(a) + 4.5 * math.sin(a), y2 - 9 * math.sin(a) - 4.5 * math.cos(a))
    p2 = (x2 - 9 * math.cos(a) - 4.5 * math.sin(a), y2 - 9 * math.sin(a) + 4.5 * math.cos(a))
    out += f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>\n'
    return out


# ---------------------------------------------------------------- fig01
def bag(x, y, label="x"):
    """A closed bag (rounded rectangle with a tie) holding an unknown number."""
    b = f'<rect x="{x:.1f}" y="{y + 8:.1f}" width="36" height="34" rx="9" fill="{C2}" stroke="{INK}" stroke-width="2"/>\n'
    b += line(x + 11, y + 8, x + 25, y + 8, 3, INK)
    b += poly([(x + 13, y + 8), (x + 9, y), (x + 27, y), (x + 23, y + 8)], C2, 2)
    b += text(x + 18, y + 26, label, 16, weight="bold")
    return b


def counters(x, y, n):
    b = ""
    for i in range(n):
        b += circle(x + 9 + 18 * i, y + 25, 7, C1, 1.8)
    return b


def fig01():
    rows = [("1. Think of a number", [(1, 0)], "x"),
            ("2. Multiply by 3", [(1, 0), (1, 0), (1, 0)], "3x"),
            ("3. Add 12", [(1, 4), (1, 4), (1, 4)], "3x + 12"),
            ("4. Divide by 3", [(1, 4)], "x + 4"),
            ("5. Take away your number", [(0, 4)], "4")]
    # check the algebra with several starting numbers
    for x in range(1, 30):
        assert (3 * x + 12) / 3 - x == 4
    W, H = 800, 60 + 72 * len(rows)
    b = text(20, 28, "Step", 16, "start", "bold") + text(260, 28, "Picture (bag = the secret number, dot = 1)", 16, "start", "bold")
    b += text(690, 28, "Algebra", 16, "start", "bold")
    for i, (lab, groups, alg) in enumerate(rows):
        y = 50 + 72 * i
        b += text(20, y + 25, lab, 16, "start")
        x = 260
        for has_bag, n in groups:
            if has_bag:
                b += bag(x, y)
                x += 44
            b += counters(x, y, n)
            x += 18 * n + (22 if n else 0)
        b += text(690, y + 25, alg.replace("-", MINUS), 18, "start", "bold")
        if i < len(rows) - 1:
            b += line(20, y + 61, W - 20, y + 61, 1, "#cccccc")
    svg("ch13_fig01_trick-bags.svg", W, H, b,
        "Think of a number trick drawn with bags and dots: x, 3x, 3x + 12, x + 4, and finally 4")


# ---------------------------------------------------------------- pyramids
def pyramid(rows_from_bottom, x0, y0, bw, bh=44, size=16, fills=None):
    """rows_from_bottom: list of lists of labels; bottom row first. Returns svg body."""
    n = len(rows_from_bottom)
    b = ""
    for r, row in enumerate(rows_from_bottom):
        y = y0 + (n - 1 - r) * bh
        off = x0 + r * bw / 2
        for k, lab in enumerate(row):
            x = off + k * bw
            f = (fills or {}).get((r, k), "#ffffff")
            b += rect(x, y, bw, bh, f, 2)
            b += text(x + bw / 2, y + bh / 2, lab, size, weight="bold" if r == n - 1 else "normal")
    return b


def fig02():
    bottom = [7, 5, 9]
    mid = [bottom[0] + bottom[1], bottom[1] + bottom[2]]
    top = [mid[0] + mid[1]]
    assert mid == [12, 14] and top == [26]
    bw = 80
    b = pyramid([[str(v) for v in bottom], [str(v) for v in mid], [str(v) for v in top]], 40, 30, bw,
                fills={(1, 0): C1, (1, 1): C1, (2, 0): C3})
    b += text(40 + 1.5 * bw, 30 + 3 * 44 + 26, "12 = 7 + 5,  14 = 5 + 9,  26 = 12 + 14", 15)
    svg("ch13_fig02_pyramid-numbers.svg", 40 * 2 + 3 * bw, 30 + 3 * 44 + 50, b,
        "Number pyramid with bottom row 7, 5, 9, middle row 12, 14 and top 26")


def fig03():
    a, c, top = 9, 13, 50
    m = (top - a - c) // 2
    assert a + 2 * m + c == top and m == 14
    bw = 100
    b = pyramid([["9", "c", "13"], ["9 + c", "c + 13"], ["50"]], 40, 30, bw,
                fills={(0, 1): C2})
    b += text(40 + 1.5 * bw, 30 + 3 * 44 + 26, "(9 + c) + (c + 13) = 50", 16)
    svg("ch13_fig03_pyramid-unknown.svg", 80 + 3 * bw, 30 + 3 * 44 + 50, b,
        "Pyramid with top 50 and bottom row 9, c, 13; the middle bricks are 9 + c and c + 13")


def fig04():
    b = pyramid([["a", "b", "c"], ["a + b", "b + c"], ["a + 2b + c"]], 30, 70, 100, fills={(2, 0): C3})
    b += text(30 + 150, 226, "3 rows", 16, weight="bold")
    x2 = 400
    b += pyramid([["a", "b", "c", "d"], ["a + b", "b + c", "c + d"], ["a + 2b + c", "b + 2c + d"],
                  ["a + 3b + 3c + d"]], x2, 26, 112, size=15, fills={(3, 0): C3})
    b += text(x2 + 224, 14 + 4 * 44 + 36, "4 rows", 16, weight="bold")
    # check with random numbers
    import random
    for _ in range(50):
        a, bb, c, d = (random.randint(0, 50) for _ in range(4))
        r2 = [a + bb, bb + c, c + d]
        r3 = [r2[0] + r2[1], r2[1] + r2[2]]
        assert r3[0] + r3[1] == a + 3 * bb + 3 * c + d and r2[0] + r2[1] == a + 2 * bb + c
    svg("ch13_fig04_pyramid-general.svg", x2 + 4 * 112 + 30, 26 + 4 * 44 + 50, b,
        "General pyramids: a, b, c gives top a + 2b + c; a, b, c, d gives top a + 3b + 3c + d")


# ---------------------------------------------------------------- calendar
START = 2  # the 1st falls on Tuesday (Sun = 0)
DAYS = 31


def cell_of(d):
    p = d - 1 + START
    return p // 7, p % 7


def fig05():
    cw, ch = 60, 44
    x0, y0 = 20, 50
    b = text(x0 + 3.5 * cw, 22, "A 31-day month", 17, weight="bold")
    for k, dn in enumerate(["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"]):
        b += text(x0 + k * cw + cw / 2, y0 + 14, dn, 14, weight="bold")
    block2 = [13, 14, 20, 21]
    block3 = [9, 10, 11, 16, 17, 18, 23, 24, 25]
    # the blocks must really be squares on this calendar
    r, c = cell_of(13)
    assert [cell_of(d) for d in block2] == [(r, c), (r, c + 1), (r + 1, c), (r + 1, c + 1)]
    r, c = cell_of(17)
    assert sorted(cell_of(d) for d in block3) == sorted((r + i, c + j) for i in (-1, 0, 1) for j in (-1, 0, 1))
    assert sum(block2) == 4 * 13 + 16 == 68 and sum(block3) == 9 * 17 == 153
    top = y0 + 30
    for d in range(1, DAYS + 1):
        r, c = cell_of(d)
        f = C2 if d in block2 else C1 if d in block3 else "#ffffff"
        b += rect(x0 + c * cw, top + r * ch, cw, ch, f, 1.2)
        b += text(x0 + c * cw + cw / 2, top + r * ch + ch / 2, str(d), 16)
    for blk, col in ((block2, ORANGE), (block3, BLUE)):
        rs = [cell_of(d)[0] for d in blk]
        cs = [cell_of(d)[1] for d in blk]
        b += rect(x0 + min(cs) * cw, top + min(rs) * ch, (max(cs) - min(cs) + 1) * cw,
                  (max(rs) - min(rs) + 1) * ch, "none", 3.5, col)
    rows = cell_of(DAYS)[0] + 1
    svg("ch13_fig05_calendar.svg", 2 * x0 + 7 * cw, top + rows * ch + 20, b,
        "Calendar of a 31-day month starting on Tuesday, with a 2 by 2 block 13, 14, 20, 21 and a 3 by 3 block centred on 17 marked")


# ---------------------------------------------------------------- shape grid
VAL = {"S": 10, "C": 6, "T": 8}
GRID = [["S", "C", "S"], ["C", "C", "T"], ["T", "S", "T"]]


def shape(kind, cx, cy):
    if kind == "S":
        return rect(cx - 15, cy - 15, 30, 30, C2, 2)
    if kind == "C":
        return circle(cx, cy, 16, C1, 2)
    return poly([(cx, cy - 17), (cx + 17, cy + 13), (cx - 17, cy + 13)], C3, 2)


def fig06():
    rows = [sum(VAL[k] for k in r) for r in GRID]
    cols = [sum(VAL[GRID[i][j]] for i in range(3)) for j in range(3)]
    assert rows == [26, 20, 26] and cols == [24, 22, 26]
    s = 64
    x0, y0 = 30, 20
    b = ""
    for i in range(3):
        for j in range(3):
            b += rect(x0 + j * s, y0 + i * s, s, s, "#ffffff", 1.6)
            b += shape(GRID[i][j], x0 + j * s + s / 2, y0 + i * s + s / 2)
        b += rect(x0 + 3 * s, y0 + i * s, s, s, "#f2f2f2", 1.6)
        b += text(x0 + 3.5 * s, y0 + i * s + s / 2, str(rows[i]), 18, weight="bold")
    for j in range(3):
        b += rect(x0 + j * s, y0 + 3 * s, s, s, "#f2f2f2", 1.6)
        b += text(x0 + j * s + s / 2, y0 + 3.5 * s, str(cols[j]), 18, weight="bold")
    b += text(x0 + 5 * s, y0 + 1.5 * s - 12, "Row totals", 15, "start")
    b += text(x0 + 5 * s, y0 + 1.5 * s + 12, "on the right,", 15, "start")
    b += text(x0 + 5 * s, y0 + 3.5 * s - 12, "column totals", 15, "start")
    b += text(x0 + 5 * s, y0 + 3.5 * s + 12, "below", 15, "start")
    svg("ch13_fig06_shape-grid.svg", x0 + 5 * s + 140, y0 + 4 * s + 20, b,
        "A 3 by 3 grid of squares, circles and triangles; row totals 26, 20, 26 and column totals 24, 22, 26")


# ---------------------------------------------------------------- magic square
MAGIC = [[7, 12, 5], [6, 8, 10], [11, 4, 9]]


def fig07():
    M = MAGIC
    S = sum(M[0])
    lines_ = M + [list(c) for c in zip(*M)] + [[M[i][i] for i in range(3)], [M[i][2 - i] for i in range(3)]]
    assert all(sum(l) == S == 24 for l in lines_) and sorted(sum(M, [])) == list(range(4, 13))
    s = 70
    x0, y0 = 95, 30
    b = ""
    for i in range(3):
        for j in range(3):
            f = C3 if (i, j) == (1, 1) else "#ffffff"
            b += rect(x0 + j * s, y0 + i * s, s, s, f, 2)
            b += text(x0 + j * s + s / 2, y0 + i * s + s / 2, str(M[i][j]), 22, weight="bold")
        b += arrow(x0 + 3 * s + 8, y0 + i * s + s / 2, x0 + 3 * s + 36, y0 + i * s + s / 2)
        b += text(x0 + 3 * s + 44, y0 + i * s + s / 2, "24", 16, "start")
    for j in range(3):
        b += arrow(x0 + j * s + s / 2, y0 + 3 * s + 6, x0 + j * s + s / 2, y0 + 3 * s + 30)
        b += text(x0 + j * s + s / 2, y0 + 3 * s + 44, "24", 16)
    b += text(x0 + 1.5 * s, y0 + 3 * s + 72, "Diagonals: 7 + 8 + 9 = 24,  5 + 8 + 11 = 24", 15)
    svg("ch13_fig07_magic-square.svg", x0 + 3 * s + 95, y0 + 3 * s + 95, b,
        "3 by 3 magic square 7 12 5, 6 8 10, 11 4 9; every row, column and diagonal adds to 24; centre 8")


# ---------------------------------------------------------------- calendar algebra
def fig08():
    s = 76
    b = text(30 + s, 22, "2 \u00d7 2 block", 16, weight="bold")
    two = [["a", "a + 1"], ["a + 7", "a + 8"]]
    for i in range(2):
        for j in range(2):
            b += rect(30 + j * s, 40 + i * s * 0.7, s, s * 0.7, C2 if (i, j) == (0, 0) else "#ffffff", 1.8)
            b += text(30 + j * s + s / 2, 40 + i * s * 0.7 + s * 0.35, two[i][j], 16)
    b += text(30 + s, 40 + 1.4 * s + 24, "sum = 4a + 16", 16, weight="bold")
    x2 = 270
    b += text(x2 + 1.5 * s, 22, "3 \u00d7 3 block", 16, weight="bold")
    off = [[-8, -7, -6], [-1, 0, 1], [6, 7, 8]]
    for i in range(3):
        for j in range(3):
            o = off[i][j]
            lab = "c" if o == 0 else f"c {'+' if o > 0 else MINUS} {abs(o)}"
            b += rect(x2 + j * s, 40 + i * s * 0.7, s, s * 0.7, C1 if o == 0 else "#ffffff", 1.8)
            b += text(x2 + j * s + s / 2, 40 + i * s * 0.7 + s * 0.35, lab, 16)
    assert sum(sum(r) for r in off) == 0
    b += text(x2 + 1.5 * s, 40 + 2.1 * s + 24, "sum = 9c", 16, weight="bold")
    svg("ch13_fig08_calendar-algebra.svg", x2 + 3 * s + 30, 40 + 2.1 * s + 46, b,
        "Calendar blocks in algebra: 2 by 2 block a, a + 1, a + 7, a + 8 with sum 4a + 16; 3 by 3 block around centre c with sum 9c")


# ---------------------------------------------------------------- largest product
def fig09():
    digits = [4, 6, 8]
    prods = {}
    for p in permutations(digits):
        prods[p] = (10 * p[0] + p[1]) * p[2]
    best = max(prods, key=prods.get)
    assert best == (6, 4, 8) and prods[best] == 512 and len(prods) == 6
    bx = 34
    colw = 250
    b = ""
    for ci, m in enumerate([8, 6, 4]):
        x = 20 + ci * colw
        b += text(x + 110, 24, f"Multiplier {m}", 16, weight="bold")
        pairs = [p for p in prods if p[2] == m]
        pairs.sort(key=lambda p: prods[p])
        for ri, p in enumerate(pairs):
            y = 46 + ri * 56
            hl = p == best
            for k, d in enumerate([p[0], p[1]]):
                b += rect(x + k * bx, y, bx, bx, C3 if hl else "#ffffff", 2)
                b += text(x + k * bx + bx / 2, y + bx / 2, str(d), 18)
            b += text(x + 2 * bx + 16, y + bx / 2, "\u00d7", 18)
            b += rect(x + 2 * bx + 32, y, bx, bx, C3 if hl else "#ffffff", 2)
            b += text(x + 3 * bx + 32 - bx / 2, y + bx / 2, str(p[2]), 18)
            b += text(x + 3 * bx + 40, y + bx / 2, f"= {prods[p]}", 18, "start", "bold" if hl else "normal")
    b += text(20 + 1.5 * colw - 15, 46 + 2 * 56 + 14, "Largest: 64 \u00d7 8 = 512", 16, weight="bold")
    svg("ch13_fig09_largest-product.svg", 20 + 3 * colw, 46 + 2 * 56 + 34, b,
        "The six ways to place 4, 6 and 8 in two boxes times one box, grouped by multiplier; the largest is 64 times 8 = 512")


# ---------------------------------------------------------------- reverse digits
def tens_ones(x, y, t, o, u=10):
    b = ""
    for i in range(t):
        xx = x + i * (u + 6)
        b += rect(xx, y, u, 10 * u, C1, 1.6)
        for k in range(1, 10):
            b += line(xx, y + k * u, xx + u, y + k * u, 0.8)
    xo = x + t * (u + 6) + 14
    for i in range(o):
        b += rect(xo + (i % 4) * (u + 4), y + 10 * u - u - (i // 4) * (u + 4), u, u, C2, 1.4)
    return b


def fig10():
    assert 73 - 37 == 36 == 4 * 9 == 9 * (7 - 3)
    b = ""
    b += text(20, 30, "73 = 7 tens + 3 ones", 16, "start", "bold")
    b += tens_ones(20, 46, 7, 3)
    b += text(330, 30, "37 = 3 tens + 7 ones", 16, "start", "bold")
    b += tens_ones(330, 46, 3, 7)
    b += text(280, 186, f"73 {MINUS} 37 = (7 {MINUS} 3) tens + (3 {MINUS} 7) ones = 4 tens {MINUS} 4 ones", 16)
    b += text(280, 212, f"= 40 {MINUS} 4 = 36 = 4 \u00d7 9", 16)
    svg("ch13_fig10_reverse-digits.svg", 560, 232, b,
        "73 shown as 7 tens rods and 3 ones; 37 as 3 tens rods and 7 ones; the difference is 4 tens minus 4 ones = 4 times 9")


# ---------------------------------------------------------------- autos and cars
def fig12():  # autos and cars (appears after fig11)
    return _autos()


def _autos():
    n, wheels = 30, 104
    cars = wheels - 3 * n
    autos = n - cars
    assert (autos, cars) == (16, 14) and 3 * autos + 4 * cars == wheels
    sq, gap = 15, 5
    x0, base = 40, 150
    b = text(x0, 24, "Each column is one vehicle; each square is one wheel.", 15, "start")
    for v in range(n):
        x = x0 + v * (sq + gap)
        for k in range(3):
            b += rect(x, base - (k + 1) * sq, sq, sq, C1, 1.2)
        if v < cars:
            b += rect(x, base - 4 * sq, sq, sq, C2, 1.6, ORANGE)
    xe = x0 + n * (sq + gap) - gap
    xc = x0 + cars * (sq + gap) - gap
    b += line(x0, base + 10, xc, base + 10, 2, ORANGE)
    b += text((x0 + xc) / 2, base + 28, "14 cars (one extra wheel each)", 15)
    b += line(xc + gap, base + 10, xe, base + 10, 2, BLUE)
    b += text((xc + gap + xe) / 2, base + 28, "16 autos", 15)
    b += text(x0, base + 62, "If all 30 were autos: 30 \u00d7 3 = 90 wheels.", 15, "start")
    b += text(x0, base + 86, f"104 {MINUS} 90 = 14 extra wheels, so 14 vehicles are cars.", 15, "start")
    svg("ch13_fig12_autos-cars.svg", xe + 40, base + 106, b,
        "30 columns of 3 wheels each; 14 columns get a 4th wheel: 14 cars and 16 autorickshaws, 104 wheels in all")


# ---------------------------------------------------------------- doubling and paying
def fig11():
    x, p = 35, 40
    vals = [x]
    for _ in range(3):
        vals.append(vals[-1] * 2)
        vals.append(vals[-1] - p)
    assert vals == [35, 70, 30, 60, 20, 40, 0]
    bw, bh, step = 56, 40, 92
    x0, y0 = 20, 60
    b = text(x0, 22, "Forward: double, then pay \u20b940 (three rounds)", 15, "start", "bold", ORANGE)
    for i, v in enumerate(vals):
        xx = x0 + i * step
        b += rect(xx, y0, bw, bh, C3 if i in (0, len(vals) - 1) else "#ffffff", 2)
        b += text(xx + bw / 2, y0 + bh / 2, str(v), 17, weight="bold")
        if i < len(vals) - 1:
            lab_f = "\u00d7 2" if i % 2 == 0 else f"{MINUS} 40"
            lab_b = "\u00f7 2" if i % 2 == 0 else "+ 40"
            b += arrow(xx + bw + 3, y0 + 10, xx + step - 3, y0 + 10, ORANGE)
            b += text(xx + bw + (step - bw) / 2, y0 - 6, lab_f, 15, fill=ORANGE)
            b += arrow(xx + step - 3, y0 + bh - 10, xx + bw + 3, y0 + bh - 10, BLUE)
            b += text(xx + bw + (step - bw) / 2, y0 + bh + 18, lab_b, 15, fill=BLUE)
    W = x0 + 6 * step + bw + 20
    b += text(W - 20, y0 + bh + 52, "Backward: + \u20b940, then halve (undo in reverse order)", 15, "end", "bold", BLUE)
    svg("ch13_fig11_doubling-rounds.svg", W, y0 + bh + 72, b,
        "Flow of three rounds: 35, 70, 30, 60, 20, 40, 0 with forward steps times 2 and minus 40, and backward steps plus 40 and divide by 2")


if __name__ == "__main__":
    for f in [fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08, fig09, fig10, fig11, fig12]:
        f()
