#!/usr/bin/env python3
"""Insert original schematic diagrams into
../06-REASONING-MCQs-SOLUTIONS.md for the four question TYPES that
genuinely need a picture: circular seating (R1), blood-relation tree
(R8), direction walk (R17), row ranking (R20).

Diagrams: generate_reasoning_diagrams.py -> diagrams/r*.svg
(render-QA'd, labelled "(schematic)"; generic redraw-with-your-own-
data figures). Insertion point: immediately after the question's
**Answer:** line. Insertions only — stems, options, answers and all
five methods per question are untouched.

Run once; refuses to run twice.
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "..", "06-REASONING-MCQs-SOLUTIONS.md")
ROOT = os.path.join(HERE, "..")

NEW = {
    "R1": ("assets/diagrams/r1-seating.svg",
           "Schematic circular seating with eight seats facing the centre",
           "Circular-seating schematic: everyone faces the centre, so a person's right hand points anticlockwise — redraw with the question's own names (schematic)."),
    "R8": ("assets/diagrams/r8-family.svg",
           "Schematic family tree with grandfather, mother and two children",
           "Family-tree schematic: draw generations top-down, then read the relation off the tree — B's mother C, her father D (schematic; redraw with the question's names)."),
    "R17": ("assets/diagrams/r17-direction.svg",
            "Schematic direction walk: north, right turn east, right turn south",
            "Direction-walk schematic: a right turn from north faces east, two right turns face south again — net displacement is the eastward leg only (schematic)."),
    "R20": ("assets/diagrams/r20-row.svg",
            "Schematic row of 18 with Meera 7th from left and 12th from right",
            "Row schematic: Total = (position from left) + (position from right) − 1, because the person is counted twice (schematic)."),
}


def main():
    text = open(MD, encoding="utf-8").read()
    if "r1-seating.svg" in text:
        print("ABORT: reasoning diagrams already inserted.", file=sys.stderr)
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
        m = re.match(r"\*\*(R\d+)\.\*\*", ln)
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
    print(f"inserted diagrams into {len(done)} reasoning questions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
