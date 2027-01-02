# 10 · GK — visual-anchor sources (maps & photographs)

Companion to `07-GK-MCQs-SOLUTIONS.md`. GK facts are mostly *recall*, not
computation, so — unlike `05`/`06` — no solving methods are needed here.
Instead, 65 of the 145 questions now carry a **visual memory anchor**
inside the dropdown: a locator map (India/world) or a photograph of the
person, plus a one-line **Memory anchor** caption — the visual hook to
picture when the fact is asked. This file records where every image
came from. Nothing in `07`'s questions, options, answers or one-line
solutions was changed by adding anchors (audit: insertions only).

Assets live in `assets/gk-anchors/`:
`maps/` (40 SVGs) · `persons/` (22 photographs) · `data/` (trimmed
boundary GeoJSON) · `generate_gk_maps.py` · `insert_anchors.py`.

## Maps — how they were made

All 40 maps are drawn programmatically as SVG (no raster scan or
AI-generated map used anywhere). Pipeline:

1. **Boundary data**
   - India states/UTs: `INDIA_STATES.geojson` from
     `github.com/atul-mane01/India-Coordinates` (GADM-lineage state
     boundaries; `STNAME` property, 37 features incl. Telangana and a
     separate Ladakh). Trimmed copy: `data/india_states.geojson`.
   - World countries: `countries.geojson` from
     `github.com/johan/world.geo.json` (Natural Earth-derived).
     Trimmed copy: `data/world_countries.geojson`.
2. **Simplification**: Douglas–Peucker (ε = 0.015° for India, 0.2° for
   world) so the committed data stays small (236 KB / 132 KB) and the
   SVGs render crisply.
3. **Drawing** (`generate_gk_maps.py`, pure-stdlib SVG writer):
   equirectangular projection with a cos(latitude) squeeze; soft
   atlas-style fills; highlighted state/country in saffron; city pins
   (red dots, one star for Sarnath); state labels at polygon centroids;
   a small source credit in each SVG footer. India maps draw the world
   outline faintly underneath so cross-border pins (Lahore, Lumbini)
   sit on land.
4. **QA before use**: all SVGs XML-validated; label centroids checked
   against known coordinates (e.g. Telangana 79.0°E, 17.8°N; Bihar
   85.6°E, 25.7°N); every highlighted name asserted present in the
   data. (This caught and fixed a simplification bug during build —
   the shipped maps are the verified output.)
5. **Schematic overlays (hand-drawn, labelled "(schematic)" in-map)** —
   approximate, not surveyed boundaries:
   - G38 black (Regur) soil belt over the Deccan;
   - G41 Western Ghats evergreen strip (plus the seven NE states filled
     from real boundaries);
   - G111 Godavari course (Trimbak → Rajahmundry → sea).
   Every other polygon/pin on every map is real boundary data or a
   real city coordinate.

## Photographs — provenance (each one viewed before use)

Gathered by web image search on 2 January 2027; every file below was
opened and identity-checked before being placed in `persons/`.
**No AI-generated or fake person images are used.** Wikimedia-hosted
files are public-domain/CC as per Commons; news/agency photos are
credited to their publisher here.

| File in `persons/` | Person (question) | Source |
|---|---|---|
| `g3-rybakina.jpg` | Elena Rybakina (G3) | *The Guardian* — WTA Finals trophy photo |
| `g10-anuj-shrivastava.jpg` | Anuj Shrivastava (G10) | KhelNow — 100th-GM news photo |
| `g11-gukesh.jpg` | D. Gukesh (G11) | *Times of India* — Singapore 2024 title moment |
| `g16-rajkumar-goyal.jpg` | Raj Kumar Goyal (G16) | *Metro Vaartha* — sworn in as CIC |
| `g17-sanjay-malhotra.jpg` | Sanjay Malhotra (G17) | Wikimedia Commons, `Sanjay Malhotra RBI.jpg` |
| `g32-gokhale.jpg` | G. K. Gokhale (G32) | Wikipedia/Wikimedia — vintage postcard portrait |
| `g34-chittaranjan-das.jpg` | Chittaranjan Das (G34) | oldindianphotos.in — archival portrait |
| `g34-motilal-nehru.jpg` | Motilal Nehru (G34) | Wikimedia Commons, `MotilalNehru.jpg` |
| `g59-sachin.jpg` | Sachin Tendulkar (G59) | Getty Images — NatWest Series, The Oval, 2002 |
| `g60-dinkar.jpg` | Ramdhari Singh Dinkar (G60) | thefamouspeople.com — B&W portrait |
| `g61-birsa-munda.jpg` | Birsa Munda (G61) | *India Today* republication of the famous 1912 photograph |
| `g65-tagore.jpg` | Rabindranath Tagore (G65) | oldindianphotos.in — archival portrait |
| `g78-mammootty.jpg` | Mammootty (G78) | Wikipedia/Wikimedia — cropped portrait |
| `g78-kartik-aaryan.jpg` | Kartik Aaryan (G78) | *Hindustan Times* — *Chandu Champion* first look |
| `g79-anant-nag.jpg` | Anant Nag (G79) | Wikimedia Commons (Padma Bhushan investiture) |
| `g80-curzon.jpg` | Lord Curzon (G80) | Getty Images — viceregal robes, c. 1905 |
| `g86-swaminathan.webp` | M. S. Swaminathan (G86) | *Frontline* (The Hindu) — at agrobiodiversity congress, 2019 |
| `g97-shubhanshu-shukla.jpg` | Shubhanshu Shukla (G97) | *Indian Express* — in Axiom suit |
| `g99-malviya.jpg` | Madan Mohan Malviya (G99) | *Encyclopædia Britannica* portrait |
| `g101-shaukat-ali.jpg` | Shaukat Ali (G101) | Wikimedia Commons (`Mshaukat.jpg`) |
| `g109-nehru.jpg` | Jawaharlal Nehru (G109) | News18 photogallery — 1906 portrait |
| `g121-naoroji.jpg` | Dadabhai Naoroji (G121) | Wikimedia Commons, `Dadabhai Naoroji, 1892.jpg` |

Rejected during selection (honest list): a Getty Nehru portrait
carrying a visible watermark band (replaced by the clean 1906
portrait above); the *Chandu Champion* poster (text-heavy — replaced
by the first-look portrait still); an Ali-brothers street photo, a
fan-art wallpaper, and a stock-agency Birsa statue shot; an entire
first search for Motilal Nehru that returned only Jawaharlal images
(a retried search found the Commons Motilal portrait).

## Mapping — question → anchor

| Question(s) | Anchor type | File(s) |
|---|---|---|
| G1 | India map, Telangana highlighted | `maps/g1-khelo-telangana.svg` |
| G2 | World map, Japan + Nagoya pin | `maps/g2-nagoya.svg` |
| G3 | Photo | `persons/g3-rybakina.jpg` |
| G6 | India map, Haryana + Jind/Sonipat pins | `maps/g6-hydrogen-train.svg` |
| G7 | India map, Delhi pin | `maps/g7-ai-summit-delhi.svg` |
| G10 | Photo | `persons/g10-anuj-shrivastava.jpg` |
| G11 | World map (Singapore) + photo | `maps/g11-singapore.svg`, `persons/g11-gukesh.jpg` |
| G16, G17 | Photos | `persons/g16-rajkumar-goyal.jpg`, `persons/g17-sanjay-malhotra.jpg` |
| G18 | India map, Kerala + Kochi pin | `maps/g18-vikrant-kochi.svg` |
| G24 | India map, Puducherry pin | `maps/g24-puducherry.svg` |
| G25 | India map, six council states | `maps/g25-council-states.svg` |
| G29 | India map, Bihar | `maps/g29-bihar-panchayat.svg` |
| G32 | India map (Pune pin) + photo | `maps/g32-sis-pune.svg`, `persons/g32-gokhale.jpg` |
| G34 | Photos ×2 | `persons/g34-chittaranjan-das.jpg`, `persons/g34-motilal-nehru.jpg` |
| G38 | India map, schematic soil belt | `maps/g38-black-soil.svg` |
| G39 | World map, Sri Lanka | `maps/g39-sri-lanka.svg` |
| G41 | India map, Western Ghats (schematic) + NE | `maps/g41-evergreen.svg` |
| G43 | World map, Brazil + Congo | `maps/g43-equator-af.svg` |
| G44 | India map, Chhattisgarh + Kanger pin | `maps/g44-kanger.svg` |
| G45 | India map, Andaman & Nicobar | `maps/g45-jarawa.svg` |
| G46 | India map, Bihar + Hajipur pin | `maps/g46-gandak.svg` |
| G56 | India map, Jammu & Kashmir | `maps/g56-bhand-jk.svg` |
| G57 | India map, Tamil Nadu | `maps/g57-tamil-classical.svg` |
| G59 | Photo | `persons/g59-sachin.jpg` |
| G60 | India map (Bihar) + photo | `maps/g60-dinkar-bihar.svg`, `persons/g60-dinkar.jpg` |
| G61 | India map (Jharkhand) + photo | `maps/g61-birsa.svg`, `persons/g61-birsa-munda.jpg` |
| G64 | India map, Uttar Pradesh | `maps/g64-up-agrivoltaic.svg` |
| G65 | Photo | `persons/g65-tagore.jpg` |
| G66 | India map, Tamil Nadu + Chidambaram pin | `maps/g66-chidambaram.svg` |
| G75 | India map, Bihar | `maps/g75-bihar-density.svg` |
| G78 | Photos ×2 | `persons/g78-mammootty.jpg`, `persons/g78-kartik-aaryan.jpg` |
| G79, G80, G86 | Photos | `persons/g79-anant-nag.jpg`, `persons/g80-curzon.jpg`, `persons/g86-swaminathan.webp` |
| G83 | India map, Odisha + Chilika pin | `maps/g83-chilika.svg` |
| G85 | India map, UP + Gorakhpur pin | `maps/g85-chauri-chaura.svg` |
| G90 | World map, USA + San Francisco pin | `maps/g90-san-francisco.svg` |
| G92 | India map, Maharashtra + Mumbai pin | `maps/g92-prarthana-mumbai.svg` |
| G94 | India map, HP + Sikkim, 4 pass pins | `maps/g94-passes.svg` |
| G96 | India map, Buddha-life pins (★ Sarnath) | `maps/g96-buddha-places.svg` |
| G97, G99, G101 | Photos | `persons/g97-shubhanshu-shukla.jpg`, `persons/g99-malviya.jpg`, `persons/g101-shaukat-ali.jpg` |
| G103 | India map, Haryana + Panipat pin | `maps/g103-panipat.svg` |
| G109 | India map (Lahore pin) + photo | `maps/g109-lahore.svg`, `persons/g109-nehru.jpg` |
| G111 | India map, Godavari course (schematic) | `maps/g111-godavari.svg` |
| G115 | India map, Jharkhand + Bhognadih pin | `maps/g115-santhal.svg` |
| G121 | World map (London) + photo | `maps/g121-london.svg`, `persons/g121-naoroji.jpg` |
| G125 | India map, Maharashtra | `maps/g125-khelo-maharashtra.svg` |
| R1 | India map, Bihar + Gaya pin | `maps/r1-gaya.svg` |
| R3 | India map, Karnataka + Maski pin | `maps/r3-maski.svg` |
| R5 | India map, Goa | `maps/r5-goa.svg` |
| R18 | India map extended south, Malé pin | `maps/r18-male.svg` |

Caption-only anchors (no image — verbal hooks for confusable facts):
G14 (23 Aug = Chandrayaan-3 landing), G21 (61st = 21→18 in one stride),
G26 (360, the never-used emergency), G47 (Brundtland one-liner),
G62 (peacetime Ashoka–Kirti–Shaurya), G68/G69/G70 (Ctrl+S / Ctrl+A /
F12 key mnemonics), G81 (Tocopherol ≈ touch/skin → E),
G105 (MPC 3+3), R9 (0.01 °C triple point).

**Totals:** 65 anchored questions · 62 images (40 maps + 22 photos) ·
11 caption-only hooks.
