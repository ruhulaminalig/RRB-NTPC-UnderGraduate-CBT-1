# 09 · Reasoning — solution-method sources (YouTube)

Companion to `06-REASONING-MCQs-SOLUTIONS.md`. `02-REASONING-SOURCE.md`
records *what topics* the 2 Jan Shift-1 paper contained. This file
records *how the questions are solved*: methods taught in YouTube
solution videos, mined family-by-family and applied to the 23 practice
MCQs in `06`.

Every MCQ in `06` now carries **5 methods**: Methods 1–4 are distinct
working routes (direct placement/working, diagram or shortcut,
question-first route, option elimination/test), and **Method 5 is the
logical fallback** — derivation from the definitions (facing
directions, generations, letter positions, turn angles, rank counting),
explaining *why* the method works, with a cement check. Techniques are
cross-tagged **RV1–RV10**. Where a method is a plain derivation with no
clean video behind it, the mapping table says so — it is not attributed
to any video.

## Transcript policy

Rule (as in Rounds 4–7 and `08`): **a video is cited only after its
transcript was actually fetched and read** (YouTube watch-page fetch,
2 January 2027). Long single-take classroom videos sometimes return raw
page script instead of a transcript; those are listed as failed fetches
below, not mined. Descriptions are never treated as transcripts.

## Mapping — MCQ → videos mined

| MCQ(s) | Family | Videos mined | Methods carried into `06` |
|---|---|---|---|
| R1–R3 | Circular seating, facing centre | RV1 | fix-a-start placement, seat numbering, neighbours/opposite seat arithmetic, case elimination, read-off |
| R4–R5 | Row facing north | RV1 (definite-first/cancel transfer, labelled) | seat numbering 1–5, definite ends first, pair enumeration, option impossibility |
| R6–R7 | Stack of boxes | RV1 (transfer, labelled) | top-down numbering, immediate-below chain, position-difference counting |
| R8, R9 | Blood relations | RV2 (chain/tree concept only — weak video, flagged) + derivation | family-tree generations, sibling-shared-parents logic, side (maternal/paternal) naming |
| R10, R11 | BODMAS | RV10 (also `08` V16) | priority ladder, bracket-first, chunked term, required-value option test |
| R12 | Letter-shift coding (+1, −1, +1) | RV3 (aligned gaps, verify every letter) | gaps written under letters, wrap-around A−1=Z, letter-by-letter option elimination |
| R13 | Position-sum coding (BOOK=43) | RV3 (positions below letters, sum), RV4 (position recall) | verify the given code first, position-sum, option-total test |
| R14 | Number series (cubes +2) | RV9 (learn cube table; identify type first) | $n^3+2$, cube-table recognition, triangular differences, cube-test options |
| R15 | Number series ($n^2+n$) | RV9 (square table) | $n^2+n$, consecutive products, difference growth, option test |
| R16 | Alphabet series (growing gaps) | RV4 (letter positions), RV8 (difference-first habit, transfer) | positions under letters, gap row +2,+3,+4,+5, next-gap extension |
| R17, R18 | Direction sense | RV5 (turn = 90°, cancellation) | facing-by-facing walk, diagram, axis cancellation, net-turn check |
| R19, R20 | Rank from both ends | RV6 (opposite-rank conversion, total formula) | $L+R-1$, count-the-people picture, conversion check, option test |
| R21 | Missing number (3×3) | RV7 (row-or-column rule, verify first) | row sums, column pattern, both-rule option test |
| R22 | Odd one out (cubes) | RV8 (three-equal-one-differs principle), RV9 (cube table) | cube recognition, root test, square-vs-cube trap |
| R23 | Word formation | derivation (no clean video found — see failures) | letter-bank cross-off, absent-letter scan, frequency count |

## Videos analysed (fetch = transcript read)

- **RV1 — Kartik Anand, "Seating Arrangement Reasoning Tricks
  (Circular)"** (`WlrFGqTDj7E`, 15:30, chunks 0–1/2 read; Hindi+English).
  Techniques mined: facing the centre, **right = anticlockwise, left =
  clockwise**; fix one person anywhere as the start (he places G
  arbitrarily); place definite clues first; write *uncertain* candidates
  in **both** possible seats (either/or circles) and log unplaced clues
  outside; cancel impossible seats with a cross; confirm a seat by
  contradiction ("if C sat here, the architect's seat would already be
  occupied — so C's seat is confirmed"); keep multiple case-circles and
  eliminate whole cases when a clue's required seat is taken; finally
  read the answers off the completed circle. This drives R1–R3 and, by
  labelled transfer (definite-first, numbering, cancellation), R4–R7.
- **RV2 — Board Infinity, "Blood Relation Reasoning Tricks"**
  (`zWESR9liNuc`, 7:01, chunk 1/1 read; **weak source** — after a correct
  opening (blood relation = the family tree / chain of relationships
  through family members, with relation vocabulary such as
  daughter-in-law, grandfather), the recording drifts off-topic into a
  calendar-class apology and chat). Only the tree/chain concept is
  mined; R8/R9 methods are generation-and-side derivations built on it,
  and are labelled as derivations in the mapping above.
- **RV3 — Puzzle Monster, "Coding Decoding (Letter Series) Reasoning
  Tricks"** (`507f2PC95yI`, 12:37, chunks 0–1/2 read). Techniques mined:
  write the word and its code **aligned one above the other**; check
  letter counts match (one-to-one mapping); find the gap for *every*
  letter and **verify the pattern on all of them** before applying it
  (his MANGO→NBOHP +1 example, ending-first checks); for number codes,
  write each letter's **alphabet position below it** and operate on the
  positions (HAND: 8+1+14+4 = 27); if normal positions give no relation,
  try **reverse positions** (BET: 25+26+7 = 58); use a same-position
  anchor letter when it stays fixed. Drives R12, R13.
- **RV4 — Vinutha's Math Channel, "Letter Coding Trick! A=1 … Z=26"**
  (`qD7M5Y7QJTQ`, 17:34, chunk 0/2 read; Kannada audio — the English
  words/numbers he recites are clear). Techniques mined: instant
  letter→position recall by mnemonic anchors (E=5 "evening at 5", F=6
  "fix-six", H=8, I=9 "I know it" → nine, J=10, K=11 "Kings XI", L=12
  clock, **M=13 middle of 26**, N=14 "Nov 14", O=15, P=16, Q=17, R=18
  voting age, S=19, T=20 T20) and the reverse row Z=1… A=26. Used for
  fast positions in R13 (P+E+N) and R16 (B, D, G, K, P positions).
- **RV5 — Win Academy, "Direction & Distance Type-2"**
  (`6HheR9-fStE`, 25:34, chunk 0/3 read; Hindi ASR rough, core rules
  legible). Techniques mined: a right turn is a **90° clockwise** turn
  and a left turn **90° anticlockwise**, taken from the way the person
  is *facing* (North → right turn → East → right turn → South …);
  **two same-side turns = opposite direction**; **four same-side turns
  = back to the start facing** (360°); one right + one left **cancel**.
  Drives the facing-walk steps of R17, R18 (distance legs then cancel
  on each axis).
- **RV6 — Garhewal Education Hub, "Ranking // part 2"**
  (`dUWlXn3P868`, 12:07, chunk 1/1 read; Hindi ASR partly garbled —
  formulas legible, some example numbers not reliable). Techniques
  mined: fix the line's ends first (left = start/top, right = end/
  bottom); **opposite-end rank = total − given rank + 1** (used
  repeatedly in his examples); **total from both ends = left rank +
  right rank − 1** (stated in his worked total question). Drives R19,
  R20; the double-counting *why* is derived in `06`.
- **RV7 — Doubtnut, "Find the missing number … row-wise or
  column-wise"** (`tNKERFtr7gs`, 1:53, chunk 1/1 read; Hindi). Techniques
  mined: the rule may run **row-wise or column-wise** — first find
  which, by checking the pattern on the *complete* lines (his column
  example: multiply the two numbers, add the first → third number),
  then apply the same rule to the incomplete line and solve backwards
  for ?. Drives R21 (verify on complete rows/columns first).
- **RV8 — Sarkari Naukri Updates (Pankaj), "Odd One Out Reasoning Full
  Chapter"** (`zNA3dCqV-jg`, 2:03:03, chunks 0 and 2/10 read; Hindi).
  Techniques mined: classification means **make three options equal on
  one basis and separate the fourth** ("don't hunt for the odd one —
  make three similar"); preference order for letter questions —
  **difference from every side first** (consecutive gaps, alternate
  gaps, symmetry of gaps), then opposite letters, then vowel/consonant
  count/arrangement. The three-equal principle drives R22 (three
  cubes, one non-cube); the difference-first habit transfers to R16.
- **RV9 — Careerwill Reasoning (Bharat Sir), "Number Series Reasoning
  2026 — One Shot"** (`qb49tIfu_Ew`, 1:49:04, chunks 0–1/11 read;
  Hindi). Techniques mined: number-series is not magic — **memorise
  the tables first** (multiplication 1–20, primes to 100, **squares to
  30, cubes to 20**, and the $x^2\pm1$, $x^2\pm x$, $x(x\pm1)$ family),
  because square/cube-logic questions are exactly where students get
  stuck; then **identify the series' nature/type first** — his types:
  difference (±) series (the most common, ~90% of questions),
  multiply/divide, square/cube, alternate, double-operation, and
  previous-two-numbers-sum; a prime-number logic, when present, takes
  top priority. Recognition heuristics: slow growth ⇒ difference
  series; if the end terms do not even double, it is not a
  multiply series. Worked difference examples in chunk 1 (diffs
  15, 17, 19 → next 21; diffs 8, 12, 16, 20 → next 24). The cube/square
  tables are what make R14 ($n^3+2$), R15 ($n^2+n$) and R22 (perfect
  cubes) recognisable at sight.
- **RV10 — RBE Revolution By Education (Shubham Sir), "BODMAS &
  Simplification Marathon"** (`aA3J03Ughl4`, 2:10:22, chunk 0/14 read;
  Hindi — the same video analysed as V16 in `08`). Techniques mined:
  priority **Bracket > Of > Division > Multiplication >
  Addition/Subtraction**; equal priority goes **left to right**; the
  vinculum/bar outranks everything. Drives R10, R11 (bracket-first).

## Fetched but NOT used (transcript policy)

- `BYWPer5sLPo` (blood relations, NTPC-titled) — ASR transcript is
  unrelated gibberish; not mined (RV2 covers the tree concept, weakly).
- `yinNGtb5mzA` (Parcham, coding basics) and `8nKZa9nmfpc` (Parcham,
  blood relations 2026) — watch-page fetch returned raw page script
  instead of a transcript, so neither was read as a lesson; not cited
  (their descriptions were not treated as transcripts).
- `qmnERG9Uj2M`, `CLkubSUMcMg` (Adda247 number series) and
  `_huQgXTuKLg` (Adda247 order & ranking) — same script-instead-of-
  transcript fetch failure; not cited (RV9/RV6 cover those families).
- `NNEkXxAcrTc` (direction sense, Tamil) — ASR returned fragments only
  ("foreign" throughout); not mined (RV5 covers turn rules).
- `hn3uCgTAM6U` (seating, facing in/out) and `agYI44Qej74` (complex
  circular seating tricks) — no transcript returned by the fetch; not
  cited (RV1 covers circular seating with a full readable transcript).
- `FnoDkIxmBSU` (rank question short) — transcript is music only; not
  cited (RV6 covers ranking).
- Word formation (R23): targeted searches surfaced guides and anagram
  puzzles but **no cleanly fetched worked-solution video**; R23's
  methods are therefore labelled derivations (letter-bank elimination)
  in the mapping table rather than attributed to a video.

## Diagrams (original schematics)

Hand-coded SVG schematics (`assets/generate_reasoning_diagrams.py` ->
`assets/diagrams/`), inserted in `06` after the Answer line of the
first question of each type that needs a picture. Generic teaching
figures (placeholder seats/names), each labelled "(schematic)" and
render-QA'd:

| File | Question | Shows |
|---|---|---|
| `assets/diagrams/r1-seating.svg` | R1 (circular seating R1-R7) | 8 seats facing centre; right = anticlockwise cue |
| `assets/diagrams/r8-family.svg` | R8 (blood relations R8-R9) | Top-down tree: D -> C -> A, B |
| `assets/diagrams/r17-direction.svg` | R17 (direction R17-R18) | N-E-S walk; net displacement dashed |
| `assets/diagrams/r20-row.svg` | R20 (ranking R19-R20) | 18-cell row; Total = L + R - 1 brackets |
