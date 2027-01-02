#!/usr/bin/env python3
"""Original schematic diagrams (SVG) for GK anchors where a locator map
or photograph cannot show the idea (keyboard shortcuts, eye, phases...).

All drawings are hand-coded geometry — labelled "(schematic)" in every
title; they illustrate the concept, not surveyed/measured reality.
Hindi terms in labels carry a bracketed Devanagari gloss (batch-3
pronunciation style).

Run:  python3 generate_gk_diagrams.py   -> writes diagrams/*.svg
"""

import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "diagrams")

W = 920
C_BG = "#fdfcf7"
C_TITLE = "#54451f"
C_TEXT = "#3a3325"
C_KEY_FILL = "#f4eedd"
C_KEY_STROKE = "#b3a075"
C_BLUE = "#1d4e7e"
C_RED = "#c0392b"
C_ORANGE = "#f2a65a"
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

    def text(self, x, y, s, size=13, bold=False, anchor="middle", fill=C_TEXT,
             rotate=None):
        w = ' font-weight="bold"' if bold else ""
        tr = f' transform="rotate({rotate} {x} {y})"' if rotate else ""
        self.parts.append(
            f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}"{w} fill="{fill}" '
            f'text-anchor="{anchor}"{tr}>{esc(s)}</text>')

    def rect(self, x, y, w, h, fill, stroke=C_KEY_STROKE, sw=1.4, rx=10):
        self.parts.append(
            f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" '
            f'rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def line(self, x1, y1, x2, y2, stroke=C_TEXT, sw=1.6, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" '
            f'stroke="{stroke}" stroke-width="{sw}"{d} stroke-linecap="round"/>')

    def poly(self, pts, stroke=C_TEXT, sw=1.8, fill="none", dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        p = " ".join(f"{x:.0f},{y:.0f}" for x, y in pts)
        self.parts.append(
            f'<polyline points="{p}" fill="{fill}" stroke="{stroke}" '
            f'stroke-width="{sw}"{d} stroke-linejoin="round" '
            f'stroke-linecap="round"/>')

    def circle(self, cx, cy, r, fill, stroke="none", sw=1.2):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke != "none" else ""
        self.parts.append(
            f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r}" fill="{fill}"{st}/>')

    def ellipse(self, cx, cy, rx, ry, fill, stroke="none", sw=1.4):
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke != "none" else ""
        self.parts.append(
            f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" '
            f'fill="{fill}"{st}/>')

    def arrow(self, x1, y1, x2, y2, color=C_BLUE, sw=2.0):
        self.line(x1, y1, x2, y2, color, sw)
        vx, vy = x2 - x1, y2 - y1
        n = max((vx * vx + vy * vy) ** 0.5, 1e-6)
        ux, uy = vx / n, vy / n
        px, py = -uy, ux
        b1 = (x2 - 12 * ux + 5.5 * px, y2 - 12 * uy + 5.5 * py)
        b2 = (x2 - 12 * ux - 5.5 * px, y2 - 12 * uy - 5.5 * py)
        self.parts.append(
            f'<path d="M{x2:.0f},{y2:.0f}L{b1[0]:.0f},{b1[1]:.0f}'
            f'L{b2[0]:.0f},{b2[1]:.0f}Z" fill="{color}"/>')

    def save(self, fname):
        self.parts.append("</svg>")
        path = os.path.join(OUT, fname)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(self.parts))
        print("wrote", fname)
        return path


def key_combo(fname, title, keys, note):
    s = Svg(270, title)
    widths = [190 if len(k) > 1 else 120 for k in keys]
    gap = 34
    total = sum(widths) + gap * (len(keys) - 1) + 44 * max(0, len(keys) - 1)
    x = (W - total) / 2
    y = 80
    for i, (k, wk) in enumerate(zip(keys, widths)):
        s.rect(x, y, wk, 104, C_KEY_FILL, C_KEY_STROKE, 2.2, rx=16)
        s.text(x + wk / 2, y + 66, k, 36, bold=True)
        x += wk
        if i < len(keys) - 1:
            s.text(x + 22, y + 64, "+", 32, bold=True, fill=C_TEXT)
            x += 44
    s.text(W / 2, 228, note, 17, bold=True, fill=C_BLUE)
    s.save(fname)


def triple_point():
    s = Svg(560, "Phase diagram of water — triple point (schematic)")
    ox, oy = 150, 470
    s.line(ox, oy, 850, oy, C_TEXT, 2.0)          # T axis
    s.line(ox, oy, ox, 80, C_TEXT, 2.0)           # P axis
    s.text(800, 502, "Temperature →", 15, bold=True)
    s.text(ox + 6, 104, "Pressure ↑", 15, bold=True, anchor="start")
    tp = (440, 300)
    # sublimation curve (from low T/P up to TP)
    s.poly([(175, 445), (250, 405), (330, 360), (395, 322), tp], C_BLUE, 2.4)
    # vaporisation curve (TP to the right)
    s.poly([tp, (540, 275), (640, 235), (740, 190), (825, 150)], C_BLUE, 2.4)
    # fusion curve (near-vertical from TP, slight lean)
    s.poly([tp, (432, 220), (425, 140), (420, 80)], C_BLUE, 2.4)
    s.text(235, 200, "Solid (ठोस)", 16, bold=True)
    s.text(600, 360, "Liquid (द्रव)", 16, bold=True)
    s.text(730, 460, "Gas (गैस)", 16, bold=True)
    s.circle(tp[0], tp[1], 7, C_RED, "#ffffff", 1.4)
    s.text(tp[0] + 16, tp[1] - 12, "Triple point — 0.01 °C", 16, bold=True,
           anchor="start", fill=C_RED)
    s.text(W / 2, 535, "The single point where ice, liquid water and vapour coexist.",
           14)
    s.save("r9-triple-point.svg")


def eye():
    s = Svg(540, "Human eye — image forms on the retina (schematic)")
    # eyeball
    s.ellipse(450, 285, 300, 200, "#fdf6ec", C_KEY_STROKE, 2.0)
    # cornea bulge (left)
    s.ellipse(212, 285, 48, 108, "#dceef7", C_BLUE, 2.0)
    # iris segments (top/bottom pillars beside pupil)
    s.rect(264, 198, 13, 44, C_BLUE, "none", rx=4)
    s.rect(264, 328, 13, 44, C_BLUE, "none", rx=4)
    # lens
    s.ellipse(312, 285, 32, 82, "#f7e8b0", "#b35c14", 1.8)
    # optic nerve (right)
    s.rect(735, 268, 90, 34, "#f2d5c4", C_KEY_STROKE, 1.4, rx=8)
    # object arrow (left)
    s.arrow(70, 285, 70, 195, C_RED, 2.6)
    s.text(70, 178, "Object", 14, bold=True, fill=C_RED)
    # rays: tip -> through lens -> converge on retina
    s.line(70, 195, 312, 255, C_BLUE, 1.8)
    s.line(312, 255, 688, 338, C_BLUE, 1.8)
    s.line(70, 195, 312, 315, C_BLUE, 1.8)
    s.line(312, 315, 688, 338, C_BLUE, 1.8)
    # retina point
    s.circle(688, 338, 8, C_RED, "#ffffff", 1.5)
    s.text(688, 392, "Image formed here — on the RETINA (रेटिना)", 15,
           bold=True, fill=C_RED)
    s.text(205, 140, "Cornea (कॉर्निया)", 14, bold=True)
    s.text(312, 140, "Lens (लेंस)", 14, bold=True)
    s.text(780, 285, "Optic nerve", 13)
    s.save("g100-eye.svg")


def ribosome():
    s = Svg(560, "Animal cell — ribosomes make proteins (schematic)")
    s.ellipse(430, 305, 335, 215, "#eef3e4", "#4e7a35", 2.2)
    s.circle(390, 295, 88, "#f7e8b0", "#b35c14", 1.8)      # nucleus
    s.circle(390, 295, 30, "#f2cf7e", "#b35c14", 1.2)      # nucleolus
    # mitochondria (beans)
    for cx, cy in [(600, 210), (565, 400)]:
        s.ellipse(cx, cy, 58, 26, "#f6cfc0", "#a85b3f", 1.6)
        s.poly([(cx - 38, cy), (cx - 15, cy - 9), (cx + 10, cy + 9),
                (cx + 38, cy)], "#a85b3f", 1.4)
    # rough ER squiggle near nucleus
    s.poly([(470, 250), (500, 285), (475, 325), (510, 360)], "#8a6d3b", 2.0)
    # ribosome dots (seeded scatter, cytoplasm)
    rng = random.Random(7)
    pts = []
    while len(pts) < 34:
        x, y = rng.uniform(150, 710), rng.uniform(130, 480)
        if ((x - 430) / 330) ** 2 + ((y - 305) / 210) ** 2 < 0.92 \
                and ((x - 390) ** 2 + (y - 295) ** 2) > 105 ** 2:
            pts.append((x, y))
    for x, y in pts:
        s.circle(x, y, 6, C_RED)
    for x, y in [(478, 262), (492, 300), (484, 338)]:
        s.circle(x, y, 6, C_RED)
    s.text(390, 300, "Nucleus", 14, bold=True)
    s.arrow(690, 150, 655, 185, C_RED, 1.8)
    s.text(700, 138, "Ribosomes (राइबोसोम)", 15, bold=True, anchor="start",
           fill=C_RED)
    s.text(700, 160, "= site of protein synthesis", 13, anchor="start",
           fill=C_RED)
    s.arrow(215, 470, 255, 430, "#4e7a35", 1.8)
    s.text(150, 500, "Cell membrane (कोशिका झिल्ली)", 14, bold=True,
           anchor="start", fill="#33511f")
    s.text(600, 170, "Mitochondrion", 12, bold=True)
    s.save("g54-ribosome.svg")


def troposphere():
    s = Svg(560, "Layers of the atmosphere — weather lives lowest (schematic)")
    bands = [
        (82, 90, "#f5cdb4", "Thermosphere (तापमंडल)"),
        (172, 90, "#f2e3b3", "Mesosphere (मध्यमंडल)"),
        (262, 90, "#cfe3c0", "Stratosphere (समतापमंडल)"),
        (352, 128, "#bcd8ee", "Troposphere (क्षोभमंडल)"),
    ]
    x0, x1 = 90, 620
    for y, h, fill, lab in bands:
        s.rect(x0, y, x1 - x0, h, fill, C_KEY_STROKE, 1.2, rx=0)
        s.text(x1 + 18, y + h / 2 + 5, lab, 15, bold=True, anchor="start")
    # tropopause dashed line
    s.line(x0, 352, x1, 352, C_RED, 1.8, dash="7 5")
    s.text(x0 + 8, 344, "tropopause", 12, fill=C_RED, anchor="start")
    # ground
    s.rect(x0, 480, x1 - x0, 16, "#c9bfa4", C_KEY_STROKE, 1.2, rx=0)
    s.text(x0 + 8, 492, "Earth's surface", 12, anchor="start")
    # clouds + rain in troposphere
    for cx, cy in [(200, 415), (245, 405), (285, 418)]:
        s.ellipse(cx, cy, 34, 15, "#ffffff", "#9db8c9", 1.4)
        s.ellipse(cx + 18, cy - 8, 26, 13, "#ffffff", "#9db8c9", 1.4)
    for rx in (205, 240, 275):
        for ry in (440, 458):
            s.line(rx, ry, rx - 5, ry + 12, C_BLUE, 1.6)
    s.arrow(330, 430, 410, 420, C_BLUE, 2.0)
    s.text(430, 425, "Clouds, rain & storms here", 14, bold=True,
           anchor="start", fill=C_BLUE)
    s.save("g106-troposphere.svg")


def kernel():
    s = Svg(520, "Operating system layers — the kernel is the core (schematic)")
    rows = [
        ("User applications (apps)", "#f4eedd", C_TEXT),
        ("System libraries", "#efe3c2", C_TEXT),
        ("KERNEL (कर्नेल) — core of the OS", C_ORANGE, C_TEXT),
        ("Hardware (CPU, memory, devices)", "#dfe7d2", C_TEXT),
    ]
    x0, wdt, y0, hh, gap = 180, 560, 80, 76, 18
    for i, (lab, fill, fg) in enumerate(rows):
        y = y0 + i * (hh + gap)
        sw = 2.6 if i == 2 else 1.4
        s.rect(x0, y, wdt, hh, fill, "#b35c14" if i == 2 else C_KEY_STROKE,
               sw, rx=12)
        s.text(x0 + wdt / 2, y + hh / 2 + 6, lab, 18, bold=(i == 2), fill=fg)
    s.arrow(775, 400, 775, 150, C_BLUE, 2.0)
    s.arrow(775, 150, 775, 400, C_BLUE, 2.0)
    s.text(792, 285, "requests", 13, anchor="start", fill=C_BLUE)
    s.text(792, 305, "& control", 13, anchor="start", fill=C_BLUE)
    s.text(W / 2, 478, "The kernel talks directly to the hardware on behalf of every program.",
           14)
    s.save("g71-kernel.svg")


def worksheet():
    s = Svg(560, "A worksheet = rows × columns of cells (schematic)")
    x0, y0, cw, ch = 130, 110, 122, 54
    cols, rows = 6, 6
    # header row (letters) + header col (numbers)
    s.rect(x0, y0, cw * cols, ch, "#dfe7d2", C_KEY_STROKE, 1.4, rx=0)
    s.rect(x0 - 58, y0 + ch, 58, ch * rows, "#dfe7d2", C_KEY_STROKE, 1.4, rx=0)
    for c in range(cols):
        s.text(x0 + cw * c + cw / 2, y0 + ch / 2 + 6, chr(65 + c), 17,
               bold=True)
        s.line(x0 + cw * c, y0, x0 + cw * c, y0 + ch * (rows + 1),
               C_KEY_STROKE, 1.0)
    for r in range(rows):
        s.text(x0 - 29, y0 + ch * (r + 1) + ch / 2 + 6, str(r + 1), 16,
               bold=True)
        s.line(x0, y0 + ch * (r + 1), x0 + cw * cols, y0 + ch * (r + 1),
               C_KEY_STROKE, 1.0)
    s.line(x0 + cw * cols, y0, x0 + cw * cols, y0 + ch * (rows + 1),
           C_KEY_STROKE, 1.0)
    # one sample cell highlighted
    s.rect(x0 + cw * 2, y0 + ch * 3, cw, ch, "#fbe3ae", C_RED, 2.4, rx=0)
    s.text(x0 + cw * 2 + cw / 2, y0 + ch * 3 + ch / 2 + 6, "C3", 17, bold=True,
           fill=C_RED)
    s.arrow(x0 + cw * cols / 2, 62, x0 + cw * cols / 2, 92, C_BLUE, 2.0)
    s.text(x0 + cw * cols / 2 + 14, 78, "Columns (स्तंभ)", 15, bold=True,
           anchor="start", fill=C_BLUE)
    s.text(38, y0 + ch * 3 + 6, "Rows (पंक्तियाँ)", 15, bold=True, fill=C_BLUE,
           rotate=-90)
    s.text(W / 2, 520, "Each box is a cell, named by its column letter + row number (e.g. C3).",
           14)
    s.save("g73-worksheet.svg")


def url_bar():
    s = Svg(430, "URL in a browser address bar (schematic)")
    s.rect(60, 70, 800, 230, "#ffffff", "#9a8f74", 2.0, rx=14)
    s.rect(60, 70, 800, 44, "#e8e2d2", "#9a8f74", 1.2, rx=14)
    s.rect(86, 82, 210, 24, "#ffffff", "#9a8f74", 1.0, rx=8)
    s.text(191, 99, "New tab", 12)
    s.rect(88, 140, 744, 52, "#f4eedd", C_KEY_STROKE, 1.6, rx=24)
    # padlock
    s.rect(112, 158, 20, 16, "#8a8f74", "none", rx=3)
    s.poly([(116, 158), (116, 148), (128, 148), (128, 158)], "#8a8f74", 3.0)
    s.text(148, 175, "https://www.example.com/rrb/ntpc", 23, anchor="start")
    s.line(262, 186, 520, 186, C_RED, 2.2)
    s.arrow(390, 318, 390, 202, C_RED, 2.0)
    s.text(390, 345, "URL (Uniform Resource Locator)", 17, bold=True,
           fill=C_RED)
    s.text(390, 370, "— the address of a web page", 13, fill=C_RED)
    s.save("g104-url.svg")


def main():
    os.makedirs(OUT, exist_ok=True)
    key_combo("g68-ctrl-s.svg", "Ctrl + S — Save (schematic)",
              ["Ctrl", "S"], "Ctrl + S  =  Save")
    key_combo("g69-ctrl-a.svg", "Ctrl + A — Select All (schematic)",
              ["Ctrl", "A"], "Ctrl + A  =  Select All")
    key_combo("g70-f12.svg", "F12 — Save As (schematic)",
              ["F12"], "F12  =  Save As")
    triple_point()
    eye()
    ribosome()
    troposphere()
    kernel()
    worksheet()
    url_bar()
    print("done:", len(os.listdir(OUT)), "diagram files")


if __name__ == "__main__":
    main()
