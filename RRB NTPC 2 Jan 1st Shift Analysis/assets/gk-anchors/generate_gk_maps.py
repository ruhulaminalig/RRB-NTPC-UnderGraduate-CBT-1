#!/usr/bin/env python3
"""Generate NCERT-style locator maps (SVG) for the GK visual anchors in
../../07-GK-MCQs-SOLUTIONS.md.

Boundary data (committed alongside, simplified):
  data/india_states.geojson   - Indian states/UTs (GADM lineage, via
                                github.com/atul-mane01/India-Coordinates,
                                INDIA/INDIA_STATES.geojson; STNAME kept)
  data/world_countries.geojson - world outlines (Natural Earth, via
                                github.com/johan/world.geo.json)

Pure stdlib SVG writer. Schematic overlays (black-soil belt, Western
Ghats strip, Godavari course) are hand-drawn approximate polygons and
are labelled "(schematic)" in the map title.

Run:  python3 generate_gk_maps.py   -> writes maps/*.svg
"""

import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
OUT = os.path.join(HERE, "maps")

INDIA = json.load(open(os.path.join(DATA, "india_states.geojson"), encoding="utf-8"))
WORLD = json.load(open(os.path.join(DATA, "world_countries.geojson"), encoding="utf-8"))

STATE_BY_NAME = {f["properties"]["name"]: f for f in INDIA["features"]}

# --- palette (soft NCERT-atlas tones) -----------------------------------
C_WORLD_FILL = "#e8e2d2"
C_WORLD_STROKE = "#c9bfa4"
C_STATE_FILL = "#f4eedd"
C_STATE_STROKE = "#b3a075"
C_HILITE_FILL = "#f2a65a"
C_HILITE_STROKE = "#b35c14"
C_REGION_FILL = "#8fbf6f"
C_REGION_STROKE = "#4e7a35"
C_RIVER = "#2e6fb7"
C_PIN = "#c0392b"
C_TEXT = "#3a3325"
C_TITLE = "#54451f"
FONT = "DejaVu Sans, Verdana, sans-serif"

W = 920          # svg width px
PAD = 26         # padding px


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Proj:
    """Equirectangular projection with latitude-cosine x-squeeze."""

    def __init__(self, lon0, lon1, lat0, lat1):
        self.lon0, self.lon1, self.lat0, self.lat1 = lon0, lon1, lat0, lat1
        kx = math.cos(math.radians(max(0.0, min(89.0, (lat0 + lat1) / 2.0))))
        self.kx = max(0.18, kx)
        self.s = (W - 2 * PAD) / ((lon1 - lon0) * self.kx)
        self.h = int(round((lat1 - lat0) * self.s)) + 2 * PAD + 34  # +title band

    def __call__(self, lon, lat):
        x = PAD + (lon - self.lon0) * self.kx * self.s
        y = PAD + 26 + (self.lat1 - lat) * self.s
        return x, y


def ring_path(ring, proj):
    pts = [proj(lon, lat) for lon, lat in ring]
    if len(pts) < 2:
        return ""
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    d += "".join(f"L{x:.1f},{y:.1f}" for x, y in pts[1:])
    return d + "Z"


def geom_path(geom, proj):
    t, c = geom["type"], geom["coordinates"]
    if t == "Polygon":
        polys = [c]
    elif t == "MultiPolygon":
        polys = c
    else:
        return ""
    return "".join(ring_path(r, proj) for poly in polys for r in poly)


def centroid_of_feature(feat):
    """Area centroid of the largest ring (label point)."""
    g = feat["geometry"]
    polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    best, best_a = None, -1.0
    for poly in polys:
        for ring in poly:
            a = 0.0
            for (x1, y1), (x2, y2) in zip(ring, ring[1:]):
                a += x1 * y2 - x2 * y1
            if abs(a) > best_a:
                best_a, best = abs(a), ring
    sx = sy = sa = 0.0
    for (x1, y1), (x2, y2) in zip(best, best[1:]):
        cr = x1 * y2 - x2 * y1
        sa += cr
        sx += (x1 + x2) * cr
        sy += (y1 + y2) * cr
    if sa == 0:  # degenerate ring: fall back to vertex average
        n = len(best)
        return sum(p[0] for p in best) / n, sum(p[1] for p in best) / n
    # shoelace centroid: A = sa/2, so denominator 6A = 3*sa
    return sx / (3 * sa), sy / (3 * sa)


def star_path(cx, cy, r=11):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    d += "".join(f"L{x:.1f},{y:.1f}" for x, y in pts[1:])
    return d + "Z"


def render(fname, title, mode="india", hilite=(), labels=(), pins=(),
           regions=(), rivers=(), arrows=(), bbox=None, footer_src=None):
    if bbox is None:
        bbox = (67.5, 98.5, 5.5, 38.5) if mode == "india" else (-180, 180, -58, 74)  # whole-world frame
    proj = Proj(*bbox)
    parts = []
    parts.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{proj.h}" '
        f'viewBox="0 0 {W} {proj.h}" font-family="{FONT}">'
    )
    parts.append(f'<rect x="0" y="0" width="{W}" height="{proj.h}" fill="#fdfcf7"/>')
    parts.append(
        f'<text x="{PAD}" y="22" font-size="16.5" font-weight="bold" fill="{C_TITLE}">'
        f'{esc(title)}</text>'
    )

    def draw(feat, fill, stroke, sw=0.9, dash=""):
        d = geom_path(feat["geometry"], proj)
        if d:
            parts.append(
                f'<path d="{d}" fill="{fill}" fill-rule="evenodd" '
                f'stroke="{stroke}" stroke-width="{sw}" {dash} stroke-linejoin="round"/>'
            )

    if mode == "india":
        for f in WORLD["features"]:
            draw(f, C_WORLD_FILL, C_WORLD_STROKE, 0.6)
        hilite_set = set(hilite)
        for name, f in STATE_BY_NAME.items():
            if name in hilite_set:
                draw(f, C_HILITE_FILL, C_HILITE_STROKE, 1.3)
            else:
                draw(f, C_STATE_FILL, C_STATE_STROKE, 0.9)
        missing = [n for n in hilite if n not in STATE_BY_NAME]
        if missing:
            print(f"!! {fname}: states not found: {missing}")
        for name in labels:
            f = STATE_BY_NAME.get(name)
            if not f:
                print(f"!! {fname}: label state not found: {name}")
                continue
            cx, cy = proj(*centroid_of_feature(f))
            parts.append(
                f'<text x="{cx:.0f}" y="{cy:.0f}" font-size="12.5" font-weight="bold" '
                f'fill="{C_TEXT}" text-anchor="middle">{esc(name.title())}</text>'
            )
    else:  # world
        want = set(hilite)
        for f in WORLD["features"]:
            nm = f["properties"]["name"]
            if nm in want:
                draw(f, C_HILITE_FILL, C_HILITE_STROKE, 1.2)
            else:
                draw(f, C_WORLD_FILL, C_WORLD_STROKE, 0.7)

    for ring, lab, lx, ly in regions:
        d = ring_path(ring + [ring[0]], proj)
        parts.append(
            f'<path d="{d}" fill="{C_REGION_FILL}" fill-opacity="0.55" '
            f'stroke="{C_REGION_STROKE}" stroke-width="1.6" stroke-dasharray="6 3" '
            f'stroke-linejoin="round"/>'
        )
        if lab:
            x, y = proj(lx, ly)
            parts.append(
                f'<text x="{x:.0f}" y="{y:.0f}" font-size="12" font-weight="bold" '
                f'fill="#33511f" text-anchor="middle">{esc(lab)}</text>'
            )

    for line, lab, lx, ly in rivers:
        pts = [proj(lon, lat) for lon, lat in line]
        d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}" + "".join(
            f"L{x:.1f},{y:.1f}" for x, y in pts[1:])
        parts.append(
            f'<path d="{d}" fill="none" stroke="{C_RIVER}" stroke-width="2.6" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
        )
        if lab:
            x, y = proj(lx, ly)
            parts.append(
                f'<text x="{x:.0f}" y="{y:.0f}" font-size="12" font-weight="bold" '
                f'fill="#1d4e7e" text-anchor="middle">{esc(lab)}</text>'
            )

    for pts_ll, lab, lx, ly in arrows:
        pts = [proj(lon, lat) for lon, lat in pts_ll]
        d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}" + "".join(
            f"L{x:.1f},{y:.1f}" for x, y in pts)
        parts.append(
            f'<path d="{d}" fill="none" stroke="#1d4e7e" stroke-width="2.4" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        vx, vy = x2 - x1, y2 - y1
        n = max((vx * vx + vy * vy) ** 0.5, 1e-6)
        ux, uy = vx / n, vy / n
        px, py = -uy, ux
        b1 = (x2 - 13 * ux + 6 * px, y2 - 13 * uy + 6 * py)
        b2 = (x2 - 13 * ux - 6 * px, y2 - 13 * uy - 6 * py)
        parts.append(
            f'<path d="M{x2:.1f},{y2:.1f}L{b1[0]:.1f},{b1[1]:.1f}'
            f'L{b2[0]:.1f},{b2[1]:.1f}Z" fill="#1d4e7e"/>')
        if lab:
            x, y = proj(lx, ly)
            parts.append(
                f'<text x="{x:.0f}" y="{y:.0f}" font-size="12" font-weight="bold" '
                f'fill="#1d4e7e" text-anchor="middle">{esc(lab)}</text>')

    for pin in pins:
        lon, lat, lab = pin[0], pin[1], pin[2]
        o = pin[3] if len(pin) > 3 else {}
        x, y = proj(lon, lat)
        if o.get("star"):
            parts.append(
                f'<path d="{star_path(x, y)}" fill="{C_PIN}" stroke="#ffffff" '
                f'stroke-width="1.2"/>'
            )
        else:
            parts.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.6" fill="{C_PIN}" '
                f'stroke="#ffffff" stroke-width="1.3"/>'
            )
        if lab:
            dx = o.get("dx", 9)
            dy = o.get("dy", 4)
            anchor = o.get("anchor", "start" if dx >= 0 else "end")
            weight = ' font-weight="bold"' if o.get("bold") else ""
            fs = o.get("fs", 12)
            parts.append(
                f'<text x="{x + dx:.0f}" y="{y + dy:.0f}" font-size="{fs}"{weight} '
                f'fill="{C_TEXT}" text-anchor="{anchor}">{esc(lab)}</text>'
            )

    parts.append(
        f'<text x="{W - PAD}" y="{proj.h - 8}" font-size="9.5" fill="#9a8f74" '
        f'text-anchor="end">{esc(footer_src or "")}</text>'
    )
    parts.append("</svg>")
    path = os.path.join(OUT, fname)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(parts))
    return path


SRC_IN = "States: GADM via github.com/atul-mane01/India-Coordinates (simplified)"
SRC_W = "Outline: Natural Earth via github.com/johan/world.geo.json (simplified)"

# --- schematic overlays (approximate, labelled as schematic) -------------
BLACK_SOIL = [
    (72.7, 22.3), (73.2, 21.6), (74.0, 21.3), (74.7, 21.9), (75.6, 21.7),
    (76.8, 21.9), (77.8, 21.6), (79.0, 21.2), (79.7, 20.2), (79.2, 19.2),
    (78.2, 18.2), (77.3, 17.3), (76.2, 16.6), (75.2, 16.2), (74.3, 16.9),
    (73.9, 18.0), (73.2, 19.2), (72.8, 20.3),
]
WG_OUT = [(72.85, 20.2), (72.95, 19.3), (73.25, 18.0), (73.55, 16.6),
          (74.05, 15.2), (74.55, 13.8), (75.05, 12.4), (75.65, 11.0),
          (76.35, 9.8), (77.0, 8.7)]
WG_IN = [(lon + 1.15, lat) for lon, lat in WG_OUT]
WESTERN_GHATS = WG_OUT + WG_IN[::-1]
GODAVARI = [(73.53, 19.93), (74.55, 19.65), (75.38, 19.48), (76.4, 19.3),
            (77.3, 19.15), (78.1, 19.05), (79.0, 18.8), (79.6, 18.45),
            (80.3, 18.05), (80.9, 17.6), (81.5, 17.15), (82.05, 16.95),
            (82.35, 16.8)]
NE_STATES = ["ARUNACHAL PRADESH", "ASSAM", "MEGHALAYA", "NAGALAND",
             "MANIPUR", "MIZORAM", "TRIPURA"]

# --- map specifications keyed to 07-GK-MCQs-SOLUTIONS.md ------------------
def main():
    os.makedirs(OUT, exist_ok=True)
    I = lambda **kw: dict(mode="india", footer_src=SRC_IN, **kw)   # india map
    Wm = lambda **kw: dict(mode="world", footer_src=SRC_W, **kw)  # world map

    specs = [
        # G1 / G125 Khelo 2026
        ("g1-khelo-telangana.svg", I(
            title="Khelo India Youth Games 2026 (8th) — host: Telangana",
            hilite=["TELANGANA"], labels=["TELANGANA"],
            pins=[(78.49, 17.39, "Hyderabad")],
        )),
        ("g125-khelo-maharashtra.svg", I(
            title="Khelo India Youth Games 2026 — Maharashtra topped the tally (143)",
            hilite=["MAHARASHTRA"], labels=["MAHARASHTRA"],
        )),
        # G6 hydrogen train
        ("g6-hydrogen-train.svg", I(
            title="India's first hydrogen train route — Jind–Sonipat, Haryana",
            hilite=["HARYANA"], labels=["HARYANA"],
            pins=[(76.32, 29.32, "Jind"),
                  (77.02, 28.99, "Sonipat", {"dy": 14})],
        )),
        # G7 AI summit Delhi
        ("g7-ai-summit-delhi.svg", I(
            title="Bharat AI Impact Summit 2026 — Bharat Mandapam, New Delhi",
            pins=[(77.21, 28.61, "New Delhi — Bharat Mandapam",
                   {"bold": True, "dx": 10})],
        )),
        # G18 INS Vikrant Kochi
        ("g18-vikrant-kochi.svg", I(
            title="INS Vikrant (2022) — built at Cochin Shipyard, Kochi",
            hilite=["KERALA"], labels=["KERALA"],
            pins=[(76.27, 9.97, "Kochi (Cochin Shipyard)")],
        )),
        # G15 Project Varsha (Rambilli)
        ("g15-varsha.svg", I(
            title="Project Varsha — nuclear-submarine base at Rambilli",
            hilite=["ANDHRA PRADESH"], labels=["ANDHRA PRADESH"],
            pins=[(82.57, 17.51, "Rambilli — INS Varsha")],
        )),
        # G24 Puducherry
        ("g24-puducherry.svg", I(
            title="UT with its own Legislative Assembly — Puducherry",
            hilite=["PUDUCHERRY"],
            pins=[(79.81, 11.94, "Puducherry", {"bold": True})],
        )),
        # G25 council states
        ("g25-council-states.svg", I(
            title="Six states with a Legislative Council — KABUTAM",
            hilite=["KARNATAKA", "ANDHRA PRADESH", "TELANGANA", "BIHAR",
                    "UTTAR PRADESH", "MAHARASHTRA"],
            labels=["KARNATAKA", "ANDHRA PRADESH", "TELANGANA", "BIHAR",
                    "UTTAR PRADESH", "MAHARASHTRA"],
        )),
        # G29 Bihar panchayat
        ("g29-bihar-panchayat.svg", I(
            title="Bihar — first state at 50% women in panchayats (2006)",
            hilite=["BIHAR"], labels=["BIHAR"],
        )),
        # G32 Pune SIS
        ("g32-sis-pune.svg", I(
            title="Servants of India Society (1905) — Pune, Maharashtra",
            hilite=["MAHARASHTRA"], labels=["MAHARASHTRA"],
            pins=[(73.86, 18.52, "Pune")],
        )),
        # G38 black soil
        ("g38-black-soil.svg", I(
            title="Black (Regur) soil belt — Deccan trap basalt (schematic)",
            regions=[(BLACK_SOIL, "Black (Regur) soil", 76.4, 19.6)],
        )),
        # G41 evergreen
        ("g41-evergreen.svg", I(
            title="Tropical evergreen forests (>200 cm rain) — Western Ghats + Northeast",
            hilite=NE_STATES,
            regions=[(WESTERN_GHATS, "Western Ghats", 76.9, 13.2)],
        )),
        # G44 Kanger
        ("g44-kanger.svg", I(
            title="Kanger Valley National Park — Chhattisgarh",
            hilite=["CHHATTISGARH"], labels=["CHHATTISGARH"],
            pins=[(82.02, 19.07, "Kanger Valley NP (Jagdalpur)")],
        )),
        # G45 Jarawa
        ("g45-jarawa.svg", I(
            title="Jarawa tribe — Andaman & Nicobar Islands",
            hilite=["ANDAMAN & NICOBAR"],
            pins=[(92.95, 11.9, "Andaman & Nicobar → Jarawa",
                   {"dx": -10, "anchor": "end", "bold": True})],
        )),
        # G46 Gandak confluence
        ("g46-gandak.svg", I(
            title="Gandak meets the Ganga — Hajipur/Sonepur, Bihar",
            hilite=["BIHAR"], labels=["BIHAR"],
            pins=[(85.21, 25.61, "Hajipur / Sonepur (confluence)")],
        )),
        # G56 Bhand J&K
        ("g56-bhand-jk.svg", I(
            title="Bhand (Bhand Pather) folk theatre — Jammu & Kashmir",
            hilite=["JAMMU & KASHMIR"], labels=["JAMMU & KASHMIR"],
        )),
        # G57 Tamil classical
        ("g57-tamil-classical.svg", I(
            title="Tamil — India's first classical language (2004)",
            hilite=["TAMIL NADU"], labels=["TAMIL NADU"],
        )),
        # G60 Dinkar Bihar
        ("g60-dinkar-bihar.svg", I(
            title="Ramdhari Singh Dinkar — Bihar's national poet",
            hilite=["BIHAR"], labels=["BIHAR"],
        )),
        # G61 Birsa Munda
        ("g61-birsa.svg", I(
            title="Birsa Munda (born Ulihatu) — Janjatiya Gaurav Divas, 15 Nov",
            hilite=["JHARKHAND"], labels=["JHARKHAND"],
            pins=[(85.30, 23.42, "Ulihatu (near Ranchi)")],
        )),
        # G64 UP agri-voltaic
        ("g64-up-agrivoltaic.svg", I(
            title="First agri-voltaic state — Uttar Pradesh (as reported)",
            hilite=["UTTAR PRADESH"], labels=["UTTAR PRADESH"],
        )),
        # G66 Chidambaram
        ("g66-chidambaram.svg", I(
            title="Thillai Nataraj Temple — Chidambaram, Tamil Nadu",
            hilite=["TAMIL NADU"], labels=["TAMIL NADU"],
            pins=[(79.69, 11.40, "Chidambaram")],
        )),
        # G75 Bihar density
        ("g75-bihar-density.svg", I(
            title="Densest state, Census 2011 — Bihar: 1,106 persons/km²",
            hilite=["BIHAR"], labels=["BIHAR"],
        )),
        # G83 Chilika
        ("g83-chilika.svg", I(
            title="Chilika Lake — Odisha (largest brackish-water lagoon)",
            hilite=["ODISHA"], labels=["ODISHA"],
            pins=[(85.35, 19.72, "Chilika Lake")],
        )),
        # G85 Chauri Chaura
        ("g85-chauri-chaura.svg", I(
            title="Chauri Chaura (4 Feb 1922) — Gorakhpur, Uttar Pradesh",
            hilite=["UTTAR PRADESH"], labels=["UTTAR PRADESH"],
            pins=[(83.37, 26.76, "Chauri Chaura (Gorakhpur)")],
        )),
        # G92 Prarthana Samaj Mumbai
        ("g92-prarthana-mumbai.svg", I(
            title="Prarthana Samaj (1867) — Mumbai, Maharashtra",
            hilite=["MAHARASHTRA"], labels=["MAHARASHTRA"],
            pins=[(72.88, 19.08, "Mumbai", {"dx": -9, "anchor": "end"})],
        )),
        # G94 passes
        ("g94-passes.svg", I(
            title="Mountain passes — the HP trio vs Nathu La (Sikkim)",
            hilite=["HIMACHAL PRADESH", "SIKKIM"],
            labels=["HIMACHAL PRADESH", "SIKKIM"],
            pins=[(78.77, 31.82, "Shipki La (HP)"),
                  (77.25, 32.37, "Rohtang (HP)", {"dy": -7}),
                  (77.42, 31.60, "Jalori (HP)", {"dy": 15}),
                  (88.83, 27.39, "Nathu La — Sikkim, NOT HP",
                   {"bold": True, "dx": -9, "anchor": "end"})],
        )),
        # G96 Buddha places
        ("g96-buddha-places.svg", I(
            title="Buddha's life places — ★ = first sermon (Sarnath)",
            hilite=["UTTAR PRADESH", "BIHAR"],
            labels=["UTTAR PRADESH", "BIHAR"],
            pins=[(83.28, 27.49, "Lumbini — birth"),
                  (85.00, 24.70, "Bodh Gaya — enlightenment"),
                  (83.02, 25.38, "Sarnath — FIRST SERMON",
                   {"star": True, "bold": True, "dy": 16}),
                  (83.89, 26.74, "Kushinagar — mahaparinirvana",
                   {"dx": 10, "dy": -6})],
        )),
        # G103 Panipat
        ("g103-panipat.svg", I(
            title="Third Battle of Panipat (14 Jan 1761) — Haryana",
            hilite=["HARYANA"], labels=["HARYANA"],
            pins=[(76.97, 29.39, "Panipat")],
        )),
        # G109 Lahore
        ("g109-lahore.svg", I(
            title="1929 Lahore session (Purna Swaraj) — banks of the Ravi",
            hilite=["PUNJAB"], labels=["PUNJAB"],
            pins=[(74.34, 31.55, "Lahore (now Pakistan)",
                   {"bold": True, "dx": -9, "anchor": "end"})],
        )),
        # G111 Godavari
        ("g111-godavari.svg", I(
            title="Godavari — the 'Dakshin Ganga', longest peninsular river",
            rivers=[(GODAVARI, "Godavari → Bay of Bengal", 79.7, 19.35)],
        )),
        # G115 Santhal
        ("g115-santhal.svg", I(
            title="Santhal Hul rebellion (1855) — Bhognadih, Jharkhand",
            hilite=["JHARKHAND"], labels=["JHARKHAND"],
            pins=[(87.65, 25.24, "Bhognadih (Sahibganj)")],
        )),
        # R1 Gaya
        ("r1-gaya.svg", I(
            title="554 CE Yajnavarman inscription — Gaya, Bihar",
            hilite=["BIHAR"], labels=["BIHAR"],
            pins=[(85.01, 24.79, "Gaya")],
        )),
        # R3 Maski
        ("r3-maski.svg", I(
            title="Maski — key early Ashoka edict (found 1915), Karnataka",
            hilite=["KARNATAKA"], labels=["KARNATAKA"],
            pins=[(76.65, 15.97, "Maski")],
        )),
        # R5 Goa
        ("r5-goa.svg", I(
            title="Goa — ST sex ratio 1,046 (Census 2011)",
            hilite=["GOA"],
            pins=[(73.85, 15.49, "Goa", {"bold": True})],
        )),
        # R18 Male
        ("r18-male.svg", I(
            title="13th BIMSTEC ministerial (Feb 2025) — Malé, Maldives",
            bbox=(67.5, 98.5, -1.0, 38.5),
            pins=[(73.51, 4.18, "Malé (Maldives)", {"bold": True})],
        )),
        # ---- world locators ----
        ("g2-nagoya.svg", Wm(
            title="2026 Asian Games — Aichi–Nagoya, Japan",
            hilite=["Japan"],
            pins=[(136.91, 35.18, "Nagoya", {"bold": True})],
        )),
        ("g11-singapore.svg", Wm(
            title="World Chess Championship 2024 — Singapore",
            hilite=["Singapore"],
            pins=[(103.85, 1.35, "Singapore", {"bold": True, "dx": -9, "anchor": "end"})],
        )),
        ("g39-sri-lanka.svg", Wm(
            title="'Chena' shifting cultivation — Sri Lanka",
            hilite=["Sri Lanka"],
            pins=[(80.71, 7.87, "Sri Lanka — Chena", {"bold": True})],
        )),
        ("g43-equator-af.svg", Wm(
            title="Tropical wet (Af) climate — Amazon & Congo basins",
            hilite=["Brazil", "Democratic Republic of the Congo", "Republic of the Congo"],
        )),
        ("g90-san-francisco.svg", Wm(
            title="Ghadar Party founded (1 Nov 1913) — San Francisco, USA",
            hilite=["United States of America"],
            pins=[(-122.42, 37.77, "San Francisco", {"bold": True})],
        )),
        ("g121-london.svg", Wm(
            title="East India Association (1866) — London, Britain",
            hilite=["United Kingdom"],
            pins=[(-0.13, 51.51, "London", {"bold": True})],
        )),
        # G22 DPSP from Ireland
        ("g22-ireland.svg", Wm(
            title="Directive Principles (Part IV) borrowed from — Ireland",
            hilite=["Ireland"],
            pins=[(-6.26, 53.35, "Dublin — Ireland", {"bold": True})],
        )),
        # G40 African monsoon (schematic winds)
        ("g40-africa-monsoon.svg", Wm(
            title="West African monsoon — winds reverse with the seasons (schematic)",
            hilite=["Mali", "Niger", "Nigeria", "Chad", "Sudan", "Senegal",
                    "Guinea", "Sierra Leone", "Liberia", "Ivory Coast", "Ghana",
                    "Benin", "Togo", "Burkina Faso", "Mauritania"],
            arrows=[
                ([(-16, 0.5), (-6, 4.5), (3, 9), (7, 12.5)],
                 "Jul — moist wind from SW", -25, 3.5),
                ([(14, 20), (6, 15), (-4, 11.5), (-12, 9.5)],
                 "Jan — dry wind from NE", -23, 21.5),
            ],
        )),
    ]

    for fname, kw in specs:
        title = kw.pop("title")
        render(fname, title, **kw)
        print("wrote", fname)
    print(f"total: {len(specs)} maps")


if __name__ == "__main__":
    main()
