"""Independent re-solve of every Chapter 12 exercise (strict review).
Does NOT import verify/ch12.py. Uses different methods: fair-share levelling,
balance search, median by trimming ends, frequency tables expanded to lists,
and graph values measured from the SVG files."""
import sys, re, glob, itertools
from fractions import Fraction as F
sys.stdout.reconfigure(encoding="utf-8")
N = 0
def ok(name, got, want):
    global N
    assert got == want, f"{name}: got {got}, want {want}"
    N += 1

def level_mean(xs):
    """Balance point found WITHOUT summing and dividing: L(m) - R(m) is linear
    between consecutive data values, so locate the segment where it changes
    sign and solve that linear piece exactly."""
    xs = sorted(F(x) for x in xs)
    g = lambda m: sum(m - x for x in xs if x < m) - sum(x - m for x in xs if x > m)
    pts = sorted(set(xs))
    for lo, hi in zip(pts, pts[1:]):
        if g(lo) == 0: return lo
        if g(lo) < 0 < g(hi):
            return lo - g(lo) * (hi - lo) / (g(hi) - g(lo))
    return pts[-1] if g(pts[-1]) == 0 else pts[0]
def trim_median(xs):
    xs = sorted(xs)
    while len(xs) > 2: xs = xs[1:-1]
    return F(sum(xs), len(xs))
def expand(vals, freqs): return [v for v, f in zip(vals, freqs) for _ in range(f)]
def bal(xs, m): return (sum(m - x for x in xs if x < m), sum(x - m for x in xs if x > m))

# ---------- 12A ----------
ok("A1", level_mean([7,12,9,15,7]), 10); ok("A1b", bal([7,12,9,15,7],10), (7,7))
ok("A2", bal([4,8,10,14],9), (6,6))
ok("A3a", level_mean(range(1,31)), F(31,2)); ok("A3b", level_mean(range(2,61,2)), 31)
ok("A3c", level_mean(range(5,151,5)), F(155,2))
ok("A4", next(v for v in range(0,50) if level_mean([5,6,6,9,12,v])==8), 10)
ok("A5", (bal([1,4,10],5), bal([1,4,10],6)), ((5,5),(7,4)))
ok("A6", (level_mean([7,8,9]), level_mean([2,10,12])), (8,8))
ok("A7", level_mean([18,22,25,31,34]), 26); ok("A7b", bal([18,22,25,31,34],26), (13,13))
ok("A8a", level_mean([2,4]), 3); ok("A8b", level_mean([5,5,5,5,10]), 6)

# ---------- 12B ----------
five = [20]*5
ok("B1a", level_mean(five+[26]), 21); ok("B1b", level_mean([20]*4), 20)
eight = [F(35,2)]*8; ok("B2", level_mean([x+4 for x in eight]), F(43,2))
w = [480]*12; ok("B3", level_mean([x+35-10 for x in w]), 505)
d = [12,15,18,21,24]; ok("B4", (level_mean(d), level_mean([3*x for x in d]), level_mean([F(x,3) for x in d])), (18,54,6))
d = [11,14,15,18,22]; ok("B5a", level_mean(d), 16); ok("B5b", level_mean(d+[10,22]), 16)
ok("B5c", next(v for v in range(50) if level_mean(d+[13,15,v])==16), 20)
ok("B6c", level_mean(d+[10,25]), F(115,7))
ten = [18]*10; ok("B7", level_mean([2*x+3 for x in ten]), 39)
ok("B8", next(v for v in range(200) if level_mean([40]*9+[v])==42), 60)

# ---------- 12C ----------
ok("C1", trim_median([13,7,22,9,18,30,11]), 13)
ok("C2", F(29,2)*6, 87)
ok("C3", next(y for y in range(60) if level_mean([9,14,6,11,y,16])==12), 16)
# C4: a model list of 30 values with mean 52.4 containing a 95
vals = [95] + [F(1572-95, 29)]*29; ok("C4a", level_mean(vals), F(262,5))
vals[0] = 59; ok("C4", level_mean(vals), F(256,5))
d = [14,19,23,27,31,36,42,45]; ok("C5a", trim_median(d), 29); ok("C5b", trim_median(d+[29]), 29)
ok("C5c", trim_median(d+[10,50]), 29)
ok("C5d", all(trim_median(d[:i]+d[i+1:]) != 29 for i in range(8)), True)
ok("C6a1", trim_median([2,3,4,5]), F(7,2)); ok("C6a2", trim_median([3,3,3,5]), 3)
ok("C6b1", trim_median([1,2,3,4,5,10,11]), 4); ok("C6b2", trim_median([1,2,2,10,11]), 2)
ok("C6c1", (trim_median([1,2,3,4]), trim_median([1,2,3])), (F(5,2), 2))
ok("C6c2", (trim_median([1,2,2,2,5]), trim_median([1,2,2,2])), (2, 2))
m = level_mean([45,48,50,52,55,6]); ok("C7", (m, round(float(m),1), trim_median([45,48,50,52,55,6])), (F(128,3), 42.7, 49))
ok("C8", 7*15 - 6*14, 21)

# ---------- 12D (expand tables to lists) ----------
def fq(v,f): L = expand(v,f); return level_mean(L), trim_median(L), len(L)
ok("D1", fq([1,2,3,4],[5,9,4,2]), (F(43,20), 2, 20))
ok("D2", fq([2,3,4,5,6],[3,5,8,3,1]), (F(37,10), 4, 20))
L = expand([4,6,8,10,12],[3,6,5,4,2]); ok("D3", (sum(L), level_mean(L), trim_median(L), len(L)), (152, F(38,5), 8, 20))
ok("D4", next(k for k in range(1,40) if level_mean(expand([0,1,2,3],[6,k,5,3]))==F(5,4)), 6)
L = expand([1,2,3,4,5],[9,8,4,3,1]); ok("D5", (min(L), max(L), level_mean(L), trim_median(L), len(L)), (1,5,F(54,25),2,25))
ok("D6", level_mean(L) < 3, True)

# ---------- SVG measurement ----------
def svg(n): return open(glob.glob(f"../class8-maths/diagrams/ch12/ch12_fig{n}_*.svg")[0], encoding="utf-8").read()
def yscale(s, xmax=None):
    t = [(float(x), float(y), float(v)) for x, y, v in re.findall(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*text-anchor="end"[^>]*>([\d.]+)</text>', s)]
    if xmax is not None: t = [q for q in t if q[0] < xmax]
    t = [q for q in t if q[0] == t[0][0]]   # axis labels only (same x column)
    (_, y0, v0), (_, y1, v1) = t[0], t[-1]
    return lambda y: v0 + (y - y0) * (v1 - v0) / (y1 - y0)
def series(s):
    out = []
    for pts in re.findall(r'<polyline points="([^"]+)" fill="none"', s):
        out.append([tuple(map(float, p.split(","))) for p in pts.split()])
    return out
def r05(v): return round(v * 2) / 2

s = svg("05"); f = yscale(s); T = [r05(f(y)) for _, y in series(s)[0]]
ok("svg05", T, [18,19,21,23,26,28,30,31,31,30,28,25,21])
hours = list(range(6, 19))
ok("E2a", T[hours.index(16)], 28); ok("E2b", [h for h, t in zip(hours, T) if t == 30], [12, 15])
rises = [b - a for a, b in zip(T, T[1:])]
ok("E7a", hours[T.index(max(T))], 13); ok("E7b", all(r > 0 for r in rises[:7]), True)
ok("E7d", (-min(rises), max(rises)), (4, 3))

s = svg("06"); f = yscale(s); S = [[round(f(y)) for _, y in ser] for ser in series(s)]
ok("svg06", S, [[0,6,14,19,31,38,44,57,63,72,83],[0,9,15,26,30,41,52,58,70,81,86]])

s = svg("07"); f = yscale(s); ok("svg07", [round(f(y)) for _, y in series(s)[0]], [124,129,134,140,148,154,157])

s = svg("08"); f = yscale(s); B = [round(f(y)) for _, y in series(s)[0]]
ok("svg08", B, [0,18,40,40,70,92,105])
gaps = [b - a for a, b in zip(B, B[1:])]
ok("E1", (B[1], gaps.index(0), B[-1]), (18, 2, 105))
ok("E4", (max(gaps), gaps.index(max(gaps)), max(gaps)*2, F(B[-1], 3)), (30, 3, 60, 35))

# E3, E5, E6 (data in the text)
r = [42,38,45,40,52,68,75]; ch = [b-a for a,b in zip(r,r[1:])]
ok("E3", (ch.index(max(ch)), sum(r), round(sum(r)/7,1)), (4, 360, 51.4))
bi = [120,95,88,104,130,142]; bu = [60,82,90,78,55,48]; mo = "Jun Jul Aug Sep Oct Nov".split()
ok("E5b", [m for m,a,b in zip(mo,bi,bu) if b > a], ["Aug"])
cb = [b-a for a,b in zip(bi,bi[1:])]; ok("E5c", (cb, mo[cb.index(max(cb))+1]), ([-25,-7,16,26,12], "Oct"))
ok("E5d", [m for m,a,b in zip(mo,bi,bu) if a == 2*b], ["Jun"])
p = [180,172,160,141,118,152]; cp = [b-a for a,b in zip(p,p[1:])]
ok("E6", (cp, cp.index(min(cp)), p[0]-p[4]), ([-8,-12,-19,-23,34], 3, 62))

# fig09 spreadsheet
s = svg("09"); tx = [t.strip() for t in re.findall(r">([^<]+)<", s) if t.strip()]
names = ["Anu","Bilal","Charu","Dev","Esha"]
G = {n: list(map(int, tx[tx.index(n)+1: tx.index(n)+5])) for n in names}
col = lambda j: [G[n][j] for n in names]
ok("F1", (G["Esha"][2], G["Bilal"][1]), (36, 35))
ok("F2", sum(G["Dev"]), 123)
ok("F3", (level_mean(col(3)), level_mean(col(0)) < level_mean(col(1))), (F(191,5), True))
M = col(2); M[3] = 37; ok("F4", level_mean(M), F(206,5))
ok("c43", (level_mean(col(2)), max(names, key=lambda n: sum(G[n]))), (F(196,5), "Charu"))
ok("F5", (F(800,200), round(600/9200*100,1)), (4, 6.5))
# F6: equal spacing of uneven years
yrs = [2000,2010,2015,2020,2025]; g = [b-a for a,b in zip(yrs,yrs[1:])]; ok("F6", g, [10,5,5,5])
ok("F7", (18+17+6+4+3, [F(b,2) for b in (18,17,6,4,3)], F(18,48)), (48, [9,F(17,2),3,2,F(3,2)], F(3,8)))
grid = [[10,3,8],[5,7,9],[6,11,4]]
lines = grid + [list(c) for c in zip(*grid)] + [[grid[i][i] for i in range(3)], [grid[i][2-i] for i in range(3)]]
ok("F8", (all(level_mean(l)==7 for l in lines), len(set(itertools.chain(*grid)))), (True, 9))

# fig10 bars
s = svg("10"); f = yscale(s, xmax=200)
bars = [(float(x), float(y)) for x, y in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)" width="42', s)]
ok("svg10a", [round(f(y)) for x, y in bars if x < 400], [520,540,560,580])
f2 = yscale(s, xmax=10**9); t2 = [q for q in re.findall(r'<text x="(46[\d.]+)" y="([\d.]+)"[^>]*>(\d+)</text>', s)]
g2 = lambda y: 0 + (float(t2[0][1]) - y) * 600 / (float(t2[0][1]) - float(t2[-1][1]))
ok("svg10b", [round(g2(y)) for x, y in bars if x > 400], [520,540,560,580])
ok("c44", round(60/520*100,1), 11.5)
# summary quick check
ok("QC", (level_mean([4,9,11,16]), 15+6, trim_median([3,8,8,12,20,25]), level_mean(expand([1,2,3],[3,4,3]))), (10,21,10,2))
print(f"ch12_review: {N} independent checks passed")
