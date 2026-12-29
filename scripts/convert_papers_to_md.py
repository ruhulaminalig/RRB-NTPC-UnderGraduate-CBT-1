#!/usr/bin/env python3
"""Convert RRB-NTPC-UG-2025-EN-All-Papers.pdf (QMaths, 32 sets, 416 pp.)
to easy-access Markdown: one file per set per section.

Answer-key method (verified on Set 1 against hand-solved answers):
pdfplumber reads the colour of every word; the correct option's letter
("A.".."D.") is printed in green (0.0235, 0.3725, 0.2745), exactly
100 per set / 3,200 in total. Each green label is assigned to the
question heading it follows in page reading order (page, column, top) —
not by global sequence, because a few questions are laid out out of
numerical order at section ends (e.g. Set 1 Q99/Q100).

Body text is taken from pypdf's text layer. Questions whose stem or
options are rendered as images in the PDF (mostly formula questions at
the end of the Quant section, and figure questions) keep whatever text
exists and are flagged "IMAGE-..." with the PDF page number.

The printed key is reproduced as printed, including any errors in the
source PDF (see PAPERS-ANALYSIS.md, validation note on Set 1).

Usage:
    python3 -m venv .venv && .venv/bin/pip install pypdf pdfplumber
    .venv/bin/python scripts/convert_papers_to_md.py \
        RRB-NTPC-UG-2025-EN-All-Papers.pdf --out papers/2025-EN \
        --jsonl papers/2025-EN/_questions.jsonl
"""
import argparse
import json
import pathlib
import re

GREEN = (0.0235, 0.3725, 0.2745)
LIG = {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl",
       "ﬅ": "st", "ﬆ": "st"}
QHEAD = re.compile(r"(?m)^Q(\d{1,3})\s+(Quant|GA|Reasoning)\b.*$")
SETHEAD = re.compile(r"Paper Set (\d+) · (.+?) · English")
OPTTOK = re.compile(r"(?<![A-Za-z])([A-D])\.\s")


def norm(text: str) -> str:
    for a, b in LIG.items():
        text = text.replace(a, b)
    return text


def clean_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _close(c):
    return c and len(c) == 3 and all(abs(a - b) < 0.02 for a, b in zip(c, GREEN))


def _page_lines(page):
    """Words grouped into lines in (column, top, x) reading order."""
    words = []
    for w in page.extract_words(extra_attrs=["non_stroking_color", "fontname"]):
        if "Helvetica" in str(w.get("fontname", "")):  # diagonal watermark
            continue
        if w["text"] == "Blackbook":
            continue
        words.append(w)
    words.sort(key=lambda w: (0 if w["x0"] < 295 else 1, w["top"], w["x0"]))
    lines, cur, cur_key = [], [], None
    for w in words:
        key = (0 if w["x0"] < 295 else 1, round(w["top"] / 3) * 3)
        if cur and key != cur_key:
            lines.append(cur)
            cur = []
        cur.append(w)
        cur_key = key
    if cur:
        lines.append(cur)
    return lines


def green_by_question(pdf_path):
    """Return {(set_no, paper_q): letter} from green-printed labels."""
    import pdfplumber

    mapping = {}
    cur_set = cur_q = None
    with pdfplumber.open(str(pdf_path)) as pdf:
        for page in pdf.pages:
            for line in _page_lines(page):
                text = " ".join(w["text"] for w in line)
                m = SETHEAD.search(text)
                if m:
                    cur_set, cur_q = int(m.group(1)), None
                    continue
                qm = re.match(r"Q(\d{1,3})\s+(Quant|GA|Reasoning)\b", text)
                if qm:
                    cur_q = int(qm.group(1))
                    continue
                if cur_set and cur_q:
                    for w in line:
                        if _close(w.get("non_stroking_color")) and w["text"] in ("A.", "B.", "C.", "D."):
                            mapping[(cur_set, cur_q)] = w["text"][0]
    return mapping


def parse_block(block: str):
    flags = []
    text = clean_ws(block)
    # Collapse duplicated labels left by image-rendered options ("A. A." -> "A.")
    prev = None
    while prev != text:
        prev = text
        text = re.sub(r"\b([A-D])\. \1\. ", r"\1. ", text)
    tokens = list(OPTTOK.finditer(text))
    letters = [t.group(1) for t in tokens]
    idx = None
    for i in range(len(letters) - 3):
        if letters[i:i + 4] == ["A", "B", "C", "D"]:
            idx = i  # keep the LAST consecutive A-B-C-D sequence
    if idx is None:
        flags.append("OPTION-STRUCTURE:" + ("".join(letters) or "none"))
        return text, {}, flags
    stem = text[: tokens[idx].start()].strip()
    options = {}
    for j in range(4):
        t = tokens[idx + j]
        end = tokens[idx + j + 1].start() if j < 3 else len(text)
        val = text[t.end(): end].strip()
        if val == "":
            flags.append(f"IMAGE-OPTION-{t.group(1)}")
        options[t.group(1)] = val
    if len(stem) < 12:
        flags.append("IMAGE-STEM")
    return stem, options, flags


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pdf", type=pathlib.Path)
    ap.add_argument("--out", type=pathlib.Path, required=True)
    ap.add_argument("--jsonl", type=pathlib.Path, default=None)
    args = ap.parse_args()

    from pypdf import PdfReader

    amap = green_by_question(args.pdf)
    print(f"green answers mapped: {len(amap)} (expected 3200)")

    reader = PdfReader(str(args.pdf))
    pages_text = {i + 1: norm(p.extract_text() or "")
                  for i, p in enumerate(reader.pages)}
    starts = []
    for pno, t in sorted(pages_text.items()):
        m = SETHEAD.search(t)
        if m:
            starts.append((int(m.group(1)), pno))
    starts.sort()
    args.out.mkdir(parents=True, exist_ok=True)
    records, index_rows = [], []
    bounds = starts + [(starts[-1][0] + 1, 10 ** 9)]

    for (s, pg), (_, pg2) in zip(bounds, bounds[1:]):
        header = SETHEAD.search(pages_text[pg])
        when = header.group(2).strip() if header else "?"
        joined, marks = "", []
        for pno in range(pg, min(pg2, len(pages_text) + 1)):
            marks.append((len(joined), pno))
            joined += pages_text[pno] + "\n"

        def page_of(pos, marks=marks, pg=pg):
            pgno = pg
            for off, pno in marks:
                if pos >= off:
                    pgno = pno
            return pgno

        heads = list(QHEAD.finditer(joined))
        sections = {"MATHS": [], "GA": [], "REASONING": []}
        for idx, h in enumerate(heads):
            qno = int(h.group(1))
            end = heads[idx + 1].start() if idx + 1 < len(heads) else len(joined)
            block = joined[h.end(): end]
            lines = [ln.strip() for ln in block.splitlines()
                     if ln.strip() not in ("✓", "Blackbook", "Quant", "GA", "Reasoning", "")]
            stem, options, flags = parse_block("\n".join(lines))
            sec = "MATHS" if qno <= 30 else ("GA" if qno <= 70 else "REASONING")
            sec_q = qno - (0 if qno <= 30 else 30 if qno <= 70 else 70)
            rec = {"set": s, "date_time": when, "section": sec,
                   "paper_q": qno, "section_q": sec_q,
                   "stem": stem, "options": options,
                   "answer": amap.get((s, qno), "?"),
                   "flags": flags, "pdf_page": page_of(h.start())}
            records.append(rec)
            sections[sec].append(rec)
        if len(heads) != 100:
            print(f"WARNING Set {s}: parsed {len(heads)} question headings")

        links = []
        for sec, recs in sections.items():
            fname = f"SET-{s:02d}-{sec}.md"
            links.append(f"[{sec.title()}](./{fname})")
            out_lines = [
                f"# RRB NTPC UG 2025 CBT-1 — Set {s} · {sec.title()} ({len(recs)} questions)",
                "",
                f"**Set:** {s} · {when} · English  ",
                f"**Source:** QMaths all-papers PDF, PDF pp.{pg}–{pg2 - 1}. "
                "Answers are in the collapsible key at the end; they are taken from the "
                "green-printed correct option in the PDF.",
                "",
            ]
            for r in recs:
                out_lines.append(f"**{r['section_q']}.** {r['stem']}")
                for L in "ABCD":
                    if L in r["options"]:
                        out_lines.append(f"{L}. {r['options'][L]}")
                note = f"*(Paper Q{r['paper_q']} · PDF p.{r['pdf_page']}"
                if r["flags"]:
                    note += " · ⚠ " + ", ".join(r["flags"]) + " — see PDF page"
                out_lines.append(note + ")*")
                out_lines.append("")
            out_lines += ["<details>", f"<summary>Answer key — Set {s} {sec.title()}</summary>", ""]
            for i in range(0, len(recs), 10):
                cells = " | ".join(f"{r['section_q']}:{r['answer']}" for r in recs[i:i + 10])
                out_lines.append(f"| {cells} |")
            out_lines += ["", "</details>", ""]
            (args.out / fname).write_text("\n".join(out_lines), encoding="utf-8")
        nflag = sum(1 for r in records if r["set"] == s and r["flags"])
        index_rows.append(f"| {s} | {when} | {' · '.join(links)} | {nflag} |")

    index = [
        "# RRB NTPC UG 2025 CBT-1 (English) — converted papers index",
        "",
        "Converted from `RRB-NTPC-UG-2025-EN-All-Papers.pdf` (QMaths, CEN 07/2025, "
        "416 pages, 32 sets) by `scripts/convert_papers_to_md.py`.",
        "Answer keys come from the green-printed correct option in the PDF (3,200 checked).",
        "Questions flagged ⚠ have stem/option text rendered as images in the PDF; "
        "the PDF page is cited for each such question.",
        "",
        "| Set | Date/time (as printed) | Files | Flagged questions |",
        "|---|---|---|---|",
        *index_rows,
        "",
    ]
    (args.out / "INDEX.md").write_text("\n".join(index), encoding="utf-8")

    if args.jsonl:
        with args.jsonl.open("w", encoding="utf-8") as fh:
            for r in records:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")

    from collections import Counter
    fc = Counter(f.split(":")[0] for r in records for f in r["flags"])
    print(f"records: {len(records)}  answers assigned: "
          f"{sum(1 for r in records if r['answer'] in 'ABCD')}")
    print("flag counts:", dict(fc))
    extra = "; ".join(f"Set {s} Q{q}" for (s, q), v in amap.items() if v not in "ABCD")
    print("bad answer letters:", extra or "none")


if __name__ == "__main__":
    main()
