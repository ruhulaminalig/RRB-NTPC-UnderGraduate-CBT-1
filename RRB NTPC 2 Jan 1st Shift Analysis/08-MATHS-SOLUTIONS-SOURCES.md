# 08 · Mathematics — solution-method sources (YouTube)

Companion to `05-MATHS-MCQs-SOLUTIONS.md`. `01-MATHS-SOURCE.md` records
*what topics* the 2 Jan Shift-1 paper contained (from the shift-analysis
videos). This file records *how the questions are solved*: the different
methods taught in YouTube solution videos, mined topic-family by
topic-family and then applied to the 27 practice MCQs in `05`.

Every MCQ in `05` now carries **5 methods**: Methods 1–4 are the distinct
working routes (direct formula, shortcut/trick, alternative setup,
option-test/elimination), and **Method 5 is the logical fallback** — a
derivation from the definitions/words of the question, explaining *why*
the formula works, with a cement check against the other options
(Rounds 4/7 style). Techniques below are cross-tagged **V1–V19**; a
method in `05` that is a plain derivation and not tied to a V-tag is
labelled as such in the mapping table — it is not attributed to any video.

## Transcript policy

Rule (as in Rounds 4–7): **a video is cited only after its transcript was
actually fetched and read** (fetched from the YouTube watch page,
2 January 2027; chunk counts below are the fetch pages read). Unfetched
videos are never cited, and videos whose fetch failed or returned an
unusable transcript are listed at the end, not mined.

## Mapping — MCQ → videos mined

| MCQ(s) | Family | Videos mined | Methods carried into `05` |
|---|---|---|---|
| M1, M2 | Trig equations ($2\sin x\cos x=0$ type) | V2 (value-putting), V13 (values table) | zero-product, $\sin 2x$ identity, standard-angle forcing, option substitution |
| M3 | $\cos\theta \to \tan\theta$ | V13 ($\tan=\sin/\cos$) | 5-12-13 triangle, $\sin^2+\cos^2=1$, triple recognition, bound elimination |
| M4 | Heights & distances | V14 (exact-shape stem), V13, V2 | diagram + $\tan$, table value, 30-60-90 ratio, angle-size option test |
| M5, M6, M8 | SI–CI difference / SI→CI | V1 (successive-% engine), V2 (ladder) | difference formula, successive %, year-by-year ladder, add-difference-to-SI |
| M7 | Principal from CI amount | V1 (21% effective for 2 yr at 10%) | divide by growth factor, undo year-by-year, option multiplication test |
| M9, M11 | Successive/single discount | V10 (equivalent-discount formula), V12 | stepwise factors, $x+y-\frac{xy}{100}$, assume-100 scaling |
| M10 | Profit % | V12 (percent→fraction-ratio conversion) | profit/CP definition, fraction reduction, CP:SP ratio |
| M12 | Sphere recast (512) | V3 (volume equality) | volume equality, cube-root shortcut, radius-ratio scaling, cube-test options |
| M13 | Hemisphere CSA | V4 (split the hemisphere), V2 (option checks) | direct $2\pi r^2$, half-of-sphere, cancel-first arithmetic, wrong-surface elimination |
| M14 | Cylinder volume ($\pi=3.14$) | V5 (volume = base × height; same r=7, h=10 numbers) | direct formula, base-area layers, decimal-place option check |
| M15 | Cuboid TSA | V4 (split-into-parts technique), V5 (volume ≠ surface) | pair-of-faces, lateral+ends, net counting |
| M16 | Mean deviation | V6 (table steps), V2 (definition) | direct steps, column table, symmetric-pair shortcut, signed-sum check |
| M17 | $x+1/x \to x^2+1/x^2$ | V7 (two ladder ways), V8 (formula steps, flagged) | square-the-given, ladder, perfect-square option test, numeric roots |
| M18 | $\frac{x}{2y}+\frac{2y}{x}=1 \to x^3+8y^3$ | derivation (factorisation); V7/V8 reciprocal family only | multiply-through factorisation, $a=x/(2y)$ substitution, complete-the-square |
| M19 | Net % change (+25%, −20%) | V11 (signed successive formula), V1 (same engine) | multipliers, assume-100, $x-y-\frac{xy}{100}$, reverse-percent pairing |
| M20 | Time & work | V9 (LCM/unit total-work) | reciprocal rates, LCM-units (60 and 120), option rate-test |
| M21 | Speed-ratio times | V9 (unit-total transfer, by analogy) | inverse ratio, unit-distance product, option product-test |
| M22 | LCM | V15 (prime-factorisation LCM) | max-powers, vertical matching, common-division ladder, divisibility+least elimination |
| M23 | Divisibility by 11 | V18 (rule + why), V2 (option-check spirit) | alternating sum, two-bucket sums, 99-split, direct division check |
| M24 | Unit digit of $3^{2027}$ | V19 (cycle/remainder method) | cycle table, exponent mod 4, power-grouping |
| M25 | Average replacement | V17 (correction-per-head) | total recompute, correction ÷ heads, option-total test |
| M26 | BODMAS simplification | V16 (priority order, left-to-right) | priority ladder, chunked term, required-middle-term option test |
| M27 | Fraction-of-a-number | V16 ("of" = highest-priority ×) | direct ×, parts-of-whole, percent equivalents |

## Videos analysed (fetch = transcript read)

- **V1 — Gagan Pratap (SelectionWay Maths), "Compound Interest | 2 साल का
  CI निकालने की जबरदस्त Trick"** (`Hu2MA9vhSC4`, 32:02, chunk 0/4 read).
  Techniques mined: CI is successive percentage change — for rates
  $x\%$ then $y\%$, CI% $= x+y+\frac{xy}{100}$ while SI% $=x+y$, so the
  2-year CI−SI difference is $\frac{xy}{100}\%$ of the principal
  ("interest on the first year's interest"); worked example ₹7,500 at
  7%/8% → 0.56%. This is the *why* behind the ladder/difference formulas
  used in M5, M6, M8, and the 21% effective rate behind M7.
- **V2 — Maths Mania: Railway Exams, Shift-1 analysis video**
  (`kH582OT298A`, 7:33, chunk 0/2 read; also the [MM] source in `01`).
  Techniques mined: **ladder method** for 2-yr/3-yr CI−SI difference
  ("leave the first column, add the rest"); mean-deviation definition
  steps (mean → distances → ignore signs → sum → divide by $n$; about
  mean unless stated); trig by standard-value table ("value putting");
  and the option-check tip — if the answer is a multiple of 11 and no
  approximation is asked, option-checking can replace full solving.
- **V3 — Doubtnut, "A spherical metal of radius 10 cm is melted and made
  into 1000 smaller spheres"** (`kpGFAc5gWzk`, 4:33, chunk 1/1 read;
  Hindi ASR partly garbled, method steps clear). Techniques mined:
  volume-before = volume-after ($R^3 = 1000r^3$) to get the small radius,
  then compare *total* surface areas piece by piece. Carried into M12
  (multiplier form, 512 pieces); the video's own numbers are not reused.
- **V4 — Teacher Satya, "How to Calculate Surface Area of a Hemisphere"**
  (`JHWiAHHUWlc`, 3:56, chunk 1/1 read). Techniques mined: split the
  solid into parts — curved part = half the sphere's $4\pi r^2$, i.e.
  $2\pi r^2$; flat face = $\pi r^2$; TSA $=3\pi r^2$, CSA $=2\pi r^2$.
  Diameter→radius halving also shown. Carried into M13 (CSA only — the
  base disk must *not* be added) and, as a split-and-add habit, M15.
- **V5 — Math Dot Com, "Volume of Cylinder Sphere Cube and Cuboid"**
  (`7tfsu91zix8`, 7:45, chunk 1/1 read). Techniques mined: volume means
  the space/material a 3D solid holds, so cylinder $V=\pi r^2h$ (worked
  with the *same* r = 7, h = 10 numbers as M14 — the presenter rounds
  the result to 1540; M14 uses the exact 1,538.6 the paper's
  $\pi=3.14$ instruction gives, and the slip is flagged here, not
  copied); sphere/cube/cuboid volume formulas; volume (cm³) is a
  different question from surface area (cm²) — the M15 trap.
- **V6 — Khan Academy India, "Mean deviation about mean (grouped data)"**
  (`TxdeDNcUO1M`, 5:34, chunk 1/1 read). Techniques mined: the column
  method — mean first, then a $|x_i-\bar x|$ column, frequency-weighted
  sum, divide by $N$; "the mean deviation is the *average* deviation"
  (total distance shared equally). Carried into M16 in ungrouped form.
- **V7 — Jatheen Math Channel, "If x+1/x = 4 then find x⁶+1/x⁶"**
  (`9A-f3Bhly1g`, 3:48, chunk 1/1 read). Techniques mined: one problem
  solved **two ways** — square first then cube, or cube first then
  square (the ladder); and the key insight he states aloud: in the
  expansion the middle term collapses because $x\cdot\frac1x = 1$ ("AB
  term will become one"). Carried into M17 methods and its fallback.
- **V8 — Mathematics Mysteries Unleashed, "x + 1/x tricks"**
  (`nltrQuDxmUU`, 2:17, chunk 1/1 read; **ASR numbers garbled** — only
  the formula steps ($x^2+\frac1{x^2}=(x+\frac1x)^2-2$, cube step
  $k^3-3k$) were taken, cross-checked against V7; nothing numeric is
  relied on). Corroboration only for M17.
- **V9 — EKOM Academy, "Time and Work Complete | LCM method"**
  (`pIFFui8zv3s`, 1:24:35, chunk 0/6 read; Hindi ASR partly garbled,
  worked steps clear). Techniques mined: assume total work = a number
  divisible by both day-counts (LCM preferred, but he then redoes the
  same question with 24 instead of 12 to show *any* common multiple
  works — smallest is merely easiest); daily work = total ÷ days; add
  the daily works; days together = total ÷ combined rate. Carried into
  M20 (60 units, and the 120-unit variant); the unit-total idea is
  transferred by analogy to M21 and labelled as such there.
- **V10 — ICSE Prudence Coaching, "Profit and Loss Tricks | Successive
  discount"** (`_U6AsoefGpk`, 4:22, chunk 1/1 read). Techniques mined:
  equivalent single discount $= x+y-\frac{xy}{100}$ (worked 22% + 25% →
  41.5%); discount % is always reckoned on the marked price. Carried
  into M9, M11.
- **V11 — Suresh Aggarwal, "Short Trick to Find Net Percentage Increase
  or Decrease"** (`e7LakioxyYE`, 11:15, chunk 1/1 read). Techniques
  mined: assume the number is 100 and walk it through both changes;
  same-% up-then-down ⇒ net decrease $\frac{x^2}{100}$%; different
  percents ⇒ signed $\,x-y-\frac{xy}{100}$ (positive = net increase,
  negative = net decrease). Carried into M19 (+25%, −20% → 0).
- **V12 — Exampix, discount/profit PYQ** (`rUAenglzMPQ`, 6:18, chunk 0/2
  read; **Hindi ASR garbled, its arithmetic not relied on**). Techniques
  mined: convert percents to fraction ratios first (10% discount ⇒
  MP:SP = 10:9; 5% profit ⇒ CP:SP = 20:21) and equalise the ratios
  before computing; reuse the successive-discount formula inside a
  longer chain; profit% $=\frac{\text{profit}}{\text{CP}}\times100$
  with a digital-sum check on the options. The ratio-conversion habit
  is carried into M10; the messy PYQ numbers are not.
- **V13 — Mulkek, "Simple Trick to Remember Sin, Cos, Tan Values"**
  (`RCpShsfAZiM`, 5:20, chunk 1/1 read). Techniques mined: sin values
  from $\sqrt{0,1,2,3,4\,/\,4}$ for 0°, 30°, 45°, 60°, 90°; cos is the
  same row reversed; $\tan = \sin/\cos$ (so $\tan30^\circ=1/\sqrt3$
  is derived, not memorised). Carried into M3, M4 and the value-forcing
  steps of M1, M2.
- **V14 — JDPI Coaching Institute, heights-&-distances**
  (`4Z1L-5Xi4kg`, 1:39, chunk 1/1 read). The video's stem is the same
  shape as M4 (point 30 m from the foot, elevation 30° — M4 uses
  $30\sqrt3$ m): draw the triangle, $\tan30^\circ=\frac{\text{height}}{
  \text{base}}$, solve and rationalise. Method mined; numbers differ
  and are not copied.
- **V15 — Math with Mr. J, "GCF and LCM using Prime Factorization"**
  (`Veo6jftWyNw`, 15:25, chunks 0–1/2 read). Techniques mined: break
  each number into primes; for LCM, list the prime factors matched
  vertically and bring down the *highest* count in each column
  (15 & 27 → $3\times5\times3\times3=135$); listing multiples is the
  slow alternative he contrasts it with. Carried into M22.
- **V16 — RBE Revolution By Education (Shubham Sir), "BODMAS &
  Simplification Marathon"** (`aA3J03Ughl4`, 2:10:22, chunk 0/14 read;
  Hindi). Techniques mined: priority order **Bracket > Of >
  Division > Multiplication > Addition/Subtraction** ("of" is a
  multiplication that outranks division); equal-priority operations
  go **left to right**; the vinculum (bar) outranks everything.
  Carried into M26 (priority ladder) and M27 ("of" = ×).
- **V17 — SSC MAKER (Ajay Sir), "Average Class 02"** (`jG69jZTOLe8`,
  58:05, chunks 0–1/7 read; chunk 0 is intro/promotion, chunk 1 carries
  the teaching). Techniques mined: **correction-per-head** — when
  entries were mis-recorded, find the total shortage, divide by the
  number of heads, and adjust the average directly (his Q15: shortage
  63 over 30 students ⇒ average rises by 2.1) without rebuilding the
  whole sum; also the middle-term average for consecutive multiples.
  Carried into M25 (−18 over 10 heads ⇒ −1.8).
- **V18 — Wrath of Math, "11's Unusual Divisibility Rule"**
  (`A4Cw00OM7ik`, 6:28, chunk 1/1 read). Techniques mined: the test
  itself (alternating digit sum, + − + − from the right; 0 counts as a
  multiple of 11 — his 5,214 example) **and the why**: place-value
  expansion with 100$a$ rewritten as 99$a + a$ (99 is a multiple of
  11) leaves exactly the alternating sum; in modular terms the powers
  of 10 alternate between $+1$ and $-1$ mod 11. Carried into M23
  methods and fallback.
- **V19 — Harismita Rajkumar, "Top 10 Unit Digit Problems"**
  (`uGcPJsaujDQ`, 6:50, chunk 1/1 read). Techniques mined: unit digits
  of powers cycle with period 4 — divide the exponent by 4, remainder
  $r$ picks the $r$-th digit of the cycle, remainder 0 means the 4th;
  only unit digits ever need multiplying. Carried into M24.

## Fetched but NOT used (transcript policy)

- `HI9kQ9OCU6I` (x+1/x tricks video found in search) — fetch returned
  "video isn't available anymore"; never cited.
- `odwSbe3reUc` (divisibility-by-11 short) — transcript is music only,
  no speech; not cited (V18 covers the rule properly).
- `57hp_35wGDg` (mensuration formulas video) — no transcript returned;
  not cited (V3/V4/V5 cover mensuration with readable transcripts).
- `XUmMmQXypjw` (successive discounts, with/without formula) —
  transcript ASR returned wrong-language garbage, unreadable as a
  lesson; not mined. (Its description lists a 20%+10% example, but
  description text is not a fetched transcript — V10/V12 cover the
  formula cleanly instead.)
- `kH582OT298A` note: V2 was already analysed for topic reporting in
  `01`; it is re-used here only for the four method tips it actually
  teaches (ladder, mean-deviation steps, value-putting, 11-multiple
  option check).

## Diagrams (original schematics)

Hand-coded SVG schematics (`assets/generate_maths_diagrams.py` ->
`assets/diagrams/`), inserted in `05` only where a figure is genuinely
required. Each is labelled "(schematic)" in its title and was
render-QA'd before use; insertion points are immediately after the
question's Answer line (stems/methods untouched).

| File | Question | Shows |
|---|---|---|
| `assets/diagrams/m3-triangle.svg` | M3 | 5-12-13 right triangle for cos θ = 5/13 |
| `assets/diagrams/m4-tower.svg` | M4 | Angle-of-elevation triangle (30°, 30√3 m) |
| `assets/diagrams/m12-spheres.svg` | M12 | Sphere recast into 512 spheres of radius R/8 |
| `assets/diagrams/m13-hemisphere.svg` | M13 | Hemisphere dome; CSA = 2πr² |
| `assets/diagrams/m14-cylinder.svg` | M14 | Cylinder, r = 7 cm, h = 10 cm |
| `assets/diagrams/m15-cuboid.svg` | M15 | Cuboid 8 × 6 × 4 cm (wireframe) |
