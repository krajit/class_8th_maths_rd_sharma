"""Verify every numerical answer in Chapter 14 (Area of Triangles and Quadrilaterals). Exact arithmetic."""
import math
import sys
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
N = 0


def ok(cond, label):
    global N
    if not cond:
        raise AssertionError(label)
    N += 1


def shoelace(pts):
    s = 0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        s += F(x1) * F(y2) - F(x2) * F(y1)
    return abs(s) / 2


def tri(b, h): return F(b) * F(h) / 2


# ---------------- A: rectangles, perimeter, paths
ok((9 * 2, 2 * (9 + 2), 5 * 5, 4 * 5) == (18, 22, 25, 20), "c02 / fig01")
ok([l * (10 - l) for l in range(1, 6)] == [9, 16, 21, 24, 25] and [l for l in range(1, 6) if l * (10 - l) < 18] == [1, 2], "c04 perimeter 20")
L, W, w = 30, 18, F(5, 2)
ok((L + 2 * w) * (W + 2 * w) - L * W == 265 == 2 * w * (L + W) + 4 * w * w and 265 * 120 == 31800, "c05")
ok(3 * 40 + 3 * 25 - 9 == 186 and 1000 - 186 == 814 and 814 * 45 == 36630, "c06")
ok(all((l + 2 * x) * (b + 2 * x) - l * b == 2 * x * (l + b) + 4 * x * x and l * b - (l - 2 * x) * (b - 2 * x) == 2 * x * (l + b) - 4 * x * x
       and x * l + x * b - x * x == x * (l + b) - x * x for l in range(5, 30) for b in range(5, 30) for x in range(1, 3)), "c03 formulas")
# 14A
ok((14 * 9, 2 * (14 + 9), F(23, 2) ** 2, 4 * F(23, 2)) == (126, 46, F(52900, 400), 46) and F(23, 2) ** 2 == F(13225, 100), "14A Q1")
ok(F(84, 12) == 7 and math.isqrt(196) == 14, "14A Q2")
ok(2 * (15 + 2) == 34 > 24 and 15 * 2 == 30 < 36, "14A Q3 example")
ok(24 * 19 - 20 * 15 == 156, "14A Q4")
ok([w for w in range(1, 6) if 64 * w + 4 * w * w == 144] == [2] and 64 + 4 == 68 and 24 * 16 - 240 == 144, "14A Q5 path width")
ok(30 * 30 - 27 * 27 == 171 == 2 * F(3, 2) * 60 - 4 * F(3, 2) ** 2, "14A Q6")
ok(8 * 6 - 3 * 2 == 42 and F(42) / F(1, 4) == 168, "14A Q7")
ok(F(12, 10) * F(12, 10) == F(144, 100), "14A Q8 44%")

# ---------------- B: triangles
ok(tri(9, F(32, 10)) * 2 == F(288, 10) and tri(9, F(64, 10)) == F(288, 10) and tri(7, 4) == 14 and tri(F(15, 2), 4) == 15, "c13")
A, B, C = (5, 12), (0, 0), (14, 0)
ok(math.dist(A, B) == 13 and math.dist(A, C) == 15 and shoelace([A, B, C]) == 84, "c14 triangle")
ok(F(2 * 84, 15) == F(56, 5) == F(112, 10) and round(168 / 13, 2) == 12.92, "c14 altitudes")
ok((F(60, 2), F(60, 4), F(60, 4) * 2) == (30, 15, 30), "c15")
ok(tri(8, 3) == 12 and round(3 + 8 + math.sqrt(73), 2) == 19.54 and math.hypot(4, 3) == 5 and 8 + 5 + 5 == 18, "c16")
ok(round(math.sqrt(73), 2) == 8.54, "c16 sqrt73")
# 14B
ok(tri(12, F(15, 2)) == 45 and tri(9, F(56, 10)) == F(252, 10) and tri(5, F(36, 10)) == 9, "14B Q1")
ok(F(2 * 48, 16) == 6 and F(2 * 48) / F(96, 10) == 10, "14B Q2")
ok(tri(20, 9) == 90 and F(180, 15) == 12 and math.hypot(12, 9) == 15, "14B Q3")
ok(math.isqrt(17 ** 2 - 8 ** 2) == 15 and 15 ** 2 + 8 ** 2 == 17 ** 2 and tri(16, 15) == 120, "14B Q4")
ok(tri(9, 12) == 54 and F(108, 15) == F(72, 10), "14B Q5")
ok(F(72, 4) == 18, "14B Q6")
ok(tri(16, 6) == 48 and math.hypot(8, 6) == 10 and 16 + 10 + 10 == 36, "14B Q7")
ok(F(64, 2) == 32 and F(32, 2) == 16 and F(16, 64) == F(1, 4), "14B Q8 midpoint triangle")

# ---------------- C: polygons
ok(shoelace([(0, 0), (6, -5), (18, 0), (12, 7)]) == 108 == F(18 * 12, 2), "c21")
P = [(0, 0), (8, 0), (10, 5), (5, 9), (0, 6)]
ok(shoelace(P) == F(135, 2) == 90 - (5 + 10 + F(15, 2)), "c22")
ok(shoelace([(0, 0), (8, 12), (20, 7), (20, 0)]) == 162 == 240 - 48 - 30, "c23")
ok(F(24 * 15, 2) == 180, "14C Q1")
ok(F(2 * 1200, 50) - 22 == 26, "14C Q2")
ok(10 * 6 + tri(10, 4) == 80 and 80 * 18 == 1440, "14C Q3")
Q4 = [(1, 1), (7, 1), (9, 4), (4, 7), (1, 5)]
ok(shoelace(Q4) == F(69, 2) == 48 - (3 + F(15, 2) + 3), "14C Q4")
ok(256 - 64 - 32 - 64 == 96 and shoelace([(8, 16), (16, 8), (0, 0)]) == 96, "14C Q5 (P(8,16), Q(16,8), D(0,0))")
ok(F(173, 10) * 10 + 2 * tri(F(173, 10), 5) == F(2595, 10), "14C Q6")
ok(F(40 * 30, 2) == 600 and 600 * F(25, 2) == 7500, "14C Q7")
ok(F(150 * 2, 20) - 8 == 7, "14C Q8")

# ---------------- D: parallelogram
ok(15 * 8 == 120 and F(120, 10) == 12, "c28")
D_, C_, B_, A_ = (0, 0), (15, 0), (21, 8), (6, 8)
ok(math.dist(D_, A_) == 10 and shoelace([D_, C_, B_, A_]) == 120, "fig12 consistent")
ok(9 * 6 == 54 and 9 * F(9, 2) == F(81, 2), "c29")
ok(tri(14, 9) == 63 == 14 * F(9, 2), "c30")
ok(13 * 6 == 78 and F(75, 10) * F(44, 10) == 33, "14D Q1")
ok(F(96, 12) == 8, "14D Q2")
ok(18 * 10 == 180 and F(180, 12) == 15 and 15 <= 18 and 10 <= 12, "14D Q3")
ok(16 * 9 == 144 and F(144, 12) == 12, "14D Q4 square")
ok(12 * 4 == 48 and 60 - 48 == 12, "14D Q5")
ok(tri(9, 8) == 36 == 9 * 4 and tri(18, 4) == 36, "14D Q6")
ok(10 * 6 == 60, "14D Q7")
ok(F(84, 2) == 42, "14D Q8")

# ---------------- E: rhombus and kite
ok(F(24 * 10, 2) == 120 and math.hypot(12, 5) == 13 and 4 * 13 == 52 and round(120 / 13, 2) == 9.23, "c35")
ok(math.isqrt(15 ** 2 - 9 ** 2) == 12 and 2 * 12 == 24 and F(18 * 24, 2) == 216 and F(216, 15) == F(144, 10), "c36")
ok(F(60 * 40, 2) == 1200, "c37")
ok(F(16 * 12, 2) == 96, "14E Q1")
ok(F(50 * 34, 2) == 850, "14E Q2")
ok(F(2 * 150, 20) == 15 and math.hypot(10, F(15, 2)) == 12.5, "14E Q3")
ok(math.hypot(15, 8) == 17 and 4 * 17 == 68 and F(30 * 16, 2) == 240 and round(240 / 17, 1) == 14.1, "14E Q4")
ok(F(30 * 20, 2) == 300 and 600 * 400 // 300 == 800 and 800 * 22 == 17600, "14E Q5")
ok(tri(14, 3) == 21 and tri(14, 6) == 42 and shoelace([(0, 0), (4, -3), (14, 0), (4, 6)]) == 63 == F(14 * 9, 2), "14E Q6")
ok(F(12 * 12, 2) == 72 and round(math.sqrt(72), 2) == 8.49, "14E Q7")
ok(F(18 * 14, 2) == 126 == 18 * 7, "14E Q8")

# ---------------- F: trapezium and units
ok(shoelace([(0, 0), (10, 0), (7, 4), (1, 4)]) == F(4 * (6 + 10), 2), "fig15")
ok(F(16 * (45 + 27), 2) == 576 == tri(45, 16) + tri(27, 16) and tri(45, 16) == 360 and tri(27, 16) == 216 and F(576, 10000) == F(576, 10000) and round(576 / 10000, 2) == 0.06, "c43")
ok(F(2 * 342, 25 + 13) == 18 and F(2 * 300, 12) - 19 == 31, "c44")
ok(F(4 * (9 + 6), 2) == 30 and 30 * 650 == 19500, "c45")
ok(29 * 29 == 841 and F(254, 100) ** 2 == F(64516, 10000) and 841 * F(64516, 10000) == F(54257956, 10000), "c46")
ok(round(841 * 6.4516, 1) == 5425.8 and 12 * 12 == 144 and 100 * 100 == 10000, "c46 rounding and units")
ok(F(9 * (14 + 22), 2) == 162, "14F Q1")
ok(6 * F(254, 100) == F(1524, 100) and 3 * 144 == 432 and F(5, 2) * 10000 == 25000, "14F Q2")
ok(F(2 * 210, 17 + 25) == 10, "14F Q3")
ok(F(80 * 300, 2) == 12000 and F(12000, 10000) == F(12, 10), "14F Q4")
ok(math.isqrt(10 ** 2 - 6 ** 2) == 8 and F(8 * 28, 2) == 112, "14F Q5")
# Q6: parallel sides 30 and 9, legs 10 (left) and 17 (right): offsets x and 21 - x
xs = [x for x in range(0, 22) if 100 - x * x == 289 - (21 - x) ** 2]
ok(xs == [6] and math.isqrt(100 - 36) == 8 and F(8 * 39, 2) == 156, "14F Q6")
ok(tri(12, 10) == 60 and tri(18, 10) == 90 and F(60, 90) == F(2, 3), "14F Q7")
ok(60 * 40 == 2400 and F(2400, 10000) == F(24, 100) and 1000000 // 2400 == 416, "14F Q8")

# ---------------- summary quick check
ok(tri(10, 7) == 35 and 9 * 5 == 45 and F(12 * 7, 2) == 42 and F(5 * 16, 2) == 40 and 100 * 100 == 10000, "QC")

# ---------------- extra numbers stated in the text
ok(tri(F(173, 10), 5) == F(4325, 100) and 173 + 2 * F(4325, 100) == F(2595, 10), "14C Q6 pieces")
ok(29 * F(254, 100) == F(7366, 100) and F(7366, 100) ** 2 == F(54257956, 10000), "c46 way 2")
ok(600 * 400 == 240000 and 240000 // 300 == 800, "14E Q5 floor")
ok(tri(18, 7) == 63 and tri(18, 5) == 45 and 63 + 45 == 108, "c21 parts")
ok(64 + 32 + 64 == 160 and 48 - F(27, 2) == F(69, 2), "14C Q4, Q5 parts")
ok(tri(8, 12) == 48 and tri(12, 5) == 30 and 20 - 8 == 12, "c23 parts")
ok(F(45 + 27) == 72 and 8 * 72 == 576 and 2 * 15 == 30, "c43, c45")
ok(round(math.sqrt(156.25), 2) == 12.5 and 225 + 64 == 289 and 4 * 17 == 68, "14E parts")
ok((20 - 8) // 2 == 6 and 100 - 289 + 441 == 252 and F(252, 42) == 6, "14F Q5, Q6 parts")
ok(round(0.9144 ** 2, 2) == 0.84 and round(43560 * 0.3048 ** 2) == 4047, "c42 gaj and acre")

print(f"All {N} checks passed.")
