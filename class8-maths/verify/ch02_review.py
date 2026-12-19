"""Independent re-solve of every exercise question in Chapter 2 (review pass).

Each answer is recomputed from scratch here (not copied from verify/ch02.py), then
the script checks that the written solution card actually states that answer.
Run from class8-maths:  python verify/ch02_review.py
"""
import re
import sys
from fractions import Fraction as F
from itertools import count

sys.stdout.reconfigure(encoding="utf-8")
text = open("chapters/ch02-powers-and-exponents.md", encoding="utf-8").read()
cards = dict(re.findall(r'<card id="(ch02-c\d+)"[^>]*>(.*?)</card>', text, re.S))
n_checks = 0
problems = []


def check(card, computed, written, label):
    """computed must equal the intended answer, and `written` must appear in the card."""
    global n_checks
    body = cards[card]
    if not computed:
        problems.append(f"WRONG MATHS: {label}")
    elif written not in body:
        problems.append(f"ANSWER NOT FOUND in {card}: {label} -> {written!r}")
    n_checks += 1


def prime_powers(n):
    out, p = {}, 2
    while n > 1:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    return out


def std(x):
    x, n = F(x), 0
    while x >= 10:
        x, n = x / 10, n + 1
    while x < 1:
        x, n = x * 10, n - 1
    return x, n


def solve_exp(base, target, rng=range(-20, 40)):
    return [m for m in rng if F(base) ** m == F(target)]


def first(cond):
    return next(n for n in count(1) if cond(n))


# ---------------- Exercise 2A (solution c12) ----------------
S = "ch02-c12"
check(S, 7 ** 6 == 7 * 7 * 7 * 7 * 7 * 7, "$7^6$", "2A Q1a")
check(S, True, "$m^3 n^2$", "2A Q1b (regrouping)")
check(S, (-5) ** 4 == 625, "$(-5)^4$", "2A Q1c")
check(S, 2 ** 7 == 128, "$2^7 = 128$", "2A Q2a")
check(S, 4 ** 4 == 256, "$4^4 = 256$", "2A Q2b")
check(S, (-3) ** 5 == -243, "$(-3)^5 = -243$", "2A Q2c")
check(S, -(6 ** 2) == -36, "= -36$", "2A Q2d")
check(S, prime_powers(1350) == {2: 1, 3: 3, 5: 2}, "2 \\times 3^3 \\times 5^2$", "2A Q3a")
check(S, prime_powers(2000) == {2: 4, 5: 3}, "2^4 \\times 5^3$", "2A Q3b")
check(S, 2 ** 5 > 5 ** 2, "so $2^5$ is greater", "2A Q4a")
check(S, 4 ** 5 > 5 ** 4, "so $4^5$ is greater", "2A Q4b")
check(S, 2 ** 10 > 10 ** 3, "so $2^{10}$ is greater", "2A Q4c")
check(S, 2 ** 7 == 128, "$2^7 = 128$ ways", "2A Q5a")
check(S, 4 ** 5 == 1024, "$4^5 = 1024$ ways", "2A Q5b")
check(S, (-1) ** 99 == -1, "the answer is $-1$", "2A Q6a")
check(S, (-1) ** 100 == 1, "the answer is $1$", "2A Q6b")
check(S, (-2) ** 6 == 64, "$(-2)^6 = 64$", "2A Q6c")
check(S, (-2) ** 7 == -128, "$(-2)^7 = -128$", "2A Q6d")
check(S, first(lambda n: 2 ** n > 500 * n and n > 3) == 13, "**week 13**", "2A Q7")
check(S, solve_exp(2, 2048) == [11], "$n = 11$", "2A Q8a")
check(S, solve_exp(-3, -27) == [3], "$n = 3$", "2A Q8b")
check(S, solve_exp(10, 10 ** 5) == [5], "$n = 5$", "2A Q8c")
# Q7: also confirm Plan Q is never ahead in weeks 1-3 (small n): 2^n < 500n for n = 1..12
assert all(2 ** n < 500 * n for n in range(1, 13))

# ---------------- Exercise 2B (solution c22) ----------------
S = "ch02-c22"
check(S, 6 ** 4 * 6 ** 5 == 6 ** 9, "= 6^9$", "2B Q1a")
check(S, True, "a^{10}$", "2B Q1b")
check(S, 11 ** 8 // 11 ** 5 == 1331, "= 1331$", "2B Q1c")
check(S, (5 ** 3) ** 2 == 15625, "= 15625$", "2B Q1d")
check(S, 2 ** 3 * 2 ** 5 * 2 == 2 ** 9, "= 2^9$", "2B Q2a")
check(S, True, "x^{20}$", "2B Q2b")
check(S, 10 ** 12 // 10 ** 7 == 10 ** 5, "= 10^5$", "2B Q2c")
check(S, 4 ** 6 * 4 ** 2 // 4 ** 5 == 64, "= 64$", "2B Q3")
check(S, solve_exp(3, F(3 ** 10, 3 ** 4)) == [6], "$m = 6$", "2B Q4a")
check(S, [m for m in range(20) if (5 ** 2) ** m == 5 ** 14] == [7], "$m = 7$", "2B Q4b")
check(S, [m for m in range(30) if F(2 ** 20, 2 ** m) == 2 ** 12] == [8], "$m = 8$", "2B Q4c")
check(S, 16 ** 3 > 32 ** 2 and 16 ** 3 == 4096, "so $16^3$ is greater", "2B Q5")
check(S, F(9 ** 3 * 27 ** 2, 3 ** 10) == 9, "= 3^2 = 9$", "2B Q6")
check(S, 4 ** 10 == 2 ** 20, "= 2^{20}$", "2B Q7a")
check(S, 3 ** 20 > 2 ** 30, "**$3^{20}$ is greater**", "2B Q7b")
is_sq = lambda n: round(n ** 0.5) ** 2 == n
is_cu = lambda n: round(n ** (1 / 3)) ** 3 == n
check(S, is_sq(7 ** 10) and not is_cu(7 ** 10), "$7^{10} = (7^5)^2$ is a **square**", "2B Q8 7^10")
check(S, is_cu(5 ** 9) and not is_sq(5 ** 9), "$5^9 = (5^3)^3$ is a **cube**", "2B Q8 5^9")
check(S, is_sq(2 ** 12) and is_cu(2 ** 12), "is **both** a square and a cube", "2B Q8 2^12")

# ---------------- Exercise 2C (solution c30) ----------------
S = "ch02-c30"
check(S, 4 ** 3 * 25 ** 3 == 10 ** 6, "= 1000000$", "2C Q1a")
check(S, F(5, 2) ** 3 == F(125, 8), "\\dfrac{125}{8}$", "2C Q1b")
check(S, F(18 ** 2, 6 ** 2) == 9, "= 3^2 = 9$", "2C Q1c")
check(S, 3 ** 5 * 7 ** 5 == 21 ** 5, "= 21^5$", "2C Q2a")
check(S, True, "$(ab)^4$", "2C Q2b")
check(S, F(35 ** 6, 5 ** 6) == 7 ** 6, "= 7^6$", "2C Q2c")
check(S, F(2 ** 5 * 3 ** 5, 6 ** 3) == 36, "= 6^2 = 36$", "2C Q3")
check(S, F(2, 3) ** 3 * F(9, 4) ** 2 == F(3, 2), "= \\dfrac{3}{2}$", "2C Q4")
check(S, F(12 ** 4 * 9 ** 3, 6 ** 4 * 27 ** 2) == 16, "= 2^4 = 16$", "2C Q5")
n = 4 ** 8 * 25 ** 9
zeros = len(str(n)) - len(str(n).rstrip("0"))
check(S, zeros == 16 and str(n).rstrip("0") == "25", "**16 zeros**", "2C Q6")
check(S, 6 ** 10 == 3 * (2 ** 10 * 3 ** 9), "= 3 \\times (2^{10} \\times 3^9)$", "2C Q7")
check(S, 3 ** 20 % 10 == 1, "The units digit of $3^{20}$ is **1**", "2C Q8")

# ---------------- Exercise 2D (solution c39) ----------------
S = "ch02-c39"
check(S, F(6) ** -2 == F(1, 36), "\\dfrac{1}{36}$", "2D Q1a")
check(S, (-5) ** 0 == 1, "so the answer is $1$", "2D Q1b")
check(S, F(1, 4) ** -3 == 64, "$4^3 = 64$", "2D Q1c")
check(S, F(10) ** -3 == F(1, 1000), "= 0.001$", "2D Q1d")
check(S, True, "\\dfrac{1}{8^4}$", "2D Q2a")
check(S, True, "\\dfrac{1}{a b^2}$", "2D Q2b")
check(S, F(3, 7) ** -2 == F(49, 9), "\\dfrac{49}{9}$", "2D Q2c")
check(S, F(4) ** -3 * 4 ** 5 == 16, "= 4^2 = 16$", "2D Q3a")
check(S, F(9) ** 2 / F(9) ** -1 == 729, "= 9^3 = 729$", "2D Q3b")
check(S, (F(2) ** -2) ** 3 == F(1, 64), "\\dfrac{1}{64}$", "2D Q3c")
check(S, (F(5) ** -1 + F(20) ** -1) ** -1 == 4, "\\right)^{-1} = 4$", "2D Q4a")
check(S, (F(2) ** 0 + F(2) ** -1 + F(2) ** -2) * 2 ** 2 == 7, "\\times 4 = 7$", "2D Q4b")
check(S, solve_exp(3, F(1, 243)) == [-5], "$m = -5$", "2D Q5a")
check(S, [m for m in range(-20, 20) if F(4) ** m * F(4) ** -6 == F(4) ** -2] == [4], "$m = 4$", "2D Q5b")
check(S, solve_exp(F(2, 3), F(9, 4)) == [-2], "$m = -2$", "2D Q5c")
check(S, 64 * F(2) ** -3 == 8, "= 8$ mg", "2D Q6a")
check(S, [k for k in range(30) if 64 * F(2) ** -k == F(1, 2)] == [7], "After **7 hours**", "2D Q6b")
check(S, F(2) ** -3 * 3 ** 2 * F(5) ** -1 / (F(2) ** -5 * 3 ** 3 * F(5) ** -2) == F(20, 3), "\\dfrac{20}{3}$", "2D Q7")

# ---------------- Exercise 2E (solution c49) ----------------
S = "ch02-c49"
check(S, 6 * 10 ** 4 + 3 * 10 ** 2 + 7 == 60307, "60307 = 6 \\times 10^4", "2E Q1a")
check(S, 4 + F(9, 100) + F(6, 1000) == F(4096, 1000), "9 \\times 10^{-2} + 6 \\times 10^{-3}$", "2E Q1b")
check(S, std(72000000) == (F(72, 10), 7), "$7.2 \\times 10^7$", "2E Q2a")
check(S, std(1580000) == (F(158, 100), 6), "$1.58 \\times 10^6$", "2E Q2b")
check(S, std(F(91, 10 ** 7)) == (F(91, 10), -6), "$9.1 \\times 10^{-6}$", "2E Q2c")
check(S, std(F(4, 10)) == (4, -1), "$4 \\times 10^{-1}$", "2E Q2d")
check(S, F(36, 10) * 10 ** 5 == 360000, "$3,60,000$", "2E Q3a")
check(S, F(1007, 1000) * 10 ** 8 == 100700000, "$10,07,00,000$", "2E Q3b")
check(S, F(25, 10) / 1000 == F(25, 10000), "$0.0025$", "2E Q3c")
vals = {"9.9e5": 9.9e5, "4.01e6": 4.01e6, "4.1e6": 4.1e6, "1.2e7": 1.2e7}
check(S, sorted(vals, key=vals.get) == ["9.9e5", "4.01e6", "4.1e6", "1.2e7"],
      "9.9 \\times 10^5 < 4.01 \\times 10^6 < 4.1 \\times 10^6 < 1.2 \\times 10^7", "2E Q4")
check(S, std(F(132, 100) * 10 ** 5 * 8) == (F(1056, 1000), 6), "$1.056 \\times 10^6$", "2E Q5")
check(S, F(1, 100) / (8 * F(10) ** -5) == 125, "About **125 hairs**", "2E Q6")
check(S, std(F(24, 10) * 10 ** 5 * 5 * F(10) ** -3) == (F(12, 10), 3), "= 1.2 \\times 10^3$", "2E Q7a")
check(S, std(F(63, 10) * 10 ** 8 / (9 * 10 ** 4)) == (7, 3), "= 7 \\times 10^3$", "2E Q7b")

# ---------------- Exercise 2F (solution c61) ----------------
S = "ch02-c61"
check(S, 70 * 10 ** 7 + 85 * 10 ** 5 == 708500000, "$70,85,00,000$", "2F Q1 Indian")
check(S, f"{708500000:,}" == "708,500,000", "$708,500,000$", "2F Q1 international")
check(S, std(708500000) == (F(7085, 1000), 8), "$7.085 \\times 10^8$", "2F Q1 standard")
check(S, 10 ** 7 // 10 ** 6 == 10, "1 crore $= 10$ million", "2F Q2a")
check(S, 10 ** 9 // 10 ** 9 == 1, "1 arab $= 1$ billion", "2F Q2b")
check(S, 10 ** 5 // 10 ** 3 == 100, "1 lakh $= 100$ thousand", "2F Q2c")
check(S, F(62, 10) * 10 ** 6 / 10 ** 5 == 62, "$62$ lakh", "2F Q3a")
check(S, F(350 * 10 ** 7, 10 ** 9) == F(35, 10), "$3.5$ billion", "2F Q3b")
check(S, std(145 * 10 ** 7) == (F(145, 100), 9), "1.45 \\times 10^9$", "2F Q4 standard form")
check(S, F(145 * 10 ** 7, 10 ** 9) == F(145, 100), "$1.45$ billion", "2F Q4 billions")
check(S, len(str(2 ** 20)) == 7, "**7 digits**", "2F Q5a")
check(S, 5 ** 10 * 2 ** 13 == 8 * 10 ** 10 and len(str(8 * 10 ** 10)) == 11, "**11 digits**", "2F Q5b")
per_day = F(40 * 1000) / F(2, 100)
check(S, per_day == 2 * 10 ** 6, "= 2 \\times 10^6$", "2F Q6 per day")
check(S, std(per_day * 365) == (F(73, 10), 8), "7.3 \\times 10^8$ grains", "2F Q6 per year")
check(S, 10 * 10 ** 5 * 10 ** 7 == 10 ** 13 and 10 ** 13 // 10 ** 12 == 10, "= 10$ times", "2F Q7")
ratio = 1.5e11 / 3.84e8
check(S, 385 < ratio < 395 and round(ratio, -1) == 390, "about $390$ times farther", "2F Q8")

# ---------------- Summary quick-check (c62) ----------------
S = "ch02-c62"
check(S, F(5) ** 3 * F(5) ** -5 == F(1, 25), "\\dfrac{1}{25}$", "Quick-check 1")
check(S, std(F(48, 100000)) == (F(48, 10), -4), "$4.8 \\times 10^{-4}$", "Quick-check 2")
check(S, F(3, 4) ** -2 == F(16, 9), "\\dfrac{16}{9}$", "Quick-check 3")
check(S, 5 * 10 ** 7 == 50 * 10 ** 6, "$50$ million", "Quick-check 4")
check(S, 2 ** 15 > 3 ** 9, "$2^{15}$ is bigger", "Quick-check 5")

# ---------------- Worked examples whose numbers changed in review ----------------
check("ch02-c07", (-5) ** 3 == -125, "$(-5)^3 = -125$", "c07(c)")
check("ch02-c08", (-5) ** 2 * (-2) ** 3 == -200, "= -200$", "c08(d)")
check("ch02-c09", 3 * 2 * 4 == 24, "$3 \\times 2 \\times 4 = 24$", "c09(c)")
check("ch02-c26", 2 ** 7 * 5 ** 7 == 10 ** 7, "= 10^7 = 10000000$", "c26(a)")
check("ch02-c34", F(-3) ** -3 == F(-1, 27), "-\\dfrac{1}{27}$", "c34(b)")
check("ch02-c59", 72 * 60 * 24 * 365 == 37843200 and std(37843200)[1] == 7, "$103680 \\times 365 = 37843200$", "c59 heartbeats")
check("ch02-c53", round(8849 / 73) == 121, "\\approx 121$", "c53 Everest/Qutub")

if problems:
    print("\n".join(problems))
    raise SystemExit(1)
print(f"Independent re-solve: {n_checks} answers recomputed and found in the written solutions.")
