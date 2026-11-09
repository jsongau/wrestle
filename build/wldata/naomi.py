# -*- coding: utf-8 -*-
"""Naomi - dossier data.

Compiled November 9, 2026, from data/naomi.md (every fact there carries a URL).
New page, nothing harvested. The shared web budget ran out mid-build: Wikipedia,
WWE.com, two Wrestling Inc articles, Wrestling-Online and one Fightful article
were opened in full; the rest of the .md is headline-confirmed and flagged.

Status: on maternity leave as last reported (Wrestling Inc, October 16, 2026).
She vacated the Women's World Championship on Raw on August 18, 2025 when she
announced her pregnancy; her son was born by April 2026 (no date published).

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No star rating for any Naomi match was verified.
  * No walk-out band. "Glow" by Def Rebel (February 2024) is sourced, but a
    headline says she changed themes again at WrestleMania 41 and that track is
    unconfirmed, so the "now" theme cannot be stated honestly.
  * No weight in the tape or JSON-LD. WWE.com lists none.
  * Undated bouts (TLC 2012 pre-show, the Raw match moved from WrestleMania 29,
    Victory Road 2023, Royal Rumbles 2018-2022, WrestleMania 36 and 37) live in
    the prose and timeline, not the record table.
  * The 2022 walkout is described neutrally from the reported facts only.
"""

ROWS = [
    # ---- FCW / NXT era (WWE developmental)
    dict(result="W", date="2010-06-20", promo="WWE", landmark=True,
         event="FCW TV", opponent="Serena Deeb",
         stip="Becomes the first FCW Divas Champion", title="FCW Divas Championship"),
    dict(result="NC", date="2010-08-29", promo="WWE",
         event="FCW TV", opponent="AJ Lee",
         stip="Double count-out with both titles at stake", title="FCW Divas Championship"),
    dict(result="L", date="2011-01-23", promo="WWE",
         event="FCW TV", opponent="AJ Lee",
         stip="Title change", title="FCW Divas Championship"),
    # ---- WWE main roster, Divas era
    dict(result="L", date="2013-09-15", promo="WWE",
         event="Night of Champions", opponent="AJ Lee",
         stip="Fatal four-way; AJ Lee retains", title="WWE Divas Championship"),
    dict(result="L", date="2014-04-06", promo="WWE",
         event="WrestleMania XXX", opponent="AJ Lee",
         stip="Vickie Guerrero Divas Championship Invitational", title="WWE Divas Championship"),
    dict(result="L", date="2014-12-16", promo="WWE",
         event="Super SmackDown", opponent="Nikki Bella",
         stip="Singles", title="WWE Divas Championship"),
    dict(result="L", date="2015-05-18", promo="WWE",
         event="Raw", opponent="Nikki Bella",
         stip="Disqualification after Tamina interferes", title="WWE Divas Championship"),
    dict(result="L", date="2015-08-23", promo="WWE", type="tag",
         event="SummerSlam", opponent="Team PCB & Team Bella",
         stip="Three-team elimination, Team B.A.D. with Sasha Banks and Tamina", title=""),
    # ---- The Glow
    dict(result="W", date="2017-02-12", promo="WWE", landmark=True,
         event="Elimination Chamber", opponent="Alexa Bliss",
         stip="First SmackDown title win; vacated a week later through injury",
         title="SmackDown Women's Championship"),
    dict(result="W", date="2017-04-02", promo="WWE", landmark=True,
         event="WrestleMania 33", opponent="Alexa Bliss",
         stip="Six-pack challenge, submits Bliss", title="SmackDown Women's Championship"),
    dict(result="L", date="2017-08-20", promo="WWE",
         event="SummerSlam", opponent="Natalya",
         stip="Ends a 140-day reign", title="SmackDown Women's Championship"),
    dict(result="W", date="2018-04-08", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 34", opponent="The inaugural WrestleMania Women's Battle Royal field",
         stip="Battle royal, wins the first edition", title=""),
    dict(result="W", date="2022-02-19", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="Charlotte Flair & Sonya Deville",
         stip="Tag, with Ronda Rousey", title=""),
    dict(result="W", date="2022-04-03", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 38", opponent="Liv Morgan & Rhea Ripley, Natalya & Shayna Baszler, Carmella & Queen Zelina",
         stip="Four-way tag, with Sasha Banks", title="WWE Women's Tag Team Championship"),
    # ---- Impact / TNA, as Trinity
    dict(result="W", date="2023-05-26", promo="TNA",
         event="Under Siege", opponent="Gisele Shaw",
         stip="First pay-per-view match since WrestleMania 38", title=""),
    dict(result="W", date="2023-07-15", promo="TNA", landmark=True,
         event="Slammiversary", opponent="Deonna Purrazzo",
         stip="Submission, title change", title="Knockouts World Championship"),
    dict(result="W", date="2023-08-27", promo="TNA",
         event="Emergence", opponent="Deonna Purrazzo",
         stip="Rematch, retains", title="Knockouts World Championship"),
    dict(result="W", date="2023-10-21", promo="TNA",
         event="Bound for Glory", opponent="Mickie James",
         stip="Retains", title="Knockouts World Championship"),
    dict(result="W", date="2023-11-03", promo="TNA",
         event="Turning Point", opponent="Deonna Purrazzo",
         stip="Last Chance match, taped October 27; retains", title="Knockouts World Championship"),
    dict(result="W", date="2023-12-09", promo="TNA", type="tag",
         event="Final Resolution", opponent="Deonna Purrazzo & Gisele Shaw",
         stip="Tag, with Jordynne Grace; non-title", title=""),
    dict(result="L", date="2024-01-13", promo="TNA", landmark=True,
         event="Hard To Kill", opponent="Jordynne Grace",
         stip="Ends a 182-day reign; her first pinfall loss in TNA", title="Knockouts World Championship"),
    dict(result="L", date="2024-01-25", promo="TNA",
         event="Impact!", opponent="Jordynne Grace",
         stip="Rematch", title="Knockouts World Championship"),
    dict(result="W", date="2024-02-08", promo="TNA", type="tag",
         event="TNA iMPACT!", opponent="Gisele Shaw & Savannah Evans",
         stip="Tag, with Jordynne Grace; her last TNA match", title=""),
    # ---- WWE return
    dict(result="L", date="2024-01-27", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 2024 women's Royal Rumble field",
         stip="Returns at No. 2, lasts 1:02:00, eliminated by the debuting Jade Cargill", title=""),
    dict(result="W", date="2024-02-16", promo="WWE",
         event="SmackDown", opponent="Alba Fyre",
         stip="Elimination Chamber qualifier", title=""),
    dict(result="L", date="2024-02-24", promo="WWE",
         event="Elimination Chamber: Perth", opponent="The Elimination Chamber field",
         stip="Elimination Chamber, eliminated by Tiffany Stratton", title=""),
    dict(result="W", date="2024-04-06", promo="WWE", type="tag",
         event="WrestleMania XL", opponent="Damage CTRL",
         stip="Six-woman tag, with Jade Cargill and Bianca Belair (Night 1)", title=""),
    dict(result="W", date="2024-04-19", promo="WWE",
         event="SmackDown", opponent="Bayley",
         stip="Disqualification after Tiffany Stratton interferes; title does not change",
         title="WWE Women's Championship"),
    dict(result="W", date="2024-06-28", promo="WWE",
         event="SmackDown", opponent="Blair Davenport & Indi Hartwell",
         stip="Triple threat Money in the Bank qualifier", title=""),
    dict(result="W", date="2024-11-30", promo="WWE", type="tag",
         event="Survivor Series: WarGames", opponent="WarGames opponents",
         stip="Her first WarGames, with Bayley, Bianca Belair, Iyo Sky and Rhea Ripley", title=""),
    dict(result="W", date="2024-12-20", promo="WWE", type="tag",
         event="SmackDown", opponent="Nia Jax & Candice LeRae",
         stip="Tag, with Bianca Belair; retains", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2025-02-01", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2025 women's Royal Rumble field",
         stip="Enters No. 15, eliminates Zoey Stark, eliminated by Nia Jax", title=""),
    dict(result="L", date="2025-02-24", promo="WWE", type="tag",
         event="Raw", opponent="Liv Morgan & Raquel Rodriguez",
         stip="Tag, with Bianca Belair; Dominik Mysterio interferes; title change",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2025-04-19", promo="WWE",
         event="WrestleMania 41", opponent="Jade Cargill",
         stip="Singles, Night 1", title=""),
    dict(result="W", date="2025-06-07", promo="WWE", landmark=True,
         event="Money in the Bank", opponent="The 2025 women's Money in the Bank field",
         stip="Ladder match, wins the contract", title=""),
    dict(result="L", date="2025-07-13", promo="WWE",
         event="Evolution", opponent="Jade Cargill",
         stip="No Holds Barred, Bianca Belair special referee", title=""),
    dict(result="W", date="2025-07-13", promo="WWE", landmark=True,
         event="Evolution", opponent="Iyo Sky",
         stip="Money in the Bank cash-in during Sky vs. Rhea Ripley, pins Sky",
         title="Women's World Championship"),
    dict(result="W", date="2025-08-03", promo="WWE", landmark=True,
         event="SummerSlam", opponent="Rhea Ripley & Iyo Sky",
         stip="Triple threat, Night 2; retains", title="Women's World Championship"),
]

DATA = dict(
    slug="naomi",
    name="Naomi",
    realname="Trinity LaShawn Fatu",
    epithet="The Glow",
    hook="Record, Titles & the Long Way Back",
    art="naomi",

    meta_desc=("Naomi (Trinity Fatu): FCW's first Divas Champion, three reigns with the SmackDown / "
               "Women's World title, tag champion with Sasha Banks and Bianca Belair, TNA Knockouts "
               "World Champion as Trinity, Money in the Bank 2025. Full sourced record and career."),
    og_desc=("Naomi: the Funkadactyls, the Glow, two 2017 title wins, the 2022 walkout, 182 days as "
             "TNA Knockouts World Champion, the 2024 return and the 2025 cash-in, all sourced."),
    tw_desc="Naomi: left WWE in 2022, won a world title in TNA, came back, and cashed in for the Women's World title in 2025.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2009",
    height_imp="5&#8242;5&#8243;",
    vitals_tagline="Proceed with caution",
    x_url="https://x.com/TheTrinity_Fatu",
    ig_url="https://www.instagram.com/trinity_fatu/",
    support_note="Merch &middot; Watch &middot; Follow",
    sp_items=[
        dict(ic="N", title="Naomi Merch", sub="Official gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="X", title="@TheTrinity_Fatu", sub="Her X account",
             tag="Follow", href="https://x.com/TheTrinity_Fatu"),
        dict(ic="IG", title="@trinity_fatu", sub="Her Instagram",
             tag="Follow", href="https://www.instagram.com/trinity_fatu/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/naomi"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="3&times; SmackDown / Women&rsquo;s World Champion &middot; Money in the Bank 2025 &middot; TNA Knockouts World Champion",
    hero_tag="Sanford, Florida &middot; billed from Orlando &middot; <em>FCW &middot; WWE &middot; Impact/TNA "
             "as Trinity &middot; 2009&ndash;present</em>",
    now_label="NOW",
    now_bold="On maternity leave",
    now_tail=(" &middot; vacated the Women&rsquo;s World title on August 18, 2025 to announce her pregnancy; "
              "her son was born by April 2026; a return was being discussed as of October 2026, per the "
              "Wrestling Observer"),
    hstats=[
        dict(value="3",   x=True,  label="SmackDown / World Title Reigns"),
        dict(value="2",   x=True,  label="WWE Women's Tag Titles"),
        dict(value="182", x=False, label="Day Knockouts Reign"),
        dict(value="2025", x=False, label="Money in the Bank"),
    ],
    ghost_link="From the Orlando Magic dance squad to a Money in the Bank cash-in",
    vlabel="Est. 2009 &middot; Sanford, Florida",
    mono="N",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Naomi</b> was a dancer before she was a wrestler. She danced for the NBA&rsquo;s Orlando "
        "Magic and behind Flo Rida, signed with WWE in August 2009, and on June 20, 2010 became the "
        "first FCW Divas Champion by beating Serena Deeb. Later that year she finished second in "
        "NXT season 3, behind Kaitlyn. On January 9, 2012 she reached Raw as one of the "
        "<b>Funkadactyls</b>, dancing beside Cameron for Brodus Clay, and the pair won a 2013 Slammy "
        "for Best Dance Moves. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2010</span>'
        '<span class="pull-cap">first FCW Divas Champion, June 20, over Serena Deeb</span></span>'
        "The Divas title stayed out of reach. She lost title matches to AJ Lee, Paige and Nikki Bella "
        "between 2013 and 2015, then joined Sasha Banks and Tamina as Team B.A.D. in July 2015.",

        "The 2016 draft sent her to SmackDown, where she became <b>the Glow</b>. On February 12, 2017 "
        "she beat Alexa Bliss at Elimination Chamber for the SmackDown Women&rsquo;s Championship, then "
        "had to give it up a week later with an injury. She won it back at WrestleMania 33 in a "
        "six-pack challenge, submitting Bliss, and held it 140 days until Natalya beat her at "
        "SummerSlam. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2018</span>'
        '<span class="pull-cap">winner of the first WrestleMania Women&rsquo;s Battle Royal</span></span>'
        "A year later, at WrestleMania 34, she won the first WrestleMania Women&rsquo;s Battle Royal. "
        "She was on Total Divas from 2013 to 2019 and married Jimmy Uso in Maui on January 16, 2014.",

        "At WrestleMania 38 on April 3, 2022 she and Sasha Banks won the WWE Women&rsquo;s Tag Team "
        "Championship in a four-way. Six weeks later, on May 16, the two left the Raw venue over a "
        "creative dispute after a meeting with Vince McMahon. WWE suspended both indefinitely and "
        "vacated the titles. In March 2023 she said she was no longer with WWE. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">182</span>'
        '<span class="pull-cap">days as TNA Knockouts World Champion, July 15, 2023 to January 13, 2024</span></span>'
        "As <b>Trinity</b> she debuted in Impact that spring, took the Knockouts World Championship from "
        "Deonna Purrazzo at Slammiversary on July 15, 2023, and held it 182 days before Jordynne Grace "
        "beat her at Hard To Kill. PWI named her 2023 Comeback of the Year.",

        "Her 2025 title is often called her first world championship. It was her third reign with the "
        "same belt. The SmackDown Women&rsquo;s Championship she won twice in 2017 was renamed the "
        "Women&rsquo;s World Championship in 2023, so the reign that began at Evolution on July 13, 2025 "
        "continues that lineage. Wikipedia counts it as her third Women&rsquo;s World Championship. "
        "She also won the title in TNA, as Trinity, between her WWE runs.",

        "She came back at the Royal Rumble on January 27, 2024, entering second and lasting just over an "
        "hour before the debuting Jade Cargill threw her out. She, Cargill and Bianca Belair won at "
        "WrestleMania XL, and in December 2024 she replaced the injured Cargill as Belair&rsquo;s tag "
        "partner and co-champion until February 24, 2025. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">36</span>'
        '<span class="pull-cap">days as Women&rsquo;s World Champion in 2025, vacated for her pregnancy</span></span>'
        "On March 7, 2025 she admitted she had attacked Cargill. She lost to Cargill at WrestleMania 41 "
        "and Evolution, won Money in the Bank on June 7, and cashed in on Iyo Sky at Evolution the same "
        "night she lost to Cargill. She retained against Sky and Rhea Ripley at SummerSlam, then "
        "announced her pregnancy on Raw on August 18, 2025 and vacated the title after 36 days. Her son "
        "was born by April 2026, and as of October 2026 a return was being discussed.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE", "TNA"],
        promo_labels={"WWE": "FCW &amp; WWE", "TNA": "Impact / TNA"},
        stats=[
            ("3&times;", "SD / World titles"),
            ("2&times;", "WWE Tag titles"),
            ("1&times;", "Knockouts World"),
            ("182",      "Day TNA reign"),
            ("2018",     "Battle Royal winner"),
            ("2025",     "Money in the Bank"),
        ],
        lead=("Thirty-eight documented bouts and title changes from 2010 to 2025, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none was "
              "verified. FCW, WWE&rsquo;s developmental territory, is filed under WWE. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "SmackDown / Women's World"),
            ("2&times;", "WWE Women's Tag Team"),
            ("1&times;", "TNA Knockouts World"),
            ("1&times;", "FCW Divas"),
        ],
        lead=("Three reigns with one WWE belt across eight years, two tag title runs with two different "
              "partners, and a world title in TNA during the time between."),
        rows=[
            dict(ic="W", name="SmackDown Women's / Women's World Championship", count="3",
                 sub="February 12, 2017, Elimination Chamber, from Alexa Bliss; vacated a week later, injured "
                     "&middot; April 2, 2017, WrestleMania 33 six-pack; lost to Natalya at SummerSlam, "
                     "August 20, 2017 (<b>140 days</b>) &middot; July 13, 2025, Evolution, Money in the Bank "
                     "cash-in on Iyo Sky; retained at SummerSlam; vacated August 18, 2025 (36 days). The "
                     "belt was renamed Women&rsquo;s World Championship in 2023."),
            dict(ic="T", name="WWE Women's Tag Team Championship", count="2",
                 sub="With Sasha Banks &middot; won April 3, 2022, WrestleMania 38 four-way; vacated after the "
                     "May 16, 2022 walkout &middot; With Bianca Belair &middot; recognized as co-champion in "
                     "December 2024 after Jade Cargill was injured; lost to Liv Morgan and Raquel Rodriguez on "
                     "Raw, February 24, 2025 (73 days, per Wikipedia)"),
            dict(ic="KO", name="TNA Knockouts World Championship", count="1",
                 sub="As Trinity &middot; won July 15, 2023, Slammiversary, by submission over Deonna Purrazzo "
                     "&middot; beat Purrazzo, Alisha Edwards, Mickie James and Purrazzo again &middot; lost to "
                     "Jordynne Grace at Hard To Kill, January 13, 2024 (<b>182 days</b>)"),
            dict(ic="F", name="FCW Divas Championship", count="1",
                 sub="Inaugural champion &middot; won June 20, 2010 from Serena Deeb on FCW TV; lost to AJ Lee, "
                     "January 23, 2011"),
            dict(ic="$", name="Women's Money in the Bank", count="1",
                 sub="Won June 7, 2025; cashed in July 13, 2025 at Evolution"),
            dict(ic="BR", name="WrestleMania Women's Battle Royal", count="1",
                 sub="First edition, WrestleMania 34, April 8, 2018"),
            dict(ic="S", name="Slammy Award", count="1",
                 sub="Best Dance Moves of the Year, 2013, with Cameron"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Dancer, partner, champion. She has rarely worked alone.",
        cards=[
            dict(era="WWE &middot; 2012&ndash;2013",
                 name="The Funkadactyls",
                 members="Naomi, Cameron; with Brodus Clay (Tons of Funk with Tensai)",
                 desc="Dancer-valets for Brodus Clay from the January 9, 2012 Raw. They won the 2013 Slammy "
                      "for Best Dance Moves. At TLC on December 15, 2013, Naomi, Cameron and Tensai walked "
                      "out on Clay."),
            dict(era="WWE &middot; 2015&ndash;2016",
                 name="Team B.A.D.",
                 members="Naomi, Sasha Banks, Tamina",
                 desc="Formed on Raw on July 13, 2015 in the Divas Revolution. They lost the three-team "
                      "elimination at SummerSlam 2015. Banks left on February 1, 2016."),
            dict(era="WWE &middot; 2022",
                 name="Naomi & Sasha Banks",
                 members="Naomi, Sasha Banks (now Mercedes Mone)",
                 desc="Women's Tag Team Champions from WrestleMania 38 until the May 2022 walkout, after which "
                      "WWE suspended both and vacated the titles."),
            dict(era="WWE &middot; 2024&ndash;2025",
                 name="With Bianca Belair & Jade Cargill",
                 members="Naomi, Bianca Belair, Jade Cargill",
                 desc="Won the WrestleMania XL six-woman tag. Naomi replaced the injured Cargill as Belair's "
                      "tag partner in December 2024, then was revealed in March 2025 as Cargill's attacker."),
            dict(era="Family &middot; 2014&ndash;present",
                 name="The Usos",
                 members="Married to Jimmy Uso; Jey Uso is her brother-in-law",
                 desc="She married Jimmy Uso in Maui on January 16, 2014, joining the Anoa'i family. She "
                      "accompanied The Usos at WrestleMania 31, and Jimmy stood with her when she announced "
                      "her pregnancy on Raw in August 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One ring name in WWE, one in TNA, and a character that turned twice.",
        cards=[
            dict(mono="FC", era="FCW &middot; NXT &middot; 2009&ndash;2011", name="The developmental champion",
                 desc="First FCW Divas Champion in June 2010 and NXT season 3 runner-up that November."),
            dict(mono="FD", era="WWE &middot; 2012&ndash;2013", name="Funkadactyl",
                 desc="Brodus Clay's dancer and valet with Cameron, and a Slammy winner for it."),
            dict(mono="TD", era="E! &middot; 2013&ndash;2019", name="Total Divas cast member",
                 desc="Main cast for eight of the show's nine seasons, guest in season five."),
            dict(mono="GL", era="SmackDown &middot; 2016&ndash;2022", name="The Glow",
                 desc="The babyface act built after the 2016 draft, with the Feel the Glow finisher and two "
                      "SmackDown title wins in 2017."),
            dict(mono="TR", era="Impact / TNA &middot; 2023&ndash;2024", name="Trinity",
                 desc="Her own first name as a ring name. Knockouts World Champion for 182 days."),
            dict(mono="PC", era="WWE &middot; 2025", name="Proceed with caution",
                 desc="The heel turn after confessing to the attack on Jade Cargill, with caution tape. SI "
                      "named it 2025's Heel Turn of the Year."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From an NBA dance squad to Money in the Bank, with a detour through TNA.",
        rows=[
            dict(year="2009", title="Signs with WWE",
                 desc="Signs in August 2009 and is assigned to Florida Championship Wrestling."),
            dict(year="2010", title="First FCW Divas Champion, NXT runner-up",
                 desc="Beats Serena Deeb on June 20 for the new title. Finishes second to Kaitlyn in NXT "
                      "season 3 on November 30."),
            dict(year="2012", title="The Funkadactyls",
                 desc="Debuts on Raw on January 9 dancing for Brodus Clay with Cameron."),
            dict(year="2013", title="Total Divas and a Slammy",
                 desc="Joins the E! cast, loses the Night of Champions Divas four-way on September 15, and "
                      "wins Best Dance Moves with Cameron."),
            dict(year="2014", title="Married, then WrestleMania XXX",
                 desc="Marries Jimmy Uso on January 16. Breaks her orbital bone in February, then is in the "
                      "WrestleMania XXX Divas Invitational on April 6."),
            dict(year="2015", title="Team B.A.D.",
                 desc="Forms the group with Sasha Banks and Tamina on July 13 and loses the SummerSlam "
                      "three-team elimination."),
            dict(year="2016", title="The Glow",
                 desc="Drafted to SmackDown on July 19 and rebuilt as a babyface."),
            dict(year="2017", title="Two SmackDown title wins",
                 desc="Beats Alexa Bliss at Elimination Chamber on February 12, vacates through injury, wins "
                      "it back at WrestleMania 33, and loses it to Natalya at SummerSlam on August 20."),
            dict(year="2018", title="First WrestleMania Women's Battle Royal",
                 desc="Wins it at WrestleMania 34 on April 8. Named WWE's Most Underrated Superstar of the year."),
            dict(year="2020", title="Health break",
                 desc="Returns from an absence tied to health and a death in the family, then has fibroid "
                      "surgery in September."),
            dict(year="2022", title="Tag champion, then the walkout",
                 desc="Wins the tag titles with Sasha Banks at WrestleMania 38 on April 3. The two leave Raw "
                      "on May 16 over a creative dispute; WWE suspends both and vacates the titles."),
            dict(year="2023", title="Trinity in Impact",
                 desc="Says in March she is no longer with WWE, debuts in Impact on May 4 (taped April 28), "
                      "and wins the Knockouts World title at Slammiversary on July 15."),
            dict(year="2024", title="Back to WWE",
                 desc="Loses the Knockouts title on January 13, returns at the Royal Rumble on January 27, "
                      "wins at WrestleMania XL, wins WarGames on November 30, and becomes Belair's tag "
                      "co-champion in December."),
            dict(year="2025", title="Heel turn, briefcase, title",
                 desc="Loses the tag titles February 24, confesses to the Cargill attack March 7, wins Money "
                      "in the Bank June 7, cashes in at Evolution July 13, retains at SummerSlam August 3, and "
                      "vacates the title August 18 to announce her pregnancy."),
            dict(year="2026", title="Mother, and talk of a return",
                 desc="Her son is born by April. Appears in WWE Unreal. In October the Wrestling Observer "
                      "reports talk of her returning soon."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The people who shaped her title runs.",
        cards=[
            dict(name="Jade Cargill", slug="jade-cargill",
                 desc="Threw her out of the 2024 Royal Rumble, became her partner, then was the woman Naomi "
                      "admitted attacking in March 2025. Cargill beat her at WrestleMania 41 and in a No Holds "
                      "Barred match at Evolution, the night Naomi cashed in."),
            dict(name="Alexa Bliss",
                 desc="Lost the SmackDown Women's Championship to Naomi twice in 2017, at Elimination Chamber "
                      "and in the WrestleMania 33 six-pack, where Naomi made her submit."),
            dict(name="Sasha Banks", slug="mercedes-mone",
                 desc="Team B.A.D. partner in 2015, opponent at Fastlane 2016, and tag champion with her in "
                      "2022 until they walked out together."),
            dict(name="Deonna Purrazzo",
                 desc="Lost the Knockouts World title to Trinity at Slammiversary 2023 and failed in two "
                      "rematches, at Emergence and in a Last Chance match at Turning Point."),
            dict(name="Jordynne Grace",
                 desc="Ended the 182-day Knockouts reign at Hard To Kill 2024. They teamed in Naomi's last "
                      "TNA match on February 8, 2024."),
            dict(name="Iyo Sky", slug="iyo-sky",
                 desc="The champion Naomi cashed in on at Evolution 2025. Naomi kept the title against Sky and "
                      "Rhea Ripley at SummerSlam."),
            dict(name="Nikki Bella",
                 desc="Beat her for the Divas title on Super SmackDown in 2014, at Extreme Rules 2015 and on "
                      "Raw in May 2015."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Six years of reality TV, two films and a decade of 2K games.",
        rows=[
            dict(when="2013&ndash;19", title="Total Divas", kind="TV",
                 desc="E! reality series. Main cast in seasons 1 to 4 and 6 to 9, guest in season 5."),
            dict(when="2014", title="Dance All Night", kind="Music",
                 desc="Her first single, released in May 2014 with a video on WWE's YouTube channel."),
            dict(when="2017", title="The Marine 5: Battleground", kind="Film",
                 desc="Played Murphy."),
            dict(when="2025", title="Queen of the Ring", kind="Film",
                 desc="Played Ethel Johnson."),
            dict(when="2026", title="WWE Unreal", kind="TV",
                 desc="Two episodes, in which she told her side of the 2022 walkout."),
            dict(when="Guest", title="Tough Enough, Ride Along, Ridiculousness, The Misery Index", kind="TV",
                 desc="Guest spots from 2015 to 2019."),
            dict(when="Games", title="WWE 2K series", kind="Game",
                 desc="Non-playable in WWE '13 with Cameron. Playable in WWE 2K15 through 2K20, 2K "
                      "Battlegrounds, 2K22, 2K25 and 2K26."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1:02", "Royal Rumble 2024, from No. 2"),
            ("182",  "Day Knockouts reign"),
            ("15",   "Years from FCW title to MITB"),
        ],
        rows=[
            dict(name="First FCW Divas Champion",
                 sub="June 20, 2010, over Serena Deeb."),
            dict(name="Won the first WrestleMania Women's Battle Royal",
                 sub="WrestleMania 34, April 8, 2018."),
            dict(name="Champion in WWE and TNA",
                 sub="SmackDown / Women's World Championship three times; TNA Knockouts World Championship "
                     "once, as Trinity."),
            dict(name="Lasted over an hour in her return Rumble",
                 sub="Entered second at the 2024 Royal Rumble and lasted 1:02:00 before Jade Cargill "
                     "eliminated her."),
            dict(name="Cashed in the same night she lost",
                 sub="At Evolution, July 13, 2025, she lost to Jade Cargill, then cashed in on Iyo Sky later "
                     "that night."),
            dict(name="Part of the first non-title women's singles match at WrestleMania since 2006",
                 sub="Against Jade Cargill at WrestleMania 41, per Wikipedia."),
            dict(name="Recognized by PWI and SI",
                 sub="PWI Comeback of the Year 2023; SI No. 4 Wrestler of the Year 2023; SI Heel Turn of the "
                     "Year 2025; PWI Women's 250 No. 9 in 2025."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. \"15 years\" counts "
                  "from June 2010 to June 2025."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/naomi"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Naomi_(wrestler)"),
        dict(k="X", v="@TheTrinity_Fatu", href="https://x.com/TheTrinity_Fatu"),
        dict(k="Instagram", v="@trinity_fatu", href="https://www.instagram.com/trinity_fatu/"),
        dict(k="Wrestling Inc", v="Return update, October 16, 2026",
             href="https://www.wrestlinginc.com/2289237/wwe-return-naomi-backstage-update-october-2026/"),
        dict(k="Wrestling-Online", v="Naomi and Jimmy Uso welcome their son, April 2026",
             href="https://www.wrestling-online.com/wwe/naomi-and-jimmy-uso-welcome-first-child-together/"),
        dict(k="Wrestling Inc", v="Pregnancy announced, title vacated",
             href="https://www.wrestlinginc.com/1943925/wwe-raw-naomi-jimmy-uso-announce-pregnancy-womens-world-title-vacated"),
        dict(k="Fightful", v="Suspended after the May 16, 2022 walkout",
             href="https://fightful.com/wrestling/sasha-banks-and-naomi-suspended-indefinitely-after-walking-out-516-wwe-raw"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/naomi.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times has Naomi been Women's World Champion?",
            a="Three times with the same belt. She won the SmackDown Women&rsquo;s Championship on February "
              "12, 2017 and again at WrestleMania 33. That title was renamed the Women&rsquo;s World "
              "Championship in 2023, and she won it a third time by cashing in Money in the Bank at "
              "Evolution on July 13, 2025.",
            q_ld="How many times has Naomi been Women's World Champion?",
            a_ld="Naomi has held the SmackDown Women's Championship, renamed the WWE Women's World "
                 "Championship in 2023, three times: from February 12, 2017 (vacated through injury), from "
                 "April 2, 2017 at WrestleMania 33 to August 20, 2017, and from July 13, 2025 at Evolution "
                 "until she vacated it on August 18, 2025."),
        dict(
            q="Who did Naomi cash in Money in the Bank on?",
            a="Iyo Sky, at Evolution on July 13, 2025, during Sky&rsquo;s title defense against Rhea Ripley. "
              "Naomi pinned Sky. She had won the briefcase on June 7, 2025.",
            q_ld="Who did Naomi cash in Money in the Bank on?",
            a_ld="Naomi cashed in her Money in the Bank contract on Iyo Sky at WWE Evolution on July 13, 2025, "
                 "during Sky's Women's World Championship defense against Rhea Ripley, and pinned Sky to win "
                 "the title. She won the Money in the Bank ladder match on June 7, 2025."),
        dict(
            q="Why did Naomi give up the Women's World Championship?",
            a="She announced on Raw on August 18, 2025 that she was pregnant with her and Jimmy Uso&rsquo;s "
              "first child, and vacated the title that night after a 36-day reign. Two weeks earlier she had "
              "retained it at SummerSlam.",
            q_ld="Why did Naomi vacate the WWE Women's World Championship?",
            a_ld="Naomi vacated the WWE Women's World Championship on Raw on August 18, 2025, when she "
                 "announced she was pregnant with her first child with Jimmy Uso. Her reign lasted 36 days."),
        dict(
            q="What happened with Naomi and Sasha Banks in 2022?",
            a="They won the WWE Women&rsquo;s Tag Team Championship at WrestleMania 38 on April 3, 2022. On "
              "May 16, 2022 they left the Raw venue over a creative dispute after a meeting with Vince "
              "McMahon. WWE suspended both indefinitely and vacated the titles. Naomi said in March 2023 that "
              "she was no longer with WWE, and she returned at the 2024 Royal Rumble.",
            q_ld="What happened with Naomi and Sasha Banks in 2022?",
            a_ld="Naomi and Sasha Banks won the WWE Women's Tag Team Championship at WrestleMania 38 on April "
                 "3, 2022. On May 16, 2022 they walked out of the Raw venue over a creative dispute, and WWE "
                 "suspended them indefinitely and vacated the titles. Naomi left WWE, wrestled in Impact as "
                 "Trinity, and returned to WWE at the Royal Rumble on January 27, 2024."),
        dict(
            q="Was Naomi a champion in TNA?",
            a="Yes. As Trinity she won the Knockouts World Championship from Deonna Purrazzo at Slammiversary "
              "on July 15, 2023 and held it 182 days, beating Purrazzo twice more and Mickie James at Bound for "
              "Glory, before Jordynne Grace beat her at Hard To Kill on January 13, 2024.",
            q_ld="Was Naomi a champion in TNA Wrestling?",
            a_ld="Yes. Wrestling as Trinity, Naomi won the Impact / TNA Knockouts World Championship from "
                 "Deonna Purrazzo at Slammiversary on July 15, 2023 and lost it to Jordynne Grace at Hard To "
                 "Kill on January 13, 2024, a reign of 182 days."),
        dict(
            q="Who is Naomi married to?",
            a="Jimmy Uso (Jonathan Fatu), one half of The Usos. They married in Maui on January 16, 2014. That "
              "makes Jey Uso her brother-in-law and places her in the Anoa&rsquo;i family. Their son was born "
              "by April 2026.",
            q_ld="Who is Naomi from WWE married to?",
            a_ld="Naomi, whose real name is Trinity Fatu, is married to Jimmy Uso (Jonathan Fatu) of The Usos. "
                 "They married on January 16, 2014 in Maui, Hawaii. Their first child together, a son, was "
                 "born by April 2026."),
        dict(
            q="Who did Naomi win the tag titles with in 2024?",
            a="Bianca Belair. Naomi replaced Jade Cargill, who was attacked on the November 22, 2024 "
              "SmackDown, and was recognized as co-champion in December. She and Belair lost the titles to Liv "
              "Morgan and Raquel Rodriguez on Raw on February 24, 2025.",
            q_ld="Who did Naomi hold the WWE Women's Tag Team Championship with?",
            a_ld="Naomi held the WWE Women's Tag Team Championship twice: with Sasha Banks from WrestleMania 38 "
                 "on April 3, 2022 until the titles were vacated in May 2022, and with Bianca Belair from "
                 "December 2024 until February 24, 2025."),
        dict(
            q="Did Naomi attack Jade Cargill?",
            a="In the storyline, yes. Cargill returned at Elimination Chamber on March 1, 2025 and went after "
              "Naomi, and on SmackDown on March 7 Naomi admitted she was the attacker. Cargill beat her at "
              "WrestleMania 41 and at Evolution.",
            q_ld="Did Naomi attack Jade Cargill in WWE?",
            a_ld="In WWE's storyline, Naomi admitted on SmackDown on March 7, 2025 that she had attacked Jade "
                 "Cargill. Cargill beat Naomi at WrestleMania 41 on April 19, 2025 and in a No Holds Barred "
                 "match at Evolution on July 13, 2025."),
        dict(
            q="What is Naomi's finishing move?",
            a="Feel the Glow, listed by WWE.com as her signature move and usually shortened to FTG.",
            q_ld="What is Naomi's finishing move?",
            a_ld="Naomi's finishing move is Feel the Glow, also called the FTG."),
        dict(
            q="What is Naomi doing in 2026?",
            a="She is on maternity leave. Her son was born by April 2026, and she appeared in WWE Unreal. On "
              "October 16, 2026 Wrestling Inc, citing the Wrestling Observer, reported talk of her returning "
              "soon. No return date had been reported as of November 9, 2026.",
            q_ld="What is Naomi doing in 2026?",
            a_ld="As of November 9, 2026, Naomi is on maternity leave from WWE after the birth of her son in "
                 "early 2026. The Wrestling Observer reported in October 2026 that there had been talk of her "
                 "returning soon."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Trinity LaShawn Fatu", sub="n&eacute;e McCray"),
        dict(label="Born", value="November 30, 1987", sub="Sanford, Florida &middot; age 38"),
        dict(label="Billed from", value="Orlando, Florida", sub="per WWE.com"),
        dict(label="Height", value="5&#8242;5&#8243;", sub="165 cm, as billed; no weight is listed"),
        dict(label="Developed at", value="FCW", sub="signed August 2009; no trainer named in the sources"),
        dict(label="Main roster debut", value="January 9, 2012", sub="Raw, as a Funkadactyl"),
        dict(label="Finisher", value="Feel the Glow", sub="FTG"),
        dict(label="Theme", value="&ldquo;Glow&rdquo; &middot; Def Rebel", sub="from February 2024; &ldquo;Amazing&rdquo; by CFO$ before it"),
        dict(label="Spouse", value="Jimmy Uso", sub="married January 16, 2014"),
        dict(label="Last match", value="August 3, 2025", sub="SummerSlam, retained the Women&rsquo;s World title"),
        dict(label="Also known as", value="Trinity &middot; The Glow"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1987-11-30",
    bornplace="Sanford, Florida, United States",
    nationality="United States",
    height_cm=165,
    ld=dict(
        alternateName=["Trinity Fatu", "Trinity McCray", "Trinity", "Trinity LaShawn Fatu"],
        award=["WWE SmackDown Women's / Women's World Championship (3 reigns, 2017-2025)",
               "WWE Women's Tag Team Championship (2 reigns, with Sasha Banks and Bianca Belair)",
               "TNA Knockouts World Championship (1 reign, 2023-2024, as Trinity)",
               "FCW Divas Championship (1 reign, inaugural, 2010-2011)",
               "Women's Money in the Bank (2025)",
               "WrestleMania Women's Battle Royal (2018)",
               "Slammy Award, Best Dance Moves of the Year (2013, with Cameron)",
               "PWI Comeback of the Year (2023)"],
        knowsAbout=["Professional wrestling", "WWE", "TNA Wrestling", "Dance"],
        description="Naomi (Trinity Fatu) is an American professional wrestler. A former Orlando Magic "
                    "dancer, she was the first FCW Divas Champion, a member of the Funkadactyls and Team "
                    "B.A.D., and a Total Divas cast member. She has held the SmackDown Women's Championship, "
                    "renamed the Women's World Championship, three times, the WWE Women's Tag Team "
                    "Championship twice, and, as Trinity, the TNA Knockouts World Championship. She won Money "
                    "in the Bank in 2025, cashed in at Evolution, and vacated the title in August 2025 when "
                    "she announced her pregnancy. She is married to Jimmy Uso.",
        sameAs=["https://en.wikipedia.org/wiki/Naomi_(wrestler)",
                "https://www.wwe.com/superstars/naomi"],
    ),
)
