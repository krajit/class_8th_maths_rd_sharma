"""Independent re-solve of every Chapter 11 exercise and key example (strict review).

Does NOT import ch11.py. Methods differ on purpose:
- fractals: the shapes are actually built (lists of squares / triangles with exact Fraction coordinates, Koch curve
  with complex numbers) and the pieces, holes, areas and perimeters are measured from the geometry;
- solids: vertex and face lists are built, and edges are counted as distinct vertex pairs;
- cube nets: folded with 3D vectors (each square carries its outward normal and two in-net axes);
- shortest paths: the crossing point on the shared edge is found by ternary search (no formula used);
- projections: 3D points are projected by dropping the height, and lengths / areas are measured;
- views and stacks: cube sets are built; views by projecting the set; min / max by trying every height map;
  hidden cubes by casting rays from sample points towards the viewer; painted cubes by painting faces;
- figures: the SVG files are parsed and measured.
"""
import cmath
import itertools
import math
import os
import re
import sys
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagrams", "ch11")
good = bad = 0


def check(label, got, want):
    global good, bad
    if got == want:
        good += 1
    else:
        bad += 1
        print("MISMATCH", label, "got", got, "want", want)


def near(label, got, want, tol=0.005):
    check(label, abs(got - want) < tol, True)


# ================================================================ fractals
def carpet(n, side):
    squares, holes = [(F(0), F(0), F(side))], []
    for _ in range(n):
        new = []
        for (x, y, s) in squares:
            t = s / 3
            for i in range(3):
                for j in range(3):
                    if (i, j) == (1, 1):
                        holes.append((x + t, y + t, t))
                    else:
                        new.append((x + i * t, y + j * t, t))
        squares = new
    return squares, holes


def sier(n, tri):
    tris, holes = [tri], 0
    for _ in range(n):
        new = []
        for a, b, c in tris:
            m = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            ab, bc, ca = m(a, b), m(b, c), m(c, a)
            new += [(a, ab, ca), (ab, b, bc), (ca, bc, c)]
            holes += 1
        tris = new
    return tris, holes


def tri_area(t):
    (x1, y1), (x2, y2), (x3, y3) = t
    return abs((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)) / 2


def koch(n, side):
    pts = [0, side, side * cmath.exp(-1j * math.pi / 3)]          # clockwise, bumps go outwards
    for _ in range(n):
        new = []
        for i in range(len(pts)):
            p, q = pts[i], pts[(i + 1) % len(pts)]
            d = (q - p) / 3
            new += [p, p + d, p + d + d * cmath.exp(1j * math.pi / 3), p + 2 * d]
        pts = new
    per = sum(abs(pts[(i + 1) % len(pts)] - pts[i]) for i in range(len(pts)))
    return len(pts), per


sq, ho = carpet(2, 27)
check("c07 carpet", (len(sq), sq[0][2], len(ho), sum(s * s for _, _, s in sq)), (64, 3, 9, 576))
T0 = ((F(0), F(0)), (F(16), F(0)), (F(0), F(8)))          # area 64 (areas behave the same for any triangle)
tr, th = sier(3, T0)
check("c08 triangle", (len(tr), th, sum(tri_area(t) for t in tr)), (27, 13, 27))
for k, (n_s, per) in enumerate([koch(k, 9) for k in range(4)]):
    check(f"c09 Koch step {k} sides", n_s, [3, 12, 48, 192][k])
    near(f"c09 Koch step {k} perimeter", per, [27, 36, 48, 64][k], 1e-9)
# 11A
check("11A Q1", [(len(sier(k, T0)[0]), sier(k, T0)[1]) for k in range(5)], [(1, 0), (3, 1), (9, 4), (27, 13), (81, 40)])
for k in (1, 2, 3):
    n_s, per = koch(k, 27)
    check(f"11A Q2 step {k}", (n_s, round(per, 9)), [(12, 108), (48, 144), (192, 192)][k - 1])
for k in (1, 2):
    sq, _ = carpet(k, 9)
    check(f"11A Q3 step {k}", (len(sq), sq[0][2], sum(s * s for _, _, s in sq)), [(8, 3, 72), (64, 1, 64)][k - 1])
branches, newest = [], ["trunk"]
for step in range(1, 6):
    newest = [f"{b}.{i}" for b in newest for i in (0, 1)]
    branches += newest
check("11A Q4", (len(newest), len(branches)), (32, 62))


def cross_fractal(n):
    sqs = [(F(0), F(0), F(1))]
    for _ in range(n):
        sqs = [(x + i * s / 3, y + j * s / 3, s / 3) for (x, y, s) in sqs for (i, j) in [(0, 0), (2, 0), (1, 1), (0, 2), (2, 2)]]
    return sqs


check("11A Q5", (len(cross_fractal(3)), sum(s * s for *_, s in cross_fractal(2))), (125, F(25, 81)))
step = next(k for k in range(1, 10) if sum(tri_area(t) for t in sier(k, T0)[0]) < 32)
check("11A Q6", step, 3)
step = next(k for k in range(1, 20) if koch(k, 27)[1] > 300)
check("11A Q7", step, 5)
check("11A Q8", (len(carpet(3, 1)[1]), F(8 ** 3 - 1, 7)), (73, 73))


# ================================================================ solids
def count(verts, faces):
    edges = {frozenset((f[i], f[(i + 1) % len(f)])) for f in faces for i in range(len(f))}
    return len(faces), len(verts), len(edges)


def prism(n):
    verts = [(k, 0) for k in range(n)] + [(k, 1) for k in range(n)]
    faces = [[(k, 0) for k in range(n)], [(k, 1) for k in range(n)]] + [[(k, 0), ((k + 1) % n, 0), ((k + 1) % n, 1), (k, 1)] for k in range(n)]
    return count(verts, faces)


def pyramid(n):
    verts = [k for k in range(n)] + ["apex"]
    faces = [list(range(n))] + [[k, (k + 1) % n, "apex"] for k in range(n)]
    return count(verts, faces)


check("c16", [prism(3), prism(5), pyramid(4), pyramid(6)], [(5, 6, 9), (7, 10, 15), (5, 5, 8), (7, 7, 12)])
check("c17", (prism(12), pyramid(12)), ((14, 24, 36), (13, 13, 24)))
check("c18", (next(f for f in range(50) if f + 20 - 30 == 2), next(v for v in range(50) if 8 + v - 12 == 2), 10 + 15 - 20 == 2), (12, 6, False))
cube = prism(4)
octa_v = ["N", "S", 0, 1, 2, 3]
octa_f = [[k, (k + 1) % 4, p] for k in range(4) for p in ("N", "S")]
tet = count([0, 1, 2, 3], [list(c) for c in itertools.combinations(range(4), 3)])
check("11B Q1", [cube, tet, count(octa_v, octa_f)], [(6, 8, 12), (4, 4, 6), (8, 6, 12)])
check("11B Q1 Euler", [f + v - e for f, v, e in (cube, tet, count(octa_v, octa_f))], [2, 2, 2])
check("11B Q3", prism(7), (9, 14, 21))
check("11B Q4", pyramid(8), (9, 9, 16))
check("11B Q5", next(e for e in range(100) if 12 + 20 - e == 2), 30)
check("11B Q6", 8 + 12 - 16, 4)
n7a = next(n for n in range(3, 30) if prism(n)[2] == 24)
n7b = next(n for n in range(3, 30) if pyramid(n)[2] == 16)
check("11B Q7", (n7a, prism(n7a)[:2], n7b, pyramid(n7b)[:2]), (8, (10, 16), 8, (9, 9)))
cv = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)]
cf = [[v for v in cv if v[i] == c] for i in range(3) for c in (0, 1)]
order = lambda f: sorted(f, key=lambda v: math.atan2(sum(v) - 1.5 + v[0] * 0.01, v[1] - 0.5 + v[2] * 0.3))
top = [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]
side = [[(0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)], [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)],
        [(1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)], [(0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)]]
bottom = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]
house = [bottom] + side + [[top[i], top[(i + 1) % 4], "apex"] for i in range(4)]
check("11B Q8", count(cv + ["apex"], house), (9, 9, 16))


# ================================================================ nets (3D vector folding)
def neg(v):
    return tuple(-a for a in v)


def fold3d(cells):
    cells = list(cells)
    st = {cells[0]: ((0, 0, -1), (1, 0, 0), (0, 1, 0))}      # normal, net-x axis, net-y axis
    todo = [cells[0]]
    while todo:
        c = todo.pop()
        n, u, v = st[c]
        for (dx, dy), new in (((1, 0), (u, neg(n), v)), ((-1, 0), (neg(u), n, v)),
                              ((0, 1), (v, u, neg(n))), ((0, -1), (neg(v), u, n))):
            q = (c[0] + dx, c[1] + dy)
            if q in cells and q not in st:
                st[q] = new
                todo.append(q)
    normals = [st[c][0] for c in cells]
    return {c: st[c][0] for c in cells} if len(set(normals)) == 6 else None


def opposite_pairs(cells, labels):
    f = fold3d(cells)
    return sorted(tuple(sorted((labels[a], labels[b]))) for a, b in itertools.combinations(cells, 2) if f[a] == neg(f[b]))


# read the nets straight from the figures
def rects(name):
    txt = open(os.path.join(FIG, name), encoding="utf-8").read()
    out = []
    for m in re.finditer(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)" fill="([^"]+)"', txt):
        out.append(tuple(float(m.group(i)) for i in range(1, 5)) + (m.group(5),))
    return out[1:], txt            # drop the white background


def cells_in(rs, x0, y0, s, x1, y1):
    return [(round((x - x0) / s), round((y - y0) / s)) for x, y, w, h, _ in rs if x0 - 1 <= x < x1 and y0 - 1 <= y < y1 and abs(w - s) < 0.5]


rs, _ = rects("ch11_fig09_cube-net-test.svg")
fig09 = {}
for i, k in enumerate("abcdef"):
    col, row = i % 3, i // 3
    x0, y0 = 30 + col * 220, 30 + row * 170
    fig09[k] = cells_in(rs, x0, y0, 34, x0 + 200, y0 + 150)
check("fig09 six distinct shapes", len({frozenset(v) for v in fig09.values()}), 6)
check("c24 which fold", {k: fold3d(v) is not None for k, v in fig09.items()}, {"a": True, "b": False, "c": True, "d": False, "e": True, "f": False})
two_by_two = lambda c: any({(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)} <= set(c) for x, y in c)
row5 = lambda c: any(all((x + i, y) in c for i in range(5)) or all((x, y + i) in c for i in range(5)) for x, y in c)
check("c24 (b) passes the quick tests", (two_by_two(fig09["b"]), row5(fig09["b"])), (False, False))
check("c24 (f) has a 2x2 block, (d) a row of 5", (two_by_two(fig09["f"]), row5(fig09["d"])), (True, True))

rs, txt = rects("ch11_fig10_dice-net.svg")
nums = [(float(m.group(1)), float(m.group(2)), int(m.group(3))) for m in re.finditer(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>(\d)</text>', txt)]
dice = {(round((x - 60) / 60), round((y - 55) / 60)): n for x, y, n in nums}
check("c25 dice opposite pairs", opposite_pairs(list(dice), dice), [(1, 6), (2, 5), (3, 4)])

rs, txt = rects("ch11_fig12_exercise-nets.svg")
q2 = {k: cells_in(rs, 30 + i * 170, 30, 32, 30 + i * 170 + 160, 200) for i, k in enumerate("abcd")}
check("11C Q2", {k: fold3d(v) is not None for k, v in q2.items()}, {"a": True, "b": False, "c": True, "d": False})
check("11C Q2 (d) passes the quick tests", (two_by_two(q2["d"]), row5(q2["d"])), (False, False))
allnets = list(fig09.values()) + list(q2.values())
canon = set()
for c in allnets:
    forms = []
    for t in range(8):
        pts = []
        for x, y in c:
            for _ in range(t % 4):
                x, y = -y, x
            pts.append((-x if t >= 4 else x, y))
        mx, my = min(p[0] for p in pts), min(p[1] for p in pts)
        forms.append(tuple(sorted((x - mx, y - my) for x, y in pts)))
    canon.add(min(forms))
check("no shape repeated between Figure 11.9 and Figure 11.12", len(canon), 10)
nums = [(float(m.group(1)), float(m.group(2)), int(m.group(3))) for m in re.finditer(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*>(\d)</text>', txt)]
q6 = {(round((x - 740) / 40), round((y - 80) / 40)): n for x, y, n in nums}
check("11C Q6", opposite_pairs(list(q6), q6), [(1, 3), (2, 5), (4, 6)])

rs, _ = rects("ch11_fig11_cuboid-net.svg")
check("c26 net area from figure", round(sum(w * h for _, _, w, h, _ in rs) / 36 ** 2, 6), 52)
check("11C Q3", 2 * sum(a * b for a, b in itertools.combinations((5, 4, 2), 2)), 76)
check("11C Q4", next(e for e in range(1, 50) if 6 * e * e == 216), 6)
check("c27 / 11C Q5", (2 * F(22, 7) * 7 * 10, 2 * F(22, 7) * F(7, 2), 2 * F(22, 7) * F(7, 2) * 14), (440, 22, 308))
rs, _ = rects("ch11_fig08_cylinder-cone-nets.svg")
big = max(rs, key=lambda r: r[2])
check("fig08 rectangle is 44 by 10", F(round(big[2]), round(big[3])), F(44, 10))
check("11C Q7", 6 * 6 + 4 * F(6 * 5, 2), 96)


# ================================================================ shortest paths by ternary search
def ternary(fn, lo, hi):
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if fn(a) < fn(b):
            hi = b
        else:
            lo = a
    return fn((lo + hi) / 2)


def corner_path(dims):
    best = []
    for a, g, k in itertools.permutations(range(3)):
        L = lambda t: math.hypot(t, dims[g]) + math.hypot(dims[k] - t, dims[a])
        best.append(ternary(L, 0, dims[k]))
    return min(best)


near("c32", corner_path((12, 3, 2)), 13, 1e-6)
near("c33", corner_path((6, 6, 6)), 13.42)
near("c34", corner_path((15, 4, 4)), 17, 1e-6)
near("11D Q1", corner_path((8, 4, 2)), 10, 1e-6)
check("11D Q1 edges", 8 + 4 + 2, 14)
# Q2: centre of front face (x = 5, y = 0, z = 2) to centre of top face (x = 5, y = 3, z = 4) across the edge y = 0, z = 4
near("11D Q2", ternary(lambda t: math.hypot(t - 5, 2) + math.hypot(5 - t, 3), 0, 10), 5, 1e-6)
near("11D Q3", corner_path((24, 5, 5)), 26, 1e-6)
near("11D Q4", corner_path((5, 4, 2)), 7.81)
near("11D Q5", math.dist((0, 0, 0), (12, 3, 2)), 12.53)
check("11D Q5 shorter", math.dist((0, 0, 0), (12, 3, 2)) < corner_path((12, 3, 2)), True)
near("11D Q6", corner_path((21, 12, 8)), 29, 1e-6)
check("11D Q7", [w for w in range(1, 20) if abs(corner_path((9, w, w)) - 15) < 1e-6], [6])
r = 10 / (2 * math.pi)
helix = [(r * math.cos(t), r * math.sin(t), 12 * t / math.pi) for t in [math.pi * i / 20000 for i in range(20001)]]
near("11D Q8 helix", sum(math.dist(helix[i], helix[i + 1]) for i in range(20000)), 13, 1e-4)

# ================================================================ projections
drop = lambda p: (p[0], p[1])
A, B = (0, 0, 3), (12, 0, 8)
check("c41 rod", (math.dist(A, B), math.dist(drop(A), drop(B))), (13, 12))
A, B = (0, 0, 0), (24, 0, 7)
check("11E Q2", (math.dist(A, B), math.dist(drop(A), drop(B))), (25, 24))
card = [(0, 0, 0), (10, 0, 0), (10, 8, 6), (0, 8, 6)]
check("11E Q6 card side", math.dist(card[0], card[3]), 10)
sh = [drop(p) for p in card]
check("11E Q6 shadow area", abs(sum(sh[i][0] * sh[(i + 1) % 4][1] - sh[(i + 1) % 4][0] * sh[i][1] for i in range(4))) / 2, 80)
# 11E Q4: a tilted parallelogram still has parallel opposite sides after dropping the height
P = [(0, 0, 0), (5, 1, 2), (7, 4, 5), (2, 3, 3)]
Q = [drop(p) for p in P]
vec = lambda a, b: (b[0] - a[0], b[1] - a[1])
crossz = lambda u, v: u[0] * v[1] - u[1] * v[0]
check("11E Q4 parallel sides stay parallel", (crossz(vec(Q[0], Q[1]), vec(Q[3], Q[2])), crossz(vec(Q[1], Q[2]), vec(Q[0], Q[3]))), (0, 0))
rs, txt = rects("ch11_fig15_rod-projection.svg")
m = re.search(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" stroke="#1a2b6d" stroke-width="4"', txt)
x1, y1, x2, y2 = map(float, m.groups())
check("fig15 rod measured", (round(math.dist((x1, y1), (x2, y2)) / 22, 6), round((y1 - y2) / 22, 6), round((x2 - x1) / 22, 6)), (13, 5, 12))


# ================================================================ stacks of cubes
def cubes(hm):
    return {(x, y, z) for y, row in enumerate(hm) for x, h in enumerate(row) for z in range(h)}


def front_view(cs):
    xs = sorted({c[0] for c in cs})
    return [len({c[2] for c in cs if c[0] == x}) for x in range(min(xs), max(xs) + 1)]


def side_view(cs):           # from the right: back (y = 0) on the left
    return [len({c[2] for c in cs if c[1] == y}) for y in range(max(c[1] for c in cs) + 1)]


def visible(cs):
    """Cast rays towards the viewer (direction +1, +1, +1) from sample points on each cube's three outer faces."""
    def blocked(p):
        for t in [i * 0.05 for i in range(1, 140)]:
            q = (p[0] + t, p[1] + t, p[2] + t)
            if (math.floor(q[0]), math.floor(q[1]), math.floor(q[2])) in cs:
                return True
        return False
    seen = 0
    for (x, y, z) in cs:
        pts = []
        for a in (0.3, 0.7):
            for b in (0.3, 0.7):
                pts += [(x + a, y + b, z + 1.0001), (x + 1.0001, y + a, z + b), (x + a, y + 1.0001, z + b)]
        seen += any(not blocked(p) for p in pts)
    return seen


stack = cubes([[2, 1, 1], [1, 1, 0]])
check("c40 stack", (len(stack), front_view(stack), side_view(stack), len(stack) - visible(stack)), (6, [2, 1, 1], [2, 1], 1))
rs, _ = rects("ch11_fig14_stack-views.svg")
check("fig14 view squares (front, side, top)", (sum(1 for r in rs if 399 < r[0] < 510), sum(1 for r in rs if 569 < r[0] < 645), sum(1 for r in rs if 709 < r[0] < 820)), (4, 3, 5))
stair = cubes([[3, 2, 1], [2, 1, 0], [1, 0, 0]])
check("c49 staircase", (len(stair), len(stair) - visible(stair), 27 - len(stair)), (10, 4, 17))
txt = open(os.path.join(FIG, "ch11_fig17_staircase.svg"), encoding="utf-8").read()
check("fig17 heights in top view add to 10", sum(int(t) for t in re.findall(r'fill="#1f3b73">(\d)</text>', txt)), 10)
txt = open(os.path.join(FIG, "ch11_fig16_isometric.svg"), encoding="utf-8").read()
check("fig16 / c48 cubes drawn", txt.count('fill="#dbe6f5"'), 12)
hm = cubes([[3, 1, 2], [1, 1, 0]])
check("11E Q3", (len(hm), front_view(hm), side_view(hm)), (8, [3, 1, 2], [3, 1]))


def minmax(front, side, top_full):
    res = []
    for hs in itertools.product(range(0, max(front) + 1), repeat=len(front) * len(side)):
        g = [hs[r * len(front):(r + 1) * len(front)] for r in range(len(side))]
        if top_full and min(hs) == 0:
            continue
        if [max(g[r][c] for r in range(len(side))) for c in range(len(front))] == front and [max(row) for row in g] == side:
            res.append(sum(hs))
    return min(res), max(res)


check("11E Q7", minmax([2, 2], [2, 2], True), (6, 8))
check("11E Q8", minmax([3, 2, 1], [3, 2, 1], True), (12, 14))
check("11F Q1", len(cubes([[2] * 4] * 3)), 24)
q = cubes([[2, 3, 1], [2, 1, 1]])
check("11F Q2", (len(q), front_view(q), side_view(q)), (10, [2, 3, 1], [3, 2]))


def painted(n):
    cnt = {}
    for x, y, z in itertools.product(range(n), repeat=3):
        faces = 0
        for d in [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]:
            q = (x + d[0], y + d[1], z + d[2])
            faces += not all(0 <= c < n for c in q)       # the neighbour is outside, so that face was painted
        cnt[faces] = cnt.get(faces, 0) + 1
    return tuple(cnt.get(k, 0) for k in (3, 2, 1, 0))


check("c50", painted(3), (8, 12, 6, 1))
check("11F Q3", painted(4), (8, 24, 24, 8))
s4 = cubes([[max(0, 4 - i - j) for i in range(4)] for j in range(4)])
check("11F Q4 / Q5", (len(s4), 64 - len(s4)), (20, 44))


def rotations():
    mats = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            M = [[signs[i] if perm[i] == j else 0 for j in range(3)] for i in range(3)]
            det = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
                   + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
            if det == 1:
                mats.append(M)
    return mats


ROT = rotations()
shapes = set()
for trio in itertools.combinations(list(itertools.product(range(3), repeat=3)), 3):
    adj = lambda a, b: sum(abs(a[i] - b[i]) for i in range(3)) == 1
    a, b, c = trio
    if sum([adj(a, b), adj(b, c), adj(a, c)]) < 2:
        continue
    forms = []
    for M in ROT:
        pts = [tuple(sum(M[i][j] * p[j] for j in range(3)) for i in range(3)) for p in trio]
        mn = [min(p[i] for p in pts) for i in range(3)]
        forms.append(tuple(sorted(tuple(p[i] - mn[i] for i in range(3)) for p in pts)))
    shapes.add(min(forms))
check("11F Q6 (24 rotations, no mirror)", len(shapes), 2)
check("11F Q7", painted(5), (8, 36, 54, 27))
n8 = next(n for n in range(2, 20) if painted(n)[3] == 8)
check("11F Q8", (n8, n8 ** 3, painted(n8)[1]), (4, 64, 24))

# ================================================================ other figures
txt = open(os.path.join(FIG, "ch11_fig01_sierpinski-carpet.svg"), encoding="utf-8").read()
check("fig01 filled squares 1 + 8 + 64", txt.count('fill="#dbe6f5"'), 73)
txt = open(os.path.join(FIG, "ch11_fig02_sierpinski-triangle.svg"), encoding="utf-8").read()
check("fig02 filled triangles 1 + 3 + 9 + 27", txt.count('fill="#f6dcc4"'), 40)
txt = open(os.path.join(FIG, "ch11_fig03_koch-snowflake.svg"), encoding="utf-8").read()
check("fig03 Koch corners", [len(m.split()) for m in re.findall(r'<polygon points="([^"]+)"', txt)], [3, 12, 48])
txt = open(os.path.join(FIG, "ch11_fig04_midpoint-triangles.svg"), encoding="utf-8").read()
tris = [[tuple(map(float, p.split(","))) for p in m.split()] for m in re.findall(r'<polygon points="([^"]+)"', txt)]
sides = [math.dist(t[i], t[(i + 1) % 3]) for t in tris for i in range(3)]
check("fig04 four triangles, 12 equal sides (to 0.3 px)", (len(tris), len(sides), max(sides) - min(sides) < 0.3), (4, 12, True))
txt = open(os.path.join(FIG, "ch11_fig05_faces-edges-vertices.svg"), encoding="utf-8").read()
check("fig05 three hidden edges", txt.count("stroke-dasharray"), 3)
txt = open(os.path.join(FIG, "ch11_fig06_prisms-pyramids.svg"), encoding="utf-8").read()
labels = re.findall(r"F = (\d+), V = (\d+), E = (\d+)", txt)
check("fig06 labels", [tuple(map(int, t)) for t in labels], [prism(3), prism(5), pyramid(4), pyramid(6)])
rs, txt = rects("ch11_fig13_ant-on-box.svg")
net = sorted((r for r in rs if r[0] > 500), key=lambda r: r[1])
check("fig13 net is 12 by (3 + 2)", [(round(r[2] / 24), round(r[3] / 24)) for r in net], [(12, 3), (12, 2)])

# ================================================================ quick check
check("summary quick check", (len(sier(4, T0)[0]), prism(6), 2 - 6 + 12, 2 * F(22, 7) * 7, painted(3)[1]), (81, (8, 12, 18), 8, 44, 12))

print(f"{good} re-solves agree, {bad} disagree.")
sys.exit(1 if bad else 0)
