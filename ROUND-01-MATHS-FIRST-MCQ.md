# Round 1 · Mathematics — First MCQ (Cubes / Simplification)

> **Seed topic:** M1 Simplification (with M16 remainder-type number work) · **Source:** authentic CEN 07/2025 UG Set 1, Maths Q12 (superscripts restored — see [papers/SET-01-ENGLISH.md](./papers/SET-01-ENGLISH.md)) · **Time target:** 90 seconds; with the shortcut, under 30 seconds · **Gate:** solve the seed unaided, state the trigger, then solve Variant 2 unaided (see §7)

**Attempt first, then read the solutions.** The report format is: `Subject — selected option; time taken (minutes); confidence (0–10)`.

---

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

---

## 4. Solutions — four independent methods

### Method A — Direct evaluation (always works, slowest)

- 24³ = 24 × 24 × 24 = **13,824**
- (−7)³ = **−343** (odd power keeps the sign)
- (−17)³ = **−4,913**

13,824 − 343 − 4,913 = **8,568** ✓

### Method B — The identity shortcut (fastest; learn this one)

For any three numbers, a³ + b³ + c³ − 3abc = (a + b + c)(a² + b² + c² − ab − bc − ca).

Here 24 + (−7) + (−17) = **0**, so the whole right side is 0, which means:

**a³ + b³ + c³ = 3abc = 3 × 24 × (−7) × (−17) = 3 × 24 × 119 = 8,568** ✓

No big cubes needed — the largest multiplication is 24 × 119.

### Method C — Unit-digit elimination (no full calculation)

Look only at the last digit of the answer:

- 24³ ends in **4**; (−7)³ = −343 pulls the units to 1; subtracting 4,913 (ends in 3) leaves units **8**.

Only option **D (8568)** ends in 8. The other three end in 0, 6 and 5 — eliminated without computing any cube. (A mod-9 check works too: the result must be a multiple of 9; only 8568 is.)

### Method D — Grouping (rearrange to smaller numbers)

24³ + (−7)³ + (−17)³ = 24³ − (7³ + 17³) = 13,824 − (343 + 4,913) = 13,824 − 5,256 = **8,568** ✓

Use whichever method the numbers favour: big bases → Method B; messy options → Method C; small bases → Method A.

## 5. Trap map

| Trap | What goes wrong | Guard |
|---|---|---|
| Sign of an odd cube | (−17)³ taken as **+**4913 instead of −4913 | Odd power keeps sign; even power kills it |
| Cube vs square | 24² = 576 used instead of 24³ = 13,824 | Read the small number first: "cubed" = three times |
| Borrow slip in long subtraction | 13,824 − 343 − 4,913 mis-subtracted (this is what options A–C are built from — they cluster within ~200 of the true value) | Method B or C avoids long subtraction entirely |
| Identity misfire | Applying 3abc when the bases do **not** sum to zero | Always add the bases first — that check takes two seconds |

## 6. Formula / error card entry

> **If a + b + c = 0, then a³ + b³ + c³ = 3abc.**
> Odd power keeps the sign: (−n)³ = −n³. Even power removes it: (−n)² = n².
> Trigger words: three cubes in a row, one positive and two negative bases (or any mix) — add the bases before touching anything else.

---

## 7. Family ladder — unaided variants (answers folded)

Solve each unaided, then open its answer. Stop the ladder once you pass Variant 2 cleanly within time (per the mastery gate); return to the rest later if this family reappears.

**V1 — Order change (same family, same answer).** Evaluate (−17)³ + 24³ + (−7)³.

<details><summary>Answer</summary>8,568 — addition does not care about order; the bases still sum to zero, so 3abc gives the same result.</details>

**V2 — New numbers, same trigger (the gate variant).** Evaluate 9³ + (−4)³ + (−5)³.

<details><summary>Answer</summary>540. Bases: 9 − 4 − 5 = 0, so 3 × 9 × (−4) × (−5) = 540. (Direct check: 729 − 64 − 125 = 540.)</details>

**V3 — Trigger absent (identity must NOT be used).** Evaluate 6³ + 2³ + (−3)³.

<details><summary>Answer</summary>197. Bases sum to 5, not zero — go direct: 216 + 8 − 27 = 197.</details>

**V4 — Negative result.** Evaluate (−12)³ + 5³ + 7³.

<details><summary>Answer</summary>−1260. Bases: −12 + 5 + 7 = 0, so 3 × (−12) × 5 × 7 = −1260. (Direct: −1728 + 125 + 343 = −1260.)</details>

**V5 — Reverse form.** If a + b + c = 0, a = 10 and b = −3, find a³ + b³ + c³.

<details><summary>Answer</summary>630. c = −7, so 3 × 10 × (−3) × (−7) = 630. (Direct: 1000 − 27 − 343 = 630.)</details>

**V6 — Cube/square contrast.** Evaluate 24² + (−7)² + (−17)².

<details><summary>Answer</summary>914, and the 3abc identity does **not** apply (it is cubes-only, and squares remove signs anyway): 576 + 49 + 289 = 914.</details>

**V7 — Elimination drill.** Evaluate 13³ + (−6)³ + (−7)³, choices: 1630, 1638, 1648, 1738.

<details><summary>Answer</summary>1638 — bases sum to zero (3 × 13 × (−6) × (−7) = 1638), and the unit digit is 8, which also eliminates the rest instantly.</details>

## 8. Thirty-second spoken drill (for commute revision)

> "Three cubes — add the bases first. Twenty-four, minus seven, minus seventeen: zero. So the sum of the cubes is just three times their product: three into twenty-four into negative seven into negative seventeen — eight thousand five hundred sixty-eight. And the last digit check agrees: it must end in eight."

## 9. Mastery gate checklist

- [ ] Seed solved unaided in under 90 seconds (target under 30 with Method B or C)
- [ ] Trigger stated in one line: "bases sum to zero → sum of cubes = 3abc"
- [ ] Variant 2 solved unaided; Variants 3–7 attempted
- [ ] Reported in the format: `Maths — option; time; confidence (0–10)`

**Next in rotation:** Reasoning seed (R1 Series), then General Awareness seed (G2 Polity) — say "next" when ready, or issue the attempt report for this one first.
