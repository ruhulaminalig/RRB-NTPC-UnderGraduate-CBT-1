# Round 7 Mathematics (M3) — Sources and Verification

## 1. Paper source

`papers/2025-EN/_questions.jsonl` (CEN 07/2025 Undergraduate level, converted from the
official All Papers PDF; MATHS section filtered — `section_q` repeats across sections,
so every selection below was filtered on `section == "MATHS"`).

The module pool was enumerated with `scripts/classify_questions.py` (M3 keywords:
ratio, proportion, proportional, partnership, componendo): **87 MATHS records, 85
flag-free** (flagged: Set 4 Q24, Set 16 Q26, both IMAGE-OPTION). The paper takes one
question per distinct template; number-only repeats were removed. Additions round: a full-section keyword sweep
(ratio/proportion/proportional/partnership, MATHS-filtered) returns 131 stems; the
14 additions (Q26-Q39) were hand-picked from the 107 stems unused by the first
printing, one per still-missing template.

## 2. Paper mapping (Q -> set/question, answer)

| Q | Template | Source | Answer |
|---|---|---|---|
| 1 | Third proportional | Set 1 Q3, 07 May 2026 | B — 20 |
| 2 | Fourth proportional | Set 13 Q7, 14 Jun 2026 | C — k = 75 |
| 3 | Third proportional, chained | Set 5 Q9, 08 May 2026 | A — 25 |
| 4 | Mean proportional, decimals | Set 25 Q18, 18 Jun 2026 | D — 0.28 |
| 5 | Mean proportional with difference | Set 2 Q21, 07 May 2026 | C — 15 |
| 6 | Continued proportion | Set 21 Q18, 17 Jun 2026 | A — 6 |
| 7 | Mean proportional, algebraic terms | Set 20 Q9, 16 Jun 2026 | C — x2– y2 |
| 8 | Subtract to make a third proportional | Set 15 Q12, 15 Jun 2026 | D — 1 |
| 9 | Proportion with shifted terms | Set 1 Q15, 07 May 2026 | A — 16 |
| 10 | Greatest ratio | Set 3 Q3, 07 May 2026 | A — 7 : 11 |
| 11 | Equal to given ratio | Set 5 Q13, 08 May 2026 | A — 120 : 80 |
| 12 | Equal subtraction, new ratio | Set 3 Q16, 07 May 2026 | A — 12 |
| 13 | Ages in ratio, after years | Set 14 Q4, 14 Jun 2026 | B — 5 yrs |
| 14 | Sum fixed, opposite shifts | Set 1 Q22, 07 May 2026 | D — 35.6 |
| 15 | Division by difference of parts | Set 20 Q20, 16 Jun 2026 | B — ₹18,000 |
| 16 | Deductions before division | Set 27 Q6, 18 Jun 2026 | A — ₹459 |
| 17 | Transfer between containers | Set 9 Q22, 08 May 2026 | C — 42 |
| 18 | Chain of ratios a:b:c:d:e | Set 16 Q9, 15 Jun 2026 | B — 1 : 1 |
| 19 | Direct proportion (fabric cost) | Set 7 Q23, 09 May 2026 | A — ₹10,000 |
| 20 | Equal-weight alloy blending | Set 10 Q13, 14 Jun 2026 | A — 11 : 17 |
| 21 | Mean-proportional side | Set 24 Q19, 16 Jun 2026 | D — 20 m |
| 22 | Partnership, late joiner | Set 3 Q17, 07 May 2026 | A — ₹62,000 |
| 23 | Partnership, capital × time | Set 12 Q7, 14 Jun 2026 | C — ₹22,000 |
| 24 | Third proportional in reverse | Set 2 Q14, 07 May 2026 | C — 8 |
| 25 | Partnership, sleeping partner | Exam-style (no UG pure form) | B — ₹18,000 |
| 26 | Mean proportional with difference, sum asked | Set 17 Q1, 15 Jun 2026 | C — 52 |
| 27 | Subtracted numbers, proportion value 49 | Set 31 Q14, 20 Jun 2026 | B — 4 |
| 28 | Third proportional equals fourth proportional | Set 10 Q4, 13 Jun 2026 | A — 3 |
| 29 | Ascending order of ratios | Set 14 Q3, 14 Jun 2026 | B — 4:11, 23:55, 11:15, 26:35, 32:33 |
| 30 | Highest proportion, batch comparison | Set 5 Q24, 08 May 2026 | A — Batch B |
| 31 | Ratio and LCM, sum asked | Set 2 Q7, 07 May 2026 | B — 108 |
| 32 | Ratio and HCF, LCM asked | Set 25 Q4, 18 Jun 2026 | A — 188 |
| 33 | Sum of squares in ratio | Set 31 Q19, 20 Jun 2026 | C — 25 |
| 34 | Adding water, milk unchanged | Set 32 Q11, 20 Jun 2026 | B — 120 liters |
| 35 | Two prices, quantity ratio | Set 20 Q11, 16 Jun 2026 | A — 5:4 |
| 36 | Partnership, simple division | Set 26 Q17, 18 Jun 2026 | C — ₹28,000 |
| 37 | Inverse proportion, workers and days | Exam-style (syllabus limb; 0 pool stems) | A — 10 days |
| 38 | Componendo-dividendo | Exam-style (syllabus limb; 0 pool stems) | B — 9 : 5 |
| 39 | Partnership, withdrawal mid-year | Exam-style (V2 shape; no UG pure form) | B — ₹18,900 |

Excluded after hand-audit: Set 29 Q14 (salary-savings stem carries a stray "`2480`"
conversion artefact — dropped rather than printed unverified); Set 4 Q24 and Set 16
Q26 (IMAGE-OPTION flags); Set 28 Q29 (partnership stem with two fractions stripped
by PDF text extraction — its underlying shape is covered by Q22-Q23); borderline
salary-savings stems (Set 18 Q21) — ratio content duplicated by Q15. Additions-round exclusions (same one-per-template
discipline): Set 29 Q4 (deductions-then-split asked for X - Q16's template with a
different name asked); Set 15 Q16 (employee transfer 5:7 to 1:1 by moving 28 - Q17's
transfer template in workplace dress); Set 6 Q20, Set 8 Q17, Set 27 Q1 and Set 27 Q7
(ages variants - past-ratio, future-sum and reduced-ratio mirrors of Q13, one ages
template already carrying the family); Set 1 Q11 and Set 22 Q22 (speed-ratio
same-time distance - direct proportion already carried by Q19); Set 19 Q8 (ratio of
two third provisionals - composite of Q1's template, noted via V3); Set 31 Q13
(income-expenditure with percentage changes - noted via V4); Set 28 Q19 (land-water
complement average) and Set 27 Q12 (tower-shadow tangent ratio), standalone singletons
outside the M3 template set. Duplicate/triplicate/compound-ratio stems: **0 in the
960-stem MATHS sweep** and outside the SYLLABUS section 4.1 line, so no item was
printed for them.

## 3. YouTube teachers analysed (transcript policy)

Rule (as in Rounds 4-6): a video is cited only after its transcript was actually
fetched and read; unfetched videos are never cited.

- **V1 — Gagan Pratap, "Partnership [paid course-free]"** (`rdziLqvAsl4`; re-uploaded
  by channel *Sumit*, UCzS4QUJwLCOiMOOhXtfnJdQ). Both chunks fetched and read.
  Techniques mined: profit split by capital × months with zero-cancellation **before**
  expanding (e.g. tripling all capitals to avoid fractions when a partner invests
  half of another's); a late joiner counts only the remaining months (Set 3 Q17 line:
  "3 months after... 8 months" arithmetic); an early leaver counts only the months
  present; simplify-then-scale route (reduce the ratio, price one part from the given
  difference, then read off any share); unknown-capitals algebra from a total and
  stated differences ("B invested ₹50,000 more than A, C ₹25,000 less than B" — sum
  the relations into the $3B$ form); charity/donation removed **before** the ratio
  split; a sleeping (non-working) partner paid half his ratio share, implemented by
  halving his weight (or doubling the others': $4:5:7\to8:10:7$); a reinvested
  fraction (e.g. 1/4 of profit) removed before dividing the remainder. Where a
  technique has no pure UG form (sleeping partner, charity, reinvestment, withdrawal
  mid-year), it is carried exactly once as Q25 (sleeping) with its logic stated in the
  methods; charity/reinvestment/withdrawal shapes are noted here as in-pool-adjacent
  exam types, not printed as unverified items.
- **V2 — Maths PYQ Hub, late-joiner + withdrawal item** (`8dJTJjVBnPM`, 1 chunk
  fetched). Worked PYQ: ratio $5:7$, C joins after 4 months with half of B's capital,
  A withdraws 40% after 8 months, total profit ₹27,675, find B's share. Techniques
  mined: scale the capital ratio so "half of B" is integral ($10:14:7$); split A's
  year into $8$ months at full capital and $4$ months at the remaining $60\%$;
  cancel common factors across the capital×months products **before** multiplying
  out (products $132:168:56\to33:42:14$ collapsed twice to $12:21:7$); price the
  total against the ratio sum last. The withdrawal shape has no pure UG form in the
  2025 pool (the three UG partnership stems are Q22, Q23 and the excluded Set 28 Q29),
  now carried once as the labelled exam-style Q39 with fresh numbers (total profit ₹30,600, B's share ₹18,900), the V2 split-year technique applied in the methods; the transcript's own PYQ numbers are not reprinted — same discipline as Round 4's excluded
  shapes.
- **V3 — Newton Maths (Nishivrailway), "Ratio & Proportion Tricks: Mean, 3rd & 4th
  Proportional"** (`nXX5MIkvcv0`; all 3 of 3 chunks read). Techniques mined: derive each
  formula from its proportion instead of memorising blindly — mean ($\sqrt{ab}$,
  root-each-number-first: $\sqrt9\times\sqrt{64}=3\times8=24$ rather than multiplying
  then rooting), third ($b^2/a$, with the "second number squared over the first"
  verbal rule), fourth ($bc/a$, verbalised as "multiply the two middle/near terms,
  divide by the far first term"); reverse-mean (given the mean and one number, square
  and divide: $24^2/12=48$ — the Q24 family); $(a+b)(a-b)=a^2-b^2$ algebraic terms
  (the Q7 family); decimals via integer scaling ($\sqrt{1.6\times3.6}=24/10$); and the
  "add the same number to make four numbers proportional" closed form
  ($x=|ad-bc|/|a+d-b-c|$, worked: $(6\times38-14\times18)/12=2$), noted here because
  the UG pool's shifted-proportion items (Q8, Q9) are solved by the same equation in
  small numbers — printed methods use the equation, not the memorised closure, so
  the item stays unaided-solvable. Chunk 2 (read this round) adds two equating shapes
now used: a fourth proportional set equal to a mean proportional and solved for the
unknown ($18x/12=\sqrt{16\times81}$ giving $x=24$ - the template family of Q28), and
recovering two numbers from a given mean and third proportional ($ab=144$, $b^2/a=96$
giving $b=24, a=6$ by a cube-root step - CDS-level, noted here, not printed); the
chunk-1 tail's ratio-of-mean-to-third-proportional shape is the family of pool
Set 19 Q8, likewise noted, not printed.

- **V4 — Gagan Pratap, "Ratio and Proportion" (Crack SSC Exams)** (`IvJj7tHgcxo`;
  chunks 0-2 of 21 read this round). Techniques mined: componendo-dividendo as the
  core engine - from $(x+2b)/(x-2b)$-type forms the value collapses to a constant
  (the basis of exam-style Q38); the equal-fractions sum property (if
  $a/(a+b)=b/(b+c)=c/(c+a)$ the fractions may be summed numerator-wise and
  denominator-wise, giving the two-case cyclic answer $1/2$ or $-1$ - CDS-level,
  noted here, not printed); cubing equal fractions before summing ($27/8$ shape);
  income-minus-expenditure-as-savings with the gap priced directly (incomes $4:3$,
  expenditures $3:2$, equal saving $600$ prices one unit at $600$ - the pool's
  income-expenditure variant, Set 31 Q13, is of this family and is noted, not
  printed, as Q14 already carries the opposite-shifts shape); ages by equalising
  the difference across two epochs (the Radha/Rani item). Chunk 2 is a sine-rule
  geometry digression - sampled, no ratio technique taken from it.
- **V5 — Tricky No.1 M, "Ratio and Proportion maths full Chapter Marathon"**
  (`KPFPdvhNaFY`; chunks 0-2 of 10 read; chunk 2 sampled this round is drill continuation — add/subtract-$x$ quadratics and mean-of-derived-pair composites, procedure only, no new why taken from it). Techniques mined:
  price-one-part reading of a ratio change (fare rising $11\to18$ parts with the
  original $550$ pricing one part at $50$, increase $7\times50=350$ - the same
  part-pricing engine behind Q15, Q31 and Q32 methods); option-testing for "add a
  number to make the results proportional" and for mean/third-proportional pairs
  (compute the pair's own mean and third proportional and compare - the elimination
  habit behind Q27/Q28 methods); the repeat-the-second-number construction taught
  explicitly for third proportional ($9:15::15:x$) and its first/mean variants; the
  subtract-$x$-from-four-numbers quadratic ($21-x, 22-x, 60-x, 64-x$ in proportion,
  $x=8$) - the same equation family as the pool's Q27 item, solved by its printed
  methods; composite two-step items (boys:girls $4:1$ of $150$ students, then the
  mean proportional of the two counts, $60$) noted as a variant not separately
  printed.

- **V6 — Math10, Ratio and Proportion (modern page, fetched chunks 0-2;
  classic seat-law formulation surfaced via the same site's older page).**
  Key derivations mined for the why-layer: a proportion is an equation of two
  equal ratios in four seats (extremes outer, means inner); cross-multiplication
  (extremes = means) is PROVED by multiplying both sides by the product of the
  denominators, not asserted; continued proportion $a:b=b:c=\cdots$ has "the
  middle number is the mean proportional between the other two, and the last
  number is the third proportional to the first two" — i.e. third counts
  quantities (hence last in chain) while the proportion itself needs four seats,
  forcing the middle quantity (consequent of couplet one, antecedent of couplet
  two) to repeat as hinge; fourth proportional needs no repeat because four
  quantities fill four seats. These are exactly the justifications now written
  into Method 5 (Q1-Q9, Q21, Q24, Q26-Q28). Search also surfaced CK-12 and Fermi
  notes stating the same seat logic (leads only, not relied upon).

- **V7 — Seat diagrams (code-drawn; no picture taken from any source).**
  Fifteen SVG diagrams in `assets/diagrams/` — a master seat map at the paper
  head and one picture per seat-type question (Q1-Q9, Q21, Q24, Q26-Q28) inside
  its folded solution directly above Method 5 — visualise the V6 seat law with
  each question's own numbers: each box is a seat, the circled badge counts the
  quantities, the gold dashed double ring marks the hinge (the repeated middle
  quantity) and rose fill marks the sought term. Generated by
  `assets/diagrams/generate_diagrams.py`, so every number matches its stem
  exactly; web or textbook pictures and YouTube frame crops were rejected for
  this because their numbers would not match the questions and their grammar
  and resolution would clash. Every render was rasterised and visually audited
  (several label collisions found and fixed in the generator), layout-audited
  for text overflow, and each image carries alt text stating its seat mapping
  in words. Embedding is insertion-only: 0 lines deleted, so every stem,
  method and keyed answer is byte-unchanged.

## 4. Secondary formulae check

EduDose, "Ratio and Proportion Formulas, Tricks with Examples"
(`edudose.com/maths/ratio-proportion-formulas-tricks/`), fetched and read: confirms
the formula table used in the methods (mean $\sqrt{ab}$, third $b^2/a$, fourth
$bc/a$), the invertendo/alternendo/componendo-dividendo identities, the bridge
method for chaining ratios (copy the adjacent value, multiply down each column —
Q18 Method 2), fractional-ratio clearing by LCM (Q20 Method 2 takes $28$ kg of each
alloy), direct/inverse variation (Q19), share-of-total $a/(a+b+c)\times S$ (Q15,
Q16), and the equal-saving income-expenditure shortcut shape (adjacent to Q14's
opposite-shift family). No numbers were taken from this page; every printed number
was re-derived. This round's two syllabus-limb additions rest on the same page: its
direct/inverse variation table (workers $\times$ days constant) is the basis of
exam-style Q37, and its componendo/dividendo/componendo-dividendo identities are
the basis of Q38. No numbers were taken from this page in this round either;
Q37-Q39 use fresh numbers, re-derived and checked.

## 5. Verification checklist (run before merge)

- [x] 35 PYQ stems and options verbatim against `papers/2025-EN/_questions.jsonl`,
      MATHS-filtered (35/35 after whitespace normalisation).
- [x] Every folded solution carries 5 distinct one-line methods, each worked fully
      to the keyed answer; logical-fallback last.
- [x] No bare `%` inside `$...$` (audited: 0); no `$$` display blocks (audited: 0).
- [x] Every method contains the keyed answer value (audit: the Q2 key is printed
      verbatim as "k = 75", Q7 as "x2– y2", Q10 as "7 : 11" — values present).
- [x] Four labelled exam-style items - Q25 (sleeping partner, $4:5:3$, unit $6000$,
      C $=18000$), Q37 (inverse proportion, $15\times12=18\times10=180$), Q38
      (componendo-dividendo, $9:5$), Q39 (withdrawal, products $104:168=13:21$,
      B $=18900$) - each printed only where the MATHS-filtered pool has no pure form
      (keyword sweep over all 960 MATHS stems: componendo = 0, inversely = 0);
      arithmetic verified independently.
- [x] Logical-deduction pass (user-requested): Method 5 on every proportional-family
      question (Q1-Q9, Q21, Q24, Q26-Q28) now opens by deducing the words first
      (proportion = two equal ratios in four seats; third/mean/fourth/continued by
      seat-counting and the shared-hinge repetition), cements the forced equation
      (why the hinge squares / why the near pair multiplies), and only then
      eliminates options - reconstruction over memorisation. Why-layer (second pass, user-requested):
      every hinge/position choice is now justified inside Method 5 itself — the
      four-seat law (a proportion is two couplets, so three quantities force one
      repeat; the repeater must be consequent of couplet one and antecedent of
      couplet two, i.e. the middle quantity by chain position), ordinal counting
      (third/fourth count quantities, placing the sought term last; mean/between
      places it middle), and why fourth needs no repeat (four quantities fill four
      seats) — following Newton's bring-three-terms-into-proportion framing (V3)
      and the Math10 seat derivation (V6).
- [x] Seat diagrams (user-requested): 15/15 image references resolve under
      `assets/diagrams/`; master map sits under the gate line and one picture
      above Method 5 on each of Q1-Q9, Q21, Q24, Q26-Q28; all 15 renders
      visually audited; alt text states each seat mapping; paper diff is
      insertion-only (0 deletions).
- [x] Gate = Q1-Q2 unaided; seed identity (Set 1 Q3) preserved from the Round 4 model.

## 6. Sampling limits

- Gagan Pratap partnership lecture: 2/2 chunks read (re-upload copy of a paid course).
- Maths PYQ Hub withdrawal item: 1/1 chunk read.
- Newton Maths ratio class: all 3/3 chunks read (chunk 2 = equating provisionals and
  mean+third recovery, sampled in the additions round).
- Gagan Pratap ratio class: chunks 0-2 of 21 read (chunk 2 is a sine-rule geometry
  digression - sampled, no ratio technique taken).
- Tricky No.1 marathon: chunks 0-2 of 10 read (chunk 2 drills only).
- Math10 ratio pages: modern page chunks 0-2 fetched; classic seat-law wording via search snippet of the same site (formulations cross-checked against the fetched modern definitions).
- Nothing unfetched is cited; the remaining chunks of V4/V5 are sampled only.
