"""Independent re-solve of every Chapter 13 exercise and worked example (strict review).
Does NOT import verify/ch13.py. Different methods: brute-force search instead of algebra,
step-by-step simulation of every trick, a calendar built from scratch, and numbers measured
from the SVG files (pyramid bricks, calendar cells, shape grid, magic square, products, flow, wheels)."""
import glob
import re
import sys
from itertools import permutations, product

sys.stdout.reconfigure(encoding="utf-8")
N = 0


def ok(name, got, want):
    global N
    assert got == want, f"{name}: got {got!r}, want {want!r}"
    N += 1


def run(x, steps):
    """Simulate a trick: steps are (op, k) applied in order."""
    first = x
    for op, k in steps:
        if op == "+": x += k
        elif op == "-": x -= k
        elif op == "*": x *= k
        elif op == "/": x /= k
        elif op == "-orig": x -= k * first
    return x


def constant(steps, xs=range(1, 200)):
    vals = {run(x, steps) for x in xs}
    return vals.pop() if len(vals) == 1 else None


# ---------------- 13A (simulate tricks numerically)
ok("A1", all(run(x, [("+", 5), ("*", 6), ("-", 30), ("/", 6)]) == x for x in range(1, 200)), True)
ok("A2", [constant([("+", 4), ("*", 3), ("-orig", 3)]), constant([("*", 8), ("+", 20), ("/", 4), ("-orig", 2)]),
          all(5 * (n - 2) + 10 - 4 * n == n for n in range(-50, 50))], [12, 5, True])
ok("A3", constant([("*", 4), ("+", 20), ("/", 2), ("-orig", 2)]), 10)
ok("A4", [k for k in range(200) if constant([("*", 7), ("+", k), ("/", 7), ("-orig", 1)]) in (6, 11)], [42, 77])
def meena(D, M): return run(D, [("*", 4), ("+", 5), ("*", 25), ("+", M), ("-", 9)])
decode = {meena(D, M): (D, M) for D in range(1, 32) for M in range(1, 13)}
ok("c05", decode[1924], (18, 8))
ok("A5a", [decode[a] for a in (1624, 326, 1527)], [(15, 8), (2, 10), (14, 11)])
ok("A5b", 1250 in decode, False)
def ravi(A, Fm): return run(A, [("*", 5), ("+", 3), ("*", 2), ("+", Fm), ("-", 6)])
ok("A6", (ravi(13, 5), [(A, Fm) for A in range(1, 100) for Fm in range(1, 10) if ravi(A, Fm) == 147]), (135, [(14, 7)]))
seema = [("+", 3), ("*", 4), ("-", 2), ("/", 2), ("-orig", 1)]
ok("A7", (constant(seema), constant(seema[:-1] + [("-orig", 2)])), (None, 5))
ok("A8", all((3 * (a + b) - 3 * a) / 3 == b for a in range(30) for b in range(30)), True)
ok("c04", constant([("+", 9), ("*", 4), ("-", 8), ("/", 4), ("-orig", 1)]), 7)
ok("c06", ([k for k in range(200) if constant([("*", 5), ("+", k), ("/", 5), ("-orig", 1)]) == 10],
           all(run(x, [("*", 6), ("+", 18), ("/", 3), ("-", 6)]) == 2 * x for x in range(100))), ([50], True))


# ---------------- 13B (build pyramids; search for unknowns)
def build(bottom):
    rows = [list(bottom)]
    while len(rows[-1]) > 1:
        r = rows[-1]
        rows.append([r[i] + r[i + 1] for i in range(len(r) - 1)])
    return rows
ok("B1", build([14, 6, 21])[1:], [[20, 27], [47]])
ok("B2", [(a, c) for a in range(100) for c in range(100) if build([a, 15, c])[1][0] == 34 and build([a, 15, c])[2][0] == 60], [(19, 11)])
ok("B3", [build([12, 7, 20])[-1][0], build([3.5, 6, 1.5])[-1][0], {build([x, 2 * x, 3 * x])[-1][0] / x for x in range(1, 20)}], [46, 17, {8}])
ok("B4", [(c, build([18, c, 22])[1]) for c in range(100) if build([18, c, 22])[-1][0] == 70], [(15, [33, 37])])
fib = [1, 2]
while fib[-1] < 1000: fib.append(fib[-1] + fib[-2])
P = build([5, 8, 13, 21])
ok("B5a", (P[-1][0], all(v in fib for r in P for v in r)), (89, True))
ok("B5b", {build([n, n + 1, n + 2, n + 3])[-1][0] - 8 * n for n in range(50)}, {12})
ok("B6", ({build([n, n + 1, n + 2])[-1][0] / (n + 1) for n in range(50)}, [n for n in range(100) if build([n, n + 1, n + 2])[-1][0] == 88]), ({4.0}, [21]))
ok("B7", [(x, build([5, x, 2 * x])) for x in range(100) if build([5, x, 2 * x])[-1][0] == 41], [(9, [[5, 9, 18], [14, 27], [41]])])
ok("B8", any(build([a, b, c])[-1][0] == 31 for a in range(0, 40, 2) for b in range(40) for c in range(0, 40, 2)), False)
ok("c12", [(b, c) for b in range(100) for c in range(100) if build([8, b, c])[1][0] == 20 and build([8, b, c])[-1][0] == 45], [(12, 13)])
ok("c13", [c for c in range(100) if build([9, c, 13])[-1][0] == 50], [14])
ok("c14", (build([6, 11, 4, 9])[-1][0], [x for x in range(100) if build([5, x, x, 15])[-1][0] == 104]), (60, [14]))

# ---------------- 13C (calendar built from scratch: 1st on Tuesday)
grid = {}
for d in range(1, 32):
    grid[((d + 1) // 7, (d + 1) % 7)] = d
def blocks(h, w):
    out = []
    for (r, c) in grid:
        cells = [(r + i, c + j) for i in range(h) for j in range(w)]
        if all(x in grid for x in cells):
            out.append([grid[x] for x in cells])
    return out
def plus_blocks():
    out = []
    for (r, c) in grid:
        cells = [(r - 1, c), (r, c - 1), (r, c), (r, c + 1), (r + 1, c)]
        if all(x in grid for x in cells):
            out.append(sorted(grid[x] for x in cells))
    return out
ok("C1", [sum(b) for b in blocks(2, 2) if b[0] == 22], [104])
M2 = [[11, 4, 9], [6, 8, 10], [5, 12, 7]]
ok("C2", sorted({sum(r) for r in M2} | {sum(c) for c in zip(*M2)}), [22, 24, 26])
# generic (unbounded) calendar: dates a, a+1, a+7, a+8 for any a
ok("C3", ([a for a in range(1, 40) if a + (a + 1) + (a + 7) + (a + 8) == 100], [a for a in range(1, 40) if 4 * a + 16 == 110]), ([21], []))
ok("C4", [b for b in plus_blocks() if sum(b) == 115], [[16, 22, 23, 24, 30]])
ok("C4a", all(sum(b) == 5 * b[2] for b in plus_blocks()), True)
vals = range(1, 40)
sol = [(p, q, r) for p, q, r in product(vals, vals, vals) if p + 2 * q == 25 and q + 2 * r == 33 and 2 * p + q == 23 and q + r + p == 28 and q + 2 * r == 33]
ok("C5", (sol, 2 * sol[0][0] + sol[0][2]), ([(7, 9, 12)], 26))
def complete(known, nums):
    cells = [i for i in range(9) if i not in known]
    rest = [n for n in nums if n not in known.values()]
    out = []
    for perm in permutations(rest):
        g = dict(known); g.update(zip(cells, perm))
        M = [[g[3 * i + j] for j in range(3)] for i in range(3)]
        L = M + [list(c) for c in zip(*M)] + [[M[i][i] for i in range(3)], [M[i][2 - i] for i in range(3)]]
        if len({sum(l) for l in L}) == 1: out.append(M)
    return out
ok("C6", complete({4: 12, 0: 15, 2: 11}, range(8, 17)), [[[15, 10, 11], [8, 12, 16], [13, 14, 9]]])
ok("c25", complete({4: 10, 0: 13, 1: 6}, range(6, 15)), [[[13, 6, 11], [8, 10, 12], [9, 14, 7]]])
cols = [[grid[(r, c)] for r in range(6) if (r, c) in grid] for c in range(7)]
ok("C7a", [col[i:i + 4] for col in cols for i in range(len(col) - 3) if sum(col[i:i + 4]) == 70], [[7, 14, 21, 28]])
ok("C7b", all(b[0] + b[2] + b[6] + b[8] == 4 * b[4] for b in blocks(3, 3)), True)
all_magic = complete({}, range(1, 10))
ok("C8", ({sum(m[0]) for m in all_magic}, {m[1][1] for m in all_magic}, len(all_magic)), ({15}, {5}, 8))
ok("c22", ([b for b in blocks(2, 2) if sum(b) == 88], any(sum(b) == 90 for b in blocks(2, 2))), ([[18, 19, 25, 26]], False))
ok("c23", [b for b in blocks(3, 3) if sum(b) == 135], [[7, 8, 9, 14, 15, 16, 21, 22, 23]])
shapes = [(s, c, t) for s, c, t in product(range(1, 30), repeat=3)
          if (2 * s + c, 2 * c + t, 2 * t + s, s + c + t, 2 * c + s, s + 2 * t) == (26, 20, 26, 24, 22, 26)]
ok("c24", shapes, [(10, 6, 8)])

# ---------------- 13D (brute force)
def two_one(ds):
    return {(10 * a + b) * c: (a, b, c) for a, b, c in permutations(ds) if a}
def two_two(ds):
    return max(((10 * a + b) * (10 * c + d), (10 * a + b, 10 * c + d)) for a, b, c, d in permutations(ds) if a and c)
ok("D1", (max(two_one([2, 6, 7])), sorted(two_one([2, 6, 7]))), (434, [134, 152, 162, 182, 432, 434]))
ok("D2", (max(two_one([3, 4, 8])), max(two_one([5, 6, 9]))), (344, 585))
ok("D3", (min(two_one([3, 6, 9])), two_one([3, 6, 9])[207]), (207, (6, 9, 3)))
P = {}
for a, b, c in permutations([0, 4, 7]):
    if a: P.setdefault((10 * a + b) * c, []).append((a, b, c))
ok("D4", (max(P), sorted(P[max(P)])), (280, [(4, 0, 7), (7, 0, 4)]))
ok("D5", two_two([1, 2, 3, 4])[0], 1312)
ok("D6", max(((100 * a + 10 * b + c) * d, (a, b, c, d)) for a, b, c, d in permutations([3, 5, 7, 9])), (6777, (7, 5, 3, 9)))
ok("D7", max((a * (24 - a), a) for a in range(25)), (144, 12))
ok("D8", (97 * 53, two_two([3, 5, 7, 9])), (5141, (6975, (93, 75))))
ok("c30", max(two_one([2, 5, 9])), 468)
ok("c32", two_two([2, 4, 6, 8]), (5248, (82, 64)))
ok("c28", max(two_one([4, 6, 8])), 512)

# ---------------- 13E (brute force over all numbers)
rev = lambda n: int(str(n)[::-1])
ok("E2", ((91 - rev(91)) // 9, (91 + rev(91)) // 11), (8, 10))
ok("E3", [n for n in range(10, 100) if n % 10 and abs(n - rev(n)) == 63], [18, 29, 81, 92])
ok("E4", all((n + rev(n)) % 11 == 0 and ((n + rev(n)) % 2 == 0) == ((n // 10 + n % 10) % 2 == 0) for n in range(10, 100) if n % 10), True)
s = 519 + 195 + 951
ok("E5", (s, s // 37, s % 37, s % 5), (1665, 45, 0, 0))
def t1089(n):
    d = abs(n - rev(n)); return d + int(f"{d:03d}"[::-1])
ok("E6", (t1089(831), 545 - rev(545)), (1089, 0))
ok("E7", (all(int(str(n) * 2) % 143 == 0 for n in range(100, 1000)), 643643 // 143), (True, 4501))
cands = [n for n in range(100, 1000) if n - int(f"{n:03d}"[::-1]) == 396]
ok("E8", ({n // 100 - n % 10 for n in cands}, max(cands), min(n for n in cands if "0" not in str(n))), ({4}, 995, 511))
ok("c38", [n for n in range(10, 100) if n % 10 and abs(n - rev(n)) / 9 == 5 and sum(map(int, str(n))) == 11], [38, 83])
ok("c39", {t1089(n) for n in range(100, 1000) if abs(n // 100 - n % 10) >= 2}, {1089})
ok("c40", (358358 / 7 / 11 / 13, (274 + 742 + 427) % 37, (274 + 742 + 427) // 37), (358.0, 0, 39))

# ---------------- 13F (integer search and simulation)
ok("F1", [x for x in range(-100, 100) if 5 * x - 8 == 47], [11])
ok("F2", [x for x in range(1000) if x / 2 - 15 == 25], [80])
ok("F3", [(t, 18 - t) for t in range(19) if 2 * t + 3 * (18 - t) == 44], [(10, 8)])
ok("F4", [(p, p + 26) for p in range(100) if p + 26 + 4 == 3 * (p + 4)], [(9, 35)])
ok("F5", (1 + 3 + 5 + 7, 9 + 11 + 13 + 15, all(3 * sum(range(1, 2 * n, 2)) == sum(range(2 * n + 1, 4 * n, 2)) for n in range(1, 60))), (16, 48, True))
def shake(x, p, n):
    out = []
    for _ in range(n): x = 2 * x - p; out.append(x)
    return out
ok("F6", ([x for x in range(500) if shake(x, 18, 3)[-1] == 18], shake(18, 18, 3), shake(20, 18, 3)), ([18], [18, 18, 18], [22, 26, 34]))
ok("F7", ([p / 2 for p in range(0, 40) if 120 * p / 2 - 360 - 100 == 200], [n for n in range(121) if 5 * n == 460]), ([5.5], [92]))
ok("F8", ([(a, a + 2, a + 4) for a in range(0, 200, 2) if 3 * a + 6 == 162], all(n + n + 1 + n + 2 == 3 * (n + 1) for n in range(500))), ([(52, 54, 56)], True))
ok("c46", [(a, 30 - a) for a in range(31) if 3 * a + 4 * (30 - a) == 104], [(16, 14)])
ok("c47", ([s for s in range(100) if 4 * s + 5 == 3 * (s + 5)], [b for b in range(100) if 3 * b - 12 == b + 12]), ([10], [12]))
ok("c48", (150 * 10 - 150 * 4 - 600, [c for c in range(1000) if 10 * c - 4 * c - 600 == 900], [p / 2 for p in range(60) if 200 * p / 2 - 800 - 600 == 900]), (300, [250], [11.5]))
ok("c49", [x for x in range(200) if shake(x, 40, 3)[-1] == 0], [35])
ok("QC", (constant([("*", 3), ("+", 18), ("/", 3), ("-orig", 1)]), build([5, 9, 4])[-1][0], [sum(b) for b in blocks(2, 2) if b[0] == 11], max(two_one([3, 5, 8])), (64 - 46) / 9),
   (6, 27, [60], 424, 2.0))

# ---------------- SVG measurement
def svg(n): return open(glob.glob(f"diagrams/ch13/ch13_fig{n}_*.svg")[0], encoding="utf-8").read()
def texts(s): return [(float(x), float(y), t) for x, y, t in re.findall(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>([^<]*)</text>', s)]
def num_texts(s): return [(x, y, int(t)) for x, y, t in texts(s) if t.isdigit()]
# fig02: each brick = sum of the two below (by geometry)
T = num_texts(svg("02")); rows = {}
for x, y, v in T: rows.setdefault(y, []).append((x, v))
ys = sorted(rows, reverse=True); R2 = [[v for _, v in sorted(rows[y])] for y in ys]
ok("svg02", (R2, build(R2[0])), ([[7, 5, 9], [12, 14], [26]], [[7, 5, 9], [12, 14], [26]]))
# fig05: calendar cells must match our calendar
T = num_texts(svg("05"))
cell = {v: (round((y - 80 - 22) / 44), round((x - 50) / 60)) for x, y, v in T}
ok("svg05", all(cell[d] == pos for pos, d in grid.items()), True)
s5 = svg("05")
orange = sorted(v for x, y, v in T if re.search(rf'<rect x="{x - 30:.1f}" y="{y - 22:.1f}" width="60(\.0)?" height="44(\.0)?" fill="#f6dcc4"', s5))
blue = sorted(v for x, y, v in T if re.search(rf'<rect x="{x - 30:.1f}" y="{y - 22:.1f}" width="60(\.0)?" height="44(\.0)?" fill="#dbe6f5"', s5))
ok("svg05 blocks", (orange, sum(orange), blue, sum(blue)), ([13, 14, 20, 21], 68, [9, 10, 11, 16, 17, 18, 23, 24, 25], 153))
# fig06: read shapes by position, use solved values, compare with printed totals
s6 = svg("06"); V = dict(zip("SCT", shapes[0]))
items = [("S", float(x) + 15, float(y) + 15) for x, y in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="30\.0"', s6)]
items += [("C", float(x), float(y)) for x, y in re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="16"', s6)]
items += [("T", float(p.split(",")[0]), float(p.split(",")[1]) + 17) for p in re.findall(r'<polygon points="([\d.,]+) ', s6)]
G = [[None] * 3 for _ in range(3)]
for k, x, y in items: G[round((y - 52) / 64)][round((x - 62) / 64)] = k
tot = num_texts(s6)
rowt = [v for x, y, v in sorted(tot, key=lambda t: t[1]) if x > 222]
colt = [v for x, y, v in sorted(tot) if y > 212]
ok("svg06", ([sum(V[k] for k in r) for r in G], [sum(V[G[i][j]] for i in range(3)) for j in range(3)]), (rowt, colt))
# fig07: magic square read from the picture
T = [(x, y, v) for x, y, v in num_texts(svg("07")) if y < 240 and x < 305]
M7 = [[v for x, y, v in sorted([t for t in T if round((t[1] - 65) / 70) == i])] for i in range(3)]
L = M7 + [list(c) for c in zip(*M7)] + [[M7[i][i] for i in range(3)], [M7[i][2 - i] for i in range(3)]]
ok("svg07", ({sum(l) for l in L}, M7[1][1] * 3), ({24}, 24))
# fig09: every "= product" matches the boxes on its line
s9 = texts(svg("09")); lines = {}
for x, y, t in s9: lines.setdefault(y, []).append((x, t))
checked = 0
for y, L9 in lines.items():
    L9.sort()
    for i, (x, t) in enumerate(L9):
        if t.startswith("= "):
            seg = [tt for xx, tt in L9 if x - 160 < xx < x]
            digs = [tt for tt in seg if tt.isdigit()]
            ok(f"svg09 line {y}", (10 * int(digs[0]) + int(digs[1])) * int(digs[2]), int(t[2:])); checked += 1
ok("svg09 count", checked, 6)
# fig11: forward flow values obey x2, -40
vals = [v for x, y, v in sorted(num_texts(svg("11"))) if y == 80.0]
ok("svg11", (vals, all(vals[i + 1] == (2 * vals[i] if i % 2 == 0 else vals[i] - 40) for i in range(6))), ([35, 70, 30, 60, 20, 40, 0], True))
# fig12: count wheel squares per column
s12 = svg("12"); colsq = {}
for x, y in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="15\.0"', s12): colsq[x] = colsq.get(x, 0) + 1
ok("svg12", (len(colsq), sum(colsq.values()), sum(1 for v in colsq.values() if v == 4)), (30, 104, 14))

print(f"ch13_review: {N} independent checks passed")
