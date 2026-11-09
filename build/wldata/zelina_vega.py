# -*- coding: utf-8 -*-
"""Zelina Vega - dossier data.

Compiled November 9, 2026, FROM data/zelina-vega.md (every claim is sourced
there). New page: there was no old Wrestle Lore page to harvest.

Status was searched, not recalled: WWE released her on April 24, 2026 (SI,
Wikipedia). She wrestles on the independents as Xelina: a House of Glory win on
September 4, 2026 and two PROGRESS matches (Wrestling Inc, October 10, 2026).
On October 15, 2026 PROGRESS and OTT pulled her and Tommy End from their October
24 and 25 shows over a personal issue; PROGRESS said they return in 2027
(Fightful). No later match or signing was found.

Sections and deliberate omissions:
  * No Signature section: no sourced star ratings for her matches.
  * No walk-out theme band: no entrance-theme credit verified.
  * Slot 5 is "factions": Mexican America, Andrade, Carmella, Legado del Fantasma,
    the LWO, Aleister Black. None has a /factions/ or /tag-teams/ page.
  * Slot 10 is "feats".
  * No x_url / ig_url: the handles on WWE.com are WWE-era and may have changed.
  * No billed weight: neither WWE.com nor Wikipedia lists one.
  * No finisher in the tape: none named in an opened source.
  * Matches she managed (Andrade's NXT title bouts) are in the prose, not the
    record table, which holds only her own matches.
  * Rows without an exact date or result in an opened source are left out:
    Queen's Crown rounds one and two, the 2018 SmackDown debut vs Lana, the
    PROGRESS singles no contest.
  * No career win-loss total: none verified. record.total is the honest row count.
"""

ROWS = [
    # ---- Independents and TNA (2010-2013)
    dict(result="L", date="2010-02-20", promo="IND", landmark=True,
         event="NWS / WSU", opponent="Brittney Savage",
         stip="Singles. Debut, as Divina Fly", title=""),
    dict(result="W", date="2011-03-13", promo="TNA", type="tag", landmark=True,
         event="Victory Road", opponent="Winter & Angelina Love",
         stip="Tag, with Sarita, as Rosita. Title change", title="Knockouts Tag Team Championship"),
    dict(result="L", date="2011-07-12", promo="TNA", type="tag",
         event="Impact taping (aired July 21)", opponent="Ms. Tessmacher & Tara",
         stip="Tag, with Sarita. Title change", title="Knockouts Tag Team Championship"),
    dict(result="L", date="2011-08-07", promo="TNA", type="tag",
         event="Hardcore Justice", opponent="Ms. Tessmacher & Tara",
         stip="Tag, with Sarita. Rematch", title="Knockouts Tag Team Championship"),
    dict(result="L", date="2012-03-22", promo="TNA", type="tag",
         event="Impact", opponent="Eric Young & ODB",
         stip="Tag, with Sarita", title="Knockouts Tag Team Championship"),
    dict(result="L", date="2012-04-15", promo="TNA", type="tag",
         event="Lockdown", opponent="Eric Young & ODB",
         stip="Steel cage, with Sarita", title="Knockouts Tag Team Championship"),
    # ---- WWE, first run (2016-2020)
    dict(result="L", date="2016-10-26", promo="WWE",
         event="NXT", opponent="Asuka",
         stip="Singles. Before she signed", title=""),
    dict(result="L", date="2018-04-18", promo="WWE",
         event="NXT", opponent="Candice LeRae",
         stip="Singles. First televised NXT match", title=""),
    dict(result="L", date="2020-01-26", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2020 women's Rumble field",
         stip="Entered No. 25, eliminated by Shayna Baszler", title=""),
    dict(result="L", date="2020-09-27", promo="WWE", landmark=True,
         event="Clash of Champions", opponent="Asuka",
         stip="Singles. Lost by submission", title="Raw Women's Championship"),
    # ---- WWE, second run (2021-2026)
    dict(result="L", date="2021-07-02", promo="WWE", landmark=True,
         event="SmackDown", opponent="Liv Morgan",
         stip="Singles. Return match", title=""),
    dict(result="L", date="2021-07-18", promo="WWE", type="tag",
         event="Money in the Bank", opponent="Ladder match field",
         stip="Women's Money in the Bank ladder match", title=""),
    dict(result="L", date="2021-07-23", promo="WWE",
         event="SmackDown", opponent="Toni Storm",
         stip="Singles. Storm's SmackDown debut", title=""),
    dict(result="L", date="2021-08-27", promo="WWE", type="tag",
         event="SmackDown", opponent="Bianca Belair",
         stip="Four-way for the No. 1 contender spot, won by Belair", title=""),
    dict(result="W", date="2021-10-21", promo="WWE", landmark=True,
         event="Crown Jewel", opponent="Doudrop",
         stip="Singles. Queen's Crown final", title="Queen's Crown"),
    dict(result="L", date="2021-11-21", promo="WWE", type="tag",
         event="Survivor Series", opponent="SmackDown women's team",
         stip="5-on-5 elimination, eliminated by Toni Storm", title=""),
    dict(result="W", date="2021-11-22", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Rhea Ripley & Nikki A.S.H.",
         stip="Tag, with Carmella. Title change. First WWE title", title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2022-01-03", promo="WWE", type="tag",
         event="Raw", opponent="Rhea Ripley & Nikki A.S.H.",
         stip="Tag, with Carmella. Retained", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2022-01-29", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2022 women's Rumble field",
         stip="Entered No. 7, eliminated Sasha Banks, eliminated by Rhea Ripley", title=""),
    dict(result="L", date="2022-04-03", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 38 Night 2", opponent="Sasha Banks & Naomi",
         stip="Fatal four-way, with Carmella. Title change after 131 days", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2023-01-28", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2023 women's Rumble field",
         stip="Entered No. 21, eliminated Xia Li, eliminated by Lacey Evans", title=""),
    dict(result="L", date="2023-05-06", promo="WWE", landmark=True,
         event="Backlash, San Juan", opponent="Rhea Ripley",
         stip="Singles. Riptide, 7:10. Standing ovation in Puerto Rico", title="SmackDown Women's Championship"),
    dict(result="W", date="2023-06-02", promo="WWE",
         event="SmackDown", opponent="Lacey Evans",
         stip="Singles. Money in the Bank qualifier", title=""),
    dict(result="L", date="2023-07-01", promo="WWE", type="tag",
         event="Money in the Bank, London", opponent="Ladder match field",
         stip="Women's Money in the Bank ladder match, won by Iyo Sky", title=""),
    dict(result="L", date="2023-08-25", promo="WWE",
         event="SmackDown", opponent="Iyo Sky",
         stip="Singles", title="WWE Women's Championship"),
    dict(result="L", date="2024-12-09", promo="WWE", type="tag",
         event="Raw", opponent="Lyra Valkyria",
         stip="Triple threat with Ivy Nile. Tournament first round", title="Women's Intercontinental Championship"),
    dict(result="W", date="2025-04-25", promo="WWE", landmark=True,
         event="SmackDown", opponent="Chelsea Green",
         stip="Singles. Title change. First singles title", title="Women's United States Championship"),
    dict(result="W", date="2025-05-24", promo="WWE",
         event="Saturday Night's Main Event", opponent="Chelsea Green",
         stip="Singles. Retained", title="Women's United States Championship"),
    dict(result="L", date="2025-06-27", promo="WWE", landmark=True,
         event="SmackDown", opponent="Giulia",
         stip="Singles. Title change after 63 days", title="Women's United States Championship"),
    dict(result="L", date="2025-08-01", promo="WWE",
         event="SmackDown", opponent="Giulia",
         stip="Singles. Rematch", title="Women's United States Championship"),
    # ---- Independents again (2026)
    dict(result="W", date="2026-09-04", promo="IND", type="tag", landmark=True,
         event="House of Glory Fall Out", opponent="Brittnie Brooks & Shayna Baszler",
         stip="Triple threat, as Xelina. First match after WWE", title=""),
]

DATA = dict(
    slug="zelina-vega",
    name="Zelina Vega",
    realname="Thea Megan Trinidad",
    epithet="Queen Zelina",
    hook="Record, Titles &amp; the Queen's Crown",
    art="zelina-vega",

    meta_desc=("Zelina Vega: Rosita in TNA, Andrade's manager in NXT, 2021 Queen's Crown winner, "
               "WWE Women's Tag champion with Carmella, LWO member, Backlash 2023 in San Juan, "
               "Women's U.S. champion in 2025, released April 2026, now Xelina. Full sourced record."),
    og_desc=("From Rosita in Mexican America to Queen Zelina: the Andrade years, two WWE releases, "
             "the Queen's Crown, the tag titles, the LWO, San Juan 2023 and the U.S. title, all sourced."),
    tw_desc="Zelina Vega: managed an NXT champion, crowned the first Queen, and got a standing ovation in San Juan.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2010",
    height_imp="5&#8242;1&#8243;",
    vitals_tagline="Queens, New York",
    support_note="Games &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE Profile", sub="WWE.com (archived roster page)", tag="Visit",
             href="https://www.wwe.com/superstars/zelina-vega"),
        dict(ic="TW", title="theatrinidad", sub="Her Twitch channel", tag="Watch",
             href="https://www.twitch.tv/theatrinidad"),
        dict(ic="2K", title="WWE 2K", sub="Playable in WWE 2K20 through 2K26", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Queen's Crown 2021 &middot; WWE Women's Tag Champion &middot; Women's U.S. Champion 2025 &middot; Knockouts Tag Champion",
    hero_tag="Queens, New York &middot; Puerto Rican heritage &middot; <em>TNA as Rosita 2011&ndash;2013 "
             "&middot; WWE 2017&ndash;2020, 2021&ndash;2026</em>",
    now_label="NOW",
    now_bold="Free agent, wrestling as Xelina",
    now_tail=(" &middot; released by WWE April 24, 2026; won at House of Glory September 4; pulled "
              "from her October 24 and 25 bookings for a personal issue, with PROGRESS saying she "
              "returns in 2027"),
    hstats=[
        dict(value="3",   x=False, label="Titles Across TNA &amp; WWE"),
        dict(value="131", x=False, label="Day Tag Reign With Carmella"),
        dict(value="1st", x=False, label="Queen's Crown Winner"),
        dict(value="2",   x=True,  label="WWE Releases"),
    ],
    ghost_link="From Rosita in Mexican America to the first Queen's Crown",
    vlabel="Est. 2010 &middot; Queens, New York",
    mono="ZV",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Zelina Vega</b> is the rare wrestler who made her name standing outside the ropes and "
        "then won titles inside them. Born Thea Trinidad in Queens on December 27, 1990, of Puerto "
        "Rican descent, she arrived in NXT in 2017 as the manager of Andrade Cien Almas, later "
        "known as Andrade El Idolo. On November 18, 2017, Almas beat Drew McIntyre for the NXT "
        "Championship at TakeOver: WarGames with her at ringside. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2017</span>'
        '<span class="pull-cap">Women&rsquo;s Wrestling Fan Awards Best Manager of the Year</span></span>'
        "Her ringside work was part of the story in his January 2018 TakeOver: Philadelphia match "
        "with Johnny Gargano. Andrade lost the title to Aleister Black at TakeOver: New Orleans on "
        "April 7, 2018. She married Black that year.",

        "Before WWE she was Rosita. She debuted on February 20, 2010 as Divina Fly, signed with TNA "
        "in January 2011, and joined Mexican America with Sarita, Hernandez and Anarquia. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2011</span>'
        '<span class="pull-cap">Knockouts Tag Team Champion with Sarita, won at Victory Road on March 13</span></span>'
        "Rosita and Sarita won the Knockouts Tag Team Championship from Winter and Angelina Love at "
        "Victory Road on March 13, 2011 and lost it to Ms. Tessmacher and Tara that July. Her TNA "
        "contract expired, and the split was reported on January 9, 2013. As Xelina she later "
        "managed Austin Aries in Ring of Honor and worked Shine and Stardom.",

        "WWE released her on November 13, 2020, reportedly after she refused to give up her Twitch "
        "channel when the company moved to control third-party accounts. She came back on July 2, "
        "2021. Three months later, on October 21, 2021, she beat Doudrop at Crown Jewel to win the "
        "first Queen's Crown tournament and became Queen Zelina. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">131</span>'
        '<span class="pull-cap">days as WWE Women&rsquo;s Tag Team Champion with Carmella, November 2021 to WrestleMania 38</span></span>'
        "On November 22 she and Carmella took the WWE Women's Tag Team Championship from Rhea "
        "Ripley and Nikki A.S.H. on Raw. It was her first WWE title. They lost it in a four-way at "
        "WrestleMania 38 on April 3, 2022.",

        "The LWO gave her the best night of her career. Rey Mysterio revived the group on March 31, "
        "2023 and brought in Legado del Fantasma, Vega included. On May 6, 2023 at Backlash in San "
        "Juan, in front of 17,944 people, she challenged Ripley for the SmackDown Women's "
        "Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">17,944</span>'
        '<span class="pull-cap">fans at the Coliseo de Puerto Rico for Backlash 2023</span></span>'
        "She lost in 7:10 to the Riptide and got a standing ovation anyway. She was the only woman "
        "of Puerto Rican descent on the roster. On April 25, 2025 she beat Chelsea Green for the "
        "Women's United States Championship, her first singles title, and held it 63 days until "
        "Giulia won it on June 27.",

        "Her WWE run ended a second time on April 24, 2026, when the company released her and "
        "Aleister Black in the cuts after WrestleMania 42. She returned to the ring as Xelina at "
        "House of Glory on September 4, 2026 and won a triple threat over Brittnie Brooks and "
        "Shayna Baszler. She then wrestled twice for PROGRESS. On October 15, PROGRESS and OTT "
        "announced that she and her husband, now Tommy End, would miss their October 24 and 25 "
        "shows over a personal issue. PROGRESS said they would return in 2027. No later match had "
        "been reported as of November 9, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "TNA", "WWE"],
        promo_labels={"IND": "Independents", "TNA": "TNA", "WWE": "WWE"},
        stats=[
            ("1&times;", "Knockouts Tag"),
            ("1&times;", "WWE Women's Tag"),
            ("1&times;", "Women's U.S."),
            ("2021",     "Queen's Crown"),
            ("2010",     "Debut"),
            ("2026",     "Last WWE year"),
        ],
        lead=("Thirty-one documented matches from 2010 to 2026, a highlight subset and not a career "
              "count. No career win&ndash;loss total is published because none was verified. Matches "
              "she managed, including Andrade's NXT title wins, are not in this table. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "World title reigns"),
            ("1&times;", "Women's U.S."),
            ("2&times;", "Tag titles"),
            ("2021",     "Queen's Crown"),
        ],
        lead=("Three championships in two companies, plus the first Queen's Crown. She challenged for "
              "the Raw, SmackDown and WWE Women's titles and never won a world title."),
        rows=[
            dict(ic="US", name="WWE Women's United States Championship", count="1",
                 sub="Won April 25, 2025 on SmackDown from Chelsea Green, her first singles title "
                     "&middot; retained against Green at Saturday Night&rsquo;s Main Event, May 24 "
                     "&middot; lost to Giulia on SmackDown, June 27, 2025 &middot; <b>63 days</b>"),
            dict(ic="T", name="WWE Women's Tag Team Championship", count="1",
                 sub="With Carmella &middot; won November 22, 2021 on Raw from Rhea Ripley and Nikki "
                     "A.S.H. &middot; lost at WrestleMania 38, April 3, 2022, in a four-way won by "
                     "Sasha Banks and Naomi &middot; <b>131 days</b>"),
            dict(ic="Q", name="Queen's Crown", count="1",
                 sub="The inaugural 2021 tournament &middot; beat Toni Storm, Carmella, and Doudrop "
                     "in the final at Crown Jewel, October 21, 2021"),
            dict(ic="KO", name="TNA Knockouts Tag Team Championship", count="1",
                 sub="With Sarita, as Rosita &middot; won March 13, 2011 at Victory Road from Winter "
                     "and Angelina Love &middot; lost to Ms. Tessmacher and Tara at a July 12, 2011 "
                     "taping"),
            dict(ic="PWI", name="PWI Inspirational Wrestler of the Year", count="1",
                 sub="2011 &middot; also No. 31 in that year&rsquo;s PWI Female 50"),
            dict(ic="M", name="Women's Wrestling Fan Awards, Best Manager", count="1",
                 sub="2017, for her work with Andrade &ldquo;Cien&rdquo; Almas"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="She has rarely walked to the ring alone.",
        cards=[
            dict(era="TNA &middot; 2011&ndash;2012",
                 name="Mexican America",
                 members="Hernandez, Anarquia, Sarita, Rosita",
                 desc="The stable that made her a champion at 20. She and Sarita won the Knockouts "
                      "Tag Team Championship at Victory Road 2011. The group broke up in 2012."),
            dict(era="NXT, WWE &middot; 2017&ndash;2020",
                 name="With Andrade",
                 members="Andrade, Zelina Vega; later Angel Garza",
                 desc="Her NXT debut role. Andrade won the NXT Championship at TakeOver: WarGames "
                      "with her at ringside, and she stayed with him on the main roster until "
                      "September 2020."),
            dict(era="WWE &middot; 2021&ndash;2022",
                 name="Carmella &amp; Queen Zelina",
                 members="Carmella, Zelina Vega",
                 desc="Semifinal opponents in the Queen's Crown, then WWE Women's Tag Team "
                      "Champions for 131 days, from November 22, 2021 to WrestleMania 38."),
            dict(era="WWE &middot; 2022&ndash;2023",
                 name="Legado del Fantasma",
                 members="Santos Escobar, Joaquin Wilde, Cruz Del Toro, Zelina Vega",
                 desc="She joined on her return from surgery on October 7, 2022. Escobar removed her "
                      "from the group when he turned on the LWO on November 10, 2023."),
            dict(era="WWE &middot; 2023&ndash;2025",
                 name="Latino World Order",
                 members="Rey Mysterio, Zelina Vega, Joaquin Wilde, Cruz Del Toro; later Carlito, Dragon Lee",
                 desc="Rey Mysterio revived Eddie Guerrero's WCW group on March 31, 2023 and invited "
                      "Legado del Fantasma. She brought in Becky G as an honorary member and left "
                      "when she moved to SmackDown in January 2025."),
            dict(era="WWE &middot; 2025&ndash;2026",
                 name="With Aleister Black",
                 members="Aleister Black, Zelina",
                 desc="Her husband since 2018. She turned heel to help him beat Damian Priest in a "
                      "Last Man Standing match on October 10, 2025. WWE released them together on "
                      "April 24, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Five ring names in sixteen years.",
        cards=[
            dict(mono="DF", era="Indies &middot; 2010", name="Divina Fly",
                 desc="Her debut name in National Wrestling Superstars and Women Superstars "
                      "Uncensored, including a tag team with Niya called The Fly Girls."),
            dict(mono="R", era="TNA, FWE &middot; 2011&ndash;2013", name="Rosita",
                 desc="Sarita's partner in Mexican America and a Knockouts Tag Team Champion."),
            dict(mono="X", era="Indies &middot; 2015&ndash;2016, 2026&ndash;", name="Xelina",
                 desc="The name she used managing Austin Aries in ROH and wrestling in Shine and "
                      "Stardom. She took it back after the 2026 release."),
            dict(mono="ZV", era="WWE &middot; 2017&ndash;2021", name="Zelina Vega",
                 desc="Andrade's manager in NXT and on the main roster, then a singles wrestler "
                      "after their September 2020 split."),
            dict(mono="QZ", era="WWE &middot; 2021&ndash;2022", name="Queen Zelina",
                 desc="The name that came with the Queen's Crown in October 2021, worn through the "
                      "tag title run with Carmella."),
            dict(mono="Z", era="WWE &middot; 2025&ndash;2026", name="Zelina",
                 desc="Shortened on November 2, 2025, three weeks after her heel turn with Aleister "
                      "Black."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From Divina Fly at 19 to two WWE releases and back to the independents.",
        rows=[
            dict(year="2010", title="Debut as Divina Fly",
                 desc="Loses to Brittney Savage on February 20, 2010 for NWS and WSU."),
            dict(year="2011", title="Rosita, Knockouts Tag champion",
                 desc="Signs with TNA in January, joins Mexican America, and wins the Knockouts Tag "
                      "Team Championship with Sarita at Victory Road on March 13."),
            dict(year="2013", title="Out of TNA",
                 desc="Her contract expires; the split is reported January 9. WWE gives her a tryout "
                      "on March 4."),
            dict(year="2015", title="Managing Austin Aries",
                 desc="Debuts in Ring of Honor on July 17, 2015 as Aries' manager, and in Global "
                      "Force Wrestling that June."),
            dict(year="2017", title="NXT, with Andrade",
                 desc="Signs in June and debuts as Andrade's manager. He wins the NXT Championship "
                      "at TakeOver: WarGames on November 18."),
            dict(year="2018", title="SmackDown and marriage",
                 desc="Andrade loses the title to Aleister Black on April 7. She is drafted to "
                      "SmackDown with Andrade on April 17 and marries Black that year."),
            dict(year="2020", title="First release",
                 desc="Splits from Andrade in September, loses to Asuka for the Raw Women's title "
                      "at Clash of Champions on September 27, and is released November 13."),
            dict(year="2021", title="Return and the Queen's Crown",
                 desc="Returns July 2, wins the first Queen's Crown on October 21, and wins the WWE "
                      "Women's Tag titles with Carmella on November 22."),
            dict(year="2022", title="WrestleMania, injury, Legado",
                 desc="Loses the tag titles at WrestleMania 38 on April 3, misses seven months after "
                      "surgery, and returns with Legado del Fantasma on October 7."),
            dict(year="2023", title="LWO and San Juan",
                 desc="Joins the revived LWO on March 31 and challenges Rhea Ripley at Backlash in "
                      "San Juan on May 6."),
            dict(year="2025", title="Women's U.S. champion",
                 desc="Moves to SmackDown in January, beats Chelsea Green for the title on April 25, "
                      "loses it to Giulia on June 27, and turns heel with Aleister Black on October 10."),
            dict(year="2026", title="Second release, Xelina",
                 desc="Released April 24. Wins at House of Glory on September 4, works PROGRESS, "
                      "and is pulled from her October 24 and 25 shows over a personal issue."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The women who decided her title nights.",
        cards=[
            dict(name="Rhea Ripley", slug="rhea-ripley",
                 desc="Vega and Carmella took the tag titles from Ripley and Nikki A.S.H. on "
                      "November 22, 2021. Ripley eliminated her from the 2022 Rumble and beat her "
                      "for the SmackDown Women's title at Backlash 2023 in San Juan."),
            dict(name="Chelsea Green", slug="chelsea-green",
                 desc="Vega took the Women's U.S. title from her on April 25, 2025 and beat her again "
                      "at Saturday Night's Main Event on May 24."),
            dict(name="Asuka", slug="asuka",
                 desc="Beat her on NXT in 2016, before Vega signed, and again by submission for the "
                      "Raw Women's title at Clash of Champions 2020."),
            dict(name="Giulia",
                 desc="Ended her U.S. title reign at 63 days on June 27, 2025 and won the August 1 "
                      "rematch."),
            dict(name="Iyo Sky", slug="iyo-sky",
                 desc="Won the 2023 Money in the Bank ladder match Vega was in, then beat her for the "
                      "WWE Women's title on SmackDown on August 25, 2023."),
            dict(name="Santos Escobar",
                 desc="Her Legado del Fantasma leader, who turned on the LWO on November 10, 2023 and "
                      "threw her out of Legado."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Film, Games &amp; Streaming",
        lead="She played AJ Lee in a movie and calls fights in Street Fighter.",
        rows=[
            dict(when="2012&ndash;15", title="Early films", kind="Film",
                 desc="Dorothy and the Witches of Oz (2012), Chilling Visions: 5 Senses of Fear, Self "
                      "Storage and Army of the Damned (2013), and Hope Bridge (2015)."),
            dict(when="2019", title="Fighting with My Family", kind="Film",
                 desc="Plays AJ Lee opposite Florence Pugh in the film about Paige."),
            dict(when="2020&ndash;", title="theatrinidad", kind="Twitch",
                 desc="Her Twitch channel, active since 2020, and part of the dispute behind her 2020 "
                      "release."),
            dict(when="2023", title="Street Fighter 6", kind="Game",
                 desc="An in-game commentator."),
            dict(when="2023&ndash;", title="ZELVXandCharlieGirl", kind="Podcast",
                 desc="Co-hosted with Cheree Crowley, formerly Dakota Kai, from August 2023."),
            dict(when="Games", title="WWE video games", kind="Game",
                 desc="A non-playable manager in WWE 2K19; playable in WWE 2K20, 2K23, 2K24, 2K25 and "
                      "2K26."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1st",    "Queen's Crown winner"),
            ("17,944", "Saw her in San Juan"),
            ("63",     "Day U.S. title reign"),
        ],
        rows=[
            dict(name="First Queen's Crown winner",
                 sub="October 21, 2021, Crown Jewel. Beat Toni Storm, Carmella and Doudrop."),
            dict(name="Managed an NXT Champion",
                 sub="Andrade won the title at TakeOver: WarGames on November 18, 2017 and held it "
                     "140 days."),
            dict(name="Champion in TNA and in WWE",
                 sub="Knockouts Tag Team Championship in 2011, WWE Women's Tag Team Championship in "
                     "2021, Women's U.S. Championship in 2025."),
            dict(name="A standing ovation in a loss",
                 sub="Backlash, May 6, 2023, San Juan, after the SmackDown Women's title match with "
                     "Rhea Ripley. Wikipedia notes she was then WWE's only woman of Puerto Rican descent."),
            dict(name="First singles title after 15 years",
                 sub="April 25, 2025, fifteen years after her February 2010 debut."),
            dict(name="PWI Inspirational Wrestler of the Year",
                 sub="2011, the year she won the Knockouts Tag titles."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 131-day tag "
                  "reign is Wikipedia's figure; the dates give 132 by plain subtraction."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Superstar profile", href="https://www.wwe.com/superstars/zelina-vega"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Zelina_Vega"),
        dict(k="Wikipedia", v="Backlash 2023", href="https://en.wikipedia.org/wiki/Backlash_(2023)"),
        dict(k="Wikipedia", v="Latino World Order", href="https://en.wikipedia.org/wiki/Latino_World_Order"),
        dict(k="Sports Illustrated", v="April 2026 WWE releases",
             href="https://www.si.com/fannation/wrestling/wwe/nikki-cross-alba-fyre-and-zoey-stark-among-new-round-of-wwe-departures"),
        dict(k="Wrestling Inc", v="As Xelina, October 2026",
             href="https://www.wrestlinginc.com/2277491/fka-zelina-vega-thinks-wwe-work-ahead-time/"),
        dict(k="Fightful", v="Off the October PROGRESS and OTT shows",
             href="https://www.fightful.com/?p=334025"),
        dict(k="Fightful", v="Women's U.S. title win",
             href="https://www.fightful.com/wrestling/zelina-vega-wins-wwe-women-s-us-title-wwe-smackdown"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/zelina-vega.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Zelina Vega still in WWE?",
            a="No. WWE released her on April 24, 2026, along with her husband Aleister Black, in the "
              "cuts after WrestleMania 42. She now wrestles as Xelina.",
            q_ld="Is Zelina Vega still in WWE?",
            a_ld="No. WWE released Zelina Vega on April 24, 2026, along with her husband Aleister "
                 "Black. She now wrestles on the independent circuit as Xelina."),
        dict(
            q="What is Zelina Vega doing in 2026?",
            a="She won a triple threat at House of Glory on September 4, 2026 and wrestled twice for "
              "PROGRESS. On October 15, PROGRESS and OTT pulled her and Tommy End from their October "
              "24 and 25 shows over a personal issue. PROGRESS said they would return in 2027.",
            q_ld="What is Zelina Vega doing in 2026?",
            a_ld="As of November 9, 2026, Zelina Vega is a free agent wrestling as Xelina. She won a "
                 "triple threat at House of Glory on September 4, 2026 and wrestled for PROGRESS. She "
                 "was pulled from October 24 and 25 bookings over a personal issue, and PROGRESS said "
                 "she would return in 2027."),
        dict(
            q="Was Zelina Vega in TNA?",
            a="Yes, as Rosita, from 2011 to early 2013. She was part of Mexican America with Sarita, "
              "Hernandez and Anarquia, and won the Knockouts Tag Team Championship with Sarita at "
              "Victory Road on March 13, 2011.",
            q_ld="Did Zelina Vega wrestle in TNA?",
            a_ld="Yes. Zelina Vega wrestled in TNA as Rosita from 2011 to 2013 as part of Mexican "
                 "America. She and Sarita won the TNA Knockouts Tag Team Championship at Victory Road "
                 "on March 13, 2011."),
        dict(
            q="Did Zelina Vega manage Andrade?",
            a="Yes. She debuted in NXT in 2017 as Andrade &ldquo;Cien&rdquo; Almas' manager. He won "
              "the NXT Championship from Drew McIntyre at TakeOver: WarGames on November 18, 2017, and "
              "she stayed with him on the main roster until September 2020.",
            q_ld="Did Zelina Vega manage Andrade?",
            a_ld="Yes. Zelina Vega managed Andrade Cien Almas in NXT from 2017, including his NXT "
                 "Championship win over Drew McIntyre at TakeOver: WarGames on November 18, 2017, and "
                 "on WWE's main roster until September 2020."),
        dict(
            q="Why was Zelina Vega released in 2020?",
            a="WWE released her on November 13, 2020. Reports tied it to her opposition to WWE's move "
              "to control wrestlers' third-party accounts such as Twitch. WWE did not confirm that "
              "reason. She returned on July 2, 2021.",
            q_ld="Why did WWE release Zelina Vega in 2020?",
            a_ld="WWE released Zelina Vega on November 13, 2020. Reports said the release followed her "
                 "opposition to WWE's demand to control talent's third-party accounts such as Twitch. "
                 "She returned to WWE on July 2, 2021."),
        dict(
            q="Who did Zelina Vega beat to win the Queen's Crown?",
            a="Toni Storm in the first round, Carmella in the semifinal, and Doudrop in the final at "
              "Crown Jewel on October 21, 2021. It was the first Queen's Crown tournament.",
            q_ld="Who did Zelina Vega beat to win the Queen's Crown?",
            a_ld="Zelina Vega won the inaugural 2021 Queen's Crown tournament by beating Toni Storm, "
                 "Carmella, and Doudrop in the final at WWE Crown Jewel on October 21, 2021."),
        dict(
            q="How long were Carmella and Zelina Vega tag team champions?",
            a="131 days, by Wikipedia's count. They won the WWE Women's Tag Team Championship from Rhea "
              "Ripley and Nikki A.S.H. on Raw on November 22, 2021 and lost it at WrestleMania 38 on "
              "April 3, 2022.",
            q_ld="How long did Carmella and Zelina Vega hold the WWE Women's Tag Team Championship?",
            a_ld="Carmella and Zelina Vega held the WWE Women's Tag Team Championship for 131 days, from "
                 "November 22, 2021 to April 3, 2022, when they lost it at WrestleMania 38."),
        dict(
            q="Did Zelina Vega beat Rhea Ripley at Backlash 2023?",
            a="No. Ripley retained the SmackDown Women's Championship in 7:10 at Backlash in San Juan, "
              "Puerto Rico, on May 6, 2023. The crowd gave Vega a standing ovation after the match.",
            q_ld="Did Zelina Vega beat Rhea Ripley at Backlash 2023?",
            a_ld="No. Rhea Ripley beat Zelina Vega to retain the SmackDown Women's Championship at WWE "
                 "Backlash in San Juan, Puerto Rico, on May 6, 2023. The crowd gave Vega a standing "
                 "ovation afterward."),
        dict(
            q="Did Zelina Vega win the Women's United States Championship?",
            a="Yes, once. She beat Chelsea Green on SmackDown on April 25, 2025 for her first singles "
              "title, retained against Green on May 24, and lost it to Giulia on June 27, 2025 after "
              "63 days.",
            q_ld="Did Zelina Vega win the WWE Women's United States Championship?",
            a_ld="Yes. Zelina Vega won the WWE Women's United States Championship from Chelsea Green on "
                 "SmackDown on April 25, 2025 and lost it to Giulia on June 27, 2025, a 63-day reign."),
        dict(
            q="Was Zelina Vega in the LWO?",
            a="Yes. Rey Mysterio revived the Latino World Order on March 31, 2023 and invited Legado del "
              "Fantasma, including Vega. She left when she moved to SmackDown in January 2025.",
            q_ld="Was Zelina Vega a member of the LWO?",
            a_ld="Yes. Zelina Vega joined the Latino World Order when Rey Mysterio revived it on March "
                 "31, 2023, and left the group in January 2025 after moving to SmackDown."),
        dict(
            q="Who is Zelina Vega married to?",
            a="Tom B&uuml;dgen, known as Aleister Black in WWE, Malakai Black in AEW and Tommy End on "
              "the independents. They married in 2018.",
            q_ld="Who is Zelina Vega's husband?",
            a_ld="Zelina Vega is married to wrestler Tom Budgen, known as Aleister Black in WWE and "
                 "Malakai Black in AEW. They married in 2018."),
    ],

    # ---------------------------------------------------------------- tape
    tape=[
        dict(label="Real name", value="Thea Megan Trinidad", sub="married name B&uuml;dgen"),
        dict(label="Born", value="December 27, 1990", sub="Queens, New York &middot; age 35"),
        dict(label="Billed from", value="Queens, New York", sub="per WWE.com; Wikipedia also lists Puerto Vallarta"),
        dict(label="Height", value="5&#8242;1&#8243;", sub="155 cm, as billed; no billed weight published"),
        dict(label="Trained by", value="T. J. Perkins &middot; Javi-Air &middot; Azrieal",
             sub="then Arturo Beristain and Tony Salazar in CMLL, and the WWE Performance Center"),
        dict(label="Debut", value="February 20, 2010", sub="as Divina Fly, NWS and WSU"),
        dict(label="WWE runs", value="2017&ndash;2020 &middot; 2021&ndash;2026",
             sub="released November 13, 2020 and April 24, 2026"),
        dict(label="Heritage", value="Puerto Rican descent"),
        dict(label="Also known as", value="Rosita &middot; Xelina &middot; Queen Zelina &middot; Divina Fly"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1990-12-27",
    bornplace="Queens, New York City, United States",
    nationality="United States",
    height_cm=155,
    ld=dict(
        alternateName=["Thea Trinidad", "Rosita", "Xelina", "Queen Zelina", "Divina Fly", "Zelina"],
        award=["WWE Women's United States Championship (1 reign, 2025)",
               "WWE Women's Tag Team Championship (1 reign, with Carmella, 2021-2022)",
               "Queen's Crown tournament winner (2021)",
               "TNA Knockouts Tag Team Championship (1 reign, with Sarita, 2011)",
               "PWI Inspirational Wrestler of the Year (2011)"],
        knowsAbout=["Professional wrestling", "WWE", "TNA", "Wrestling management", "Streaming"],
        description="Zelina Vega is an American professional wrestler of Puerto Rican descent from "
                    "Queens, New York. She wrestled in TNA as Rosita, winning the Knockouts Tag Team "
                    "Championship with Sarita in 2011, then managed Andrade in NXT and WWE. She won "
                    "the inaugural Queen's Crown in 2021, the WWE Women's Tag Team Championship with "
                    "Carmella, and the WWE Women's United States Championship in 2025. WWE released "
                    "her on April 24, 2026, and she now wrestles as Xelina.",
        sameAs=["https://en.wikipedia.org/wiki/Zelina_Vega",
                "https://www.wwe.com/superstars/zelina-vega"],
    ),
)
