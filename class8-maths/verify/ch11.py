"""Verification log for Chapter 11 (Solid Shapes, Nets and Fractals).

Every number written in chapters/ch11-solids-nets-fractals.md is checked here with exact arithmetic.
Cube nets are checked by "rolling" a cube over the net and recording which face lands on each square.
Run from class8-maths:  python verify/ch11.py
"""
import itertools
import math
import sys
from fractions import Fraction as F
from math import isqrt

sys.stdout.reconfigure(encoding="utf-8")
passed = 0


def ok(cond, label):
    global passed
    if not cond:
        raise AssertionError("FAILED: " + label)
    passed += 1


# ---------------- cube-net folding by rolling ----------------
def roll(o, d):
    D, U, N, S, E, W = o["D"], o["U"], o["N"], o["S"], o["E"], o["W"]
    if d == (1, 0):
        return dict(D=E, U=W, N=N, S=S, E=U, W=D)
    if d == (-1, 0):
        return dict(D=W, U=E, N=N, S=S, E=D, W=U)
    if d == (0, -1):
        return dict(D=N, U=S, N=U, S=D, E=E, W=W)
    if d == (0, 1):
        return dict(D=S, U=N, N=D, S=U, E=E, W=W)


def fold(cells):
    """Return {cell: cube face} by rolling, or None if two squares land on the same face."""
    cells = list(cells)
    start = cells[0]
    face = {start: "D"}
    orient = {start: dict(D="D", U="U", N="N", S="S", E="E", W="W")}
    todo = [start]
    while todo:
        c = todo.pop()
        for d in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            n = (c[0] + d[0], c[1] + d[1])
            if n in cells and n not in face:
                o = roll(orient[c], d)
                orient[n] = o
                face[n] = o["D"]
                todo.append(n)
    if len(face) != 6 or len(set(face.values())) != 6:
        return None
    return face


OPP = {"D": "U", "U": "D", "N": "S", "S": "N", "E": "W", "W": "E"}

# the six nets of Figure 11.9 (fig09) (x to the right, y down)
NETS = {
    "a": [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)],          # cross
    "b": [(0, 1), (1, 1), (2, 1), (3, 1), (0, 0), (2, 0)],          # row of 4 with squares above the 1st and 3rd
    "c": [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)],          # staircase
    "d": [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (2, 1)],          # row of 5
    "e": [(0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1)],          # 3 + 3
    "f": [(0, 0), (1, 0), (0, 1), (1, 1), (2, 1), (3, 1)],          # has a 2 x 2 block
}
VALID = {k: fold(v) is not None for k, v in NETS.items()}
ok(VALID == {"a": True, "b": False, "c": True, "d": False, "e": True, "f": False}, "c24 / fig09 which nets fold")


def count_cube_nets():
    """Count hexomino shapes (up to rotation and flip) that fold into a cube: should be 11."""
    def norm(cells):
        best = None
        for t in range(8):
            pts = []
            for x, y in cells:
                for _ in range(t % 4):
                    x, y = -y, x
                if t >= 4:
                    x = -x
                pts.append((x, y))
            mx, my = min(p[0] for p in pts), min(p[1] for p in pts)
            s = tuple(sorted((x - mx, y - my) for x, y in pts))
            best = s if best is None or s < best else best
        return best

    shapes = {norm([(0, 0)])}
    for _ in range(5):
        new = set()
        for s in shapes:
            for (x, y) in s:
                for d in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    c = (x + d[0], y + d[1])
                    if c not in s:
                        new.add(norm(list(s) + [c]))
        shapes = new
    return len(shapes), sum(1 for s in shapes if fold(s) is not None)


ok(count_cube_nets() == (35, 11), "c21 / c22 there are 35 hexominoes and 11 cube nets")

# row of three: first and third squares are opposite faces (any valid net)
for k, v in NETS.items():
    f = fold(v)
    if f:
        for (x, y) in v:
            if (x + 1, y) in v and (x + 2, y) in v:
                ok(f[(x, y)] == OPP[f[(x + 2, y)]], f"c22 row of three in net {k}")

# dice net (Figure 11.10): cross net with numbers
DICE = {(1, 0): 2, (0, 1): 3, (1, 1): 1, (2, 1): 4, (3, 1): 6, (1, 2): 5}
fd = fold(list(DICE))
pairs = sorted(tuple(sorted((DICE[a], DICE[b]))) for a in DICE for b in DICE if a < b and fd[a] == OPP[fd[b]])
ok(pairs == [(1, 6), (2, 5), (3, 4)] and all(a + b == 7 for a, b in pairs), "c25 / fig10 dice net")
# exercise 11C Q6: net "e" (3 + 3) numbered 1..6 along the cells in order
E_NUM = dict(zip(NETS["e"], [1, 2, 3, 4, 5, 6]))
fe = fold(NETS["e"])
pairs_e = sorted(tuple(sorted((E_NUM[a], E_NUM[b]))) for a in E_NUM for b in E_NUM if a < b and fe[a] == OPP[fe[b]])
ok(pairs_e == [(1, 3), (2, 5), (4, 6)], "11C Q6 opposite pairs of the 3+3 net")
# exercise 11C Q2 nets (described as grids)
Q2 = {
    "a": [(0, 0), (0, 1), (1, 1), (2, 1), (3, 1), (3, 2)],        # 1-4-1 with ends on opposite sides
    "b": [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1)],        # 2 x 3 rectangle
    "c": [(0, 0), (0, 1), (1, 1), (2, 1), (2, 2), (3, 2)],        # 1-3-2
    "d": [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (2, 3)],        # passes the quick tests but does not fold
}
ok({k: fold(v) is not None for k, v in Q2.items()} == {"a": True, "b": False, "c": True, "d": False}, "11C Q2 / fig12")

# ---------------- Section A: fractals ----------------
R = lambda n: 8 ** n
H = lambda n: sum(8 ** k for k in range(n))
ok([R(n) for n in range(4)] == [1, 8, 64, 512] and [H(n) for n in range(4)] == [0, 1, 9, 73], "c02 / c06 carpet counts")
ok(all(H(n + 1) == H(n) + R(n) for n in range(10)) and all(H(n) == (8 ** n - 1) // 7 for n in range(10)), "c06 carpet holes rule")
T = lambda n: 3 ** n
TH = lambda n: sum(3 ** k for k in range(n))
ok([T(n) for n in range(5)] == [1, 3, 9, 27, 81] and [TH(n) for n in range(5)] == [0, 1, 4, 13, 40], "c06 / 11A Q1 triangle counts")
ok(all(TH(n) == (3 ** n - 1) // 2 for n in range(10)), "triangle holes formula")
ok(all(4 ** n * 3 == 3 * 4 ** n for n in range(6)) and [3 * 4 ** n for n in range(4)] == [3, 12, 48, 192], "c06 Koch sides")
# c06 carpet side 27 cm, step 2
ok(R(2) == 64 and F(27, 9) == 3 and H(2) == 9 and 64 * 9 == 576 and 27 * 27 * F(8, 9) ** 2 == 576, "c07")
# c07 triangle area 64, step 3
ok(T(3) == 27 and TH(3) == 13 and 64 * F(3, 4) ** 3 == 27 and F(64, 4 ** 3) == 1, "c08")
# c08 Koch side 9
per = [3 * 4 ** n * F(9, 3 ** n) for n in range(4)]
ok(per == [27, 36, 48, 64] and 3 * 4 ** 2 == 48 and F(9, 9) == 1, "c09")
# Exercise 11A
ok([(3 * 4 ** n, F(27, 3 ** n), 3 * 4 ** n * F(27, 3 ** n)) for n in (1, 2, 3)] == [(12, 9, 108), (48, 3, 144), (192, 1, 192)], "11A Q2")
ok([81 * F(8, 9) ** n for n in (1, 2)] == [72, 64] and (R(1), R(2)) == (8, 64) and (F(9, 3), F(9, 9)) == (3, 1), "11A Q3")
ok(2 ** 5 == 32 and sum(2 ** k for k in range(1, 6)) == 62, "11A Q4")
ok(5 ** 3 == 125 and F(5, 9) ** 2 == F(25, 81), "11A Q5")
ok(F(3, 4) ** 2 == F(9, 16) > F(1, 2) > F(3, 4) ** 3 == F(27, 64), "11A Q6")
pk = [81 * F(4, 3) ** n for n in range(6)]
ok(pk == [81, 108, 144, 192, 256, F(1024, 3)] and pk[4] <= 300 < pk[5] and F(1024, 3) == 341 + F(1, 3), "11A Q7")
ok(H(3) == 73 == (8 ** 3 - 1) // 7 and 1 + 8 + 64 == 73, "11A Q8")

# ---------------- Section B: faces, edges, vertices ----------------
prism = lambda n: (n + 2, 2 * n, 3 * n)       # F, V, E
pyr = lambda n: (n + 1, n + 1, 2 * n)
euler = lambda f, v, e: f + v - e == 2
ok(all(euler(*prism(n)) and euler(*pyr(n)) for n in range(3, 30)), "c14 / c15 Euler for prisms and pyramids")
ok(euler(6, 8, 12), "c12 cube")
ok([prism(3), prism(5), pyr(4), pyr(6)] == [(5, 6, 9), (7, 10, 15), (5, 5, 8), (7, 7, 12)], "c16 table")
ok(prism(12) == (14, 24, 36) and pyr(12) == (13, 13, 24), "c17 12-sided base")
ok(2 - 20 + 30 == 12 and 2 - 8 + 12 == 6 and 10 + 15 - 20 == 5, "c18 Euler uses")
# Exercise 11B
ok([euler(6, 8, 12), euler(4, 4, 6), euler(8, 6, 12)] == [True] * 3, "11B Q1")
ok(prism(7) == (9, 14, 21), "11B Q3")
ok(pyr(8) == (9, 9, 16), "11B Q4")
ok(12 + 20 - 2 == 30, "11B Q5 E = 30")
ok(8 + 12 - 16 == 4, "11B Q6")
ok(24 // 3 == 8 and prism(8) == (10, 16, 24) and 16 // 2 == 8 and pyr(8) == (9, 9, 16), "11B Q7")
ok((6 - 1 + 4, 8 + 1, 12 + 4) == (9, 9, 16) and euler(9, 9, 16), "11B Q8 cube with a pyramid on top")

# ---------------- Section C: nets ----------------
ok(2 * (4 * 3 + 4 * 2 + 3 * 2) == 52, "c26 / fig11 cuboid net area")
ok(2 * F(22, 7) * 7 == 44 and 44 * 10 == 440, "c27 / fig08 cylinder net")
# Exercise 11C
ok(2 * (5 * 4 + 5 * 2 + 4 * 2) == 76, "11C Q3 cuboid 5 x 4 x 2")
ok(216 // 6 == 36 == 6 * 6, "11C Q4 cube net area 216 -> side 6")
ok(2 * F(22, 7) * F(7, 2) == 22 and 22 * 14 == 308, "11C Q5 cylinder net")
ok(6 * 6 + 4 * F(1, 2) * 6 * 5 == 96, "11C Q7 square pyramid net")

# ---------------- Section D: shortest paths ----------------
def corner(l, w, h):
    c = sorted([l * l + (w + h) ** 2, w * w + (l + h) ** 2, h * h + (l + w) ** 2])
    return c


def is_sq(n):
    return isqrt(n) ** 2 == n


ok(corner(12, 3, 2) == [169, 205, 229] and isqrt(169) == 13 and 12 + 3 + 2 == 17, "c32 / fig13 box 12 x 3 x 2")
ok(12 ** 2 + 3 ** 2 + 2 ** 2 == 157 and 12.5 ** 2 < 157 < 12.6 ** 2, "11D Q5 space diagonal 12 x 3 x 2")
ok(corner(6, 6, 6) == [180, 180, 180] and 180 == 36 * 5 and abs(6 * math.sqrt(5) - 13.42) < 0.005 and 6 * 3 == 18, "c33 cube 6")
ok(corner(15, 4, 4)[0] == 289 == 17 ** 2, "c34 hall 15 x 4 x 4")
# Exercise 11D
ok(corner(8, 4, 2) == [100, 116, 148], "11D Q1 box 8 x 4 x 2")
ok(F(4, 2) + F(6, 2) == 5 and F(10, 2) == F(10, 2), "11D Q2 centre of front face to centre of top face")
ok(corner(24, 5, 5)[0] == 676 == 26 ** 2, "11D Q3")
ok(corner(5, 4, 2) == [61, 65, 85] and 7.8 ** 2 < 61 < 7.9 ** 2, "11D Q4")
ok(12 ** 2 + 9 + 4 == 157 and 157 < 169, "11D Q5")
ok(corner(21, 12, 8)[0] == 841 == 29 ** 2, "11D Q6")
ok(next(w for w in range(1, 9) if 81 + (2 * w) ** 2 == 225) == 6 and corner(9, 6, 6)[0] == 225, "11D Q7")
ok(5 ** 2 + 12 ** 2 == 13 ** 2 and F(10, 2) == 5, "11D Q8 can")

# ---------------- Section E: projections and views ----------------
STACK = {(0, 0): 2, (1, 0): 1, (2, 0): 1, (0, 1): 1, (1, 1): 1}          # fig14: x = left-right, y = back(0)/front(1)
front = [max(STACK.get((x, y), 0) for y in range(2)) for x in range(3)]
side = [max(STACK.get((x, y), 0) for x in range(3)) for y in range(2)]
ok(front == [2, 1, 1] and side == [2, 1] and sum(STACK.values()) == 6, "c40 / fig14 views of the stack")
ok(isqrt(13 ** 2 - 5 ** 2) == 12, "c41 / fig15 rod 13 cm")
ok(isqrt(25 ** 2 - 7 ** 2) == 24 and 25 ** 2 - 7 ** 2 == 576, "11E Q2")
HM = [[3, 1, 2], [1, 1, 0]]        # back row, front row
ok([max(HM[r][c] for r in range(2)) for c in range(3)] == [3, 1, 2] and [max(r) for r in HM] == [3, 1] and sum(map(sum, HM)) == 8, "11E Q3")
ok(isqrt(10 ** 2 - 6 ** 2) == 8 and 10 * 8 == 80, "11E Q6 tilted square")


def solids_from_views(front_v, side_v):
    """All height maps (rows = side index, cols = front index), every cell >= 1, matching both views."""
    cols, rows = len(front_v), len(side_v)
    sols = []
    for hs in itertools.product(range(1, max(front_v + side_v) + 1), repeat=cols * rows):
        g = [hs[r * cols:(r + 1) * cols] for r in range(rows)]
        if [max(g[r][c] for r in range(rows)) for c in range(cols)] == front_v and [max(g[r]) for r in range(rows)] == side_v:
            sols.append(sum(hs))
    return min(sols), max(sols)


ok(solids_from_views([2, 2], [2, 2]) == (6, 8), "11E Q7")
ok(solids_from_views([3, 2, 1], [3, 2, 1]) == (12, 14), "11E Q8")

# ---------------- Section F: isometric drawing, stacks, painted cubes ----------------
STAIR = [[3, 2, 1], [2, 1, 0], [1, 0, 0]]
ok(sum(map(sum, STAIR)) == 10 and 27 - 10 == 17, "c49 / fig17 staircase")


def painted(n):
    return (8, 12 * (n - 2), 6 * (n - 2) ** 2, (n - 2) ** 3)


def painted_brute(n):
    cnt = [0, 0, 0, 0]
    for x, y, z in itertools.product(range(n), repeat=3):
        k = sum(1 for t in (x, y, z) if t in (0, n - 1))
        cnt[k] += 1
    return (cnt[3], cnt[2], cnt[1], cnt[0])


ok(all(painted(n) == painted_brute(n) for n in range(3, 8)), "c47 painted-cube rule")
ok(painted(3) == (8, 12, 6, 1) and sum(painted(3)) == 27, "c50 painted 3 x 3 x 3")
ok(4 * 3 * 2 == 24 and 3 * 2 * 2 == 12, "11F Q1, c48 / fig16 cuboid 3 x 2 x 2")
ok(sum([2, 3, 1, 2, 1, 1]) == 10, "11F Q2 height map")
ok(painted(4) == (8, 24, 24, 8) and sum(painted(4)) == 64, "11F Q3")
ok(sum(max(0, 4 - i - j) for i in range(4) for j in range(4)) == 20, "11F Q4 four-level staircase")
ok(64 - 20 == 44, "11F Q5")
ok(round(8 ** (1 / 3)) == 2 and painted(4)[3] == 8 and painted(4)[1] == 24 and 4 ** 3 == 64, "11F Q8")
ok(painted(5) == (8, 36, 54, 27) and sum(painted(5)) == 125, "11F Q7")


# hidden cubes: a cube is hidden when its top, front (+y) and right (+x) neighbours are all present
def hidden(cells):
    return sum(1 for (x, y, z) in cells if {(x, y, z + 1), (x, y + 1, z), (x + 1, y, z)} <= cells)


STACK_CELLS = {(x, y, z) for (x, y), h in STACK.items() for z in range(h)}
STAIR_CELLS = {(x, y, z) for y, row in enumerate(STAIR) for x, h in enumerate(row) for z in range(h)}
ok(hidden(STACK_CELLS) == 1 and hidden(STAIR_CELLS) == 4 and len(STAIR_CELLS) - 4 == 6, "c40 / c49 hidden cubes")
HM2 = [[2, 3, 1], [2, 1, 1]]
ok([max(HM2[r][c] for r in range(2)) for c in range(3)] == [2, 3, 1] and [max(r) for r in HM2] == [3, 2], "11F Q2 views")


def free_polycubes(n):
    def norm(cells):
        best = None
        rots = []
        # all 24 rotations of 3D space plus mirror images (48 symmetries)
        for perm in itertools.permutations(range(3)):
            for signs in itertools.product((1, -1), repeat=3):
                rots.append((perm, signs))
        for perm, signs in rots:
            pts = [tuple(signs[i] * c[perm[i]] for i in range(3)) for c in cells]
            m = [min(p[i] for p in pts) for i in range(3)]
            t = tuple(sorted(tuple(p[i] - m[i] for i in range(3)) for p in pts))
            best = t if best is None or t < best else best
        return best

    shapes = {norm([(0, 0, 0)])}
    for _ in range(n - 1):
        new = set()
        for sh in shapes:
            for c in sh:
                for d in [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]:
                    q = tuple(c[i] + d[i] for i in range(3))
                    if q not in sh:
                        new.add(norm(list(sh) + [q]))
        shapes = new
    return len(shapes)


ok(free_polycubes(3) == 2, "11F Q6 two ways to join three cubes")
ok(abs(math.sqrt(157) - 12.53) < 0.005 and abs(math.sqrt(205) - 14.32) < 0.005 and abs(math.sqrt(229) - 15.13) < 0.005, "c32 / 11D Q5 approximations")
ok(abs(math.sqrt(61) - 7.81) < 0.005 and 13.41 ** 2 < 180 < 13.42 ** 2 and 180 - 13.41 ** 2 > 13.42 ** 2 - 180 and 729 - 576 == 153 == 81 + 8 * 9 and 64 - 27 == 37, "11D Q4, c07, c08 extra values")
ok(corner(21, 12, 8) == [841, 985, 1153] and corner(24, 5, 5) == [676, 866, 866], "11D Q3, Q6 all unfoldings")

# ---------------- Summary quick check ----------------
ok(T(4) == 81 and prism(6) == (8, 12, 18) and 2 - 6 + 12 == 8 and 2 * F(22, 7) * 7 == 44 and painted(3)[1] == 12, "QC1-5")

print(f"All {passed} checks passed.")
