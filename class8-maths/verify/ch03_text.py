"""Check every Roman-numeral and base-k statement written in Chapter 3.

The general scanner (scripts/scan_arithmetic.py) cannot read \\mathrm{XLIX} or (1101)_2.
This script replaces each Roman numeral and each (digits)_k by its value, then checks
every =, <, > relation in every $...$ of the chapter.
Run from class8-maths:  python verify/ch03_text.py
"""
import re
import sys
from fractions import Fraction

sys.stdout.reconfigure(encoding="utf-8")
text = open("chapters/ch03-story-of-numbers.md", encoding="utf-8").read()

VAL = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
ROMAN = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
         (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
# numerals the chapter shows on purpose as WRONG or non-standard forms
DELIBERATE = {"IIII", "IC", "LL", "XXXX", "LXXXX", "IL", "CCCC", "CCCCXXXV"}


def to_roman(n):
    out = ""
    for v, s in ROMAN:
        while n >= v:
            out, n = out + s, n - v
    return out


def from_roman(s):
    return sum(-VAL[c] if i + 1 < len(s) and VAL[s[i + 1]] > VAL[c] else VAL[c] for i, c in enumerate(s))


problems, relations, numerals = [], 0, 0
for m in re.finditer(r"\\mathrm\{([IVXLCDM]+)\}", text):
    numerals += 1
    r = m.group(1)
    if r not in DELIBERATE and to_roman(from_roman(r)) != r:
        problems.append(f"non-standard Roman numeral {r}")


def sub_values(seg):
    seg = re.sub(r"\\mathrm\{([IVXLCDM]+)\}", lambda m: str(from_roman(m.group(1))), seg)

    def base(m):
        digits, k = m.group(1), int(m.group(2))
        if any(int(d) >= k for d in digits):
            return "BAD"                      # invalid numeral, shown on purpose in Exercise 3F Q5
        return str(int(digits, k))
    seg = re.sub(r"\((\d+)\)_(\d+)", base, seg)
    return seg


def value(part):
    p = part.replace("\\times", "*").replace("\\div", "/").replace("{,}", "").replace("\\,", "")
    p = re.sub(r"\s+", "", p)
    if not p or not re.fullmatch(r"[0-9+\-*/().]+", p) or p[0] in "*/+" or p[-1] in "*/+-":
        return None
    try:
        return eval(re.sub(r"(\d+)", r"Fraction(\1)", p), {"Fraction": Fraction})
    except Exception:
        return None


for a, b in re.findall(r"\$\$(.+?)\$\$|\$(.+?)\$", text, re.S):
    seg = (a or b).strip()
    if "\\mathrm" not in seg and not re.search(r"\(\d+\)_\d+", seg):
        continue
    seg2 = sub_values(seg)
    bits = re.split(r"(=|<|>)", seg2)
    parts, ops = bits[0::2], bits[1::2]
    vals = [value(p) for p in parts]
    for i, op in enumerate(ops):
        x, y = vals[i], vals[i + 1]
        if x is None or y is None:
            continue
        relations += 1
        if not {"=": x == y, "<": x < y, ">": x > y}[op]:
            problems.append(f"FALSE: ${seg}$  ({parts[i]} {op} {parts[i+1]})")

print(f"Checked {numerals} Roman numerals and {relations} relations involving Roman or base-k numerals.")
if problems:
    print("\n".join("  - " + p for p in problems))
    raise SystemExit(1)
print("All Roman and base-k statements are correct.")
