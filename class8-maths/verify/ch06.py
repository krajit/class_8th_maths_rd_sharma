"""Verification log for Chapter 6 (The Distributive Law and Algebraic Identities).
Every expansion is checked by evaluating both sides at a grid of exact rational points (two polynomials
of degree <= 4 that agree on a 7 x 7 grid are identical); every number is computed exactly.
Run:  python verify/ch06.py
"""
import itertools
import sys
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
fails, n = [], 0
PTS = [F(k, 3) for k in range(-9, 10, 3)] + [F(-5, 2), F(7, 4), F(11, 5)]  # 10 distinct values


def ok(cond, label):
    global n
    n += 1
    if not cond:
        fails.append(label)


def same(f, g, nv=1):
    return all(f(*v) == g(*v) for v in itertools.product(PTS, repeat=nv))


# ---------------- Section A ----------------
ok(7 * 13 == 7 * 10 + 7 * 3 == 91, "c01 7 x 13 = 70 + 21")
ok(same(lambda m: 3 * (m + 4), lambda m: 3 * m + 12) and 3 * 6 == 18 == 6 + 12 and 3 * (-1) == -3 == -15 + 12
   and all((3 * v + 12 == 27) == (v == 5) for v in range(-20, 21)), "c02 3(m + 4) = 3m + 12; equation only at m = 5")
ok(same(lambda a, b, c: (a + b) * c, lambda a, b, c: a * c + b * c, 3), "c03 (a + b)c")
ok(same(lambda a, b, c: a * (b - c), lambda a, b, c: a * b - a * c, 3), "c03 a(b - c)")
ok(same(lambda a, b, c: a * b + a * c, lambda a, b, c: a * (b + c), 3) and 17 * 6 + 17 * 4 == 170 == 102 + 68,
   "c03 ab + ac = a(b + c), 17 x 6 + 17 x 4")
ok(same(lambda a, b, m, k: (a + m) * (b + k), lambda a, b, m, k: a * b + a * k + m * b + m * k, 4), "c04 identity")
ok(same(lambda a, b, c, d: (a + b) * (c + d), lambda a, b, c, d: a * c + a * d + b * c + b * d, 4), "c04 (a+b)(c+d)")
ok(same(lambda a, b, c, d: (a - b) * (c - d), lambda a, b, c, d: a * c - a * d - b * c + b * d, 4), "c04 (a-b)(c-d)")
ok(same(lambda x, y: 4 * x * (3 * x - 2 * y + 5), lambda x, y: 12 * x * x - 8 * x * y + 20 * x, 2), "c05a")
ok(same(lambda m, k: F(2, 5) * m * (10 * m - 15 * k + 5), lambda m, k: 4 * m * m - 6 * m * k + 2 * m, 2), "c05b")
ok(same(lambda p: -3 * p ** 2 * (p - 4), lambda p: -3 * p ** 3 + 12 * p ** 2), "c05c")
ok(38 * 53 - 36 * 48 == 286 == 36 * 5 + 2 * 48 + 2 * 5 and 36 * 48 == 1728 and 38 * 53 == 2014, "c06 286")
ok(same(lambda a, b: (a + 3) * (b - 3), lambda a, b: a * b + 3 * b - 3 * a - 9, 2), "c07 identity")
ok(15 * 17 - 12 * 20 == 15 == 3 * 20 - 3 * 12 - 9 and 15 * 17 == 255, "c07 12 x 20 -> 255, +15")
ok(23 * 9 - 20 * 12 == -33 == 3 * 12 - 3 * 20 - 9 and 23 * 9 == 207, "c07 20 x 12 -> 207, -33")
ok(all(((a + 3) * (b - 3) - a * b == 3 * (b - a - 3)) and (((a + 3) * (b - 3) > a * b) == (b - a > 3))
       and (((a + 3) * (b - 3) == a * b) == (b - a == 3)) for a in range(-20, 20) for b in range(-20, 20)),
   "c07 change = 3(b - a - 3): up iff b - a > 3, zero iff b - a = 3")
# Exercise 6A
ok(same(lambda x: 6 * (2 * x + 7), lambda x: 12 * x + 42), "6A Q1a")
ok(same(lambda y: -3 * y * (4 * y - 5), lambda y: -12 * y * y + 15 * y), "6A Q1b")
ok(same(lambda p: (p - 9) * 2 * p, lambda p: 2 * p * p - 18 * p), "6A Q1c")
ok(same(lambda m, k: F(3, 4) * (8 * m - 12 * k + 4), lambda m, k: 6 * m - 9 * k + 3, 2), "6A Q1d")
ok(15 * 99 == 1485 == 1500 - 15 and 46 * 25 + 46 * 75 == 4600 and 37 * 104 == 3848 == 3700 + 148, "6A Q2")
ok(same(lambda x, y: (x + 4) * (y + 6), lambda x, y: x * y + 6 * x + 4 * y + 24, 2), "6A Q3a")
ok(same(lambda a, b: (2 * a - 3) * (b + 5), lambda a, b: 2 * a * b + 10 * a - 3 * b - 15, 2), "6A Q3b")
ok(same(lambda m, k: (m - 7) * (k - 2), lambda m, k: m * k - 2 * m - 7 * k + 14, 2), "6A Q3c")
ok(same(lambda k: (5 - k) * (3 + 2 * k), lambda k: 15 + 7 * k - 2 * k * k), "6A Q3d")
ok(24 * 35 == 840 and 25 * 35 == 875 == 840 + 35 and 24 * 37 == 888 == 840 + 48 and 25 * 36 == 900 == 840 + 24 + 35 + 1,
   "6A Q4")
ok(21 * 14 - 18 * 12 == 78 == 18 * 2 + 3 * 12 + 3 * 2 and 21 * 14 == 294 and 18 * 12 == 216, "6A Q5 78")
ok(same(lambda x: 2 * x * (3 * x * x - x + 4), lambda x: 6 * x ** 3 - 2 * x * x + 8 * x), "6A Q6a")
ok(same(lambda a, b: -a * b * (a - 2 * b + 3), lambda a, b: -a * a * b + 2 * a * b * b - 3 * a * b, 2), "6A Q6b")
ok(same(lambda a, b: (a + 10) * (b + 10) - a * b, lambda a, b: 10 * (a + b) + 100, 2), "6A Q7a")
ok(27 * 34 == 918 and 37 * 44 == 1628 == 918 + 10 * (27 + 34) + 100, "6A Q7b")
ok(same(lambda x: (x + 2) * (x + 3) * (x + 4), lambda x: x ** 3 + 9 * x * x + 26 * x + 24), "6A Q8")
ok(same(lambda x: (x + 2) * (x + 3), lambda x: x * x + 5 * x + 6), "6A Q8 step")
ok(3 * 4 * 5 == 60 == 1 + 9 + 26 + 24, "6A Q8 check x = 1")

# ---------------- Section B ----------------
ok(same(lambda x: 3 * x * x * 4 * x, lambda x: 12 * x ** 3), "6B Q1a")
ok(same(lambda a, b: (-2 * a * b) * (5 * a * a * b), lambda a, b: -10 * a ** 3 * b ** 2, 2), "6B Q1b")
ok(same(lambda p, q: (F(1, 2) * p * p * q) * (6 * p * q ** 3), lambda p, q: 3 * p ** 3 * q ** 4, 2), "6B Q1c")
ok(same(lambda x: (3 * x - 4) * (2 * x + 5), lambda x: 6 * x * x + 7 * x - 20), "c12")
ok((3 - 4) * (2 + 5) == -7 == 6 + 7 - 20, "c12 check x = 1")
ok(same(lambda a, b: (2 * a + b) * (a * a - 3 * a * b + 4 * b * b),
        lambda a, b: 2 * a ** 3 - 5 * a * a * b + 5 * a * b * b + 4 * b ** 3, 2), "c13")
ok((2 + 1) * (1 - 3 + 4) == 6 == 2 - 5 + 5 + 4, "c13 check a = b = 1")
ok(6487 * 11 == 71357 and 726 * 101 == 73326 and 4582 * 99 == 453618 == 458200 - 4582, "c14")
ok(64870 + 6487 == 71357 and 72600 + 726 == 73326, "c14 steps")
ok(63 * 11 == 693 and 528 * 11 == 5808 and 7465 * 11 == 82115, "6B Q2")
ok(same(lambda x: (2 * x + 5) * (3 * x - 1), lambda x: 6 * x * x + 13 * x - 5), "6B Q3a")
ok(same(lambda p, q: (4 * p - 3 * q) * (p + 2 * q), lambda p, q: 4 * p * p + 5 * p * q - 6 * q * q, 2), "6B Q3b")
ok(same(lambda y: (y * y + 2) * (y - 3), lambda y: y ** 3 - 3 * y * y + 2 * y - 6), "6B Q3c")
ok(same(lambda a: (a + 2) * (a * a - 2 * a + 4), lambda a: a ** 3 + 8), "6B Q4a")
ok(same(lambda k: (3 * k - 2) * (k * k + 4 * k - 1), lambda k: 3 * k ** 3 + 10 * k * k - 11 * k + 2), "6B Q4b")
ok(47 * 101 == 4747 and 362 * 101 == 36562 and 58 * 99 == 5742 and 714 * 999 == 713286, "6B Q5")
ok(4563 * 1001 == 4567563 == 4563000 + 4563, "6B Q5e x1001")
ok(all(v * 1001 == v * 1000 + v and str(v * 1001) == str(v) * 2 for v in range(100, 1000)), "c11 abc x 1001 = abcabc")
ok(same(lambda x: (x + 3) * (x - 2) - (x - 1) * (x + 4), lambda x: -2 * x - 2), "6B Q6")
ok(all((100 * a + 10 * b + c) * 11 == 1000 * a + 100 * (a + b) + 10 * (b + c) + c
       for a in range(1, 10) for b in range(10) for c in range(10)), "6B Q7 rule")
ok(857 * 11 == 9427 and (8, 8 + 5, 5 + 7, 7) == (8, 13, 12, 7) and 8000 + 1300 + 120 + 7 == 9427, "6B Q7 857")
ok(same(lambda x: (2 * x - 1) * (x + 3) * (x - 3), lambda x: 2 * x ** 3 - x * x - 18 * x + 9), "6B Q8")

# ---------------- Section C ----------------
ok(same(lambda a, b: (a + b) ** 2, lambda a, b: a * a + 2 * a * b + b * b, 2), "c18 (a+b)^2")
ok(same(lambda a, b: (a - b) ** 2, lambda a, b: a * a - 2 * a * b + b * b, 2), "c18 (a-b)^2")
ok(103 ** 2 == 10609 == 10000 + 600 + 9 and 71 ** 2 == 5041 == 4900 + 140 + 1, "c19 103, 71")
ok(998 ** 2 == 996004 == 1000000 - 4000 + 4 and 49 ** 2 == 2401 == 2500 - 100 + 1, "c19 998, 49")
ok(same(lambda x, y: (4 * x + 3 * y) ** 2, lambda x, y: 16 * x * x + 24 * x * y + 9 * y * y, 2), "c20a")
ok(same(lambda m: (3 * m - F(1, 3)) ** 2, lambda m: 9 * m * m - 2 * m + F(1, 9)), "c20b")
ok(same(lambda s: (s + 4) ** 2 - s * s, lambda s: 8 * s + 16) and 19 ** 2 - 15 ** 2 == 136 == 8 * 15 + 16, "c21 136")
ok(81 - 2 * 14 == 53 and 53 - 2 * 14 == 25 and 7 + 2 == 9 and 7 * 2 == 14 and 7 ** 2 + 2 ** 2 == 53, "c22")
ok(same(lambda y: (y + 8) ** 2, lambda y: y * y + 16 * y + 64), "6C Q1a")
ok(same(lambda k: (k - 10) ** 2, lambda k: k * k - 20 * k + 100), "6C Q1b")
ok(same(lambda a, b: (3 * a + 2 * b) ** 2, lambda a, b: 9 * a * a + 12 * a * b + 4 * b * b, 2), "6C Q1c")
ok(same(lambda x: (5 * x - F(1, 2)) ** 2, lambda x: 25 * x * x - 5 * x + F(1, 4)), "6C Q1d")
ok([102 ** 2, 89 ** 2, 205 ** 2, 999 ** 2] == [10404, 7921, 42025, 998001], "6C Q2")
ok(10000 + 400 + 4 == 10404 and 8100 - 180 + 1 == 7921 and 40000 + 2000 + 25 == 42025 and 1000000 - 2000 + 1 == 998001,
   "6C Q2 steps")
ok(same(lambda p: (p + 6) ** 2 - (p - 6) ** 2, lambda p: 24 * p), "6C Q3a")
ok(same(lambda m: (2 * m + 1) ** 2 + (2 * m - 1) ** 2, lambda m: 8 * m * m + 2), "6C Q3b")
ok(121 - 48 == 73 and 73 - 48 == 25 and 8 + 3 == 11 and 8 * 3 == 24, "6C Q4 73, 25")
ok(same(lambda s: (s + 6) ** 2 - s * s, lambda s: 12 * s + 36) and 26 ** 2 - 20 ** 2 == 276 == 12 * 20 + 36, "6C Q5 276")
ok(same(lambda x: (x + 7) ** 2, lambda x: x * x + 14 * x + 49), "6C Q6a")
ok(same(lambda y: (3 * y - 5) ** 2, lambda y: 9 * y * y - 30 * y + 25), "6C Q6b")
ok(same(lambda a, b: (a + b) ** 2 - (a - b) ** 2, lambda a, b: 4 * a * b, 2), "6C Q7 identity")
ok(4 * 37 * 13 == 1924 == 50 ** 2 - 24 ** 2 and 37 + 13 == 50 and 37 - 13 == 24, "6C Q7 1924")
ok(all((a + 1 / a) ** 2 - 2 == a * a + 1 / (a * a) for a in [F(k, 7) for k in range(1, 30)]) and 5 ** 2 - 2 == 23, "6C Q8 23")

# ---------------- Section D ----------------
ok(same(lambda a, b: (a + b) * (a - b), lambda a, b: a * a - b * b, 2), "c26 (a+b)(a-b)")
ok(same(lambda x, a, b: (x + a) * (x + b), lambda x, a, b: x * x + (a + b) * x + a * b, 3), "c26 (x+a)(x+b)")
ok(47 * 53 == 2491 == 2500 - 9 and 196 * 204 == 39984 == 40000 - 16, "c27 a b")
ok(F(87, 10) * F(93, 10) == F(8091, 100) == 81 - F(9, 100), "c27c 80.91")
ok(83 ** 2 - 17 ** 2 == 6600 == 100 * 66, "c28 6600")
ok(48 ** 2 == 2304 == 50 * 46 + 4 and 93 ** 2 == 8649 == 96 * 90 + 9, "c28 48, 93")
ok(same(lambda y: (y + 7) * (y - 3), lambda y: y * y + 4 * y - 21), "c29a")
ok(same(lambda t: (2 * t - 5) * (2 * t - 1), lambda t: 4 * t * t - 12 * t + 5), "c29b")
ok(104 * 107 == 11128 == 10000 + 11 * 100 + 28, "c30")
ok([61 * 59, 104 * 96, F(15, 2) * F(13, 2), 1003 * 997] == [3599, 9984, F(4875, 100), 999991], "6D Q1")
ok(3600 - 1 == 3599 and 10000 - 16 == 9984 and 49 - F(1, 4) == F(4875, 100) and 1000000 - 9 == 999991, "6D Q1 steps")
ok(76 ** 2 - 24 ** 2 == 5200 and 158 ** 2 - 142 ** 2 == 4800 and F(19, 2) ** 2 - F(1, 2) ** 2 == 90, "6D Q2")
ok(same(lambda a: (a + 9) * (a + 2), lambda a: a * a + 11 * a + 18), "6D Q3a")
ok(same(lambda t: (t - 8) * (t + 3), lambda t: t * t - 5 * t - 24), "6D Q3b")
ok(same(lambda z: (2 * z - 7) * (2 * z - 1), lambda z: 4 * z * z - 16 * z + 7), "6D Q3c")
ok(same(lambda r, s: (6 * r + 5 * s) * (6 * r - 5 * s), lambda r, s: 36 * r * r - 25 * s * s, 2), "6D Q3d")
ok(103 * 106 == 10918 == 10000 + 900 + 18 and 52 * 57 == 2964 == 2500 + 450 + 14, "6D Q4")
ok(15 ** 2 - 13 ** 2 == 56 and 9 ** 2 - 5 ** 2 == 56 and 28 * 2 == 14 * 4 == 56, "6D Q5 two ways")
ok(sorted((a, b) for a in range(1, 60) for b in range(0, a) if a * a - b * b == 56) == [(9, 5), (15, 13)], "6D Q5 all")
ok(25 ** 2 - 7 ** 2 == 576 == 32 * 18, "6D Q6 576")
ok(67 ** 2 == 4489 == 70 * 64 + 9 and 996 ** 2 == 992016 == 1000 * 992 + 16, "6D Q7")
ok(same(lambda x: (x + 1) * (x - 1) * (x * x + 1), lambda x: x ** 4 - 1) and 11 * 9 * 101 == 9999 == 10 ** 4 - 1, "6D Q8")

# ---------------- Section E ----------------
ok(not same(lambda a: (a + 3) ** 2, lambda a: a * a + 9) and (1 + 3) ** 2 == 16 and 1 + 9 == 10, "c35a wrong")
ok(same(lambda x: -4 * (2 * x - 5), lambda x: -8 * x + 20), "c35b correct form")
ok(6 * 1 - 2 * 1 ** 2 == 4 and 6 * 2 - 2 * 4 == 4 and 4 * 2 == 8, "c35c 6t - 2t^2 at t = 1, 2")
ok(same(lambda m: (m + 2) * (m - 7), lambda m: m * m - 5 * m - 14), "c36a correct")
ok(not same(lambda k: (3 * k) ** 2, lambda k: 3 * k * k) and (3 * 2) ** 2 == 36 and 3 * 4 == 12, "c36b wrong")
ok((1 + 1) ** 2 == 4 and 1 + 1 + 1 == 3, "c37a counterexample")
ok((0 - 2) * (0 + 5) == -10 and (1 - 2) * (1 + 5) == -6 == 1 + 3 - 10 and same(lambda x: (x - 2) * (x + 5),
                                                                                 lambda x: x * x + 3 * x - 10), "c37b")
ok(same(lambda x: 4 * (3 * x + 2), lambda x: 12 * x + 8), "6E Q1")
ok(same(lambda y: (y + 5) ** 2, lambda y: y * y + 10 * y + 25), "6E Q2")
ok(same(lambda a: -2 * (a - 6), lambda a: -2 * a + 12), "6E Q3")
ok(3 * 1 + 4 * 1 == 7 and 3 * 2 + 4 * 4 == 22 and 7 * 8 == 56, "6E Q4 test m = 2: 22 vs 56")
ok(same(lambda x: (x - 4) * (x + 3), lambda x: x * x - x - 12), "6E Q5")
ok(same(lambda a: 2 * a * 3 * a * 4, lambda a: 24 * a * a), "6E Q6")
ok(same(lambda p: (2 * p - 3) ** 2, lambda p: 4 * p * p - 12 * p + 9) and (2 * 2 - 3) ** 2 == 1 and 16 - 9 == 7, "6E Q7")
ok(same(lambda k: 3 * (k + 2) - (k - 4), lambda k: 2 * k + 10) and not same(lambda k: 3 * (k + 2) - (k - 4), lambda k: 2 * k + 2)
   and 3 * 2 + 4 == 10 and 2 * 0 + 2 == 2, "6E Q8 minus before a bracket, k = 0: 10 vs 2")

# ---------------- Section F ----------------
ok(41 ** 2 == 1681 == 1600 + 40 + 41 and same(lambda k: (k + 1) ** 2 - k * k, lambda k: 2 * k + 1), "c41")
ok(25 + 11 == 36, "fig gnomon 5 -> 6")
ok(same(lambda k: (k + 2) ** 2 - k * k, lambda k: 4 * k + 4) and same(lambda k: 2 * (k + 2) + 2 * k, lambda k: 4 * k + 4)
   and [4 * k + 4 for k in (1, 2, 3, 10)] == [8, 12, 16, 44], "c42 tiles")
ok(30 * 2 + 20 * 2 - 2 * 2 == 96 == 30 * 20 - 28 * 18 and 28 * 18 == 504, "c43 96")
ok(same(lambda l, b, w: l * w + b * w - w * w, lambda l, b, w: l * b - (l - w) * (b - w), 3), "c43 general")
ok(same(lambda k: (2 * k + 3) ** 2 - (2 * k + 1) ** 2, lambda k: 8 * (k + 1)) and 9 ** 2 - 7 ** 2 == 32, "c44")
ok(same(lambda k: k * (k + 1) * (k + 2) * (k + 3) + 1, lambda k: (k * k + 3 * k + 1) ** 2) and 2 * 3 * 4 * 5 + 1 == 121 == 11 ** 2,
   "c45")
ok(same(lambda k: k * (k + 3), lambda k: k * k + 3 * k) and same(lambda k: (k + 1) * (k + 2), lambda k: k * k + 3 * k + 2), "c45 steps")
ok(same(lambda k: (k + 1) * (k + 2), lambda k: k * k + 3 * k + 2) and [(k + 1) * (k + 2) for k in (1, 2, 3, 10)] == [6, 12, 20, 132],
   "6F Q1")
ok(same(lambda x: x * x - 4 * 9, lambda x: (x - 6) * (x + 6)) and same(lambda x: x * (x - 6) + 6 * (x - 6), lambda x: x * x - 36)
   and 14 ** 2 - 36 == 160, "6F Q2")
ok(same(lambda k: (2 * k + 2) ** 2 - (2 * k) ** 2, lambda k: 4 * (2 * k + 1)) and 10 ** 2 - 8 ** 2 == 36 == 4 * 9, "6F Q3")
ok(same(lambda k: (k + 2) ** 2 - 4, lambda k: k * (k + 4)) and same(lambda k: k * (k + 4), lambda k: k * k + 4 * k), "6F Q4")
ok(all((F((k + 3) ** 2 - 9, k) - 6) == k for k in range(1, 50)) and (100 - 9) // 7 - 6 == 7, "6F Q5")
ok(max(a * (60 - a) for a in range(61)) == 900 and same(lambda d: (30 + d) * (30 - d), lambda d: 900 - d * d), "6F Q6")
ok(same(lambda k: (k * k - 1) ** 2 + (2 * k) ** 2, lambda k: (k * k + 1) ** 2) and 15 ** 2 + 8 ** 2 == 17 ** 2 and 225 + 64 == 289,
   "6F Q7")
ok(same(lambda a: (3 * a + 4) * (2 * a + 1) - a * a, lambda a: 5 * a * a + 11 * a + 4) and 19 * 11 - 25 == 184 == 125 + 55 + 4,
   "6F Q8")

# ---------------- Summary ----------------
ok(same(lambda a: 3 * a * (2 * a - 5), lambda a: 6 * a * a - 15 * a) and 101 ** 2 == 10201 and 38 * 42 == 1596 == 1600 - 4
   and same(lambda x: (x + 5) * (x - 2), lambda x: x * x + 3 * x - 10)
   and same(lambda m: (m - 3) ** 2, lambda m: m * m - 6 * m + 9), "quick check")

# ---------------- Extra checks of numbers added while writing ----------------
ok(4 * 7 == 28 == 24 + 4 and -2 * 6 == -12 == -10 + (-2), "c02 values")
ok((5 + 2) ** 2 == 49 == 25 + 20 + 4 and (5 - 3) ** 2 == 4 and 25 - 9 == 16, "c17, c18 checks")
ok(7 * 10 == 10 * 7 and 10 - 7 == 3 and 20 - 12 > 3 and 12 - 20 < 3, "c07 swap example; 12 x 20 up, 20 x 12 down")
ok(6 * 2 - 2 * 4 == 4 and 4 * 2 == 8, "c35c t = 2")
ok(all((x * x == 3 * x - 2) == (x in (1, 2)) for x in range(-10, 11)) and 9 != 7, "c34 x^2 = 3x - 2 only at 1, 2")
ok(100 + 4 + 7 == 111 and 4 * 7 == 28 < 100 and 104 * 107 == 11128 == 111 * 100 + 28, "c30 111|28")
ok(all((100 + u) * (100 + w) == (100 + u + w) * 100 + u * w for u in range(1, 10) for w in range(1, 10)), "c30 rule")
ok(4 * 4 + 4 * 2 == 4 * 6, "c40 dots")
ok(4 * (3 * 0 + 2) == 8 and 12 * 0 + 2 == 2, "6E Q1 x = 0")
ok((1 + 5) ** 2 == 36 and 1 + 25 == 26, "6E Q2 y = 1")
ok(-2 * (0 - 6) == 12 and -2 * 0 - 12 == -12, "6E Q3 a = 0")
ok((1 - 4) * (1 + 3) == -12 and 1 - 12 == -11, "6E Q5 x = 1")
ok(2 * 2 * 3 * 2 * 4 == 96 and 24 * 2 == 48, "6E Q6 a = 2")
ok(16 - 24 + 9 == 1, "6E Q7 check corrected form")
ok([1 + 3 + 2, 4 + 6 + 2, 9 + 9 + 2] == [2 * 3, 3 * 4, 4 * 5] and 100 + 30 + 2 == 11 * 12, "6F Q1 steps")
ok((14 - 6) * (14 + 6) == 160 and 4 * (2 * 4 + 1) == 36, "6F Q2, Q3 checks")
ok(2 * 3 * 4 * 5 + 1 == (2 * 2 + 3 * 2 + 1) ** 2, "c45 n = 2")
ok(101 ** 2 == 10000 + 200 + 1, "summary Q2 steps")

if fails:
    print("\n".join("FAIL " + f for f in fails))
    print(f"{len(fails)} of {n} checks FAILED")
    sys.exit(1)
print(f"All {n} checks passed.")
