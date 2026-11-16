# -*- coding: utf-8 -*-
"""Je'Von Evans - dossier data.

Compiled November 16, 2026, FROM data/je-von-evans.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: as of 2026-11-16 he is on Raw and a reigning
WWE World Tag Team Champion with Penta (won at Crown Jewel, November 7, 2026).
On Raw on November 9 Cody Rhodes recruited him for Team USA at Survivor Series
(November 28, Houston), opposite Penta on Team Mexico.

The Dragon Lee page claim was verified: on Raw on November 2, 2026 (Brooklyn),
Evans, Penta and Dragon Lee lost to The Vision (Breakker, Reed, Theory) when
Breakker speared Evans in mid-air (WWE.com results).

Sections and deliberate omissions:
  * Slot 5 is "before" (FSPW, PWF, DPW). He has never been in a faction.
  * No Signature section: no star ratings in an opened source.
  * No walk-out theme band: no entrance-theme credit was verified.
  * No x_url / ig_url: handles not verified.
  * No WWE Speed title: he never held it. He lost to Pete Dunne in the 2024
    contender's tournament, which is in the record and the FAQ.
  * "One of WWE's youngest signees" is not stated as a superlative: no opened
    source says it. The page says he signed at 19 (Wikipedia) and carries
    Heavy's "youngest WWE title challenger since 2006" with attribution.
  * Birth date: year only (born_iso="2004"), by the personal-details policy.
  * Not rows: the January 19, 2026 Raw match (called off, no result) and the
    November 9 Survivor Series recruitment (an angle).
  * No career win-loss total. record.total is the honest row count.
"""

ROWS = [
    # ---- NXT and WWE Speed
    dict(result="W", date="2024-04-09", promo="WWE", landmark=True,
         event="NXT", opponent="Scrypts",
         stip="NXT debut", title=""),
    dict(result="L", date="2024-07-07", promo="WWE", type="tag", landmark=True,
         event="NXT Heatwave", opponent="Ethan Page, Trick Williams, Shawn Spears",
         stip="Fatal four-way; Page pins Williams for the title", title="NXT Championship"),
    dict(result="W", date="2024-08-07", promo="WWE",
         event="WWE Speed", opponent="Ashante \"Thee\" Adonis",
         stip="No. 1 contender's tournament", title=""),
    dict(result="L", date="2024-08-28", promo="WWE",
         event="WWE Speed", opponent="Pete Dunne",
         stip="Contender's tournament; Dunne goes on to face Andrade", title=""),
    dict(result="L", date="2025-02-15", promo="WWE",
         event="NXT Vengeance Day", opponent="Ethan Page",
         stip="Singles", title=""),
    dict(result="W", date="2025-03-11", promo="WWE",
         event="NXT Roadblock", opponent="Ethan Page",
         stip="New York City street fight", title=""),
    dict(result="L", date="2025-04-19", promo="WWE", type="tag", landmark=True,
         event="NXT Stand & Deliver", opponent="Oba Femi, Trick Williams",
         stip="Triple threat; Femi retains. NXT Match of the Year 2025", title="NXT Championship"),
    dict(result="W", date="2025-08-19", promo="WWE",
         event="NXT", opponent="Trick Williams",
         stip="No. 1 contender match", title=""),
    dict(result="L", date="2025-08-24", promo="WWE",
         event="NXT Heatwave", opponent="Oba Femi",
         stip="Title match", title="NXT Championship"),
    dict(result="L", date="2025-09-26", promo="WWE",
         event="SmackDown", opponent="Sami Zayn",
         stip="Title match", title="United States Championship"),
    dict(result="W", date="2025-12-06", promo="WWE", type="tag", landmark=True,
         event="NXT Deadline", opponent="Iron Survivor field",
         stip="Wins the Men's Iron Survivor Challenge", title=""),
    dict(result="L", date="2025-12-13", promo="WWE", type="tag",
         event="Saturday Night's Main Event", opponent="AJ Styles & Dragon Lee",
         stip="Tag, with Leon Slater", title=""),
    dict(result="L", date="2025-12-30", promo="WWE",
         event="NXT", opponent="Ricky Saints",
         stip="Last NXT match", title=""),
    # ---- Raw
    dict(result="W", date="2026-01-12", promo="WWE", landmark=True,
         event="Raw", opponent="Bravo Americano",
         stip="First match as a Raw wrestler", title=""),
    dict(result="L", date="2026-01-31", promo="WWE", type="tag",
         event="Royal Rumble", opponent="Rumble field",
         stip="Entered No. 8, about 41 minutes; eliminated by Randy Orton", title=""),
    dict(result="W", date="2026-02-16", promo="WWE", type="tag",
         event="Raw", opponent="Dominik Mysterio",
         stip="Triple threat Chamber qualifier; pins Mysterio", title=""),
    dict(result="L", date="2026-02-28", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="Randy Orton, Cody Rhodes, LA Knight, Logan Paul, Trick Williams",
         stip="Chamber match; eliminated by Logan Paul, Orton wins", title=""),
    dict(result="L", date="2026-04-19", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 42 Night 2, Las Vegas", opponent="Penta, Dragon Lee, Rey Mysterio, Rusev, JD McDonagh",
         stip="Six-man ladder match; Penta retains", title="Intercontinental Championship"),
    dict(result="L", date="2026-05-25", promo="WWE",
         event="Raw", opponent="Penta",
         stip="Title match; Mexican Destroyer", title="Intercontinental Championship"),
    dict(result="W", date="2026-09-14", promo="WWE", type="tag",
         event="Raw, Mexico City", opponent="Big Cass, Austin Theory",
         stip="Money in the Bank qualifier; OG Cutter on Cass", title=""),
    dict(result="L", date="2026-10-10", promo="WWE", type="tag",
         event="Money in the Bank", opponent="Ladder field",
         stip="Six-man ladder match; Penta wins", title=""),
    dict(result="L", date="2026-10-26", promo="WWE", landmark=True,
         event="Raw", opponent="Sami Zayn",
         stip="Impromptu title match; Helluva Kick after Breakker attacked Penta", title="Undisputed WWE Championship"),
    dict(result="L", date="2026-11-02", promo="WWE", type="tag",
         event="Raw, Brooklyn", opponent="The Vision (Bron Breakker, Bronson Reed, Austin Theory)",
         stip="Six-man, with Penta & Dragon Lee; Breakker spears Evans", title=""),
    dict(result="W", date="2026-11-07", promo="WWE", type="tag", landmark=True,
         event="Crown Jewel", opponent="Bron Breakker & Austin Theory",
         stip="With Penta; OG Cutter on Theory. First WWE title", title="World Tag Team Championship"),
]

DATA = dict(
    slug="je-von-evans",
    name="Je'Von Evans",
    realname="Malachi Jeffers",
    epithet="From Greensboro to Tag Gold",
    hook="Record, Titles & the Tag Gold",
    art="je-von-evans",

    meta_desc=("Je'Von Evans: signed by WWE at 19, NXT debut in 2024, the Stand & Deliver 2025 "
               "Match of the Year, 2025 Iron Survivor winner, the Raw call-up, and the 2026 World "
               "Tag Team title with Penta at Crown Jewel. Sourced."),
    og_desc=("From a debut at 13 in North Carolina to World Tag Team Champion on Raw at 22. "
             "Every fact sourced."),
    tw_desc="Je'Von Evans: NXT's 2025 Male Superstar of the Year and World Tag Team Champion with Penta.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2018",
    height_imp="6&#8242;5&#8243;",
    weight_lb="180",
    vitals_tagline="Kid Blacka Merica &middot; Jay Malachi &middot; OG Cutter",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE Shop", sub="Official merch", tag="Shop",
             href="https://shop.wwe.com/"),
        dict(ic="N", title="WWE on Netflix", sub="Watch Raw", tag="Watch",
             href="https://www.netflix.com/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Je%27Von_Evans"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="World Tag Team Champion 2026 &middot; Iron Survivor 2025 &middot; NXT Male Superstar of the Year 2025",
    hero_tag="Greensboro, North Carolina &middot; <em>FSPW &middot; DPW &middot; NXT &middot; Raw "
             "&middot; 2018&ndash;present</em>",
    now_label="NOW",
    now_bold="WWE Raw, World Tag Team Champion",
    now_tail=(" &middot; with Penta since Crown Jewel on November 7, 2026; picked for Team USA "
              "at Survivor Series on November 28"),
    hstats=[
        dict(value="19",   x=False, label="Age at WWE signing"),
        dict(value="1",    x=True,  label="World Tag Title"),
        dict(value="2025", x=False, label="Iron Survivor"),
        dict(value="2025", x=False, label="NXT Male Star of Year"),
    ],
    ghost_link="From a debut at 13 to tag gold on Raw",
    vlabel="Est. 2018 &middot; Greensboro, North Carolina",
    mono="JE",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Je'Von Evans</b> is Malachi Jeffers, from Greensboro, North Carolina. He trained at "
        "the FSPW Academy under LaBron Kozone and New Jack. He debuted on January 26, 2018 as Kid "
        "Blacka Merica, at 13, in a tag match. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">13</span>'
        '<span class="pull-cap">his age at his first match, January 26, 2018, as Kid Blacka Merica</span></span>'
        "From 2019 he worked as Jay Malachi. He won FSPW and PWF titles and, on September 17, "
        "2023, the DPW Worlds Championship. He gave that title up two months later when he "
        "signed with WWE.",

        "WWE signed him after a September 2023 tryout. The signing was reported on November 14, "
        "2023, when he was 19. He says Shawn Michaels pushed for it. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">19</span>'
        '<span class="pull-cap">his age when WWE signed him in November 2023</span></span>'
        "He beat Scrypts in his NXT debut on April 9, 2024. Three months later he was in the "
        "NXT Championship four-way at Heatwave with Trick Williams, Ethan Page and Shawn "
        "Spears. Page won it.",

        "His 2025 was the breakout. He beat Page in a New York City street fight at Roadblock. "
        "He lost the Stand &amp; Deliver triple threat to Oba Femi, and NXT named it the Match "
        "of the Year. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2025</span>'
        '<span class="pull-cap">NXT Male Superstar of the Year and Men&#8217;s Iron Survivor winner</span></span>'
        "He lost to Femi again at Heatwave in August, then won the Men's Iron Survivor "
        "Challenge at Deadline on December 6. NXT named him its 2025 Male Superstar of the Year.",

        "Some points need care. He never held the WWE Speed Championship; Pete Dunne beat him "
        "in the 2024 contender's tournament. No source opened for this page calls him one of "
        "WWE's youngest signees, though he did sign at 19. Heavy says his October 2026 title "
        "match made him the youngest WWE Championship challenger since 2006. His Royal Rumble "
        "time is about 41 minutes per Wikipedia; another report gives 40:58. His height and "
        "weight are billed figures.",

        "Adam Pearce signed him to Raw during a commercial break on January 5, 2026. He beat "
        "Bravo Americano a week later. He lasted about 41 minutes in the Royal Rumble from No. 8 "
        "and pinned Dominik Mysterio to reach the Elimination Chamber. He was in Penta's "
        "Intercontinental ladder match at WrestleMania 42 and lost a singles title match to "
        "Penta on May 25.",

        "He qualified for Money in the Bank in Mexico City on September 14. Penta won the "
        "ladder match. On October 26 Sami Zayn beat him in an impromptu Undisputed WWE "
        "Championship match. On November 2 in Brooklyn, The Vision beat Evans, Penta and Dragon "
        "Lee when Bron Breakker speared him in mid-air.",

        "Five days later at Crown Jewel, Evans and Penta beat Breakker and Austin Theory for the "
        "World Tag Team Championship. Oba Femi took out Bronson Reed, and Evans won it with the "
        "OG Cutter on Theory. As of November 16, 2026 they are the champions. Cody Rhodes has "
        "picked Evans for Team USA at Survivor Series on November 28, with Penta on Team Mexico.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE"],
        promo_labels={"WWE": "WWE"},
        stats=[
            ("1&times;", "World Tag title"),
            ("2025",     "Iron Survivor"),
            ("3",        "NXT title matches"),
            ("2",        "IC title matches"),
            ("1",        "WWE title match"),
            ("2026",     "Raw call-up"),
        ],
        lead=("Documented WWE bouts from 2024 to 2026, a highlight subset and not a career count. "
              "No career win&ndash;loss total is published because none was verified. Independent "
              "matches are left out because no dated results were found. Filter by match type, tap "
              "a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",    "WWE title reign"),
            ("2025", "Iron Survivor"),
            ("2",    "NXT 2025 awards"),
            ("1",    "DPW world title"),
        ],
        lead="One WWE title so far, won with Penta, plus a short list of Carolina belts.",
        rows=[
            dict(ic="TT", name="World Tag Team Championship", count="1",
                 sub="With Penta &middot; November 7, 2026, Crown Jewel, from Bron Breakker and "
                     "Austin Theory &middot; <b>current</b>"),
            dict(ic="IS", name="Men's Iron Survivor Challenge", count="1",
                 sub="NXT Deadline, December 6, 2025"),
            dict(ic="NX", name="NXT Year-End Awards 2025", count="2",
                 sub="Male Superstar of the Year &middot; Match of the Year (Stand &amp; Deliver "
                     "triple threat, won by Oba Femi)"),
            dict(ic="WO", name="Wrestling Observer Rookie of the Year", count="1",
                 sub="2024, per Wikipedia"),
            dict(ic="DP", name="DPW Worlds Championship", count="1",
                 sub="Won September 17, 2023 in a Carolina Warfare match &middot; vacated November "
                     "18, 2023 on signing with WWE"),
            dict(ic="IN", name="Independent titles", count="5",
                 sub="FSPW Heavyweight &middot; FSPW South Eastern &middot; FSPW Tag Team with "
                     "Jackson Drake &middot; PWF Tag Team twice with Drake (2021)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 before
    slot5=dict(
        id="before",
        lead="Five years in North Carolina rings before WWE called, starting at 13.",
        cards=[
            dict(era="FSPW &middot; 2018",
                 name="Kid Blacka Merica",
                 members="FSPW Academy &middot; trained by LaBron Kozone and New Jack",
                 desc="Debuted January 26, 2018 at 13 in a tag match. The youngest FSPW Academy "
                      "graduate, at 14."),
            dict(era="Independents &middot; 2019&ndash;2023",
                 name="Jay Malachi",
                 members="FSPW &middot; PWF &middot; tag partner Jackson Drake",
                 desc="FSPW Heavyweight, South Eastern and tag titles, and two PWF tag reigns "
                      "with Drake in 2021."),
            dict(era="DPW &middot; 2023",
                 name="DPW Worlds Champion",
                 members="North Carolina independents",
                 desc="Won the title on September 17, 2023 in a Carolina Warfare match and "
                      "vacated it on November 18, 2023 when he signed with WWE."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names before he turned 20.",
        cards=[
            dict(mono="KB", era="FSPW &middot; 2018", name="Kid Blacka Merica",
                 desc="His first ring name, at 13."),
            dict(mono="JM", era="Independents &middot; 2019&ndash;2023", name="Jay Malachi",
                 desc="DPW Worlds Champion. His cutter was called the Mala-cutter."),
            dict(mono="JE", era="WWE &middot; 2024&ndash;present", name="Je'Von Evans",
                 desc="NXT from April 2024, Raw from January 2026. Finisher: the OG Cutter, a "
                      "double springboard cutter."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Eight years from a first match at 13 to a WWE title.",
        rows=[
            dict(year="2018", title="Debut",
                 desc="Debuts as Kid Blacka Merica for FSPW on January 26, at 13."),
            dict(year="2019", title="Jay Malachi",
                 desc="Becomes Jay Malachi on the North Carolina independents."),
            dict(year="2021", title="Tag gold",
                 desc="Two PWF Tag Team title reigns with Jackson Drake."),
            dict(year="2023", title="DPW champion, WWE signing",
                 desc="Wins the DPW Worlds title September 17. WWE signing reported November 14, "
                      "at 19. Vacates DPW November 18."),
            dict(year="2024", title="NXT debut",
                 desc="Beats Scrypts April 9. In the Heatwave NXT title four-way July 7. Loses to "
                      "Pete Dunne in the WWE Speed contender's tournament."),
            dict(year="2025", title="Breakout",
                 desc="Street fight win over Ethan Page, Stand &amp; Deliver Match of the Year, "
                      "Iron Survivor winner, NXT Male Superstar of the Year."),
            dict(year="2026", title="Raw and tag gold",
                 desc="Raw contract January 5, Rumble, Chamber, WrestleMania 42, Money in the "
                      "Bank, a WWE title match October 26, World Tag title with Penta November 7."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who beat him on the way up, and the partner he fought first.",
        cards=[
            dict(name="Oba Femi",
                 desc="Beat him in the Stand &amp; Deliver 2025 triple threat and at Heatwave "
                      "2025. Femi's return at Crown Jewel 2026 helped Evans win the tag titles."),
            dict(name="Ethan Page",
                 desc="Won the Heatwave 2024 four-way and beat Evans at Vengeance Day 2025. "
                      "Evans won their New York City street fight at Roadblock."),
            dict(name="Trick Williams",
                 desc="In the Heatwave 2024 four-way and the Stand &amp; Deliver 2025 triple "
                      "threat. Evans beat him in an August 2025 No. 1 contender match."),
            dict(name="Penta",
                 desc="Beat Evans at WrestleMania 42 and on Raw on May 25, 2026, and won Money "
                      "in the Bank. Then his tag partner and co-champion."),
            dict(name="The Vision",
                 desc="Breakker speared him for the pin on November 2, 2026. Five days later he "
                      "and Penta took the World Tag titles from Breakker and Theory."),
            dict(name="Sami Zayn",
                 desc="Beat him for the U.S. title in 2025 and for the Undisputed WWE "
                      "Championship on Raw on October 26, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Milestones &amp; Recognition",
        lead="The awards and firsts that stand out on paper.",
        rows=[
            dict(when="2023", title="DPW Worlds Champion", kind="Title",
                 desc="Won September 17, 2023, vacated on signing with WWE."),
            dict(when="2024", title="Observer Rookie of the Year", kind="Award",
                 desc="Wrestling Observer Newsletter, per Wikipedia."),
            dict(when="2025", title="NXT Male Superstar of the Year", kind="Award",
                 desc="Announced December 30, 2025, the night of his last NXT match."),
            dict(when="2025", title="NXT Match of the Year", kind="Award",
                 desc="Stand &amp; Deliver triple threat with Oba Femi and Trick Williams."),
            dict(when="2026", title="Youngest WWE title challenger since 2006", kind="Milestone",
                 desc="Per Heavy, after the October 26, 2026 match with Sami Zayn."),
            dict(when="2026", title="World Tag Team Champion", kind="Title",
                 desc="With Penta, Crown Jewel, November 7, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("13", "Age at debut"),
            ("19", "Age at WWE signing"),
            ("41", "Rumble minutes, about"),
        ],
        rows=[
            dict(name="Debuted at 13",
                 sub="January 26, 2018, as Kid Blacka Merica, in a tag match."),
            dict(name="NXT title match three months after his debut",
                 sub="Heatwave, July 7, 2024, in the NXT Championship four-way."),
            dict(name="Won the Men's Iron Survivor Challenge",
                 sub="NXT Deadline, December 6, 2025."),
            dict(name="About 41 minutes in his first Royal Rumble",
                 sub="Entered No. 8 on January 31, 2026; eliminated by Randy Orton."),
            dict(name="WWE title in his first year on Raw",
                 sub="World Tag Team Championship with Penta, November 7, 2026."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Je'Von Evans", href="https://en.wikipedia.org/wiki/Je%27Von_Evans"),
        dict(k="WWE.com", v="NXT debut vs Scrypts",
             href="https://www.wwe.com/shows/wwenxt/2024-04-09/article/jevon-evans-makes-his-nxt-debut-against-scrypts"),
        dict(k="Wrestling Inc.", v="NXT 2025 Year-End Awards",
             href="https://www.wrestlinginc.com/2064680/wwe-nxt-announces-2025-year-end-awards"),
        dict(k="WWE.com", v="Raw, November 2, 2026 results",
             href="https://www.wwe.com/shows/raw/2026-11-02/results"),
        dict(k="Fightful", v="Crown Jewel 2026 tag title win", href="https://www.fightful.com/?p=337952"),
        dict(k="Wrestling Inc.", v="Survivor Series 2026 teams",
             href="https://www.wrestlinginc.com/2311772/wwe-raw-tag-champs-penta-jevon-evans-opposing-teams-usa-mexico-survivor-series/"),
        dict(k="Heavy", v="October 26, 2026 WWE title match",
             href="https://heavy.com/sports/pro-wrestling/jevon-evans-makes-history-on-raw/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/je-von-evans.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Je'Von Evans's real name?",
            a="Malachi Jeffers. He is from Greensboro, North Carolina, and wrestled on the "
              "independents as Kid Blacka Merica and Jay Malachi.",
            q_ld="What is Je'Von Evans's real name?",
            a_ld="Je'Von Evans's real name is Malachi Jeffers. He is from Greensboro, North Carolina."),
        dict(
            q="How young was Je'Von Evans when WWE signed him?",
            a="19. WWE signed him after a September 2023 tryout, and the signing was reported on "
              "November 14, 2023. He had debuted at 13 in 2018.",
            q_ld="How old was Je'Von Evans when he signed with WWE?",
            a_ld="Je'Von Evans was 19 when his WWE signing was reported on November 14, 2023."),
        dict(
            q="When did Je'Von Evans debut in NXT?",
            a="April 9, 2024, with a win over Scrypts. Three months later he was in the NXT "
              "Championship four-way at Heatwave.",
            q_ld="When was Je'Von Evans's NXT debut?",
            a_ld="Je'Von Evans made his NXT debut on April 9, 2024, defeating Scrypts."),
        dict(
            q="Was Je'Von Evans ever WWE Speed Champion?",
            a="No. He entered the 2024 Speed contender's tournament and beat Ashante \"Thee\" "
              "Adonis, then lost to Pete Dunne, who went on to challenge Andrade.",
            q_ld="Did Je'Von Evans hold the WWE Speed Championship?",
            a_ld="No. Je'Von Evans has never held the WWE Speed Championship. He lost to Pete "
                 "Dunne in the 2024 number one contender's tournament."),
        dict(
            q="Did Je'Von Evans win the NXT Championship?",
            a="No. He lost NXT title matches at Heatwave 2024 (a four-way Ethan Page won), "
              "Stand &amp; Deliver 2025 and Heatwave 2025 (both to Oba Femi).",
            q_ld="Has Je'Von Evans been NXT Champion?",
            a_ld="No. Je'Von Evans challenged for the NXT Championship three times, in 2024 and "
                 "2025, without winning it."),
        dict(
            q="What awards did Je'Von Evans win in NXT?",
            a="NXT's 2025 Male Superstar of the Year, and Match of the Year for the Stand &amp; "
              "Deliver triple threat. He also won the 2025 Men's Iron Survivor Challenge.",
            q_ld="What awards has Je'Von Evans won?",
            a_ld="Je'Von Evans was named 2025 NXT Male Superstar of the Year, was part of NXT's "
                 "2025 Match of the Year, and won the 2025 Men's Iron Survivor Challenge."),
        dict(
            q="When did Je'Von Evans join Raw?",
            a="Adam Pearce signed him to a Raw contract during a commercial break on January 5, "
              "2026. He beat Bravo Americano in his first Raw match on January 12.",
            q_ld="When did Je'Von Evans get called up to Raw?",
            a_ld="Je'Von Evans signed a WWE Raw contract on January 5, 2026."),
        dict(
            q="Did Je'Von Evans team with Penta and Dragon Lee against The Vision?",
            a="Yes, on Raw in Brooklyn on November 2, 2026. The Vision won when Bron Breakker "
              "speared Evans in mid-air.",
            q_ld="Who won Je'Von Evans, Penta and Dragon Lee vs The Vision?",
            a_ld="The Vision (Bron Breakker, Bronson Reed and Austin Theory) beat Je'Von Evans, "
                 "Penta and Dragon Lee on WWE Raw on November 2, 2026."),
        dict(
            q="Is Je'Von Evans a champion?",
            a="Yes. He and Penta beat Bron Breakker and Austin Theory for the World Tag Team "
              "Championship at Crown Jewel on November 7, 2026. It is his first WWE title.",
            q_ld="Is Je'Von Evans a WWE champion?",
            a_ld="As of November 16, 2026, Je'Von Evans is a WWE World Tag Team Champion with "
                 "Penta. They won the titles at Crown Jewel on November 7, 2026."),
        dict(
            q="Is Je'Von Evans at Survivor Series 2026?",
            a="Yes. Cody Rhodes picked him for Team USA against Team Mexico on November 28 in "
              "Houston. His tag partner Penta is on Team Mexico.",
            q_ld="What team is Je'Von Evans on at Survivor Series 2026?",
            a_ld="Je'Von Evans is on Cody Rhodes's Team USA at WWE Survivor Series on November "
                 "28, 2026, opposite Penta on Team Mexico."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Malachi Jeffers"),
        dict(label="From", value="Greensboro, North Carolina"),
        dict(label="Height", value="6&#8242;5&#8243;", sub="196 cm, as billed"),
        dict(label="Weight", value="180 lb", sub="82 kg &middot; as billed"),
        dict(label="Trained by", value="FSPW Academy &middot; LaBron Kozone &middot; New Jack"),
        dict(label="Debut", value="2018", sub="as Kid Blacka Merica, at 13"),
        dict(label="WWE signing", value="2023", sub="reported November 14, at 19"),
        dict(label="Finisher", value="OG Cutter", sub="double springboard cutter"),
        dict(label="Brand", value="Raw", sub="from January 5, 2026"),
        dict(label="Title", value="World Tag Team", sub="with Penta, from November 7, 2026"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="2004",
    bornplace="Greensboro, North Carolina, United States",
    nationality="United States",
    height_cm=196,
    weight_kg=82,
    ld=dict(
        alternateName=["Malachi Jeffers", "Jay Malachi", "Kid Blacka Merica"],
        award=["WWE World Tag Team Championship (with Penta, 2026)",
               "NXT Men's Iron Survivor Challenge (2025)",
               "NXT Male Superstar of the Year (2025)",
               "DPW Worlds Championship (2023)"],
        knowsAbout=["Professional wrestling", "WWE", "WWE NXT", "WWE Raw"],
        description="Je'Von Evans is an American professional wrestler signed to WWE's Raw "
                    "brand. Signed at 19 in 2023, he was NXT's 2025 Male Superstar of the Year "
                    "and won the World Tag Team Championship with Penta at Crown Jewel 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Je%27Von_Evans"],
    ),
)
