"""Generate all SVG diagrams for Chapter 5 (Number Play).

Run from class8-maths:  python scripts/ch05_diagrams.py
Output: diagrams/ch05/ch05_figXX_<name>.svg  (checked by scripts/check_svgs.py 05)
Every dot count, place value and remainder drawn is computed and asserted here.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ch01_diagrams import INK, FILLS, FONT, text, line, circle  # shared drawing helpers

OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams", "ch05")
os.makedirs(OUT, exist_ok=True)
ORANGE = "#c9661a"
GREY = "#6b6b6b"
BLUE = "#1f3b73"
LIGHT = "#dbe6f5"
PALE_OR = "#f6dcc4"


def svg(name, w, h, body, title):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w)}" height="{int(h)}" '
           f'viewBox="0 0 {int(w)} {int(h)}" font-family="{FONT}">\n<title>{title}</title>\n'
           f'<rect x="0" y="0" width="{int(w)}" height="{int(h)}" fill="#ffffff"/>\n{body}</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", name)


def rect(x, y, w, h, fill="none", sw=2, color=INK, rx=0, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" '
            f'stroke="{color}" stroke-width="{sw}"{d}/>\n')


def dot(x, y, orange=False, r=8):
    return circle(x, y, r, fill=ORANGE if orange else BLUE, w=1.5, color=ORANGE if orange else BLUE)


def arrow(x1, y1, x2, y2, color=INK, w=2):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    h1 = (x2 - 11 * math.cos(a - 0.4), y2 - 11 * math.sin(a - 0.4))
    h2 = (x2 - 11 * math.cos(a + 0.4), y2 - 11 * math.sin(a + 0.4))
    return (line(x1, y1, x2, y2, w, color) +
            f'<polygon points="{x2:.1f},{y2:.1f} {h1[0]:.1f},{h1[1]:.1f} {h2[0]:.1f},{h2[1]:.1f}" fill="{color}"/>\n')


def pairs(x, y, n, sp=30, ring=True):
    """n dots in two rows, column by column; the last dot is orange if n is odd. Returns (svg, width)."""
    b = ""
    cols = (n + 1) // 2
    for c in range(cols):
        cx = x + c * sp
        k = min(2, n - 2 * c)
        if ring and k == 2:
            b += rect(cx - 13, y - 13, 26, sp + 26, fill="none", sw=1.4, color=GREY, rx=12)
        for r in range(k):
            b += dot(cx, y + r * sp, orange=(k == 1))
    return b, cols * sp


def grid_rows(x, y, full_rows, per_row, extra, sp=24, extra_orange=True, extra_label=None):
    """full_rows rows of per_row blue dots, then one row of `extra` orange dots."""
    b = ""
    for r in range(full_rows):
        for c in range(per_row):
            b += dot(x + c * sp, y + r * sp, r=7)
    for c in range(extra):
        b += dot(x + c * sp, y + full_rows * sp, orange=extra_orange, r=7)
    return b


# ---------------------------------------------------------------- fig01 even and odd
def fig01():
    b = text(190, 34, "Even: every dot has a partner", 16, "middle", "bold")
    d, w = pairs(70, 80, 8)
    b += d
    b += text(190, 175, "8 = 2 × 4", 18, "middle", "bold", BLUE)
    b += text(190, 202, "An even number is 2n", 16)
    b += line(395, 20, 395, 220, 1.2, GREY, 'stroke-dasharray="4 4"')
    b += text(590, 34, "Odd: one dot is left over", 16, "middle", "bold")
    d, w = pairs(470, 80, 11)
    b += d
    b += text(590, 175, "11 = 2 × 5 + 1", 18, "middle", "bold", BLUE)
    b += text(590, 202, "An odd number is 2n + 1", 16)
    assert 8 == 2 * 4 and 11 == 2 * 5 + 1
    svg("ch05_fig01_even-odd-dots.svg", 780, 230, b,
        "Eight dots in four pairs and eleven dots in five pairs with one dot left over")


# ---------------------------------------------------------------- fig02 consecutive sum
def column(x, ybase, n, orange_top=False, sp=24):
    b = ""
    for i in range(n):
        b += dot(x, ybase - i * sp, orange=(orange_top and i == n - 1), r=8)
    return b


def fig02():
    ybase, sp = 250, 24
    b = text(160, 30, "6 + 7 + 8", 18, "middle", "bold")
    xs = [100, 160, 220]
    for x, k in zip(xs, (6, 7, 8)):
        b += column(x, ybase, k, orange_top=(k == 8))
        b += text(x, ybase + 32, str(k), 16, "middle", "bold")
    b += arrow(206, ybase - 7 * sp - 4, 114, ybase - 6 * sp - 2, ORANGE)
    b += text(160, 56, "move the top dot", 15, "middle", "normal", ORANGE)
    b += text(370, 160, "=", 28, "middle", "bold")
    b += text(580, 30, "7 + 7 + 7 = 3 × 7 = 21", 18, "middle", "bold")
    for x, k, o in zip([520, 580, 640], (7, 7, 7), (True, False, False)):
        b += column(x, ybase, k, orange_top=o)
        b += text(x, ybase + 32, "7", 16, "middle", "bold")
    b += text(390, 318, "Three consecutive numbers: (m − 1) + m + (m + 1) = 3m", 16, "middle", "bold", BLUE)
    assert 6 + 7 + 8 == 3 * 7 == 21
    svg("ch05_fig02_consecutive-sum.svg", 780, 340, b,
        "Columns of 6, 7 and 8 dots; moving one dot from the 8 column to the 6 column gives three columns of 7")


# ---------------------------------------------------------------- fig03 odd + odd
def fig03():
    y = 70
    b = text(115, 34, "7 (odd)", 16, "middle", "bold")
    d, w7 = pairs(70, y, 7)
    b += d
    b += text(225, y + 22, "+", 28, "middle", "bold")
    b += text(370, 34, "9 (odd)", 16, "middle", "bold")
    d, w9 = pairs(310, y, 9)
    b += d
    b += text(495, y + 22, "=", 28, "middle", "bold")
    b += text(645, 34, "16 (even)", 16, "middle", "bold")
    x0 = 540
    for c in range(8):
        cx = x0 + c * 30
        orange = (c == 7)
        b += rect(cx - 13, y - 13, 26, 56, fill="none", sw=1.4, color=ORANGE if orange else GREY, rx=12)
        b += dot(cx, y, orange) + dot(cx, y + 30, orange)
    b += text(645, 150, "the two left-over dots", 15, "middle", "normal", ORANGE)
    b += text(645, 170, "make a new pair", 15, "middle", "normal", ORANGE)
    b += text(400, 215, "(2a + 1) + (2b + 1) = 2a + 2b + 2 = 2(a + b + 1), which is even", 16, "middle", "bold", BLUE)
    assert 7 + 9 == 16 and 16 % 2 == 0
    svg("ch05_fig03_odd-plus-odd.svg", 800, 240, b,
        "Seven dots and nine dots each have one dot left over; together the two left-over dots form a pair, making 16")


# ---------------------------------------------------------------- fig04 remainder rows
def fig04():
    k, per, r = 3, 6, 4
    x, y, sp = 70, 70, 30
    b = text(150, 32, "22 counters in rows of 6", 16, "middle", "bold")
    for row in range(k):
        for c in range(per):
            b += dot(x + c * sp, y + row * sp, r=8)
    for c in range(r):
        b += dot(x + c * sp, y + k * sp, orange=True, r=8)
    b += text(x + per * sp + 4, y + sp, "3 full rows", 15, "start", "normal", BLUE)
    b += text(x + r * sp + 4, y + k * sp + 5, "4 left over", 15, "start", "normal", ORANGE)
    b += text(150, 210, "22 = 6 × 3 + 4", 18, "middle", "bold", BLUE)
    # table of 6k + 4
    tx, ty, cw = 440, 70, 60
    b += line(380, 20, 380, 230, 1.2, GREY, 'stroke-dasharray="4 4"')
    b += text(590, 32, "Numbers of the form 6k + 4", 16, "middle", "bold")
    b += text(tx, ty + 5, "k", 16, "middle", "bold")
    b += text(tx, ty + 55, "6k + 4", 16, "middle", "bold")
    for i in range(5):
        b += text(tx + 66 + i * cw, ty + 5, str(i), 16)
        b += text(tx + 66 + i * cw, ty + 55, str(6 * i + 4), 16, "middle", "bold", ORANGE if i == 3 else INK)
    b += line(tx - 36, ty + 25, tx + 66 + 4 * cw + 26, ty + 25, 1.4)
    b += text(590, 175, "Each is 4 more than a multiple of 6,", 15)
    b += text(590, 197, "so each leaves remainder 4 when divided by 6.", 15)
    assert 22 == per * k + r and [6 * i + 4 for i in range(5)] == [4, 10, 16, 22, 28]
    svg("ch05_fig04_remainder-rows.svg", 790, 240, b,
        "Twenty-two counters as three rows of six with four left over, and a table of 6k + 4 for k = 0 to 4")


# ---------------------------------------------------------------- fig05 adding remainders
def fig05():
    sp, y = 22, 60
    b = text(95, 30, "16 = 6 × 2 + 4", 16, "middle", "bold")
    b += grid_rows(40, y, 2, 6, 4, sp)
    b += text(205, 120, "+", 28, "middle", "bold")
    b += text(320, 30, "23 = 6 × 3 + 5", 16, "middle", "bold")
    b += grid_rows(265, y, 3, 6, 5, sp)
    b += text(430, 120, "=", 28, "middle", "bold")
    b += text(570, 30, "39 = 6 × 6 + 3", 16, "middle", "bold")
    x0 = 490
    for r in range(5):
        for c in range(6):
            b += dot(x0 + c * sp, y + r * sp, r=7)
    for c in range(6):                        # 4 + 5 = 9 leftovers: one new row of 6 ...
        b += dot(x0 + c * sp, y + 5 * sp, orange=True, r=7)
    for c in range(3):                        # ... and 3 still left
        b += dot(x0 + c * sp, y + 6 * sp, orange=True, r=7)
    b += rect(x0 - 11, y + 5 * sp - 11, 6 * sp, 22, fill="none", sw=1.4, color=ORANGE, rx=10)
    b += text(x0 + 6 * sp + 8, y + 5 * sp + 5, "new row", 15, "start", "normal", ORANGE)
    b += text(x0 + 3 * sp + 8, y + 6 * sp + 5, "remainder 3", 15, "start", "normal", ORANGE)
    b += text(400, 255, "The left-overs add: 4 + 5 = 9 = 6 + 3. So 16 + 23 leaves remainder 3.", 16, "middle", "bold", BLUE)
    assert 16 + 23 == 39 == 6 * 6 + 3 and (4 + 5) % 6 == 3
    svg("ch05_fig05_adding-remainders.svg", 800, 280, b,
        "Sixteen counters (two rows of six plus four) and twenty-three counters (three rows of six plus five) "
        "combine into six rows of six plus three")


# ---------------------------------------------------------------- fig06 place-value blocks
def flat(x, y, s=60):
    b = rect(x, y, s, s, fill=LIGHT, sw=1.8, color=BLUE)
    for i in range(1, 10):
        b += line(x + i * s / 10, y, x + i * s / 10, y + s, 0.7, BLUE)
        b += line(x, y + i * s / 10, x + s, y + i * s / 10, 0.7, BLUE)
    return b


def rod(x, y, s=60):
    b = rect(x, y, s / 10, s, fill=PALE_OR, sw=1.6, color=ORANGE)
    for i in range(1, 10):
        b += line(x, y + i * s / 10, x + s / 10, y + i * s / 10, 0.7, ORANGE)
    return b


def cube(x, y, s=6):
    return rect(x, y, s, s, fill=GREY, sw=1, color=INK)


def fig06():
    y = 60
    b = ""
    for i in range(3):
        b += flat(40 + i * 72, y)
    b += text(148, y + 90, "3 hundreds", 16, "middle", "bold", BLUE)
    b += text(148, y + 112, "3 × 100", 16)
    for i in range(4):
        b += rod(310 + i * 16, y)
    b += text(338, y + 90, "4 tens", 16, "middle", "bold", ORANGE)
    b += text(338, y + 112, "4 × 10", 16)
    for i in range(5):
        b += cube(450 + i * 12, y + 54)
    b += text(476, y + 90, "5 ones", 16, "middle", "bold", GREY)
    b += text(476, y + 112, "5 × 1", 16)
    b += text(300, 30, "The number 345", 18, "middle", "bold")
    b += text(300, 215, "345 = 3 × 100 + 4 × 10 + 5", 17, "middle", "bold", BLUE)
    b += text(300, 245, "Digits a, b, c (hundreds, tens, ones): 100a + 10b + c", 16, "middle", "bold")
    assert 345 == 3 * 100 + 4 * 10 + 5
    svg("ch05_fig06_place-value-blocks.svg", 600, 265, b,
        "345 shown as three hundred-squares, four ten-rods and five unit cubes; general form 100a + 10b + c")


# ---------------------------------------------------------------- fig07 nines and leftovers
def nine_block(x, y, big, w):
    """A block 'big' (99 or 9) followed by an orange 1."""
    b = rect(x, y, w, 30, fill=LIGHT, sw=1.6, color=BLUE)
    b += text(x + w / 2, y + 20, str(big), 15, "middle", "bold", BLUE)
    b += rect(x + w, y, 22, 30, fill=PALE_OR, sw=1.6, color=ORANGE)
    b += text(x + w + 11, y + 20, "1", 15, "middle", "bold", ORANGE)
    return b


def one_block(x, y):
    return rect(x, y, 22, 30, fill=PALE_OR, sw=1.6, color=ORANGE) + text(x + 11, y + 20, "1", 15, "middle", "bold", ORANGE)


def fig07():
    b = text(400, 30, "Why 352 leaves remainder 1 when divided by 9", 17, "middle", "bold")
    rows = [("3 hundreds", 3, 99, 46), ("5 tens", 5, 9, 26), ("2 ones", 2, None, 0)]
    y = 62
    for label, k, big, w in rows:
        b += text(30, y + 20, label, 16, "start", "bold")
        x = 140
        for i in range(k):
            if big:
                b += nine_block(x, y, big, w)
                x += w + 22 + 12
            else:
                b += one_block(x, y)
                x += 34
        y += 52
    b += text(30, 238, "Each 100 = 99 + 1 and each 10 = 9 + 1. The blue parts are multiples of 9.", 15, "start")
    b += text(30, 262, "Left-over ones: 3 + 5 + 2 = 10 = 9 + 1, so 352 is 1 more than a multiple of 9.", 15, "start",
              "bold", ORANGE)
    b += text(30, 290, "This is why we only need the digit sum: 3 + 5 + 2.", 15, "start", "normal", BLUE)
    assert 352 % 9 == 1 and 3 + 5 + 2 == 10 and 352 == 3 * 99 + 5 * 9 + 10
    svg("ch05_fig07_nines-leftovers.svg", 800, 310, b,
        "352 split into 3 hundreds, each 99 plus 1, 5 tens, each 9 plus 1, and 2 ones; the ten left-over ones "
        "make one 9 and 1 more")


# ---------------------------------------------------------------- fig08 elevens
def alt(x):
    return sum(int(d) * (1 if i % 2 == 0 else -1) for i, d in enumerate(str(x)[::-1]))


def fig08():
    b = text(215, 30, "Place values and multiples of 11", 16, "middle", "bold")
    heads = ["Place value", "Multiple of 11", "Place value is"]
    xs = [80, 215, 350]
    for x, h in zip(xs, heads):
        b += text(x, 64, h, 15, "middle", "bold")
    b += line(20, 76, 420, 76, 1.4)
    rows = [("1", "0", "1 more"), ("10", "11", "1 less"), ("100", "99", "1 more"),
            ("1,000", "1,001", "1 less"), ("10,000", "9,999", "1 more")]
    for i, (p, m, d) in enumerate(rows):
        yy = 102 + i * 30
        col = BLUE if "more" in d else ORANGE
        b += text(xs[0], yy, p, 16) + text(xs[1], yy, m, 16) + text(xs[2], yy, d, 16, "middle", "bold", col)
    assert 1001 == 11 * 91 and 9999 == 11 * 909
    b += line(450, 20, 450, 260, 1.2, GREY, 'stroke-dasharray="4 4"')
    # worked number 52736
    num = "52736"
    b += text(625, 30, "Example: 52,736", 16, "middle", "bold")
    x0 = 545
    for i, ch in enumerate(num):
        pos_from_right = len(num) - 1 - i
        sign = "+" if pos_from_right % 2 == 0 else "−"
        col = BLUE if sign == "+" else ORANGE
        b += text(x0 + i * 40, 90, ch, 22, "middle", "bold")
        b += text(x0 + i * 40, 125, sign + ch, 18, "middle", "bold", col)
    b += text(625, 170, "+5 − 2 + 7 − 3 + 6 = 13", 16, "middle", "bold")
    b += text(625, 198, "13 = 11 + 2", 16)
    b += text(625, 226, "So 52,736 leaves remainder 2.", 15, "middle", "bold", BLUE)
    assert alt(52736) == 13 and 52736 % 11 == 2
    svg("ch05_fig08_eleven-pattern.svg", 800, 270, b,
        "Table showing that 1, 100 and 10,000 are 1 more than a multiple of 11 while 10 and 1,000 are 1 less; "
        "example 52,736 with alternating signs giving 13, remainder 2")


# ---------------------------------------------------------------- fig09 combining tests
def fig09():
    b = rect(20, 20, 370, 200, fill="#eef3fb", sw=2, color=BLUE, rx=10)
    b += text(205, 50, "This works: 36 = 4 × 9", 16, "middle", "bold", BLUE)
    b += text(205, 76, "4 and 9 have no common factor except 1", 15)
    b += text(205, 112, "Divisible by 4? (last two digits)", 15)
    b += text(205, 138, "Divisible by 9? (digit sum)", 15)
    b += text(205, 176, "Both yes  ⇒  divisible by 36", 16, "middle", "bold", BLUE)
    b += rect(410, 20, 370, 200, fill="#fbefe4", sw=2, color=ORANGE, rx=10)
    b += text(595, 50, "This does NOT work: 36 = 3 × 12", 16, "middle", "bold", ORANGE)
    b += text(595, 76, "3 and 12 share the factor 3", 15)
    b += text(595, 112, "12 is divisible by 3 and by 12,", 15)
    b += text(595, 138, "but 12 is not divisible by 36.", 15)
    b += text(595, 176, "Use factors with no common factor", 16, "middle", "bold", ORANGE)
    pairs_ = [(6, 2, 3), (12, 3, 4), (15, 3, 5), (18, 2, 9), (36, 4, 9), (45, 5, 9), (72, 8, 9), (88, 8, 11)]
    b += text(400, 255, "Useful pairs:", 16, "middle", "bold")
    for i, (n, p, q) in enumerate(pairs_):
        from math import gcd
        assert p * q == n and gcd(p, q) == 1
        x = 70 + (i % 4) * 220
        y = 287 + (i // 4) * 28
        b += text(x, y, f"{n} = {p} × {q}", 16, "middle", "bold" if n == 36 else "normal")
    assert 12 % 3 == 0 and 12 % 36 != 0
    svg("ch05_fig09_combining-tests.svg", 800, 340, b,
        "Checking divisibility by 36 with the tests for 4 and 9 works because 4 and 9 share no factor; "
        "using 3 and 12 fails because 12 passes both but is not a multiple of 36; a list of useful factor pairs")


# ---------------------------------------------------------------- fig10 reversing digits
def tens_ones(x, y, t, o, s=50):
    b = ""
    for i in range(t):
        b += rod(x + i * 11, y, s)
    for i in range(o):
        b += cube(x + t * 11 + 8 + (i % 4) * 9, y + s - 7 - (i // 4) * 9, 7)
    return b


def fig10():
    b = text(110, 30, "74", 20, "middle", "bold")
    b += tens_ones(40, 50, 7, 4)
    b += text(110, 130, "7 tens + 4 ones", 15)
    b += text(250, 85, "+", 28, "middle", "bold")
    b += text(380, 30, "47", 20, "middle", "bold")
    b += tens_ones(320, 50, 4, 7)
    b += text(380, 130, "4 tens + 7 ones", 15)
    b += text(510, 85, "=", 28, "middle", "bold")
    b += text(660, 30, "121", 20, "middle", "bold")
    b += tens_ones(560, 50, 11, 11)
    b += text(660, 130, "11 tens + 11 ones", 15)
    b += text(400, 175, "11 tens + 11 ones = 11 × (10 + 1) = 11 × 11 = 121", 16, "middle", "bold", BLUE)
    b += text(400, 210, "In general: (10a + b) + (10b + a) = 11a + 11b = 11(a + b)", 16, "middle", "bold")
    b += text(400, 240, "and (10a + b) − (10b + a) = 9a − 9b = 9(a − b).  Example: 74 − 47 = 27 = 9 × 3", 16)
    assert 74 + 47 == 121 == 11 * 11 and 74 - 47 == 27 == 9 * 3
    svg("ch05_fig10_reverse-digits.svg", 800, 260, b,
        "74 as seven ten-rods and four unit cubes plus 47 as four ten-rods and seven cubes gives eleven rods and "
        "eleven cubes, which is 121")


# ---------------------------------------------------------------- fig11 cryptarithm layout
def column_sum(x, y, rows, result, carry=None, col_w=40, color=INK):
    b = ""
    for r, s in enumerate(rows):
        for i, ch in enumerate(s[::-1]):
            b += text(x - i * col_w, y + r * 38, ch, 22, "middle", "bold", color)
    b += text(x - 3 * col_w + 10, y + (len(rows) - 1) * 38, "+", 22, "middle", "bold")
    ly = y + (len(rows) - 1) * 38 + 16
    b += line(x - 3 * col_w, ly, x + 20, ly, 2)
    for i, ch in enumerate(result[::-1]):
        b += text(x - i * col_w, ly + 34, ch, 22, "middle", "bold", color)
    if carry:
        for i, ch in carry:
            b += text(x - i * col_w, y - 30, ch, 15, "middle", "bold", ORANGE)
    return b


def fig11():
    b = text(110, 28, "The puzzle", 16, "middle", "bold")
    b += column_sum(150, 80, ["XY", "YX"], "ZXZ")
    b += text(330, 28, "The answer", 16, "middle", "bold")
    b += column_sum(370, 80, ["29", "92"], "121", carry=[(1, "1"), (2, "1")], color=BLUE)
    b += text(330, 225, "small orange 1s are carries", 15, "middle", "normal", ORANGE)
    b += line(460, 15, 460, 240, 1.2, GREY, 'stroke-dasharray="4 4"')
    notes = ["XY + YX = 11 × (X + Y)",
             "The sum has 3 digits, so Z = 1.",
             "11 × (X + Y) must look like 1X1.",
             "Multiples of 11 from 110 to 187:",
             "only 121 starts and ends with 1.",
             "So X = 2 and X + Y = 11, Y = 9."]
    for i, s in enumerate(notes):
        b += text(480, 50 + i * 30, s, 15, "start", "bold" if i in (0, 5) else "normal", BLUE if i == 5 else INK)
    assert 29 + 92 == 121 == 11 * 11
    svg("ch05_fig11_cryptarithm-columns.svg", 800, 245, b,
        "The cryptarithm XY plus YX equals ZXZ set out in columns, and its solution 29 plus 92 equals 121 "
        "with the carries shown, next to the reasoning steps")


if __name__ == "__main__":
    for f in (fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08, fig09, fig10, fig11):
        f()
