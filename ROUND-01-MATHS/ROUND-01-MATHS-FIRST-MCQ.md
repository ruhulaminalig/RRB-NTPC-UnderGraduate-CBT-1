# Round 1 · Mathematics — First MCQ (Cubes / Simplification)

> **Seed topic:** M1 Simplification (with M16 remainder-type number work) · **Source:** authentic CEN 07/2025 UG Set 1, Maths Q12 (superscripts restored — see [papers/SET-01-ENGLISH.md](./papers/SET-01-ENGLISH.md)) · **Time target:** 90 seconds; as a student you should finish in ~15 seconds (unit-digit path only — the full multiplication is never needed) · **Gate:** solve the seed unaided, state the trigger, then solve Variant 2 unaided

**Attempt first, then read the solutions.** The report format is: `Subject — selected option; time taken (minutes); confidence (0–10)`.

---

## 0. Exam toolkit (memorise these first)

Speed tools for this whole simplification family — memorise before attempting variants:

- **Cubes 1–20:** 1, 8, 27, 64, 125, 216, 343, 512, 729, 1000, 1331, 1728, 2197, 2744, 3375, 4096, 4913, 5832, 6859, 8000.
- **Cube last digits:** 0, 1, 4, 5, 6, 9 stay the same when cubed; **2 ↔ 8 and 3 ↔ 7 swap**.
- **Square ending in 5:** write 25, then multiply the front digit(s) by the next number in front: 35² → 3 × 4 = 12 → **1225**.
- **Multiply by 11:** first digit, add neighbouring pairs, last digit: 243 × 11 → 2 | 2+4=6 | 4+3=7 | 3 → **2673**.
- **Zero-sum cubes trigger:** bases add to 0 → sum of cubes = 3abc; sign = positive when 0 or 2 bases are negative.

## 1. Exam form

**Evaluate 24³ + (−7)³ + (−17)³.**

A. 8450
B. 8396
C. 8345
D. 8568

**Answer: D — 8568.**

## 2. Spoken / audio form (no letters, no symbols)

> "Twenty-four cubed, plus negative seven cubed, plus negative seventeen cubed — what is the total? The choices given are eight thousand four hundred fifty; eight thousand three hundred ninety-six; eight thousand three hundred forty-five; and eight thousand five hundred sixty-eight."

Say it to yourself in this form before solving: if you can *hear* the three bases (twenty-four, minus seven, minus seventeen), you are already one step from the shortcut.

## 3. One-line trigger form

**Three cubes. Bases: 24, −7, −17. Sum of bases: 24 − 7 − 17 = 0.**

That single check — *do the three bases add to zero?* — is the trigger for this entire question family.

**Your first five seconds as a student (before any calculation):** eyes go to the *options*, not the cubes. Their last digits are 0, 6, 5, 8 — all different. That one glance decides how little you must compute: only a last digit is demanded, so only a last digit should be produced. Cubing the largest base or finishing the product would be wasted motion. The rule for every MCQ: **match your precision to the options** — options differing in the unit digit need a unit-digit computation; options sharing the unit digit need the next workaround check (divisible by each base: test the tied options ÷7, ÷17, ÷24 — only the true answer passes every base; digital root is the next check) — the full product is never demanded.

**Type name (name it in your head — the name triggers recall): "Zero-sum cubes."** Cue: the largest base equals the sum of the magnitudes of the other two (24 = 7 + 17) — spot that equality and the type is named before any arithmetic.

**Group-first, leftover-last:** group the parts that combine cheaply *before* touching the biggest number — bases that cancel, same denominators, terms summing to zero. Solve the grouped pattern first; any leftover term is handled afterwards on its own. (Left-to-right calculation, starting with the largest cube, is the beginner's path.)

---

## 4. Solutions — student-first: cheapest sufficient computation, then escalate only on collision

### Method A — Direct evaluation (always works, slowest)

> *Student's honesty box:* on this seed you should never reach for this method — the options' last digits already decide the answer (see Method B-plus), and even a last-digit tie is broken without expanding cubes: test the tied options for divisibility by each base (÷7, ÷17, ÷24 here), then by digital root — only one survives all checks. Direct evaluation matters only when the identity does not apply (bases do not sum to zero, Variant 3) **and** the bases are small enough for table cubes — then still take unit digits first (24³→4, 7³→3, 17³→3, signs applied: 4−3−3 → units 8).

Table lookup only, nothing written out: 24³ − 7³ − 17³ → **8,568** ✓. The value is read off when needed, never worked out in the rough sheet.

### Method B — The identity shortcut (fastest; learn this one)

For any three numbers, a³ + b³ + c³ − 3abc = (a + b + c)(a² + b² + c² − ab − bc − ca).

Here 24 + (−7) + (−17) = **0**, so the whole right side is 0, which means:

**a³ + b³ + c³ = 3abc**

No big cubes — and not even the full product: its unit digit alone is enough (next section).

#### Method B-plus — Unit digit of 3abc only (the student's actual exam path here)

Do not even finish the multiplication in Method B. You need only the **last digit of 3abc**:

- Last digits of the bases: 24→4, 7→7, 17→7. Product's last digit: 4 × 7 = 28 → 8; 8 × 7 = 56 → **6**.
- Times 3: 6 × 3 = 18 → **8**.
- Sign: two negative bases → product positive. The answer is positive and ends in 8.

Check the options: 845**0**, 839**6**, 834**5**, 856**8** — only the last one ends in 8. **Mark it and move on (~15 seconds, zero big multiplications).**

If two options share that last digit, do **not** finish the product — escalate to the next workaround: the answer must be divisible by every base, so test the tied options ÷7, ÷17, ÷24 — usually the smallest base alone separates them. The product itself is never computed in the exam.

### Method C — Unit-digit elimination (no full calculation)

Look only at the last digit of the answer:

- 24³ ends in **4**; (−7)³ = −343 pulls the units to 1; subtracting 4,913 (ends in 3) leaves units **8**.

Only option **D (8568)** ends in 8. The other three end in 0, 6 and 5 — eliminated without computing any cube. (A mod-9 check works too: the result must be a multiple of 9; only 8568 is.) Note the hierarchy: Method B-plus (unit digit of the *product*) is cheaper than this method (unit digits of the *cubes*) because it needs no cubes at all — use C when the identity is unavailable but the options still separate by last digit.

### Method D — Grouping (rearrange to smaller numbers)

24³ + (−7)³ + (−17)³ = 24³ − (7³ + 17³) — regrouping only changes the order; on this seed the workaround (B-plus) already finished in seconds, so no regrouped arithmetic is written at all.

Order of thrift as a student: **options scan first** (B-plus unit digit if last digits differ) → **elimination stack** (divisible-by-each-base first, then digital root; stop when one option survives) if they tie → identity/dummy-value routes when the question is in letters (Methods B, G). Direct table cubes (Method A) only when bases are small and the identity does not apply.

### Method E — Factorisation grouping (two cubes at a time)

Pair rules in letters: a³ + b³ = (a + b)(a² − ab + b²); a³ − b³ = (a − b)(a² + ab + b²). Apply a pair rule only when it visibly shrinks the numbers (close bases, or an equal-opposite pair that cancels outright — Variant 10); on the seed the workaround already decides, so no pair expansion is written.

Sign guard: the plus-pair middle term is −ab, the minus-pair is +ab — derive either from the other by b → −b: replacing b by −b flips only odd powers of b, so a²−ab+b² becomes a²+ab+b².

### Method F — Near-round binomial cubes + split multiplication

A near-round base can be rebuilt from a round anchor with the pyramid coefficients (1-3-3-1 with alternating signs). Keep this as a *recognition* tool — when the identity does not apply and a base sits next to a round number whose cube is memorised. For the zero-sum family it is never needed: B-plus (on a tie: elimination stack — divisible-by-each-base, then digital root) is always the shorter path, and no expansion is written in the rough sheet.

### Method G — Dummy-value test (only when the question is in letters)

If the question asks *"if a + b + c = 0, then a³ + b³ + c³ equals?"* with expression options, do not prove anything — test one cast of numbers: a = 1, b = 1, c = −2. Sum of cubes = 1 + 1 − 8 = −6, and 3abc = 3 × 1 × 1 × (−2) = −6 ✓. Pick the option that matches. Guard: if two options tie on your first cast, test a second triple (e.g. 2, 3, −5), and never choose values that zero a denominator.

### Method H — The twenty-second derivation (so the formula can never be forgotten)

If a + b + c = 0 then c = −(a + b). Expand with (a + b)³ = a³ + b³ + 3ab(a + b): a³ + b³ = (a + b)³ − 3ab(a + b) = −c³ + 3abc. Move c³ across: **a³ + b³ + c³ = 3abc**. Thirty seconds of algebra buys permanent memory — this is why the shortcut is safe to trust.


## 4A. More ways to solve (at a glance) + rough-work layouts

| Way | One-line version |
|---|---|
| **Exam-room way** (Method B-plus) | Bases sum to 0 → only the last digit of 3abc is needed: 4×7×7 ends 6, ×3 ends 8, two negatives → positive. Done. |
| **Option elimination** (elimination stack) | Sign → unit digit → divisible by each base → digital root → magnitude; stop when one option survives. |
| **Zero-sum product method** (named identity route) | a + b + c = 0 ⟹ a³ + b³ + c³ = 3abc — take only its unit digit; on a tie, divisible-by-each-base. The product is never finished. |

**Rough-work layout 1 — the 15-second path:**

![Rough work: 15-second path](assets/rough-work/zero-sum-cubes-15sec.png)

```text
24-7-17=0
4x7x7→6 ; 6x3→8 (circled)
-x-=+
8 ✓ D (circled)
```

**Rough-work layout 2 — last digits tie? Divisible-by-each-base workaround (never the full product):**

![Rough work: collision workaround](assets/rough-work/zero-sum-cubes-collision.png)

```text
8450÷7 r1
8396÷7 r3
8345÷7 r1
8568÷7 ✓
8 ✓ Ⓓ
```

Test with the smallest base first — usually one base separates all options; only if needed, repeat ÷17, ÷24 the same way.

In the exam hall, copy the layout first — the formula follows from the layout. The layouts contain only the writing itself, written tight as exam rough work allows — lines stacked close, symbols and short annotations only, nothing extra; the explanations above teach why each line is written.

## 5. Trap map

| Trap | What goes wrong | Guard |
|---|---|---|
| Sign of an odd cube | (−17)³ taken as **+**4913 instead of −4913 | Odd power keeps sign; even power kills it |
| Cube vs square | Square taken where the cube is asked | Read the small number first: "cubed" = three times |
| Full-computation reflex | Expanding cubes or finishing the product when the options' last digits already decide the answer — burns 60+ seconds and invites slips | Options scan first; unit digit → divisible-by-each-base → digital root (never the full product) |
| Borrow slip in long subtraction | Long cube subtraction mis-borrowed (options A–C cluster within ~200 of the true value — built for this slip) | B-plus or the elimination stack (divisible-by-each-base, then digital root) avoids long subtraction entirely |
| Identity misfire | Applying 3abc when the bases do **not** sum to zero | Always add the bases first — that check takes two seconds |
| "Multiple of 9" assumption | Assuming every 3abc result is a multiple of 9 — only a multiple of 3 is guaranteed; mod-9 must be *computed* from the cubes | Compute bases mod 9, cube them, add — here 24≡6→0, −7≡2→8, −17≡1→1, cubes ≡ 0; only 8568 is a multiple of 9 |
| Dummy-value abuse | Using one test triple whose values make two options coincide, or zero a denominator | Re-test with a second triple; avoid zeros in denominators (Method G) |
| Missed second trigger | Believing a³ + b³ + c³ = 3abc needs a + b + c = 0 always — it also holds when a = b = c | Remember the half-form: a³ + b³ + c³ − 3abc = ½(a + b + c)[(a − b)² + (b − c)² + (c − a)²] — the first factor vanishes when a + b + c = 0, the second when a = b = c |

## 6. Formula / error card entry

> **If a + b + c = 0, then a³ + b³ + c³ = 3abc.**
> Odd power keeps the sign: (−n)³ = −n³. Even power removes it: (−n)² = n².
> Trigger words: three cubes in a row, one positive and two negative bases (or any mix) — add the bases before touching anything else.
>
> **Extensions (same identity, other costumes):**
> - Half-form: a³ + b³ + c³ − 3abc = ½(a + b + c)[(a − b)² + (b − c)² + (c − a)²] — so the sum of cubes also equals 3abc when a = b = c.
> - General sum (bases need not add to zero): with S₁ = a + b + c and S₂ = ab + bc + ca, a³ + b³ + c³ = 3abc + S₁(S₁² − 3S₂). Check on 6, 2, −3: S₁ = 5, S₂ = 12 + (−6) + (−18) = −12 → −108 + 5(25 + 36) = −108 + 305 = 197 ✓
> - Pair rules: a³ + b³ = (a + b)(a² − ab + b²); a³ − b³ = (a − b)(a² + ab + b²); a³ + b³ = (a + b)³ − 3ab(a + b).
> - Cubes 1–25 by heart-build (memorise to 20): 1, 8, 27, 64, 125, 216, 343, 512, 729, 1000, 1331, 1728, 2197, 2744, 3375, 4096, 4913, 5832, 6859, 8000, 9261, 10648, 12167, 13824, 15625.
> - Cube unit digits: 0, 1, 4, 5, 6, 9 stay the same when cubed; 2 ↔ 8 and 3 ↔ 7 swap.
> - **Condition-case check (read the adjectives first):** a³ + b³ + c³ − 3abc = 0 can come from *either* factor vanishing. If a, b, c are stated **natural/positive**, a + b + c = 0 is impossible (all-positive sum), so the case must be **a = b = c**. If the question states **a ≠ b ≠ c**, take the zero-sum case. Real numbers with no restriction: both cases possible. The examiner asks the zero-sum case most often — but the wording decides, not habit.
> - **b → −b rule (derive, don't memorise):** every minus-formula comes from the plus-formula by replacing b with −b; only odd powers of b flip sign. This prevents the classic sign slip in pair rules (plus case: a² − ab + b²; minus case: a² + ab + b²).
> - **Pyramid coefficients:** (a + b)ⁿ for n ≤ 4 uses 1-2-1, 1-3-3-1, 1-4-6-4-1 — a's power falls n, n−1, …, 0 while b's power rises 0, 1, …, n. Rebuild any expansion (e.g. near-round cubes in Method F) instead of recalling it.

---

## 6A. Competitive elimination stack + always-correct protocol

Competitive classes teach one meta-rule for options-based questions: **stack cheap checks until only one option survives** — sign, unit digit, divisibility, digital root, magnitude — instead of computing the full answer first. Applied to this seed (8450 / 8396 / 8345 / 8568):

| Check | Rule for this family | Effect on the seed options |
|---|---|---|
| Sign parity | When bases sum to zero, sign of the answer = sign of abc = positive if 0 or 2 bases are negative | All four positive — no cut, but costs two seconds |
| Unit digit | Cube unit digits: 0,1,4,5,6,9 stay; 2↔8, 3↔7 swap. Seed must end in 8 | **Only 8568 survives** |
| Divisible by each base | 3abc is divisible by a, by b and by c individually | 8450, 8396, 8345 all fail ÷7 (remainders 1, 3, 1); only 8568 ÷ 24 = 357, ÷ 7 = 1224, ÷ 17 = 504 |
| Digital root (mod 9) | Bases mod 9: 24≡6→0, −7≡2→8, −17≡1→1; cubes sum ≡ 0 (mod 9) | Only 8568 is a multiple of 9 (digit sum 27) |
| Magnitude | ≈ 24³ − 17³ − 7³ ≈ 8.6 thousand | All survive — weakest check, use last |

**Always-correct protocol for any three-cubes question:**

1. **Add the signed bases first** (two seconds, non-negotiable).
2. Sum = 0 → answer is 3abc: **compute only the unit digit of 3abc** and compare with the options' last digits (B-plus). On a tie, stack the next checks (divisible by each base, then digital root) — the product is never finished.
3. Sum ≠ 0, small bases → table cubes only (Method A), unit digits first.
4. Sum ≠ 0, big bases → cancel equal-opposite pairs first, then pair factorisation in letters (Method E) or a near-round anchor (Method F) — still writing only what separates the options.
5. Question in letters → dummy values (test a cast like a=1, b=1, c=−2 in the options); given sums/squares instead of bases → general formula a³ + b³ + c³ = 3abc + S₁(S₁² − 3S₂) with S₁ = a + b + c, S₂ = ab + bc + ca (worked in Variant 8).
6. Options still ambiguous → stack eliminations (table above) until one survives; never guess while a check remains unused.

## 7. Family ladder — unaided variants (answers folded)

Each variant below is in exact exam form — stem with four options, like the real paper. Solve one by one unaided, then open the folded solution. Stop the ladder once you pass Variant 2 cleanly within time (per the mastery gate); return to the rest later if this family reappears.

**V1 — Order change (same family, same answer).** Evaluate (−17)³ + 24³ + (−7)³.

A. 8568
B. 8450
C. 8396
D. 8345

<details><summary>Answer</summary>**A — 8568.** Addition does not care about order; the bases still sum to zero, so 3abc gives the same result — positive, ends in 8 (B-plus).</details>

**V2 — New numbers, same trigger (the gate variant).** Evaluate 9³ + (−4)³ + (−5)³.

A. 504
B. 576
C. 540
D. −540

<details><summary>Answer</summary>**C — 540.** Bases: 9 − 4 − 5 = 0, so the sum is 3abc: unit digit 9×4×5 ends 0, ×3 ends 0; two negatives → positive. A ends in 4, B in 6, D is negative — only C survives.</details>

**V3 — Trigger absent (identity must NOT be used).** Evaluate 6³ + 2³ + (−3)³.

A. 251
B. 181
C. −108
D. 197

<details><summary>Answer</summary>**D — 197.** Bases sum to 5, not zero — go direct with small table cubes: 216 + 8 − 27 = 197. (A is the sign slip, B drops a sign, C is the 3abc misfire.)</details>

**V4 — Negative result.** Evaluate (−12)³ + 5³ + 7³.

A. −1260
B. 1260
C. −1170
D. −1330

<details><summary>Answer</summary>**A — −1260.** Bases: −12 + 5 + 7 = 0, so the sum is 3abc. One negative base → negative; magnitude 12×5×7 = 420, ×3 = 1260. Only A fits both.</details>

**V5 — Reverse form.** If a + b + c = 0, a = 10 and b = −3, find a³ + b³ + c³.

A. −630
B. 570
C. 690
D. 630

<details><summary>Answer</summary>**D — 630.** c = −7, so the sum is 3abc = 3 × 10 × (−3) × (−7): two negatives → positive; 10×3×7 = 210, ×3 = 630, ends in 0.</details>

**V6 — Cube/square contrast.** Evaluate 24² + (−7)² + (−17)².

A. 788
B. 8568
C. 914
D. 674

<details><summary>Answer</summary>**C — 914.** The 3abc identity does **not** apply (cubes-only, and squares remove signs anyway): table squares 576 + 49 + 289 = 914. (B is the seed answer — the trap for misreading the power.)</details>

**V7 — Elimination drill.** Evaluate 13³ + (−6)³ + (−7)³.

A. 1630
B. 1638
C. 1648
D. 1738

<details><summary>Answer</summary>**B — 1638.** Bases sum to zero → 3abc; unit digit 8 eliminates A; magnitude 13×6×7 = 546, ×3 = 1638, positive — only B fits both.</details>

**V8 — Given sums, not bases (identity in working clothes).** If a + b + c = 9 and a² + b² + c² = 29, find a³ + b³ + c³ − 3abc.

A. 261
B. 495
C. 3
D. 27

<details><summary>Answer</summary>**D — 27.** ab + bc + ca = (9² − 29) ÷ 2 = 26, so the expression = (a + b + c)(a² + b² + c² − ab − bc − ca) = 9 × (29 − 26) = 27.</details>

**V9 — Fractions (identity works for any numbers).** Evaluate (½)³ + (⅓)³ + (−5/6)³.

A. −5/12
B. 5/12
C. −13/12
D. −5/36

<details><summary>Answer</summary>**A — −5/12.** Bases sum to ½ + ⅓ − 5/6 = 0, so the sum is 3abc = 3 × ½ × ⅓ × (−5/6) = −5/12 — one negative base, hence negative (B is the sign slip).</details>

**V10 — Cancelling pair (grouping beats identity).** Evaluate 24³ + (−24)³ + 5³.

A. 0
B. 125
C. −8640
D. 27773

<details><summary>Answer</summary>**B — 125.** The bases sum to 5, not zero, so 3abc must not be used (C is that misfire) — but the equal-opposite pair cancels at sight: 0 + 125 = 125.</details>

**V11 — Giant consecutive numbers (half-form costume).** Evaluate 99³ + 100³ + 101³ − 3 × 99 × 100 × 101.

A. 600
B. 1800
C. 900
D. 0

<details><summary>Answer</summary>**C — 900.** Bases do not sum to zero — use the half-form: ½(99 + 100 + 101)[(99−100)² + (100−101)² + (101−99)²] = ½ × 300 × (1 + 1 + 4) = 900. (No direct expansion is ever written — the half-form already uses small numbers only.)</details>

**V12 — Fraction disguise.** If a + b + c = 0, find a²/bc + b²/ca + c²/ab.

A. 0
B. 1
C. a + b + c
D. 3

<details><summary>Answer</summary>**D — 3.** Common denominator abc gives (a³ + b³ + c³)/abc = 3abc/abc = 3.</details>

**V13 — Given the total cube (reverse route).** If a + b + c = 6 and (a + b)(b + c)(c + a) = 60, find a³ + b³ + c³.

A. 156
B. 36
C. 396
D. 216

<details><summary>Answer</summary>**B — 36.** Use (a + b + c)³ = a³ + b³ + c³ + 3(a + b)(b + c)(c + a): 216 = sum of cubes + 180, so the sum is 36. (Check: 1³ + 2³ + 3³ = 36.)</details>

## 8. Thirty-second spoken drill (for commute revision)

> "Three cubes — add the bases first. Twenty-four, minus seven, minus seventeen: zero. So the sum of the cubes is just three times their product — and you do not even multiply it fully: four times seven times seven ends in six, times three ends in eight, and two negatives make it positive. Only one choice ends in eight: eight thousand five hundred sixty-eight. And the last digit check agrees: it must end in eight. Then stack the checks: two negative bases, so positive; last digit eight; divisible by seven, by seventeen and by twenty-four — only eight thousand five hundred sixty-eight passes every check."

## 9. Mastery gate checklist

- [ ] Seed solved unaided in under 90 seconds (target ~15 seconds via options scan + B-plus; state *why* the full multiplication was unnecessary)
- [ ] Trigger stated in one line: "bases sum to zero → sum of cubes = 3abc"
- [ ] Variant 2 solved unaided; Variants 3–7 attempted
- [ ] Condition-case stated: which factor vanishes here, and would the answer change if the numbers were stated natural/distinct?
- [ ] Timed sprint: 10 shuffled zero-sum triples, unit-digit path only, under ~15 seconds each (understanding in class ≠ recall in the hall — only timed repetition makes it automatic)
- [ ] Reported in the format: `Maths — option; time; confidence (0–10)`

**Next in rotation:** Reasoning seed (R1 Series), then General Awareness seed (G2 Polity) — say "next" when ready, or issue the attempt report for this one first.

---

## 10. Sources — teaching videos and pages studied for this update

Methods above were cross-checked against the following transcripts and pages (accessed via transcript extracts):

1. Simplification tricks class (identity spotting, unit-digit and divisibility elimination stacking, approximation, near-round multiplication): https://www.youtube.com/watch?v=rTvN8dzKTlQ
2. "Magic trick" short on the a³ + b³ + c³ − 3abc identity with a worked −12, 7, 5 example (the same numbers as Variant 4): https://www.youtube.com/shorts/6EUQJMfiKao
3. Proof that a + b + c = 0 gives a³ + b³ + c³ = 3abc (NCERT exercises route): https://www.youtube.com/watch?v=ONKRPb9lYWA
4. Hindi proof of the half-form identity (½(a + b + c) × sum of squared differences): https://www.youtube.com/watch?v=1WdOCS0kxuI
5. Expansions class deriving the identity from (a + b)³: https://www.youtube.com/watch?v=UJnN99k6CoY
6. Solved identity question using the dummy-value shortcut (a = b = 1, c = −2): https://testbook.com/question-answer/if-a-b-c-0-then-a3-b3-c3-is-equal-to--69ca0ea0a342ee4ba07624f3
7. Algebra shortcuts compendium (three-variable identity, sum/product forms, a = b = c trigger): https://speedmath.in/blog/algebra-shortcuts-competitive-exams
8. Squares/cubes tables and cube unit-digit rules: https://www.bookofexams.in/notes/squares-and-cubes-1-to-50/
9. Complete Algebra in One Shot (condition-cases for the three-cube identity, b → −b derivations, pyramid coefficients, reciprocal chains): https://www.youtube.com/watch?v=UsFu4dAPwD0
10. Algebra Complete One Shot (type-naming so the pattern is recognised in the hall): https://www.youtube.com/watch?v=pLEA4xHcYtg
11. Maths Simplification One Shot (separate-and-group principle: integers/fractions apart, same denominators first, troublesome term parked and solved last): https://www.youtube.com/watch?v=N_JJwyANr-0
12. Percentages PYQs page, BPSC AEDO 2026 (format inspiration: memorise-first toolkit, per-question Solution + "More ways to solve" with exam-room way and option elimination, rough-work layouts to copy first): https://app.notion.com/p/4440ab2e74bd8141b561d9466499f98d

---

## 11. Appendix — authentic PYQ bank for this exact variant

This template is not a one-off: the same "Evaluate" zero-sum-cubes question appeared in **16 of the 32** CEN 07/2025 UG sets (Sets 1, 4, 5, 6, 8, 10, 12, 14, 15, 20, 21, 22, 25, 29, 30, 32) — always with the largest base equal to the sum of the other two magnitudes. The seed above is Set 1 Q12; the other 15 authentic siblings follow, renumbered, with source shown after each number (same layout as a PYQ bank page). Attempt each by the unit-digit path first; in a few of them two options share the last digit — there, escalate to the divisible-by-each-base check instead of full multiplication: test the tied options ÷ each base (÷7, ÷17, ÷24 in the seed), then digital root — only the true answer passes all checks.

### Q.B1 (RRB NTPC Undergrad 8May2026)

**Evaluate 20³ + (-9)³ + (-11)³.**

A. 5992
B. 5934
C. 5940
D. 6015

<details><summary>Answer</summary>**C — 5940.** Bases 20 + (-9) + (-11) = 0, so the sum is 3abc; unit-digit check ends in 0.</details>

### Q.B2 (RRB NTPC Undergrad 8May2026)

**Evaluate 23³ + (-14)³ + (-9)³.**

A. 8502
B. 8581
C. 8694
D. 8498

<details><summary>Answer</summary>**C — 8694.** Bases 23 + (-14) + (-9) = 0, so the sum is 3abc; unit-digit check ends in 4.</details>

### Q.B3 (RRB NTPC Undergrad 8May2026)

**Evaluate 21³ + (-2)³ + (-19)³.**

A. 2397
B. 2394
C. 2468
D. 2354

<details><summary>Answer</summary>**B — 2394.** Bases 21 + (-2) + (-19) = 0, so the sum is 3abc; unit-digit check ends in 4 (two options share this last digit — escalate: only the answer is divisible by all three bases).</details>

### Q.B4 (RRB NTPC Undergrad 9May2026)

**Evaluate 22³ + (-15)³ + (-7)³.**

A. 6826
B. 6930
C. 6929
D. 6981

<details><summary>Answer</summary>**B — 6930.** Bases 22 + (-15) + (-7) = 0, so the sum is 3abc; unit-digit check ends in 0.</details>

### Q.B5 (RRB NTPC Undergrad 13Jun2026)

**Evaluate 22³ + (-13)³ + (-9)³.**

A. 7604
B. 7722
C. 7472
D. 7730

<details><summary>Answer</summary>**B — 7722.** Bases 22 + (-13) + (-9) = 0, so the sum is 3abc; unit-digit check ends in 2 (two options share this last digit — escalate: only the answer is divisible by all three bases).</details>

### Q.B6 (RRB NTPC Undergrad 14Jun2026)

**Evaluate 22³ + (-18)³ + (-4)³.**

A. 4617
B. 4819
C. 4800
D. 4752

<details><summary>Answer</summary>**D — 4752.** Bases 22 + (-18) + (-4) = 0, so the sum is 3abc; unit-digit check ends in 2.</details>

### Q.B7 (RRB NTPC Undergrad 14Jun2026)

**Evaluate 25³ + (-20)³ + (-5)³.**

A. 7467
B. 7500
C. 7244
D. 7360

<details><summary>Answer</summary>**B — 7500.** Bases 25 + (-20) + (-5) = 0, so the sum is 3abc; unit-digit check ends in 0 (two options share this last digit — escalate: only the answer is divisible by all three bases).</details>

### Q.B8 (RRB NTPC Undergrad 15Jun2026)

**Evaluate 23³ + (-19)³ + (-4)³.**

A. 5089
B. 5244
C. 4998
D. 4958

<details><summary>Answer</summary>**B — 5244.** Bases 23 + (-19) + (-4) = 0, so the sum is 3abc; unit-digit check ends in 4.</details>

### Q.B9 (RRB NTPC Undergrad 16Jun2026)

**Evaluate 24³ + (-5)³ + (-19)³.**

A. 6783
B. 6763
C. 6840
D. 6572

<details><summary>Answer</summary>**C — 6840.** Bases 24 + (-5) + (-19) = 0, so the sum is 3abc; unit-digit check ends in 0.</details>

### Q.B10 (RRB NTPC Undergrad 17Jun2026)

**Evaluate 23³ + (-15)³ + (-8)³.**

A. 8050
B. 8133
C. 8280
D. 8059

<details><summary>Answer</summary>**C — 8280.** Bases 23 + (-15) + (-8) = 0, so the sum is 3abc; unit-digit check ends in 0 (two options share this last digit — escalate: only the answer is divisible by all three bases).</details>

### Q.B11 (RRB NTPC Undergrad 17Jun2026)

**Evaluate 20³ + (-16)³ + (-4)³.**

A. 3661
B. 3868
C. 3840
D. 3630

<details><summary>Answer</summary>**C — 3840.** Bases 20 + (-16) + (-4) = 0, so the sum is 3abc; unit-digit check ends in 0 (two options share this last digit — escalate: only the answer is divisible by all three bases).</details>

### Q.B12 (RRB NTPC Undergrad 18Jun2026)

**Evaluate 23³ + (-11)³ + (-12)³.**

A. 9108
B. 9144
C. 9070
D. 8863

<details><summary>Answer</summary>**A — 9108.** Bases 23 + (-11) + (-12) = 0, so the sum is 3abc; unit-digit check ends in 8.</details>

### Q.B13 (RRB NTPC Undergrad 19Jun2026)

**Evaluate 25³ + (-7)³ + (-18)³.**

A. 9450
B. 9350
C. 9173
D. 9490

<details><summary>Answer</summary>**A — 9450.** Bases 25 + (-7) + (-18) = 0, so the sum is 3abc; unit-digit check ends in 0 (two options share this last digit — escalate: only the answer is divisible by all three bases).</details>

### Q.B14 (RRB NTPC Undergrad 20Jun2026)

**Evaluate 22³ + (-16)³ + (-6)³.**

A. 6303
B. 6220
C. 6336
D. 6313

<details><summary>Answer</summary>**C — 6336.** Bases 22 + (-16) + (-6) = 0, so the sum is 3abc; unit-digit check ends in 6.</details>

### Q.B15 (RRB NTPC Undergrad 20Jun2026)

**Evaluate 22³ + (-6)³ + (-16)³.**

A. 6127
B. 6147
C. 6336
D. 6099

<details><summary>Answer</summary>**C — 6336.** Bases 22 + (-6) + (-16) = 0, so the sum is 3abc; unit-digit check ends in 6.</details>
