"""Generate all SVG diagrams for Chapter 4 (Quadrilaterals).

Run from the class8-maths folder:  python scripts/ch04_diagrams.py
Output: diagrams/ch04/ch04_figXX_<name>.svg
Every shape is built from its given lengths and angles in "math" coordinates (y up),
and the interior angles are re-measured and asserted before drawing, so all figures are to scale.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ch01_diagrams import INK, FILLS, FONT, line, poly, circle  # shared drawing helpers
from ch01_diagrams import text as _text


def text(*a, **k):
    """Label with a thin white outline so it stays readable where it crosses a line."""
    return _text(*a, **k).replace("<text ", '<text stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round" paint-order="stroke" ', 1)

OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams", "ch04")
os.makedirs(OUT, exist_ok=True)
ORANGE = "#c9661a"
GREY = "#6b6b6b"


def svg(name, w, h, body, title):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}" font-family="{FONT}">\n<title>{title}</title>\n'
           f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>\n' + body + "</svg>\n")
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", name)


# ------------------------------------------------------------------ vector geometry (math coords)
def dirv(deg):
    return (math.cos(math.radians(deg)), math.sin(math.radians(deg)))


def add(p, q, k=1.0):
    return (p[0] + k * q[0], p[1] + k * q[1])


def sub(p, q):
    return (p[0] - q[0], p[1] - q[1])


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def heading(p, q):
    """Direction of the ray p -> q in degrees, 0..360."""
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])) % 360


def ray_meet(p, dp, q, dq):
    """Point where ray p + t*dir(dp) meets ray q + s*dir(dq); asserts both t, s > 0."""
    u, v = dirv(dp), dirv(dq)
    det = u[0] * (-v[1]) - u[1] * (-v[0])
    rx, ry = q[0] - p[0], q[1] - p[1]
    t = (rx * (-v[1]) - ry * (-v[0])) / det
    s = (u[0] * ry - u[1] * rx) / det
    assert t > 0 and s > 0, "rays do not meet ahead"
    return add(p, u, t)


def ccw_angle(v, p_from, p_to):
    """Angle turned anticlockwise at v from ray v->p_from to ray v->p_to (0..360)."""
    return (heading(v, p_to) - heading(v, p_from)) % 360


def interior(pts):
    """Interior angles of an anticlockwise polygon."""
    n = len(pts)
    return [ccw_angle(pts[i], pts[(i + 1) % n], pts[i - 1]) for i in range(n)]


def quad_from_angles(A, B, D, ab, ad):
    """Anticlockwise quadrilateral ABCD with A at the origin, AB along the x-axis,
    interior angles A, B, D (degrees) and lengths AB, AD. C is where the two rays meet."""
    pA, pB = (0.0, 0.0), (ab, 0.0)
    pD = add(pA, dirv(A), ad)
    pC = ray_meet(pB, 180 - B, pD, A + 180 + D)
    return [pA, pB, pC, pD]


def check_angles(pts, want, tol=0.01):
    got = interior(pts)
    for g, w in zip(got, want):
        if w is not None:
            assert abs(g - w) < tol, f"angle {g:.3f} should be {w}"
    return got


def rotate(pts, deg, about=(0, 0)):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [(about[0] + c * (x - about[0]) - s * (y - about[1]),
             about[1] + s * (x - about[0]) + c * (y - about[1])) for x, y in pts]


# ------------------------------------------------------------------ drawing in a frame
class Frame:
    """Maps math coordinates to SVG pixels: X = ox + s*x, Y = oy - s*y."""

    def __init__(self, ox, oy, s):
        self.ox, self.oy, self.s = ox, oy, s

    def __call__(self, p):
        return (self.ox + self.s * p[0], self.oy - self.s * p[1])


def fit(pts, x0, y0, w, h):
    """Frame that fits the points into the pixel box (x0, y0, w, h), centred."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    s = min(w / (max(xs) - min(xs)), h / (max(ys) - min(ys)))
    ox = x0 + (w - s * (max(xs) - min(xs))) / 2 - s * min(xs)
    oy = y0 + h - (h - s * (max(ys) - min(ys))) / 2 + s * min(ys)
    return Frame(ox, oy, s)


def fpoly(F, pts, fill="none", w=2.4, color=INK):
    return poly([F(p) for p in pts], fill=fill, w=w, color=color)


def fseg(F, p, q, w=2, color=INK, dash=False):
    a, b = F(p), F(q)
    return line(a[0], a[1], b[0], b[1], w, color, 'stroke-dasharray="7 5"' if dash else "")


def arc_path(F, v, a0, sweep, r, color=INK, w=1.6):
    """Arc of radius r px at vertex v, from heading a0 turning anticlockwise by sweep degrees."""
    cx, cy = F(v)
    n = max(8, int(abs(sweep) / 4))
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + sweep * i / n)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy - r * math.sin(a):.1f}")
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="{w}"/>\n'


def angle_mark(F, v, p_from, p_to, label=None, r=26, lr=None, n=1, color=INK, size=15,
               lcolor=None, weight="normal"):
    """Mark the anticlockwise angle at v from ray v->p_from to ray v->p_to."""
    a0, sw = heading(v, p_from), ccw_angle(v, p_from, p_to)
    out = "".join(arc_path(F, v, a0, sw, r + 5 * k, color) for k in range(n))
    if label:
        lr = lr or r + 20
        b = math.radians(a0 + sw / 2)
        cx, cy = F(v)
        out += text(cx + lr * math.cos(b), cy - lr * math.sin(b), label, size,
                    fill=lcolor or (ORANGE if color == ORANGE else "#000000"), weight=weight)
    return out


def right_mark(F, v, p1, p2, k=13):
    """Small square in the corner at v between rays v->p1 and v->p2 (assumed 90 degrees)."""
    a, b = F(v), F(p1)
    c = F(p2)
    ua = ((b[0] - a[0]) / math.dist(a, b), (b[1] - a[1]) / math.dist(a, b))
    ub = ((c[0] - a[0]) / math.dist(a, c), (c[1] - a[1]) / math.dist(a, c))
    q1 = (a[0] + k * ua[0], a[1] + k * ua[1])
    q3 = (a[0] + k * ub[0], a[1] + k * ub[1])
    q2 = (q1[0] + k * ub[0], q1[1] + k * ub[1])
    return (f'<polyline points="{q1[0]:.1f},{q1[1]:.1f} {q2[0]:.1f},{q2[1]:.1f} '
            f'{q3[0]:.1f},{q3[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.5"/>\n')


def ticks(F, p, q, n=1, at=0.5, L=9, color=INK):
    """n short tick marks across segment pq (equal-length marks)."""
    a, b = F(p), F(q)
    d = math.dist(a, b)
    ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    nx, ny = -uy, ux
    m = (a[0] + at * (b[0] - a[0]), a[1] + at * (b[1] - a[1]))
    out = ""
    for k in range(n):
        off = (k - (n - 1) / 2) * 6
        cx, cy = m[0] + off * ux, m[1] + off * uy
        out += line(cx - L * nx, cy - L * ny, cx + L * nx, cy + L * ny, 2, color)
    return out


def arrows(F, p, q, n=1, at=0.5, L=9):
    """n arrowheads (chevrons) on segment pq, pointing from p to q (parallel marks)."""
    a, b = F(p), F(q)
    d = math.dist(a, b)
    ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    nx, ny = -uy, ux
    m = (a[0] + at * (b[0] - a[0]), a[1] + at * (b[1] - a[1]))
    out = ""
    for k in range(n):
        off = (k - (n - 1) / 2) * 11
        tx, ty = m[0] + (off + 4) * ux, m[1] + (off + 4) * uy
        pts = [(tx - L * ux + 0.7 * L * nx, ty - L * uy + 0.7 * L * ny), (tx, ty),
               (tx - L * ux - 0.7 * L * nx, ty - L * uy - 0.7 * L * ny)]
        out += f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{INK}" stroke-width="2"/>\n'
    return out


def vlabels(F, pts, names, off=20, size=18, centre=None, extra=None, place=None):
    """Vertex letters placed outside the shape, away from its centre."""
    c = centre or (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
    out = ""
    for i, (p, s) in enumerate(zip(pts, names)):
        d = dist(p, c) or 1
        ux, uy = (p[0] - c[0]) / d, (p[1] - c[1]) / d
        X, Y = F(p)
        if place and s in place:
            out += text(X + place[s][0], Y + place[s][1], s, size, weight="bold")
            continue
        o = off + (extra or {}).get(s, 0)
        out += text(X + o * ux, Y - o * uy, s, size, weight="bold")
    return out


def plabel(F, p, s, dx=0, dy=0, size=15, anchor="middle", fill="#000000", weight="normal"):
    X, Y = F(p)
    return text(X + dx, Y + dy, s, size, anchor, weight, fill)


def seg_label(F, p, q, s, off=16, size=15, fill="#000000", side=1):
    """Label beside the middle of segment pq (side=+1 to the left of p->q, -1 right)."""
    a, b = F(p), F(q)
    d = math.dist(a, b)
    nx, ny = (b[1] - a[1]) / d, -(b[0] - a[0]) / d   # left normal in SVG coords
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    return text(m[0] - side * off * nx, m[1] - side * off * ny, s, size, fill=fill)


def dot(F, p, r=3.5, color=INK):
    X, Y = F(p)
    return circle(X, Y, r, fill=color, w=1, color=color)


def compass_arc(F, centre, radius, a_mid, half=14, color=GREY):
    """Short construction arc of the given radius (math units) around heading a_mid."""
    return arc_path(F, centre, a_mid - half, 2 * half, F.s * radius, color, 1.4)


def caption(x, y, s, size=16, anchor="middle", weight="bold", fill="#000000"):
    return text(x, y, s, size, anchor, weight, fill)


# ================================================================== FIGURES
def fig01():
    pts = [(0, 0), (6.2, 0), (5.0, 3.8), (0.8, 3.0)]
    A, B, C, D = pts
    F = fit(pts, 60, 50, 400, 300)
    ang = interior(pts)
    b = fpoly(F, pts, fill=FILLS[0])
    b += fseg(F, A, C, 2, INK, dash=True) + fseg(F, B, D, 2, INK, dash=True)
    for i, nm in enumerate("ABCD"):
        b += angle_mark(F, pts[i], pts[(i + 1) % 4], pts[i - 1], f"∠{nm}", r=24, lr=48)
    b += vlabels(F, pts, "ABCD")
    x = 520
    rows = [("Vertices:", "A, B, C, D"), ("Sides:", "AB, BC, CD, DA"), ("Angles:", "∠A, ∠B, ∠C, ∠D"),
            ("Diagonals (dashed):", "AC and BD"), ("Opposite sides:", "AB and CD; BC and DA"),
            ("Adjacent sides:", "e.g. AB and BC"), ("Opposite angles:", "∠A and ∠C; ∠B and ∠D")]
    for k, (h, v) in enumerate(rows):
        b += text(x, 70 + 40 * k, h, 16, "start", "bold") + text(x, 89 + 40 * k, v, 16, "start")
    svg("ch04_fig01_parts-of-quadrilateral.svg", 830, 380, b,
        "Quadrilateral ABCD with its four angles marked and its two diagonals dashed, and a list of its parts")
    return ang


def fig02():
    b = ""
    cv = [(0, 0), (5, 0), (4.4, 3.4), (0.6, 2.8)]
    F = fit(cv, 50, 40, 300, 220)
    b += fpoly(F, cv, fill=FILLS[0]) + fseg(F, cv[0], cv[2], 2, dash=True) + fseg(F, cv[1], cv[3], 2, dash=True)
    b += vlabels(F, cv, "ABCD")
    b += caption(200, 315, "Convex quadrilateral") + text(200, 340, "Every angle is less than 180°.", 15) \
        + text(200, 362, "Both diagonals lie inside.", 15)
    dart = [(0, 0), (5, 0), (2.6, 1.4), (2.5, 4.0)]
    ang = check_angles(dart, [None, None, None, None])
    assert ang[2] > 180
    G = fit(dart, 470, 40, 300, 220)
    b += fpoly(G, dart, fill=FILLS[1]) + fseg(G, dart[0], dart[2], 2, dash=True)
    b += fseg(G, dart[1], dart[3], 2, ORANGE, dash=True)
    b += angle_mark(G, dart[2], dart[3], dart[1], None, r=18)
    b += plabel(G, dart[2], f"{ang[2]:.0f}°", 0, 34, 15, fill=ORANGE, weight="bold")
    b += vlabels(G, dart, "PQRS", place={"R": (22, -10)})
    b += caption(620, 315, "Concave quadrilateral") + text(620, 340, "∠R is more than 180° (a reflex angle).", 15) \
        + text(620, 362, "Diagonal QS lies outside.", 15)
    b += line(410, 30, 410, 370, 1.2, GREY, 'stroke-dasharray="4 4"')
    svg("ch04_fig02_convex-concave.svg", 820, 385, b,
        "A convex quadrilateral with both diagonals inside, and a concave quadrilateral PQRS with a reflex angle at R and diagonal QS outside")


def fig03():
    pts = [(0, 0), (6.4, 0), (5.4, 4.0), (0.9, 3.3)]
    A, B, C, D = pts
    F = fit(pts, 60, 40, 460, 300)
    b = fpoly(F, [A, B, C], fill=FILLS[0], w=0.1, color=FILLS[0]) + fpoly(F, [A, C, D], fill=FILLS[1], w=0.1, color=FILLS[1])
    b += fpoly(F, pts) + fseg(F, A, C, 2.2)
    b += angle_mark(F, A, B, C, "1", r=34, lr=50) + angle_mark(F, A, C, D, "4", r=30, lr=48)
    b += angle_mark(F, B, C, A, "2", r=26, lr=44)
    b += angle_mark(F, C, A, B, "3", r=30, lr=48) + angle_mark(F, C, D, A, "6", r=34, lr=52)
    b += angle_mark(F, D, A, C, "5", r=26, lr=44)
    b += vlabels(F, pts, "ABCD")
    b += text(600, 120, "In △ABC:", 16, "start", "bold") + text(600, 145, "∠1 + ∠2 + ∠3 = 180°", 16, "start")
    b += text(600, 190, "In △ACD:", 16, "start", "bold") + text(600, 215, "∠4 + ∠5 + ∠6 = 180°", 16, "start")
    b += text(600, 260, "∠A = ∠1 + ∠4 and ∠C = ∠3 + ∠6", 16, "start")
    svg("ch04_fig03_angle-sum-proof.svg", 900, 380, b,
        "Quadrilateral ABCD split by diagonal AC into two triangles, with the six angles numbered 1 to 6")


def fig04():
    pts = quad_from_angles(85, 110, 72, 6.5, 4.6)
    ang = check_angles(pts, [85, 110, 93, 72])
    F = fit(pts, 60, 50, 440, 300)
    b = fpoly(F, pts, fill=FILLS[2])
    labs = ["85°", "110°", "?", "72°"]
    for i in range(4):
        b += angle_mark(F, pts[i], pts[(i + 1) % 4], pts[i - 1], labs[i], r=26, lr=50,
                        color=ORANGE if i == 2 else INK, weight="bold" if i == 2 else "normal")
    b += vlabels(F, pts, "ABCD")
    svg("ch04_fig04_field-angles.svg", 560, 400, b, "Field ABCD with angles 85, 110 and 72 degrees marked and the angle at C unknown")
    return ang


def dart_pts(A, B, D, ab, ad):
    pts = quad_from_angles(A, B, D, ab, ad)
    ang = interior(pts)
    assert ang[2] > 180 and abs(sum(ang) - 360) < 1e-6
    return pts, ang


def fig05():
    pts, ang = dart_pts(40, 25, 30, 6, 6)
    assert abs(ang[2] - 265) < 0.01
    F = fit(pts, 60, 40, 480, 300)
    b = fpoly(F, pts, fill=FILLS[1])
    b += angle_mark(F, pts[0], pts[1], pts[3], "40°", r=44, lr=66)
    b += angle_mark(F, pts[1], pts[2], pts[0], "25°", r=48, lr=72)
    b += angle_mark(F, pts[3], pts[0], pts[2], "30°", r=48, lr=72)
    b += angle_mark(F, pts[2], pts[3], pts[1], None, r=20, color=ORANGE)
    b += plabel(F, pts[2], "reflex ∠C = ?", 0, 40, 16, fill=ORANGE, weight="bold")
    b += vlabels(F, pts, "ABCD", place={"C": (24, -8)})
    svg("ch04_fig05_concave-arrowhead.svg", 600, 390, b,
        "Concave quadrilateral ABCD shaped like an arrowhead with angles 40, 25 and 30 degrees and an unknown reflex angle at C")
    return ang


def fig06():
    b = ""
    # (a) Q5: angles 2x, 3x, 2x+20, x+20 with x = 40 -> 80, 120, 100, 60
    qa = quad_from_angles(80, 120, 60, 3.0, 4.5)
    check_angles(qa, [80, 120, 100, 60])
    F = fit(qa, 40, 70, 260, 230)
    b += caption(170, 30, "(a) Question 5") + fpoly(F, qa, fill=FILLS[0])
    for i, s in enumerate(["2x°", "3x°", "(2x + 20)°", "(x + 20)°"]):
        b += angle_mark(F, qa[i], qa[(i + 1) % 4], qa[i - 1], s, r=22, lr=[44, 44, 60, 58][i])
    b += vlabels(F, qa, "ABCD")
    # (b) Q6: dart with 48, 22, 30 -> reflex 260
    qb, ang = dart_pts(48, 22, 30, 5, 5)
    assert abs(ang[2] - 260) < 0.01
    G = fit(qb, 370, 80, 270, 220)
    b += caption(505, 30, "(b) Question 6") + fpoly(G, qb, fill=FILLS[1])
    b += angle_mark(G, qb[0], qb[1], qb[3], "48°", r=40, lr=62)
    b += angle_mark(G, qb[1], qb[2], qb[0], "22°", r=44, lr=68)
    b += angle_mark(G, qb[3], qb[0], qb[2], "30°", r=44, lr=68)
    b += angle_mark(G, qb[2], qb[3], qb[1], None, r=16, color=ORANGE)
    b += vlabels(G, qb, "PQRS", place={"R": (20, -10)})
    # (c) Q7: interior 70, 95, 110, 85 with every side extended
    qc = quad_from_angles(70, 95, 85, 3.6, 3.4)
    check_angles(qc, [70, 95, 110, 85])
    H = fit(qc, 740, 95, 200, 180)
    b += caption(840, 30, "(c) Question 7") + fpoly(H, qc, fill=FILLS[2])
    ext = ["p", "q", "r", "s"]
    for i in range(4):
        prev, v, nxt = qc[i - 1], qc[i], qc[(i + 1) % 4]
        far = add(v, sub(v, prev), 1.0 / dist(v, prev) * 1.3)
        b += fseg(H, v, far, 1.8, GREY, dash=True)
        b += angle_mark(H, v, far, nxt, ext[i], r=20, lr=36, color=ORANGE)
        b += angle_mark(H, v, nxt, prev, ["70°", "95°", "110°", "85°"][i], r=16, lr=[36, 36, 40, 36][i])
    b += vlabels(H, qc, "WXYZ", off=18, extra={"W": 6, "X": 10, "Y": 8, "Z": 8})
    svg("ch04_fig06_exercise-4a.svg", 990, 360, b,
        "Three figures for Exercise 4A: a quadrilateral with angles in x, a concave quadrilateral with a reflex angle, and a quadrilateral with its sides extended to show exterior angles p, q, r, s")


def fig07():
    b = ""
    w, h = 6.0, 6.0 / math.sqrt(3)          # angle OAB = 30, angle OAD = 60 (Exercise 4B Q6)
    R = [(0, 0), (w, 0), (w, h), (0, h)]
    O = (w / 2, h / 2)
    assert abs(math.degrees(math.atan2(h, w)) - 30) < 1e-9
    F = fit(R, 50, 60, 330, 210)
    b += caption(215, 30, "Rectangle ABCD") + fpoly(F, R, fill=FILLS[0])
    b += fseg(F, R[0], R[2], 2) + fseg(F, R[1], R[3], 2)
    for i in range(4):
        b += right_mark(F, R[i], R[(i + 1) % 4], R[i - 1])
        b += ticks(F, O, R[i], 1, at=0.55)
    b += ticks(F, R[0], R[1], 2) + ticks(F, R[2], R[3], 2) + ticks(F, R[1], R[2], 3) + ticks(F, R[3], R[0], 3)
    b += vlabels(F, R, "ABCD") + plabel(F, O, "O", 0, 22, 16, weight="bold")
    b += text(215, 320, "OA = OB = OC = OD", 15)
    s = 4.0
    S = [(0, 0), (s, 0), (s, s), (0, s)]
    Os = (s / 2, s / 2)
    G = fit(S, 520, 60, 220, 220)
    b += caption(630, 30, "Square ABCD") + fpoly(G, S, fill=FILLS[1])
    b += fseg(G, S[0], S[2], 2) + fseg(G, S[1], S[3], 2)
    for i in range(4):
        b += ticks(G, S[i], S[(i + 1) % 4], 1)
    b += right_mark(G, Os, S[1], S[2], 12)
    b += angle_mark(G, S[0], S[1], Os, "45°", r=34, lr=56) + angle_mark(G, S[0], Os, S[3], "45°", r=30, lr=54)
    b += vlabels(G, S, "ABCD") + plabel(G, Os, "O", 0, 24, 16, weight="bold")
    b += text(630, 320, "Diagonals meet at 90°", 15)
    b += line(455, 20, 455, 335, 1.2, GREY, 'stroke-dasharray="4 4"')
    svg("ch04_fig07_rectangle-and-square.svg", 790, 345, b,
        "Rectangle ABCD with equal diagonals meeting at O and equal halves marked; square ABCD with diagonals meeting at right angles and 45 degree angles at a corner")


def fig08():
    w = 7.0
    h = w * math.tan(math.radians(35))
    R = [(0, 0), (w, 0), (w, h), (0, h)]
    O = (w / 2, h / 2)
    assert abs(heading(R[0], R[2]) - 35) < 1e-9
    F = fit(R, 60, 40, 430, 260)
    b = fpoly(F, R, fill=FILLS[0]) + fseg(F, R[0], R[2], 2) + fseg(F, R[1], R[3], 2)
    for i in range(4):
        b += right_mark(F, R[i], R[(i + 1) % 4], R[i - 1])
    b += angle_mark(F, R[0], R[1], O, "35°", r=60, lr=82, color=ORANGE, weight="bold")
    b += vlabels(F, R, "WXYZ") + plabel(F, O, "O", 0, -22, 16, weight="bold")
    b += text(275, 345, "Diagonal WY = 14 cm", 16)
    svg("ch04_fig08_rectangle-wxyz.svg", 560, 365, b,
        "Rectangle WXYZ with diagonals meeting at O and angle OWX equal to 35 degrees")


def fig09():
    s = 5.0
    A, B, C, D = (0, 0), (s, 0), (s, s), (0, s)
    E = (s * math.tan(math.radians(25)), s)
    assert abs(ccw_angle(A, E, D) - 25) < 1e-9
    F = fit([A, B, C, D], 70, 40, 300, 300)
    b = fpoly(F, [A, B, C, D], fill=FILLS[1]) + fseg(F, A, E, 2.4, ORANGE) + fseg(F, A, C, 1.8, dash=True)
    for P in (A, B, C, D):
        pass
    b += right_mark(F, B, C, A) + right_mark(F, C, D, B) + right_mark(F, D, A, C)
    b += angle_mark(F, A, E, D, "25°", r=70, lr=92, color=ORANGE, weight="bold")
    b += vlabels(F, [A, B, C, D], "ABCD") + plabel(F, E, "E", 0, -20, 18, weight="bold")
    svg("ch04_fig09_square-tile-crack.svg", 440, 390, b,
        "Square tile ABCD with a crack from corner A to point E on side DC, making 25 degrees with AD; diagonal AC dashed")


def fig10():
    b = ""
    # (a) Q3 rectangle KLMN, angle KOL = 118 -> diagonal makes 31 with KL
    w = 6.0
    h = w * math.tan(math.radians(31))
    R = [(0, 0), (w, 0), (w, h), (0, h)]
    O = (w / 2, h / 2)
    assert abs(ccw_angle(O, R[0], R[1]) - 118) < 1e-6 or abs(ccw_angle(O, R[1], R[0]) - 118) < 1e-6
    F = fit(R, 40, 70, 270, 200)
    b += caption(175, 30, "(a) Question 3") + fpoly(F, R, fill=FILLS[0]) + fseg(F, R[0], R[2]) + fseg(F, R[1], R[3])
    b += angle_mark(F, O, R[0], R[1], "118°", r=18, lr=38, color=ORANGE, weight="bold")
    for i in range(4):
        b += right_mark(F, R[i], R[(i + 1) % 4], R[i - 1])
    b += vlabels(F, R, "KLMN") + plabel(F, O, "O", 0, -20, 16, weight="bold")
    # (b) Q4 rectangle PQRS with PQ = 3y - 2, SR = 2y + 5, QR = y + 4 (y = 7 -> 19 by 11)
    R2 = [(0, 0), (19, 0), (19, 11), (0, 11)]
    G = fit(R2, 380, 85, 250, 160)
    b += caption(505, 30, "(b) Question 4") + fpoly(G, R2, fill=FILLS[2])
    for i in range(4):
        b += right_mark(G, R2[i], R2[(i + 1) % 4], R2[i - 1])
    b += seg_label(G, R2[0], R2[1], "(3y − 2) cm", off=18) + seg_label(G, R2[2], R2[3], "(2y + 5) cm", off=18)
    b += seg_label(G, R2[1], R2[2], "(y + 4) cm", off=52)
    b += vlabels(G, R2, "PQRS")
    # (c) Q7 square ABCD with equilateral triangle ABE inside
    s = 4.0
    S = [(0, 0), (s, 0), (s, s), (0, s)]
    E = (s / 2, s * math.sqrt(3) / 2)
    H = fit(S, 740, 70, 200, 200)
    b += caption(840, 30, "(c) Question 7") + fpoly(H, S, fill=FILLS[1])
    b += fpoly(H, [S[0], S[1], E], fill="none", w=2) + fseg(H, S[3], E, 2, ORANGE) + fseg(H, S[2], E, 2, ORANGE)
    b += ticks(H, S[0], S[1], 1) + ticks(H, S[1], E, 1) + ticks(H, E, S[0], 1)
    b += vlabels(H, S, "ABCD") + plabel(H, E, "E", 0, 20, 17, weight="bold")
    svg("ch04_fig10_exercise-4b.svg", 990, 310, b,
        "Three figures for Exercise 4B: rectangle KLMN with 118 degrees between its diagonals, rectangle PQRS with sides in terms of y, and square ABCD with an equilateral triangle ABE inside it")


def para(ab, ad, A):
    P = [(0, 0), (ab, 0)]
    D = dirv(A)
    D = (ad * D[0], ad * D[1])
    return [P[0], P[1], add(P[1], D), D]


def fig11():
    pts = para(6.0, 3.8, 62)
    A, B, C, D = pts
    O = mid(A, C)
    b = ""
    F = fit(pts, 40, 60, 350, 220)
    b += caption(215, 30, "Sides and angles") + fpoly(F, pts, fill=FILLS[0])
    b += arrows(F, A, B, 1) + arrows(F, D, C, 1) + arrows(F, A, D, 2) + arrows(F, B, C, 2)
    b += ticks(F, A, B, 1, at=0.3) + ticks(F, D, C, 1, at=0.3) + ticks(F, A, D, 2, at=0.3) + ticks(F, B, C, 2, at=0.3)
    b += angle_mark(F, A, B, D, None, r=24) + angle_mark(F, C, D, B, None, r=24)
    b += angle_mark(F, B, C, A, None, r=20, n=2) + angle_mark(F, D, A, C, None, r=20, n=2)
    b += vlabels(F, pts, "ABCD")
    b += text(215, 320, "AB ∥ DC, AD ∥ BC;  ∠A = ∠C, ∠B = ∠D", 15)
    G = fit(pts, 470, 60, 350, 220)
    b += caption(645, 30, "Diagonals") + fpoly(G, pts, fill=FILLS[1])
    b += fseg(G, A, C) + fseg(G, B, D)
    b += ticks(G, A, O, 1) + ticks(G, O, C, 1) + ticks(G, B, O, 2) + ticks(G, O, D, 2)
    b += vlabels(G, pts, "ABCD") + plabel(G, O, "O", 0, 22, 16, weight="bold")
    b += text(645, 320, "OA = OC and OB = OD", 15)
    b += line(445, 20, 445, 335, 1.2, GREY, 'stroke-dasharray="4 4"')
    svg("ch04_fig11_parallelogram-properties.svg", 870, 345, b,
        "Parallelogram ABCD: left, parallel and equal opposite sides with equal opposite angles marked; right, diagonals meeting at O with equal halves marked")


def fig12():
    # OA = 9, OB = 6, AB = 10: angle AOB from the cosine rule (used only to draw)
    th = math.degrees(math.acos((81 + 36 - 100) / (2 * 9 * 6)))
    O = (0, 0)
    A, B = add(O, dirv(200), 9), add(O, dirv(200 + th), 6)
    C, D = add(O, dirv(20), 9), add(O, dirv(20 + th), 6)
    rot = -heading(A, B)
    A, B, C, D, O = rotate([A, B, C, D, O], rot)
    assert abs(dist(A, B) - 10) < 1e-9 and abs(dist(A, C) - 18) < 1e-9 and abs(dist(B, D) - 12) < 1e-9
    pts = [A, B, C, D]
    F = fit(pts, 50, 40, 470, 280)
    b = fpoly(F, pts, fill="none") + fpoly(F, [O, C, D], fill=FILLS[1], w=0.1, color=FILLS[1]) + fpoly(F, pts)
    b += fseg(F, A, C) + fseg(F, B, D)
    b += vlabels(F, pts, "ABCD") + plabel(F, O, "O", 0, 24, 16, weight="bold")
    b += seg_label(F, A, B, "AB = 10 cm", off=-20)
    b += text(320, 360, "AC = 18 cm,  BD = 12 cm", 16)
    svg("ch04_fig12_parallelogram-diagonals.svg", 600, 380, b,
        "Parallelogram ABCD with AB 10 cm and diagonals AC 18 cm and BD 12 cm meeting at O; triangle OCD shaded")


def fig13():
    pq = 6.0
    ps = pq * math.sin(math.radians(48)) / math.sin(math.radians(62))
    pts = para(pq, ps, 70)
    P, Q, R, S = pts
    assert abs(ccw_angle(Q, S, P) - 48) < 1e-6
    F = fit(pts, 50, 40, 430, 260)
    b = fpoly(F, pts, fill=FILLS[0]) + fseg(F, Q, S)
    b += arrows(F, P, Q) + arrows(F, S, R) + arrows(F, P, S, 2) + arrows(F, Q, R, 2)
    b += angle_mark(F, P, Q, S, "70°", r=34, lr=56, color=ORANGE, weight="bold")
    b += angle_mark(F, Q, S, P, "48°", r=42, lr=64, color=ORANGE, weight="bold")
    b += vlabels(F, pts, "PQRS")
    svg("ch04_fig13_parallelogram-pqrs.svg", 560, 350, b,
        "Parallelogram PQRS with diagonal QS; angle SPQ is 70 degrees and angle PQS is 48 degrees")


def fig14():
    b = ""
    # (a) Q6: angle DAB 75, angle ADB 50 -> angle ABD 55
    ab = 6.0
    ad = ab * math.sin(math.radians(55)) / math.sin(math.radians(50))
    pa = para(ab, ad, 75)
    A, B, C, D = pa
    assert abs(ccw_angle(D, A, B) - 50) < 1e-6
    F = fit(pa, 40, 70, 270, 200)
    b += caption(175, 30, "(a) Question 6") + fpoly(F, pa, fill=FILLS[0]) + fseg(F, B, D)
    b += angle_mark(F, A, B, D, "75°", r=26, lr=46) + angle_mark(F, D, A, B, "50°", r=34, lr=54)
    b += vlabels(F, pa, "ABCD")
    # (b) Q7: angle A = 64, bisectors of A and B meet at P
    pb = para(6.0, 4.5, 64)
    A, B, C, D = pb
    P = ray_meet(A, 32, B, 180 - 58)
    G = fit(pb, 360, 70, 290, 200)
    b += caption(505, 30, "(b) Question 7") + fpoly(G, pb, fill=FILLS[2])
    b += fseg(G, A, P, 2, ORANGE) + fseg(G, B, P, 2, ORANGE)
    b += angle_mark(G, A, B, P, None, r=38) + angle_mark(G, A, P, D, None, r=38)
    b += angle_mark(G, B, P, A, None, r=28, n=2) + angle_mark(G, B, C, P, None, r=28, n=2)
    b += plabel(G, A, "∠A = 64°", 58, -88, 15)
    b += vlabels(G, pb, "ABCD") + plabel(G, P, "P", 0, -18, 17, weight="bold")
    # (c) Q8: AB = 2 AD, angle A = 70, M midpoint of AB
    pc = para(6.0, 3.0, 70)
    A, B, C, D = pc
    M = mid(A, B)
    H = fit(pc, 700, 80, 270, 190)
    b += caption(835, 30, "(c) Question 8") + fpoly(H, pc, fill=FILLS[1])
    b += fseg(H, M, D, 2, ORANGE) + fseg(H, M, C, 2, ORANGE)
    b += ticks(H, A, M, 1) + ticks(H, M, B, 1) + angle_mark(H, A, B, D, "70°", r=24, lr=44)
    b += vlabels(H, pc, "ABCD") + plabel(H, M, "M", 0, 20, 17, weight="bold")
    svg("ch04_fig14_exercise-4c.svg", 1000, 310, b,
        "Three parallelograms for Exercise 4C: ABCD with diagonal BD and angles 75 and 50 degrees; ABCD with the bisectors of angles A and B meeting at P; ABCD with M the midpoint of AB joined to D and C")


def rhombus(side, angle_at_left, axis_horizontal=True):
    """Rhombus with diagonals on the axes: A left, B bottom, C right, D top; interior angle at A given."""
    a = side * math.cos(math.radians(angle_at_left / 2))
    c = side * math.sin(math.radians(angle_at_left / 2))
    return [(-a, 0), (0, -c), (a, 0), (0, c)]


def fig15():
    pts = rhombus(4.0, 52)
    A, B, C, D = pts
    O = (0, 0)
    check_angles(pts, [52, 128, 52, 128])
    F = fit(pts, 60, 40, 480, 250)
    b = fpoly(F, pts, fill=FILLS[0]) + fseg(F, A, C) + fseg(F, B, D)
    for i in range(4):
        b += ticks(F, pts[i], pts[(i + 1) % 4], 1)
    b += right_mark(F, O, C, D, 14)
    b += angle_mark(F, A, B, O, None, r=50) + angle_mark(F, A, O, D, None, r=56)
    b += angle_mark(F, B, C, O, None, r=24, n=2) + angle_mark(F, B, O, A, None, r=30, n=2)
    b += vlabels(F, pts, "ABCD") + plabel(F, O, "O", 14, 20, 16, weight="bold")
    b += text(300, 330, "All sides equal; diagonals bisect each other at 90°", 15)
    b += text(300, 352, "and bisect the angles of the rhombus", 15)
    svg("ch04_fig15_rhombus-properties.svg", 600, 370, b,
        "Rhombus ABCD with all sides marked equal, diagonals AC and BD meeting at O at a right angle, and each diagonal splitting the corner angles into equal halves")


def fig16():
    pts = para(4.5, 4.5, 64)
    K, L, M, N = pts
    O = mid(K, M)
    check_angles(pts, [64, 116, 64, 116])
    F = fit(pts, 50, 40, 430, 250)
    b = fpoly(F, pts, fill=FILLS[1]) + fseg(F, K, M) + fseg(F, L, N)
    for i in range(4):
        b += ticks(F, pts[i], pts[(i + 1) % 4], 1, at=0.35)
    b += angle_mark(F, K, L, N, "64°", r=44, lr=96, color=ORANGE, weight="bold")
    b += vlabels(F, pts, "KLMN") + plabel(F, O, "O", 0, 22, 16, weight="bold")
    svg("ch04_fig16_rhombus-klmn.svg", 540, 340, b,
        "Rhombus KLMN with angle K equal to 64 degrees and diagonals KM and LN meeting at O")


def fig17():
    side, top = 15.0, 50.0
    hw = side * math.sin(math.radians(top / 2))      # half of the horizontal diagonal
    hh = side * math.cos(math.radians(top / 2))      # half of the vertical diagonal
    b = text(340, 30, "A collapsible gate: rods joined at their ends make rhombuses", 16, weight="bold")
    F = Frame(70, 215, 5.6)                          # the gate, small
    for k in range(4):
        cx = k * 2 * hw
        R = [(cx - hw, 0), (cx, -hh), (cx + hw, 0), (cx, hh)]
        b += fpoly(F, R, w=2.6)
        for q in R:
            b += dot(F, q, 3.5)
    b += fseg(F, (-hw - 3, hh), (7 * hw + 3, hh), 4) + fseg(F, (-hw - 3, -hh), (7 * hw + 3, -hh), 4)
    b += text(185, 330, "Part of the gate", 15)
    G = Frame(510, 215, 9.5)                         # one rhombus, enlarged
    T, Lf, Bt, Rt = (0, hh), (-hw, 0), (0, -hh), (hw, 0)
    R = [Lf, Bt, Rt, T]
    check_angles(R, [130, 50, 130, 50])
    b += fpoly(G, R, fill=FILLS[0], w=2.6) + fseg(G, T, Bt, 1.6, GREY, dash=True) + fseg(G, Lf, Rt, 1.6, GREY, dash=True)
    b += angle_mark(G, T, Lf, Rt, "50°", r=40, lr=62, color=ORANGE, weight="bold")
    b += angle_mark(G, Lf, Rt, T, "?", r=30, lr=48, color=ORANGE, weight="bold")
    b += seg_label(G, Rt, T, "15 cm", off=34)
    b += vlabels(G, R, "PQRS")
    b += text(610, 300, "One rhombus PQRS,", 15, "start") + text(610, 320, "enlarged", 15, "start")
    svg("ch04_fig17_collapsible-gate.svg", 760, 390, b,
        "Left: part of a collapsible gate, four rhombuses between two rails. Right: one rhombus PQRS enlarged, with sides of 15 cm, a 50 degree angle at the top vertex S, dashed diagonals, and an unknown angle at P between side PS and the horizontal diagonal")


def fig18():
    b = ""
    # (a) Q4: angle OAB = 28 -> angle A = 56
    pa = rhombus(4.0, 56)
    A, B, C, D = pa
    O = (0, 0)
    F = fit(pa, 40, 70, 280, 180)
    b += caption(180, 30, "(a) Question 4") + fpoly(F, pa, fill=FILLS[0]) + fseg(F, A, C) + fseg(F, B, D)
    for i in range(4):
        b += ticks(F, pa[i], pa[(i + 1) % 4], 1)
    b += angle_mark(F, A, B, O, "28°", r=60, lr=82, color=ORANGE, weight="bold")
    b += vlabels(F, pa, "ABCD") + plabel(F, O, "O", 14, 18, 16, weight="bold")
    # (b) Q7: diagonal QS equal to the sides -> angles 60 / 120
    pb = para(4.0, 4.0, 60)
    P, Q, R, S = pb
    assert abs(dist(Q, S) - 4.0) < 1e-9
    G = fit(pb, 380, 80, 260, 180)
    b += caption(510, 30, "(b) Question 7") + fpoly(G, pb, fill=FILLS[2]) + fseg(G, Q, S, 2.2, ORANGE)
    for i in range(4):
        b += ticks(G, pb[i], pb[(i + 1) % 4], 1, at=0.3)
    b += ticks(G, Q, S, 1, color=ORANGE)
    b += vlabels(G, pb, "PQRS")
    # (c) Q8: angle ABD = x + 12, angle ADB = 2x - 9 with x = 21 -> 33 each -> angle B = 66
    pc = rhombus(4.0, 66)
    A, B, C, D = pc[3], pc[0], pc[1], pc[2]
    assert abs(ccw_angle(B, D, A) - 33) < 1e-6 or abs(ccw_angle(B, A, D) - 33) < 1e-6
    H = fit(pc, 720, 80, 250, 190)
    b += caption(845, 30, "(c) Question 8") + fpoly(H, pc, fill=FILLS[1]) + fseg(H, B, D, 2.2)
    for i in range(4):
        b += ticks(H, pc[i], pc[(i + 1) % 4], 1, at=0.3)
    b += angle_mark(H, B, D, A, "(x + 12)°", r=40, lr=76, weight="bold")
    b += angle_mark(H, D, A, B, "(2x − 9)°", r=40, lr=76, weight="bold")
    b += vlabels(H, [A, B, C, D], "ABCD")
    svg("ch04_fig18_exercise-4d.svg", 1000, 310, b,
        "Three rhombuses for Exercise 4D: ABCD with angle OAB of 28 degrees; PQRS whose diagonal QS equals its sides; ABCD with diagonal BD and angles ABD and ADB written in x")


def kite_from_angles(a_top, c_bottom, ac):
    """Kite ABCD (A top, B left, C bottom, D right) with angles at A and C and axis AC."""
    A, C = (0.0, ac), (0.0, 0.0)
    B = ray_meet(A, 270 - a_top / 2, C, 90 + c_bottom / 2)
    D = (-B[0], B[1])
    return [A, B, C, D]


def fig19():
    b = ""
    k = kite_from_angles(112, 56, 6.0)
    A, B, C, D = k
    O = (0, B[1])
    check_angles(k, [112, 96, 56, 96])
    F = fit(k, 40, 80, 260, 220)
    b += caption(170, 30, "Kite") + fpoly(F, k, fill=FILLS[0]) + fseg(F, A, C) + fseg(F, B, D)
    b += ticks(F, A, B, 1) + ticks(F, A, D, 1) + ticks(F, B, C, 2) + ticks(F, D, C, 2)
    b += right_mark(F, O, D, A, 12)
    b += vlabels(F, k, "ABCD") + plabel(F, O, "O", 16, 16, 16, weight="bold")
    b += text(170, 345, "AB = AD, CB = CD", 15)
    t = [(0, 0), (6, 0), (4.3, 3), (1.4, 3)]
    G = fit(t, 375, 110, 230, 160)
    b += caption(490, 30, "Trapezium") + fpoly(G, t, fill=FILLS[1])
    b += arrows(G, t[0], t[1]) + arrows(G, t[3], t[2])
    b += vlabels(G, t, "PQRS") + seg_label(G, t[0], t[1], "base", off=-18) + seg_label(G, t[3], t[2], "base", off=-18)
    b += seg_label(G, t[1], t[2], "leg", off=-24) + seg_label(G, t[3], t[0], "leg", off=-24)
    b += text(490, 345, "PQ ∥ SR", 15)
    it = [(0, 0), (6, 0), (4.6, 3), (1.4, 3)]
    H = fit(it, 695, 110, 230, 160)
    b += caption(810, 30, "Isosceles trapezium") + fpoly(H, it, fill=FILLS[2])
    b += arrows(H, it[0], it[1]) + arrows(H, it[3], it[2]) + ticks(H, it[1], it[2], 1) + ticks(H, it[3], it[0], 1)
    b += angle_mark(H, it[0], it[1], it[3], None, r=24) + angle_mark(H, it[1], it[2], it[0], None, r=24)
    b += angle_mark(H, it[2], it[3], it[1], None, r=20, n=2) + angle_mark(H, it[3], it[0], it[2], None, r=20, n=2)
    b += vlabels(H, it, "WXYZ")
    b += text(810, 345, "WX ∥ ZY, XY = WZ", 15)
    b += line(330, 20, 330, 360, 1.2, GREY, 'stroke-dasharray="4 4"') + line(650, 20, 650, 360, 1.2, GREY, 'stroke-dasharray="4 4"')
    svg("ch04_fig19_kite-and-trapeziums.svg", 960, 370, b,
        "A kite ABCD with AB equal to AD and CB equal to CD and diagonals meeting at right angles at O; a trapezium PQRS with PQ parallel to SR; an isosceles trapezium WXYZ with equal legs and equal base angles")


def fig20():
    t = [(0, 0), (7, 0), (5.2, 3.2), (1.8, 3.2)]
    A, B, C, D = t
    E = (C[0] - D[0], 0)
    F = fit(t, 60, 50, 460, 230)
    b = fpoly(F, [E, B, C], fill=FILLS[1], w=0.1, color=FILLS[1]) + fpoly(F, t) + fseg(F, C, E, 2.2, ORANGE)
    b += arrows(F, A, B) + arrows(F, D, C) + arrows(F, A, D, 2, at=0.4) + arrows(F, E, C, 2, at=0.4)
    b += ticks(F, A, D, 1, at=0.65) + ticks(F, B, C, 1) + ticks(F, E, C, 1, at=0.65, color=ORANGE)
    b += angle_mark(F, A, B, D, "1", r=28, lr=44) + angle_mark(F, E, B, C, "2", r=28, lr=44)
    b += angle_mark(F, B, C, E, "3", r=28, lr=44)
    b += vlabels(F, t, "ABCD") + plabel(F, E, "E", 0, 22, 18, weight="bold")
    b += text(290, 330, "CE is drawn parallel to DA.", 15)
    svg("ch04_fig20_isosceles-trapezium-proof.svg", 580, 350, b,
        "Isosceles trapezium ABCD with AB parallel to DC and AD equal to BC; line CE drawn parallel to DA meets AB at E, and angles 1, 2, 3 are marked at A, E and B")


def fig21():
    k = kite_from_angles(70, 50, 7.0)
    P, Q, R, S = k
    check_angles(k, [70, 120, 50, 120])
    F = fit(k, 60, 40, 300, 330)
    b = fpoly(F, k, fill=FILLS[0]) + fseg(F, P, R, 1.8, dash=True)
    b += ticks(F, P, Q, 1) + ticks(F, P, S, 1) + ticks(F, Q, R, 2) + ticks(F, S, R, 2)
    b += angle_mark(F, P, Q, S, "70°", r=40, lr=62, color=ORANGE, weight="bold")
    b += angle_mark(F, R, S, Q, "50°", r=46, lr=68, color=ORANGE, weight="bold")
    b += vlabels(F, k, "PQRS")
    svg("ch04_fig21_kite-pqrs.svg", 420, 420, b,
        "Kite PQRS with PQ equal to PS and RQ equal to RS; angle QPS is 70 degrees and angle QRS is 50 degrees; diagonal PR dashed")


def fig22():
    h = 3.2
    P, Q = (0, 0), (8, 0)
    S = (h / math.tan(math.radians(62)), h)
    R = (8 - h / math.tan(math.radians(75)), h)
    t = [P, Q, R, S]
    check_angles(t, [62, 75, 105, 118])
    F = fit(t, 50, 50, 460, 220)
    b = fpoly(F, t, fill=FILLS[1]) + arrows(F, P, Q) + arrows(F, S, R)
    b += angle_mark(F, P, Q, S, "62°", r=34, lr=56) + angle_mark(F, Q, R, P, "75°", r=34, lr=56)
    b += angle_mark(F, R, S, Q, "?", r=26, lr=46, color=ORANGE, weight="bold")
    b += angle_mark(F, S, P, R, "?", r=26, lr=46, color=ORANGE, weight="bold")
    b += vlabels(F, t, "PQRS")
    svg("ch04_fig22_trapezium-pqrs.svg", 560, 330, b,
        "Trapezium PQRS with PQ parallel to SR, angle P 62 degrees, angle Q 75 degrees, and unknown angles at R and S")


def fig23():
    bed, depth = 4.0, 2.0
    run = depth / math.tan(math.radians(65))
    A, B = (0, 0), (bed, 0)
    C, D = (bed + run, depth), (-run, depth)
    t = [A, B, C, D]
    check_angles(t, [115, 115, 65, 65])
    F = fit([(-run - 0.8, -0.4), (bed + run + 0.8, depth + 0.4)], 40, 60, 520, 230)
    b = fseg(F, (-run - 0.8, depth), D, 3, "#6b4f2a") + fseg(F, C, (bed + run + 0.8, depth), 3, "#6b4f2a")
    b += fpoly(F, t, fill="#cfe6f7", w=2.6)
    b += angle_mark(F, A, B, D, "115°", r=30, lr=54) + angle_mark(F, B, C, A, "115°", r=30, lr=54)
    b += angle_mark(F, C, D, B, "?", r=28, lr=48, color=ORANGE, weight="bold")
    b += angle_mark(F, D, A, C, "?", r=28, lr=48, color=ORANGE, weight="bold")
    b += plabel(F, mid(A, B), "canal bed", 0, 24, 15) + plabel(F, mid(C, D), "water surface", 0, -18, 15)
    b += vlabels(F, t, "ABCD", off=22)
    svg("ch04_fig23_canal-cross-section.svg", 600, 350, b,
        "Cross-section of a canal shaped like an isosceles trapezium: the bed AB at the bottom makes 115 degrees with each side, and the angles at the water surface are unknown")


def fig24():
    b = ""
    # (a) Q4: kite with BD = 14, angle ABO = 35
    Bp, Dp = (-7.0, 0.0), (7.0, 0.0)
    Ap = (0.0, 7 * math.tan(math.radians(35)))
    Cp = (0.0, -11.0)
    k = [Ap, Bp, Cp, Dp]
    O = (0.0, 0.0)
    F = fit(k, 60, 70, 260, 220)
    b += caption(190, 30, "(a) Question 4") + fpoly(F, k, fill=FILLS[0]) + fseg(F, Ap, Cp) + fseg(F, Bp, Dp)
    b += ticks(F, Ap, Bp, 1) + ticks(F, Ap, Dp, 1) + ticks(F, Bp, Cp, 2) + ticks(F, Dp, Cp, 2)
    b += angle_mark(F, Bp, O, Ap, "35°", r=36, lr=58, color=ORANGE, weight="bold")
    b += vlabels(F, k, "ABCD") + plabel(F, O, "O", 12, 18, 16, weight="bold")
    b += text(190, 330, "BD = 14 cm", 15)
    # (b) Q6: trapezium AB || DC, angle A = 80, angle D = 100, angle B = 65
    h = 2.8
    A, B = (0, 0), (6.5, 0)
    D, C = (h / math.tan(math.radians(80)), h), (6.5 - h / math.tan(math.radians(65)), h)
    t = [A, B, C, D]
    check_angles(t, [80, 65, 115, 100])
    G = fit(t, 420, 100, 270, 180)
    b += caption(555, 30, "(b) Question 6") + fpoly(G, t, fill=FILLS[1]) + arrows(G, A, B) + arrows(G, D, C)
    b += angle_mark(G, A, B, D, "(2x + 10)°", r=22, lr=58) + angle_mark(G, D, A, C, "(3x − 5)°", r=22, lr=58)
    b += angle_mark(G, B, C, A, "65°", r=26, lr=46)
    b += vlabels(G, t, "ABCD")
    # (c) Q7: isosceles trapezium, base angles 70, angle CAB 30
    hh = math.tan(math.radians(30)) * 8 / (1 + math.tan(math.radians(30)) / math.tan(math.radians(70)))
    A, B = (0, 0), (8, 0)
    D, C = (hh / math.tan(math.radians(70)), hh), (8 - hh / math.tan(math.radians(70)), hh)
    t = [A, B, C, D]
    check_angles(t, [70, 70, 110, 110])
    assert abs(heading(A, C) - 30) < 1e-9
    H = fit(t, 50, 420, 290, 190)
    b += caption(190, 385, "(c) Question 7") + fpoly(H, t, fill=FILLS[2]) + fseg(H, A, C)
    b += arrows(H, A, B) + arrows(H, D, C) + ticks(H, A, D, 1) + ticks(H, B, C, 1)
    b += angle_mark(H, A, B, D, None, r=24) + plabel(H, A, "70°", 44, -52, 15)
    b += angle_mark(H, A, B, C, "30°", r=56, lr=78, color=ORANGE, weight="bold")
    b += vlabels(H, t, "ABCD")
    # (d) Q8: kite with diagonal BD; angle ABD = 40, angle CBD = 25
    B, D = (0.0, 0.0), (6.0, 0.0)
    A = (3.0, 3 * math.tan(math.radians(40)))
    C = (3.0, -3 * math.tan(math.radians(25)))
    k = [A, B, C, D]
    check_angles(k, [100, 65, 130, 65])
    J = fit(k, 420, 420, 270, 190)
    b += caption(555, 385, "(d) Question 8") + fpoly(J, k, fill=FILLS[0]) + fseg(J, B, D)
    b += ticks(J, A, B, 1) + ticks(J, A, D, 1) + ticks(J, B, C, 2) + ticks(J, D, C, 2)
    b += angle_mark(J, B, D, A, "40°", r=44, lr=64, color=ORANGE, weight="bold")
    b += angle_mark(J, B, C, D, "25°", r=52, lr=72, color=ORANGE, weight="bold")
    b += vlabels(J, k, "ABCD")
    b += line(375, 20, 375, 660, 1.2, GREY, 'stroke-dasharray="4 4"') + line(20, 360, 730, 360, 1.2, GREY, 'stroke-dasharray="4 4"')
    svg("ch04_fig24_exercise-4e.svg", 750, 670, b,
        "Four figures for Exercise 4E: kite ABCD with BD 14 cm and angle ABO 35 degrees; trapezium ABCD with angles in x and angle B 65 degrees; isosceles trapezium ABCD with base angle 70 degrees and diagonal AC making 30 degrees with AB; kite ABCD with diagonal BD and angles 40 and 25 degrees at B")


def fig25():
    boxes = {
        "Quadrilateral": (420, 60), "Trapezium": (230, 170), "Kite": (680, 170),
        "Parallelogram": (150, 290), "Isosceles trapezium": (390, 290),
        "Rectangle": (150, 410), "Rhombus": (560, 410), "Square": (355, 520)}
    edges = [("Quadrilateral", "Trapezium"), ("Quadrilateral", "Kite"), ("Trapezium", "Parallelogram"),
             ("Trapezium", "Isosceles trapezium"), ("Parallelogram", "Rectangle"), ("Parallelogram", "Rhombus"),
             ("Kite", "Rhombus"), ("Rectangle", "Square"), ("Rhombus", "Square")]
    notes = {"Quadrilateral": "4 sides", "Trapezium": "at least one pair of parallel sides",
             "Kite": "two pairs of equal adjacent sides", "Parallelogram": "both pairs of opposite sides parallel",
             "Isosceles trapezium": "non-parallel sides equal", "Rectangle": "all angles 90°",
             "Rhombus": "all sides equal", "Square": "all angles 90° and all sides equal"}
    bw, bh = 230, 58
    b = ""
    for p, c in edges:
        (x1, y1), (x2, y2) = boxes[p], boxes[c]
        b += line(x1, y1 + bh / 2, x2, y2 - bh / 2 - 6, 2, INK)
        ang = math.atan2((y2 - bh / 2 - 6) - (y1 + bh / 2), x2 - x1)
        tx, ty = x2, y2 - bh / 2 - 2
        b += poly([(tx - 4 * math.cos(ang), ty - 4 * math.sin(ang)),
                   (tx - 14 * math.cos(ang) + 6 * math.sin(ang), ty - 14 * math.sin(ang) - 6 * math.cos(ang)),
                   (tx - 14 * math.cos(ang) - 6 * math.sin(ang), ty - 14 * math.sin(ang) + 6 * math.cos(ang))],
                  fill=INK, w=1)
    for k, (x, y) in boxes.items():
        w = bw + (60 if k == "Quadrilateral" else 0)
        b += f'<rect x="{x - w / 2:.1f}" y="{y - bh / 2:.1f}" width="{w}" height="{bh}" rx="10" fill="{FILLS[0] if k != "Square" else FILLS[1]}" stroke="{INK}" stroke-width="2"/>\n'
        b += text(x, y - 11, k, 17, weight="bold") + text(x, y + 13, notes[k], 14)
    b += text(420, 590, "An arrow points to a special case: every square is a rectangle and a rhombus,", 15)
    b += text(420, 612, "every rhombus is a parallelogram and a kite, and every parallelogram is a trapezium.", 15)
    svg("ch04_fig25_family-tree.svg", 840, 630, b,
        "Family tree of quadrilaterals: quadrilateral leads to trapezium and kite; trapezium leads to parallelogram and isosceles trapezium; parallelogram leads to rectangle and rhombus; kite also leads to rhombus; rectangle and rhombus both lead to square")


def fig26():
    ab, ad, A = 5.5, 3.8, 65
    pts = para(ab, ad, A)
    Ap, Bp, Cp, Dp = pts
    F = Frame(80, 300, 60)
    b = fseg(F, Ap, add(Ap, dirv(A), 4.6), 1.4, GREY)            # ray drawn with the protractor
    b += fpoly(F, pts, w=2.4)
    b += compass_arc(F, Bp, ad, heading(Bp, Cp), 16) + compass_arc(F, Dp, ab, heading(Dp, Cp), 10)
    b += angle_mark(F, Ap, Bp, Dp, "65°", r=34, lr=56)
    b += seg_label(F, Ap, Bp, "5.5 cm", off=-20) + seg_label(F, Dp, Ap, "3.8 cm", off=-28)
    b += text(560, 160, "C is where two arcs meet:", 15, "start", fill=GREY)
    b += text(560, 182, "from B, radius 3.8 cm", 15, "start", fill=GREY)
    b += text(560, 204, "from D, radius 5.5 cm", 15, "start", fill=GREY)
    b += vlabels(F, pts, "ABCD")
    svg("ch04_fig26_construct-parallelogram.svg", 790, 360, b,
        "Construction of parallelogram ABCD with AB 5.5 cm, AD 3.8 cm and angle A 65 degrees; C is found where an arc from B of radius 3.8 cm meets an arc from D of radius 5.5 cm")


def fig27():
    A, C = (0.0, 0.0), (6.0, 0.0)
    O = (3.0, 0.0)
    B, D = (3.0, -2.2), (3.0, 2.2)
    r = 4.0
    F = Frame(110, 250, 60)
    b = ""
    for P in (A, C):
        for yy in (1, -1):
            ang = math.degrees(math.atan2(yy * math.sqrt(r * r - 9), 3 if P == A else -3))
            b += compass_arc(F, P, r, ang, 9)
    top, bot = (3.0, math.sqrt(r * r - 9)), (3.0, -math.sqrt(r * r - 9))
    b += fseg(F, top, bot, 1.4, GREY)
    b += fpoly(F, [A, B, C, D], fill=FILLS[0]) + fseg(F, A, C) + fseg(F, B, D)
    b += right_mark(F, O, C, D, 12)
    b += seg_label(F, A, O, "3 cm", off=-14, size=14) + seg_label(F, O, C, "3 cm", off=-14, size=14)
    b += plabel(F, mid(O, D), "2.2 cm", 32, 0, 14) + plabel(F, mid(O, B), "2.2 cm", 32, 0, 14)
    b += vlabels(F, [A, B, C, D], "ABCD", place={"B": (30, 2), "D": (30, 2)}) + plabel(F, O, "O", -14, 18, 15, weight="bold")
    b += text(610, 120, "1. Draw AC = 6 cm.", 15, "start") + text(610, 148, "2. Draw its perpendicular", 15, "start")
    b += text(610, 168, "    bisector (grey arcs).", 15, "start") + text(610, 196, "3. Mark OB = OD = 2.2 cm.", 15, "start")
    b += text(610, 224, "4. Join A, B, C, D.", 15, "start")
    svg("ch04_fig27_construct-rhombus.svg", 830, 440, b,
        "Construction of rhombus ABCD with diagonals AC 6 cm and BD 4.4 cm: the perpendicular bisector of AC is drawn with arcs, and B and D are marked 2.2 cm from O")


def fig28():
    B, D = (0.0, 0.0), (5.0, 0.0)
    A = (2.5, math.sqrt(16 - 6.25))
    C = (2.5, -math.sqrt(36 - 6.25))
    F = Frame(120, 200, 50)
    b = ""
    for P in (B, D):
        b += compass_arc(F, P, 4, heading(P, A), 10) + compass_arc(F, P, 6, heading(P, C), 8)
    k = [A, B, C, D]
    b += fpoly(F, k, fill=FILLS[2]) + fseg(F, B, D) + fseg(F, A, C, 1.6, dash=True)
    b += plabel(F, (1.2, 0), "5 cm", 0, -14, 14)
    b += seg_label(F, A, B, "4 cm", off=-20, size=14) + seg_label(F, D, A, "4 cm", off=-20, size=14)
    b += seg_label(F, B, C, "6 cm", off=20, size=14) + seg_label(F, C, D, "6 cm", off=20, size=14)
    b += vlabels(F, k, "ABCD", place={"A": (-34, 4), "C": (36, 4)})
    b += text(470, 140, "1. Draw BD = 5 cm.", 15, "start")
    b += text(470, 168, "2. Arcs of radius 4 cm from B and D", 15, "start") + text(470, 188, "    meet at A.", 15, "start")
    b += text(470, 216, "3. Arcs of radius 6 cm from B and D", 15, "start") + text(470, 236, "    meet at C, on the other side.", 15, "start")
    b += text(470, 264, "4. Join AB, AD, CB, CD.", 15, "start")
    svg("ch04_fig28_construct-kite.svg", 780, 520, b,
        "Construction of kite ABCD with BD 5 cm, AB and AD 4 cm, CB and CD 6 cm, using arcs from B and D; diagonal AC dashed")


def fig29():
    w, h = 8.0, 6.0
    A, B, C, D = (0, 0), (w, 0), (w, h), (0, h)
    P, Q, R, S = mid(A, B), mid(B, C), mid(C, D), mid(D, A)
    F = fit([A, B, C, D], 70, 40, 360, 270)
    b = fpoly(F, [A, B, C, D], fill=FILLS[0]) + fpoly(F, [P, Q, R, S], fill=FILLS[1])
    b += fseg(F, P, R, 1.6, dash=True) + fseg(F, Q, S, 1.6, dash=True)
    for i, V in enumerate([A, B, C, D]):
        b += right_mark(F, V, [B, C, D, A][i], [D, A, B, C][i])
    b += seg_label(F, A, P, "4 cm", off=-18, size=14) + seg_label(F, P, B, "4 cm", off=-18, size=14)
    b += seg_label(F, B, Q, "3 cm", off=-26, size=14) + seg_label(F, Q, C, "3 cm", off=-26, size=14)
    b += vlabels(F, [A, B, C, D], "ABCD") + vlabels(F, [P, Q, R, S], "PQRS", place={"P": (0, 22), "Q": (20, 0), "R": (0, -20), "S": (-20, 0)})
    svg("ch04_fig29_rectangle-midpoints.svg", 500, 360, b,
        "Rectangle ABCD, 8 cm by 6 cm, with P, Q, R, S the midpoints of AB, BC, CD, DA joined to form PQRS; PR and QS dashed")


def fig30():
    b = ""
    r = [(0, 0), (6, 0), (6, 4), (0, 4)]
    F = Frame(50, 290, 40)
    b += caption(170, 30, "Question 3") + fpoly(F, r, fill=FILLS[0]) + fseg(F, r[0], r[2], 1.6, dash=True) + fseg(F, r[1], r[3], 1.6, dash=True)
    for i in range(4):
        b += right_mark(F, r[i], r[(i + 1) % 4], r[i - 1])
    b += seg_label(F, r[0], r[1], "6 cm", off=-18, size=14) + seg_label(F, r[1], r[2], "4 cm", off=-24, size=14)
    b += vlabels(F, r, "PQRS") + text(170, 330, "PR = QS ≈ 7.2 cm", 15)
    rh = para(5, 5, 60)
    G = Frame(360, 290, 40)
    b += caption(510, 30, "Question 4") + fpoly(G, rh, fill=FILLS[2]) + fseg(G, rh[1], rh[3], 1.8, ORANGE, dash=True)
    b += angle_mark(G, rh[0], rh[1], rh[3], "60°", r=26, lr=46)
    b += seg_label(G, rh[0], rh[1], "5 cm", off=-18, size=14)
    b += vlabels(G, rh, "ABCD") + text(510, 330, "BD = 5 cm (△ABD is equilateral)", 15)
    hgt = 3 * math.sin(math.radians(60))
    t = [(0, 0), (7, 0), (7 - 1.5, hgt), (1.5, hgt)]
    check_angles(t, [60, 60, 120, 120])
    H = Frame(675, 290, 40)
    b += caption(840, 30, "Question 5") + fpoly(H, t, fill=FILLS[1])
    b += angle_mark(H, t[0], t[1], t[3], "60°", r=24, lr=44) + angle_mark(H, t[1], t[2], t[0], "60°", r=24, lr=44)
    b += seg_label(H, t[0], t[1], "7 cm", off=18, size=14) + seg_label(H, t[3], t[0], "3 cm", off=22, size=14)
    b += seg_label(H, t[1], t[2], "3 cm", off=22, size=14)
    b += vlabels(H, t, "ABCD") + text(840, 330, "DC = 4 cm", 15)
    svg("ch04_fig30_construction-answers.svg", 1000, 350, b,
        "Answers to the construction questions of Exercise 4F drawn to scale: rectangle PQRS 6 cm by 4 cm with diagonals about 7.2 cm; rhombus ABCD with side 5 cm and angle 60 degrees whose diagonal BD is 5 cm; isosceles trapezium ABCD with AB 7 cm, base angles 60 degrees, legs 3 cm and DC 4 cm")


if __name__ == "__main__":
    for f in (fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08, fig09, fig10, fig11, fig12, fig13, fig14,
              fig15, fig16, fig17, fig18, fig19, fig20, fig21, fig22, fig23, fig24, fig25, fig26, fig27, fig28,
              fig29, fig30):
        f()
