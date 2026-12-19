"""Independent re-solve of every Chapter 14 exercise and worked example (strict review).
Does NOT import verify/ch14.py. Different methods: Heron's formula for triangles, coordinates and the
shoelace formula for every polygon (shapes built from the question's data), counting unit squares by
sampling, brute-force searches, and shape measurements taken from the SVG files."""
import glob
import math
import re
import sys
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
N = 0


def ok(name, got, want, tol=None):
    global N
    if tol is None:
        assert got == want, f"{name}: got {got!r}, want {want!r}"
    else:
        g = got if isinstance(got, tuple) else (got,)
        w = want if isinstance(want, tuple) else (want,)
        assert all(abs(x - y) <= tol for x, y in zip(g, w)) and len(g) == len(w), f"{name}: got {got!r}, want {want!r}"
    N += 1


def area(pts):
    s = 0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        s += F(x1) * F(y2) - F(x2) * F(y1)
    return abs(s) / 2


def heron(a, b, c):
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))


def count_squares(pts, n=200):
    """Approximate area by sampling n x n points per unit inside the bounding box (point-in-polygon)."""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    inside = 0
    step = 1 / n
    x = min(xs) + step / 2
    while x < max(xs):
        y = min(ys) + step / 2
        while y < max(ys):
            c = False
            for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
                if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                    c = not c
            inside += c
            y += step
        x += step
    return inside * step * step


# ---------------- 14A (rectangles built as coordinates; paths as outer minus inner polygons)
def rect(x, y, l, b): return [(x, y), (x + l, y), (x + l, y + b), (x, y + b)]
ok("A1", (area(rect(0, 0, 14, 9)), area(rect(0, 0, F(23, 2), F(23, 2)))), (126, F(52900, 400)))
ok("A2", ([w for w in range(1, 50) if 12 * w == 84], [s for s in range(1, 50) if s * s == 196]), ([7], [14]))
ok("A3", any(2 * (l + w) > 24 and l * w < 36 for l in range(1, 30) for w in range(1, 30)), True)
ok("A4", area(rect(0, 0, 24, 19)) - area(rect(2, 2, 20, 15)), 156)
ok("A5", [w for w in range(1, 10) if area(rect(0, 0, 20 + 2 * w, 12 + 2 * w)) - 240 == 144], [2])
ok("A6", area(rect(0, 0, 30, 30)) - area(rect(F(3, 2), F(3, 2), 27, 27)), 171)
ok("A7", ((area(rect(0, 0, 8, 6)) - area(rect(0, 0, 3, 2))), (area(rect(0, 0, 8, 6)) - 6) / area(rect(0, 0, F(1, 2), F(1, 2)))), (42, 168))
ok("A8", area(rect(0, 0, F(6, 5) * 7, F(6, 5) * 3)) / area(rect(0, 0, 7, 3)), F(36, 25))
ok("c04", sorted((l * (10 - l), l) for l in range(1, 6)), [(9, 1), (16, 2), (21, 3), (24, 4), (25, 5)])
ok("c05", (area(rect(0, 0, 35, 23)) - area(rect(F(5, 2), F(5, 2), 30, 18))) * 120, 31800)
# c06 crossing paths: count by union of two strips (inclusion-exclusion via sampling on a 1 m grid of half-units)
cells = set()
for i in range(80):
    for j in range(50):
        x, y = i / 2 + 0.25, j / 2 + 0.25
        if 11 <= y <= 14 or 18.5 <= x <= 21.5: cells.add((i, j))
ok("c06", (len(cells) / 4, (1000 - len(cells) / 4) * 45), (186.0, 36630.0))

# ---------------- 14B (Heron and coordinates)
ok("B1", (area([(0, 0), (12, 0), (3, F(15, 2))]), area([(0, 0), (9, 0), (0, F(28, 5))]), area([(0, 0), (5, 0), (8, F(18, 5))])), (45, F(126, 5), 9))
ok("B2", ([h for h in range(1, 30) if area([(0, 0), (16, 0), (5, h)]) == 48], 2 * 48 / 9.6), ([6], 10.0))
P = (12, 9); Q = (0, 0); R = (20, 0)
ok("B3", (math.dist(P, Q), float(2 * area([P, Q, R])) / math.dist(P, Q)), (15.0, 12.0))
ok("B4", (heron(17, 17, 16), 2 * heron(17, 17, 16) / 16), (120.0, 15.0), 1e-9)
ok("B5", (heron(9, 12, 15), 2 * heron(9, 12, 15) / 15), (54.0, 7.2), 1e-9)
A, B, C, D = (0, 0), (10, 0), (13, 7.2), (3, 7.2)   # a parallelogram of area 72
O = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
ok("B6", [round(float(area([A, B, C, D])), 6)] + [round(float(area([p, q, O])), 6) for p, q in [(A, B), (B, C), (C, D), (D, A)]], [72.0, 18.0, 18.0, 18.0, 18.0])
per = lambda ax: 16 + math.dist((ax, 6), (0, 0)) + math.dist((ax, 6), (16, 0))
best = min((per(x / 100), x / 100) for x in range(-2000, 3600))
ok("B7", (area([(0, 0), (16, 0), (3, 6)]), round(best[0], 6), best[1]), (48, 36.0, 8.0))
Pp, Qp, Rp = (0, 0), (16, 0), (5, 8)   # area 64
Am, Bm = ((Pp[0] + Qp[0]) / 2, 0), ((Pp[0] + Rp[0]) / 2, (Pp[1] + Rp[1]) / 2)
ok("B8", (area([Pp, Qp, Rp]), area([Pp, Am, Bm]), area([Pp, Am, Bm]) / area([Pp, Qp, Rp])), (64, 16, F(1, 4)))
ok("c13", (area([(0, 0), (9, 0), (4, F(32, 5))]), area([(0, 0), (7, 0), (10, 4)]), area([(0, 0), (F(15, 2), 0), (0, 4)])), (F(144, 5), 14, 15))
ok("c14", (heron(13, 14, 15), 2 * heron(13, 14, 15) / 15), (84.0, 11.2), 1e-9)
# c15 with coordinates: any triangle of area 60
A, B, C = (2, 12), (0, 0), (10, 0)
Dm = (5, 0); E = ((A[0] + Dm[0]) / 2, (A[1] + Dm[1]) / 2)
ok("c15", [float(area(t)) for t in ([A, B, Dm], [E, B, Dm], [E, B, C])], [30.0, 15.0, 30.0])
per16 = lambda ax: 8 + math.dist((ax, 3), (0, 0)) + math.dist((ax, 3), (8, 0))
ok("c16", (area([(0, 0), (8, 0), (1, 3)]), round(per16(0), 2), round(min(per16(x / 100) for x in range(-1000, 2000)), 6)), (12, 19.54, 18.0))

# ---------------- 14C (polygons from coordinates; sampling count as a second method)
ok("C1", area([(0, 0), (10, F(-13, 2)), (24, 0), (15, F(17, 2))]), 180)
ok("C2", [h for h in range(1, 60) if area([(0, 0), (30, -22), (50, 0), (20, h)]) == 1200], [26])
house = [(0, 0), (10, 0), (10, 6), (5, 10), (0, 6)]
ok("C3", (area(house), area(house) * 18), (80, 1440))
pent = [(1, 1), (7, 1), (9, 4), (4, 7), (1, 5)]
ok("C4", (area(pent), round(count_squares(pent, 100), 1)), (F(69, 2), 34.5))
ok("C5", area([(8, 16), (16, 8), (0, 0)]), 96)   # D(0,0), C(16,0), B(16,16), A(0,16)
hexa = [(0, 0), (10, 0), (15, 8.65), (10, 17.3), (0, 17.3), (-5, 8.65)]
ok("C6", round(float(area(hexa)), 2), 259.5)
ok("C7", (area([(0, 0), (20, -17), (40, 0), (25, 13)]), area([(0, 0), (20, -17), (40, 0), (25, 13)]) * F(25, 2)), (600, 7500))
ok("C8", [h for h in range(1, 30) if area([(0, 0), (6, -8), (20, 0), (9, h)]) == 150], [7])
ok("C8b", len({area([(0, 0), (6, -8), (20, 0), (x, 7)]) for x in range(0, 20)}), 1)
ok("c21", area([(0, 0), (6, -5), (18, 0), (12, 7)]), 108)
ok("c22", (area([(0, 0), (8, 0), (10, 5), (5, 9), (0, 6)]), round(count_squares([(0, 0), (8, 0), (10, 5), (5, 9), (0, 6)], 100), 1)), (F(135, 2), 67.5))
ok("c23", area([(0, 0), (8, 12), (20, 7), (20, 0)]), 162)

# ---------------- 14D (parallelograms from coordinates)
def para(b, h, shift): return [(0, 0), (b, 0), (b + shift, h), (shift, h)]
ok("D1", (area(para(13, 6, 2)), area(para(F(15, 2), F(22, 5), 1))), (78, 33))
ok("D2", [h for h in range(1, 30) if area(para(12, h, 3)) == 96], [8])
pg = [(0, 0), (18, 0), (18 + math.sqrt(44), 10), (math.sqrt(44), 10)]   # side 12 (sqrt(44)^2 + 10^2 = 144)
side = math.dist(pg[0], pg[3])
ok("D3", (round(side, 9), round(float(area(pg)), 9), round(float(area(pg)) / side, 9)), (12.0, 180.0, 15.0))
ok("D4", [l for l in range(1, 50) if 12 * l == area(para(16, 9, 4))], [12])
ok("D5", (area(para(12, 4, 3)), 60 - area(para(12, 4, 3)), round(math.dist((0, 0), (3, 4)), 9)), (48, 12, 5.0))
ok("D6", (area([(0, 0), (9, 0), (2, 8)]), area([(0, 0), (18, 0), (5, 4)])), (36, 36))
ok("D7", max(round(10 * 6 * math.sin(math.radians(a)), 6) for a in range(1, 180)), 60.0)
ok("D8", {area([(0, 0), (14, 0), (14 + 3, 6), (3, 6)]) / area([(0, 0), (14, 0), (e, 6)]) for e in range(3, 18)}, {2})
ok("c28", (area([(0, 0), (15, 0), (21, 8), (6, 8)]), area([(0, 0), (15, 0), (21, 8), (6, 8)]) / 10), (120, 12))
ok("c29", (9 * 6, float(area(para(9, F(9, 2), math.sqrt(6 ** 2 - 4.5 ** 2))))), (54, 40.5), 1e-9)
ok("c30", (area([(0, 0), (14, 0), (5, 9)]), area(rect(0, 0, 14, F(9, 2)))), (63, 63))

# ---------------- 14E (rhombus/kite from coordinates)
def rhomb(d1, d2): return [(-d1 / 2, 0), (0, -d2 / 2), (d1 / 2, 0), (0, d2 / 2)]
ok("E1", area(rhomb(16, 12)), 96)
ok("E2", area([(0, 0), (-17, -12), (0, -50), (17, -12)]), 850)
ok("E3", ([d for d in range(1, 60) if area(rhomb(20, d)) == 150], math.dist((-10, 0), (0, -7.5))), ([15], 12.5))
r = rhomb(30, 16)
ok("E4", (math.dist(r[0], r[1]), 4 * math.dist(r[0], r[1]), round(float(area(r)) / math.dist(r[0], r[1]), 1)), (17.0, 68.0, 14.1))
ok("E5", ((600 * 400) / area(rhomb(30, 20)), (600 * 400) / area(rhomb(30, 20)) * 22), (800, 17600))
ok("E6", (area([(0, 0), (4, -3), (14, 0)]), area([(0, 0), (14, 0), (4, 6)]), area([(0, 0), (4, -3), (14, 0), (4, 6)])), (21, 42, 63))
sq = rhomb(12, 12)
ok("E7", (area(sq), round(math.dist(sq[0], sq[1]), 2)), (72, 8.49))
ok("E8", (area(rhomb(18, 14)), area(rect(0, 0, 18, 7))), (126, 126))
ok("c35", (area(rhomb(24, 10)), math.dist((-12, 0), (0, -5)), round(float(area(rhomb(24, 10))) / 13, 2)), (120, 13.0, 9.23))
x = [x for x in range(1, 20) if x * x + 81 == 225][0]
ok("c36", (2 * x, area(rhomb(18, 2 * x)), area(rhomb(18, 2 * x)) / 15), (24, 216, F(72, 5)))
ok("c37", area([(0, 0), (-20, -15), (0, -60), (20, -15)]), 1200)

# ---------------- 14F (trapezia from coordinates)
def trap(a, b, h, off): return [(0, 0), (b, 0), (off + a, h), (off, h)]
ok("F1", area(trap(14, 22, 9, 3)), 162)
ok("F2", (round(6 * 2.54, 2), 3 * 12 * 12, F(5, 2) * 100 * 100), (15.24, 432, 25000))
ok("F3", [h for h in range(1, 40) if area(trap(17, 25, h, 2)) == 210], [10])
ok("F4", (area(trap(120, 180, 80, 30)), area(trap(120, 180, 80, 30)) / 10000), (12000, F(6, 5)))
h5 = math.sqrt(10 ** 2 - 6 ** 2)
ok("F5", (h5, float(area(trap(8, 20, h5, 6)))), (8.0, 112.0))
sol = [(xx, math.sqrt(100 - xx * xx)) for xx in range(1, 10) if abs(math.sqrt(100 - xx * xx) - math.sqrt(max(0, 289 - (21 - xx) ** 2))) < 1e-9]
ok("F6", (sol, float(area(trap(9, 30, 8, 6))), math.dist((30, 0), (15, 8))), ([(6, 8.0)], 156.0, 17.0))
T7 = trap(12, 18, 10, 2)
ok("F7", (area([T7[0], T7[1], T7[2]]), area([T7[0], T7[2], T7[3]])), (90, 60))
ok("F8", (60 * 40, F(2400, 10000), (1000 * 1000) // 2400), (2400, F(6, 25), 416))
ok("c43", (area(trap(27, 45, 16, 5)), area([(0, 0), (45, 0), (32, 16)]), area([(0, 0), (32, 16), (5, 16)])), (576, 360, 216))
ok("c44", ([h for h in range(1, 50) if area(trap(13, 25, h, 4)) == 342], [b for b in range(1, 60) if area(trap(19, b, 12, 1)) == 300]), ([18], [31]))
ok("c45", area(trap(6, 9, 4, 1)) * 650, 19500)
ok("c46", (29 * 29, round((29 * 2.54) ** 2, 1), round(841 * 2.54 ** 2, 1)), (841, 5425.8, 5425.8))
ok("QC", (area([(0, 0), (10, 0), (3, 7)]), area(para(9, 5, 2)), area(rhomb(12, 7)), area(trap(6, 10, 5, 1)), 100 * 100), (35, 45, 42, 40, 10000))


# ---------------- SVG measurement (ratios, so the scale does not matter)
def svg(n): return open(glob.glob(f"diagrams/ch14/ch14_fig{n}_*.svg")[0], encoding="utf-8").read()
def polys(s): return [[tuple(map(float, p.split(","))) for p in pts.split()] for pts in re.findall(r'<polygon points="([^"]+)"', s)]
def rects(s): return [tuple(map(float, r)) for r in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', s)]
def box(p):
    xs = [x for x, _ in p]; ys = [y for _, y in p]
    return (min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys))
outer, inner = [box(p) for p in polys(svg("02"))[:2]]
ok("svg02", (round(outer[2] / outer[3], 6), round(inner[2] / inner[3], 6), round((outer[2] - inner[2]) / 2 / inner[2] * 30, 6)), (round(35 / 23, 6), round(30 / 18, 6), 2.5))
T5 = polys(svg("05"))[0]
a, b, c = math.dist(T5[0], T5[1]), math.dist(T5[1], T5[2]), math.dist(T5[2], T5[0])
ok("svg05", (round(a / a * 14, 6), round(b / a * 14, 6), round(c / a * 14, 6), round((T5[0][1] - T5[2][1]) / a * 14, 6)), (14.0, 15.0, 13.0, 12.0))
Q8 = polys(svg("08"))[0]
AC = math.dist(Q8[0], Q8[2])
ok("svg08", (round((Q8[0][1] - Q8[3][1]) / AC * 18, 6), round((Q8[1][1] - Q8[0][1]) / AC * 18, 6)), (7.0, 5.0))
P9 = [p for p in polys(svg("09")) if len(p) == 5][0]
ok("svg09", [((x - 40) / 30, (300 - y) / 30) for x, y in P9], [(0.0, 0.0), (8.0, 0.0), (10.0, 5.0), (5.0, 9.0), (0.0, 6.0)])
P10 = polys(svg("10"))
rect10, shade = P10[0], P10[1]
k = (rect10[1][0] - rect10[0][0]) / 20
ok("svg10", [(round((x - rect10[3][0]) / k, 6), round((rect10[3][1] - y) / k, 6)) for x, y in shade], [(0.0, 0.0), (8.0, 12.0), (20.0, 7.0), (20.0, 0.0)])
P12 = polys(svg("12"))[0]
k = math.dist(P12[0], P12[1]) / 15
ok("svg12", (round(math.dist(P12[0], P12[3]) / k, 6), round((P12[0][1] - P12[3][1]) / k, 6)), (10.0, 8.0))
P13 = polys(svg("13"))
right = [p for p in P13 if min(x for x, _ in p) >= 420]
xs = [x for p in right for x, _ in p]; ys = [y for p in right for _, y in p]
ok("svg13", round((max(xs) - min(xs)) / (max(ys) - min(ys)), 6), round(14 / 4.5, 6))
P14 = polys(svg("14"))
rh = P14[0]
ok("svg14 rhombus", round(math.dist(rh[0], rh[2]) / math.dist(rh[1], rh[3]), 6), 2.4)
kite = [p for p in P14 if len(p) == 4 and min(x for x, _ in p) > 300][0]
ok("svg14 kite", round(math.dist(kite[0], kite[2]) / math.dist(kite[1], kite[3]), 6), 1.5)
P15 = polys(svg("15"))
t1, t2 = P15[0], P15[1]
k = (t1[0][1] - t1[3][1]) / 4
ok("svg15", (round(math.dist(t1[0], t1[1]) / k, 6), round(math.dist(t1[3], t1[2]) / k, 6), round((t2[1][0] - t1[0][0]) / k, 6)), (10.0, 6.0, 16.0))

print(f"ch14_review: {N} independent checks passed")
