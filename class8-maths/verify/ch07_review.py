"""Strict-review re-solve of every exercise question in Chapter 7 (independent of verify/ch07.py).

Different methods from verify/ch07.py:
- ratios simplified with a hand-written Euclid HCF; proportion tested by comparing simplest forms (not cross products);
- missing terms found by searching a fine grid of candidates;
- sharing done by handing out one "round" at a time (simulation);
- units converted through base-unit tables (metres, grams, millilitres, seconds, square metres);
- temperature found by straight-line interpolation between 0 C = 32 F and 100 C = 212 F (not the formula).
Run:  python verify/ch07_review.py
"""
import sys
from fractions import Fraction as Q

sys.stdout.reconfigure(encoding="utf-8")
fails, count = [], 0


def ok(cond, label):
    global count
    count += 1
    if not cond:
        fails.append(label)


def hcf(a, b):
    while b:
        a, b = b, a % b
    return a


def lowest(*terms):
    t = [Q(x) for x in terms]
    scale = 1
    while any((x * scale).denominator != 1 for x in t):
        scale += 1
    ints = [int(x * scale) for x in t]
    g = 0
    for v in ints:
        g = hcf(g, v)
    return tuple(v // g for v in ints)


def same_ratio(a, b, c, d):
    return lowest(a, b) == lowest(c, d)


def search(pred, lo=Q(0), hi=Q(1000), step=Q(1, 10)):
    """All grid values x in [lo, hi] with pred(x)."""
    out, x = [], lo
    while x <= hi:
        if pred(x):
            out.append(x)
        x += step
    return out


def share(total, parts):
    """Hand out one unit per 'part' each round until the total (in units) is used up."""
    got = [0] * len(parts)
    left = total
    while left > 0:
        for i, p in enumerate(parts):
            got[i] += p
        left -= sum(parts)
    assert left == 0, "total not a multiple of the sum of parts"
    return got


LEN = {"km": 1000, "m": 1, "cm": Q(1, 100), "mm": Q(1, 1000)}
MASS = {"tonne": 10 ** 6, "kg": 1000, "g": 1}
VOL = {"L": 1000, "mL": 1, "cm3": 1, "m3": 10 ** 6}
TIME = {"h": 3600, "min": 60, "s": 1}
MONEY = {"rupee": 100, "paise": 1}


def conv(x, frm, to, table):
    return Q(x) * table[frm] / table[to]


def c_to_f(c):  # interpolate between (0, 32) and (100, 212)
    return 32 + (Q(c) - 0) * (212 - 32) / (100 - 0)


def f_to_c(f):
    return (Q(f) - 32) * (100 - 0) / (212 - 32)


def kmh_to_ms(v):
    return Q(v) * LEN["km"] / TIME["h"]


def ms_to_kmh(v):
    return Q(v) * TIME["h"] / LEN["km"]


# ---------------- Exercise 7A ----------------
ok(lowest(35, conv(1, "m", "cm", LEN)) == (7, 20), "7A 1a")
ok(lowest(400, conv(Q("2.5"), "L", "mL", VOL)) == (4, 25), "7A 1b")
ok(lowest(18, 24) == (3, 4), "7A 1c")
ok(lowest(90, conv(Q("3.60"), "rupee", "paise", MONEY)) == (1, 4), "7A 1d")
allr = 16 - 7 - 5
ok((lowest(7, 5), lowest(5, allr), lowest(allr, 16)) == ((7, 5), (5, 4), (1, 4)), "7A 2")
rects = {"B": (18, 12), "C": (16, 12), "D": (9, 6), "E": (14, 10)}
ok(sorted(k for k, (w, h) in rects.items() if same_ratio(12, 8, w, h)) == ["B", "D"], "7A 3")
ok([same_ratio(4, 6, 6, 9), same_ratio(2, 3, 7, 8), same_ratio(Q("0.5"), 2, 1, 4), lowest(3, 4) == lowest(4, 3)]
   == [True, False, True, False], "7A 4")
ok(not same_ratio(10, 6, 14, 10) and search(lambda h: same_ratio(10, 6, 14, h), 1, 20) == [Q("8.4")], "7A 5")
ok(lowest(27, 45 - 27) == (3, 2) and lowest(45 - 27, 45) == (2, 5), "7A 6")
yrs = [t for t in range(0, 100) if lowest(6 + t, 30 + t) == (1, 2)]
ok(lowest(6, 30) == (1, 5) and lowest(12, 36) == (1, 3) and yrs == [18], "7A 7")
ok([(p, s - p) for s in (36, 54) for p in range(1, s) if lowest(p, s - p) == (2, 7)] == [(8, 28), (12, 42)], "7A 8")

# ---------------- Exercise 7B ----------------
ok([lowest(96, 144), lowest(Q("1.8"), Q("2.4")), lowest(Q(3, 4), Q(5, 8)), lowest(Q(5, 2), Q(10, 3))]
   == [(2, 3), (3, 4), (6, 5), (3, 4)], "7B 1")
ok([same_ratio(5, 9, 35, 63), same_ratio(8, 12, 10, 16), same_ratio(Q("1.2"), Q("1.8"), 4, 6), same_ratio(7, 4, 4, 7)]
   == [True, False, True, False], "7B 2")
ok(search(lambda x: same_ratio(4, 7, x, 42), 1, 100, 1) == [24], "7B 3a")
ok(search(lambda x: same_ratio(9, x, 27, 51), 1, 100, 1) == [17], "7B 3b")
ok(search(lambda x: same_ratio(x, Q("2.5"), 18, 15), Q(1, 10), 20) == [3], "7B 3c")
ok(search(lambda x: same_ratio(Q(3, 4), 5, 6, x), 1, 100, 1) == [40], "7B 3d")
ok(search(lambda x: same_ratio(16, 28, 8, x), 1, 50, Q(1, 2)) == [14]
   and search(lambda x: same_ratio(16, 28, x, 35), 1, 50, Q(1, 2)) == [20]
   and search(lambda x: same_ratio(16, 28, 6, x), 1, 50, Q(1, 2)) == [Q("10.5")]
   and search(lambda x: same_ratio(16, 28, x, Q("3.5")), Q(1, 2), 10, Q(1, 2)) == [2], "7B 4")
ok(Q(4) / Q("1.5") < Q(6) / 2, "7B 5 Jug Q")
ok(search(lambda x: same_ratio(6, 15, 10, x), 1, 100, 1) == [25], "7B 6")
ok(all(lowest(2 * a + b, a + 3 * b) == (11, 18) and lowest(a, a + b) == (3, 8) for a, b in ((3, 5), (6, 10), (9, 15))), "7B 7")
ok(search(lambda x: x > 0 and same_ratio(4, x, x, 25), 1, 50, 1) == [10]
   and search(lambda y: same_ratio(4, 6, 6, y), 1, 50, 1) == [9], "7B 8")

# ---------------- Exercise 7C ----------------
ok(Q(87) / 6 * 10 == 145, "7C 1")
ok(Q(66) / 4 * 10 == 165 and search(lambda L: same_ratio(4, 66, L, 99), 1, 20, Q(1, 2)) == [6], "7C 2")
per_min = Q(45) / Q("2.5")
ok(per_min * 8 == 144 and Q(270) / per_min == 15, "7C 3")
ok(Q(840) / 35 * conv(Q("1.5"), "h", "min", TIME) == 2160, "7C 4")
perkg = {"0.5": Q(65) / Q("0.5"), "1": Q(120), "2.5": Q(290) / Q("2.5")}
ok(min(perkg, key=perkg.get) == "2.5" and perkg["2.5"] == 116, "7C 5")
bricks = [(k, 3 * k) for k in (1, 2, 5)]           # weight of k bricks of 3 kg
square = [(s_, s_ * s_) for s_ in (1, 2, 5)]
ok(len({lowest(a, b) for a, b in bricks}) == 1 and len({lowest(a, b) for a, b in square}) > 1, "7C 6 tables")
ok([Q(x) * 10 / 4 for x in (300, 2, 150)] == [750, 5, 375], "7C 7")
made, t = 0, 0
while made < 1980:          # minute-by-minute simulation
    t += 1
    made += Q(360, 40) + Q(450, 60)
ok(made == 1980 and t == 120, "7C 8 120 min")

# ---------------- Exercise 7D ----------------
ok([x * 100 for x in share(63, [4, 5])] == [2800, 3500], "7D 1 (in hundreds of rupees)")
ok([x * 100 for x in share(18, [2, 7])] == [400, 1400], "7D 2 (in units of 100 mL)")
ok(share(96, [3, 4, 5]) == [24, 32, 40], "7D 3")
ok(share(840, [1, 2, 4]) == [120, 240, 480], "7D 4")
ok([Q(x, 10) for x in share(63, [4, 3])] == [Q("3.6"), Q("2.7")], "7D 5 (in dm)")
ok([(b, g) for b in range(1, 200) for g in range(1, 200) if b - g == 14 and lowest(b, g) == (7, 5)] == [(49, 35)], "7D 6")
j, w = share(30, [3, 2])
ok(search(lambda add: lowest(j + add, w) == (2, 1), 0, 50, 1) == [6], "7D 7")
ok([(a, b) for a in range(1, 300) for b in range(1, 300) if lowest(a, b) == (5, 7) and lowest(a + 6, b + 6) == (3, 4)]
   == [(30, 42)], "7D 8")

# ---------------- Exercise 7E ----------------
ok(conv(Q("3.75"), "km", "m", LEN) == 3750 and conv(2400, "mL", "L", VOL) == Q("2.4")
   and conv(45, "min", "h", TIME) == Q("0.75") and Q("2.5") * conv(1, "m", "cm", LEN) ** 2 == 25000, "7E 1")
ok(kmh_to_ms(54) == 15 and ms_to_kmh(25) == 90, "7E 2")
ok(ms_to_kmh(24) == Q("86.4") < 90, "7E 3 train")
area = 400 * 275
ok(Q(area, 10000) == 11 and round(Q(area, 10000) * Q("2.471"), 1) == Q("27.2"), "7E 4")
ok(c_to_f(30) == 86 and f_to_c(212) == 100 and f_to_c(59) == 15, "7E 5")
ok(round(Q(12 * 15) / Q("10.764"), 1) == Q("16.7"), "7E 6")
ok(conv(Q(2) * Q("1.5") * Q("1.2"), "m3", "L", VOL) == 3600, "7E 7")
need = Q(250 * 160, 10000) * 120
bags = 0
while bags * 50 < need:
    bags += 1
ok(need == 480 and bags == 10, "7E 8")

# ---------------- Exercise 7F ----------------
ok(Q("4.5") * 6 == 27 and search(lambda d: d * 6 == 39, 0, 20) == [Q("6.5")], "7F 1")
ok(conv(8 * 25000, "cm", "km", LEN) == 2, "7F 2")
hall = (6 * 100, 4 * 100)
bed = (Q("4.5") * 100, 4 * 100)  # in cm
area_m2 = (hall[0] * hall[1] + bed[0] * bed[1]) / 10000
ok(area_m2 == 42 and area_m2 * 850 == 35700, "7F 3")
ok(conv(50 * 72, "cm", "m", LEN) == 36 and conv(Q("43.2"), "m", "cm", LEN) / 72 == 60, "7F 4")
k = Q(15, 6)
ok(4 * k == 10 and lowest(6 * 4, 15 * 4 * k) == (4, 25), "7F 5")
fare = lambda d: 30 + 15 * (Q(d) - Q("1.5"))
ok(fare(3) == Q("52.5") and fare(6) == Q("97.5") and not same_ratio(3, fare(3), 6, fare(6)), "7F 6")
speed = Q(18) / (Q(75) / 60)
mins = Q(30) / speed * 60
ok(speed == Q("14.4") and kmh_to_ms(speed) == 4 and mins == 125, "7F 7 (125 min = 2 h 5 min)")
real = 6 * 50000
ok(conv(real, "cm", "km", LEN) == 3 and Q(real, 200000) == Q("1.5"), "7F 8")

# ---------------- Summary quick check ----------------
ok(lowest(45, 60) == (3, 4) and same_ratio(4, 10, 6, 15) and Q(357) / 7 * 3 == 153
   and [x * 100 for x in share(12, [5, 7])] == [500, 700] and kmh_to_ms(36) == 10, "Quick check")

if fails:
    print("\n".join("FAIL " + f for f in fails))
    print(f"{len(fails)} of {count} checks FAILED")
    sys.exit(1)
print(f"All {count} independent re-solves passed.")
