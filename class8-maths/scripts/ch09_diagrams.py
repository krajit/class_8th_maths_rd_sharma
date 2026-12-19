"""Generate all SVG diagrams for Chapter 9 (The Baudhayana-Pythagoras Theorem).

Run from class8-maths:  python scripts/ch09_diagrams.py
Output: diagrams/ch09/ch09_figXX_<name>.svg  (checked by scripts/check_svgs.py 09), numbered in order of appearance.
All geometry is drawn to scale from computed coordinates; key lengths are asserted.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ch01_diagrams import INK, FONT, text, line, poly, circle  # shared drawing helpers
from ch06_diagrams import rect, ORANGE, GREY, BLUE, C1, C2, C3

OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams", "ch09")
os.makedirs(OUT, exist_ok=True)
GREEN = "#3f6b2a"


def svg(name, w, h, body, title):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w)}" height="{int(h)}" '
           f'viewBox="0 0 {int(w)} {int(h)}" font-family="{FONT}">\n<title>{title}</title>\n'
           f'<rect x="0" y="0" width="{int(w)}" height="{int(h)}" fill="#ffffff"/>\n{body}</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", name)


def dist(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def right_mark(v, p, q, s=14, color=INK):
    """Small square at vertex v, between directions v->p and v->q."""
    ux, uy = (p[0] - v[0]) / dist(v, p), (p[1] - v[1]) / dist(v, p)
    wx, wy = (q[0] - v[0]) / dist(v, q), (q[1] - v[1]) / dist(v, q)
    a = (v[0] + s * ux, v[1] + s * uy)
    b = (a[0] + s * wx, a[1] + s * wy)
    c = (v[0] + s * wx, v[1] + s * wy)
    return (f'<polyline points="{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f}" '
            f'fill="none" stroke="{color}" stroke-width="1.5"/>\n')


def dline(x1, y1, x2, y2, w=2, color=INK):
    return line(x1, y1, x2, y2, w, color, 'stroke-dasharray="7 5"')


def side_label(p, q, s, away, off=18, size=16, color=INK, weight="bold"):
    """Label at the midpoint of pq, pushed off the side, away from point `away`."""
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    nx, ny = -(q[1] - p[1]), q[0] - p[0]
    n = math.hypot(nx, ny)
    nx, ny = nx / n, ny / n
    if (away[0] - mx) * nx + (away[1] - my) * ny > 0:
        nx, ny = -nx, -ny
    return text(mx + off * nx, my + off * ny, s, size, "middle", weight, color)


def arc(cx, cy, r, a0, a1, color=ORANGE, w=2, dash=True):
    """Arc on screen from angle a0 to a1 (degrees, maths convention, y up)."""
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy - r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
    sweep = 1 if a1 < a0 else 0
    d = ' stroke-dasharray="6 4"' if dash else ""
    return (f'<path d="M {x0:.1f} {y0:.1f} A {r:.1f} {r:.1f} 0 0 {sweep} {x1:.1f} {y1:.1f}" fill="none" '
            f'stroke="{color}" stroke-width="{w}"{d}/>\n')


# ---------------------------------------------------------------- fig01 doubling a square
def fig01():
    b = ""
    # left panel: side doubled -> 4 copies
    s, x0, y0 = 70, 50, 120
    b += text(x0 + s, 40, "Double the side", 16, "middle", "bold", BLUE)
    for i in range(2):
        for j in range(2):
            b += rect(x0 + i * s, y0 + j * s, s, s, fill=C1 if (i, j) == (0, 1) else "#ffffff", sw=2)
    b += text(x0 + s / 2, y0 + 1.5 * s, "1", 18, "middle", "bold")
    b += text(x0 + s, y0 + 2 * s + 28, "area = 4 squares", 16, "middle", "bold", BLUE)
    b += text(x0 + s, y0 + 2 * s + 50, "(4 times, not 2 times)", 15, "middle", "normal", BLUE)
    # right panel: square on the diagonal (a diamond centred on the original square's top-left corner)
    s2, cx, cy = 100, 470, 180            # original square occupies (cx, cy) to (cx+s2, cy+s2)
    b += text(cx, 40, "Square on the diagonal", 16, "middle", "bold", ORANGE)
    diamond = [(cx, cy + s2), (cx + s2, cy), (cx, cy - s2), (cx - s2, cy)]
    tri_in = [(cx, cy + s2), (cx + s2, cy), (cx, cy)]
    b += poly(diamond, fill=C2, w=0.1, color=C2)
    b += poly(tri_in, fill="#e9c9a8", w=0.1, color=C2)
    b += rect(cx, cy, s2, s2, fill="none", sw=2.5, color=BLUE)
    b += poly(diamond, fill="none", w=2.5, color=ORANGE)
    b += dline(cx, cy - s2, cx, cy, 1.5, GREY) + dline(cx - s2, cy, cx, cy, 1.5, GREY)
    b += line(cx, cy + s2, cx + s2, cy, 2.5, INK)
    # number the four triangles of the diamond
    for lab, (tx, ty) in zip("1234", [(cx + 30, cy + 30), (cx + 30, cy - 30), (cx - 30, cy - 30), (cx - 30, cy + 30)]):
        b += text(tx, ty, lab, 17, "middle", "bold", ORANGE)
    b += text(cx + 72, cy + 74, "5", 17, "middle", "bold", BLUE)
    b += text(cx + s2 + 14, cy + s2 + 20, "original square = triangles 1 + 5", 15, "end", "bold", BLUE)
    b += text(cx, cy + s2 + 50, "square on diagonal = triangles 1 + 2 + 3 + 4", 15, "middle", "bold", ORANGE)
    assert abs(dist(diamond[0], diamond[1]) - s2 * math.sqrt(2)) < 1e-9
    svg("ch09_fig01_doubling-square.svg", 680, 360, b,
        "Left: a square with its side doubled is made of 4 copies of the original. Right: the square drawn on the "
        "diagonal of a square is made of 4 equal triangles, while the original square has 2.")


# ---------------------------------------------------------------- fig02 halving a square
def fig02():
    s, x0, y0 = 240, 60, 40
    mids = [(x0 + s / 2, y0), (x0 + s, y0 + s / 2), (x0 + s / 2, y0 + s), (x0, y0 + s / 2)]
    b = rect(x0, y0, s, s, fill="#ffffff", sw=2.5)
    b += poly(mids, fill=C2, w=2.5, color=ORANGE)
    b += dline(x0 + s / 2, y0, x0 + s / 2, y0 + s, 1.5, GREY) + dline(x0, y0 + s / 2, x0 + s, y0 + s / 2, 1.5, GREY)
    for (mx, my) in mids:
        b += circle(mx, my, 4, fill=INK, w=1)
    b += text(x0 + s / 2, y0 + s + 28, "Join the midpoints of the sides", 16, "middle", "bold", BLUE)
    tx = x0 + s + 40
    b += text(tx, y0 + 70, "The dashed lines cut the", 15, "start", "normal")
    b += text(tx, y0 + 92, "big square into 8 equal triangles.", 15, "start", "normal")
    b += text(tx, y0 + 130, "The orange square has 4 of them.", 15, "start", "bold", ORANGE)
    b += text(tx, y0 + 168, "So its area is half", 15, "start", "bold", ORANGE)
    b += text(tx, y0 + 190, "of the big square.", 15, "start", "bold", ORANGE)
    assert abs(dist(mids[0], mids[1]) ** 2 - s * s / 2) < 1e-6
    svg("ch09_fig02_halving-square.svg", tx + 330, y0 + s + 60, b,
        "A square with the midpoints of its sides joined to make a tilted square. Dashed lines through the midpoints "
        "cut the big square into 8 equal triangles; the tilted square contains 4 of them, so it has half the area.")


# ---------------------------------------------------------------- fig03 isosceles right triangle
def fig03():
    L, px, py = 120, 110, 280
    P, Q, R = (px, py), (px + L, py), (px, py - L)
    b = rect(px, py, L, L, fill=C1, sw=2, color=BLUE)                 # square on leg PQ (below)
    b += line(px, py + L, px + L, py, 1.5, BLUE)
    hs = [Q, (px + 2 * L, py - L), (px + L, py - 2 * L), R]            # square on hypotenuse (outward)
    b += poly(hs, fill=C2, w=2.5, color=ORANGE)
    b += line(hs[0][0], hs[0][1], hs[2][0], hs[2][1], 1.5, ORANGE) + line(hs[1][0], hs[1][1], hs[3][0], hs[3][1], 1.5, ORANGE)
    b += poly([P, Q, R], fill="#ffffff", w=3, color=INK)
    b += right_mark(P, Q, R)
    b += side_label(P, R, "a", Q) + side_label(P, Q, "a", R, off=-18)
    b += side_label(Q, R, "c", P, off=16, color=ORANGE)
    b += text(px + L + 16, py + L / 2, "a²", 18, "start", "bold", BLUE)
    b += text(px + 2 * L - 10, py - 1.6 * L, "c² = 2a²", 18, "start", "bold", ORANGE)
    b += text(px + L + 140, py + 40, "leg square: 2 triangles", 15, "start", "bold", BLUE)
    b += text(px + L + 140, py + 64, "hypotenuse square: 4 triangles", 15, "start", "bold", ORANGE)
    assert abs(dist(Q, R) - L * math.sqrt(2)) < 1e-9 and abs(dist(hs[0], hs[1]) - dist(Q, R)) < 1e-9
    svg("ch09_fig03_isosceles-right-triangle.svg", px + L + 440, py + L + 30, b,
        "An isosceles right triangle with equal sides a and hypotenuse c. The square on a leg (area a squared) is 2 "
        "triangles; the square on the hypotenuse is 4 triangles, so c squared = 2 a squared.")


# ---------------------------------------------------------------- fig04 squares on the three sides (3, 4, 5)
def tilted_grid(p0, p1, p3, n, color):
    """Grid of n x n inside the parallelogram p0, p1, p0+p3-p0+p1-p0 (a square here)."""
    b = ""
    for k in range(1, n):
        t = k / n
        a = (p0[0] + t * (p1[0] - p0[0]), p0[1] + t * (p1[1] - p0[1]))
        bb = (a[0] + p3[0] - p0[0], a[1] + p3[1] - p0[1])
        b += line(a[0], a[1], bb[0], bb[1], 0.8, color)
        a = (p0[0] + t * (p3[0] - p0[0]), p0[1] + t * (p3[1] - p0[1]))
        bb = (a[0] + p1[0] - p0[0], a[1] + p1[1] - p0[1])
        b += line(a[0], a[1], bb[0], bb[1], 0.8, color)
    return b


def fig04():
    u = 30
    px, py = 130, 250
    P, Q, R = (px, py), (px + 4 * u, py), (px, py - 3 * u)
    b = ""
    # square on PQ (4 x 4), below
    b += rect(px, py, 4 * u, 4 * u, fill=C1, sw=2, color=BLUE) + tilted_grid(P, Q, (px, py + 4 * u), 4, BLUE)
    # square on PR (3 x 3), left
    b += rect(px - 3 * u, py - 3 * u, 3 * u, 3 * u, fill=C3, sw=2, color=GREEN)
    b += tilted_grid((px - 3 * u, py - 3 * u), R, (px - 3 * u, py), 3, GREEN)
    # square on QR (5 x 5), outward
    o = (3 * u, -4 * u)
    Q2, R2 = (Q[0] + o[0], Q[1] + o[1]), (R[0] + o[0], R[1] + o[1])
    b += poly([Q, Q2, R2, R], fill=C2, w=2, color=ORANGE) + tilted_grid(R, Q, R2, 5, ORANGE)
    b += poly([P, Q, R], fill="#ffffff", w=3, color=INK)
    b += right_mark(P, Q, R)
    b += side_label(P, R, "3", Q, off=-14, size=15) + side_label(P, Q, "4", R, off=-14, size=15)
    b += side_label(Q, R, "5", P, off=-13, size=15)
    b += text(px + 2 * u, py + 2 * u, "16", 22, "middle", "bold", BLUE)
    b += text(px - 1.5 * u, py - 1.5 * u, "9", 22, "middle", "bold", GREEN)
    cx, cy = (Q[0] + R2[0]) / 2, (Q[1] + R2[1]) / 2
    b += text(cx, cy, "25", 22, "middle", "bold", ORANGE)
    b += text(px + 4 * u + 150, py + 60, "9 + 16 = 25", 20, "middle", "bold")
    b += text(px + 4 * u + 150, py + 88, "3² + 4² = 5²", 18, "middle", "bold")
    assert abs(dist(Q, R) - 5 * u) < 1e-9 and abs(dist(Q, Q2) - 5 * u) < 1e-9
    svg("ch09_fig04_squares-on-sides.svg", px + 4 * u + 260, py + 4 * u + 30, b,
        "A right triangle with sides 3, 4 and 5 units. The squares on the sides are drawn as grids of 9, 16 and 25 "
        "unit squares, and 9 + 16 = 25.")


# ---------------------------------------------------------------- fig05 rearrangement proof
def fig05():
    a, b_, u = 2, 3, 46
    S = (a + b_) * u
    out = ""
    for panel, x0 in enumerate((60, 60 + S + 120)):
        y0 = 70
        out += rect(x0, y0, S, S, fill="#ffffff", sw=2.5)
        A, B = a * u, b_ * u
        if panel == 0:
            tilt = [(x0 + A, y0), (x0 + S, y0 + A), (x0 + B, y0 + S), (x0, y0 + B)]
            out += poly(tilt, fill=C2, w=2.5, color=ORANGE)
            corners = [[(x0, y0), (x0 + A, y0), (x0, y0 + B)], [(x0 + A, y0), (x0 + S, y0), (x0 + S, y0 + A)],
                       [(x0 + S, y0 + A), (x0 + S, y0 + S), (x0 + B, y0 + S)], [(x0 + B, y0 + S), (x0, y0 + S), (x0, y0 + B)]]
            for t in corners:
                out += poly(t, fill=C1, w=2, color=BLUE)
            out += text(x0 + S / 2, y0 + S / 2, "c²", 24, "middle", "bold", ORANGE)
            out += text(x0 + A / 2, y0 - 14, "a", 16, "middle", "bold") + text(x0 + A + B / 2, y0 - 14, "b", 16, "middle", "bold")
            out += text(x0 - 14, y0 + B / 2, "b", 16, "middle", "bold") + text(x0 - 14, y0 + B + A / 2, "a", 16, "middle", "bold")
            out += side_label(tilt[0], tilt[1], "c", (x0 + S / 2, y0 + S / 2), off=-16, size=16, color=ORANGE)
            assert abs(dist(tilt[0], tilt[1]) - math.hypot(A, B)) < 1e-9 and abs(dist(tilt[1], tilt[2]) - math.hypot(A, B)) < 1e-9
            out += text(x0 + S / 2, y0 + S + 34, "4 triangles + c²", 17, "middle", "bold")
        else:
            out += rect(x0, y0, A, A, fill=C3, sw=2, color=GREEN)
            out += rect(x0 + A, y0 + A, B, B, fill=C3, sw=2, color=GREEN)
            out += poly([(x0 + A, y0), (x0 + S, y0), (x0 + S, y0 + A)], fill=C1, w=2, color=BLUE)
            out += poly([(x0 + A, y0), (x0 + A, y0 + A), (x0 + S, y0 + A)], fill=C1, w=2, color=BLUE)
            out += poly([(x0, y0 + A), (x0 + A, y0 + A), (x0 + A, y0 + S)], fill=C1, w=2, color=BLUE)
            out += poly([(x0, y0 + A), (x0, y0 + S), (x0 + A, y0 + S)], fill=C1, w=2, color=BLUE)
            out += text(x0 + A / 2, y0 + A / 2, "a²", 22, "middle", "bold", GREEN)
            out += text(x0 + A + B / 2, y0 + A + B / 2, "b²", 22, "middle", "bold", GREEN)
            out += text(x0 + A / 2, y0 - 14, "a", 16, "middle", "bold") + text(x0 + A + B / 2, y0 - 14, "b", 16, "middle", "bold")
            out += text(x0 - 14, y0 + A / 2, "a", 16, "middle", "bold") + text(x0 - 14, y0 + A + B / 2, "b", 16, "middle", "bold")
            out += text(x0 + S / 2, y0 + S + 34, "4 triangles + a² + b²", 17, "middle", "bold")
        out += text(x0 + S / 2, 30, f"Arrangement {panel + 1}", 17, "middle", "bold", BLUE)
    svg("ch09_fig05_rearrangement-proof.svg", 60 + 2 * S + 120 + 40, 70 + S + 60, out,
        "Two copies of a square of side a + b, each holding four equal right triangles with legs a and b. In the first, "
        "the space left over is one tilted square of side c. In the second, the space left over is a square of side a "
        "and a square of side b. So c squared = a squared + b squared.")


# ---------------------------------------------------------------- fig06 Bhaskara's proof
def fig06():
    a, b_, u = 3, 5, 34
    d = b_ - a
    ox, oy = 250, 210                               # screen position of inner-square corner (0, 0); y up in maths

    def sc(p):
        return (ox + p[0] * u, oy - p[1] * u)

    outer = [(0, -a), (b_, 0), (d, b_), (-a, d)]
    tris = [[(0, 0), (b_, 0), (0, -a)], [(d, 0), (d, b_), (b_, 0)], [(d, d), (-a, d), (d, b_)], [(0, d), (0, -a), (-a, d)]]
    out = poly([sc(p) for p in outer], fill="#ffffff", w=3, color=ORANGE)
    for t in tris:
        out += poly([sc(p) for p in t], fill=C1, w=2, color=BLUE)
        out += right_mark(sc(t[0]), sc(t[1]), sc(t[2]), s=11, color=BLUE)
    out += poly([sc(p) for p in [(0, 0), (d, 0), (d, d), (0, d)]], fill=C3, w=2, color=GREEN)
    cx, cy = sc((d / 2, d / 2))
    out += text(cx, cy, "b−a", 15, "middle", "bold", GREEN)
    # labels on triangle 1: legs b (along x-axis) and a (down)
    out += text(*sc((b_ / 2, -0.5)), "b", 16, "middle", "bold", BLUE)
    out += text(*sc((0.45, -a / 2 - 0.2)), "a", 16, "middle", "bold", BLUE)
    out += poly([sc(p) for p in outer], fill="none", w=3, color=ORANGE)
    out += side_label(sc(outer[0]), sc(outer[1]), "c", (cx, cy), off=18, size=17, color=ORANGE)
    out += side_label(sc(outer[1]), sc(outer[2]), "c", (cx, cy), off=18, size=17, color=ORANGE)
    for k in range(4):
        assert abs(dist(outer[k], outer[(k + 1) % 4]) - math.hypot(a, b_)) < 1e-9
    tx = ox + b_ * u + 70
    out += text(tx, 120, "Square on the hypotenuse", 16, "start", "bold", ORANGE)
    out += text(tx, 150, "= 4 triangles + small square", 16, "start", "normal")
    out += text(tx, 185, "c² = 4 × ½ab + (b − a)²", 17, "start", "bold")
    out += text(tx, 215, "    = 2ab + b² − 2ab + a²", 17, "start", "bold")
    out += text(tx, 245, "    = a² + b²", 17, "start", "bold", ORANGE)
    svg("ch09_fig06_bhaskara-proof.svg", tx + 270, oy + a * u + 50, out,
        "Bhaskara's figure: the square on the hypotenuse c is cut into four right triangles with legs a and b and a "
        "small square of side b minus a in the middle. The algebra shows c squared = a squared + b squared.")


# ---------------------------------------------------------------- fig07 mason checks a corner
def fig07():
    u, ox, oy = 150, 90, 330
    A, B = (ox + 1.6 * u, oy), (ox, oy - 1.2 * u)
    b = rect(ox - 18, oy - 1.2 * u - 60, 18, 1.2 * u + 78, fill="#e5e5e5", sw=2, color=GREY)
    b += rect(ox - 18, oy, 1.6 * u + 100, 18, fill="#e5e5e5", sw=2, color=GREY)
    b += text(ox - 34, oy - 1.2 * u - 40, "wall", 15, "end", "bold", GREY)
    b += text(ox + 1.6 * u + 60, oy + 40, "wall", 15, "middle", "bold", GREY)
    b += line(ox, oy, A[0], A[1], 3, BLUE) + line(ox, oy, B[0], B[1], 3, BLUE)
    b += line(A[0], A[1], B[0], B[1], 3, ORANGE)
    b += circle(A[0], A[1], 5, fill=INK, w=1) + circle(B[0], B[1], 5, fill=INK, w=1)
    b += right_mark((ox, oy), A, B, s=16)
    b += text((ox + A[0]) / 2, oy - 16, "1.6 m", 16, "middle", "bold", BLUE)
    b += text(ox + 34, (oy + B[1]) / 2, "1.2 m", 16, "middle", "bold", BLUE)
    b += text((A[0] + B[0]) / 2 + 15, (A[1] + B[1]) / 2 - 45, "tape: 2.0 m", 16, "start", "bold", ORANGE)
    assert abs(dist(A, B) - 2.0 * u) < 1e-9
    svg("ch09_fig07_mason-corner.svg", A[0] + 140, oy + 70, b,
        "The corner of a room seen from above. Marks are made 1.2 m along one wall and 1.6 m along the other; the "
        "tape between the marks measures 2.0 m.")


# ---------------------------------------------------------------- fig08 ladder against a wall
def fig08():
    u, wx, gy = 46, 120, 340
    foot, top = (wx + 2.5 * u, gy), (wx, gy - 6 * u)
    b = rect(wx - 30, gy - 6.6 * u, 30, 6.6 * u, fill="#e5e5e5", sw=2, color=GREY)
    for k in range(1, 13):
        y = gy - k * 0.5 * u
        b += line(wx - 30, y, wx, y, 0.8, GREY)
    b += line(30, gy, wx + 2.5 * u + 140, gy, 3, GREY)
    # ladder: two rails and rungs
    nx, ny = (top[1] - foot[1]), -(top[0] - foot[0])
    n = math.hypot(nx, ny)
    nx, ny = 6 * nx / n, 6 * ny / n
    b += line(foot[0] - nx, foot[1] - ny, top[0] - nx, top[1] - ny, 3, ORANGE)
    b += line(foot[0] + nx, foot[1] + ny, top[0] + nx, top[1] + ny, 3, ORANGE)
    for k in range(1, 13):
        t = k / 13
        x, y = foot[0] + t * (top[0] - foot[0]), foot[1] + t * (top[1] - foot[1])
        b += line(x - nx, y - ny, x + nx, y + ny, 2, ORANGE)
    b += right_mark((wx, gy), foot, top, s=16)
    b += line(wx - 44, gy, wx - 44, top[1], 1.5, BLUE) + line(wx - 52, gy, wx - 36, gy, 1.5, BLUE)
    b += line(wx - 52, top[1], wx - 36, top[1], 1.5, BLUE) + dline(wx - 36, top[1], wx, top[1], 1.2, BLUE)
    b += text(wx - 54, (gy + top[1]) / 2, "h = ?", 16, "end", "bold", BLUE)
    b += text((wx + foot[0]) / 2, gy + 22, "2.5 m", 16, "middle", "bold", BLUE)
    b += text((foot[0] + top[0]) / 2 + 40, (foot[1] + top[1]) / 2, "ladder 6.5 m", 16, "start", "bold", ORANGE)
    assert abs(dist(foot, top) - 6.5 * u) < 1e-9
    svg("ch09_fig08_ladder.svg", foot[0] + 200, gy + 45, b,
        "A ladder 6.5 m long leans against a wall. Its foot is 2.5 m from the wall. The height h it reaches on the "
        "wall is unknown.")


# ---------------------------------------------------------------- fig09 TV screen
def fig09():
    u, x0, y0 = 3.5, 80, 50
    W, H = 80 * u, 60 * u
    b = rect(x0 - 10, y0 - 10, W + 20, H + 20, fill="#333333", sw=2, color=INK)
    b += rect(x0, y0, W, H, fill=C1, sw=1.5, color=BLUE)
    b += rect(x0 + W / 2 - 40, y0 + H + 10, 80, 10, fill="#555555", sw=1, color=INK)
    b += rect(x0 + W / 2 - 80, y0 + H + 20, 160, 8, fill="#555555", sw=1, color=INK)
    b += line(x0, y0 + H, x0 + W, y0, 2.5, ORANGE)
    b += text(x0 + W / 2 + 26, y0 + H / 2 + 6, "diagonal = ?", 17, "start", "bold", ORANGE)
    b += text(x0 + W / 2, y0 - 28, "80 cm", 16, "middle", "bold", BLUE)
    b += text(x0 + W + 24, y0 + H / 2, "60 cm", 16, "start", "bold", BLUE)
    assert abs(math.hypot(W, H) - 100 * u) < 1e-9
    svg("ch09_fig09_tv-screen.svg", x0 + W + 110, y0 + H + 50, b,
        "A TV screen 80 cm wide and 60 cm high, with its diagonal drawn. The diagonal length is unknown.")


# ---------------------------------------------------------------- fig10 broken bamboo
def fig10():
    u, fx, gy = 38, 120, 400
    brk = (fx, gy - 4 * u)
    tip = (fx + 3 * u, gy)
    b = line(30, gy, tip[0] + 140, gy, 3, GREY)
    b += line(fx, gy, brk[0], brk[1], 7, GREEN)
    b += line(brk[0], brk[1], tip[0], tip[1], 7, GREEN)
    b += dline(fx, brk[1], fx, gy - 9 * u, 2, GREY)
    b += text(fx + 14, gy - 9 * u + 4, "where the top was (9 m tall)", 15, "start", "normal", GREY)
    b += right_mark((fx, gy), tip, brk, s=16)
    b += text(fx - 16, (gy + brk[1]) / 2, "x", 18, "end", "bold", BLUE)
    b += text((brk[0] + tip[0]) / 2 + 24, (brk[1] + tip[1]) / 2 - 22, "9 − x", 17, "start", "bold", ORANGE)
    b += text((fx + tip[0]) / 2, gy + 22, "3 m", 16, "middle", "bold", BLUE)
    b += circle(brk[0], brk[1], 5, fill=ORANGE, w=1)
    b += text(fx - 16, brk[1] - 18, "break", 15, "end", "bold", ORANGE)
    assert abs(dist(brk, tip) - 5 * u) < 1e-9 and 4 + 5 == 9
    svg("ch09_fig10_broken-bamboo.svg", tip[0] + 220, gy + 45, b,
        "A bamboo 9 m tall breaks at height x. The top part, of length 9 minus x, bends over and its tip touches the "
        "ground 3 m from the foot.")


# ---------------------------------------------------------------- fig11 root 2 on the number line
def fig11():
    u, ox, ly = 170, 70, 260
    b = line(ox - 40, ly, ox + 3 * u + 40, ly, 2.5, INK)
    for k in range(4):
        x = ox + k * u
        b += line(x, ly - 8, x, ly + 8, 2.5, INK) + text(x, ly + 26, str(k), 17, "middle", "bold")
    b += rect(ox, ly - u, u, u, fill=C1, sw=2, color=BLUE)
    b += line(ox, ly, ox + u, ly - u, 3, ORANGE)
    b += arc(ox, ly, math.sqrt(2) * u, 45, 0)
    px = ox + math.sqrt(2) * u
    b += circle(px, ly, 6, fill=ORANGE, w=1)
    b += text(px, ly + 26, "√2", 17, "middle", "bold", ORANGE)
    b += text(px + 2, ly + 50, "≈ 1.414", 15, "middle", "normal", ORANGE)
    b += text(ox + u / 2 - 20, ly - u / 2 - 18, "√2", 17, "middle", "bold", ORANGE)
    b += text(ox + u + 16, ly - u / 2, "1", 16, "start", "bold", BLUE)
    b += text(ox + u / 2, ly - u - 16, "1", 16, "middle", "bold", BLUE)
    b += text(px + 60, ly - 110, "compass: centre 0,", 15, "start", "normal", ORANGE)
    b += text(px + 60, ly - 90, "radius = diagonal", 15, "start", "normal", ORANGE)
    svg("ch09_fig11_sqrt2-number-line.svg", ox + 3 * u + 60, ly + 70, b,
        "A unit square stands on the number line between 0 and 1. Its diagonal has length root 2. An arc with centre 0 "
        "and radius equal to the diagonal meets the number line at root 2, about 1.414.")


# ---------------------------------------------------------------- fig12 square-root spiral
def fig12():
    u, cx, cy = 62, 350, 245
    pts = [(1.0, 0.0)]
    for k in range(8):                      # 8 triangles: hypotenuses root 2 ... root 9
        x, y = pts[-1]
        r = math.hypot(x, y)
        pts.append((x - y / r, y + x / r))   # step 1 unit at right angles, anticlockwise
    sc = [(cx + x * u, cy - y * u) for x, y in pts]
    b = ""
    for k in range(8):
        fill = C1 if k % 2 == 0 else C3
        b += poly([(cx, cy), sc[k], sc[k + 1]], fill=fill, w=1.5, color=BLUE)
        b += right_mark(sc[k], (cx, cy), sc[k + 1], s=9, color=BLUE)
    labels = ["1", "√2", "√3", "2", "√5", "√6", "√7", "√8", "3"]
    for k, (x, y) in enumerate(pts):
        r = math.hypot(x, y)
        assert abs(r - math.sqrt(k + 1)) < 1e-9
        lx, ly = cx + (x / r) * (r * u + 22), cy - (y / r) * (r * u + 22)
        if k:
            b += text(lx, ly, labels[k], 16, "middle", "bold", ORANGE if k in (3, 8) else INK)
    b += circle(cx, cy, 4, fill=INK, w=1)
    x, y = sc[0]
    b += text((cx + x) / 2, cy + 16, "1", 15, "middle", "bold", BLUE)
    for k in (0, 1):
        mx, my = (sc[k][0] + sc[k + 1][0]) / 2, (sc[k][1] + sc[k + 1][1]) / 2
        b += text(mx + 14, my + 2, "1", 15, "middle", "bold", BLUE)
    svg("ch09_fig12_sqrt-spiral.svg", 480, 420, b,
        "A square-root spiral. Starting from a line of length 1, each new right triangle adds an outer side of length 1. "
        "The lines from the centre have lengths 1, root 2, root 3, 2, root 5, root 6, root 7, root 8 and 3.")


if __name__ == "__main__":
    for f in (fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08, fig09, fig10, fig11, fig12):
        f()
