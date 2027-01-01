# Round 5 · Reasoning (R2 Coding-Decoding) — Sources

Everything referred to, accessed or consulted while preparing
`ROUND-05-REASONING-FIRST-MCQ.md`, so every technique in the paper can be
traced to a source. English renderings below are cleaned summaries of Hindi
lecture audio. The paper carries 13 questions: 8 authentic RRB NTPC UG 2025
(CEN 07/2025) previous-year questions, one per distinct template found in the
pool, plus 5 exam-style questions (Q9–Q13) for syllabus templates the UG pool
does not contain (see §6).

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
(no `%` inside dollar-delimited math; space before every opening `$`), and the
logical-fallback-as-final-method convention are carried over from Rounds 1–4.

## 2 Video lectures consulted (Hindi; cleaned English summaries)

**V1 — Bharat Sir, Careerwill Reasoning, "RRB Group D Coding Decoding 2026 |
Complete One Shot | PYQ + Tricks + Practice Set"**
(`lqkKOiv2zqQ`, transcript chunks 0, 2, 4 via youtubetotranscript.com).
Techniques heard: place-value arithmetic with wrap past Z (a letter value may
be read +26); growing and alternating shifts; a "same letters → rearrangement"
check before any arithmetic; opposite letter then a small shift; number coding
by adding ordinary place values, or by adding opposite place values;
letter–digit substitution solved by "letter in one word only → digit in that
code only"; statement coding by tracking which statements contain the asked
word (the common token of exactly those statements is the code); conditional
coding with a symbol table (heard, rejected in §5).
Used in the paper: the substitution/leftover-digit method (Q1–Q3), the
common-token method (Q4), the place-value and opposite-sum routes (Q5–Q8),
and the wrap-around note (Q9 fallback).

**V2 — RS Pailwar, KD Live, "Coding-Decoding Reasoning | Complete One Shot
2026"** (`1izNWkasRas`, chunks 0, 3, 5). Techniques heard: common-character
substitution solved **options-first** — check only the one letter you need
(example: in ROSE find R's digit, then discard every option not containing it;
never write the whole answer first); reverse-character shift ladders; opposite
letters whose positions always add to 27; number coding by opposite-place-value
sums; position-sum multiplied by the letter count (heard, rejected in §5);
digit-pair splitting of positions (heard, rejected in §5).
Used in the paper: the options-first elimination style (Q1 Method 3, Q2
Method 2, Q3 Method 3, Q4 Method 3, Q12 Method 2, Q13 Method 3), the
opposite-sum route (Q7, Q8), and the doubling/parity check (Q6 Method 2,
Q8 Method 2).

**V3 — Atal Sir, SSG Gurukul, "RRB NTPC Reasoning Classes 2025 | Coding
Decoding"** (`E6ZzqKO-JAg`, chunk 0; NTPC previous-year questions). Technique
heard: three-statement coding — locate the asked word's statement membership
and take the token common to exactly those code phrases. Used in the paper:
Q13 (exam-style extension of the pool's two-phrase form).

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
| Common letters ↔ common digits; leftover digit is the target's code | S3 (all 29 letter–digit items); V1 | Q1 M1, Q3 M1 |
| Unique digit in one code ↔ unique letter in that word (set difference) | V1 | Q1 M2, Q3 M2 |
| Mirror case: target letter in the first word only | S3 (4 pool instances) | Q2 M1–M2, fallback |
| Options-first elimination by membership (a digit/token occurring in both codes cannot belong to a letter occurring in only one word) | V2 chunk 0; W1 | Q1 M3, Q2 M2, Q3 M3, Q4 M3, Q12 M2, Q13 M3 |
| Common word ↔ common token (two phrases) | S3 (all 26 word–word items); V1; V3 | Q4 M1–M2, fallback |
| Tracking one word through three phrases | V1; V3 | Q13 (exam-style) |
| Position sum ± fixed constant (gap found from examples, verified on both) | S3 (Set 5 Q1); V1; W7 | Q5 |
| Position sum × 2, with even-code / halving options check | S3 (Set 9 Q22); V2 chunk 5 | Q6 |
| Reverse-position sum (27 − position) ± constant | S3 (Set 30 Q24); V2 chunk 5; W3 | Q7 |
| Reverse-position sum × 2 | S3 (Set 8 Q26); V2 chunk 5 | Q8 |
| Conversion identity: reverse sum = 27n − plain sum | arithmetic identity; W3 | Q7 M2 |
| Uniform letter shift with Z→A wrap | W1, W2 examples; V1 wrap arithmetic; W5 | Q9 (exam-style) |
| Growing shift (+1, +2, +3, +4) | W4 (BOOK → CQRO) | Q10 (exam-style) |
| Pure opposite letters (each pair sums to 27); two-row alphabet | V2 chunk 3; W3 (BEAT → YVZG); W6; W1 | Q11 (exam-style) |
| Reverse assembly: spell a new word from the letter–digit table built from two examples | V1, V2 build-up style | Q12 (exam-style) |
| EJOTY position anchors; reverse alphabet rows | W1 | Q5–Q8 fallbacks, Q11 M2 |
| Logical fallbacks (meaning-first restatement, last in every question) | bespoke; anchored in V1/V2 common-character idea and W7 sum-first order | all 13 questions |

Every options-first method genuinely starts from the options (membership test,
parity/halving test, or first/last-letter test) before computing the full
answer; no method that merely computes directly and then matches the keyed
option is labelled an options method (carried over from the Round 4 rule).

## 5 Considered and rejected

- **Conditional coding (symbol table + conditions)** — heard in V1 chunk 4.
  Bank-exam form; zero instances in the UG R2 pool. Rejected.
- **Mixed letter-and-number codes** (letters shift by one rule, trailing number
  by another; e.g. V1 chunk 2) — zero instances in the UG R2 pool. Rejected.
- **Rearrangement / reversal codes and sort-then-shift forms** (consonants
  unchanged, vowels advanced after alphabetical sorting) — heard in V1
  chunks 0 and 2; zero pool instances (every pool code replaces letters with
  digits/tokens or collapses the word to a number; none permutes the word's
  own letters). Rejected.
- **Opposite-letter-plus-constant-shift hybrid** — W5. Zero pool instances.
  Rejected.
- **Position sum adjusted by letter count** (sum + letters, sum × letters) —
  W8; V2 chunk 5. All 9 pool alphabet-sum items decode with a fixed constant
  or ×2 alone, so a letter-count term would be inventing a rule the exam does
  not use. Rejected.
- **Digit-pair splitting of positions** (15 read as 1, 5) — V2 chunk 5.
  One-shot only; zero pool instances. Rejected.
- **Symbol-coded relations** ("A + B means A is the son of B", etc.) — 30
  REASONING stems exist, but every one classifies R5 (blood relations), not
  R2. Excluded from this round and recorded here so the exclusion is auditable.
- **Verbal substitution** ("X is called Y") — V3. No R2-pool instance.
  Rejected.

## 6 Exam-style additions (Q9–Q13) and their evidence

The classified UG pool contains no letter-shift item at all (S4), yet the
syllabus names "Letter-shifting patterns" first (S1). Q9 (uniform shift), Q10
(growing shift) and Q11 (pure opposite letters) are therefore labelled
**Exam-style MCQ** in the paper, built on the standard templates taught for
this syllabus line (V1, V2 chunk 3, W1, W2, W4) at UG difficulty: four-letter
words, one rule, options that differ by a single letter. Q12 extends the
pool's dominant letter–digit template in the direction the chapter is
normally examined (encode a new word from letter codes established by two
examples). Q13 extends the pool's two-phrase word–word template to the
three-phrase statement form taught in V1 and V3. None of Q9–Q13 is presented
as a previous-year question.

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
- Paper: 13 questions = 8 authentic previous-year questions (flags empty) +
  5 exam-style; one question per distinct template, no template repeated with
  changed numbers; 46 methods (33 worked + 13 logical fallbacks, the fallback
  last in every question); method numbering contiguous in every question.
- Renderer: 0 `%` characters and 0 double-dollar in the paper; every opening `$` is
  preceded by a space (script-audited after writing); every authentic answer
  letter/value re-derived from its stem rule and matched to the keyed option.

## 8 Not consulted

No Notion page was used for this round (GitHub-only, per standing
instruction). No NotebookLM prompt file was created for Round 5 — the
deliverable is the two files asked for (this SOURCES.md and the MCQ paper);
a dual-source prompt mirroring Round 4's can be added on request.
