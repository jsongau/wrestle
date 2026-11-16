# -*- coding: utf-8 -*-
"""Giulia - dossier data.

Compiled November 16, 2026, from data/giulia.md (every fact there carries a
URL). New page, nothing harvested. Status was searched, not recalled: as of
2026-11-16 she is an active SmackDown wrestler without a title. Her last
confirmed result is the October 23, 2026 Street Fight loss to Blake Monroe
(WWE.com). She was booked against Nia Jax on WWE Main Event on November 4, 2026;
that result was not confirmed in an opened source, so it is prose only.

Both premises from the brief check out against WWE.com results pages: she beat
Zelina Vega for the Women's U.S. title on June 27, 2025, and Chelsea Green won
it from her on November 7, 2025.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No star rating for any of her matches was verified.
  * No walk-out band. Her entrance theme was not verified.
  * No social links. Handles were not verified in an opened source.
  * Media is short: the autobiography and three NJPW crossover shows. WWE 2K
    appearances were not verified.
  * world_titles="1" counts the World of Stardom Championship only, matching the
    Kairi Sane page. NXT Women's and Women's U.S. titles sit in Titles.
  * Matches with no sourced opponent or result (2020 Cinderella final, the 2024
    Stardom farewell, the ICE Cross Infinity challenge, the 2025 Rumble, the
    June 26, 2026 Kiana James match, the Nov 4, 2026 Main Event) have no row.
  * She never held the ICE Cross Infinity or Marigold World titles. Both are
    stated as losses, not reigns.
"""

ROWS = [
    # ---- Ice Ribbon
    dict(result="L", date="2017-10-29", promo="ICE", type="tag", landmark=True,
         event="New Ice Ribbon #845", opponent="Nao Date & Satsuki Totoro",
         stip="Pro debut, with Takako Inoue", title=""),
    dict(result="W", date="2018-09-24", promo="ICE",
         event="Ice Ribbon", opponent="Asahi",
         stip="First singles win", title=""),
    dict(result="L", date="2019-09-23", promo="ICE", type="tag",
         event="Ice Ribbon", opponent="Maya Yukihi & Risa Sera",
         stip="With Tequila Saya, the 70-day reign ends", title="International Ribbon Tag Team Championship"),
    # ---- Stardom
    dict(result="W", date="2019-12-08", promo="STARDOM",
         event="Stardom", opponent="Hazuki",
         stip="Stardom debut", title=""),
    dict(result="L", date="2020-01-04", promo="NJPW", type="tag",
         event="Wrestle Kingdom 14", opponent="Mayu Iwatani & Arisa Hoshiki",
         stip="Exhibition, with Hana Kimura", title=""),
    dict(result="W", date="2020-02-08", promo="STARDOM", type="tag",
         event="Stardom", opponent="Queen's Quest",
         stip="With Maika and Syuri as Donna Del Mondo", title="Artist of Stardom Championship"),
    dict(result="W", date="2020-07-26", promo="STARDOM", landmark=True,
         event="Cinderella Summer in Tokyo", opponent="Tam Nakano",
         stip="Singles, for the vacant title", title="Wonder of Stardom Championship"),
    dict(result="W", date="2020-10-03", promo="STARDOM",
         event="Stardom", opponent="Tam Nakano",
         stip="Singles, first defense", title="Wonder of Stardom Championship"),
    dict(result="D", date="2020-12-20", promo="STARDOM",
         event="Stardom", opponent="Syuri",
         stip="Title vs. title, time-limit draw, both retain", title="Wonder of Stardom Championship"),
    dict(result="W", date="2021-01-05", promo="NJPW", type="tag",
         event="Wrestle Kingdom 15", opponent="Mayu Iwatani & Tam Nakano",
         stip="Exhibition, with Syuri", title=""),
    dict(result="L", date="2021-03-03", promo="STARDOM", landmark=True,
         event="All Star Dream Cinderella", opponent="Tam Nakano",
         stip="Hair vs. hair, the 220-day reign ends", title="Wonder of Stardom Championship"),
    dict(result="W", date="2021-04-04", promo="STARDOM", type="tag",
         event="Stardom", opponent="Maika & Himeka",
         stip="With Syuri", title="Goddesses of Stardom Championship"),
    dict(result="L", date="2022-03-26", promo="STARDOM",
         event="World Climax 2022", opponent="Syuri",
         stip="Singles challenge", title="World of Stardom Championship"),
    dict(result="W", date="2022-10-01", promo="STARDOM", landmark=True,
         event="5STAR Grand Prix 2022", opponent="Tam Nakano",
         stip="Tournament final", title=""),
    dict(result="W", date="2022-11-20", promo="NJPW", type="tag",
         event="NJPW x Stardom Historic X-Over", opponent="Syuri & Tom Lawlor",
         stip="Mixed tag, with Zack Sabre Jr.", title=""),
    dict(result="W", date="2022-12-29", promo="STARDOM", landmark=True,
         event="Dream Queendom 2", opponent="Syuri",
         stip="Singles, title change", title="World of Stardom Championship"),
    dict(result="W", date="2023-02-04", promo="STARDOM",
         event="Stardom", opponent="Suzu Suzuki",
         stip="Singles, first defense", title="World of Stardom Championship"),
    dict(result="L", date="2023-04-23", promo="STARDOM", landmark=True,
         event="All Star Grand Queendom", opponent="Tam Nakano",
         stip="Singles, the 115-day reign ends", title="World of Stardom Championship"),
    dict(result="W", date="2023-05-27", promo="STARDOM", type="tag",
         event="Stardom", opponent="REStart",
         stip="With Mai Sakurai and Thekla", title="Artist of Stardom Championship"),
    dict(result="W", date="2023-07-05", promo="NJPW", landmark=True,
         event="STRONG Women's title match", opponent="Willow Nightingale",
         stip="Singles, title change", title="NJPW STRONG Women's Championship"),
    dict(result="W", date="2023-08-20", promo="NJPW", type="tag",
         event="Multiverse United 2", opponent="Deonna Purrazzo, Gisele Shaw & Momo Kohgo",
         stip="Four-way, first U.S. appearance", title="NJPW STRONG Women's Championship"),
    # ---- Marigold
    dict(result="L", date="2024-05-20", promo="MARIGOLD", type="tag",
         event="Marigold Fields Forever", opponent="Sareee & Bozilla",
         stip="With Utami Hayashishita", title=""),
    dict(result="L", date="2024-07-13", promo="MARIGOLD", landmark=True,
         event="Marigold Summer Destiny", opponent="Sareee",
         stip="Singles, for the inaugural title, wrestled after a wrist fracture",
         title="Marigold World Championship"),
    dict(result="W", date="2024-08-19", promo="MARIGOLD",
         event="Marigold Summer Gold Shine", opponent="Mai Sakurai",
         stip="Last Marigold match before WWE", title=""),
    # ---- NXT
    dict(result="L", date="2024-10-01", promo="NXT",
         event="NXT, CW premiere", opponent="Roxanne Perez",
         stip="Singles challenge, Cora Jade interfered", title="NXT Women's Championship"),
    dict(result="W", date="2024-12-07", promo="NXT", landmark=True, type="tag",
         event="NXT Deadline", opponent="Women's Iron Survivor field",
         stip="Wins the Iron Survivor Challenge and a title shot", title=""),
    dict(result="W", date="2025-01-07", promo="NXT", landmark=True,
         event="NXT New Year's Evil", opponent="Roxanne Perez",
         stip="Title change", title="NXT Women's Championship"),
    dict(result="L", date="2025-03-11", promo="NXT", landmark=True,
         event="NXT Roadblock", opponent="Stephanie Vaquer",
         stip="Winner takes all, the 63-day reign ends", title="NXT Women's Championship"),
    dict(result="L", date="2025-05-06", promo="NXT",
         event="NXT", opponent="Jordynne Grace",
         stip="No. 1 contender match, last NXT appearance", title=""),
    # ---- WWE main roster
    dict(result="W", date="2025-06-27", promo="WWE", landmark=True,
         event="SmackDown", opponent="Zelina Vega",
         stip="Singles, Northern Lights Bomb, title change",
         title="WWE Women's United States Championship"),
    dict(result="W", date="2025-08-01", promo="WWE",
         event="SmackDown", opponent="Zelina Vega",
         stip="Rematch, first defense", title="WWE Women's United States Championship"),
    dict(result="L", date="2025-11-07", promo="WWE", landmark=True,
         event="SmackDown", opponent="Chelsea Green",
         stip="Pinned with feet on the ropes, the 133-day reign ends",
         title="WWE Women's United States Championship"),
    dict(result="W", date="2026-01-02", promo="WWE", landmark=True,
         event="SmackDown", opponent="Chelsea Green",
         stip="Singles, second reign", title="WWE Women's United States Championship"),
    dict(result="L", date="2026-01-31", promo="WWE", type="tag",
         event="Royal Rumble 2026", opponent="Women's Royal Rumble field",
         stip="Eliminated by Lyra Valkyria", title=""),
    dict(result="L", date="2026-02-06", promo="WWE", type="tag",
         event="SmackDown", opponent="Rhea Ripley & Iyo Sky",
         stip="With Kiana James, tag title challenge", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-04-24", promo="WWE", landmark=True,
         event="SmackDown", opponent="Tiffany Stratton",
         stip="Singles, the 112-day reign ends", title="WWE Women's United States Championship"),
    dict(result="L", date="2026-06-01", promo="WWE", type="tag",
         event="Raw, Queen of the Ring first round", opponent="Iyo Sky, Roxanne Perez & Lash Legend",
         stip="Four-way, Sky pinned her with a moonsault", title=""),
    dict(result="L", date="2026-07-31", promo="WWE",
         event="SmackDown", opponent="Lash Legend",
         stip="SummerSlam ladder match qualifier", title=""),
    dict(result="L", date="2026-10-02", promo="WWE",
         event="SmackDown", opponent="Blake Monroe",
         stip="Monroe's main-roster in-ring debut", title=""),
    dict(result="L", date="2026-10-23", promo="WWE",
         event="SmackDown", opponent="Blake Monroe",
         stip="Street Fight", title=""),
]

DATA = dict(
    slug="giulia",
    name="Giulia",
    realname="Eimi Gloria Matsudo",
    epithet="Beautiful Madness",
    hook="Record & Titles",
    art="giulia",

    meta_desc=("Giulia, Beautiful Madness: World of Stardom and Wonder of Stardom Champion, Donna Del "
               "Mondo leader, NXT Women's Champion, and two-time WWE Women's United States Champion. "
               "Full sourced record, titles and career."),
    og_desc=("From Ice Ribbon to Stardom's red belt, the NXT Women's title and two Women's U.S. "
             "reigns on SmackDown. Sourced record, titles and career."),
    tw_desc="Giulia: World of Stardom Champion, NXT Women's Champion, 2x WWE Women's U.S. Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2017",
    height_imp="5&#8242;4&#8243;",
    weight_lb="121",
    world_titles="1",
    vitals_tagline="Beautiful Madness",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="SD", title="SmackDown, June 27, 2025", sub="WWE.com results: the first U.S. title win",
             tag="Read", href="https://www.wwe.com/shows/smackdown/2025-06-27/article/results"),
        dict(ic="DQ", title="Dream Queendom 2", sub="The night she won Stardom's red belt",
             tag="Read", href="https://www.postwrestling.com/2022/12/29/stardom-dream-queendom-ii-report-syuri-vs-giulia/"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Giulia_(wrestler)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Donna Del Mondo &middot; Burning Raw &middot; Beautiful Madness",
    hero_tag="London-born, raised in Chiba &middot; <em>Ice Ribbon &middot; Stardom &middot; Marigold &middot; NXT &middot; WWE &middot; 2017&ndash;present</em>",
    now_label="NOW",
    now_bold="SmackDown",
    now_tail=(" &middot; no title; lost a Street Fight to Blake Monroe on October 23, 2026, and was "
              "booked against Nia Jax on Main Event on November 4"),
    hstats=[
        dict(value="2",   x=True,  label="Women's U.S. title reigns"),
        dict(value="133", x=False, label="Day first U.S. reign"),
        dict(value="115", x=False, label="Day World of Stardom reign"),
        dict(value="63",  x=False, label="Day NXT Women's reign"),
    ],
    ghost_link="From her parents' Italian restaurant to Stardom's red belt and SmackDown gold",
    vlabel="Est. 2017 &middot; Tokyo, Japan",
    mono="GI",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Giulia</b> has held a top singles title in three companies. She won the World of Stardom "
        "Championship from Syuri on December 29, 2022, the NXT Women's Championship from Roxanne "
        "Perez on January 7, 2025, and the WWE Women's United States Championship from Zelina Vega on "
        "June 27, 2025. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">133</span>'
        '<span class="pull-cap">days in her first Women&rsquo;s U.S. reign, June 27 to November 7, 2025</span></span>'
        "She lost that title to Chelsea Green on November 7, 2025, then took it back on January 2, "
        "2026. Tiffany Stratton ended the second reign on April 24, 2026, after 112 days.",

        "She was born Eimi Gloria Matsudo in London on February 21, 1994, to a Japanese mother and an "
        "Italian father. The family moved to Japan when she was one. She grew up in Chiba, was bullied "
        "at school for being half-Japanese, and worked in her parents' Italian restaurant before "
        "wrestling. She debuted for Ice Ribbon on October 29, 2017. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">220</span>'
        '<span class="pull-cap">days as Wonder of Stardom Champion, ended in a hair vs. hair match</span></span>'
        "Stardom signed her in October 2019. In January 2020 she formed Donna Del Mondo with Maika and "
        "Syuri. She held the Wonder of Stardom title for 220 days and lost it to Tam Nakano on March 3, "
        "2021, in a hair vs. hair match. Her head was shaved after the loss.",

        "Two points the usual retelling gets wrong. She never held the Marigold World Championship. "
        "She lost to Sareee on July 13, 2024, in the match that crowned the first champion. She never "
        "held Ice Ribbon's ICE Cross Infinity title either. Her Ice Ribbon gold was the International "
        "Ribbon Tag Team Championship with Tequila Saya.",

        "She won the 2022 5STAR Grand Prix and held the NJPW STRONG Women's Championship for 249 days. "
        "WWE brought her into NXT at No Mercy in September 2024. She won the Iron Survivor Challenge at "
        "Deadline, beat Perez for the title, and lost it to Stephanie Vaquer at Roadblock on March 11, "
        "2025. She joined SmackDown in May 2025. In June 2026 she split with her representative, Kiana "
        "James. As of November 16, 2026 she is on SmackDown without a title, in a feud with Blake "
        "Monroe.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["ICE", "STARDOM", "NJPW", "MARIGOLD", "NXT", "WWE"],
        promo_labels={"ICE": "Ice Ribbon", "STARDOM": "Stardom", "NJPW": "NJPW",
                      "MARIGOLD": "Marigold", "NXT": "NXT", "WWE": "WWE"},
        stats=[
            ("1&times;", "World of Stardom"),
            ("1&times;", "Wonder of Stardom"),
            ("1&times;", "NXT Women's"),
            ("2&times;", "Women's U.S."),
            ("1&times;", "STRONG Women's"),
            ("2022",     "5STAR Grand Prix"),
        ],
        lead=("Forty documented bouts. This is a highlight set, not a career count: title changes, "
              "defenses, tournament finals, Royal Rumble and Queen of the Ring entries, and her first "
              "and most recent matches. Only bouts with a sourced date, opponent and result are listed. "
              "No career win-loss total is published because none was verified. Filter by promotion or "
              "match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "Women's U.S. Champion"),
            ("245", "Combined U.S. title days"),
            ("2022", "5STAR Grand Prix"),
            ("2020", "Stardom MVP"),
        ],
        lead=("Gold in Ice Ribbon, Stardom, NJPW, NXT and WWE. Reign lengths are computed from the "
              "dates in the sources and match Wikipedia's figures."),
        rows=[
            dict(ic="U", name="WWE Women's United States Championship", count="2",
                 sub="June 27 &ndash; November 7, 2025 (<b>133 days</b>), won from Zelina Vega, lost to "
                     "Chelsea Green &middot; January 2 &ndash; April 24, 2026 (112 days), won from Green, "
                     "lost to Tiffany Stratton"),
            dict(ic="N", name="NXT Women's Championship", count="1",
                 sub="January 7 &ndash; March 11, 2025 &middot; won from Roxanne Perez at New Year's "
                     "Evil, lost to Stephanie Vaquer at Roadblock &middot; 63 days"),
            dict(ic="R", name="World of Stardom Championship", count="1",
                 sub="December 29, 2022 &ndash; April 23, 2023 &middot; won from Syuri at Dream Queendom "
                     "2, lost to Tam Nakano at All Star Grand Queendom &middot; <b>115 days</b>"),
            dict(ic="D", name="Wonder of Stardom Championship", count="1",
                 sub="July 26, 2020 &ndash; March 3, 2021 &middot; won the vacant title over Tam Nakano, "
                     "lost to her in a hair vs. hair match &middot; 220 days"),
            dict(ic="S", name="NJPW STRONG Women's Championship", count="1",
                 sub="Won from Willow Nightingale July 5, 2023 &middot; lost to Stephanie Vaquer at "
                     "Stardom's 2024 Cinderella Tournament &middot; 249 days"),
            dict(ic="A", name="Artist of Stardom Championship", count="2",
                 sub="Trios title &middot; with Maika and Syuri, February 8 &ndash; November 14, 2020 "
                     "(280 days) &middot; with Mai Sakurai and Thekla, May 27, 2023 &ndash; January 3, "
                     "2024 (221 days)"),
            dict(ic="G", name="Goddesses of Stardom Championship", count="1",
                 sub="With Syuri, won from Maika and Himeka on April 4, 2021"),
            dict(ic="I", name="International Ribbon Tag Team Championship", count="1",
                 sub="Ice Ribbon &middot; with Tequila Saya as Burning Raw, July &ndash; September 23, "
                     "2019 &middot; 70 days &middot; her first title"),
            dict(ic="T", name="Tournaments", count="3",
                 sub="Stardom Cinderella Tournament 2020 &middot; 5STAR Grand Prix 2022, final over Tam "
                     "Nakano &middot; NXT women's Iron Survivor Challenge 2024"),
            dict(ic="Y", name="Year-end honors", count="5+",
                 sub="Stardom MVP and Shining Award 2020 &middot; Best Unit 2020 (Donna Del Mondo) "
                     "&middot; Best Match 2021, 2022, 2023 &middot; PWI Women's 250 No. 2 (2023)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="The tag team that started it, the unit she built, and the partnership that broke.",
        cards=[
            dict(era="Ice Ribbon &middot; 2018&ndash;2019",
                 name="Burning Raw",
                 members="Giulia, Tequila Saya",
                 desc="Formed out of a feud with Saya in late 2018. The team won the International "
                      "Ribbon Tag Team Championship from Maya Yukihi and Risa Sera in July 2019 and held "
                      "it 70 days."),
            dict(era="Stardom &middot; 2020&ndash;2024",
                 name="Donna Del Mondo",
                 members="Giulia, Maika, Syuri; later Thekla, Mai Sakurai and others",
                 desc="She formed it in January 2020. It won the Artist of Stardom title on February 8, "
                      "2020 and the 2020 Stardom Best Unit Award. Syuri left after beating her for the "
                      "World of Stardom Championship in March 2022."),
            dict(era="WWE &middot; 2025&ndash;2026",
                 name="Giulia and Kiana James",
                 members="Giulia, Kiana James (representative)",
                 desc="James became her representative on July 25, 2025 and interfered in both Chelsea "
                      "Green title matches. They challenged for the Women's Tag Team titles on February "
                      "6, 2026. The partnership ended on June 5, 2026, when Giulia attacked James after a "
                      "Queen of the Ring loss."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One ring name everywhere. The character changed sides more than the name did.",
        cards=[
            dict(mono="G", era="Ice Ribbon &middot; Stardom &middot; 2017&ndash;2024", name="Giulia",
                 desc="Beautiful Madness, the leader of Donna Del Mondo. Champion of Stardom's red and "
                      "white belts, with the Arrivederci knee and the Northern Lights Bomb as finishers."),
            dict(mono="NX", era="NXT &middot; 2024&ndash;2025", name="Giulia, NXT",
                 desc="Debuted as a babyface at No Mercy in September 2024 and won the NXT Women's "
                      "title. Turned heel on April 8, 2025, after losing it."),
            dict(mono="SD", era="SmackDown &middot; 2025&ndash;present", name="Giulia, SmackDown",
                 desc="Two-time Women's United States Champion with Kiana James at ringside, then a "
                      "solo act after the June 2026 split."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="London birth, a Chiba childhood, and seven years from first match to SmackDown gold.",
        rows=[
            dict(year="1994", title="Born in London",
                 desc="Born Eimi Gloria Matsudo on February 21 to a Japanese mother and an Italian "
                      "father. The family moves to Japan the next year."),
            dict(year="2017", title="Ice Ribbon debut",
                 desc="Debuts on October 29 at New Ice Ribbon #845, teaming with Takako Inoue in a loss."),
            dict(year="2018", title="Burning Raw",
                 desc="Wins her first singles match on September 24 and forms Burning Raw with Tequila "
                      "Saya. Named Ice Ribbon's rookie of the year, shared with Saya."),
            dict(year="2019", title="First title, new home",
                 desc="Wins the International Ribbon Tag title in July and loses it September 23. "
                      "Leaves Ice Ribbon in October and debuts for Stardom on December 8."),
            dict(year="2020", title="Donna Del Mondo",
                 desc="Forms the unit in January, wins the Artist title February 8 and the Cinderella "
                      "Tournament March 24, and wins the Wonder of Stardom title July 26. Stardom MVP."),
            dict(year="2021", title="Hair vs. hair",
                 desc="Loses the Wonder title and her hair to Tam Nakano on March 3. Wins the Goddesses "
                      "title with Syuri on April 4. Injuries pull her out of the 5STAR Grand Prix."),
            dict(year="2022", title="The red belt",
                 desc="Loses to Syuri at World Climax on March 26, wins the 5STAR Grand Prix on October 1, "
                      "and beats Syuri for the World of Stardom title on December 29."),
            dict(year="2023", title="Two belts, two countries",
                 desc="Loses the red belt to Nakano April 23, wins the Artist title May 27, wins the "
                      "STRONG Women's title from Willow Nightingale July 5, and wrestles in the U.S. for "
                      "the first time on August 20."),
            dict(year="2024", title="Marigold, then NXT",
                 desc="Leaves Stardom in April, loses to Sareee for the first Marigold World title July "
                      "13, debuts at NXT No Mercy, and wins the Iron Survivor Challenge December 7. "
                      "Publishes her autobiography My Dream on August 23."),
            dict(year="2025", title="NXT and SmackDown champion",
                 desc="Wins the NXT Women's title January 7 and loses it March 11. Joins SmackDown in "
                      "May, wins the Women's U.S. title June 27, and loses it to Chelsea Green "
                      "November 7."),
            dict(year="2026", title="Second reign, new feud",
                 desc="Regains the U.S. title January 2 and loses it to Tiffany Stratton April 24. "
                      "Splits from Kiana James in June and loses twice to Blake Monroe in October."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The women who shaped her record.",
        cards=[
            dict(name="Tam Nakano",
                 desc="Her longest rivalry. Giulia beat her for the Wonder title and in the 2022 5STAR "
                      "final. Nakano took the Wonder title and her hair in 2021 and the red belt in 2023."),
            dict(name="Syuri",
                 desc="Donna Del Mondo partner and Goddesses co-champion. Syuri beat her for the World of "
                      "Stardom title in March 2022 and left the unit. Giulia took the belt from her that "
                      "December."),
            dict(name="Roxanne Perez",
                 desc="Perez retained against her at the NXT CW premiere. Giulia took the title at New "
                      "Year's Evil 2025. They debuted on Raw together that April."),
            dict(name="Stephanie Vaquer",
                 desc="Took the STRONG Women's title from her in 2024 and the NXT Women's title at "
                      "Roadblock in 2025."),
            dict(name="Chelsea Green",
                 desc="They traded the Women's U.S. title. Green won it on November 7, 2025 using the "
                      "ropes. Giulia took it back on January 2, 2026."),
            dict(name="Zelina Vega",
                 desc="Giulia won the Women's U.S. title from her on June 27, 2025 and beat her again in "
                      "the August 1 rematch."),
            dict(name="Blake Monroe",
                 desc="Beat her in Monroe's main-roster in-ring debut on October 2, 2026 and again in a "
                      "Street Fight on October 23."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Books",
        lead="A short list. Only what was verified is here.",
        rows=[
            dict(when="2024", title="My Dream", kind="Book",
                 desc="Her autobiography, published August 23, 2024, the month she left Marigold for WWE."),
            dict(when="2020&ndash;2021", title="Wrestle Kingdom 14 and 15", kind="Event",
                 desc="Stardom exhibition tags on NJPW's Tokyo Dome shows: a loss with Hana Kimura in "
                      "2020 and a win with Syuri in 2021."),
            dict(when="2022", title="NJPW x Stardom Historic X-Over", kind="Event",
                 desc="A mixed tag win with Zack Sabre Jr. over Syuri and Tom Lawlor on November 20, 2022."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Marks stated the way the sources state them.",
        stats=[
            ("133", "Day U.S. reign"),
            ("3", "Top singles titles"),
            ("No. 2", "PWI Women's 250, 2023"),
        ],
        rows=[
            dict(name="Longest Women's United States Championship reign at the time",
                 sub="133 days, June 27 to November 7, 2025. Fightful reported the record during the run."),
            dict(name="Top singles champion in three companies",
                 sub="World of Stardom (2022), NXT Women's (2025), WWE Women's United States (2025)."),
            dict(name="5STAR Grand Prix winner",
                 sub="October 1, 2022, final over Tam Nakano."),
            dict(name="Stardom Best Match Award three years running",
                 sub="2021 vs. Tam Nakano, 2022 vs. Syuri, 2023 vs. Megan Bayne."),
            dict(name="PWI Women's 250 No. 2",
                 sub="2023. ESPN ranked her No. 11 of the 30 best wrestlers under 30 the same year."),
        ],
        footnote=("No career win-loss total is published. None was verified. Height and weight are "
                  "billed figures. Reign lengths are computed from sourced start and end dates."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Giulia_(wrestler)"),
        dict(k="WWE.com", v="SmackDown, June 27, 2025: wins the Women's U.S. title",
             href="https://www.wwe.com/shows/smackdown/2025-06-27/article/results"),
        dict(k="WWE.com", v="SmackDown, November 7, 2025: loses it to Chelsea Green",
             href="https://www.wwe.com/shows/smackdown/2025-11-07/results"),
        dict(k="Wrestling Inc", v="Regains the title, January 2, 2026",
             href="https://www.wrestlinginc.com/2066475/wwe-smackdown-giulia-defeats-chelsea-green-regains-wwe-womens-us-title"),
        dict(k="POST Wrestling", v="Wins the World of Stardom title at Dream Queendom 2",
             href="https://www.postwrestling.com/2022/12/29/stardom-dream-queendom-ii-report-syuri-vs-giulia/"),
        dict(k="Wrestling Inc", v="Sareee beats her for the first Marigold World title",
             href="https://www.wrestlinginc.com/1622029/sareee-defeats-giulia-crowned-inaugural-marigold-world-champion-summer-destiny-24"),
        dict(k="WWE.com", v="SmackDown, June 5, 2026: the split with Kiana James",
             href="https://www.wwe.com/shows/smackdown/2026-06-05/results"),
        dict(k="WWE.com", v="SmackDown, October 23, 2026: Street Fight with Blake Monroe",
             href="https://www.wwe.com/shows/smackdown/2026-10-23/results"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="When did Giulia win the Women's United States Championship?",
            a="Twice. She beat Zelina Vega on SmackDown on June 27, 2025, with a Northern Lights Bomb. "
              "She won it again from Chelsea Green on SmackDown on January 2, 2026.",
            q_ld="When did Giulia win the WWE Women's United States Championship?",
            a_ld="Giulia won the WWE Women's United States Championship twice: from Zelina Vega on "
                 "SmackDown on June 27, 2025, and from Chelsea Green on SmackDown on January 2, 2026."),
        dict(
            q="Who did Giulia lose the Women's U.S. title to?",
            a="Chelsea Green on November 7, 2025, after 133 days. Green pinned her with her feet on the "
              "ropes. Tiffany Stratton ended her second reign on April 24, 2026, after 112 days.",
            q_ld="Who did Giulia lose the WWE Women's United States Championship to?",
            a_ld="Giulia lost the WWE Women's United States Championship to Chelsea Green on November 7, "
                 "2025, ending a 133-day reign, and to Tiffany Stratton on April 24, 2026, ending a 112-day "
                 "second reign."),
        dict(
            q="Was Giulia NXT Women's Champion?",
            a="Yes, once. She beat Roxanne Perez at New Year's Evil on January 7, 2025, and lost the title "
              "to Stephanie Vaquer at Roadblock on March 11, 2025, after 63 days.",
            q_ld="Was Giulia NXT Women's Champion?",
            a_ld="Yes. Giulia held the NXT Women's Championship once, from January 7, 2025, when she beat "
                 "Roxanne Perez at New Year's Evil, to March 11, 2025, when Stephanie Vaquer beat her at "
                 "NXT Roadblock. The reign lasted 63 days."),
        dict(
            q="Was Giulia World of Stardom Champion?",
            a="Yes. She beat Syuri for Stardom's red belt at Dream Queendom 2 on December 29, 2022, and "
              "lost it to Tam Nakano at All Star Grand Queendom on April 23, 2023, after 115 days.",
            q_ld="Was Giulia World of Stardom Champion?",
            a_ld="Yes. Giulia won the World of Stardom Championship from Syuri on December 29, 2022 at "
                 "Dream Queendom 2 and lost it to Tam Nakano on April 23, 2023 at All Star Grand Queendom, "
                 "a 115-day reign."),
        dict(
            q="What was Donna Del Mondo?",
            a="The Stardom unit Giulia formed in January 2020 with Maika and Syuri. It won the Artist of "
              "Stardom title within a month and Stardom's 2020 Best Unit Award. Syuri left in March 2022.",
            q_ld="What was Donna Del Mondo in Stardom?",
            a_ld="Donna Del Mondo was a Stardom unit formed by Giulia in January 2020 with Maika and Syuri. "
                 "It won the Artist of Stardom Championship on February 8, 2020 and the 2020 Stardom Best "
                 "Unit Award."),
        dict(
            q="Did Giulia hold the Marigold World Championship?",
            a="No. She lost to Sareee on July 13, 2024, at Summer Destiny, in the match that crowned the "
              "first Marigold World Champion. She had fractured her wrist in May.",
            q_ld="Did Giulia ever hold the Marigold World Championship?",
            a_ld="No. Giulia lost to Sareee at Marigold Summer Destiny on July 13, 2024, in the match for "
                 "the inaugural Marigold World Championship."),
        dict(
            q="What did Giulia win in Ice Ribbon?",
            a="The International Ribbon Tag Team Championship with Tequila Saya as Burning Raw, in July "
              "2019, held for 70 days. She challenged for the ICE Cross Infinity title in May 2019 and lost.",
            q_ld="What championships did Giulia win in Ice Ribbon?",
            a_ld="Giulia won the International Ribbon Tag Team Championship with Tequila Saya in July 2019 "
                 "and held it for 70 days. She did not win the ICE Cross Infinity Championship."),
        dict(
            q="Why did Giulia split with Kiana James?",
            a="On the June 5, 2026 SmackDown, James lost a Queen of the Ring match and blamed Giulia for "
              "pulling her foot off the rope. WWE.com says Jacy Jayne did it. James berated her and "
              "Giulia attacked her.",
            q_ld="Why did Giulia and Kiana James split in WWE?",
            a_ld="Giulia and Kiana James split on the June 5, 2026 SmackDown. James lost a Queen of the "
                 "Ring match, blamed Giulia, and Giulia attacked her after the match."),
        dict(
            q="Where is Giulia from?",
            a="She was born in London on February 21, 1994, to a Japanese mother and an Italian father, "
              "and grew up in Chiba Prefecture, Japan. WWE bills her from Tokyo.",
            q_ld="Where is Giulia from?",
            a_ld="Giulia, born Eimi Gloria Matsudo, was born in London, England on February 21, 1994 to a "
                 "Japanese mother and an Italian father, and was raised in Chiba Prefecture, Japan."),
        dict(
            q="What is Giulia doing now?",
            a="As of November 16, 2026 she is on SmackDown without a title. She lost to Blake Monroe on "
              "October 2 and in a Street Fight on October 23, and was booked against Nia Jax on WWE Main "
              "Event on November 4.",
            q_ld="What is Giulia doing in WWE now?",
            a_ld="As of November 16, 2026, Giulia is an active SmackDown wrestler without a championship. "
                 "She lost a Street Fight to Blake Monroe on October 23, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Eimi Gloria Matsudo"),
        dict(label="Born", value="February 21, 1994", sub="London, England &middot; age 32"),
        dict(label="Height", value="5&#8242;4&#8243;", sub="163 cm (billed)"),
        dict(label="Weight", value="121 lb", sub="55 kg (billed)"),
        dict(label="Debut", value="October 29, 2017", sub="Ice Ribbon"),
        dict(label="Trained by", value="Tsukasa Fujimoto &middot; Mio Shirai",
             sub="also Hideki Suzuki, Milano Collection A.T."),
        dict(label="WWE debut", value="September 1, 2024", sub="NXT No Mercy"),
        dict(label="Finishers", value="Arrivederci &middot; Northern Lights Bomb",
             sub="running knee &middot; suplex bomb"),
        dict(label="Book", value="My Dream", sub="autobiography, August 23, 2024"),
        dict(label="Status", value="SmackDown", sub="active, no title"),
        dict(label="Also known as", value="Beautiful Madness"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1994-02-21",
    bornplace="London, England",
    nationality="Japan",
    height_cm=163,
    weight_kg=55,
    ld=dict(
        alternateName=["Eimi Gloria Matsudo", "Beautiful Madness"],
        award=["WWE Women's United States Championship (2 reigns)",
               "NXT Women's Championship (1 reign, 63 days)",
               "World of Stardom Championship (1 reign, 115 days)",
               "Wonder of Stardom Championship (1 reign, 220 days)",
               "NJPW STRONG Women's Championship (1 reign, 249 days)",
               "Artist of Stardom Championship (2 reigns)",
               "Goddesses of Stardom Championship (1 reign)",
               "International Ribbon Tag Team Championship (1 reign)",
               "5STAR Grand Prix winner (2022)",
               "Cinderella Tournament winner (2020)",
               "NXT Women's Iron Survivor Challenge winner (2024)",
               "Stardom MVP (2020)"],
        knowsAbout=["Professional wrestling", "Joshi puroresu", "Stardom", "Ice Ribbon",
                    "Marigold", "WWE", "NXT", "Donna Del Mondo"],
        description="Giulia, born Eimi Gloria Matsudo in London, is a Japanese professional wrestler. "
                    "She led Stardom's Donna Del Mondo, held the World of Stardom and Wonder of Stardom "
                    "Championships, won the NXT Women's Championship in 2025, and is a two-time WWE "
                    "Women's United States Champion.",
        sameAs=["https://en.wikipedia.org/wiki/Giulia_(wrestler)"],
    ),
)
