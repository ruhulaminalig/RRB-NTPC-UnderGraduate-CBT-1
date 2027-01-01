# Round 4 · Percentage (M2) — Sources and Cleaned Transcripts

**Purpose:** every source behind `ROUND-04-MATHS-FIRST-MCQ.md`, in one verifiable place.
**Compiled:** 1 January 2027. **Exam target:** RRB NTPC UG CBT-1, 8 January 2027.

## How to verify any source in this file

1. **Videos:** open `https://youtubetotranscript.com/transcript?v=` followed by the video ID,
   or open the YouTube link directly. Chunk numbers below refer to that transcript service's chunking.
2. **Exam questions:** every authentic heading in the MCQ file gives Set and question number.
   The matching record is in `papers/2025-EN/_questions.jsonl` in this repository
   (3,200 records; fields `set`, `section_q`, `stem`, `options`, `answer`, `flags`).
3. **Websites:** open the URL printed next to each entry.
4. **Arithmetic:** every worked number below was recomputed when this file was written.
   Where auto-captions garbled a number, the correction is flagged in [square brackets].

## Transcript policy (read first)

The lectures are spoken in Hindi/Hinglish. The transcripts below are **faithful cleaned
English renderings**: greetings, batch promotions, chat moderation and like/subscribe
requests are omitted; **every teaching segment — rule, example, number and option trick —
is retained** and translated into correct English. Auto-caption number errors are corrected
arithmetically and marked. Wording is cleaned, teaching content is not summarised away.

## Source index

| # | Source | Type | Main use in the MCQ file |
|---|--------|------|--------------------------|
| S1 | RRB NTPC UG 2025 papers, this repo (`papers/2025-EN/_questions.jsonl`) | Exam data | All 29 authentic questions, options, keys, Set/Q numbers |
| V1 | Careerwill (Rahul Deshwal), "Railway Exams 2026 \| Percentage Top 100 Questions", `r6wM7im5v_U` | Video, Hindi | Base-100 ratio routes, marks unitary, fraction shortcuts (Q5, Q13–Q16 family) |
| V2 | SelectionWay (Gagan Pratap), "Successive Discount ki Poori Trick", `7_u3xXxam5M` | Video, Hindi | Choosing 100-method / formula / ratio method by data-friendliness (Q6–Q8, Q21, Q24) |
| V3 | SelectionWay Railway (Gagan Pratap), "RRB NTPC 2026 Maths 🔥 Percentage \| Day-1", `d-ycuWmoJQU` (3 Dec 2026) | Video, Hindi | NEW: multiple/unit-digit option checks (Q18, Q25); deviation corroboration (Q16, Q26, Q27) |
| V4 | Adda247 SSC (Hariom Sir), "SSC GD Math Classes 2026 \| Percentage One Shot", `z-r2v6PYgTA` (6 Apr 2026) | Video, Hindi | NEW: type taxonomy check; cancel-first; A-vs-B flip — mostly corroboration, see §6 |
| V5 | Inspector Mohit Goyal Maths, "Percentage One Shot 2026 🔥 SSC Maths", `xJZaORkIJ2E` (5 May 2026) | Video, Hindi | NEW: digital-sum / multiple / range option attacks (Q25); alligation check (Q26–Q28) |
| W1 | PracticeMock, "Ratio and Proportion for Questions RRB NTPC" | Website | Option elimination by divisibility (PR #56 round) |
| W2 | BookOfExams, "Approximation Questions for Bank Exams" | Website | Scan options first; approximate and pick the closest (PR #56 round) |
| W3 | Physics Wallah, "RRB NTPC Maths Percentage: Tips, Tricks and Solved Problems" | Website | Corroboration: percent-change base, fraction equivalents |
| W4 | PrepGrind, "RRB NTPC Percentage and Ratio: Complete Concept Guide" (10 Jan 2026) | Website | Corroboration: multiplier method, successive formula, fraction chart |
| W5 | PracticeMock, "Percentage Questions for RRB NTPC" (26 May 2026) | Website | Corroboration: 100-method, successive change, consumption-cut formula |
| W6 | Sahil Dubey, "Percentage Notes for SSC and Railway Exams" (24 Oct 2026) | Website | Corroboration: price-rise consumption cut r/(100+r); savings example = Q16 pattern |
| W7 | BookOfExams, "Percentage Questions for SSC CGL with Answers and Shortcuts" (19 Oct 2026) | Website | Corroboration: eight SSC patterns incl. A-more-than-B flip, elections |
| W8 | SSC Education, "Percentage Notes for SSC: Formulas, Tricks, Examples + MCQs" | Website | Corroboration: x% of y = y% of x swap; equivalent single discount |
| W9 | SATHEE–IIT Kanpur, "Percentages Master — Quick Revision" (RRB) | Website | Corroboration: formula list incl. points-vs-percent warning (Q33) |

URLs for W1–W9 are printed in §5. No method in the MCQ file rests on a website alone;
websites only corroborate video-taught routes or exam-paper routes.

---

## 1. Video V1 — Careerwill percentage marathon (`r6wM7im5v_U`)

YouTube: https://www.youtube.com/watch?v=r6wM7im5v_U — chunks 2–6 and 9 fetched in earlier rounds.
Cleaned English rendering of the teaching content:

- **Price–consumption ratio method.** Keep expenditure unchanged. Write the price side on
  base 100 (e.g. price +20% → 120) and the expenditure side on base 100 (unchanged → 100).
  The consumption ratio is the inverse pairing of these two sides, simplified (120:100 → 6:5).
  Read the consumption change in ratio parts, then scale the parts to the given kg/rupee difference.
- **Equalising two year-ratios (population).** Build each year's ratio on base 100
  (e.g. 125:80 and 125:64), scale both so the compared quantity matches, then read the
  gap in parts and scale the gap to the given population.
- **Single-percent fraction shortcut.** 25% = 1/4. Start in parts: 4 parts, rise takes it
  to 5 parts. To cut back, remove 1 part from 5: 1/5 = 20%. General lesson: compute the
  change on the *new* base when returning.
- **Marks by unitary scaling.** 16% of maximum = 512 → 1% = 32 → maximum = 3200.
  Then any score converts directly (672/32 = 21%).
- **Passing-marks equation.** "30% + 15 = 42% − 21" style two-sided marks problem:
  the gap between the two percentages equals the gap between the two mark values;
  12% = 36 → 1% = 3.
- **Successive change by fraction-ratio multiplication.** 15% = 3/20: parts go
  20 → 23 → 17. On base 400 that is 400 vs 391 — multiply the fraction ratios directly.
- **More fraction routes (chunk 9).** A fraction divided by a fraction, read as a percent.
  A fraction-sum equation: 50% = 1/2 and 20% = 1/5, multiplied by 3/2 gives 648, so the
  whole is 4320. 57½% = 23/40 parts: 378 = 6 × 63, so the original is 240 parts-scaled.
  "20% of a number added to 96 gives the number": in parts, 96 is 4 parts, so the number is 120.
- **Divisibility option trick.** In a product question the answer must contain a hidden
  factor (his example: factor 11 in the chain). Only one option is divisible by 11;
  mark it without finishing the multiplication. [This is the seed of the Q18/Q25 checks in §6.]

## 2. Video V2 — Gagan Pratap, successive discounts (`7_u3xXxam5M`)

YouTube: https://www.youtube.com/watch?v=7_u3xXxam5M — chunks 0–2 fetched.
Cleaned English rendering:

- **Meaning.** A successive discount is just successive percent decrease on the marked price.
- **100-method.** Chain on base 100: 100 → 70 → 56 → 50.4 for three discounts;
  net discount = 49.6%.
- **Formula method.** Two discounts x and y: net = x + y − xy/100. Three discounts:
  add the three pairwise terms and subtract the triple product/10000. Signs matter —
  a discount is a negative change.
- **Ratio method.** Express each discount as a fraction ratio on the marked price:
  16⅔% = 1/6, so ₹6 becomes ₹5; 12.5% = 1/8, so ₹8 becomes ₹7. Successive means direct
  multiplication: marked price 48 → selling price 35, discount 13 on 48, read as percent.
- **Teacher's selection rule.** Formula is best for plain numbers (9% and 17% → 24.47%);
  ratio is best when percentages are fraction-friendly (16⅔% and 12.5%). Always pick the
  route the data invites — this rule drives the method choice in Q21 and Q24.

## 3. Video V3 — Gagan Pratap, RRB NTPC 2026 Percentage Day-1 (`d-ycuWmoJQU`)

YouTube: https://www.youtube.com/watch?v=d-ycuWmoJQU — SelectionWay Railway, 3 Dec 2026.
Chunks 0, 2, 4, 6, 8, 10, 12, 13 fetched for this file. Cleaned English rendering,
teaching segments only, in lecture order:

- **Weightage.** About 90% of arithmetic questions come from roughly 10 chapters;
  percentage alone gives about 2–3 questions per shift in NTPC and Group D.
- **Multiplier method (chunk 2).** A number increased by 27% becomes 127% of itself,
  i.e. ×1.27. "Ugly" percentages are handled through fractions: +16.66% (=1/6) turns x
  into 7x/6; −6.25% (=1/16) turns y into 15y/16. Every number is itself 100%: +24%
  means 100% → 124%. In ratio parts, 24% = 6/25: start 25 units, add 6 → 31.
  −35% = −7/20: start 20, subtract 7 → 13. +37.5% = 3/8: start 8, add 3 → 11.
  −28.56% = −2/7 [since 14.28% = 1/7]: start 7, subtract 2 → 5.
- **"What percent is A of B" (chunk 2).** The asked quantity goes on top, the base below.
  4% of a number as a percent of 18% of the same number: 4/18 = 2/9 = 22.22%
  (using 1/9 = 11.11%). (1/20) as a percent of (11/80): 4/11 = 36.36%
  (using 1/11 = 9.09%).
- **Chained percent-of (chunk 2).** "K's 20% is 10 less than 1800% of 15": 1800% of 15
  is 270 (his shortcut: 100% = 1, so the two zeros cancel), minus 10 is 260,
  times 5 is K = 1300. A number whose 4/7, then 20%, then 40% gives 336: the answer
  must be a multiple of 7 and of 25, and only one option's last two digits are
  divisible by 25 — solved from the options. [Multiple-checking, see §6.]
- **Pass/fail difference (chunk 4).** A student scores 91% and passes by 187 marks;
  at 36% he fails by 67.5 marks. Rule taught: *difference in percent = difference in
  marks.* 91 − 36 = 55% ↔ 187 + 67.5 = 247.5 marks → 1% = 4.5 → maximum 450.
  [Caption garble "4400" corrected: 4.5 × 100 = 450.]
- **Consumption / manpower / rectangle flip (chunk 4).** Petrol price ₹95 → ₹110 is
  +15 = 3/19, so consumption must fall 3/22 ≈ 13.6% to keep spend fixed (shortcut:
  same numerator 3, denominator becomes 19+3). Factory output falls 12% = 3/25 with
  manpower, so working hours must rise 3/22. Rectangle length +40% = 2/5, so breadth
  must fall 2/7 ≈ 28.57% to keep area fixed. Rule: *one side up by a/b → other side
  down by a/(a+b); one side down by a/b → other side up by a/(b−a).*
- **Deviation method for total change (chunk 6).** Income = expenditure + savings.
  Convert each "x% more/less than" into ratio parts, multiply each part by its own
  percent change (×100 scaling to avoid decimals), add the signed changes, divide by
  total parts. Worked in class: washing machine vs TV (parts 3:2 after quantity
  weighting; +30% on 3 and −19% on 2 → net +10.4%); A 40% above B (parts 7:5;
  −20% on 7 and +38% on 5 → +25/6 % ≈ 4.17%); construction budget 5:3:2 with
  changes +5%, +10%, −20% → (25 + 30 − 40)/10 = 1.5%. Wherever the sign between
  components is plus, deviation applies.
- **Successive change, three routes (chunk 8).** Same example (+20%, +30%, −10%)
  solved three ways: (1) 100-method: 100 → 120 → 156 → 140.4, net +40.4%;
  (2) ratio method: (6/5)(13/10)(9/10) = 351/250, so 250 → 351, rise 101/250 = 40.4%;
  (3) formula: x + y + xy/100 with signed rates. Drills: +25% & +8% → 35%;
  +14% & +9% → 24.26%; +20% & −7% → 11.6%; −8% & −15% → −21.8%;
  +x% then −x% → −x²/100 (always a fall). Explicit instruction: learn both ratio and
  formula routes and choose by the data.
- **Fuel approximate (chunk 10).** −55%, −35%, −45%, then +40%: convert to fractions
  (9/20 × 13/20 × 11/20 × 7/5), use 7×11×13 = 1001, numerator ≈ 9000 over 40000
  = 9/40 = 22.5% remains → ≈77.5% fall. Options are far apart, so approximate
  finishing is legitimate.
- **Multiplication means successive (chunk 10).** Revenue = price × units sold:
  price −7%, units +20% → −7 + 20 − 1.4 = +11.6% revenue. Company revenue
  +20%, −10%, +15% combined pairwise in the head → +24.2%. Area = base × height:
  +8% and +4% → 12.32%. Cone curved surface πrl: +8% radius, −15% slant height
  → −8.2%. Circle area πr²: the same percent applies twice because radius is multiplied twice.
- **Population and option checking (chunk 12).** +20% per decade twice = (6/5)² = 36/25;
  the answer must end in two zeros — answer from the options. Birth 12% minus death 7%
  = net +5%/year; (21/20)³ with 21³ = 9261; or approximate: three years ≈ 15.76% ≈ 16%
  of 24,00,000. Product endings: 5100 × 1.38 × 0.80 ends in 4 after the decimal —
  only one option does. Bike ₹1,00,000 × 0.82 × 0.93 must end in 2 — only one option does.
  ₹11,875 × 1.1 × 1.44 × 0.7 must be a multiple of 9 and of 11 — digit-sum check kills
  three options. Town 15500 × (131/100)(5/4)(12/25): multiple-of-3/31 and unit-digit checks.
  Reverse sales problem (final ₹16,12,00? [caption: 161200] after +4% and +24%):
  fraction multipliers (26/25)(31/25), scale 625 → 806, ×200 back to the start;
  digital-sum and approximate routes both noted as valid.
- **Close (chunk 13).** Restates that digital-sum and approximate option attacks are
  legitimate finishes when options are far apart; full chapter declared covered:
  basics, deviation, exam-based questions, successive change, population.

## 4. Video V4 — Hariom Sir, SSC GD Percentage One Shot (`z-r2v6PYgTA`)

YouTube: https://www.youtube.com/watch?v=z-r2v6PYgTA — Adda247 SSC, 6 Apr 2026.
Chunks 0, 2, 4, 6, 7 fetched. Type-wise structure (his taxonomy): Type 1 basics,
Type 2 A-vs-B, Type 3 area/volume, Type 4 successive percent, Type 5 population/base.
Cleaned English rendering:

- **Type 1 basics (chunk 0).** Percent of marks = (obtained / total) × 100, and
  *cancel the common factor before multiplying*: 126/175 × 100 → divide by 25 → 18 × 4
  = 72%. 66/80 × 100 → cancel → 82.5%. Cutoff 522/600: divide by 6 → 87%.
- **Type 2, A vs B flip (chunk 2).** Sugar +40%: 100 → 140, consumption cut = 40/140
  = 200/7 = 28 4/7%. Workers +14 2/7% (= 1/7, parts 7 → 8): days to finish fall 1/8
  = 12.5%. Meeta's income 125% above Seeta's (= 5/4): Seeta 4 parts, Meeta 9 parts,
  so Seeta is less by 5/9 = 55.55%. [Same flip rule as V3; corroborates Q13–Q15.]
- **Type 3, area/volume (chunk 2).** Length +10%, breadth +20% → area change by
  a + b + ab/100 = 32%. Cuboid volume = l × b × h, so three successive changes multiply.
- **Type 4, successive (chunk 4).** +50% then −50%: net −25%, shown by formula and by
  the shortcut r²/100 (50²/100 = 25). +25, −16, +25 → +5%. Salary +25% then −12%
  → +10%. Scooter +10%, +5%, +15%: pairwise netting, or the three-change formula,
  or fraction multipliers (11/10)(21/20)(23/20) with cancellation before multiplying.
- **Type 5, population/base (chunk 6).** Scooter ₹500 falling 12% twice via (88/100)²,
  finished by last-digit/digit-sum check → ₹38,720. RBC count 54,000 rising 5% twice
  via (105/100)², cancelling 5s → 59,535 [teacher's first spoken figure corrected in
  class]. Village: −10% deaths, then −25% of the remainder leave, 2025 remain:
  fractions (9/10)(3/4) = 27 parts ↔ 2025, scale 75, original 40 × 75 = 3000.
  Machine ₹8,000 with −5%, −10%, −15%: cancel each /100 by 5, finish by unit digit 4
  → ₹5,814.
- **Close (chunk 7).** Types 6–10 are announced for the next class; the remainder is
  batch promotion (omitted here).

## 5. Video V5 — Mohit Goyal, Percentage One Shot 2026 (`xJZaORkIJ2E`)

YouTube: https://www.youtube.com/watch?v=xJZaORkIJ2E — Inspector Mohit Goyal Maths,
5 May 2026. Chunks 0, 2, 4, 6, 8 fetched. Cleaned English rendering:

- **Digital-sum option attack (chunk 0).** For 64% of 512 + 46% of 215, all options
  share most digits (differing in one digit). Compute only the digital sum (casting out
  nines) of the asked value — 7 — and mark the one option with digital sum 7.
  Doctrine stated: *only multiply in full when forced.* Fraction recognition drills:
  7.14% ≈ 1/14, 66.67% ≈ 2/3; with 21.84 visible, the answer 104 is spotted as
  2100 + 84 without written work.
- **Percent-of-percent to unitary (chunk 0).** 20% of 35% = 7%; value 240.8 → 1%
  = 34.4 → 18% = 619.2. And 13% of 16% of x = 59.28: digital sum fails (several
  options share it), so he brackets: the multiplier is about 50, excluding far options,
  then narrows to the 2850 option. [Range/bracket attack, see §6.]
- **Work A, then B, then combine (chunk 2).** Skip intermediate equalities; write only
  the decisive step. A is 40% above B (parts 7:5 in his example), A −20%, B +38%:
  net change on the total by parts — the class shortcut pairs each component's change
  with its part-weight. [Caption numbers partly garbled; principle = deviation, as V3.]
- **Successive netting in any friendly order (chunk 2).** −30%, +40%, +5%: fraction
  route (7/10)(7/5)(21/20) = 1029/1000 → +2.9%; or net −30/+40 first (−2%), then +5%
  → +2.9%, done mentally. Ugly data (+23%, +12%, −34%): net the first pair
  (37.76%), round the second product slightly (38 × 34) → ≈9% fall, option B.
  Net-percent needs no pen; fraction route can fail on ugly data, so carry both.
- **Alligation / deviation cross (chunk 2).** 15% of A plus 30% of B equals 24% of
  (A+B): A:B = (30−24):(24−15) = 2:3. Given the larger number exceeds the smaller by 4,
  the numbers are 8 and 12 — answer read from the ratio alone. Two numbers sum to 205;
  first −5%, second +10% equalise them (95:110 parts): the smaller original number is
  the 95-part option, marked without solving.
- **Reverse by dividing the chain (chunk 2).** Result after +15%/−15% is 782: divide
  by 115 and 85 (per-100 factors) to recover the original, then apply −25%, +25%,
  −20% as fractions (3/4)(5/4)(4/5) with 5s cancelling.
- **Approximate option attack on reverse sales (chunk 4).** Final sales after +20%
  and +2%: net ≈ 22.4%. A 20% rise on the far options overshoots/undershoots —
  only two options survive the bracket; exact fraction finish if needed:
  (51/50)(6/5) = 153/125 scaled to the given final value.
- **Signed xy-formula with bracket (chunk 4).** Salary cut 3⅛% then rise 7¼%:
  apply x − y − xy/100 mentally and bracket between 3% and 4% to pick the option —
  approximate xy product (8×3) is enough because options are separated.
- **DS + last-digit for population (chunk 4).** 15250 with +25%, +60%, −57%:
  fractions cancel 5s and 4s; digital sum 2 survives in only one option (C).
  Second finish shown: no zero can appear (a factor 2 remains after cancelling 5s)
  and a 5 must appear (two 5s, one cancelled) — only C qualifies.
- **RPF two-year growth (chunk 4).** +4.4% twice: approximate as 5% twice ≈ 10%,
  bracketing the answer near 88,000 (two options); multiple-of-9 (digital sum) check
  then eliminates one → option B. [Approx + multiple, combined.]
- **Equal / double increments in reverse (chunk 4).** Net +56.25% with two equal
  increments → 25% each (25 + 25 + 6.25). Variant taught: second increment is double
  (or triple) the first — lift each option's R, compute the net for R and 2R
  (e.g. 10% and 20% → 32%), match the given net. [Checked against Q6/Q30: rates are
  given there, not asked — not added, see §6.]
- **Pairwise approx on fuel (chunk 4).** −15%, −45%, +65% style chain: net friendly
  pairs first (−10%, then combine), land near a 43% fall → option C; first check the
  sign split of the options (increase options vs decrease options).
- **Repeating-fraction recognition (chunk 6).** 57/99 = 0.575757… → ×100 = 57.57%,
  spotted without long division.
- **Literacy deviation (chunk 6).** District 3,85,000; 52% literate overall, 51% of men
  literate: reduce to parts (men 24, women 31 of 55), then deviation from the overall
  52% gives women literate = 76%.
- **Remainder chains (chunk 6).** Chocolates passing between people: track only the
  remainder after each percent transfer. Pens/notebooks: convert changed prices back
  to old-price units (2 pens at +25% = 2.5 old pens; 4 notebooks at −20% = 3.2), set
  up the two old-price equations, solve unit prices.
- **Shifting average (chunk 6).** Five subjects average 80% (= 84 each on a 100 scale
  per subject in his numbers); deviations +5, +8, +14, −3 sum to +24, so the sixth
  subject is 84 − 24 = 60. [Deviation family; corroborates Q26 Method 3.]
- **Sequential multiple checks (chunk 6).** 4800 employees, 45% male, 60% aged 25+:
  answer (males under 25) = 18% = 864. Multiple-of-9 check leaves three options;
  approximate 18% ≈ 20% → 960 bracket leaves one (B). Rice bag +20%, −10%, +15%, −25%:
  multiple-of-9 and multiple-of-23 checks, plus pairwise net ≈ −6 to −7% → ≈4400,
  eliminating the 4100 option.
- **Ratio-only finish (chunk 6).** Boys:girls = 2:3, selected 50% of boys and 33⅓% of
  girls: unselected ratio 1:2 → 50%, solved without ever using the total 140.
- **Reverse area chain by multiple check (chunk 8).** Tarun's plot is 10% above Basab's,
  Nakul's is 40% above Tarun's; Nakul has 2695. Reverse fraction factors give the
  answer divisible by 125 — only 1750 qualifies; marked without finishing.
- **Common-multiple choice (chunk 8).** Toffees: 1/10 wasted, 1/8 of total to N,
  difference given as 10. Choose total 80 (or 800) divisible by 10 and 8; work in
  parts, scale by the given difference, apply 35% of the remainder → 126; verify by
  multiples of 9, 5 and 7.
- **Tax-rate alligation (chunk 8).** Two incomes taxed at 30% and 40%, combined rate
  37% → income ratio 3:7; answer must be a multiple of 7 → option D.
- **Salary-split remainder with three checks (chunk 8).** Income 500: tax 25%, then
  30% of remainder on household, 10% of remainder on entertainment; yearly saving.
  All options divisible by 9; divisible-by-125 kills two; divisible-by-7 kills one.
  Teacher's summary: digital sum is one tool alongside large-number divisibility and
  approximation — never rely on a single check.
- **Percent-of-percent insurance (chunk 8).** Car ₹6,25,000 insured at 80%, claim pays
  90% of insured value: 5,00,000 × 90% = 4,50,000; difference from price = 1,75,000. Direct.

---

## 6. Websites consulted

| ID | Page | URL | Takeaway used |
|----|------|-----|---------------|
| W1 | PracticeMock — Ratio and Proportion for RRB NTPC | https://practicemock.com/blog/ratio-and-proportion-questions-for-rrb-ntpc/ | Option elimination by divisibility: if a share must be divisible by its ratio part, only one option can survive |
| W2 | BookOfExams — Approximation Questions for Bank Exams | https://www.bookofexams.in/notes/approximation-questions-for-bank-exams/ | Scan options first; approximate computation is itself a form of option elimination |
| W3 | Physics Wallah — RRB NTPC Maths Percentage | https://www.pw.live/railway/exams/rrb-ntpc-maths-percentage | Percent change always on the old value; part/whole ×100 |
| W4 | PrepGrind — RRB NTPC Percentage and Ratio Guide | https://prepgrind.com/blog/rrb-ntpc-percentage-ratio | Multiplier conversions, a+b+ab/100 netting, fraction chart (12.5%=1/8, 16.67%=1/6, …) |
| W5 | PracticeMock — Percentage Questions for RRB NTPC | https://www.practicemock.com/blog/percentage-questions-for-rrb-ntpc/ | 100-method; successive formula; price-rise consumption cut r/(100+r) |
| W6 | Sahil Dubey — Percentage Notes for SSC and Railway Exams | https://www.sahildubey.com/2026/10/percentage-notes-ssc-railway-exams.html | Consumption-cut formula; income/spend/savings example identical in shape to Q16 |
| W7 | BookOfExams — Percentage Questions for SSC CGL | https://www.bookofexams.in/notes/percentage-questions-for-ssc-cgl/ | Eight pattern list: basics, successive, price–consumption, A-more-than-B flip, pass marks, elections, savings |
| W8 | SSC Education — Percentage Notes | https://www.ssceducation.com/notes/quantitative-aptitude/percentage-notes | x% of y = y% of x swap trick; equivalent single discount d1+d2−d1d2/100 |
| W9 | SATHEE (IIT Kanpur) — Percentages Master | https://rrb.iitk.ac.in/sathee-railway-exams/student-corner/quick-revision/mathematics/maths-percentages-master/ | Error table incl. "percentage points vs percent" — the Q33 trap |

---

## 7. Mapping: source technique → MCQ file (added / kept / checked-and-not-added)

Newly added in this round (inspired by V3 chunk 12 and V5 chunks 4, 6, 8):

| Question | New method | Source | Why it is genuinely applicable here |
|----------|------------|--------|-------------------------------------|
| Q18 (present salary ₹38,500) | **Method 4: Multiple check from options** — present salary must be a multiple of 110; only 38500 fits | V3 chunk 12 (multiple-of-9/11 checks); V5 chunk 8 (sequential divisor checks) | Savings rise is 9 parts on present-salary parts of 110, so present salary = 110 × 350 by construction; the other three options are not multiples of 110 (35000, 39000, 37500). Verified arithmetically 1 Jan 2027. |
| Q25 (tier discount ₹64,125) | **Method 4: Unit-digit and range check** — total must end in 25 and be near ₹64,000 | V3 chunk 12 (unit-digit finishes); V5 chunk 4 (approx bracket + multiple check) | Per item ₹2,565 ends in 5, so ×25 ends in 25: kills 72543 and 25650. Approximate 2565 × 25 ≈ 64000 kills 26125. Only 64125 survives. Verified: 2565 × 25 = 64125. |

Checked in the new lectures and **not** added (would have been template-fitting):

| Technique (source) | Checked on | Reason rejected |
|--------------------|------------|-----------------|
| Equal-and-opposite shortcut −x²/100 (V3 chunk 8; V4 chunk 4) | Q7 (+25/−20), Q8 | Rates are unequal; the net-formula method already captures the exact value. Shortcut applies only when rates are equal. |
| Three-change single formula (V2 chunk 2; V4 chunk 4) | Q8 (+25/−20/+15) | Pairwise netting (Method 1) is the same computation in two steps; a one-line triple formula would duplicate it. |
| Digital-sum attack (V5 chunk 0) | Q4, Q6, Q21, Q30 | Their options do not share digit patterns the way V5's worked example does; DS would not isolate the key. Q4 already has the stronger divisibility-by-120 elimination. |
| Multiple-of-11/9 coincidence check (V3 chunk 12 style) | Q12 (198000), Q17 (6300) | In Q12 the factor 11 appears only after computing 1584 × 125 — not an a-priori requirement. In Q17 the multiple-of-900 property appears only after computing both new amounts. Both would be direct-solution-then-match, the exact fakery removed in PR #56/#57. |
| Percent-of-percent unitary (V5 chunk 0) | Q21, Q24 | No question in the file gives a rupee value for a percent-of-percent chain; successive-discount questions are already covered by factor methods. |
| Equal/double increment reverse (V5 chunk 4) | Q6, Q30 | Rates are given in both; the reverse problem (net given, rates asked) does not occur in the 34. |
| Approximate bracket finish (V5 chunk 4; V3 chunk 10) | Q30 (options 21.39–23.91) | Options are within 2.5 points; approximation cannot separate 23.91 from 23.19 reliably. Exact fraction method retained. |
| Shifting-of-average (V5 chunk 6) | Q26, Q28 | Deviation-from-anchor is already Method 3 / Method 2 there; no multi-subject average question exists in the file. |
| A-vs-B flip fraction (V3 chunk 4; V4 chunk 2) | Q13, Q14, Q15 | Already present as fraction-parts / inverse-proportion / ratio methods. Restating the flip would duplicate them. |
| Deviation on component parts (V3 chunk 6) | Q16, Q17, Q26, Q27, Q28 | Already present as increment view (Q16), women-anchor deviation (Q26) and 5%-anchor deviation (Q27). New lectures corroborate; no new distinct route. |
| Cancel-first before multiplying (V4 chunk 0) | Q2, Q3, Q34 | Already present as fraction methods (20/200 = 1/10; 275/250 = 1.1). |
| Back-solving (general) | All questions | Kept only in Q19 (tax rate), where a two-test bracket beats setting up the equation — decision of PR #57, unchanged. |

Previously existing options-based methods and their sources (for completeness):

- Q4 divisibility-and-bound elimination — V1 divisibility trick; W1.
- Q10 successive bound (must exceed 40%) — V2/V3 successive teaching; bound logic in W2.
- Q19 back-solving bracket — standard exam practice; retained under the PR #57 rule.
- Q24 comparative elimination across schemes — V2 route-selection doctrine.
- Q26 range elimination — weighted-average bound; W2 scan-options doctrine.
- Q28 sign elimination — direction check; W9 error table.

---

## 8. Verification checklist for the reader

- [ ] Open V3 (`d-ycuWmoJQU`) chunks 12–13: confirm the multiple/unit-digit finishes
      behind Q18 Method 4 and Q25 Method 4.
- [ ] Open V5 (`xJZaORkIJ2E`) chunks 4 and 8: confirm approx-bracket + multiple-check
      finishes behind Q25 Method 4.
- [ ] Open V1 (`r6wM7im5v_U`) and V2 (`7_u3xXxam5M`): confirm base-100 ratio and
      successive-discount selection rules behind Q13–Q16, Q21, Q24.
- [ ] Pick any authentic heading (e.g. Set 1 Q23 for Q1) and find the same stem,
      options and key in `papers/2025-EN/_questions.jsonl`.
- [ ] Recompute Q18: 38500 / 110 = 350 exactly; 35000, 39000, 37500 are not multiples of 110.
- [ ] Recompute Q25: 2565 × 25 = 64125, ending in 25; 72543 ends 43, 25650 ends 50.

*File compiled 1 January 2027 from the sources above. Transcript renderings are cleaned
English translations of Hindi auto-captions; teaching content and numbers are preserved,
promotional and conversational filler omitted as stated in the transcript policy.*

---

## 9. Logical fallback methods (added 1 Jan 2027)

At the solver's request (prompted by Q20), every solution now ends with a
**Logical fallback** method: a meaning-first derivation that needs no memorised
formula — start from what percent means (per hundred), or from the concrete
identity behind the question, and derive the answer step by step.

Sources for these derivations (all already in this file):

- **Base-100 concrete stories** (V1, V3 chunk 2, V4 Type 1): percent as
  "per hundred", scaling a trial 100 to the real quantity. Used in
  Q1–Q5, Q9, Q12, Q26, Q32.
- **Money-step tracking** (V2 100-method; V3 chunk 8 route 1): follow rupees
  through each change, noting each percent's base has moved. Used in
  Q6–Q8, Q21, Q25, Q30.
- **Product identities** (V3 chunk 10: "where multiplication appears,
  successive applies"): revenue = price × number sold (Q20, the prompting
  question: 93 × 120 = 11160 on a 10000 base); area = radius × radius (Q10);
  expenditure = price × consumption (Q14).
- **Residual identities**: savings = income − expenditure (Q16, Q17, Q18);
  salary = expenditure + savings in parts (Q29); margin = winner − loser
  shares (Q32); points vs relative percent (Q33); error measured on the
  true value (Q34).
- **Undoing in reverse** (V3 chunk 12 reverse sales; V5 chunk 2): divide by
  each factor in turn (Q11); mixed bases tracked separately (Q31).
- **Per-toy / per-item unit stories** (V2 route selection; V5 chunk 6
  remainder chains): Q22 (grams received vs paid), Q23 (total paid ÷ pens
  received), Q24 (per-toy payments ranked), Q27 (rupee discounts summed,
  then divided by the whole price).

The Logical fallback arithmetic often retraces an earlier concrete method;
its value is the reasoning narrative (which base, and why), intended as the
route to fall back on when every shortcut is forgotten. All 34 fallbacks
were audited for the renderer rules: no percent inside math, a space before
every opening math segment, one line per method, answer present in full.
