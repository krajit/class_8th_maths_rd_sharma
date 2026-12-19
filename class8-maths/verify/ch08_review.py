"""Independent re-solve of every Chapter 8 exercise (strict review).

Does NOT import ch08.py. Methods differ on purpose:
- money is handled in whole paise (integers), never floats;
- percentages are applied as integer "per ten-thousand" steps or with decimal.Decimal;
- unknowns (whole, cost price, rate, time, principal) are found by brute-force search;
- compound growth is simulated year by year in a loop instead of using powers.
"""
import sys
from decimal import Decimal as D, getcontext

sys.stdout.reconfigure(encoding="utf-8")
getcontext().prec = 40

ok = 0
bad = 0


def check(label, got, want):
    global ok, bad
    if got == want:
        ok += 1
    else:
        bad += 1
        print("MISMATCH", label, "got", got, "want", want)


def pct_of(p, q):
    return D(str(p)) * D(str(q)) / 100


def as_pct(part, whole):
    return D(str(part)) * 100 / D(str(whole))


def search_whole(part, p, lo=1, hi=10**7, step=D("0.5")):
    """Smallest W on a grid with p% of W == part."""
    w = D(lo)
    while w <= hi:
        if pct_of(p, w) == D(str(part)):
            return w
        w += step
    return None


def grow(start, rates):
    """Apply successive percentage changes one at a time (rates in percent)."""
    v = D(str(start))
    for r in rates:
        v = v + v * D(str(r)) / 100
    return v


# ---------------- Exercise 8A ----------------
check("8A1a", as_pct(7, 10), 70)
check("8A1b", as_pct(11, 25), 44)
check("8A1c", as_pct(3, 16), D("18.75"))
check("8A1d", as_pct(13, 8), D("162.5"))
check("8A1e", 3 * 200 // 3 == 200 and 200 % 3 != 0, True)  # 66 2/3 %, not exact decimal
check("8A1e-mixed", (200 // 3, 200 % 3), (66, 2))
from math import gcd
def simp(n, d):
    g = gcd(n, d); return (n // g, d // g)
check("8A2a", (simp(64, 100), D(64) / 100), ((16, 25), D("0.64")))
check("8A2b", (simp(8, 100), D(8) / 100), ((2, 25), D("0.08")))
check("8A2c", (simp(375, 1000), D("37.5") / 100), ((3, 8), D("0.375")))
check("8A2d", (simp(225, 100), D(225) / 100), ((9, 4), D("2.25")))
check("8A2e", (simp(4, 1000), D("0.4") / 100), ((1, 250), D("0.004")))
# 8A3: order by cross-multiplication against common denominator 700
vals = {"0.42": D(42) / 100, "3/7": D(3) / 7, "41%": D(41) / 100, "2/5": D(2) / 5}
check("8A3", sorted(vals, key=vals.get), ["2/5", "41%", "0.42", "3/7"])
check("8A4", (as_pct(95, 250), 100 - as_pct(95, 250)), (38, 62))
check("8A5a", (D(3) / 20, as_pct(3, 20)), (D("0.15"), 15))
check("8A5b", (simp(6, 100), as_pct(D("0.06"), 1)), ((3, 50), 6))
check("8A5c", (simp(875, 1000), D("0.875")), ((7, 8), D("0.875")))
check("8A5d", (D(5) / 4, as_pct(5, 4)), (D("1.25"), 125))
check("8A6", (as_pct(52, 40), as_pct(66, 55)), (130, 120))
# 8A7: try class sizes until kabaddi = 6
for n in range(1, 500):
    if n % 5 == 0 and n % 4 == 0 and n - 3 * n // 5 - n // 4 == 6:
        break
check("8A7", (100 - 60 - 25, n), (15, 40))
check("8A8", D(25 * 100 - 82 * 30) * 100 / 3000, D(4) / 3)  # 25/30 - 82/100 = 40/3000, i.e. 1 1/3 points

# ---------------- Exercise 8B ----------------
check("8B1", [pct_of(15, 360), pct_of(4, 2750), pct_of(120, 45), pct_of("0.5", 8000)], [54, 110, 54, 40])
check("8B2", [as_pct(36, 90), as_pct(450, 1800), as_pct(84, 60)], [40, 25, 140])
check("8B3", [3 * 52 + 26, 75 + D("37.5") + D("7.5"), 380 - 19], [pct_of(35, 520), pct_of(16, 750), pct_of(95, 380)])
check("8B4", search_whole(63, 18), 350)
seated = pct_of(92, 12500)
check("8B5", (seated, pct_of(15, seated)), (11500, 1725))
price = search_whole(1350, 45)
check("8B6", (price, price - 1350), (3000, 1650))
# 8B7: search capacity C with 3/8 C + 450 = 3/4 C
cap = next(c for c in range(8, 10**5, 8) if c * 3 // 8 + 450 == c * 3 // 4)
check("8B7", cap, 1200)
for x, y in [(14, 50), (48, 25), (3, 150), (7, 91), (13, 17)]:
    check("8B8-swap", pct_of(x, y), pct_of(y, x))
check("8B8b", [pct_of(50, 14), pct_of(25, 48), pct_of(150, 3)], [7, 12, D("4.5")])

# ---------------- Exercise 8C ----------------
check("8C1", [as_pct(290 - 250, 250), as_pct(1600 - 1360, 1600), as_pct(84 - 48, 48)], [16, 15, 75])
check("8C2", [grow(750, [12]), grow(2400, [-35])], [840, 1560])
check("8C3", grow(45000, [8]), 48600)
check("8C4", next(f for f in range(1, 100) if f * 125 == 45 * 100), 36)
fin = grow(500, [20, -20])
check("8C5", (fin, as_pct(500 - fin, 500)), (480, 4))
check("8C6", as_pct(25 * 16 - (25 * 12 // 10) * (16 * 3 // 4), 25 * 16), 10)
check("8C7", (as_pct(120, 480), as_pct(120, 600)), (25, 20))
t1 = next(D(m) / 10 for m in range(1, 2000) if grow(D(m) / 10, [10, 10]) == D("72.6"))
check("8C8", (t1, as_pct(D("72.6") - t1, t1)), (60, 21))

# ---------------- Exercise 8D (money in paise) ----------------
def paise(r):
    return int(D(str(r)) * 100)

def apply_bp(p, bp):
    """p paise changed by bp basis points (1 bp = 0.01%), exact or error."""
    v = p * (10000 + bp)
    assert v % 10000 == 0, "not exact"
    return v // 10000

check("8D1", [as_pct(552 - 480, 480), as_pct(1250 - 1100, 1250)], [15, 12])
check("8D2", [apply_bp(paise(860), 1500), apply_bp(paise(3200), -750)], [paise(989), paise(2960)])
check("8D3", apply_bp(paise(1450), -1200), paise(1276))
check("8D4", next(c for c in range(1, 10000) if c * 105 == 4410 * 100), 4200)
check("8D5 (GST 5%)", apply_bp(apply_bp(paise(2500), -2000), 500), paise(2100))
cp, sp = 120 * paise("6.50"), 110 * paise(8)
pr = D(sp - cp) * 100 / cp
check("8D6", (sp - cp, pr.quantize(D("0.1"))), (paise(100), D("12.8")))
cp7 = next(c for c in range(1, 10**5) if c * 130 * 90 - c * 10000 == 204 * 10000)
check("8D7", (D(130 * 90 - 10000) / 100, cp7), (17, 1200))
pre = next(c for c in range(1, 10**5) if c * 118 == 1770 * 100)
check("8D8", (pre, 1770 - pre), (1500, 270))

# ---------------- Exercise 8E ----------------
def si(p, r, t):
    total = D(0)
    for _ in range(t):
        total += pct_of(r, p)
    return total

def ci_loop(p, r, years, per_year=1):
    v = D(str(p))
    for _ in range(years * per_year):
        v += v * D(str(r)) / (100 * per_year)
    return v

check("8E1a", (si(6500, 6, 2), 6500 + si(6500, 6, 2)), (780, 7280))
check("8E1b", (si(12000, "7.5", 4), 12000 + si(12000, "7.5", 4)), (3600, 15600))
check("8E2", next(t for t in range(1, 50) if si(9000, 8, t) == 2160), 3)
a3 = ci_loop(15000, 8, 2)
check("8E3", (a3, a3 - 15000), (17496, 2496))
check("8E4", (ci_loop(40000, 5, 3) - 40000) - si(40000, 5, 3), 305)
check("8E5", (ci_loop(24000, 10, 1, 2), ci_loop(24000, 10, 1, 2) - ci_loop(24000, 10, 1)), (26460, 60))
check("8E6", next(r for r in range(1, 50) if si(2500, r, 3) == 600), 8)
check("8E7", next(p for p in range(100, 10**5, 100) if ci_loop(p, 10, 2) == 14520), 12000)
check("8E8", ci_loop(10000, 8, 3) - ci_loop(10000, 8, 2), D("933.12"))

# ---------------- Exercise 8F ----------------
check("8F1", grow(72000, [-10, -10]), 58320)
check("8F2 (app users)", grow(8000, [25, 25, 25]), 15625)
check("8F3", grow(12000, [5, -5]), 11970)
sp4 = grow(3000, [-20, -15])
check("8F4", (sp4, as_pct(3000 - sp4, 3000)), (2040, 32))
# 8F5: price per mL: extra free = P/600, 15% off = 0.85P/500. Compare with P = 600.
check("8F5", (D(600) / 600 < D("0.85") * 600 / 500, (1 - D(500) / 600) * 100 > 15), (True, True))
v, yrs = D(125000), 0
while v >= 60000:
    v = grow(v, [-20]); yrs += 1
check("8F6", (yrs, v), (4, 51200))
check("8F7", grow(600000, [-15, -10, -10]), 413100)
check("8F8", 100 - grow(100, [-10, -10, -10]), D("27.1"))

# ---------------- worked examples and summary (spot re-solves) ----------------
check("c06", (as_pct(168, 240), as_pct(207, 300)), (70, 69))
check("c11 new example", (pct_of(12, 25), pct_of(25, 12)), (3, 3))
check("c13", search_whole(279, 45), 620)
check("c18", as_pct(60, 560).quantize(D("0.1")), D("10.7"))
check("c21b", next(c for c in range(1, 5000) if c * 120 == 1140 * 100), 950)
check("c22", grow(2000, [10, -10]), 1980)
check("c30", next(c for c in range(1, 5000) if c * 105 == 1365 * 100), 1300)
disc = apply_bp(paise(2400), -1500)
gst = apply_bp(disc, 1800) - disc
check("c31 (GST 18%)", (disc, gst, disc + gst), (paise(2040), paise("367.20"), paise("2407.20")))
check("c32", grow(2000, [40, -25]), 2100)
check("c39", ci_loop(16000, 5, 3) - 16000 - si(16000, 5, 3), 122)
check("c40", (ci_loop(8000, 10, 1), ci_loop(8000, 10, 1, 2)), (8800, 8820))
check("c41", next(r for r in range(1, 50) if ci_loop(25000, r, 2) == 30250), 10)
check("c46", grow(240000, [5, 5]), 264600)
check("c47", (grow(80000, [-15] * 3), 80000 - grow(80000, [-15] * 3)), (49130, 30870))
check("c48", (grow(1600, [-25, -10]), grow(1600, [-35])), (1080, 1040))
check("c49", (1 - D(400) / 500) * 100, 20)
check("summary", [as_pct(7, 8), pct_of(18, 650), as_pct(36, 240), grow(900, [12]), ci_loop(10000, 10, 2) - 10000],
      [D("87.5"), 117, 15, 1008, 2100])

print(f"{ok} re-solves agree, {bad} mismatches")
sys.exit(1 if bad else 0)
