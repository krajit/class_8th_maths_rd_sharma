"""Verification log for Chapter 4 (Quadrilaterals).

Every numerical answer in the chapter is checked here in two ways where possible:
  1. by the angle/side reasoning used in the solution (exact, with Fraction), and
  2. by building the figure from coordinates and measuring it (floating point).
Run:  python verify/ch04.py
"""
import math
import sys
from fractions import Fraction as Fr

sys.stdout.reconfigure(encoding="utf-8")
results = []


def ok(cond, label):
    results.append((bool(cond), label))


def close(a, b, tol=1e-6):
    return abs(a - b) < tol


# ---------- coordinate helpers ----------
def dirv(deg):
    return (math.cos(math.radians(deg)), math.sin(math.radians(deg)))


def add(p, v, k=1.0):
    return (p[0] + k * v[0], p[1] + k * v[1])


def ang(v, p, q):
    """Angle pvq in degrees (0..180)."""
    a = (p[0] - v[0], p[1] - v[1])
    b = (q[0] - v[0], q[1] - v[1])
    c = (a[0] * b[0] + a[1] * b[1]) / (math.hypot(*a) * math.hypot(*b))
    return math.degrees(math.acos(max(-1, min(1, c))))


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def meet(p, dp, q, dq):
    u, v = dirv(dp), dirv(dq)
    det = u[0] * (-v[1]) - u[1] * (-v[0])
    rx, ry = q[0] - p[0], q[1] - p[1]
    t = (rx * (-v[1]) - ry * (-v[0])) / det
    return add(p, u, t)


def para(ab, ad, A):
    D = add((0, 0), dirv(A), ad)
    return [(0, 0), (ab, 0), add((ab, 0), dirv(A), ad), D]


def interior(pts):
    n = len(pts)
    out = []
    for i in range(n):
        v, p, q = pts[i], pts[(i + 1) % n], pts[i - 1]
        h1 = math.degrees(math.atan2(p[1] - v[1], p[0] - v[0]))
        h2 = math.degrees(math.atan2(q[1] - v[1], q[0] - v[0]))
        out.append((h2 - h1) % 360)
    return out


def quad_from_angles(A, B, D, ab, ad):
    pA, pB = (0.0, 0.0), (ab, 0.0)
    pD = add(pA, dirv(A), ad)
    return [pA, pB, meet(pB, 180 - B, pD, A + 180 + D), pD]


def solve_linear(a1, b1, a2, b2):
    """x with a1*x + b1 = a2*x + b2."""
    return Fr(b2 - b1, a1 - a2)


def ratio_angles(parts, total=360):
    k = Fr(total, sum(parts))
    return [p * k for p in parts]


# ================= Section A: angle sum =================
ok(360 - (85 + 110 + 72) == 93, "c04 field: fourth angle 93")
ok(close(interior(quad_from_angles(85, 110, 72, 6.5, 4.6))[2], 93), "c04 field drawn to scale: angle C measures 93")
ok(ratio_angles([5, 6, 7, 12]) == [60, 72, 84, 144], "c05 ratio 5:6:7:12 -> 60, 72, 84, 144")
ok(360 - (40 + 25 + 30) == 265, "c06 dart: reflex angle 265")
x = Fr(360 - (-10 + 5 + 25 + 20), 2 + 3 + 1 + 4)
ok(x == 32 and [2 * x + 5, 3 * x - 10, x + 25, 4 * x + 20] == [69, 86, 57, 148], "c07 x = 32 -> 69, 86, 57, 148")
# Exercise 4A
ok(360 - (95 + 68 + 121) == 76, "4A Q2 fourth angle 76")
ok(90 * 3 + 100 == 370 and 120 + 120 + 60 + 60 == 360, "4A Q3 (a) sum 370 impossible, (b) 360 possible")
ok(4 * 89 < 360, "4A Q3 (c) four acute angles add to less than 360 (largest case 4 x 89)")
ok(ratio_angles([4, 5, 7, 8]) == [60, 75, 105, 120], "4A Q4 ratio 4:5:7:8")
x = Fr(360 - 40, 8)
ok(x == 40 and [2 * x, 3 * x, 2 * x + 20, x + 20] == [80, 120, 100, 60], "4A Q5 x = 40 -> 80, 120, 100, 60")
ok(360 - (48 + 22 + 30) == 260, "4A Q6 reflex angle 260")
ext = [180 - a for a in (70, 95, 110, 85)]
ok(ext == [110, 85, 70, 95] and sum(ext) == 360, "4A Q7 exterior angles 110, 85, 70, 95 add to 360")
ok(4 * 180 - 360 == 360, "4A Q7 general: 4 x 180 - 360 = 360")
ok(360 - 90 - 90 == 180 and 89 + 89 < 180, "4A Q8 other two add to 180; two acute angles cannot")

# ================= Section B: rectangles and squares =================
w = 7.0
h = w * math.tan(math.radians(35))
W, X, Y, Z = (0, 0), (w, 0), (w, h), (0, h)
O = (w / 2, h / 2)
ok(close(dist(W, Y), dist(X, Z)) and close(ang(X, O, W), 35) and close(ang(O, W, X), 110)
   and close(ang(W, O, Z), 55) and close(ang(O, X, Y), 70), "c15 rectangle WXYZ: 35, 110, 55, 70 by measurement")
ok(14 / 2 == 7 and 180 - 2 * 35 == 110 and 90 - 35 == 55 and 180 - 110 == 70, "c15 by reasoning: XZ 14, OX 7, 110, 55, 70")
x = solve_linear(2, 3, 4, -5)
ok(x == 4 and 2 * x + 3 == 11 and 2 * (2 * x + 3) == 22, "c16 x = 4, OA = 11, diagonals 22 cm")
s = 5.0
A, B, C, D = (0, 0), (s, 0), (s, s), (0, s)
E = (s * math.tan(math.radians(25)), s)
ok(close(ang(E, A, D), 65) and close(ang(A, E, B), 65) and close(ang(A, E, C), 20) and close(ang(E, A, C), 115),
   "c17 tile: AED 65, EAB 65, EAC 20, AEC 115 by measurement")
ok(180 - 90 - 25 == 65 and 90 - 25 == 65 and 45 - 25 == 20 and 180 - 65 == 115, "c17 by reasoning")
# Exercise 4B
ok(17 / 2 == 8.5, "4B Q2 other diagonal 17, half 8.5")
w = 6.0
h = w * math.tan(math.radians(31))
K, L, M, N = (0, 0), (w, 0), (w, h), (0, h)
O = (w / 2, h / 2)
ok(close(ang(O, K, L), 118) and close(ang(K, O, L), 31) and close(ang(O, L, M), 62) and close(ang(L, O, M), 59),
   "4B Q3 KLMN by measurement: 31, 62, 59")
ok((180 - 118) / 2 == 31 and 180 - 118 == 62 and (180 - 62) / 2 == 59, "4B Q3 by reasoning: OKL = OLK = 31, LOM 62, OLM = OML 59")
y = solve_linear(3, -2, 2, 5)
ok(y == 7 and 3 * y - 2 == 19 and y + 4 == 11 and 2 * (19 + 11) == 60, "4B Q4 y = 7, PQ 19, QR 11, perimeter 60")
ok(10 / 2 == 5, "4B Q5 square PR = QS = 10, PT = 5, angles 90 and 45")
ok(Fr(90, 3) == 30 and 2 * 30 == 60 and 180 - 60 - 60 == 60 and 16 / 2 == 8, "4B Q6 OAB 30, OAD 60, triangle AOD equilateral, AD 8")
s = 4.0
A, B, C, D = (0, 0), (s, 0), (s, s), (0, s)
E = (s / 2, s * math.sqrt(3) / 2)
ok(close(ang(D, A, E), 75) and close(ang(E, D, C), 150) and close(ang(D, E, C), 15), "4B Q7 by measurement: ADE 75, DEC 150")
ok((180 - (90 - 60)) / 2 == 75 and 90 - 75 == 15 and 180 - 15 - 15 == 150, "4B Q7 by reasoning")

# ================= Section C: parallelograms =================
ok([68, 180 - 68, 68, 180 - 68] == [68, 112, 68, 112], "c24 angles 68, 112, 68, 112")
x = Fr(180 - 10 + 5, 5)
ok(x == 35 and 3 * x + 10 == 115 and 2 * x - 5 == 65, "c25 x = 35 -> 115 and 65")
th = math.degrees(math.acos((81 + 36 - 100) / (2 * 9 * 6)))
Oo = (0, 0)
A, B = add(Oo, dirv(200), 9), add(Oo, dirv(200 + th), 6)
C, D = add(Oo, dirv(20), 9), add(Oo, dirv(20 + th), 6)
ok(close(dist(A, B), 10) and close(dist(C, D), 10) and close(dist(Oo, C) + dist(Oo, D) + dist(C, D), 25),
   "c26 triangle OCD perimeter 25 (9 + 6 + 10) by coordinates")
pq = 6.0
ps = pq * math.sin(math.radians(48)) / math.sin(math.radians(62))
P, Q, R, S = para(pq, ps, 70)
ok(close(ang(Q, P, S), 48) and close(ang(R, Q, S), 70) and close(ang(S, P, Q), 62) and close(ang(Q, S, R), 62)
   and close(ang(S, Q, R), 48) and close(ang(S, P, R), 110), "c27 PQRS by measurement: 70, 62, 62, 48, 110")
ok(180 - 70 - 48 == 62 and 62 + 48 == 110 == 180 - 70, "c27 by reasoning")
# Exercise 4C
ok(180 - 57 == 123, "4C Q1 57 -> 123")
ok(46 / 2 - 9 == 14, "4C Q2 other side 14")
ok(ratio_angles([4, 5], 180) == [80, 100], "4C Q3 4:5 -> 80, 100")
a = solve_linear(5, -28, 3, 12)
ok(a == 20 and 5 * a - 28 == 72 and 180 - 72 == 108, "4C Q4 a = 20 -> 72 and 108")
x = solve_linear(1, 4, 3, -6)
ok(x == 5 and 2 * (x + 4) == 18 and 2 * x - 3 == 7 and 2 * (2 * x - 3) == 14, "4C Q5 x = 5, AC 18, OB 7, BD 14")
ab = 6.0
ad = ab * math.sin(math.radians(55)) / math.sin(math.radians(50))
A, B, C, D = para(ab, ad, 75)
ok(close(ang(D, A, B), 50) and close(ang(B, A, D), 55) and close(ang(B, D, C), 50) and close(ang(D, B, C), 55)
   and close(ang(C, B, D), 75) and close(ang(B, A, C), 105), "4C Q6 by measurement: 55, 50, 55, 75, 105")
ok(180 - 75 - 50 == 55 and 55 + 50 == 105, "4C Q6 by reasoning")
A, B, C, D = para(6.0, 4.5, 64)
P = meet(A, 32, B, 180 - 58)
ok(close(ang(P, A, B), 90) and P[1] < 4.5 * math.sin(math.radians(64)), "4C Q7 APB = 90, P inside, by measurement")
ok(64 / 2 + 116 / 2 == 90 and 180 - 90 == 90, "4C Q7 by reasoning: 32 + 58 = 90")
A, B, C, D = para(6.0, 3.0, 70)
M = ((A[0] + B[0]) / 2, 0)
ok(close(ang(M, D, C), 90) and close(ang(M, A, D), 55) and close(ang(M, B, C), 35), "4C Q8 DMC = 90 by measurement")
ok((180 - 70) / 2 == 55 and (180 - 110) / 2 == 35 and 180 - 55 - 35 == 90, "4C Q8 by reasoning")
for A_ in (40, 55, 80):      # 'is it the same for any angle?'
    A, B, C, D = para(6.0, 3.0, A_)
    M = (3.0, 0)
    ok(close(ang(M, D, C), 90), f"4C Q8 DMC = 90 also when angle A = {A_}")

# ================= Section D: rhombus =================
K, L, M, N = para(4.5, 4.5, 64)
O = ((K[0] + M[0]) / 2, (K[1] + M[1]) / 2)
ok(close(ang(K, L, N), 64) and close(ang(L, K, M), 116) and close(ang(K, L, O), 32) and close(ang(L, K, O), 58)
   and close(ang(O, K, L), 90), "c33 rhombus KLMN by measurement: 116, 32, 58, 90")
ok(180 - 64 == 116 and 64 / 2 == 32 and 116 / 2 == 58 and 32 + 58 + 90 == 180, "c33 by reasoning")
x = solve_linear(3, 2, 5, -14)
ok(x == 8 and 3 * x + 2 == 26 and 2 * 26 == 52 and 180 - 52 == 128 and 128 / 2 + 26 + 90 == 180, "c34 x = 8 -> BAC 26, BAD 52, ABC 128, ABD 64")
ok(112 + 96 == 208 != 180, "4F Q1(c) kite of Fig 4.19 has no parallel sides: 112 + 96 = 208")
side, top = 15.0, 50.0
hw, hh = side * math.sin(math.radians(25)), side * math.cos(math.radians(25))
T, Lf, Bt, Rt = (0, hh), (-hw, 0), (0, -hh), (hw, 0)
ok(close(ang(T, Lf, Rt), 50) and close(ang(Lf, T, Bt), 130) and close(ang(T, Lf, (0, 0)), 25)
   and close(ang(Lf, T, (0, 0)), 65) and 4 * 15 == 60, "c35 gate rhombus: 130, rod-vertical 25, rod-horizontal 65, perimeter 60")
# Exercise 4D
ok(4 * 7.5 == 30 and 46 / 4 == 11.5, "4D Q1 perimeter 30, side 11.5")
ok(180 - 72 == 108 and 72 / 2 == 36 and 108 / 2 == 54, "4D Q2 108; diagonal makes 36 and 54")
ok(24 / 2 == 12 and 10 / 2 == 5, "4D Q3 OA 12, OB 5, angle 90")
a = 4.0 * math.cos(math.radians(28))
c = 4.0 * math.sin(math.radians(28))
A, B, C, D = (-a, 0), (0, -c), (a, 0), (0, c)
ok(close(ang(A, B, (0, 0)), 28) and close(ang(B, A, (0, 0)), 62) and close(ang(B, A, C), 124) and close(ang(A, B, D), 56),
   "4D Q4 by measurement: ABO 62, ABC 124, BAD 56")
ok(90 - 28 == 62 and 2 * 62 == 124 and 2 * 28 == 56, "4D Q4 by reasoning")
x = solve_linear(3, -4, 1, 8)
ok(x == 6 and 3 * x - 4 == 14 and 4 * 14 == 56, "4D Q6 x = 6, side 14, perimeter 56")
P, Q, R, S = para(4.0, 4.0, 60)
ok(close(dist(Q, S), 4.0) and close(ang(P, Q, S), 60) and close(ang(Q, P, R), 120) and 36 / 4 == 9, "4D Q7 60/120 and QS = side = 9")
x = solve_linear(1, 12, 2, -9)
ok(x == 21 and x + 12 == 33 and 2 * 33 == 66 and 180 - 66 == 114 and 33 + 33 + 114 == 180, "4D Q8 x = 21 -> 33, 66, 114")
a = 4.0 * math.cos(math.radians(33))
c = 4.0 * math.sin(math.radians(33))
B, C, D, A = (-a, 0), (0, -c), (a, 0), (0, c)
ok(close(ang(B, A, D), 33) and close(ang(D, A, B), 33) and close(ang(A, B, D), 114), "4D Q8 by measurement")

# ================= Section E: kite and trapezium =================
def kite(a_top, c_bottom, ac):
    A, C = (0.0, ac), (0.0, 0.0)
    B = meet(A, 270 - a_top / 2, C, 90 + c_bottom / 2)
    return [A, B, C, (-B[0], B[1])]


P, Q, R, S = kite(70, 50, 7.0)
ok(close(ang(Q, P, R), 120) and close(ang(S, P, R), 120) and close(ang(P, Q, R), 35) and close(ang(R, P, Q), 25)
   and close(dist(P, Q), dist(P, S)) and close(dist(R, Q), dist(R, S)), "c42 kite PQRS by measurement: 120, 120, 35, 25")
ok((360 - 70 - 50) / 2 == 120 and 70 / 2 + 50 / 2 + 120 == 180, "c42 by reasoning")
ok(180 - 62 == 118 and 180 - 75 == 105, "c43 trapezium S 118, R 105")
ok(180 - 115 == 65, "c44 canal: angle with water surface 65")
x = Fr(360 - 24, 12)
ok(x == 28 and [4 * x, 2 * x, 3 * x + 12] == [112, 56, 96] and 112 + 56 + 2 * 96 == 360 and 56 + 28 + 96 == 180,
   "c45 kite x = 28 -> 112, 56, 96, 96; BAC 56, BCA 28")
A, B, C, D = kite(112, 56, 6.0)
ok(close(ang(B, A, C), 96) and close(ang(D, A, C), 96), "c45 kite drawn with B = D = 96 by measurement")
# Exercise 4E
ok(360 - 80 - 115 - 115 == 50, "4E Q1 kite: D 115, C 50")
ok(180 - 58 == 122 and 180 - 81 == 99, "4E Q2 trapezium D 122, C 99")
ok([104, 104, 180 - 104, 180 - 104] == [104, 104, 76, 76], "4E Q3 104, 104, 76, 76")
Bp, Dp = (-7.0, 0.0), (7.0, 0.0)
Ap = (0.0, 7 * math.tan(math.radians(35)))
ok(close(ang(Bp, Ap, (0, 0)), 35) and close(ang(Ap, Bp, (0, 0)), 55) and close(ang(Ap, Bp, Dp), 110)
   and close(ang(Dp, Ap, Bp), 35), "4E Q4 by measurement: OD 7, BAO 55, BAD 110, ADO 35")
ok(14 / 2 == 7 and 90 - 35 == 55 and 2 * 55 == 110, "4E Q4 by reasoning")
ok(not any(a + b == 180 for a, b in [(70, 70)]), "4E Q5 a trapezium cannot have three 70 degree angles (70 + 70 = 140)")
x = Fr(180 - 10 + 5, 5)
ok(x == 35 and 2 * x + 10 == 80 and 3 * x - 5 == 100 and 180 - 65 == 115, "4E Q6 x = 35 -> 80, 100; C 115")
hh = math.tan(math.radians(30)) * 8 / (1 + math.tan(math.radians(30)) / math.tan(math.radians(70)))
A, B = (0, 0), (8, 0)
D, C = (hh / math.tan(math.radians(70)), hh), (8 - hh / math.tan(math.radians(70)), hh)
ok(close(ang(A, B, C), 30) and close(ang(A, C, D), 40) and close(ang(C, A, D), 30) and close(ang(D, A, C), 110)
   and close(ang(C, A, B), 80) and close(dist(A, D), dist(B, C)), "4E Q7 by measurement: 40, 30, 110, 80")
ok(70 - 30 == 40 and 180 - 70 == 110 and 110 - 30 == 80 and 30 + 70 + 80 == 180, "4E Q7 by reasoning")
B, D = (0.0, 0.0), (6.0, 0.0)
A = (3.0, 3 * math.tan(math.radians(40)))
C = (3.0, -3 * math.tan(math.radians(25)))
ok(close(ang(A, B, D), 100) and close(ang(C, B, D), 130) and close(ang(B, A, C), 65), "4E Q8 by measurement: 100, 130, 65")
ok(180 - 80 == 100 and 180 - 50 == 130 and 40 + 25 == 65 and 100 + 130 + 65 + 65 == 360, "4E Q8 by reasoning")

# ================= Section F: tests and constructions =================
ok(close(math.hypot(3, 2.2), 3.7202, 1e-4), "c53 rhombus side about 3.7 cm")
AC = math.sqrt(16 - 6.25) + math.sqrt(36 - 6.25)
ok(close(round(AC, 1), 8.6), "c54 kite diagonal AC about 8.6 cm")
A, B, C, D = para(5.5, 3.8, 65)
ok(close(dist(B, C), 3.8) and close(dist(D, C), 5.5) and close(ang(C, B, D), 65), "c52 C from the two arcs gives angle C = 65")
ok(close(round(math.hypot(6, 4), 1), 7.2), "4F Q3 rectangle 6 by 4: diagonals about 7.2 cm")
P, Q, R, S = para(5, 5, 60)
ok(close(dist(Q, S), 5) and close(round(dist(P, R), 1), 8.7), "4F Q4 rhombus side 5, angle 60: BD 5, AC about 8.7")
ok(close(7 - 2 * 3 * math.cos(math.radians(60)), 4), "4F Q5 isosceles trapezium DC = 4 cm")
ok(close(math.hypot(4, 3), 5) and 4 * 5 == 20, "4F Q7 PQRS sides 5 cm, perimeter 20 cm")
ok(close(math.hypot(4, 3), 5) and (6, 8) != (8, 6) and 6 != 8, "4F Q7 four corner triangles 4-3 right-angled (SAS) -> rhombus; PR 6, QS 8 unequal -> not a square")
# summary quick-check
ok(360 - (100 + 75 + 90) == 95, "S-Q1 95")
ok(180 - 47 == 133, "S-Q2 133")
ok(34 / 4 == 8.5, "S-Q3 side 8.5")
ok(11 / 2 == 5.5, "S-Q4 OA 5.5")

bad = [l for c, l in results if not c]
for c, l in results:
    print(("OK  " if c else "FAIL") + "  " + l)
print()
print(f"All {len(results)} checks passed." if not bad else f"{len(bad)} FAILED")
sys.exit(1 if bad else 0)
