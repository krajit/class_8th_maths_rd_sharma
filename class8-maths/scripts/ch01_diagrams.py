"""Generate all SVG diagrams for Chapter 1 (Squares and Cubes).

Run from the class8-maths folder:  python scripts/ch01_diagrams.py
Output: diagrams/ch01/ch01_figXX_<name>.svg
All coordinates are computed here so lengths and angles are to scale.
"""
import math
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams", "ch01")
os.makedirs(OUT, exist_ok=True)

INK = "#1a2b6d"      # dark blue lines
TXT = "#000000"      # black text
FONT = "Arial, Helvetica, sans-serif"
FILLS = ["#dce8f8", "#fbe3c4", "#d9f0d9", "#f6d6e3", "#e6e0f5"]  # light print-friendly tints


def svg(name, w, h, body, title):
    doc = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" font-family="{FONT}">\n'
        f"<title>{title}</title>\n"
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="#ffffff"/>\n'
        + body
        + "</svg>\n"
    )
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", name)


def text(x, y, s, size=16, anchor="middle", weight="normal", fill=TXT):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'dominant-baseline="central" font-weight="{weight}" fill="{fill}">{s}</text>\n')


def line(x1, y1, x2, y2, w=2, color=INK, extra=""):
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{color}" stroke-width="{w}" {extra}/>\n')


def poly(pts, fill="none", w=2, color=INK):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>\n'


def circle(x, y, r, fill="none", w=2, color=INK):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="{w}"/>\n'


# ---------------------------------------------------------------- fig01
def fig01():
    sp, r = 28, 8
    body, x = "", 40
    base = 40 + 4 * sp            # bottom of tallest group
    for n in range(1, 5):
        slot = max(n * sp, 120)
        gx = x + (slot - n * sp) / 2
        for i in range(n):
            for j in range(n):
                cx = gx + sp / 2 + j * sp
                cy = base - sp / 2 - i * sp
                body += circle(cx, cy, r, fill=INK, w=1)
        body += text(x + slot / 2, base + 28, f"{n*n} = {n} × {n}", 18)
        x += slot + 30
    w = x + 10
    svg("ch01_fig01_square-numbers.svg", int(w), int(base + 60), body,
        "Square numbers 1, 4, 9 and 16 shown as square arrays of dots")


# ---------------------------------------------------------------- fig02
def fig02():
    c, n = 56, 5
    ox, oy = 50, 40                     # top-left of grid
    body = ""
    for i in range(n):                  # column (from left)
        for j in range(n):              # row (from bottom)
            k = max(i, j)
            x = ox + i * c
            y = oy + (n - 1 - j) * c
            body += f'<rect x="{x}" y="{y}" width="{c}" height="{c}" fill="{FILLS[k]}" stroke="{INK}" stroke-width="1.5"/>\n'
    # thick outlines of each L layer boundary (square of side k+1)
    for k in range(n):
        s = (k + 1) * c
        body += f'<rect x="{ox}" y="{oy + (n-1-k)*c}" width="{s}" height="{s}" fill="none" stroke="{INK}" stroke-width="3"/>\n'
    # count in the corner cell of each layer
    for k in range(n):
        cx = ox + k * c + c / 2
        cy = oy + (n - 1 - k) * c + c / 2
        body += text(cx, cy, str(2 * k + 1), 20, weight="bold")
    by = oy + n * c + 32
    body += text(ox + n * c / 2, by, "1 + 3 + 5 + 7 + 9 = 25 = 5²", 20)
    svg("ch01_fig02_odd-number-layers.svg", ox * 2 + n * c, int(by + 30), body,
        "A 5 by 5 square split into L-shaped layers of 1, 3, 5, 7 and 9 squares")


# ---------------------------------------------------------------- fig03
def fig03():
    s = 40
    xmin, xmax, ymin, ymax = -3, 7, -4, 7
    m = 30
    ox, oy = m - xmin * s, m + ymax * s
    W, H = m * 2 + (xmax - xmin) * s, m * 2 + (ymax - ymin) * s

    def P(x, y):
        return (ox + x * s, oy - y * s)

    A, B, C = (0, 0), (4, 0), (0, 3)
    nrm = (3, 4)                       # outward normal of length 5 on BC
    sqs = [
        ([A, B, (4, -4), (0, -4)], FILLS[1], "16 sq. units", (2, -2)),
        ([A, (-3, 0), (-3, 3), C], FILLS[2], "9 sq. units", (-1.5, 1.5)),
        ([B, C, (C[0] + nrm[0], C[1] + nrm[1]), (B[0] + nrm[0], B[1] + nrm[1])], FILLS[0], "25 sq. units", (3.5, 3.5)),
    ]
    body = ""
    for pts, fill, lab, ctr in sqs:
        body += poly([P(*p) for p in pts], fill=fill, w=2)
        # unit grid inside each square
        p0, p1, p3 = pts[0], pts[1], pts[3]
        L = round(math.dist(p0, p1))
        u = ((p1[0] - p0[0]) / L, (p1[1] - p0[1]) / L)
        v = ((p3[0] - p0[0]) / L, (p3[1] - p0[1]) / L)
        for t in range(1, L):
            a = (p0[0] + u[0] * t, p0[1] + u[1] * t)
            b = (a[0] + v[0] * L, a[1] + v[1] * L)
            body += line(*P(*a), *P(*b), w=0.8, color="#7f8fb8")
            a = (p0[0] + v[0] * t, p0[1] + v[1] * t)
            b = (a[0] + u[0] * L, a[1] + u[1] * L)
            body += line(*P(*a), *P(*b), w=0.8, color="#7f8fb8")
    # labels after grids so they sit on top (white halo for readability)
    for pts, fill, lab, ctr in sqs:
        x, y = P(*ctr)
        body += f'<rect x="{x-50:.1f}" y="{y-13:.1f}" width="100" height="26" fill="#ffffff" opacity="0.9"/>\n'
        body += text(x, y, lab, 16, weight="bold")
    body += poly([P(*A), P(*B), P(*C)], fill="#ffffff", w=3)
    q = 0.4                             # right-angle mark
    body += f'<polyline points="{P(q,0)[0]},{P(q,0)[1]} {P(q,q)[0]},{P(q,q)[1]} {P(0,q)[0]},{P(0,q)[1]}" fill="none" stroke="{INK}" stroke-width="2"/>\n'
    body += text(*P(2, 0.35), "4", 18, weight="bold")
    body += text(*P(0.35, 1.5), "3", 18, weight="bold")
    body += text(*P(2.2, 1.05), "5", 18, weight="bold")
    svg("ch01_fig04_triangle-3-4-5-squares.svg", W, H, body,
        "Right triangle with sides 3, 4 and 5 and squares of area 9, 16 and 25 on its sides")


# ---------------------------------------------------------------- fig04
def fig04():
    lo, hi, d, m = 15, 26, 52, 50
    y = 110
    W = m * 2 + (hi - lo) * d
    X = lambda v: m + (v - lo) * d
    body = line(X(lo) - 20, y, X(hi) + 20, y, 2)
    body += poly([(X(hi) + 28, y), (X(hi) + 16, y - 6), (X(hi) + 16, y + 6)], fill=INK, w=1)
    body += poly([(X(lo) - 28, y), (X(lo) - 16, y - 6), (X(lo) - 16, y + 6)], fill=INK, w=1)
    # highlight band for non-squares 17..24
    body += f'<rect x="{X(17)-14}" y="{y-14}" width="{X(24)-X(17)+28}" height="28" fill="{FILLS[1]}" stroke="none"/>\n'
    body += line(X(lo) - 20, y, X(hi) + 20, y, 2)
    for v in range(lo, hi + 1):
        body += line(X(v), y - 8, X(v), y + 8, 2)
        body += text(X(v), y + 26, str(v), 16)
    for v, lab in ((16, "4² = 16"), (25, "5² = 25")):
        body += circle(X(v), y, 9, fill=INK, w=1)
        body += text(X(v), y - 40, lab, 18, weight="bold")
        body += line(X(v), y - 28, X(v), y - 12, 1.5)
    by = y + 52
    body += f'<path d="M{X(17)} {by-8} L{X(17)} {by} L{X(24)} {by} L{X(24)} {by-8}" fill="none" stroke="{INK}" stroke-width="2"/>\n'
    body += line((X(17) + X(24)) / 2, by, (X(17) + X(24)) / 2, by + 8, 2)
    body += text((X(17) + X(24)) / 2, by + 26, "8 numbers, none of them a square (8 = 2 × 4)", 16)
    svg("ch01_fig05_between-squares.svg", W, int(by + 50), body,
        "Number line from 15 to 26: 16 and 25 are squares; the 8 numbers 17 to 24 between them are not")


# ---------------------------------------------------------------- fig05
def fig05():
    s, m = 12, 70
    a, b = 20, 21                      # legs: QP horizontal 20, QR vertical 21
    W, H = m * 2 + a * s, m + 40 + b * s
    Q = (m, 40 + b * s)
    P = (m + a * s, Q[1])
    R = (m, 40)
    body = poly([Q, P, R], fill=FILLS[0], w=3)
    body += text(Q[0] - 18, Q[1] + 14, "Q", 18, weight="bold")
    body += text(P[0] + 16, P[1] + 14, "P", 18, weight="bold")
    body += text(R[0] - 18, R[1] - 10, "R", 18, weight="bold")
    body += text((Q[0] + P[0]) / 2, Q[1] + 24, "20 cm", 18)
    body += text(Q[0] - 34, (Q[1] + R[1]) / 2, "21 cm", 18)
    # hypotenuse label offset outward along the normal
    mx, my = (P[0] + R[0]) / 2, (P[1] + R[1]) / 2
    nx, ny = b, a                       # outward normal direction in screen coords
    L = math.hypot(nx, ny)
    body += text(mx + nx / L * 34, my - ny / L * 34 + 0, "29 cm", 18)
    svg("ch01_fig06_triangle-20-21-29.svg", int(W), int(H), body,
        "Triangle PQR with PQ = 20 cm, QR = 21 cm and PR = 29 cm, drawn to scale")


# ---------------------------------------------------------------- factor trees
def factor_tree(name, root, steps, lines_below, title):
    dy, dx = 62, 48
    x, y = 80, 36
    body = text(x, y, str(root), 20, weight="bold")
    cur = root
    for k, p in enumerate(steps):
        q = cur // p
        ly = y + dy
        body += line(x - 6, y + 14, x - dx + 12, ly - 16, 2)
        body += line(x + 6, y + 14, x + dx - 12, ly - 16, 2)
        body += circle(x - dx, ly, 17, fill=FILLS[1], w=2)
        body += text(x - dx, ly, str(p), 18, weight="bold")
        last = (k == len(steps) - 1)
        if last:
            body += circle(x + dx, ly, 17, fill=FILLS[1], w=2)
        body += text(x + dx, ly, str(q), 18 if last else 20, weight="bold")
        cur, x, y = q, x + dx, ly
    ty = y + 50
    for i, s in enumerate(lines_below):
        body += text(24, ty + i * 32, s, 18, anchor="start")
    W = max(x + dx + 40, 24 + max(len(s) for s in lines_below) * 9.6 + 30)
    svg(name, int(W), int(ty + 32 * len(lines_below)), body, title)


def fig06():
    factor_tree("ch01_fig07_factor-tree-4356.svg", 4356, [2, 2, 3, 3, 11],
                ["4356 = (2 × 2) × (3 × 3) × (11 × 11)", "√4356 = 2 × 3 × 11 = 66"],
                "Factor tree of 4356 showing prime factors in pairs: 2, 2, 3, 3, 11, 11")


def fig11():
    factor_tree("ch01_fig12_factor-tree-9261.svg", 9261, [3, 3, 3, 7, 7],
                ["9261 = (3 × 3 × 3) × (7 × 7 × 7)", "∛9261 = 3 × 7 = 21"],
                "Factor tree of 9261 showing prime factors in triplets: 3, 3, 3, 7, 7, 7")


# ---------------------------------------------------------------- fig07
def fig07():
    side, m = 260, 60
    W, H = side + 2 * m, side + 2 * m + 20
    x0, y0 = m, m - 10
    body = f'<rect x="{x0}" y="{y0}" width="{side}" height="{side}" fill="{FILLS[2]}" stroke="{INK}" stroke-width="3"/>\n'
    # fence posts every 1/6 of the side
    for i in range(7):
        t = x0 + side * i / 6
        for (px, py) in ((t, y0), (t, y0 + side), (x0, y0 + side * i / 6), (x0 + side, y0 + side * i / 6)):
            body += f'<rect x="{px-4}" y="{py-4}" width="8" height="8" fill="{INK}"/>\n'
    body += text(x0 + side / 2, y0 + side / 2 - 14, "Kitchen garden", 18, weight="bold")
    body += text(x0 + side / 2, y0 + side / 2 + 16, "Area = 1369 m²", 18)
    body += text(x0 + side / 2, y0 + side + 30, "side = ? m", 18)
    svg("ch01_fig08_square-garden.svg", W, H, body,
        "A square kitchen garden of area 1369 square metres with a fence along its sides; the side length is unknown")


# ---------------------------------------------------------------- fig08
def fig08():
    lo, hi, d, m = 16, 19, 180, 60
    y = 150
    X = lambda v: m + (v - lo) * d
    W = int(X(hi) + m)
    body = line(X(lo) - 25, y, X(hi) + 25, y, 2)
    body += poly([(X(hi) + 34, y), (X(hi) + 22, y - 6), (X(hi) + 22, y + 6)], fill=INK, w=1)
    body += poly([(X(lo) - 34, y), (X(lo) - 22, y - 6), (X(lo) - 22, y + 6)], fill=INK, w=1)
    for t in range(0, (hi - lo) * 10 + 1):
        v = lo + t / 10
        big = (t % 10 == 0)
        h = 10 if big else 5
        body += line(X(v), y - h, X(v), y + h, 2 if big else 1)
        if big:
            body += text(X(v), y + 28, str(int(round(v))), 18)
    for v, lab in ((17, "17² = 289"), (18, "18² = 324")):
        body += text(X(v), y - 34, lab, 16)
    r = math.sqrt(300)
    body += circle(X(r), y, 7, fill="#c0392b", w=1, color="#c0392b")
    body += line(X(r), y - 10, X(r), y - 86, 1.5, extra='stroke-dasharray="4 3"')
    body += text(X(r), y - 100, "√300 ≈ 17.3", 18, weight="bold")
    body += text(W / 2, y + 66, "289 < 300 < 324, so 17 < √300 < 18", 18)
    svg("ch01_fig09_sqrt300-number-line.svg", W, int(y + 96), body,
        "Number line from 16 to 19 with tenths marked; the square root of 300 lies at about 17.3, between 17 and 18")


# ---------------------------------------------------------------- isometric blocks
C30, S30 = math.cos(math.radians(30)), 0.5


def iso_block(a, b, c, s, ox, oy, labels=None):
    """Draw an a x b x c block of unit cubes. (ox, oy) = screen point of (0,0,0)."""
    def P(x, y, z):
        return (ox + (x - y) * s * C30, oy + (x + y) * s * S30 - z * s)

    body = ""
    faces = [
        ([P(0, 0, c), P(a, 0, c), P(a, b, c), P(0, b, c)], FILLS[0]),   # top
        ([P(a, 0, 0), P(a, b, 0), P(a, b, c), P(a, 0, c)], FILLS[4]),   # right (x = a)
        ([P(0, b, 0), P(a, b, 0), P(a, b, c), P(0, b, c)], FILLS[1]),   # front (y = b)
    ]
    for pts, fill in faces:
        body += poly(pts, fill=fill, w=2.5)
    thin = dict(w=1.2)
    for i in range(1, a):          # lines across top and front, parallel to y / z
        body += line(*P(i, 0, c), *P(i, b, c), **thin)
        body += line(*P(i, b, 0), *P(i, b, c), **thin)
    for j in range(1, b):
        body += line(*P(0, j, c), *P(a, j, c), **thin)
        body += line(*P(a, j, 0), *P(a, j, c), **thin)
    for k in range(1, c):
        body += line(*P(a, 0, k), *P(a, b, k), **thin)
        body += line(*P(0, b, k), *P(a, b, k), **thin)
    if labels:
        la, lb, lc = labels
        # x edge: (0,b,0)-(a,b,0), offset down-left
        mx, my = [(u + v) / 2 for u, v in zip(P(0, b, 0), P(a, b, 0))]
        body += text(mx - 0.5 * 30, my + C30 * 30, la, 18, weight="bold")
        # y edge: (a,b,0)-(a,0,0), offset down-right
        mx, my = [(u + v) / 2 for u, v in zip(P(a, b, 0), P(a, 0, 0))]
        body += text(mx + 0.5 * 30, my + C30 * 30, lb, 18, weight="bold")
        # z edge: (a,0,0)-(a,0,c), rightmost edge, offset right
        mx, my = [(u + v) / 2 for u, v in zip(P(a, 0, 0), P(a, 0, c))]
        body += text(mx + 14, my, lc, 18, anchor="start", weight="bold")
    bbox = (ox - b * s * C30, oy - c * s, ox + a * s * C30, oy + (a + b) * s * S30)
    return body, bbox


def fig09():
    s, gap, m = 34, 70, 40
    body, x = "", m
    tops = [3 * s]                     # align bottoms: tallest block height
    base = m + 3 * s                   # oy for (0,0,0) of each block
    for n in (1, 2, 3):
        ox = x + n * s * C30           # left edge = ox - n*s*C30
        b, bb = iso_block(n, n, n, s, ox, base)
        body += b
        bottom = base + n * s          # (n+n)*s*0.5
        body += text(ox, base + 3 * s + 34, f"{n}³ = {n**3}", 20, weight="bold")
        x = ox + n * s * C30 + gap
    svg("ch01_fig10_cube-numbers.svg", int(x - gap + m), int(base + 3 * s + 60), body,
        "Cubes built from unit cubes: 1 cube, 8 cubes (2 by 2 by 2) and 27 cubes (3 by 3 by 3)")


def block_fig(name, a, b, c, s, labels, title):
    m = 50
    ox = m + b * s * C30
    oy = m + c * s
    body, bb = iso_block(a, b, c, s, ox, oy, labels)
    W = bb[2] + 90
    H = bb[3] + 60
    svg(name, int(W), int(H), body, title)


def fig10():
    block_fig("ch01_fig11_painted-cube.svg", 6, 6, 6, 30, ("6 cm", "6 cm", "6 cm"),
              "A painted wooden cube of side 6 cm marked into 216 small cubes of side 1 cm")


def fig12():
    block_fig("ch01_fig13_cuboid-4x2x2.svg", 4, 2, 2, 48, ("4 cm", "2 cm", "2 cm"),
              "A cuboid 4 cm long, 2 cm wide and 2 cm high made of 16 one-centimetre cubes")


def fig13():
    block_fig("ch01_fig14_cuboid-6x4x3.svg", 6, 4, 3, 36, ("6 cm", "4 cm", "3 cm"),
              "A cuboid 6 cm long, 4 cm wide and 3 cm high made of 72 one-centimetre cubes")

# ---------------------------------------------------------------- triangular numbers
ORANGE = "#c9661a"


def fig_triangular():
    sp, r = 28, 8
    top, x = 60, 30
    base = top + 4 * sp
    body = text(30, 26, "Triangular numbers", 18, anchor="start", weight="bold")
    for n in range(1, 5):
        slot = max(n * sp, 50)
        gx = x + (slot - n * sp) / 2
        for i in range(n):              # row from top has i+1 dots
            for j in range(i + 1):
                body += circle(gx + sp / 2 + j * sp, base - n * sp + sp / 2 + i * sp, r, fill=INK, w=1)
        body += text(x + slot / 2, base + 26, str(n * (n + 1) // 2), 18, weight="bold")
        x += slot + 28
    sx = x + 50                         # 4 x 4 square on the right
    body += line(sx - 40, top - 10, sx - 40, base + 40, 1.5, color="#9aa5c4", extra='stroke-dasharray="5 4"')
    body += text(sx, 26, "Two of them make a square", 18, anchor="start", weight="bold")
    for i in range(4):
        for j in range(4):
            c = ORANGE if j > i else INK
            body += circle(sx + sp / 2 + j * sp, top + sp / 2 + i * sp, r, fill=c, w=1, color=c)
    # staircase line separating the two triangles
    pts = []
    for k in range(4):
        pts += [(sx + (k + 1) * sp, top + k * sp), (sx + (k + 1) * sp, top + (k + 1) * sp)]
    pts = [(sx + sp, top)] + pts
    body += '<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" fill="none" stroke="{INK}" stroke-width="2"/>\n'
    body += text(sx + 2 * sp, base + 26, "6 + 10 = 16 = 4²", 18, weight="bold")
    body += f'<circle cx="{sx + 4*sp + 30}" cy="{top + 20}" r="8" fill="{ORANGE}"/>\n'
    body += text(sx + 4 * sp + 44, top + 20, "6 dots", 16, anchor="start")
    body += circle(sx + 4 * sp + 30, top + 50, 8, fill=INK, w=1)
    body += text(sx + 4 * sp + 44, top + 50, "10 dots", 16, anchor="start")
    W = max(sx + 4 * sp + 120, sx + 0.56 * 18 * 1.08 * len("Two of them make a square") + 20)
    svg("ch01_fig03_triangular-numbers.svg", int(W), int(base + 50), body,
        "Triangular numbers 1, 3, 6 and 10 as dot triangles, and a 4 by 4 square of dots split into 6 and 10")


if __name__ == "__main__":
    for f in (fig01, fig02, fig_triangular, fig03, fig04, fig05, fig06, fig07, fig08, fig09, fig10, fig11, fig12, fig13):
        f()
