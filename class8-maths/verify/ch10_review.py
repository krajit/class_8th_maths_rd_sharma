"""Independent re-solve of every Chapter 10 exercise (strict review).

Does NOT import ch10.py. Methods differ on purpose:
- ratio problems: the scale factor is found by search, and sharing is done by handing out one "round" of
  parts at a time until the whole is used up;
- map problems: units are converted step by step (cm -> m -> km) with decimal.Decimal;
- pie charts: angles come from "degrees per item"; the SVG pies are parsed and their sector angles measured;
- inverse proportion: the unknown is found by searching for the value that keeps the product fixed;
- working together: jobs and tanks are simulated minute by minute with exact fractions.
"""
import math
import os
import re
import sys
from decimal import Decimal as D
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "diagrams", "ch10")
ok = bad = 0


def check(label, got, want):
    global ok, bad
    if got == want:
        ok += 1
    else:
        bad += 1
        print("MISMATCH", label, "got", got, "want", want)


def factor_search(known_term, known_value, step=F(1, 100), top=1000):
    k = step
    while k <= top:
        if known_term * k == known_value:
            return k
        k += step
    return None


def hand_out(total, ratio, unit=F(1, 100)):
    """Give out rounds of (ratio * unit) until the total is used; returns the shares (exact when possible)."""
    shares = [F(0)] * len(ratio)
    per_round = sum(ratio) * unit
    rounds = F(total) / per_round
    assert rounds.denominator == 1, "total not a whole number of rounds"
    for _ in range(int(rounds)):
        for i, r in enumerate(ratio):
            shares[i] += r * unit
    return shares


def cm_to_km(cm):
    return D(cm) / D(100) / D(1000)


def km_to_cm(km):
    return D(str(km)) * D(1000) * D(100)


def inv_search(k, given, step=F(1, 4), top=10000):
    v = step
    while v <= top:
        if v * given == k:
            return v
        v += step
    return None


def simulate(rates, start=F(0), target=F(1), dt=F(1, 60), limit=10000):
    """Minutes (as hours) until the job/tank reaches target with the given rates per hour."""
    amount, t = start, F(0)
    net = sum(rates)
    while amount < target and t < limit:
        amount += net * dt
        t += dt
    return t


# ---------------- Exercise 10A ----------------
def simplest(*terms):
    terms = [F(str(x)) for x in terms]
    m = 1
    while not all((x * m).denominator == 1 for x in terms):
        m += 1
    w = [int(x * m) for x in terms]
    g = w[0]
    for x in w[1:]:
        g = math.gcd(g, x)
    return tuple(x // g for x in w)


check("10A1", [simplest(15, 25, 40), simplest("1.2", "0.8", 2), simplest(F(1, 2), F(1, 3), F(1, 4))], [(3, 5, 8), (3, 2, 5), (6, 4, 3)])
check("10A2", [len({F(9, 3), F(12, 4), F(18, 6)}) == 1, len({F(15, 5), F(6, 2), F(25, 8)}) == 1], [True, False])
k = factor_search(5, F("7.5"))
check("10A3", (2 * k, 3 * k, F("7.5") + 5 * k), (3, F("4.5"), 15))
# join P:Q = 3:4 and Q:R = 6:5 by searching multipliers that make Q equal
m1, m2 = next((a, b) for a in range(1, 20) for b in range(1, 20) if 4 * a == 6 * b)
check("10A4", simplest(3 * m1, 4 * m1, 5 * m2), (9, 12, 10))
k = factor_search(3, 9)
check("10A5", (4 * k, 1 * k, 8 * k), (12, 3, 24))
k = factor_search(4, 12)
check("10A6", (7 * k, next(x for x in range(1, 100) if x * k == 33)), (21, 11))
ab = simplest(F(1, 2), F(1, 3))
bc = simplest(F(1, 5), F(1, 4))
m1, m2 = next((a, b) for a in range(1, 20) for b in range(1, 20) if ab[1] * a == bc[0] * b)
check("10A7", simplest(ab[0] * m1, ab[1] * m1, bc[1] * m2), (6, 4, 5))
k = factor_search(4, 60)
check("10A8", (3 * k, 5 * k, 3 * k * 10 + 60 * 5 + 5 * k * 2), (45, 75, 900))

# ---------------- Exercise 10B ----------------
check("10B1", [cm_to_km(500000), cm_to_km(2500000), cm_to_km(75000) * 1000], [5, 25, 750])
check("10B2", cm_to_km(D("4.5") * 3000000), 135)
check("10B3", km_to_cm(210) / 3500000, 6)
check("10B4", km_to_cm(D(12) / 3), 400000)
plan_l, plan_w = D(120) * 100 / 2000, D(80) * 100 / 2000
check("10B5", (plan_l, plan_w, plan_l * plan_w, D(120 * 80) * 100 * 100 / (plan_l * plan_w)), (6, 4, 24, 4000000))
check("10B6", km_to_cm(180) / D("7.2"), 2500000)
check("10B7", D(8) * 1500000 / 4000000, 3)
rf = km_to_cm("2.4") / 6
real_l, real_b = D(2) * rf / 100, D("1.5") * rf / 100
check("10B8", (rf, real_l, real_b, real_l * real_b), (40000, 800, 600, 480000))

# ---------------- Exercise 10C (sharing by rounds) ----------------
check("10C1", hand_out(3600, [2, 3, 7], F(1)), [600, 900, 2100])
check("10C2", hand_out(180, [1, 2, 3], F(1)), [30, 60, 90])
check("10C3", hand_out(540, [4, 5, 3, 6], F(1)), [120, 150, 90, 180])
check("10C4", hand_out(360, [2, 3, 3, 4], F(1)), [60, 90, 90, 120])
sides = hand_out(112, [7, 24, 25], F(1))
check("10C5a", (sides, sides[0] ** 2 + sides[1] ** 2 == sides[2] ** 2), ([14, 48, 50], True))
check("10C5b", (21 ** 2 + 72 ** 2 == 75 ** 2, (21, 72, 75) != (14, 48, 50)), (True, True))   # same ratio, different size
check("10C5c", any(2 * k + 3 * k > 6 * k for k in range(1, 100)), False)
check("10C6", hand_out(2000, [4, 3, 1], F(1)), [1000, 750, 250])
sets = next(n for n in range(1, 100) if n * (1 * 10 + 2 * 5 + 5 * 2) == 300)
check("10C7", (sets, 2 * sets, 5 * sets), (10, 20, 50))
check("10C8", hand_out(8500, list(simplest(12000, 18000, 30000)), F(1)), [1700, 2550, 4250])

# ---------------- Exercise 10D (degrees per item) ----------------
check("10D1", [F(360, 100) * 25, F(360, 100) * 15, F(360, 36) * 7], [90, 54, 70])
check("10D2", [F(360, 720) * x for x in (300, 180, 120, 120)], [150, 90, 60, 60])
check("10D3", [F(360, 24) * h for h in (8, 7, 3, 2, 4)], [120, 105, 45, 30, 60])
check("10D4", [F(360, 100) * F(str(p)) for p in (45, 20, 15, "12.5", "7.5")], [162, 72, 54, 45, 27])
check("10D5", (F(600, 360) * 84, F(360, 600) * 150), (140, 90))
check("10D6", 120 + 95 + 80 + 75 != 360, True)
per_deg = F(48000, 360)
food_deg = 16000 / per_deg
check("10D7", (per_deg * 105, food_deg, (360 - 105 - food_deg) / 3, per_deg * (360 - 105 - food_deg) / 3), (14000, 120, 45, 6000))
total = next(n for n in range(1, 500) if F(200, 360) * n - F(160, 360) * n == 8)
check("10D8", (total, F(160, 360) * total, F(200, 360) * total), (72, 32, 40))

# ---------------- Exercise 10E (search keeping the product fixed) ----------------
prods = lambda xs, ys: {F(str(x)) * F(str(y)) for x, y in zip(xs, ys)}
check("10E1", [len(prods([6, 9, 12, 18], [24, 16, 12, 8])), len(prods([5, 10, 20], [8, 4, 1])), len(prods(["1.5", 3, "7.5"], [10, 5, 2]))], [1, 2, 1])
k = 8 * 15
check("10E2", (inv_search(k, 10), inv_search(k, 6), inv_search(k, 40)), (12, 20, 3))
check("10E3", inv_search(16 * 21, 24), 14)
check("10E4", inv_search(45 * 8, 45 - 15), 12)
check("10E5", inv_search(24 * 18, 27), 16)
check("10E6", inv_search(12 * F(7, 3), 14, step=F(1, 60)), 2)
check("10E7", inv_search(500 * (36 - 6), 600), 25)
check("10E8", inv_search(15 * 8 * 12, 20 * 9), 8)

# ---------------- Exercise 10F (minute-by-minute simulation) ----------------
check("10F1", simulate([F(1, 10), F(1, 15)], dt=F(1, 10)), 6)
check("10F3", simulate([F(1, 5), F(1, 20)]), 4)
check("10F4", simulate([F(1, 3), -F(1, 9)]), F(9, 2))
tara = next(n for n in range(1, 100) if F(1, 6) + F(1, n) == F(1, 4))
check("10F5", tara, 12)
per_machine_hour = F(1200, 4 * 3)
check("10F6", next(m for m in range(1, 50) if m * per_machine_hour * 2 >= 2000), 10)
done = 2 * (F(1, 12) + F(1, 15) + F(1, 20))
check("10F7", (simulate([F(1, 12), F(1, 15)], start=done, dt=F(1, 10)), 2 + simulate([F(1, 12), F(1, 15)], start=done, dt=F(1, 10))), (4, 6))
check("10F8", simulate([F(1, 8), F(1, 12), -F(1, 6)]), 24)

# ---------------- worked examples and summary ----------------
check("c04", (factor_search(4, 6), 3 * F(3, 2), 2 * F(3, 2)), (F(3, 2), F(9, 2), 3))
check("c06", (8 * F(600, 15), 12 * F(600, 15), hand_out(1400, [8, 12, 15], F(1))[2]), (320, 480, 600))
check("c11", [cm_to_km(D(x) * 2000000) for x in ("3.5", "4.2", "6")], [70, 84, 120])
check("c12", (km_to_cm(D(10) / D("2.5")), cm_to_km(250000)), (400000, D("2.5")))
check("c13", (km_to_cm(360) / 4000000, km_to_cm(360) / 12000000), (9, 3))
check("c18-c21", [hand_out(24, [5, 4, 3], F(1)), hand_out(180, [2, 3, 4], F(1)), hand_out(360, [3, 4, 5, 6], F(1)), hand_out(90, [5, 12, 13], F(1))],
      [[10, 8, 6], [40, 60, 80], [60, 80, 100, 120], [15, 36, 39]])
check("c20", next(n for n in range(1, 100) if n * 21 == 210) * 2, 20)
check("c26", [F(360, 36000) * x for x in (12000, 9000, 6000, 3000, 6000)], [120, 90, 60, 30, 60])
check("c28", [F(90, 135) * a for a in (99, 135, 81, 45, 360)], [66, 90, 54, 30, 240])
check("c34-c36", [inv_search(12 * 15, 9), inv_search(72 * 5, 90), inv_search(72 * 5, F(9, 2)), inv_search(120 * 20, 80)], [20, 4, 80, 30])
check("c39-c42", [simulate([F(1, 6), F(1, 12)]), simulate([F(1, 4), F(1, 12)]), simulate([F(1, 4), -F(1, 12)]), simulate([F(1, 4), F(1, 6), -F(1, 12)])], [4, 3, 6, 3])
check("c43", F(3000) / (10 * F(1800, 6 * 50)), 50)
check("summary", [simplest(24, 36, 60), cm_to_km(800000) * D("3.5"), hand_out(180, [4, 5, 9], F(1)), (F(36, 10) * 30, F(900 * 30, 100)), inv_search(8 * 9, 12)],
      [(2, 3, 5), 28, [40, 50, 90], (108, 270), 6])

# ---------------- figures drawn to the chapter's numbers (parse SVGs) ----------------
def svg(name):
    return open(os.path.join(FIG, name), encoding="utf-8").read()


def pie_angles(s):
    out = []
    for m in re.finditer(r'M ([\d.]+) ([\d.]+) L ([\d.]+) ([\d.]+) A [\d.]+ [\d.]+ 0 \d 0 ([\d.]+) ([\d.]+) Z', s):
        cx, cy, x0, y0, x1, y1 = map(float, m.groups())
        a0 = math.degrees(math.atan2(cy - y0, x0 - cx))
        a1 = math.degrees(math.atan2(cy - y1, x1 - cx))
        out.append(round((a1 - a0) % 360))
    return out


check("fig05 angles", pie_angles(svg("ch10_fig05_budget-pie.svg")), [120, 90, 60, 30, 60])
check("fig06 angles", pie_angles(svg("ch10_fig06_pie-steps.svg")), [144, 144, 90, 72, 54])
check("fig07 angles", pie_angles(svg("ch10_fig07_transport-pie.svg")), [99, 135, 81, 45])
tri = re.search(r'<polygon points="([^"]+)"', svg("ch10_fig04_triangle-angles.svg")).group(1)
P = [tuple(map(float, q.split(","))) for q in tri.split()]


def ang(v, p, q):
    a = math.atan2(p[1] - v[1], p[0] - v[0]) - math.atan2(q[1] - v[1], q[0] - v[0])
    a = abs(math.degrees(a)) % 360
    return round(min(a, 360 - a))


check("fig04 angles", [ang(P[0], P[1], P[2]), ang(P[1], P[0], P[2]), ang(P[2], P[0], P[1])], [40, 60, 80])
lines = [tuple(map(float, m)) for m in re.findall(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" stroke="#6b6b6b" stroke-width="2.5"', svg("ch10_fig02_rf-map.svg"))]
L = sorted(math.hypot(l[2] - l[0], l[3] - l[1]) for l in lines)
check("fig02 map lengths", [round(x / L[2] * 6, 2) for x in L], [3.5, 4.2, 6.0])
pts = [tuple(map(float, m)) for m in re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="5"', svg("ch10_fig09_speed-time-graph.svg"))]
check("fig09 points on xy = 120", all(abs(((x - 80) / 5) * ((340 - y) / 42) - 120) < 0.05 for x, y in pts) and len(pts) == 5, True)

print(f"{ok} re-solves agree, {bad} mismatches")
sys.exit(1 if bad else 0)
