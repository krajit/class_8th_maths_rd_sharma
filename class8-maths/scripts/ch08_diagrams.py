"""Generate all SVG diagrams for Chapter 8 (Percentages and Their Uses).

Run from class8-maths:  python scripts/ch08_diagrams.py
Output: diagrams/ch08/ch08_figXX_<name>.svg  (checked by scripts/check_svgs.py 08), numbered in order of appearance.
Bar lengths and heights are computed from the chapter's numbers; key numbers are asserted.
"""
import os
import sys
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(__file__))
from ch01_diagrams import INK, FONT, text, line  # shared drawing helpers
from ch06_diagrams import rect, brace_h, cell_grid, ORANGE, GREY, BLUE, C1, C2, C3

OUT = os.path.join(os.path.dirname(__file__), "..", "diagrams", "ch08")
os.makedirs(OUT, exist_ok=True)
GREEN = "#3f6b2a"


def svg(name, w, h, body, title):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(w)}" height="{int(h)}" '
           f'viewBox="0 0 {int(w)} {int(h)}" font-family="{FONT}">\n<title>{title}</title>\n'
           f'<rect x="0" y="0" width="{int(w)}" height="{int(h)}" fill="#ffffff"/>\n{body}</svg>\n')
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", name)


def arrow(x1, y1, x2, y2, color=INK):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 12 * math.cos(a) + 6 * math.sin(a), y2 - 12 * math.sin(a) - 6 * math.cos(a))
    p2 = (x2 - 12 * math.cos(a) - 6 * math.sin(a), y2 - 12 * math.sin(a) + 6 * math.cos(a))
    return (line(x1, y1, x2, y2, 2, color) +
            f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>\n')


def inr(v):
    """Indian-style grouping for whole rupees, two decimals when needed."""
    v = Fr(v)
    whole = int(v)
    frac = v - whole
    s = str(whole)
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ",".join(parts + [tail])
    if frac:
        s += f".{int(round(float(frac) * 100)):02d}"
    return "₹" + s


# ---------------------------------------------------------------- fig01 hundred grid
def fig01():
    s, x0, y0, k = 28, 60, 40, 37
    b = cell_grid(x0, y0, 10, 10, s, "#ffffff", BLUE)
    for i in range(k):
        r, c = divmod(i, 10)
        b += rect(x0 + c * s, y0 + r * s, s, s, fill=C2, sw=1, color=ORANGE)
    tx = x0 + 10 * s + 40
    notes = [("100 small squares make 1 whole.", INK, "normal"), ("37 are shaded.", ORANGE, "bold"),
             ("37 out of 100 = 37/100", INK, "normal"), ("= 0.37 = 37%", BLUE, "bold"), ("Unshaded: 63%", INK, "normal")]
    for i, (t, c, wgt) in enumerate(notes):
        b += text(tx, y0 + 50 + i * 34, t, 16, "start", wgt, c)
    svg("ch08_fig01_hundred-grid.svg", tx + 290, y0 + 10 * s + 30, b,
        "A 10 by 10 grid with 37 of the 100 squares shaded: 37 out of 100 = 37/100 = 0.37 = 37%")


# ---------------------------------------------------------------- fig02 fraction / percent line
def fig02():
    L, x0, y0 = 640, 140, 110
    b = line(x0, y0, x0 + L, y0, 2.5, INK)
    b += text(x0 - 34, y0 - 22, "fraction", 15, "end", "bold", BLUE)
    b += text(x0 - 34, y0 + 34, "percent", 15, "end", "bold", ORANGE)
    labels_f = ["0", "1/8", "1/4", "3/8", "1/2", "5/8", "3/4", "7/8", "1"]
    for k in range(9):
        X = x0 + L * k / 8
        pc = Fr(100 * k, 8)
        b += line(X, y0 - 10, X, y0 + 10, 2, INK)
        b += text(X, y0 - 22, labels_f[k], 16, "middle", "bold", BLUE)
        ps = f"{float(pc):g}%"
        b += text(X, y0 + 34, ps, 15, "middle", "bold", ORANGE)
    b += text(x0 + L / 2, y0 + 80, "To change a fraction to a percent, multiply by 100: 3/8 × 100 = 37.5%", 15, "middle",
              "normal")
    b = text(x0 + L / 2, 32, "Fractions and percents on one line", 16, "middle", "bold") + b
    svg("ch08_fig02_fraction-percent-line.svg", x0 + L + 60, y0 + 105, b,
        "A number line from 0 to 1 marked in eighths: 1/8 = 12.5%, 1/4 = 25%, 3/8 = 37.5%, 1/2 = 50%, 5/8 = 62.5%, "
        "3/4 = 75%, 7/8 = 87.5%, 1 = 100%")


# ---------------------------------------------------------------- fig03 percent building blocks
def fig03():
    total, u, x0, y0 = 640, 0.95, 60, 70        # px per rupee-unit
    W = total * u
    blk = W / 10
    b = brace_h(x0, x0 + W, y0 - 14, "100% = 640")
    for i in range(10):
        shade = i < 3
        b += rect(x0 + i * blk, y0, blk, 46, fill=C1 if shade else "#ffffff", sw=1.5, color=BLUE)
        if i != 3:
            b += text(x0 + i * blk + blk / 2, y0 + 29, "64", 15, "middle", "bold", BLUE if shade else GREY)
    b += rect(x0 + 3 * blk, y0, blk / 2, 46, fill=C2, sw=1.5, color=ORANGE)
    b += text(x0 + 3.25 * blk, y0 + 29, "32", 15, "middle", "bold", ORANGE)
    b += brace_h(x0, x0 + 3 * blk, y0 + 70, "30% = 3 × 64 = 192", above=False, color=BLUE)
    b += text(x0 + 3.25 * blk, y0 + 120, "5% = 32", 15, "middle", "bold", ORANGE)
    b += text(x0 + W / 2, y0 + 160, "35% of 640 = 192 + 32 = 224", 17, "middle", "bold")
    assert Fr(10, 100) * 640 == 64 and 3 * 64 + 32 == 224 == Fr(35, 100) * 640
    svg("ch08_fig03_percent-blocks.svg", x0 + W + 50, y0 + 185, b,
        "A bar for 640 split into ten blocks of 64 (10% each). Three blocks (30% = 192) and half a block (5% = 32) "
        "are shaded: 35% of 640 = 224")


# ---------------------------------------------------------------- fig04 journey bar
def fig04():
    W, x0, y0 = 600, 70, 70
    p = Fr(45, 100)
    b = rect(x0, y0, W * p, 46, fill=C1, sw=2, color=BLUE) + rect(x0 + W * p, y0, W * (1 - p), 46, fill="#ffffff", sw=2, color=GREY)
    b += text(x0 + W * p / 2, y0 + 29, "279 km", 16, "middle", "bold", BLUE)
    b += text(x0 + W * p + W * (1 - p) / 2, y0 + 29, "? km", 16, "middle", "bold", GREY)
    b += text(x0, y0 - 14, "start", 15, "middle", "bold")
    b += text(x0 + W, y0 - 14, "end", 15, "middle", "bold")
    for frac, lab in ((0, "0%"), (p, "45%"), (1, "100%")):
        X = x0 + W * frac
        b += line(X, y0 + 46, X, y0 + 60, 2, INK) + text(X, y0 + 80, lab, 15, "middle", "bold")
    b += text(x0 + W / 2, y0 + 120, "45% of the journey is 279 km. What is 100%? What is the remaining 55%?", 15, "middle",
              "normal")
    assert 279 * Fr(100, 45) == 620
    svg("ch08_fig04_journey-bar.svg", x0 + W + 60, y0 + 140, b,
        "Bar model of a train journey: the first 45% (shaded) is 279 km; the remaining 55% is unknown")


# ---------------------------------------------------------------- fig05 price chain
def fig05():
    stages = [("Factory", "makes it for", 1350), ("Dealer", "buys at", 1500), ("Shop", "buys at", 1700),
              ("Customer", "pays", 2040)]
    bw, bh, gap, x0, y0 = 150, 74, 60, 30, 60
    b = ""
    for i, (who, verb, price) in enumerate(stages):
        x = x0 + i * (bw + gap)
        b += rect(x, y0, bw, bh, fill=C1 if i < 3 else C3, sw=2, color=BLUE if i < 3 else GREEN)
        b += text(x + bw / 2, y0 + 26, who, 16, "middle", "bold", BLUE if i < 3 else GREEN)
        b += text(x + bw / 2, y0 + 52, f"{verb} {inr(price)}", 15, "middle", "normal")
        if i < 3:
            b += arrow(x + bw + 6, y0 + bh / 2, x + bw + gap - 6, y0 + bh / 2)
    sx = x0 + 2 * (bw + gap)
    b += text(sx + bw / 2, y0 + bh + 32, "Marked price ₹2,400", 15, "middle", "bold", ORANGE)
    b += text(sx + bw / 2, y0 + bh + 56, "15% discount", 15, "middle", "normal", ORANGE)
    b += text(x0, y0 + bh + 104, "For the shop: CP = ₹1,700, MP = ₹2,400, SP = ₹2,040, profit = ₹340 (20% of CP)", 15,
              "start", "bold")
    assert 2400 * Fr(85, 100) == 2040 and 2040 - 1700 == 340 and Fr(340, 1700) * 100 == 20
    svg("ch08_fig05_price-chain.svg", x0 + 4 * bw + 3 * gap + 30, y0 + bh + 130, b,
        "Price chain of a mixer-grinder: factory makes it for 1,350 rupees, dealer buys at 1,500, shop buys at 1,700 and "
        "marks it at 2,400; after a 15% discount the customer pays 2,040. Shop's profit is 340 rupees, 20% of cost price")


# ---------------------------------------------------------------- fig06 GST bill
def fig06():
    x0, y0, W = 60, 40, 480
    rows = [("Mixer-grinder (marked price)", 2400), ("Less: discount 15%", -360), ("Price after discount", 2040),
            ("Add: GST 18%", Fr("367.2")), ("Total to pay", Fr("2407.2"))]
    H = 110 + 36 * len(rows)
    b = rect(x0, y0, W, H, fill="#fffdf6", sw=2, color=INK)
    b += text(x0 + W / 2, y0 + 34, "SHARMA ELECTRICALS", 18, "middle", "bold", BLUE)
    b += text(x0 + W / 2, y0 + 58, "Bill", 15, "middle", "normal")
    b += line(x0 + 16, y0 + 72, x0 + W - 16, y0 + 72, 1.5, INK)
    for i, (lab, v) in enumerate(rows):
        y = y0 + 102 + i * 36
        bold = i in (2, 4)
        b += text(x0 + 24, y, lab, 16, "start", "bold" if bold else "normal")
        sign = "− " if v < 0 else ""
        b += text(x0 + W - 24, y, sign + inr(abs(v)), 16, "end", "bold" if bold else "normal", ORANGE if i == 4 else INK)
        if i in (1, 3):
            b += line(x0 + W - 170, y + 12, x0 + W - 16, y + 12, 1, GREY)
    assert 2400 - 360 == 2040 and Fr(18, 100) * 2040 == Fr("367.2") and 2040 + Fr("367.2") == Fr("2407.2")
    svg("ch08_fig06_gst-bill.svg", x0 + W + 60, y0 + H + 30, b,
        "A shop bill: mixer-grinder marked price 2,400 rupees, less 15% discount 360, price after discount 2,040, add 18% "
        "GST 367.20, total to pay 2,407.20 rupees")


# ---------------------------------------------------------------- fig07 SI vs CI bars
def fig07():
    P, r = 10000, Fr(10, 100)
    si = [P * (1 + r * t) for t in range(1, 6)]
    ci = [P * (1 + r) ** t for t in range(1, 6)]
    x0, base, hscale, bw = 110, 380, Fr(300, 17000), 34
    b = line(x0, base, x0 + 5 * 110 + 20, base, 2, INK) + line(x0, base, x0, base - 320, 2, INK)
    for v in (0, 5000, 10000, 15000):
        y = base - v * hscale
        b += line(x0 - 6, y, x0, y, 2, INK) + text(x0 - 10, y + 5, inr(v), 14, "end", "normal")
        if v:
            b += line(x0, y, x0 + 570, y, 0.8, GREY, 'stroke-dasharray="3 4"')
    for t in range(5):
        cx = x0 + 30 + t * 110
        h1, h2 = si[t] * hscale, ci[t] * hscale
        b += rect(cx, base - h1, bw, h1, fill=C1, sw=1.5, color=BLUE)
        b += rect(cx + bw + 4, base - h2, bw, h2, fill=C2, sw=1.5, color=ORANGE)
        b += text(cx + bw + 2, base + 24, f"Year {t + 1}", 15, "middle", "bold")
    b += text(x0 + 30 + 4 * 110 + bw / 2, base - si[4] * hscale - 8, "15,000", 14, "middle", "bold", BLUE)
    b += text(x0 + 30 + 4 * 110 + bw * 1.5 + 4, base - ci[4] * hscale - 26, "16,105.10", 14, "middle", "bold", ORANGE)
    lx = x0 + 20
    b += rect(lx, 26, 18, 18, fill=C1, sw=1.5, color=BLUE) + text(lx + 26, 41, "simple interest: amount", 15, "start")
    b += rect(lx + 250, 26, 18, 18, fill=C2, sw=1.5, color=ORANGE) + text(lx + 276, 41, "compound interest: amount", 15, "start")
    assert si[-1] == 15000 and ci[-1] == Fr("16105.1")
    svg("ch08_fig07_si-vs-ci.svg", x0 + 610, base + 50, b,
        "Bar chart of the amount on 10,000 rupees at 10% a year for years 1 to 5. Simple interest: 11,000, 12,000, 13,000, "
        "14,000, 15,000. Compound interest: 11,000, 12,100, 13,310, 14,641, 16,105.10")


# ---------------------------------------------------------------- fig08 depreciation
def fig08():
    vals = [80000 * Fr(85, 100) ** t for t in range(4)]
    x0, base, hs, bw = 110, 330, Fr(260, 80000), 70
    b = line(x0, base, x0 + 4 * 120 + 20, base, 2, INK)
    for t, v in enumerate(vals):
        cx = x0 + 30 + t * 120
        h = v * hs
        b += rect(cx, base - h, bw, h, fill=C1 if t == 0 else C2, sw=1.5, color=BLUE if t == 0 else ORANGE)
        b += text(cx + bw / 2, base - h - 10, inr(v), 15, "middle", "bold")
        b += text(cx + bw / 2, base + 24, "new" if t == 0 else f"after {t} yr", 15, "middle", "bold")
        if t:
            b += text(cx - 25, base - h - 34, "× 0.85", 14, "middle", "normal", ORANGE)
    assert vals == [80000, 68000, 57800, 49130]
    svg("ch08_fig08_depreciation.svg", x0 + 4 * 120 + 60, base + 45, b,
        "Bar chart of a scooter's value falling by 15% each year: 80,000 rupees new, 68,000 after 1 year, 57,800 after "
        "2 years, 49,130 after 3 years")


# ---------------------------------------------------------------- fig09 successive discounts
def fig09():
    u, x0 = Fr(2, 5), 210            # px per rupee
    rows = [("Price", 1600, C1, BLUE), ("After 25% off", 1200, C2, ORANGE), ("Then 10% off", 1080, C2, ORANGE),
            ("One 35% off", 1040, C3, GREEN)]
    b = ""
    for i, (lab, v, fill, col) in enumerate(rows):
        y = 40 + i * 62 + (16 if i == 3 else 0)
        b += text(x0 - 14, y + 28, lab, 16, "end", "bold", col)
        b += rect(x0, y, v * u, 42, fill=fill, sw=2, color=col)
        b += text(x0 + v * u + 12, y + 28, inr(v), 16, "start", "bold", col)
    b += line(20, 40 + 3 * 62 + 2, x0 + 1600 * u + 120, 40 + 3 * 62 + 2, 1, GREY, 'stroke-dasharray="5 4"')
    assert 1600 * Fr(3, 4) == 1200 and 1200 * Fr(9, 10) == 1080 and 1600 * Fr(65, 100) == 1040
    svg("ch08_fig09_successive-discounts.svg", x0 + 1600 * u + 130, 330, b,
        "Bars comparing discounts on a 1,600 rupee item: 25% off gives 1,200, then 10% off gives 1,080; a single 35% off "
        "gives 1,040")


if __name__ == "__main__":
    for f in (fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08, fig09):
        f()
