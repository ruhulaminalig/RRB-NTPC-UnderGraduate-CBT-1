#!/usr/bin/env python3
"""Insert original schematic diagrams into ../05-MATHS-MCQs-SOLUTIONS.md
for the six geometry/mensuration questions where a figure is genuinely
required (M3 trig triangle, M4 elevation, M12 sphere recast, M13
hemisphere, M14 cylinder, M15 cuboid).

Diagrams: generate_maths_diagrams.py -> diagrams/m*.svg (render-QA'd,
labelled "(schematic)"). Insertion point: immediately after the
question's **Answer:** line inside its dropdown. Insertions only —
stems, options, answers and Methods 1-5 are untouched.

Run once; refuses to run twice.
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "..", "05-MATHS-MCQs-SOLUTIONS.md")
ROOT = os.path.join(HERE, "..")

NEW = {
    "M3": ("assets/diagrams/m3-triangle.svg",
           "Schematic 5-12-13 right triangle with angle theta at B",
           "Sketch the 5-12-13 triangle first: with cos θ = 5/13 the opposite side is 12, so tan θ = 12/5 (schematic)."),
    "M4": ("assets/diagrams/m4-tower.svg",
           "Schematic tower with a 30-degree angle of elevation from 30 root 3 metres away",
           "Draw the elevation triangle: tan 30° = height ÷ (30√3 m) (schematic, not to scale)."),
    "M12": ("assets/diagrams/m12-spheres.svg",
            "Schematic big sphere recast into small spheres",
            "Volume is conserved: the radius shrinks to R/8 (since 8³ = 512), yet total surface area becomes 8 times (schematic)."),
    "M13": ("assets/diagrams/m13-hemisphere.svg",
            "Schematic hemisphere showing the curved dome surface",
            "For r = 49 cm the curved surface is the dome only: CSA = 2πr² (schematic)."),
    "M14": ("assets/diagrams/m14-cylinder.svg",
            "Schematic cylinder with radius 7 cm and height 10 cm",
            "Cylinder with r = 7 cm and h = 10 cm: volume = πr²h (schematic)."),
    "M15": ("assets/diagrams/m15-cuboid.svg",
            "Schematic cuboid wireframe 8 by 6 by 4 cm",
            "Cuboid 8 × 6 × 4 cm: total surface area = 2(lb + bh + hl) over all six faces (schematic)."),
}


def main():
    text = open(MD, encoding="utf-8").read()
    if "m3-triangle.svg" in text:
        print("ABORT: maths diagrams already inserted.", file=sys.stderr)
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
        out.append(ln)
        m = re.match(r"\*\*(M\d+)\.\*\*", ln)
        if m:
            current = m.group(1)
            continue
        if current in NEW and ln.startswith("**Answer:"):
            rel, alt, caption = NEW[current]
            out.append("")
            out.append(f"![{alt}]({rel})")
            out.append("")
            out.append(caption)
            done.append(current)
            current = None

    missing = [q for q in NEW if q not in done]
    if missing:
        print(f"ABORT: no Answer line found for {missing}", file=sys.stderr)
        return 1
    open(MD, "w", encoding="utf-8").write("\n".join(out))
    print(f"inserted diagrams into {len(done)} maths questions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
