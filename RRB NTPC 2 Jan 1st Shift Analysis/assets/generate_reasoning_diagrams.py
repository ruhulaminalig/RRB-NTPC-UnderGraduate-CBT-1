#!/usr/bin/env python3
"""Original schematic diagrams (SVG) for the reasoning question types
in ../06-REASONING-MCQs-SOLUTIONS.md that genuinely need a picture:
circular seating (R1), blood-relation tree (R8), direction walk (R17),
row ranking (R20).

Hand-coded geometry, labelled "(schematic)" — generic redrawn-with-
your-own-data teaching figures, not the questions' full data sets.
Run:  python3 generate_reasoning_diagrams.py  -> writes diagrams/r*.svg
"""

import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "diagrams")

W = 920
C_BG = "#fdfcf7"
C_TITLE = "#54451f"
C_TEXT = "#3a3325"
C_BLUE = "#1d4e7e"
C_RED = "#c0392b"
FONT = "DejaVu Sans, Verdana, sans-serif"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Svg:
    def __init__(self, h, title):
        self.h = h
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" '
            f'viewBox="0 0 {W} {h}" font-family="{FONT}">',
            f'<rect x="0" y="0" width="{W}" height="{h}" fill="{C_BG}"/>',
            f'<text x="26" y="24" font-size="16.5" font-weight="bold" '
            f'fill="{C_TITLE}">{esc(title)}</text>',
        ]

    def text(self, x, y, s, size=14, bold=False, anchor="middle", fill=C_TEXT):
        w = ' font-weight="bold"' if bold else ""
        self.parts.append(
            f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{w} fill="{fill}" '
            f'text-anchor="{anchor}">{esc(s)}</text>')

    def line(self, x1, y1, x2, y2, stroke=C_TEXT, sw=1.8, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" '
            f'stroke="{stroke}" stroke-width="{sw}"{d} stroke-linecap="round"/>')

    def poly(self, pts, stroke=C_TEXT, sw=2.0, fill="none", dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        p = " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
        self.parts.append(
            f'<polyline points="{p}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}"{d} stroke-linejoin="round"/>')

    def circle(self, cx, cy, r, fill, stroke="none", sw=1.6):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke != "none" else ""
        self.parts.append(
            f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r}" fill="{fill}"{st}/>')

    def rect(self, x, y, w, h, fill, stroke=C_TEXT, sw=1.8, rx=8, rotate=None):
        tr = f' transform="rotate({rotate} {x + w/2:.0f} {y + h/2:.0f})"' if rotate else ""
        self.parts.append(
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" '
            f'rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{tr}/>')

    def rot_text(self, x, y, s, angle, size=14, bold=False, fill=C_TEXT):
        w = ' font-weight="bold"' if bold else ""
        self.parts.append(
            f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{w} fill="{fill}" '
            f'text-anchor="middle" transform="rotate({angle} {x:.0f} {y:.0f})"'
            f'>{esc(s)}</text>')

    def arrow(self, x1, y1, x2, y2, color=C_TEXT, sw=2.0):
        self.line(x1, y1, x2, y2, color, sw)
        vx, vy = x2 - x1, y2 - y1
        n = max((vx * vx + vy * vy) ** 0.5, 1e-6)
        ux, uy = vx / n, vy / n
        px, py = -uy, ux
        b1 = (x2 - 11 * ux + 5 * px, y2 - 11 * uy + 5 * py)
        b2 = (x2 - 11 * ux - 5 * px, y2 - 11 * uy - 5 * py)
        self.parts.append(
            f'<path d="M{x2:.0f},{y2:.0f}L{b1[0]:.0f},{b1[1]:.0f}'
            f'L{b2[0]:.0f},{b2[1]:.0f}Z" fill="{color}"/>')

    def save(self, fname):
        self.parts.append("</svg>")
        with open(os.path.join(OUT, fname), "w", encoding="utf-8") as fh:
            fh.write("\n".join(self.parts))
        print("wrote", fname)


def r1_seating():
    s = Svg(580, "Circular seating — everyone faces the centre (schematic)")
    cx, cy, R = 460, 310, 195
    s.circle(cx, cy, R, "none", C_TEXT, 1.6)
    s.circle(cx, cy, 5, C_RED)
    s.text(cx, cy + 26, "centre", 13, fill=C_RED)
    for i in range(8):
        a = math.radians(-90 + i * 45)
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        s.rect(x - 27, y - 20, 54, 40, "#f4eedd", C_TEXT, 1.8, rx=9,
               rotate=i * 45)
        s.rot_text(x, y + 5, str(i + 1), i * 45, 15, bold=True)
        # inward facing arrow
        ix, iy = cx + (R - 34) * math.cos(a), cy + (R - 34) * math.sin(a)
        tx, ty = cx + (R - 58) * math.cos(a), cy + (R - 58) * math.sin(a)
        s.arrow(ix, iy, tx, ty, C_BLUE, 1.8)
    # anticlockwise cue arc (dashed, top)
    pts = [(cx + 248 * math.cos(math.radians(t)),
            cy + 248 * math.sin(math.radians(t))) for t in range(-30, -161, -10)]
    s.poly(pts, C_RED, 2.2, dash="7 6")
    # arrowhead at end of arc (tangent, anticlockwise = decreasing angle in
    # maths coords; on screen anticlockwise is up-left at top... tangent dir
    # for decreasing t at t=-30deg:)
    s.arrow(pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1], C_RED, 2.2)
    s.text(cx, cy - R - 74, "right hand side = anticlockwise (facing centre)",
           15, bold=True, fill=C_RED)
    s.text(W / 2, 548, "Redraw with the question's names — seats 1-8 here are placeholders.",
           14)
    s.save("r1-seating.svg")


def r8_family():
    s = Svg(540, "Blood-relation tree — generations top-down (schematic)")
    boxes = {
        "D": (360, 80, "D", "grandfather"),
        "C": (360, 215, "C", "mother"),
        "A": (245, 350, "A", "brother"),
        "B": (505, 350, "B", "you"),
    }
    def box(x, y, main, sub, hl=False):
        s.rect(x, y, 200, 62, "#fbe3ae" if hl else "#f4eedd",
               C_RED if hl else C_TEXT, 2.4 if hl else 1.8, rx=10)
        s.text(x + 100, y + 28, main, 19, bold=True)
        s.text(x + 100, y + 50, sub, 13)
    box(*boxes["D"], hl=True)
    box(*boxes["C"])
    box(*boxes["A"]); box(*boxes["B"])
    # connectors
    s.line(460, 142, 460, 215, C_RED, 2.2)
    s.line(410, 277, 345, 350, C_TEXT, 2.0)
    s.line(510, 277, 575, 350, C_RED, 2.2)
    s.line(345, 381, 505, 381, C_TEXT, 1.8, dash="6 5")
    s.text(W / 2, 480, "Read up the tree from B: B -> C (mother) -> D = mother's father",
           15, bold=True, fill=C_BLUE)
    s.text(W / 2, 506, "D is B's maternal grandfather (nana).", 15, bold=True,
           fill=C_RED)
    s.save("r8-family.svg")


def r17_direction():
    s = Svg(560, "Direction walk — turns and net displacement (schematic)")
    P = [(230, 430), (230, 185), (540, 185), (540, 430)]
    s.poly(P, C_TEXT, 2.6)
    s.circle(*P[0], 6, C_RED)
    s.circle(*P[-1], 6, C_BLUE)
    s.text(230, 462, "start", 15, bold=True, fill=C_RED)
    s.text(540, 462, "finish", 15, bold=True, fill=C_BLUE)
    s.text(168, 310, "10 m north", 15, bold=True)
    s.text(385, 162, "8 m east", 15, bold=True)
    s.text(600, 310, "10 m south", 15, bold=True)
    # right-turn cues (small L arrows at corners)
    s.arrow(206, 215, 232, 190, C_RED, 1.8)
    s.arrow(512, 160, 538, 186, C_RED, 1.8)
    s.text(196, 178, "right turn", 13, fill=C_RED)
    s.text(560, 178, "right turn", 13, fill=C_RED)
    # net displacement dashed
    s.line(230, 430, 540, 430, C_BLUE, 2.2, dash="8 6")
    s.text(385, 455, "8 m due East of start", 15, bold=True, fill=C_BLUE)
    # compass
    ccx, ccy, cr = 770, 140, 62
    s.circle(ccx, ccy, cr, "#f4eedd", C_TEXT, 1.8)
    s.arrow(ccx, ccy + 12, ccx, ccy - 40, C_RED, 2.4)
    s.text(ccx, ccy - 46, "N", 17, bold=True, fill=C_RED)
    s.text(ccx, ccy + cr + 20, "S", 14, bold=True)
    s.text(ccx + cr + 16, ccy + 5, "E", 15, bold=True)
    s.text(ccx - cr - 16, ccy + 5, "W", 15, bold=True)
    s.text(W / 2, 530, "Facing north, a right turn faces east; two right turns face south.",
           14)
    s.save("r17-direction.svg")


def r20_row():
    s = Svg(500, "Row ranking — count a person from both ends (schematic)")
    n_left, n_right = 6, 11          # others on each side (7th left, 12th right)
    total = n_left + 1 + n_right     # 18
    cw, gap, x0, y0 = 38, 6, 96, 210
    s.text(x0, y0 - 68, "7th from left", 15, bold=True)
    s.text(x0 + (total - 1) * (cw + gap) + cw, y0 - 68, "12th from right",
           15, bold=True, anchor="end")
    # top bracket: left end -> highlighted person
    hx = x0 + n_left * (cw + gap)
    s.line(x0, y0 - 40, hx + cw, y0 - 40, C_BLUE, 2.0)
    s.line(x0, y0 - 40, x0, y0 - 24, C_BLUE, 2.0)
    s.line(hx + cw, y0 - 40, hx + cw, y0 - 24, C_BLUE, 2.0)
    # bottom bracket: highlighted person -> right end
    s.line(hx, y0 + 80, x0 + total * (cw + gap) - gap, y0 + 80, C_RED, 2.0)
    s.line(hx, y0 + 80, hx, y0 + 64, C_RED, 2.0)
    s.line(x0 + total * (cw + gap) - gap, y0 + 80,
           x0 + total * (cw + gap) - gap, y0 + 64, C_RED, 2.0)
    for i in range(total):
        x = x0 + i * (cw + gap)
        if i == n_left:
            s.rect(x, y0, cw, 56, "#fbe3ae", C_RED, 2.4, rx=8)
            s.text(x + cw / 2, y0 + 34, "Meera", 12, bold=True, fill=C_RED)
        else:
            s.rect(x, y0, cw, 56, "#f4eedd", C_TEXT, 1.6, rx=8)
    s.text(W / 2, 360, "Total = 7 (from left) + 12 (from right) − 1 = 18", 18,
           bold=True, fill=C_BLUE)
    s.text(W / 2, 392, "Minus 1 because Meera is counted in both positions.",
           14)
    s.save("r20-row.svg")


def main():
    os.makedirs(OUT, exist_ok=True)
    r1_seating(); r8_family(); r17_direction(); r20_row()
    print("done")


if __name__ == "__main__":
    main()
