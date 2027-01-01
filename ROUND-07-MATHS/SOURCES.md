# Round 7 Mathematics (M3) — Sources and Verification

## 1. Paper source

`papers/2025-EN/_questions.jsonl` (CEN 07/2025 Undergraduate level, converted from the
official All Papers PDF; MATHS section filtered — `section_q` repeats across sections,
so every selection below was filtered on `section == "MATHS"`).

The module pool was enumerated with `scripts/classify_questions.py` (M3 keywords:
ratio, proportion, proportional, partnership, componendo): **87 MATHS records, 85
flag-free** (flagged: Set 4 Q24, Set 16 Q26, both IMAGE-OPTION). The paper takes one
question per distinct template; number-only repeats were removed.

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

Excluded after hand-audit: Set 29 Q14 (salary-savings stem carries a stray "`2480`"
conversion artefact — dropped rather than printed unverified); Set 4 Q24 and Set 16
Q26 (IMAGE-OPTION flags); Set 28 Q29 (partnership stem with two fractions stripped
by PDF text extraction — its underlying shape is covered by Q22-Q23); borderline
salary-savings stems (Set 18 Q21) — ratio content duplicated by Q15.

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
  so it is documented here, not printed — same discipline as Round 4's excluded
  shapes.
- **V3 — Newton Maths (Nishivrailway), "Ratio & Proportion Tricks: Mean, 3rd & 4th
  Proportional"** (`nXX5MIkvcv0`; chunks 0-1 of 3 read). Techniques mined: derive each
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
  the item stays unaided-solvable.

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
was re-derived.

## 5. Verification checklist (run before merge)

- [x] 24 PYQ stems and options verbatim against `papers/2025-EN/_questions.jsonl`,
      MATHS-filtered (24/24 after whitespace normalisation).
- [x] Every folded solution carries 5 distinct one-line methods, each worked fully
      to the keyed answer; logical-fallback last.
- [x] No bare `%` inside `$...$` (audited: 0); no `$$` display blocks (audited: 0).
- [x] Every method contains the keyed answer value (audit: the Q2 key is printed
      verbatim as "k = 75", Q7 as "x2– y2", Q10 as "7 : 11" — values present).
- [x] Q25 is the only exam-style item, labelled; its arithmetic was verified
      independently ($4:5:3$, unit $6000$, C $=18000$).
- [x] Gate = Q1-Q2 unaided; seed identity (Set 1 Q3) preserved from the Round 4 model.

## 6. Sampling limits

- Gagan Pratap partnership lecture: 2/2 chunks read (re-upload copy of a paid course).
- Maths PYQ Hub withdrawal item: 1/1 chunk read.
- Newton Maths ratio class: chunks 0-1 of 3 read (mean/third/fourth sections complete;
  the tail — componendo-dividendo drills — not sampled).
- No other teacher videos were transcribed this round; nothing unfetched is cited.
