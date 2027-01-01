# Round 6 · General Awareness (G1 Current Events) — Sources

Everything referred to, accessed or consulted while preparing
`ROUND-06-GK-FIRST-MCQ.md`, so every fact in the paper can be
traced to a source. The paper carries 25 questions: 9 authentic RRB NTPC UG
2025 (CEN 07/2025) previous-year questions (8 seed questions, one per distinct
template, plus 1 retained second-tranche variant in Q22), plus 16 exam-style
questions on September–December 2026 current affairs for the 8 January 2027
examination window (see §1 and §4). The second tranche was built to the same
rigour as the seed: verbatim PYQ stems and options, official-source
verification, exam-only folded answers and a captioned photograph in every
solution. A January 2027 recency pass then freshened five second-tranche
items to their 2026 editions (Q16, Q17, Q20, Q21, Q24): July–November 2025
facts whose 2026 edition is the examinable one were demoted to trap options
or dropped, per the rule that old current affairs less likely to be asked
are not written (§6).

## 1 Repository sources

**S1 — `SYLLABUS.md` §6.1 (G1 Current Events of National and International
Importance).** Indicative 8–13 questions per paper; coverage is the preceding
12 months with the most recent 6 months at the highest priority. The listed
sub-topics define the paper's coverage: national and international
appointments; awards and honours; sports — hosts, winners and records;
flagship government programmes (scheme, ministry, objective and beneficiaries);
summits, reports and indices; defence exercises and equipment; space missions
and tests; economy-linked current affairs including monetary policy; and
important government and public-sector appointments and organisations. For the
8 January 2027 examination the highest-priority window is therefore
mid-2026 to December 2026, which is why the 7 exam-style questions are all
October–December 2026 facts while the 8 authentic questions evidence the templates at
Undergraduate level.

**S2 — `NINE-DAY-SCHEDULE.md` §6 (programme table, 30 December 2026 row) and
§1 (ladder rule).** Each subject advances independently through its ladder
(General Awareness G1–G9). Round 3 completed the G2 Polity clusters; the
schedule's next General Awareness seed is "G1 Current affairs — October 2026".
Round 6 therefore takes G1, with October 2026 as the current-affairs core, in
the same rotation order as Rounds 4 (Maths M2) and 5 (Reasoning R2).

**S3 — `PAPERS-ANALYSIS.md`.** Classified G1 frequency in the CEN 07/2025
papers: mean 7.31 per set, range 5–10, and a declared floor because many
unclassified fact stems are also current events. Set 1's hand count lists 8
Classified-G1 questions (§3.3 of that document). The paper teaches the whole
family; the examination draws roughly eight to thirteen from it per set.

**S4 — `papers/2025-EN/_questions.jsonl` (3,200 records; GA subset 1,280).**
Running `scripts/classify_questions.py` over the GA subset gives: unclassified
370, G1 234, G2 169, G4 148, G5 99, G6 88, G7 63, G3 57, G9 45, G8 7. All 234
G1-classified records carry empty flags. Subtype audit of the 234 by stem
shape: other/report-like facts dominate, with summit/host 30, report/index 27,
launch 22, sports 14, award 12, space 8, defence exercise 6, appointment 5,
first 2, obituary 1, association 1. Year mentions inside G1 stems: 209 stems
name 2025, 5 name 2026 — the May–June 2026 papers asked chiefly about 2025
events, confirming the roughly preceding-twelve-months window.

Template evidence counts used to admit exam-style questions (stem regex over
all 1,280 GA records):

- **Nobel — 3.** Literature winner's country (Set 4 Q24, 2025), Literature
  winner (Set 7 Q28, 2024) and Chemistry field (Set 20 Q9, 2025). The pool
  asks Nobel by category, person, country and field; a 2026 Peace-laureate
  person question (Q2) is the same family at the same level.
- **Abel Prize — 1** (Set 1 Q14, 2025). Sole instance, chosen as Q1 and seed.
- **Reserve Bank / MPC — 9.** Deputy Governor appointment (Set 6 Q9), MPC cut
  by 25 basis points in April 2025 (Set 14 Q2), MPC hold at 5.50% with neutral
  stance in October 2025 (Set 14 Q25), plus the Governor appointment of
  December 2024 (Set 19 Q40). Appointment (Q5) and rate-plus-stance decision
  (Q6) are separate pool templates.
- **Grand Prix — 1** (Set 7 Q15, October 2025, Verstappen–Red Bull). The 2026
  edition question (Q9) is the fresher instance of the same template; only
  one is carried (see §5).
- **Summit city — multiple.** BRICS city (Set 2 Q26), BIMSTEC Youth Summit
  venue (Set 2 Q27), UN Commission on the Status of Women venue (Set 1 Q21).
  The 2026 Annual Meetings host-city question (Q7) is the current instance;
  the 2026 BRICS instance (18th summit, New Delhi) joins it as the
  second-tranche variant Q16, with Rio de Janeiro 2025 retained only as
  that question's trap option (see §5).
- **Treaty partner — Kensington asked twice** (Set 3 Q14 and Set 16 Q18, the
  same fact in reverse wording). Single best instance carried as Q8.
- **Exercise — 9 hits**, including lead service (Set 6 Q14), ship in SLINEX-25
  (Set 18 Q30), ship in Malabar (Set 22 Q22) and partner countries in CYCLONE
  (Set 24 Q1). Lead-service form carried as Q11.
- **Launch vehicle — 2 distinct asks:** vehicle for Chandrayaan-5 (Set 1 Q26,
  carried as Q12) and vehicle that launched CMS-03 (Set 11 Q22; the November
  2025 flight was dropped in the January 2027 recency pass in favour of the
  September 2026 EOS-05 launch, carried as Q21 — a completed-launch vehicle
  ask, distinct from Q12's future joint mission). A completed-launch payload question (Q13,
  NVS-03) asks the reverse pairing — satellite carried by a named vehicle on
  a named date — and is a distinct template.
- **Obituary — 1** in the classified G1 pool (Set 6 Q33, V. S. Achuthanandan's
  party). The person-plus-association form is pool-evidenced and carried,
  with an October 2026 fact, as Q15.
- **Scheme under a ministry — multiple**, including Q14's own PMJVK item
  (Set 1 Q20). Carried verbatim as the flagship-programme instance.

Paper picks (best instance per template): Set 1 Q14 (Abel laureate — seed),
Set 1 Q3 (SDG NIF statistic), Set 6 Q9 (RBI Deputy Governor), Set 3 Q14
(Kensington partner), Set 7 Q21 (Calcutta Cup pairing), Set 6 Q14 (Trishul
lead service), Set 1 Q26 (Chandrayaan-5 vehicle), Set 1 Q20 (PMJVK scheme).
Stems, options, keyed answers (answers C, D, C, A, C, A, D, C) and shift
dates are taken verbatim from this file; each keyed answer was re-derived
against the official source listed in §3 before writing.

Second-tranche picks (Q16–Q25, same rigour; recency-passed January 2027):
Set 9 Q33 (Ajay Seth's body, IRDAI) verbatim as the one retained PYQ variant
— its fact is an incumbency, still current — plus nine exam-style questions
on September–November 2026 announcements: Q16 18th BRICS Summit city (New
Delhi; the July 2025 Rio edition is its trap), Q17 Nobel Chemistry 2026
field (Kagan, Soai), Q20 INDRA 2026 host coast (Vladivostok; Chennai 2025
demoted to trap), Q21 EOS-05 vehicle (GSLV; CMS-03, November 2025, dropped
as the older completed launch), Q24 ICC Chairman's second term (Jay Shah;
the July 2025 Achuthanandan obituary dropped as aged out). Templates are
pool-evidenced families: summit host city, Nobel field by names, exercise
coast, completed-launch vehicle, sports-body appointment, plus the original
four (Q18 Booker, Q19 Ballon d'Or, Q23 Chief of the Air Staff, Q25 Asian
Games tally).

**S5 — `scripts/classify_questions.py`, plus pool regex searches.** The
classifier's G1 rules are keyword-based (year mentions, "awarded", "summit",
"appointed as", "launch", "index"-family terms), so subtype membership above
was audited by reading stems rather than trusting the class label alone. 370
GA records remain unclassified; many are current-events fact stems without
G1 keywords, which is why the paper does not claim the classifier's 234 is
the complete current-events population of the pool.

**S6 — Round 3 PYQ-bank form (`ROUND-03-GK/` Appendix), adapted for GK.**
File format, exam-and-year PYQ headings, folded answers and one question per
distinct template are retained. The numbered multi-method format of Rounds
4–5 is deliberately **not** carried into this recall paper, and neither is
any labelled sub-structure: each folded answer follows the Round 3
previous-year bank — the answer, then one or two sentences stating only what
the examination tests (the pairing asked for, with a wrong option's own
year, category, launch or function in a closing clause where that is the
trap). Untested specificity is excluded by design: venue names, programme
dates beyond those the stem itself gives, margins, vote splits and
biographical detail do not appear (see §6 audit).

## 2 Video lecture — cleaned English transcript summary

Access note: the lecture was read via youtubetotranscript.com. Chunks 0, 1
and 2 of 35 declared chunks were accessed (chunk 2 succeeded on retry in
the January 2027 trim pass after two HTTP 500 failures in December); no
later chunk is claimed. The lecture is delivered mainly in Malayalam with English
proper nouns and question stems; the summary below is in English, teaching
order preserved. No fact in the paper rests on this lecture alone — every
paper fact is independently verified in §3 — the lecture contributes only
presentation principles, which are mapped per question in §4.

### V1 — Teammates Academy, "RRB NTPC 2026 | Current Affairs One Shot Revision | Complete Current Affairs Preparation" (`RzcOZezbmhg`, 24 December 2026; chunks 0–2 of 35 accessed)

Format (chunk 0). A rapid-fire revision marathon: the teacher states that a
previous five-hour CGL marathon and this NTPC session together cover roughly
500 questions, that questions already covered in the earlier session are not
repeated here, and that the class is revision by attempting, not detailed
teaching — learners answer in the comments before the confirmation. The
first worked item is an obituary-association question: Padma Shri recipient
Suryamukhi Devi, described as a Manipuri classical dancer and Padma Shri
awardee of 2025, "recently passed away — associated with which field?", with
the explicit instruction to learn the most recent honour alongside a recent
obituary.

Indices change by year (chunk 1). On the Hurun Global Unicorn Index the
teacher works India 2025 (3rd, 64 unicorns; USA 1st with about 758, China
2nd with about 345) against India 2026 (4th, 61 unicorns), warning in terms
that the 2025 and 2026 figures differ slightly and must not be swapped. The
same chunk works an obituary item on Ramdardarsh Mishra (died November 2025),
answered as literature — poet and writer from Uttar Pradesh — with his
honours ladder stated in order: Padma Shri 2025, Saraswati Samman 2021,
Sahitya Akademi Award 2015. It then opens a Pro Kabaddi League Season 12
winner item.

Chunk 2 (accessed on retry). Four more worked items in the same rapid
form: Pro Kabaddi League Season 12 (champion Dabang Delhi, runner-up
Puneri Paltan — winner plus runner-up retained); World Para Athletics
Championships 2025 (India 10th with 22 medals — 6 gold, 9 silver, 7
bronze — behind Brazil's 44 in first place: rank, total and topper
retained together); UNESCO Director-General appointment (Khalid El-Enany
of Egypt, first Arab holder, succeeding Audrey Azoulay: appointee, country
and predecessor retained); and the Sastra Ramanujan Prize taught as a
year pair — 2025 Alexander Smith, 2026 Sara Peluso — with an explicit
warning to learn both years of such awards rather than one. A World Space
Week item follows.

Principles taken into the paper: (a) attempt first, confirm second — the
paper's folded solutions preserve that order; (b) year-lock every index,
rank and award figure, because the same name's next edition changes the
number — built into Q1/Q2 (laureate years), Q3/Q4 (report year, rank and
score), Q6 (meeting month), Q9 (race year) and Q13 (launch year);
(c) retain only the tested companions of a fact — runner-up with the
winner, topper and total with the rank, predecessor with the appointee,
signature works with the obituary; (d) everything else the teachers
mention (exact dates, venues, tallies beyond the tested figure, medal
breakdowns) is dropped. The paper's limit per question is therefore:

| Q | Only this much is retained |
|---|---|
| Q1 | Abel 2025 → Kashiwara; the three distractors are 2021/2023/2019 laureates |
| Q2 | Peace 2026 → Pillay; Machado is Peace 2025, Carson/Halzen are 2026 other-field laureates |
| Q3 | 22% (2016) → 64.3% (2025), social protection coverage |
| Q4 | 100th of 122, score 24.1, serious; 106th/25.5 is Pakistan |
| Q5 | Gupta → RBI Deputy Governor, April 2025 |
| Q6 | December 2026: +50 basis points to 6.00%, tightening retained; Oct 2026/Oct 2025 own the traps |
| Q7 | Annual Meetings 2026 → Bangkok; 2025 was Washington DC |
| Q8 | Kensington Treaty → UK–Germany; France was the same-month separate headline |
| Q9 | Antonelli–Mercedes, October 2026; Verstappen–Red Bull won 2025 |
| Q10 | England–Scotland → Calcutta Cup; Millennium Trophy is England–Ireland |
| Q11 | Trishul → led by the Indian Navy; Coast Guard participated only |
| Q12 | Chandrayaan-5 → Japanese H3-24L; ISRO lander, JAXA rover and launcher |
| Q13 | GSLV-F18 → NVS-03 (NavIC); the other payloads flew earlier on other vehicles |
| Q14 | Heritage-language centres → PMJVK; the other three schemes have other functions |
| Q15 | Patekar → Hindi and Marathi cinema (Parinda, Krantiveer, Natsamrat) |
| Q16 | 18th BRICS Summit (September 2026) → New Delhi; Rio 2025 is the trap |
| Q17 | Kagan, Soai → Chemistry 2026 |
| Q18 | Booker 2026 → Harrison, The End of Everything |
| Q19 | Ballon d'Or 2026 → Kane (men), Putellas (women) |
| Q20 | INDRA 2026 → off Vladivostok; Chennai 2025 is the trap |
| Q21 | EOS-05 → GSLV, September 2026 |
| Q22 | Seth → IRDAI Chairperson, September 2025 |
| Q23 | Dixit → Chief of the Air Staff, October 2026, succeeding A.P. Singh |
| Q24 | Shah → ICC Chairman, second term, November 2026 |
| Q25 | Asian Games 2026 → India 85 medals, 21 gold, at Aichi-Nagoya |

Two further lectures found in search could not be transcribed and nothing
is cited from either: "RRB NTPC 2026 | Complete Current Affairs One Shot"
(`9L4e2jx_kqs`, 20 February 2026; two transcript fetches returned HTTP 500,
and its coverage predates the window in any case) and Desire to Learn's
"RRB NTPC 2026 | TOP 500 Current Affairs | Topic Wise ONE SHOT"
(`3WZq8EuO_5M`, 19 December 2026; transcript fetch returned HTTP 500).
The RBI's own October 2026 policy broadcast (`4QDxOfuX-oo`) was located
but not transcribed; Q6 rests on the RBI press releases in §3 instead.
The transcript-accessible teaching actually analysed for this round is
therefore Teammates Academy alone, and the "limited knowledge" table
above is its retained-content discipline applied per question.

## 3 Web and official sources

Official sources were preferred; newspapers are used only where they report
an official announcement verbatim. URLs are given as accessed.

**Awards (Q1, Q2).**

- Abel Prize (official): Masaki Kashiwara awarded the Abel Prize 2025 by the
  Norwegian Academy of Science and Letters, ceremony in Oslo on 20 May 2025,
  citation for algebraic analysis, D-modules and crystal bases —
  https://abelprize.no/article/2025/japanese-mathematician-masaki-kashiwara-awarded-abel-prize-2025
- Abel laureate years for the distractors in Q1's answer sentence: Wigderson shared
  2021 (with Lovasz), Caffarelli 2023, Uhlenbeck 2019 as first woman laureate —
  https://en.wikipedia.org/wiki/Abel_Prize
  and the Norwegian Government's laureate list —
  https://www.regjeringen.no/en/topics/research/artikler/science-prizes/the-abel-prize/id2412117/
- Nobel Prize in Literature 2025 (official facts page, used for the
  year-swap structure of Q2): Laszlo Krasznahorkai, "compelling and
  visionary oeuvre", born in Gyula, Hungary —
  https://www.nobelprize.org/prizes/literature/2025/krasznahorkai/facts/
- Nobel Peace 2026: Navi Pillay awarded 9 October 2026 "for her efforts to
  promote peace and international law"; same set of announcements gives
  Medicine (Deisseroth, Hegemann, Nagel — optogenetics, 5 October), Physics
  (Francis Halzen — IceCube neutrinos, 6 October), Chemistry (Kagan, Soai —
  asymmetric synthesis, 7 October) and Literature (Anne Carson, 8 October),
  with Economics (Hall, Woodford) on 12 October —
  https://www.britannica.com/topic/2026-Nobel-Prize-winners
  https://www.thehindu.com/news/international/nobel-prize-2026-date-timings-ist-how-to-watch/article71546193.ece

**Reports and indices (Q3, Q4).**

- SDG NIF Progress Report 2025: social protection coverage "increasing from
  22.0 percent in 2016 to 64.3 percent in 2025" under Goal 1 highlights
  (PIB summary of the MoSPI release, 29 June 2025) —
  https://www.pib.gov.in/PressReleasePage.aspx?PRID=2243780
  Indicator table 1.3.1 (2016: 22.0, 2019: 24.4, 2022: 48.8, 2025: 64.3) —
  https://www.mospi.gov.in/sites/default/files/publication_reports/Data%20Snapshot%20on%20Sustainable%20Development%20Goals%20%E2%80%93%20National%20Indicator%20Framework,%20Progress%20Report,%202025.pdf
  Scale cross-check in Q3's answer sentence: 64.3% equals about 94.3 crore people;
  Phase-I pooling over 34 central schemes; first country to update 2025 data
  in ILOSTAT (PIB, Labour Ministry, 28 June 2025) —
  https://www.pib.gov.in/PressNoteDetails.aspx?id=154784
- Global Hunger Index 2026 (official India page): score 24.1, rank 100th of
  122, "serious" category; components undernourishment 9.8, stunting 29.3,
  wasting 19.0 (highest in the report), under-five mortality 2.7; warning
  that ranks are not comparable across editions —
  https://www.globalhungerindex.org/india.html
  Neighbour scores used in Q4's answer sentence (Nepal 14.5, Bangladesh 19.2,
  Pakistan 25.5 at 106th; South Asia 23.5, global 18.1; released 14 October
  2026, theme "No Security Without Food Security") —
  https://srishtiias.com/global-hunger-index-2026-india-rank/
  https://www.outlookindia.com/national/india-ranks-100th-in-global-hunger-index-behind-bangladesh-and-nepal-but-ahead-of-pakistan

**Appointment and monetary policy (Q5, Q6).**

- RBI Deputy Governor appointment (official press release, 2 May 2025):
  Dr. Poonam Gupta took charge; Government appointed her on 2 April 2025 for
  three years; previously Director General, NCAER; portfolios listed —
  https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=60350
  Succession from Michael Patra (who stepped down in January 2025) reported
  at announcement —
  https://www.financialexpress.com/policy/economy-govt-appoints-poonam-gupta-as-new-rbi-deputy-governor-ahead-of-april-mpc-meeting-3796588/
- RBI December 2026 MPC, 64th meeting (official resolution, Press Release
  2026-2027/1638 dated 4 December 2026): policy repo rate increased by
  50 basis points to 6.00%, stance of calibrated tightening retained —
  https://www.corplawupdates.in/updates/rbi-mpc-repo-rate-6-percent-december-2026
  https://taxguru.in/rbi/rbi-raises-repo-rate-6-percent-december-2026-mpc-meeting.html
  Q6 was updated to this December decision on review; the October 2026
  decision now appears inside it as a dated trap. October 2026 MPC (official
  press release): repo rate increased by 25 basis points to 5.50%, stance
  changed to calibrated tightening —
  https://rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=63744
  October 2025 hold at 5.50% with neutral stance is the pool record Set 14
  Q25 (§1, S4).

**Summit host (Q7).**

- World Bank (official venue page): 2026 Annual Meetings, 12–18 October
  2026, Queen Sirikit National Convention Centre, Bangkok —
  https://www.worldbank.org/en/meetings/splash/annual/venue
- 2025 comparison for the answer sentence: the 2025 Annual Meetings sat in the IMF and
  World Bank headquarters in Washington DC, 13–18 October 2025 —
  https://meetings.imf.org/en/2025/Annual
- Bangkok's previous hosting in 1991 (35 years earlier) and the 16 October
  plenary —
  https://www.chiangraitimes.com/finance/what-the-imf-and-world-bank-meetings-in-thailand-involve/

**Treaty partner (Q8).**

- Kensington Treaty signed 17 July 2025 by Keir Starmer and Friedrich Merz
  at the Victoria and Albert Museum, London; first bilateral treaty since
  the Second World War; mutual-assistance and joint-production clauses —
  https://www.aljazeera.com/news/2025/7/17/uk-and-germany-sign-first-bilateral-treaty-since-ww2-with-focus-on-defence
  https://www.forcesnews.com/politics/starmer-and-merz-sign-landmark-treaty-defence-nato-and-migration-first-its-kind-wwii
- Same-week France confusion in the answer sentence: the French presidential state
  visit and UK–France nuclear-coordination announcement immediately preceded
  the Merz visit (same Al Jazeera report).

**Sports (Q9, Q10).**

- Formula 1 (official race report): Kimi Antonelli (Mercedes) won the
  United States Grand Prix at Austin on 25 October 2026 from pole, his ninth
  win of the season; Leclerc second at +13.078s, Verstappen third —
  https://www.formula1.com/en/latest/article/antonelli-surges-to-dominant-victory-in-united-states-grand-prix-ahead-of-leclerc-and-verstappen.6kmBQv9FNTW7LzkDj8S34j
  Full classification and year contrast with October 2025 (Verstappen won
  the 2025 United States Grand Prix for Red Bull Racing — the pool record
  Set 7 Q15 in §1, S4) —
  https://www.usatoday.com/story/sports/motor/formula1/2026/10/25/2026-f1-united-states-grand-prix-in-austin-results/92422799007/
- Calcutta Cup (RFU report of the 22 February 2025 match, England 16–15
  Scotland at Twickenham, first English win since 2020) —
  https://www.englandrugby.com/follow/news-media/2025-six-nations-england-edge-past-scotland-thriller-win-calcutta-cup
  Oldest bilateral trophy, first match 10 March 1879 at Raeburn Place,
  fashioned from 270 silver rupees of the Calcutta Rugby Football Club, and
  the Six Nations umbrella pairings (Millennium Trophy England–Ireland
  among them) used in the answer sentence —
  https://sportqa.net/rugby/what-is-the-calcutta-cup/

**Defence exercise (Q11).**

- Trishul led by the Western Naval Command of the Indian Navy, 3–13 November
  2025, Arabian Sea plus Gujarat/Rajasthan creek and desert sectors;
  principal formations Western Naval Command, Southern Command and South
  Western Air Command; Coast Guard and BSF participated —
  https://aninews.in/news/world/asia/tri-services-exercise-trishul-showcases-integrated-joint-readiness-across-land-sea-and-air20251114174249/
  Formation and embarkation detail (INS Vikrant, three service chiefs
  embarked) —
  https://en.wikipedia.org/wiki/Exercise_Trishul

**Space (Q12, Q13).**

- Chandrayaan-5 / LUPEX (official ISRO release on the May 2025 technical
  interface meeting): launched by JAXA on its H3-24L vehicle carrying the
  ISRO-made lander and the Japan-made rover; mission sanctioned 10 March
  2025; target the lunar south-pole permanently shadowed region —
  https://www.isro.gov.in/ISRO_JAXA_CH5_Technical_Interface_Meet.html
- NVS-03 (official PIB factsheet, 1 November 2026): GSLV-F18/NVS-03 mission
  accomplished 30 October 2026 at 23:51 hours from SDSC Sriharikota, 20th
  GSLV flight, third second-generation NavIC satellite, slot 111.75° East —
  https://www.pib.gov.in/FactsheetDetails.aspx?id=151153
  Operationalisation on 3 December 2026 restoring NavIC PNT services with
  four satellites, and the NVS-02 failure context used in Q13's recall anchor —
  https://www.thehindu.com/sci-tech/science/indias-nvs-03-satellite-operationalised-position-navigation-and-timing-services-resorted-gps-navic/article71775827.ece
  Trap-option launch records in Q13's answer sentence (EOS-05 on GSLV-F17, 4 September
  2026; CMS-03 on LVM3-M5, 2 November 2025 from the same ISRO achievements
  list; BlueBird Block-2 on LVM3-M6, 24 December 2025) —
  https://www.isro.gov.in/Achievements_of_Department_of_Space_2026.html

**Scheme (Q14).**

- PMJVK Centres of Excellence (official PIB release, 13 October 2025):
  Ministry of Minority Affairs support to universities under Pradhan Mantri
  Jan Vikas Karyakram; Devi Ahilya Vishwavidyalaya Indore Centre for Jain
  Studies approved at Rs 27.16 crore; existing Mumbai centre for Pali,
  Prakrit and Avesta–Pahlavi —
  https://www.pib.gov.in/PressReleasePage.aspx?PRID=2178448
  Mumbai grant of Rs 49.95 crore sanctioned under PMJVK —
  https://www.devdiscourse.com/article/education/3629100-union-minister-rijiju-lays-foundation-stone-for-languages-cultural-studies-hub-in-mumbai

**Obituary (Q15).**

- Nana Patekar died aged 75 in Goa on 8 October 2026; debut Gaman (1978);
  Parinda (1989) breakthrough with first National Film Award; three National
  Film Awards and the Padma Shri; international recognition through Mira
  Nair's Salaam Bombay!; Marathi cinema and theatre throughout —
  https://www.aljazeera.com/news/2026/10/8/acclaimed-indian-actor-nana-patekar-dies-aged-75
  https://www.bbc.com/news/articles/cj3vqr5rknpeo

**Current-affairs compilations consulted for candidate screening (not cited
for any paper fact).** A dated October–November 2026 railway current-affairs
compilation (each item carrying its PIB release reference) was read to screen
October 2026 candidates and to confirm that the chosen facts were the ones
being asked in the NTPC window — https://brollyexamprep.com/current-affairs/railways/
A preparation-window summary (last 6–12 months, latest 4–6 months weighted,
appointments, schemes, sports winners, summits and railway updates) was
checked against S1 — https://www.practicemock.com/blog/current-affairs-for-rrb-ntpc/

**Second tranche (Q16–Q25).**

- Q16 BRICS summit city 2026: the 18th BRICS Summit was held in New Delhi,
  India, on 12–13 September 2026 under India's chairship (MEA announcement,
  27 August 2026; summit report) —
  https://www.etnownews.com/news/brics-summit-2026-when-and-where-is-the-event-in-new-delhi-check-dates-timings-venue-agenda-details-article-156127555
  Rio de Janeiro hosted the 17th edition in July 2025 (its declaration is
  the Q16 trap's source) —
  https://brics.br/en/news/brics-summit-signs-historic-commitment-in-rio-for-more-inclusive-and-sustainable-governance
- Q17 Nobel Chemistry 2026: Henri B. Kagan and Kenso Soai awarded
  7 October 2026 "for the discovery of non-linear effects and autocatalysis
  in asymmetric organic synthesis" (NobelPrize.org press release) —
  https://www.nobelprize.org/prizes/chemistry/2026/press-release/
- Q18 Booker Prize 2026: M. John Harrison, The End of Everything
  (Booker Prizes official press release, November 2026) —
  https://thebookerprizes.com/media-centre/press-releases/the-end-of-everything-by-m-john-harrison-wins-the-booker-prize-2026
- Q19 Ballon d'Or 2026: Harry Kane (men) and Alexia Putellas (women)
  (UEFA announcement, 27 October 2026) —
  https://www.uefa.com/news-media/news/02aa-21ec75ddadcd-43023dfa1670-1000--alexia-putellas-and-harry-kane-win-2026-ballon-d-ortm-awards/
- Q20 INDRA 2026 coast: INS Sahyadri arrived at Vladivostok on 10 October
  2026 for Exercise INDRA 2026, held 13–18 October (PIB, Ministry of
  Defence) —
  https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2321926&lang=1&reg=3
  https://www.pib.gov.in/PressReleasePage.aspx?PRID=2327353&reg=48&lang=2
  The 2025 edition off Chennai (PIB PRID=2116181) is Q20's trap.
- Q21 EOS-05 vehicle: ISRO launched EOS-05 aboard GSLV-F17 on 4 September
  2026 from Sriharikota (The Hindu report of the launch) —
  https://www.thehindu.com/sci-tech/science/isro-gslv-f17-eos-05-satellite-rocket-launch-september-4-sriharikota-updates/article71425914.ece
- Q22 Seth's body: Ajay Seth assumed charge as IRDAI Chairman on 1 September
  2025 (IRDAI statement via PTI) —
  https://www.livemint.com/industry/exfinance-secretary-ajay-seth-takes-charge-as-chairman-of-irdai-11756746977261.html
  https://www.thehindu.com/news/national/govt-appoints-former-finance-secretary-ajay-seth-as-irdai-chief/article69850142.ece
- Q23 Chief of the Air Staff: Air Chief Marshal Ashutosh Dixit assumed
  charge as 29th Chief on 31 October 2026, succeeding A.P. Singh (PIB,
  Ministry of Defence) —
  https://www.pib.gov.in/PressReleasePage.aspx?PRID=2330846&reg=48&lang=2
- Q24 ICC Chairman: Jay Shah reappointed unopposed for a second term
  (ICC media release, 16 November 2026) —
  https://www.icc-cricket.com/media-releases/icc-board-confirms-jay-shah-s-unopposed-reappointment-as-chair-for-second-term
- Q25 Asian Games 2026 tally: host Aichi-Nagoya, Japan; India 85 medals
  including 21 gold (PIB factsheet; Indian Olympic Association tally) —
  https://www.pib.gov.in/FactsheetDetails.aspx?Id=151080&reg=19&lang=4
  https://olympic.ind.in/asian-games-2026/

## 3A Photo sources

One web-sourced photograph is embedded in every folded answer in
`ROUND-06-GK-FIRST-MCQ.md` (folder `assets/photos/`, resized to at most
1,000 pixels on the longest side), each with a caption tying the image to
the tested pairing. Source page for each file:

- Q1 `q01-abel-kashiwara.jpg` — official Abel Prize laureate portrait:
  https://abelprize.no/abel-prize-laureates/2025
- Q2 `q02-nobel-peace-pillay.jpg` — Reuters via Al Jazeera, Oslo, 9 December 2026:
  https://www.aljazeera.com/news/2026/12/10/navi-pillay-defends-gaza-genocide-report-as-she-accepts-nobel-peace-prize
- Q3 `q03-social-protection-ration.jpg` — Al Jazeera (ration card / PDS): https://www.aljazeera.com/news/2021/9/6/india-poor-ration-card-food-grains-pds-poverty
- Q4 `q04-global-hunger-index-children.jpg` — IndiaSpend (child malnutrition): https://www.indiaspend.com/health/why-india-needs-village-level-data-to-target-malnutrition-in-children-752252
- Q5 `q05-poonam-gupta-rbi.jpg` — Republic World profile: https://www.republicworld.com/business/who-is-poonam-gupta-rbi-s-new-deputy-governor-taking-over-ahead-of-mpc-profile-bio
- Q6 `q06-rbi-mpc-december-2026.jpg` — Social News XYZ gallery, Mumbai, 4 December 2026: https://socialnews.xyz/2026/12/04/mumbai-rbi-governor-sanjay-malhotra-announces-monetary-policy-gallery
- Q7 `q07-imf-world-bank-bangkok-2026.jpg` — IMF Media Center: http://mediacenter.imf.org/news/imf-and-world-bank-2026-annual-meetings-in-bangkok/s/fe1b9b47-34de-4dbb-90fb-cd52f63d9026
- Q8 `q08-kensington-treaty-signing.jpg` — Guardian, V&A Museum signing, 17 July 2025: https://www.theguardian.com/politics/live/2025/jul/17/keir-starmer-labour-rebels-friedrich-merz-germany-kemi-badenoch-conservatives-reform-nigel-farage-uk-politics-live-news
- Q9 `q09-antonelli-us-grand-prix-2026.jpg` — CarNews (Antonelli celebrates, Austin): https://carnews.co.ke/2026-united-states-grand-prix-antonelli-wins
- Q10 `q10-calcutta-cup-2025.jpg` — Guardian live report, Twickenham, 22 February 2025: https://www.theguardian.com/sport/live/2025/feb/22/england-scotland-six-nations-rugby-union-live
- Q11 `q11-trishul-ins-vikrant.jpg` — Social News XYZ gallery, INS Vikrant, 13 November 2025: https://socialnews.xyz/2025/11/13/tri-service-exercise-2025-review-on-ins-vikrant-gallery
- Q12 `q12-h3-launch-tanegashima.jpg` — CNN (H3 lifts off, Tanegashima): https://www.cnn.com/2024/02/16/asia/japan-h3-rocket-launch-intl-hnk/index.html
- Q13 `q13-gslv-f18-nvs03-launch.jpg` — NationPath India (GSLV-F18 launch): https://nationpathindia.com/news/technology/isro-gslv-f18-launch-nvs-03-satellite-navic
- Q14 `q14-jain-studies-centre-indore.jpg` — Social News XYZ, Indore, 13 October 2025: https://socialnews.xyz/2025/10/13/centre-for-jain-studies-launched-in-indore-under-minority-affairs-ministrys-scheme
- Q15 `q15-nana-patekar-parinda.jpg` — Rediff (Patekar in Parinda): https://m.rediff.com/movies/report/nana-patekars-legacy-a-look-back-at-the-iconic-actors-illustrious-career/20261010.htm

Second photographs, added where one frame was not a sufficient visual
anchor (10 more; 25 photographs in total):

- Q1 `q01-abel-plaque.jpg` — Math-Soc (Kashiwara with the Abel plaque, Oslo 2025): https://math-soc.com/2025/05/21/japanese-mathematician-masaki-kashiwara-awarded-2025-abel-prize/
- Q3 `q03-ration-shop-queue.jpg` — iStock (ration-shop queue, Burdwan): https://www.istockphoto.com/photos/ration-shop-india
- Q4 `q04-anganwadi-nutrition.jpg` — UNICEF India (Anganwadi nutrition demonstration): https://www.unicef.org/india/what-we-do/nutrition
- Q6 `q06-rbi-headquarters.jpg` — Wikimedia Commons (Reserve Bank of India, Mumbai): https://commons.wikimedia.org/wiki/Category:Reserve_Bank_of_India,_Mumbai
- Q10 `q10-calcutta-cup-trophy.jpg` — Imperial Events (the trophy's silverwork, cobra handles and elephant lid): https://imperial.events/blog/what-is-the-calcutta-cup
- Q11 `q11-trishul-amphibious.jpg` — DefenceNiti (INS Jalashwa leading the amphibious assault, Trishul 2025): https://defenceniti.com/exercise-trishul-2025-showcases-indias-tri-service-integration
- Q12 `q12-lupex-model.jpg` — Space Odyssey Hub (quarter-scale LUPEX lander-rover model, Expo 2025): https://spaceodysseyhub.com/moon/landers/lupex-chandrayaan-5
- Q13 `q13-nvs03-satellite.jpg` — India Today / ISRO (payload prepared for flight): https://www.indiatoday.in/science/story/isro-nvs-03-satellite-launch-live-updates-gslv-f18-mission-sriharikota-3028623-2026-10-30
- Q14 `q14-davv-main-gate.jpg` — UniversityKart (Devi Ahilya Vishwavidyalaya main gate, Indore): https://universitykart.com/university/universitydetails/devi-ahilya-vishwavidyalaya
- Q15 `q15-natsamrat-marathi.jpg` — IMDb (Patekar in Natsamrat, 2016): https://www.imdb.com/title/tt5311546/

Third photo set, for the second tranche (17 photographs; 42 in the paper):

- Q16 `q16-brics-new-delhi.jpg` — Forbes India/PIB (BRICS leaders group, Bharat Mandapam, September 2026): https://www.forbesindia.com/article/news/brics-summit-2026-11-key-takeaways-from-the-new-delhi-declaration/2998249/1
- Q16 `q16-bharat-mandapam.jpg` — ConventionIndia (Bharat Mandapam exterior, New Delhi): https://www.conventionindia.in/convention-center/bharat-mandapam-pragati-maidan-booking.html
- Q17 `q17-kagan-soai-nobel.jpg` — NPR (laureate portraits at the announcement, Stockholm): https://www.npr.org/2026/10/07/g-s1-146849/nobel-prize-chemistry
- Q17 `q17-mirror-molecules.jpg` — LibreTexts (mirror-image molecules diagram): https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Supplemental_Modules_(Organic_Chemistry)/Chirality/Chirality_and_Stereoisomers
- Q18 `q18-harrison-booker.jpg` — Frontline/The Hindu (Harrison with trophy and novel, Old Billingsgate): https://frontline.thehindu.com/news/john-harrison-wins-2026-booker-prize-science-fiction-novel/article71685461.ece
- Q18 `q18-end-of-everything-cover.jpg` — OverDrive (book cover): https://www.overdrive.com/media/13424945/the-end-of-everything
- Q19 `q19-kane-putellas-trophies.jpg` — Guardian (Kane and Putellas with their trophies, London): https://www.theguardian.com/football/2026/oct/27/harry-kane-ballon-dor-triumph-ceremony-barney-ronay
- Q19 `q19-putellas-ballon.jpg` — Vanguard (Putellas with the women's award): https://www.vanguardngr.com/2026/10/ballon-dor-2026-alexia-putellas-wins-best-womens-player-award-for-third-time/amp/
- Q20 `q20-sahyadri-vladivostok.jpg` — News on Air/PIB (INS Sahyadri at Vladivostok, INDRA 2026): https://newsonair.gov.in/ins-sahyadri-arrives-in-russia-for-india-russia-naval-exercise-indra-2026/
- Q20 `q20-indra-deck-group.jpg` — NationPress (personnel on deck, Vladivostok): https://nationpress.com/international/ins-sahyadri-in-vladivostok-for-indra-2026
- Q21 `q21-gslv-eos05-liftoff.jpg` — India Today (GSLV-F17 liftoff with EOS-05): https://indiatoday.in/science/story/isro-gslv-f17-eos-05-launch-september-4-2026-2986214-2026-09-04
- Q21 `q21-gslv-pad-night.jpg` — Aerospace Global News (GSLV on pad at night): https://aerospaceglobalnews.com/news/isro-launches-eos-05-satellite-gslv-f17/
- Q22 `q22-ajay-seth.jpg` — Times of India (Ajay Seth): https://timesofindia.indiatimes.com/business/india-business/ajay-seth-appointed-new-irdai-chairman/articleshow/122884885.cms
- Q23 `q23-dixit-portrait.jpg` — WION (Dixit in uniform): https://www.wionews.com/india-news/air-marshal-ashutosh-dixit-named-next-iaf-chief-to-take-charge-on-october-31-1791294119514
- Q24 `q24-jay-shah-icc.jpg` — Indian Express/ICC (Shah before the ICC logo): https://indianexpress.com/article/sports/cricket/jay-shah-reappointed-icc-chairman-second-term-10964836/
- Q25 `q25-india-asian-games-medals.jpg` — Outlook India/PTI (Dhanda and Chenai with trap gold medals, Nagoya): https://outlookindia.com/sports/others/closing-ceremony-aichi-nagoya-asian-games-2026-neeru-dhanda-india
- Q25 `q25-neeru-gold.jpg` — Outlook India/PTI (Dhanda with individual trap gold): https://outlookindia.com/sports/others/closing-ceremony-aichi-nagoya-asian-games-2026-neeru-dhanda-india

Captions describe only what is visible and its link to the tested pairing;
where a photograph shows the vehicle or setting rather than the unlaunched
mission itself (Q12), the caption says so.

## 4 Mapping — question, template, source, answer basis

| Q | Template (single best instance) | Type | Source | Answer basis |
|---|---|---|---|---|
| Q1 | International prize laureate by year | PYQ Set 1 Q14 | Abel Prize official; laureate-year list | Fact: 2025 laureate; trap: distractors are laureates of 2021/2023/2019 |
| Q2 | Nobel category laureate (Peace 2026) | Exam-style | Nobel 2026 announcements | Fact: Peace 2026; trap: 2025 Peace winner and 2026 wrong-category laureates |
| Q3 | Report statistic, India indicator series | PYQ Set 1 Q3 | MoSPI/PIB; ILOSTAT note | Fact: indicator 1.3.1 series to 64.3; trap: unpublished/below-series options |
| Q4 | Global index: India rank and score | Exam-style | globalhungerindex.org | Fact: 100th/122, 24.1; trap: Pakistan's line and neighbour bracket |
| Q5 | Central-bank appointment (person, post, date) | PYQ Set 6 Q9 | RBI press release | Fact: appointment and charge dates; trap: no other name held that post |
| Q6 | Monetary policy: rate and stance decision | Exam-style | RBI December 2026 resolution; October 2026 release | Answer: +50bp to 6.00%, tightening retained; Oct 2026 and Oct 2025 decisions own the trap options |
| Q7 | Summit host city (rotating meeting) | Exam-style | World Bank venue page; IMF 2025 page | Fact: Bangkok 2026 venue; trap: Washington DC hosted 2025 |
| Q8 | Bilateral treaty partner country | PYQ Set 3 Q14 | Al Jazeera / Forces News reports | Fact: Starmer–Merz signing; trap: separate France state-visit headline |
| Q9 | Race winner and team, latest edition | Exam-style | Formula1.com report | Fact: Antonelli pole-to-win; trap: Verstappen won the 2025 edition |
| Q10 | Sports trophy for a named fixture pairing | PYQ Set 7 Q21 | RFU report; trophy history | Fact: England–Scotland trophy; trap: Millennium Trophy is England–Ireland |
| Q11 | Tri-service exercise lead service | PYQ Set 6 Q14 | MoD release via ANI | Fact: Western Naval Command led; trap: Coast Guard participated, did not lead |
| Q12 | Joint mission launch vehicle | PYQ Set 1 Q26 | ISRO release | Fact: JAXA H3-24L; trap: the other three are ISRO vehicles |
| Q13 | Completed launch: vehicle, date, payload | Exam-style | PIB factsheet; ISRO achievements | Fact: GSLV-F18/NVS-03; trap: each distractor's own earlier launch |
| Q14 | Flagship scheme under its ministry | PYQ Set 1 Q20 | PIB (Minority Affairs) | Fact: PMJVK centres; trap: functions of PM VIKAS/MANF/NMDFC |
| Q15 | Obituary: person and field association | Exam-style | BBC; Al Jazeera obituaries | Fact: Hindi/Marathi works; trap: honours earned in those industries (§2 principle) |
| Q16 | Summit host city, 2026 edition (family variant of Q7) | Exam-style | MEA announcement; summit report | Fact: New Delhi, September 2026; trap: Rio de Janeiro hosted 2025 |
| Q17 | Nobel field by named laureates, 2026 edition | Exam-style | NobelPrize.org press release | Fact: Kagan, Soai → Chemistry 2026; traps are the other fields |
| Q18 | Literary prize: winner and work | Exam-style | Booker Prizes press release | Fact: Harrison, The End of Everything; traps are fellow 2026 shortlistees |
| Q19 | Sports award: men's and women's winners | Exam-style | UEFA announcement | Fact: Kane and Putellas; traps are the 2026 runners-up and same-night other-category winners |
| Q20 | Exercise host coast, 2026 edition (variant of Q11) | Exam-style | PIB (MoD) INDRA 2026 releases | Fact: off Vladivostok; trap: Chennai hosted 2025 |
| Q21 | Completed launch: satellite to vehicle, 2026 (variant of Q12) | Exam-style | Hindu report of ISRO launch | Fact: EOS-05 on GSLV-F17; traps PSLV/LVM3/Agni |
| Q22 | Appointment: body from the appointee's name (reverse of Q5) | PYQ Set 9 Q33 | IRDAI statement via PTI; Hindu report | Fact: Seth → IRDAI; traps are the other financial regulators |
| Q23 | Appointment: person takes a named post | Exam-style | PIB (MoD) release | Fact: Dixit, 29th Chief; predecessor retained as trap and answer clause |
| Q24 | Sports-body chairperson reappointment | Exam-style | ICC media release | Fact: Shah, second term, November 2026; traps are the predecessor and same-release office-bearers |
| Q25 | Multi-sport event: India's medal tally | Exam-style | PIB factsheet; IOA tally | Fact: 85 medals, 21 gold; trap figure is the previous edition's scale |

Gate design: Q1 (seed, Set 1 Abel) and Q2 (unaided variant, Nobel Peace
2026) form the awards family attempted unaided, per the no-mock rotation —
one question, its family, one unaided variant, then rotate. The remaining
questions rotate through the other G1 sub-topics of §6.1 in turn.

## 5 Rejected candidates and duplicate templates

In the 15-question seed, one instance per template was carried; the fresher
October 2026 instance was preferred where the pool instance and a current
instance shared a template, because for the 8 January 2027 paper the
preceding-twelve-months window (S1) makes the October 2026 fact the
examinable one. The second tranche (Q16–Q25) was then built by carrying the
family variants below as further questions under distinct asks — the same
one-best-instance rule applied within each tranche, not a second serving of
the identical ask. Four entries are amended here to record that, and the EOS-05 entry below
is reversed.

- **October 2026 MPC decision as a standalone question** — superseded before
  use by the December 2026 MPC (see §3). Q6 now asks the December decision;
  the October 2026 hike (+25 basis points to 5.50%, calibrated tightening)
  and the October 2025 hold (5.50%, neutral) survive as its dated trap
  options, which is the same one-instance-per-template treatment applied to
  the Grand Prix and summit-city pairs below.
- **BRICS summit city (Set 2 Q26, Rio de Janeiro, July 2025)** — same
  summit-host-city template as Q7; the July 2025 summit also falls outside
  the highest-priority window for January 2027, so the examinable instance
  is the September 2026 New Delhi summit, carried as Q16 with Rio retained
  only as its trap option. Its template evidence is recorded in §1 S4. The other BRICS asks in the pool (membership of
  Indonesia, agriculture-ministers' host Brazil) were likewise not carried.
- **United States Grand Prix winner-team, October 2025 edition (Set 7 Q15,
  Verstappen–Red Bull Racing)** — identical stem shape to Q9 with the
  previous year's answer; carried once, as the 2026 edition. The 2025
  pairing survives inside Q9 as the trap option.
- **Kensington Treaty reverse wording (Set 16 Q18, "signed between which
  two countries")** — same fact as Q8 asked backwards; Set 3 Q14 carried as
  the single best instance.
- **CMS-03 launch vehicle (Set 11 Q22, answer LVM3)** — same
  vehicle-identification template as Q12; Chandrayaan-5 was carried first
  because its agency-split reasoning (ISRO lander, JAXA rocket) is the richer
  and more distinctive instance, and the completed-launch variant in the
  second tranche is the September 2026 EOS-05 flight to GSLV (Q21); CMS-03
  (November 2025) was dropped in the January 2027 recency pass as the older
  completed launch, Q13 already carrying the newest one.
- **Times Higher Education Asia Rankings topper (Set 2 Q34, Tsinghua)** —
  a third reports/indices question; Q3 (statistic) and Q4 (rank and score)
  already carry the sub-topic, and the April 2025 ranking is stale for
  January 2027. Recorded in §1 S4 audit counts only.
- **Nobel Prize in Literature 2026 (Anne Carson)** — same awards family and
  same announcement week as Q2; it appears inside Q2 as the same-year,
  wrong-category trap instead of as a second laureate question.
- **SDG-related and other 2025 report statistics in the G1 pool** (for
  example the World Bank tourism contribution item) — superseded by Q4's
  October 2026 index for the current window.
- **Financial Services Institutions Bureau chairperson appointment
  (S. C. L. Das, October 2026)** — screened and rejected: a real October
  2026 appointment, but of a bureau below the salience the Undergraduate
  papers evidence for appointments (RBI Deputy Governor, RBI Governor and
  heads of state are the pool's appointment level, §1 S4). Q5 carries the
  template at that evidenced level.
- **India Mobile Congress 2026 (10th edition, Yashobhoomi, theme "Scale
  Without Boundaries")** — screened from the October compilation in §3; a
  summit/theme fact, but Q7 already carries the summit-host template with
  an official host-city source, so this was not duplicated.
- **SpaDeX re-entry (October 2026)** — a real 2026 space fact, but Q12 and
  Q13 already carry the space-mission sub-topic, and Q21 now carries the
  completed-launch vehicle ask on the September 2026 EOS-05 flight (the
  January 2027 recency pass reversed this entry's earlier screening of
  EOS-05, which had appeared only as a dated distractor inside Q13).
- **Exercise INDRA 2025 coast (Set 30 Q15) and other exercise-ship items** —
  same defence-exercise family as Q11; the lead-service ask was carried as
  the first instance because its participation-versus-leadership distinction
  is the examinable trap, and the coast ask follows in the second tranche
  in its 2026 edition (Q20, Vladivostok), with Chennai 2025 retained as
  the trap.
- **SAE India launch city (Set 1 Q24) and Sundarbans microplastics institute
  (Set 1 Q29)** — single-headline facts with no reusable template beyond
  their own news line; excluded in favour of templates with a transferable
  decision structure.

## 6 Audit

- **PYQ verification.** All 9 authentic questions were read back from
  `papers/2025-EN/_questions.jsonl` filtered by section GA: Set 1 Q14
  (answer C, 07 May 2026), Set 1 Q3 (D, 07 May 2026), Set 6 Q9 (C, 08 May
  2026), Set 3 Q14 (A, 07 May 2026), Set 7 Q21 (C, 09 May 2026), Set 6 Q14
  (A, 08 May 2026), Set 1 Q26 (D, 07 May 2026), Set 1 Q20 (C, 07 May 2026).
  Stems and options are verbatim; nothing else in the paper is labelled PYQ.
  The one retained second-tranche PYQ was read back the same way — Set 9
  Q33 (answer B, 09 May 2026) — and is likewise verbatim. Five second-tranche
  PYQs carried in the first build (Sets 2 Q26, 20 Q9, 30 Q15, 11 Q22, 6 Q33)
  were removed in the January 2027 recency pass (see the recency bullet
  below); their July–November 2025 facts are less likely to be asked in
  January 2027 than their 2026 editions.
- **Exam-style labelling.** Q2, Q4, Q7, Q9, Q13, Q15 are headed
  "Exam-style MCQ · RRB NTPC UG level · October 2026 current affairs" and
  Q6 is headed December 2026; none of the seven makes a previous-year
  claim; the second tranche adds nine more (Q16 and Q21 September 2026; Q17,
  Q19, Q20, Q23, Q25 October 2026; Q18 and Q24 November 2026) on the same
  terms. Each sits on a pool-evidenced template
  (§1 S4 counts), so no template enters the paper without Undergraduate-level
  evidence.
- **Template uniqueness.** 25 questions: the 15-question seed carries 15
  distinct templates as defined in §4, and the second tranche adds 10 family
  variants under distinct asks, never the identical ask twice — summit city
  for a different body (Q16 BRICS/New Delhi 2026 beside Q7 Annual Meetings/Bangkok),
  Nobel field by laureate names in its 2026 edition (Q17 beside laureate-by-category Q1–Q2),
  exercise coast beside lead service (Q20 beside Q11), completed-launch
  vehicle beside future-mission vehicle (Q21 beside Q12), appointment body
  from the person's name beside appointment person (Q22 reverse of Q5;
  Q23 direct; Q24 the sports-body reappointment variant).
  The two genuinely new templates (Q18 literary-prize person-and-work,
  Q25 multi-sport tally) are pool-evidenced families (§1). Within the seed,
  the paired year-sensitive items (Q7 versus its 2025 Washington predecessor,
  Q9 versus its 2025 winner) are carried once each, with the stale instance
  demoted to a trap option inside the fresh question.
- **Answer-key cross-checks.** Every authentic key was re-derived from its
  official source in §3 (Abel official list; MoSPI indicator 1.3.1 series;
  RBI appointment release; Kensington signing reports; RFU match report;
  MoD Trishul release; ISRO LUPEX release; PIB PMJVK release). Every
  exam-style key was likewise taken from an official or primary report
  (World Bank venue page, RBI December 2026 resolution, Formula 1 report, PIB
  NVS-03 factsheet, GHI official India page, combined Nobel announcements,
  BBC/Al Jazeera obituaries; second tranche: MEA/BRICS 2026 summit reports,
  the NobelPrize.org Chemistry 2026 release, PIB INDRA 2026 releases, the
  Hindu EOS-05 launch report, the ICC media release, the Booker Prizes press
  release, UEFA's Ballon d'Or announcement, and PIB releases for the Air
  Staff appointment and the Asian Games factsheet).
- **Solution form (Round 3 previous-year bank style, final).** The first
  version of this paper carried 46 numbered methods in the Rounds 4–5
  format; that was withdrawn as unacceptable for GK recall questions
  (Methods 2–3 restated the same fact, and some offered derivations that
  could not reach the answer). A second version replaced them with labelled
  recall-anchor/distractor-check paragraphs; that labelling was likewise
  withdrawn on review, together with untested specificity (the Bangkok
  venue's name, joining and charge-taking dates, victory margins, vote
  splits, publication and ceremony details). Every folded answer is now
  exactly the Round 3 bank form: **answer**, then one or two plain
  sentences stating only what the examination tests — the pairing the stem
  asks for, plus a closing clause giving a trap option's own year, category,
  launch or function where that is what makes it wrong. Nothing else is
  written. There are no methods, no sub-labels and no standalone hints
  anywhere in the paper.
- **Photos.** Forty-two web-sourced photographs: one inside every folded
  answer, plus a second frame in the seventeen questions where a single image
  was not a sufficient visual anchor (award ceremony beside the portrait,
  trophy beside the lift, satellite beside its launch, Hindi beside Marathi
  work; second tranche: leaders beside the summit venue, laureates
  beside the mirror-image diagram, winner beside his book's cover, the joint
  Ballon d'Or pose beside Putellas alone, crew on deck beside the deck group,
  liftoff beside the pad, medal pair beside the solo champion). Every caption was rewritten in the January 2027 trim pass
  as a one-line visual-memory hook naming what is pictured and the tested
  pairing it stands for (§3A lists every source page). Images sit only
  inside the folded solutions, so the attempt-first order and the Q1–Q2
  gate are unaffected. Q12's photographs show an H3 launch and the LUPEX
  model (Chandrayaan-5 itself is unlaunched), and Q3/Q4's are illustrative
  field photographs for the report subjects; captions state exactly that
  and claim no more.
- **Trim pass (January 2027).** Following the teacher analysis in §2, the
  paper was re-read for untested specificity and cut again: Q3's indicator
  number, Q11's conducting-command name, Q12's mission short name, Q13's
  satellite generation ordinal and its repeated full launch date were
  removed from the answer sentences. What remains in each answer is only
  the pairing the stem tests (plus its dated trap where the options turn on
  it); years stay only where the year itself is the discriminator, and
  exact days, venues, margins, vote splits and internal detail stay out.
- **Recency pass (January 2027).** Per instruction, old current affairs less
  likely to be asked in January 2027 were removed rather than written: the
  second tranche's July–November 2025 items (BRICS Rio, Nobel Chemistry
  2025 trio, INDRA off Chennai, CMS-03, Achuthanandan obituary) were
  replaced in place by their fresher editions or fresher equivalents (Q16
  New Delhi 2026, Q17 Chemistry 2026, Q20 Vladivostok 2026, Q21 EOS-05
  September 2026, Q24 ICC reappointment November 2026), with the 2025
  instances surviving only as dated trap options where the options turn on
  the year (Q16, Q20). Retained despite their 2025 dates, deliberately:
  incumbency facts that remain true (Q5 Gupta, still Deputy Governor in
  December 2026; Q22 Seth at IRDAI), evergreen pairings (Q8 Kensington
  treaty, Q10 Calcutta Cup), a future mission (Q12), a live scheme (Q14),
  and the eight seed PYQs, which are labelled as May–June 2026 shift
  questions functioning as template evidence, not as January 2027
  current-affairs claims.
- **Rendering.** The paper contains no math delimiters and no percent sign
  inside any such delimiter (percent signs appear only as plain text beside
  figures), so the Round 4 closing-delimiter truncation failure mode cannot
  occur. The sources file likewise contains no currency symbol that could
  be read as a delimiter; amounts are written in full ("Rs 27.16 crore").
- **Dates and window.** Authentic questions carry their shift dates in the
  heading (May 2026 shifts of the CEN 07/2025 cycle). Exam-style questions
  are October 2026 announcements, with Q6 updated to the December 2026 MPC,
  inside the most-recent-six-months priority band for the 8 January 2027
  examination (S1). December 2026 was re-checked for superseded facts across
  all twenty-five questions: only Q6 had been overtaken (October MPC); the
  remaining December developments (the 2026 Formula 1 champion's crowning
  on 12 December, Gaganyaan G1 orbital-module environmental tests completed
  27 December, Dr. Gupta confirmed still Deputy Governor in the December
  MPC minutes) change no keyed answer. The second tranche's exam-style
  additions (Q16–Q21, Q23–Q25) are September–November 2026 announcements
  checked against the same December position; none is superseded.
- **No-mock compliance.** The paper is issued folded, question by question,
  with the Q1–Q2 unaided gate and the standard report format
  (`GK — option; time; confidence (0–10)`). No mock pattern, no unlabelled
  past-paper claim, and no theory outside the folded solutions (the §2
  lecture principles appear only inside the answer sentences).

## 7 Notes

- Round 6 folder convention follows Rounds 3–5: one folder per round,
  paper and sources together, no Notion material used for this round.
- NotebookLM audio: `ROUND-06-GK-NOTEBOOKLM-AUDIO-PROMPT.md` (January 2027)
  follows the Round 3 GK prompt's rigour — longest complete coverage from
  the paper alone, hard speaking rules, all 25 questions including the
  ending, September–December 2026 items taught fully and older PYQ-only
  facts in one line — with the prompt inside the box held under the
  5,000-character limit, the ending included (count verified in that file).
- The awaited unaided attempts stand as recorded in the rotation: Maths
  Round 1 variant, Reasoning variants, and the Round 5 Q1–Q2 gate remain
  pending alongside this round's Q1–Q2 gate. On completion of the G1 gate,
  the next General Awareness ladder step per the schedule is G1 November
  2026 current affairs, then G3 (Science — Biology).
- Known approximation, stated plainly: the §2 lecture summary rests on
  chunks 0–2 of 35; two further lectures located in search returned
  HTTP 500 on transcription and are cited for nothing. Nothing in the
  paper depends on unaccessed chunks; the lectures are an inspiration
  source for retained-content discipline only, with all facts verified
  in §3.
