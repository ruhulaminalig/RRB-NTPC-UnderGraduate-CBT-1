# Round 5 · Reasoning (R2 Coding-Decoding) — Sources

Everything referred to, accessed or consulted while preparing
`ROUND-05-REASONING-FIRST-MCQ.md`, so every technique in the paper can be
traced to a source. Section 2 contains cleaned English transcripts of the
five video lectures analysed for this round (Hindi audio rendered into
English, teaching order preserved, chat and motivation compressed to notes).
The paper carries 13 questions: 8 authentic RRB NTPC UG 2025 (CEN 07/2025)
previous-year questions, one per distinct template found in the pool, plus 5
exam-style questions (Q9–Q13) for syllabus templates the UG pool does not
contain (see §6).

## 1 Repository sources

**S1 — `SYLLABUS.md` §5.1 (R2 Coding and Decoding).** The chapter is defined as
"Letter-shifting patterns; number and symbol coding; coded relations". This is
the syllabus evidence for including letter-shift templates in the paper even
though the classified pool contains none (§6).

**S2 — `PAPERS-ANALYSIS.md`.** Classified frequency of R2 is exactly 2 per set
(mean 2.00) across all 32 CEN 07/2025 sets — the paper teaches the family, the
exam draws 2 from it per set.

**S3 — `papers/2025-EN/_questions.jsonl` (3,200 records).** Running
`scripts/classify_questions.py` over the pool gives **R2 = 64 records, all with
empty flags** (exactly 2 per set). Subtype audit of the 64:

- **Letter–digit substitution — 29.** Two words coded as equal-length digit
  strings, order scrambled. Orientation counts (verified): target letter in the
  second word only, 24 items (23 four-letter words with 3 common letters, plus
  the five-letter PRIME/REMAP with 4 common letters); target letter in the
  first word only, 4 items. No anagrams, no repeated letters within words.
- **Word–word sentence coding — 26.** Two three-word phrases sharing exactly
  one word, coded as two-letter tokens in scrambled order; the asked word is
  always that shared word and the keyed answer is always the unique token
  common to both code phrases. 19 stems parse with uniform quote glyphs; 7
  carry mixed quote glyphs and were verified by manual reading (listed in §7).
- **Alphabet-sum numeric coding — 9.** All 9 decoded; every keyed option is
  reproduced by its rule: plain position-sum −8 (Set 5 Q1), +11 (Set 7 Q18),
  +2 (Set 21 Q8), ×2 (Set 9 Q22; Set 19 Q14); reverse-position sum (letter
  value = 27 − position) +14 (Set 14 Q22), −6 (Set 30 Q24), −5 on five letters
  (Set 8 Q14), ×2 (Set 8 Q26).

Paper picks (best instance per template): Set 1 Q2 (letter–digit, second-word
target — the seed), Set 22 Q20 (letter–digit, first-word target), Set 2 Q18
(letter–digit, five-letter), Set 2 Q3 (word–word), Set 5 Q1 (plain sum −8),
Set 9 Q22 (plain sum ×2), Set 30 Q24 (reverse sum −6), Set 8 Q26 (reverse sum
×2). Stems, options, keyed answers and shift dates are taken verbatim from
this file, and each keyed answer was re-derived from its rule before writing.

**S4 — `scripts/classify_questions.py`, plus pool regex searches.** Two audit
results shape the paper: (a) a search for explicit letter-shift stems
(`WORD is coded as WORD` in letters) over all 960 REASONING records returns
**0 hits** — the UG paper never asks a shift code, so Q9–Q11 are exam-style,
never labelled PYQ; (b) symbol-coded relation stems ("A + B means …") occur
30 times in REASONING but classify as **R5** (blood relations), so they are
outside R2 scope and excluded (see §5).

**S5 — Round 4 conventions (`ROUND-04-MATHS/`).** File format, exam+year
headings, folded solutions, genuinely-distinct-methods rule, renderer rules
(no `%` inside math delimiters; space before every opening delimiter), and the
logical-fallback-as-final-method convention are carried over from Rounds 1–4.

## 2 Video lectures — cleaned English transcripts

Access note: transcripts were read via youtubetotranscript.com chunk by chunk.
Chunk ranges actually accessed are stated per lecture; nothing beyond those
chunks is claimed. Worked examples are kept where the spoken code was clear;
where the auto-transcript garbled a code, the example is described by its
pattern rather than quoted.

### V1 — Bharat Sir, Careerwill Reasoning, "RRB Group D Coding Decoding 2026 | Complete One Shot | PYQ + Tricks + Practice Set" (`lqkKOiv2zqQ`, 17 Jul 2026; chunks 0–4 of 6 accessed)

Opening claim: four questions in the exam come from this chapter at this
level; do not study above this level in the remaining days.

Alphabet coding first (chunks 0–1). For each letter, measure how the code
letter was reached, using place values (A=1 … Z=26), including reading a
letter past Z as value +26 when a shift wraps (E read as the 31st letter;
O→D read as 15→30). Worked patterns: alternating −4, −7; −7, −5, +5, +7;
uniform −12; uniform +15; alternating +13, +10. He insists place values must
be memorised or the chapter cannot be done smoothly, and points to his
place-value video.

Rearrangement check before arithmetic (chunks 0–1). First check whether the
code uses the same letters as the word. If yes, it is a rearrangement: a
worked example copies the pattern "last letter first, then …" (answer option
C). The numbering method is taught: number the word's positions 1–6, note the
code reads them in the order 4, 2, 3, 1, 6, 5, then apply the same numbering
to the new word (answer option B).

If letters differ, it is a shift code; test three pairings in order (chunk 1):
(1) one-to-one (first with first, second with second …); (2) cross pairing
(first with last, last with first …) — worked with decreasing gaps 6, 5, 4, 3,
2, 1 and with growing gaps +6, +7, +8, +9, +10 (V read as 28 when the shift
wraps); (3) breaking pattern — split a six-letter word into two halves of
three, cross within each half, apply −2 to each letter. Pure opposite-letter
coding in one-to-one pairing is also worked, and opposite-minus-2 (replace by
the opposite letter, then step back 2) begins at the end of chunk 1 and
continues in chunk 2.

Sort-then-shift (chunk 2). One starred pattern: sort the word's letters
alphabetically (B, D, E, N, O, Y), leave consonants unchanged and advance
each vowel by 1 (E→F, O→P). A second worked pattern: sort alphabetically
first (C, H, I, K, T), then apply +3, −3, +3, −3, +3. His advice: when direct,
cross and breaking pairings all fail, sort the letters and look again.

Mixed letter-number coding (chunk 2). Letters and the trailing number carry
separate rules. Worked: KL91 → CD66 (letters −8 each; number −25: 91→66,
81→56, so 71→46). LK19 → GT… (letters −5, −4; he answers from the letters
alone once only one option starts correctly). MR8 → RU10 (letters +5, +3;
number check not needed). BTE 11 → DVG 120 (letters +2 each; number =
11² − 1 = 120, checked against 9² − 1 = 80, so 12² − 1 = 143).

Number coding recognition (chunks 2–3). If the word has more letters than the
code has digits, place values must be added (never the reverse). Try the plain
sum first; if that fails, try the sum of opposite place values; then look for
a constant addition or a multiplier. Worked: a four-letter word whose plain
sum is 42 and code is 126 → sum ×3 (verified on a second word, 51×3 = 153);
a word whose plain sum 39 is far from the code → opposite sum 69, code 76 =
opposite sum +7 (verified on the second word, 62 + 7 = 69); VERL-type word:
opposite sum 51, code 102 = opposite sum ×2 (verified on the second word). If
the code has at least as many digits as letters, do not add: write each
letter's place value and adjust per letter — worked forms are place value +2
for every letter (one source example contains an apparent typing error in the
digits, which the teacher himself flags), place value ×2 for every letter
(3→6, 8→16, 5→10, 18→36 …), and opposite place value with alternating +2/−2.

Letter–digit substitution (chunks 3–4). Equal letters = equal digits,
positions scrambled. To find one letter's digit, locate that letter: if it
occurs in only one of the two words, its digit is the digit occurring in that
word's code but in neither code position of the shared letters. Worked with a
letter occurring only in the second word (digits 4, 5, 1, 3 all belong to
shared letters, so the leftover digit of the second code is the answer) and
with W occurring only in the second word (its digit occurs only in the second
code). He stresses: find where the asked letter occurs before doing any work.

Conditional coding (chunk 4). A symbol/number table plus four conditions is
given with a pattern whose code is asked. Method: test each condition against
the pattern one by one; only conditions that actually hold apply (worked
twice: first-element-is-symbol fails, first-element-is-odd fails,
second-and-third-are-squares holds, so the second element takes the third
element's code — answer option C both times).

Statement coding (chunk 4). Three statements are given. Find which statements
contain the asked word; its code is the token common to exactly those code
phrases and absent elsewhere (worked: word in statements 1 and 2 but not 3 →
common token of phrases 1–2; word only in statement 3 → the token occurring
only in phrase 3). Closing lines promise PDFs and a practice set, then a
batch promotion.

### V2 — RS Pailwar, KD Live, "Coding-Decoding Reasoning | Complete One Shot 2026" (`1izNWkasRas`, 8 Aug 2026; chunks 0–6 all accessed)

Premise (chunk 0): the whole topic rests on about 20–25 root natures; solve
100 questions two or three times (about 300 total) and no coding question in
any exam will be missed; competition is only with the neighbour, so a rare
missed question is acceptable. Type taught first: common-character
substitution (letter→digit codes from two example words).

Options-first discipline (chunk 0). Never write the full answer first. Take
the one letter you need (R in ROSE), find its digit from the examples (R=2),
then discard every option not containing that digit; if two options survive,
compare them only at the position where they differ (last letter: E's digit
vs a repeated 2). Worked the same way: COVER/SPARK → PACK (P's digit 7, A's
digit U, C's digit H, eliminating option by option); LAWYER/TARGET → JOURNAL
(a consecutive GE pair KP eliminates one option; N occurs in neither example
so its digit must be new; a doubled letter needs a doubled digit; G already
has digit 2 in LAWYER so G cannot serve as N's digit). Chunk 1 opens with the
continuation: when the asked letter is absent from both examples, its digit
is a digit used by no known letter, and the answer is settled by checking the
options (MASTER/ERASE → SHUT worked this way).

Position-based questions (chunk 1). The word's own letters are only displaced:
full reversal (COMPLICATED-type); first three letters moved to the end with
the middle letter advanced +1; middle letter written first, then the two
halves reversed (a 12-letter example); word order inside a sentence permuted
(2-3-1-5-4) and the same permutation applied to a new sentence. In each case
he checks only the first letters of the options and stops as soon as one
option survives.

Forward-character ladders (chunks 1–2). CUSTOM → CHOICE with ladder
+1,+2,+3,+4,+5,+6: he checks only the opening letters of the options (C+1=D
eliminates one, H+2=J, O+3=R eliminates the rest) without writing the whole
code. A uniform +1 example is finished the same way (check IFB, then the
differing last letters WZ). A repeating +1,+2,+3 ladder is worked (MONKEY-type;
options narrowed by the first letter Q, then by the third letter). A repeating
+1,+2 ladder is worked (QUESTION-type: DC… checks, then the differing middle
letters). Reverse-character uniform −1 (LIGHT-type): D,U start eliminates all
but one option, so the work stops after two letters.

Chunks 2–3 also contain a long non-technical passage (all exam batches
effectively teach the same classes; the examiner tests thinking level and
speed). Technical resumption: BLIND-type −5 with wrap reading (B also read as
28; D as 30) presented as a near-miss between opposite and −5 readings; the
teacher notes the last letter breaks the −5 pattern (−6) and leaves it as a
likely schema issue in that practice question.

Opposite letters (chunk 3). HABIT → MOUTH-type worked by the sum-27 rule
(opposite of 13 is 14 = N, etc.), finished options-first by the start letter
and the one differing letter. A halves-reversed variant: opposite the last
three letters and write them first, reversed, then the first three. A
near-miss variant (TOYS-type): differences come out 11, 12, 12, 11 — neither
pure opposite nor uniform shift — and he shows the longer opposite-based
reading is equivalent but slower than reading the differences directly.

Chunk 4 continues the near-miss discussion, then works: opposite letters
written in reverse order, then +1 to each (two natural attempts fail first;
the reversed-opposite-plus-one reading solves it); pair-crossing with +1/+2
shifts in a five-letter word; halves-crossed with uniform +1 (he flags this
practice question as defective because no option matches the derived code).
Number coding opens at the end of chunk 4: CAT place sums to 24 and the code
is 42 — digits interchanged; TOUCH sums to 67 with code 72, which he reads as
+5 because the word has five letters (i.e. +1 per letter); ABOUT sums to 59
with code 62, which he tries to explain by the vowel count (3 vowels → +3)
and a second example by its vowel count — presented as experimentation, and
finished there by a unit-digit check.

Number coding continued (chunk 5). PUZZLE-type: plain sum 106 cannot halve
to the code; the sum of opposite place values (K=1, F=6, A=1, Z=26, A=1,
O=4, V=22) fits the code. SPORT-type: plain sum 88, code is five times the
sum (he reads the multiplier as the letter count); FOLLOW follows with ×6,
finished by checking the unit digit first (sum ends in 1, ×6 must end in 6,
all surviving options do, so he completes the sum). A digit-splitting item
(each place value above 9 written as its two digits added: 15→1+5) is worked
and finished by reading the first three cells of the options. YOUTUBE: plain
sum 109, code 218 = ×2; FOLLOW-type word: sum 83 ×2 = 166, option B. Advice
repeated: practise type-wise first (forward, reverse, opposite, cross), then
mixed; the exam gives at most two coding questions, usually one.

Chunk 6 is the farewell only (next class tomorrow at noon).

### V3 — Atal Sir, SSG Gurukul, "RRB NTPC Reasoning Classes 2025 | Coding Decoding | NTPC Reasoning Previous Year Questions" (`E6ZzqKO-JAg`, 20 Dec 2024; chunks 0–5 of 7 accessed; chunk 5 ends mid-solution)

The lecture is built from previous-year-style items plus extended live chat;
only the technique content is transcribed here.

Statement coding, three statements (chunk 0). Ram is boy / boy has car / car
is blue: "is" is common to statements 1 and 3 and its token is common to code
phrases 1 and 3; "boy" is common to 1 and 2 likewise; the asked word (Ram)
takes the leftover token (option C). A second item (C is fine / Sam is
healthy) isolates "is" = the token common to both phrases.

Verbal substitution ("X is called Y") (chunks 0–1). Subjects chain: Urdu,
Sanskrit, History, Physics, Economics are respectively called Physics,
History, Urdu, Economics, Sanskrit; Newton is studied in Physics, and Physics
is called Economics, so the answer is Economics. Analogy item: rafting is
done in water, so skiing is done on snow.

Digit-token statement coding (chunks 1–2). 257 = I like you; 746 = you are
good; 263 = I am good: "you" (statements 1–2) = 7, "good" (2–3) = 6, and the
asked R is the leftover of statement 2 = 4. 924 / 935 / 956 chain: a word
common to all three statements takes the digit common to all three codes
(tomato = 9), a word in two statements takes their common digit (love = 5),
and the asked word is the leftover of the third statement (mango = 6). A
horses-are-animals item is solved by the same common-token read.

Verbal substitution, sports (chunk 2). Hockey is called match, basketball
bat, badminton stool, cricket desk; the game played with a net between teams
is badminton, hence "stool". (A long anecdotal frame around this item in the
lecture is compressed away here.)

Four-statement coding (chunks 2–3). Food is hot / tea is ready / cold and
hot / I am ready → code for "tea is hot": hot → common token of statements 1
and 3; is → common token of statements 1 and 2; tea → leftover token of
statement 2. The live class initially picks a wrong option; the teacher
re-derives it by checking which option actually contains the three forced
tokens (din, de, mill in the spoken codes) — an options-verification episode.

Chained cancellation (chunk 3). Table is clean / clean and neat / neat girl
→ code for "and": clean is common to statements 1–2, neat to 2–3, so "and"
is the leftover token of statement 2. Verbal substitution, planets: Sun is
called Earth, Earth Mercury, Mercury Venus, Mars Sun, Venus Mars; Venus lies
between Mercury and Earth, and Venus is called Mars, so the answer is Mars.

More statement coding (chunks 4–5). Car have wheels / wheels are red /
shoes … / I have red car → "wheels car": wheels from the common token of
statements 1–2, car from the common token of statements 1–4. A four-statement
food item: food is common to statements 1 and 4, fixing its token, and any
word common to two statements fixes its token the same way. 834 / 456 / 852
(air and cool / air is fresh / cool is wet) → fresh: air = 4 and is = 5 from
the statement 1–2 overlap, fresh is the leftover of statement 2 = 6. 792 /
824 / 298 (this is done / that is remaining / remaining is done) → done = 9,
common to statements 1 and 3. You are John / who are you / let … / John is
good → "is": John and good are fixed by overlaps, but two tokens remain for
is, and the teacher states explicitly that the code cannot be fixed from the
statements alone — only the options can decide between the two leftovers
(set/get in the spoken item). Are you Sam / all hate you / all are fake →
hate: you (statements 1–2) and all (2–3) are fixed by overlaps, hate is the
leftover token of statement 2. A four-statement digit item (blue is black /
black is beautiful and fun / rose is black / rose black and white …
beautiful) → rose: is = 2 (three statements), black = 1 (all four), beautiful
resolved through the and/beautiful overlap, leaving rose = 8. Final begun
item (book is big / big is story / story is interesting): is = 4, story = 6
from overlaps; the chunk ends mid-solution before "interesting" is settled.

### V4 — Piyush Varshney, Reasoning By Piyush Varshney, "Coding Decoding One Shot 2026 | All Types Covered" (`jOtk7JzaM_g`, 2026; chunks 0, 2 and 4 of 29 sampled)

Sampling declaration: this lecture has 29 transcript chunks. Only its
letter-coding opening (chunks 0, 2, 4) was accessed and is transcribed here;
the number-coding, substitution and mixed sections advertised in the
introduction were not sampled, so no technique is cited from them.

Taxonomy and prerequisite (chunk 0). Three types exist: letter coding, number
coding, mixed coding; questions may appear directly or in analogy form
(HAND → IBOE is +1 on every letter; SILK follows). Special warning to
students who have not done the alphabetical-series chapter: without fluent
letter places and opposite places, this chapter will hurt; with them it is
painless. First hard example (KING → JQLN-type): converting to places gives
changes −1, +8, −2, +7 with no logical sequence — warning that forcing a
pattern from one example can produce an answer that is not even among the
options.

The three-pattern diagnosis (chunk 2). Convert letters to place values
underneath the word; a logical sequence appears fastest there. Test pairings
in a fixed order: forward (first with first, second with second …), then
reverse (first with last …), then cross (adjacent pairs swapped). Worked:
forward +2 uniform; forward −1 uniform with A−1 wrapping to Z (place 1−1=0
read as 26); a word whose forward changes (−9, +16 …) make no sequence, but
whose reverse pairing is uniformly −3 (wrap: 1−3 read through 26 as 24);
a cross-paired word with ladder +3, +3, +2, +2, +1, +1; forward alternating
+2, −3 (MOTHERS-type); forward alternating +3, −3 (PRAMOD-type, positions
given). Three questions are set together and the logical order must be found
in one of the three pairings.

Recap and analogy form (chunk 4). The three patterns are recapped; analogy-
form items are practised (PERSON-type; PHYSICS-type with HISTORY asked —
spoken codes partly garbled in auto-transcription, pattern clear). A reverse-
pattern item is worked (−2 on every letter reading the word backwards) and a
forward +3 item with wrap (25+3 = 28 read as the 2nd letter). An alternating
+2, −2 forward item follows, and a 2024 previous-year item with uniform +2
and Y+2 wrapping to A. Closing note of the sampled portion: coding logic also
appears in analogy and classification (odd-one-out) presentations, and every
such question needs place values.

### V5 — Abhinav Singh, Reasoning By ASR, "CODING DECODING Short Trick | SSC CGL, CHSL, GD, MTS, RAILWAY" (`sQ-gauYqXpo`, 5 Apr 2025; chunks 0–4 all accessed)

The class works 30 questions: 10 letter→letter, 10 letter→number, 10
statement coding, with a 15–20 second timer per question.

Letter→letter (chunks 0–1). Q1–2 are rearrangements: split the word into
two-letter pairs, cross inside each pair, then reorder the blocks
(RESTRICT-type); split into four-letter blocks and cross inside each block
(TOWEL…-type) — options eliminated by the first block. Q3: vowels advance +1,
consonants unchanged (CYLINDER: only I and E move; CERTAIN and QUEUEING
checked the same way, options eliminated letter by letter). Then uniform
shifts: −3 on every letter (CEKF → ZBHC; NCPF; JROG set with options
eliminated by the −3 letter), −7 on every letter twice (HINDER → ABGWXK;
POKER-type), −1 uniform (DELHI → NERVOUS with wrap). Alternating +1, −1
twice (TRAM → UQBL, PAST → QZTS, DEED; GRAPES → HQPO FR-type with LAYOUT set,
finished by the first two letters). Pure opposites once (DRONE → WILMV-type;
DONKEY set, finished immediately because D→W and O→L appear in every option).

Letter→number (chunks 1–3). PAINT-type: each letter's place value written
out (16, 1, 9, 14, 20) and concatenated in reverse order (2014916); the asked
word is crossed the same way (12, 9, 15, 16). Product coding: ACD = 12
because 1×3×4 = 12, BEA = 10 because 2×5×1 = 10, so ECG = 5×3×7 = 105.
Sum-plus-constant: PYR = 65 (20+25+18 = 63, +2) and GAP = 26 (7+1+16 = 24,
+2) fix the +2 on the second example before MOJ is computed (38+2 = 40).
Number-of-letters coding: TANK = 4, PIR = 3, so FRIGHT = 7. Place value +1
concatenated: ABCD → 2,3,4,5 and PALE → 2,13,6, so TOP begins 21 (T+1),
eliminating options by the first cell. Sum minus 1: POND = 48 (sum 49 − 1)
and HELLO = 39 (sum 40 − 1) fix the −1 before PINK = 49. Incremental sum:
ARUN = 54 is the plain place sum; VARUN keeps the ARUN part (54) and adds
V's place 22 → 76. Per-letter place values concatenated: MAT = 13,1,20;
FAN = 6,1,14; TANKS is settled by checking which options contain the cell
T = 20. Opposite-minus-ladder: BOSS-type code built from opposite place
values minus a growing 1, 2, 3, 4 (worked through chunk 3 from the right
edge for GAIN-type: opposite −1, −2, −3, −4; options eliminated cell by
cell from the last cell backward). Plain sum once more: TOIR = 62 (20+15+9+18),
HATE = 34 verifies (8+1+20+5), GAYL = 7+1+25+12 = 45.

Statement coding (chunks 3–4). The cancellation method is taught explicitly:
cancel a word common to two statements together with its common code; repeat;
whatever token remains in the target's statement is its code. Worked through:
water/is/bring chains isolating WELL; KNIFE isolated after cancelling the
second–third statement overlap; SHINY + FLOORS where two tokens remain for
SHINY (one spoken as a digit, one as letters) and the pair is settled only by
which completes an offered option alongside FLOORS' fixed token; SEA isolated
after cancelling good (statements 1–2) and pictures (1–3); TASTY after
cancelling icecream (1–2) and are (2–3); HEAVY + GOOD where HEAVY's token (8)
eliminates every option lacking it and GOOD's token settles the pair; EVEN set
but not finished in the sampled flow; DANGEROUS isolated by cancelling
they (2–3) and are (1–3), leaving its token; TALK common to statements 1–2
takes their common token directly. Q30 is left as homework; the class closes
with channel promotion.

## 3 Web pages consulted

**W1 — PracticeMock, "Coding-Decoding Questions for RRB NTPC"**
(`practicemock.com/blog/coding-decoding-questions-for-rrb-ntpc/`). EJOTY
anchors for positions (E=5, J=10, O=15, T=20, Y=25); write A–Z with N–Z
reversed beneath to read opposite pairs; check the first and last letter of
options before solving the whole word; sum and doubled-sum examples.
Used: position anchors in the Q5–Q8 fallbacks, the two-row opposite method
(Q11 Method 2), first/last-letter eliminations.

**W2 — Parikshala, "Coding-Decoding Questions for RRB NTPC"**
(`parikshala.in/exams/rrb-ntpc/reasoning/coding-decoding`). Diagnosis order: a
constant letter gap means a shift code, a symmetric gap suggests reversal, no
positional relation means substitution — match letters across examples; for
sentence codes, the repeated word's code is the token both code-phrases share.
Used: diagnosis framing in Q9/Q10 methods and the Q4 fallback.

**W3 — Taxmann, "Coding-Decoding – Letter Positions"**
(`taxmann.com/post/blog/coding-decoding-reasoning`). A letter's two positions
(left-count and right-count) always add to 27, as do opposite-letter pairs;
test the first letters, then verify the rule on the whole word before applying
it; opposite-letter worked example BEAT → YVZG. Used: Q11 Methods 1 and 3.

**W4 — DEV Community, "Coding-Decoding Questions: Patterns and Tricks"**
(`dev.to/abhishek_sahu_3a99d6ad0d8/coding-decoding-questions-patterns-and-tricks-1kno`).
Test order: length → reverse → constant shift → opposite letters → changing
shift; growing-shift worked example BOOK → CQRO (+1, +2, +3, +4). Used: the
Q10 template and the verify-on-every-letter caution in fallbacks.

**W5 — The Cavalier, "Coding and Decoding | AFCAT Reasoning"**
(`cavalier.in/afcat-study-material/reasoning-military-aptitude/coding-decoding/`).
Wrap-around rule (a forward shift past Z continues from A); alternating shifts;
opposite-plus-shift hybrid (heard, rejected in §5). Used: Q9 fallback.

**W6 — SATHEE–IITK, "Coding-Decoding — Theory & Concepts"**
(`sathee.iitk.ac.in/sathee-bank-exam/bank-exams/ibps-po/study-materials/memory-based-questions/coding-decoding/theory/`).
Opposite pairs sum to 27 (A↔Z … M↔N, the middle pair). Used: Q11 only.

**W7 — ExamSaathi, "Coding and decoding: letter positions, shifts and reversals"**
(`examsaathi.co.in/learn/coding-decoding`). For a number code, try the sum of
positions before anything else; wrap arithmetic past 26. Used: method order in
Q5 and Q6, and the Q9 fallback.

**W8 — CompeteBits, "Coding & Decoding"** (`competebits.com/gk/reasoning/coding-decoding`).
Position-sum-plus-letter-count adjustment example (GAME 26 → 30). Heard and
rejected: no pool item uses a letter-count adjustment (§5).

**W9 — KalviGavani, "Coding and Decoding — Shortcuts, Tricks, and Solved
Examples"** (`kalvigavani.in/aptitude/coding-and-decoding`). Shift-first check,
opposite-pair list, reverse-order check. Used: the general test order echoed
in the fallbacks.

## 4 Technique → question mapping

| Technique | Source | Questions |
|---|---|---|
| Common letters ↔ common digits; leftover digit is the target's code | S3 (all 29 letter–digit items); V1 chunks 3–4 | Q1 M1, Q3 M1 |
| Unique digit in one code ↔ unique letter in that word (set difference) | V1 chunks 3–4 | Q1 M2, Q3 M2 |
| Shared-block strip with cross-check (remove the trio of digits serving the shared letters; verify on the other word's unique digit) | V1 chunks 3–4, tailored to SAFE/FACE | Q2 M2 |
| Options-first elimination by membership (a digit/token occurring in both codes cannot belong to a letter occurring in only one word) | V2 chunks 0–1; W1 | Q1 M3, Q2 M3, Q3 M3, Q4 M3, Q12 M2, Q13 M3 |
| Mirror case: target letter in the first word only | S3 (4 pool instances) | Q2 M1–M3, fallback |
| Common word ↔ common token (two phrases) | S3 (all 26 word–word items); V1 chunk 4; V3 chunks 0–5 | Q4 M1–M2, fallback |
| Tracking one word through three phrases, incl. cancellation of overlaps | V1 chunk 4; V3 chunks 0–5; V5 chunks 3–4 | Q13 (exam-style) |
| Position sum ± fixed constant (gap found from examples, verified on both) | S3 (Set 5 Q1); V1 chunks 2–3; V5 chunk 2 (PYR/GAP, POND/HELLO verifications); W7 | Q5 M1 |
| Position sum × 2, with halving/even-code options check | S3 (Set 9 Q22); V2 chunk 5 | Q6 M2 |
| Options add-back check (restore the constant gap to each option and compare the implied plain sum with the target word's sum) | options-first discipline: V2 chunk 5; verify-the-gap discipline: V5 chunk 2 (PYR/GAP) | Q5 M3 |
| Anchor-difference check (order the reverse sums; target code = example code ± the sums' difference) | bespoke working for JCPV/HTOB; second-example verification spirit: V5 chunk 2 | Q7 M3 |
| Complement conversion through ordinary positions (reverse sum = 108 − plain sum for four letters) | arithmetic identity from W3 (each opposite pair sums to 27) | Q8 M3 |
| Reverse-position sum (27 − position) ± constant | S3 (Set 30 Q24); V1 chunk 3; V2 chunk 5; W3 | Q7 M1 |
| Reverse-position sum × 2 | S3 (Set 8 Q26); V1 chunk 3; V2 chunk 5 | Q8 M1–M2 |
| Conversion identity: reverse sum = 27n − plain sum | arithmetic identity; W3 | Q7 M2 |
| Uniform letter shift with Z→A wrap; forward-pairing diagnosis (convert to places, test forward first) | W1, W2 examples; V1 chunk 0; V4 chunks 0, 2, 4 (forward/reverse/cross test order); W5 | Q9 (exam-style) |
| Growing shift (+1, +2, +3, +4) | W4 (BOOK → CQRO); V2 chunk 1 (CUSTOM ladder, options-first finish) | Q10 (exam-style) |
| Pure opposite letters (each pair sums to 27); two-row alphabet | V2 chunk 3; V5 chunk 1 (DRONE-type); W3 (BEAT → YVZG); W6; W1 rows | Q11 (exam-style) |
| Reverse assembly: spell a new word from the letter–digit table built from two examples | V1, V2 build-up style | Q12 (exam-style) |
| EJOTY position anchors; reverse alphabet rows | W1; V4 chunk 0 (places prerequisite) | Q5–Q8 fallbacks, Q11 M2 |
| Logical fallbacks (meaning-first restatement, last in every question) | bespoke; anchored in V1/V2 common-character idea and W7 sum-first order | all 13 questions |

Every options-first method genuinely starts from the options (membership test,
parity/halving test, unit-digit test, or first/last-letter test) before
computing the full answer; no method that merely computes directly and then
matches the keyed option is labelled an options method (carried over from the
Round 4 rule).

## 5 Considered and rejected

Previously rejected techniques remain rejected for the reasons recorded in
the first version of this file (conditional/table coding, mixed
letter-and-number codes, sort-then-shift forms, opposite-plus-shift hybrids,
digit-pair splitting of positions, symbol-coded relations classified R5,
verbal substitution). The fuller transcript analysis adds the following
heard-and-not-added items, each with its reason:

- **Alternating and repeating shift ladders as separate questions** — heard in
  V1 chunk 0 (−4, −7), V2 chunks 1–2 (+1+2+3 repeating, +1+2 repeating), V4
  chunk 2 (+2, −3 alternating), V5 chunk 1 (+1, −1). Not added: the solution
  template is identical to Q10's (write the gap under each letter, spot the
  pattern, extend it), so a separate question would duplicate a template with
  different numbers, which the de-duplication rule forbids. The technique is
  already exercised inside Q10.
- **Vowel-advance/consonant-unchanged shift** — V1 chunk 2 (sorted example),
  V5 chunk 0 (CYLINDER-type). A per-letter change rule with two sub-rules:
  same template as Q9, and no UG-pool instance. Not added.
- **Rearrangements** — pure permutation with position numbering, pair/block
  crossing, halves swapped, sentence word-order permutation (V1 chunks 0–2;
  V2 chunk 1; V5 chunk 0; V4 chunk 2 cross pairing). Zero instances in the UG
  pool audit: all 64 R2 codes replace letters with digits/tokens or collapse
  the word to a number; none permutes the word's own letters. Not added.
- **Opposite letters with halves reversed, and opposite-minus/plus-ladder
  hybrids** — V1 chunks 1–2; V2 chunks 3–4; V5 chunks 2–3. No pool instance.
  Not added.
- **Product-of-positions coding** — V5 chunk 2 (ACD = 1×3×4 = 12). All 9 pool
  alphabet-sum items decode as sums or doubled sums only. Not added.
- **Per-letter place-value concatenation** (including reversed order, ×2 or
  +2 per letter) — V5 chunk 2 (FAINT-type), V1 chunk 3. Pool letter–digit
  codes are arbitrary substitution digits (the digit 0 occurs, e.g. Set 10 Q6
  FILM = 6043, which no place value can produce; code length always equals
  word length with scrambled single digits). Not added.
- **Digit-reversed sum and letter-count/vowel-count adjustments** — V2
  chunk 4 (CAT 24→42; TOUCH and ABOUT explorations), W8. Now heard in two
  lectures, but every one of the 9 pool items still decodes with a fixed
  constant or ×2 alone, so the pool evidence remains zero. Not added.
- **Number-of-letters as the whole code** — V5 chunk 2 (TANK = 4). No pool
  instance. Not added.
- **Incremental common-part sum shortcut** — V5 chunk 2 (ARUN → VARUN: keep
  54, add V's place). Heard, but not applied: none of the paper's
  alphabet-sum targets (FXAJ, GMVC, HTOB, GXRB) shares enough letters with
  its examples for the shortcut to differ from direct summation; adding it
  would be template-fitting. Recorded here so the decision is auditable.
- **Analogy/classification presentation forms** — V4 chunks 0, 4. Presentation
  only; the underlying templates are judged on pool evidence as elsewhere.
  Noted, no separate items.

## 6 Exam-style additions (Q9–Q13) and their evidence

The classified UG pool contains no letter-shift item at all (S4), yet the
syllabus names "Letter-shifting patterns" first (S1). Q9 (uniform shift), Q10
(growing shift) and Q11 (pure opposite letters) are therefore labelled
**Exam-style MCQ** in the paper, built on the standard templates taught for
this syllabus line (V1, V2 chunk 3, V4, V5 chunk 1, W1, W2, W4) at UG
difficulty: four-letter words, one rule, options that differ by a single
letter. Q12 extends the pool's dominant letter–digit template in the
direction the chapter is normally examined (encode a new word from letter
codes established by two examples). Q13 extends the pool's two-phrase
word–word template to the three-phrase statement form taught in V1, V3 and
V5. The alternating-ladder variant was deliberately not added as a sixth
exam-style question because its solution template duplicates Q10 (§5). None
of Q9–Q13 is presented as a previous-year question.

## 7 Audit trail

- Pool: `classify()` over 3,200 records → REASONING R2 = 64, all flags empty,
  exactly 2 per set over 32 sets.
- Subtypes: letter–digit 29; word–word 26; alphabet-sum 9 (sums to 64).
- Letter–digit orientations: target in second word only 24 (23 with 3 common
  letters + PRIME/REMAP with 4); target in first word only 4.
- Word–word: all 26 verified — exactly one word common to both phrases, the
  asked word is that word, and the keyed answer is the unique common code
  token. The 7 mixed-quote stems, read manually: Set 4 Q14 (zebra = de),
  Set 12 Q13 (steak = kc), Set 17 Q21 (food = rn), Set 26 Q2 (care = zh),
  Set 28 Q6 (calms = ot), Set 29 Q10 (salad = oh), Set 32 Q4 (zip = tc).
- Alphabet-sum: all 9 decoded from their rules and matched to keyed options
  (rule list in S3).
- Regex searches over all 960 REASONING records: explicit letter-shift stems
  0 hits; symbol-relation stems 30 hits, all classified R5.
- Lectures accessed this round: V1 chunks 0–4 (of 6), V2 chunks 0–6 (of 7),
  V3 chunks 0–5 (of 7), V4 chunks 0, 2, 4 sampled (of 29), V5 chunks 0–4
  (of 5). English transcripts of all accessed material are in §2.
- Paper: 13 questions = 8 authentic previous-year questions (flags empty) +
  5 exam-style; one question per distinct template, no template repeated with
  changed numbers; 50 methods (37 worked + 13 logical fallbacks, the fallback
  last in every question); method numbering contiguous in every question.
  Methods added in the transcript pass were then rewritten question-tailored
  in this pass: Q2 Method 2 (shared-block strip with cross-check), Q5
  Method 3 (options add-back), Q7 Method 3 (anchor-difference with ordering
  elimination), Q8 Method 3 (complement conversion). Their first versions
  shared one unit-digit template across Q5/Q7/Q8 and copied Q1's digit-set
  wording into Q2; templated methods are not audited per question, so all
  four were replaced with workings derived from each question's own numbers.
  No question added or
  removed: every candidate new template from the fuller transcripts either
  duplicates an existing paper template or has zero UG-pool evidence (§5).
- Q7 Method 1 opens with the decision cue in-line (plain-sum gaps disagree
  between the two examples — 0 vs 6 — so count from the Z end), added on
  user request. There is deliberately no separate hint line: in the exam
  hall the solver commits to one method, so the cue must live inside the
  method actually used. The cue does not name the −6 adjustment.
- Renderer: 0 `%` characters and 0 double-dollar sequences in the paper;
  every opening math delimiter is preceded by a space (script-audited after
  writing); every authentic answer letter/value re-derived from its stem rule
  and matched to the keyed option.

## 8 Not consulted

No Notion page was used for this round (GitHub-only, per standing
instruction). No NotebookLM prompt file was created for Round 5 — the
deliverable is the two files asked for (this SOURCES.md and the MCQ paper);
a dual-source prompt mirroring Round 4's can be added on request.
