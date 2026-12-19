"""Strict-review re-solve of every exercise question in Chapter 6 (independent of verify/ch06.py).

Method: a small symbolic polynomial class (coefficients stored per monomial) expands each question's
expression exactly and compares it, coefficient by coefficient, with the answer printed in the chapter.
Numeric answers are recomputed directly or by search. Nothing is imported from verify/ch06.py.
Run:  python verify/ch06_review.py
"""
import sys
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")


class P:
    """Polynomial in named variables: {((var, exp), ...): Fraction}."""

    def __init__(self, terms=None):
        self.t = {k: v for k, v in (terms or {}).items() if v != 0}

    @staticmethod
    def c(x):
        return P({(): F(x)})

    @staticmethod
    def v(name):
        return P({((name, 1),): F(1)})

    @staticmethod
    def lift(o):
        return o if isinstance(o, P) else P.c(o)

    def __add__(self, o):
        o = P.lift(o)
        r = dict(self.t)
        for k, val in o.t.items():
            r[k] = r.get(k, 0) + val
        return P(r)

    __radd__ = __add__

    def __neg__(self):
        return P({k: -v for k, v in self.t.items()})

    def __sub__(self, o):
        return self + (-P.lift(o))

    def __rsub__(self, o):
        return P.lift(o) - self

    def __mul__(self, o):
        o = P.lift(o)
        r = {}
        for k1, a in self.t.items():
            for k2, b in o.t.items():
                e = dict(k1)
                for var, ex in k2:
                    e[var] = e.get(var, 0) + ex
                k = tuple(sorted(e.items()))
                r[k] = r.get(k, 0) + a * b
        return P(r)

    __rmul__ = __mul__

    def __pow__(self, n):
        r = P.c(1)
        for _ in range(n):
            r = r * self
        return r

    def __truediv__(self, d):  # division by a number only
        return P({k: v / F(d) for k, v in self.t.items()})

    def __eq__(self, o):
        return self.t == P.lift(o).t


x, y, a, b, m, n, p, q, k, r, s, t, z = (P.v(ch) for ch in "xyabmnpqkrstz")
fails, count = [], 0


def ok(cond, label):
    global count
    count += 1
    if not cond:
        fails.append(label)


def eq(lhs, rhs, label):
    ok(lhs == rhs, label)


# ---------------- Exercise 6A ----------------
eq(6 * (2 * x + 7), 12 * x + 42, "6A 1a")
eq(-3 * y * (4 * y - 5), -12 * y ** 2 + 15 * y, "6A 1b")
eq((p - 9) * 2 * p, 2 * p ** 2 - 18 * p, "6A 1c")
eq(F(3, 4) * (8 * m - 12 * n + 4), 6 * m - 9 * n + 3, "6A 1d")
ok(15 * 99 == 1485 and 46 * 25 + 46 * 75 == 4600 and 37 * 104 == 3848, "6A 2")
eq((x + 4) * (y + 6), x * y + 6 * x + 4 * y + 24, "6A 3a")
eq((2 * a - 3) * (b + 5), 2 * a * b + 10 * a - 3 * b - 15, "6A 3b")
eq((m - 7) * (n - 2), m * n - 2 * m - 7 * n + 14, "6A 3c")
eq((5 - k) * (3 + 2 * k), 15 + 7 * k - 2 * k ** 2, "6A 3d")
ok((25 * 35, 24 * 37, 25 * 36) == (875, 888, 900) and 24 * 35 == 840, "6A 4")
ok(21 * 14 - 18 * 12 == 78, "6A 5")
eq(2 * x * (3 * x ** 2 - x + 4), 6 * x ** 3 - 2 * x ** 2 + 8 * x, "6A 6a")
eq(-a * b * (a - 2 * b + 3), -a ** 2 * b + 2 * a * b ** 2 - 3 * a * b, "6A 6b")
eq((a + 10) * (b + 10) - a * b, 10 * (a + b) + 100, "6A 7a")
ok(27 * 34 == 918 and 37 * 44 == 1628, "6A 7b")
eq((x + 2) * (x + 3) * (x + 4), x ** 3 + 9 * x ** 2 + 26 * x + 24, "6A 8")

# ---------------- Exercise 6B ----------------
eq(3 * x ** 2 * 4 * x, 12 * x ** 3, "6B 1a")
eq(-2 * a * b * 5 * a ** 2 * b, -10 * a ** 3 * b ** 2, "6B 1b")
eq(F(1, 2) * p ** 2 * q * 6 * p * q ** 3, 3 * p ** 3 * q ** 4, "6B 1c")
ok((63 * 11, 528 * 11, 7465 * 11) == (693, 5808, 82115), "6B 2")
eq((2 * x + 5) * (3 * x - 1), 6 * x ** 2 + 13 * x - 5, "6B 3a")
eq((4 * p - 3 * q) * (p + 2 * q), 4 * p ** 2 + 5 * p * q - 6 * q ** 2, "6B 3b")
eq((y ** 2 + 2) * (y - 3), y ** 3 - 3 * y ** 2 + 2 * y - 6, "6B 3c")
eq((a + 2) * (a ** 2 - 2 * a + 4), a ** 3 + 8, "6B 4a")
eq((3 * k - 2) * (k ** 2 + 4 * k - 1), 3 * k ** 3 + 10 * k ** 2 - 11 * k + 2, "6B 4b")
ok((47 * 101, 362 * 101, 58 * 99, 714 * 999, 4563 * 1001) == (4747, 36562, 5742, 713286, 4567563), "6B 5")
eq((x + 3) * (x - 2) - (x - 1) * (x + 4), -2 * x - 2, "6B 6")
A, B, C = P.v("A"), P.v("B"), P.v("C")
eq((100 * A + 10 * B + C) * 11, 1000 * A + 100 * (A + B) + 10 * (B + C) + C, "6B 7a")
ok(857 * 11 == 9427, "6B 7b")
eq((2 * x - 1) * (x + 3) * (x - 3), 2 * x ** 3 - x ** 2 - 18 * x + 9, "6B 8")

# ---------------- Exercise 6C ----------------
eq((y + 8) ** 2, y ** 2 + 16 * y + 64, "6C 1a")
eq((k - 10) ** 2, k ** 2 - 20 * k + 100, "6C 1b")
eq((3 * a + 2 * b) ** 2, 9 * a ** 2 + 12 * a * b + 4 * b ** 2, "6C 1c")
eq((5 * x - F(1, 2)) ** 2, 25 * x ** 2 - 5 * x + F(1, 4), "6C 1d")
ok((102 ** 2, 89 ** 2, 205 ** 2, 999 ** 2) == (10404, 7921, 42025, 998001), "6C 2")
eq((p + 6) ** 2 - (p - 6) ** 2, 24 * p, "6C 3a")
eq((2 * m + 1) ** 2 + (2 * m - 1) ** 2, 8 * m ** 2 + 2, "6C 3b")
sols = [(u, 11 - u) for u in range(0, 12) if u * (11 - u) == 24]
ok(all(u * u + w * w == 73 and (u - w) ** 2 == 25 for u, w in sols) and sorted(sols[0]) == [3, 8], "6C 4")
eq((s + 6) ** 2 - s ** 2, 12 * s + 36, "6C 5a")
ok(26 ** 2 - 20 ** 2 == 276, "6C 5b")
blanks_a = [(c1, c2) for c1 in range(1, 20) for c2 in range(1, 400) if (x + c1) ** 2 == x ** 2 + 14 * x + c2]
ok(blanks_a == [(7, 49)], "6C 6a")
blanks_b = [(c1, c2) for c1 in range(1, 20) for c2 in range(1, 100) if (3 * y - c1) ** 2 == 9 * y ** 2 - c2 * y + 25]
ok(blanks_b == [(5, 30)], "6C 6b")
eq((a + b) ** 2 - (a - b) ** 2, 4 * a * b, "6C 7a")
ok(4 * 37 * 13 == 1924 == 50 ** 2 - 24 ** 2, "6C 7b")
# a + 1/a = 5: find a numerically-exactly via a^2 - 5a + 1 = 0 is irrational; use the identity on the quadratic:
# a^2 + 1/a^2 = (a^2 - 5a + 1 = 0 => a^2 = 5a - 1, 1/a = 5 - a) -> (5a - 1) + (5 - a)^2 = a^2 - 5a + 24 = 23
eq((5 * a - 1) + (5 - a) ** 2 - (a ** 2 - 5 * a + 1), P.c(23), "6C 8")

# ---------------- Exercise 6D ----------------
ok((61 * 59, 104 * 96, F(15, 2) * F(13, 2), 1003 * 997) == (3599, 9984, F(4875, 100), 999991), "6D 1")
ok((76 ** 2 - 24 ** 2, 158 ** 2 - 142 ** 2, F(19, 2) ** 2 - F(1, 2) ** 2) == (5200, 4800, 90), "6D 2")
eq((a + 9) * (a + 2), a ** 2 + 11 * a + 18, "6D 3a")
eq((t - 8) * (t + 3), t ** 2 - 5 * t - 24, "6D 3b")
eq((2 * z - 7) * (2 * z - 1), 4 * z ** 2 - 16 * z + 7, "6D 3c")
eq((6 * r + 5 * s) * (6 * r - 5 * s), 36 * r ** 2 - 25 * s ** 2, "6D 3d")
ok(103 * 106 == 10918 and 52 * 57 == 2964, "6D 4")
ok({(u, w) for u in range(1, 100) for w in range(u) if u * u - w * w == 56} == {(15, 13), (9, 5)}, "6D 5")
ok(25 * 25 - 7 * 7 == 576 == 32 * 18, "6D 6")
ok(67 ** 2 == 4489 and 996 ** 2 == 992016, "6D 7")
eq((x + 1) * (x - 1) * (x ** 2 + 1), x ** 4 - 1, "6D 8a")
ok(11 * 9 * 101 == 9999, "6D 8b")

# ---------------- Exercise 6E (each claim must be false; check correction and counterexample) ----------------
def wrong_and_fixed(lhs, claimed, fixed, var, val, label):
    ok(not (lhs == claimed), label + " claim is not an identity")
    eq(lhs, fixed, label + " correction")
    lv = sum(c * val ** dict(mono).get(var, 0) for mono, c in lhs.t.items())
    cv = sum(c * val ** dict(mono).get(var, 0) for mono, c in claimed.t.items())
    ok(lv != cv, label + f" counterexample {var} = {val}")
    return lv, cv


ok(wrong_and_fixed(4 * (3 * x + 2), 12 * x + 2, 12 * x + 8, "x", 0, "6E 1") == (8, 2), "6E 1 values")
ok(wrong_and_fixed((y + 5) ** 2, y ** 2 + 25, y ** 2 + 10 * y + 25, "y", 1, "6E 2") == (36, 26), "6E 2 values")
ok(wrong_and_fixed(-2 * (a - 6), -2 * a - 12, -2 * a + 12, "a", 0, "6E 3") == (12, -12), "6E 3 values")
ok(wrong_and_fixed(3 * m + 4 * m ** 2, 7 * m ** 3, 3 * m + 4 * m ** 2, "m", 2, "6E 4") == (22, 56), "6E 4 values")
ok(wrong_and_fixed((x - 4) * (x + 3), x ** 2 - 12, x ** 2 - x - 12, "x", 1, "6E 5") == (-12, -11), "6E 5 values")
ok(wrong_and_fixed(2 * a * 3 * a * 4, 24 * a, 24 * a ** 2, "a", 2, "6E 6") == (96, 48), "6E 6 values")
ok(wrong_and_fixed((2 * p - 3) ** 2, 4 * p ** 2 - 9, 4 * p ** 2 - 12 * p + 9, "p", 2, "6E 7") == (1, 7), "6E 7 values")
ok(wrong_and_fixed(3 * (k + 2) - (k - 4), 2 * k + 2, 2 * k + 10, "k", 0, "6E 8") == (10, 2), "6E 8 values")

# ---------------- Exercise 6F ----------------
eq((n + 1) * (n + 2), n ** 2 + 3 * n + 2, "6F 1a")
ok([(j + 1) * (j + 2) for j in (1, 2, 3, 10)] == [6, 12, 20, 132], "6F 1b")
# count tiles of the figure directly: rows n+1, cols n+2
ok(all(len([(i, j) for i in range(j0 + 1) for j in range(j0 + 2)]) == (j0 + 1) * (j0 + 2) for j0 in (1, 2, 3)), "6F 1 grid")
eq(x ** 2 - 4 * 9, (x - 6) * (x + 6), "6F 2a")
ok(sum(1 for i in range(14) for j in range(14) if not ((i < 3 or i >= 11) and (j < 3 or j >= 11))) == 160, "6F 2b count")
eq((2 * n + 2) ** 2 - (2 * n) ** 2, 4 * (2 * n + 1), "6F 3")
ok(10 ** 2 - 8 ** 2 == 36, "6F 3 check")
eq((k + 2) ** 2 - 4, k * (k + 4), "6F 4")
eq(((n + 3) ** 2 - 9 - 6 * n - n ** 2), P.c(0), "6F 5 (n+3)^2 - 9 = n^2 + 6n")
ok(all(F((u + 3) ** 2 - 9, u) - 6 == u for u in range(1, 200)) and F(100 - 9, 7) - 6 == 7, "6F 5")
d = P.v("d")
eq((30 + d) * (30 - d), 900 - d ** 2, "6F 6 identity")
ok(max(u * (60 - u) for u in range(61)) == 900, "6F 6 max")
eq((n ** 2 - 1) ** 2 + (2 * n) ** 2, (n ** 2 + 1) ** 2, "6F 7a")
ok(15 ** 2 + 8 ** 2 == 17 ** 2, "6F 7b")
eq((3 * a + 4) * (2 * a + 1) - a ** 2, 5 * a ** 2 + 11 * a + 4, "6F 8")
ok(19 * 11 - 25 == 184, "6F 8 value")

# ---------------- Summary quick check ----------------
eq(3 * a * (2 * a - 5), 6 * a ** 2 - 15 * a, "QC1")
ok(101 ** 2 == 10201 and 38 * 42 == 1596, "QC2, QC3")
eq((x + 5) * (x - 2), x ** 2 + 3 * x - 10, "QC4")
eq((m - 3) ** 2, m ** 2 - 6 * m + 9, "QC5")

if fails:
    print("\n".join("FAIL " + f for f in fails))
    print(f"{len(fails)} of {count} checks FAILED")
    sys.exit(1)
print(f"All {count} independent re-solves passed.")
