"""Generate all SVG diagrams for Chapter 6 (The Distributive Law and Algebraic Identities).

Run from class8-maths:  python scripts/ch06_diagrams.py
Output: diagrams/ch06/ch06_figXX_<name>.svg  (checked by scripts/check_svgs.py 06)
Every area model is drawn to scale from the lengths chosen below; areas and counts are asserted.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from ch01_diagrams import INK, FONT, text, line  # shared drawing helpers

OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams", "ch06")
os.makedirs(OUT, exist_ok=True)
ORANGE = "#c9661a"
GREY = "#6b6b6b"
BLUE = "#1f3b73"
C1 = "#dbe6f5"   # light blue
C2 = "#f6dcc4"   # light orange
C3 = "#e2efd9"   # light green
C4 = "#ece3f3"   # light violet


def svg(name, w, h, body, title):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w)}" height="{int(h)}" '
           f'viewBox="0 0 {int(w)} {int(h)}" font-family="{FONT}">\n<title>{title}</title>\n'
           f'<rect x="0" y="0" width="{int(w)}" height="{int(h)}" fill="#ffffff"/>\n{body}</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", name)


def rect(x, y, w, h, fill="none", sw=2, color=INK, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" '
            f'stroke="{color}" stroke-width="{sw}"{d}/>\n')


def brace_h(x1, x2, y, label, above=True, size=16, color=INK):
    """Dimension line with end ticks and a label (horizontal)."""
    t = -6 if above else 6
    b = line(x1, y, x2, y, 1.3, color) + line(x1, y - 5, x1, y + 5, 1.3, color) + line(x2, y - 5, x2, y + 5, 1.3, color)
    b += text((x1 + x2) / 2, y + (t - 6 if above else t + 14), label, size, "middle", "bold", color)
    return b


def brace_v(y1, y2, x, label, left=True, size=16, color=INK):
    b = line(x, y1, x, y2, 1.3, color) + line(x - 5, y1, x + 5, y1, 1.3, color) + line(x - 5, y2, x + 5, y2, 1.3, color)
    b += text(x - 10 if left else x + 10, (y1 + y2) / 2 + 6, label, size, "end" if left else "start", "bold", color)
    return b


def cell_grid(x, y, cols, rows, s, fill, color):
    b = rect(x, y, cols * s, rows * s, fill=fill, sw=2, color=color)
    for i in range(1, cols):
        b += line(x + i * s, y, x + i * s, y + rows * s, 0.8, color)
    for j in range(1, rows):
        b += line(x, y + j * s, x + cols * s, y + j * s, 0.8, color)
    return b


# ---------------------------------------------------------------- fig01 distributive grid
def fig01():
    s, x0, y0 = 24, 90, 70
    b = cell_grid(x0, y0, 10, 7, s, C1, BLUE) + cell_grid(x0 + 10 * s, y0, 3, 7, s, C2, ORANGE)
    b += brace_h(x0, x0 + 10 * s, y0 - 14, "10") + brace_h(x0 + 10 * s, x0 + 13 * s, y0 - 14, "3")
    b += brace_v(y0, y0 + 7 * s, x0 - 14, "7")
    b += text(x0 + 5 * s, y0 + 3.5 * s + 6, "7 × 10 = 70", 16, "middle", "bold", BLUE)
    b += text(x0 + 11.5 * s, y0 + 3.5 * s + 6, "21", 16, "middle", "bold", ORANGE)
    b += text(x0 + 6.5 * s, y0 + 7 * s + 34, "7 × 13 = 7 × 10 + 7 × 3 = 70 + 21 = 91", 16, "middle", "bold")
    b += text(x0 + 6.5 * s, y0 + 7 * s + 62, "In general:  a(b + c) = ab + ac", 16, "middle", "bold", BLUE)
    assert 7 * 13 == 70 + 21
    svg("ch06_fig01_distributive-grid.svg", x0 + 13 * s + 70, y0 + 7 * s + 80, b,
        "A 7 by 13 grid of unit squares split into a 7 by 10 part (70) and a 7 by 3 part (21)")


# ---------------------------------------------------------------- generic 2x2 area model
def area4(x0, y0, widths, heights, labels, fills, colors, u, wl, hl):
    """widths=(w1,w2), heights=(h1,h2) in units; labels[r][c]; wl/hl side labels."""
    b = ""
    xs = [x0, x0 + widths[0] * u]
    ys = [y0, y0 + heights[0] * u]
    for r in range(2):
        for c in range(2):
            b += rect(xs[c], ys[r], widths[c] * u, heights[r] * u, fill=fills[r][c], sw=2, color=colors[r][c])
            b += text(xs[c] + widths[c] * u / 2, ys[r] + heights[r] * u / 2 + 6, labels[r][c], 17, "middle", "bold",
                      colors[r][c])
    b += brace_h(xs[0], xs[1], y0 - 14, wl[0]) + brace_h(xs[1], xs[1] + widths[1] * u, y0 - 14, wl[1])
    b += brace_v(ys[0], ys[1], x0 - 14, hl[0]) + brace_v(ys[1], ys[1] + heights[1] * u, x0 - 14, hl[1])
    return b


# ---------------------------------------------------------------- fig02 (a + m)(b + n)
def fig02():
    u = 40
    b = area4(80, 60, (6, 2.5), (4, 1.6), [["ac", "ad"], ["bc", "bd"]],
              [[C1, C2], [C3, C4]], [[BLUE, ORANGE], ["#3f6b2a", "#5b3a7a"]], u, ("c", "d"), ("a", "b"))
    b += text(80 + 8.5 * u / 2, 60 + 5.6 * u + 40, "(a + b)(c + d) = ac + ad + bc + bd", 17, "middle", "bold", BLUE)
    svg("ch06_fig02_two-binomials-area.svg", 80 + 8.5 * u + 40, 60 + 5.6 * u + 60, b,
        "Rectangle of sides a + b and c + d split into four parts ac, ad, bc and bd")


# ---------------------------------------------------------------- fig03 (a + b)^2
def fig03():
    u = 42
    b = area4(80, 60, (5, 2), (5, 2), [["a²", "ab"], ["ab", "b²"]],
              [[C1, C2], [C2, C3]], [[BLUE, ORANGE], [ORANGE, "#3f6b2a"]], u, ("a", "b"), ("a", "b"))
    b += text(80 + 3.5 * u, 60 + 7 * u + 40, "(a + b)² = a² + 2ab + b²", 17, "middle", "bold", BLUE)
    svg("ch06_fig03_square-of-sum.svg", 80 + 7 * u + 40, 60 + 7 * u + 60, b,
        "Square of side a + b split into a square a squared, two rectangles ab and a square b squared")


# ---------------------------------------------------------------- fig04 (a - b)^2
def fig04():
    u, a, bb = 42, 6.0, 1.8
    x0, y0 = 80, 60
    S = a * u
    b = rect(x0, y0, S, S, fill="#ffffff", sw=2, color=INK)
    b += rect(x0, y0, (a - bb) * u, (a - bb) * u, fill=C1, sw=2, color=BLUE)
    b += rect(x0 + (a - bb) * u, y0, bb * u, S, fill=C2, sw=2, color=ORANGE)                 # right strip a x b
    b += rect(x0, y0 + (a - bb) * u, S, bb * u, fill=C2, sw=2, color=ORANGE)                 # bottom strip a x b
    b += rect(x0 + (a - bb) * u, y0 + (a - bb) * u, bb * u, bb * u, fill="#e6b48a", sw=2, color=ORANGE)  # overlap b^2
    b += text(x0 + (a - bb) * u / 2, y0 + (a - bb) * u / 2 + 6, "(a − b)²", 18, "middle", "bold", BLUE)
    b += text(x0 + (a - bb / 2) * u, y0 + (a - bb) * u / 2 - 4, "strip", 15, "middle", "bold", ORANGE)
    b += text(x0 + (a - bb / 2) * u, y0 + (a - bb) * u / 2 + 16, "1", 15, "middle", "bold", ORANGE)
    b += text(x0 + (a - bb) * u / 2, y0 + (a - bb / 2) * u + 6, "strip 2", 15, "middle", "bold", ORANGE)
    b += text(x0 + (a - bb / 2) * u, y0 + (a - bb / 2) * u + 6, "b²", 16, "middle", "bold", INK)
    b += brace_h(x0, x0 + (a - bb) * u, y0 - 14, "a − b") + brace_h(x0 + (a - bb) * u, x0 + S, y0 - 14, "b")
    b += brace_v(y0, y0 + S, x0 - 14, "a")
    b += brace_h(x0, x0 + S, y0 + S + 22, "a", above=False)
    notes = ["Start with the big square: a²",
             "Take away strips 1 and 2 (each a × b): a² − 2ab",
             "The corner b² was taken away twice,",
             "so add it back once: a² − 2ab + b²"]
    for i, s in enumerate(notes):
        b += text(x0 + S + 30, y0 + 40 + i * 30, s, 15, "start", "bold" if i == 3 else "normal", BLUE if i == 3 else INK)
    b += text(x0 + S + 30, y0 + 190, "(a − b)² = a² − 2ab + b²", 18, "start", "bold", BLUE)
    svg("ch06_fig04_square-of-difference.svg", x0 + S + 460, y0 + S + 60, b,
        "Square of side a containing a square of side a minus b; two strips, each a by b, overlap in a corner square b squared")


# ---------------------------------------------------------------- fig05 square garden with a path
def fig05():
    u, s, w = 16, 15, 2
    x0, y0 = 70, 50
    O = (s + 2 * w) * u
    b = rect(x0, y0, O, O, fill=C2, sw=2, color=ORANGE)
    b += rect(x0 + w * u, y0 + w * u, s * u, s * u, fill=C3, sw=2, color="#3f6b2a")
    b += text(x0 + O / 2, y0 + O / 2 - 4, "garden", 16, "middle", "bold", "#3f6b2a")
    b += text(x0 + O / 2, y0 + O / 2 + 20, "15 m × 15 m", 16, "middle", "normal", "#3f6b2a")
    b += text(x0 + O / 2, y0 + w * u / 2 + 6, "path", 15, "middle", "bold", ORANGE)
    b += brace_h(x0 + w * u, x0 + (w + s) * u, y0 + O + 22, "15 m", above=False)
    b += brace_v(y0, y0 + O, x0 + O + 16, "19 m", left=False)
    b += brace_h(x0, x0 + w * u, y0 - 12, "2 m")
    notes = ["Area of path = 19² − 15²", "= (15 + 4)² − 15²", "= 8 × 15 + 16 = 136 m²"]
    for i, t in enumerate(notes):
        b += text(x0 + O + 90, y0 + 90 + i * 30, t, 16, "start", "bold" if i == 2 else "normal", BLUE if i == 2 else INK)
    assert 19 ** 2 - 15 ** 2 == 136 == 8 * 15 + 16
    svg("ch06_fig05_square-path.svg", x0 + O + 320, y0 + O + 60, b,
        "A 15 m square garden surrounded by a path 2 m wide, making an outer square of 19 m")


# ---------------------------------------------------------------- fig06 difference of squares
def fig06():
    u, a, bb = 34, 6.0, 2.4
    x0, y0 = 70, 60
    S = a * u
    # left: square with b x b corner removed (top-right)
    b = rect(x0 + (a - bb) * u, y0, bb * u, bb * u, fill="#ffffff", sw=1.5, color=GREY, dash="5 4")
    b += text(x0 + (a - bb / 2) * u, y0 + bb * u / 2 + 6, "b²", 16, "middle", "normal", GREY)
    b += rect(x0, y0 + bb * u, S, (a - bb) * u, fill=C1, sw=2, color=BLUE)           # R1: a by (a - b)
    b += rect(x0, y0, (a - bb) * u, bb * u, fill=C2, sw=2, color=ORANGE)              # R2: (a - b) by b
    b += text(x0 + S / 2, y0 + bb * u + (a - bb) * u / 2 + 6, "P", 18, "middle", "bold", BLUE)
    b += text(x0 + (a - bb) * u / 2, y0 + bb * u / 2 + 6, "Q", 18, "middle", "bold", ORANGE)
    b += brace_h(x0, x0 + S, y0 + S + 22, "a", above=False)
    b += brace_v(y0, y0 + S, x0 - 14, "a")
    b += brace_h(x0 + (a - bb) * u, x0 + S, y0 - 14, "b")
    b += text(x0 + S / 2, y0 + S + 72, "a² − b²  (b² cut away)", 16, "middle", "bold")
    # arrow
    ax = x0 + S + 40
    b += line(ax, y0 + S / 2, ax + 60, y0 + S / 2, 2.5, INK)
    b += f'<polygon points="{ax + 70},{y0 + S / 2} {ax + 58},{y0 + S / 2 - 7} {ax + 58},{y0 + S / 2 + 7}" fill="{INK}"/>\n'
    b += text(ax + 35, y0 + S / 2 - 14, "move Q", 15, "middle", "normal", ORANGE)
    # right: rectangle (a + b) by (a - b)
    x1, y1 = ax + 110, y0 + bb * u
    b += rect(x1, y1, S, (a - bb) * u, fill=C1, sw=2, color=BLUE)
    b += rect(x1 + S, y1, bb * u, (a - bb) * u, fill=C2, sw=2, color=ORANGE)
    b += text(x1 + S / 2, y1 + (a - bb) * u / 2 + 6, "P", 18, "middle", "bold", BLUE)
    b += text(x1 + S + bb * u / 2, y1 + (a - bb) * u / 2 + 6, "Q", 18, "middle", "bold", ORANGE)
    b += brace_h(x1, x1 + S + bb * u, y1 + (a - bb) * u + 22, "a + b", above=False)
    b += brace_v(y1, y1 + (a - bb) * u, x1 + S + bb * u + 14, "a − b", left=False)
    b += text(x1 + (S + bb * u) / 2, y0 + S + 72, "(a + b)(a − b)", 16, "middle", "bold")
    b += text((x0 + x1 + S + bb * u) / 2, y0 + S + 110, "So  a² − b² = (a + b)(a − b)", 18, "middle", "bold", BLUE)
    assert abs((a * a - bb * bb) - (a + bb) * (a - bb)) < 1e-9
    svg("ch06_fig06_difference-of-squares.svg", x1 + S + bb * u + 90, y0 + S + 130, b,
        "A square of side a with a corner square b removed is cut into pieces P and Q; moving Q gives a rectangle "
        "a + b by a − b")


# ---------------------------------------------------------------- fig07 (x + a)(x + b)
def fig07():
    u = 40
    b = area4(80, 60, (5, 2), (5, 1.3), [["x²", "ax"], ["bx", "ab"]],
              [[C1, C2], [C3, C4]], [[BLUE, ORANGE], ["#3f6b2a", "#5b3a7a"]], u, ("x", "a"), ("x", "b"))
    b += text(80 + 3.5 * u, 60 + 6.3 * u + 40, "(x + a)(x + b) = x² + ax + bx + ab", 17, "middle", "bold")
    b += text(80 + 3.5 * u, 60 + 6.3 * u + 68, "= x² + (a + b)x + ab", 17, "middle", "bold", BLUE)
    svg("ch06_fig07_x-plus-a-x-plus-b.svg", 80 + 7 * u + 60, 60 + 6.3 * u + 90, b,
        "Rectangle of sides x + a and x + b split into x squared, ax, bx and ab")


# ---------------------------------------------------------------- fig08 gnomon (n+1)^2 = n^2 + n + (n+1)
def fig08():
    s, x0, y0, k = 30, 80, 50, 5
    b = cell_grid(x0, y0 + s, k, k, s, C1, BLUE)                       # 5 x 5 block, bottom-left
    b += cell_grid(x0, y0, k, 1, s, C2, ORANGE)                         # top row of 5
    b += cell_grid(x0 + k * s, y0, 1, k + 1, s, C2, ORANGE)             # right column of 6
    b += text(x0 + k * s / 2, y0 + s + k * s / 2 + 6, "5² = 25", 17, "middle", "bold", BLUE)
    b += brace_h(x0, x0 + k * s, y0 - 12, "5 more")
    b += brace_v(y0, y0 + (k + 1) * s, x0 + (k + 1) * s + 14, "6 more", left=False)
    tx = x0 + (k + 1) * s + 120
    notes = [("25 + 5 + 6 = 36 = 6²", True), ("Each new square = old square", False),
             ("+ the old side + the new side:", False), ("(n + 1)² = n² + n + (n + 1)", True), ("= n² + 2n + 1", True)]
    for i, (t, bold) in enumerate(notes):
        b += text(tx, y0 + 40 + i * 32, t, 16, "start", "bold" if bold else "normal", BLUE if bold else INK)
    assert 25 + 5 + 6 == 36
    svg("ch06_fig08_consecutive-squares.svg", tx + 280, y0 + (k + 1) * s + 30, b,
        "A 5 by 5 square of tiles with an orange row of 5 and column of 6 added to make a 6 by 6 square")


# ---------------------------------------------------------------- fig09 tile frame pattern
def frame(x, y, k, s):
    m = k + 2
    b = ""
    for i in range(m):
        for j in range(m):
            if i in (0, m - 1) or j in (0, m - 1):
                b += rect(x + i * s, y + j * s, s, s, fill=C2, sw=1.5, color=ORANGE)
    b += rect(x + s, y + s, k * s, k * s, fill="#ffffff", sw=1.2, color=GREY, dash="4 4")
    return b, m * s


def fig09():
    s, y0 = 26, 50
    b, x = "", 50
    for k in (1, 2, 3):
        d, w = frame(x, y0 + (5 - (k + 2)) * s, k, s)
        b += d
        b += text(x + w / 2, y0 + 5 * s + 30, f"Step {k}", 16, "middle", "bold")
        b += text(x + w / 2, y0 + 5 * s + 54, f"{4 * k + 4} tiles", 16, "middle", "normal", ORANGE)
        x += w + 60
    b += text(x + 10, y0 + 2.5 * s + 6, "…", 24, "start", "bold")
    assert [4 * k + 4 for k in (1, 2, 3)] == [8, 12, 16] and all((k + 2) ** 2 - k * k == 4 * k + 4 for k in (1, 2, 3))
    svg("ch06_fig09_tile-frame-pattern.svg", x + 60, y0 + 5 * s + 75, b,
        "Square frames of tiles around a hole: step 1 has 8 tiles around a 1 by 1 hole, step 2 has 12 around 2 by 2, "
        "step 3 has 16 around 3 by 3")


# ---------------------------------------------------------------- fig10 garden with crossing paths
def fig10():
    u, L, B, w = 12, 30, 20, 2
    x0, y0 = 70, 60
    b = rect(x0, y0, L * u, B * u, fill=C3, sw=2, color="#3f6b2a")
    b += rect(x0, y0 + (B - w) / 2 * u, L * u, w * u, fill=C2, sw=1.8, color=ORANGE)   # path along length
    b += rect(x0 + (L - w) / 2 * u, y0, w * u, B * u, fill=C2, sw=1.8, color=ORANGE)   # path along width
    b += brace_h(x0, x0 + L * u, y0 - 14, "30 m")
    b += brace_v(y0, y0 + B * u, x0 - 14, "20 m")
    b += brace_v(y0 + (B - w) / 2 * u, y0 + (B + w) / 2 * u, x0 + L * u + 14, "2 m", left=False)
    b += brace_h(x0 + (L - w) / 2 * u, x0 + (L + w) / 2 * u, y0 + B * u + 22, "2 m", above=False)
    b += text(x0 + L * u / 4, y0 + B * u / 4 + 6, "lawn", 16, "middle", "bold", "#3f6b2a")
    notes = ["Paths, way 1:", "30 × 2 + 20 × 2 − 2 × 2 = 96 m²", "Paths, way 2:", "30 × 20 − 28 × 18", "= 600 − 504 = 96 m²"]
    for i, t in enumerate(notes):
        b += text(x0 + L * u + 70, y0 + 40 + i * 32, t, 16, "start", "bold" if i in (0, 2) else "normal",
                  BLUE if i in (0, 2) else INK)
    assert 30 * 2 + 20 * 2 - 4 == 96 == 600 - 28 * 18
    svg("ch06_fig10_garden-paths.svg", x0 + L * u + 360, y0 + B * u + 60, b,
        "A 30 m by 20 m lawn crossed by two paths 2 m wide, one along its length and one along its width")


# ---------------------------------------------------------------- fig11 exercise 6F
def fig11():
    s, y0 = 24, 60
    b = text(250, 30, "(a) Question 1", 16, "middle", "bold")
    x = 40
    for k in (1, 2, 3):
        rows, cols = k + 1, k + 2
        yy = y0 + (4 - rows) * s
        for i in range(cols):
            for j in range(rows):
                inner = (j >= rows - k) and (i < k)
                b += rect(x + i * s, yy + j * s, s, s, fill=C1 if inner else C2, sw=1.5, color=BLUE if inner else ORANGE)
        b += text(x + cols * s / 2, y0 + 4 * s + 28, f"Step {k}", 16, "middle", "bold")
        x += cols * s + 45
    assert [(k + 1) * (k + 2) for k in (1, 2, 3)] == [6, 12, 20]
    b += line(520, 20, 520, 260, 1.2, GREY, 'stroke-dasharray="4 4"')
    # (b) square with 3 x 3 corners removed
    b += text(710, 30, "(b) Question 2", 16, "middle", "bold")
    u, X, c = 11, 14, 3
    x0, y1 = 625, 80
    pts = [(c, 0), (X - c, 0), (X - c, c), (X, c), (X, X - c), (X - c, X - c), (X - c, X), (c, X), (c, X - c), (0, X - c),
           (0, c), (c, c)]
    P = " ".join(f"{x0 + px * u:.1f},{y1 + py * u:.1f}" for px, py in pts)
    b += f'<polygon points="{P}" fill="{C1}" stroke="{BLUE}" stroke-width="2"/>\n'
    for cx, cy in ((0, 0), (X - c, 0), (0, X - c), (X - c, X - c)):
        b += rect(x0 + cx * u, y1 + cy * u, c * u, c * u, fill="#ffffff", sw=1.2, color=GREY, dash="4 4")
    b += brace_h(x0, x0 + X * u, y1 + X * u + 22, "x", above=False)
    b += brace_h(x0 + (X - c) * u, x0 + X * u, y1 - 12, "3")
    b += brace_v(y1, y1 + c * u, x0 + X * u + 14, "3", left=False)
    svg("ch06_fig11_exercise-6f.svg", 850, 300, b,
        "(a) Tile pattern: step 1 is a 2 by 3 rectangle, step 2 is 3 by 4, step 3 is 4 by 5, each with a blue square "
        "inside; (b) a square of side x with a 3 by 3 square cut from each corner")


if __name__ == "__main__":
    for f in (fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08, fig09, fig10, fig11):
        f()
