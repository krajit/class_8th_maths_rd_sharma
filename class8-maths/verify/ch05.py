"""Verification log for Chapter 5 (Number Play). Every answer written in the chapter is checked here.
Run:  python verify/ch05.py
"""
import itertools
import re
import sys
from fractions import Fraction as Fr
from math import gcd

sys.stdout.reconfigure(encoding="utf-8")
fails, n = [], 0


def ok(cond, label):
    global n
    n += 1
    if not cond:
        fails.append(label)


def ds(x):
    return sum(map(int, str(x)))


def droot(x):
    while x > 9:
        x = ds(x)
    return x


def alt(x):
    """Alternating digit sum, + on the units digit."""
    return sum(int(d) * (1 if i % 2 == 0 else -1) for i, d in enumerate(str(x)[::-1]))


def lcm(a, b):
    return a * b // gcd(a, b)


def even(x):
    return x % 2 == 0


def crypt(expr):
    letters = sorted(set(re.findall(r"[A-Z]", expr)))
    sols = []
    for p in itertools.permutations(range(10), len(letters)):
        m = dict(zip(letters, p))
        e = re.sub(r"[A-Z]", lambda t: str(m[t.group()]), expr)
        if re.search(r"(?<!\d)0\d", e):
            continue
        if eval(e.replace("=", "==")):
            sols.append(e)
    return sols


R = range(-30, 31)   # test range for "always / never" claims

# ---------------- Section A: parity ----------------
ok(even(8) and not even(11) and 11 == 2 * 5 + 1, "c01 8 = 2x4, 11 = 2x5 + 1")
ok(6 + 7 + 8 == 3 * 7 == 21, "c02 6 + 7 + 8 = 3 x 7")
ok(all(sum(range(m - 1, m + 2)) == 3 * m for m in R), "c02 three consecutive = 3m")
ok(7 + 9 == 16 and even(16), "c03 7 + 9 = 16")
ok(all(even((2 * a + 1) + (2 * b + 1)) and not even(2 * a + (2 * b + 1)) and not even((2 * a + 1) * (2 * b + 1))
       for a in R for b in R), "c03 parity rules")
ok(all(even((a + b) - (a - b)) for a in R for b in R), "c03 a + b and a - b differ by 2b")
# c04
ok(even(357 + 129) and 357 + 129 == 486, "c04a even 486")
ok(even(248 * 135), "c04b even")
ok(not even(581 - 236) and 581 - 236 == 345, "c04c odd 345")
ok(not even(77 * 93) and 77 * 93 == 7161, "c04d odd 7161")
ok(not even(6 * 405 + 3) and 6 * 405 + 3 == 2433, "c04e odd 2433")
# c05
ok(all(even(6 * p + 4 * q) for p in R for q in R), "c05a 6p + 4q always even")
ok(all(even(k * k + k) for k in R), "c05b n^2 + n always even")
ok(all(not even(4 * t + 9) for t in R), "c05c 4t + 9 never even")
ok(even(3 * 1 + 3 * 1) and not even(3 * 1 + 3 * 2), "c05d 3a + 3b sometimes: 6 and 9")
ok(3 * 2 + 3 * 1 == 9 and 3 + 3 == 6, "c05d values")
# c06
m = [x for x in range(200) if (x - 1) + x + (x + 1) == 114][0]
ok(m == 38, "c06 three consecutive 37, 38, 39 sum 114")
ok(37 + 38 + 39 == 114 and 3 * 38 == 114 and 114 // 3 == 38, "c06 arithmetic")
ok(all(even(4 * k + 6) for k in R) and not any(4 * k + 6 == 75 for k in range(100)), "c06 four consecutive never 75")
ok(sum(range(1, 11)) == 55 and 1 + 2 + 3 + 4 + 5 + 6 + 7 - 8 - 9 - 10 == 1, "c07 1..10 sum 55; one way to get 1")
ok(all(sum(s * k for s, k in zip(signs, range(2, 11))) + 1 != 0 for signs in itertools.product((1, -1), repeat=9)),
   "c07 brute force: 1 +- 2 ... +- 10 never 0")
ok(min(abs(1 + sum(s * k for s, k in zip(signs, range(2, 11)))) for signs in itertools.product((1, -1), repeat=9)) == 1,
   "c07 smallest size 1")
ok(28 - 27 == 1 and 1 + 2 + 3 + 4 + 5 + 6 + 7 == 28 and 8 + 9 + 10 == 27, "c07 28 - 27")
# Exercise 5A
ok(even(4617 + 2385) and not even(9024 - 3571) and not even(135 * 77) and even(68 * 391), "5A Q1 a-d")
ok(sum(range(1, 14, 2)) == 49 and not even(49), "5A Q1e 1+3+...+13 = 49 odd")
ok(all(even(8 * x + 6 * y) for x in R for y in R), "5A Q3a")
ok(all(not even(2 * p + 5) for p in R), "5A Q3b never")
ok(all(7 * t + t == 8 * t and even(8 * t) for t in R), "5A Q3c")
ok(even(3 * 2 + 2 * 1) and not even(3 * 1 + 2 * 1), "5A Q3d sometimes 8 and 5")
ok(all(even((k + 1) * (k + 2)) for k in R), "5A Q3e")
m = [x for x in range(300) if 3 * x == 141][0]
ok((m - 1, m, m + 1) == (46, 47, 48) and 46 + 47 + 48 == 141, "5A Q4 46 47 48")
x = [k for k in range(100) if 8 * k + 16 == 96][0]
ok(x == 10 and [21, 23, 25, 27] == [2 * x + 1 + 2 * i for i in range(4)] and 21 + 23 + 25 + 27 == 96, "5A Q5 21 23 25 27")
ok(96 - 16 == 80 and 80 // 8 == 10, "5A Q5 algebra")
pay = {2 * a + 4 * b + 10 * c for a in range(30) for b in range(15) for c in range(7)}
ok(55 not in pay and 56 in pay and 5 * 10 + 2 + 4 == 56, "5A Q6 55 no, 56 yes")
ok(1 + 2 - 3 + 4 - 5 - 6 + 7 == 0 and sum(range(1, 8)) == 28, "5A Q7a one way, total 28")
ok(sum(range(1, 9)) == 36 and all(1 + sum(s * k for s, k in zip(sg, range(2, 9))) != 5
                                 for sg in itertools.product((1, -1), repeat=7)), "5A Q7b 1..8 never 5")
ok(all(sum(range(m - 2, m + 3)) == 5 * m for m in R), "5A Q8a five consecutive = 5m")
ok(all((4 * k + 6) % 4 == 2 for k in R), "5A Q8b four consecutive leave remainder 2")
ok(1 + 2 + 3 + 4 == 10 and 10 % 4 == 2, "5A Q8b example 10")

# ---------------- Section B: divisibility properties, remainders ----------------
ok(91 % 7 == 0 and 56 % 7 == 0 and 91 + 56 == 147 and 147 % 7 == 0 and 91 - 56 == 35 and 35 % 7 == 0, "c10/c11 7 | 91, 56")
ok(30 % 6 == 0 and 30 % 10 == 0 and 30 % 60 != 0 and lcm(6, 10) == 30, "c12 30: by 6 and 10 not 60; LCM 30")
ok(all(x % 30 == 0 for x in range(1, 1000) if x % 6 == 0 and x % 10 == 0), "c12 6 and 10 -> 30")
ok(all(x % 45 == 0 for x in range(1, 2000) if x % 5 == 0 and x % 9 == 0), "c12 5 and 9 -> 45")
ok([6 * k + 4 for k in range(5)] == [4, 10, 16, 22, 28] and 22 == 6 * 3 + 4, "c13 6k + 4 list, 22 = 6x3 + 4")
ok(all((6 * k + 4) == 6 * (k + 1) - 2 for k in range(10)), "c13 6k + 4 = 6(k+1) - 2")
ok(16 == 6 * 2 + 4 and 23 == 6 * 3 + 5 and 16 + 23 == 39 and 39 == 6 * 6 + 3 and 4 + 5 == 9 == 6 + 3, "c14 16 + 23 = 39")
ok(all(((6 * a + 4) + (6 * b + 5)) % 6 == 3 for a in range(20) for b in range(20)), "c14 general")
# c15
ok(all((4 * a + 10 * b) % 2 == 0 for a in R for b in R), "c15a always even")
ok((5 + 15) % 10 == 0 and (5 + 10) % 10 != 0, "c15b sometimes 20, 15")
ok(all((3 * k + 1) % 3 != 0 for k in R), "c15c never")
ok(24 % 12 == 0 and 24 % 8 == 0 and 36 % 12 == 0 and 36 % 8 != 0, "c15d sometimes 24, 36")
# c16
ok(853 % 8 == 5 and 1270 % 8 == 6 and 853 == 8 * 106 + 5 and 1270 == 8 * 158 + 6, "c16 remainders 5 and 6")
ok((853 + 1270) % 8 == 3 and 853 + 1270 == 2123 and (5 + 6) % 8 == 3, "c16 sum 2123 rem 3")
ok((1270 - 853) % 8 == 1 and 1270 - 853 == 417 and 417 == 8 * 52 + 1, "c16 difference 417 rem 1")
ok(2123 == 8 * 265 + 3, "c16 2123 = 8 x 265 + 3")
# c17
c = [x for x in range(1, 50) if x % 5 == 2 and x % 7 == 3]
ok(c == [17], "c17 only 17 under 50")
ok([5 * k + 2 for k in range(10)] == [2, 7, 12, 17, 22, 27, 32, 37, 42, 47], "c17 list")
ok([x % 7 for x in [2, 7, 12, 17]] == [2, 0, 5, 3] and 17 + 35 == 52, "c17 checks; next 52")
ok(all(x % 35 == 17 for x in range(1, 500) if x % 5 == 2 and x % 7 == 3), "c17 general 35k + 17")
# Exercise 5B
ok(1339 == 1300 + 39 and 1339 % 13 == 0 and 1339 // 13 == 103 and 1300 // 13 == 100 and 39 // 13 == 3, "5B Q1a")
ok(2100 - 35 == 2065 and 2065 % 7 == 0 and 2065 // 7 == 295, "5B Q1b")
ok(360 % 9 == 0 and (360 * 17) % 9 == 0 and 360 // 9 == 40, "5B Q1c")
ok([7 * k + 5 for k in range(4)] == [5, 12, 19, 26], "5B Q2")
ok((21 - 7) % 14 == 0 and (14 - 7) % 14 != 0, "5B Q3a sometimes: 14 yes, 7 no")
ok((4 + 12) % 4 == 0 and (4 + 6) % 4 != 0, "5B Q3b sometimes 16, 10")
ok(all(x % 5 == 0 for x in range(0, 3000, 15)), "5B Q3c always")
ok(all((2 * k + 1) % 4 != 0 for k in R), "5B Q3d never")
ok(all((4 * k + 2) % 2 == 0 for k in range(100)), "5B Q3e always even")
ok(761 % 6 == 5 and 2390 % 6 == 2 and 1108 % 6 == 4, "5B Q4 remainders 5, 2, 4")
ok(761 + 2390 + 1108 == 4259 and 4259 == 6 * 709 + 5 and (5 + 2 + 4) % 6 == 5 and 6 - 5 == 1, "5B Q4 5 left, 1 more needed")
ok(all(((8 * a + 5) - (8 * b + 5)) % 8 == 0 for a in range(30) for b in range(30)) and 29 % 8 == 5 and 13 % 8 == 5
   and 29 - 13 == 16 == 8 * 2, "5B Q5 true; 29 - 13 = 16")
c = [x for x in range(1, 61) if x % 4 == 1 and x % 5 == 3]
ok(c == [13, 33, 53], "5B Q6 13 33 53")
ok(all(x % 20 == 13 for x in range(1, 1000) if x % 4 == 1 and x % 5 == 3), "5B Q6 20k + 13")
ok([4 * k + 1 for k in range(6)] == [1, 5, 9, 13, 17, 21], "5B Q6 list")
ok(all((4 * a * 6 * b) % 24 == 0 for a in R for b in R), "5B Q7a")
ok((4 + 6) % 10 == 0 and (4 + 12) % 10 != 0, "5B Q7b counterexample 16")
c = [x for x in range(101, 200) if x % 6 == 3 and x % 8 == 3 and x % 10 == 3]
ok(c == [123] and lcm(lcm(6, 8), 10) == 120, "5B Q8 123")

# ---------------- Section C: general form; 2, 4, 5, 8, 10 ----------------
ok(345 == 3 * 100 + 4 * 10 + 5, "c20 345")
ok(7306 == 7 * 1000 + 3 * 100 + 0 * 10 + 6, "5C Q1a")
tests = {46280: [2, 4, 5, 8, 10], 317915: [5], 709136: [2, 4, 8], 25750: [2, 5, 10], 100244: [2, 4]}
for num, want in tests.items():
    ok([d for d in (2, 4, 5, 8, 10) if num % d == 0] == want, f"c23 {num}")
ok(280 % 8 == 0 and 915 % 8 != 0 and 136 % 8 == 0 and 750 % 8 != 0 and 244 % 8 != 0 and 44 % 4 == 0 and 50 % 4 != 0,
   "c23 last digits")
ok([d for d in range(10) if int(f"482{d}4") % 8 == 0] == [2, 6] and 224 == 8 * 28 and 264 == 8 * 33, "c24 d = 2, 6")
ok(48224 % 8 == 0 and 48264 % 8 == 0, "c24 full numbers")
ok(4316 % 8 == 4 and 16 % 8 == 0 and 316 % 8 == 4 and 4316 % 4 == 0 and 4316 // 4 == 1079 and 316 == 8 * 39 + 4, "c25")
ok(4000 % 8 == 0 and 300 % 8 == 4, "c25 300 not multiple of 8")
ok([d for d in (2, 5, 10) if 3450 % d == 0] == [2, 5, 10] and [d for d in (2, 5, 10) if 872915 % d == 0] == [5]
   and [d for d in (2, 5, 10) if 60008 % d == 0] == [2], "5C Q2")
ok(713524 % 4 == 0 and 713524 % 8 != 0 and 524 % 8 == 4, "5C Q3a by 4 only")
ok(903146 % 4 != 0 and 46 % 4 == 2 and 903146 % 8 != 0, "5C Q3b neither")
ok(46280 % 4 == 0 and 46280 % 8 == 0 and 280 == 8 * 35, "5C Q3c both")
ok([d for d in range(10) if int(f"37{d}8") % 4 == 0] == [0, 2, 4, 6, 8], "5C Q4a")
ok([d for d in range(10) if int(f"37{d}8") % 8 == 0] == [2, 6] and 728 == 8 * 91 and 768 == 8 * 96, "5C Q4b")
ok(113416 % 8 == 0 and 113416 // 8 == 14177 and 416 == 8 * 52, "5C Q6 1,13,416 yes")
ok(52750 % 8 == 6 and 750 == 8 * 93 + 6, "5C Q6 52,750 no, 6 left")
ok(602104 % 8 == 0 and 104 == 8 * 13 and 602104 // 8 == 75263, "5C Q6 6,02,104 yes")
ok(10000 == 16 * 625 and 3248 % 16 == 0 and 3248 == 16 * 203 and 563248 % 16 == 0 and 563248 // 16 == 35203, "5C Q7")
ok(max(x for x in range(1000, 10000) if x % 8 == 0 and len(set(str(x))) == 4) == 9872 and 872 == 8 * 109, "5C Q8a 9872")
ok(9876 % 8 == 4 and 9875 % 8 != 0 and 9874 % 8 != 0 and 9873 % 8 != 0, "5C Q8a skipped")

# ---------------- Section D: 9, 3, digital roots ----------------
ok(352 == 3 * 100 + 5 * 10 + 2 and 3 + 5 + 2 == 10 and 352 % 9 == 1 and 352 == 9 * 39 + 1, "c28 352 rem 1")
ok(352 == 3 * 99 + 5 * 9 + 10 and 3 * 99 + 5 * 9 == 342 and 342 == 9 * 38, "c28 split")
ok(all(x % 9 == ds(x) % 9 and x % 3 == ds(x) % 3 for x in range(1, 100000, 7)), "c29 digit-sum rule")
ok(all((droot(x) % 9) == x % 9 for x in range(1, 100000, 13)), "c30 digital root = remainder (9 -> 0)")
ok(ds(407268) == 27 and 407268 % 9 == 0, "c31a")
ok(ds(85412) == 20 and 85412 % 9 == 2 and 85412 % 3 == 2 and 20 % 9 == 2, "c31b")
ok(ds(631302) == 15 and 631302 % 3 == 0 and 631302 % 9 == 6, "c31c")
ok([d for d in range(10) if int(f"52{d}71") % 9 == 0] == [3] and 52371 // 9 == 5819 and 52371 % 9 == 0, "c32 d = 3")
ok([d for d in range(10) if int(f"52{d}71") % 3 == 0] == [0, 3, 6, 9] and 5 + 2 + 7 + 1 == 15, "c32 by 3")
ok(347 * 26 == 9022 and droot(347) == 5 and droot(26) == 8 and droot(5 * 8) == 4 and droot(9022) == 4, "c33 check")
ok(droot(9032) == 5 and 9032 != 9022, "c33 wrong answer caught")
ok(min(x for x in range(1000, 10000) if x % 9 == 0 and len(set(str(x))) == 4) == 1026 and 1026 // 9 == 114, "c34 1026")
ok(1008 % 9 == 0 and 1017 % 9 == 0, "c34 rejected 1008, 1017")
ok(1089 % 9 == 0 and 1089 > 1026, "c34 digit sum 18 gives 1089")
ok(99 + 99 == 198 and 4735 == 4730 + 5 and 7316 == 7300 + 16 and 7300 % 4 == 0 and 45104 == 45000 + 104 and 45000 % 8 == 0, "c21/c22 examples")
# Exercise 5D
ok(ds(5814) == 18 and 5814 % 9 == 0, "5D Q1a")
ok(ds(72031) == 13 and 72031 % 3 != 0, "5D Q1b")
ok(ds(31503) == 12 and 31503 % 3 == 0 and 31503 % 9 != 0, "5D Q1c")
ok(ds(861543) == 27 and 861543 % 9 == 0, "5D Q1d")
ok(6247 % 9 == 1 and ds(6247) == 19 and 50006 % 9 == 2 and ds(50006) == 11 and 999998 % 9 == 8 and ds(999998) == 53,
   "5D Q2")
ok(droot(738465) == 6 and ds(738465) == 33 and droot(99999) == 9 and ds(99999) == 45, "5D Q3")
ok([d for d in range(10) if int(f"2{d}614") % 9 == 0] == [5] and 2 + 6 + 1 + 4 == 13, "5D Q4a")
ok([d for d in range(10) if int(f"47{d}2") % 3 == 0] == [2, 5, 8], "5D Q4b")
ok(all(droot(x + y) == 6 and droot(x * y) == 2 for x in range(1, 400) for y in range(1, 400) if droot(x) == 7 and droot(y) == 8),
   "5D Q5 roots 6 and 2")
ok(droot(16) == 7 and droot(17) == 8 and 16 + 17 == 33 and 16 * 17 == 272 and droot(272) == 2, "5D Q5 example")
ok(538 * 47 == 25286 and droot(538) == 7 and droot(47) == 2 and droot(14) == 5 and droot(25186) == 4
   and droot(25286) == 5, "5D Q6")
ok(all((100 * a + 10 * b + c) - (a + b + c) == 99 * a + 9 * b for a in range(1, 10) for b in range(10) for c in range(10)),
   "5D Q7")
ok(all((int("".join(p)) - x) % 9 == 0 for x in range(10, 3000, 37) for p in itertools.permutations(str(x))), "5D Q8a")
ok([d for d in range(10) if (3 + 5 + 6 + d) % 9 == 0] == [4], "5D Q8b d = 4")

# ---------------- Section E: 11, combining tests ----------------
ok([1, 10, 100, 1000, 10000] == [0 + 1, 11 - 1, 99 + 1, 1001 - 1, 9999 + 1] and 1001 == 11 * 91 and 9999 == 11 * 909,
   "c37 place values")
ok(all(x % 11 == alt(x) % 11 for x in range(1, 200000, 7)), "c38 rule")
ok(alt(52736) == 13 and 52736 % 11 == 2 and 13 == 11 + 2, "c37/fig08 52,736: +5-2+7-3+6 = 13, remainder 2")
ok(all(1000 * a + 100 * b + 10 * c + d == 1001 * a + 99 * b + 11 * c + (-a + b - c + d)
       for a in range(10) for b in range(10) for c in range(10) for d in range(10)), "c38 proof identity")
ok(12 % 3 == 0 and 12 % 12 == 0 and 12 % 36 != 0, "c39 3 and 12 fail on 12")
ok(all(x % 36 == 0 for x in range(1, 5000) if x % 4 == 0 and x % 9 == 0), "c39 4 and 9 work")
ok(alt(729883) == -11 and 729883 % 11 == 0 and 729883 // 11 == 66353, "c40a")
ok(alt(350428) == 12 and 350428 % 11 == 1, "c40b remainder 1")
ok(alt(91817) == 22 and 91817 % 11 == 0 and 91817 // 11 == 8347, "c40c")
ok([d for d in range(10) if int(f"6{d}352") % 11 == 0] == [6] and 66352 == 11 * 6032, "c41 d = 6")
ok(123552 % 8 == 0 and 552 == 8 * 69 and ds(123552) == 18 and 123552 // 72 == 1716, "c42a 72 yes")
ok(361350 % 45 == 0 and ds(361350) == 18 and 361350 % 4 != 0 and 50 % 4 == 2 and 361350 % 36 != 0, "c42b 45 yes, 36 no")
ok(alt(361350) == 0 and 361350 % 66 == 0 and 361350 // 66 == 5475, "c42c 66 yes")
ok([int(f"6{a}4{b}") for a in range(10) for b in range(10) if int(f"6{a}4{b}") % 45 == 0] == [6345, 6840], "c43")
ok(6 + 3 + 4 + 5 == 18 and 6 + 8 + 4 + 0 == 18, "c43 digit sums")
# Exercise 5E
ok(alt(4939) == 11 and 4939 % 11 == 0, "5E Q1a")
ok(alt(82073) == 2 and 82073 % 11 == 2, "5E Q1b")
ok(alt(616374) == -11 and 616374 % 11 == 0, "5E Q1c")
ok(7452 % 6 == 0 and ds(7452) == 18 and 3190 % 6 != 0 and ds(3190) == 13 and 8091 % 6 != 0, "5E Q2")
ok(alt(5206) == 3 and 5206 % 11 == 3 and alt(73415) == 12 and 73415 % 11 == 1, "5E Q3")
ok([d for d in range(10) if int(f"8{d}27") % 11 == 0] == [3] and 8327 == 11 * 757, "5E Q4")
ok([d for d in (15, 18, 24, 40, 45) if 102360 % d == 0] == [15, 24, 40] and ds(102360) == 12 and 360 % 8 == 0
   and 360 == 8 * 45, "5E Q5 1,02,360: 15, 24, 40 yes; 18, 45 no")
ok(all(x % 30 == 0 for x in range(1, 5000) if x % 3 == 0 and x % 10 == 0), "5E Q6 Ritu right")
ok(20 % 4 == 0 and 20 % 10 == 0 and 20 % 40 != 0, "5E Q6 Rahul wrong: 20")
ok([int(f"3{a}86{b}") for a in range(10) for b in range(10) if int(f"3{a}86{b}") % 72 == 0] == [36864]
   and 36864 == 72 * 512 and 864 == 8 * 108 and 860 % 8 == 4 and 868 % 8 == 4, "5E Q7 36864")
ok(all((1001 * a + 110 * b) % 11 == 0 for a in range(1, 10) for b in range(10)) and 3773 == 11 * 343, "5E Q8")

# ---------------- Section F: digits in disguise ----------------
ok(all((10 * a + b) + (10 * b + a) == 11 * (a + b) and (10 * a + b) - (10 * b + a) == 9 * (a - b)
       for a in range(10) for b in range(10)), "c47 2-digit identities")
ok(all((100 * a + 10 * b + c) - (100 * c + 10 * b + a) == 99 * (a - c) for a in range(10) for b in range(10)
       for c in range(10)), "c47 3-digit identity")
ok(74 + 47 == 121 and 74 - 47 == 27 and 121 == 11 * 11 and 27 == 9 * 3, "c46/c47 74 and 47")
c = [10 * a + b for a in range(1, 10) for b in range(1, 10) if (10 * a + b) + (10 * b + a) == 121
     and (10 * a + b) - (10 * b + a) == 27]
ok(c == [74], "c49 74")
ok(732 - 237 == 495 and 495 + 594 == 1089, "c50 1089")
ok(all(((lambda d: d + int(str(d).zfill(3)[::-1]))((100 * a + 10 * b + c) - (100 * c + 10 * b + a))) == 1089
       for a in range(10) for b in range(10) for c in range(10) if a - c >= 2), "c50 always 1089")
ok(all(99 * k + int(str(99 * k).zfill(3)[::-1]) == 1089 for k in range(2, 10)), "c50 99k cases")
ok(crypt("XY + YX = ZXZ") == ["29 + 92 = 121"], "c51 unique")
ok(crypt("AB * AB = CAB") == ["25 * 25 = 625"], "c52 unique")
ok([b for b in range(10) if (b * b) % 10 == b] == [0, 1, 5, 6], "c52 B in 0, 1, 5, 6")
ok(15 * 15 == 225 and 35 * 35 == 1225 and 45 * 45 == 2025 and 16 * 16 == 256 and 26 * 26 == 676 and 36 * 36 == 1296,
   "c52 trials")
# Exercise 5F
ok(64 + 46 == 110 == 11 * 10 and 92 - 29 == 63 == 9 * 7, "5F Q1")
ok(852 - 258 == 594 == 99 * 6, "5F Q2")
c = [10 * a + b for a in range(1, 10) for b in range(1, 10) if (10 * a + b) + (10 * b + a) == 99]
ok(c == [18, 27, 36, 45, 54, 63, 72, 81], "5F Q3 eight numbers")
c = [10 * a + b for a in range(1, 10) for b in range(10) if (10 * a + b) - (10 * b + a) == 63 and a + b == 11]
ok(c == [92], "5F Q4 92")
ok(crypt("TO + TO = OFF") == ["61 + 61 = 122"], "5F Q5a")
ok(crypt("KL + KL + KL = MLL") == ["85 + 85 + 85 = 255"], "5F Q5b")
ok(crypt("AB * 7 = CCB") == ["95 * 7 = 665"], "5F Q6")
ok([b for b in range(10) if (7 * b) % 10 == b] == [0, 5], "5F Q6 units digit")
ok([A for A in range(1, 10) if (7 * A + 3) % 11 == 0] == [9] and [K for K in range(1, 10) for M in range(1, 10) if 30 * K == 100 * M + 40] == [8], "5F Q5b/Q6 reasoning")
ok(89 * 1 == 9 + 10 * 8 and 21 ** 2 == 441 and 31 ** 2 == 961 and 32 ** 2 == 1024, "5F Q8 / c52 reasoning")
c = [100 * a + 10 * b + cc for a in range(1, 10) for b in range(10) for cc in range(1, 10)
     if (100 * a + 10 * b + cc) - (100 * cc + 10 * b + a) == 396 and a + cc == 10 and a + b + cc == 16]
ok(c == [763] and 763 - 367 == 396, "5F Q7 763")
ok(crypt("AA + BB + CC = ABC") == ["11 + 99 + 88 = 198"], "5F Q8")
ok(max(a + b + c for a, b, c in itertools.permutations(range(10), 3)) == 24 and 11 * 24 == 264, "5F Q8 bound: A+B+C <= 24, so ABC <= 264")
ok(11 * 18 == 198, "5F Q8 11 x 18")

# ---------------- Summary quick check ----------------
ok(513276 % 4 == 0 and 76 % 4 == 0, "QC1 yes")
ok(8215 % 9 == 7 and ds(8215) == 16, "QC2 7")
ok(9284 % 11 == 0 and alt(9284) == -11 and 9284 // 11 == 844, "QC3 yes")
ok((357 * 91 + 2) % 2 == 1, "QC4 odd")
ok(83 - 38 == 45 == 9 * 5, "QC5 45")

if fails:
    print("\n".join("FAIL " + f for f in fails))
    print(f"{len(fails)} of {n} checks FAILED")
    sys.exit(1)
print(f"All {n} checks passed.")
