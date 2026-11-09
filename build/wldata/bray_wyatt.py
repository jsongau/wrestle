# -*- coding: utf-8 -*-
"""Bray Wyatt - dossier data.

Compiled November 9, 2026, from data/bray-wyatt.md (every fact there carries a
URL). New page; there was no earlier Wrestle Lore page to harvest.

Legends rule: Windham Rotunda died on August 24, 2023, at 36. WWE announced the
death without a cause, and no official cause was found in an opened source. A
Fightful report of a heart attack is recorded in the .md with a flag, and is NOT
stated on this page. The "now" fields describe legacy only.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No star rating for any Wyatt match was opened in a source.
  * No social links. No official memorial account was verified.
  * No Right Now pulse. He died in 2023.
  * The FCW tag title reigns are in Championships, not the table: the source gives
    no opponents. Money in the Bank 2014, the 2020 Swamp Fight and Money in the Bank
    2020 were not confirmed in an opened source and are left out.
  * The Code Orange cover of his theme is mentioned without a track title, which
    was not confirmed.
"""

ROWS = [
    # ---- NXT
    dict(result="W", date="2012-07-11", promo="NXT", landmark=True,
         event="NXT", opponent="Aiden English",
         stip="Debut as Bray Wyatt, after the Husky Harris run", title=""),
    # ---- WWE main roster, the Wyatt Family years
    dict(result="W", date="2013-08-18", promo="WWE",
         event="SummerSlam 2013", opponent="Kane",
         stip="Ring of Fire match", title=""),
    dict(result="W", date="2013-12-15", promo="WWE", type="tag",
         event="TLC 2013", opponent="Daniel Bryan",
         stip="3-on-1 handicap, with Luke Harper and Erick Rowan", title=""),
    dict(result="W", date="2014-01-26", promo="WWE", landmark=True,
         event="Royal Rumble 2014", opponent="Daniel Bryan",
         stip="Singles, ends the feud that began with Bryan joining the family", title=""),
    dict(result="W", date="2014-02-23", promo="WWE", type="tag", landmark=True,
         event="Elimination Chamber 2014", opponent="The Shield",
         stip="Six-man tag, with Harper and Rowan", title=""),
    dict(result="W", date="2014-03-03", promo="WWE", type="tag",
         event="Raw", opponent="The Shield",
         stip="Six-man rematch, same result", title=""),
    dict(result="L", date="2014-04-06", promo="WWE", landmark=True,
         event="WrestleMania XXX", opponent="John Cena",
         stip="His first WrestleMania singles match", title=""),
    dict(result="W", date="2014-05-04", promo="WWE",
         event="Extreme Rules 2014", opponent="John Cena",
         stip="Steel cage", title=""),
    dict(result="L", date="2014-06-01", promo="WWE", landmark=True,
         event="Payback 2014", opponent="John Cena",
         stip="Last Man Standing; PWI Match of the Year", title=""),
    dict(result="W", date="2014-08-17", promo="WWE",
         event="SummerSlam 2014", opponent="Chris Jericho",
         stip="Singles (result confirmed by headline only)", title=""),
    dict(result="W", date="2014-12-14", promo="WWE",
         event="TLC 2014", opponent="Dean Ambrose",
         stip="Tables, Ladders and Chairs match", title=""),
    dict(result="L", date="2015-03-29", promo="WWE", landmark=True,
         event="WrestleMania 31", opponent="The Undertaker",
         stip="Singles", title=""),
    dict(result="L", date="2015-08-23", promo="WWE", type="tag",
         event="SummerSlam 2015", opponent="Roman Reigns & Dean Ambrose",
         stip="Tag, with Luke Harper", title=""),
    dict(result="L", date="2015-10-25", promo="WWE",
         event="Hell in a Cell 2015", opponent="Roman Reigns",
         stip="Hell in a Cell match", title=""),
    dict(result="L", date="2015-11-22", promo="WWE", type="tag",
         event="Survivor Series 2015", opponent="The Undertaker & Kane",
         stip="Tag, with Harper, on The Undertaker's 25th anniversary", title=""),
    dict(result="W", date="2016-07-24", promo="WWE", type="tag",
         event="Battleground 2016", opponent="The New Day",
         stip="Six-man tag, with Harper and Rowan", title=""),
    dict(result="L", date="2016-09-11", promo="WWE",
         event="Backlash 2016", opponent="Kane",
         stip="No Holds Barred", title=""),
    dict(result="W", date="2016-11-20", promo="WWE", type="tag",
         event="Survivor Series 2016", opponent="Team Raw",
         stip="5-on-5 elimination; he and Randy Orton were the last two survivors", title=""),
    dict(result="W", date="2016-12-04", promo="WWE", type="tag", landmark=True,
         event="TLC 2016", opponent="Heath Slater & Rhyno",
         stip="Tag, with Randy Orton; Harper also champion under the Freebird Rule",
         title="SmackDown Tag Team Championship"),
    dict(result="L", date="2016-12-27", promo="WWE", type="tag",
         event="SmackDown", opponent="American Alpha",
         stip="Four-way elimination; Orton hit Harper by mistake and Harper was pinned",
         title="SmackDown Tag Team Championship"),
    dict(result="W", date="2017-02-12", promo="WWE", type="tag", landmark=True,
         event="Elimination Chamber 2017", opponent="John Cena, AJ Styles, The Miz, Dean Ambrose & Baron Corbin",
         stip="Chamber match; pinned Styles, then Cena with Sister Abigail",
         title="WWE Championship"),
    dict(result="L", date="2017-04-02", promo="WWE", landmark=True,
         event="WrestleMania 33", opponent="Randy Orton",
         stip="Ends a 49-day reign", title="WWE Championship"),
    dict(result="W", date="2017-04-30", promo="WWE",
         event="Payback 2017", opponent="Randy Orton",
         stip="House of Horrors match, title not at stake", title=""),
    dict(result="W", date="2017-07-09", promo="WWE",
         event="Great Balls of Fire", opponent="Seth Rollins",
         stip="Singles", title=""),
    dict(result="L", date="2017-08-20", promo="WWE",
         event="SummerSlam 2017", opponent="Finn Balor",
         stip="Against Balor's Demon persona", title=""),
    # ---- 2018, Matt Hardy
    dict(result="L", date="2018-03-19", promo="WWE",
         event="Raw: The Ultimate Deletion", opponent="Matt Hardy",
         stip="Cinematic match at the Hardy compound", title=""),
    dict(result="W", date="2018-04-27", promo="WWE", type="tag", landmark=True,
         event="Greatest Royal Rumble", opponent="Cesaro & Sheamus",
         stip="Tag, with Matt Hardy, for the vacant titles", title="Raw Tag Team Championship"),
    dict(result="L", date="2018-07-15", promo="WWE", type="tag",
         event="Extreme Rules 2018", opponent="The B-Team",
         stip="Tag, with Matt Hardy", title="Raw Tag Team Championship"),
    # ---- The Fiend
    dict(result="W", date="2019-08-11", promo="WWE", landmark=True,
         event="SummerSlam 2019", opponent="Finn Balor",
         stip="The Fiend's in-ring debut", title=""),
    dict(result="NC", date="2019-10-06", promo="WWE",
         event="Hell in a Cell 2019", opponent="Seth Rollins",
         stip="Hell in a Cell; stopped by referee Rod Zapata", title="Universal Championship"),
    dict(result="W", date="2019-10-31", promo="WWE", landmark=True,
         event="Crown Jewel 2019", opponent="Seth Rollins",
         stip="Falls Count Anywhere; first Universal reign", title="Universal Championship"),
    dict(result="W", date="2019-11-24", promo="WWE",
         event="Survivor Series 2019", opponent="Daniel Bryan",
         stip="Title retained", title="Universal Championship"),
    dict(result="W", date="2019-12-15", promo="WWE",
         event="TLC 2019", opponent="The Miz",
         stip="Non-title, as Bray Wyatt; Bryan returned afterward", title=""),
    dict(result="W", date="2020-01-26", promo="WWE",
         event="Royal Rumble 2020", opponent="Daniel Bryan",
         stip="Strap match; title retained", title="Universal Championship"),
    dict(result="L", date="2020-02-27", promo="WWE", landmark=True,
         event="Super ShowDown 2020", opponent="Goldberg",
         stip="Riyadh; ends a 118-day reign", title="Universal Championship"),
    dict(result="W", date="2020-04-05", promo="WWE", landmark=True,
         event="WrestleMania 36", opponent="John Cena",
         stip="Firefly Fun House match, Night 2", title=""),
    dict(result="W", date="2020-08-23", promo="WWE", landmark=True,
         event="SummerSlam 2020", opponent="Braun Strowman",
         stip="Falls Count Anywhere; second Universal reign", title="Universal Championship"),
    dict(result="L", date="2020-08-30", promo="WWE",
         event="Payback 2020", opponent="Roman Reigns & Braun Strowman",
         stip="No Holds Barred triple threat won by Reigns; ends a 7-day reign",
         title="Universal Championship"),
    dict(result="L", date="2020-12-20", promo="WWE",
         event="TLC 2020", opponent="Randy Orton",
         stip="Firefly Inferno match; Orton set The Fiend on fire", title=""),
    dict(result="L", date="2021-04-11", promo="WWE",
         event="WrestleMania 37", opponent="Randy Orton",
         stip="RKO after Alexa Bliss distracted him, Night 2", title=""),
    # ---- the return
    dict(result="W", date="2023-01-28", promo="WWE", landmark=True,
         event="Royal Rumble 2023", opponent="LA Knight",
         stip="The first Pitch Black match; his last televised match", title=""),
]

DATA = dict(
    slug="bray-wyatt",
    name="Bray Wyatt",
    realname="Windham Lawrence Rotunda",
    epithet="The New Face of Fear",
    hook="Record, Titles & the Fiend",
    art="bray-wyatt",

    meta_desc=("Bray Wyatt, born Windham Rotunda: Husky Harris, the Wyatt Family, the 2017 WWE "
               "Championship, the Firefly Fun House and two Universal titles as The Fiend, the 2022 "
               "return and his death in 2023 at 36. Full sourced record and career."),
    og_desc=("Husky Harris, the Wyatt Family lantern, the Elimination Chamber title win, the Fiend, "
             "the Fun House match with John Cena, and the Wyatt Sicks his brother built after him, "
             "all sourced."),
    tw_desc="Bray Wyatt: three world titles, two personas nobody else could play, and a legacy his brother carried on.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2009",
    height_imp="6&#8242;3&#8243;",
    weight_lb="285",
    world_titles="3",
    vitals_tagline="Husky Harris to The Fiend",
    support_note="Watch &middot; Shop &middot; Read",
    sp_items=[
        dict(ic="BI", title="Bray Wyatt: Becoming Immortal", sub="Documentary · Peacock, 2024",
             tag="Watch", href="https://wwe.com/amp/article/bray-wyatt-becoming-immortal-premiering-april-1"),
        dict(ic="W", title="Legends Merch", sub="WWE Shop", tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="WK", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Bray_Wyatt"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="WWE Champion 2017 &middot; Universal Champion twice as The Fiend &middot; third generation",
    hero_tag=("Brooksville, Florida &middot; <em>FCW &middot; NXT &middot; WWE &middot; "
              "2009&ndash;2023</em>"),
    now_label="1987&ndash;2023",
    now_bold="Died August 24, 2023, at 36",
    now_tail=(" &middot; at home in Brooksville, Florida. WWE did not announce a cause. He is not in "
              "the WWE Hall of Fame as of November 9, 2026. The Wyatt Sicks, the faction his brother "
              "built from his Fun House characters, ran from 2024 until WWE released its members on "
              "April 24, 2026"),
    hstats=[
        dict(value="3",  x=True,  label="World Titles"),
        dict(value="2",  x=True,  label="Tag Team Titles"),
        dict(value="2",  x=True,  label="Observer Best Gimmick"),
        dict(value="12", x=False, label="Years with WWE"),
    ],
    ghost_link="From Husky Harris to the lantern to the Fun House",
    vlabel="Est. 2009 &middot; Brooksville, Florida",
    mono="BW",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Bray Wyatt</b> made characters that no one else in WWE could have played. He was a "
        "cult leader with a lantern, then the gentle host of a children's "
        "show called the Firefly Fun House, then The Fiend, a masked figure who came out of that "
        "show and won the Universal Championship twice. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">world champion: the WWE Championship in 2017 and the Universal Championship in 2019 and 2020</span></span>'
        "He won the WWE Championship inside the Elimination Chamber in Phoenix on February 12, "
        "2017, pinning AJ Styles and then John Cena with Sister Abigail, and lost it to Randy "
        "Orton at WrestleMania 33 after 49 days. As The Fiend he took the Universal title from "
        "Seth Rollins at Crown Jewel on October 31, 2019 and from Braun Strowman at SummerSlam "
        "on August 23, 2020.",

        "He was born Windham Lawrence Rotunda in Brooksville, Florida, on May 23, 1987. His "
        "father is Mike Rotunda, who wrestled as IRS. His grandfather was Blackjack Mulligan, his "
        "uncles are Barry and Kendall Windham, and his younger brother Taylor wrestled as Bo "
        "Dallas. He won a state wrestling title at Hernando High School in 2005 and played "
        "college football at Troy University before signing with WWE's developmental territory. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2010</span>'
        '<span class="pull-cap">Husky Harris on NXT season 2, with Cody Rhodes as his Pro</span></span>'
        "He debuted in Florida Championship Wrestling on February 5, 2009, won its tag titles "
        "twice with his brother, and reached television as Husky Harris on NXT in 2010. He "
        "joined The Nexus that October and stayed into the CM Punk-led New Nexus, until Randy "
        "Orton punted him off television on January 31, 2011.",

        "Back in developmental he became Bray Wyatt, debuting on NXT on July 11, 2012. That "
        "November he founded The Wyatt Family with Luke Harper and Erick Rowan, and on July 8, "
        "2013 the group arrived on Raw by attacking Kane. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2014</span>'
        '<span class="pull-cap">PWI Match of the Year: the Last Man Standing match with John Cena at Payback</span></span>'
        "Over the next three years he beat Daniel Bryan at the Royal Rumble, led the family past "
        "The Shield at Elimination Chamber, lost to Cena at WrestleMania XXX and beat him in a "
        "cage at Extreme Rules, and lost to The Undertaker at WrestleMania 31. In 2018 he and "
        "Matt Hardy won the Raw Tag Team titles. In 2019 the Fun House began, and The Fiend "
        "beat Finn Balor at SummerSlam in his first match. At WrestleMania 36 The Fiend beat "
        "Cena in the Firefly Fun House match, a filmed trip through wrestling history.",

        "Three things are often repeated about him that the record does not support. He never "
        "held the NXT Tag Team Championship; Harper and Rowan won it in 2013 as his family, "
        "without him. He is not in the WWE Hall of Fame as of November 9, 2026; his family was "
        "honored at the 2024 ceremony that inducted his father and uncle as the US Express. And "
        "WWE never announced a cause of death. Triple H wrote only that he had passed "
        "unexpectedly.",

        "WWE released him on July 31, 2021, after twelve years with the company. He came back at "
        "Extreme Rules on October 8, 2022, after weeks of White Rabbit teasers, with his brother "
        "playing Uncle Howdy beside him. He won his last televised match on January 28, 2023, "
        "beating LA Knight in the first Pitch Black match at the Royal Rumble. He left television "
        "with an illness that February and died at home on August 24, 2023, at 36. WWE held a "
        "ten-bell salute on SmackDown the next night. In April 2024 Peacock released Bray Wyatt: "
        "Becoming Immortal, narrated by The Undertaker. Two months later Taylor Rotunda returned "
        "as Uncle Howdy at the head of the Wyatt Sicks, a faction built from the Fun House "
        "characters. They held the WWE Tag Team titles for 196 days before WWE released them "
        "on April 24, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NXT", "WWE"],
        promo_labels={"NXT": "NXT", "WWE": "WWE"},
        stats=[
            ("3&times;", "World titles"),
            ("49",       "Day WWE title reign"),
            ("118",      "Day first Universal reign"),
            ("2&times;", "Tag titles"),
            ("2017",     "WWE Champion"),
            ("2023",     "Last match"),
        ],
        lead=("Forty-one documented bouts from his 2012 debut as Bray Wyatt to his last match in "
              "2023, a highlight subset and not a career count. No career win&ndash;loss total is "
              "published because none was verified. The FCW and Husky Harris years are in the "
              "timeline, not the table, because their matches could not be sourced with opponents. "
              "Filter by promotion or match type, tap a column header to sort, and turn spoilers on "
              "to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",        "World title reigns"),
            ("1&times;", "WWE Championship"),
            ("2&times;", "Universal Championship"),
            ("2&times;", "WWE tag titles"),
        ],
        lead=("Three world title reigns in three years, two of them as The Fiend. The shortest "
              "lasted seven days."),
        rows=[
            dict(ic="W", name="WWE Championship", count="1",
                 sub="Won February 12, 2017, Elimination Chamber, Phoenix, over John Cena, AJ Styles, "
                     "The Miz, Dean Ambrose and Baron Corbin &middot; lost to Randy Orton at WrestleMania "
                     "33, April 2, 2017 &middot; <b>49 days</b>"),
            dict(ic="U", name="WWE Universal Championship", count="2",
                 sub="As The Fiend &middot; October 31, 2019, Crown Jewel, from Seth Rollins; lost to "
                     "Goldberg at Super ShowDown, February 27, 2020 (<b>118 days</b>) &middot; August 23, "
                     "2020, SummerSlam, from Braun Strowman; lost at Payback, August 30, 2020, in a triple "
                     "threat won by Roman Reigns (7 days)"),
            dict(ic="SD", name="SmackDown Tag Team Championship", count="1",
                 sub="With Randy Orton, Luke Harper also recognized under the Freebird Rule &middot; won "
                     "December 4, 2016 at TLC from Heath Slater and Rhyno &middot; lost December 27, 2016 to "
                     "American Alpha"),
            dict(ic="R", name="Raw Tag Team Championship", count="1",
                 sub="With Matt Hardy &middot; won the vacant titles April 27, 2018 at the Greatest Royal "
                     "Rumble over Cesaro and Sheamus &middot; lost July 15, 2018 to The B-Team at Extreme "
                     "Rules"),
            dict(ic="FL", name="FCW Florida Tag Team Championship", count="2",
                 sub="With his brother, as Bo Rotundo &middot; June 2009 &middot; February 2 to March 15, 2012"),
            dict(ic="WO", name="Wrestling Observer Best Gimmick", count="2",
                 sub="2013, The Wyatt Family, shared with Harper and Rowan &middot; 2019, The Fiend"),
            dict(ic="PW", name="PWI Match of the Year", count="1",
                 sub="2014 &middot; the Last Man Standing match with John Cena at Payback"),
            dict(ic="YE", name="WWE Year-End Award, Male Wrestler of the Year", count="1",
                 sub="2019"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He led one family, and his brother built another after him.",
        cards=[
            dict(era="WWE &middot; 2010&ndash;2011",
                 name="The Nexus / The New Nexus",
                 members="Husky Harris with The Nexus, then CM Punk, David Otunga, Michael McGillicutty and Mason Ryan",
                 desc="He joined The Nexus in October 2010 and passed the New Nexus initiation in "
                      "January 2011. Randy Orton punted him off television on January 31."),
            dict(era="NXT &middot; WWE &middot; 2012&ndash;2017",
                 name="The Wyatt Family",
                 members="Bray Wyatt, Luke Harper, Erick Rowan; later Braun Strowman, Randy Orton; briefly Daniel Bryan",
                 desc="Founded November 7, 2012 and on Raw from July 8, 2013. Observer Best Gimmick "
                      "for 2013. Orton burned the family compound on February 28, 2017, and the group "
                      "was disbanded on May 9, 2017."),
            dict(era="WWE &middot; 2018",
                 name="With Matt Hardy",
                 members="Bray Wyatt, Woken Matt Hardy",
                 desc="Enemies through The Ultimate Deletion, then partners. Wyatt turned face by "
                      "helping Hardy win the WrestleMania 34 battle royal, and they won the Raw Tag "
                      "titles in Saudi Arabia."),
            dict(era="Legacy &middot; 2024&ndash;2026",
                 name="The Wyatt Sicks",
                 members="Uncle Howdy (Bo Dallas), Erick Rowan, Dexter Lumis, Joe Gacy, Nikki Cross",
                 desc="Built from Firefly Fun House characters and led by his brother. Debuted June 17, "
                      "2024, held the WWE Tag Team titles for 196 days, and were released on April "
                      "24, 2026. Wyatt was never a member; it was made after his death."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Seven names in fourteen years. The last three came out of each other.",
        cards=[
            dict(mono="AR", era="FCW &middot; 2009", name="Alex Rotundo / Duke Rotundo",
                 desc="The family name, slightly changed, from his debut on February 5, 2009. He won "
                      "the FCW tag titles with his brother."),
            dict(mono="HH", era="NXT &middot; WWE &middot; 2010&ndash;2011", name="Husky Harris",
                 desc="NXT season 2 rookie under Cody Rhodes, eliminated August 17, 2010, then a "
                      "Nexus member until Orton's punt."),
            dict(mono="AM", era="FCW &middot; 2011", name="Axel Mulligan",
                 desc="A March 2011 gimmick named for his grandfather. It never aired on FCW TV."),
            dict(mono="BW", era="NXT &middot; WWE &middot; 2012&ndash;2019", name="Bray Wyatt, the cult leader",
                 desc="The lantern-carrying leader of The Wyatt Family, with the Sister Abigail "
                      "finisher. The New Face of Fear in WWE's own headlines."),
            dict(mono="FH", era="WWE &middot; 2019&ndash;2021", name="Firefly Fun House host",
                 desc="A cheerful children's-show host with puppets, introduced in April 2019. The "
                      "puppets later became the Wyatt Sicks."),
            dict(mono="TF", era="WWE &middot; 2019&ndash;2021", name="The Fiend",
                 desc="The masked figure from the Fun House. Mandible Claw finisher, two Universal "
                      "titles, and the WrestleMania 36 win over John Cena."),
            dict(mono="UH", era="WWE &middot; 2022&ndash;2023", name="The returning Bray Wyatt",
                 desc="Back on October 8, 2022 as a face, with Uncle Howdy, played by his brother, "
                      "as his shadow."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Florida football player to the most talked-about character act of his era.",
        rows=[
            dict(year="2005", title="State champion",
                 desc="Wins a state wrestling title at Hernando High School, then plays college "
                      "football at the College of the Sequoias and Troy University."),
            dict(year="2009", title="FCW debut",
                 desc="Debuts in WWE's Florida developmental territory on February 5 as Alex Rotundo, "
                      "and wins the FCW tag titles with his brother in June."),
            dict(year="2010", title="Husky Harris",
                 desc="Joins NXT season 2 on June 2 with Cody Rhodes as his Pro, is eliminated August "
                      "17, and joins The Nexus in October."),
            dict(year="2011", title="Punted out",
                 desc="Part of CM Punk's New Nexus from January 3 until Randy Orton punts him on "
                      "January 31. Back in FCW as Axel Mulligan in March."),
            dict(year="2012", title="Bray Wyatt",
                 desc="Second FCW tag title reign from February 2. Debuts as Bray Wyatt on NXT on July "
                      "11 and founds The Wyatt Family on November 7."),
            dict(year="2013", title="The family arrives",
                 desc="Harper and Rowan win the NXT tag titles in May. The family debuts on Raw on "
                      "July 8; Wyatt beats Kane at SummerSlam."),
            dict(year="2014", title="Bryan, The Shield, Cena",
                 desc="Beats Daniel Bryan at the Royal Rumble and The Shield at Elimination Chamber, "
                      "loses to John Cena at WrestleMania XXX, beats him in a cage, and loses their "
                      "Last Man Standing match at Payback."),
            dict(year="2015", title="The Undertaker",
                 desc="Loses to The Undertaker at WrestleMania 31 and, with Harper, to the Brothers of "
                      "Destruction at Survivor Series. Braun Strowman joins in August."),
            dict(year="2016", title="Orton joins",
                 desc="Randy Orton joins in October; Wyatt and Orton win the SmackDown Tag titles at "
                      "TLC on December 4."),
            dict(year="2017", title="WWE Champion",
                 desc="Wins the Elimination Chamber on February 12, loses the title to Orton at "
                      "WrestleMania 33 on April 2, and beats him in the House of Horrors match."),
            dict(year="2018", title="Woken",
                 desc="Loses The Ultimate Deletion to Matt Hardy, turns face at WrestleMania 34, and "
                      "wins the Raw Tag titles with Hardy on April 27."),
            dict(year="2019", title="The Fun House and The Fiend",
                 desc="The Firefly Fun House begins in April. The Fiend beats Finn Balor at SummerSlam "
                      "and takes the Universal title from Seth Rollins at Crown Jewel on October 31."),
            dict(year="2020", title="Goldberg, Cena, Strowman",
                 desc="Loses the title to Goldberg on February 27, beats John Cena in the Firefly Fun "
                      "House match at WrestleMania 36, regains the title at SummerSlam, and loses it "
                      "to Roman Reigns a week later."),
            dict(year="2021", title="Released",
                 desc="Loses to Orton at WrestleMania 37 on April 11. WWE releases him on July 31."),
            dict(year="2022", title="The White Rabbit",
                 desc="Returns at Extreme Rules on October 8 after weeks of White Rabbit teasers."),
            dict(year="2023", title="Last match, and his death",
                 desc="Beats LA Knight in the first Pitch Black match on January 28. Leaves TV with an "
                      "illness in February and dies on August 24, at 36."),
            dict(year="2024", title="Becoming Immortal, the Wyatt Sicks",
                 desc="Peacock releases his documentary on April 1. His brother leads the Wyatt Sicks "
                      "onto Raw on June 17."),
            dict(year="2026", title="The Sicks are released",
                 desc="The Wyatt Sicks lose the WWE Tag titles on January 23 after 196 days. WWE "
                      "releases all of them on April 24."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="He worked best against the biggest names, and they all came back for more.",
        cards=[
            dict(name="John Cena", slug="john-cena",
                 desc="WrestleMania XXX, a cage at Extreme Rules and a Last Man Standing match at "
                      "Payback in 2014; the 2017 Chamber win, where Wyatt pinned him last; and the "
                      "WrestleMania 36 Firefly Fun House match."),
            dict(name="The Undertaker", slug="the-undertaker",
                 desc="Lost to him at WrestleMania 31, the year after the Streak ended, and to the "
                      "Brothers of Destruction at Survivor Series 2015. The Undertaker later narrated "
                      "his documentary."),
            dict(name="Randy Orton", slug="randy-orton",
                 desc="Family member, tag partner, then the man who burned the compound and took the "
                      "WWE title at WrestleMania 33. As The Fiend he lost to Orton at TLC 2020 and "
                      "WrestleMania 37."),
            dict(name="Daniel Bryan", slug="daniel-bryan",
                 desc="Joined the family for about two weeks at the end of 2013, then lost to Wyatt at "
                      "the 2014 Royal Rumble. Lost twice more to The Fiend in Universal title matches."),
            dict(name="Seth Rollins", slug="seth-rollins",
                 desc="Lost to Wyatt at Great Balls of Fire 2017. In 2019 their Hell in a Cell match "
                      "was stopped by the referee, and The Fiend took his Universal title at Crown "
                      "Jewel."),
            dict(name="Matt Hardy", slug="matt-hardy",
                 desc="The Ultimate Deletion in March 2018, then partners and Raw Tag champions a "
                      "month later."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="The Fun House was television. So was most of what he did.",
        rows=[
            dict(when="2019&ndash;21", title="Firefly Fun House", kind="TV",
                 desc="His recurring segment on WWE television, from April 2019. The WrestleMania 36 "
                      "match with John Cena was shot in the same style."),
            dict(when="2024", title="Bray Wyatt: Becoming Immortal", kind="Film",
                 desc="Peacock documentary released April 1, 2024, narrated by The Undertaker."),
            dict(when="2023", title="Diary of a Wimpy Kid Christmas: Cabin Fever", kind="Film",
                 desc="A brief voice cameo as a prison guard, released after his death."),
            dict(when="Games", title="WWE video games", kind="Game",
                 desc="Husky Harris in WWE '12; Bray Wyatt in WWE 2K15 through 2K20; The Fiend a "
                      "pre-order bonus for WWE 2K20."),
        ],
    ),

    # ---------------------------------------------------------------- walk-out
    theme=dict(
        kicker="Entrance theme",
        since="NXT &middot; 2012",
        track="Live in Fear",
        artist="Mark Crozer",
        meta="Released as Broken Out in Love &middot; his theme 2012&ndash;2018",
        note=("Mark Crozer's song Broken Out in Love played him to the ring as Live in Fear for six "
              "years. When The Fiend arrived, the metal band Code Orange recorded a heavier cover of "
              "the old theme for the new character."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=Bray+Wyatt+Live+in+Fear+Mark+Crozer"),
            dict(svc="Wikipedia", sub="Theme credits",
                 href="https://en.wikipedia.org/wiki/Bray_Wyatt"),
        ],
        lineage=[
            dict(date="2012", title="Live in Fear", who="Mark Crozer &middot; NXT, WWE"),
            dict(date="2019", title="The Fiend's theme", who="Code Orange cover &middot; WWE", now=True),
        ],
        foot=("Source: Wikipedia. The Code Orange track title was not confirmed, so it is not named. "
              "No Spotify id was verified, so the band ships links only."),
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("3",   "World title reigns"),
            ("2",   "Observer Best Gimmick awards"),
            ("No. 6", "PWI 500, 2014"),
        ],
        rows=[
            dict(name="Won the WWE Championship in the Elimination Chamber",
                 sub="February 12, 2017, Phoenix: pinned AJ Styles, then John Cena, the last man left."),
            dict(name="Two Universal Championship reigns as The Fiend",
                 sub="Crown Jewel 2019 over Seth Rollins and SummerSlam 2020 over Braun Strowman, "
                     "both Falls Count Anywhere matches."),
            dict(name="Beat John Cena at WrestleMania",
                 sub="WrestleMania 36, April 5, 2020, in the Firefly Fun House match, six years after "
                     "losing to him at WrestleMania XXX."),
            dict(name="Wrestling Observer Best Gimmick, twice",
                 sub="2013 for The Wyatt Family and 2019 for The Fiend."),
            dict(name="PWI Match of the Year, 2014",
                 sub="The Last Man Standing match with John Cena at Payback, June 1, 2014."),
            dict(name="WWE Male Wrestler of the Year, 2019",
                 sub="WWE's own year-end award; CBS Sports also named him Comeback Wrestler of the Year."),
            dict(name="Nearly 47 minutes in the 2015 Royal Rumble",
                 sub="Per Wikipedia's account of the match."),
            dict(name="The first Pitch Black match",
                 sub="Beat LA Knight at the Royal Rumble, January 28, 2023, his last televised match."),
            dict(name="Hernando County Sports Hall of Fame",
                 sub="Inducted for football in 2025."),
        ],
        footnote=("The awards cut both ways: the Observer also named the 2019 Hell in a Cell match "
                  "with Rollins its Worst Match, The Fiend its 2020 Worst Gimmick, and the 2017 Orton "
                  "program its Worst Feud. No career win-loss total appears here; none was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Bray_Wyatt"),
        dict(k="Wikipedia", v="The Wyatt Family", href="https://en.wikipedia.org/wiki/The_Wyatt_Family"),
        dict(k="Wikipedia", v="The Wyatt Sicks", href="https://en.wikipedia.org/wiki/The_Wyatt_Sicks"),
        dict(k="TV Insider", v="WWE's announcement of his death, August 24, 2023",
             href="https://www.tvinsider.com/1103316/wwe-bray-wyatt-windham-rotunda-dead-36"),
        dict(k="CBS Sports", v="Elimination Chamber 2017 report",
             href="https://www.cbssports.com/general/news/wwe-elimination-chamber-2017-results-bray-wyatt-wins-title-takes-out-cena-styles"),
        dict(k="WWE.com", v="Becoming Immortal premiere",
             href="https://wwe.com/amp/article/bray-wyatt-becoming-immortal-premiering-april-1"),
        dict(k="WWE.com", v="Release, July 31, 2021", href="https://www.wwe.com/article/bray-wyatt-released"),
        dict(k="Last Word on Sports", v="The Wyatt Sicks released, April 24, 2026",
             href="https://lastwordonsports.com/prowrestling/2026/04/24/full-list-of-wwe-releases-including-bo-dallas-nikki-cross-and-more-in-post-wrestlemania-cuts/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/bray-wyatt.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="When did Bray Wyatt die?",
            a="On August 24, 2023, at his home in Brooksville, Florida. He was 36. Triple H announced "
              "that day that he had passed unexpectedly, after a call from his father, Mike Rotunda. "
              "WWE did not announce a cause of death. SmackDown held a ten-bell salute the next night.",
            q_ld="When did Bray Wyatt die?",
            a_ld="Bray Wyatt, whose real name was Windham Rotunda, died on August 24, 2023, at his home "
                 "in Brooksville, Florida, at the age of 36. Triple H announced that he had passed "
                 "unexpectedly. WWE did not announce a cause of death."),
        dict(
            q="How many world titles did Bray Wyatt win?",
            a="Three. The WWE Championship once, at Elimination Chamber 2017, and the Universal "
              "Championship twice as The Fiend, at Crown Jewel 2019 and SummerSlam 2020.",
            q_ld="How many world championships did Bray Wyatt win?",
            a_ld="Bray Wyatt won three world championships: the WWE Championship at Elimination Chamber "
                 "on February 12, 2017, and the WWE Universal Championship twice as The Fiend, on "
                 "October 31, 2019 at Crown Jewel and August 23, 2020 at SummerSlam."),
        dict(
            q="How did Bray Wyatt win the WWE Championship?",
            a="In the Elimination Chamber match on February 12, 2017 in Phoenix. The field was John "
              "Cena, AJ Styles, The Miz, Dean Ambrose and Baron Corbin. He pinned Styles and then Cena "
              "with Sister Abigail. Randy Orton took the title from him at WrestleMania 33 after 49 days.",
            q_ld="How did Bray Wyatt win the WWE Championship?",
            a_ld="Bray Wyatt won the WWE Championship in the Elimination Chamber match on February 12, "
                 "2017, eliminating AJ Styles and then John Cena with Sister Abigail. He lost the title "
                 "to Randy Orton at WrestleMania 33 on April 2, 2017, after 49 days."),
        dict(
            q="What was The Fiend?",
            a="A masked horror persona that came out of his Firefly Fun House segments in 2019. The "
              "Fiend used the Mandible Claw, beat Finn Balor in his first match at SummerSlam 2019, and "
              "won the Universal Championship twice.",
            q_ld="What was The Fiend in WWE?",
            a_ld="The Fiend was Bray Wyatt's masked horror persona, introduced through his Firefly Fun "
                 "House segments in 2019. The Fiend debuted in the ring at SummerSlam on August 11, "
                 "2019, used the Mandible Claw as a finisher, and won the WWE Universal Championship "
                 "twice."),
        dict(
            q="What was the Firefly Fun House match?",
            a="The Fiend's WrestleMania 36 match with John Cena, which aired on April 5, 2020. It was a "
              "filmed piece that took Cena back through decades of wrestling history before The Fiend "
              "won. Cena had beaten Wyatt at WrestleMania XXX six years earlier.",
            q_ld="What was the Firefly Fun House match at WrestleMania 36?",
            a_ld="The Firefly Fun House match was a cinematic match at WrestleMania 36 on April 5, 2020, "
                 "in which The Fiend, Bray Wyatt, defeated John Cena after taking him through "
                 "decades of wrestling history."),
        dict(
            q="Who was Husky Harris?",
            a="Wyatt's first WWE television name. He joined NXT season 2 on June 2, 2010 with Cody "
              "Rhodes as his Pro, joined The Nexus that October, and was written off when Randy Orton "
              "punted him on January 31, 2011. He returned as Bray Wyatt in 2012.",
            q_ld="Was Bray Wyatt Husky Harris?",
            a_ld="Yes. Windham Rotunda wrestled as Husky Harris on NXT season 2 in 2010, mentored by "
                 "Cody Rhodes, and was a member of The Nexus until January 31, 2011. He returned to "
                 "television as Bray Wyatt in 2012."),
        dict(
            q="Who was in the Wyatt Family?",
            a="Bray Wyatt, Luke Harper and Erick Rowan from November 2012. Braun Strowman joined in "
              "2015, Randy Orton in 2016, and Daniel Bryan for about two weeks around New Year's 2014. "
              "The group was disbanded on May 9, 2017.",
            q_ld="Who were the members of the Wyatt Family?",
            a_ld="The Wyatt Family was founded by Bray Wyatt with Luke Harper and Erick Rowan on "
                 "November 7, 2012. Braun Strowman joined in 2015 and Randy Orton in 2016, and Daniel "
                 "Bryan was briefly a member around the start of 2014. The group disbanded on May 9, "
                 "2017."),
        dict(
            q="When was Bray Wyatt released, and when did he come back?",
            a="WWE released him on July 31, 2021, after twelve years. He returned at Extreme Rules on October 8, 2022, after weeks of White "
              "Rabbit teasers.",
            q_ld="When was Bray Wyatt released by WWE and when did he return?",
            a_ld="WWE released Bray Wyatt on July 31, 2021. He returned at Extreme Rules on October 8, "
                 "2022, following a White Rabbit teaser campaign."),
        dict(
            q="What was Bray Wyatt's last match?",
            a="He beat LA Knight in the first Pitch Black match at the Royal Rumble on January 28, "
              "2023. Uncle Howdy appeared during it. He left television with an illness that "
              "February.",
            q_ld="What was Bray Wyatt's last match?",
            a_ld="Bray Wyatt's last televised match was a win over LA Knight in a Pitch Black match at "
                 "the Royal Rumble on January 28, 2023."),
        dict(
            q="Who are the Wyatt Sicks?",
            a="The faction his brother Taylor Rotunda led as Uncle Howdy, built from the Firefly Fun "
              "House characters. They debuted on Raw on June 17, 2024 with Erick Rowan, Dexter Lumis, "
              "Joe Gacy and Nikki Cross, held the WWE Tag Team titles for 196 days, and were released "
              "by WWE on April 24, 2026.",
            q_ld="Who are the Wyatt Sicks?",
            a_ld="The Wyatt Sicks were a WWE faction led by Bray Wyatt's brother Taylor Rotunda as "
                 "Uncle Howdy, with Erick Rowan, Dexter Lumis, Joe Gacy and Nikki Cross, based on "
                 "characters from Bray Wyatt's Firefly Fun House. They debuted on June 17, 2024, held "
                 "the WWE Tag Team Championship from July 11, 2025 to January 23, 2026, and were "
                 "released on April 24, 2026."),
        dict(
            q="Is Bray Wyatt related to Bo Dallas and Mike Rotunda?",
            a="Yes. Mike Rotunda, who wrestled as IRS, is his father, and Bo Dallas is his younger "
              "brother. His grandfather was Blackjack Mulligan, and Barry and Kendall Windham are his "
              "uncles. Barry Windham helped train him.",
            q_ld="Who are Bray Wyatt's wrestling relatives?",
            a_ld="Bray Wyatt was the son of Mike Rotunda (IRS), the brother of Bo Dallas (Taylor "
                 "Rotunda), the grandson of Blackjack Mulligan, and the nephew of Barry and Kendall "
                 "Windham."),
        dict(
            q="Is Bray Wyatt in the WWE Hall of Fame?",
            a="Not as of November 9, 2026. His family was honored at the April 5, 2024 ceremony that "
              "inducted his father and his uncle Barry Windham as the US Express.",
            q_ld="Is Bray Wyatt in the WWE Hall of Fame?",
            a_ld="As of November 9, 2026, Bray Wyatt had not been inducted into the WWE Hall of Fame. "
                 "His family was honored at the April 5, 2024 ceremony that inducted his father Mike "
                 "Rotunda and uncle Barry Windham as the US Express."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Windham Lawrence Rotunda"),
        dict(label="Born", value="May 23, 1987", sub="Brooksville, Florida"),
        dict(label="Died", value="August 24, 2023", sub="Brooksville, Florida &middot; age 36"),
        dict(label="Billed from", value="Brooksville, Florida",
             sub="also Lafayette, Louisiana and Alabaster, Alabama in some eras"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="191 cm &middot; as billed"),
        dict(label="Weight", value="285 lb", sub="129 kg &middot; as billed"),
        dict(label="Trained by", value="Barry Windham &middot; FCW", sub="his uncle"),
        dict(label="Debut", value="February 5, 2009", sub="FCW, as Alex Rotundo"),
        dict(label="Last match", value="January 28, 2023",
             sub="W LA Knight, Pitch Black match, Royal Rumble"),
        dict(label="Finisher", value="Sister Abigail", sub="Mandible Claw as The Fiend"),
        dict(label="Family", value="Mike Rotunda &middot; Bo Dallas",
             sub="father and brother; grandson of Blackjack Mulligan"),
        dict(label="Also known as", value="Husky Harris &middot; The Fiend"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1987-05-23",
    bornplace="Brooksville, Florida, United States",
    nationality="United States",
    height_cm=191,
    weight_kg=129,
    alumni="Troy University",
    ld=dict(
        alternateName=["Windham Rotunda", "The Fiend", "Husky Harris", "Alex Rotundo", "Axel Mulligan"],
        award=["WWE Championship (1 reign, 2017)",
               "WWE Universal Championship (2 reigns, 2019-2020, as The Fiend)",
               "SmackDown Tag Team Championship (1 reign, with Randy Orton and Luke Harper, 2016)",
               "Raw Tag Team Championship (1 reign, with Matt Hardy, 2018)",
               "FCW Florida Tag Team Championship (2 reigns, with Bo Rotundo)",
               "Wrestling Observer Newsletter Best Gimmick (2013, 2019)",
               "Pro Wrestling Illustrated Match of the Year (2014)",
               "WWE Year-End Award Male Wrestler of the Year (2019)"],
        knowsAbout=["Professional wrestling", "WWE", "Character work", "Horror"],
        description="Bray Wyatt, born Windham Rotunda (1987-2023), was an American professional "
                    "wrestler. A third-generation wrestler, he wrestled as Husky Harris before leading "
                    "The Wyatt Family, won the WWE Championship at Elimination Chamber in 2017, and won "
                    "the WWE Universal Championship twice as The Fiend, a persona that grew out of his "
                    "Firefly Fun House segments. He died on August 24, 2023, at 36.",
        sameAs=["https://en.wikipedia.org/wiki/Bray_Wyatt"],
    ),
)
