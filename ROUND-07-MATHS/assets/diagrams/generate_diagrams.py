#!/usr/bin/env python3
"""Generate the Round 7 seat-diagram SVGs (master map + per-question ladders).

Visual grammar is identical on every diagram so the deduction pattern transfers:
- four boxes = the four seats of a proportion (two couplets: seats 1-2, seats 3-4)
- small circled number = quantity number (third/fourth/mean count quantities)
- gold dashed double-ring = hinge quantity (same quantity in both middle seats)
- rose fill = sought term
Run: python3 generate_diagrams.py  (writes .svg files next to this script)
"""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
INK = "#1F3552"
MUT = "#5A6B82"
FILLS = {
    "n": ("#EAF0F8", "#33507A"),   # given, normal
    "h": ("#FFE08A", "#9A6B00"),   # hinge (given hinge)
    "s": ("#FFD9D9", "#A33B3B"),   # sought
    "hs": ("#FFE08A", "#9A6B00"),  # sought AND hinge (mean)
}
BADGE_FILL = {"n": "#33507A", "h": "#9A6B00", "s": "#A33B3B", "hs": "#9A6B00"}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size=15, fill=INK, anchor="middle", weight="normal", style=""):
    return (f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" {style}>{esc(s)}</text>')


def box(x, y, w, h, kind, badge, label, tag=None):
    fill, stroke = FILLS[kind]
    p = []
    if kind in ("h", "hs"):
        p.append(f'<rect x="{x-7}" y="{y-7}" width="{w+14}" height="{h+14}" rx="16" '
                 f'fill="none" stroke="#9A6B00" stroke-width="2.5" stroke-dasharray="7 4"/>')
    p.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" '
             f'stroke="{stroke}" stroke-width="2.5"/>')
    p.append(text(x + w / 2, y + h / 2 + 7, label, size=21, weight="bold"))
    if badge is not None:
        p.append(f'<circle cx="{x+3}" cy="{y+3}" r="13" fill="{BADGE_FILL[kind]}"/>')
        p.append(text(x + 3, y + 7, str(badge), size=13, fill="#FFFFFF", weight="bold"))
    if tag:
        p.append(text(x + w / 2, y - 13, tag, size=13, fill="#A33B3B" if kind == "s" else "#9A6B00", weight="bold"))
    return "".join(p)


def seat_row(x0, y, seats, bw=112, bh=58, gap=16, dbl=46):
    """seats: list of 4 dicts {label, badge, kind, tag}. Returns (svg, xs list, width)."""
    out, xs, x = [], [], x0
    for i, s in enumerate(seats):
        if i == 2:
            out.append(text(x + dbl / 2, y + bh / 2 + 8, "::", size=24, weight="bold", fill=MUT))
            x += dbl
        xs.append(x)
        out.append(box(x, y, bw, bh, s.get("kind", "n"), s.get("badge"), s["label"], s.get("tag")))
        x += bw
        if i < 3:
            x += gap
    return "".join(out), xs, (4 * bw + 3 * gap + dbl)


def brackets(xs, yb, bw, labels=("couplet 1", "couplet 2")):
    """couplet brackets under seats (1,2) and (3,4); yb = bottom of boxes."""
    out = []
    for (i, j), lab in zip([(0, 1), (2, 3)], labels):
        x1, x2 = xs[i], xs[j] + bw
        y = yb + 20
        out.append(f'<path d="M {x1} {y-7} L {x1} {y} L {x2} {y} L {x2} {y-7}" fill="none" stroke="{MUT}" stroke-width="2"/>')
        out.append(text((x1 + x2) / 2, y + 21, lab, size=13, fill=MUT))
    return "".join(out)


def doc(w, h, inner):
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'font-family="Verdana, Arial, sans-serif">{inner}</svg>\n')


def save(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)
    print("wrote", name)


def est(s, size, bold=False):
    """Rough rendered width in px (Verdana ~0.60em avg, bold ~+6%)."""
    return len(s) * size * 0.62 * (1.07 if bold else 1.0)


def standard(name, title, seats, notes, bw=112):
    """One-ladder diagram: title, one seat row, couplet brackets, annotation lines."""
    row_w = 4 * bw + 3 * 16 + 46
    W = int(max(800, row_w + 90, est(title, 21, True) + 70,
            max((est(n, 15, n.startswith(("HINGE", "NO HINGE"))) for n in notes), default=0) + 70))
    x0 = (W - row_w) / 2
    y = 86
    row, xs, _ = seat_row(x0, y, seats, bw=bw)
    parts = [text(W / 2, 40, title, size=21, weight="bold"),
             text(W / 2, 66, "a proportion = two equal couplets = four seats", size=14, fill=MUT),
             row, brackets(xs, y + 58, bw)]
    yy = y + 58 + 62
    for note in notes:
        wgt = "bold" if note.startswith("HINGE") or note.startswith("NO HINGE") else "normal"
        col = "#9A6B00" if note.startswith("HINGE") else INK
        parts.append(text(W / 2, yy, note, size=15, fill=col, weight=wgt))
        yy += 24
    H = yy + 10
    save(name, doc(W, H, "".join(parts)))


def S(label, badge=None, kind="n", tag=None):
    return {"label": label, "badge": badge, "kind": kind, "tag": tag}


# ---------------------------------------------------------------- master map
def master():
    bw, bh, gap, dbl = 132, 60, 18, 52
    _lines = [
        "THE SEAT MAP — every proportion has 4 seats (2 couplets)",
        "3 quantities named → quantity 2 sits in BOTH middle seats: consequent of couplet 1 + antecedent of couplet 2 = the HINGE",
        "4 quantities named → every quantity fills exactly one seat — NO hinge, nothing repeats",
        "Third / fourth count QUANTITIES → the sought term sits LAST.  Mean / between → the sought term sits MIDDLE — and repeats.",
    ]
    W = int(max(940, max(est(s, 16, True) for s in _lines[1:]) + 170, est(_lines[0], 22, True) + 80))
    row_w = 4 * bw + 3 * gap + dbl
    x0 = (W - row_w) / 2
    p = [text(W / 2, 42, "THE SEAT MAP — every proportion has 4 seats (2 couplets)", size=22, weight="bold")]
    # Row A: three quantities, middle repeats
    yA = 104
    seatsA = [S("a", 1), S("b", 2, "h"), S("b", 2, "h"), S("c", 3, "s")]
    rowA, xsA, _ = seat_row(x0, yA, seatsA, bw=bw, bh=bh, gap=gap, dbl=dbl)
    p.append(rowA)
    for xi, lab in [(xsA[0], "extreme"), (xsA[1], "mean"), (xsA[2], "mean")]:
        p.append(text(xi + bw / 2, yA - 14, lab, size=13, fill=MUT, weight="bold"))
    p.append(text(xsA[3] + bw / 2, yA - 14, "extreme · sought", size=13, fill="#A33B3B", weight="bold"))
    p.append(brackets(xsA, yA + bh, bw))
    p.append(text(W / 2, yA + bh + 78, "3 quantities named → quantity 2 sits in BOTH middle seats: consequent of couplet 1 + antecedent of couplet 2 = the HINGE", size=16, weight="bold", fill="#9A6B00"))
    # Row B: four quantities, no repeat
    yB = 300
    seatsB = [S("a", 1), S("b", 2), S("c", 3), S("d", 4, "s")]
    rowB, xsB, _ = seat_row(x0, yB, seatsB, bw=bw, bh=bh, gap=gap, dbl=dbl)
    p.append(rowB)
    for xi, lab in [(xsB[0], "extreme"), (xsB[1], "mean"), (xsB[2], "mean")]:
        p.append(text(xi + bw / 2, yB - 14, lab, size=13, fill=MUT, weight="bold"))
    p.append(text(xsB[3] + bw / 2, yB - 14, "extreme · sought", size=13, fill="#A33B3B", weight="bold"))
    p.append(brackets(xsB, yB + bh, bw))
    p.append(text(W / 2, yB + bh + 78, "4 quantities named → every quantity fills exactly one seat — NO hinge, nothing repeats", size=16, weight="bold"))
    # Law banner
    by = 492
    p.append(f'<rect x="70" y="{by}" width="{W-140}" height="92" rx="16" fill="#EEF4FF" stroke="#33507A" stroke-width="2"/>')
    p.append(text(W / 2, by + 34, "Third / fourth count QUANTITIES → the sought term sits LAST.  Mean / between → the sought term sits MIDDLE — and repeats.", size=16, weight="bold"))
    p.append(text(W / 2, by + 62, "Extremes (outer seats) × Extremes = Means (inner seats) × Means — clear denominators to prove it.", size=15, fill=MUT))
    save("seats-master.svg", doc(W, by + 112, "".join(p)))


# ---------------------------------------------------------------- per question
def q01():
    standard("q01-third.svg", "Q1 · Third proportional to 5 and 10", [
        S("5", 1), S("10", 2, "h"), S("10", 2, "h"), S("x", 3, "s", tag="sought")],
        ["HINGE = 10: consequent of couplet 1 AND antecedent of couplet 2",
         "quantity 3 (x) is last — seats 1-2 of the chain are the givens"])


def q02():
    standard("q02-fourth.svg", "Q2 · Fourth proportional to 5, 15, 25", [
        S("5", 1), S("15", 2), S("25", 3), S("k", 4, "s", tag="sought")],
        ["NO HINGE — 4 quantities fill 4 seats, nothing repeats",
         "multiply the two middle seats (15 × 25), divide by the far first seat (5)"])


def q03():
    W, bw = 800, 112
    row_w = 4 * bw + 3 * 16 + 46
    x0 = (W - row_w) / 2
    p = [text(W / 2, 40, "Q3 · Chained thirds — apply the hinge twice", size=21, weight="bold")]
    r1, xs1, _ = seat_row(x0, 76, [S("4", 1), S("20", 2, "h"), S("20", 2, "h"), S("m", 3, "s", tag="sought")], bw=bw)
    p += [r1, brackets(xs1, 76 + 58, bw),
          text(W / 2, 76 + 58 + 58, "HINGE = 20 → 4m = 20² → m = 100", size=15, weight="bold", fill="#9A6B00")]
    p.append(f'<path d="M {x0+row_w-30} {76+58+66} L {x0+row_w-30} {76+58+92}" fill="none" stroke="{MUT}" stroke-width="2.5"/>'
             f'<path d="M {x0+row_w-38} {76+58+84} L {x0+row_w-30} {76+58+94} L {x0+row_w-22} {76+58+84}" fill="none" stroke="{MUT}" stroke-width="2.5"/>')
    p.append(text(x0 + row_w - 44, 76 + 58 + 82, "m found →", size=13, fill=MUT, anchor="end"))
    y2 = 76 + 58 + 104
    r2, xs2, _ = seat_row(x0, y2, [S("100", 1), S("50", 2, "h"), S("50", 2, "h"), S("n", 3, "s")], bw=bw)
    p += [r2, brackets(xs2, y2 + 58, bw),
          text(W / 2, y2 + 58 + 58, "HINGE = 50 → 100n = 50² → n = 25", size=15, weight="bold", fill="#9A6B00")]
    save("q03-chained.svg", doc(W, y2 + 58 + 78, "".join(p)))


def q04():
    standard("q04-mean-decimals.svg", "Q4 · Mean proportional between 0.16 and 0.49", [
        S("0.16", 1), S("x", 2, "hs"), S("x", 2, "hs"), S("0.49", 3)],
        ["HINGE = x itself: the sought term IS the repeated middle quantity",
         "quantity 2 of 3 — it must sit BETWEEN the givens"])


def q05():
    standard("q05-mean-difference.svg", "Q5 · Mean proportional 30, difference 45", [
        S("a", 1), S("30", 2, "h"), S("30", 2, "h"), S("b", 3)],
        ["HINGE = given 30 in both middle seats → a × b = 30² = 900",
         "extremes a, b are then fixed by differ-by-45: 15 and 60"])


def q06():
    W, bw = 920, 112
    row_w = 4 * bw + 3 * 16 + 46
    x0 = (W - row_w) / 2
    y = 118
    seats = [S("2", 1), S("x", 2, "hs"), S("x", 2, "hs"), S("18", 3)]
    row, xs, _ = seat_row(x0, y, seats, bw=bw)
    p = [text(W / 2, 40, "Q6 · 2, x, 18 in continued proportion", size=21, weight="bold"),
         text(W / 2, 66, "each step multiplies by the SAME factor", size=14, fill=MUT), row,
         brackets(xs, y + 58, bw)]
    # equal-step arrows over the quantity chain (badges 1 -> 2 -> 3)
    for (xa, xb) in [(xs[0] + bw / 2, xs[1] + bw / 2), (xs[2] + bw / 2, xs[3] + bw / 2)]:
        p.append(f'<path d="M {xa+8} {y-26} L {xb-8} {y-26}" fill="none" stroke="{MUT}" stroke-width="2.5"/>'
                 f'<path d="M {xb-18} {y-33} L {xb-7} {y-26} L {xb-18} {y-19}" fill="none" stroke="{MUT}" stroke-width="2.5"/>')
    p.append(text((xs[0] + xs[1]) / 2 + bw / 2, y - 36, "same ×", size=13, fill=MUT, weight="bold"))
    p.append(text((xs[2] + xs[3]) / 2 + bw / 2, y - 36, "same ×", size=13, fill=MUT, weight="bold"))
    p.append(text(W / 2, y + 58 + 62, "HINGE = x (middle quantity): end of couplet 1, start of couplet 2 → x² = 2 × 18", size=15, weight="bold", fill="#9A6B00"))
    save("q06-continued.svg", doc(W, y + 58 + 84, "".join(p)))


def q07():
    standard("q07-mean-algebraic.svg", "Q7 · Mean proportional between (x+y)² and (x−y)²", [
        S("(x+y)²", 1), S("m", 2, "hs"), S("m", 2, "hs"), S("(x−y)²", 3)],
        ["HINGE = m, the repeated middle quantity between the two squares",
         "m² = (x+y)²(x−y)² by the hinge rule"])


def q08():
    standard("q08-subtract-third.svg", "Q8 · Subtract so 8 is the third proportional", [
        S("3−x", 1), S("5−x", 2, "h"), S("5−x", 2, "h"), S("8", 3, "s", tag="named last")],
        ["HINGE = second resulting number (5−x): end of couplet 1, start of couplet 2",
         "8 is quantity 3 — it sits last because quantities 1-2 are the shifted givens"])


def q09():
    standard("q09-shifted.svg", "Q9 · (a+2):(b−2) :: (c+4):(d−4)", [
        S("a+2", 1), S("b−2", 2), S("c+4", 3), S("d−4", 4, "s", tag="sought")],
        ["NO HINGE — four distinct expressions fill four seats (contrast third/mean)",
         "proportion = the two fractions are EQUAL: clear denominators"])


def q21():
    standard("q21-mean-side.svg", "Q21 · Square side = mean proportional of 16 and 25", [
        S("16", 1), S("x", 2, "hs"), S("x", 2, "hs"), S("25", 3)],
        ["HINGE = x, the middle quantity between 16 and 25",
         "x² = 16 × 25 (root each outside: 4 × 5)"])


def q24():
    standard("q24-reverse-third.svg", "Q24 · Third proportional 32, second number 16, find first", [
        S("x", 1, "s", tag="sought"), S("16", 2, "h"), S("16", 2, "h"), S("32", 3)],
        ["HINGE = 16 by CHAIN POSITION — moving the unknown to seat 1 does not move the hinge",
         "32 is quantity 3 (still last); x is quantity 1 (still first)"])


def q26():
    standard("q26-mean-sum.svg", "Q26 · Mean proportional 24, numbers differ by 20", [
        S("a", 1), S("24", 2, "h"), S("24", 2, "h"), S("b", 3)],
        ["HINGE = given 24 in both middle seats → a × b = 24² = 576",
         "ask is the outer SUM a + b (via (a+b)² = (a−b)² + 4ab)"])


def q27():
    standard("q27-subtract49.svg", "Q27 · Subtract from 13, 25 so the proportion ends at 49", [
        S("u = 13−x", 1), S("v = 25−x", 2, "h"), S("v = 25−x", 2, "h"), S("49", 3, "s", tag="named last")],
        ["HINGE must be v: u opens couplet 1 only — if u hinged, 49 would SKIP v",
         "three distinct values (u, v, 49) fill four seats: middle quantity v repeats"],
        bw=132)


def q28():
    W, bw = 860, 104
    row_w = 4 * bw + 3 * 14 + 42
    x0 = 56
    p = [text(W / 2, 40, "Q28 · Third proportional = Fourth proportional", size=21, weight="bold")]
    y1 = 78
    r1, xs1, _ = seat_row(x0, y1, [S("75", 1), S("45", 2, "h"), S("45", 2, "h"), S("t", 3, "s", tag="sought")], bw=bw, gap=14, dbl=42)
    p += [r1, brackets(xs1, y1 + 58, bw),
          text(x0 + row_w / 2, y1 + 58 + 56, "LEFT (third): HINGE = 45 → 75t = 45² → t = 27", size=15, weight="bold", fill="#9A6B00")]
    y2 = y1 + 58 + 86
    r2, xs2, _ = seat_row(x0, y2, [S("10", 1), S("5x", 2), S("6x", 3), S("y", 4, "s", tag="sought")], bw=bw, gap=14, dbl=42)
    p += [r2, brackets(xs2, y2 + 58, bw),
          text(x0 + row_w / 2, y2 + 58 + 56, "RIGHT (fourth): NO HINGE → 10y = 5x × 6x → y = 3x²", size=15, weight="bold")]
    # result pill
    rx, ry = x0 + row_w + 44, y1 + 92
    p.append(f'<rect x="{rx}" y="{ry}" width="218" height="104" rx="16" fill="#EEF4FF" stroke="#33507A" stroke-width="2.5"/>')
    p.append(text(rx + 109, ry + 38, "equate: t = y", size=16, fill=MUT, weight="bold"))
    p.append(text(rx + 109, ry + 68, "27 = 3x² → x = 3", size=20, weight="bold"))
    save("q28-equating.svg", doc(W, y2 + 58 + 80, "".join(p)))


if __name__ == "__main__":
    master()
    q01(); q02(); q03(); q04(); q05(); q06(); q07(); q08(); q09()
    q21(); q24(); q26(); q27(); q28()
    print("done:", len([f for f in os.listdir(OUT) if f.endswith(".svg")]), "svgs")
