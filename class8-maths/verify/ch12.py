"""Verification log for Chapter 12 (Averages and Line Graphs).

Every number written in chapters/ch12-averages-and-line-graphs.md is checked here with exact fractions.
Run from class8-maths:  python verify/ch12.py
"""
import sys
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
passed = 0


def ok(cond, label):
    global passed
    if not cond:
        raise AssertionError("FAILED: " + label)
    passed += 1


def mean(xs):
    return F(sum(xs), len(xs))


def median(xs):
    s = sorted(xs)
    n = len(s)
    return F(s[n // 2]) if n % 2 else F(s[n // 2 - 1] + s[n // 2], 2)


def dist_sums(xs, c):
    return sum(c - x for x in xs if x < c), sum(x - c for x in xs if x > c)


def fmean(table):
    return F(sum(x * f for x, f in table), sum(f for _, f in table))


def fmedian(table):
    data = [x for x, f in table for _ in range(f)]
    return median(data)


# ---------------- A. mean as a balance point
ok(mean([2, 5, 6, 11]) == 6 and dist_sums([2, 5, 6, 11], 6) == (5, 5), "c02 / c04 / fig01")
ok(all(dist_sums([2, 5, 6, 11], c)[0] != dist_sums([2, 5, 6, 11], c)[1] for c in [F(k, 10) for k in range(0, 130)] if c != 6), "c03 only one centre")
ok(28 - (3 + 8 + 9) == 8 and mean([3, 8, 9, 8]) == 7 and dist_sums([3, 8, 9], 7) == (4, 3), "c05")
ok(mean(list(range(15, 36))) == 25 and len(range(15, 36)) == 21 and sum(range(15, 36)) == 525, "c06")
# 12A
ok(mean([7, 12, 9, 15, 7]) == 10 and dist_sums([7, 12, 9, 15, 7], 10) == (7, 7), "12A Q1")
ok(mean([4, 8, 10, 14]) == 9 and dist_sums([4, 8, 10, 14], 9) == (6, 6), "12A Q2")
ok(mean(range(1, 31)) == F(31, 2) and mean(range(2, 61, 2)) == 31 and mean(range(5, 151, 5)) == F(155, 2), "12A Q3")
ok(48 - (5 + 6 + 6 + 9 + 12) == 10 and dist_sums([5, 6, 6, 9, 12], 8) == (7, 5), "12A Q4")
ok(mean([1, 4, 10]) == 5 and dist_sums([1, 4, 10], 5) == (5, 5) and dist_sums([1, 4, 10], 6) == (7, 4), "12A Q5")
ok(mean([7, 8, 9]) == 8 and mean([2, 10, 12]) == 8, "12A Q6")
ok(mean([18, 22, 25, 31, 34]) == 26 and dist_sums([18, 22, 25, 31, 34], 26) == (13, 13), "12A Q7")
ok(mean([2, 4]) == 3 and mean([5, 5, 5, 5, 10]) == 6 and mean([10, 20]) == 15, "12A Q8")

# ---------------- B. how the mean changes
ok(mean([4, 6, 7, 9, 9]) == 7 and mean([4, 6, 7, 9, 9, 13]) == 8, "c09 / fig02")
xs = [3, 8, 11, 6, 7]
ok(mean([x + 4 for x in xs]) == mean(xs) + 4 and mean([5 * x for x in xs]) == 5 * mean(xs), "c10 algebra check")
ok(F(5 * 32 + 50, 6) == 35 and F(6 * 35 + 35, 7) == 35, "c12")
ok(F(416, 10) + 5 == F(466, 10) and F(389, 10) - F(4, 10) == F(385, 10), "c13")
snacks = [10, 12, 12, 15, 16, 19]
ok(mean(snacks) == 14 and mean([F(3, 2) * x for x in snacks]) == 21 and [F(3, 2) * x for x in snacks] == [15, 18, 18, F(45, 2), 24, F(57, 2)], "c14")
d = [6, 9, 10, 12, 13]
ok(mean(d) == 10 and mean(d + [7, 13]) == 10 and mean(d + [8, 8, 14]) == 10, "c15")
# 12B
ok(F(5 * 20 + 26, 6) == 21, "12B Q1")
ok(F(35, 2) + 4 == F(43, 2), "12B Q2")
ok(mean([480] * 12) + 35 - 10 == 505 and mean([x + 25 for x in [480] * 12]) == 505, "12B Q3")
ok(mean([12, 15, 18, 21, 24]) == 18 and mean([36, 45, 54, 63, 72]) == 54 and mean([4, 5, 6, 7, 8]) == 6, "12B Q4")
e = [11, 14, 15, 18, 22]
ok(mean(e) == 16 and mean(e + [10, 22]) == 16 and mean(e + [13, 15, 20]) == 16, "12B Q5")
ok(mean(e + [10, 25]) == F(115, 7) and F(115, 7) != 16, "12B Q6 counterexample")
ok(2 * 18 + 3 == 39, "12B Q7")
ok(10 * 42 - 9 * 40 == 60, "12B Q8")

# ---------------- C. median, unknowns, corrections
ok(F(55, 2) * 8 == 220 and 34 + 12 + 45 + 27 + 8 + 51 + 19 == 196 and 220 - 196 == 24, "c20")
ok(F(364, 10) * 25 == 910 and 910 - (82 - 28) == 856 and F(856, 25) == F(3424, 100), "c21")
m = [12, 15, 18, 21, 25, 30, 33]
ok(median(m) == 21 and median(m + [40]) == 23 and median(m + [10]) == F(39, 2) and median(m + [21]) == 21 and median(m[:-1]) == F(39, 2), "c22")
sal = [8000, 9000, 9000, 10000, 64000]
ok(mean(sal) == 20000 and median(sal) == 9000 and sum(1 for s in sal if s < 20000) == 4, "c23 / fig03")
# 12C
ok(median([13, 7, 22, 9, 18, 30, 11]) == 13, "12C Q1")
ok(F(29, 2) * 6 == 87, "12C Q2")
ok(12 * 6 - (9 + 14 + 6 + 11 + 16) == 16 and mean([9, 14, 6, 11, 16, 16]) == 12, "12C Q3")
ok(F(524, 10) * 30 == 1572 and F(1572 - 36, 30) == F(512, 10) and 95 - 59 == 36 and F(36, 30) == F(12, 10), "12C Q4")
q5 = [14, 19, 23, 27, 31, 36, 42, 45]
ok(median(q5) == 29 and median(q5 + [29]) == 29 and median(q5 + [10, 50]) == 29, "12C Q5 (a), (b)")
ok(all(median(q5[:i] + q5[i + 1:]) != 29 for i in range(8)), "12C Q5 (c) impossible")
ok(median([1, 2, 3, 4, 5][1:]) == F(7, 2) and median([1, 3, 3, 3, 5][1:]) == 3, "12C Q6 (a)")
ok(median([1, 2, 3, 4, 5, 10, 11]) == 4 and median([1, 2, 2, 10, 11]) == 2 and median([1, 2, 2]) == 2, "12C Q6 (b)")
ok(median([1, 2, 3, 4]) == F(5, 2) and median([1, 2, 3]) == 2 and median([1, 2, 2, 2, 5]) == 2 and median([1, 2, 2, 2]) == 2, "12C Q6 (c)")
q7 = [45, 48, 50, 52, 55, 6]
ok(mean(q7) == F(256, 6) and round(float(mean(q7)), 1) == 42.7 and median(q7) == 49, "12C Q7")
ok(7 * 15 - 6 * 14 == 21, "12C Q8")

# ---------------- D. frequency tables
goals = [(0, 4), (1, 7), (2, 8), (3, 6), (4, 3), (5, 2)]
ok(sum(f for _, f in goals) == 30 and sum(x * f for x, f in goals) == 63 and fmean(goals) == F(21, 10) and fmedian(goals) == 2, "c28 / fig04")
ok(mean([0, 1, 2, 3, 4, 5]) == F(5, 2), "c28 common mistake")
ok([sum(f for _, f in goals[:k + 1]) for k in range(6)] == [4, 11, 19, 25, 28, 30], "c28 running totals")
shoes = [(4, 3), (5, 7), (6, 10), (7, 12), (8, 5), (9, 3)]
ok(sum(f for _, f in shoes) == 40 and sum(x * f for x, f in shoes) == 258 and fmean(shoes) == F(645, 100) and fmedian(shoes) == F(13, 2), "c29")
ok([sum(f for _, f in shoes[:k + 1]) for k in range(6)] == [3, 10, 20, 32, 37, 40], "c29 running totals")
# 12D
t1 = [(1, 5), (2, 9), (3, 4), (4, 2)]
ok(fmean(t1) == F(43, 20) and fmedian(t1) == 2, "12D Q1")
t2 = [(2, 3), (3, 5), (4, 8), (5, 3), (6, 1)]
ok(fmean(t2) == F(37, 10) and fmedian(t2) == 4 and sum(x * f for x, f in t2) == 74, "12D Q2")
t3 = [(4, 3), (6, 6), (8, 5), (10, 4), (12, 2)]
ok(sum(f for _, f in t3) == 20 and sum(x * f for x, f in t3) == 152 and fmean(t3) == F(38, 5) and fmedian(t3) == 8, "12D Q3")
k = next(k for k in range(50) if fmean([(0, 6), (1, k), (2, 5), (3, 3)]) == F(5, 4))
ok(k == 6 and 6 + 6 + 5 + 3 == 20, "12D Q4")
t5 = [(1, 9), (2, 8), (3, 4), (4, 3), (5, 1)]
ok(sum(f for _, f in t5) == 25 and sum(x * f for x, f in t5) == 54 and fmean(t5) == F(216, 100) and fmedian(t5) == 2, "12D Q5")
ok(mean([1, 2, 3, 4, 5]) == 3, "12D Q6 wrong method")

# ---------------- E. line graphs
temp = {6: 18, 7: 19, 8: 21, 9: 23, 10: 26, 11: 28, 12: 30, 13: 31, 14: 31, 15: 30, 16: 28, 17: 25, 18: 21}
ch = {h: temp[h + 1] - temp[h] for h in range(6, 18)}
ok(max(temp.values()) == 31 and [h for h in temp if temp[h] == 31] == [13, 14], "c35 maximum")
ok(max(ch.values()) == 3 and [h for h in ch if ch[h] == 3] == [9], "c35 steepest rise 9-10 am")
ok(min(ch.values()) == -4 and [h for h in ch if ch[h] == -4] == [17], "c35 steepest fall 5-6 pm")
ok(temp[12] - temp[6] == 12 and temp[8] == 21 and F(temp[9] + temp[10], 2) == F(49, 2) and max(temp.values()) - min(temp.values()) == 13, "c35 readings")
ok(all(ch[h] > 0 for h in range(6, 13)) and -4 < -3 and abs(-4) > 3, "12E Q7 (b), (d)")
ok(temp[16] == 28 and [h for h in temp if temp[h] == 30] == [12, 15], "12E Q2")
m1 = [6, 14, 19, 31, 38, 44, 57, 63, 72, 83]
m2 = [9, 15, 26, 30, 41, 52, 58, 70, 81, 86]
per1 = [m1[0]] + [m1[i] - m1[i - 1] for i in range(1, 10)]
per2 = [m2[0]] + [m2[i] - m2[i - 1] for i in range(1, 10)]
ok(per1 == [6, 8, 5, 12, 7, 6, 13, 6, 9, 11] and per1.index(max(per1)) == 6 and per1.count(13) == 1, "c36 Match 1 best over is the 7th")
ok(per2 == [9, 6, 11, 4, 11, 11, 6, 12, 11, 5] and per2.index(max(per2)) == 7 and per2.count(12) == 1, "c36 Match 2 best over is the 8th")
ok([i + 1 for i in range(10) if m1[i] > m2[i]] == [4] and (m1[-1], m2[-1]) == (83, 86), "c36 / 12E Q5")
bi, bu = [120, 95, 88, 104, 130, 142], [60, 82, 90, 78, 55, 48]
cb = [b - a for a, b in zip(bi, bi[1:])]
ok([i for i in range(6) if bu[i] > bi[i]] == [2] and cb == [-25, -7, 16, 26, 12] and cb.index(26) == 3 and [i for i in range(6) if bi[i] == 2 * bu[i]] == [0], "12E Q5 (bicycle/bus)")
h = {8: 124, 9: 129, 10: 134, 11: 140, 12: 148, 13: 154, 14: 157}
inc = {a: h[a + 1] - h[a] for a in range(8, 14)}
ok(max(inc.values()) == 8 and [a for a in inc if inc[a] == 8] == [11] and min(inc.values()) == 3 and h[14] - h[8] == 33 and F(33, 6) == F(11, 2), "c37 / fig07")
bus = {"7:00": 0, "7:30": 18, "8:00": 40, "8:30": 40, "9:00": 70, "9:30": 92, "10:00": 105}
v = list(bus.values())
steps = [v[i + 1] - v[i] for i in range(6)]
ok(steps == [18, 22, 0, 30, 22, 13] and steps.index(30) == 3 and steps.count(30) == 1 and 30 * 2 == 60, "12E Q4 fastest half hour")
ok(v[1] == 18 and v[-1] == 105 and F(105, 3) == 35 and F(105, F(5, 2)) == 42, "12E Q1 / Q4")
rice = [42, 38, 45, 40, 52, 68, 75]
rinc = [rice[i + 1] - rice[i] for i in range(6)]
ok(rinc == [-4, 7, -5, 12, 16, 7] and max(rinc) == 16 and rinc.index(16) == 4 and sum(rice) == 360 and round(float(mean(rice)), 1) == 51.4, "12E Q3")
pond = [180, 172, 160, 141, 118, 152]
pinc = [pond[i + 1] - pond[i] for i in range(5)]
ok(pinc == [-8, -12, -19, -23, 34] and min(pinc) == -23 and pinc.index(-23) == 3 and 180 - 118 == 62, "12E Q6")

# ---------------- F. spreadsheets, misleading graphs, strips, mean grid
marks = {"Anu": [34, 41, 45, 38], "Bilal": [28, 35, 40, 33], "Charu": [45, 39, 48, 44], "Dev": [31, 30, 27, 35], "Esha": [40, 44, 36, 41]}
tot = {k: sum(v) for k, v in marks.items()}
ok(tot == {"Anu": 158, "Bilal": 136, "Charu": 176, "Dev": 123, "Esha": 161} and max(tot, key=tot.get) == "Charu", "c43 totals")
cols = [mean([v[i] for v in marks.values()]) for i in range(4)]
ok(cols == [F(356, 10), F(378, 10), F(392, 10), F(382, 10)], "c43 / 12F column averages")
ok(marks["Dev"][1] == 30 and marks["Bilal"][1] == 35 and marks["Esha"][2] == 36, "c43 / 12F Q1 cells")
ok(cols[0] < cols[1] and (sum(marks[n][2] for n in marks) + 37 - 27) / F(5) == F(412, 10), "12F Q3, Q4 (D5 corrected 27 -> 37)")
ok(F(580, 520) == F(29, 26) and round(float(F(60, 520)) * 100, 1) == 11.5 and F(80, 20) == 4, "c44 / fig10")
ok(F(800, 200) == 4 and round(float(F(600, 9200)) * 100, 1) == 6.5, "12F Q5")
ok([b - a for a, b in zip([2000, 2010, 2015, 2020, 2025], [2010, 2015, 2020, 2025])] == [10, 5, 5, 5], "12F Q6")
strip = {"sleep": 18, "school and homework": 17, "play": 6, "meals": 4, "travel": 3}
ok(sum(strip.values()) == 48 and [F(b, 2) for b in strip.values()] == [9, F(17, 2), 3, 2, F(3, 2)] and F(18, 48) == F(3, 8), "12F Q7")
grid = [[10, 3, 8], [5, 7, 9], [6, 11, 4]]
lines = grid + [list(c) for c in zip(*grid)] + [[grid[i][i] for i in range(3)], [grid[i][2 - i] for i in range(3)]]
ok(all(mean(l) == 7 for l in lines) and len({x for r in grid for x in r}) == 9, "12F Q8 mean grid")


# ---------------- extra values quoted in the text
ok(median([2, 5, 6, 11]) == F(11, 2) and F(2 + 11, 2) == F(13, 2) and F(24, 4) == 6, "c01 / c02 median 5.5, halfway 6.5")
ok(10 * 50 + 25 == 525, "c06 pairing")
ok(F(54, 25) == F(216, 100) and F(364, 10) - F(54, 25) == F(3424, 100), "c21 rule")
ok(per2.index(12) == 7, "c36 (b)")
ok(F(25, 20) == F(5, 4) and F(19 + 6, 14 + 6) == F(5, 4), "12D Q4 check")
ok(sum(v[0] for v in marks.values()) == 178 and sum(v[1] for v in marks.values()) == 189 and sum(v[3] for v in marks.values()) == 191 and sum(v[2] for v in marks.values()) == 196, "c43 / 12F column sums")

ok(mean(m) == 22 and mean(m[:-1] + [330]) == F(451, 7) and median(m[:-1] + [330]) == 21, "c18 33 -> 330")

# ---------------- summary quick check
ok(mean([4, 9, 11, 16]) == 10 and 15 + 6 == 21 and median([3, 8, 8, 12, 20, 25]) == 10 and fmean([(1, 3), (2, 4), (3, 3)]) == 2, "QC")

print(f"All {passed} checks passed.")
