#!/usr/bin/env python3
"""Insert visual memory anchors into ../../07-GK-MCQs-SOLUTIONS.md.

For each anchored question, insert inside its solution dropdown (just
before </details>): the map/photo embed(s) followed by a
"**Memory anchor:**" caption line. Existing question text, options,
answer lines and one-line solutions are untouched. A header sentence
about the anchors is added once. Run once; refuses to run twice
(guards on an existing "Memory anchor" marker).

Image provenance: see ../../10-GK-VISUAL-ANCHORS-SOURCES.md.
Maps: generate_gk_maps.py (same folder). Run: python3 insert_anchors.py
"""

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "..", "..", "07-GK-MCQs-SOLUTIONS.md")
ROOT = os.path.join(HERE, "..", "..")  # folder containing the .md files

M = "assets/gk-anchors/maps/"
P = "assets/gk-anchors/persons/"

# qid -> (images [(relpath, alt)], caption)
ANCHORS = {
    # ---------- maps (India) ----------
    "G1": ([(M + "g1-khelo-telangana.svg", "Map of India with Telangana highlighted — Khelo India Youth Games 2026 host")],
           "Hold the Deccan heartland in mind: Bihar hosted in 2025, Tamil Nadu in 2024 — the 8th edition went to saffron-marked Telangana."),
    "G6": ([(M + "g6-hydrogen-train.svg", "Haryana highlighted with Jind and Sonipat pinned — first hydrogen train route")],
           "The first hydrogen train chugs in Haryana, Jind to Sonipat — just north of Delhi."),
    "G7": ([(M + "g7-ai-summit-delhi.svg", "New Delhi pinned on the India map")],
           "'New' Delhi, new-age topic: the AI Impact Summit met at Bharat Mandapam in the capital."),
    "G18": ([(M + "g18-vikrant-kochi.svg", "Kerala highlighted with Kochi pinned — INS Vikrant built at Cochin Shipyard")],
           "India's first home-built carrier floated out of Cochin Shipyard, Kochi — 'Cochin builds the carrier'."),
    "G24": ([(M + "g24-puducherry.svg", "Puducherry pinned on the south-east coast")],
           "The little coastal UT with its own Assembly joins Delhi and J&K — Puducherry."),
    "G25": ([(M + "g25-council-states.svg", "Six states highlighted: Karnataka, Andhra Pradesh, Telangana, Bihar, Uttar Pradesh, Maharashtra")],
           "Only the saffron six have Councils — read the map aloud: Karnataka, Andhra Pradesh, Telangana, Bihar, Uttar Pradesh, Maharashtra = **KABUTAM**."),
    "G29": ([(M + "g29-bihar-panchayat.svg", "Bihar highlighted")],
           "Bihar jumped straight from the one-third rule to one-half women in panchayats (2006) — first state to do so."),
    "G32": ([(M + "g32-sis-pune.svg", "Maharashtra highlighted with Pune pinned"),
             (P + "g32-gokhale.jpg", "Gopal Krishna Gokhale in shawl and turban")],
           "Pune, 1905 — Gokhale (right, in shawl) founded the Servants of India Society to train youth for national service."),
    "G38": ([(M + "g38-black-soil.svg", "Schematic black-soil belt over the Deccan")],
           "The dashed Deccan blob sits on basalt lava-rock country; black soil drinks and holds moisture like a sponge — cotton's favourite soil."),
    "G41": ([(M + "g41-evergreen.svg", "Western Ghats strip and the Northeast highlighted as evergreen-forest zones")],
           "Green where rain never really pauses (above 200 cm): the Western Ghats wall plus the whole Northeast."),
    "G44": ([(M + "g44-kanger.svg", "Chhattisgarh highlighted with Kanger Valley pinned")],
           "Kanger Valley National Park hides in Bastar's forested south-east — Chhattisgarh."),
    "G45": ([(M + "g45-jarawa.svg", "Andaman & Nicobar Islands highlighted in the Bay of Bengal")],
           "Let the eye travel far south-east into the Bay of Bengal — Jarawa country is the Andaman & Nicobar Islands."),
    "G46": ([(M + "g46-gandak.svg", "Bihar highlighted with Hajipur pinned at the Gandak–Ganga confluence")],
           "At Hajipur/Sonepur the Gandak finishes its long run from Nepal and pours into the Ganga."),
    "G56": ([(M + "g56-bhand-jk.svg", "Jammu & Kashmir highlighted")],
           "Bhand Pather is J&K's own traditional folk theatre — pin the name to the northern UT."),
    "G57": ([(M + "g57-tamil-classical.svg", "Tamil Nadu highlighted")],
           "The first classical-language crown (2004) went south — to Tamil, ahead of Sanskrit, Telugu and Kannada."),
    "G60": ([(M + "g60-dinkar-bihar.svg", "Bihar highlighted"),
             (P + "g60-dinkar.jpg", "Ramdhari Singh Dinkar, young portrait")],
           "Bihar's national poet is Ramdhari Singh Dinkar — the state on the map, the poet below."),
    "G61": ([(M + "g61-birsa.svg", "Jharkhand highlighted with Ulihatu pinned"),
             (P + "g61-birsa-munda.jpg", "Birsa Munda, 1912 photograph")],
           "Birsa Munda was born at Ulihatu near Ranchi (map) — his birthday, 15 November, is Janjatiya Gaurav Divas."),
    "G64": ([(M + "g64-up-agrivoltaic.svg", "Uttar Pradesh highlighted")],
           "Farms and solar panels sharing the same fields — Uttar Pradesh is reported as the first agri-voltaic state."),
    "G66": ([(M + "g66-chidambaram.svg", "Tamil Nadu highlighted with Chidambaram pinned")],
           "Chidambaram's Thillai Nataraj temple — Shiva dances here as Nataraja, with 108 Bharatanatyam poses carved on its gopurams."),
    "G75": ([(M + "g75-bihar-density.svg", "Bihar highlighted as the densest state")],
           "1,106 people in every square kilometre — Bihar is the densest *state* (only Delhi, a UT, packs in more)."),
    "G83": ([(M + "g83-chilika.svg", "Odisha highlighted with Chilika Lake pinned")],
           "Chilika spreads along Odisha's coast — India's largest brackish-water lagoon and its first Ramsar site (1981)."),
    "G85": ([(M + "g85-chauri-chaura.svg", "Uttar Pradesh highlighted with Gorakhpur pinned")],
           "Chauri Chaura, Gorakhpur — one violent spark on 4 February 1922, and Gandhi halted the Non-Cooperation Movement."),
    "G92": ([(M + "g92-prarthana-mumbai.svg", "Maharashtra highlighted with Mumbai pinned")],
           "Mumbai, 1867 — Atmaram Pandurang's Prarthana Samaj prayed and worked for social reform."),
    "G94": ([(M + "g94-passes.svg", "Himachal Pradesh and Sikkim highlighted with Shipki La, Rohtang, Jalori and Nathu La pinned")],
           "Three passes huddle in Himachal (Shipki La, Rohtang, Jalori) — Nathu La is the far-eastern odd one out, in Sikkim."),
    "G96": ([(M + "g96-buddha-places.svg", "Uttar Pradesh and Bihar highlighted with Lumbini, Bodh Gaya, Sarnath and Kushinagar pinned")],
           "Walk the life in order: born Lumbini, enlightenment Bodh Gaya, star-marked first sermon at Sarnath (near Varanasi), mahaparinirvana at Kushinagar."),
    "G103": ([(M + "g103-panipat.svg", "Haryana highlighted with Panipat pinned")],
            "Panipat in Haryana — Ahmad Shah Abdali crushed the Marathas here on 14 January 1761."),
    "G109": ([(M + "g109-lahore.svg", "Punjab highlighted with Lahore pinned across the border"),
              (P + "g109-nehru.jpg", "Young Jawaharlal Nehru, 1906 portrait")],
            "Lahore on the Ravi: in December 1929 young Nehru (below, in a 1906 portrait) presided here and Purna Swaraj was declared — today Lahore is in Pakistan."),
    "G111": ([(M + "g111-godavari.svg", "Godavari river course drawn from Nashik to the Bay of Bengal")],
             "Trace the blue line from Trimbak (Nashik) to the sea — about 1,465 km, the 'Dakshin Ganga'."),
    "G115": ([(M + "g115-santhal.svg", "Jharkhand highlighted with Bhognadih pinned")],
             "Bhognadih in Sahibganj, Jharkhand — Sidhu and Kanhu raised the Santhal Hul here in 1855."),
    "G125": ([(M + "g125-khelo-maharashtra.svg", "Maharashtra highlighted")],
             "**M**aharashtra took the **m**aximum — 143 medals, top of the Khelo 2026 tally."),
    "R1": ([(M + "r1-gaya.svg", "Bihar highlighted with Gaya pinned")],
           "Gaya in south Bihar — its 554 CE inscription is linked to Yajnavarman."),
    "R3": ([(M + "r3-maski.svg", "Karnataka highlighted with Maski pinned")],
           "Maski in Raichur country, Karnataka — its key Ashoka edict surfaced only in 1915."),
    "R5": ([(M + "r5-goa.svg", "Goa highlighted")],
           "Tiny Goa, giant ratio: ST sex ratio 1,046 (Census 2011)."),
    "R18": ([(M + "r18-male.svg", "Malé pinned in the Maldives south of India")],
            "Drop south past Kerala to Malé — BIMSTEC's February 2025 ministerial council met in the Maldives."),
    # ---------- maps (world) ----------
    "G2": ([(M + "g2-nagoya.svg", "Japan highlighted with Nagoya pinned — 2026 Asian Games")],
           "East Asia's island nation Japan — Aichi–Nagoya hosted the 2026 Asian Games, where India won 85 medals."),
    "G11": ([(M + "g11-singapore.svg", "Singapore highlighted and pinned"),
             (P + "g11-gukesh.jpg", "D Gukesh at the World Championship board, Singapore 2024")],
            "Singapore — the tiny island city-state where Gukesh beat Ding Liren in 2024 (below, hands to his face at the winning moment)."),
    "G39": ([(M + "g39-sri-lanka.svg", "Sri Lanka highlighted")],
            "Just across the Palk Strait: Sri Lanka calls its shifting cultivation 'Chena' (India's north-east version is Jhum)."),
    "G43": ([(M + "g43-equator-af.svg", "Brazil and the Congo basin highlighted on a world map")],
            "'Af' lives on the equator's shoulders — the Amazon (Brazil) and Congo basins, with rain in every month."),
    "G90": ([(M + "g90-san-francisco.svg", "United States highlighted with San Francisco pinned")],
            "An ocean away from Punjab: the Ghadar Party was founded in San Francisco on 1 November 1913."),
    "G121": ([(M + "g121-london.svg", "United Kingdom highlighted with London pinned"),
              (P + "g121-naoroji.jpg", "Dadabhai Naoroji, 1892 photograph")],
             "London, 1866: Naoroji (below) founded the East India Association in the imperial capital itself."),
    # ---------- persons only ----------
    "G3": ([(P + "g3-rybakina.jpg", "Elena Rybakina lifting a trophy")],
           "Rybakina, trophy held high — she defeated Sabalenka in the Australian Open 2026 final."),
    "G10": ([(P + "g10-anuj-shrivastava.jpg", "Anuj Shrivastava at a chess board")],
            "Glasses, board, hundred — India’s 100th chess Grandmaster (several reports spell his name 'Shrivatri')."),
    "G16": ([(P + "g16-rajkumar-goyal.jpg", "Raj Kumar Goyal, Chief Information Commissioner")],
            "Raj Kumar Goyal — chief of the RTI watchdog from Dec 2025, succeeding Heeralal Samariya."),
    "G17": ([(P + "g17-sanjay-malhotra.jpg", "Sanjay Malhotra, RBI Governor")],
            "Das → Malhotra: Sanjay Malhotra took the RBI hot seat in Dec 2024."),
    "G34": ([(P + "g34-chittaranjan-das.jpg", "Chittaranjan Das portrait"),
             (P + "g34-motilal-nehru.jpg", "Motilal Nehru portrait")],
            "Deshbandhu Das (round glasses) and Motilal Nehru (the grand moustache) founded the Swaraj Party in 1923 — Das was its first president."),
    "G59": ([(P + "g59-sachin.jpg", "Sachin Tendulkar batting for India")],
            "Sachin in India blue — the only cricketer to receive the Bharat Ratna (2014)."),
    "G65": ([(P + "g65-tagore.jpg", "Rabindranath Tagore portrait")],
            "Tagore — *Gitanjali* brought him the 1913 Nobel Prize, the first in Literature for a non-European."),
    "G78": ([(P + "g78-mammootty.jpg", "Mammootty portrait"),
             (P + "g78-kartik-aaryan.jpg", "Kartik Aaryan as in Chandu Champion")],
            "A shared crown: Mammootty (*Bramayugam*) and Kartik Aaryan (*Chandu Champion*) — two faces, one Best Actor award."),
    "G79": ([(P + "g79-anant-nag.jpg", "Anant Nag smiling portrait")],
            "Anant Nag — Kannada cinema's veteran received the Dadasaheb Phalke Award at the 72nd National Film Awards."),
    "G80": ([(P + "g80-curzon.jpg", "Lord Curzon in viceregal robes, c. 1905")],
            "Curzon in full viceregal dress — the Viceroy who partitioned Bengal on 16 October 1905."),
    "G86": ([(P + "g86-swaminathan.webp", "M. S. Swaminathan at an agrobiodiversity congress")],
            "Dr Swaminathan at a farm-science congress — father of India's Green Revolution (wheat, 1966–67)."),
    "G97": ([(P + "g97-shubhanshu-shukla.jpg", "Shubhanshu Shukla in his Axiom spacesuit waving")],
            "Shubhanshu in his Axiom suit, waving — India's astronaut on the ISS, honoured with the Ashoka Chakra (2026), as reported."),
    "G99": ([(P + "g99-malviya.jpg", "Madan Mohan Malviya in a white turban")],
            "Malviya in his white turban — 'Satyameva Jayate' owes its fame to him, not to Gandhi."),
    "G101": ([(P + "g101-shaukat-ali.jpg", "Maulana Shaukat Ali in a crescent cap")],
             "Shaukat Ali — with his brother Mohammad Ali he led the Khilafat Movement for Hindu–Muslim unity."),
    # ---------- caption-only verbal hooks ----------
    "G14": ([], "23 August — Chandrayaan-3 touched down on the 23rd: keep 'two-three' as the date."),
    "G21": ([], "61st Amendment — read it as '6-1': voting age dropped from 21 to 18 in one stride."),
    "G26": ([], "Article 360 is the sleeping emergency: 352 and 356 make headlines, 360 has never been imposed."),
    "G47": ([], "Brundtland in one line — 'our needs today, their needs tomorrow' (1987; Rio's Agenda 21 followed in 1992)."),
    "G62": ([], "Peacetime trio Ashoka–Kirti–Shaurya all start soft and peaceful; Param/Maha/Vir belong to war."),
    "G68": ([], "Ctrl + S: **S** is literally for **S**ave."),
    "G69": ([], "Ctrl + A: **A** is for **A**ll — select everything at once."),
    "G70": ([], "F12 — think 'File under a new name': Save As."),
    "G81": ([], "Tocopherol starts with 'toco', echoing 'touch'/skin — vitamin E, the beauty vitamin."),
    "G105": ([], "MPC = 6 members: three from the RBI (the Governor chairs) plus three Government nominees."),
    "R9": ([], "0.01 °C — a whisker above freezing, the single point where ice, liquid water and vapour coexist."),
}

HEADER_OLD = "Solutions sit in a dropdown under each question — click **Show solution** only after attempting it."
HEADER_NEW = HEADER_OLD + (
    "\n\nMany questions also carry a **visual memory anchor** — an India/world map or a "
    "photograph, with a one-line memory caption — inside the dropdown. Image sources "
    "and credits are in `10-GK-VISUAL-ANCHORS-SOURCES.md`."
)


def main():
    text = open(MD, encoding="utf-8").read()
    if "Memory anchor" in text:
        print("ABORT: anchors already inserted (found 'Memory anchor').", file=sys.stderr)
        return 1
    if HEADER_OLD not in text:
        print("ABORT: header line not found.", file=sys.stderr)
        return 1

    # verify every referenced asset exists on disk
    for qid, (images, _cap) in ANCHORS.items():
        for rel, _alt in images:
            if not os.path.isfile(os.path.join(ROOT, rel)):
                print(f"ABORT: missing asset {rel} (for {qid})", file=sys.stderr)
                return 1

    lines = text.split("\n")
    out = []
    inserted = []
    current_qid = None
    for ln in lines:
        m = re.match(r"\*\*([GR]\d+)\.\*\*", ln)
        if m:
            current_qid = m.group(1)
        if ln.strip() == "</details>" and current_qid in ANCHORS:
            images, caption = ANCHORS[current_qid]
            out.append("")
            for rel, alt in images:
                out.append(f"![{alt}]({rel})")
                out.append("")
            out.append(f"**Memory anchor:** {caption}")
            out.append("")
            inserted.append(current_qid)
            current_qid = None  # already handled
        out.append(ln)

    new_text = "\n".join(out).replace(HEADER_OLD, HEADER_NEW, 1)
    missing = [q for q in ANCHORS if q not in inserted]
    if missing:
        print(f"ABORT: no dropdown closed for {missing}", file=sys.stderr)
        return 1
    open(MD, "w", encoding="utf-8").write(new_text)
    n_imgs = sum(len(v[0]) for v in ANCHORS.values())
    print(f"inserted anchors for {len(inserted)} questions ({n_imgs} images)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
