#!/usr/bin/env python3
"""Second anchor pass for ../../07-GK-MCQs-SOLUTIONS.md.

1. Strips the repetitive "**Memory anchor:**" label everywhere (the
   caption text stays; the label was understood to be redundant).
2. Inserts NEW anchors: image embed(s) + bare caption line inside the
   question's dropdown, just before </details>. For G14/G115 (already
   caption-anchored) the new photo goes above the existing caption.

Run once; refuses to run twice. Assets must already exist on disk.
Provenance: ../../10-GK-VISUAL-ANCHORS-SOURCES.md.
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

# qid -> {"images": [(rel, alt)], "caption": str|None, "above": bool}
NEW = {
    "G13": {"images": [(PH + "g13-poshan.jpg", "Schoolchildren eating their mid-day meal")],
            "caption": "PM Poshan in action — schoolchildren at their mid-day meal. The old name 'Mid-Day Meal' is now PM Poshan."},
    "G15": {"images": [(M + "g15-varsha.svg", "Map of India with Andhra Pradesh highlighted and Rambilli pinned")],
            "caption": "Pin the name to the coast: Project Varsha's nuclear-submarine base (INS Varsha) sits at Rambilli, south of Visakhapatnam in Andhra Pradesh."},
    "G19": {"images": [(PH + "g19-samarth.jpg", "ICGS Samarth offshore patrol vessel at sea")],
            "caption": "ICGS Samarth at sea — the Samarth/Sarthak class are Coast Guard offshore patrol vessels, not Navy ships."},
    "G26": {"images": [(PH + "g26-constitution.jpg", "The Constitution of India book, pictured with Dr B. R. Ambedkar")],
            "caption": "The Constitution of India, pictured with Dr B. R. Ambedkar — Article 360's financial emergency has never been proclaimed, unlike Articles 352/356."},
    "G27": {"images": [(PH + "g27-parliament.jpg", "New Parliament House, New Delhi (old circular building behind)")],
            "caption": "The new Parliament House in New Delhi (the old circular chamber behind it) — Parliament = President + Lok Sabha + Rajya Sabha."},
    "G30": {"images": [(PH + "g30-harsha.jpg", "Artist's depiction of Emperor Harshavardhana")],
            "caption": "An artist's depiction of Harshavardhana — crowned 'Sakalottarapathanatha', lord of the entire North."},
    "G33": {"images": [(P + "g33-tilak.jpg", "Bal Gangadhar Tilak in red turban (vintage lithograph)")],
            "caption": "Lokmanya Tilak in his red pagdi — his Home Rule League began in April 1916; Annie Besant's followed that September."},
    "G36": {"images": [(P + "g36-lord-north.jpg", "Lord North portrait")],
            "caption": "Lord North, Britain's prime minister when the Regulating Act passed in 1773 to rein in the East India Company."},
    "G37": {"images": [(P + "g37-canning.jpg", "Lord Canning portrait engraving")],
            "caption": "Lord Canning, Governor-General in the era of the General Service (Enlistment) Act, 1856–57."},
    "G42": {"images": [(PH + "g42-gopuram.jpg", "The gopuram of Meenakshi Temple, Madurai")],
            "caption": "A Dravidian gopuram up close — Meenakshi Temple, Madurai. The gopuram is the monumental entrance tower; the vimana crowns the sanctum."},
    "G48": {"images": [(P + "g48-adam-smith.jpg", "Adam Smith portrait (the Muir portrait)")],
            "caption": "Adam Smith — The Wealth of Nations (1776) founded modern economics."},
    "G53": {"images": [(PH + "g53-sodium.png", "Sodium, lithium and potassium jars immersed in kerosene oil (labelled)")],
            "caption": "Sodium (left jar) resting in kerosene — soft enough to cut with a knife, and kept in oil because it reacts with air and water."},
    "G58": {"images": [(PH + "g58-aryabhatta.webp", "The Aryabhata satellite under assembly in the 1970s")],
            "caption": "The real Aryabhata satellite under assembly in the 1970s — launched 19 April 1975, India's first satellite."},
    "G62": {"images": [(PH + "g62-ashoka-chakra.png", "Ashoka Chakra medal, obverse and reverse")],
            "caption": "The Ashoka Chakra medal, obverse and reverse — the highest peacetime gallantry award, above Kirti and Shaurya."},
    "G74": {"images": [(PH + "g74-unix.jpg", "Ken Thompson and Dennis Ritchie at a PDP-11, Bell Labs, 1972")],
            "caption": "Ken Thompson (standing) with Dennis Ritchie at a PDP-11 in Bell Labs, 1972 — Unix was created here in 1969."},
    "G77": {"images": [(PH + "g77-nfa.jpg", "National Film Awards ceremony — honours presented by the President")],
            "caption": "The National Film Awards ceremony, where the President presents the honours — at the 72nd awards, Best Feature Film went to Article 370."},
    "G85": {"images": [(P + "g85-gandhi.jpg", "Mahatma Gandhi, 1931 studio portrait")],
            "caption": "Gandhi in 1931 — after the Chauri Chaura incident (4 Feb 1922), he withdrew the Non-Cooperation Movement altogether."},
    "G92": {"images": [(P + "g92-atmaram.jpg", "Dr Atmaram Pandurang portrait")],
            "caption": "Dr Atmaram Pandurang — founder of Mumbai's Prarthana Samaj (1867)."},
    "G95": {"images": [(PH + "g95-stomata.jpg", "Leaf stomata under a microscope, opening and closing")],
            "caption": "Stomata under the microscope, opening and closing — plants take in carbon dioxide through these pores and release oxygen."},
    "G105": {"images": [(PH + "g105-rbi.jpg", "Reserve Bank of India tower, Mumbai")],
             "caption": "The RBI tower in Mumbai — its Monetary Policy Committee has six members: three from the RBI (Governor chairs) and three from the Government."},
    "G112": {"images": [(PH + "g112-concave-lens.jpg", "Ray diagram through a concave lens (OpenStax)")],
             "caption": "Rays through a concave lens (OpenStax diagram): near-sightedness (myopia) is corrected with a concave lens."},
    "G114": {"images": [(PH + "g114-dunagiri.jpg", "INS Dunagiri stealth frigate at sea")],
             "caption": "INS Dunagiri (pennant F36) at sea — a Project 17A stealth frigate inducted in 2026."},
    "G117": {"images": [(PH + "g117-tolkappiyam.jpg", "Tamil palm-leaf manuscript of the Tolkappiyam")],
             "caption": "A Tamil palm-leaf manuscript of the Tolkappiyam — the oldest Tamil grammar, in parts on letters, words and subject matter."},
    "G122": {"images": [(P + "g122-bankim.jpg", "Bankim Chandra Chatterjee portrait")],
             "caption": "Bankim Chandra Chatterjee — his Anandamath (1882) carries 'Vande Mataram'."},
    "R17": {"images": [(P + "r17-marshall.jpg", "Chief Justice John Marshall portrait")],
            "caption": "Chief Justice John Marshall of the US Supreme Court — Marbury v. Madison (1803) made judicial review a cornerstone."},
    # already anchored: add a photo above the existing caption
    "G14": {"images": [(PH + "g14-chandrayaan.jpg", "ISRO's Vikram lander on the Moon, photographed by Pragyan")],
            "caption": None, "above": True},
    "G115": {"images": [(PH + "g115-sidhu-kanhu.jpg", "Newly unveiled statues of Sidhu and Kanhu Murmu")],
             "caption": None, "above": True},
    # caption-only addition
    "G40": {"images": [],
            "caption": "African monsoon = the winds themselves reverse with the seasons (a seasonal wind-shift, not permanent trades)."},
}

PREFIX = "**Memory anchor:** "


def main():
    text = open(MD, encoding="utf-8").read()
    if PREFIX not in text and "g15-varsha.svg" in text:
        print("ABORT: second pass already applied.", file=sys.stderr)
        return 1
    for qid, spec in NEW.items():
        for rel, _alt in spec["images"]:
            if not os.path.isfile(os.path.join(ROOT, rel)):
                print(f"ABORT: missing asset {rel} (for {qid})", file=sys.stderr)
                return 1

    n_stripped = text.count(PREFIX)
    text = text.replace(PREFIX, "")
    lines = text.split("\n")
    out = []
    done = []
    current = None
    for ln in lines:
        m = re.match(r"\*\*([GR]\d+)\.\*\*", ln)
        if m:
            current = m.group(1)
        if ln.strip() == "</details>" and current in NEW:
            spec = NEW[current]
            # drop trailing blank separator(s) before </details>
            while out and out[-1] == "":
                out.pop()
            img_lines = []
            for rel, alt in spec["images"]:
                img_lines.append(f"![{alt}]({rel})")
                img_lines.append("")
            if spec.get("above") and spec["caption"] is None:
                # existing caption = last non-empty line now at out[-1];
                # insert images (with surrounding blanks) just above it
                caption_line = out.pop()
                out.append("")
                out.extend(img_lines)
                out.append(caption_line)
            else:
                out.append("")
                out.extend(img_lines)
                out.append(spec["caption"])
            out.append("")
            done.append(current)
            current = None
        out.append(ln)

    missing = [q for q in NEW if q not in done]
    if missing:
        print(f"ABORT: no dropdown closed for {missing}", file=sys.stderr)
        return 1
    open(MD, "w", encoding="utf-8").write("\n".join(out))
    n_new_imgs = sum(len(v["images"]) for v in NEW.values())
    print(f"stripped label x{n_stripped}; anchored {len(done)} questions ({n_new_imgs} new images)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
