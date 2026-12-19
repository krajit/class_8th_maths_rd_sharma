"""Recompute every purely numeric equality/inequality written in a chapter's maths.

Usage (from class8-maths):  python scripts/scan_arithmetic.py chapters/ch02-powers-and-exponents.md
Scans every $...$ and $$...$$ expression, evaluates numeric parts exactly (Fractions) and
reports any relation (=, <, >, \\le, \\ge, \\ne, \\approx) that is false.
"""
import re
import sys
from fractions import Fraction

sys.stdout.reconfigure(encoding="utf-8")
PATH = sys.argv[1]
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
DIVREM = re.compile(r"^(\d+)\s*\\div\s*(\d+)\s*=\s*(\d+)\s*\\text\{\s*(?:r|remainder)\s*\}\s*(\d+)$")
for a, b in math_segments:
    seg = (a or b).strip()
    m = DIVREM.match(seg)
    if m:                                   # "a \div b = q \text{ remainder } r": check a = bq + r, 0 <= r < b
        A, B, Q, R = map(int, m.groups())
        checked += 1
        if not (A == B * Q + R and 0 <= R < B):
            fails.append(f"DIVISION WITH REMAINDER: ${seg}$ is wrong")
        continue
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
print(f"{PATH}: checked {checked} numeric relations in {len(math_segments)} maths expressions.")


if fails:
    print("PROBLEMS FOUND:")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("No arithmetic problems found.")
