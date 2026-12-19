"""Verify every numerical answer in Chapter 13 (Algebra Play). Exact arithmetic only."""
import sys
from fractions import Fraction as F
from itertools import permutations

sys.stdout.reconfigure(encoding="utf-8")
N = 0


def ok(cond, label):
    global N
    if not cond:
        raise AssertionError(label)
    N += 1


def solve_linear(f, lo=-1000, hi=1000, step=F(1, 2)):
    """Return all x in [lo, hi] (step) with f(x) == 0, exact."""
    out = []
    x = F(lo)
    while x <= hi:
        if f(x) == 0:
            out.append(x)
        x += step
    return out


R = range(-20, 60)

# ---------------- Section A: think-of-a-number tricks
ok(all(F(3 * x + 12, 3) - x == 4 for x in R), "c02 / fig01 trick gives 4")
ok(all(F(4 * (x + 9) - 8, 4) - x == 7 for x in R) and (4 * (5 + 9) - 8) // 4 - 5 == 7, "c04 trick gives 7; check with 5")
def date_trick(D, M): return (4 * D + 5) * 25 + M - 9
ok(all(date_trick(D, M) == 100 * D + M + 116 for D in range(1, 32) for M in range(1, 13)), "c05 general form")
ok(date_trick(18, 8) == 1924 and 1924 - 116 == 1808, "c05 example 18 Aug -> 1924")
ok(4 * 18 == 72 and 72 + 5 == 77 and 77 * 25 == 1925 and 1925 + 8 == 1933 and 1933 - 9 == 1924, "c05 step check")
ok(all(F(5 * x + 50, 5) - x == 10 for x in R), "c06 (a) blank 50")
ok(all(F(6 * x + 18, 3) - 6 == 2 * x for x in R), "c06 (b) answer is 2x")
# 13A
ok(all(F(6 * (x + 5) - 30, 6) == x for x in R), "13A Q1 gives x")
ok(all(3 * (x + 4) - 3 * x == 12 and F(8 * x + 20, 4) - 2 * x == 5 and 5 * (x - 2) + 10 - 4 * x == x for x in R), "13A Q2")
ok(all(F(4 * x + 20, 2) - 2 * x == 10 for x in R), "13A Q3 gives 10")
ok(all(F(7 * x + 42, 7) - x == 6 and F(7 * x + 77, 7) - x == 11 for x in R), "13A Q4 blanks 42, 77")
ok([date_trick(15, 8), date_trick(2, 10), date_trick(14, 11)] == [1624, 326, 1527], "13A Q5 dates")
ok((1250 - 116) % 100 == 34 and (1250 - 116) % 100 > 12, "13A Q5 1250 impossible (month 34)")
def age_trick(A, Fm): return (5 * A + 3) * 2 + Fm - 6
ok(all(age_trick(A, Fm) == 10 * A + Fm for A in range(1, 100) for Fm in range(1, 10)), "13A Q6 general")
ok(age_trick(13, 5) == 135 and divmod(147, 10) == (14, 7), "13A Q6 examples")
ok(all(F(4 * (x + 3) - 2, 2) - x == x + 5 for x in R) and all(F(4 * (x + 3) - 2, 2) - 2 * x == 5 for x in R), "13A Q7 Seema")
ok(all(F(3 * (a + b) - 3 * a, 3) == b for a in R for b in range(0, 10)), "13A Q8 second number")

# ---------------- Section B: pyramids
def top(row):
    while len(row) > 1:
        row = [row[i] + row[i + 1] for i in range(len(row) - 1)]
    return row[0]
ok(top([7, 5, 9]) == 26, "fig02")
ok((50 - 9 - 13) / 2 == 14 and [9 + 14, 14 + 13] == [23, 27] and top([9, 14, 13]) == 50, "c13 / fig03")
# c12: top 45, middle-left 20, bottom-left 8
x = 20 - 8; m = 45 - 20; y = m - x
ok((x, m, y) == (12, 25, 13) and top([8, 12, 13]) == 45, "c12 top-down")
ok(top([6, 11, 4, 9]) == 60 and 6 + 33 + 12 + 9 == 60, "c14 (a)")
ok(solve_linear(lambda x: 5 + 6 * x + 15 - 104) == [14] and top([5, 14, 14, 15]) == 104, "c14 (b)")
ok([5 + 14, 14 + 14, 14 + 15] == [19, 28, 29] and [47, 57] == [19 + 28, 28 + 29], "c14 (b) rows")
# 13B
ok([14 + 6, 6 + 21, 47] == [20, 27, top([14, 6, 21])], "13B Q1")
a = 34 - 15; mm = 60 - 34; c = mm - 15
ok((a, mm, c) == (19, 26, 11) and top([19, 15, 11]) == 60, "13B Q2")
ok(top([12, 7, 20]) == 46 and top([F(7, 2), 6, F(3, 2)]) == 17 and all(top([x, 2 * x, 3 * x]) == 8 * x for x in R), "13B Q3")
ok(solve_linear(lambda c: 18 + 2 * c + 22 - 70) == [15] and [18 + 15, 15 + 22] == [33, 37] and top([18, 15, 22]) == 70, "13B Q4")
ok(top([5, 8, 13, 21]) == 89 and 5 + 24 + 39 + 21 == 89 and all(top([n, n + 1, n + 2, n + 3]) == 8 * n + 12 for n in R), "13B Q5")
ok(all(top([n, n + 1, n + 2]) == 4 * (n + 1) for n in R) and top([21, 22, 23]) == 88, "13B Q6")
ok(solve_linear(lambda x: 5 + 2 * x + 2 * x - 41) == [9] and top([5, 9, 18]) == 41 and [14, 27] == [5 + 9, 9 + 18], "13B Q7")
ok(all((a + 2 * b + c) % 2 == 0 for a in range(0, 20, 2) for b in range(20) for c in range(0, 20, 2)), "13B Q8 top even")

# ---------------- Section C: grids
START = 2
def cell(d): p = d - 1 + START; return p // 7, p % 7
ok(sum([13, 14, 20, 21]) == 68 == 4 * 13 + 16 and sum([9, 10, 11, 16, 17, 18, 23, 24, 25]) == 153 == 9 * 17, "fig05 blocks")
ok(all(a + (a + 1) + (a + 7) + (a + 8) == 4 * a + 16 for a in R), "c20 2x2")
ok(all(sum(c + o for o in (-8, -7, -6, -1, 0, 1, 6, 7, 8)) == 9 * c for c in R), "c20 3x3")
ok(F(88 - 16, 4) == 18 and [18, 19, 25, 26] == [18, 19, 18 + 7, 18 + 8] and sum([18, 19, 25, 26]) == 88, "c22")
ok((90 - 16) % 4 != 0, "c22 90 impossible")
ok(F(135, 9) == 15 and sum(15 + o for o in (-8, -7, -6, -1, 0, 1, 6, 7, 8)) == 135 and cell(15) == (2, 2), "c23")
ok([15 + o for o in (-8, -7, -6, -1, 0, 1, 6, 7, 8)] == [7, 8, 9, 14, 15, 16, 21, 22, 23], "c23 numbers")
V = {"S": 10, "C": 6, "T": 8}
G = [["S", "C", "S"], ["C", "C", "T"], ["T", "S", "T"]]
ok([sum(V[k] for k in r) for r in G] == [26, 20, 26] and [sum(V[G[i][j]] for i in range(3)) for j in range(3)] == [24, 22, 26], "c24 / fig06 totals")
ok(F(26 + 22, 3) == 16 and 26 - 22 == 4 and (16 + 4) / 2 == 10 and 16 - 10 == 6 and 20 - 2 * 6 == 8, "c24 solving steps")
def is_magic(M):
    S = sum(M[0])
    L = M + [list(c) for c in zip(*M)] + [[M[i][i] for i in range(3)], [M[i][2 - i] for i in range(3)]]
    return all(sum(l) == S for l in L), S
ok(is_magic([[7, 12, 5], [6, 8, 10], [11, 4, 9]]) == (True, 24), "fig07 magic 24")
ok(is_magic([[13, 6, 11], [8, 10, 12], [9, 14, 7]]) == (True, 30) and sorted([13, 6, 11, 8, 10, 12, 9, 14, 7]) == list(range(6, 15)), "c25")
# 13C
ok(4 * 22 + 16 == 104 == 22 + 23 + 29 + 30 and cell(23) == (cell(22)[0], cell(22)[1] + 1) and cell(29) == (cell(22)[0] + 1, cell(22)[1]), "13C Q1")
M = [[11, 4, 9], [6, 8, 10], [5, 12, 7]]
ok([sum(r) for r in M] == [24, 24, 24] and [sum(c) for c in zip(*M)] == [22, 24, 26] and not is_magic(M)[0], "13C Q2")
ok(F(100 - 16, 4) == 21 and sum([21, 22, 28, 29]) == 100 and (110 - 16) % 4 != 0, "13C Q3")
ok(all(sum(c + o for o in (-7, -1, 0, 1, 7)) == 5 * c for c in R) and F(115, 5) == 23 and [23 + o for o in (-7, -1, 0, 1, 7)] == [16, 22, 23, 24, 30], "13C Q4 plus shape")
p, q, r = 7, 9, 12
ok((p + 2 * q, q + 2 * r, p + p + r) == (25, 33, 26) and (p + q + p, q + r + p, q + r + r) == (23, 28, 33), "13C Q5 grid")
ok(F(25 + 23, 3) == 16 and 25 - 23 == 2 and F(33 - 9, 2) == 12, "13C Q5 steps")
ok(is_magic([[15, 10, 11], [8, 12, 16], [13, 14, 9]]) == (True, 36) and sorted([15, 10, 11, 8, 12, 16, 13, 14, 9]) == list(range(8, 17)), "13C Q6")
ok(solve_linear(lambda a: 4 * a + 42 - 70) == [7] and [7, 14, 21, 28] == [7 + 7 * k for k in range(4)] and all((c - 8) + (c - 6) + (c + 6) + (c + 8) == 4 * c for c in R), "13C Q7")
ok(sum(range(1, 10)) == 45 and 45 // 3 == 15 and 15 // 3 == 5, "13C Q8")

# ---------------- Section D: largest product
def prods(ds):
    return {p: (10 * p[0] + p[1]) * p[2] for p in permutations(ds) if p[0] != 0}
def best(ds):
    P = prods(ds); m = max(P.values()); return m, sorted(k for k, v in P.items() if v == m)
ok(best([4, 6, 8]) == (512, [(6, 4, 8)]), "c28 / fig09")
ok(best([2, 5, 9]) == (468, [(5, 2, 9)]), "c30")
ok(prods([2, 5, 9]) == {(2, 5, 9): 225, (2, 9, 5): 145, (5, 2, 9): 468, (5, 9, 2): 118, (9, 2, 5): 460, (9, 5, 2): 190}, "c30 all six")
ok(best([0, 3, 8]) == (240, [(3, 0, 8), (8, 0, 3)]), "c31 tie with 0")
ok(sorted(prods([0, 3, 8]).values()) == [0, 0, 240, 240] and 38 * 0 == 0 and 83 * 0 == 0, "c31 four valid products")
def best22(ds):
    P = {p: (10 * p[0] + p[1]) * (10 * p[2] + p[3]) for p in permutations(ds) if p[0] and p[2]}
    m = max(P.values()); return m, {tuple(sorted([10 * k[0] + k[1], 10 * k[2] + k[3]])) for k, v in P.items() if v == m}
ok(best22([2, 4, 6, 8]) == (5248, {(64, 82)}) and 84 * 62 == 5208, "c32")
ok(best([2, 6, 7]) == (434, [(6, 2, 7)]) and 72 * 6 == 432, "13D Q1")
ok(best([3, 4, 8]) == (344, [(4, 3, 8)]) and best([5, 6, 9]) == (585, [(6, 5, 9)]), "13D Q2")
P = prods([3, 6, 9]); ok(min(P.values()) == 207 and [k for k, v in P.items() if v == 207] == [(6, 9, 3)], "13D Q3 smallest 69x3")
ok(best([0, 4, 7]) == (280, [(4, 0, 7), (7, 0, 4)]), "13D Q4")
ok(best22([1, 2, 3, 4]) == (1312, {(32, 41)}) and 42 * 31 == 1302, "13D Q5")
P3 = {p: (100 * p[0] + 10 * p[1] + p[2]) * p[3] for p in permutations([3, 5, 7, 9])}
ok(max(P3.values()) == 6777 and [k for k, v in P3.items() if v == 6777] == [(7, 5, 3, 9)] and 953 * 7 == 6671, "13D Q6")
ok(max(a * (24 - a) for a in range(25)) == 144 and all((12 + d) * (12 - d) == 144 - d * d for d in range(13)), "13D Q7")
ok(97 * 53 == 5141 and 93 * 75 == 6975 and best22([3, 5, 7, 9]) == (6975, {(75, 93)}), "13D Q8")
ok(all((10 * q + p) * r - (10 * p + q) * r == 9 * (q - p) * r for p in range(10) for q in range(10) for r in range(10)), "13D Q6/theorem step")
ok(all((10 * q + p) * r - (10 * r + p) * q == p * (r - q) for p in range(10) for q in range(10) for r in range(10)), "c29 comparison")

# ---------------- Section E: divisibility
ok(all((10 * a + b) - (10 * b + a) == 9 * (a - b) and (10 * a + b) + (10 * b + a) == 11 * (a + b) for a in range(10) for b in range(10)), "c36 2-digit")
ok(all((100 * a + 10 * b + c) - (100 * c + 10 * b + a) == 99 * (a - c) for a in range(10) for b in range(10) for c in range(10)), "c36 3-digit")
ok(all(sum(int(s[i:] + s[:i]) for i in range(3)) == 111 * sum(map(int, s)) for s in (f"{n:03d}" for n in range(100, 1000))), "c37 cycling")
ok(all(int(str(n) * 2) == 1001 * n for n in range(100, 1000)) and 7 * 11 * 13 == 1001 and 111 == 3 * 37, "c37 repeating")
ok(82 - 28 == 54 == 9 * 6 and 82 + 28 == 110 == 11 * 10, "c38 warm-up")
ok([n for n in range(10, 100) if n % 10 and abs(n - int(str(n)[::-1])) // 9 == 5 and sum(map(int, str(n))) == 11] == [38, 83], "c38")
ok(742 - 247 == 495 and 495 + 594 == 1089, "c39")
def trick1089(n):
    s = str(n); d = abs(n - int(s[::-1])); t = f"{d:03d}"; return d + int(t[::-1])
ok(all(trick1089(n) == 1089 for n in range(100, 1000) if abs(int(str(n)[0]) - int(str(n)[2])) >= 2), "c39 always 1089")
ok(all(99 * k + int(f"{99 * k:03d}"[::-1]) == 1089 for k in range(2, 10)), "c39 99k")
ok(358358 // 7 == 51194 and 51194 * 7 == 358358 and 51194 // 11 == 4654 and 4654 * 11 == 51194 and 4654 // 13 == 358 and 358 * 13 == 4654, "c40 (a)")
ok(274 + 742 + 427 == 1443 == 111 * 13 == 37 * 39, "c40 (b)")
# 13E
ok(91 - 19 == 72 and 72 // 9 == 8 and 91 + 19 == 110 and 110 // 11 == 10, "13E Q2")
ok([n for n in range(10, 100) if n % 10 and abs(n - int(str(n)[::-1])) == 63] == [18, 29, 81, 92], "13E Q3")
ok(all(((10 * a + b) + (10 * b + a)) % 2 == (a + b) % 2 for a in range(1, 10) for b in range(1, 10)), "13E Q4 even iff a+b even")
ok(519 + 195 + 951 == 1665 == 37 * 45 and 1665 == 111 * 15 and 1665 % 5 == 0 and 1665 % 3 == 0, "13E Q5")
ok(831 - 138 == 693 and 693 + 396 == 1089 and 545 - 545 == 0, "13E Q6")
ok(1001 // 143 == 7 and 143 * 7 == 1001 and 643643 // 143 == 4501 and 4501 * 143 == 643643 and 643 * 7 == 4501, "13E Q7")
ok(max(n for n in range(100, 1000) if n - int(str(n)[::-1]) == 396) == 995, "13E Q8 largest")
ok(min(n for n in range(100, 1000) if '0' not in str(n) and n - int(str(n)[::-1]) == 396) == 511, "13E Q8 smallest no zero")

# ---------------- Section F: puzzles
def rounds(x, p, n):
    for _ in range(n): x = 2 * x - p
    return x
ok(all(rounds(x, p, 3) == 8 * x - 7 * p and rounds(x, p, 2) == 4 * x - 3 * p for x in R for p in range(0, 50)), "c45 formula")
ok(all(rounds(x, p, 1) - x == x - p for x in R for p in range(50)), "c45 growth iff x > p")
ok(solve_linear(lambda a: 3 * a + 4 * (30 - a) - 104) == [16], "c46 autos 16, cars 14")
ok(solve_linear(lambda s: 4 * s + 5 - 3 * (s + 5)) == [10] and 40 + 5 == 3 * (10 + 5), "c47 (a) ages 10, 40")
ok(solve_linear(lambda b: 3 * b - 12 - (b + 12)) == [12] and 36 - 12 == 12 + 12, "c47 (b) marbles 12, 36")
ok(150 * 10 - 150 * 4 - 600 == 300, "c48 (a)")
ok(solve_linear(lambda c: 6 * c - 600 - 900, 0, 1000, 1) == [250], "c48 (b)")
ok(solve_linear(lambda p: 200 * p - 800 - 600 - 900, 0, 100, F(1, 2)) == [F(23, 2)], "c48 (c) price 11.50")
ok(rounds(35, 40, 3) == 0 and solve_linear(lambda x: 8 * x - 280) == [35], "c49")
ok(((0 + 40) / 2 + 40) / 2 == 30 and ((30 + 40) / 2) == 35, "c49 backwards")
# 13F
ok(solve_linear(lambda x: 5 * x - 8 - 47) == [11], "13F Q1")
ok((25 + 15) * 2 == 80 and 80 / 2 - 15 == 25, "13F Q2")
ok(solve_linear(lambda x: 2 * x + 3 * (18 - x) - 44) == [10], "13F Q3")
ok(solve_linear(lambda p: p + 30 - 3 * (p + 4)) == [9] and 35 + 4 == 3 * (9 + 4), "13F Q4")
ok(1 + 3 + 5 + 7 == 16 == 4 ** 2 and 9 + 11 + 13 + 15 == 48 == 3 * 16 and all(sum(range(1, 2 * n, 2)) == n * n and sum(range(2 * n + 1, 4 * n, 2)) == 3 * n * n for n in range(1, 40)), "13F Q5 odd sums")
ok(solve_linear(lambda x: 8 * x - 7 * 18 - 18) == [18] and rounds(18, 18, 1) == 18, "13F Q6 (a), (b)")
ok([rounds(20, 18, k) for k in (1, 2, 3)] == [22, 26, 34], "13F Q6 (c)")
ok(solve_linear(lambda p: 120 * p - 360 - 100 - 200, 0, 100, F(1, 2)) == [F(11, 2)], "13F Q7 (a)")
ok(solve_linear(lambda n: 5 * n - 460, 0, 200, 1) == [92], "13F Q7 (b)")
ok(solve_linear(lambda n: 6 * n + 6 - 162) == [26] and 52 + 54 + 56 == 162, "13F Q8")
ok(all(n + (n + 1) + (n + 2) == 3 * (n + 1) for n in R), "13F Q8 (b)")

# ---------------- summary quick check
ok(all(F(3 * x + 18, 3) - x == 6 for x in R), "QC1")
ok(top([5, 9, 4]) == 27, "QC2")
ok(4 * 11 + 16 == 60 == 11 + 12 + 18 + 19, "QC3")
ok(best([3, 5, 8]) == (424, [(5, 3, 8)]), "QC4")
ok((64 - 46) // 9 == 2 and (64 - 46) % 9 == 0, "QC5")

# ---------------- extra numbers stated in the text
ok([26 * 7, 27 * 6, 67 * 2, 76 * 2] == [182, 162, 134, 152], "13D Q1 list")
ok([39 * 6, 36 * 9, 96 * 3, 63 * 9, 93 * 6] == [234, 324, 288, 567, 558], "13D Q3 others")
ok(4800 + 320 + 120 + 8 == 5248 and 4800 + 160 + 240 + 8 == 5208 and 320 + 120 == 440 and 160 + 240 == 400, "c32 expansion")
ok(10 * 14 == 140 and 8 * 16 == 128, "13D Q7 examples")
ok([99 * k for k in range(2, 10)] == [198, 297, 396, 495, 594, 693, 792, 891] and all(str(99 * k)[1] == "9" and int(str(99 * k)[0]) + int(str(99 * k)[2]) == 9 for k in range(2, 10)), "c39 list")
ok(900 + 180 + 9 == 1089 and 83 - 38 == 45 and 45 // 9 == 5, "c39, c38 checks")
ok(995 - 599 == 396 and 511 - 115 == 396, "13E Q8 checks")
ok(16 * 3 + 14 * 4 == 104 and 48 + 56 == 104, "c46 check")
ok(20 + 24 == 44 and 39 == 3 * 13, "13F checks")
ok(13 + 14 + 20 + 21 == 68 and 100 * 18 + 8 == 1808, "c17, c03")
ok(8 + 24 + 13 == 45 and 22 + 2 * 14 == 50, "c12, c13")

rows=[[5, 8, 13, 21]]
while len(rows[-1]) > 1: rows.append([rows[-1][i] + rows[-1][i + 1] for i in range(len(rows[-1]) - 1)])
fib=[1, 2]
while fib[-1] < 200: fib.append(fib[-1] + fib[-2])
ok(rows[1:] == [[13, 21, 34], [34, 55], [89]] and all(v in fib for r in rows for v in r), "13B Q5 (a) all Virahanka")
print(f"All {N} checks passed.")
