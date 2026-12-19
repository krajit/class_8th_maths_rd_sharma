"""Verification log for Chapter 9 (The Baudhayana-Pythagoras Theorem).

Every number written in chapters/ch09-pythagoras-theorem.md is checked here with exact integer /
Fraction arithmetic (and math.isqrt for square roots). Run from class8-maths:  python verify/ch09.py
"""
import sys
from fractions import Fraction as F
from math import gcd, isqrt

sys.stdout.reconfigure(encoding="utf-8")
passed = 0


def ok(cond, label):
    global passed
    if not cond:
        raise AssertionError("FAILED: " + label)
    passed += 1


def is_sq(n):
    n = F(n)
    if n < 0:
        return False
    p, q = n.numerator, n.denominator
    return isqrt(p) ** 2 == p and isqrt(q) ** 2 == q


def root(n):
    n = F(n)
    assert is_sq(n), n
    return F(isqrt(n.numerator), isqrt(n.denominator))


def hyp(a, b):
    return root(F(a) ** 2 + F(b) ** 2)


def leg(c, a):
    return root(F(c) ** 2 - F(a) ** 2)


def between(n, lo, hi):
    """lo < sqrt(n) < hi, checked by squaring."""
    return F(lo) ** 2 < F(n) < F(hi) ** 2


def right(a, b, c):
    s = sorted(F(x) for x in (a, b, c))
    return s[0] ** 2 + s[1] ** 2 == s[2] ** 2


S2 = F("1.414")
S3 = F("1.732")

# ---------------- Section A: doubling and halving ----------------
ok((2 * 1) ** 2 == 4, "c01 doubled side gives 4 times area")
ok(4 * F(1, 2) == 2 and 2 * F(1, 2) == 1, "c03 four half-squares vs two half-squares")
ok(60 ** 2 == 3600 == 4 * 900 and 2 * 30 ** 2 == 1800, "c04 rangoli 30 cm")
ok(40 ** 2 // 2 == 800 and between(800, 28, 29) and between(800, F("28.2"), F("28.3")), "c05 handkerchief 40 cm")
ok([9 * 2 ** k for k in range(3)] == [9, 18, 36] and root(36) == 6, "c06 doubling chain 9, 18, 36")
# Exercise 9A
ok((14 ** 2, 2 * 7 ** 2) == (196, 98), "9A Q1")
ok((2 * 50, 50 // 2) == (100, 25), "9A Q2")
ok(1250 // 2 == 625 and root(625) == 25, "9A Q3")
ok(2 * 15 ** 2 == 450 and between(450, 21, 22), "9A Q4")
ok(18 ** 2 // 2 == 162 and 162 // 2 == 81 and root(81) == 9, "9A Q5")
ok(all((2 * s) ** 2 == 4 * s ** 2 for s in range(1, 50)), "9A Q6")
ok([9 * 2 ** k for k in range(5)] == [9, 18, 36, 72, 144] and [k for k in range(5) if is_sq(9 * 2 ** k)] == [0, 2, 4], "9A Q7")
ok(98 * 2 == 196 and root(196) == 14, "9A Q8")

# ---------------- Section B: isosceles right triangle and root 2 ----------------
ok(F("1.4") ** 2 == F("1.96") and F("1.5") ** 2 == F("2.25"), "c10 1.4, 1.5")
ok(F("1.41") ** 2 == F("1.9881") and F("1.42") ** 2 == F("2.0164"), "c10 1.41, 1.42")
ok(F("1.414") ** 2 == F("1.999396") and F("1.415") ** 2 == F("2.002225"), "c10 1.414, 1.415")
ok(all(not is_sq(F(2)) for _ in [0]), "c11 2 is not a square of a fraction")
ok(2 * 7 ** 2 == 98 and F("9.8") ** 2 == F("96.04") and F("9.9") ** 2 == F("98.01") and between(98, F("9.8"), F("9.9")), "c12a")
ok(40 * S2 == F("56.56"), "c12b chessboard")
ok((11 ** 2 * 2) // 2 == 121 and 20 ** 2 // 2 == 200 and 10 * S2 == F("14.14"), "c13")
ok(F("1.7") ** 2 == F("2.89") and F("1.8") ** 2 == F("3.24") and F("1.73") ** 2 == F("2.9929") and F("1.74") ** 2 == F("3.0276"), "c14 root 3")
# Exercise 9B
ok((2 * 10 ** 2, 2 * 13 ** 2) == (200, 338), "9B Q1")
ok(20 * S2 == F("28.28") and F("2.5") * S2 == F("3.535"), "9B Q2")
ok(between(30, 5, 6) and between(75, 8, 9) and between(150, 12, 13), "9B Q3")
ok(2 * 11 ** 2 == 242 and F("15.5") ** 2 == F("240.25") and F("15.6") ** 2 == F("243.36") and between(242, F("15.5"), F("15.6")), "9B Q4")
ok((15 ** 2 * 2) // 2 == 225 and 14 ** 2 // 2 == 98 and 7 * S2 == F("9.898"), "9B Q5")
ok(F("2.23") ** 2 == F("4.9729") and F("2.24") ** 2 == F("5.0176"), "9B Q6")
ok(F("1.415") ** 2 == F("2.002225") and all((d * d) % 10 != 0 for d in range(1, 10)), "9B Q7")
ok((2 ** 2) * 2 == 8 and (3 ** 2) * 2 == 18 and 2 * S2 == F("2.828") and 3 * S2 == F("4.242"), "9B Q8")

# ---------------- Section C: the theorem ----------------
ok(hyp(3, 4) == 5 and (9, 16, 25) == (3 ** 2, 4 ** 2, 5 ** 2), "c17 / fig04")
ok(all((a + b) ** 2 - 4 * F(a * b, 2) == a * a + b * b for a in range(1, 30) for b in range(1, 30)), "c18 rearrangement")
ok(all(4 * F(a * b, 2) + (b - a) ** 2 == a * a + b * b for a in range(1, 30) for b in range(1, 30)), "c19 Bhaskara")
ok(hyp(20, 21) == 29 and 400 + 441 == 841, "c20")
ok(leg(26, 10) == 24 and 676 - 100 == 576, "c21")
ok(4 ** 2 + 6 ** 2 == 52 and F("7.2") ** 2 == F("51.84") and F("7.3") ** 2 == F("53.29") and between(52, F("7.2"), F("7.3")), "c22")
ok(hyp(F("0.9"), F("1.2")) == F("1.5") and F("0.81") + F("1.44") == F("2.25"), "c23")
# Exercise 9C
ok([hyp(9, 12), hyp(16, 30), hyp(20, 48)] == [15, 34, 52], "9C Q1")
ok([leg(25, 15), leg(53, 28), leg(10, 6)] == [20, 45, 8], "9C Q2")
ok(25 + 64 == 89 and between(89, 9, 10) and F("9.4") ** 2 == F("88.36") and F("9.5") ** 2 == F("90.25"), "9C Q3")
ok(hyp(F("1.8"), F("2.4")) == 3 and leg(F("3.9"), F("1.5")) == F("3.6"), "9C Q4")
ok(leg(29, 20) == 21 and F(20 * 21, 2) == 210, "9C Q5")
ok(15 ** 2 - 9 ** 2 == 144 and root(144) == 12 and leg(15, 9) == 12 and all(a * a + 2 * a * a == 3 * a * a for a in range(1, 20)), "9C Q6")
ok(hyp(3, 4) == 5 and 35 // 5 == 7 and (21, 28) == (3 * 7, 4 * 7) and hyp(21, 28) == 35, "9C Q7")
ok(next(x for x in range(1, 100) if 49 + x * x == (x + 1) ** 2) == 24 and right(7, 24, 25), "9C Q8")

# ---------------- Section D: converse and triples ----------------
ok(right(20, 21, 29) and not right(10, 13, 16) and 100 + 169 == 269 and 16 ** 2 == 256, "c29 a, b")
ok(right(F("1.6"), 3, F("3.4")) and F("2.56") + 9 == F("11.56") == F("3.4") ** 2, "c29 c")
ok(right(F("1.2"), F("1.6"), 2) and F("1.44") + F("2.56") == 4 and F("2.1") ** 2 == F("4.41"), "c30 mason")


def gen(m, n):
    return (m * m - n * n, 2 * m * n, m * m + n * n)


ok(all(right(*gen(m, n)) for m in range(2, 20) for n in range(1, m)), "c28 generator works")
ok(all((n - 1) ** 2 + (2 * n - 1) == n * n for n in range(1, 200)), "c28 odd-number identity")
ok(all(right(k * 3, k * 4, k * 5) for k in range(1, 50)), "c28 scaling")
ok([gen(5, 2), gen(7, 2), gen(6, 5)] == [(21, 20, 29), (45, 28, 53), (11, 60, 61)], "c31")
ok(2025 + 784 == 2809 == 53 ** 2 and 121 + 3600 == 3721 == 61 ** 2, "c31 checks")
ok(right(33, 56, 65) and gcd(gcd(33, 56), 65) == 1 and 1089 + 3136 == 4225, "c32 a")
ok(gcd(gcd(24, 45), 51) == 3 and (24 // 3, 45 // 3, 51 // 3) == (8, 15, 17) and right(8, 15, 17), "c32 b")
ok(2 * 85 - 1 == 169 and 84 ** 2 + 13 ** 2 == 85 ** 2 and 7056 + 169 == 7225, "c32 c")
# Exercise 9D
ok([right(14, 48, 50), right(9, 11, 14), right(F("2.5"), 6, F("6.5")), right(6, 7, 10)] == [True, False, True, False], "9D Q1")
ok((196 + 2304, 81 + 121, F("6.25") + 36, 36 + 49) == (2500, 202, F("42.25"), 85), "9D Q1 sums")
ok([(20 * k, 21 * k, 29 * k) for k in (2, 3, 5)] == [(40, 42, 58), (60, 63, 87), (100, 105, 145)] and 1600 + 1764 == 3364 == 58 ** 2, "9D Q2")
ok([gen(3, 2), gen(4, 1), gen(8, 3)] == [(5, 12, 13), (15, 8, 17), (55, 48, 73)] and 3025 + 2304 == 5329 == 73 ** 2, "9D Q3")
ok(right(30, 72, 78) and gcd(gcd(30, 72), 78) == 6 and (5, 12, 13) == (30 // 6, 72 // 6, 78 // 6), "9D Q4a")
ok(right(20, 99, 101) and gcd(gcd(20, 99), 101) == 1 and (2 ** 2 * 5, 3 ** 2 * 11) == (20, 99) and all(101 % k for k in range(2, 101)), "9D Q4b")
ok(right(36, 77, 85) and gcd(gcd(36, 77), 85) == 1 and 1296 + 5929 == 7225, "9D Q4c")
ok(right(45, 108, 117) and gcd(gcd(45, 108), 117) == 9 and (45 // 9, 108 // 9, 117 // 9) == (5, 12, 13), "9D Q4d")
ok(right(45, 60, 75) and 2025 + 3600 == 5625 and not right(45, 60, 76) and 76 ** 2 == 5776, "9D Q5")
ok(2 * 25 - 1 == 49 and 24 ** 2 + 7 ** 2 == 25 ** 2, "9D Q6a")
ok(2 * 113 - 1 == 225 and 112 ** 2 + 15 ** 2 == 113 ** 2 and 225 + 12544 == 12769, "9D Q6b")
ok(sorted((a, b) for a in range(1, 25) for b in range(a, 25) if a * a + b * b == 625) == [(7, 24), (15, 20)], "9D Q7")
ok(all(right(k, (k * k - 1) // 2, (k * k + 1) // 2) for k in range(3, 99, 2)) and ((17 * 17 - 1) // 2, (17 * 17 + 1) // 2) == (144, 145)
   and 289 + 20736 == 21025 == 145 ** 2, "9D Q8")

# ---------------- Section E: applications ----------------
ok(leg(F("6.5"), F("2.5")) == 6 and leg(F("6.5"), F("3.3")) == F("5.6") and 6 - F("5.6") == F("0.4"), "c36 ladder")
ok(F("42.25") - F("6.25") == 36 and F("42.25") - F("10.89") == F("31.36"), "c36 working")
ok(hyp(80, 60) == 100 and round(F(100) / F("2.54"), 1) == F("39.4"), "c37 screen")
x = next(x for x in range(1, 9) if x * x + 9 == (9 - x) ** 2)
ok(x == 4 and right(4, 3, 5) and 9 - 4 == 5, "c38 bamboo")
ok(hyp(8, 15) == 17 and 4 * 17 == 68, "c39a rhombus 16, 30")
ok(10 ** 2 - 5 ** 2 == 75 and F("8.66") ** 2 == F("74.9956") and F("8.67") ** 2 == F("75.1689")
   and 5 * S3 == F("8.66") and F(1, 2) * 10 * F("8.66") == F("43.3"), "c39b equilateral 10")
# Exercise 9E
ok(leg(F("8.5"), 4) == F("7.5"), "9E Q1")
ok(hyp(63, 16) == 65 and 63 + 16 - 65 == 14, "9E Q2")
ok(hyp(15, 8) == 17 and round(F(17) / F("2.54"), 1) == F("6.7"), "9E Q3")
ok(hyp(12, 11 - 6) == 13, "9E Q4")
ok(hyp(5, 12) == 13 and 4 * 13 == 52, "9E Q5")
ok(leg(100, 60) == 80, "9E Q6")
x = next(x for x in range(1, 16) if x * x + 64 == (16 - x) ** 2)
ok(x == 6 and 16 - 6 == 10 and right(6, 8, 10), "9E Q7")
ok(12 ** 2 - 6 ** 2 == 108 and 108 == 36 * 3 and 6 * S3 == F("10.392") and 36 * S3 == F("62.352"), "9E Q8")

# ---------------- Section F: number line, spiral, Fermat ----------------
ok(1 + 1 == 2 and between(2, 1, 2), "c42")
ok(all(F(n) + 1 == F(n + 1) for n in range(1, 30)), "c45 root n and 1 give root (n+1)")
ok(2 ** 2 + 1 == 5 and 3 ** 2 + 2 ** 2 == 13 and 3 ** 2 + 1 == 10 and between(5, 2, 3) and between(13, 3, 4), "c46")
ok(7 + 1 == 8 and 2 * S2 == F("2.828") and 15 + 1 == 16 and root(16) == 4, "c47 spiral")
ok(6 ** 3 + 8 ** 3 == 728 == 9 ** 3 - 1 and 10 ** 3 == 1000, "c48a")
ok(9 ** 3 + 10 ** 3 == 1729 == 12 ** 3 + 1 == 1 ** 3 + 12 ** 3, "c48b")
# Exercise 9F
ok([3 ** 2 + 1, 4 ** 2 + 1, 4 ** 2 + 2 ** 2, 5 ** 2 + 2 ** 2] == [10, 17, 20, 29], "9F Q1")
ok([root(3 + 1), root(8 + 1), root(24 + 1)] == [2, 3, 5], "9F Q2")
ok(2 ** 2 + 2 ** 2 == 8 and between(8, 2, 3) and 2 * S2 == F("2.828"), "9F Q3")
ok(F("5.1") ** 2 == F("26.01") > 26, "9F Q4")
ok([root(5 + 4), root(3 + 6), root(11 + 25)] == [3, 3, 6], "9F Q5")
ok(3 ** 3 + 4 ** 3 + 5 ** 3 == 6 ** 3 == 216 and 27 + 64 + 125 == 216, "9F Q6")
ok(3 ** 2 + 1 ** 2 == 10 and [any(a * a + b * b == n for a in range(4) for b in range(4)) for n in (9, 12, 13)] == [True, False, True]
   and [12 - b * b for b in range(4)] == [12, 11, 8, 3], "9F Q7")
ok(sorted((a, b) for a in range(1, 13) for b in range(a, 13) if a ** 3 + b ** 3 == 1729) == [(1, 12), (9, 10)], "9F Q8")
ok(not any(round(F(a ** 3 + b ** 3) ** F(1, 3)) ** 3 == a ** 3 + b ** 3 for a in range(1, 60) for b in range(1, 60)), "Fermat n=3 small search")

# ---------------- Summary quick check ----------------
ok(hyp(15, 20) == 25, "QC1")
ok(right(11, 60, 61), "QC2")
ok(6 * S2 == F("8.484"), "QC3")
ok(leg(5, F("1.4")) == F("4.8") and F("1.96") + F("23.04") == 25, "QC4")
ok(between(60, 7, 8), "QC5")

# ---------------- extra checks: facts quoted in the text ----------------
ok([d * d % 10 for d in range(1, 10)] == [1, 4, 9, 6, 5, 6, 9, 4, 1] and sorted(set(d * d % 10 for d in range(1, 10))) == [1, 4, 5, 6, 9], "c11, 9B Q7 last digits")
ok((3 * 11, 2 ** 3 * 7, 5 * 13, 2 ** 2 * 7, 3 ** 2 * 5, 2 ** 2 * 3 ** 2, 7 * 11, 5 * 17) == (33, 56, 65, 28, 45, 36, 77, 85)
   and all(53 % k for k in range(2, 53)), "c32, 9D Q4 factorisations")
ok((256 + 900, 400 + 2304, 625 - 225, 2809 - 784, 100 - 36) == (34 ** 2, 52 ** 2, 20 ** 2, 45 ** 2, 8 ** 2), "9C Q1, Q2 working")
ok(F("3.24") + F("5.76") == 9 and F("15.21") - F("2.25") == F("12.96") == F("3.6") ** 2 and 441 + 784 == 1225 == 35 ** 2, "9C Q4, Q7 working")
ok(F("72.25") - 16 == F("56.25") == F("7.5") ** 2 and 3969 + 256 == 4225 and 144 + 25 == 169 and 10000 - 3600 == 6400, "9E working")
ok(F("2.2") ** 2 == F("4.84") and F("2.3") ** 2 == F("5.29") and 18 * 18 == 324 and 324 // 2 == 162, "9B Q6, 9A Q5 working")
ok([k ** 3 for k in range(1, 13)] == [1, 8, 27, 64, 125, 216, 343, 512, 729, 1000, 1331, 1728], "9F Q8 cube list")
ok(round(F("62.352"), 2) == F("62.35") and 225 + 400 == 625 and 25 - F("1.96") == F("23.04"), "9E Q8 rounding, summary")
ok(6400 + 3600 == 10000 and 81 + 144 == 225 and 64 + 225 == 289 and 49 + 576 == 625, "c37, 9C Q1a, c39, 9C Q8")

from collections import Counter
ways = Counter(a ** 3 + b ** 3 for a in range(1, 20) for b in range(a, 20))
ok(min(n for n, w in ways.items() if w >= 2) == 1729 and 1994 - 1637 > 350, "c48 taxicab 1729 smallest, c44 over 350 years")
print(f"All {passed} checks passed.")
