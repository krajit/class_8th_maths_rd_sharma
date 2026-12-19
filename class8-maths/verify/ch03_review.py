"""Strict review of Chapter 3: independent re-solve of every exercise question
(and the revised worked examples), written from scratch without importing verify/ch03.py.
Run:  python verify/ch03_review.py
"""
import itertools
import sys

sys.stdout.reconfigure(encoding="utf-8")
fails = []
n_checks = 0


def check(label, got, expected):
    global n_checks
    n_checks += 1
    if got != expected:
        fails.append(f"{label}: computed {got!r}, chapter says {expected!r}")


# ---------- independent helpers ----------
VAL = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_value(s):                     # right-to-left scan
    total, prev = 0, 0
    for ch in reversed(s):
        v = VAL[ch]
        total += -v if v < prev else v
        prev = max(prev, v)
    return total


def roman_of(n):                        # digit-by-digit table
    ones = ["", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
    tens = ["", "X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"]
    huns = ["", "C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM"]
    return "M" * (n // 1000) + huns[n // 100 % 10] + tens[n // 10 % 10] + ones[n % 10]


def is_standard(s):
    v = roman_value(s)
    return 1 <= v <= 3999 and roman_of(v) == s


def digits_in_base(n, k):
    out = []
    while n:
        n, r = divmod(n, k)
        out.append(r)
    return "".join(map(str, reversed(out))) or "0"


def value_in_base(s, k):
    assert all(int(c) < k for c in s)
    return sum(int(c) * k ** i for i, c in enumerate(reversed(s)))


def tikdi(n):                           # bindu = 1, jodi = 2, tikdi = 3 (group of three)
    return "-".join(["tikdi"] * (n // 3) + [[], ["bindu"], ["jodi"]][n % 3])


def tikdi_value(s):
    return sum({"bindu": 1, "jodi": 2, "tikdi": 3}[w] for w in s.split("-"))


def place_groups(n, places):            # greedy digits for given place values (high to low)
    out = []
    for p in places:
        q, n = divmod(n, p)
        out.append(q)
    return tuple(out)


def board_counters(n):                  # counting board: 5-counter above line + ones on line
    return sum(d // 5 + d % 5 for d in map(int, str(n)))


# ---------- worked example c07 (revised) ----------
check("c07a eight", tikdi(8), "tikdi-tikdi-jodi")
check("c07b", tikdi_value("tikdi-tikdi-tikdi-bindu"), 10)
check("c07c sum", tikdi(tikdi_value("tikdi-jodi") + tikdi_value("tikdi-tikdi-jodi")),
      "tikdi-tikdi-tikdi-tikdi-bindu")
check("c07c value", 5 + 8, 13)

# ---------- Exercise 3A ----------
check("3A Q1 17", divmod(17, 5), (3, 2))
check("3A Q1 31", divmod(31, 5), (6, 1))
check("3A Q2", 8 * 5 + 4, 44)
check("3A Q3a", tikdi(6), "tikdi-tikdi")
check("3A Q3b", tikdi(11), "tikdi-tikdi-tikdi-jodi")
check("3A Q3c", tikdi_value("tikdi-tikdi-tikdi-tikdi-tikdi-jodi"), 17)
check("3A Q5", 42 + 6, 48)
check("3A Q6 batting order", 11, 11)
s7 = tikdi_value("tikdi-tikdi-bindu") + tikdi_value("tikdi-tikdi-tikdi-jodi")
check("3A Q7a value", s7, 18)
check("3A Q7a words", tikdi(s7), "-".join(["tikdi"] * 6))
check("3A Q7b words for 25", len(tikdi(25).split("-")), 9)

# ---------- Exercise 3B ----------
for n, r in [(29, "XXIX"), (76, "LXXVI"), (140, "CXL")]:
    check(f"3B Q1 {n}", roman_of(n), r)
for r, n in [("LXXIV", 74), ("CDLV", 455), ("MCMIX", 1909)]:
    check(f"3B Q2 {r}", roman_value(r), n)
for n, r in [(4, "IV"), (99, "XCIX"), (100, "C"), (40, "XL")]:
    check(f"3B Q3 {n}", roman_of(n), r)
check("3B Q4", roman_of(roman_value("CXXVI") + roman_value("CCLXXVIII")), "CDIV")
check("3B Q5a", roman_of(1857), "MDCCCLVII")
check("3B Q5b", roman_of(1950), "MCML")
lengths = {n: len(roman_of(n)) for n in range(1, 4000)}
check("3B Q6 symbols", lengths[3888], 15)
check("3B Q6 unique longest", [n for n, L in lengths.items() if L >= 15], [3888])
check("3B Q7 x count", sum(roman_of(n).lower().count("x") for n in range(1, 25)), 22)
perms = {"".join(p) for p in itertools.permutations("IVXLC") if is_standard("".join(p))}
check("3B Q8a largest", max(perms, key=roman_value), "CLXVI")
check("3B Q8b smallest", min(perms, key=roman_value), "CXLIV")
check("3B Q8 values", (roman_value("CLXVI"), roman_value("CXLIV")), (166, 144))

# ---------- Exercise 3C ----------
check("3C Q1a", place_groups(1306, [1000, 100, 10, 1]), (1, 3, 0, 6))
check("3C Q1b", place_groups(4050, [1000, 100, 10, 1]), (4, 0, 5, 0))
check("3C Q2", 3 * 1000 + 2 * 10 + 9, 3029)
check("3C Q3a", [6 ** i for i in range(5)], [1, 6, 36, 216, 1296])
check("3C Q3b", [8 ** i for i in range(5)], [1, 8, 64, 512, 4096])
check("3C Q4", place_groups(78, [25, 5, 1]), (3, 0, 3))
check("3C Q5", place_groups(2748 + 1385, [1000, 100, 10, 1]), (4, 1, 3, 3))
check("3C Q6a max repeats in base 6", max(max(place_groups(n, [216, 36, 6, 1])) for n in range(1, 1296)), 5)
check("3C Q6b", place_groups(100, [36, 6, 1]), (2, 4, 4))
check("3C Q7", board_counters(4096), 11)
check("3C Q8", (9 * 27, 9 * 27 in [3 ** i for i in range(10)]), (243, True))

# ---------- Exercise 3D ----------
check("3D Q1a", place_groups(75, [60, 1]), (1, 15))
check("3D Q1b", place_groups(150, [60, 1]), (2, 30))
check("3D Q1c", place_groups(3661, [3600, 60, 1]), (1, 1, 1))
check("3D Q2", (4 * 60 + 25, 10 * 60 + 10), (265, 610))
check("3D Q3", place_groups(5000, [3600, 60, 1]), (1, 23, 20))
check("3D Q4a", place_groups(58, [20, 1]), (2, 18))
check("3D Q4b", place_groups(140, [20, 1]), (7, 0))
check("3D Q5", (2 * 60 + 2, 2 * 3600 + 2, 2 * 3600 + 2 * 60), (122, 7202, 7320))
check("3D Q6", place_groups(400, [360, 20, 1]), (1, 2, 0))
check("3D Q7", place_groups(86400, [3600, 60, 1]), (24, 0, 0))
check("3D Q7 misreadings", (24, 24 * 60), (24, 1440))

# ---------- Exercise 3E ----------
check("3E Q1", (7 * 10 ** 4, 9 * 100), (70000, 900))
check("3E Q2", (0 * 97, 58 + 0, 63 - 63, 0 // 12), (0, 58, 0, 0))
check("3E Q3", (sum(place_groups(999, [100, 10, 1])), len(roman_of(999)), len("999")), (27, 6, 3))
nums = [int("".join(p)) for p in itertools.permutations("03579") if p[0] != "0"]
check("3E Q4", (max(nums), min(nums)), (97530, 30579))
check("3E Q6", sum(len(str(n)) for n in range(1, 151)), 342)
check("3E Q7", (3 * 100 + 6 * 10, 360 // 36), (360, 10))

# ---------- Exercise 3F ----------
check("3F Q1", (value_in_base("111", 2), value_in_base("100101", 2)), (7, 37))
check("3F Q2", (value_in_base("342", 5), value_in_base("1000", 5)), (97, 125))
check("3F Q3", (digits_in_base(19, 2), digits_in_base(50, 2)), ("10011", "110010"))
check("3F Q4", (digits_in_base(68, 5), digits_in_base(300, 5)), ("233", "2200"))
valid = lambda s, k: all(int(c) < k for c in s)
check("3F Q5 validity", (valid("128", 5), valid("2101", 2), valid("403", 5)), (False, False, True))
check("3F Q5 value", value_in_base("403", 5), 103)
check("3F Q6a", (value_in_base("444", 5), 5 ** 3 - 1), (124, 124))
check("3F Q6b", value_in_base("1111", 2), 15)
check("3F Q7", digits_in_base(100, 8), "144")
b58 = digits_in_base(58, 2)
check("3F Q8 binary", b58, "111010")
check("3F Q8 weights", [2 ** i for i, c in enumerate(reversed(b58)) if c == "1"][::-1], [32, 16, 8, 2])
check("3F Q8 heaviest", sum(2 ** i for i in range(6)), 63)

# ---------- worked examples touched in the review ----------
check("c23 50x50 not a Roman landmark", 50 * 50 in VAL.values(), False)
check("c54 45 binary", digits_in_base(45, 2), "101101")

# ---------- summary quick-check ----------
check("Sum Q1", roman_of(1999), "MCMXCIX")
check("Sum Q2", value_in_base("1011", 2), 11)
check("Sum Q3", digits_in_base(30, 5), "110")
check("Sum Q4", place_groups(7000, [3600, 60, 1]), (1, 56, 40))
check("Sum Q5", 1 * 20 + 0, 20)

print(f"{n_checks} independent checks run")
if fails:
    print("MISMATCHES:")
    for f in fails:
        print("  -", f)
    sys.exit(1)
print("All answers agree with the chapter.")
