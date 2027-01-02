# 05 · Mathematics MCQs with solutions — as reported in today's Shift-1 analysis videos

**How the stems were recovered:** most maths channels deliberately
withheld exact question stems (Adda247 and Maths Mania say so on stream).
Six stems were nevertheless stated on video: one by Rana Analysis [Rana],
five by NCERT for Govt Exam's maths video [NCERTM], which collected
candidates' "difficult questions"; the algebra stem is independently
corroborated by Aman Prayas [Aman]. Everything else channels reported is
topics/counts (see `01-MATHS-SOURCE.md`); the reported question *types*
with standard workings follow the six stems. Nothing is fabricated as an
"asked" question beyond these recalls.

Section level today: **Easy to Moderate, calculative** [MM][Adda][SS][Deepali][Wallah];
arithmetic-heavy (~22–25 arithmetic + 4–6 advanced per centre reporting;
see source file for the [RM] counter-claim and set variance).

---

**M1. Trigonometry (Rana Analysis [Rana])**
Memory-based recall as explained on video: given $2\sin x\cos x = 0$ with
$\sin x \neq 0$, find the value of $\cos 2x$.

Solution:
- $2\sin x\cos x = 0$ splits into $\sin x = 0$ or $\cos x = 0$.
- $\sin x \neq 0$ is given, so $\cos x = 0 \Rightarrow x = 90^\circ$.
- $\cos 2x = \cos 180^\circ = \mathbf{-1}$.
- (The video also notes the identity $2\sin x\cos x = \sin 2x$.)

⚠ Wording is memory-based as recalled in the Bengali narration.

**M2. Trigonometry (NCERT maths video [NCERTM])**
Given $2\sin 2x \cdot \cos x = 0$ with $\sin x \neq 0$; find $\cos x$.

Solution:
- $\sin 2x = 2\sin x\cos x$, so the equation becomes
  $2 \cdot (2\sin x\cos x) \cdot \cos x = 4\sin x\cos^2 x = 0$.
- $\sin x \neq 0$, divide it out: $\cos^2 x = 0 \Rightarrow \mathbf{\cos x = 0}$.

⚠ Same stem family as M1 recalled with a different ask (cos x vs cos 2x) —
two channels recalling variants of the day's trigonometry value-question.

**M3. Mean deviation (NCERT maths video [NCERTM])**
Find the mean deviation (about the mean) of 8 given values.

Method as solved on video: mean first (presenter states the values sum to
159, so $\bar{x} = 159/8 = 19.875$), then subtract the mean from each
value, sum the absolute deviations, and divide by 8. Presenter's answer:
$41/8 = 5.125$, **option B**.

⚠ Flag: the eight values as spoken in the (Bengali) narration do not fully
reconstruct (they partially survive ASR: 10, 16, 14, 19, 21, 23, 26, 21 —
which sum to 150, not the stated 159; one value was misheard). The
presenter's sum/mean/answer are reported as stated; the method is the
standard one. Do not reuse the dataset without verifying it.

**M4. Sphere melted into 512 small spheres (NCERT maths video [NCERTM])**
A big sphere is melted and recast into 512 equal small spheres. How many
times greater is the new total surface area than the old?

Solution:
- Volumes equal: $R^3 = 512\,r^3 \Rightarrow R = 8r$.
- Old surface area $= 4\pi R^2 = 4\pi \cdot 64r^2 = 256\pi r^2$.
- New total $= 512 \cdot 4\pi r^2 = 2048\pi r^2$.
- Ratio $= 2048/256 = 8$ times — an increase of $7$ times $= \mathbf{+700\%}$,
  **option B** (as keyed on video).

**M5. Hemisphere surface area (NCERT maths video [NCERTM])**
Radius of a hemisphere is 49; find its (curved) surface area.
($\pi = 22/7$ used on video.)

Solution: curved surface area $= 2\pi r^2 = 2 \times \frac{22}{7} \times 49^2
= 2 \times 22 \times 7 \times 49 = \mathbf{15092}$ square units — **option A**
as keyed on video (the spoken "1592" in the narration is a dropped digit).

⚠ Wording flag: the narration says "total surface area" while computing
the curved part $2\pi r^2$. If the paper asked total surface area, the
value would be $3\pi r^2 = 22638$. The video's keyed computation is
$2\pi r^2$; reported as such.

**M6. Algebra (NCERT maths video [NCERTM]; corroborated by [Aman])**
If $\dfrac{x}{2y} + \dfrac{2y}{x} = 1$, find $x^3 + 8y^3$.

Solution:
- Multiply by $2xy$: $x^2 + 4y^2 = 2xy$, i.e. $x^2 - 2xy + 4y^2 = 0$.
- Factor: $x^3 + 8y^3 = (x + 2y)(x^2 - 2xy + 4y^2) = (x + 2y) \cdot 0 = \mathbf{0}$,
  **option C** as keyed on video (zero was among the options).
- Shortcut (Aman's): put $a = x/(2y)$; then $a + 1/a = 1$ gives
  $a^2 - a + 1 = 0$, so $a^3 = -1$, i.e. $x^3 = -8y^3$, hence $x^3 + 8y^3 = 0$.

---

## Reported question types today (stems NOT stated — workings shown for revision)

- **SI–CI difference (2-year and 3-year forms)** [SS][MM][Wallah][RP]:
  difference $= P(r/100)^2$ for 2 years; the 3-year form multiplies by
  $(3 + r/100)$ — the ladder method taught by Maths Mania; also
  principal-finding and SI↔CI same-rate/same-time interchange types
  [Wallah][RM].
- **Cylinder volume with π = 3.14 fixed** [RM][MM]: the
  multiple-of-11 shortcut does not apply when π is prescribed.
- **Mean deviation about mean/median without specification** [MM]:
  about the mean; empirical formula Mode = 3Median − 2Mean **not** asked.
- **Algebra x + 1/x type (2–5 questions depending on set)** [MM][RM][Manno][Sonu]:
  square once to reach the asked power.
- **Successive discounts** [Deepali]: net $= a + b - ab/100$ percent.
- **Mensuration direct formula-fetch** (cylinder, cone, cube, cuboid,
  sphere, hemisphere; parallelogram) [MM][Adda][Deepali][SS][Sonu].
- **Trigonometry by standard values; heights & distances** [MM][RM][Wallah]:
  also tan-from-sin/cos relation type [Manno].
- **Profit-loss/discount calculative set** [MM][Adda][Shivam][Wallah].
- **LCM in indirect language/pattern form** [Wallah]; LCM & HCF direct
  [RM][F2F]; number-system divisibility [RM][ToEd][AM].
- **Time & work (easy)** [MM][Wallah]; **speed-distance ratio type**
  [Wallah][MM].

## What did NOT come (as reported)

- **Data interpretation — none** per [RM] (explicit). ⚠ [F2F] mentions
  "paragraph-based" maths questions — conflicts; likely word problems.
- **Boats & streams — none** [RM, explicit]
- Ratio — present per [ToEd], absent in some students' sets [SS][Wallah-Ricky]
- Mean-deviation empirical formula (Mode = 3Median − 2Mean) — not asked [MM]

## Consolidated topic counts

See the table in `01-MATHS-SOURCE.md` (with second-wave additions).
Headline: interest (SI/CI) and mensuration 3D were the heaviest reported
families; arithmetic dominated over advanced in centre reporting
(22–25 arithmetic, 4–6 advanced); DI absent.
