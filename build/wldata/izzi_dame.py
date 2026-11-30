# -*- coding: utf-8 -*-
"""Izzi Dame - dossier data.

Compiled November 30, 2026, from data/izzi-dame.md (every fact there carries a URL).
New page, nothing harvested. She won the NXT Women's North American Championship from
Zaria on November 24, 2026, and WWE.com calls her the first two-time champion. Wikipedia
stops in May 2026, so the second reign rests on WWE.com.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No star rating for any of her matches was verified.
  * No walk-out band. Her entrance theme was not verified.
  * No billed weight (not listed). No nickname, social links or video games (not verified).
  * A reported relationship (single source, unclear headline) is left off the page.
  * The November 24, 2026 finish sequence differs between two summaries of the same WWE.com
    page; only the running knee, which both name, is printed.
  * Record rows left out (prose only): Deadline 2025 against Tatum Paxley (no date), New
    Year's Evil 2026 against Paxley (sources conflict), July 28, 2026 against Lizzy Rain
    (result unverified).
  * Slot 5 is "factions": Kiana James, the D'Angelo Family and The Culling.
  * world_titles="0".
"""

ROWS = [
    dict(result="L", date="2023-05-19", promo="WWE", landmark=True,
         event="NXT live event", opponent="Lola Vice",
         stip="In-ring debut, as Franki Carissa", title=""),
    dict(result="L", date="2023-07-21", promo="WWE",
         event="NXT Level Up", opponent="Dani Palmer",
         stip="TV debut as Izzi Dame", title=""),
    dict(result="L", date="2023-10-03", promo="WWE",
         event="NXT", opponent="Kelani Jordan",
         stip="Women's Breakout Tournament first round", title=""),
    dict(result="W", date="2024-02-16", promo="WWE", landmark=True,
         event="NXT Level Up", opponent="Gigi Dolin",
         stip="First singles win, with Kiana James's help", title=""),
    dict(result="W", date="2024-03-12", promo="WWE", type="tag",
         event="NXT", opponent="Thea Hail & Fallon Henley",
         stip="With Kiana James", title=""),
    dict(result="L", date="2024-04-06", promo="WWE", type="tag",
         event="NXT Stand &amp; Deliver", opponent="Fallon Henley, Thea Hail & Kelani Jordan",
         stip="With Kiana James and Jacy Jayne", title=""),
    dict(result="L", date="2024-07-11", promo="TNA",
         event="TNA Impact", opponent="Jordynne Grace",
         stip="TNA debut", title="TNA Knockouts World Championship"),
    dict(result="W", date="2025-07-01", promo="WWE", type="tag",
         event="NXT", opponent="Zaria & Sol Ruca",
         stip="With Tatum Paxley, who joins The Culling", title=""),
    dict(result="L", date="2025-07-12", promo="WWE",
         event="NXT Great American Bash", opponent="Sol Ruca",
         stip="Title match", title="NXT Women's North American Championship"),
    dict(result="L", date="2025-07-13", promo="WWE", type="tag",
         event="Evolution 2025", opponent="20-woman battle royal field",
         stip="Eliminated first with Paxley, by Nia Jax", title=""),
    dict(result="W", date="2025-07-22", promo="WWE", type="tag",
         event="NXT", opponent="Hank, Tank, Zaria & Sol Ruca",
         stip="The Culling's first match as a full stable", title=""),
    dict(result="W", date="2026-01-06", promo="WWE", landmark=True,
         event="NXT New Year's Evil", opponent="Thea Hail",
         stip="Open challenge; her first title", title="NXT Women's North American Championship"),
    dict(result="L", date="2026-03-07", promo="WWE", landmark=True,
         event="NXT Vengeance Day", opponent="Tatum Paxley",
         stip="The 60-day reign ends", title="NXT Women's North American Championship"),
    dict(result="L", date="2026-03-17", promo="WWE",
         event="NXT", opponent="Tatum Paxley",
         stip="Steel cage rematch", title="NXT Women's North American Championship"),
    dict(result="W", date="2026-05-05", promo="WWE", type="tag",
         event="NXT", opponent="Lola Vice & Mr. Iguana",
         stip="Mixed tag, with Niko Vance", title=""),
    dict(result="L", date="2026-05-26", promo="WWE",
         event="NXT", opponent="Lola Vice",
         stip="Vice retains", title="NXT Women's Championship"),
    dict(result="L", date="2026-07-14", promo="WWE", type="tag",
         event="NXT", opponent="Zaria, Lizzy Rain & Nikkita Lyons",
         stip="Four-way; Zaria retains by pinning Lyons", title="NXT Women's North American Championship"),
    dict(result="W", date="2026-10-31", promo="WWE",
         event="NXT Halloween Havoc", opponent="Zaria",
         stip="Non-title; Busaiku Knee", title=""),
    dict(result="W", date="2026-11-24", promo="WWE", landmark=True,
         event="NXT", opponent="Zaria",
         stip="Running knee; the first woman to hold this title twice",
         title="NXT Women's North American Championship"),
]

DATA = dict(
    slug="izzi-dame",
    name="Izzi Dame",
    realname="Franki Carissa Strefling",
    epithet="Two-Time North American Champion",
    hook="Record & Titles",
    art="izzi-dame",

    meta_desc=("Izzi Dame: Eastern Michigan volleyball player turned NXT heel, Kiana James's partner, "
               "the Culling member who turned on Tatum Paxley, and the first woman to win the NXT "
               "Women's North American Championship twice. Sourced record and titles."),
    og_desc=("Fall 2022 rookie, The Culling, two NXT Women's North American title reigns, the second "
             "won from Zaria on November 24, 2026. Sourced record and timeline."),
    tw_desc="Izzi Dame: first two-time NXT Women's North American Champion, ex-volleyball player, The Culling.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2023",
    height_imp="5&#8242;10&#8243;",
    world_titles="0",
    vitals_tagline="Buchanan, Michigan",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="NA", title="Dame wins the North American title again", sub="NXT, November 24, 2026",
             tag="Read", href="https://www.wwe.com/shows/wwenxt/2026-11-24/results"),
        dict(ic="NA", title="NXT Women's North American title history", sub="Her first reign, 2026",
             tag="Read", href="https://en.wikipedia.org/wiki/NXT_Women%27s_North_American_Championship"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Izzi_Dame"),
        dict(ic="WZ", title="WrestleZone report", sub="The November 24 title change",
             tag="Read", href="https://www.wrestlezone.com/news/1674311-izzi-dame-beats-zaria-wins-nxt-womens-north-american-champion"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Franki Carissa &middot; Izzi Dame &middot; The Culling",
    hero_tag="Buchanan, Michigan &middot; <em>NXT &middot; 2023&ndash;present</em>",
    now_label="NOW",
    now_bold="NXT, Women's North American Champion",
    now_tail=(" &middot; beat Zaria on November 24, 2026, the first woman to win the title twice"),
    hstats=[
        dict(value="2",   x=True,  label="North American reigns"),
        dict(value="1st", x=False, label="Two-time N.A. champion"),
        dict(value="60",  x=False, label="Day first reign"),
        dict(value="109", x=False, label="PWI Women's 250, 2025"),
    ],
    ghost_link="From the Eastern Michigan volleyball court to two NXT title reigns",
    vlabel="Est. 2023 &middot; Buchanan, MI",
    mono="ID",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Izzi Dame</b> is the first woman to hold the NXT Women's North American Championship "
        "twice. She won it from Thea Hail at New Year's Evil on January 6, 2026, lost it to Tatum "
        "Paxley that March, and won it back from Zaria on NXT on November 24, 2026. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">NXT Women&rsquo;s North American Champion, January 2026 and November 2026</span></span>'
        "WWE.com reported no interference in the second win. She finished Zaria with a running knee.",

        "She was born Franki Carissa Strefling on July 13, 1999, in Buchanan, Michigan. She played "
        "volleyball at Eastern Michigan University, earned a business management degree, and played "
        "professionally. WWE named her in its Fall 2022 Rookie Class on November 10, 2022. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">60</span>'
        '<span class="pull-cap">days, her first North American title reign, January 6 to March 7, 2026</span></span>'
        "She debuted as Franki Carissa on May 19, 2023 and became Izzi Dame that July.",

        "Two points that get lost. First, her best-known moment came in someone else's match. She "
        "turned on her Culling partner Tatum Paxley at Gold Rush on November 18, 2025, which cost "
        "Paxley the NXT Women's title. Second, her first title reign is 60 days by date math, but "
        "Wikipedia's table recognizes 59.",

        "She turned heel at Deadline 2023 by helping Kiana James beat Roxanne Perez, and the two "
        "teamed until the 2024 draft. In February 2025 she turned on Tony D'Angelo and sided with "
        "Shawn Spears, and she joined his group The Culling. She brought Paxley into it in July "
        "2025. In 2026 she feuded with Lola Vice and lost an NXT Women's title match to her on May 26.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE", "TNA"],
        promo_labels={"WWE": "NXT", "TNA": "TNA"},
        stats=[
            ("2&times;", "NXT Women's N.A."),
            ("1st", "Two-time N.A. champ"),
            ("2022", "Rookie Class"),
            ("2023", "Debut"),
            ("2024", "TNA title shot"),
            ("2026", "Two title wins"),
        ],
        lead=("Nineteen documented bouts. This is a highlight set, not a career count: her debut, "
              "every title match found, and the tag work with Kiana James and The Culling. Only bouts "
              "with a sourced date and opponent are listed. No career win-loss total is published "
              "because none was verified. Filter by match type, tap a column header to sort, and turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "North American reigns"),
            ("60", "Days, first reign"),
            ("6", "Days, second reign, Nov. 30"),
            ("1st", "Woman to hold it twice"),
        ],
        lead=("Her title history. The first reign's length is computed from sourced dates; Wikipedia "
              "recognizes one day fewer."),
        rows=[
            dict(ic="NA", name="NXT Women's North American Championship", count="2",
                 sub="January 6 &ndash; March 7, 2026 (<b>60 days</b>), won from Thea Hail in an open "
                     "challenge at New Year's Evil, lost to Tatum Paxley at Vengeance Day &middot; "
                     "November 24, 2026, won from Zaria on NXT, reigning"),
            dict(ic="P", name="PWI Women's 250", count="2025",
                 sub="Ranked No. 109"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions &amp; Partners",
        lead="A partner, a family she betrayed, and the stable that made her.",
        cards=[
            dict(era="NXT &middot; 2023&ndash;2024",
                 name="Dame and Kiana James",
                 members="Izzi Dame, Kiana James",
                 desc="Formed at Deadline 2023 when Dame helped James beat Roxanne Perez in a cage. They "
                      "teamed until the 2024 draft sent James to Raw."),
            dict(era="NXT &middot; 2025",
                 name="The D'Angelo Family",
                 members="Tony D'Angelo, Channing Lorenzo, Adriana Rizzo, Luca Crusifino, Izzi Dame",
                 desc="She joined early in 2025 and turned on D'Angelo on February 11 to side with "
                      "Shawn Spears."),
            dict(era="NXT &middot; 2025&ndash;2026",
                 name="The Culling",
                 members="Shawn Spears, Izzi Dame, Brooks Jensen, Niko Vance",
                 desc="Spears's stable. Tatum Paxley joined in July 2025 and was thrown out after Dame "
                      "turned on her in November. Vance was her partner in a May 2026 mixed tag win."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Two ring names: <b>Franki Carissa</b> for one live event, <b>Izzi Dame</b> since July 2023.",
        cards=[
            dict(mono="FC", era="NXT &middot; 2023", name="Franki Carissa",
                 desc="Her first and middle names. She used it for her debut, a loss to Lola Vice at a "
                      "live event on May 19, 2023."),
            dict(mono="ID", era="NXT &middot; 2023&ndash;2024", name="Izzi Dame",
                 desc="Debuted on Level Up on July 21, 2023. A heel from Deadline 2023 beside Kiana James."),
            dict(mono="ID", era="NXT &middot; 2025&ndash;present", name="The Culling",
                 desc="Spears's enforcer, Paxley's betrayer, and a two-time North American Champion."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From college volleyball to two NXT title reigns.",
        rows=[
            dict(year="2022", title="Rookie Class",
                 desc="WWE names her in the Fall 2022 Rookie Class on November 10."),
            dict(year="2023", title="Debut",
                 desc="Debuts as Franki Carissa on May 19. Debuts on Level Up as Izzi Dame July 21. "
                      "Helps Kiana James beat Roxanne Perez at Deadline in December."),
            dict(year="2024", title="With Kiana James, and TNA",
                 desc="Gets her first singles win over Gigi Dolin on February 16. Loses a six-woman tag at "
                      "Stand &amp; Deliver April 6. Challenges Jordynne Grace for TNA's Knockouts title on "
                      "July 11."),
            dict(year="2025", title="The Culling",
                 desc="Turns on Tony D'Angelo on February 11 and joins Shawn Spears. Brings Tatum Paxley "
                      "into The Culling on July 1. Loses a title match to Sol Ruca July 12. Turns on "
                      "Paxley at Gold Rush on November 18."),
            dict(year="2026", title="Two-time North American Champion",
                 desc="Wins the North American title from Thea Hail January 6. Loses it to Paxley March 7 "
                      "and the cage rematch March 17. Loses an NXT Women's title match to Lola Vice May "
                      "26. Beats Zaria in a non-title match at Halloween Havoc on October 31 and takes her title "
                      "on November 24."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Partners and opponents who shaped her record.",
        cards=[
            dict(name="Tatum Paxley",
                 desc="Her Culling partner in 2025. Dame turned on her at Gold Rush. Paxley took the "
                      "North American title from her in March 2026 and won the cage rematch."),
            dict(name="Zaria",
                 desc="Lost a tag match to Dame and Paxley in July 2025 and kept her title in a July 2026 "
                      "four-way Dame was in. Dame beat her at Halloween Havoc and took the title on November 24, 2026."),
            dict(name="Lola Vice",
                 desc="Beat Dame in her debut match in 2023. Their 2026 feud ended with Vice retaining the "
                      "NXT Women's title on May 26."),
            dict(name="Roxanne Perez",
                 desc="A backstage brawl in November 2023 led to Dame's heel turn at Perez's expense at "
                      "Deadline."),
            dict(name="Thea Hail",
                 desc="Lost to Dame and James in March 2024. Dame won her first title from Hail on January "
                      "6, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media",
        lead="A short list. Only what was verified is here.",
        rows=[
            dict(when="2023", title="NXT Level Up", kind="TV",
                 desc="Her TV debut as Izzi Dame, July 21, 2023."),
            dict(when="2024", title="NXT Level Up", kind="TV",
                 desc="Her first singles win, over Gigi Dolin, February 16, 2024."),
            dict(when="2024", title="TNA Impact", kind="TV",
                 desc="Her TNA debut, a Knockouts title match with Jordynne Grace, July 11, 2024."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Firsts and records, stated the way the sources state them.",
        stats=[
            ("1st", "Two-time N.A. champion"),
            ("2", "Title wins in 2026"),
            ("109", "PWI Women's 250, 2025"),
        ],
        rows=[
            dict(name="First two-time NXT Women's North American Champion",
                 sub="WWE.com's description of her November 24, 2026 win over Zaria."),
            dict(name="First title, from an open challenge",
                 sub="Answered Thea Hail's open challenge at New Year's Evil, January 6, 2026."),
            dict(name="Fall 2022 WWE Rookie Class",
                 sub="Signed out of Eastern Michigan volleyball, announced November 10, 2022."),
            dict(name="PWI Women's 250",
                 sub="No. 109 in 2025."),
        ],
        footnote=("No career win-loss total is published. None was verified. Height is a billed figure "
                  "from Wikipedia; no billed weight was found. The second reign rests on WWE.com because "
                  "Wikipedia stops in May 2026."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Izzi_Dame"),
        dict(k="WWE.com", v="NXT results, November 24, 2026",
             href="https://www.wwe.com/shows/wwenxt/2026-11-24/results"),
        dict(k="Wikipedia", v="NXT Women's North American Championship history",
             href="https://en.wikipedia.org/wiki/NXT_Women%27s_North_American_Championship"),
        dict(k="WrestleZone", v="Dame beats Zaria",
             href="https://www.wrestlezone.com/news/1674311-izzi-dame-beats-zaria-wins-nxt-womens-north-american-champion"),
        dict(k="PWMania", v="Dame wins the title on NXT",
             href="https://www.pwmania.com/izzi-dame-wins-nxt-womens-north-american-championship-on-wwe-nxt"),
        dict(k="Wikipedia", v="Tatum Paxley, for the Gold Rush turn",
             href="https://en.wikipedia.org/wiki/Tatum_Paxley"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Izzi Dame the NXT Women's North American Champion?",
            a="Yes. She beat Zaria for it on NXT on November 24, 2026. It is her second reign.",
            q_ld="Is Izzi Dame the NXT Women's North American Champion?",
            a_ld="Yes. Izzi Dame won the NXT Women's North American Championship from Zaria on NXT on "
                 "November 24, 2026, her second reign."),
        dict(
            q="Is Izzi Dame the first two-time Women's North American Champion?",
            a="Yes, according to WWE.com. No other woman had held the title twice before her November 24, "
              "2026 win.",
            q_ld="Who is the first two-time NXT Women's North American Champion?",
            a_ld="Izzi Dame became the first two-time NXT Women's North American Champion on November 24, "
                 "2026, according to WWE.com."),
        dict(
            q="How did Izzi Dame win her first title?",
            a="She answered Thea Hail's open challenge at New Year's Evil on January 6, 2026 and won the "
              "North American title. She held it 60 days, until Tatum Paxley beat her at Vengeance Day on "
              "March 7.",
            q_ld="When did Izzi Dame first win the NXT Women's North American Championship?",
            a_ld="Izzi Dame first won the NXT Women's North American Championship from Thea Hail on January "
                 "6, 2026 and held it until March 7, 2026."),
        dict(
            q="Why did Izzi Dame turn on Tatum Paxley?",
            a="She turned on her Culling partner during Paxley's NXT Women's title rematch with Jacy Jayne "
              "at Gold Rush on November 18, 2025. Paxley lost the title and was thrown out of the group.",
            q_ld="When did Izzi Dame betray Tatum Paxley?",
            a_ld="Izzi Dame turned on Tatum Paxley at NXT Gold Rush on November 18, 2025, costing Paxley "
                 "the NXT Women's Championship."),
        dict(
            q="Who is in The Culling?",
            a="Shawn Spears, Izzi Dame, Brooks Jensen and Niko Vance. Tatum Paxley was a member from July "
              "to November 2025.",
            q_ld="Who are the members of The Culling in WWE NXT?",
            a_ld="The Culling is Shawn Spears, Izzi Dame, Brooks Jensen and Niko Vance. Tatum Paxley was "
                 "a member in 2025."),
        dict(
            q="What is Izzi Dame's real name?",
            a="Franki Carissa Strefling. She was born July 13, 1999, in Buchanan, Michigan, and debuted as "
              "Franki Carissa.",
            q_ld="What is Izzi Dame's real name?",
            a_ld="Izzi Dame's real name is Franki Carissa Strefling. She was born on July 13, 1999 in "
                 "Buchanan, Michigan."),
        dict(
            q="Did Izzi Dame play volleyball?",
            a="Yes. She played for Eastern Michigan University and then professionally before WWE signed "
              "her in its Fall 2022 Rookie Class.",
            q_ld="What sport did Izzi Dame play before WWE?",
            a_ld="Izzi Dame played volleyball at Eastern Michigan University and professionally before "
                 "signing with WWE in 2022."),
        dict(
            q="Has Izzi Dame wrestled in TNA?",
            a="Once that was verified. She challenged Jordynne Grace for the TNA Knockouts World "
              "Championship on Impact on July 11, 2024 and lost.",
            q_ld="Has Izzi Dame wrestled for TNA?",
            a_ld="Yes. Izzi Dame challenged Jordynne Grace for the TNA Knockouts World Championship on TNA "
                 "Impact on July 11, 2024."),
        dict(
            q="How tall is Izzi Dame?",
            a="She is billed at 5 feet 10 inches, from Buchanan, Michigan. No billed weight was found.",
            q_ld="How tall is Izzi Dame?",
            a_ld="Izzi Dame is billed at 5 ft 10 in (178 cm)."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Franki Carissa Strefling"),
        dict(label="Born", value="July 13, 1999", sub="Buchanan, Michigan &middot; age 27"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm (billed)"),
        dict(label="College", value="Eastern Michigan", sub="volleyball, business management degree"),
        dict(label="WWE signing", value="November 10, 2022", sub="Fall 2022 Rookie Class"),
        dict(label="Debut", value="May 19, 2023", sub="as Franki Carissa"),
        dict(label="Won with", value="Running knee", sub="November 24, 2026"),
        dict(label="Status", value="Women's N.A. Champion", sub="NXT &middot; second reign"),
        dict(label="Also known as", value="Franki Carissa"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1999-07-13",
    bornplace="Buchanan, Michigan, United States",
    nationality="United States",
    height_cm=178,
    ld=dict(
        alternateName=["Franki Carissa"],
        award=["NXT Women's North American Championship (2 reigns, current as of November 2026)",
               "PWI Women's 250 No. 109 (2025)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT", "Volleyball"],
        description="Izzi Dame, born Franki Carissa Strefling, is an American professional wrestler "
                    "signed to WWE's NXT brand. On November 24, 2026 she became the first two-time NXT "
                    "Women's North American Champion.",
        sameAs=["https://en.wikipedia.org/wiki/Izzi_Dame"],
    ),
)
