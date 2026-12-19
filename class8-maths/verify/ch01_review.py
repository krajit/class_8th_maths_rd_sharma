"""Independent review of Chapter 1 (written for the reviewer pass).

Part 1: scans EVERY $...$ / $$...$$ expression in the chapter and recomputes every
        purely numeric equality / inequality chain (e.g. "$16^2 + 63^2 = 256 + 3969 = 4225$").
Part 2: re-solves every exercise question from scratch, by brute force where possible,
        and compares with the answer written in the solution card.

Run from class8-maths:  python verify/ch01_review.py
"""
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
from fractions import Fraction

PATH = "chapters/ch01-squares-and-cubes.md"
text = open(PATH, encoding="utf-8").read()
fails = []

# ------------------------------------------------------------------ Part 1
def to_python(expr):
    e = expr
    e = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e)
    e = e.replace("\\times", "*").replace("\\div", "/").replace("\\cdot", "*")
    e = e.replace("\\,", "").replace("\\ ", "").replace("\\left", "").replace("\\right", "")
    e = e.replace("{", "(").replace("}", ")").replace("^", "**")
    e = e.replace("₹", "")
    e = re.sub(r"\s+", "", e)
    return e


SAFE = re.compile(r"^[0-9+\-*/().]+$")


def value(part):
    p = to_python(part)
    if not p or not SAFE.match(p) or p[0] in "*/+" or p[-1] in "*/+-":
        return None
    if p.startswith("-") and not p.startswith("-("):
        return None                        # "-3 = 117" style running subtraction: skip
    p = re.sub(r"(\d+\.\d+|\d+)", lambda m: f"Fraction('{m.group(1)}')", p)
    try:
        return eval(p, {"Fraction": Fraction})
    except Exception:
        return None


math_segments = re.findall(r"\$\$(.+?)\$\$|\$(.+?)\$", text, re.S)
checked = 0
for a, b in math_segments:
    seg = (a or b).strip()
    rel = re.split(r"(=|<|>|\\le|\\ge|\\ne|\\approx)", seg)
    parts, ops = rel[0::2], rel[1::2]
    if not ops:
        continue
    vals = [value(p) for p in parts]
    for i, op in enumerate(ops):
        x, y = vals[i], vals[i + 1]
        if x is None or y is None:
            continue
        good = {"=": x == y, "<": x < y, ">": x > y, "\\le": x <= y, "\\ge": x >= y,
                "\\ne": x != y, "\\approx": abs(x - y) / max(abs(y), 1) < Fraction(1, 100)}[op]
        checked += 1
        if not good:
            fails.append(f"ARITHMETIC: ${seg}$  ->  {parts[i].strip()} {op} {parts[i+1].strip()} is false")
print(f"Part 1: checked {checked} numeric relations in {len(math_segments)} maths expressions.")

# ------------------------------------------------------------------ Part 2 helpers (independent of verify/ch01.py)
squares = {k * k: k for k in range(0, 2000)}
cubes = {k ** 3: k for k in range(0, 200)}
sq = lambda n: n in squares
cu = lambda n: n in cubes


def least_mult(n, test):
    return next(k for k in range(1, 10 ** 6) if test(n * k))


def least_div(n, test):
    return next(k for k in range(2, n + 1) if n % k == 0 and test(n // k))


def check(label, computed, written):
    if computed != written:
        fails.append(f"EXERCISE {label}: computed {computed!r} but solution says {written!r}")
    else:
        print(f"  ok {label}: {written!r}")


print("Part 2: exercises re-solved independently")
# 1A
check("1A-Q1", [n for n in (3528, 7921, 12000, 4357, 90000) if not sq(n)], [3528, 12000, 4357])
check("1A-Q2", [263 ** 2 % 10, 1517 ** 2 % 10, 8064 ** 2 % 10], [9, 9, 6])
check("1A-Q3", ["odd" if n ** 2 % 2 else "even" for n in (731, 1046, 999)], ["odd", "even", "odd"])
check("1A-Q4", [len(str(n ** 2)) - len(str(n ** 2).rstrip("0")) for n in (3000, 450)], [6, 2])
check("1A-Q5", [n for n in range(201, 300) if sq(n)], [225, 256, 289])
check("1A-Q6", sq(26), False)
check("1A-Q7", sorted({(10 * a + 5) ** 2 % 100 for a in range(1000)}), [25])
check("1A-Q8a", [n for n in (48, 49, 63, 64) if sum(n % d == 0 for d in range(1, n + 1)) % 2], [49, 64])
state = [False] * 121
for s in range(1, 121):
    for b in range(s, 121, s):
        state[b] = not state[b]
check("1A-Q8b", [b for b in range(1, 121) if state[b]], [1, 4, 9, 16, 25, 36, 49, 64, 81, 100])
# 1B
check("1B-Q1", sum(range(1, 40, 2)), 400)
check("1B-Q2", next(k for k in range(1, 100) if sum(range(1, 2 * k, 2)) == 144), 12)
check("1B-Q3", len(range(52 ** 2 + 1, 53 ** 2)), 104)
tri = [k * (k + 1) // 2 for k in range(1, 30)]
check("1B-Q4", [(tri[i], tri[i + 1]) for i in range(28) if tri[i] + tri[i + 1] == 64], [(28, 36)])
check("1B-Q5", (26 ** 2 + 168 ** 2 == 170 ** 2), True)
check("1B-Q6", [28 ** 2 + 45 ** 2 == 53 ** 2, 10 ** 2 + 24 ** 2 == 27 ** 2], [True, False])
check("1B-Q7", [(a, b) for a in range(1, 145) for b in range(a, 145) if a * a + b * b == 145 ** 2 and b == 145 - 2], [(24, 143)])
check("1B-Q8", sum(range(21, 50, 2)), 525)
# 1C
def sub_odd(n):
    k, steps = 1, 0
    while n >= k:
        n, k, steps = n - k, k + 2, steps + 1
    return (steps, n == 0)
check("1C-Q1", [sub_odd(121), sub_odd(90)], [(11, True), (9, False)])
check("1C-Q2", [squares.get(n) for n in (2304, 3249, 8281)], [48, 57, 91])
check("1C-Q3", (least_mult(1960, sq), squares[1960 * least_mult(1960, sq)]), (10, 140))
check("1C-Q4", (least_div(6300, sq), squares[6300 // least_div(6300, sq)]), (7, 30))
check("1C-Q5", (squares[1369], 4 * squares[1369] * 45), (37, 6660))
check("1C-Q6", squares[1521], 39)
check("1C-Q7", next(n for n in range(1, 10 ** 5) if sq(n) and all(n % d == 0 for d in (8, 12, 18))), 144)
# 1D
fl = lambda n: max(k for k in range(0, 2000) if k * k <= n)
check("1D-Q1", [(fl(n), fl(n) + 1) for n in (40, 130, 555)], [(6, 7), (11, 12), (23, 24)])
check("1D-Q2", [min(range(20), key=lambda k: abs(k - n ** 0.5)) for n in (90, 150)], [9, 12])
check("1D-Q3", (2000 - fl(2000) ** 2, fl(2000)), (64, 44))
up = lambda n: min(k for k in range(0, 2000) if k * k >= n)
check("1D-Q4", (up(5000) ** 2 - 5000, up(5000)), (41, 71))
check("1D-Q5", sum(1 for n in range(1000, 10000) if sq(n)), 68)
check("1D-Q6", (800 - fl(800) ** 2, (fl(800) + 1) ** 2 - 800), (16, 41))
check("1D-Q7", (Fraction(14, 10) ** 2 < 2 < Fraction(15, 10) ** 2, abs(2 ** 0.5 - 1.4) < abs(2 ** 0.5 - 1.5)), (True, True))
# 1E
check("1E-Q1", [11 ** 3, 15 ** 3, 20 ** 3], [1331, 3375, 8000])
check("1E-Q2", [n for n in (21, 34, 105) if n ** 3 % 2], [21, 105])
check("1E-Q3", [73 ** 3 % 10, 1452 ** 3 % 10, 9999 ** 3 % 10], [7, 8, 9])
check("1E-Q4", [list(range(s, s + 10, 2)) for s in range(1, 200, 2) if sum(range(s, s + 10, 2)) == 125], [[21, 23, 25, 27, 29]])
check("1E-Q5", (len(str(40 ** 3)) - len(str(40 ** 3).rstrip("0")), cu(500)), (3, False))
cubes_list = [k ** 3 for k in range(1, 12)]
lvl1 = [cubes_list[i + 1] - cubes_list[i] for i in range(10)]
check("1E-Q6", lvl1[5:8], [127, 169, 217])
check("1E-Q7", [n for n in range(1, 1001) if sq(n) and cu(n)], [1, 64, 729])
painted = [sum(v in (0, 5) for v in (x, y, z)) for x in range(6) for y in range(6) for z in range(6)]
check("1E-Q8", (len(painted), painted.count(0), painted.count(3), painted.count(1)), (216, 64, 8, 96))
# 1F
check("1F-Q1", [cubes.get(n) for n in (19683, 42875, 85184)], [27, 35, 44])
check("1F-Q2", cu(1188), False)
check("1F-Q3", (least_mult(2000, cu), cubes[2000 * least_mult(2000, cu)]), (4, 20))
check("1F-Q4", (least_div(8640, cu), cubes[8640 // least_div(8640, cu)]), (5, 12))
check("1F-Q5", [cubes.get(54872), cubes.get(148877)], [38, 53])
side = next(s for s in range(1, 1000) if s % 6 == 0 and s % 4 == 0 and s % 3 == 0)
check("1F-Q6", (side, side ** 3 // 72), (12, 24))
check("1F-Q7", [(k, 2 * k, 3 * k) for k in range(1, 100) if k * 2 * k * 3 * k == 6000], [(10, 20, 30)])
# worked examples whose answers are single facts
check("c10b", [b for b in range(1, 51) if sum(b % d == 0 for d in range(1, b + 1)) % 2], [1, 4, 9, 16, 25, 36, 49])
check("c33", next(t for t in range(2, 2881) if 2880 % t == 0 and sq(2880 // t)), 5)
check("c58", least_mult(1568, cu), 14)
check("c59", next(s for s in range(1, 100) if s % 4 == 0 and s % 2 == 0) ** 3 // 16, 4)
# summary quick-check
check("S-Q1", (sq(24389), cu(24389)), (False, True))
check("S-Q4", least_mult(3087, cu), 3)

print()
if fails:
    print("PROBLEMS FOUND:")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("Review: no problems found.")
