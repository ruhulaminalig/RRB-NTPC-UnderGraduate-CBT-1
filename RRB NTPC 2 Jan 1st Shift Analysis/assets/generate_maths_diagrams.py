#!/usr/bin/env python3
"""Original schematic diagrams (SVG) for the geometry/mensuration
questions in ../05-MATHS-MCQs-SOLUTIONS.md (M3, M4, M12-M15).

Hand-coded geometry, labelled "(schematic)" — lengths are drawn for
clarity, not to scale (except where the figure IS the 5-12-13 triangle).
Run:  python3 generate_maths_diagrams.py   -> writes diagrams/m*.svg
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
C_ORANGE = "#b35c14"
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

    def ellipse(self, cx, cy, rx, ry, fill, stroke="none", sw=1.6):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke != "none" else ""
        self.parts.append(
            f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" '
            f'fill="{fill}"{st}/>')

    def rect(self, x, y, w, h, fill, stroke=C_TEXT, sw=1.8, rx=0):
        self.parts.append(
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" '
            f'rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def arc(self, cx, cy, r, a1, a2, stroke=C_TEXT, sw=1.6):
        p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
        p2 = (cx + r * math.cos(math.radians(a2)), cy + r * math.sin(math.radians(a2)))
        large = 1 if (a2 - a1) % 360 > 180 else 0
        self.parts.append(
            f'<path d="M{p1[0]:.0f},{p1[1]:.0f} A{r} {r} 0 {large} 1 '
            f'{p2[0]:.0f},{p2[1]:.0f}" fill="none" stroke="{stroke}" '
            f'stroke-width="{sw}"/>')

    def save(self, fname):
        self.parts.append("</svg>")
        path = os.path.join(OUT, fname)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(self.parts))
        print("wrote", fname)


def m3_triangle():
    s = Svg(520, "cos θ = 5/13 — draw the 5-12-13 triangle (schematic)")
    A, B, C = (250, 150), (690, 400), (250, 400)   # A top, B theta, C right angle
    s.poly([A, B, C, A], C_TEXT, 2.4)
    # right-angle marker at C
    s.poly([(250, 366), (284, 366), (284, 400)], C_TEXT, 1.6)
    # angle arc at B
    s.arc(B[0], B[1], 56, 180, 210, C_RED, 2.0)
    s.text(615, 378, "θ", 20, bold=True, fill=C_RED)
    s.text(A[0] - 16, 180, "A", 16, bold=True)
    s.text(B[0] + 18, 392, "B", 16, bold=True)
    s.text(C[0] - 18, 392, "C", 16, bold=True)
    s.text(170, 285, "opposite = 12", 16, bold=True)          # AC side
    s.text(470, 432, "adjacent = 5", 16, bold=True)           # BC side
    s.text(520, 240, "hypotenuse = 13", 16, bold=True)        # AB side
    s.text(W / 2, 492, "tan θ = opposite / adjacent = 12 / 5", 17, bold=True,
           fill=C_BLUE)
    s.save("m3-triangle.svg")


def m4_tower():
    s = Svg(540, "Angle of elevation of a tower (schematic)")
    gy = 430
    s.line(110, gy, 860, gy, C_TEXT, 2.4)
    # tower at x=700, top y=140
    s.line(700, gy, 700, 140, C_ORANGE, 5.0)
    s.poly([(700, 140), (742, 150), (700, 162)], C_RED, 2.0, fill="#f2d5c4")
    s.text(700, 122, "top of tower", 15, bold=True)
    s.text(700, gy + 34, "foot", 14)
    # observer at x=230: simple person
    s.circle(230, gy - 52, 11, "#f4eedd", C_TEXT, 2.0)
    s.line(230, gy - 41, 230, gy, C_TEXT, 3.0)
    s.line(230, gy - 28, 248, gy - 12, C_TEXT, 2.2)
    # sight line (dashed) + angle arc
    s.line(238, gy - 40, 696, 146, C_BLUE, 2.0, dash="8 6")
    s.arc(238, gy - 40, 86, 329, 360, C_RED, 2.0)
    s.text(330, gy - 18, "30°", 17, bold=True, fill=C_RED)
    s.text(465, gy + 32, "30√3 m", 17, bold=True)
    s.text(230, gy - 78, "observer", 14, bold=True)
    s.text(W / 2, 512, "tan 30° = height / 30√3  →  height = 30 m", 17,
           bold=True, fill=C_BLUE)
    s.save("m4-tower.svg")


def m12_spheres():
    s = Svg(500, "One sphere melted into 512 small spheres (schematic)")
    s.circle(210, 250, 115, "#dceef7", C_BLUE, 2.2)
    s.line(210, 250, 210 + 115 * 0.707, 250 - 115 * 0.707, C_RED, 2.0)
    s.circle(210, 250, 4, C_RED)
    s.text(262, 178, "R", 18, bold=True, fill=C_RED)
    s.text(210, 410, "one big sphere", 15, bold=True)
    # arrow mid
    s.line(345, 250, 445, 250, C_TEXT, 2.6)
    s.poly([(445, 250), (430, 241), (430, 259), (445, 250)], C_TEXT, 2.0,
           fill=C_TEXT)
    s.text(395, 228, "melted", 14, bold=True)
    s.text(395, 282, "& recast", 14, bold=True)
    # 8 small spheres, 2 rows of 4
    for row, cy in enumerate((205, 305)):
        for col in range(4):
            s.circle(560 + col * 84, cy, 34, "#f7e3c0", C_ORANGE, 2.0)
    s.text(714, 410, "512 small spheres of radius R/8", 15, bold=True)
    s.text(W / 2, 468, "8³ = 512 → total surface area becomes 8 times", 17,
           bold=True, fill=C_BLUE)
    s.save("m12-spheres.svg")


def m13_hemisphere():
    s = Svg(500, "Hemisphere — curved surface area = 2πr² (schematic)")
    cx, cy, r = 460, 360, 200
    # dome: semicircle arc + diameter
    pts = [(cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
           for a in range(0, 181, 5)]
    s.poly(pts, C_ORANGE, 7.0)
    s.poly(pts, C_BLUE, 2.0)
    s.line(cx - r, cy, cx + r, cy, C_TEXT, 2.2)
    s.line(cx, cy, cx + r, cy, C_RED, 2.4)
    s.circle(cx, cy, 5, C_RED)
    s.text(cx + r / 2, cy + 30, "r = 49 cm", 16, bold=True, fill=C_RED)
    s.text(cx, cy - r - 18, "curved surface (the dome)", 15, bold=True,
           fill=C_ORANGE)
    s.text(W / 2, 440, "CSA = 2πr² = 2 × (22/7) × 49²  (flat base not counted)",
           16, bold=True, fill=C_BLUE)
    s.save("m13-hemisphere.svg")


def m14_cylinder():
    s = Svg(560, "Cylinder — volume = πr²h (schematic)")
    cx, ry_top, ry_bot, rx = 440, 165, 405, 175
    s.ellipse(cx, ry_bot, rx, 46, "#dfe7d2", C_TEXT, 2.0)
    s.line(cx - rx, ry_top, cx - rx, ry_bot, C_TEXT, 2.2)
    s.line(cx + rx, ry_top, cx + rx, ry_bot, C_TEXT, 2.2)
    s.ellipse(cx, ry_top, rx, 46, "#f4eedd", C_TEXT, 2.2)
    # radius on top face
    s.line(cx, ry_top, cx + rx, ry_top, C_RED, 2.4)
    s.circle(cx, ry_top, 4, C_RED)
    s.text(cx + rx / 2, ry_top - 12, "r = 7 cm", 16, bold=True, fill=C_RED)
    s.text(cx, ry_top - 58, "top face", 14, bold=True)
    # height arrow at right
    hx = cx + rx + 55
    s.line(hx, ry_top, hx, ry_bot, C_BLUE, 2.2)
    s.poly([(hx, ry_top), (hx - 7, ry_top + 14), (hx + 7, ry_top + 14),
            (hx, ry_top)], C_BLUE, 1.8, fill=C_BLUE)
    s.poly([(hx, ry_bot), (hx - 7, ry_bot - 14), (hx + 7, ry_bot - 14),
            (hx, ry_bot)], C_BLUE, 1.8, fill=C_BLUE)
    s.text(hx + 16, (ry_top + ry_bot) / 2, "h = 10 cm", 16, bold=True,
           anchor="start", fill=C_BLUE)
    s.text(cx, ry_bot + 78, "V = πr²h = π × 7² × 10", 17, bold=True, fill=C_BLUE)
    s.save("m14-cylinder.svg")


def m15_cuboid():
    s = Svg(580, "Cuboid — total surface area = 2(lb + bh + hl) (schematic)")
    # front rect (240,310)-(560,480); back offset (+115,-95)
    F = [(240, 310), (560, 310), (560, 480), (240, 480)]
    Bk = [(x + 115, y - 95) for x, y in F]
    s.rect(Bk[0][0], Bk[0][1], 320, 170, "#eef3e4", C_TEXT, 1.8, rx=0)
    for (fx, fy), (bx, by) in zip(F, Bk):
        s.line(fx, fy, bx, by, C_TEXT, 1.8)
    s.rect(F[0][0], F[0][1], 320, 170, "none", C_TEXT, 2.2, rx=0)
    s.text(400, 508, "l = 8 cm", 16, bold=True)
    s.text(212, 400, "h = 4 cm", 16, bold=True)
    s.text(692, 196, "b = 6 cm", 16, bold=True, anchor="start")
    s.text(W / 2, 552, "TSA = 2(8×6 + 6×4 + 4×8) = 208 cm²", 17, bold=True,
           fill=C_BLUE)
    s.save("m15-cuboid.svg")


def main():
    os.makedirs(OUT, exist_ok=True)
    m3_triangle(); m4_tower(); m12_spheres(); m13_hemisphere()
    m14_cylinder(); m15_cuboid()
    print("done")


if __name__ == "__main__":
    main()
