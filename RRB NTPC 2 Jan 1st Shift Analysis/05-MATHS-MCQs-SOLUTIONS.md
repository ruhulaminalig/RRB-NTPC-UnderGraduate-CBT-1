# 05 · Mathematics MCQs with Solutions

Practice MCQs inferred from the 2 Jan 2027 Shift-1 analysis (see `01-MATHS-SOURCE.md`). Solutions sit in a dropdown under each question — click **Show solution** only after attempting it. Each solution gives five methods; Method 5 is the logical fallback. Video sources for the methods are in `08-MATHS-SOLUTIONS-SOURCES.md`.

**M1.** If $2\sin x\cos x = 0$ and $\sin x \neq 0$, then the value of $\cos 2x$ is:
(A) 0  (B) 1  (C) −1  (D) 2
<details>
<summary>Show solution</summary>

**Answer: (C) −1**

Method 1 — Zero-product: $2\sin x\cos x = 0 \Rightarrow \sin x = 0$ or $\cos x = 0$; since $\sin x \neq 0$, $\cos x = 0$, so $x = 90^\circ$ and $\cos 2x = \cos 180^\circ = -1$.

Method 2 — Double-angle first: $2\sin x\cos x$ is $\sin 2x$, so $\sin 2x = 0$; excluding the $\sin x = 0$ cases leaves $x = 90^\circ$, and $\cos 2x = \cos 180^\circ = -1$.

Method 3 — Standard-angle forcing: $\cos x = 0$ happens at $90^\circ$ (cosine row reversed: 1, $\sqrt3/2$, $1/\sqrt2$, $1/2$, 0), so $2x = 180^\circ$ and $\cos 180^\circ = -1$.

Method 4 — Option substitution: a cosine lies between −1 and 1, killing (D) 2; putting the forced $x = 90^\circ$ into the remaining options gives $\cos 180^\circ = -1$, not 0 or 1 — only (C) survives.

Method 5 — Logical fallback: a product is zero only when one of its factors is zero, because two non-zero factors multiply to a non-zero value. Here one factor is $\sin x$, and the question forbids it being zero, so the other factor, $\cos x$, must be zero — cosine is zero exactly at a right angle. The asked quantity is $\cos 2x$, and doubling that right angle gives a straight angle of $180^\circ$, whose cosine is −1 by definition (adjacent along the negative axis over hypotenuse). Cement: every route forces $x = 90^\circ$, and at $90^\circ$ the value is $\cos 180^\circ = -1$; 0 would need $2x = 90^\circ$ and 1 would need $2x = 0^\circ$, both impossible once $\cos x = 0$.

</details>

**M2.** If $2\sin 2x\cos x = 0$ and $\sin x \neq 0$, then $\cos x$ equals:
(A) 1  (B) 0  (C) −1  (D) 2
<details>
<summary>Show solution</summary>

**Answer: (B) 0**

Method 1 — Expand the double angle: $\sin 2x = 2\sin x\cos x$, so $4\sin x\cos^2 x = 0$; $\sin x \neq 0$ gives $\cos^2 x = 0$, i.e. $\cos x = 0$.

Method 2 — Case-split on the two factors: the product $2\cdot\sin 2x\cdot\cos x$ is zero, so $\sin 2x = 0$ or $\cos x = 0$. If $\cos x = 0$ we are done; if $\sin 2x = 0$ then $x$ is a multiple of $90^\circ$, and excluding $\sin x = 0$ leaves $90^\circ, 270^\circ$, where $\cos x$ is still 0. Either way $\cos x = 0$.

Method 3 — Standard-angle test: at $30^\circ, 45^\circ, 60^\circ$ all three factors ($2$, $\sin 2x$, $\cos x$) are non-zero, so the product cannot be zero; the only standard angles with $\sin x \neq 0$ that can work are those with $\cos x = 0$.

Method 4 — Option elimination: $|\cos x| \le 1$ kills (D) 2; $\cos x = \pm1$ means $x = 0^\circ$ or $180^\circ$, where $\sin x = 0$ — explicitly excluded. Only (B) 0 remains.

Method 5 — Logical fallback: unpack $\sin 2x$ from its definition, $\sin 2x = 2\sin x\cos x$, turning the equation into $4\sin x\cos^2 x = 0$. A product of factors is zero only if a factor is zero; the 4 is not zero and $\sin x$ is told not to be zero, so $\cos^2 x$ must be zero, and a square is zero only when its base is zero. Cement: if $\cos x$ were anything non-zero (with $\sin x \neq 0$), all three factors would be non-zero and the product could not be zero — so $\cos x = 0$ is forced, which is option (B).

</details>

**M3.** If $\cos\theta = \dfrac{5}{13}$ ($0 < \theta < 90^\circ$), then $\tan\theta$ equals:
(A) $\dfrac{5}{12}$  (B) $\dfrac{12}{5}$  (C) $\dfrac{13}{5}$  (D) $\dfrac{5}{13}$
<details>
<summary>Show solution</summary>

**Answer: (B) 12/5**

![Schematic 5-12-13 right triangle with angle theta at B](assets/diagrams/m3-triangle.svg)

Sketch the 5-12-13 triangle first: with cos θ = 5/13 the opposite side is 12, so tan θ = 12/5 (schematic).

Method 1 — 5-12-13 triangle: $\sin\theta = \sqrt{1 - (5/13)^2} = 12/13$, so $\tan\theta = \sin\theta/\cos\theta = (12/13)/(5/13) = 12/5$.

Method 2 — Pythagoras first: $\sin^2\theta = 1 - \frac{25}{169} = \frac{144}{169}$, so $\sin\theta = \frac{12}{13}$ (positive, $\theta$ acute); then $\tan\theta = \frac{12/13}{5/13} = \frac{12}{5}$.

Method 3 — Triple recognition: 5-12-13 is a Pythagorean triple, so with hypotenuse 13 and adjacent side 5 the opposite side is 12, and $\tan\theta = \frac{\text{opposite}}{\text{adjacent}} = \frac{12}{5}$ directly.

Method 4 — Bound elimination: $\cos\theta = \frac5{13}$ is less than $\frac{1}{\sqrt2}$, so $\theta > 45^\circ$ and $\tan\theta > 1$ — killing (A) $\frac{5}{12}$ and (D) $\frac{5}{13}$. Also $\tan\theta = \sin\theta/\cos\theta < 1/\cos\theta = \frac{13}{5}$ (since $\sin\theta < 1$), killing (C). Only (B) remains.

Method 5 — Logical fallback: cosine means adjacent over hypotenuse, so in a right triangle of hypotenuse 13 units the side next to $\theta$ is 5 units. The third side is forced by Pythagoras: $\sqrt{13^2-5^2} = \sqrt{144} = 12$ units. Tangent means opposite over adjacent, $\frac{12}{5}$ — a ratio of two sides of this triangle, not involving the hypotenuse at all. Cement: (C) $\frac{13}{5}$ is hypotenuse over adjacent (that is $\sec\theta$) and (A) is the reciprocal $\cot\theta$; the asked ratio, opposite/adjacent, is $\frac{12}{5}$.

</details>

**M4.** From a point $30\sqrt{3}$ m from the foot of a tower, the angle of elevation of its top is $30^\circ$. The height of the tower is:
(A) 30 m  (B) $30\sqrt{3}$ m  (C) 90 m  (D) 10 m
<details>
<summary>Show solution</summary>

**Answer: (A) 30 m**

![Schematic tower with a 30-degree angle of elevation from 30 root 3 metres away](assets/diagrams/m4-tower.svg)

Draw the elevation triangle: tan 30° = height ÷ (30√3 m) (schematic, not to scale).

Method 1 — $\tan 30^\circ = h/(30\sqrt{3}) \Rightarrow h = 30\sqrt{3} \times \frac{1}{\sqrt{3}} = 30$ m.

Method 2 — Table value derived, not memorised: $\tan30^\circ = \sin30^\circ/\cos30^\circ = \frac{1/2}{\sqrt3/2} = \frac1{\sqrt3}$, so $h = 30\sqrt3 \times \frac1{\sqrt3} = 30$ m.

Method 3 — 30-60-90 side ratio: in such a triangle the sides stand as $1 : \sqrt3 : 2$; the given ground distance $30\sqrt3$ m is the $\sqrt3$ leg, and the tower opposite the $30^\circ$ angle is the $1$ leg, so $h = 30\sqrt3/\sqrt3 = 30$ m.

Method 4 — Angle-size option test: bigger height from the same point means bigger elevation angle. $h = 30\sqrt3$ m would give $\tan^{-1}(1) = 45^\circ$, and 90 m would give $60^\circ$; $h = 10$ m gives $\tan^{-1}\!\left(\frac{1}{3\sqrt3}\right) \approx 11^\circ$. Only 30 m gives exactly $30^\circ$.

Method 5 — Logical fallback: draw the right triangle first — ground distance $30\sqrt3$ m, vertical tower $h$, angle of elevation $30^\circ$ at the ground point. Tangent is defined as opposite over adjacent for that angle, so $\tan30^\circ = h/(30\sqrt3)$; this is forced by the picture, not by a memorised formula. With $\tan30^\circ = \frac1{\sqrt3}$, the $\sqrt3$ in the given distance cancels exactly, leaving $h = 30$ m. Cement: the height must be *less* than the distance (angle under $45^\circ$), which kills (B) and (C) on sight, and 30 m makes the height exactly $\frac1{\sqrt3}$ of the distance — the $30^\circ$ signature.

</details>

**M5.** The difference between CI and SI on ₹8,000 at 10% per annum for 2 years is:
(A) ₹60  (B) ₹80  (C) ₹90  (D) ₹100
<details>
<summary>Show solution</summary>

**Answer: (B) ₹80**

Method 1 — 2-year difference $= P\left(\frac{r}{100}\right)^2 = 8000 \times (0.10)^2 = 8000 \times 0.01 = 80$.

Method 2 — Successive-percent engine: CI% $= 10 + 10 + \frac{10\times10}{100} = 21\%$, SI% $= 10+10 = 20\%$; difference $= 1\%$ of ₹8,000 $= ₹80$.

Method 3 — Ladder, year by year: both earn ₹800 in year 1. In year 2, SI again pays ₹800 on the principal, but CI pays 10% on ₹8,800, i.e. ₹880. The extra ₹80 is the whole difference.

Method 4 — Option ratio test: the difference must be $\left(\frac{10}{100}\right)^2 = 0.01$ of the principal — 1% of 8,000. Only ₹80 is exactly 1% (₹60 is 0.75%, ₹90 is 1.125%, ₹100 is 1.25%).

Method 5 — Logical fallback: simple interest is charged on the original principal every year, while compound interest is charged on principal *plus* interest already earned. In year 1 the two are therefore identical (₹800). In year 2 the only difference in the base is that first ₹800 of interest, and CI charges 10% on it: $0.10 \times 800 = ₹80$ extra — and that squaring is exactly why the formula has $\left(\frac{r}{100}\right)^2$: it is $r\%$ of $r\%$ of $P$. Cement: ₹80 is 10% of the first year's ₹800 interest, and no other option equals interest-on-first-interest.

</details>

**M6.** The difference between CI and SI on ₹10,000 at 10% per annum for 3 years is:
(A) ₹300  (B) ₹310  (C) ₹330  (D) ₹100
<details>
<summary>Show solution</summary>

**Answer: (B) ₹310**

Method 1 — 3-year difference $= P\left(\frac{r}{100}\right)^2\left(3 + \frac{r}{100}\right) = 10000 \times 0.01 \times 3.1 = 310$ (ladder method).

Method 2 — Direct subtraction: CI $= 10000(1.1^3 - 1) = 3310$; SI $= 3000$; difference $= 3310 - 3000 = 310$.

Method 3 — Successive percent three times: two years give 21%; a third year gives $21 + 10 + \frac{21\times10}{100} = 33.1\%$ CI against $30\%$ SI — a difference of $3.1\%$ on ₹10,000, i.e. ₹310.

Method 4 — Ladder columns: year 1 extra over SI is ₹0; year 2 extra is 10% of year-1 interest ₹1,000, i.e. ₹100; year 3 CI interest is 10% of ₹12,100 = ₹1,210 against SI's ₹1,000, an extra ₹210. Total extra $= 100 + 210 = 310$.

Method 5 — Logical fallback: track the gap year by year. Year 1: CI and SI both earn ₹1,000 — gap ₹0. Year 2: CI earns 10% on ₹11,000 (₹1,100) against SI's ₹1,000 — gap grows by ₹100, which is interest on the first year's interest. Year 3: CI earns 10% on ₹12,100 (₹1,210) against ₹1,000 — gap grows by ₹210, interest on all the interest accumulated so far (₹2,100). Total gap $= 100 + 210 = ₹310$. Cement: the gap is $100 + 210 = 310$ — the formula's $\left(3 + \frac{r}{100}\right)$ factor is this same sum in disguise ($3\times100 + 0.1\times100$), and ₹300 (option A) forgets the final ₹10 of interest-on-interest in year 3.

</details>

**M7.** A sum amounts to ₹9,680 in 2 years at 10% compound interest per annum. The principal is:
(A) ₹7,500  (B) ₹8,000  (C) ₹8,500  (D) ₹9,000
<details>
<summary>Show solution</summary>

**Answer: (B) ₹8,000**

Method 1 — $A = P(1.1)^2 = 1.21P \Rightarrow P = 9680/1.21 = 8000$.

Method 2 — Effective-percent reverse: in 2 years at 10%, CI $= 10+10+\frac{100}{100} = 21\%$, so the amount is 121% of $P$; $P = 9680 \times \frac{100}{121} = 8000$.

Method 3 — Undo one year at a time: before the last year the sum was $9680/1.1 = 8800$; before the first year it was $8800/1.1 = 8000$.

Method 4 — Option multiplication test: $7500\times1.21 = 9075$, $8000\times1.21 = 9680$ ✓, $8500\times1.21 = 10285$, $9000\times1.21 = 10890$ — only (B) grows to ₹9,680.

Method 5 — Logical fallback: compounding means each year's interest is added to the principal and the next year starts on the bigger sum, so one year multiplies the money by $1.10$ and two years multiply by $1.10 \times 1.10 = 1.21$. The amount ₹9,680 is therefore $1.21$ times the unknown principal, and division undoes multiplication: $9680/1.21 = 8000$. Cement: $9680 = 11 \times 880$ and $8800 = 11 \times 800$, so undoing the two ×1.1 steps in ₹-terms leaves the clean ₹8,000 — the other options, multiplied by 1.21, miss ₹9,680 entirely.

</details>

**M8.** SI on ₹6,000 at 8% per annum for 2 years is ₹960. CI on the same sum, rate and time is:
(A) ₹960  (B) ₹998.40  (C) ₹1,020  (D) ₹1,050
<details>
<summary>Show solution</summary>

**Answer: (B) ₹998.40**

Method 1 — CI $= 6000(1.08^2 - 1) = 6000 \times 0.1664 = 998.40$ (capitals: CI exceeds SI by $P(r/100)^2 = 6000 \times 0.0064 = 38.40$; $960 + 38.40 = 998.40$).

Method 2 — Add the difference to the given SI: CI−SI $= 6000\times(0.08)^2 = ₹38.40$, so CI $= 960 + 38.40 = ₹998.40$ — the stated SI is used directly, no fresh formula needed.

Method 3 — Successive percent: CI% $= 8 + 8 + \frac{64}{100} = 16.64\%$ of ₹6,000 $= ₹998.40$ (and SI% $=16\%$ gives ₹960, matching the given figure as a check).

Method 4 — Year by year: year 1 interest is $8\%$ of 6,000 = ₹480 in both systems, leaving ₹6,480. Year 2 CI interest is $8\%$ of 6,480 = ₹518.40. Total CI $= 480 + 518.40 = ₹998.40$.

Method 5 — Logical fallback: SI and CI are identical in the first year (₹480) because no interest has accumulated yet. They split in year 2: SI charges 8% on the original ₹6,000, CI charges 8% on ₹6,480. The split is exactly 8% of the first year's ₹480 interest — $0.08 \times 480 = ₹38.40$ — because that ₹480 is the *only* extra base CI has. Cement: CI must exceed the given SI by ₹38.40, and only option (B) ₹998.40 sits ₹38.40 above ₹960; option (A) forgets the second-year split entirely.

</details>

**M9.** Successive discounts of 20% and 10% on a marked price of ₹2,000 give a selling price of:
(A) ₹1,400  (B) ₹1,420  (C) ₹1,440  (D) ₹1,460
<details>
<summary>Show solution</summary>

**Answer: (C) ₹1,440**

Method 1 — $SP = 2000 \times 0.80 \times 0.90 = 1440$.

Method 2 — Single equivalent discount $= 20 + 10 - \frac{20 \times 10}{100} = 28\%$; $SP = 2000 \times 0.72 = 1440$.

Method 3 — Rupee steps, no formula: 20% off ₹2,000 is ₹400 off, leaving ₹1,600; then 10% off *that* is ₹160 off, leaving ₹1,440.

Method 4 — Assume marked price 100: $100 \to 80 \to 72$; the real marked price is $2000/100 = 20$ times bigger, so SP $= 72 \times 20 = 1440$. (Option A ₹1,400 is the trap for adding the discounts to 30%.)

Method 5 — Logical fallback: each discount is a percent of the price *at that moment*, because a discount percent is always reckoned on the current marked/selling price. The first 20% removes ₹400, leaving ₹1,600; the second discount is 10% of ₹1,600 — ₹160, not ₹200. Total removed is $400 + 160 = ₹560$, so SP $= 2000 - 560 = ₹1,440$. Cement: the two discounts cannot simply add to 30% because the 10% never acts on the first ₹400 already removed — the overlap $\frac{20\times10}{100} = 2\%$ of ₹2,000 (₹40) must be given back, $1400 + 40 = 1440$.

</details>

**M10.** An article bought for ₹750 is sold for ₹900. The profit percent is:
(A) 15%  (B) 20%  (C) 25%  (D) 16⅔%
<details>
<summary>Show solution</summary>

**Answer: (B) 20%**

Method 1 — Profit $= 900 - 750 = 150$; $\frac{150}{750} \times 100 = 20\%$.

Method 2 — Fraction reduction: profit% $= \frac{150}{750} = \frac15 = 20\%$ — cancelling before multiplying by 100 keeps the arithmetic trivial.

Method 3 — Ratio form: CP : SP $= 750 : 900 = 5 : 6$, so profit is 1 part on a cost of 5 parts $= \frac15 = 20\%$.

Method 4 — Assume CP = 100: the scale factor is $750/100 = 7.5$, so SP on a 100-cost is $900/7.5 = 120$ — a profit of 20 per 100 of cost, i.e. 20%.

Method 5 — Logical fallback: profit percent is always measured against the *cost* — the seller's own outlay is the base, because the question "how much did I gain on what I spent?" is reckoned per ₹100 spent. The gain is ₹150 on a spend of ₹750, and $150/750$ of every rupee spent is 0.20, i.e. ₹20 per ₹100 spent. Cement: dividing by ₹900 instead (16⅔%, option D) would answer a different question — gain as a share of the selling price, not of the cost — and $150 = \frac15 \times 750$ exactly, confirming 20%.

</details>

**M11.** A painting is marked at ₹1,250. After a 20% discount, the selling price is:
(A) ₹950  (B) ₹1,000  (C) ₹1,050  (D) ₹1,100
<details>
<summary>Show solution</summary>

**Answer: (B) ₹1,000**

Method 1 — $SP = 1250 \times 0.80 = 1000$.

Method 2 — Discount amount first: $20\%$ of ₹1,250 $= ₹250$; SP $= 1250 - 250 = 1000$ (discount % is reckoned on the marked price).

Method 3 — Fraction parts: 20% $= \frac15$, so ₹1,250 is 5 equal parts of ₹250; a 20% discount removes 1 part, leaving 4 parts $= ₹1,000$.

Method 4 — Assume marked price 100: SP $= 80$; scaling by $1250/100 = 12.5$ gives $80 \times 12.5 = 1000$.

Method 5 — Logical fallback: a discount is a percent *off the marked price* — the sticker price is the base by definition, so 20% off means paying 80% of ₹1,250 (20% of it, ₹250, is removed). Cement: $1250 \times \frac45 = 1000$ exactly, and the neighbouring options correspond to removing ₹200 or ₹300 (16% or 24%) — only ₹250 removed is a true fifth of the marked price.

</details>

**M12.** A sphere is melted and recast into 512 equal small spheres. The new total surface area is how many times the old?
(A) 4  (B) 6  (C) 8  (D) 10
<details>
<summary>Show solution</summary>

**Answer: (C) 8 times**

![Schematic big sphere recast into small spheres](assets/diagrams/m12-spheres.svg)

Volume is conserved: the radius shrinks to R/8 (since 8³ = 512), yet total surface area becomes 8 times (schematic).

Method 1 — $R^3 = 512r^3 \Rightarrow R = 8r$; old area $= 4\pi R^2 = 256\pi r^2$; new total $= 512 \times 4\pi r^2$; ratio $= 512/64 = 8$.

Method 2 — Shortcut: area multiplier $= (\text{number of pieces})^{1/3} = 512^{1/3} = 8$.

Method 3 — Radius-ratio first: volume equality gives $R = \sqrt[3]{512}\,r = 8r$, so each small sphere has $\frac{1}{64}$ the big one's surface area; with 512 pieces the total is $512/64 = 8$ times the old.

Method 4 — Cube-test the options: the multiplier must be the cube root of 512. Cubing the options: $4^3=64$, $6^3=216$, $8^3=512$ ✓, $10^3=1000$ — only (C) 8 cubes to 512.

Method 5 — Logical fallback: melting conserves the metal, so total *volume* is unchanged, and volume goes as radius cubed — cutting into 512 equal pieces means each piece has $\frac1{512}$ of the volume, hence $\frac1{8}$ of the radius (since $8^3 = 512$). Surface area goes as radius *squared*, so each piece has $\frac1{64}$ of the old area, but there are 512 pieces: $\frac{512}{64} = 8$. Cement: the total area must *grow* (cutting exposes new surface, so options ≤ 1 would be absurd, and the growth factor is exactly the cube root of the piece count — 8 pieces would double the area, and $512 = 8^3$ pieces multiply it by 8).

</details>

**M13.** The curved surface area of a hemisphere of radius 49 cm ($\pi = 22/7$) is:
(A) 7,546 cm²  (B) 15,092 cm²  (C) 22,638 cm²  (D) 30,184 cm²
<details>
<summary>Show solution</summary>

**Answer: (B) 15,092 cm²**

![Schematic hemisphere showing the curved dome surface](assets/diagrams/m13-hemisphere.svg)

For r = 49 cm the curved surface is the dome only: CSA = 2πr² (schematic).

Method 1 — $2\pi r^2 = 2 \times \frac{22}{7} \times 49^2 = 2 \times 22 \times 7 \times 49 = 15092$.

Method 2 — Half the sphere: a full sphere of radius 49 has surface area $4\pi r^2 = 30{,}184$ cm²; the hemisphere's curved part is exactly half of that shell, $15{,}092$ cm².

Method 3 — Cancel before multiplying: $2 \times \frac{22}{7} \times 49 \times 49$ — the 7 divides into 49 twice ($49 = 7\times7$) giving $2 \times 22 \times 7 \times 49 = 15{,}092$ with no fractions at any step.

Method 4 — Wrong-surface elimination: the four options are the four surfaces one could confuse — half of CSA (A), CSA (B), total surface incl. base $3\pi r^2$ (C), full sphere $4\pi r^2$ (D). The question asks for *curved* only, which is half the full sphere — (B).

Method 5 — Logical fallback: a hemisphere is half a sphere, so its curved shell is half of the sphere's $4\pi r^2$, i.e. $2\pi r^2$ — the flat circular base is *not* curved surface and enters only the total surface area ($3\pi r^2$). Substituting $r = 49$ and $\pi = \frac{22}{7}$ (chosen because 49 is a multiple of 7, so it cancels cleanly) gives $2 \times \frac{22}{7} \times 49^2 = 15{,}092$ cm². Cement: 15,092 is exactly half of option (D) 30,184, and option (C) 22,638 is $\frac34$ of it — precisely the base-included total that the words "curved surface area" exclude.

</details>

**M14.** The volume of a cylinder of radius 7 cm and height 10 cm ($\pi = 3.14$) is:
(A) 1,538.6 cm³  (B) 1,480 cm³  (C) 1,654 cm³  (D) 1,204 cm³
<details>
<summary>Show solution</summary>

**Answer: (A) 1,538.6 cm³**

![Schematic cylinder with radius 7 cm and height 10 cm](assets/diagrams/m14-cylinder.svg)

Cylinder with r = 7 cm and h = 10 cm: volume = πr²h (schematic).

Method 1 — $V = \pi r^2 h = 3.14 \times 49 \times 10 = 1538.6$.

Method 2 — Base area × height: the circular base is $\pi r^2 = 3.14 \times 49 = 153.86$ cm²; stacking 10 identical layers of 1 cm gives $153.86 \times 10 = 1{,}538.6$ cm³.

Method 3 — Ordered arithmetic: $49 \times 10 = 490$, then $490 \times 3.14$: $490\times3 = 1470$ and $490\times0.14 = 68.6$, total $1{,}538.6$ — multiplying the integers first keeps the decimal step last.

Method 4 — Decimal-place elimination: $\pi = 3.14$ has two decimals and $r^2h = 490$ ends in 0, so the product must end in .6 with one decimal (3.14 × 49 = 153.86, ×10 shifts to 1,538.6). Options (B), (C), (D) are whole numbers — only (A) can be right; note (A) is also *not* the 1,540 that $\pi=\frac{22}{7}$ would give, since the paper fixed $\pi=3.14$.

Method 5 — Logical fallback: volume is the space/material a 3D solid holds. A cylinder is a prism whose every horizontal slice is the same circle, so the volume is (area of base) × (height) — 10 layers each of $3.14\times49 = 153.86$ cm². The instruction $\pi = 3.14$ overrides the usual $\frac{22}{7}$ because the paper sets the value to use. Cement: $153.86 \times 10$ shifts the decimal exactly one place to 1,538.6 cm³ (cubic units — a volume, not an area), and no other option carries that .6.

</details>

**M15.** The total surface area of a cuboid of length 8 cm, breadth 6 cm and height 4 cm is:
(A) 184 cm²  (B) 196 cm²  (C) 208 cm²  (D) 224 cm²
<details>
<summary>Show solution</summary>

**Answer: (C) 208 cm²**

![Schematic cuboid wireframe 8 by 6 by 4 cm](assets/diagrams/m15-cuboid.svg)

Cuboid 8 × 6 × 4 cm: total surface area = 2(lb + bh + hl) over all six faces (schematic).

Method 1 — $TSA = 2(lb + bh + hl) = 2(48 + 24 + 32) = 2 \times 104 = 208$.

Method 2 — Face pairs separately: top/bottom $8\times6 = 48$ each (96), front/back $8\times4 = 32$ each (64), ends $6\times4 = 24$ each (48); total $96+64+48 = 208$.

Method 3 — Lateral walls + ends: the four side walls have area $(\text{perimeter of base}) \times h = (8+6)\times2\times4 = 112$; top and bottom add $2\times48 = 96$; total $112+96 = 208$.

Method 4 — Net counting: unfolding the box gives six rectangles — 48, 48, 32, 32, 24, 24 — which sum in pairs to $96 + 64 + 48 = 208$. (Option A 184 is exactly one 24-face short; B and D do not match any face-pair sum.)

Method 5 — Logical fallback: total surface area means the area needed to *cover* the outside — paint, not capacity. A cuboid has three pairs of opposite faces, and opposite faces are equal, so there are only three distinct face areas: $lb = 48$, $bh = 24$, $hl = 32$ cm², each occurring twice. Adding one of each pair (104) and doubling gives 208 cm². Cement: the volume $lbh = 192$ cm³ (near option A) answers a different question — how much it *holds*, in cm³ — while 208 cm² counts the six faces that must be covered, each pair counted twice because both sides of the box exist.

</details>

**M16.** The mean deviation about the mean of 12, 18, 14, 20, 16, 22, 10, 24 is:
(A) 3  (B) 4  (C) 5  (D) 6
<details>
<summary>Show solution</summary>

**Answer: (B) 4**

Method 1 — Mean $= \frac{136}{8} = 17$; absolute deviations $5,1,3,3,1,5,7,7$ sum to 32; MD $= 32/8 = 4$.

Method 2 — Column table: write each value, then $|x - 17|$ beside it — $5, 1, 3, 3, 1, 5, 7, 7$ — sum the column (32) and divide by the count (8) to get 4. The table is the whole method: mean, distances, average the distances.

Method 3 — Symmetric-pair shortcut: sorted, the data pair up to the same total — $10+24 = 12+22 = 14+20 = 16+18 = 34$ — so the mean is $34/2 = 17$ and the distances from it are $7,5,3,1$ on each side. Sum $= 2\times(7+5+3+1) = 32$; MD $= 32/8 = 4$.

Method 4 — Signed-sum check on the options: with mean 17 the *signed* deviations are $-7,-5,-3,-1,+1,+3,+5,+7$, summing to 0 as they must. Only option (B) 4 corresponds to a distance-sum of $4\times8 = 32$; 3, 5, 6 would need sums of 24, 40, 48.

Method 5 — Logical fallback: mean deviation about the mean is the *average distance* of the values from their mean ("how far, on average, is a typical value from the centre?"). The mean is $136/8 = 17$. Distances cannot cancel, so signs are dropped — that is the whole point of "deviation": $5,1,3,3,1,5,7,7$. Averaging those eight distances, $32/8 = 4$. Cement: the answer is a genuine average distance, so it must lie below the largest distance (7) and above 0 — and the signed deviations balancing to zero confirms 17 really is the mean before any absolute values are taken.

</details>

**M17.** If $x + \dfrac{1}{x} = 7$, then $x^2 + \dfrac{1}{x^2}$ equals:
(A) 45  (B) 47  (C) 49  (D) 51
<details>
<summary>Show solution</summary>

**Answer: (B) 47**

Method 1 — Square: $\left(x + \frac1x\right)^2 = x^2 + \frac{1}{x^2} + 2 \Rightarrow 49 = x^2 + \frac{1}{x^2} + 2 \Rightarrow x^2 + \frac{1}{x^2} = 47$.

Method 2 — Ladder one rung: square the given sum to climb one level — level 1 is $x+\frac1x = 7$, level 2 is its square minus 2, i.e. $49 - 2 = 47$. (The same ladder continues: cubing level 1 would give $x^3+\frac1{x^3} = 7^3 - 3\times7$.)

Method 3 — Perfect-square option test: whatever $x^2+\frac1{x^2}$ is, adding 2 must give back $(x+\frac1x)^2 = 49$. Only $47 + 2 = 49$ is a perfect square matching the given — 45+2, 49+2, 51+2 are not 49.

Method 4 — Numeric roots check: $x+\frac1x = 7$ gives $x^2 - 7x + 1 = 0$, roots $\approx 6.85$ and $\approx 0.15$ (reciprocals). Squaring and adding: $46.98 + 0.02 \approx 47$ ✓.

Method 5 — Logical fallback: square the bracket $(x + \frac1x)^2$ using $(a+b)^2 = a^2 + 2ab + b^2$ with $b = \frac1x$. The middle term is $2 \cdot x \cdot \frac1x = 2$ — a plain number, not an unknown, *because* $x \times \frac1x = 1$ for every non-zero $x$. That collapse is the entire reason this family of questions is solvable. So $49 = \left(x^2 + \frac1{x^2}\right) + 2$, and subtracting gives 47. Cement: the answer must be exactly 2 less than the square of the given value — 49 − 2 = 47 — which is (B); (C) 49 forgets the middle term, and 45/51 would need the middle term to be 4 or −2, which $x\cdot\frac1x = 1$ forbids.

</details>

**M18.** If $\dfrac{x}{2y} + \dfrac{2y}{x} = 1$, then $x^3 + 8y^3$ equals:
(A) −1  (B) 0  (C) 1  (D) 2
<details>
<summary>Show solution</summary>

**Answer: (B) 0**

Method 1 — Multiply by $2xy$: $x^2 + 4y^2 = 2xy$, so $x^2 - 2xy + 4y^2 = 0$; then $x^3 + 8y^3 = (x + 2y)(x^2 - 2xy + 4y^2) = (x + 2y) \times 0 = 0$.

Method 2 — Put $a = x/(2y)$: $a + 1/a = 1 \Rightarrow a^2 - a + 1 = 0 \Rightarrow a^3 = -1$, i.e. $x^3 = -8y^3$, so $x^3 + 8y^3 = 0$. (The step $a^2-a+1=0 \Rightarrow a^3=-1$ is multiplying by $a+1$: $(a+1)(a^2-a+1) = a^3+1$.)

Method 3 — Factorisation first: $x^3 + 8y^3$ is a sum of cubes, $x^3 + (2y)^3 = (x+2y)(x^2 - 2xy + (2y)^2)$. The given condition, cleared of fractions, is exactly $x^2 - 2xy + 4y^2 = 0$ — the second factor — so the product is 0 whatever $x+2y$ is.

Method 4 — Complete the square: the cleared condition rearranges to $(x-y)^2 + 3y^2 = 0$, i.e. $x^2 - 2xy + 4y^2 = 0$ with both pieces non-negative — over the reals this forces the expression itself (the second factor above) to be 0, hence $x^3 + 8y^3 = 0$.

Method 5 — Logical fallback: the given equation has fractions with denominators $2y$ and $x$, so $x, y \neq 0$ and multiplying through by $2xy$ is legal and changes nothing about the solution set. Clearing gives $x^2 + 4y^2 = 2xy$, i.e. $x^2 - 2xy + 4y^2 = 0$. Now look at the target: $8y^3 = (2y)^3$, so $x^3 + 8y^3$ is a sum of two cubes, and a sum of cubes factors as (sum) × (a² − ab + b²) with $a = x$, $b = 2y$ — the second factor is *word-for-word* the expression just proved to be zero. A product with a zero factor is zero, so $x^3 + 8y^3 = 0$. Cement: the factorisation leaves no freedom — the second factor is identically 0 under the condition, so the answer cannot be −1, 1 or 2; it is forced to (B) 0.

</details>

**M19.** A number is increased by 25% and then decreased by 20%. The net change is:
(A) 5% increase  (B) 5% decrease  (C) no change  (D) 10% increase
<details>
<summary>Show solution</summary>

**Answer: (C) no change**

Method 1 — $1.25 \times 0.80 = 1.00$, so the final value equals the original.

Method 2 — Assume 100 and walk it: $100 \to 125$ (add 25) $\to 125 - 20\%\text{ of }125 = 125 - 25 = 100$. Back at the start — no net change.

Method 3 — Signed successive formula: net% $= 25 - 20 - \frac{25\times20}{100} = 5 - 5 = 0\%$ — the cross term exactly cancels the plain difference.

Method 4 — Reverse-percent pairing: a 20% decrease undoes a 25% increase because $20\%$ of the *new* value 125 is exactly the 25 that was added ($25/125 = 20\%$). The two steps are exact inverses.

Method 5 — Logical fallback: percents never act on the same base twice — the 20% decrease is taken on the increased value 125, not on the original 100, *because* each change re-bases the next. So the gain is 25% of 100 = 25, and the loss is 20% of 125 = 25 — equal amounts lost and gained. Cement: naively adding ($+25 - 20 = +5\%$, option A) pretends both percents share one base; with bases 100 then 125 made explicit, the walk $100 \to 125 \to 100$ shows no net change, option (C).

</details>

**M20.** A can do a work in 12 days and B in 15 days. Working together, they finish it in:
(A) 6 days  (B) $6\frac{2}{3}$ days  (C) 7 days  (D) $7\frac{1}{2}$ days
<details>
<summary>Show solution</summary>

**Answer: (B) 6⅔ days**

Method 1 — $\frac{1}{12} + \frac{1}{15} = \frac{9}{60} = \frac{3}{20}$ per day; time $= \frac{20}{3} = 6\frac{2}{3}$ days.

Method 2 — LCM units: take total work as 60 units (LCM of 12 and 15). A does $60/12 = 5$ units/day, B does $60/15 = 4$ units/day; together 9 units/day, so $60/9 = 6\frac23$ days.

Method 3 — Any common multiple works: take 120 units instead — A 10/day, B 8/day, together 18/day, $120/18 = 6\frac23$ days. Only the *rates* matter; the total cancels.

Method 4 — Option rate-test: in $t$ days together they complete $t\left(\frac1{12}+\frac1{15}\right) = t\cdot\frac{3}{20}$ of the job, which must equal 1. Only $t = \frac{20}{3}$ satisfies it ($6 \times \frac3{20} = 0.9$, $7\times\frac3{20} = 1.05$, $7.5\times\frac3{20} = 1.125$).

Method 5 — Logical fallback: measure the job in identical units. "12 days" means A finishes the *whole* job in 12 days, so per day he does $\frac1{12}$ of it — rates are fractions of the same job per day, which is why they may be added: together they do $\frac1{12}+\frac1{15} = \frac3{20}$ of the job daily (in units: 9 of 60 per day). Days needed are the reciprocal: $1 \div \frac3{20} = \frac{20}{3} = 6\frac23$ days. Cement: the combined time must be less than either alone-time (12, 15) and more than half the faster time (6, since B is slower than A so together is under double A's rate) — only (B) $6\frac23$ sits in that window and satisfies the rate equation.

</details>

**M21.** The speeds of A and B are in the ratio 5 : 4. Travelling the same distance, if A takes 2 hours, B takes:
(A) 1.6 hours  (B) 2 hours  (C) 2.5 hours  (D) 3.2 hours
<details>
<summary>Show solution</summary>

**Answer: (C) 2.5 hours**

Method 1 — For fixed distance, times are inverse to speeds: $t_B = 2 \times \frac{5}{4} = 2.5$ hours.

Method 2 — Unit distance: let the speeds be 5 and 4 units/hour. In 2 hours A covers $5\times2 = 10$ units — the distance. B needs $10/4 = 2.5$ hours for the same 10 units.

Method 3 — Distance equality: distance $=$ speed × time for both, so $5 \times 2 = 4 \times t_B$, giving $t_B = 10/4 = 2.5$ hours.

Method 4 — Option product-test: B is slower, so $t_B > 2$ — killing (A) and (B). Checking the survivors: $2.5 \times 4 = 10 = 5\times2$ ✓, while $3.2 \times 4 = 12.8 \neq 10$ ✗. Only (C) keeps the distance equal.

Method 5 — Logical fallback: the distance is the *same* for both, by statement. Distance is speed × time, so the two products must be equal — that is the definition being used, not a memorised rule. With speeds in ratio 5 : 4, equal products force the times into the *inverse* ratio 4 : 5 (faster → less time), and A's 2 hours is 2 parts of that ratio ($2 = 4\times\frac12$), so B's time is 5 parts $= 5\times\frac12 = 2.5$ hours. Cement: B at the slower speed must take *longer*, and $4 \times 2.5 = 10 = 5 \times 2$ — the same distance, as required.

</details>

**M22.** The LCM of 12, 18 and 20 is:
(A) 120  (B) 180  (C) 240  (D) 360
<details>
<summary>Show solution</summary>

**Answer: (B) 180**

Method 1 — $12 = 2^2 \cdot 3$, $18 = 2 \cdot 3^2$, $20 = 2^2 \cdot 5$; LCM $= 2^2 \cdot 3^2 \cdot 5 = 180$.

Method 2 — Vertical matching: line the prime factors up by prime — $12 = 2	imes2	imes3$, $18 = 2	imes3	imes3$, $20 = 2	imes2	imes5$ — and take the tallest column for each prime: two 2s, two 3s, one 5, giving $2^2 \times 3^2 \times 5 = 180$.

Method 3 — Common-division ladder: divide all three by 2, then by 2, then by 3, then by 3, then by 5 ($12,18,20 \to 6,9,10 \to 3,9,5 \to 1,3,5 \to 1,1,5 \to 1,1,1$); the LCM is the product of the divisors, $2\times2\times3\times3\times5 = 180$.

Method 4 — Elimination in two steps: an LCM must be a multiple of *each* number — 120 is not a multiple of 18 and 240 is not either, killing (A) and (C). Between 180 and 360, both are common multiples, but the *least* is asked — 180.

Method 5 — Logical fallback: "least common multiple" imposes two demands at once. It must be a multiple of 12, 18 and 20, so it must *contain* every prime factor each number needs — $2^2$ (from 12 and 20), $3^2$ (from 18), $5$ (from 20) — because divisibility by 18, for instance, is impossible without two 3s. And it must be the *smallest* number doing so, so it contains those highest powers and nothing extra: $2^2 \times 3^2 \times 5 = 180$. Cement: $180 = 12\times15 = 18\times10 = 20\times9$ — a genuine common multiple — and any common multiple must be a multiple of this one, so nothing smaller (120, 240 fail divisibility anyway) can work.

</details>

**M23.** Which of the following numbers is divisible by 11?
(A) 2814  (B) 2728  (C) 3642  (D) 4126
<details>
<summary>Show solution</summary>

**Answer: (B) 2728**

Method 1 — Alternating digit sum for 2728: $8 - 2 + 7 - 2 = 11$, divisible by 11 (2728 = 11 × 248). Others give 9, 1, 1 — not multiples of 11.

Method 2 — Two-bucket sums: from the right, add digits in odd places ($8+7=15$) and even places ($2+2=4$); the difference, $15-4 = 11$, is a multiple of 11, so 2728 is divisible by 11. For the others the bucket differences are 9, 1, 1.

Method 3 — The 99-split computation: $2728 = 27\times100 + 28 = 27\times99 + (27+28) = 27\times99 + 55$; both pieces are multiples of 11 (99 = 9×11, 55 = 5×11), so 2728 is. The same split on the other options leaves non-multiples.

Method 4 — Direct division check: $2728 / 11 = 248$ exactly. The others do not divide evenly: $2814/11 = 255.8\ldots$, $3642/11 = 331.09\ldots$, $4126/11 = 375.09\ldots$ — only (B) is a whole multiple.

Method 5 — Logical fallback: the rule works because of place value. Write a number by its digits times powers of 10; 100 is $99 + 1$ and 99 is a multiple of 11, 1000 is $990 + 10$ and 990 is a multiple of 11 — so each power of 10 is either $\equiv +1$ or $-1 \pmod{11}$, alternating. The number therefore behaves, modulo 11, exactly like its alternating digit sum: $8 - 2 + 7 - 2 = 11 \equiv 0$. Cement: the alternating sums of the other options (9, 1, 1) are not multiples of 11, so they cannot be divisible by 11 — and 2728 really is $11 \times 248$.

</details>

**M24.** The unit digit of $3^{2027}$ is:
(A) 1  (B) 3  (C) 7  (D) 9
<details>
<summary>Show solution</summary>

**Answer: (C) 7**

Method 1 — Unit digits of powers of 3 cycle 3, 9, 7, 1 (period 4); $2027 = 4 \times 506 + 3$, so the 3rd in the cycle: 7.

Method 2 — Remainder rule: divide the exponent by the cycle length 4 — $2027 \div 4$ leaves remainder 3, so take the 3rd unit digit of the cycle (3, 9, **7**, 1): 7. (Remainder 0 would mean the 4th.)

Method 3 — Build the cycle: $3^1 = 3$, $3^2 = 9$, $3^3 = 27 \to 7$, $3^4 = 81 \to 1$, $3^5 = 243 \to 3$ — the first digit has come back, so the cycle 3, 9, 7, 1 has closed with period 4 (tracked by multiplying unit digits only).

Method 4 — Power grouping: $3^4 = 81$ ends in 1, so $3^{2024} = (3^4)^{506}$ ends in 1 (powers of a number ending in 1 end in 1); then $3^{2027} = 3^{2024}\times3^3$ ends as $1\times7 = 7$, since $3^3 = 27$.

Method 5 — Logical fallback: the unit digit of any product depends only on the unit digits of the factors — the tens parts contribute multiples of 10, which vanish from the last digit. Multiplying 3 repeatedly therefore generates 3, 9, 7, 1 and then repeats, because $3\times1 = 3$ restarts the same sequence; the cycle length is 4. Locating 2027 in the cycle ($2027 = 4\times506 + 3$, third position) gives 7. Cement: $3^4$ ends in 1, so every 4 extra powers return to the same unit digit — $3^{2023}, 3^{2027}, 3^{2031}$ all end alike — and the third step of the cycle is 7, option (C).

</details>

**M25.** The average of 10 numbers is 18. If a number 30 is replaced by 12, the new average is:
(A) 16  (B) 16.2  (C) 17  (D) 18.2
<details>
<summary>Show solution</summary>

**Answer: (B) 16.2**

Method 1 — Sum $= 180$; new sum $= 180 - 30 + 12 = 162$; average $= 162/10 = 16.2$.

Method 2 — Correction per head: the replacement changes the total by $12 - 30 = -18$. Spread over the same 10 numbers, the average moves by $-18/10 = -1.8$: $18 - 1.8 = 16.2$ — no need to rebuild the whole sum.

Method 3 — Deviation balance: the removed 30 sat $+12$ above the old mean; the incoming 12 sits $-6$ below it. Net change to the total: $-12 - 6 = -18$, i.e. $-1.8$ per head, giving 16.2.

Method 4 — Option-total test: the new average × 10 must equal the new total 162. (A) $16\times10 = 160$, (C) $17\times10 = 170$, (D) $18.2\times10 = 182$ — only (B) $16.2\times10 = 162$ matches.

Method 5 — Logical fallback: an average is the total shared equally among the heads — it is the total divided by the count, by definition. Replacing one number leaves the count untouched at 10 and changes the total by exactly $12 - 30 = -18$, because nothing else in the sum moves. The shared average therefore falls by $-18$ spread over 10 heads, $-1.8$: $18 - 1.8 = 16.2$. Cement: the new total is $180 - 18 = 162$, and $162/10 = 16.2$ — option (B); 16 (A) would need a total drop of 20, not 18.

</details>

**M26.** $15 + 21 \div 3 \times 4 - 6$ equals:
(A) 33  (B) 35  (C) 37  (D) 39
<details>
<summary>Show solution</summary>

**Answer: (C) 37**

Method 1 — BODMAS: $21 \div 3 = 7$; $7 \times 4 = 28$; $15 + 28 - 6 = 37$.

Method 2 — Priority ladder: Bracket, then Of, then Division and Multiplication (same tier), then Addition and Subtraction. There are no brackets or "of", so ÷ and × go first, left to right: $21\div3\times4 = 7\times4 = 28$; then $15 + 28 - 6 = 37$.

Method 3 — Chunked term: treat $21 \div 3 \times 4$ as one block worth 28; the expression is $15 + 28 - 6 = 37$. Evaluating the block first is exactly what the priority rule demands.

Method 4 — Required-middle-term test: $15 - 6 = 9$, so the middle block must supply $37 - 9 = 28$ to reach (C). The other options would need the block to be 24, 26 or 30 — left-to-right ÷× gives 28, and only (C) 37 is consistent.

Method 5 — Logical fallback: BODMAS is not a calculation trick but an agreed shorthand — without a fixed priority the string "$15 + 21 \div 3 \times 4 - 6$" would be ambiguous, like reading a sentence with no punctuation. The convention (division/multiplication before addition/subtraction, left-to-right within a tier) makes $21\div3\times4$ a single term worth 28. Cement: strictly left-to-right ignoring priority would give $((15+21)\div3)\times4 - 6 = 42$ — not even among the options — while the conventional reading gives $15 + 28 - 6 = 37$, option (C).

</details>

**M27.** $\dfrac{3}{4}$ of 96 $+$ $\dfrac{5}{8}$ of 64 equals:
(A) 104  (B) 108  (C) 112  (D) 116
<details>
<summary>Show solution</summary>

**Answer: (C) 112**

Method 1 — $\frac{3}{4} \times 96 = 72$; $\frac{5}{8} \times 64 = 40$; $72 + 40 = 112$.

Method 2 — "Of" means ×: in BODMAS the word "of" is a multiplication with priority above division, so $\frac34$ of 96 is $\frac34 \times 96 = 72$ and $\frac58$ of 64 is $\frac58 \times 64 = 40$; total 112.

Method 3 — Parts of the whole: 96 in 4 equal parts is 24 per part, so 3 parts $= 72$; 64 in 8 equal parts is 8 per part, so 5 parts $= 40$; $72 + 40 = 112$.

Method 4 — Percent equivalents: $\frac34 = 75\%$, and $75\%$ of 96 $= 72$; $\frac58 = 62.5\%$, and $62.5\%$ of 64 $= 40$; total 112.

Method 5 — Logical fallback: "3/4 of 96" means "take the fraction 3/4 *of* the quantity 96" — a part of a whole, which is multiplication: one quarter of 96 is 24, and three quarters is $3 \times 24 = 72$. Likewise one eighth of 64 is 8, and five eighths is $5 \times 8 = 40$. Cement: both dividends divide exactly (96 by 4, 64 by 8) with nothing left over, and $72 + 40 = 112$ — the "of" reading and the parts reading agree, option (C).

</details>
