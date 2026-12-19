"""Strict review of Chapter 4: independent re-solve of every exercise question and the
worked-example answers, written from scratch without importing verify/ch04.py.

Method (different from verify/ch04.py): every shape is BUILT as complex-number coordinates
from the given facts, and the asked angles/lengths are MEASURED; unknowns like x are found by
brute-force search over a range instead of by algebra.
Run:  python verify/ch04_review.py
"""
import cmath
import math
import sys

sys.stdout.reconfigure(encoding="utf-8")
fails, n = [], 0
EPS = 1e-6


def check(label, got, want, tol=EPS):
    global n
    n += 1
    if isinstance(want, bool) or isinstance(got, bool):
        bad = got != want
    else:
        bad = abs(got - want) > tol
    if bad:
        fails.append(f"{label}: measured {got!r}, chapter says {want!r}")


def E(deg, r=1.0):
    return r * cmath.exp(1j * math.radians(deg))


def ang(v, p, q):
    """Angle p-v-q in degrees, 0..180."""
    a = abs(math.degrees(cmath.phase((p - v) / (q - v))))
    return a


def interior(poly, i):
    """Interior angle at vertex i of an anticlockwise polygon (can be reflex)."""
    v, prv, nxt = poly[i], poly[i - 1], poly[(i + 1) % len(poly)]
    return math.degrees(cmath.phase((prv - v) / (nxt - v))) % 360


def meet(p, d, q, e):
    """Intersection of lines p + t d and q + s e."""
    t = ((q - p).real * e.imag - (q - p).imag * e.real) / (d.real * e.imag - d.imag * e.real)
    return p + t * d


def quad(A, B, D, ab=5.0, ad=4.0):
    """Anticlockwise quad with angles A, B, D (degrees) and sides AB, AD."""
    a, b, d = 0j, complex(ab, 0), E(A, ad)
    c = meet(b, E(180 - B), d, E(A + 180 + D))
    return [a, b, c, d]


def angles(poly):
    return [interior(poly, i) for i in range(4)]


def para(A, ab=5.0, ad=3.0):
    a, b, d = 0j, complex(ab, 0), E(A, ad)
    return [a, b, b + d, d]


def rhombus(A, s=4.0):
    return para(A, s, s)


def kite_axis(A, B, s=4.0):
    """Kite with apex angle A at the top (on the y-axis), equal sides s, and angle B at both sides.
    Returns [top, left, bottom, right] (anticlockwise)."""
    top = 0j
    left = top + E(-90 - A / 2, s)
    right = top + E(-90 + A / 2, s)
    # bottom on the axis x = 0 with angle top-left-bottom = B
    dirn = (top - left) * cmath.exp(-1j * math.radians(B))  # rotate left->top clockwise by B
    bottom = meet(left, dirn, top, -1j)
    return [top, left, bottom, right]


def search(f, lo=-200, hi=400, step=1):
    """All integer x in range with f(x) True."""
    return [x for x in range(lo, hi + 1, step) if f(x)]


# ================= Exercise 4A =================
# Q1: opposite sides/angles of PQRS by position in the cycle
cyc = "PQRS"
opp_sides = {(cyc[i] + cyc[(i + 1) % 4], cyc[(i + 2) % 4] + cyc[(i + 3) % 4]) for i in range(2)}
check("4A Q1 opposite sides PQ-RS, QR-SP", opp_sides == {("PQ", "RS"), ("QR", "SP")}, True)
check("4A Q1 sides adjacent to QR are PQ and RS", sorted(["PQ", "RS"]) == sorted(
    [cyc[i] + cyc[i + 1] for i in range(3) if set(cyc[i] + cyc[i + 1]) & set("QR") and cyc[i] + cyc[i + 1] != "QR"]), True)
# Q2: build quad with 95, 68 and the measured fourth
q = quad(95, 68, 121)
check("4A Q2 fourth angle", interior(q, 2), 76)
# Q3
check("4A Q3a sum 370 impossible", 90 * 3 + 100 == 360, False)
t = quad(120, 120, 60, ab=6, ad=2)
check("4A Q3b 120,120,60,60 realised (angle C)", interior(t, 2), 60)
check("4A Q3c four acute angles: max sum < 360", 4 * 89.999 < 360, True)
# Q4
x = search(lambda x: 24 * x == 360)[0]
check("4A Q4", sorted([4 * x, 5 * x, 7 * x, 8 * x]) == [60, 75, 105, 120], True)
# Q5
x = search(lambda x: 2 * x + 3 * x + (2 * x + 20) + (x + 20) == 360)[0]
check("4A Q5 x", x, 40)
q = quad(2 * x, 3 * x, x + 20, ab=3, ad=4.5)
check("4A Q5 C measured", interior(q, 2), 100)
# Q6 dart: P = 48, Q = 22, S = 30 -> reflex R
d = quad(48, 22, 30, ab=6, ad=5)
check("4A Q6 reflex R", interior(d, 2), 260)
# Q7 exterior angles = turning angles
w = quad(70, 95, 85, ab=5, ad=4)   # W, X, Y(110), Z(85)
ext = [180 - interior(w, i) for i in range(4)]
check("4A Q7 Y measured", interior(w, 2), 110)
check("4A Q7 p", ext[0], 110); check("4A Q7 q", ext[1], 85); check("4A Q7 r", ext[2], 70); check("4A Q7 s", ext[3], 95)
check("4A Q7 sum", sum(ext), 360)
for (A, B, D) in [(50, 80, 100), (100, 70, 60), (85, 95, 75)]:
    g = quad(A, B, D)
    check(f"4A Q7(b) exterior sum, quad {A},{B},{D}", sum(180 - a for a in angles(g)), 360)
# Q8: search for quads with two right angles and two acute others
found = [(a, b) for a in range(1, 180) for b in range(1, 180) if a + b == 180 and a < 90 and b < 90]
check("4A Q8 other two sum 180, both acute impossible", found == [], True)

# ================= Exercise 4B =================
r = [0j, 6 + 0j, 6 + 4j, 4j]
check("4B Q1c rectangle 6x4 diagonals not perpendicular", abs(ang(3 + 2j, r[0], r[1]) - 90) > 1, True)
r = [0j, 8 + 0j, 8 + 15j, 15j]       # diagonal 17
O = (r[0] + r[2]) / 2
check("4B Q2 other diagonal", abs(r[1] - r[3]), 17)
check("4B Q2 distance to corners", abs(O - r[3]), 8.5)
# Q3: rectangle with angle KOL = 118: half-diagonals at +-59 deg from horizontal... build it
O = 0j
K, L = E(180 + 31, 5), E(-31, 5)        # angle OKL = 31 by construction guess; verify KOL
M, N = -K, -L
check("4B Q3 KOL", ang(O, K, L), 118)
check("4B Q3 KLMN is a rectangle", abs(ang(L, K, M) - 90) < EPS, True)
check("4B Q3 OKL", ang(K, O, L), 31); check("4B Q3 OLK", ang(L, O, K), 31)
check("4B Q3 LOM", ang(O, L, M), 62); check("4B Q3 OLM", ang(L, O, M), 59)
# Q4
y = search(lambda y: 3 * y - 2 == 2 * y + 5)[0]
check("4B Q4 y", y, 7); check("4B Q4 perimeter", 2 * ((3 * y - 2) + (y + 4)), 60)
# Q5 square with diagonal 10
s = 10 / math.sqrt(2)
P, Q, R, S = 0j, complex(s, 0), complex(s, s), complex(0, s)
T = (P + R) / 2
check("4B Q5 QS", abs(Q - S), 10); check("4B Q5 PT", abs(P - T), 5)
check("4B Q5 PTQ", ang(T, P, Q), 90); check("4B Q5 TPQ", ang(P, T, Q), 45)
# Q6 (revised): angle OAD = 2 * angle OAB: search the rectangle shape
t = [a for a in range(1, 90) if 90 - a == 2 * a][0]
A_, B_ = 0j, complex(16 * math.cos(math.radians(t)), 0)
C_ = E(t, 16)
D_ = complex(0, C_.imag)
O = C_ / 2
check("4B Q6 OAB", ang(A_, O, B_), 30); check("4B Q6 OAD", ang(A_, O, D_), 60)
check("4B Q6 AOD equilateral", abs(abs(A_ - D_) - abs(O - D_)) < EPS and abs(abs(A_ - O) - abs(A_ - D_)) < EPS, True)
check("4B Q6 AD", abs(A_ - D_), 8)
# Q7 square + equilateral triangle inside
A_, B_, C_, D_ = 0j, 1 + 0j, 1 + 1j, 1j
E_ = E(60)
check("4B Q7 ADE", ang(D_, A_, E_), 75); check("4B Q7 EDC", ang(D_, E_, C_), 15)
check("4B Q7 DEC", ang(E_, D_, C_), 150)

# ================= Exercise 4C =================
p = para(57)
check("4C Q1 angles", sorted(round(a, 6) for a in angles(p)) == [57, 57, 123, 123], True)
check("4C Q2 other side", [b for b in range(1, 50) if 2 * (9 + b) == 46][0], 14)
x = search(lambda x: 9 * x == 180)[0]
check("4C Q3", (4 * x, 5 * x) == (80, 100), True)
a = search(lambda a: 5 * a - 28 == 3 * a + 12)[0]
check("4C Q4 a", a, 20); check("4C Q4 angle", 5 * a - 28, 72); check("4C Q4 other", 180 - (5 * a - 28), 108)
x = search(lambda x: x + 4 == 3 * x - 6)[0]
check("4C Q5 x", x, 5); check("4C Q5 AC", 2 * (x + 4), 18); check("4C Q5 BD", 2 * (2 * x - 3), 14)
# Q6 build: A=0, D on 75-deg ray, B on x-axis with angle ADB = 50
A_ = 0j; D_ = E(75, 3)
B_ = meet(D_, (A_ - D_) * cmath.exp(1j * math.radians(50)), A_, 1 + 0j)
check("4C Q6 B on the ray AB", B_.real > 0, True)
C_ = B_ + D_
check("4C Q6 ADB built", ang(D_, A_, B_), 50)
check("4C Q6 ABD", ang(B_, A_, D_), 55); check("4C Q6 DBC", ang(B_, D_, C_), 50)
check("4C Q6 BDC", ang(D_, B_, C_), 55); check("4C Q6 BCD", ang(C_, B_, D_), 75)
check("4C Q6 ABC", ang(B_, A_, C_), 105)
# Q7 bisectors meet
for Adeg in (64, 40, 100):
    A_, B_ = 0j, 6 + 0j
    Bdeg = 180 - Adeg
    P_ = meet(A_, E(Adeg / 2), B_, E(180 - Bdeg / 2))
    check(f"4C Q7 APB (A={Adeg})", ang(P_, A_, B_), 90)
check("4C Q7a PAB, PBA", (64 / 2, (180 - 64) / 2) == (32, 58), True)
# Q8 AB = 2AD, M midpoint
for Adeg in (70, 50, 115):
    A_, B_ = 0j, 6 + 0j
    D_ = E(Adeg, 3); C_ = B_ + D_; M_ = 3 + 0j
    if Adeg == 70:
        check("4C Q8 AMD", ang(M_, A_, D_), 55); check("4C Q8 BMC", ang(M_, B_, C_), 35)
    check(f"4C Q8 DMC (A={Adeg})", ang(M_, D_, C_), 90)

# ================= Exercise 4D =================
check("4D Q1", (4 * 7.5, 46 / 4) == (30, 11.5), True)
rh = rhombus(72)
check("4D Q2 angles", sorted(round(a, 6) for a in angles(rh)) == [72, 72, 108, 108], True)
check("4D Q2 diagonal at 72-corner", ang(rh[0], rh[1], rh[2]), 36)
check("4D Q2 diagonal at 108-corner", ang(rh[1], rh[0], rh[3]), 54)
A_, C_, B_, D_ = -12 + 0j, 12 + 0j, -5j, 5j
check("4D Q3 rhombus built", abs(abs(A_ - B_) - abs(B_ - C_)) < EPS, True)
check("4D Q3 OA", abs(A_), 12); check("4D Q3 OB", abs(B_), 5); check("4D Q3 AOB", ang(0j, A_, B_), 90)
rh = rhombus(56)   # angle OAB = 28 means angle A = 56
A_, B_, C_, D_ = rh
O = (A_ + C_) / 2
check("4D Q4 OAB", ang(A_, O, B_), 28); check("4D Q4 ABO", ang(B_, A_, O), 62)
check("4D Q4 ABC", ang(B_, A_, C_), 124); check("4D Q4 BAD", ang(A_, B_, D_), 56); check("4D Q4 ADC", ang(D_, A_, C_), 124)
rh = rhombus(60)
check("4D Q5a rhombus need not be a square", abs(interior(rh, 0) - 90) > 1, True)
check("4D Q5c diagonals need not be equal", abs(abs(rh[0] - rh[2]) - abs(rh[1] - rh[3])) > 1, True)
x = search(lambda x: 3 * x - 4 == x + 8)[0]
check("4D Q6 x", x, 6); check("4D Q6 perimeter", 4 * (3 * x - 4), 56)
# Q7 search the angle for which short diagonal = side
P_angle = [a for a in range(1, 180) if abs(abs(rhombus(a, 9)[1] - rhombus(a, 9)[3]) - 9) < 1e-9][0]
check("4D Q7 angle P", P_angle, 60); check("4D Q7 QS", abs(rhombus(60, 36 / 4)[1] - rhombus(60, 36 / 4)[3]), 9)
x = search(lambda x: x + 12 == 2 * x - 9)[0]
rh = rhombus(180 - 2 * (x + 12))   # vertex A has the obtuse angle
check("4D Q8 x", x, 21)
check("4D Q8 ABD measured", ang(rh[1], rh[0], rh[3]), 33)
check("4D Q8 ABC", interior(rh, 1), 66); check("4D Q8 BAD", interior(rh, 0), 114)

# ================= Exercise 4E =================
k = kite_axis(80, 115)
check("4E Q1 D", interior(k, 3), 115); check("4E Q1 C", interior(k, 2), 50)
A_, B_ = 0j, 8 + 0j
D_ = E(58, 3)
C_ = meet(B_, E(180 - 81), D_, 1 + 0j)
tz = [A_, B_, C_, D_]
check("4E Q2 D", interior(tz, 3), 122); check("4E Q2 C", interior(tz, 2), 99)
A_, B_ = 0j, 4 + 0j
D_ = E(104, 2); C_ = B_ + E(76, 2)     # isosceles trapezium, longer base on top
tz = [A_, B_, C_, D_]
check("4E Q3 angles", sorted(round(a, 6) for a in angles(tz)) == [76, 76, 104, 104], True)
# Q4 kite with BD = 14 and angle ABO = 35 (A above BD)
B_, D_ = -7 + 0j, 7 + 0j
A_ = complex(0, 7 * math.tan(math.radians(35)))
C_ = complex(0, -10)
O = 0j
check("4E Q4 OD", abs(O - D_), 7); check("4E Q4 AOB", ang(O, A_, B_), 90)
check("4E Q4 BAO", ang(A_, B_, O), 55); check("4E Q4 BAD", ang(A_, B_, D_), 110); check("4E Q4 ADO", ang(D_, A_, O), 35)
bad = [(a, b, c, d) for a in range(1, 180) for b in range(1, 180) for c, d in [(180 - b, 180 - a)]
       if sorted([a, b, c, d]).count(70) >= 3]
check("4E Q5 three 70s impossible", bad == [], True)
x = search(lambda x: (2 * x + 10) + (3 * x - 5) == 180)[0]
A_, B_ = 0j, 7 + 0j
D_ = E(2 * x + 10, 3)
C_ = meet(B_, E(180 - 65), D_, 1 + 0j)
tz = [A_, B_, C_, D_]
check("4E Q6 x", x, 35); check("4E Q6 D", interior(tz, 3), 100); check("4E Q6 C", interior(tz, 2), 115)
# Q7 isosceles trapezium, base angle 70, diagonal AC at 30 to AB: find leg length by bisection
b = 6.0
def tz7(l):
    return [0j, complex(b, 0), complex(b, 0) + E(110, l), E(70, l)]
lo, hi = 0.01, 8.0
for _ in range(200):
    mid = (lo + hi) / 2
    t = tz7(mid)
    if ang(t[0], t[1], t[2]) < 30:
        lo = mid
    else:
        hi = mid
A_, B_, C_, D_ = tz7(lo)
check("4E Q7 CAB built", ang(A_, B_, C_), 30)
check("4E Q7 DAC", ang(A_, D_, C_), 40); check("4E Q7 DCA", ang(C_, D_, A_), 30)
check("4E Q7 ADC", ang(D_, A_, C_), 110); check("4E Q7 ABC", ang(B_, A_, C_), 70); check("4E Q7 BCA", ang(C_, B_, A_), 80)
# Q8 kite: B, D on x-axis, A above, C below
B_, D_ = -1 + 0j, 1 + 0j
A_ = complex(0, math.tan(math.radians(40))); C_ = complex(0, -math.tan(math.radians(25)))
check("4E Q8 A", ang(A_, B_, D_), 100); check("4E Q8 C", ang(C_, B_, D_), 130)
check("4E Q8 B", ang(B_, A_, C_), 65); check("4E Q8 D", ang(D_, A_, C_), 65)

# ================= Exercise 4F =================
sq = [0j, 1 + 0j, 1 + 1j, 1j]
check("4F Q1a square is a kite", abs(abs(sq[0] - sq[1]) - abs(sq[0] - sq[3])) < EPS and abs(abs(sq[2] - sq[1]) - abs(sq[2] - sq[3])) < EPS, True)
k = kite_axis(112, 96)
check("4F Q1c Fig 4.19 kite angle C", interior(k, 2), 56)
par = lambda u, v: abs((u[1] - u[0]).real * (v[1] - v[0]).imag - (u[1] - u[0]).imag * (v[1] - v[0]).real) < 1e-9
check("4F Q1c kite has no parallel sides", par((k[0], k[1]), (k[3], k[2])) or par((k[1], k[2]), (k[0], k[3])), False)
rects = [(w, h) for w in range(1, 20) for h in range(1, 20)
         if abs(ang(complex(w, h) / 2, 0j, complex(w, 0)) - 90) < 1e-9 or abs(ang(complex(w, h) / 2, complex(w, 0), complex(w, h)) - 90) < 1e-9]
check("4F Q1d rectangle with perpendicular diagonals is a square", all(w == h for w, h in rects) and len(rects) > 0, True)
check("4F Q3 diagonal 6x4", round(abs(complex(6, 4)), 1), 7.2)
rh = rhombus(60, 5)
check("4F Q4 BD", abs(rh[1] - rh[3]), 5); check("4F Q4 AC", round(abs(rh[0] - rh[2]), 1), 8.7)
A_, B_ = 0j, 7 + 0j
D_, C_ = E(60, 3), B_ + E(120, 3)
check("4F Q5 DC", abs(C_ - D_), 4); check("4F Q5 DC parallel AB", abs(C_.imag - D_.imag) < EPS, True)
A_, C_, B_, D_ = -4.5 + 0j, 4.5 + 0j, -4.5j, 4.5j
q6 = [A_, B_, C_, D_]
check("4F Q6 square: sides equal", len({round(abs(q6[i] - q6[i - 1]), 9) for i in range(4)}), 1)
check("4F Q6 square: angle 90", interior(q6, 0), 90)
A_, B_, C_, D_ = 0j, 8 + 0j, 8 + 6j, 6j
P_, Q_, R_, S_ = (A_ + B_) / 2, (B_ + C_) / 2, (C_ + D_) / 2, (D_ + A_) / 2
sides = [abs(P_ - Q_), abs(Q_ - R_), abs(R_ - S_), abs(S_ - P_)]
check("4F Q7a all sides equal", max(sides) - min(sides) < EPS, True)
check("4F Q7b PR", abs(P_ - R_), 6); check("4F Q7b QS", abs(Q_ - S_), 8)
check("4F Q7b not a square", abs(ang(P_, Q_, S_) - 90) > 1, True)
check("4F Q7c PQ", sides[0], 5); check("4F Q7c perimeter", sum(sides), 20)
eq = [a for a in range(1, 180) if abs(abs(rhombus(a, 4)[0] - rhombus(a, 4)[2]) - abs(rhombus(a, 4)[1] - rhombus(a, 4)[3])) < 1e-9]
check("4F Q8 four 4 m sides need not be square (70 deg rhombus)", abs(interior(rhombus(70, 4), 0) - 90) > 1, True)
check("4F Q8 equal diagonals only at 90 deg", eq, [90]) if False else check("4F Q8 equal diagonals only at 90", eq == [90], True)

# ================= Worked examples =================
check("c04", interior(quad(85, 110, 72), 2), 93)
x = 360 / 30; check("c05", sorted([5 * x, 6 * x, 7 * x, 12 * x]) == [60, 72, 84, 144], True)
check("c06", interior(quad(40, 25, 30, ab=6, ad=5), 2), 265)
x = search(lambda x: (2 * x + 5) + (3 * x - 10) + (x + 25) + (4 * x + 20) == 360)[0]
check("c07", [2 * x + 5, 3 * x - 10, x + 25, 4 * x + 20] == [69, 86, 57, 148], True)
W_ = 0j; Y_ = E(35, 14); X_ = complex(Y_.real, 0); Z_ = complex(0, Y_.imag); O = Y_ / 2
check("c15 OX", abs(O - X_), 7); check("c15 WOX", ang(O, W_, X_), 110); check("c15 OWZ", ang(W_, O, Z_), 55); check("c15 XOY", ang(O, X_, Y_), 70)
x = search(lambda x: 2 * x + 3 == 4 * x - 5)[0]; check("c16 diagonal", 2 * (2 * x + 3), 22)
A_, B_, C_, D_ = 0j, 1 + 0j, 1 + 1j, 1j
E_ = complex(math.tan(math.radians(25)), 1)
check("c17 AED", ang(E_, A_, D_), 65); check("c17 EAB", ang(A_, E_, B_), 65); check("c17 EAC", ang(A_, E_, C_), 20); check("c17 AEC", ang(E_, A_, C_), 115)
p = para(68); check("c24", round(interior(p, 1), 6), 112)
x = search(lambda x: (3 * x + 10) + (2 * x - 5) == 180)[0]; check("c25", (3 * x + 10, 2 * x - 5) == (115, 65), True)
check("c26", 18 / 2 + 12 / 2 + 10, 25)
P_ = 0j; S_ = E(70, 3); Q_ = meet(S_, (P_ - S_) * cmath.exp(1j * math.radians(62)), P_, 1 + 0j)
check("c27 PQS", ang(Q_, P_, S_), 48); R_ = Q_ + S_
check("c27 PSQ", ang(S_, P_, Q_), 62); check("c27 SQR", ang(Q_, S_, R_), 62); check("c27 QSR", ang(S_, Q_, R_), 48); check("c27 PSR", ang(S_, P_, R_), 110)
rh = rhombus(64); O = (rh[0] + rh[2]) / 2
check("c33 OLK", ang(rh[1], rh[0], O), 58); check("c33 KOL", ang(O, rh[0], rh[1]), 90)
x = search(lambda x: 3 * x + 2 == 5 * x - 14)[0]; rh = rhombus(2 * (3 * x + 2))
check("c34 x", x, 8); check("c34 ABD", ang(rh[1], rh[0], rh[3]), 64)
rh = rhombus(130, 15); O = (rh[0] + rh[2]) / 2   # P has 130, so S (next to P) has 50
check("c35 S", interior(rh, 3), 50); check("c35 PS to SQ", ang(rh[3], rh[0], rh[1]), 25); check("c35 PS to PR", ang(rh[0], rh[3], rh[2]), 65)
k = kite_axis(70, 120)
check("c42 R", interior(k, 2), 50); check("c42 QRP", ang(k[2], k[1], k[0]), 25)
t = quad(62, 75, 118); check("c43 R", interior(t, 2), 105)
check("c44", 180 - 115, 65)
x = search(lambda x: 4 * x + 2 * x + 2 * (3 * x + 12) == 360)[0]
k = kite_axis(4 * x, 3 * x + 12)
check("c45 C", interior(k, 2), 56); check("c45 BCA", ang(k[2], k[1], k[0]), 28)
check("c53 side", round(abs(complex(3, 2.2)), 1), 3.7)
check("c54 AC", round(math.sqrt(16 - 6.25) + math.sqrt(36 - 6.25), 1), 8.6)
check("c58 quick-check", (360 - 265, 180 - 47, 34 / 4, 11 / 2) == (95, 133, 8.5, 5.5), True)

if fails:
    print("\n".join("FAIL " + f for f in fails))
    print(f"{len(fails)} of {n} checks FAILED")
    sys.exit(1)
print(f"All {n} independent re-solve checks passed.")
