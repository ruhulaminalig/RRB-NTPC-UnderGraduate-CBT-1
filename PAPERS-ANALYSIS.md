# RRB NTPC UG 2025 CBT-1 Papers — Conversion and Analysis

**Source examined:** QMaths, “RRB NTPC UG 2025 CBT-1 Question Paper PDF
with Answer Key” (English compilations: complete papers, and section-wise
Maths / Reasoning / General Awareness PDFs, stated as 32 shifts).
**Date of examination:** 29 December 2026.
**Companion file converted so far:** [`papers/SET-01-ENGLISH.md`](./papers/SET-01-ENGLISH.md)

---

## 1. Conversion result — completed

The original PDF was added to the repository root
(`RRB-NTPC-UG-2025-EN-All-Papers.pdf`, 17 MB, 416 pages, 32 sets,
CEN 07/2025). All 32 sets are now converted to Markdown in
`papers/2025-EN/` (index: `papers/2025-EN/INDEX.md`): one file per set
per section (96 files), plus `_questions.jsonl` (machine-readable
records used for the counts in Section 4).

**Method** (`scripts/convert_papers_to_md.py`): body text from the PDF
text layer (pypdf); answer keys from the green-printed correct-option
letter in the PDF, detected by text colour with pdfplumber and assigned
to the question heading it follows in reading order. Integrity checks:
3,200 question records parsed (100 per set, all 32 sets), 3,200 answers
assigned (exactly 100 green labels per set, no missing letters).

**Flags carried in the converted files (151 of 3,200 questions):**

- 96 questions have **no stem in the text layer** (all in Mathematics,
  about 3 per paper, concentrated at the end of the Quant section):
  the stem is rendered as a formula image in the PDF. Each is recorded
  as `IMAGE-STEM` in `_questions.jsonl` with its PDF page.
- 86 questions have **image-rendered options** (85 Mathematics,
  1 GA): recorded as `IMAGE-OPTION-*` in `_questions.jsonl` with the PDF page.
- 13 questions keep their options inline in the stem field because the
  PDF text layer orders those option labels irregularly; the text is
  still readable and the answer is assigned.
- Figure/diagram/table questions whose stems are text (for example Venn
  diagrams and DI tables) are complete as text except for the figure
  itself, which exists only in the PDF (page recorded in `_questions.jsonl`).
  Only 5 Reasoning
  stems and 27 GA stems mention a figure/diagram/table/graph in words.

**Printed-key caveat:** the converted keys reproduce the green-printed
key of the source PDF. The Set 1 audit (Section 3.6) found two printed
keys that contradict the fact/logic; keys for Sets 2–32 are reproduced
unchecked beyond that audit, so where a question's working plainly
contradicts the printed key, the working governs.

## 2. Converted files

| File pattern | Contents |
|---|---|
| `papers/2025-EN/SET-<01–32>-MATHS.md` | Mathematics Q1–30 of each set, with collapsible answer key |
| `papers/2025-EN/SET-<01–32>-GA.md` | General Awareness Q1–40 of each set (paper Q31–70), with key |
| `papers/2025-EN/SET-<01–32>-REASONING.md` | Reasoning Q1–30 of each set (paper Q71–100), with key |
| `papers/2025-EN/INDEX.md` | Set index with dates, links and per-set flag counts |
| `papers/2025-EN/_questions.jsonl` | 3,200 machine-readable records (stem, options, answer, flags, PDF page) |

Questions are presented clean — stem and options only, with no
per-question metadata. Flags and PDF pages are retained in
`_questions.jsonl`. Superscripts and fraction layouts that the PDF
renders as separate glyphs may flatten in the text (for example `24³`
appears as `243`); the PDF itself is authoritative for such questions.


Links are listed in Section 7.

## 3. Analysis of Set 1 (100 questions, converted in full)

Set 1 is the first shift in each compilation. Counts below classify every
question once, by primary syllabus code (`SYLLABUS.md`); cross-tags are
noted where a question sits in two clusters. A single shift varies around
the multi-shift ranges, so comparisons are indicative only.

### 3.1 Mathematics — primary-code counts (30)

| Code | Count | Questions |
|---|---|---|
| M1 Simplification / Number System | 4 | 12, 14, 21, 27 |
| M2 Percentage | 1 | 23 |
| M3 Ratio–Proportion | 4 | 3, 11, 15, 22 |
| M4 Average | 2 | 4, 24 |
| M5 Profit, Loss and Discount | 5 | 5, 6, 10, 13, 25 |
| M6 SI–CI | 2 | 1, 19 |
| M7 Time and Work (pipes) | 2 | 20, 28 |
| M8 Time–Speed–Distance (trains) | 2 | 8, 17 |
| M9 LCM–HCF | 2 | 2, 16 |
| M10 Mensuration 2-D | 1 | 18 |
| M12 Geometry | 1 | 30 |
| M13 Trigonometry | 1 | 9 |
| M16 Remaining (ages, indices, 3-D) | 3 | 7, 26, 29 |
| M11 Polygon, M14 Algebra (primary), M15 DI/Statistics | 0 | — |

**Reading:** arithmetic-dominant; every question is a direct one- or
two-step application. The heaviest item is Q6 (compare four discount
schemes for 10 toys) — a time trap, to be handled under the 60–90 second
cap, not by full computation for every scheme. No data-interpretation set
and no polygon question appear in this shift; both remain in the syllabus
on multi-shift evidence and must not be dropped on one shift.

### 3.2 Reasoning — primary-code counts (30)

| Code | Count | Questions |
|---|---|---|
| R1 Number/alphabetical series (pure) | 5 | 12, 14, 16, 19, 24 |
| R2 Coding–decoding | 2 | 2, 22 |
| R3 Analogy / classification | 6 | 6, 7, 15, 17, 26, 29 |
| R4 Puzzle / seating (circular, row, box) | 3 | 9, 11, 23 |
| R5 Blood relations (coded) | 2 | 3, 10 |
| R6 Direction / ranking | 3 | 1, 4, 25 |
| R7 Syllogism / Venn | 2 | 5, 30 |
| R8 Number relation / missing number | 1 | 8 |
| R11 Digit arrangement, word change, counting-in-series | 6 | 13, 18, 20, 21, 27, 28 |
| R9 Statement–conclusion, R10 Non-verbal/figure | 0 | — |

**Reading:** 17 of 30 questions belong to one pattern-recognition family —
series, odd-one-out, letter/number analogy, digit sorting and
counting-in-series. These are the fastest marks in the paper once the
pattern *types* are drilled (letter-position shifts, ascending-order
rearrangement, “preceded by / followed by” counting). Puzzles are short
(7 persons/boxes). No figure, calendar or clock question occurs in Set 1;
other shifts may contain them (the compilations group image-based
questions at the end of each section), so R10 stays in the plan at low
priority.

### 3.3 General Awareness — primary-code counts (40)

| Code | Count | Questions |
|---|---|---|
| G1 Current events | 8 | 3, 14, 15, 20, 21, 24, 26, 29 |
| G2 Polity and governance | 6 | 7, 17, 27, 28, 35, 36 |
| G3 General science (Class 10) | 4 | 1, 25, 34, 39 |
| G4 History | 6 | 2, 8, 9, 22, 23, 32 |
| G5 Geography / environment | 6 | 4, 10, 11, 19, 33, 40 |
| G6 Computers | 4 | 6, 13, 16, 31 |
| G7 Economy / organisations / static | 3 | 12, 18, 30 |
| G8 Railways (primary) | 0 | Q7 cross-tagged G2/G8 |
| G9 Culture / literature / misc. | 3 | 5, 37, 38 |

**Reading:** the spread is the widest of the three sections, as in every
UG cycle. Three features to plan around, each visible in this one shift:

- **Current affairs are specific and named**, not general awareness of a
  theme: a named prize winner (Q14), a percentage figure from a named
  report (Q3), a launch city (Q24), an institute behind a named study
  (Q29), a named scheme acronym (Q20). These are only obtainable by
  fact-cluster revision (award → person → field; scheme → ministry →
  objective), exactly as specified under G1.
- **Polity is article-precise**: Article 141 (Q27), Article 9 (Q36), the
  non-justiciable nature of DPSP (Q35), President’s functions (Q17).
- **Science is direct Class 10 recall**: sliding friction (Q1), Newton in
  base SI units (Q25), amino acids (Q34), incomplete dominance (Q39).

### 3.4 Level confirmation

Set 1 confirms the Undergraduate standard corrected in PR #4: direct
Class 8–10 application in Maths (no multi-concept Graduate-length sets),
simple alphabet-position and digit patterns in Reasoning, and
basic-to-intermediate direct recall in GA, with Science expressly at
Class 10 level. Nothing in this shift requires Graduate-level depth.

### 3.5 Source-date note

The listing page identifies these papers as **CEN 07/2025, CBT-1 held
7 May to 20 June 2026** (32 shifts; 3,058 vacancies). That dating is
consistent with the index pages inside the PDFs and with the content
(the second GA shift already contains a February 2026 event, and Set 1
contains October 2025 events). It differs from the August–September 2025
shift analyses cited in `SYLLABUS.md`, which belong to the earlier UG
cycle’s analyses as published at the time. The two sets of dates must
not be merged: these compilations are used here as an **Undergraduate
question bank for style, topic family and difficulty** — not as evidence
for the current-affairs window of the next examination. For the
8 January 2027 examination the G1 window remains the preceding
12 months (from January 2026), most recent 6 months first, as recorded
in `SYLLABUS.md`; specific 2025 facts in these papers are practice
material, not predicted questions.

### 3.6 Answer-key audit (Set 1, against the PDF file)

The first conversion of Set 1 was made from the web viewer's text,
where answer ticks sit on their own lines and are easily misplaced.
Re-auditing Set 1 against the PDF file's printed (green) key corrected
several keys — for example Maths Q2 (B: LCM 108 minutes → 7:48 am),
Maths Q6 (B: scheme C pays 74%, the most of the four schemes),
Maths Q17 (C: 75 seconds), Maths Q28 (C: 7 5/7 hours), Reasoning Q1
(A: 3rd from the right), Reasoning Q15 (B: letter-sum falls by 3 and
the number by 14 → KE −9), and Reasoning Q29/Q30 (A and B respectively;
the last two questions are laid out in swapped column order, which the
heading-proximity assignment in the converter handles).

Two printed keys in the PDF itself contradict the fact/logic:

- **GA Q5** — the PDF prints **D (Vesara)**; elaborate gopurams are the
  defining feature of **Dravidian** architecture (B).
- **GA Q20** — the PDF prints **C (PMJVK)**; heritage and classical-language
  Centres of Excellence fall under **PM VIKAS** (“Virasat Ka Samvardhan”,
  D), not PMJVK.

The hand-audited Set 1 file (`papers/SET-01-ENGLISH.md`) carries these
two corrections with notes; the generated Set 1 files in
`papers/2025-EN/` reproduce the printed key. Where else the printed
key and a question's working disagree, trust the working.


## 4. Full 32-set analysis

### 4.1 Method and validation

Topic counts are from `scripts/classify_questions.py`: keyword scoring
over stem + options per question, validated against the hand-tagged
Set 1 (`papers/SET-01-ENGLISH.md`): **Mathematics 27/27 classifiable**
(3 image-stem questions excluded), **Reasoning 28/30** (2 questions
ambiguous between pure series R1 and counting-in-series R11),
**General Awareness 39/40** (1 cross-tagged question). Denominators:
Mathematics 858 of 960 questions have a text stem (102 image-stem
questions, about 3 per paper, are excluded); Reasoning 960/960;
General Awareness 1,280 stems, of which 370 (29%) contain no topic
keyword and are unclassified fact questions. Means below are per paper
over 32 sets. For categories whose questions are often keyword-free or
image-rendered, the classified mean is a **floor**, and is labelled so.

### 4.2 Mathematics — classified means per paper (n = 858)

| Code | Mean | Range | | Code | Mean | Range |
|---|---|---|---|---|---|---|
| M1 Simplification/Number | 1.84 | 0–4 | | M9 LCM–HCF | 1.72 | 1–3 |
| M2 Percentage | 2.41 | 1–4 | | M10 Mensuration 2-D | 0.53 | 0–3 |
| M3 Ratio–Proportion | 2.72 | 1–6 | | M11 Regular Polygon | 0.28 | 0–1 |
| M4 Average | 1.06 | 0–2 | | M12 Geometry | 0.81 | 0–2 |
| M5 Profit/Loss/Discount | **4.03** | 2–6 | | M13 Trigonometry | 0.09 | 0–1 |
| M6 SI–CI | 1.97 | 1–2 | | M14 Elementary Algebra | 0.78 | 0–2 |
| M7 Time and Work | 2.03 | 1–3 | | M15 DI/Statistics | 0.81 | 0–2 |
| M8 Time–Speed–Distance | 1.88 | 1–2 | | M16 Remaining | 2.00 | 0–4 |

Unclassified with a text stem: 59 questions (bare expressions and
simultaneous-equation word problems, mostly M1/M14 — hence M1 and M14
means above are floors, as are M13 and M15, whose formula/table
questions are disproportionately among the 102 excluded image stems).

**Reading:** Profit, Loss and Discount is the largest single Maths
family in this cycle (mean 4.0, never below 2 in any set). The stable
core every paper is M2+M3+M6+M7+M8+M9 (each roughly 2, M9 at least 1).
Mensuration appears more through 3-D/remaining topics (M16, mean 2.0,
including ages, indices and cube/cylinder questions) than through 2-D
area/perimeter in the text layer.

### 4.3 Reasoning — classified means per paper (n = 960, all classified)

| Code | Mean | Range | Per paper pattern |
|---|---|---|---|
| R1 Pure series | 5.31 | 5–7 | |
| R11 Counting/digit/word family | 4.06 | 2–6 | |
| R3 Analogy/Classification | **6.00** | **6–6** | exactly 6 in every set |
| R4 Puzzle/Seating | 4.09 | 2–5 | |
| R2 Coding–Decoding | **2.00** | **2–2** | exactly 2 in every set |
| R5 Blood Relations | **2.00** | **2–2** | exactly 2 in every set |
| R6 Direction/Ranking | 2.09 | 1–4 | |
| R7 Syllogism/Venn | **2.00** | **2–2** | exactly 2 in every set |
| R8 Number relation/Math ops | 2.44 | 1–4 | |
| R9 Statement types, R10 Figure-based | 0 classified | — | see text |

**Reading:** this Reasoning paper is built to a fixed template. Four
slots are exact in all 32 sets (R3 = 6; R2 = R5 = R7 = 2). The
pattern-recognition family (R1 + R11 + R3) averaging 15.4 of 30 is the
paper: series, counting-in-series, digit/word transformation,
odd-one-out and analogy. No question classified as R9 or R10, and only
5 Reasoning stems mention a figure/diagram at all — statement-type and
non-verbal/figure questions are near-absent in this cycle; they remain
in the syllabus at low priority from the CEN topic list and other
cycles, and should not displace pattern-family drilling.

### 4.4 General Awareness — classified subset (n = 910 of 1,280)

| Code | Classified mean | Range | Status |
|---|---|---|---|
| G1 Current Events | 7.31 | 5–10 | floor — many unclassified fact stems are current events |
| G2 Polity | 5.28 | 3–7 | floor |
| G3 General Science | 1.78 | 0–4 | floor — keyword-free science facts sit in the unclassified 370 |
| G4 History | 4.62 | 1–9 | wide per-paper variance |
| G5 Geography/Environment | 3.09 | 0–6 | floor |
| G6 Computers | 2.75 | 1–5 | |
| G7 Economy/Orgs/Static | 1.97 | 0–4 | floor |
| G8 Railways (primary) | 0.22 | 0–1 | railway-worded questions are rare; cross-tagged items occur |
| G9 Culture/Books/Sports/Misc | 1.41 | 0–5 | floor |

**Reading:** even on the classified subset alone, Current Events and
Polity lead, and History varies from 1 to 9 in a single paper — no
single GA cluster can be skipped, and fact-cluster revision (Section 3.3)
remains the method. The unclassified 370 are overwhelmingly
single-fact stems (named persons, places, ratios, dates) that no
keyword method can assign reliably; they inflate every true mean
above, G1 and G3 most of all. Set 1's hand count (Section 3.3) remains
the only fully classified GA shift.

### 4.5 Changes made to SYLLABUS.md ranges

On this full-cycle evidence, six indicative ranges in `SYLLABUS.md`
were revised (each annotated there with its classified mean): **M5**
2–3 → 3–5; **R1** 3–5 → 5–7 (pure series; counting-in-series sits in
R11); **R2** 3–4 → 2; **R3** 3–4 → 6; **R4** 3–4 → 3–5; **G2** 3–5 →
5–6. All other ranges are retained: their classified means are floors
(image stems, keyword-free facts) or already contain the observed
mean, and one cycle — however completely counted — does not repeal the
CEN topic list or earlier-cycle evidence for low-frequency types
(M11, M13, M15, R9, R10, G8).

## 5. Source file — received; regeneration

No further file is needed. The source PDF
(`RRB-NTPC-UG-2025-EN-All-Papers.pdf`) is held in the repository root.
To regenerate everything from it:

```
python3 -m venv .venv && .venv/bin/pip install pypdf pdfplumber
.venv/bin/python scripts/convert_papers_to_md.py RRB-NTPC-UG-2025-EN-All-Papers.pdf \
    --out papers/2025-EN --jsonl papers/2025-EN/_questions.jsonl
.venv/bin/python scripts/classify_questions.py --jsonl papers/2025-EN/_questions.jsonl --validate-set1
.venv/bin/python scripts/classify_questions.py --jsonl papers/2025-EN/_questions.jsonl
```

## 6. Files produced

| File | Contents |
|---|---|
| `papers/2025-EN/INDEX.md` + `SET-01..32-{MATHS,GA,REASONING}.md` | All 32 sets converted (3,200 questions), with printed answer keys (clean question presentation) |
| `papers/2025-EN/_questions.jsonl` | Machine-readable records behind the conversion and counts |
| `papers/SET-01-ENGLISH.md` | Set 1 hand-audited version (keys corrected against the PDF file; two printed-key errors flagged) |
| `PAPERS-ANALYSIS.md` | This file |
| `scripts/convert_papers_to_md.py` | PDF → Markdown converter (green-key detection) |
| `scripts/classify_questions.py` | Topic classifier and Set 1 validation |
| `scripts/convert_qmaths_pdfs.py` | Earlier generic converter (superseded by the two above; retained for any future single-section PDF) |


## 7. Sources

1. QMaths listing page (English complete, section-wise and topic-wise
   compilations, 32 shifts): https://rank.qmaths.in/rrb-ntpc-ug-2025-question-paper-pdf-download
2. English complete papers PDF: https://cdn.qmaths.in/pdfs/rrb-ntpc-ug-2025/whole/RRB-NTPC-UG-2025-EN-All-Papers.pdf
3. English Mathematics PDF: https://cdn.qmaths.in/pdfs/rrb-ntpc-ug-2025/maths/RRB-NTPC-UG-2025-EN-Maths.pdf
4. English Reasoning PDF: https://cdn.qmaths.in/pdfs/rrb-ntpc-ug-2025/reasoning/RRB-NTPC-UG-2025-EN-Reasoning.pdf
5. English General Awareness PDF: https://cdn.qmaths.in/pdfs/rrb-ntpc-ug-2025/gk/RRB-NTPC-UG-2025-EN-GA-GK.pdf
6. English GA topic-wise PDF: https://cdn.qmaths.in/pdfs/rrb-ntpc-ug-2025/gk-topicwise/RRB-NTPC-UG-2025-EN-GK-Topicwise.pdf
7. Local source file (added to the repository root by the candidate): `RRB-NTPC-UG-2025-EN-All-Papers.pdf` — the file converted for Sections 1–6; identical in content to source 2 as listed.
