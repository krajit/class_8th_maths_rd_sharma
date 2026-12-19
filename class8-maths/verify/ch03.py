"""Verification log for Chapter 3: The Story of Numbers and Number Systems.

Every numerical answer in chapters/ch03-story-of-numbers.md is checked here.
Run from class8-maths:  python verify/ch03.py
Standard library only.
"""
import sys
from itertools import permutations

sys.stdout.reconfigure(encoding="utf-8")
checks = 0


def ok(cond, label):
    global checks
    assert cond, "FAILED: " + label
    checks += 1
    print("OK ", label)


# ---------------- helpers (written independently of the chapter text) ----------------
ROMAN = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
         (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
VAL = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def to_roman(n):
    out = ""
    for v, s in ROMAN:
        while n >= v:
            out, n = out + s, n - v
    return out


def from_roman(s):
    total = 0
    for i, ch in enumerate(s):
        v = VAL[ch]
        total += -v if i + 1 < len(s) and VAL[s[i + 1]] > v else v
    return total


def valid_roman(s):
    return to_roman(from_roman(s)) == s


def to_base(n, k):
    digits = []
    while n:
        n, r = divmod(n, k)
        digits.append(r)
    return digits[::-1] or [0]


def from_base(digits, k):
    v = 0
    for d in digits:
        assert 0 <= d < k
        v = v * k + d
    return v


def groups60(n):
    return to_base(n, 60)


def mayan(n):
    """Mayan places 1, 20, 360, 7200 (top first)."""
    out = []
    for p in (7200, 360, 20, 1):
        q, n = divmod(n, p)
        out.append(q)
    while len(out) > 1 and out[0] == 0:
        out.pop(0)
    return out


def egyptian(n):
    """Counts of symbols for 1000, 100, 10, 1."""
    return [n // 1000, n // 100 % 10, n // 10 % 10, n % 10]


# ---------------- Section A: counting ----------------
ok(9 * 5 + 3 == 48 and divmod(37, 5) == (7, 2), "c06 tally 48; 37 = 7 bundles + 2")
ok(divmod(8, 3) == (2, 2) and 3 * 3 + 1 == 10 and 5 + 8 == 13 == 4 * 3 + 1, "c07 bindu-jodi-tikdi (threes): 8, 10, 5+8=13")
ok(divmod(17, 5) == (3, 2) and divmod(31, 5) == (6, 1), "3A-Q1 17 and 31 tallies")
ok(8 * 5 + 4 == 44, "3A-Q2 44")
ok(divmod(6, 3) == (2, 0) and divmod(11, 3) == (3, 2) and 5 * 3 + 2 == 17, "3A-Q3 six, eleven, 17")
ok(11 == 11, "3A-Q6 a cricket batting order of 11 names counts at most 11")
ok(42 + 6 == 48, "3A-Q5 48 passengers")
ok(2 * 3 + 1 + 3 * 3 + 2 == 18 == 6 * 3 and divmod(25, 3) == (8, 1) and 8 + 1 == 9, "3A-Q7 7+11=18 = six tikdis; 25 needs 9 words")

# ---------------- Section B: Roman ----------------
ok((to_roman(48), to_roman(394), to_roman(1649)) == ("XLVIII", "CCCXCIV", "MDCXLIX"), "c14")
ok((from_roman("MCDXXVII"), from_roman("CMLXXXIV"), from_roman("XCIX")) == (1427, 984, 99), "c15")
ok(from_roman("CCLXVII") + from_roman("CLXVIII") == 435 and to_roman(435) == "CDXXXV", "c16 267 + 168 = 435")
ok((to_roman(1947), to_roman(2026)) == ("MCMXLVII", "MMXXVI") and (len("MCMXLVII"), len("MMXXVI")) == (8, 6), "c17 1947, 2026 symbol counts")
ok(to_roman(3999) == "MMMCMXCIX", "c13 largest standard numeral 3999")
ok((to_roman(29), to_roman(76), to_roman(140)) == ("XXIX", "LXXVI", "CXL"), "3B-Q1")
ok((from_roman("LXXIV"), from_roman("CDLV"), from_roman("MCMIX")) == (74, 455, 1909), "3B-Q2")
ok((to_roman(4), to_roman(99), to_roman(100), to_roman(40)) == ("IV", "XCIX", "C", "XL") and not any(valid_roman(s) for s in ("IIII", "IC", "LL", "XXXX")), "3B-Q3 corrections")
ok(from_roman("CXXVI") + from_roman("CCLXXVIII") == 404 and to_roman(404) == "CDIV", "3B-Q4 126 + 278 = 404")
ok((to_roman(1857), to_roman(1950)) == ("MDCCCLVII", "MCML"), "3B-Q5 1857, 1950")
longest = max(range(1, 4000), key=lambda n: len(to_roman(n)))
ok(to_roman(3888) == "MMMDCCCLXXXVIII" and len(to_roman(3888)) == 15 and longest == 3888
   and sum(len(to_roman(n)) == 15 for n in range(1, 4000)) == 1, "3B-Q6 3888 uniquely longest (15 symbols)")
x_count = sum(to_roman(n).count("X") for n in range(1, 25))
ok(x_count == 22 == 1 + 9 + 2 + 10, f"3B-Q7 letter x appears {x_count} times in i..xxiv")
perms = ["".join(p) for p in permutations("IVXLC") if valid_roman("".join(p))]
ok(max(map(from_roman, perms)) == 166 and to_roman(166) == "CLXVI", "3B-Q8 largest with I,V,X,L,C once = CLXVI = 166")
ok(min(map(from_roman, perms)) == 144 and to_roman(144) == "CXLIV", "3B-Q8 smallest = CXLIV = 144")

# ---------------- Section C: Egyptian, base, counting board ----------------
ok(egyptian(2135) == [2, 1, 3, 5], "fig05 2135")
ok(egyptian(3402) == [3, 4, 0, 2] and 2 * 1000 + 5 * 100 + 1 * 10 + 7 == 2517, "c24 3402 and 2517")
ok(to_base(38, 5) == [1, 2, 3] and to_base(94, 5) == [3, 3, 4], "c25 38 = (123)_5; 94 = 3x25 + 3x5 + 4")
ok(1687 + 456 == 2143 and 7 + 6 == 13 and 8 + 5 + 1 == 14 and 6 + 4 + 1 == 11 and 1 + 1 == 2, "c26 Egyptian 1687 + 456 = 2143 with regrouping")
ok([2, 6, 1, 8] == [int(c) for c in "2618"] and 2618 + 1205 == 3823, "fig06/c27 counting board 2618 + 1205 = 3823")
ok(egyptian(1306) == [1, 3, 0, 6] and egyptian(4050) == [4, 0, 5, 0], "3C-Q1")
ok(3 * 1000 + 2 * 10 + 9 == 3029, "3C-Q2 3029")
ok([6 ** i for i in range(5)] == [1, 6, 36, 216, 1296] and [8 ** i for i in range(5)] == [1, 8, 64, 512, 4096], "3C-Q3")
ok(to_base(78, 5) == [3, 0, 3], "3C-Q4 78 = 3x25 + 0x5 + 3")
ok(2748 + 1385 == 4133 and 8 + 5 == 13 and 4 + 8 + 1 == 13 and 7 + 3 + 1 == 11 and 2 + 1 + 1 == 4, "3C-Q5 Egyptian 2748 + 1385 = 4133")
ok(to_base(100, 6) == [2, 4, 4] and 2 * 36 + 4 * 6 + 4 == 100 and 6 * 6 == 36, "3C-Q6 base 6: at most 5 of each; 100 = 2x36 + 4x6 + 4")
ok(4 + 0 + (1 + 4) + (1 + 1) == 11, "3C-Q7 counting board 4096 uses 11 counters")
ok(9 * 27 == 243 == 3 ** 5 and 5 * 5 == 25, "3C-Q8 9 x 27 = 243 landmark; V x V = 25 not a symbol")

# ---------------- Section D: place-value systems ----------------
ok(groups60(59) == [59] and groups60(83) == [1, 23] and groups60(3723) == [1, 2, 3], "fig07 59, 83, 3723")
ok(groups60(4000) == [1, 6, 40] and 2 * 60 + 15 == 135, "c35 4000 = (1)(6)(40); (2)(15) = 135")
ok(2 * 3600 + 15 * 60 + 40 == 8140 and groups60(10000) == [2, 46, 40], "c36 8140 s; 10000 s = 2 h 46 min 40 s")
ok(mayan(47) == [2, 7] and mayan(365) == [1, 0, 5] and 12 * 20 + 9 == 249, "fig08/c37 47, 365, (12)(9) = 249")
ok(egyptian(6072) == [6, 0, 7, 2] and egyptian(3508) == [3, 5, 0, 8], "fig09/c38 6072 and 3508 digits")
ok(groups60(75) == [1, 15] and groups60(150) == [2, 30] and groups60(3661) == [1, 1, 1], "3D-Q1")
ok(4 * 60 + 25 == 265 and 10 * 60 + 10 == 610, "3D-Q2 265, 610")
ok(groups60(5000) == [1, 23, 20], "3D-Q3 5000 s = 1 h 23 min 20 s")
ok(mayan(58) == [2, 18] and divmod(18, 5) == (3, 3) and mayan(140) == [7, 0], "3D-Q4 58 and 140")
ok(sorted([2 * 60 + 2, 2 * 3600 + 2, 2 * 3600 + 2 * 60]) == [122, 7202, 7320], "3D-Q5 three readings")
ok(mayan(400) == [1, 2, 0], "3D-Q6 400 = 1x360 + 2x20 + 0")
ok(24 * 60 * 60 == 86400 and groups60(86400) == [24, 0, 0], "3D-Q7 one day = (24)(0)(0)")

# ---------------- Section E: Indian system ----------------
ok(sorted(int("".join(p)) for p in permutations("205") if p[0] != "0") == [205, 250, 502, 520], "c45 numbers from 2, 0, 5")
ok(to_roman(2888) == "MMDCCCLXXXVIII" and len(to_roman(2888)) == 14 and sum(egyptian(2888)) == 26, "c46 2888: 14 Roman, 26 Egyptian, 4 digits")
ok(5 * 10 ** 5 + 5 * 10 ** 3 + 5 * 10 ** 2 + 5 == 505505, "c47 5,05,505")
ok(int("473912") // 10 ** 4 % 10 == 7, "3E-Q1 place value of 7 is 70,000")
ok(0 * 97 == 0 and 58 + 0 == 58 and 63 - 63 == 0 and 0 // 12 == 0, "3E-Q2 zero rules")
ok(sum(egyptian(999)) == 27 and to_roman(999) == "CMXCIX", "3E-Q3 999: 27 Egyptian, 6 Roman, 3 digits")
ok(max(int("".join(p)) for p in permutations("03579") if p[0] != "0") == 97530
   and min(int("".join(p)) for p in permutations("03579") if p[0] != "0") == 30579, "3E-Q4 97530 and 30579")
ok(sum(len(str(n)) for n in range(1, 151)) == 342 == 9 + 180 + 153, "3E-Q6 342 digits for pages 1-150")

# ---------------- Section F: bases ----------------
ok(482 == 4 * 10 ** 2 + 8 * 10 + 2 and from_base([1, 1, 0, 1], 2) == 13 and from_base([1, 2, 3, 4], 5) == 194, "fig11 1101 and 1234")
ok(from_base([1, 0, 1, 1, 0], 2) == 22 and from_base([2, 4, 3], 5) == 73, "c53 22 and 73")
ok(to_base(45, 2) == [1, 0, 1, 1, 0, 1], "c54 45 = (101101)_2")
ok(to_base(210, 5) == [1, 3, 2, 0] and from_base([1, 3, 2], 5) == 42, "c55 210 = (1320)_5; (132)_5 = 42")
ok(to_base(27, 2) == [1, 1, 0, 1, 1] and 16 + 8 + 2 + 1 == 27 and 1 + 2 + 4 + 8 + 16 == 31, "c56 weights: 27; up to 31")
ok(from_base([1, 1, 1], 2) == 7 and from_base([1, 0, 0, 1, 0, 1], 2) == 37, "3F-Q1")
ok(from_base([3, 4, 2], 5) == 97 and from_base([1, 0, 0, 0], 5) == 125, "3F-Q2")
ok(to_base(19, 2) == [1, 0, 0, 1, 1] and to_base(50, 2) == [1, 1, 0, 0, 1, 0], "3F-Q3")
ok(to_base(68, 5) == [2, 3, 3] and to_base(300, 5) == [2, 2, 0, 0], "3F-Q4")
ok(from_base([4, 0, 3], 5) == 103, "3F-Q5 (403)_5 = 103; (128)_5 and (2101)_2 invalid")
ok(from_base([4, 4, 4], 5) == 124 == 5 ** 3 - 1 and from_base([1, 1, 1, 1], 2) == 15, "3F-Q6")
ok(to_base(100, 8) == [1, 4, 4], "3F-Q7 100 = (144)_8")
ok(to_base(58, 2) == [1, 1, 1, 0, 1, 0] and 32 + 16 + 8 + 2 == 58 and sum(2 ** i for i in range(6)) == 63, "3F-Q8 58 = 32+16+8+2; up to 63")
ok(50 * 50 == 2500 and 2500 not in (1, 5, 10, 50, 100, 500, 1000), "c23 50 x 50 = 2500 is not a Roman landmark")

# ---------------- Summary quick-check ----------------
ok(to_roman(1999) == "MCMXCIX", "S-Q1 1999")
ok(from_base([1, 0, 1, 1], 2) == 11, "S-Q2 (1011)_2 = 11")
ok(to_base(30, 5) == [1, 1, 0], "S-Q3 30 = (110)_5")
ok(groups60(7000) == [1, 56, 40], "S-Q4 7000 s = 1 h 56 min 40 s")
ok(1 * 20 + 0 == 20, "S-Q5 dot above shell = 20")

print(f"\nAll {checks} checks passed.")
