# RRB NTPC UG 2025 CBT-1 Papers — Conversion and Analysis

**Source examined:** QMaths, “RRB NTPC UG 2025 CBT-1 Question Paper PDF
with Answer Key” (English compilations: complete papers, and section-wise
Maths / Reasoning / General Awareness PDFs, stated as 32 shifts).
**Date of examination:** 29 December 2026.
**Companion file converted so far:** [`papers/SET-01-ENGLISH.md`](./papers/SET-01-ENGLISH.md)

---

## 1. Download result — honest status

direct file download into this workspace is **not possible** from the
sandbox, for two independent reasons, both tested on 29 December 2026:

1. **Sandbox internet is restricted** to a small host allow-list
   (GitHub, npm and PyPI package hosts). A direct `curl` — and a Python
   `urllib` request — to `cdn.qmaths.in` both fail at the TLS handshake
   (`SSL_ERROR_SYSCALL` / connection closed). The same failure occurred
   earlier for other non-allow-listed hosts.
2. **The web-page viewer can read the PDFs but cannot download them.**
   Through the viewer, each English section PDF returns its text layer —
   but the viewer parses **only the first 30 pages** of a PDF. Each
   32-shift compilation runs to far more than 30 pages, so the returned
   text stops mid-set (for example, the Maths text ends part-way through a
   later set at Q8). It also returns no page images, so figure-based and
   diagram-based questions (which the compilations place at the end of
   each section) cannot be converted faithfully this way.

**Therefore, as anticipated in the request: the original PDF file is
needed from you.** Section 5 lists exactly which file to attach. Once it
is in the workspace, conversion is done locally by script
(`scripts/convert_qmaths_pdfs.py`) — every shift, every question,
including image-based questions rendered per page — with no transcription
loss.

What *was* possible without the file: Set 1 (both opening chunks of each
section PDF) is complete and has been converted accurately. That
conversion, and the analysis of Set 1 below, are the deliverable for this
turn. Nothing in Section 3 is presented as a 32-shift statistic.

## 2. English files on the source site

| Compilation (English) | Content | Size as listed |
|---|---|---|
| Complete papers | All 3 sections + answer key, 32 papers | 16 MB |
| Reasoning (section) | Reasoning only, 32 papers | 6 MB |
| Mathematics (section) | Maths only, 32 papers | 6 MB |
| General Awareness (section) | GA only, 32 papers | 7 MB |
| GA topic-wise | GA regrouped by topic | 7 MB |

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

## 4. What the full conversion will add

Once the PDF is supplied (Section 5), the following replace the
single-shift reading above:

1. All 32 shifts converted to Markdown, shift-wise and section-wise,
   with answer keys and image-based questions flagged per page image.
2. Machine-counted topic distribution across all shifts per code
   (M/R/G), variance between shifts, and any change justified to the
   indicative ranges in `SYLLABUS.md` — ranges will only be revised on
   the full count, never on one shift.
3. A GA topic-wise Markdown file (from the topic-wise compilation, if
   supplied) organised by G-cluster for fact-cluster revision.
4. Rotation rounds for the nine-day schedule drawn from authentic UG
   questions at the correct level, family-tagged.

## 5. File needed from you

Please attach **one** of the following in your reply (the complete-papers
file is preferred — one file covers everything):

- **Preferred:** `RRB-NTPC-UG-2025-EN-All-Papers.pdf` — English, all
  sections, 32 papers (listed as 16 MB), or
- the three English section files:
  `RRB-NTPC-UG-2025-EN-Maths.pdf`,
  `RRB-NTPC-UG-2025-EN-Reasoning.pdf`,
  `RRB-NTPC-UG-2025-EN-GA-GK.pdf`, and, if convenient,
  `RRB-NTPC-UG-2025-EN-GK-Topicwise.pdf`.

No account, payment or form on the site is needed from this side — only
the file itself, attached here so it lands in the workspace. On receipt,
conversion and the full analysis in Section 4 will be completed and
merged by pull request, as before.

## 6. Files produced in this turn

| File | Contents |
|---|---|
| `papers/SET-01-ENGLISH.md` | Set 1 converted in full: GA 40 + Maths 30 + Reasoning 30, syllabus-tagged, answers in collapsible keys |
| `PAPERS-ANALYSIS.md` | This file: download status, Set 1 counts and reading, level confirmation, upload request |
| `scripts/convert_qmaths_pdfs.py` | Local PDF→Markdown converter, ready to run on the uploaded file |

## 7. Sources

1. QMaths listing page (English complete, section-wise and topic-wise
   compilations, 32 shifts): https://rank.qmaths.in/rrb-ntpc-ug-2025-question-paper-pdf-download
2. English complete papers PDF: https://cdn.qmaths.in/pdfs/rrb-ntpc-ug-2025/whole/RRB-NTPC-UG-2025-EN-All-Papers.pdf
3. English Mathematics PDF: https://cdn.qmaths.in/pdfs/rrb-ntpc-ug-2025/maths/RRB-NTPC-UG-2025-EN-Maths.pdf
4. English Reasoning PDF: https://cdn.qmaths.in/pdfs/rrb-ntpc-ug-2025/reasoning/RRB-NTPC-UG-2025-EN-Reasoning.pdf
5. English General Awareness PDF: https://cdn.qmaths.in/pdfs/rrb-ntpc-ug-2025/gk/RRB-NTPC-UG-2025-EN-GA-GK.pdf
6. English GA topic-wise PDF: https://cdn.qmaths.in/pdfs/rrb-ntpc-ug-2025/gk-topicwise/RRB-NTPC-UG-2025-EN-GK-Topicwise.pdf
