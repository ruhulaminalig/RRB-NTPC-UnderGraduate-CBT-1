#!/usr/bin/env python3
"""GK anchor batch 4 (learner request: more images wherever required).

Inserts ONE new image + bare caption into each listed question's
dropdown (just before </details>). Two groups:
  * 15 previously unanchored questions (G9, G22, G35, G54, G63, G71,
    G73, G87, G100, G104, G106, G124, R6, R10, R11);
  * the 8 caption-only questions upgraded with an image (G21, G40,
    G47, G68, G69, G70, G81, R9) — their existing captions stay.

Assets: whole-world locator maps (generate_gk_maps.py), original
schematic diagrams (generate_gk_diagrams.py, in diagrams/), and
viewed web photographs (provenance in ../../10-GK-VISUAL-ANCHORS-SOURCES.md).
Captions follow batch-3 style: English + bracketed Devanagari glosses
for Hindi terms (pronunciation aid; NO Hindi sentences, NO label).

Run once; refuses to run twice. Insertions only.
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "..", "..", "07-GK-MCQs-SOLUTIONS.md")
ROOT = os.path.join(HERE, "..", "..")

M = "assets/gk-anchors/maps/"
P = "assets/gk-anchors/persons/"
PH = "assets/gk-anchors/photos/"
D = "assets/gk-anchors/diagrams/"

# qid -> (relpath, alt, caption)
NEW = {
    "G9": (PH + "g9-hpv.jpg", "A girl receiving the HPV vaccine",
           "The HPV (एचपीवी) vaccine being given — under the national drive, girls aged 14 receive a single dose of Gardasil-4 (गार्डासिल-4)."),
    "G22": (M + "g22-ireland.svg", "Whole-world map with Ireland highlighted and Dublin pinned",
            "Directive Principles of State Policy (राज्य के नीति निर्देशक तत्व) — Part IV borrowed from Ireland (आयरलैंड); the pin is Dublin (डबलिन)."),
    "G35": (PH + "g35-upsc.jpg", "Union Public Service Commission building, New Delhi",
            "The Union Public Service Commission (संघ लोक सेवा आयोग) — provision for a Public Service Commission (लोक सेवा आयोग) was first made in the Government of India Act, 1919."),
    "G54": (D + "g54-ribosome.svg", "Schematic animal cell with ribosome dots in the cytoplasm",
            "Ribosomes (राइबोसोम) — the cell's protein-synthesis sites, shown as red dots scattered through the cytoplasm (कोशिका-द्रव्य) (schematic)."),
    "G63": (PH + "g63-saras.png", "A Saras Mela stall with rural women artisans",
            "A Saras Mela (सरस मेला) stall — the fair of rural women self-help groups (स्वयं सहायता समूह) and artisans."),
    "G71": (D + "g71-kernel.svg", "Schematic stack of OS layers with the kernel highlighted",
            "The kernel (कर्नेल) is the core of the operating system (ऑपरेटिंग सिस्टम) — it manages the hardware (हार्डवेयर) for every program (schematic)."),
    "G73": (D + "g73-worksheet.svg", "Schematic spreadsheet grid with rows and columns",
            "A worksheet (वर्कशीट) arranges data in rows (पंक्तियाँ) and columns (स्तंभ) of cells (कोशिकाएँ) for calculation (गणना) — spreadsheet work (schematic)."),
    "G87": (PH + "g87-pop-test.png", "Diagram of the hydrogen pop test with a burning splint",
            "The hydrogen (हाइड्रोजन) 'pop test' — a lighted splint at the tube's mouth burns with a squeaky pop (पॉप) (diagram: SaveMyExams)."),
    "G100": (D + "g100-eye.svg", "Schematic human eye with rays converging on the retina",
             "Rays from the object pass through the lens (लेंस) and the image forms on the retina (रेटिना) — the screen at the back of the eye (schematic)."),
    "G104": (D + "g104-url.svg", "Schematic browser window with the URL highlighted in the address bar",
             "URL (यूआरएल) = Uniform Resource Locator — the address (पता) of a web page, shown in the browser's address bar (schematic)."),
    "G106": (D + "g106-troposphere.svg", "Schematic atmosphere layers with clouds in the troposphere",
             "All weather — clouds (बादल), rain (वर्षा) and storms (तूफ़ान) — happens in the troposphere (क्षोभमंडल), the lowest layer (schematic)."),
    "G124": (PH + "g124-cotton.jpg", "A woman picking cotton bolls in a cotton field",
             "Cotton (कपास) picking — the 2026 Kapas Kranti Mission (कपास क्रांति मिशन) aims to raise cotton productivity and quality."),
    "R6": (PH + "r6-freight.jpg", "DFCCIL freight train with container wagons (Indian Express photo)",
           "A dedicated freight corridor (डेडिकेटेड फ्रेट कॉरिडोर) train — DFCCIL (डीएफसीसीआईएल) was incorporated in October 2006 under the Companies Act, 1956 (कंपनी अधिनियम, 1956)."),
    "R10": (PH + "r10-meissner.jpg", "A magnet levitating over a superconductor (Meissner effect)",
            "Meissner effect (माइसनर प्रभाव) — a superconductor (अतिचालक) expels the magnetic field, so the magnet levitates (उत्तोलन) above it."),
    "R11": (PH + "r11-thermometer.jpg", "A laboratory glass thermometer (Pexels photo)",
            "A laboratory thermometer (प्रयोगशाला तापमापी) — typically marked from −10 °C to 110 °C."),
    # upgrades: caption-only -> +image
    "G21": (PH + "g21-evm.jpg", "Women voters showing ink-marked fingers after voting",
            "Voting (मतदान) ink on the finger after casting a ballot — the 61st Amendment (61वाँ संशोधन) lowered the voting age from 21 to 18."),
    "G40": (M + "g40-africa-monsoon.svg", "Whole-world map with West Africa highlighted and schematic seasonal wind arrows",
            "African monsoon (अफ़्रीकी मानसून) = seasonal reversal (मौसमी दिशा-परिवर्तन) of winds: moist south-westerlies (दक्षिण-पश्चिमी) in July, dry north-easterlies (उत्तर-पूर्वी) in January (schematic arrows)."),
    "G47": (P + "g47-brundtland.jpg", "Gro Harlem Brundtland portrait (SDG Academy)",
            "Gro Harlem Brundtland (ग्रो हार्लेम ब्रुंडटलैंड) — the 1987 Brundtland Report (ब्रुंडटलैंड रिपोर्ट) defined sustainable development (सतत विकास)."),
    "G68": (D + "g68-ctrl-s.svg", "Schematic keycaps Ctrl + S",
            "Hold Ctrl (कंट्रोल) and press S (एस) together — the two keys of Save (सेव) (schematic)."),
    "G69": (D + "g69-ctrl-a.svg", "Schematic keycaps Ctrl + A",
            "Hold Ctrl (कंट्रोल) and press A (ए) together — Select All (सब चुनें) at once (schematic)."),
    "G70": (D + "g70-f12.svg", "Schematic keycap F12",
            "The F12 (एफ12) key — opens Save As (सेव ऐज़), saving under a new name (schematic)."),
    "G81": (PH + "g81-vitamin-e.jpg", "Sunflower seeds close-up (Health.com photo)",
            "Sunflower seeds (सूरजमुखी के बीज) — among the richest sources of vitamin E (विटामिन E), the 'touch'/skin vitamin."),
    "R9": (D + "r9-triple-point.svg", "Schematic phase diagram of water with the triple point marked",
           "Phase diagram (प्रावस्था आरेख) — at 0.01 °C, ice (बर्फ़), liquid water (द्रव जल) and vapour (वाष्प) coexist at the triple point (त्रि-बिंदु), marked red (schematic)."),
}


def main():
    text = open(MD, encoding="utf-8").read()
    if "g22-ireland.svg" in text and "g68-ctrl-s.svg" in text:
        print("ABORT: batch 4 already applied.", file=sys.stderr)
        return 1
    for qid, (rel, _alt, _cap) in NEW.items():
        if not os.path.isfile(os.path.join(ROOT, rel)):
            print(f"ABORT: missing asset {rel} (for {qid})", file=sys.stderr)
            return 1

    lines = text.split("\n")
    out = []
    done = []
    current = None
    for ln in lines:
        m = re.match(r"\*\*([GR]\d+)\.\*\*", ln)
        if m:
            current = m.group(1)
        if ln.strip() == "</details>" and current in NEW:
            rel, alt, caption = NEW[current]
            while out and out[-1] == "":
                out.pop()
            out.append("")
            out.append(f"![{alt}]({rel})")
            out.append("")
            out.append(caption)
            out.append("")
            done.append(current)
            current = None
        out.append(ln)

    missing = [q for q in NEW if q not in done]
    if missing:
        print(f"ABORT: no dropdown closed for {missing}", file=sys.stderr)
        return 1
    open(MD, "w", encoding="utf-8").write("\n".join(out))
    print(f"batch 4 anchored {len(done)} questions ({len(NEW)} new images)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
