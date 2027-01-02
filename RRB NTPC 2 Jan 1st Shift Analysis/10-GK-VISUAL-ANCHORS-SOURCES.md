# 10 · GK — visual-anchor sources (maps & photographs)

Companion to `07-GK-MCQs-SOLUTIONS.md`. GK facts are mostly *recall*, not
computation, so — unlike `05`/`06` — no solving methods are needed here.
Instead, 101 of the 145 questions now carry a **visual anchor**
inside the dropdown: a locator map (India/world), a photograph, or a
diagram, plus a one-line caption — the visual hook to picture when the
fact is asked. (Batch 2 dropped the repetitive "Memory anchor:" label
from every caption; the caption text alone now stands.) (Batch 3, GK only: key Hindi terms inside the English captions carry
a bracketed Devanagari gloss on first mention — e.g. Chena (चेना) —
purely as a pronunciation aid matching the word forms of the
Hindi-medium question paper. Full Hindi caption sentences were tried
and removed at the learner's direction: the goal is pronunciation of
the terms, not reading Hindi sentences.) This file records where every image
came from. Nothing in `07`'s questions, options, answers or one-line
solutions was changed by adding anchors (audit: insertions only).

Assets live in `assets/gk-anchors/`:
`maps/` (43 SVGs) · `persons/` (31 photographs) · `photos/`
(28 photographs/diagrams) · `diagrams/` (10 schematic SVGs, batch 4) · `data/` (trimmed boundary GeoJSON)
· `generate_gk_maps.py` · `insert_anchors.py` (batch 1) ·
`insert_more_anchors.py` (batch 2) · `insert_more_anchors2.py` (batch 4) ·
`generate_gk_diagrams.py` (batch 4 schematics).

## Maps — how they were made

All 43 maps are drawn programmatically as SVG (no raster scan or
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

**Whole-world preview (batch 2, learner request):** every world map now
uses the full-world frame (−180°…180°, −58°…74°) with the country
highlighted and the place pinned **in context** — no zoomed country
crops, so the learner sees where the country actually sits. (Batch 1's
per-country zoom boxes were removed; Singapore has no separate polygon
in the simplified Natural Earth data, so its map is carried by the pin
at the tip of the Malay Peninsula, and the two Congos were matched to
the data's exact feature names; G40's seasonal wind arrows are hand-drawn schematics, labelled as such.)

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
| `g33-tilak.jpg` | Bal Gangadhar Tilak (G33) | Vintage lithograph portrait (red turban) via web image search, 2 Jan 2027 |
| `g36-lord-north.jpg` | Lord North (G36) | Portrait painting (gold-embroidered robes) via web image search |
| `g37-canning.jpg` | Lord Canning (G37) | Portrait engraving via web image search |
| `g48-adam-smith.jpg` | Adam Smith (G48) | The Muir portrait via web image search |
| `g85-gandhi.jpg` | Mahatma Gandhi (G85) | Wikipedia/Wikimedia — B&W studio portrait |
| `g92-atmaram.jpg` | Dr Atmaram Pandurang (G92) | Archival oval portrait (clean crop) via web image search |
| `g122-bankim.jpg` | Bankim Chandra Chatterjee (G122) | B&W photograph (striped turban) via web image search |
| `r17-marshall.jpg` | Chief Justice John Marshall (R17) | Portrait painting via Wikimedia/web image search |
| `g47-brundtland.jpg` | Gro Harlem Brundtland (G47) | SDG Academy (UN) portrait via web image search |

Rejected during selection (honest list): a Getty Nehru portrait
carrying a visible watermark band (replaced by the clean 1906
portrait above); the *Chandu Champion* poster (text-heavy — replaced
by the first-look portrait still); an Ali-brothers street photo, a
fan-art wallpaper, and a stock-agency Birsa statue shot; an entire
first search for Motilal Nehru that returned only Jawaharlal images
(a retried search found the Commons Motilal portrait).

## Photographs & diagrams — batch 2 (`photos/`)

Same selection rule: every file opened and viewed before use; no
AI-generated "person" images. `g30-harsha.jpg` is explicitly an
**artist's depiction** — no authentic likeness of Harshavardhana
survives, and none is claimed.

| File in `photos/` | Subject (question) | Source |
|---|---|---|
| `g13-poshan.jpg` | Schoolchildren at the mid-day meal (G13) | Web image search, 2 Jan 2027 (clean, unwatermarked frame) |
| `g14-chandrayaan.jpg` | Vikram lander on the Moon (G14) | ISRO — photographed by the Pragyan rover |
| `g19-samarth.jpg` | ICGS Samarth at sea (G19) | Indian Coast Guard / Wikimedia |
| `g26-constitution.jpg` | *The Constitution of India* book (G26) | Buddham Publishers, Jaipur (credit printed on the cover itself) |
| `g27-parliament.jpg` | New Parliament House, aerial (G27) | Web image search (new triangular block; old circular chamber behind) |
| `g30-harsha.jpg` | Harshavardhana (G30) | Artist's depiction (no contemporary likeness exists) |
| `g42-gopuram.jpg` | Meenakshi Temple gopuram (G42) | Web image search (clean frame; a watermarked Shutterstock variant was rejected) |
| `g53-sodium.png` | Na/Li/K jars in kerosene (G53) | teachoo.com labelled diagram |
| `g58-aryabhatta.webp` | Aryabhata satellite assembly (G58) | Historic 1970s assembly photograph via web image search |
| `g62-ashoka-chakra.png` | Ashoka Chakra medal, both faces (G62) | Web image search (clean medal PNG) |
| `g74-unix.jpg` | Thompson & Ritchie at a PDP-11 (G74) | Bell Labs, 1972 (Computer History Museum photo) |
| `g77-nfa.jpg` | National Film Awards ceremony (G77) | Press Information Bureau (PIB) ceremony photograph |
| `g95-stomata.jpg` | Leaf stomata micrographs (G95) | University microscopy figure (3 panels) |
| `g105-rbi.jpg` | RBI tower, Mumbai (G105) | Wikimedia Commons |
| `g112-concave-lens.jpg` | Concave-lens ray diagram (G112) | OpenStax / LibreTexts textbook figure |
| `g114-dunagiri.jpg` | INS Dunagiri (F36) at sea (G114) | *Naval News* photograph |
| `g115-sidhu-kanhu.jpg` | Sidhu–Kanhu statues (G115) | Statues newly unveiled — news photograph via web image search |
| `g117-tolkappiyam.jpg` | Tolkappiyam palm-leaf manuscript (G117) | Wikimedia Commons |

Batch-2 rejections: a colour Bankim poster carrying text and a
publisher logo (replaced by the clean B&W photograph above); cartoon
and AI-style poster illustrations for Harshavardhana (replaced by the
labelled artist's depiction); a Shutterstock-watermarked Meenakshi
frame; and modern miniature "portraits" of Todarmal, for which no
authentic likeness exists — that question stays unanchored by image.

Batch-4 photographs (added to `photos/`; each viewed before use):

| File in `photos/` | Subject (question) | Source |
|---|---|---|
| `g9-hpv.jpg` | HPV vaccination (G9) | *Cancer World* magazine (in-image credit: Atul Loke) |
| `g21-evm.jpg` | Inked voting fingers (G21) | Getty Images via web image search |
| `g35-upsc.jpg` | UPSC building & signboard (G35) | Getty Images via web image search |
| `g63-saras.png` | Saras Mela stall (G63) | Press Information Bureau (PIB) |
| `g81-vitamin-e.jpg` | Sunflower seeds (G81) | *Health* magazine (health.com) |
| `g87-pop-test.png` | Hydrogen pop-test diagram (G87) | SaveMyExams educational diagram |
| `g124-cotton.jpg` | Cotton picking, Maharashtra (G124) | Getty Images via web image search |
| `r6-freight.jpg` | DFCCIL freight train (R6) | *Indian Express* (DFCCIL image) |
| `r10-meissner.jpg` | Magnet levitating over a superconductor (R10) | ScienceNotes.org |
| `r11-thermometer.jpg` | Laboratory thermometer (R11) | Pexels (free stock) |

Batch-4 rejections: all Ayushman-card candidates (blog sample graphics
carrying publisher branding, and one garbled AI-style card); all ICC
T20 trophy shots (visible Getty credit bands); the credit-banded
Getty and watermarked Dreamstime UPSC frames; worksheet/Scribd pages
for the hydrogen pop test; a Dreamstime-watermarked thermometer; and
an AI-art-CDN almonds image for vitamin E.

## Schematic diagrams — batch 4 (`diagrams/`)

Original hand-coded SVG schematics (`generate_gk_diagrams.py`), each
labelled "(schematic)" in its title; geometry is illustrative, not
measured. Key Hindi terms in labels carry bracketed Devanagari glosses.

| File in `diagrams/` | Shows (question) |
|---|---|
| `g68-ctrl-s.svg` | Ctrl + S keycaps (G68) |
| `g69-ctrl-a.svg` | Ctrl + A keycaps (G69) |
| `g70-f12.svg` | F12 keycap (G70) |
| `r9-triple-point.svg` | Water phase diagram; triple point 0.01 °C (R9) |
| `g100-eye.svg` | Eye: image forms on the retina (G100) |
| `g54-ribosome.svg` | Cell with ribosomes (G54) |
| `g106-troposphere.svg` | Atmosphere layers; weather in the troposphere (G106) |
| `g71-kernel.svg` | OS layers with the kernel core (G71) |
| `g73-worksheet.svg` | Worksheet rows × columns; cell C3 (G73) |
| `g104-url.svg` | Browser address bar; URL highlighted (G104) |

## Mapping — question → anchor

| Question(s) | Anchor type | File(s) |
|---|---|---|
| G1 | India map, Telangana highlighted | `maps/g1-khelo-telangana.svg` |
| G2 | World map, Japan + Nagoya pin | `maps/g2-nagoya.svg` |
| G3 | Photo | `persons/g3-rybakina.jpg` |
| G6 | India map, Haryana + Jind/Sonipat pins | `maps/g6-hydrogen-train.svg` |
| G7 | India map, Delhi pin | `maps/g7-ai-summit-delhi.svg` |
| G9 | Photo: HPV vaccination | `photos/g9-hpv.jpg` |
| G10 | Photo | `persons/g10-anuj-shrivastava.jpg` |
| G11 | World map (Singapore) + photo | `maps/g11-singapore.svg`, `persons/g11-gukesh.jpg` |
| G13 | Photo: mid-day meal (PM Poshan) | `photos/g13-poshan.jpg` |
| G14 | Photo: Chandrayaan-3 lander on the Moon | `photos/g14-chandrayaan.jpg` |
| G15 | India map, Andhra Pradesh + Rambilli pin | `maps/g15-varsha.svg` |
| G19 | Photo: ICGS Samarth at sea | `photos/g19-samarth.jpg` |
| G21 | Photo: inked voting fingers | `photos/g21-evm.jpg` |
| G22 | World map, Ireland + Dublin pin | `maps/g22-ireland.svg` |
| G16, G17 | Photos | `persons/g16-rajkumar-goyal.jpg`, `persons/g17-sanjay-malhotra.jpg` |
| G18 | India map, Kerala + Kochi pin | `maps/g18-vikrant-kochi.svg` |
| G24 | India map, Puducherry pin | `maps/g24-puducherry.svg` |
| G25 | India map, six council states | `maps/g25-council-states.svg` |
| G26 | Photo: Constitution book (Ambedkar cover) | `photos/g26-constitution.jpg` |
| G27 | Photo: New Parliament House (aerial) | `photos/g27-parliament.jpg` |
| G29 | India map, Bihar | `maps/g29-bihar-panchayat.svg` |
| G30 | Artist's depiction: Harshavardhana | `photos/g30-harsha.jpg` |
| G33 | Photo: Bal Gangadhar Tilak | `persons/g33-tilak.jpg` |
| G32 | India map (Pune pin) + photo | `maps/g32-sis-pune.svg`, `persons/g32-gokhale.jpg` |
| G34 | Photos ×2 | `persons/g34-chittaranjan-das.jpg`, `persons/g34-motilal-nehru.jpg` |
| G35 | Photo: UPSC building & signboard | `photos/g35-upsc.jpg` |
| G36 | Photo: Lord North | `persons/g36-lord-north.jpg` |
| G37 | Photo: Lord Canning | `persons/g37-canning.jpg` |
| G38 | India map, schematic soil belt | `maps/g38-black-soil.svg` |
| G39 | World map, Sri Lanka | `maps/g39-sri-lanka.svg` |
| G40 | World map, West Africa + schematic wind arrows | `maps/g40-africa-monsoon.svg` |
| G41 | India map, Western Ghats (schematic) + NE | `maps/g41-evergreen.svg` |
| G42 | Photo: Meenakshi Temple gopuram | `photos/g42-gopuram.jpg` |
| G43 | World map, Brazil + Congo | `maps/g43-equator-af.svg` |
| G44 | India map, Chhattisgarh + Kanger pin | `maps/g44-kanger.svg` |
| G45 | India map, Andaman & Nicobar | `maps/g45-jarawa.svg` |
| G46 | India map, Bihar + Hajipur pin | `maps/g46-gandak.svg` |
| G47 | Photo | `persons/g47-brundtland.jpg` |
| G48 | Photo: Adam Smith | `persons/g48-adam-smith.jpg` |
| G53 | Diagram: metals in kerosene jars | `photos/g53-sodium.png` |
| G54 | Schematic diagram: cell & ribosomes | `diagrams/g54-ribosome.svg` |
| G56 | India map, Jammu & Kashmir | `maps/g56-bhand-jk.svg` |
| G57 | India map, Tamil Nadu | `maps/g57-tamil-classical.svg` |
| G58 | Photo: Aryabhata satellite (1970s assembly) | `photos/g58-aryabhatta.webp` |
| G59 | Photo | `persons/g59-sachin.jpg` |
| G60 | India map (Bihar) + photo | `maps/g60-dinkar-bihar.svg`, `persons/g60-dinkar.jpg` |
| G61 | India map (Jharkhand) + photo | `maps/g61-birsa.svg`, `persons/g61-birsa-munda.jpg` |
| G63 | Photo: Saras Mela stall (PIB) | `photos/g63-saras.png` |
| G62 | Photo: Ashoka Chakra medal | `photos/g62-ashoka-chakra.png` |
| G64 | India map, Uttar Pradesh | `maps/g64-up-agrivoltaic.svg` |
| G65 | Photo | `persons/g65-tagore.jpg` |
| G66 | India map, Tamil Nadu + Chidambaram pin | `maps/g66-chidambaram.svg` |
| G68 | Schematic diagram: Ctrl + S keys | `diagrams/g68-ctrl-s.svg` |
| G69 | Schematic diagram: Ctrl + A keys | `diagrams/g69-ctrl-a.svg` |
| G70 | Schematic diagram: F12 key | `diagrams/g70-f12.svg` |
| G71 | Schematic diagram: OS layers & kernel | `diagrams/g71-kernel.svg` |
| G73 | Schematic diagram: worksheet grid | `diagrams/g73-worksheet.svg` |
| G74 | Photo: Thompson & Ritchie with PDP-11 (Unix) | `photos/g74-unix.jpg` |
| G75 | India map, Bihar | `maps/g75-bihar-density.svg` |
| G77 | Photo: National Film Awards ceremony | `photos/g77-nfa.jpg` |
| G78 | Photos ×2 | `persons/g78-mammootty.jpg`, `persons/g78-kartik-aaryan.jpg` |
| G79, G80, G86 | Photos | `persons/g79-anant-nag.jpg`, `persons/g80-curzon.jpg`, `persons/g86-swaminathan.webp` |
| G81 | Photo: sunflower seeds (vitamin E) | `photos/g81-vitamin-e.jpg` |
| G87 | Diagram: hydrogen pop test | `photos/g87-pop-test.png` |
| G83 | India map, Odisha + Chilika pin | `maps/g83-chilika.svg` |
| G85 | India map (UP + Gorakhpur pin) + photo | `maps/g85-chauri-chaura.svg`, `persons/g85-gandhi.jpg` |
| G90 | World map, USA + San Francisco pin | `maps/g90-san-francisco.svg` |
| G92 | India map (Maharashtra + Mumbai pin) + photo | `maps/g92-prarthana-mumbai.svg`, `persons/g92-atmaram.jpg` |
| G94 | India map, HP + Sikkim, 4 pass pins | `maps/g94-passes.svg` |
| G95 | Micrographs: leaf stomata | `photos/g95-stomata.jpg` |
| G96 | India map, Buddha-life pins (★ Sarnath) | `maps/g96-buddha-places.svg` |
| G97, G99, G101 | Photos | `persons/g97-shubhanshu-shukla.jpg`, `persons/g99-malviya.jpg`, `persons/g101-shaukat-ali.jpg` |
| G100 | Schematic diagram: human eye & retina | `diagrams/g100-eye.svg` |
| G103 | India map, Haryana + Panipat pin | `maps/g103-panipat.svg` |
| G104 | Schematic diagram: browser URL bar | `diagrams/g104-url.svg` |
| G105 | Photo: RBI tower, Mumbai | `photos/g105-rbi.jpg` |
| G106 | Schematic diagram: atmosphere layers | `diagrams/g106-troposphere.svg` |
| G109 | India map (Lahore pin) + photo | `maps/g109-lahore.svg`, `persons/g109-nehru.jpg` |
| G111 | India map, Godavari course (schematic) | `maps/g111-godavari.svg` |
| G112 | Diagram: concave-lens rays | `photos/g112-concave-lens.jpg` |
| G114 | Photo: INS Dunagiri at sea | `photos/g114-dunagiri.jpg` |
| G115 | India map (Jharkhand + Bhognadih pin) + photo | `maps/g115-santhal.svg`, `photos/g115-sidhu-kanhu.jpg` |
| G117 | Photo: Tolkappiyam palm-leaf manuscript | `photos/g117-tolkappiyam.jpg` |
| G121 | World map (London) + photo | `maps/g121-london.svg`, `persons/g121-naoroji.jpg` |
| G122 | Photo: Bankim Chandra Chatterjee | `persons/g122-bankim.jpg` |
| G124 | Photo: cotton picking | `photos/g124-cotton.jpg` |
| G125 | India map, Maharashtra | `maps/g125-khelo-maharashtra.svg` |
| R1 | India map, Bihar + Gaya pin | `maps/r1-gaya.svg` |
| R3 | India map, Karnataka + Maski pin | `maps/r3-maski.svg` |
| R5 | India map, Goa | `maps/r5-goa.svg` |
| R6 | Photo: DFCCIL freight train | `photos/r6-freight.jpg` |
| R9 | Schematic diagram: water phase diagram | `diagrams/r9-triple-point.svg` |
| R10 | Photo: Meissner levitation | `photos/r10-meissner.jpg` |
| R11 | Photo: laboratory thermometer (Pexels) | `photos/r11-thermometer.jpg` |
| R17 | Photo: Chief Justice John Marshall | `persons/r17-marshall.jpg` |
| R18 | India map extended south, Malé pin | `maps/r18-male.svg` |

Caption-only anchors: none remain — batch 4 gave every former
caption-only question an image (G21, G40, G47, G68/G69/G70, G81, R9). G14, G26, G62 and G105 were caption-only in
batch 1; batch 2 added photographs to them (rows above).

**Totals:** 101 anchored questions · 112 images (43 maps + 31 person
photographs + 28 photographs/diagrams + 10 schematic diagrams) ·
0 caption-only hooks.
