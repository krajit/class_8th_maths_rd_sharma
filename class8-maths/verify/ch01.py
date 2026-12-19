"""Verification log for Chapter 1: Squares and Cubes (revision 2).

Every numerical answer that appears in chapters/ch01-squares-and-cubes.md is
checked here. Run:  python verify/ch01.py   (prints OK lines; any failure raises).
Uses only the standard library (math, fractions).
"""
from math import isqrt, gcd
from fractions import Fraction

checks = 0


def ok(cond, label):
    global checks
    assert cond, "FAILED: " + label
    checks += 1
    print("OK ", label)


def is_square(n):
    return n >= 0 and isqrt(n) ** 2 == n


def icbrt(n):
    r = round(n ** (1 / 3))
    for c in (r - 1, r, r + 1):
        if c ** 3 == n:
            return c
    return None


def is_cube(n):
    return icbrt(n) is not None


def factorise(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def smallest_square_multiplier(n):
    m = 1
    for p, e in factorise(n).items():
        if e % 2:
            m *= p
    return m


def smallest_cube_multiplier(n):
    m = 1
    for p, e in factorise(n).items():
        m *= p ** ((3 - e % 3) % 3)
    return m


def brute_min_multiplier(n, test):
    k = 1
    while not test(n * k):
        k += 1
    return k


def brute_min_divisor(n, test):
    for k in range(1, n + 1):
        if n % k == 0 and test(n // k):
            return k


def odd_sum(a, b):
    return sum(range(a, b + 1, 2))



def sub_chain(n):
    out, k = [], 1
    while n >= k:
        n -= k
        out.append(n)
        k += 2
    return out, n == 0


def div_chain(n, primes):
    out = []
    for p in primes:
        assert n % p == 0, (n, p)
        n //= p
        out.append(n)
    return out


def nfactors(n):
    return sum(1 for d in range(1, n + 1) if n % d == 0)


def bulbs(N):
    s = [0] * (N + 1)
    for k in range(1, N + 1):
        for b in range(k, N + 1, k):
            s[b] ^= 1
    return [b for b in range(1, N + 1) if s[b]]


T = lambda n: n * (n + 1) // 2

# ---------------- Section A: square numbers (c01-c12) ----------------
ok([n * n for n in range(1, 11)] == [1, 4, 9, 16, 25, 36, 49, 64, 81, 100], "c01 first ten squares")
ok(not is_square(12) and 3 ** 2 == 9 and 4 ** 2 == 16, "c01 12 not square")
ok([(d * d) % 10 for d in range(10)] == [0, 1, 4, 9, 6, 5, 6, 9, 4, 1], "c02/c05 units-digit table")
ok(not is_square(4387) and not is_square(21), "c02 4387, 21 not squares")
ok(30 ** 2 == 900 and 400 ** 2 == 160000 and not is_square(10) and not is_square(1000), "c03 zeros")
ok([d for d in range(1, 13) if 12 % d == 0] == [1, 2, 3, 4, 6, 12], "c04 factors of 12 = presses on bulb 12")
ok(nfactors(16) % 2 == 1 and nfactors(12) == 6, "c04 16 odd factors, 12 has 6")
ok(all((nfactors(n) % 2 == 1) == is_square(n) for n in range(1, 3000)), "c06 odd factor count <=> square (n<3000)")
ok(347 == 10 * 34 + 7, "c05 347 = 10x34 + 7")
ok(not is_square(2457) and isqrt(6084) == 78 and is_square(6084), "c07 2457 no, 6084 = 78^2")
ok(not is_square(9003) and not is_square(1690) and isqrt(48400) == 220 and 484 == 22 ** 2, "c07 9003, 1690 no; 48400 = 220^2")
ok((347 ** 2 % 10, 1058 ** 2 % 10, 2995 ** 2 % 10) == (9, 4, 5), "c08 units digits 9, 4, 5")
ok(len([n for n in range(100, 1000) if is_square(n)]) == 22 and 31 ** 2 == 961 and 32 ** 2 == 1024, "c09 22 three-digit squares")
ok([d for d in range(1, 37) if 36 % d == 0] == [1, 2, 3, 4, 6, 9, 12, 18, 36], "c10 factors of 36 (9)")
ok([d for d in range(1, 41) if 40 % d == 0] == [1, 2, 4, 5, 8, 10, 20, 40], "c10 factors of 40 (8)")
ok(bulbs(50) == [1, 4, 9, 16, 25, 36, 49], "c10 bulbs ON (50) = 7 squares (simulated)")
# Exercise 1A
ok([n for n in (3528, 7921, 12000, 4357, 90000) if not is_square(n)] == [3528, 12000, 4357], "1A-Q1")
ok(isqrt(7921) == 89 and isqrt(90000) == 300, "1A-Q1 7921 = 89^2, 90000 = 300^2")
ok((263 ** 2 % 10, 1517 ** 2 % 10, 8064 ** 2 % 10) == (9, 9, 6), "1A-Q2")
ok((731 ** 2 % 2, 1046 ** 2 % 2, 999 ** 2 % 2) == (1, 0, 1), "1A-Q3 odd, even, odd")
ok(3000 ** 2 == 9000000 and 450 ** 2 == 202500 and 45 ** 2 == 2025, "1A-Q4 6 zeros, 2 zeros")
ok([n for n in range(201, 300) if is_square(n)] == [225, 256, 289] and 14 ** 2 == 196 and 18 ** 2 == 324, "1A-Q5")
ok(not is_square(26), "1A-Q6 26")
ok((15 ** 2, 35 ** 2, 85 ** 2) == (225, 1225, 7225), "1A-Q7 squares")
ok(all((10 * a + 5) ** 2 == 100 * a * (a + 1) + 25 for a in range(500)), "1A-Q7 identity")
ok([n for n in (48, 49, 63, 64) if nfactors(n) % 2] == [49, 64], "1A-Q8a")
ok(bulbs(120) == [1, 4, 9, 16, 25, 36, 49, 64, 81, 100] and 11 ** 2 == 121, "1A-Q8b 10 bulbs (simulated)")

# ---------------- Section B: patterns (c13-c24) ----------------
ok(all(odd_sum(1, 2 * n - 1) == n * n for n in range(1, 300)), "c13/c16 sum of first n odd = n^2")
ok([T(n) for n in range(1, 8)] == [1, 3, 6, 10, 15, 21, 28], "c14 triangular numbers")
ok(T(3) + T(4) == 16 and T(4) + T(5) == 25 and T(5) + T(6) == 36, "c14 6+10, 10+15, 15+21")
ok(all(T(n - 1) + T(n) == n * n for n in range(1, 500)), "c14 consecutive triangular sum = square")
ok(sum(1 for i in range(4) for j in range(4) if j > i) == 6, "fig03 split 6/10")
ok(3 ** 2 + 4 ** 2 == 5 ** 2 and 6 ** 2 + 8 ** 2 == 10 ** 2, "c15 (3,4,5), (6,8,10)")
ok(all(sum(1 for k in range(n * n + 1, (n + 1) ** 2) if not is_square(k)) == 2 * n for n in range(1, 200)), "c17 2n between")
ok(all((m * m - 1) ** 2 + (2 * m) ** 2 == (m * m + 1) ** 2 for m in range(2, 500)), "c18 triple formula")
ok((4, 3, 5) == (2 * 2, 2 * 2 - 1, 2 * 2 + 1) and (6, 8, 10) == (2 * 3, 9 - 1, 9 + 1), "c18 m=2, m=3")
ok(odd_sum(1, 29) == 225 and (29 + 1) // 2 == 15, "c19 225")
ok(2 * 37 == 74 and 37 ** 2 == 1369 and 38 ** 2 == 1444 and 1443 - 1370 + 1 == 74, "c20a 74")
ok(T(5) == 15 and T(6) == 21 and 15 + 21 == 36, "c20b 36 = 15 + 21")
ok(22 ** 2 + 120 ** 2 == 122 ** 2 and (484, 14400, 14884) == (22 ** 2, 120 ** 2, 122 ** 2), "c21a 22,120,122")
ok(16 ** 2 + 63 ** 2 == 65 ** 2 and (256, 3969, 4225) == (16 ** 2, 63 ** 2, 65 ** 2), "c21b 16,63,65")
ok(20 ** 2 + 21 ** 2 == 29 ** 2 == 841 and 7 ** 2 + 9 ** 2 == 130 != 144, "c22")
# Exercise 1B
ok(odd_sum(1, 39) == 400, "1B-Q1 400")
ok(isqrt(144) == 12 and odd_sum(1, 23) == 144, "1B-Q2 12 numbers, 1..23")
ok(53 ** 2 - 52 ** 2 - 1 == 104, "1B-Q3 104")
ok(T(7) == 28 and T(8) == 36 and 28 + 36 == 64, "1B-Q4 28 + 36")
ok(26 ** 2 + 168 ** 2 == 170 ** 2 and (676, 28224, 28900) == (26 ** 2, 168 ** 2, 170 ** 2), "1B-Q5 26,168,170")
ok(28 ** 2 + 45 ** 2 == 53 ** 2 and (784, 2025, 2809) == (28 ** 2, 45 ** 2, 53 ** 2), "1B-Q6a yes")
ok(10 ** 2 + 24 ** 2 == 676 and 27 ** 2 == 729, "1B-Q6b no")
ok(24 ** 2 + 143 ** 2 == 145 ** 2 and (576, 20449, 21025) == (24 ** 2, 143 ** 2, 145 ** 2), "1B-Q7 24,143,145")
ok(odd_sum(21, 49) == 525 == 25 ** 2 - 10 ** 2, "1B-Q8 525")

# ---------------- Section C: square roots (c25-c35) ----------------
ok([n * n for n in range(11, 21)] == [121, 144, 169, 196, 225, 256, 289, 324, 361, 400], "c25 11^2..20^2")
ok(2026 + 1700 - 3700 < 100, "c26 Babylonian tablets ~1700 BCE = about 3700 years ago")
ok(sub_chain(36) == ([35, 32, 27, 20, 11, 0], True), "c27 chain 36")
ok(div_chain(4356, [2, 2, 3, 3, 11, 11]) == [2178, 1089, 363, 121, 11, 1] and isqrt(4356) == 66, "c28/c31 4356")
ok(66 * 66 == 4356, "c31 check")
ok(sub_chain(64) == ([63, 60, 55, 48, 39, 28, 15, 0], True), "c30 chain 64")
ok(sub_chain(50) == ([49, 46, 41, 34, 25, 14, 1], False), "c30 chain 50")
ok(factorise(3500) == {2: 2, 5: 3, 7: 1} and 3500 == 35 * 100, "c32 3500")
ok(smallest_square_multiplier(3500) == 35 == brute_min_multiplier(3500, is_square), "c32 x35")
ok(3500 * 35 == 122500 and isqrt(122500) == 350 == 2 * 5 * 5 * 7, "c32 350")
ok(div_chain(2880, [2] * 6 + [3, 3, 5]) == [1440, 720, 360, 180, 90, 45, 15, 5, 1], "c33 chain 2880")
ok(brute_min_divisor(2880, is_square) == 5 and 2880 // 5 == 576 and isqrt(576) == 24, "c33 5 teams, 24")
# Exercise 1C
ok(sub_chain(121) == ([120, 117, 112, 105, 96, 85, 72, 57, 40, 21, 0], True), "1C-Q1a")
ok(sub_chain(90) == ([89, 86, 81, 74, 65, 54, 41, 26, 9], False), "1C-Q1b")
ok(factorise(2304) == {2: 8, 3: 2} and isqrt(2304) == 48, "1C-Q2a 48")
ok(factorise(3249) == {3: 2, 19: 2} and isqrt(3249) == 57, "1C-Q2b 57")
ok(factorise(8281) == {7: 2, 13: 2} and isqrt(8281) == 91, "1C-Q2c 91")
ok(div_chain(1960, [2, 2, 2, 5, 7, 7]) == [980, 490, 245, 49, 7, 1], "1C-Q3 chain")
ok(brute_min_multiplier(1960, is_square) == 10 and isqrt(19600) == 140, "1C-Q3 x10 -> 140")
ok(6300 == 63 * 100 and brute_min_divisor(6300, is_square) == 7 and isqrt(900) == 30, "1C-Q4 /7 -> 30")
ok(37 * 37 == 1369 and 4 * 37 == 148 and 148 * 45 == 6660, "1C-Q5 37 m, Rs 6660")
ok(factorise(1521) == {3: 2, 13: 2} and isqrt(1521) == 39, "1C-Q6 39")
l = 8 * 12 // gcd(8, 12); l = l * 18 // gcd(l, 18)
ok(l == 72 and 72 * 2 == 144 and min(n for n in range(1, 10000) if is_square(n) and n % 8 == 0 and n % 12 == 0 and n % 18 == 0) == 144, "1C-Q7 144")

# ---------------- Section D: estimating (c36-c42) ----------------
ok(17 < 300 ** 0.5 < 18 and abs(300 ** 0.5 - 17.32) < 0.005, "c36 sqrt300 ~ 17.3")
ok(all((round(N ** 0.5) == a) == (N <= a * a + a) for a in range(1, 300) for N in range(a * a + 1, (a + 1) ** 2)), "c37 halfway rule")
ok(17 ** 2 + 17 == 306 and Fraction(35, 2) ** 2 == Fraction(30625, 100), "c37/c38 306, 17.5^2 = 306.25")
ok(isqrt(1400) == 37 and 1400 - 1369 == 31 and 1444 - 1400 == 44, "c39 31 aside, 44 more")
ok(isqrt(1650) == 40 and 1650 - 1600 == 50 and 1681 - 1650 == 31 and abs(1650 ** 0.5 - 40.6) < 0.05, "c40")
# Exercise 1D
ok((isqrt(40), isqrt(130), isqrt(555)) == (6, 11, 23) and 24 ** 2 == 576 and 23 ** 2 == 529, "1D-Q1")
ok(round(90 ** 0.5) == 9 and round(150 ** 0.5) == 12 and 9.5 ** 2 == 90.25 and 12.5 ** 2 == 156.25, "1D-Q2")
ok(isqrt(2000) == 44 and 2000 - 1936 == 64 and 45 ** 2 == 2025, "1D-Q3")
ok(isqrt(5000) == 70 and 71 ** 2 == 5041 and 5041 - 5000 == 41 and 70 ** 2 == 4900, "1D-Q4")
ok(sum(1 for n in range(1000, 10000) if is_square(n)) == 68 == 99 - 32 + 1, "1D-Q5 68")
ok(isqrt(800) == 28 and 800 - 784 == 16 and 841 - 800 == 41, "1D-Q6")
ok(Fraction(14, 10) ** 2 == Fraction(196, 100) and Fraction(15, 10) ** 2 == Fraction(225, 100) and Fraction(145, 100) ** 2 == Fraction(21025, 10000), "1D-Q7")
ok(Fraction(141, 100) ** 2 == Fraction(19881, 10000) and Fraction(142, 100) ** 2 == Fraction(20164, 10000) and 1.41 < 2 ** 0.5 < 1.42, "1D-Q7 extension")

# ---------------- Section E: cubes (c43-c53) ----------------
ok([n ** 3 for n in range(1, 11)] == [1, 8, 27, 64, 125, 216, 343, 512, 729, 1000], "c43 cube table")
ok([(d ** 3) % 10 for d in range(10)] == [0, 1, 8, 7, 4, 5, 6, 3, 2, 9], "c44 cube last digits")
ok(40 ** 3 == 64000, "c44 40^3")
ok((1, 3 + 5, 7 + 9 + 11, 13 + 15 + 17 + 19) == (1, 8, 27, 64) and (15 + 17) // 2 == 16, "c45 odd groups")
c = [n ** 3 for n in range(1, 11)]
d1 = [c[i + 1] - c[i] for i in range(9)]
d2 = [d1[i + 1] - d1[i] for i in range(8)]
d3 = [d2[i + 1] - d2[i] for i in range(7)]
ok(d1[:5] == [7, 19, 37, 61, 91] and d2[:4] == [12, 18, 24, 30] and set(d3) == {6}, "c46 difference table")
sq = [n * n for n in range(1, 8)]
ok([sq[i + 1] - sq[i] for i in range(6)] == [3, 5, 7, 9, 11, 13], "c46 squares level 1 odd")
ways = {}
for a in range(1, 30):
    for b in range(a, 30):
        ways.setdefault(a ** 3 + b ** 3, []).append((a, b))
taxi = sorted(n for n, w in ways.items() if len(w) >= 2)
ok(taxi[:2] == [1729, 4104] and 1729 == 1 + 1728 == 729 + 1000, "c47 1729 smallest, 4104 next (positive cubes)")
ok(all(odd_sum(n * n - n + 1, n * n + n - 1) == n ** 3 for n in range(1, 300)), "c48 theorem")
ok((47 ** 3 % 10, 1238 ** 3 % 10, 5009 ** 3 % 10) == (3, 2, 9), "c49")
ok(36 - 6 + 1 == 31 and 31 + 33 + 35 + 37 + 39 + 41 == 216, "c50")
ok(30 + 6 == 36 and 91 + 36 == 127 and 216 + 127 == 343 == 7 ** 3 and 49 * 7 == 343, "c51 7^3 from differences")
# Exercise 1E
ok((11 ** 3, 15 ** 3, 20 ** 3) == (1331, 3375, 8000) and 121 * 11 == 1331 and 225 * 15 == 3375, "1E-Q1")
ok((21 ** 3 % 2, 34 ** 3 % 2, 105 ** 3 % 2) == (1, 0, 1), "1E-Q2")
ok((73 ** 3 % 10, 1452 ** 3 % 10, 9999 ** 3 % 10) == (7, 8, 9), "1E-Q3")
ok(25 - 5 + 1 == 21 and 21 + 23 + 25 + 27 + 29 == 125, "1E-Q4")
ok(40 ** 3 == 64 * 1000 and not is_cube(500) and 7 ** 3 == 343 and 8 ** 3 == 512, "1E-Q5")
ok(d2[4:7] == [36, 42, 48] and d1[5:8] == [127, 169, 217], "1E-Q6 next differences 127, 169, 217")
ok([n for n in range(1, 1001) if is_square(n) and is_cube(n)] == [1, 64, 729] and 4 ** 6 == 4096, "1E-Q7")
n = 6
cnt = {0: 0, 1: 0, 2: 0, 3: 0}
for x in range(n):
    for y in range(n):
        for z in range(n):
            cnt[sum(v in (0, n - 1) for v in (x, y, z))] += 1
ok(cnt == {0: 64, 1: 96, 2: 48, 3: 8} and 6 * 16 == 96 and 12 * 4 == 48, "1E-Q8 216, 64, 8, 96 (48 two-face)")

# ---------------- Section F: cube roots (c54-c62) ----------------
ok(div_chain(9261, [3, 3, 3, 7, 7, 7]) == [3087, 1029, 343, 49, 7, 1] and icbrt(9261) == 21 and 441 * 21 == 9261, "c54/c57 9261")
ok(icbrt(39304) == 34 and 27 <= 39 < 64, "c55 39304 -> 34")
ok(div_chain(1568, [2, 2, 2, 2, 2, 7, 7]) == [784, 392, 196, 98, 49, 7, 1], "c58 chain 1568")
ok(smallest_cube_multiplier(1568) == 14 == brute_min_multiplier(1568, is_cube) and 1568 * 14 == 21952 and icbrt(21952) == 28, "c58 x14 -> 28")
ok(min(s for s in range(1, 100) if s % 4 == 0 and s % 2 == 0) == 4 and 64 // 16 == 4, "c59 4 boxes")
ok(icbrt(205379) == 59 and 125 <= 205 < 216 and 59 * 59 == 3481 and 3481 * 59 == 205379, "c60 59")
# Exercise 1F
ok(factorise(19683) == {3: 9} and icbrt(19683) == 27, "1F-Q1a 27")
ok(factorise(42875) == {5: 3, 7: 3} and icbrt(42875) == 35, "1F-Q1b 35")
ok(factorise(85184) == {2: 6, 11: 3} and icbrt(85184) == 44, "1F-Q1c 44")
ok(div_chain(1188, [2, 2, 3, 3, 3, 11]) == [594, 297, 99, 33, 11, 1] and not is_cube(1188), "1F-Q2")
ok(brute_min_multiplier(2000, is_cube) == 4 and icbrt(8000) == 20, "1F-Q3")
ok(div_chain(8640, [2] * 6 + [3, 3, 3, 5]) == [4320, 2160, 1080, 540, 270, 135, 45, 15, 5, 1], "1F-Q4 chain")
ok(brute_min_divisor(8640, is_cube) == 5 and icbrt(1728) == 12, "1F-Q4")
ok(icbrt(54872) == 38 and icbrt(148877) == 53, "1F-Q5")
ok(12 ** 3 == 1728 and 6 * 4 * 3 == 72 and 1728 // 72 == 24 == 2 * 3 * 4, "1F-Q6")
ok(6000 // 6 == 1000 and icbrt(1000) == 10 and 10 * 20 * 30 == 6000, "1F-Q7")

# ---------------- Summary (c63) ----------------
ok(icbrt(24389) == 29 and not is_square(24389) and factorise(24389) == {29: 3}, "S-Q1 cube only")
ok(2 * 15 == 30, "S-Q2")
ok(factorise(4225) == {5: 2, 13: 2} and isqrt(4225) == 65, "S-Q3")
ok(factorise(3087) == {3: 2, 7: 3} and smallest_cube_multiplier(3087) == 3 and 3087 * 3 == 9261, "S-Q4")
ok(20 ** 2 + 99 ** 2 == 101 ** 2 and 400 + 9801 == 10201, "S-Q5")

print(f"\nAll {checks} checks passed.")
