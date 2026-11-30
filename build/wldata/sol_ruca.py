# -*- coding: utf-8 -*-
"""Sol Ruca - dossier data.

Compiled November 30, 2026, FROM data/sol-ruca.md (every claim is sourced
there). New page: no old page to harvest. Status was searched, not recalled: as
of 2026-11-30 she is on Raw without a title. Her last verified match is the
women's Money in the Bank ladder match on October 10, 2026 (Fightful). A
November 11, 2026 Raw backstage segment had her challenge Lyra Valkyria
(Wrestling Inc); no match from it was verified.

Brief premise: the brief called her the current NXT Women's North American
Champion. That ended October 25, 2025. The page says so and treats the Women's
Intercontinental Championship (May 31 to July 27, 2026) as her latest title.
The ZaRuca team with Zaria is verified (Wikipedia, WWE.com).

Sections and deliberate omissions:
  * No Signature section: no sourced star ratings for her matches.
  * No walk-out theme band: her entrance theme was not verified.
  * No world_titles in the identity bar: she has held no world title.
  * No career win-loss total; record.total is the honest row count.
  * Media is a single honest row: video games, podcast and social handles were
    not verified.
  * No rows for: the October 17, 2025 tag match where she was hurt (result not
    sourced), SNME XLII and the December 2025 Iron Survivor (no dates), the
    February 2026 TNA Knockouts tag match (no date or result), the March 17,
    2026 triple threat (headline only), the TNA no-contest with Jordynne Grace
    (no date).
  * Speed title row uses the April 16, 2025 air date (taped April 11).
  * Reign lengths printed: 189 (North American, Wikipedia and date math; one
    source says 190), 195 (Speed, Wikipedia), 57 (IC, date math; Fightful
    says 58).
  * Slot 10 is "feats".
"""

ROWS = [
    # ---- NXT 2022-2024
    dict(result="L", date="2022-07-15", promo="NXT", landmark=True,
         event="NXT Level Up", opponent="Kiana James",
         stip="Singles. Television debut", title=""),
    dict(result="W", date="2024-04-02", promo="NXT",
         event="NXT", opponent="Blair Davenport",
         stip="Singles, after her return from an ACL tear", title=""),
    dict(result="W", date="2024-04-16", promo="NXT",
         event="NXT Spring Breakin'", opponent="Blair Davenport",
         stip="Beach Brawl, no disqualification", title=""),
    dict(result="W", date="2024-06-25", promo="NXT",
         event="NXT", opponent="Arianna Grace",
         stip="Singles. Earned a title shot", title=""),
    dict(result="L", date="2024-07-07", promo="NXT",
         event="Heatwave", opponent="Kelani Jordan",
         stip="Singles challenge", title="NXT Women's North American Championship"),
    dict(result="L", date="2024-12-07", promo="NXT", type="tag",
         event="Deadline", opponent="Women's Iron Survivor field",
         stip="Iron Survivor Challenge, won by Giulia", title=""),
    # ---- ZaRuca and the double reign
    dict(result="W", date="2025-02-04", promo="NXT", type="tag",
         event="NXT", opponent="Tatum Paxley & Gigi Dolin",
         stip="Tag, with Zaria. First ZaRuca win", title=""),
    dict(result="W", date="2025-03-04", promo="NXT", type="tag",
         event="NXT", opponent="Chelsea Green & Piper Niven",
         stip="Tag, with Zaria", title=""),
    dict(result="L", date="2025-03-18", promo="NXT",
         event="NXT", opponent="Chelsea Green",
         stip="Singles challenge", title="Women's United States Championship"),
    dict(result="W", date="2025-04-16", promo="WWE", landmark=True,
         event="WWE Speed (taped April 11)", opponent="Candice LeRae",
         stip="Singles, after winning the No. 1 contender tournament",
         title="WWE Women's Speed Championship"),
    dict(result="W", date="2025-04-19", promo="NXT", landmark=True, type="tag",
         event="Stand & Deliver", opponent="Ladder match field (Zaria, Izzi Dame, Thea Hail, Lola Vice and more)",
         stip="Six-woman ladder match for the vacant title",
         title="NXT Women's North American Championship"),
    dict(result="L", date="2025-07-13", promo="WWE", type="tag",
         event="Evolution", opponent="Raquel Rodriguez & Roxanne Perez (c), Charlotte Flair & Alexa Bliss, Asuka & Kairi Sane",
         stip="Four-way tag, with Zaria. Rodriguez pinned her",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2025-11-18", promo="NXT", landmark=True,
         event="Gold Rush", opponent="Blake Monroe",
         stip="Zaria threw in the towel. First loss after an unbeaten run",
         title="NXT Women's North American Championship"),
    dict(result="L", date="2025-12-23", promo="NXT",
         event="NXT", opponent="Chelsea Green",
         stip="Alba Fyre and Ethan Page interfered", title="Women's United States Championship"),
    dict(result="L", date="2026-01-31", promo="WWE", type="tag",
         event="Royal Rumble 2026", opponent="Women's Royal Rumble field",
         stip="Final three, eliminated by Tiffany Stratton", title=""),
    # ---- the split
    dict(result="W", date="2026-04-04", promo="NXT", landmark=True,
         event="Stand & Deliver", opponent="Zaria",
         stip="Singles. Three Sol Snatchers", title=""),
    dict(result="L", date="2026-04-20", promo="WWE", landmark=True,
         event="Raw", opponent="Liv Morgan",
         stip="Non-title. Raw debut; Zaria attacked her at ringside", title=""),
    dict(result="L", date="2026-04-21", promo="NXT",
         event="NXT Revenge", opponent="Zaria",
         stip="Last Woman Standing, 16:24. Her last NXT match", title=""),
    # ---- Raw
    dict(result="W", date="2026-05-23", promo="WWE",
         event="Saturday Night's Main Event", opponent="Becky Lynch",
         stip="Won by disqualification", title=""),
    dict(result="W", date="2026-05-31", promo="WWE", landmark=True,
         event="Clash in Italy", opponent="Becky Lynch",
         stip="Reversed the Manhandle Slam into the Sol Snatcher",
         title="Women's Intercontinental Championship"),
    dict(result="W", date="2026-06-08", promo="WWE",
         event="Raw", opponent="Lyra Valkyria",
         stip="First defense", title="Women's Intercontinental Championship"),
    dict(result="W", date="2026-07-06", promo="WWE",
         event="Raw", opponent="Raquel Rodriguez",
         stip="Retained; Iyo Sky held off The Judgment Day",
         title="Women's Intercontinental Championship"),
    dict(result="L", date="2026-07-27", promo="WWE", landmark=True,
         event="Raw", opponent="Raquel Rodriguez",
         stip="Roxanne Perez blocked the Sol Snatcher. The 57-day reign ends",
         title="Women's Intercontinental Championship"),
    dict(result="L", date="2026-08-31", promo="WWE",
         event="Raw", opponent="Raquel Rodriguez",
         stip="Rematch. Lyra Valkyria intercepted her",
         title="Women's Intercontinental Championship"),
    dict(result="W", date="2026-09-07", promo="WWE", type="tag",
         event="Raw", opponent="Lyra Valkyria & Maxxine Dupri",
         stip="Triple threat Money in the Bank qualifier", title=""),
    dict(result="L", date="2026-10-10", promo="WWE", type="tag",
         event="Money in the Bank", opponent="Ladder match field",
         stip="Six-woman ladder match won by Tiffany Stratton", title=""),
]

DATA = dict(
    slug="sol-ruca",
    name="Sol Ruca",
    realname="Calyx Harmony Hampton",
    epithet="The Sol Snatcher",
    hook="Record & Titles",
    art="sol-ruca",

    meta_desc=("Sol Ruca: record 189-day NXT Women's North American reign, record 195-day Women's Speed "
               "reign, WWE Women's Intercontinental Champion in 2026, and ZaRuca with Zaria. Full "
               "sourced record, titles and career."),
    og_desc=("From college tumbling to the Sol Snatcher, two record NXT-era reigns, a Raw call-up and "
             "the Women's Intercontinental title. Sourced record, titles and career."),
    tw_desc="Sol Ruca: NXT Women's North American, Women's Speed and Women's Intercontinental Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2022",
    height_imp="5&#8242;9&#8243;",
    weight_lb="139",
    vitals_tagline="The Sol Snatcher",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="CI", title="Clash in Italy, May 31, 2026", sub="WWE.com results: the IC title win",
             tag="Read", href="https://www.wwe.com/shows/wwe-clash-in-italy/wwe-clash-in-italy-2026/results"),
        dict(ic="SD", title="Stand &amp; Deliver 2025", sub="Fightful: the North American title ladder match",
             tag="Read", href="https://www.fightful.com/?p=225719"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Sol_Ruca"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="ZaRuca &middot; Raw &middot; The Sol Snatcher",
    hero_tag="Ontario, California &middot; billed from Honolulu &middot; <em>NXT &middot; WWE &middot; 2022&ndash;present</em>",
    now_label="NOW",
    now_bold="Raw",
    now_tail=(" &middot; no title; lost the Money in the Bank ladder match on October 10, 2026, and "
              "challenged Lyra Valkyria in November"),
    hstats=[
        dict(value="195", x=False, label="Day Speed title reign"),
        dict(value="189", x=False, label="Day North American reign"),
        dict(value="57",  x=False, label="Day Women's IC reign"),
        dict(value="3",   x=False, label="Singles titles"),
    ],
    ghost_link="From the Oregon tumbling team to the Women's Intercontinental title",
    vlabel="Est. 2022 &middot; Honolulu, Hawaii",
    mono="SR",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Sol Ruca</b> held two titles at once in 2025 and set the length record for both. She won "
        "the WWE Women's Speed Championship from Candice LeRae in April 2025. On April 19 she pulled "
        "down the NXT Women's North American Championship in a ladder match at Stand &amp; Deliver. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">189</span>'
        '<span class="pull-cap">days as NXT Women&rsquo;s North American Champion, April 19 to October 25, 2025</span></span>'
        "The Speed reign lasted 195 days and the North American reign 189. Both are records. On Raw she "
        "beat Becky Lynch for the Women's Intercontinental Championship at Clash in Italy on May 31, "
        "2026.",

        "She was born Calyx Harmony Hampton in Ontario, California, on August 26, 1999. She competed in "
        "acrobatics and tumbling at the University of Oregon and signed with WWE in March 2022 with no "
        "wrestling experience. Her finisher, a springboard front-flip cutter called the Sol Snatcher, "
        "went viral and won Finisher of the Year from Fightful and Pro Wrestling Illustrated in 2025. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2023</span>'
        '<span class="pull-cap">PWI Rookie of the Year, the year an ACL tear cost her most of the season</span></span>'
        "She tore her ACL in April 2023 and returned at Roadblock on March 5, 2024.",

        "Two points to get right. The North American reign did not end with a loss by Ruca. She hurt "
        "her left knee on October 17, 2025, and her partner Zaria defended the title for her at "
        "Halloween Havoc, where Blake Monroe pinned Zaria. Ruca also gave up the Speed title that month "
        "rather than let Zaria defend it.",

        "She and Zaria teamed as ZaRuca from late 2024. Zaria threw in the towel at Gold Rush in "
        "November 2025 and turned on her outright on February 24, 2026. Ruca beat her at Stand &amp; "
        "Deliver on April 4, 2026, then lost a Last Woman Standing match to her on April 21. She made "
        "her Raw debut on April 20. Raquel Rodriguez took the IC title from her on July 27, 2026, after "
        "57 days. As of November 30, 2026 she is on Raw without a title.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NXT", "WWE"],
        promo_labels={"NXT": "NXT", "WWE": "WWE"},
        stats=[
            ("1&times;", "Women's IC"),
            ("1&times;", "North American"),
            ("1&times;", "Women's Speed"),
            ("195", "Record Speed days"),
            ("189", "Record NA days"),
            ("2026", "Royal Rumble final three"),
        ],
        lead=("Twenty-six documented bouts. This is a highlight set, not a career count: her television "
              "debut, title changes and defenses, the ZaRuca tag wins, the matches with Zaria after the "
              "split, and her most recent match. Only bouts with a sourced date, opponent and result are "
              "listed. No career win-loss total is published because none was verified. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3", "Singles titles"),
            ("441", "Combined title days"),
            ("2025", "Finisher of the Year"),
            ("2023", "PWI Rookie of the Year"),
        ],
        lead=("Three singles titles in two years. Reign lengths come from the sources and match the date "
              "math, except where noted in the research file."),
        rows=[
            dict(ic="I", name="WWE Women's Intercontinental Championship", count="1",
                 sub="May 31 &ndash; July 27, 2026 &middot; won from Becky Lynch at Clash in Italy, lost to "
                     "Raquel Rodriguez on Raw &middot; <b>57 days</b> &middot; defended against Lyra "
                     "Valkyria and Rodriguez"),
            dict(ic="N", name="NXT Women's North American Championship", count="1",
                 sub="April 19 &ndash; October 25, 2025 &middot; won a six-woman ladder match at Stand "
                     "&amp; Deliver, ended when Blake Monroe pinned her stand-in Zaria at Halloween Havoc "
                     "&middot; <b>189 days, a record</b>"),
            dict(ic="S", name="WWE Women's Speed Championship", count="1",
                 sub="Won from Candice LeRae, aired April 16, 2025 &middot; relinquished in October 2025 "
                     "&middot; <b>195 days, a record</b>"),
            dict(ic="T", name="Tournaments", count="1",
                 sub="Women's Speed Championship No. 1 contender tournament, March 26 &ndash; April 16, 2025"),
            dict(ic="Y", name="Honors", count="4",
                 sub="PWI Rookie of the Year 2023 &middot; Fightful and PWI Finisher of the Year 2025 for "
                     "the Sol Snatcher &middot; NXT Year-End Award twice"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="One partnership, and it defined her NXT run from both sides.",
        cards=[
            dict(era="NXT &middot; 2024&ndash;2026",
                 name="ZaRuca",
                 members="Sol Ruca, Zaria",
                 desc="Formed after Deadline 2024. They beat Chelsea Green and Piper Niven on March 4, "
                      "2025 and challenged for the WWE Women's Tag Team titles at Evolution. Zaria threw "
                      "in the towel at Gold Rush in November 2025 and turned on her on February 24, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One ring name since 2022. The character moved from NXT underdog to Raw champion.",
        cards=[
            dict(mono="SR", era="NXT &middot; 2022&ndash;2024", name="Sol Ruca",
                 desc="A tumbler with no prior matches, billed from Honolulu. Lost an ACL year in 2023 "
                      "and came back with the Sol Snatcher."),
            dict(mono="ZR", era="NXT &middot; 2024&ndash;2026", name="Sol Ruca, ZaRuca",
                 desc="Half of the team with Zaria and a double champion in 2025, then the wronged "
                      "partner in a feud that ran into 2026."),
            dict(mono="RW", era="Raw &middot; 2026&ndash;present", name="Sol Ruca, Raw",
                 desc="Called up in April 2026. Women's Intercontinental Champion for 57 days and a "
                      "Money in the Bank entrant."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From college tumbling to a Raw title in four years.",
        rows=[
            dict(year="1999", title="Born in Ontario, California",
                 desc="Born Calyx Harmony Hampton on August 26. Her father, Paul A. Hampton, is a musician."),
            dict(year="2017", title="Oregon",
                 desc="Finishes high school in Upland, California, and studies human physiology at the "
                      "University of Oregon, competing in acrobatics and tumbling."),
            dict(year="2022", title="WWE signing",
                 desc="Signs in March, wrestles her first live event on June 24, and debuts on NXT Level "
                      "Up on July 15, losing to Kiana James."),
            dict(year="2023", title="ACL tear",
                 desc="Ruptures her ACL in April and has surgery. Named PWI Rookie of the Year."),
            dict(year="2024", title="The return",
                 desc="Returns at Roadblock on March 5, loses to Kelani Jordan for the North American title "
                      "at Heatwave on July 7, and forms ZaRuca with Zaria after Deadline in December."),
            dict(year="2025", title="Two belts, two records",
                 desc="Wins the Speed title in April and the North American title at Stand &amp; Deliver "
                      "on April 19. Hurts her knee October 17. Zaria loses the North American title for "
                      "her on October 25 and throws in the towel at Gold Rush on November 18."),
            dict(year="2026", title="Betrayal and Raw",
                 desc="Reaches the Royal Rumble final three. Zaria turns on her February 24. Debuts on Raw "
                      "April 20, wins the IC title May 31, loses it July 27, and qualifies for Money in "
                      "the Bank September 7."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The women who shaped her record.",
        cards=[
            dict(name="Zaria",
                 desc="Partner from 2024, then the betrayal in February 2026. Ruca won at Stand &amp; "
                      "Deliver; Zaria won the Last Woman Standing match and cost her the Raw debut."),
            dict(name="Raquel Rodriguez",
                 desc="Three IC title matches in 2026. Ruca retained on July 6, then lost the title on July "
                      "27 and the rematch on August 31."),
            dict(name="Becky Lynch",
                 desc="Ruca beat her by disqualification on May 23, 2026, and for the IC title eight days "
                      "later."),
            dict(name="Blake Monroe",
                 desc="Took the North American title from Zaria in Ruca's place and beat Ruca at Gold Rush "
                      "when Zaria threw in the towel."),
            dict(name="Chelsea Green",
                 desc="Beat her twice for the Women's U.S. title, on March 18 and December 23, 2025."),
            dict(name="Lyra Valkyria",
                 desc="Lost to Ruca in her first IC defense, cost her the August 31 rematch, and lost the "
                      "September 7 qualifier to her."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Her media credits were not verified this pass. One verified appearance is listed.",
        rows=[
            dict(when="2023", title="WrestleMania 39", kind="Event",
                 desc="Appeared on Night 1 in a Cinnamoji costume, shortly before her ACL injury."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Marks stated the way the sources state them.",
        stats=[
            ("195", "Day Speed reign"),
            ("189", "Day NA reign"),
            ("2025", "Finisher of the Year"),
        ],
        rows=[
            dict(name="Longest WWE Women's Speed Championship reign",
                 sub="195 days, from the April 2025 win over Candice LeRae."),
            dict(name="Longest NXT Women's North American Championship reign",
                 sub="189 days, April 19 to October 25, 2025."),
            dict(name="Double champion",
                 sub="Held the Speed and North American titles at the same time from April 19, 2025."),
            dict(name="Finisher of the Year, 2025",
                 sub="The Sol Snatcher, named by both Fightful and Pro Wrestling Illustrated."),
            dict(name="Royal Rumble final three",
                 sub="In her first women's Royal Rumble, January 31, 2026. Tiffany Stratton eliminated her."),
        ],
        footnote=("No career win-loss total is published. None was verified. Height and weight are "
                  "billed figures. One source gives 190 days for the North American reign; the page "
                  "follows the date math."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Sol_Ruca"),
        dict(k="Fightful", v="Wins the North American title at Stand & Deliver 2025",
             href="https://www.fightful.com/?p=225719"),
        dict(k="Wrestling Inc", v="Halloween Havoc 2025: Zaria loses the title in her place",
             href="https://www.wrestlinginc.com/2007215/wwe-halloween-havoc-2025-blake-monroe-womens-north-american-title-zaria-sol-ruca"),
        dict(k="Wrestling Inc", v="Gold Rush 2025: Zaria throws in the towel",
             href="https://www.wrestlinginc.com/2030658/zaria-costs-sol-ruca-wwe-nxt-na-womens-title-gold-rush"),
        dict(k="WWE.com", v="Clash in Italy 2026: wins the Women's IC title",
             href="https://www.wwe.com/shows/wwe-clash-in-italy/wwe-clash-in-italy-2026/results"),
        dict(k="Fightful", v="Loses the IC title to Raquel Rodriguez, July 27, 2026",
             href="https://www.fightful.com/?p=318713"),
        dict(k="Fightful", v="Money in the Bank 2026 ladder match",
             href="https://www.fightful.com/wrestling-news/tiffany-stratton-wins-2026-womens-money-in-the-bank-becomes-first-women-to-win-it-twice"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/sol-ruca.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Sol Ruca a champion right now?",
            a="No. As of November 30, 2026 she is on Raw without a title. She lost the Women's "
              "Intercontinental Championship to Raquel Rodriguez on July 27, 2026, and lost the Money in "
              "the Bank ladder match on <b>October 10, 2026</b>.",
            q_ld="Is Sol Ruca a champion in 2026?",
            a_ld="No. As of November 30, 2026, Sol Ruca is on WWE Raw without a championship. She held "
                 "the WWE Women's Intercontinental Championship from May 31 to July 27, 2026."),
        dict(
            q="Is Sol Ruca still NXT Women's North American Champion?",
            a="No. Her reign ran from April 19 to October 25, 2025. She was hurt, and Blake Monroe pinned "
              "her stand-in Zaria at Halloween Havoc to take the title. Ruca moved to Raw in April 2026.",
            q_ld="Is Sol Ruca still the NXT Women's North American Champion?",
            a_ld="No. Sol Ruca held the NXT Women's North American Championship from April 19 to October "
                 "25, 2025, a record 189 days. Blake Monroe won it at Halloween Havoc 2025 by beating "
                 "Zaria, who defended it for the injured Ruca."),
        dict(
            q="How did Sol Ruca win the Women's Intercontinental Championship?",
            a="She beat Becky Lynch at Clash in Italy on May 31, 2026, reversing the Manhandle Slam into "
              "the Sol Snatcher. Eight days earlier she had beaten Lynch by disqualification at Saturday "
              "Night's Main Event.",
            q_ld="How did Sol Ruca win the WWE Women's Intercontinental Championship?",
            a_ld="Sol Ruca won the WWE Women's Intercontinental Championship from Becky Lynch at Clash in "
                 "Italy on May 31, 2026, countering the Manhandle Slam into the Sol Snatcher."),
        dict(
            q="Who did Sol Ruca lose the Intercontinental title to?",
            a="Raquel Rodriguez, on Raw on July 27, 2026, after 57 days. Roxanne Perez blocked the Sol "
              "Snatcher and Rodriguez hit a Tejana Bomb from the second rope.",
            q_ld="Who did Sol Ruca lose the Women's Intercontinental Championship to?",
            a_ld="Sol Ruca lost the WWE Women's Intercontinental Championship to Raquel Rodriguez on Raw "
                 "on July 27, 2026, ending a 57-day reign."),
        dict(
            q="What is the Sol Snatcher?",
            a="Her finisher, a springboard front-flip cutter. It went viral and was named Finisher of the "
              "Year for 2025 by Fightful and Pro Wrestling Illustrated.",
            q_ld="What is Sol Ruca's finishing move?",
            a_ld="Sol Ruca's finisher is the Sol Snatcher, a springboard front-flip cutter, named 2025 "
                 "Finisher of the Year by Fightful and Pro Wrestling Illustrated."),
        dict(
            q="Did Sol Ruca and Zaria team together?",
            a="Yes, as ZaRuca, from late 2024. They beat Chelsea Green and Piper Niven on March 4, 2025 "
              "and challenged for the WWE Women's Tag Team titles at Evolution on July 13, 2025. Zaria "
              "turned on her on February 24, 2026.",
            q_ld="Did Sol Ruca and Zaria team together in WWE?",
            a_ld="Yes. Sol Ruca and Zaria teamed as ZaRuca in NXT from late 2024 and challenged for the "
                 "WWE Women's Tag Team Championship at Evolution 2025. Zaria turned on Ruca on February 24, "
                 "2026."),
        dict(
            q="Why did Zaria throw in the towel at Gold Rush?",
            a="Blake Monroe had Ruca in a Boston crab on her injured knee with the brace removed. Ruca "
              "pleaded against a stoppage, and Zaria threw in the towel on November 18, 2025.",
            q_ld="What happened between Sol Ruca and Zaria at NXT Gold Rush 2025?",
            a_ld="At NXT Gold Rush on November 18, 2025, Zaria threw in the towel while Blake Monroe had "
                 "Sol Ruca in a Boston crab, costing Ruca the NXT Women's North American Championship match."),
        dict(
            q="Was Sol Ruca Women's Speed Champion?",
            a="Yes. She won the No. 1 contender tournament and beat Candice LeRae in a match that aired "
              "April 16, 2025. She gave the title up in October 2025 after <b>195 days</b>, a record.",
            q_ld="Was Sol Ruca WWE Women's Speed Champion?",
            a_ld="Yes. Sol Ruca won the WWE Women's Speed Championship from Candice LeRae in April 2025 "
                 "and relinquished it in October 2025 after a record 195-day reign."),
        dict(
            q="Where is Sol Ruca from?",
            a="She was born Calyx Harmony Hampton in Ontario, California, on August 26, 1999. WWE bills "
              "her from Honolulu, Hawaii.",
            q_ld="Where is Sol Ruca from?",
            a_ld="Sol Ruca, born Calyx Harmony Hampton, was born in Ontario, California on August 26, 1999. "
                 "WWE bills her from Honolulu, Hawaii."),
        dict(
            q="Did Sol Ruca wrestle before WWE?",
            a="No. She came from acrobatics and tumbling at the University of Oregon and signed in March "
              "2022 with no wrestling experience. Her first match was a live event on June 24, 2022.",
            q_ld="Did Sol Ruca have wrestling experience before WWE?",
            a_ld="No. Sol Ruca competed in acrobatics and tumbling at the University of Oregon and signed "
                 "with WWE in March 2022 without prior wrestling experience."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Calyx Harmony Hampton"),
        dict(label="Born", value="August 26, 1999", sub="Ontario, California &middot; age 27"),
        dict(label="Height", value="5&#8242;9&#8243;", sub="175 cm (billed)"),
        dict(label="Weight", value="139 lb", sub="63 kg (billed)"),
        dict(label="Billed from", value="Honolulu, Hawaii"),
        dict(label="Debut", value="June 24, 2022", sub="NXT live event"),
        dict(label="Trained at", value="WWE Performance Center", sub="signed March 2022"),
        dict(label="Finisher", value="Sol Snatcher", sub="springboard front-flip cutter"),
        dict(label="College", value="University of Oregon", sub="acrobatics and tumbling"),
        dict(label="Status", value="Raw", sub="active, no title"),
        dict(label="Team", value="ZaRuca", sub="with Zaria, 2024&ndash;2026"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1999-08-26",
    bornplace="Ontario, California",
    nationality="United States",
    height_cm=175,
    weight_kg=63,
    ld=dict(
        alternateName=["Calyx Harmony Hampton", "The Sol Snatcher"],
        award=["WWE Women's Intercontinental Championship (1 reign, 57 days)",
               "NXT Women's North American Championship (1 reign, 189 days)",
               "WWE Women's Speed Championship (1 reign, 195 days)",
               "WWE Women's Speed Championship No. 1 Contender Tournament (2025)",
               "PWI Rookie of the Year (2023)",
               "Fightful and PWI Finisher of the Year (2025)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT", "Raw", "Acrobatics and tumbling"],
        description="Sol Ruca, born Calyx Harmony Hampton in Ontario, California, is an American "
                    "professional wrestler signed to WWE. She set the length records for the NXT Women's "
                    "North American and WWE Women's Speed Championships in 2025 and held the WWE Women's "
                    "Intercontinental Championship in 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Sol_Ruca",
                "https://www.wwe.com/superstars/sol-ruca"],
    ),
)
