"""Verification log for Chapter 10 (Ratio and Proportion II: maps, pie charts and inverse proportion).

Every number written in chapters/ch10-ratio-and-proportion-2.md is checked here with exact Fraction arithmetic.
Run from class8-maths:  python verify/ch10.py
"""
import sys
from fractions import Fraction as F
from functools import reduce
from math import gcd

sys.stdout.reconfigure(encoding="utf-8")
passed = 0
KM = 100000          # cm in 1 km


def ok(cond, label):
    global passed
    if not cond:
        raise AssertionError("FAILED: " + label)
    passed += 1


def simplest(*t):
    """Simplest whole-number form of a ratio with any (fraction/decimal) terms."""
    t = [F(str(x)) if isinstance(x, (str, float)) else F(x) for x in t]
    den = reduce(lambda a, b: a * b // gcd(a, b), [x.denominator for x in t])
    w = [int(x * den) for x in t]
    g = reduce(gcd, w)
    return tuple(x // g for x in w)


def share(total, *r):
    s = sum(r)
    return tuple(F(total) * x / s for x in r)


def prop(a, b):
    return len(a) == len(b) and len(set(F(x) / F(y) for x, y in zip(a, b))) == 1


def angle(part, whole):
    return F(part) * 360 / F(whole)


def products(xs, ys):
    return [F(str(x)) * F(str(y)) for x, y in zip(xs, ys)]


# ---------------- Section A: recap and ratios with more terms ----------------
ok(5 * 6 == 2 * 15, "c01 tea 5:2 and 15:6")
ok(simplest(6, 4, 2) == (3, 2, 1) and 3 + 2 + 1 == 6, "c02 / fig01")
ok(prop((4, 3, 2), (6, F("4.5"), 3)) and 6 + F("4.5") + 3 == F("13.5") and F(6, 4) == F("1.5"), "c04 laddoo")
ok(simplest(18, 24, 42) == (3, 4, 7) and reduce(gcd, (18, 24, 42)) == 6, "c05a")
ok(not prop((2, 5, 7), (6, 15, 20)) and F(6, 2) == F(15, 5) == 3 and F(20, 7) != 3, "c05b")
ok(simplest("0.5", "1.25", 2) == (2, 5, 8), "c05c")
ok((2 * 4, 3 * 4, 4 * 3, 5 * 3) == (8, 12, 12, 15) and F(600, 15) == 40 and (8 * 40, 12 * 40) == (320, 480), "c06")
# Exercise 10A
ok([simplest(15, 25, 40), simplest("1.2", "0.8", 2), simplest(F(1, 2), F(1, 3), F(1, 4))] == [(3, 5, 8), (3, 2, 5), (6, 4, 3)], "10A Q1")
ok(prop((3, 4, 6), (9, 12, 18)) and not prop((5, 2, 8), (15, 6, 25)), "10A Q2")
ok(F("7.5") / 5 == F("1.5") and (2 * F("1.5"), 3 * F("1.5")) == (3, F("4.5")) and F("7.5") + 3 + F("4.5") == 15, "10A Q3")
ok((3 * 3, 4 * 3, 6 * 2, 5 * 2) == (9, 12, 12, 10) and simplest(9, 12, 10) == (9, 12, 10), "10A Q4")
ok(9 // 3 == 3 and (4 * 3, 3 * 3, 1 * 3) == (12, 9, 3) and 12 + 9 + 3 == 24, "10A Q5")
ok(12 // 4 == 3 and 7 * 3 == 21 and 33 // 3 == 11, "10A Q6")
ok(simplest(F(1, 2), F(1, 3)) == (3, 2) and simplest(F(1, 5), F(1, 4)) == (4, 5) and (3 * 2, 2 * 2, 4, 5) == (6, 4, 4, 5), "10A Q7")
ok(60 // 4 == 15 and (3 * 15, 5 * 15) == (45, 75) and 45 * 10 + 60 * 5 + 75 * 2 == 900, "10A Q8 saplings")

# ---------------- Section B: maps and the representative fraction ----------------
ok(F(5000000, KM) == 50, "c09 1:50,00,000")
ok(F(2000000, KM) == 20 and [F(x) * 20 for x in ("3.5", "4.2", "6")] == [70, 84, 120] and 70 + 84 - 120 == 34, "c11 / fig02")
ok(F("3.5") + F("4.2") > 6 and F("3.5") + 6 > F("4.2"), "fig02 triangle exists")
ok(F(10, F("2.5")) * KM == 400000 and F(250000, KM) == F("2.5"), "c12")
ok(F(360 * KM, 4000000) == 9 and F(360 * KM, 12000000) == 3, "c13")
# Exercise 10B
ok([F(500000, KM), F(2500000, KM), F(75000, KM)] == [5, 25, F(3, 4)] and F(3, 4) * 1000 == 750, "10B Q1")
ok(F("4.5") * F(3000000, KM) == 135, "10B Q2")
ok(F(210 * KM, 3500000) == 6, "10B Q3")
ok(F(12 * KM, 3) == 400000, "10B Q4")
ok(F(120 * 100, 2000) == 6 and F(80 * 100, 2000) == 4 and 6 * 4 == 24 and 120 * 80 == 9600
   and 24 * 2000 ** 2 == 9600 * 100 ** 2 and 9600 * 100 ** 2 == 96000000 and 96000000 // 24 == 4000000 == 2000 ** 2, "10B Q5")
ok(F(180 * KM, F("7.2")) == 2500000, "10B Q6")
ok(F(8 * 1500000, 4000000) == 3, "10B Q7")
ok(F(F("2.4") * KM, 6) == 40000 and 2 * 40000 // 100 == 800 and F("1.5") * 40000 / 100 == 600 and 800 * 600 == 480000, "10B Q8")

# ---------------- Section C: dividing in a ratio with more terms ----------------
ok(share(24, 5, 4, 3) == (10, 8, 6) and F(24, 12) == 2, "c18 / fig03")
ok(share(180, 2, 3, 4) == (40, 60, 80), "c19 / fig04 triangle")
ok(share(360, 3, 4, 5, 6) == (60, 80, 100, 120), "c19 quadrilateral")
ok(2 * 5 + 3 * 2 + 5 * 1 == 21 and 210 // 21 == 10 and (20, 30, 50) == (2 * 10, 3 * 10, 5 * 10)
   and 20 * 5 + 30 * 2 + 50 == 210, "c20 coins")
ok(share(90, 5, 12, 13) == (15, 36, 39) and 15 ** 2 + 36 ** 2 == 39 ** 2 and 225 + 1296 == 1521, "c21")
# Exercise 10C
ok(share(3600, 2, 3, 7) == (600, 900, 2100), "10C Q1")
ok(share(180, 1, 2, 3) == (30, 60, 90), "10C Q2")
ok(share(540, 4, 5, 3, 6) == (120, 150, 90, 180), "10C Q3")
ok(share(360, 2, 3, 3, 4) == (60, 90, 90, 120), "10C Q4")
ok(share(112, 7, 24, 25) == (14, 48, 50) and 14 ** 2 + 48 ** 2 == 50 ** 2 and 196 + 2304 == 2500 and 2 + 3 < 6, "10C Q5")
ok(share(2000, 4, 3, 1) == (1000, 750, 250), "10C Q6")
ok(1 * 10 + 2 * 5 + 5 * 2 == 30 and 300 // 30 == 10 and 10 * 10 + 20 * 5 + 50 * 2 == 300, "10C Q7")
ok(simplest(12000, 18000, 30000) == (2, 3, 5) and share(8500, 2, 3, 5) == (1700, 2550, 4250), "10C Q8")

# ---------------- Section D: pie charts ----------------
bud = [12000, 9000, 6000, 3000, 6000]
ok(sum(bud) == 36000 and [angle(x, 36000) for x in bud] == [120, 90, 60, 30, 60], "c26 / fig05 budget")
sp = [40, 25, 20, 15]
ok(sum(sp) == 100 and [F(36, 10) * p for p in sp] == [144, 90, 72, 54] and 144 + 90 + 72 + 54 == 360, "c27 / fig06 sports")
tr = {"walk": 99, "bus": 135, "cycle": 81, "car": 45}
ok(sum(tr.values()) == 360 and 135 == 15 * 9 and 90 // 15 == 6 and 360 // 9 * 6 == 240 and [99 // 9 * 6, 81 // 9 * 6, 45 // 9 * 6] == [66, 54, 30] and F(90 * 360, 135) == 240 and [F(a, 360) * 240 for a in tr.values()] == [66, 90, 54, 30]
   and F(45, 360) == F(1, 8), "c28 / fig07 transport")
# Exercise 10D
ok([angle(25, 100), F(36, 10) * 15, angle(7, 36)] == [90, 54, 70], "10D Q1")
fr = [300, 180, 120, 120]
ok(sum(fr) == 720 and [angle(x, 720) for x in fr] == [150, 90, 60, 60], "10D Q2")
day = [8, 7, 3, 2, 4]
ok(sum(day) == 24 and [angle(x, 24) for x in day] == [120, 105, 45, 30, 60], "10D Q3")
el = [45, 20, 15, F("12.5"), F("7.5")]
ok(sum(el) == 100 and [F(36, 10) * p for p in el] == [162, 72, 54, 45, 27], "10D Q4")
ok(F(84, 360) * 600 == 140 and angle(150, 600) == 90, "10D Q5")
ok(120 + 95 + 80 + 75 == 370, "10D Q6")
ok(F(105, 360) * 48000 == 14000 and angle(16000, 48000) == 120 and F(360 - 105 - 120, 3) == 45
   and F(45, 360) * 48000 == 6000 and 14000 + 16000 + 3 * 6000 == 48000, "10D Q7")
ok(360 - 160 == 200 and F(8, 40) == F(1, 5) and 360 * F(1, 5) == 72 and 160 * F(1, 5) == 32 and 200 * F(1, 5) == 40, "10D Q8")

# ---------------- Section E: inverse proportion ----------------
sp_ = [20, 30, 40, 60, 80]
tm = [6, 4, 3, 2, F("1.5")]
ok(set(products(sp_, tm)) == {120}, "c31 / fig08 / fig09 table")
ok(F(20, 40) == F(3, 6), "c32 x1/x2 = y2/y1 example")
ok(set(products([2, 4, 8, 16], [40, 20, 10, 5])) == {80}, "c33a inverse")
ok(products([5, 10, 15], [30, 15, 12]) == [150, 150, 180] and not prop((5, 10, 15), (30, 15, 12)), "c33b neither")
ok(prop((4, 6, 10), (10, 15, 25)) and F(10, 4) == F("2.5"), "c33c direct")
ok(F(12 * 15, 9) == 20, "c34 masons")
ok(72 * 5 == 360 and F(360, 90) == 4 and F(360, F("4.5")) == 80, "c35 train")
ok((25 - 5) * 120 == 2400 and F(2400, 120 - 40) == 30, "c36 hostel")
# Exercise 10E
ok(set(products([6, 9, 12, 18], [24, 16, 12, 8])) == {144}, "10E Q1a")
ok(products([5, 10, 20], [8, 4, 1]) == [40, 40, 20], "10E Q1b")
ok(set(products(["1.5", 3, "7.5"], [10, 5, 2])) == {15}, "10E Q1c")
ok(8 * 15 == 120 and (F(120, 10), F(120, 6), F(120, 40)) == (12, 20, 3), "10E Q2")
ok(F(16 * 21, 24) == 14, "10E Q3")
ok(F(45 * 8, 45 - 15) == 12, "10E Q4")
ok(18 * 24 == 432 and F(432, 27) == 16, "10E Q5")
ok(12 * F(7, 3) == 28 and F(28, 14) == 2, "10E Q6 cyclist")
ok((36 - 6) * 500 == 15000 and F(15000, 600) == 25, "10E Q7")
ok(15 * 8 * 12 == 1440 and F(1440, 20 * 9) == 8, "10E Q8")

# ---------------- Section F: working together, pipes, direct or inverse ----------------
ok(F(1, 6) + F(1, 12) == F(1, 4) and F(6 * 12, 6 + 12) == 4, "c39 / c41 / fig10 tailors")
ok(all(F(1, a) + F(1, b) == F(a + b, a * b) for a in range(1, 30) for b in range(1, 30)), "c40 formula")
ok(F(1, 4) - F(1, 12) == F(1, 6) and F(1, 4) + F(1, 6) - F(1, 12) == F(1, 3), "c42 pipes")
ok(F(1800, 6 * 50) == 6 and F(3000, 10 * 6) == 50, "c43 printers")
# Exercise 10F
ok(1 / (F(1, 10) + F(1, 15)) == 6, "10F Q1")
ok(1 / (F(1, 5) + F(1, 20)) == 4, "10F Q3")
ok(1 / (F(1, 3) - F(1, 9)) == F(9, 2), "10F Q4")
ok(1 / (F(1, 4) - F(1, 6)) == 12, "10F Q5")
ok(F(1200, 4 * 3) == 100 and F(2000, 2 * 100) == 10, "10F Q6")
r_all = F(1, 12) + F(1, 15) + F(1, 20)
ok(r_all == F(1, 5) and 1 - 2 * r_all == F(3, 5) and F(1, 12) + F(1, 15) == F(3, 20)
   and F(3, 5) / F(3, 20) == 4 and 2 + 4 == 6, "10F Q7")
ok(F(1, 8) + F(1, 12) == F(5, 24) and F(5, 24) - F(1, 6) == F(1, 24), "10F Q8")

# ---------------- Summary quick check ----------------
ok(simplest(24, 36, 60) == (2, 3, 5), "QC1")
ok(F(800000, KM) == 8 and F("3.5") * 8 == 28, "QC2")
ok(share(180, 4, 5, 9) == (40, 50, 90), "QC3")
ok(F(36, 10) * 30 == 108 and F(30, 100) * 900 == 270, "QC4")
ok(F(8 * 9, 12) == 6, "QC5")

# ---------------- extra checks: working shown in the text ----------------
ok(1 / (F(1, 4) + F(1, 12)) == 3 and F(4 * 12, 4 + 12) == 3, "c41 Meera 4 h and 12 h")
ok([F(30, 5), F(15, 10), F(12, 15)] == [6, F("1.5"), F("0.8")], "c33b quotients")
ok(F(1800, 6) == 300 and F(300, 50) == 6 and 10 * 6 == 60 and F(3000, 60) == 50 and F(3000, 1800) == F(10, 6) == F(5, 3), "c43 steps")
ok(F(90, 135) == F(2, 3) and F(360, 720) == F(1, 2) and F(360, 24) == 15 and F(1000, 36000) * 360 == 10, "c26, c28, 10D working")
ok(120 * 100 // 2000 == 6 and 8000 // 2000 == 4 and F(12, 3) == 4 and 3600 // 12 == 300 and 540 // 18 == 30, "10B, 10C working")
ok(F(1, 10) + F(1, 15) == F(5, 30) and F(150, 25) == 6 and F(1, 5) + F(1, 20) == F(5, 20) and F(1, 3) - F(1, 9) == F(2, 9), "10F working")

print(f"All {passed} checks passed.")
