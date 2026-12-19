"""Strict review of Chapter 5: independent re-solve of every exercise question and worked example,
written from scratch without importing verify/ch05.py.

Method (different from verify/ch05.py): no digit-sum or alternating-sum shortcuts are used to decide
divisibility; every claim is checked by actual division (divmod) or by exhaustive search, and
cryptarithms are solved by looping over the numbers themselves instead of letter permutations.
Run:  python verify/ch05_review.py
"""
import itertools
import sys

sys.stdout.reconfigure(encoding="utf-8")
fails, n = [], 0
W = range(-60, 61)


def check(label, got, want):
    global n
    n += 1
    if got != want:
        fails.append(f"{label}: computed {got!r}, chapter says {want!r}")


def divisors_of(x, cands):
    return [d for d in cands if x % d == 0]


def parity(x):
    return "even" if x % 2 == 0 else "odd"


def kind(pred, xs):
    vals = [pred(*x) for x in xs]
    return "always" if all(vals) else ("never" if not any(vals) else "sometimes")


def root(x):
    """digital root via repeated division by 10 (no str)."""
    while x >= 10:
        s = 0
        while x:
            x, d = divmod(x, 10)
            s += d
        x = s
    return x


def digits(x):
    return [int(c) for c in str(x)]


def distinct(*ds):
    return len(set(ds)) == len(ds)


# ================= Worked examples, Section A =================
check("c04", [parity(357 + 129), parity(248 * 135), parity(581 - 236), parity(77 * 93), parity(6 * 405 + 3)],
      ["even", "even", "odd", "odd", "odd"])
pairs = list(itertools.product(W, W))
check("c05a", kind(lambda p, q: (6 * p + 4 * q) % 2 == 0, pairs), "always")
check("c05b", kind(lambda k: (k * k + k) % 2 == 0, [(k,) for k in W]), "always")
check("c05c", kind(lambda t: (4 * t + 9) % 2 == 0, [(t,) for t in W]), "never")
check("c05d", kind(lambda a, b: (3 * a + 3 * b) % 2 == 0, pairs), "sometimes")
check("c06a", [x for x in range(1, 200) if x + (x + 1) + (x + 2) == 114], [37])
check("c06b", [x for x in range(-200, 200) if 4 * x + 6 == 75], [])
totals = {sum(s * k for s, k in zip((1,) + sg, range(1, 11))) for sg in itertools.product((1, -1), repeat=9)}
check("c07 never 0", 0 in totals, False)
check("c07 smallest positive", min(t for t in totals if t > 0), 1)

# ================= Exercise 5A =================
check("5A Q1", [parity(4617 + 2385), parity(9024 - 3571), parity(135 * 77), parity(68 * 391), parity(sum(range(1, 14, 2)))],
      ["even", "odd", "odd", "even", "odd"])
nn = 7
check("5A Q2a", [2 * nn + 1, 2 * nn + 3, 2 * nn + 5], [15, 17, 19])
check("5A Q2b neighbours of 2n+1", (2 * nn, 2 * nn + 2), (14, 16))
check("5A Q3a", kind(lambda x, y: (8 * x + 6 * y) % 2 == 0, pairs), "always")
check("5A Q3b", kind(lambda p: (2 * p + 5) % 2 == 0, [(p,) for p in W]), "never")
check("5A Q3c", kind(lambda t: (7 * t + t) % 2 == 0, [(t,) for t in W]), "always")
check("5A Q3d", kind(lambda m, k: (3 * m + 2 * k) % 2 == 0, pairs), "sometimes")
check("5A Q3e", kind(lambda k: ((k + 1) * (k + 2)) % 2 == 0, [(k,) for k in W]), "always")
check("5A Q4", [(x, x + 1, x + 2) for x in range(200) if 3 * x + 3 == 141], [(46, 47, 48)])
check("5A Q5", [tuple(range(x, x + 8, 2)) for x in range(1, 100, 2) if sum(range(x, x + 8, 2)) == 96], [(21, 23, 25, 27)])
amounts = {2 * a + 4 * b + 10 * c for a in range(40) for b in range(20) for c in range(8)}
check("5A Q6", (55 in amounts, 56 in amounts), (False, True))
t7 = {sum(s * k for s, k in zip((1,) + sg, range(1, 8))) for sg in itertools.product((1, -1), repeat=6)}
check("5A Q7a 0 reachable", 0 in t7, True)
check("5A Q7a given way", 1 + 2 - 3 + 4 - 5 - 6 + 7, 0)
t8 = {sum(s * k for s, k in zip((1,) + sg, range(1, 9))) for sg in itertools.product((1, -1), repeat=7)}
check("5A Q7b 5 not reachable", 5 in t8, False)
check("5A Q8a", all(sum(range(x, x + 5)) % 5 == 0 for x in W), True)
check("5A Q8b", any(sum(range(x, x + 4)) % 4 == 0 for x in range(-500, 500)), False)

# ================= Section B =================
check("c11 22 = 6*3 + 4", divmod(22, 6), (3, 4))
check("c11 list", [x for x in range(30) if x % 6 == 4], [4, 10, 16, 22, 28])
check("c13 30", (30 % 6, 30 % 10, 30 % 60 == 0), (0, 0, False))
check("c14", divmod(16 + 23, 6), (6, 3))
quads = [(a, b) for a in range(1, 40) for b in range(1, 40)]
check("c15a", kind(lambda a, b: (4 * a + 10 * b) % 2 == 0, quads), "always")
check("c15b", kind(lambda a, b: (5 * a + 5 * b) % 10 == 0, quads), "sometimes")
check("c15c", kind(lambda k: (3 * k + 1) % 3 == 0, [(k,) for k in range(200)]), "never")
check("c15d", kind(lambda k: (12 * k) % 8 == 0, [(k,) for k in range(1, 50)]), "sometimes")
check("c16", ((853 + 1270) % 8, (1270 - 853) % 8, 853 % 8, 1270 % 8), (3, 1, 5, 6))
check("c17", [x for x in range(1, 50) if x % 5 == 2 and x % 7 == 3], [17])
check("5B Q1", (1339 % 13, (2100 - 35) % 7, (360 * 17) % 9), (0, 0, 0))
check("5B Q2", [x for x in range(30) if x % 7 == 5][:4], [5, 12, 19, 26])
check("5B Q3a", kind(lambda a, b: (7 * a - 7 * b) % 14 == 0, quads), "sometimes")
check("5B Q3b", kind(lambda a, b: (4 * a + 6 * b) % 4 == 0, quads), "sometimes")
check("5B Q3c", kind(lambda k: (15 * k) % 5 == 0, [(k,) for k in range(200)]), "always")
check("5B Q3d", kind(lambda k: (2 * k + 1) % 4 == 0, [(k,) for k in range(200)]), "never")
check("5B Q3e", kind(lambda k: (4 * k + 2) % 2 == 0, [(k,) for k in range(200)]), "always")
check("5B Q4a", (761 + 2390 + 1108) % 6, 5)
check("5B Q4b", 6 - (761 + 2390 + 1108) % 6, 1)
check("5B Q5", all((x - y) % 8 == 0 for x in range(5, 400, 8) for y in range(5, 400, 8)), True)
check("5B Q6", [x for x in range(1, 61) if x % 4 == 1 and x % 5 == 3], [13, 33, 53])
check("5B Q6 general", all((x - 13) % 20 == 0 for x in range(1, 2000) if x % 4 == 1 and x % 5 == 3), True)
check("5B Q7a", all((4 * a * 6 * b) % 24 == 0 for a, b in quads), True)
check("5B Q7b", kind(lambda a, b: (4 * a + 6 * b) % 10 == 0, quads), "sometimes")
check("5B Q8", [x for x in range(101, 200) if x % 6 == 3 and x % 8 == 3 and x % 10 == 3], [123])

# ================= Section C =================
table = {46280: [2, 4, 5, 8, 10], 317915: [5], 709136: [2, 4, 8], 25750: [2, 5, 10], 100244: [2, 4]}
for k, v in table.items():
    check(f"c23 {k}", divisors_of(k, [2, 4, 5, 8, 10]), v)
check("c24", [d for d in range(10) if (48204 + 10 * d) % 8 == 0], [2, 6])
check("c25", (4316 % 8, 4316 % 4), (4, 0))
check("5C Q1", (7 * 1000 + 3 * 100 + 0 * 10 + 6, 100 * 4 + 7), (7306, 407))
check("5C Q2", [divisors_of(x, [2, 5, 10]) for x in (3450, 872915, 60008)], [[2, 5, 10], [5], [2]])
check("5C Q3", [divisors_of(x, [4, 8]) for x in (713524, 903146, 46280)], [[4], [], [4, 8]])
check("5C Q4", ([d for d in range(10) if (3708 + 10 * d) % 4 == 0], [d for d in range(10) if (3708 + 10 * d) % 8 == 0]),
      ([0, 2, 4, 6, 8], [2, 6]))
check("5C Q5", all(((1000 * a + 100 * b + 10 * c + d) % 5 == 0) == (d in (0, 5))
                   for a in range(1, 10) for b in range(10) for c in range(10) for d in range(10)), True)
check("5C Q6", [divmod(x, 8) for x in (113416, 52750, 602104)], [(14177, 0), (6593, 6), (75263, 0)])
check("5C Q7", (all((x % 16 == 0) == ((x % 10000) % 16 == 0) for x in range(0, 300000, 7)), divmod(563248, 16)),
      (True, (35203, 0)))
best = max(x for x in range(1000, 10000) if x % 8 == 0 and distinct(*digits(x)))
check("5C Q8a", best, 9872)
check("5C Q8b", [x for x in range(1, 100000) if x % 4 == 0 and all(d % 2 == 1 for d in digits(x))], [])

# ================= Section D =================
check("c28", divmod(352, 9), (39, 1))
check("c30 example", root(738465), 6)
check("c31", [(407268 % 3, 407268 % 9), (85412 % 3, 85412 % 9), (631302 % 3, 631302 % 9)], [(0, 0), (2, 2), (0, 6)])
check("c32", ([d for d in range(10) if (52071 + 100 * d) % 9 == 0], [d for d in range(10) if (52071 + 100 * d) % 3 == 0]),
      ([3], [0, 3, 6, 9]))
check("c33", (347 * 26, root(9032) == root(root(347) * root(26))), (9022, False))
check("c34", min(x for x in range(1000, 10000) if x % 9 == 0 and distinct(*digits(x))), 1026)
check("5D Q1", [(x % 3 == 0, x % 9 == 0) for x in (5814, 72031, 31503, 861543)],
      [(True, True), (False, False), (True, False), (True, True)])
check("5D Q2", [x % 9 for x in (6247, 50006, 999998)], [1, 2, 8])
check("5D Q3", [root(738465), root(99999)], [6, 9])
check("5D Q4a", [d for d in range(10) if (20614 + 1000 * d) % 9 == 0], [5])
check("5D Q4b", [d for d in range(10) if (4702 + 10 * d) % 3 == 0], [2, 5, 8])
r7 = [x for x in range(1, 300) if root(x) == 7]
r8 = [y for y in range(1, 300) if root(y) == 8]
check("5D Q5", ({root(x + y) for x in r7 for y in r8}, {root(x * y) for x in r7 for y in r8}), ({6}, {2}))
check("5D Q6", (538 * 47, root(25186) == root(root(538) * root(47))), (25286, False))
check("5D Q7", all(((100 * a + 10 * b + c) % 3 == 0) == ((a + b + c) % 3 == 0)
                   for a in range(1, 10) for b in range(10) for c in range(10)), True)
check("5D Q8a", all((int("".join(p)) - x) % 9 == 0 for x in range(1, 5000, 3) for p in itertools.permutations(str(x))), True)
check("5D Q8b", sorted({d for d in range(10) for p in itertools.permutations([3, 5, 6, d]) if p[0] and
                         int("".join(map(str, p))) % 9 == 0}), [4])

# ================= Section E =================
check("c37 52736", 52736 % 11, 2)
check("c40", [x % 11 for x in (729883, 350428, 91817)], [0, 1, 0])
check("c41", [d for d in range(10) if (60352 + 1000 * d) % 11 == 0], [6])
check("c42", (123552 % 72, 361350 % 45, 361350 % 36 == 0, 361350 % 66), (0, 0, False, 0))
check("c43", [x for x in range(6000, 7000) if x // 10 % 10 == 4 and x % 45 == 0], [6345, 6840])
check("5E Q1", [x % 11 for x in (4939, 82073, 616374)], [0, 2, 0])
check("5E Q2", [x % 6 == 0 for x in (7452, 3190, 8091)], [True, False, False])
check("5E Q3", [5206 % 11, 73415 % 11], [3, 1])
check("5E Q4", [d for d in range(10) if (8027 + 100 * d) % 11 == 0], [3])
check("5E Q5", divisors_of(102360, [15, 18, 24, 40, 45]), [15, 24, 40])
check("5E Q6 Ritu", all(x % 30 == 0 for x in range(1, 10000) if x % 3 == 0 and x % 10 == 0), True)
check("5E Q6 Rahul", [x for x in range(1, 100) if x % 4 == 0 and x % 10 == 0 and x % 40 != 0][0], 20)
check("5E Q7", [x for x in range(30000, 40000) if (x // 10) % 100 == 86 and x // 10000 == 3 and x % 72 == 0], [36864])
check("5E Q8", all((1001 * a + 110 * b) % 11 == 0 for a in range(1, 10) for b in range(10)), True)

# ================= Section F =================
check("c48", all((10 * a + b) + (10 * b + a) == 11 * (a + b) for a in range(10) for b in range(10)), True)
check("c49", [x for x in range(10, 100) if x + int(str(x)[::-1]) == 121 and x - int(str(x)[::-1]) == 27], [74])
res = set()
for x in range(100, 1000):
    a, b, c = digits(x)
    if abs(a - c) >= 2:
        y = int(str(x)[::-1])
        d = abs(x - y)
        res.add(d + int(str(d).zfill(3)[::-1]))
check("c50", res, {1089})
# c51 XY + YX = ZXZ, by looping over XY
sol = []
for xy in range(10, 100):
    X, Y = divmod(xy, 10)
    if Y == 0:
        continue
    s = xy + 10 * Y + X
    if 100 <= s <= 999:
        Z, X2, Z2 = digits(s)
        if X2 == X and Z2 == Z and distinct(X, Y, Z):
            sol.append(s)
check("c51", sol, [121])
sol = [ab for ab in range(10, 100) if 100 <= ab * ab <= 999 and ab * ab % 100 == ab
       and distinct(ab // 10, ab % 10, ab * ab // 100)]
check("c52", sol, [25])
check("5F Q1", ((64 + 46) // 11, (92 - 29) // 9), (10, 7))
check("5F Q2", 852 - 258, 594)
check("5F Q3", [x for x in range(11, 100) if x % 10 and x + int(str(x)[::-1]) == 99], [18, 27, 36, 45, 54, 63, 72, 81])
check("5F Q4", [x for x in range(10, 100) if x - int(str(x)[::-1].lstrip("0") or "0") == 63 and sum(digits(x)) == 11], [92])
sol = [to for to in range(10, 100) if 100 <= 2 * to <= 999 and digits(2 * to)[0] == to % 10
       and digits(2 * to)[1] == digits(2 * to)[2] and distinct(to // 10, to % 10, digits(2 * to)[1])]
check("5F Q5a", sol, [61])
sol = [kl for kl in range(10, 100) if 100 <= 3 * kl <= 999 and digits(3 * kl)[1] == digits(3 * kl)[2] == kl % 10
       and distinct(kl // 10, kl % 10, digits(3 * kl)[0])]
check("5F Q5b", sol, [85])
sol = [ab for ab in range(10, 100) if 100 <= 7 * ab <= 999 and digits(7 * ab)[0] == digits(7 * ab)[1]
       and digits(7 * ab)[2] == ab % 10 and distinct(ab // 10, ab % 10, digits(7 * ab)[0])]
check("5F Q6", sol, [95])
check("5F Q7", [x for x in range(100, 1000) if x - int(str(x)[::-1]) == 396 and digits(x)[0] + digits(x)[2] == 10
                and sum(digits(x)) == 16], [763])
sol = [(A, B, C) for A in range(1, 10) for B in range(1, 10) for C in range(1, 10) if distinct(A, B, C)
       and 11 * A + 11 * B + 11 * C == 100 * A + 10 * B + C]
check("5F Q8", sol, [(1, 9, 8)])

# ================= Summary =================
check("QC", (513276 % 4, 8215 % 9, 9284 % 11, parity(357 * 91 + 2), 83 - 38), (0, 7, 0, "odd", 45))

if fails:
    print("\n".join("FAIL " + f for f in fails))
    print(f"{len(fails)} of {n} checks FAILED")
    sys.exit(1)
print(f"All {n} independent re-solve checks passed.")
