"""Generate all SVG diagrams for Chapter 12 (Averages and Line Graphs).

Run from class8-maths:  python scripts/ch12_diagrams.py
Output: diagrams/ch12/ch12_figXX_<name>.svg  (checked by scripts/check_svgs.py 12), numbered in order of appearance.
Dot positions, means, medians and graph points are computed from the chapter's data; key values are asserted.
"""
import os
import sys
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(__file__))
from ch01_diagrams import INK, FONT, text, line, poly, circle  # shared drawing helpers
from ch06_diagrams import rect, ORANGE, GREY, BLUE, C1, C2, C3, C4

OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams", "ch12")
os.makedirs(OUT, exist_ok=True)
GREEN = "#3f6b2a"
LIGHT = "#d9d9d9"


def svg(name, w, h, body, title):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w)}" height="{int(h)}" '
           f'viewBox="0 0 {int(w)} {int(h)}" font-family="{FONT}">\n<title>{title}</title>\n'
           f'<rect x="0" y="0" width="{int(w)}" height="{int(h)}" fill="#ffffff"/>\n{body}</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", name)


def mean(xs):
    return Fr(sum(xs), len(xs))


def median(xs):
    s = sorted(xs)
    n = len(s)
    return Fr(s[n // 2]) if n % 2 else Fr(s[n // 2 - 1] + s[n // 2], 2)


def arrow(x1, y1, x2, y2, color=INK, w=2, both=False):
    import math
    out = line(x1, y1, x2, y2, w, color)
    ends = [(x1, y1, x2, y2)] + ([(x2, y2, x1, y1)] if both else [])
    for a1, b1, a2, b2 in ends:
        a = math.atan2(b2 - b1, a2 - a1)
        p1 = (a2 - 9 * math.cos(a) + 4.5 * math.sin(a), b2 - 9 * math.sin(a) - 4.5 * math.cos(a))
        p2 = (a2 - 9 * math.cos(a) - 4.5 * math.sin(a), b2 - 9 * math.sin(a) + 4.5 * math.cos(a))
        out += f'<polygon points="{a2:.1f},{b2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>\n'
    return out


def numline(x0, y, lo, hi, step, u, label_every=1, unit=""):
    b = line(x0 - 10, y, x0 + (hi - lo) * u + 10, y, 2)
    v = lo
    k = 0
    while v <= hi + 1e-9:
        x = x0 + (v - lo) * u
        b += line(x, y - 5, x, y + 5, 1.6)
        if k % label_every == 0:
            b += text(x, y + 20, f"{v:g}{unit}", 14)
        v += step
        k += 1
    return b


def fulcrum(x, y, label, color=ORANGE, below=True):
    b = poly([(x, y + 30), (x - 9, y + 46), (x + 9, y + 46)], color, 1.5, color) if below else ""
    b += text(x, y + 62, label, 15, "middle", "bold", color)
    return b


def dots(values, x0, y, lo, u, r=7, fill=BLUE, gap=17):
    b, seen = "", {}
    for v in values:
        k = seen.get(v, 0)
        seen[v] = k + 1
        b += circle(x0 + (v - lo) * u, y - 12 - k * gap, r, fill, 1.2, INK)
    return b


# ---------------------------------------------------------------- fig01 balance point
def fig01():
    data = [2, 5, 6, 11]
    m = mean(data)
    assert m == 6
    x0, y, u = 40, 150, 40
    b = numline(x0, y, 0, 12, 1, u)
    b += dots(data, x0, y, 0, u)
    X = lambda v: x0 + v * u
    b += line(X(m), 40, X(m), y, 1.6, ORANGE, 'stroke-dasharray="5,4"')
    b += fulcrum(X(m), y, "mean = 6")
    # distance arrows
    b += arrow(X(6), 70, X(2), 70, GREEN, 2, True) + text((X(2) + X(6)) / 2, 56, "4", 16, "middle", "bold", GREEN)
    b += arrow(X(6), 100, X(5), 100, GREEN, 2, True) + text(X(5.5), 86, "1", 16, "middle", "bold", GREEN)
    b += arrow(X(6), 70, X(11), 70, BLUE, 2, True) + text(X(8.5), 56, "5", 16, "middle", "bold", BLUE)
    b += text(X(2.5), 25, "left: 4 + 1 = 5", 15, "middle", "bold", GREEN)
    b += text(X(9.5), 25, "right: 5", 15, "middle", "bold", BLUE)
    svg("ch12_fig01_balance-point.svg", 2 * x0 + 12 * u, 230, b,
        "Dot plot of 2, 5, 6 and 11 with the mean 6 as the balance point; distances 4 and 1 on the left equal 5 on the right")


# ---------------------------------------------------------------- fig02 including a value
def fig02():
    before = [4, 6, 7, 9, 9]
    after = before + [13]
    assert mean(before) == 7 and mean(after) == 8
    x0, u = 40, 40
    b = ""
    for i, (data, lab, new) in enumerate(((before, "Before: 4, 6, 7, 9, 9", False), (after, "After including 13", True))):
        y = 110 + i * 175
        b += text(x0 - 10, y - 75, lab, 16, "start", "bold")
        b += numline(x0, y, 2, 14, 1, u)
        b += dots([v for v in data if not (new and v == 13)], x0, y, 2, u)
        if new:
            b += dots([13], x0, y, 2, u, fill=ORANGE)
        m = mean(data)
        b += fulcrum(x0 + (m - 2) * u, y, f"mean = {m}")
    b += arrow(x0 + 5 * u, 211, x0 + 6 * u, 211, ORANGE, 2)
    b += text(x0 + 6 * u + 8, 211, "the balance point moves right", 15, "start", "normal", ORANGE)
    svg("ch12_fig02_including-a-value.svg", 2 * x0 + 12 * u, 380, b,
        "Dot plots before and after including 13: the mean moves from 7 to 8")


# ---------------------------------------------------------------- fig03 salaries: mean vs median
def fig03():
    sal = [8, 9, 9, 10, 64]          # thousands of rupees
    assert mean(sal) == 20 and median(sal) == 9
    x0, y, u = 50, 120, 10
    b = numline(x0, y, 0, 70, 10, u, unit="")
    b += dots(sal, x0, y, 0, u, r=4.5, gap=11)
    b += text(x0 + 35 * u, y + 44, "monthly salary (in thousand rupees)", 15)
    for v, lab, col, yy in ((20, "mean = 20", ORANGE, 40), (9, "median = 9", GREEN, 40)):
        X = x0 + v * u
        b += line(X, yy + 12, X, y, 1.8, col, 'stroke-dasharray="5,4"')
        b += text(X + (6 if v == 20 else -6), yy, lab, 15, "start" if v == 20 else "end", "bold", col)
    svg("ch12_fig03_mean-vs-median.svg", 2 * x0 + 70 * u, 180, b,
        "Salaries of five shop workers: four near 9 thousand and one at 64 thousand; the mean 20 thousand is far from most values, the median is 9 thousand")


# ---------------------------------------------------------------- fig04 goals dot plot
def fig04():
    table = [(0, 4), (1, 7), (2, 8), (3, 6), (4, 3), (5, 2)]
    data = [x for x, f in table for _ in range(f)]
    assert len(data) == 30 and mean(data) == Fr(21, 10) and median(data) == 2
    x0, y, u = 60, 200, 70
    b = numline(x0, y, 0, 5, 1, u)
    b += dots(data, x0, y, 0, u, r=7, gap=18)
    b += text(x0 + 2.5 * u, y + 44, "goals scored in a match", 15)
    X = x0 + 2.1 * u
    b += line(X, 40, X, y, 1.8, ORANGE, 'stroke-dasharray="5,4"') + text(X + 8, 34, "mean = 2.1", 15, "start", "bold", ORANGE)
    svg("ch12_fig04_goals-dot-plot.svg", 2 * x0 + 5 * u, 260, b,
        "Dot plot of goals scored in 30 matches: 4, 7, 8, 6, 3 and 2 matches with 0 to 5 goals; mean 2.1")


# ---------------------------------------------------------------- line graph helper
class Axes:
    def __init__(self, x0, y0, w, h, xs, ylo, yhi, ystep, xlabels, ylabel, xlabel, broken=False):
        self.x0, self.y0, self.w, self.h = x0, y0, w, h
        self.xs, self.ylo, self.yhi = xs, ylo, yhi
        self.b = ""
        n = len(xs)
        self.dx = w / (n - 1) if n > 1 else w
        v = ylo
        while v <= yhi + 1e-9:
            y = self.Y(v)
            self.b += line(x0, y, x0 + w, y, 1, LIGHT)
            self.b += text(x0 - 10, y, f"{v:g}", 14, "end")
            v += ystep
        for i, lab in enumerate(xlabels):
            x = x0 + i * self.dx
            self.b += line(x, y0, x, y0 + 5, 1.6)
            if lab:
                self.b += text(x, y0 + 20, lab, 14)
        self.b += line(x0, y0, x0 + w + 10, y0, 2) + line(x0, y0 + (12 if broken else 0), x0, y0 - h - 10, 2)
        if broken:          # zigzag on the vertical axis
            self.b += poly([(x0, y0), (x0 - 6, y0 + 3), (x0 + 6, y0 + 6), (x0 - 6, y0 + 9), (x0, y0 + 12)], "none", 1.8) if False else (
                f'<polyline points="{x0},{y0 - 4} {x0 - 7},{y0 - 8} {x0 + 7},{y0 - 14} {x0 - 7},{y0 - 20} {x0},{y0 - 24}" '
                f'fill="#ffffff" stroke="{INK}" stroke-width="1.8"/>\n')
        self.b += text(x0 + w / 2, y0 + 44, xlabel, 15, "middle", "bold")
        self.b += (f'<text x="{x0 - 52:.1f}" y="{y0 - h / 2:.1f}" font-size="15" text-anchor="middle" font-weight="bold" '
                   f'fill="#1a1a1a" transform="rotate(-90 {x0 - 52:.1f} {y0 - h / 2:.1f})">{ylabel}</text>\n')

    def Y(self, v):
        return self.y0 - (v - self.ylo) / (self.yhi - self.ylo) * self.h

    def X(self, i):
        return self.x0 + i * self.dx

    def series(self, vals, color, marker="circle"):
        pts = [(self.X(i), self.Y(v)) for i, v in enumerate(vals)]
        b = f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{color}" stroke-width="2.5"/>\n'
        for x, y in pts:
            if marker == "circle":
                b += circle(x, y, 5, color, 1, color)
            else:
                b += rect(x - 5, y - 5, 10, 10, color, 1, color)
        return b, pts


# ---------------------------------------------------------------- fig05 school weather station
TEMP = [18, 19, 21, 23, 26, 28, 30, 31, 31, 30, 28, 25, 21]
HOURS = ["6 am", "7", "8", "9", "10", "11", "12", "1 pm", "2", "3", "4", "5", "6 pm"]


def fig05():
    ax = Axes(90, 330, 600, 260, HOURS, 16, 32, 2, HOURS, "temperature (°C)", "time of day", broken=True)
    s, pts = ax.series(TEMP, ORANGE)
    assert max(TEMP) == 31 and TEMP.index(31) == 7
    b = ax.b + s + text(390, 30, "Temperature at the school weather station (one day)", 16, "middle", "bold")
    svg("ch12_fig05_temperature-line-graph.svg", 730, 390, b,
        "Line graph of hourly temperature from 6 am to 6 pm: rises from 18 to 31 degrees at 1 and 2 pm, then falls to 21 at 6 pm")


# ---------------------------------------------------------------- fig06 cricket: two innings
M1 = [6, 14, 19, 31, 38, 44, 57, 63, 72, 83]
M2 = [9, 15, 26, 30, 41, 52, 58, 70, 81, 86]


def fig06():
    ax = Axes(90, 340, 560, 280, list(range(11)), 0, 90, 10, [str(i) for i in range(11)], "total runs", "overs completed")
    s1, _ = ax.series([0] + M1, BLUE, "circle")
    s2, _ = ax.series([0] + M2, ORANGE, "square")
    b = ax.b + s1 + s2
    b += circle(110, 40, 5, BLUE, 1, BLUE) + text(122, 40, "Match 1", 15, "start", "bold", BLUE)
    b += rect(215, 35, 10, 10, ORANGE, 1, ORANGE) + text(232, 40, "Match 2", 15, "start", "bold", ORANGE)
    assert [i + 1 for i in range(10) if M1[i] > M2[i]] == [4]
    svg("ch12_fig06_cricket-runs.svg", 690, 400, b,
        "Total runs after each over in two matches of our school team; Match 1 shown with circles, Match 2 with squares")


# ---------------------------------------------------------------- fig07 Riya's height
HEIGHT = [124, 129, 134, 140, 148, 154, 157]


def fig07():
    ages = [str(a) for a in range(8, 15)]
    ax = Axes(100, 320, 480, 250, ages, 120, 160, 5, ages, "height (cm)", "age (years)", broken=True)
    s, pts = ax.series(HEIGHT, GREEN)
    b = ax.b + s
    for i, ((x, y), v) in enumerate(zip(pts, HEIGHT)):
        b += text(x + 8, y - 14, str(v), 14, "start", "normal", GREEN) if i == 0 else text(x - 8, y - 14, str(v), 14, "end", "normal", GREEN)
    b += text(340, 30, "Riya's height on each birthday", 16, "middle", "bold")
    svg("ch12_fig07_height-line-graph.svg", 620, 380, b,
        "Line graph of Riya's height from age 8 to 14, with the vertical axis starting at 120 cm (zigzag shows the break)")


# ---------------------------------------------------------------- fig08 bus distance-time
BUS = [0, 18, 40, 40, 70, 92, 105]
TIMES = ["7:00", "7:30", "8:00", "8:30", "9:00", "9:30", "10:00"]


def fig08():
    ax = Axes(90, 320, 540, 260, TIMES, 0, 110, 10, TIMES, "distance from depot (km)", "time")
    s, _ = ax.series(BUS, BLUE)
    b = ax.b + s + text(360, 30, "A bus journey", 16, "middle", "bold")
    svg("ch12_fig08_bus-journey.svg", 670, 380, b,
        "Distance-time line graph of a bus from 7:00 to 10:00; flat between 8:00 and 8:30 at 40 km; 105 km at 10:00")


# ---------------------------------------------------------------- fig09 spreadsheet
MARKS = [("Anu", 34, 41, 45, 38), ("Bilal", 28, 35, 40, 33), ("Charu", 45, 39, 48, 44),
         ("Dev", 31, 30, 27, 35), ("Esha", 40, 44, 36, 41)]


def fig09():
    cw, rh, x0, y0 = 110, 34, 60, 40
    heads = ["Name", "Hindi", "English", "Maths", "Science", "Total"]
    b = ""
    # column letters and row numbers
    for j, c in enumerate("ABCDEF"):
        b += rect(x0 + j * cw, y0, cw, 26, "#eeeeee", 1, GREY) + text(x0 + j * cw + cw / 2, y0 + 13, c, 15, "middle", "bold", GREY)
    rows = [heads] + [[n] + [str(v) for v in vs] + [""] for n, *vs in MARKS]
    for i, row in enumerate(rows):
        y = y0 + 26 + i * rh
        b += rect(x0 - 40, y, 40, rh, "#eeeeee", 1, GREY) + text(x0 - 20, y + rh / 2, str(i + 1), 15, "middle", "bold", GREY)
        for j, val in enumerate(row):
            fill = C1 if i == 0 else "#ffffff"
            b += rect(x0 + j * cw, y, cw, rh, fill, 1, GREY)
            b += text(x0 + j * cw + (cw / 2 if i == 0 or j > 0 else 10), y + rh / 2, val, 15,
                      "middle" if (i == 0 or j > 0) else "start", "bold" if i == 0 else "normal")
    # formula bar
    b += rect(x0, y0 + 26 + 6 * rh + 16, 6 * cw, 30, "#ffffff", 1.4, INK)
    b += text(x0 + 10, y0 + 26 + 6 * rh + 31, "In cell F2:  =SUM(B2:E2)", 15, "start", "bold", BLUE)
    assert sum(MARKS[0][1:]) == 158
    svg("ch12_fig09_spreadsheet.svg", x0 + 6 * cw + 30, y0 + 26 + 6 * rh + 60, b,
        "A spreadsheet with columns A to F (Name, Hindi, English, Maths, Science, Total) and rows 1 to 6 for five students; the formula =SUM(B2:E2) is typed in cell F2")


# ---------------------------------------------------------------- fig10 misleading graph
def fig10():
    sales = [520, 540, 560, 580]
    months = ["Jul", "Aug", "Sep", "Oct"]
    b = ""
    for k, (lo, title, col) in enumerate(((500, "(a) Axis starts at 500", ORANGE), (0, "(b) Axis starts at 0", BLUE))):
        x0, y0, H, W = 90 + k * 380, 300, 220, 280
        top = 600
        step = 20 if lo == 500 else 100
        v = lo
        while v <= top:
            y = y0 - (v - lo) / (top - lo) * H
            b += line(x0, y, x0 + W, y, 1, LIGHT) + text(x0 - 8, y, str(v), 14, "end")
            v += step
        for i, (s, m) in enumerate(zip(sales, months)):
            hh = (s - lo) / (top - lo) * H
            b += rect(x0 + 20 + i * 65, y0 - hh, 42, hh, col if k == 0 else C1, 1.4, INK)
            b += text(x0 + 41 + i * 65, y0 + 18, m, 14)
        b += line(x0, y0, x0 + W, y0, 2) + line(x0, y0, x0, y0 - H - 8, 2)
        b += text(x0 + W / 2, 40, title, 16, "middle", "bold")
        b += text(x0 + W / 2, y0 + 44, "school bags sold", 14)
    assert Fr(580 - 500, 520 - 500) == 4
    svg("ch12_fig10_misleading-graph.svg", 800, 360, b,
        "The same sales (520, 540, 560, 580 bags) drawn twice: with the axis starting at 500 the last bar looks four times the first; with the axis starting at 0 the bars look almost equal")


if __name__ == "__main__":
    for f in (fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08, fig09, fig10):
        f()
