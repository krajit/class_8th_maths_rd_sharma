"""Verification log for Chapter 2: Powers and Exponents.

Every numerical answer in chapters/ch02-powers-and-exponents.md is checked here.
Run from class8-maths:  python verify/ch02.py
Uses only the standard library; Fraction keeps negative powers exact.
"""
from fractions import Fraction as F
from math import log10, floor

checks = 0


def ok(cond, label):
    global checks
    assert cond, "FAILED: " + label
    checks += 1
    print("OK ", label)


def std(x):
    """Standard form (k, n) with 1 <= k < 10, x > 0 (exact for Fractions)."""
    x = F(x)
    n = 0
    while x >= 10:
        x /= 10
        n += 1
    while x < 1:
        x *= 10
        n -= 1
    return x, n


def digits(n):
    return len(str(n))


# ---------------- Section A: notation, growth, counting, negative bases ----------------
ok(2 ** 5 == 32 and 2 * 5 == 10, "c01 2^5 = 32, not 10")
ok(10 ** 4 == 10000, "c01 10^4")
ok([2 ** k for k in range(0, 5)] == [1, 2, 4, 8, 16] and 2 ** 10 == 1024, "c02 doubling 1,2,4,8,16; 2^10 = 1024")
A = lambda n: 100 * n
B = lambda n: 2 ** n
ok([B(n) > A(n) for n in range(1, 11)] == [False] * 9 + [True], "c03/fig02 scheme B first ahead on day 10")
ok((A(7), B(7), A(9), B(9), A(10), B(10)) == (700, 128, 900, 512, 1000, 1024), "c03 day 7, 9, 10 values")
ok((A(15), B(15), A(20), B(20)) == (1500, 32768, 2000, 1048576), "c03/c10 day 15 and 20")
ok(2 ** 3 == 8 and 5 ** 3 == 125 and 3 * 4 == 12, "c04 true/false 3 qs: 8; jersey stripes 5^3 = 125; 3 shirts x 4 caps = 12")
ok((-2) ** 2 == 4 and (-2) ** 3 == -8 and -(2 ** 4) == -16 and (-2) ** 4 == 16, "c05 negative bases")
ok(all(((-1) ** n == 1) == (n % 2 == 0) for n in range(0, 200)), "c06 sign rule")
ok(3 ** 4 == 81 and 5 ** 3 * 7 ** 2 == 6125 and 125 * 49 == 6125 and (-5) ** 3 == -125, "c07")
ok((-3) ** 4 == 81 and -(3 ** 4) == -81 and (-1) ** 2027 == -1 and (-5) ** 2 * (-2) ** 3 == -200, "c08")
ok(2 ** 8 == 256 and 3 ** 4 == 81, "c09 256 quiz answers; 81 rangoli colourings")
ok((A(12), B(12)) == (1200, 4096), "c10 day 12")
# Exercise 2A
ok(7 ** 6 == 7 * 7 * 7 * 7 * 7 * 7 and (-5) ** 4 == 625, "2A-Q1")
ok((2 ** 7, 4 ** 4, (-3) ** 5, -(6 ** 2)) == (128, 256, -243, -36), "2A-Q2")
ok(2 * 3 ** 3 * 5 ** 2 == 1350 and 2 ** 4 * 5 ** 3 == 2000, "2A-Q3 1350 and 2000")
ok(2 ** 5 > 5 ** 2 and 4 ** 5 > 5 ** 4 and 2 ** 10 > 10 ** 3 and (32, 25, 1024, 625, 1024, 1000) == (2 ** 5, 5 ** 2, 4 ** 5, 5 ** 4, 2 ** 10, 10 ** 3), "2A-Q4")
ok(2 ** 7 == 128 and 4 ** 5 == 1024, "2A-Q5")
ok(((-1) ** 99, (-1) ** 100, (-2) ** 6, (-2) ** 7) == (-1, 1, 64, -128), "2A-Q6")
first = next(n for n in range(1, 100) if 2 ** n > 500 * n)
ok(first == 13 and (500 * 12, 2 ** 12, 500 * 13, 2 ** 13) == (6000, 4096, 6500, 8192), "2A-Q7 week 13")
ok(2 ** 11 == 2048 and (-3) ** 3 == -27 and 10 ** 5 == 100000, "2A-Q8 n = 11, 3, 5")

# ---------------- Section B: product, quotient, power-of-power laws ----------------
ok(2 ** 3 * 2 ** 4 == 2 ** 7 == 128, "c13")
ok(5 ** 6 // 5 ** 2 == 5 ** 4 == 625, "c14")
ok((3 ** 2) ** 4 == 3 ** 8 == 6561, "c15")
ok(all(a ** m * a ** n == a ** (m + n) and (a ** m) ** n == a ** (m * n) for a in range(2, 6) for m in range(1, 6) for n in range(1, 6)), "c16 laws")
ok(4 ** 5 * 4 ** 3 == 4 ** 8 and 9 ** 7 // 9 ** 4 == 9 ** 3 == 729 and (2 ** 4) ** 3 == 2 ** 12 == 4096, "c17")
ok(3 ** 5 * 3 ** 4 // 3 ** 6 == 27 and (7 ** 2) ** 3 * 7 ** 4 // 7 ** 8 == 49, "c18")
ok(5 ** 8 * 5 ** 3 == 5 ** 11 and (2 ** 5) ** 3 == 2 ** 15 and 6 ** 9 // 6 ** 7 == 36, "c19 m = 8, 5, 7")
ok(8 ** 5 == 2 ** 15 and 4 ** 7 == 2 ** 14 and 8 ** 5 == 2 * 4 ** 7 and 27 ** 4 == 9 ** 6 == 3 ** 12, "c20")
# Exercise 2B
ok(6 ** 4 * 6 ** 5 == 6 ** 9 and 11 ** 8 // 11 ** 5 == 1331 and (5 ** 3) ** 2 == 15625, "2B-Q1")
ok(2 ** 3 * 2 ** 5 * 2 == 2 ** 9 and 10 ** 12 // 10 ** 7 == 10 ** 5, "2B-Q2")
ok(4 ** 6 * 4 ** 2 // 4 ** 5 == 64, "2B-Q3")
ok(3 ** 6 * 3 ** 4 == 3 ** 10 and (5 ** 2) ** 7 == 5 ** 14 and 2 ** 20 // 2 ** 8 == 2 ** 12, "2B-Q4 m = 6, 7, 8")
ok(16 ** 3 == 2 ** 12 == 4096 and 32 ** 2 == 2 ** 10 == 1024, "2B-Q5")
ok(9 ** 3 * 27 ** 2 // 3 ** 10 == 9 and 9 ** 3 * 27 ** 2 == 3 ** 12, "2B-Q6")
ok(4 ** 10 == 2 ** 20 and 2 ** 30 == 8 ** 10 and 3 ** 20 == 9 ** 10 and 3 ** 20 > 2 ** 30, "2B-Q7")

# ---------------- Section C: power of a product / quotient ----------------
ok((2 * 5) ** 3 == 2 ** 3 * 5 ** 3 == 1000 and 2 ** 6 * 5 ** 6 == 10 ** 6, "c23")
ok(F(2, 3) ** 4 == F(16, 81), "c24")
ok(2 ** 7 * 5 ** 7 == 10 ** 7 and F(3, 4) ** 3 == F(27, 64), "c26")
ok(25 ** 4 * 4 ** 4 == 10 ** 8 and 12 ** 3 // 4 ** 3 == 27, "c27")
ok(F(6 ** 4 * 10 ** 3, 2 ** 7 * 15 ** 3) == 3, "c28")
# Exercise 2C
ok(4 ** 3 * 25 ** 3 == 10 ** 6 and F(5, 2) ** 3 == F(125, 8) and 18 ** 2 // 6 ** 2 == 9, "2C-Q1")
ok(3 ** 5 * 7 ** 5 == 21 ** 5 and 35 ** 6 // 5 ** 6 == 7 ** 6, "2C-Q2")
ok(2 ** 5 * 3 ** 5 // 6 ** 3 == 36, "2C-Q3")
ok(F(2, 3) ** 3 * F(9, 4) ** 2 == F(3, 2) and (8 * 81, 27 * 16) == (648, 432), "2C-Q4")
ok(F(12 ** 4 * 9 ** 3, 6 ** 4 * 27 ** 2) == 16, "2C-Q5")
v = 4 ** 8 * 25 ** 9
ok(v == 25 * 10 ** 16 and str(v) == "25" + "0" * 16, "2C-Q6 16 zeros, 25 in front")
ok(6 ** 10 == 3 * (2 ** 10 * 3 ** 9), "2C-Q7 6^10 is 3 times 2^10 x 3^9")

# ---------------- Section D: zero and negative exponents ----------------
ok([F(3) ** k for k in range(4, -3, -1)] == [81, 27, 9, 3, 1, F(1, 3), F(1, 9)], "c31/fig05 ladder 81..1/9")
ok(all(F(a) ** (-n) == 1 / F(a) ** n for a in range(2, 8) for n in range(1, 6)), "c32/c33 a^-n = 1/a^n")
ok(all(F(a) ** m * F(a) ** n == F(a) ** (m + n) for a in range(2, 6) for m in range(-5, 6) for n in range(-5, 6)), "c33 product law for all integers")
ok(F(4) ** -2 == F(1, 16) and F(-3) ** -3 == F(-1, 27) and 7 ** 0 == 1 and F(2, 5) ** -2 == F(25, 4), "c34")
ok(F(3) ** -4 * F(3) ** 6 == 9 and F(2) ** -3 / F(2) ** -5 == 4 and (F(5) ** -1) ** -2 == 25, "c35")
ok((F(1, 3) + F(1, 6)) ** -1 == 2, "c36 (1/3 + 1/6)^-1 = 2")
ok(F(2) ** -5 == F(1, 32) and F(5) ** 5 * F(5) ** -2 == F(5) ** 3 and F(1, 3) ** -4 == 81, "c37 m = -5, 5, -4")
# Exercise 2D
ok(F(6) ** -2 == F(1, 36) and (-5) ** 0 == 1 and F(1, 4) ** -3 == 64 and F(10) ** -3 == F(1, 1000), "2D-Q1")
ok(F(3, 7) ** -2 == F(49, 9), "2D-Q2c")
ok(F(4) ** -3 * F(4) ** 5 == 16 and F(9) ** 2 / F(9) ** -1 == 729 and (F(2) ** -2) ** 3 == F(1, 64), "2D-Q3")
ok((F(1, 5) + F(1, 20)) ** -1 == 4 and (1 + F(1, 2) + F(1, 4)) * 2 ** 2 == 7, "2D-Q4")
ok(F(3) ** -5 == F(1, 243) and F(4) ** 4 * F(4) ** -6 == F(4) ** -2 and F(2, 3) ** -2 == F(9, 4), "2D-Q5 m = -5, 4, -2")
ok(64 * F(2) ** -3 == 8 and 64 * F(2) ** -7 == F(1, 2), "2D-Q6 medicine: 8 mg after 3 h; 1/2 mg after 7 h")
ok(F(2) ** -3 * 3 ** 2 * F(5) ** -1 / (F(2) ** -5 * 3 ** 3 * F(5) ** -2) == F(20, 3), "2D-Q7 20/3")

# ---------------- Section E: powers of 10, expanded and standard form ----------------
ok(3 * 10 ** 4 + 0 * 10 ** 3 + 5 * 10 ** 2 + 9 * 10 + 2 == 30592, "c40/fig06 30592 expanded")
ok(7 + F(4, 10) + F(0, 100) + F(8, 1000) == F(7408, 1000), "c40/fig06 7.408 expanded")
ok(std(47000000) == (F(47, 10), 7) and std(F(63, 100000)) == (F(63, 10), -4), "c41/c42 4.7x10^7, 6.3x10^-4")
ok(all(10 ** n <= k * 10 ** n < 10 ** (n + 1) for k in (1, 2, 9.99) for n in range(-3, 9)), "c43 comparison property")
ok(std(58000000) == (F(58, 10), 7) and std(304000) == (F(304, 100), 5), "c44 large")
ok(std(F(72, 100000)) == (F(72, 10), -4) and std(F(305, 10000)) == (F(305, 100), -2), "c44 small")
ok(F(206, 100) * 10 ** 6 == 2060000 and F(91, 10) * F(10) ** -5 == F(91, 1000000), "c45")
ok(F(84, 10) * 10 ** 9 > F(97, 10) * 10 ** 8 and F(32, 10) * F(10) ** -4 > 5 * F(10) ** -5, "c46")
ok(2 * 10 ** 3 / (4 * F(10) ** -3) == 5 * 10 ** 5, "c47 mustard seeds 5x10^5")
# Exercise 2E
ok(6 * 10 ** 4 + 3 * 10 ** 2 + 7 == 60307 and 4 + F(9, 100) + F(6, 1000) == F(4096, 1000), "2E-Q1")
ok(std(72000000) == (F(72, 10), 7) and std(1580000) == (F(158, 100), 6), "2E-Q2 a,b")
ok(std(F(91, 10 ** 7)) == (F(91, 10), -6) and std(F(4, 10)) == (4, -1), "2E-Q2 c,d")
ok(F(36, 10) * 10 ** 5 == 360000 and F(1007, 1000) * 10 ** 8 == 100700000 and F(25, 10) * F(10) ** -3 == F(25, 10000), "2E-Q3")
vals = [F(41, 10) * 10 ** 6, F(99, 10) * 10 ** 5, F(12, 10) * 10 ** 7, F(401, 100) * 10 ** 6]
ok(sorted(vals) == [vals[1], vals[3], vals[0], vals[2]], "2E-Q4 order")
ok(F(132, 100) * 10 ** 5 * 8 == F(1056, 1000) * 10 ** 6, "2E-Q5 1.056 x 10^6")
ok(F(10) ** -2 / (8 * F(10) ** -5) == 125, "2E-Q6 125 hairs")
ok(F(24, 10) * 10 ** 5 * 5 * F(10) ** -3 == 1200 and F(63, 10) * 10 ** 8 / (9 * 10 ** 4) == 7000, "2E-Q7")

# ---------------- Section F: large numbers, names, estimation ----------------
ok(10 ** 5 == 100000 and 10 ** 7 == 10000000 and 10 ** 9 // 10 ** 7 == 100 and 10 ** 11 // 10 ** 9 == 100 and 10 ** 13 // 10 ** 12 == 10 and 10 ** 15 // 10 ** 12 == 1000, "c50 lakh/crore/arab/kharab/neel/padma")
ok(10 ** 6 // 10 ** 5 == 10 and 10 ** 7 // 10 ** 6 == 10 and 10 ** 9 // 10 ** 7 == 100, "c51 conversions")
ok(987654321 == 98 * 10 ** 7 + 76 * 10 ** 5 + 54 * 10 ** 3 + 321, "fig07 98,76,54,321 split")
ok(all(digits(n) == std(n)[1] + 1 for n in range(1, 100000, 7)), "c55 digits = exponent + 1")
ok(3 * 10 ** 7 + 40 * 10 ** 5 == 34000000 == F(34, 10) * 10 ** 7 and 34000000 // 10 ** 6 == 34, "c56")
ok(F(25, 10) * 10 ** 9 / 10 ** 7 == 250 and 45 * 10 ** 5 == F(45, 10) * 10 ** 6, "c57")
v = 4 ** 10 * 5 ** 12
ok(v == 256 * 10 ** 12 and digits(v) == 15, "c58 15 digits")
s = 72 * 60 * 24 * 365
ok((72 * 60, 4320 * 24, s) == (4320, 103680, 37843200) and std(s)[1] == 7 and round(s / 10 ** 6) == 38, "c59 heartbeats ~ 3.8 x 10^7 (about 3.8 crore)")
ok(round(8849 / 73) == 121, "c53 Everest about 121 Qutub Minars")
# Exercise 2F
ok(708500000 == 70 * 10 ** 7 + 85 * 10 ** 5 and std(708500000) == (F(7085, 1000), 8), "2F-Q1")
ok(10 ** 7 // 10 ** 6 == 10 and 10 ** 9 // 10 ** 9 == 1 and 10 ** 5 // 10 ** 3 == 100, "2F-Q2")
ok(F(62, 10) * 10 ** 6 / 10 ** 5 == 62 and 350 * 10 ** 7 / 10 ** 9 == F(35, 10), "2F-Q3")
ok(145 * 10 ** 7 == F(145, 100) * 10 ** 9, "2F-Q4")
ok(2 ** 20 == 1048576 and digits(2 ** 20) == 7 and 5 ** 10 * 2 ** 13 == 8 * 10 ** 10 and digits(8 * 10 ** 10) == 11, "2F-Q5")
grains = F(40 * 1000) / F(2, 100) * 365
ok(F(40000) / F(2, 100) == 2 * 10 ** 6 and grains == F(73, 10) * 10 ** 8, "2F-Q6 7.3 x 10^8")
ok(10 * 10 ** 5 * 10 ** 7 == 10 ** 13 and 10 ** 13 // 10 ** 12 == 10, "2F-Q7")
r = F(15, 10) * 10 ** 11 / (F(384, 100) * 10 ** 8)
ok(abs(float(r) - 390.625) < 1e-9 and std(r)[1] == 2, "2F-Q8 Sun about 3.9 x 10^2 times farther than Moon")

# fig08 facts used (approximate values stated as 'about')
facts = {"ant": 5e-3, "student": 1.5, "Qutub Minar": 73, "Everest": 8849, "Earth diameter": 1.27e7,
         "Earth-Moon": 3.84e8, "Earth-Sun": 1.5e11}
ok([floor(log10(v)) for v in facts.values()] == [-3, 0, 1, 3, 7, 8, 11], "fig08 orders of magnitude")

# ---------------- Added in review ----------------
ok(1 ** 50 == 1 and 0 ** 7 == 0, "c01 1^n = 1, 0^n = 0")
ok(3 * 2 * 4 == 24, "c09(c) thalis")
ok((7 ** 10) == (7 ** 5) ** 2 and 5 ** 9 == (5 ** 3) ** 3 and 2 ** 12 == (2 ** 6) ** 2 == (2 ** 4) ** 3, "2B-Q8 squares and cubes")
ok(3 ** 4 == 81 and 3 ** 20 % 10 == 1, "2C-Q8 units digit 1")
ok(9 ** 5 == 3 ** 10, "c15 tip 9^5 = 3^10")
ok(2 ** 3 * F(2) ** -5 == F(1, 4) == F(2) ** -2, "c33 check")
ok(std(238617)[1] == 5 and round(238617 / 10 ** 5, 1) == 2.4, "c41 town about 2.4 x 10^5")

# ---------------- Summary quick-check ----------------
ok(F(5) ** 3 * F(5) ** -5 == F(1, 25), "S-Q1 1/25")
ok(std(F(48, 100000)) == (F(48, 10), -4), "S-Q2 4.8 x 10^-4")
ok(F(3, 4) ** -2 == F(16, 9), "S-Q3 16/9")
ok(5 * 10 ** 7 == 50 * 10 ** 6, "S-Q4 5 crore = 50 million")
ok(2 ** 15 > 3 ** 9 and (2 ** 15, 3 ** 9) == (32768, 19683), "S-Q5")

print(f"\nAll {checks} checks passed.")
