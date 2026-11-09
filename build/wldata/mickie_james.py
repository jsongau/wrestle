# -*- coding: utf-8 -*-
"""Mickie James - dossier data.

Compiled November 9, 2026, from data/mickie-james.md (every fact there carries a
URL). New page; no old page existed to harvest. She is active part-time: a 2025
TNA Hall of Famer who returned to TNA at No Surrender on February 13, 2026,
lost a six-woman tag at Rebellion on April 11, 2026, and refereed the Knockouts
title match at Bound for Glory 2026.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No star rating for any of her matches was verified.
  * No walk-out band. "Hardcore Country" is confirmed as her TNA entrance theme,
    but no streaming link was verified, and the band needs one.
  * No social links in the support panel beyond the official site and WWE.com.
  * Undated bouts stay in the prose, not the table: SummerSlam 2008 (title loss
    to Beth Phoenix), WrestleMania 33, the 2018 Elimination Chamber, the Last
    Rodeo wins over Gisele Shaw, Mia Yim and Taylor Wilde, No Surrender 2023,
    and the Bound for Glory 2023 loss to Trinity. Their exact dates were not in
    an opened source.
  * slot5 is "before" (Alexis Laree, TNA 2002-03, OVW), because her only stable
    was Raven's Gathering, which is a pre-WWE fact anyway.
"""

ROWS = [
    # ---- NWA-TNA as Alexis Laree
    dict(result="L", date="2003-04-02", promo="TNA",
         event="TNA weekly PPV", opponent="Trinity",
         stip="Her first singles match, as Alexis Laree", title=""),
    dict(result="W", date="2003-04-16", promo="TNA", type="tag", landmark=True,
         event="TNA weekly PPV", opponent="Jeff Jarrett",
         stip="Clockwork Orange House of Fun, with The Gathering; the first woman in one", title=""),
    # ---- WWE, first run
    dict(result="W", date="2006-04-02", promo="WWE", landmark=True,
         event="WrestleMania 22", opponent="Trish Stratus",
         stip="The obsessed-fan payoff; first title, ends Trish's 448-day reign",
         title="WWE Women's Championship"),
    dict(result="L", date="2006-08-14", promo="WWE",
         event="Raw", opponent="Lita",
         stip="Title lost after Lita hit her with the belt", title="WWE Women's Championship"),
    dict(result="L", date="2006-11-05", promo="WWE",
         event="Cyber Sunday", opponent="Lita",
         stip="Lumberjill tournament final for the vacant title", title="WWE Women's Championship"),
    dict(result="W", date="2006-11-26", promo="WWE", landmark=True,
         event="Survivor Series", opponent="Lita",
         stip="Second title, in Lita's retirement match", title="WWE Women's Championship"),
    dict(result="L", date="2007-02-19", promo="WWE",
         event="WWE", opponent="Melina",
         stip="Title change", title="WWE Women's Championship"),
    dict(result="W", date="2007-04-24", promo="WWE", type="tag",
         event="House show, Paris", opponent="Victoria & Melina",
         stip="Triple threat; third title", title="WWE Women's Championship"),
    dict(result="L", date="2007-04-24", promo="WWE",
         event="House show, Paris", opponent="Melina",
         stip="Immediate rematch; the shortest reign in the title's history, under an hour",
         title="WWE Women's Championship"),
    dict(result="W", date="2008-04-14", promo="WWE", landmark=True,
         event="Raw, London", opponent="Beth Phoenix",
         stip="Fourth title", title="WWE Women's Championship"),
    dict(result="W", date="2009-07-26", promo="WWE", landmark=True,
         event="Night of Champions", opponent="Maryse",
         stip="Philadelphia; the second woman to hold both titles", title="WWE Divas Championship"),
    dict(result="W", date="2009-10-04", promo="WWE",
         event="Hell in a Cell", opponent="Alicia Fox",
         stip="Title retained", title="WWE Divas Championship"),
    dict(result="L", date="2009-10-12", promo="WWE",
         event="Raw, Indianapolis", opponent="Jillian Hall",
         stip="Ends a 78-day reign; Melina beat Hall the same night", title="WWE Divas Championship"),
    dict(result="W", date="2010-01-31", promo="WWE", landmark=True,
         event="Royal Rumble", opponent="Michelle McCool",
         stip="About 20 seconds; fifth Women's title", title="WWE Women's Championship"),
    dict(result="L", date="2010-02-26", promo="WWE",
         event="SmackDown", opponent="Michelle McCool",
         stip="Vickie Guerrero as special guest referee (air date)", title="WWE Women's Championship"),
    dict(result="L", date="2010-04-23", promo="WWE", type="tag",
         event="SmackDown", opponent="LayCool",
         stip="With Beth Phoenix, pinned by Layla; aired the day after her release", title=""),
    # ---- TNA, 2010-2013
    dict(result="W", date="2011-04-17", promo="TNA", landmark=True,
         event="Lockdown", opponent="Madison Rayne",
         stip="Title vs hair, Six Sides of Steel, under a minute; first Knockouts title",
         title="TNA Knockouts Championship"),
    dict(result="L", date="2011-08-07", promo="TNA",
         event="Hardcore Justice", opponent="Winter",
         stip="Ends a 112-day reign", title="TNA Knockouts Championship"),
    dict(result="W", date="2011-08-25", promo="TNA",
         event="Impact Wrestling, Huntsville", opponent="Winter",
         stip="Second title; aired September 1", title="TNA Knockouts Championship"),
    dict(result="L", date="2011-09-11", promo="TNA",
         event="No Surrender", opponent="Winter",
         stip="Ends a 17-day reign", title="TNA Knockouts Championship"),
    dict(result="W", date="2013-05-23", promo="TNA",
         event="Impact Wrestling, Tampa", opponent="Velvet Sky",
         stip="Third title", title="TNA Knockouts Championship"),
    dict(result="L", date="2013-09-12", promo="TNA",
         event="Impact Wrestling, St. Louis", opponent="ODB",
         stip="Ends a 112-day reign", title="TNA Knockouts Championship"),
    # ---- WWE, second run
    dict(result="L", date="2016-11-19", promo="WWE", landmark=True,
         event="NXT TakeOver: Toronto", opponent="Asuka",
         stip="Her WWE return, six years after her release", title="NXT Women's Championship"),
    dict(result="L", date="2018-01-28", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The first women's Rumble field",
         stip="Entered No. 26, eliminated by Trish Stratus", title=""),
    dict(result="L", date="2018-10-28", promo="WWE", type="tag",
         event="Evolution", opponent="Trish Stratus & Lita",
         stip="With Alicia Fox", title=""),
    dict(result="L", date="2020-09-14", promo="WWE",
         event="Raw", opponent="Asuka",
         stip="Botched finish, weeks after a 14-month injury absence", title=""),
    # ---- Impact and NWA, 2021-2023
    dict(result="W", date="2021-10-23", promo="TNA", landmark=True,
         event="Bound for Glory", opponent="Deonna Purrazzo",
         stip="Fourth Knockouts title, eight years after her third", title="Impact Knockouts World Championship"),
    dict(result="W", date="2022-01-08", promo="TNA",
         event="Hard To Kill", opponent="Deonna Purrazzo",
         stip="Texas Deathmatch, title retained", title="Impact Knockouts World Championship"),
    dict(result="L", date="2022-01-29", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The women's Rumble field",
         stip="Entered No. 20 carrying the Impact title; eliminated Michelle McCool; eliminated by Lita",
         title=""),
    dict(result="L", date="2022-03-05", promo="TNA",
         event="Sacrifice", opponent="Tasha Steelz",
         stip="Ends a 133-day reign", title="Impact Knockouts World Championship"),
    dict(result="W", date="2022-05-03", promo="NWA",
         event="NWA Powerrr", opponent="Kenzie Paige",
         stip="Her last NWA match", title=""),
    dict(result="W", date="2023-01-13", promo="TNA", landmark=True,
         event="Hard To Kill", opponent="Jordynne Grace",
         stip="Title vs career, the end of the Last Rodeo; fifth Knockouts title",
         title="Impact Knockouts World Championship"),
    # ---- 2026 return
    dict(result="L", date="2026-04-11", promo="TNA", type="tag", landmark=True,
         event="Rebellion", opponent="The Elegance Brand",
         stip="Hardcore Country six-woman tag with ODB and Taryn Terrell, 10:47; ODB was pinned",
         title=""),
]

DATA = dict(
    slug="mickie-james",
    name="Mickie James",
    realname="Mickie Laree James",
    epithet="Hardcore Country",
    hook="Record, Titles & the Rodeo",
    art="mickie-james",

    meta_desc=("Mickie James: Alexis Laree in early TNA, Trish Stratus's obsessed fan, the "
               "WrestleMania 22 win, five WWE Women's titles, a Divas title, five Knockouts titles, "
               "the 2022 Rumble, the Last Rodeo and the 2025 TNA Hall of Fame. Full sourced record."),
    og_desc=("From Raven's Gathering to WrestleMania 22, five Women's titles, a Divas title, five "
             "Knockouts titles, a country record and the TNA Hall of Fame, all sourced."),
    tw_desc="Mickie James: the fan who took Trish Stratus's title at WrestleMania 22, then won ten more top titles in two companies.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1999",
    height_imp="5&#8242;4&#8243;",
    weight_lb="124",
    vitals_tagline="Hardcore Country",
    support_note="Official &middot; Music &middot; Watch",
    sp_items=[
        dict(ic="MJ", title="mickiejames.com", sub="Official site",
             tag="Visit", href="https://www.mickiejames.com/about"),
        dict(ic="TNA", title="TNA Hall of Fame", sub="2025 induction",
             tag="Read", href="https://tnawrestling.com/news/mickie-james-will-be-inducted-into-the-tna-wrestling-hall-of-fame-on-sunday-october-12-at-bound-for-glory"),
        dict(ic="WWE", title="WWE Shop", sub="Legends gear", tag="Shop", charity=True,
             href="https://shop.wwe.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="TNA Hall of Fame 2025 &middot; 5&times; WWE Women&rsquo;s &middot; 5&times; Knockouts champion",
    hero_tag="Richmond, Virginia &middot; <em>NWA-TNA &middot; OVW &middot; WWE &middot; TNA/Impact &middot; NWA &middot; 1999&ndash;present</em>",
    now_label="NOW",
    now_bold="TNA Hall of Famer, part-time in TNA",
    now_tail=(" &middot; returned at No Surrender in February 2026, wrestled at Rebellion in April, "
              "and refereed the Knockouts title match at Bound for Glory 2026"),
    hstats=[
        dict(value="5",    x=True,  label="WWE Women's Titles"),
        dict(value="5",    x=True,  label="Knockouts Titles"),
        dict(value="1",    x=True,  label="Divas Title"),
        dict(value="2025", x=False, label="TNA Hall of Fame"),
    ],
    ghost_link="From Raven's Gathering to Trish Stratus's biggest fan",
    vlabel="Est. 1999 &middot; Richmond, Virginia",
    mono="MJ",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Mickie James</b> arrived on Raw on October 10, 2005 as Trish Stratus's biggest fan. "
        "Over about eight months the admiration turned into obsession, and the storyline ended "
        "at WrestleMania 22 on April 2, 2006, when she beat Trish for the WWE Women's "
        "Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">448</span>'
        '<span class="pull-cap">days of Trish Stratus&rsquo;s title reign, ended by Mickie James at WrestleMania 22</span></span>'
        "That was the first of five Women's title reigns. The second came at Survivor Series "
        "2006, in Lita's retirement match. The third, at a Paris house show in April 2007, lasted "
        "under an hour and is the shortest in the title's history. She added the Divas "
        "Championship from Maryse at Night of Champions in 2009, the second woman to hold both.",

        "Before any of that she was Alexis Laree. She debuted on August 28, 1999 in KYDA Pro "
        "Wrestling as a valet for Tommy Dreamer, and reached NWA-TNA in its first weekly "
        "pay-per-view year. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">woman in a Clockwork Orange House of Fun match, TNA, April 16, 2003</span></span>'
        "She became the first member of Raven's Gathering and, on April 16, 2003, the first woman "
        "in a Clockwork Orange House of Fun match. WWE signed her after a tryout against Dawn "
        "Marie and sent her to Ohio Valley Wrestling in August 2003, where she feuded with Beth "
        "Phoenix before the call-up.",

        "WWE released her on April 22, 2010, and TNA signed her that September. She won the "
        "Knockouts Championship three times between 2011 and 2013, then five reigns in all after "
        "a third TNA run, for 445 combined days. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5&times;</span>'
        '<span class="pull-cap">TNA/Impact Knockouts World Championship reigns, 2011&ndash;2023, 445 combined days</span></span>'
        "WWE brought her back for NXT TakeOver: Toronto in 2016 and kept her until April 2021. "
        "As Impact's Knockouts champion she entered the 2022 Royal Rumble at No. 20 with the "
        "Impact belt, and Lita eliminated her. In September 2022 she began the Last Rodeo, "
        "promising to retire after her next loss unless she won the title back. She won it from "
        "Jordynne Grace on January 13, 2023 in a title vs career match.",

        "Two counts are often stated loosely. She has five WWE Women's Championship reigns and "
        "one Divas Championship reign; some outlets add them together as six. Her Knockouts "
        "total is five, not the four still printed in some older lists. The Last Rodeo also did "
        "not end her career: the retirement stipulation never triggered because she won, and she "
        "was back in a TNA ring at Rebellion on April 11, 2026.",

        "Away from the ring she is a country singer. She released Strangers &amp; Angels in 2010 "
        "and Somebody's Gonna Pay in 2013, which reached No. 56 on the US Country chart, and her "
        "single &ldquo;Hardcore Country&rdquo; became her TNA entrance theme. She produced NWA "
        "EmPowerrr in 2021 and took an executive role at OVW in 2024. TNA inducted her into its "
        "Hall of Fame at Bound for Glory on October 12, 2025. She is married to Nick Aldis.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["TNA", "WWE", "NWA"],
        promo_labels={"TNA": "TNA / Impact", "WWE": "WWE &amp; NXT", "NWA": "NWA"},
        stats=[
            ("5&times;", "Women's titles"),
            ("1&times;", "Divas title"),
            ("5&times;", "Knockouts titles"),
            ("445",      "Knockouts days"),
            ("2006",     "WrestleMania 22"),
            ("2026",     "Latest match"),
        ],
        lead=("Thirty-three documented bouts and title changes from 2003 to 2026, a highlight "
              "subset and not a career count. No career win&ndash;loss total is published because "
              "none was verified. Bouts with no confirmed date, such as the SummerSlam 2008 title "
              "loss and the Bound for Glory 2023 loss to Trinity, are in the prose. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("5&times;", "WWE Women's"),
            ("1&times;", "WWE Divas"),
            ("5&times;", "Knockouts World"),
            ("2025",     "TNA Hall of Fame"),
        ],
        lead=("Eleven reigns with the top women's titles of two companies, and a Hall of Fame "
              "ring from one of them."),
        rows=[
            dict(ic="W", name="WWE Women's Championship", count="5",
                 sub="April 2, 2006, WrestleMania 22, from Trish Stratus; lost to Lita August 14 "
                     "&middot; November 26, 2006, Survivor Series, from Lita in her retirement match; "
                     "lost to Melina February 19, 2007 &middot; April 24, 2007, Paris house show, "
                     "triple threat; lost to Melina in the rematch, <b>under an hour</b> &middot; "
                     "April 14, 2008, Raw in London, from Beth Phoenix; lost to Phoenix at SummerSlam "
                     "2008 &middot; January 31, 2010, Royal Rumble, from Michelle McCool in about 20 "
                     "seconds; lost to McCool February 26, 2010"),
            dict(ic="D", name="WWE Divas Championship", count="1",
                 sub="July 26, 2009, Night of Champions, Philadelphia, from Maryse &middot; 78 days "
                     "&middot; lost to Jillian Hall on Raw, October 12, 2009"),
            dict(ic="KO", name="TNA / Impact Knockouts World Championship", count="5",
                 sub="April 17, 2011, Lockdown, from Madison Rayne, 112 days &middot; August 25, 2011, "
                     "from Winter, 17 days &middot; May 23, 2013, from Velvet Sky, 112 days &middot; "
                     "October 23, 2021, Bound for Glory, from Deonna Purrazzo, 133 days &middot; "
                     "January 13, 2023, Hard To Kill, from Jordynne Grace, 71 days, vacated "
                     "March 25, 2023 &middot; <b>445 days combined</b>"),
            dict(ic="WC", name="TNA World Cup of Wrestling", count="1", sub="2013"),
            dict(ic="IN", name="Independent women's titles", count="",
                 sub="MCW Women's (1) &middot; GXW Women's (1) &middot; Covey Pro Women's (1) "
                     "&middot; UWF Women's (2) &middot; PWF Universal Women's (1), per Wikipedia"),
            dict(ic="HOF", name="TNA Hall of Fame", count="1",
                 sub="Class of 2025 &middot; announced September 22, inducted October 12, 2025 at "
                     "Bound for Glory"),
            dict(ic="PWI", name="PWI Woman of the Year", count="2",
                 sub="2009 and 2011 &middot; plus the PWI Stanley Weston Award, 2024"),
        ],
    ),

    # ---------------------------------------------------------------- 05 before
    slot5=dict(
        id="before",
        lead="Four years as Alexis Laree before WWE used her real name.",
        cards=[
            dict(era="KYDA &middot; 1999",
                 name="Alexis Laree, valet",
                 members="KYDA Pro Wrestling, Virginia",
                 desc="Debuted August 28, 1999 as a valet and managed Tommy Dreamer to the KYDA "
                      "Pro Heavyweight Championship. She trained at the Funking Conservatory and "
                      "KYDA's school."),
            dict(era="NWA-TNA &middot; 2002&ndash;2003",
                 name="The Gathering",
                 members="Raven, Alexis Laree",
                 desc="She debuted in a lingerie battle royal, lost her first singles match to "
                      "Trinity on April 2, 2003, then became the first member of Raven's group. "
                      "A fireball angle with Father James Mitchell was her exit."),
            dict(era="OVW &middot; 2003&ndash;2005",
                 name="Ohio Valley Wrestling",
                 members="WWE developmental, Louisville",
                 desc="Signed after a tryout dark match with Dawn Marie and assigned in August "
                      "2003. First OVW TV January 29, 2004. Feuded with Beth Phoenix and "
                      "switched to her real name in October 2005."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One woman, five names, and a stalker storyline that made the rest possible.",
        cards=[
            dict(mono="AL", era="Indies &middot; TNA &middot; OVW &middot; 1999&ndash;2005", name="Alexis Laree",
                 desc="Valet, then Raven's first disciple, then a developmental prospect. Also "
                      "billed as Princess Alexis."),
            dict(mono="FAN", era="WWE &middot; 2005&ndash;2006", name="Trish's biggest fan",
                 desc="Debuted October 10, 2005 in a Trish Stratus shirt. The fixation built for "
                      "eight months and paid off at WrestleMania 22."),
            dict(mono="MJ", era="WWE &middot; 2006&ndash;2010", name="Mickie James, champion",
                 desc="Five Women's title reigns and the Divas title, with the Mick Kick and the "
                      "jumping DDT."),
            dict(mono="HC", era="TNA &middot; 2010&ndash;2013", name="Hardcore Country",
                 desc="The country singer, walking out to her own single. Three Knockouts titles."),
            dict(mono="LL", era="WWE &middot; 2017", name="La Luchadora",
                 desc="Under the mask on SmackDown, January 17, 2017, helping Alexa Bliss beat "
                      "Becky Lynch."),
            dict(mono="LR", era="Impact &middot; 2022&ndash;2023", name="The Last Rodeo",
                 desc="One loss from retirement for four months. She won every match, including "
                      "the title vs career bout."),
            dict(mono="HOF", era="TNA &middot; 2025&ndash;present", name="The Hall of Famer",
                 desc="Inducted in 2025, then back on TNA television in 2026 against the Elegance "
                      "Brand."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A valet in Virginia to a Hall of Famer in two companies' history books.",
        rows=[
            dict(year="1999", title="Debut as Alexis Laree",
                 desc="August 28, KYDA Pro Wrestling, as Tommy Dreamer's valet."),
            dict(year="2003", title="The Gathering and the House of Fun",
                 desc="First singles match in TNA on April 2. First woman in a Clockwork Orange "
                      "House of Fun match on April 16. Signs with WWE and reports to OVW in August."),
            dict(year="2005", title="Trish Stratus's biggest fan",
                 desc="Raw debut on October 10 as the obsessed fan."),
            dict(year="2006", title="WrestleMania 22",
                 desc="Beats Trish for the Women's title on April 2. Loses it to Lita on August 14 "
                      "and at Cyber Sunday, then wins it back in Lita's retirement match on "
                      "November 26."),
            dict(year="2007", title="The shortest reign",
                 desc="Loses the title to Melina in February. Wins it in Paris on April 24 and "
                      "loses it to Melina again within the hour."),
            dict(year="2008", title="Fourth title",
                 desc="Beats Beth Phoenix on Raw in London on April 14. Phoenix takes it back at "
                      "SummerSlam."),
            dict(year="2009", title="Divas champion",
                 desc="Beats Maryse at Night of Champions on July 26. Loses to Jillian Hall on "
                      "October 12."),
            dict(year="2010", title="Fifth title, then released",
                 desc="Beats Michelle McCool in about 20 seconds at the Royal Rumble on January 31. "
                      "WWE releases her on April 22. Strangers & Angels comes out in May. TNA "
                      "brings her back on October 7."),
            dict(year="2011", title="Knockouts champion",
                 desc="Wins the title at Lockdown on April 17 in a cage, title vs hair. Trades it "
                      "with Winter twice."),
            dict(year="2013", title="Third Knockouts title, an album, an exit",
                 desc="Somebody's Gonna Pay comes out May 7. Wins the title from Velvet Sky on "
                      "May 23 and loses it to ODB in September. Leaves TNA after no deal."),
            dict(year="2016", title="Back in WWE",
                 desc="Loses to Asuka at NXT TakeOver: Toronto on November 19 and signs a "
                      "multi-year deal in December."),
            dict(year="2018", title="Rumble and Evolution",
                 desc="Enters the first women's Royal Rumble at No. 26. Loses to Trish Stratus and "
                      "Lita with Alicia Fox at Evolution on October 28."),
            dict(year="2019", title="ACL",
                 desc="Tears her ACL in June and has surgery on July 16. Returns in August 2020."),
            dict(year="2021", title="Released, then everywhere",
                 desc="WWE release announced April 15. NWA debut June 8 and producer of NWA "
                      "EmPowerrr. Impact return July 17. Wins the Knockouts title at Bound for "
                      "Glory on October 23."),
            dict(year="2022", title="The Rumble crossover",
                 desc="Enters the Royal Rumble on January 29 as Impact's champion. Loses the "
                      "title to Tasha Steelz on March 5. Starts the Last Rodeo on September 1."),
            dict(year="2023", title="Title vs career",
                 desc="Beats Jordynne Grace at Hard To Kill on January 13. Vacates the title in "
                      "March without medical clearance. Loses to Trinity at Bound for Glory in "
                      "October."),
            dict(year="2024", title="OVW and the stage",
                 desc="Joins OVW as Creative Director and Head of Female Talent. Tours with The "
                      "Last Match rock show. Wins the PWI Stanley Weston Award."),
            dict(year="2025", title="TNA Hall of Fame",
                 desc="Announced September 22, inducted at Bound for Glory on October 12."),
            dict(year="2026", title="Back in TNA",
                 desc="Returns at No Surrender in February to confront Ash by Elegance. Loses a "
                      "six-woman tag at Rebellion on April 11. Referees the Knockouts title match "
                      "at Bound for Glory in October."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The women she chased, and the ones who chased her.",
        cards=[
            dict(name="Trish Stratus", slug="trish-stratus",
                 desc="The idol she stalked on Raw for eight months and beat at WrestleMania 22 "
                      "for the Women's title. Trish eliminated her from the 2018 Rumble and beat "
                      "her again, with Lita, at Evolution."),
            dict(name="Lita", slug="lita",
                 desc="Beat her for the title on Raw and at Cyber Sunday in 2006. Mickie took it "
                      "back in Lita's retirement match at Survivor Series. Lita eliminated her "
                      "from the 2022 Rumble."),
            dict(name="Melina",
                 desc="Took the Women's title from her twice in 2007, the second time in Paris "
                      "minutes after Mickie won it."),
            dict(name="Beth Phoenix",
                 desc="An OVW rival first. Mickie beat her for the title in London in 2008 and "
                      "lost it back at SummerSlam."),
            dict(name="Michelle McCool",
                 desc="Lost the title to Mickie in about 20 seconds at the 2010 Rumble and won it "
                      "back with Vickie Guerrero refereeing. Mickie eliminated her in 2022."),
            dict(name="Deonna Purrazzo",
                 desc="Lost the Knockouts title to her at Bound for Glory 2021 and lost the Texas "
                      "Deathmatch rematch at Hard To Kill 2022."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Music &amp; Media",
        lead="The country records came first in her own billing.",
        rows=[
            dict(when="2010", title="Strangers & Angels", kind="Album",
                 desc="Self-released May 18, 2010. Includes the single \"Hardcore Country,\" her "
                      "TNA entrance theme."),
            dict(when="2013", title="Somebody's Gonna Pay", kind="Album",
                 desc="Entertainment One, May 7, 2013. No. 56 on US Country, No. 15 on Heatseekers."),
            dict(when="2016&ndash;21", title="Singles", kind="Music",
                 desc="\"Shooting Blanks\" (2016), \"Left Right Left\" with Ying Yang Twins (2018) "
                      "and \"Grown Ass Woman\" with Chapel Hart (2021). Native American Music "
                      "Awards Hall of Fame, 2017."),
            dict(when="2021", title="NWA EmPowerrr", kind="Producer",
                 desc="Executive producer of the NWA's all-women pay-per-view."),
            dict(when="2024", title="The Last Match", kind="Stage",
                 desc="Joined the pro wrestling rock show on tour in April."),
            dict(when="2026", title="Days of Sodom: A Crow Fan Film", kind="Film",
                 desc="Plays Tara Dawson."),
            dict(when="Games", title="WWE video games", kind="Game",
                 desc="SmackDown vs. Raw 2007 through 2011, and WWE 2K18, 2K19, 2K20, 2K "
                      "Battlegrounds and 2K22."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("11",  "Top women's title reigns"),
            ("445", "Knockouts days"),
            ("2",   "PWI Women of the Year"),
        ],
        rows=[
            dict(name="Ended a 448-day reign at WrestleMania 22",
                 sub="Beat Trish Stratus for the Women's title on April 2, 2006."),
            dict(name="The shortest Women's title reign",
                 sub="Paris, April 24, 2007: won and lost within the hour."),
            dict(name="Second woman to hold both the Women's and Divas titles",
                 sub="Divas title from Maryse, Night of Champions, July 26, 2009."),
            dict(name="Five Knockouts World Championship reigns",
                 sub="2011 to 2023, 445 combined days, per the title history."),
            dict(name="First woman in a Clockwork Orange House of Fun match",
                 sub="TNA, April 16, 2003, as Alexis Laree."),
            dict(name="A reigning Impact champion in the WWE Royal Rumble",
                 sub="Entered No. 20 on January 29, 2022, belt in hand."),
            dict(name="Won the title vs career match that ended the Last Rodeo",
                 sub="Hard To Kill, January 13, 2023, over Jordynne Grace."),
            dict(name="PWI Woman of the Year twice",
                 sub="2009 and 2011; Stanley Weston Award 2024; Cauliflower Alley Club honoree 2023."),
            dict(name="Two halls of fame across two careers",
                 sub="TNA Hall of Fame 2025 and the Native American Music Awards Hall of Fame 2017."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. She is not in "
                  "the WWE Hall of Fame as of November 9, 2026."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Official", v="mickiejames.com", href="https://www.mickiejames.com/about"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Mickie_James"),
        dict(k="Wikipedia", v="Knockouts World Champions", href="https://en.wikipedia.org/wiki/List_of_TNA_Knockouts_World_Champions"),
        dict(k="Wikipedia", v="WWE Divas Champions", href="https://en.wikipedia.org/wiki/List_of_WWE_Divas_Champions"),
        dict(k="TNA", v="Hall of Fame announcement",
             href="https://tnawrestling.com/news/mickie-james-will-be-inducted-into-the-tna-wrestling-hall-of-fame-on-sunday-october-12-at-bound-for-glory"),
        dict(k="Sports Illustrated", v="2025 TNA Hall of Fame inductee",
             href="https://www.si.com/fannation/wrestling/tna/mickie-james-revealed-as-2025-tna-hall-of-fame-inductee"),
        dict(k="Wrestling Inc.", v="Guest referee at Bound for Glory 2026",
             href="https://www.wrestlinginc.com/2282805/wwe-mickie-james-tna-special-guest-referee-bound-for-glory-2026/"),
        dict(k="Wikipedia", v="TNA Rebellion 2026", href="https://en.wikipedia.org/wiki/TNA_Rebellion_(2026)"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/mickie-james.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many championships did Mickie James win in WWE?",
            a="Six reigns: five with the WWE Women's Championship (2006, 2006, 2007, 2008 and 2010) "
              "and one with the Divas Championship (2009). Some outlets call her a six-time women's "
              "champion by counting them together.",
            q_ld="How many championships did Mickie James win in WWE?",
            a_ld="Mickie James held the WWE Women's Championship five times, in 2006, 2006, 2007, "
                 "2008 and 2010, and the WWE Divas Championship once, in 2009."),
        dict(
            q="How many times was Mickie James Knockouts champion?",
            a="Five times, for 445 combined days: April 2011, August 2011, May 2013, October 2021 "
              "and January 2023. Older lists that say four miss the 2023 reign.",
            q_ld="How many times was Mickie James TNA Knockouts champion?",
            a_ld="Mickie James held the TNA/Impact Knockouts World Championship five times, in 2011 "
                 "(twice), 2013, 2021 and 2023, for 445 combined days."),
        dict(
            q="When did Mickie James beat Trish Stratus?",
            a="At WrestleMania 22 on April 2, 2006, for the WWE Women's Championship. It ended "
              "Trish's 448-day reign and the obsessed-fan storyline that began on October 10, 2005.",
            q_ld="When did Mickie James beat Trish Stratus for the Women's Championship?",
            a_ld="Mickie James beat Trish Stratus for the WWE Women's Championship at WrestleMania "
                 "22 on April 2, 2006, ending Stratus's 448-day reign."),
        dict(
            q="Who was Alexis Laree?",
            a="Mickie James's first ring name, used from her August 28, 1999 debut through NWA-TNA "
              "and OVW. In TNA she was the first member of Raven's Gathering and the first woman in "
              "a Clockwork Orange House of Fun match, on April 16, 2003.",
            q_ld="Who was Alexis Laree in TNA?",
            a_ld="Alexis Laree was the ring name Mickie James used from 1999 to 2005, including in "
                 "NWA-TNA in 2002 and 2003, where she was the first member of Raven's Gathering."),
        dict(
            q="Was Mickie James in the 2022 Royal Rumble?",
            a="Yes. She entered at No. 20 on January 29, 2022 carrying the Impact Knockouts title, "
              "eliminated Michelle McCool, and was eliminated by Lita.",
            q_ld="Was Mickie James in the 2022 Royal Rumble?",
            a_ld="Yes. Mickie James entered the 2022 women's Royal Rumble at No. 20 as the reigning "
                 "Impact Knockouts World Champion. She eliminated Michelle McCool and was eliminated "
                 "by Lita."),
        dict(
            q="What was the Last Rodeo?",
            a="Announced on Impact on September 1, 2022: she would retire after her next loss "
              "unless she won the Knockouts title again. She beat Gisele Shaw, Mia Yim and Taylor "
              "Wilde, then won the title from Jordynne Grace in a title vs career match at Hard To "
              "Kill on January 13, 2023.",
            q_ld="What was Mickie James's Last Rodeo?",
            a_ld="The Last Rodeo was a 2022 Impact Wrestling run in which Mickie James pledged to "
                 "retire after her next loss unless she regained the Knockouts title. It ended when "
                 "she beat Jordynne Grace in a title vs career match at Hard To Kill on January 13, "
                 "2023."),
        dict(
            q="Is Mickie James retired?",
            a="No formal retirement was found. The Last Rodeo stipulation never triggered because "
              "she won, and she wrestled a six-woman tag at TNA Rebellion on April 11, 2026. She "
              "refereed the Knockouts title match at Bound for Glory 2026.",
            q_ld="Is Mickie James retired from wrestling?",
            a_ld="As of November 9, 2026, Mickie James had not formally retired. She wrestled at TNA "
                 "Rebellion on April 11, 2026 and served as special guest referee for the Knockouts "
                 "World Championship match at Bound for Glory 2026."),
        dict(
            q="Is Mickie James in the Hall of Fame?",
            a="Yes, the TNA Hall of Fame. She was announced September 22, 2025 and inducted at "
              "Bound for Glory on October 12, 2025. She is not in the WWE Hall of Fame. She is also "
              "in the Native American Music Awards Hall of Fame (2017).",
            q_ld="Is Mickie James in the Hall of Fame?",
            a_ld="Mickie James was inducted into the TNA Wrestling Hall of Fame at Bound for Glory "
                 "on October 12, 2025. As of November 9, 2026 she is not in the WWE Hall of Fame."),
        dict(
            q="Does Mickie James sing country music?",
            a="Yes. She released Strangers &amp; Angels in 2010 and Somebody's Gonna Pay in 2013, "
              "which reached No. 56 on the US Country chart. Her single &ldquo;Hardcore "
              "Country&rdquo; was her TNA entrance theme.",
            q_ld="Does Mickie James sing country music?",
            a_ld="Yes. Mickie James has released two country albums, Strangers & Angels (2010) and "
                 "Somebody's Gonna Pay (2013), and her single Hardcore Country was her TNA entrance "
                 "theme."),
        dict(
            q="Who is Mickie James married to?",
            a="Nick Aldis, the former NWA champion, since December 31, 2015. They have a son, born "
              "September 25, 2014.",
            q_ld="Who is Mickie James married to?",
            a_ld="Mickie James married wrestler Nick Aldis on December 31, 2015. They have a son "
                 "born in 2014."),
        dict(
            q="What is Mickie James doing in 2026?",
            a="She returned to TNA at No Surrender in February 2026 to confront Ash by Elegance, "
              "lost a six-woman tag to the Elegance Brand at Rebellion on April 11, appeared at WWE "
              "World during WrestleMania 42 week, and refereed the Knockouts title match at Bound "
              "for Glory in October.",
            q_ld="What is Mickie James doing in 2026?",
            a_ld="In 2026 Mickie James made a TNA return at No Surrender, lost a six-woman tag match "
                 "at TNA Rebellion on April 11, appeared at WWE World in Las Vegas on April 17, and "
                 "was special guest referee for the Knockouts World Championship match at Bound for "
                 "Glory 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Mickie Laree James"),
        dict(label="Born", value="August 31, 1979",
             sub="Richmond, Virginia &middot; age 47"),
        dict(label="Height", value="5&#8242;4&#8243;", sub="163 cm &middot; as billed"),
        dict(label="Weight", value="124 lb", sub="56 kg &middot; as billed"),
        dict(label="Trained at", value="Funking Conservatory &middot; KYDA Pro",
             sub="also MCW camps run by Ricky Morton and Bobby Eaton"),
        dict(label="Debut", value="August 28, 1999", sub="KYDA Pro Wrestling, as Alexis Laree"),
        dict(label="WWE debut", value="October 10, 2005", sub="Raw, as Trish Stratus's biggest fan"),
        dict(label="Latest match", value="April 11, 2026",
             sub="L, six-woman tag, TNA Rebellion, Cleveland"),
        dict(label="Signature moves", value="Mick Kick &middot; jumping DDT",
             sub="the DDT is called the MickDT; also a Lou Thesz press"),
        dict(label="Theme", value="&ldquo;Hardcore Country&rdquo;", sub="her own 2010 single, used in TNA"),
        dict(label="Hall of Fame", value="TNA, Class of 2025", sub="inducted October 12, 2025"),
        dict(label="Also known as", value="Alexis Laree &middot; Princess Alexis &middot; La Luchadora"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1979-08-31",
    bornplace="Richmond, Virginia, United States",
    nationality="United States",
    height_cm=163,
    weight_kg=56,
    ld=dict(
        alternateName=["Alexis Laree", "Mickie Laree James", "Princess Alexis", "La Luchadora",
                       "Hardcore Country"],
        award=["WWE Women's Championship (5 reigns, 2006-2010)",
               "WWE Divas Championship (1 reign, 2009)",
               "TNA/Impact Knockouts World Championship (5 reigns, 2011-2023)",
               "TNA World Cup of Wrestling (2013)",
               "TNA Hall of Fame (2025)",
               "PWI Woman of the Year (2009, 2011)",
               "PWI Stanley Weston Award (2024)",
               "Native American Music Awards Hall of Fame (2017)"],
        knowsAbout=["Professional wrestling", "WWE", "TNA Wrestling", "Country music"],
        description="Mickie James is an American professional wrestler and country singer. She "
                    "began as Alexis Laree in NWA-TNA, debuted in WWE in 2005 as Trish Stratus's "
                    "obsessed fan, beat Stratus for the WWE Women's Championship at WrestleMania 22, "
                    "and held that title five times and the Divas Championship once. She is a "
                    "five-time TNA/Impact Knockouts World Champion and was inducted into the TNA "
                    "Hall of Fame in 2025.",
        sameAs=["https://en.wikipedia.org/wiki/Mickie_James",
                "https://www.mickiejames.com/about"],
    ),
)
