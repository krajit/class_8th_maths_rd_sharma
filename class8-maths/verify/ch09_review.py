"""Independent re-solve of every Chapter 9 exercise (strict review).

Does NOT import ch09.py. Methods differ on purpose:
- right triangles are placed on integer coordinates; lengths come from squared distances, areas from the
  shoelace formula;
- unknown sides are found by brute-force search over a fine grid (whole numbers or tenths);
- square roots are computed with decimal.Decimal to 30 digits and then rounded / bounded;
- the square-root spiral is built step by step with complex numbers;
- the SVG figures are parsed to confirm they are drawn to scale.
"""
import cmath
import os
import re
import sys
from decimal import Decimal as D, getcontext
from math import gcd

sys.stdout.reconfigure(encoding="utf-8")
getcontext().prec = 30
HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "..", "diagrams", "ch09")

ok = bad = 0


def check(label, got, want):
    global ok, bad
    if got == want:
        ok += 1
    else:
        bad += 1
        print("MISMATCH", label, "got", got, "want", want)


def d2(p, q):
    return (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2


def shoelace(pts):
    s = 0
    for i in range(len(pts)):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % len(pts)]
        s += x1 * y2 - x2 * y1
    return abs(s) / D(2) if isinstance(s, D) else abs(s) / 2


def sqrt_d(n):
    return D(n).sqrt()


def hyp_search(a, b, step=D("0.1"), top=500):
    """Find c on a grid of `step` with c^2 = a^2 + b^2 (decimal sides)."""
    a, b = D(str(a)), D(str(b))
    c = step
    while c <= top:
        if c * c == a * a + b * b:
            return c
        c += step
    return None


def leg_search(c, a, step=D("0.1"), top=500):
    c, a = D(str(c)), D(str(a))
    x = step
    while x < c:
        if a * a + x * x == c * c:
            return x
        x += step
    return None


def bounds(n, places):
    """Largest k/10^places with (k/10^places)^2 < n, and the next one."""
    r = sqrt_d(n)
    q = D(1).scaleb(-places)
    lo = r.quantize(q, rounding="ROUND_FLOOR")
    return lo, lo + q


def is_right(*s):
    a, b, c = sorted(D(str(x)) for x in s)
    return a * a + b * b == c * c


# ---------------- Exercise 9A (squares as coordinate polygons) ----------------
def diag_square_area(side):
    # square (0,0)-(s,0)-(s,s)-(0,s); square on diagonal from (0,0) to (s,s): other corners (-s+s... ) via rotation
    p, q = (0, 0), (side, side)
    r = (q[0] - (q[1] - p[1]), q[1] + (q[0] - p[0]))
    t = (p[0] - (q[1] - p[1]), p[1] + (q[0] - p[0]))
    return shoelace([p, q, r, t])


def mid_square_area(side):
    return shoelace([(side / 2, 0), (side, side / 2), (side / 2, side), (0, side / 2)])


check("9A1", (shoelace([(0, 0), (14, 0), (14, 14), (0, 14)]), diag_square_area(7)), (196, 98))
side50 = sqrt_d(50)
check("9A2", (diag_square_area(side50).quantize(D("1e-20")), mid_square_area(side50).quantize(D("1e-20"))), (D(100), D(25)))
tile = next(s for s in range(1, 100) if diag_square_area(s) == 1250)
check("9A3", (tile * tile, tile), (625, 25))
area4 = diag_square_area(15)
check("9A4", (area4, next(k for k in range(1, 100) if k * k < area4 < (k + 1) ** 2)), (450, 21))
a2 = mid_square_area(18)
check("9A5", (a2, a2 / 2, int(D(a2 / 2).sqrt())), (162, 81, 9))
check("9A6", all(shoelace([(0, 0), (2 * s, 0), (2 * s, 2 * s), (0, 2 * s)]) == 4 * s * s for s in range(1, 30)), True)
areas = [9]
for _ in range(4):
    areas.append(areas[-1] * 2)
check("9A7", (areas[1:], [i + 1 for i, a in enumerate(areas) if int(a ** 0.5) ** 2 == a]), ([18, 36, 72, 144], [1, 3, 5]))
check("9A8", next(s for s in range(1, 100) if mid_square_area(s) == 98), 14)

# ---------------- Exercise 9B ----------------
check("9B1", (d2((0, 0), (10, 10)), d2((0, 0), (13, 13))), (200, 338))
check("9B2", ((sqrt_d(2) * 20).quantize(D("0.1")), (D("1.414") * 20), D("1.414") * D("2.5")), (D("28.3"), D("28.280"), D("3.5350")))
check("9B3", [int(sqrt_d(n)) for n in (30, 75, 150)], [5, 8, 12])
check("9B4", (d2((0, 0), (11, 11)), bounds(242, 1)), (242, (D("15.5"), D("15.6"))))
check("9B5a", next(a for a in range(1, 100) if 2 * a * a == 450), 15)
a5b = sqrt_d(98)
check("9B5b", (98, (a5b / sqrt_d(2)).quantize(D("1")), D(7) * D("1.414")), (98, D(7), D("9.898")))
check("9B6", bounds(5, 2), (D("2.23"), D("2.24")))
check("9B7", (D("1.415") ** 2 > 2, all(str(int(d) ** 2)[-1] != "0" for d in "123456789")), (True, True))
check("9B8", ((2 * sqrt_d(2)) ** 2 - 8 < D("1e-25"), sqrt_d(18) / sqrt_d(2), D(2) * D("1.414"), D(3) * D("1.414")),
      (True, D(3), D("2.828"), D("4.242")))

# ---------------- Exercise 9C (triangles on coordinates / search) ----------------
check("9C1", [hyp_search(9, 12, D(1)), hyp_search(16, 30, D(1)), hyp_search(20, 48, D(1))], [15, 34, 52])
check("9C2", [leg_search(25, 15, D(1)), leg_search(53, 28, D(1)), leg_search(10, 6, D(1))], [20, 45, 8])
check("9C3", (d2((0, 0), (5, 8)), bounds(89, 1)), (89, (D("9.4"), D("9.5"))))
check("9C4", (hyp_search("1.8", "2.4"), leg_search("3.9", "1.5")), (D(3), D("3.6")))
b5 = leg_search(29, 20, D(1))
check("9C5", (b5, shoelace([(0, 0), (20, 0), (0, int(b5))])), (21, 210))
check("9C6a", (leg_search(15, 9, D(1)), 15 * 15 - 9 * 9), (12, 144))
check("9C6b", all(abs(d2((0, 0), (s, s)) + s * s - 3 * s * s) == 0 for s in range(1, 20)), True)
k7 = next(k for k in range(1, 50) if (3 * k) ** 2 + (4 * k) ** 2 == 35 ** 2)
check("9C7", (3 * k7, 4 * k7), (21, 28))
check("9C8", next((x, x + 1) for x in range(1, 200) if 7 * 7 + x * x == (x + 1) ** 2), (24, 25))

# ---------------- Exercise 9D ----------------
check("9D1", [is_right(14, 48, 50), is_right(9, 11, 14), is_right("2.5", 6, "6.5"), is_right(6, 7, 10)], [True, False, True, False])
check("9D2", [is_right(20 * k, 21 * k, 29 * k) for k in (2, 3, 5)] + [(40, 42, 58)], [True, True, True, (2 * 20, 2 * 21, 2 * 29)])
trip = lambda m, n: tuple(sorted((m * m - n * n, 2 * m * n, m * m + n * n)))
check("9D3", [trip(3, 2), trip(4, 1), trip(8, 3)], [(5, 12, 13), (8, 15, 17), (48, 55, 73)])
check("9D3 check", is_right(48, 55, 73), True)
g = lambda t: gcd(gcd(*t[:2]), t[2])
check("9D4", [(g(t), is_right(*t)) for t in [(30, 72, 78), (20, 99, 101), (36, 77, 85), (45, 108, 117)]],
      [(6, True), (1, True), (1, True), (9, True)])
check("9D5", (hyp_search(45, 60, D(1)), is_right(45, 60, 76)), (75, False))
odd = lambda sq: (sq, (sq + 1) // 2 - 1, (sq + 1) // 2)
check("9D6", [odd(49), odd(225)], [(49, 24, 25), (225, 112, 113)])
check("9D6 checks", [7 * 7 + 24 * 24 == 625, 15 * 15 + 112 * 112 == 113 * 113], [True, True])
check("9D7", [(a, b) for a in range(1, 25) for b in range(a + 1, 25) if a * a + b * b == 625], [(7, 24), (15, 20)])
check("9D8", (all(is_right(k, (k * k - 1) // 2, (k * k + 1) // 2) for k in range(3, 101, 2)), ((17 * 17 - 1) // 2, (17 * 17 + 1) // 2)), (True, (144, 145)))

# ---------------- Exercise 9E (real-life, coordinates) ----------------
check("9E1", leg_search("8.5", 4), D("7.5"))
diag = hyp_search(63, 16, D(1))
check("9E2", (diag, 63 + 16 - diag), (65, 14))
check("9E3", (hyp_search(15, 8, D(1)), (D(17) / D("2.54")).quantize(D("0.1"))), (17, D("6.7")))
check("9E4", d2((0, 11), (12, 6)), 169)
check("9E5", (hyp_search(5, 12, D(1)), 4 * 13), (13, 52))
check("9E6", leg_search(100, 60, D(1)), 80)
check("9E7", next(x for x in range(1, 16) if x * x + 64 == (16 - x) ** 2), 6)
h8 = sqrt_d(12 * 12 - 6 * 6)
check("9E8", ((h8 / sqrt_d(3)).quantize(D("1")), (D(6) * D("1.732")), D(36) * D("1.732"), (D(6) * h8).quantize(D("0.01"))),
      (D(6), D("10.392"), D("62.352"), D("62.35")))

# ---------------- Exercise 9F ----------------
legs = lambda n: [(a, b) for a in range(1, 10) for b in range(a, 10) if a * a + b * b == n]
check("9F1", [legs(10), legs(17), legs(20), legs(29)], [[(1, 3)], [(1, 4)], [(2, 4)], [(2, 5)]])
z = [complex(1, 0)]
for _ in range(30):
    z.append(z[-1] + 1j * z[-1] / abs(z[-1]))
spiral_hyp = lambda k: round(abs(z[k]) ** 2)        # k-th triangle's hypotenuse squared
check("9F2", [spiral_hyp(3), spiral_hyp(8), spiral_hyp(24)], [4, 9, 25])
check("9F3", (legs(8), int(sqrt_d(8)), D(2) * D("1.414")), ([(2, 2)], 2, D("2.828")))
check("9F4", D("5.1") ** 2 > 26, True)
check("9F5", [sqrt_d(5 + 4), sqrt_d(3 + 6), sqrt_d(11 + 25)], [3, 3, 6])
check("9F6", 3 ** 3 + 4 ** 3 + 5 ** 3 == 6 ** 3, True)
check("9F7", (d2((0, 0), (3, 1)), [any(a * a + b * b == n for a in range(12) for b in range(12)) for n in (9, 12, 13)]),
      (10, [True, False, True]))
check("9F8", [(a, b) for a in range(1, 13) for b in range(a, 13) if a ** 3 + b ** 3 == 1729], [(1, 12), (9, 10)])

# ---------------- worked examples and summary (spot re-solves) ----------------
check("c05", (mid_square_area(40), bounds(800, 1)), (800, (D("28.2"), D("28.3"))))
check("c12", (bounds(98, 1), D(40) * D("1.414")), ((D("9.8"), D("9.9")), D("56.560")))
check("c14", bounds(3, 2), (D("1.73"), D("1.74")))
check("c20-c23", [hyp_search(20, 21, D(1)), leg_search(26, 10, D(1)), bounds(52, 1), hyp_search("0.9", "1.2")],
      [29, 24, (D("7.2"), D("7.3")), D("1.5")])
check("c29-c30", [is_right(20, 21, 29), is_right(10, 13, 16), is_right("1.6", 3, "3.4"), hyp_search("1.2", "1.6"), is_right("1.2", "1.6", "2.1")],
      [True, False, True, D(2), False])
check("c32", (g((33, 56, 65)), is_right(33, 56, 65), odd(169)), (1, True, (169, 84, 85)))
check("c36", (leg_search("6.5", "2.5"), leg_search("6.5", "3.3")), (D(6), D("5.6")))
check("c37", (hyp_search(80, 60, D(1)), (D(100) / D("2.54")).quantize(D("0.1"))), (100, D("39.4")))
check("c38", next(x for x in range(1, 9) if x * x + 9 == (9 - x) ** 2), 4)
check("c39", (hyp_search(8, 15, D(1)), (sqrt_d(75)).quantize(D("0.01")), D("0.5") * 10 * D("8.66")), (17, D("8.66"), D("43.300")))
check("c47", (spiral_hyp(7), next(k for k in range(1, 30) if spiral_hyp(k) == 16)), (8, 15))
check("summary", [hyp_search(15, 20, D(1)), is_right(11, 60, 61), D(6) * D("1.414"), leg_search(5, "1.4"), int(sqrt_d(60))],
      [25, True, D("8.484"), D("4.8"), 7])

# ---------------- figures drawn to scale (parse the SVGs) ----------------
def svg(name):
    return open(os.path.join(FIG, name), encoding="utf-8").read()


def lines(s):
    return [tuple(map(float, m)) for m in re.findall(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)"', s)]


# fig08 ladder: the two rails are 6.5 units long when the foot is 2.5 units out (ratio 13 : 5)
rails = [l for l in lines(svg("ch09_fig08_ladder.svg")) if abs(l[0] - l[2]) > 50 and abs(l[1] - l[3]) > 200]
L = [((l[2] - l[0]) ** 2 + (l[3] - l[1]) ** 2) ** 0.5 for l in rails]
run = [abs(l[2] - l[0]) for l in rails]
check("fig08 to scale", all(abs(r / x - 2.5 / 6.5) < 0.002 for r, x in zip(run, L)) and len(rails) == 2, True)
# fig09 screen: 80 x 60 rectangle with diagonal 100 (ratio)
diag9 = [l for l in lines(svg("ch09_fig09_tv-screen.svg")) if abs(l[0] - l[2]) > 200]
dx, dy = abs(diag9[0][2] - diag9[0][0]), abs(diag9[0][3] - diag9[0][1])
check("fig09 to scale", (round(dx / dy, 4), round((dx * dx + dy * dy) ** 0.5 / dx, 4)), (round(80 / 60, 4), 1.25))
# fig10 bamboo: standing part 4, broken part 5, ground gap 3
s10 = svg("ch09_fig10_broken-bamboo.svg")
thick = [tuple(map(float, m)) for m in re.findall(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" stroke="[^"]+" stroke-width="7"', s10)]
lens = sorted(((l[2] - l[0]) ** 2 + (l[3] - l[1]) ** 2) ** 0.5 for l in thick)
check("fig10 to scale", round(lens[1] / lens[0], 4), 1.25)
# fig04: squares on sides 3, 4, 5 drawn with grids of 3, 4, 5 cells per side
s04 = svg("ch09_fig04_squares-on-sides.svg")
check("fig04 labels", all(t in s04 for t in (">9<", ">16<", ">25<")), True)

print(f"{ok} re-solves agree, {bad} mismatches")
sys.exit(1 if bad else 0)
