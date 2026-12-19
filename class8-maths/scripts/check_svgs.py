"""Lint the SVG diagrams of a chapter.

Usage (from class8-maths):  python scripts/check_svgs.py 01
Checks: white background rect, every font-size >= 14, text inside the canvas,
no two text labels overlapping (estimated boxes), <title> present.
Chapter-specific geometry checks live in GEOMETRY below.
"""
import math
import os
import re
import sys
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding="utf-8")

NS = "{http://www.w3.org/2000/svg}"
ch = sys.argv[1]
folder = os.path.join(os.path.dirname(__file__), "..", "diagrams", f"ch{ch}")
errors = []


def text_box(t):
    x, y = float(t.get("x")), float(t.get("y"))
    size = float(t.get("font-size"))
    s = "".join(t.itertext())
    w = 0.56 * size * len(s) * (1.08 if t.get("font-weight") == "bold" else 1)
    anchor = t.get("text-anchor", "start")
    x0 = x - w / 2 if anchor == "middle" else (x - w if anchor == "end" else x)
    return (x0, y - size * 0.5, x0 + w, y + size * 0.5, s)


def polygon_pts(el):
    return [tuple(map(float, p.split(","))) for p in el.get("points").split()]


def geometry_ch01(name, root):
    """Scale checks for the to-scale figures of chapter 1."""
    polys = [polygon_pts(p) for p in root.iter(NS + "polygon")]
    if "triangle-20-21-29" in name:
        tri = [p for p in polys if len(p) == 3][0]
        sides = sorted(math.dist(tri[i], tri[(i + 1) % 3]) for i in range(3))
        k = sides[0] / 20
        ok = all(abs(s / k - v) < 0.01 for s, v in zip(sides, (20, 21, 29)))
        print(f"    sides proportional to 20:21:29 -> {ok}")
        return ok
    if "triangle-3-4-5" in name:
        tri = [p for p in polys if len(p) == 3][0]
        sides = sorted(math.dist(tri[i], tri[(i + 1) % 3]) for i in range(3))
        k = sides[0] / 3
        ok = all(abs(s / k - v) < 0.01 for s, v in zip(sides, (3, 4, 5)))
        quads = [p for p in polys if len(p) == 4]
        sq_ok = all(abs(math.dist(q[0], q[1]) - math.dist(q[1], q[2])) < 0.01 for q in quads)
        print(f"    triangle 3:4:5 -> {ok}; squares have equal sides -> {sq_ok}")
        return ok and sq_ok
    if "sqrt300" in name:
        ticks = {t.text: float(t.get("x")) for t in root.iter(NS + "text") if t.text in ("16", "17", "18", "19")}
        unit = ticks["18"] - ticks["17"]
        dot = [c for c in root.iter(NS + "circle")][0]
        pos = 17 + (float(dot.get("cx")) - ticks["17"]) / unit
        ok = abs(pos - math.sqrt(300)) < 0.005
        print(f"    marked point at {pos:.4f}, sqrt(300) = {math.sqrt(300):.4f} -> {ok}")
        return ok
    return True


def geometry_ch02(name, root):
    """Data checks for the chart and the log scale of chapter 2."""
    if "savings-growth" in name:
        rects = [r for r in root.iter(NS + "rect") if r.get("stroke-width") == "1.5" and float(r.get("width")) < 30]
        hs = [float(r.get("height")) for r in rects]
        a, b = hs[0::2], hs[1::2]                      # bars drawn A, B for each day
        unit = a[0] / 100
        close = lambda h, v: abs(h / unit - v) <= max(1, 0.01 * v)
        ok = all(close(h, 100 * d) for d, h in zip(range(1, 11), a)) and \
             all(close(h, 2 ** d) for d, h in zip(range(1, 11), b))
        print(f"    bar heights match 100n and 2^n -> {ok}")
        return ok
    if "powers-of-ten" in name:
        ticks = {}
        for t in root.iter(NS + "text"):
            s = "".join(t.itertext())
            if s.startswith("10") and len(s) <= 4:
                ticks[s] = float(t.get("x"))
        unit = ticks["10¹"] - ticks["10⁰"]
        dots = [float(c.get("cx")) for c in root.iter(NS + "circle")]
        vals = [5e-3, 1.5, 73, 8849, 1.27e7, 3.84e8, 1.5e11]
        ok = all(abs((x - ticks["10⁰"]) / unit - math.log10(v)) < 0.01 for x, v in zip(dots, vals))
        print(f"    markers at log10 positions -> {ok}")
        return ok
    return True


for name in sorted(os.listdir(folder)):
    if not name.endswith(".svg"):
        continue
    root = ET.parse(os.path.join(folder, name)).getroot()
    W, H = float(root.get("width")), float(root.get("height"))
    print(name)
    bg = root.find(NS + "rect")
    if bg is None or bg.get("fill") != "#ffffff" or float(bg.get("width")) != W:
        errors.append(f"{name}: no full white background")
    if root.find(NS + "title") is None:
        errors.append(f"{name}: no <title>")
    boxes = []
    for t in root.iter(NS + "text"):
        size = float(t.get("font-size"))
        if size < 14:
            errors.append(f"{name}: font-size {size} < 14 for '{''.join(t.itertext())}'")
        if t.get("transform"):          # rotated axis titles: checked by eye in the render
            continue
        b = text_box(t)
        if b[0] < 0 or b[1] < 0 or b[2] > W or b[3] > H:
            errors.append(f"{name}: text '{b[4]}' outside canvas {tuple(round(v) for v in b[:4])}")
        boxes.append(b)
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                errors.append(f"{name}: labels overlap '{a[4]}' and '{b[4]}'")
    geo = {"01": geometry_ch01, "02": geometry_ch02}.get(ch)
    if geo and not geo(name, root):
        errors.append(f"{name}: geometry check failed")

if errors:
    print("ERRORS:")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print("All SVG checks passed.")
