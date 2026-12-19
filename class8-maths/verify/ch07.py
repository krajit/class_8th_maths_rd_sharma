"""Verification log for Chapter 7 (Ratio and Proportion I).
Every number in the chapter is computed exactly with fractions. Run:  python verify/ch07.py
"""
import sys
from fractions import Fraction as F
from math import gcd

sys.stdout.reconfigure(encoding="utf-8")
fails, n = [], 0


def ok(cond, label):
    global n
    n += 1
    if not cond:
        fails.append(label)


def simp(*terms):
    """Simplest whole-number form of a ratio with fraction/decimal terms."""
    fr = [F(t) for t in terms]
    den = 1
    for x in fr:
        den = den * x.denominator // gcd(den, x.denominator)
    ints = [int(x * den) for x in fr]
    g = 0
    for v in ints:
        g = gcd(g, v)
    return tuple(v // g for v in ints)


def prop(a, b, c, d):
    return F(a) * F(d) == F(b) * F(c)


# ---------------- Section A ----------------
ok(simp(40, 30) == (4, 3) == simp(80, 60) and simp(70, 60) == (7, 6), "c01 photo 40x30 -> 80x60 same, 70x60 not")
ok(simp(3, 5) != simp(5, 3), "c02 order matters")
ok(F(1, 2) != F(2, 3) and simp(1 + 1, 2 + 1) == (2, 3), "c03 adding 1 changes 1:2")
ok(simp(15, 10) == (3, 2) and simp(36, 24) == (3, 2) and simp(25, 20) == (5, 4) and simp(F("22.5"), 15) == (3, 2)
   and simp(20, 15) == (4, 3), "c04 photos")
ok(simp(45, 120) == (3, 8) and simp(750, 1200) == (5, 8) and simp(240, 80) == (3, 1), "c05 units")
ok(simp(4, 32) == (1, 8) and simp(12, 40) == (3, 10) and 32 - 4 == 28 and simp(28, 56) == (1, 2) and 28 - 4 == 24, "c06 ages")
# Exercise 7A
ok(simp(35, 100) == (7, 20) and simp(400, 2500) == (4, 25) and simp(18, 24) == (3, 4) and simp(90, 360) == (1, 4), "7A Q1")
ok(16 - 7 - 5 == 4 and simp(7, 5) == (7, 5) and simp(5, 4) == (5, 4) and simp(4, 16) == (1, 4), "7A Q2")
RECTS = {"A": (12, 8), "B": (18, 12), "C": (16, 12), "D": (9, 6), "E": (14, 10)}
ok([k for k, (w, h) in RECTS.items() if k != "A" and simp(w, h) == simp(12, 8)] == ["B", "D"]
   and simp(16, 12) == (4, 3) and simp(14, 10) == (7, 5), "7A Q3 B and D")
ok(prop(4, 6, 6, 9) and not prop(2, 3, 7, 8) and prop(F("0.5"), 2, 1, 4) and not prop(3, 4, 4, 3), "7A Q4")
ok(simp(10, 6) == (5, 3) and simp(14, 10) == (7, 5) and F(14) * F(6, 10) == F("8.4"), "7A Q5")
ok(45 - 27 == 18 and simp(27, 18) == (3, 2) and simp(18, 45) == (2, 5), "7A Q6")
ok(simp(6, 30) == (1, 5) and simp(12, 36) == (1, 3) and 30 - 6 == 24 and simp(24, 48) == (1, 2) and 24 - 6 == 18, "7A Q7")
ok((2 * 4, 7 * 4) == (8, 28) and 8 + 28 == 36 and (12, 42) == (2 * 6, 7 * 6) and 12 + 42 == 54, "7A Q8")

# ---------------- Section B ----------------
ok(gcd(84, 126) == 42 and simp(84, 126) == (2, 3) and simp(F("1.5"), F("2.25")) == (2, 3) and simp(F(2, 3), F(5, 6)) == (4, 5),
   "c09 simplest forms")
ok(6 * 35 == 15 * 14 == 210 and 9 * 21 == 189 and 12 * 15 == 180 and F("2.5") * 16 == 4 * 10 == 40, "c12")
ok(simp(12, 20) == (3, 5) and prop(12, 20, 21, 35) and prop(12, 20, 9, 15) and prop(12, 20, F("4.5"), F("7.5"))
   and prop(12, 20, F("4.8"), 8) and F(5 * 56, 8) == 35, "c13 missing terms")
ok(3 * 500 == 1500 and 4 * 400 == 1600 and F(3, 400) < F(4, 500) and F(3, 4) == F("0.75") and F(4, 5) == F("0.8"), "c14 chai")
# Exercise 7B
ok(simp(96, 144) == (2, 3) and simp(F("1.8"), F("2.4")) == (3, 4) and simp(F(3, 4), F(5, 8)) == (6, 5)
   and simp(F(5, 2), F(10, 3)) == (3, 4), "7B Q1")
ok(prop(5, 9, 35, 63) and not prop(8, 12, 10, 16) and prop(F("1.2"), F("1.8"), 4, 6) and not prop(7, 4, 4, 7)
   and 8 * 16 == 128 and 12 * 10 == 120, "7B Q2")
ok(F(4 * 42, 7) == 24 and F(9 * 51, 27) == 17 and F(18) * F("2.5") / 15 == 3 and F(5 * 6) / F(3, 4) == 40, "7B Q3")
ok(simp(16, 28) == (4, 7) and prop(16, 28, 8, 14) and prop(16, 28, 20, 35) and prop(16, 28, 6, F("10.5"))
   and prop(16, 28, 2, F("3.5")), "7B Q4")
ok(F(4) / F("1.5") < F(6) / 2 and F(6, 2) == 3 and round(F(4) / F("1.5"), 2) == F("2.67"), "7B Q5 lemon")
ok(F(15 * 10, 6) == 25 and prop(6, 15, 10, 25), "7B Q6")
ok(simp(2 * 3 + 5, 3 + 3 * 5) == (11, 18) and simp(3, 3 + 5) == (3, 8), "7B Q7")
ok(10 * 10 == 4 * 25 and prop(4, 10, 10, 25) and F(6 * 6, 4) == 9 and prop(4, 6, 6, 9), "7B Q8")

# ---------------- Section C ----------------
ok(F(296, 8) == 37 and 37 * 13 == 481 == F(296 * 13, 8) and [37 * k for k in (4, 8, 12)] == [148, 296, 444], "c17, c19 notebooks")
ok(3 * 60 == 180 and F(156 * 180, 135) == 208, "c20 train")
ok((F(245, 5), F(104, 2), F(470, 10)) == (49, 52, 47), "c21 atta")
ok(120 / 40 == 3 and 120 / 60 == 2 and 40 * 3 == 60 * 2, "c22 speed-time inverse")
ok(all(F(4 * s, s) == 4 for s in range(1, 20)), "c22 perimeter/side = 4")
# Exercise 7C
ok(F(87, 6) * 10 == 145 and F(87, 6) == F("14.5"), "7C Q1")
ok(F(66, 4) * 10 == 165 and F(99 * 4, 66) == 6, "7C Q2")
ok(F(45) / F("2.5") == 18 and 18 * 8 == 144 and F(270, 18) == 15, "7C Q3")
ok(F(840, 35) == 24 and F("1.5") * 60 == 90 and 24 * 90 == 2160, "7C Q4")
ok((F(65) / F("0.5"), F(120, 1), F(290) / F("2.5")) == (130, 120, 116), "7C Q5")
ok(1 ** 2 == 1 and 2 ** 2 == 4 and F(1, 1) != F(4, 2), "7C Q6 square area not proportional")
ok((300 * F(10, 4), 2 * F(10, 4), 150 * F(10, 4)) == (750, 5, 375), "7C Q7")
ok(F(360, 40) == 9 and F(450, 60) == F("7.5") and F(1980) / (9 + F("7.5")) == 120, "7C Q8 120 min")

# ---------------- Section D ----------------
ok(9500 * F(2, 5) == 3800 and 9500 * F(3, 5) == 5700 and 9500 // 5 == 1900, "c25 9500 in 2:3")
ok(simp(48000, 72000) == (2, 3), "c27 investments")
ok(7200 // 9 == 800 and (4 * 800, 3 * 800, 2 * 800) == (3200, 2400, 1600), "c28 prize")
ok(36 * F(7, 9) == 28 and 36 * F(2, 9) == 8 and F(28 * 3, 7) == 12 and 12 - 8 == 4 and simp(28, 12) == (7, 3), "c29 milk")
ok(175 // 5 == 35 and 35 * 8 == 280 and 175 + 280 == 455 and simp(175, 280) == (5, 8), "c30 walk/bus")
# Exercise 7D
ok(6300 * F(4, 9) == 2800 and 6300 * F(5, 9) == 3500, "7D Q1")
ok(1800 * F(2, 9) == 400 and 1800 * F(7, 9) == 1400, "7D Q2")
ok([96 * F(k, 12) for k in (3, 4, 5)] == [24, 32, 40], "7D Q3")
ok([840 * F(k, 7) for k in (1, 2, 4)] == [120, 240, 480], "7D Q4")
ok(F("6.3") * F(4, 7) == F("3.6") and F("6.3") * F(3, 7) == F("2.7"), "7D Q5")
ok(14 // 2 == 7 and (7 * 7, 5 * 7) == (49, 35) and 49 - 35 == 14 and simp(49, 35) == (7, 5), "7D Q6")
ok(30 * F(3, 5) == 18 and 30 * F(2, 5) == 12 and 2 * 12 == 24 and 24 - 18 == 6 and simp(24, 12) == (2, 1), "7D Q7")
ok([kk for kk in range(1, 50) if 4 * (5 * kk + 6) == 3 * (7 * kk + 6)] == [6] and simp(36, 48) == (3, 4), "7D Q8 30, 42")

# ---------------- Section E ----------------
ok(F(1000, 3600) == F(5, 18), "c34 km/h -> m/s factor")
ok(100 * 100 == 10000 and 10 * 10 == 100 and 100 * 100 == 10000, "c34 area factor / fig06")
C2F = lambda c: F(9, 5) * c + 32
F2C = lambda f: F(5, 9) * (f - 32)
ok(C2F(10) == 50 and C2F(20) == 68 and 68 != 2 * 50, "c34 temperature not proportional")
ok(72 * F(5, 18) == 20 and 30 * F(18, 5) == 108 and 12 * F(18, 5) == F("43.2") and 45 > F("43.2"), "c35 speeds")
ok(F("3.5") * 10000 == 35000 and F("3.5") * F("2.471") == F("8.6485") and 250 * 180 == 45000, "c36 land")
ok(C2F(37) == F("98.6") and F2C(104) == 40 and C2F(-40) == -40, "c37 temperatures")
# fig07 marks
ok([C2F(c) for c in (0, 20, 37, 40, 100)] == [32, 68, F("98.6"), 104, 212], "fig07 marks")
# Exercise 7E
ok(F("3.75") * 1000 == 3750 and F(2400, 1000) == F("2.4") and F(45, 60) == F("0.75") and F("2.5") * 10000 == 25000, "7E Q1")
ok(54 * F(5, 18) == 15 and 25 * F(18, 5) == 90, "7E Q2")
ok(24 * F(18, 5) == F("86.4") and 90 > F("86.4"), "7E Q3")
ok(400 * 275 == 110000 and F(110000, 10000) == 11 and 11 * F("2.471") == F("27.181"), "7E Q4")
ok(C2F(30) == 86 and F2C(212) == 100 and F2C(59) == 15, "7E Q5")
ok(round(F(180) / F("10.764"), 1) == F("16.7") and 12 * 15 == 180, "7E Q6")
ok(F(2) * F("1.5") * F("1.2") == F("3.6") and F("3.6") * 1000 == 3600 and 100 ** 3 == 10 ** 6, "7E Q7")
ok(250 * 160 == 40000 and 40000 // 10000 == 4 and 4 * 120 == 480 and F(480, 50) == F("9.6"), "7E Q8 10 bags")

# ---------------- Section F ----------------
ok(50000 / 100000 == 0.5, "c40 1:50000, 1 cm = 0.5 km")
ok(all((n_ * l) * (n_ * b) == n_ ** 2 * (l * b) for n_ in (2, 5, 100) for l in (1, 3) for b in (2, 7)), "c41 area x n^2")
ok(F("3.5") * 4 == 14 and (F("2.4") + F("2.1")) * 4 == 18 and F("2.4") + F("2.1") > F("3.5"), "c42 map")
ok(30 * 40 == 1200 and F(320, 40) == 8, "c43 model bus 12 m, 8 cm")
ok(46 * 2 == 92 and F(92) / F("11.5") == 8 and 2 * 1280 == 2560 < 8 * 340 == 2720, "c44 paint 8 L, 2 tins")
# Exercise 7F
ok(F("4.5") * 6 == 27 and F(39, 6) == F("6.5"), "7F Q1")
ok(8 * 25000 == 200000 and 200000 // 100000 == 2, "7F Q2 2 km")
ok(6 * 4 + F("4.5") * 4 == 42 and 42 * 850 == 35700, "7F Q3 plan")
ok(50 * 72 == 3600 and F(4320, 72) == 60, "7F Q4 wingspan 36 m, model 60 cm")
ok(F(15, 6) * 4 == 10 and simp(6 * 4, 15 * 10) == (4, 25) and F(15, 6) ** 2 == F(25, 4), "7F Q5")
FARE = lambda d: 30 + 15 * max(F(0), F(d) - F("1.5"))
ok(FARE(3) == F("52.5") and FARE(6) == F("97.5") and 2 * FARE(3) != FARE(6), "7F Q6 fare not proportional")
ok(F(18) / F(5, 4) == F("14.4") and F("14.4") * F(5, 18) == 4 and F(30) / F("14.4") == F(125, 60), "7F Q7 2 h 5 min")
ok(6 * 50000 == 300000 and F(300000, 200000) == F("1.5") and F(6) / F("1.5") == 4, "7F Q8")

# ---------------- Summary ----------------
ok(simp(45, 60) == (3, 4) and prop(4, 10, 6, 15) and F(357, 7) * 3 == 153 and 1200 * F(5, 12) == 500
   and 1200 * F(7, 12) == 700 and 36 * F(5, 18) == 10, "quick check")

# ---------------- Extra checks of numbers added while writing ----------------
ok(prop(2, 70, 6, 210) and 70 * 3 == 210, "c10 onions")
ok(3 * 20 == 60 == 4 * 15, "c11 check")
ok(296 * 13 == 3848 and F(3848, 8) == 481, "c19 rule of three")
ok(156 * 180 == 28080 and F(28080, 135) == 208 and round(F(156 * 3, 135), 1) == F("3.5"), "c20 numbers and wrong answer")
ok(simp(2 + 5, 3 + 5) == (7, 8), "7A Q4b")
ok(gcd(96, 144) == 48 and 5 * 63 == 315 == 9 * 35 and F("1.2") * 6 == F("7.2") == F("1.8") * 4 and 7 * 7 == 49
   and 4 * 4 == 16, "7B Q1a, Q2 working")
ok(4 * 42 == 168 and 9 * 51 == 459 and F("2.5") * 18 == 45 and 5 * 6 == 30 and F(30) * F(4, 3) == 40, "7B Q3 working")
ok(4 * 2 == 8 and F("1.5") * 6 == 9, "7B Q5 cross products")
ok(simp(4, 10) == (2, 5) == simp(10, 25) and simp(4, 6) == (2, 3) == simp(6, 9), "7B Q8 checks")
ok(F(9, 5) * 37 == F("66.6"), "c37 66.6")
ok(F(9, 5) * 30 == 54 and F(5, 9) * 180 == 100 and F(5, 9) * 27 == 15 and F(5, 9) * 72 == 40 and F(9, 5) * -40 == -72, "7E Q5, c37 steps")
ok(100 ** 3 == 1000000 and 1000000 // 1000 == 1000, "7E Q7 1 m3 = 1000 L")
ok(2 * F("52.5") == 105, "7F Q6 105")
ok(18 - 14 == 4, "c42 4 km longer")
ok(8 * 340 - 2 * 1280 == 160, "c44 saving")
ok(1800 // 9 == 200 and F("6.3") / 7 == F("0.9"), "7D Q2, Q5 one part")
ok(200000 // 50000 == 4 and F(6, 4) == F("1.5"), "7F Q8 four times")
ok(round(F("8.6485"), 1) == F("8.6"), "c36 rounding")
ok(10 * 10 * 100 == 10000 and 100 ** 2 == 10000, "c41 example 1 cm2 -> 1 m2")
ok(F(5, 4) == 1 + F(1, 4) and F(18) * F(4, 5) == F("14.4") and F(25, 12) == 2 + F(1, 12) and F(1, 12) * 60 == 5, "7F Q7 steps")
ok(24000 * 2 == 48000 and 24000 * 3 == 72000, "c27 divide by 24,000")
ok(13 * 35 == 455, "c30 13 parts")

if fails:
    print("\n".join("FAIL " + f for f in fails))
    print(f"{len(fails)} of {n} checks FAILED")
    sys.exit(1)
print(f"All {n} checks passed.")
