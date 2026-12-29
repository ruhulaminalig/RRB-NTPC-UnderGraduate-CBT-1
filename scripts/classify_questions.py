#!/usr/bin/env python3
"""Keyword classifier for topic counts over papers/2025-EN/_questions.jsonl.

This is an indicative machine classification (stem + options keyword
scoring), validated against the hand-tagged Set 1 in
papers/SET-01-ENGLISH.md. It is used only for multi-shift topic
averages in PAPERS-ANALYSIS.md; per-question tags are not written back
into the converted paper files.

Usage:
    .venv/bin/python scripts/classify_questions.py \
        --jsonl papers/2025-EN/_questions.jsonl [--validate-set1]
"""
import argparse
import json
import re
import statistics
from collections import Counter, defaultdict

# (phrase, weight) per code; phrase matched as substring of lowercased text.
MATHS = {
    "M13": [("sin", 3), ("cos", 3), ("tan", 3), ("cot ", 3), ("trigono", 4)],
    "M11": [("polygon", 4), ("number of diagonals", 4), ("interior angle", 3),
            ("octagon", 3), ("pentagon", 3), ("hexagon", 3), ("heptagon", 3)],
    "M15": [("median", 4), ("mode of", 3), ("frequency", 3), ("class interval", 4),
            ("bar graph", 3), ("pie chart", 3), ("data set", 2), ("dataset", 3), ("arithmetic mean", 3), ("following data", 3)],
    "M9":  [("lcm", 4), ("hcf", 4), ("least common multiple", 4), ("highest common factor", 4),
            ("bells", 2), ("leaves the remainder", 3), ("leaves remainder", 3), ("remainder", 2), ("h.c.f", 4), ("l.c.m", 4), ("gcd", 3), ("identical remainder", 4),
            ("depart every", 4), ("together again", 3), ("bells toll", 3)],
    "M6":  [("simple interest", 4), ("compound interest", 4), ("interest per annum", 3),
            ("invested at", 2), ("per annum", 2)],
    "M5":  [("profit", 4), ("profit percentage", 5), ("loss percentage", 5),
            ("loss", 2), ("discount", 4), ("marked price", 3),
            ("selling price", 3), ("cost price", 3), ("successive discount", 3)],
    "M7":  [("piece of work", 4), ("fill a", 2), ("fill the", 2), ("cistern", 4), ("workers", 3), ("build a wall", 3),
            ("taps", 3), ("pipe", 2), ("leak", 3), ("can complete", 2), ("complete the work", 3),
            ("work together", 3), ("begin to work", 3), ("at the same rate", 2)],
    "M8":  [("train", 3), ("average speed", 4), ("km/h", 3), ("kmph", 3),
            ("boat", 3), ("stream", 3), ("downstream", 4), ("crosses", 2), ("speed of", 2), ("km/hr", 3)],
    "M16": [("present ages", 4), ("ages of", 2), ("age of", 2), ("mixture", 4),
            ("alligation", 4), ("alloy", 3), ("cylinder", 3), ("cylindrical", 4), ("cuboid", 4), ("cube", 2),
            ("cone", 3), ("sphere", 3), ("spherical", 4), ("hemisphere", 4), ("surface area of a", 2),
            ("volume of", 2), ("solid", 1)],
    "M12": [("angle", 3), ("parallel", 2), ("similarity", 4), ("similar triangle", 4),
            ("parallelogram", 3), ("midpoint", 2), ("mid point", 2), ("quadrilateral", 2)],
    "M10": [("area", 3), ("perimeter", 4), ("rectangle", 3), ("rhombus", 4),
            ("circumference", 3), ("diagonals of a rhombus", 4), ("garden", 1)],
    "M3":  [("ratio", 4), ("proportion", 4), ("proportional", 4), ("partnership", 4),
            ("componendo", 4), ("satisfy the relation", 3)],
    "M2":  [("percentage", 4), ("percent", 3), ("% of", 2), ("population", 2),
            ("increased by", 2), ("decreased by", 2), ("increases by", 2), ("decreases by", 2)],
    "M4":  [("average", 4), ("mean score", 3), ("weighted average", 5)],
    "M1":  [("simplify", 4), ("divisible", 4), ("unit digit", 4), ("divisibility", 4),
            ("digit should replace", 3), ("least digit", 2), ("evaluate", 2),
            ("bracket", 2), ("hcf and lcm", 1), ("coprime", 4), ("prime number", 2), ("quotient", 2)],
    "M14": [("equation", 2), ("value of x", 2), ("solve for", 3), ("roots of", 3),
            ("quadratic", 4), ("sum of two positive numbers", 4), ("their product is", 3), ("positive difference between them", 4)],
}
MATHS_PRIORITY = ["M13", "M11", "M15", "M9", "M6", "M5", "M7", "M8", "M16",
                  "M12", "M10", "M3", "M2", "M4", "M1", "M14"]

REASONING = {
    "R10": [("paper folding", 5), ("mirror image", 5), ("water image", 5),
            ("embedded figure", 5), ("calendar", 3), ("clock problem", 4),
            ("counting of figures", 5), ("count the triangles", 4)],
    "R7":  [("conclusion", 2), ("vann", 1), ("venn", 5), ("diagram", 2),
            ("teachers", 1), ("statements:", 3), ("all ", 1), ("some ", 1)],
    "R9":  [("course of action", 5), ("assumption", 4), ("strong argument", 4)],
    "R5":  [("is the son of", 5), ("is the daughter of", 5), ("is the brother of", 5),
            ("is the sister of", 5), ("is the wife of", 5), ("is the husband of", 5),
            ("is the father of", 5), ("is the mother of", 5), ("how is", 2),
            ("related to", 1), ("blood relation", 5)],
    "R2":  [("code language", 5), ("coded as", 5), ("code for", 4), ("is coded", 4)],
    "R11": [("ascending order", 4), ("descending order", 4), ("remain unchanged", 4),
            ("immediately preceded by", 5), ("immediately followed by", 5),
            ("each vowel", 4), ("each of the digits in the number", 4), ("each letter in the word", 4), ("added to each even digit", 4), ("subtracted from each odd digit", 4), ("added to each odd digit", 4), ("subtracted from each even digit", 4), ("english dictionary", 4), ("correct order of the given words", 4),
            ("data sufficiency", 5), ("jumbling", 5), ("word formation", 4)],
    "R4":  [("sitting", 4), ("boxes", 3), ("kept one over the other", 5),
            ("circular table", 5), ("arrangement", 3), ("facing the center", 4),
            ("facing the centre", 4), ("sits", 3), ("seated", 3)],
    "R3":  [("does not belong", 5), ("odd one out", 4), ("alike in a certain way", 5),
            ("form a group", 4), ("same pattern", 3), ("is related to", 3),
            ("related to", 2)],
    "R8":  [("set in which the numbers are related", 5), ("mathematical operation", 5),
            ("interchange", 4), ("missing number", 4), ("stands for", 3)],
    "R6":  [("position from the left", 4), ("position from the right", 4),
            ("from the left end", 3), ("from the right end", 3),
            ("direction", 3), ("drives", 2), ("to the left of", 2), ("to the right of", 2),
            ("ranked", 4), ("from the top", 3), ("from the bottom", 3), ("rank", 3), ("to the west of", 3), ("to the east of", 3), ("to the north of", 3), ("to the south of", 3)],
    "R1":  [("series", 4), ("what should come in place of", 3), ("come in place of", 2),
            ("next term", 4), ("complete the series", 5)],
}
REASONING_PRIORITY = ["R10", "R9", "R7", "R5", "R2", "R11", "R4", "R3", "R8", "R6", "R1"]

GA = {
    "G6": [("cpu", 4), ("software", 3), ("hardware", 3), ("ms word", 4), ("ms excel", 4),
           ("powerpoint", 4), ("ram", 3), ("rom", 3), ("compact disc", 3),
           ("task manager", 4), ("operating system", 3), ("input device", 3),
           ("output device", 3), ("browser", 2), ("shortcut", 3), ("file format", 3), ("3d printing", 3)],
    "G1": [("2025", 3), ("2026", 3), ("awarded the", 3), ("was awarded", 3),
           ("sworn in", 4), ("appointed as", 3), ("launched in", 3), ("summit", 3),
           ("progress report", 3), ("chandrayaan", 4), ("astronaut", 3),
           ("space station", 3), ("abel prize", 4), ("nobel", 3), ("recently", 2),
           ("has been launched", 3), ("officially launched", 3), ("in october 2025", 4),
           ("in march 2025", 4), ("study detecting", 3)],
    "G2": [("constitution", 4), ("article ", 4), ("fundamental rights", 5),
           ("fundamental duties", 5), ("directive principles", 5), ("president of india", 3),
           ("lok sabha", 3), ("rajya sabha", 3), ("supreme court", 3), ("high court", 3),
           ("parliament", 2), ("citizenship", 3), ("constitutional amendment", 4),
           ("union territory", 3), ("governor", 2), ("panchayat", 3), ("municipality", 3)],
    "G8": [("railway", 4), ("vande bharat", 5), ("kavach", 5), ("freight corridor", 5),
           ("railway zone", 5), ("first train", 4)],
    "G3": [("friction", 4), ("newton (n)", 4), ("s.i. derived unit", 4), ("digestion", 4),
           ("amino acids", 5), ("inheritance", 4), ("gene", 3), ("dna", 3),
           ("photosynthesis", 4), ("vitamin", 3), ("deficiency disease", 4),
           ("hydrochloric", 3), ("acid", 2), ("alkali", 2), ("ph ", 2), ("metal", 2),
           ("reflection", 3), ("refraction", 3), ("ohm", 3), ("electric", 2),
           ("cell", 2), ("bacteria", 3), ("virus", 3), ("electrolysis", 4), ("amplitude", 3), ("sound wave", 3), ("brain", 2), ("hydrogen", 2)],
    "G9": [("temple", 3), ("gopuram", 4), ("dravidian style", 4), ("classical dance", 4),
           ("festival", 2), ("painting", 2), ("musical genre", 4), ("authored", 3),
           ("book", 2), ("written by", 3), ("trophy", 3), ("cricket", 2), ("olympic", 3), ("demographic", 4)],
    "G4": [("century", 3), ("freedom struggle", 4), ("gandhi", 3), ("congress", 2),
           ("revolt", 3), ("movement", 2), ("king", 3), ("queen", 2), ("ruler", 3),
           ("dynasty", 4), ("empire", 3), ("sultanate", 4), ("sultan", 3),
           ("mughal", 4), ("maurya", 4), ("gupta", 3), ("chola", 4), ("harappan", 4),
           ("vedic", 4), ("british", 2), ("independence", 2), ("medieval", 3),
           ("extremist", 3), ("mansabdari", 5), ("akbar", 3), ("buddhist", 3), ("tipitaka", 4), ("armoury", 4), ("armed attack", 3),
           ("ancient", 2), ("tilak", 3), ("simon commission", 4), ("satyagraha", 4)],
    "G5": [("river", 3), ("dam ", 2), ("soil", 4), ("monsoon", 4), ("forest", 3),
           ("national park", 4), ("mountain", 3), ("peak", 3), ("strait", 4),
           ("channel", 3), ("ocean", 2), ("island", 2), ("jute", 3), ("cotton cultivation", 3),
           ("production", 1), ("capital", 1), ("lake", 2), ("waterfall", 3),
           ("non-renewable", 4), ("renewable resource", 4), ("plateau", 3), ("natural vegetation", 3), ("tundra", 3), ("thermal power station", 3)],
    "G7": [("reserve bank", 4), ("rbi", 3), ("sebi", 4), ("monetary policy", 4),
           ("gdp", 3), ("inflation", 3), ("fiscal", 3), ("budget", 2), ("price stabilisation", 4),
           ("headquarters", 3), ("organisation", 2), ("organization", 2),
           ("undp", 4), ("green revolution", 4), ("five-year plan", 3),
           ("empowering", 2), ("vocational training", 2), ("development", 1), ("tertiary sector", 4), ("tertiary services", 4), ("industrial policy", 4), ("fema", 3)],
}
GA_PRIORITY = ["G6", "G1", "G2", "G8", "G3", "G9", "G4", "G5", "G7"]
RULES = {"MATHS": (MATHS, MATHS_PRIORITY), "REASONING": (REASONING, REASONING_PRIORITY),
         "GA": (GA, GA_PRIORITY)}


def classify(rec):
    rules, priority = RULES[rec["section"]]
    text = (rec["stem"] + " " + " ".join(rec["options"].values())).lower()
    scores = {}
    for code, phrases in rules.items():
        s = 0
        for ph, w in phrases:
            if len(ph) <= 4:
                hit = re.search(r"\b" + re.escape(ph) + r"(?![a-z])", text)
            else:
                hit = ph in text
            if hit:
                s += w
        scores[code] = s
    if rec["section"] == "MATHS":
        low = rec["stem"].lower()
        if not re.search(r"\b(sin|cos|tan|cot)(\d|[a-z]\b)", low):
            scores["M13"] = 0
        if "average" in low and ("median" in low or "mode" in low):
            scores["M4"] = 0
    if rec["section"] == "MATHS":
        low = rec["stem"].lower()
        if "%" in low:
            scores["M2"] = scores.get("M2", 0) + 2
        if low.count("cost") >= 2 and "₹" in low:
            scores["M14"] = scores.get("M14", 0) + 4
        if "enrolment" in low or "enrollment" in low:
            scores["M2"] = scores.get("M2", 0) + 3
    best = max(scores.values())
    if best == 0:
        return "?"
    for code in priority:
        if scores.get(code, 0) == best:
            return code
    return max(scores, key=scores.get)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--jsonl", required=True)
    ap.add_argument("--validate-set1", action="store_true",
                    help="compare Set 1 predictions with hand tags in papers/SET-01-ENGLISH.md")
    args = ap.parse_args()
    recs = [json.loads(l) for l in open(args.jsonl, encoding="utf-8")]

    if args.validate_set1:
        import pathlib
        t = pathlib.Path("papers/SET-01-ENGLISH.md").read_text(encoding="utf-8")
        secmap = {"Mathematics": "MATHS", "General Awareness": "GA", "Reasoning": "REASONING"}
        gold = {}
        for part in re.split(r"\n## ", t)[1:]:
            name = part.splitlines()[0]
            sec = next(v for k, v in secmap.items() if k in name)
            for q, code in re.findall(r"\*\*(\d+)\.\*\*.*?\[([MRG]\d+)", part, re.S):
                gold[(sec, int(q))] = code
        for sec in ("MATHS", "REASONING", "GA"):
            rs = [r for r in recs if r["set"] == 1 and r["section"] == sec]
            ok = 0
            for r in rs:
                pred = classify(r)
                g = gold[(sec, r["section_q"])]
                if pred == g:
                    ok += 1
                else:
                    print(f"  {sec} Q{r['section_q']}: gold {g} pred {pred} | {r['stem'][:70]}")
            print(f"{sec}: {ok}/{len(rs)} correct")
        return

    usable = [r for r in recs if len(r["stem"]) >= 12]
    print(f"classifiable (stem>=12 chars): {len(usable)}/{len(recs)}")
    for sec in ("MATHS", "REASONING", "GA"):
        rs = [r for r in usable if r["section"] == sec]
        per_set = defaultdict(Counter)
        for r in rs:
            per_set[r["set"]][classify(r)] += 1
        codes = sorted({c for ctr in per_set.values() for c in ctr if c != "?"})
        print(f"\n{sec} (n={len(rs)} over {len(per_set)} sets): mean per paper (min-max)")
        for code in codes:
            vals = [per_set[s].get(code, 0) for s in sorted(per_set)]
            print(f"  {code}: mean {statistics.mean(vals):.2f}  "
                  f"range {min(vals)}-{max(vals)}  total {sum(vals)}")
        un = sum(per_set[s].get("?", 0) for s in per_set)
        print(f"  unclassified (?): {un}")


if __name__ == "__main__":
    main()
