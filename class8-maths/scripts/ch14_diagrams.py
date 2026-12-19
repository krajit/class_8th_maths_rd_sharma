"""Generate all SVG diagrams for Chapter 14 (Area of Triangles and Quadrilaterals).

Run from class8-maths:  python scripts/ch14_diagrams.py
Output: diagrams/ch14/ch14_figXX_<name>.svg  (checked by scripts/check_svgs.py 14), numbered in order of appearance.
Every figure is drawn to scale from coordinates computed here; areas and lengths shown are asserted.
"""
import math
import os
import re
import sys
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(__file__))
from ch01_diagrams import INK, FONT, text, line, poly, circle  # shared drawing helpers
from ch06_diagrams import rect, ORANGE, GREY, BLUE, C1, C2, C3, C4

OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams", "ch14")
os.makedirs(OUT, exist_ok=True)
GREEN = "#3f6b2a"
MINUS = "\u2212"
DASH = 'stroke-dasharray="6 5"'


def svg(name, w, h, body, title):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w)}" height="{int(h)}" '
           f'viewBox="0 0 {int(w)} {int(h)}" font-family="{FONT}">\n<title>{title}</title>\n'
           f'<rect x="0" y="0" width="{int(w)}" height="{int(h)}" fill="#ffffff"/>\n{body}</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", name)


def shoelace(pts):
    s = 0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        s += Fr(x1) * Fr(y2) - Fr(x2) * Fr(y1)
    return abs(s) / 2


class Frame:
    """Maps maths coordinates (y up) to SVG pixels."""
    def __init__(self, ox, oy, s):
        self.ox, self.oy, self.s = ox, oy, s

    def p(self, x, y):
        return (self.ox + x * self.s, self.oy - y * self.s)

    def poly(self, pts, fill="none", w=2, color=INK):
        return poly([self.p(*q) for q in pts], fill, w, color)

    def line(self, a, b, w=2, color=INK, extra=""):
        (x1, y1), (x2, y2) = self.p(*a), self.p(*b)
        return line(x1, y1, x2, y2, w, color, extra)

    def text(self, x, y, s, size=16, anchor="middle", weight="normal", dx=0, dy=0, fill="#000000"):
        X, Y = self.p(x, y)
        return text(X + dx, Y + dy, s, size, anchor, weight, fill)

    def dot(self, x, y, r=3.5):
        X, Y = self.p(x, y)
        return circle(X, Y, r, INK, 1)

    def right_angle(self, corner, d1, d2, size=0.45):
        """Small square at corner; d1, d2 unit directions (maths coords)."""
        cx, cy = corner
        a = (cx + d1[0] * size, cy + d1[1] * size)
        b = (cx + (d1[0] + d2[0]) * size, cy + (d1[1] + d2[1]) * size)
        c = (cx + d2[0] * size, cy + d2[1] * size)
        return poly([self.p(*a), self.p(*b), self.p(*c)], "none", 1.4)


def unit(v):
    n = math.hypot(*v)
    return (v[0] / n, v[1] / n)


def foot(p, a, b):
    """Foot of perpendicular from p to line ab."""
    ax, ay = a
    bx, by = b
    t = ((p[0] - ax) * (bx - ax) + (p[1] - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)
    return (ax + t * (bx - ax), ay + t * (by - ay))


def dim_h(F, x1, x2, y, label, off=-0.6, size=15):
    """Horizontal dimension label below/above a segment (maths coords)."""
    return F.text((x1 + x2) / 2, y + off, label, size)


# ---------------------------------------------------------------- fig01 area vs perimeter
def fig01():
    s = 28
    b = ""
    data = [(9, 2, 70, 70), (5, 5, 390, 70)]
    for (L, W, x0, y0) in data:
        for i in range(L):
            for j in range(W):
                b += rect(x0 + i * s, y0 + j * s, s, s, C1 if L == 9 else C2, 1)
        b += rect(x0, y0, L * s, W * s, "none", 2.4)
        b += text(x0 + L * s / 2, y0 - 14, f"{L} cm", 15)
        b += text(x0 - 10, y0 + W * s / 2, f"{W} cm", 15, "end")
        b += text(x0 + L * s / 2, y0 + W * s + 26, f"Area = {L * W} cm\u00b2", 15, weight="bold")
        b += text(x0 + L * s / 2, y0 + W * s + 48, f"Perimeter = {2 * (L + W)} cm", 15)
    assert (9 * 2, 2 * 11) == (18, 22) and (25, 20) == (5 * 5, 2 * 10)
    b += text(70 + 4.5 * s, 30, "Rectangle P", 16, weight="bold") + text(390 + 2.5 * s, 30, "Square Q", 16, weight="bold")
    svg("ch14_fig01_area-vs-perimeter.svg", 390 + 5 * s + 40, 70 + 5 * s + 64, b,
        "A 9 cm by 2 cm rectangle (area 18, perimeter 22) and a 5 cm square (area 25, perimeter 20) drawn on 1 cm squares")


# ---------------------------------------------------------------- fig02 path around park
def fig02():
    L, W, w = 30, 18, 2.5
    assert (L + 2 * w) * (W + 2 * w) - L * W == 265 == 2 * w * (L + W) + 4 * w * w
    s = 12
    F = Frame(110, 40 + (W + 2 * w) * s, s)
    b = F.poly([(0, 0), (L + 2 * w, 0), (L + 2 * w, W + 2 * w), (0, W + 2 * w)], C1, 2)
    b += F.poly([(w, w), (w + L, w), (w + L, w + W), (w, w + W)], C3, 2)
    b += F.text(w + L / 2, w + W / 2 + 1.2, "Park", 17, weight="bold")
    b += F.text(w + L / 2, w + W / 2 - 1.3, "30 m \u00d7 18 m", 16)
    b += F.text(w + L / 2, w + W - 1.2, "30 m", 15)
    b += F.text(w + 1.0, w + W / 2, "18 m", 15, "start")
    b += F.text(w + L / 2, W + 2 * w + 1.3, "outer: 35 m", 15)
    b += F.text(-0.6, w + W / 2, "outer: 23 m", 15, "end")
    # path width marker on right side
    b += F.line((L + w, W / 2 + w - 3), (L + 2 * w, W / 2 + w - 3), 1.6, ORANGE)
    b += F.text(L + 2 * w + 0.6, W / 2 + w - 3, "2.5 m path", 15, "start", fill=ORANGE)
    svg("ch14_fig02_path-around-park.svg", 110 + (L + 2 * w) * s + 120, 40 + (W + 2 * w) * s + 20, b,
        "A 30 m by 18 m park with a 2.5 m wide path all round it; the outer rectangle is 35 m by 23 m")


# ---------------------------------------------------------------- fig03 cross paths
def fig03():
    L, W, w = 40, 25, 3
    assert w * L + w * W - w * w == 186
    s = 11
    F = Frame(60, 40 + W * s, s)
    b = F.poly([(0, 0), (L, 0), (L, W), (0, W)], C3, 2)
    b += F.poly([(0, (W - w) / 2), (L, (W - w) / 2), (L, (W + w) / 2), (0, (W + w) / 2)], C2, 1.6)
    b += F.poly([((L - w) / 2, 0), ((L + w) / 2, 0), ((L + w) / 2, W), ((L - w) / 2, W)], C2, 1.6)
    b += F.poly([((L - w) / 2, (W - w) / 2), ((L + w) / 2, (W - w) / 2), ((L + w) / 2, (W + w) / 2), ((L - w) / 2, (W + w) / 2)], C4, 1.6)
    b += F.text(L / 2, W + 1.4, "40 m", 15) + F.text(-0.6, W / 2, "25 m", 15, "end")
    b += F.text(L / 4, W / 2 + 2.6, "path 3 m wide", 15)
    b += F.text(L / 2 + 2.2, W * 0.82, "path 3 m wide", 15, "start")
    b += F.text(L * 0.8, W * 0.2, "lawn", 16, weight="bold")
    svg("ch14_fig03_cross-paths.svg", 60 + L * s + 50, 40 + W * s + 30, b,
        "A 40 m by 25 m lawn with two 3 m wide paths crossing in the middle, parallel to the sides; the centre square is shared")


# ---------------------------------------------------------------- fig04 triangle heights
def fig04():
    s = 30
    F1 = Frame(40, 210, s)
    B, C, A = (0, 0), (8, 0), (3, 5)
    b = F1.poly([(0, 0), (8, 0), (8, 5), (0, 5)], "none", 1.4, GREY).replace('stroke-width="1.4"', 'stroke-width="1.4" stroke-dasharray="6 5"')
    b += F1.poly([B, C, A], C1, 2.2)
    b += F1.line(A, (3, 0), 1.8, ORANGE, DASH) + F1.right_angle((3, 0), (1, 0), (0, 1))
    b += F1.text(*A, "A", 16, dy=-12) + F1.text(*B, "B", 16, dx=-10, dy=10) + F1.text(*C, "C", 16, dx=10, dy=10)
    b += F1.text(3, 0, "D", 16, dy=16)
    b += F1.text(3.15, 2.5, "height", 15, "start", fill=ORANGE)
    b += F1.text(5.5, 0, "base", 15, dy=16)
    b += F1.text(4, 6.4, "(a) Height inside", 16, weight="bold")
    assert shoelace([B, C, A]) == Fr(1, 2) * 8 * 5
    F2 = Frame(380, 210, s)
    B2, C2_, A2 = (0, 0), (5, 0), (8, 4)
    b += F2.line((5, 0), (8, 0), 1.6, GREY, DASH)
    b += F2.poly([B2, C2_, A2], C2, 2.2)
    b += F2.line(A2, (8, 0), 1.8, ORANGE, DASH) + F2.right_angle((8, 0), (-1, 0), (0, 1))
    b += F2.text(*A2, "A", 16, dy=-12) + F2.text(*B2, "B", 16, dx=-10, dy=10) + F2.text(*C2_, "C", 16, dy=16)
    b += F2.text(8, 0, "D", 16, dx=10, dy=12)
    b += F2.text(8.2, 2, "height", 15, "start", fill=ORANGE)
    b += F2.text(2.5, 0, "base", 15, dy=16)
    b += F2.text(4.5, 6.4, "(b) Height outside", 16, weight="bold")
    assert shoelace([B2, C2_, A2]) == Fr(1, 2) * 5 * 4
    svg("ch14_fig04_triangle-heights.svg", 380 + 10.5 * s, 240, b,
        "Two triangles: (a) acute triangle ABC inside a dashed rectangle with height AD inside; (b) obtuse triangle ABC with height AD outside, meeting BC extended at D")


# ---------------------------------------------------------------- fig05 any side as base
def fig05():
    B, C, A = (0, 0), (14, 0), (5, 12)
    assert math.dist(A, B) == 13 and math.dist(A, C) == 15
    E = foot(B, A, C)
    assert abs(math.dist(B, E) - 11.2) < 1e-9
    s = 24
    F = Frame(50, 330, s)
    b = F.poly([B, C, A], C1, 2.2)
    b += F.line(A, (5, 0), 1.8, ORANGE, DASH) + F.right_angle((5, 0), (1, 0), (0, 1))
    b += F.line(B, E, 1.8, GREEN, DASH)
    u1 = unit((A[0] - C[0], A[1] - C[1]))
    u2 = unit((B[0] - E[0], B[1] - E[1]))
    b += F.right_angle(E, u1, u2)
    b += F.text(*A, "A", 16, dy=-12) + F.text(*B, "B", 16, dx=-12, dy=8) + F.text(*C, "C", 16, dx=12, dy=8)
    b += F.text(5, 0, "D", 16, dy=16) + F.text(*E, "E", 16, dx=12, dy=-4)
    b += F.text(9.5, 0, "14 cm", 15, dy=18) + F.text(2.0, 6.4, "13 cm", 15, "end")
    b += F.text(10.3, 6.3, "15 cm", 15, "start")
    b += F.text(5.2, 1.4, "12 cm", 15, "start", fill=ORANGE)
    b += F.text(6.0, 4.9, "?", 17, "start", "bold", fill=GREEN)
    svg("ch14_fig05_any-side-base.svg", 50 + 14 * s + 80, 330 + 40, b,
        "Triangle ABC with AB 13 cm, BC 14 cm, CA 15 cm; height AD 12 cm to BC, and the unknown height BE to CA")


# ---------------------------------------------------------------- fig06 equal areas
def fig06():
    s = 26
    F1 = Frame(40, 230, s)
    B, C, A, M = (0, 0), (10, 0), (3, 6), (5, 0)
    b = F1.poly([B, M, A], C1, 2) + F1.poly([M, C, A], C2, 2)
    b += F1.line(A, (3, 0), 1.6, ORANGE, DASH)
    b += F1.text(*A, "A", 16, dy=-12) + F1.text(*B, "B", 16, dx=-10, dy=10) + F1.text(*C, "C", 16, dx=10, dy=10)
    b += F1.text(*M, "M", 16, dy=16)
    b += F1.text(2.5, 0, "|", 15, dy=0) + F1.text(7.5, 0, "|", 15, dy=0)
    b += F1.text(5, 7.4, "(a) BM = MC", 16, weight="bold")
    assert shoelace([B, M, A]) == shoelace([M, C, A]) == 15
    F2 = Frame(360, 230, s)
    h = 5
    b += F2.line((-1, h), (13, h), 2, INK) + F2.text(13.2, h, "l", 16, "start", "bold")
    b += F2.line((-1, 0), (13, 0), 1.2, GREY)
    tops = [(-0.5, h), (4, h), (11, h)]
    fills = [C1, C2, C3]
    for t, f in zip(tops, fills):
        b += F2.poly([(2, 0), (9, 0), t], f, 1.8).replace('fill="', 'fill-opacity="0.55" fill="')
    for t, lab in zip(tops, ["P", "Q", "R"]):
        b += F2.text(*t, lab, 16, dy=-12)
    b += F2.text(2, 0, "B", 16, dx=-6, dy=16) + F2.text(9, 0, "C", 16, dx=6, dy=16)
    b += F2.line((12, 0), (12, h), 1.6, ORANGE) + F2.text(12.2, h / 2, "h", 16, "start", "bold", fill=ORANGE)
    b += F2.text(6, 7.4, "(b) Same base, same height", 16, weight="bold")
    assert len({shoelace([(2, 0), (9, 0), t]) for t in tops}) == 1
    svg("ch14_fig06_equal-areas.svg", 360 + 14 * s + 30, 260, b,
        "(a) Median AM splits triangle ABC into two triangles of equal area; (b) triangles PBC, QBC, RBC on base BC with apexes on line l parallel to BC have equal areas")


# ---------------------------------------------------------------- fig07 shortest perimeter
def fig07():
    s = 34
    F = Frame(60, 280, s)
    B, C = (0, 0), (8, 0)
    h = 3
    Bp = (0, 2 * h)
    A = (4, 3)  # where B'C meets l
    assert abs((A[1] - Bp[1]) * (C[0] - Bp[0]) - (C[1] - Bp[1]) * (A[0] - Bp[0])) < 1e-12
    A1 = (0, 3)
    b = F.line((-1, h), (10, h), 2, INK) + F.text(10.2, h, "l", 16, "start", "bold")
    b += F.poly([B, C, A], C1, 2.2)
    b += F.line(A1, C, 1.6, GREY, DASH) + F.line(A1, B, 1.6, GREY, DASH)
    b += F.line(Bp, A, 1.6, ORANGE, DASH)
    b += F.dot(*Bp) + F.text(*Bp, "B\u2032", 16, dx=-14)
    b += F.line(B, Bp, 1.2, GREY, 'stroke-dasharray="3 4"')
    b += F.text(*A, "A", 16, dy=-14) + F.text(*A1, "A\u2081", 16, dx=-16, dy=-8)
    b += F.text(*B, "B", 16, dx=-10, dy=12) + F.text(*C, "C", 16, dx=10, dy=12)
    b += F.text(4, 0, "8 cm", 15, dy=18) + F.text(8.3, 1.5, "3 cm", 15, "start")
    b += F.line((8.1, 0), (8.1, 3), 1.4, GREY)
    assert math.dist(A, B) == math.dist(A, C) == 5
    svg("ch14_fig07_shortest-perimeter.svg", 60 + 11 * s, 280 + 40, b,
        "Base BC 8 cm with line l 3 cm above it; B' is the mirror image of B in l; the straight line B'C meets l at A, the apex giving the smallest perimeter; A1 is another possible apex")


# ---------------------------------------------------------------- fig08 quadrilateral by diagonal
def fig08():
    A, C = (0, 0), (18, 0)
    Bq, D = (12, 7), (6, -5)
    assert shoelace([A, D, C, Bq]) == Fr(1, 2) * 18 * (7 + 5) == 108
    s = 24
    F = Frame(50, 210, s)
    b = F.poly([A, D, C, Bq], C1, 2.2)
    b += F.line(A, C, 2, INK, DASH)
    b += F.line(Bq, (12, 0), 1.8, ORANGE) + F.right_angle((12, 0), (1, 0), (0, 1))
    b += F.line(D, (6, 0), 1.8, GREEN) + F.right_angle((6, 0), (1, 0), (0, -1))
    b += F.text(*A, "A", 16, dx=-12) + F.text(*C, "C", 16, dx=12) + F.text(*Bq, "B", 16, dy=-12) + F.text(*D, "D", 16, dy=14)
    b += F.text(12, 0, "M", 16, dx=10, dy=14) + F.text(6, 0, "N", 16, dx=-10, dy=-12)
    b += F.text(12.2, 3.5, "7 cm", 15, "start", fill=ORANGE) + F.text(6.2, -2.5, "5 cm", 15, "start", fill=GREEN)
    b += F.text(15, 0, "AC = 18 cm", 15, dy=-12)
    svg("ch14_fig08_quad-diagonal.svg", 50 + 18 * s + 50, 210 + 5 * s + 40, b,
        "Quadrilateral ABCD with diagonal AC 18 cm; perpendiculars BM 7 cm and DN 5 cm from B and D to AC")


# ---------------------------------------------------------------- fig09 grid pentagon
PENT = [(0, 0), (8, 0), (10, 5), (5, 9), (0, 6)]


def fig09():
    assert shoelace(PENT) == Fr(135, 2)
    corners = [[(8, 0), (10, 0), (10, 5)], [(10, 5), (10, 9), (5, 9)], [(5, 9), (0, 9), (0, 6)]]
    assert 90 - sum(shoelace(c) for c in corners) == Fr(135, 2)
    s = 30
    F = Frame(40, 30 + 9 * s, s)
    b = ""
    for c, lab in zip(corners, ["1", "2", "3"]):
        b += F.poly(c, C2, 1.4)
        cx = sum(p[0] for p in c) / 3
        cy = sum(p[1] for p in c) / 3
        b += F.text(cx, cy, lab, 15, weight="bold")
    b = b.replace('<text', '<!--t--><text')  # keep order simple
    fills = F.poly(PENT, C1, 2.4)
    grid = ""
    for i in range(11):
        grid += F.line((i, 0), (i, 9), 0.8, "#9a9a9a")
    for j in range(10):
        grid += F.line((0, j), (10, j), 0.8, "#9a9a9a")
    labels = "".join(x for x in re.findall(r'<!--t--><text[^>]*>[^<]*</text>\n', b))
    b = re.sub(r'<!--t--><text[^>]*>[^<]*</text>\n', '', b) + fills + grid + F.poly(PENT, "none", 2.4) + labels.replace('<!--t-->', '')
    b += F.poly([(0, 0), (10, 0), (10, 9), (0, 9)], "none", 1.6, GREY).replace('stroke-width="1.6"', 'stroke-width="1.6" stroke-dasharray="6 5"')
    for p, lab in zip(PENT, "PQRST"):
        dx = -12 if p[0] == 0 else (12 if p[0] == 10 else 0)
        dy = 14 if p[1] == 0 else (-12 if p[1] == 9 else 0)
        b += F.text(*p, lab, 16, "middle", "bold", dx=dx, dy=dy)
    svg("ch14_fig09_grid-pentagon.svg", 40 + 10 * s + 40, 30 + 9 * s + 40, b,
        "Pentagon PQRST on 1 cm squares with corners P(0,0), Q(8,0), R(10,5), S(5,9), T(0,6), inside a dashed 10 by 9 rectangle; three corner triangles 1, 2, 3 are shaded")


# ---------------------------------------------------------------- fig10 shaded region
def fig10():
    A, Bp, C, D = (0, 12), (20, 12), (20, 0), (0, 0)
    E, Fp = (8, 12), (20, 7)
    assert shoelace([D, E, Fp, C]) == 162 == 240 - 48 - 30
    s = 20
    F = Frame(50, 40 + 12 * s, s)
    b = F.poly([A, Bp, C, D], "none", 2.2)
    b += F.poly([D, E, Fp, C], C1, 2)
    b += F.text(*A, "A", 16, dx=-10, dy=-10) + F.text(*Bp, "B", 16, dx=10, dy=-10) + F.text(*C, "C", 16, dx=10, dy=10)
    b += F.text(*D, "D", 16, dx=-10, dy=10) + F.text(*E, "E", 16, dy=-12) + F.text(*Fp, "F", 16, dx=12)
    b += F.text(4, 12, "8 cm", 15, dy=-14) + F.text(14, 12, "12 cm", 15, dy=-14)
    b += F.text(20, 9.5, "5 cm", 15, "start", dx=8) + F.text(20, 3.5, "7 cm", 15, "start", dx=8)
    b += F.text(10, 0, "20 cm", 15, dy=18) + F.text(0, 6, "12 cm", 15, "end", dx=-8)
    svg("ch14_fig10_shaded-rectangle.svg", 50 + 20 * s + 80, 40 + 12 * s + 40, b,
        "Rectangle ABCD 20 cm by 12 cm; E on AB with AE 8 cm, F on BC with BF 5 cm; the quadrilateral DEFC is shaded")


# ---------------------------------------------------------------- fig11 parallelogram dissection
def fig11():
    D, C, Bq, A = (0, 0), (10, 0), (13, 5), (3, 5)
    X, Y = (3, 0), (13, 0)
    assert shoelace([D, C, Bq, A]) == shoelace([X, Y, Bq, A]) == 50
    s = 24
    F1 = Frame(40, 200, s)
    b = F1.poly([D, C, Bq, A], C1, 2.2)
    b += F1.poly([A, X, D], C2, 1.8)
    b += F1.line(A, X, 2, ORANGE, DASH) + F1.right_angle(X, (1, 0), (0, 1))
    for p, lab, dx, dy in [(D, "D", -10, 12), (C, "C", 10, 12), (Bq, "B", 10, -10), (A, "A", -8, -12), (X, "X", 0, 16)]:
        b += F1.text(*p, lab, 16, dx=dx, dy=dy)
    b += F1.text(6.5, 6.6, "Cut along AX", 16, weight="bold")
    F2 = Frame(420, 200, s)
    b += F2.poly([X, C, Bq, A], C1, 2.2)
    b += F2.poly([Bq, Y, C], C2, 1.8)
    b += F2.right_angle(Y, (-1, 0), (0, 1))
    for p, lab, dx, dy in [(X, "X", -10, 12), (C, "C", 0, 16), (Y, "Y", 10, 12), (Bq, "B", 10, -10), (A, "A", -8, -12)]:
        b += F2.text(*p, lab, 16, dx=dx, dy=dy)
    b += F2.text(8, 6.6, "Move the triangle to the right", 16, weight="bold")
    b += F2.text(8, 0, "base", 15, dy=34) + F2.text(13.2, 2.5, "height", 15, "start", fill=ORANGE)
    svg("ch14_fig11_parallelogram-dissection.svg", 420 + 14 * s + 70, 260, b,
        "Parallelogram ABCD is cut along the height AX; triangle AXD is moved to BYC, making rectangle ABYX with the same base and height")


# ---------------------------------------------------------------- fig12 parallelogram two heights
def fig12():
    D, C, Bq, A = (0, 0), (15, 0), (21, 8), (6, 8)
    assert math.dist(D, A) == 10
    X = (6, 0)
    Z = foot(C, D, A)
    assert abs(math.dist(C, Z) - 12) < 1e-9 and 0 < Z[0] < 6
    assert shoelace([D, C, Bq, A]) == 120
    s = 20
    F = Frame(50, 210, s)
    b = F.poly([D, C, Bq, A], C1, 2.2)
    b += F.line(A, X, 1.8, ORANGE, DASH) + F.right_angle(X, (1, 0), (0, 1))
    b += F.line(C, Z, 1.8, GREEN, DASH) + F.right_angle(Z, unit((A[0] - D[0], A[1] - D[1])), unit((C[0] - Z[0], C[1] - Z[1])))
    for p, lab, dx, dy in [(D, "D", -10, 12), (C, "C", 10, 12), (Bq, "B", 10, -10), (A, "A", 0, -12), (X, "X", 0, 16), (Z, "Z", -14, -4)]:
        b += F.text(*p, lab, 16, dx=dx, dy=dy)
    b += F.text(10.5, 0, "15 cm", 15, dy=18) + F.text(2.2, 4.2, "10 cm", 15, "end")
    b += F.text(6.2, 3, "8 cm", 15, "start", fill=ORANGE) + F.text(10.5, 4.6, "12 cm", 15, "start", fill=GREEN)
    svg("ch14_fig12_parallelogram-heights.svg", 50 + 21 * s + 50, 210 + 40, b,
        "Parallelogram ABCD with DC 15 cm and DA 10 cm; height AX 8 cm to DC and height CZ 12 cm to DA")


# ---------------------------------------------------------------- fig13 Sulba triangle to rectangle
def fig13():
    B, C, A = (0, 0), (14, 0), (5, 9)
    P, Q, Mh = (2.5, 4.5), (9.5, 4.5), (5, 4.5)
    assert shoelace([B, C, A]) == 63 == 14 * Fr(9, 2)
    s = 22
    F1 = Frame(40, 270, s)
    b = F1.poly([B, C, Q, P], C1, 2)
    b += F1.poly([P, Mh, A], C2, 2) + F1.poly([Mh, Q, A], C3, 2)
    b += F1.text(4.2, 6.0, "1", 15, weight="bold") + F1.text(6.3, 6.0, "2", 15, weight="bold")
    for p, lab, dx, dy in [(B, "B", -10, 12), (C, "C", 10, 12), (A, "A", 0, -12), (P, "P", -12, 0), (Q, "Q", 12, 0)]:
        b += F1.text(*p, lab, 16, dx=dx, dy=dy)
    b += F1.text(7, 0, "14 cm", 15, dy=18) + F1.text(7, 10.6, "Cut along PQ and the height", 16, weight="bold")
    F2 = Frame(420, 270, s)
    r1 = [(0, 0), (0, 4.5), (2.5, 4.5)]   # piece 1 after half-turn about P
    r2 = [(14, 0), (14, 4.5), (9.5, 4.5)]  # piece 2 after half-turn about Q
    rot = lambda pt, c: (2 * c[0] - pt[0], 2 * c[1] - pt[1])
    assert sorted(rot(p, P) for p in [P, Mh, A]) == sorted([(2.5, 4.5), (0, 4.5), (0, 0)])
    assert sorted(rot(p, Q) for p in [Mh, Q, A]) == sorted([(14, 4.5), (9.5, 4.5), (14, 0)])
    b += F2.poly([B, C, Q, P], C1, 2) + F2.poly(r1, C2, 2) + F2.poly(r2, C3, 2)
    b += F2.text(0.8, 3.2, "1", 15, weight="bold") + F2.text(13.2, 3.2, "2", 15, weight="bold")
    b += F2.text(7, 0, "14 cm", 15, dy=18) + F2.text(14, 2.25, "4.5 cm", 15, "start", dx=8)
    b += F2.text(7, 10.6, "Turn pieces 1 and 2 down", 16, weight="bold")
    svg("ch14_fig13_sulba-triangle.svg", 420 + 14 * s + 90, 310, b,
        "Triangle with base 14 cm and height 9 cm cut along the line PQ joining the midpoints of two sides and along the height; the two top pieces turn down to make a 14 cm by 4.5 cm rectangle")


# ---------------------------------------------------------------- fig14 rhombus and kite
def fig14():
    s = 12
    F1 = Frame(40 + 12 * s, 40 + 10 * s, s)
    R = [(-12, 0), (0, -5), (12, 0), (0, 5)]
    assert shoelace(R) == 120 and math.dist(R[0], R[1]) == 13
    b = F1.poly(R, C1, 2.2)
    b += F1.line((-12, 0), (12, 0), 1.6, ORANGE, DASH) + F1.line((0, -5), (0, 5), 1.6, GREEN, DASH)
    b += F1.right_angle((0, 0), (1, 0), (0, 1), 0.9)
    b += F1.text(-6.5, 0, "24 cm", 15, dy=-16, fill=ORANGE) + F1.text(0.6, -2.6, "10 cm", 15, "start", fill=GREEN)
    b += F1.text(0, -8, "(a) Rhombus", 16, weight="bold")
    s2 = 4
    F2 = Frame(420, 40 + 60 * s2, s2)
    K = [(0, 0), (-20, -15), (0, -60), (20, -15)]
    assert shoelace([(x, -y) for x, y in K]) == Fr(1, 2) * 60 * 40
    K2 = [(x, y + 60) for x, y in K]
    b += F2.poly(K2, C2, 2.2)
    b += F2.line((0, 60), (0, 0), 1.6, ORANGE, DASH) + F2.line((-20, 45), (20, 45), 1.6, GREEN, DASH)
    b += F2.right_angle((0, 45), (1, 0), (0, 1), 3)
    b += F2.text(1.5, 25, "60 cm", 15, "start", fill=ORANGE) + F2.text(-10, 45, "40 cm", 15, dy=16, fill=GREEN)
    b += F2.text(0, -7, "(b) Kite (patang)", 16, weight="bold")
    svg("ch14_fig14_rhombus-kite.svg", 420 + 20 * s2 + 60, 40 + 60 * s2 + 50, b,
        "(a) Rhombus with diagonals 24 cm and 10 cm crossing at right angles; (b) kite with sticks 60 cm and 40 cm crossing at right angles")


# ---------------------------------------------------------------- fig15 trapezium two copies
def fig15():
    D, C, Bq, A = (0, 0), (10, 0), (7, 4), (1, 4)
    rot = lambda p: (Bq[0] + C[0] - p[0], Bq[1] + C[1] - p[1])
    Ap, Dp = rot(A), rot(D)
    assert (Ap, Dp) == ((16, 0), (17, 4))
    assert shoelace([D, C, Bq, A]) == Fr(1, 2) * 4 * (6 + 10) and shoelace([D, Ap, Dp, A]) == 16 * 4
    s = 28
    F = Frame(40, 200, s)
    b = F.poly([D, C, Bq, A], C1, 2.2) + F.poly([C, Ap, Dp, Bq], C2, 2.2)
    for p, lab, dx, dy in [(D, "D", -10, 12), (C, "C", 0, 16), (Bq, "B", 0, -12), (A, "A", -6, -12),
                           (Ap, "A\u2032", 10, 14), (Dp, "D\u2032", 12, -10)]:
        b += F.text(*p, lab, 16, dx=dx, dy=dy)
    b += F.text(4, 4, "a", 16, "middle", "bold", dy=-12) + F.text(5, 0, "b", 16, "middle", "bold", dy=16)
    b += F.text(12, 4, "b", 16, "middle", "bold", dy=-12) + F.text(13, 0, "a", 16, "middle", "bold", dy=16)
    b += F.line((3, 0), (3, 4), 1.6, ORANGE, DASH) + F.text(3.15, 2, "h", 16, "start", "bold", fill=ORANGE)
    b += F.line((0, -1.2), (16, -1.2), 1.4, INK) + F.line((0, -1.0), (0, -1.4), 1.4) + F.line((16, -1.0), (16, -1.4), 1.4)
    b += F.text(8, -1.2, "a + b", 15, dy=14)
    svg("ch14_fig15_trapezium-copies.svg", 40 + 17 * s + 50, 270, b,
        "Trapezium ABCD with parallel sides a and b and height h, and a half-turned copy joined along BC; together they make a parallelogram with base a + b and height h")


if __name__ == "__main__":
    for f in [fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08, fig09, fig10, fig11, fig12, fig13, fig14, fig15]:
        f()
