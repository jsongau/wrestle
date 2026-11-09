# -*- coding: utf-8 -*-
"""Chelsea Green - dossier data.

Compiled November 9, 2026, FROM data/chelsea-green.md (every claim is sourced there).
New page: there was no old Wrestle Lore page to harvest.

Status was searched, not recalled: as of 2026-11-09 she is an active SmackDown
wrestler. On November 7, 2026 at Crown Jewel in Riyadh she beat Liv Morgan for
the Women's Crown Jewel Championship, then lost the WWE Women's Championship to
Tiffany Stratton's Money in the Bank cash-in (POST Wrestling). No source dated
November 8 or 9 was opened, so nothing about her next match is printed.

Sections and deliberate omissions:
  * No Signature section: no sourced star ratings for her matches.
  * No walk-out theme band: no entrance-theme credit verified this pass.
  * Slot 5 is "factions": Deville, Niven/Secret Hervice, VXT, Cardona, Stratton.
    None of these teams has a /tag-teams/ page, so no tag-team link.
  * Slot 10 is "feats": firsts and Rumble marks with their counting rules.
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total: none verified. record.total is the honest row count.
  * world_titles "1": the WWE Women's Championship (interim from August 2, 2026,
    recognized as lineal from that date on September 11, 2026). The 97-day reign
    length is computed from the dates; no source printed a count.
  * Research budget: WebFetch was rate-limited early and the shared WebSearch
    budget ran out. A few facts rest on search-result headlines and are flagged
    in the .md. Rows with no exact date or opponent in an opened source were left
    out (QOC title win, Bayley semifinal, All In 2018, NXT Heatwave 2025, the
    Knockouts title loss to Allie).
"""

ROWS = [
    # ---- Independents and early TNA (2014-2016)
    dict(result="L", date="2014-05-31", promo="IND", type="tag", landmark=True,
         event="ECCW Better Than You", opponent="Six-person tag field",
         stip="Six-person tag. Debut, as Jaida", title=""),
    dict(result="W", date="2014-12-08", promo="IND",
         event="ECCW", opponent="Kate Carney",
         stip="Women's title tournament semifinal", title=""),
    dict(result="L", date="2016-01-07", promo="TNA",
         event="TNA", opponent="Jade",
         stip="Singles. TNA debut, as Chelsea", title=""),
    dict(result="L", date="2016-01-08", promo="TNA", type="tag",
         event="TNA", opponent="Gauntlet field",
         stip="Gauntlet. Eliminated by Awesome Kong", title="Knockouts Championship"),
    dict(result="W", date="2016-09-29", promo="TNA", landmark=True,
         event="Impact", opponent="Madison Rayne",
         stip="Singles. TV debut as Laurel Van Ness", title=""),
    dict(result="W", date="2017-11-08", promo="TNA", landmark=True,
         event="Impact (aired December 14, 2017)", opponent="Rosemary",
         stip="Singles. Vacant title", title="Knockouts Championship"),
    dict(result="L", date="2018-10-10", promo="LU",
         event="Lucha Underground", opponent="Pentagón Dark",
         stip="Singles, as Reklusa. Air date", title=""),
    # ---- WWE NXT, first run (2018-2021)
    dict(result="L", date="2019-12-23", promo="WWE", landmark=True,
         event="Raw", opponent="Charlotte Flair",
         stip="Singles. First Raw match", title=""),
    dict(result="L", date="2020-01-26", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2020 women's Rumble field",
         stip="Women's Royal Rumble", title=""),
    dict(result="W", date="2020-03-04", promo="NXT",
         event="NXT", opponent="Shotzi Blackheart",
         stip="Singles. Ladder match qualifier", title=""),
    dict(result="L", date="2020-04-08", promo="NXT", type="tag",
         event="NXT", opponent="Ladder match field",
         stip="Ladder match, won by Io Shirai", title=""),
    dict(result="L", date="2020-11-13", promo="WWE", type="tag",
         event="SmackDown", opponent="Liv Morgan and two others",
         stip="Fatal four-way Survivor Series qualifier. Broke her wrist", title=""),
    # ---- Impact return (2021-2022)
    dict(result="W", date="2021-07-17", promo="TNA", type="tag", landmark=True,
         event="Slammiversary", opponent="Brian Myers & Tenille Dashwood",
         stip="Mixed tag, with Matt Cardona. Return", title=""),
    dict(result="L", date="2021-10-23", promo="TNA",
         event="Bound for Glory", opponent="Jordynne Grace",
         stip="Tournament final", title="Impact Digital Media Championship"),
    dict(result="L", date="2022-01-08", promo="TNA", type="tag",
         event="Hard to Kill", opponent="Ultimate X field",
         stip="First Knockouts Ultimate X, won by Tasha Steelz", title=""),
    dict(result="W", date="2022-08-12", promo="TNA", type="tag", landmark=True,
         event="Emergence (pre-show)", opponent="Rosemary & Taya Valkyrie",
         stip="Tag, with Deonna Purrazzo as VXT", title="Knockouts World Tag Team Championship"),
    dict(result="L", date="2022-10-07", promo="TNA", type="tag",
         event="Bound for Glory", opponent="The Death Dollz",
         stip="Tag, with Deonna Purrazzo. Ended a 56-day reign", title="Knockouts World Tag Team Championship"),
    dict(result="L", date="2022-11-11", promo="TNA",
         event="Impact", opponent="Mickie James",
         stip="Singles. Last Impact match", title=""),
    # ---- WWE return (2023-present)
    dict(result="L", date="2023-01-28", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 2023 women's Rumble field",
         stip="Return at No. 20. Eliminated by Rhea Ripley in five seconds", title=""),
    dict(result="L", date="2023-04-02", promo="WWE", type="tag",
         event="WrestleMania 39 Night 2", opponent="Ronda Rousey & Shayna Baszler and two other teams",
         stip="Showcase fatal four-way tag, with Sonya Deville", title=""),
    dict(result="L", date="2023-05-29", promo="WWE", type="tag",
         event="Raw", opponent="Ronda Rousey & Shayna Baszler and two other teams",
         stip="Fatal four-way tag, with Sonya Deville. Vacant titles", title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2023-07-03", promo="WWE", type="tag",
         event="Raw", opponent="Tag team turmoil field",
         stip="Turmoil, with Sonya Deville. Number one contenders", title=""),
    dict(result="W", date="2023-07-17", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Liv Morgan & Raquel Rodriguez",
         stip="Tag, with Sonya Deville. First WWE title", title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2023-10-30", promo="WWE", landmark=True,
         event="Raw", opponent="Natalya",
         stip="Trick-or-Street Fight. First main-roster singles win", title=""),
    dict(result="W", date="2023-10-31", promo="NXT", type="tag",
         event="NXT Halloween Havoc", opponent="Chase University",
         stip="Tag, with Piper Niven. Retained", title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2023-11-27", promo="WWE", type="tag",
         event="Raw", opponent="Natalya & Tegan Nox",
         stip="Tag, with Piper Niven. Retained", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2023-12-19", promo="WWE", type="tag",
         event="WWE TV", opponent="Kayden Carter & Katana Chance",
         stip="Tag, with Piper Niven. Ended her 154-day personal reign", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2024-01-27", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2024 women's Rumble field",
         stip="Entered No. 14, over 17 minutes. Eliminated by Becky Lynch", title=""),
    dict(result="L", date="2024-05-07", promo="NXT",
         event="NXT Spring Breakin' Night 2", opponent="Roxanne Perez",
         stip="Singles challenge", title="NXT Women's Championship"),
    dict(result="L", date="2024-07-06", promo="WWE", type="tag",
         event="Money in the Bank, Toronto", opponent="Ladder match field",
         stip="Women's Money in the Bank ladder match, won by Tiffany Stratton", title=""),
    dict(result="L", date="2024-11-02", promo="WWE", type="tag",
         event="Crown Jewel", opponent="Three other teams",
         stip="Fatal four-way tag", title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2024-11-22", promo="WWE", type="tag",
         event="SmackDown", opponent="Blair Davenport & Bianca Belair",
         stip="Triple threat. Women's U.S. title tournament", title=""),
    dict(result="W", date="2024-12-14", promo="WWE", landmark=True,
         event="Saturday Night's Main Event", opponent="Michin",
         stip="Tournament final. Inaugural champion", title="Women's United States Championship"),
    dict(result="W", date="2025-01-10", promo="WWE",
         event="SmackDown", opponent="Michin",
         stip="Singles. Retained", title="Women's United States Championship"),
    dict(result="L", date="2025-02-01", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2025 women's Rumble field",
         stip="Entered No. 5, over 26 minutes. Eliminated by Piper Niven", title=""),
    dict(result="W", date="2025-03-07", promo="WWE",
         event="SmackDown", opponent="Michin",
         stip="Philadelphia Street Fight. Alba Fyre joined the Secret Hervice", title="Women's United States Championship"),
    dict(result="W", date="2025-03-18", promo="NXT",
         event="NXT", opponent="Sol Ruca",
         stip="Singles. Retained", title="Women's United States Championship"),
    dict(result="L", date="2025-04-25", promo="WWE", landmark=True,
         event="SmackDown", opponent="Zelina Vega",
         stip="Singles. Ended a 132-day reign", title="Women's United States Championship"),
    dict(result="L", date="2025-05-24", promo="WWE",
         event="Saturday Night's Main Event", opponent="Zelina Vega",
         stip="Singles challenge. Injured her nose", title="Women's United States Championship"),
    dict(result="W", date="2025-11-02", promo="AAA", type="tag", landmark=True,
         event="AAA Día de Muertos", opponent="La Hiedra & Mr. Iguana",
         stip="Mixed tag, with Ethan Page", title="AAA World Mixed Tag Team Championship"),
    dict(result="W", date="2025-11-07", promo="WWE", landmark=True,
         event="SmackDown", opponent="Giulia",
         stip="Singles. First two-time champion", title="Women's United States Championship"),
    dict(result="L", date="2026-01-02", promo="WWE",
         event="SmackDown", opponent="Giulia",
         stip="Singles. Kiana James interfered. Ended a 56-day reign", title="Women's United States Championship"),
    dict(result="L", date="2026-02-07", promo="AAA", type="tag",
         event="AAA on Fox", opponent="Mr. Iguana & Lola Vice",
         stip="Mixed tag, with Ethan Page. Ended a 97-day reign", title="AAA World Mixed Tag Team Championship"),
    dict(result="W", date="2026-08-02", promo="WWE", type="tag", landmark=True,
         event="SummerSlam Night 2, Minneapolis", opponent="Tiffany Stratton, Jade Cargill, Charlotte Flair, Lash Legend",
         stip="Five-way ladder match", title="Interim WWE Women's Championship"),
    dict(result="L", date="2026-08-07", promo="WWE", type="tag",
         event="SmackDown", opponent="Fatal Influence",
         stip="Tag, with Tiffany Stratton. Jacy Jayne interfered; orbital bone injury", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-08-28", promo="WWE", type="tag",
         event="SmackDown", opponent="Nia Jax & Lash Legend",
         stip="Tag, with Tiffany Stratton. Jax won with an inside cradle", title=""),
    dict(result="W", date="2026-09-11", promo="WWE", landmark=True,
         event="SmackDown", opponent="Nia Jax",
         stip="Singles, in a protective mask. Won with a mega Unprettier", title="WWE Women's Championship"),
    dict(result="W", date="2026-10-23", promo="WWE",
         event="SmackDown", opponent="Roxanne Perez",
         stip="Singles. Raquel Rodriguez interfered. Retained", title="WWE Women's Championship"),
    dict(result="W", date="2026-10-30", promo="WWE",
         event="SmackDown", opponent="Nikki Bella",
         stip="Singles. Roll-up. Retained", title="WWE Women's Championship"),
    dict(result="W", date="2026-11-07", promo="WWE", landmark=True,
         event="Crown Jewel, Riyadh", opponent="Liv Morgan",
         stip="Champion vs. champion. Folding pin at 16:18", title="Women's Crown Jewel Championship"),
    dict(result="L", date="2026-11-07", promo="WWE", landmark=True,
         event="Crown Jewel, Riyadh", opponent="Tiffany Stratton",
         stip="Money in the Bank cash-in. Ended a 97-day reign. Most recent result", title="WWE Women's Championship"),
]

DATA = dict(
    slug="chelsea-green",
    name="Chelsea Green",
    realname="Chelsea Anne Green",
    epithet="Do You Know Who I Am?",
    hook="Record, Titles & Firsts",
    art="chelsea-green",

    meta_desc=("Chelsea Green: Tough Enough 2015, Laurel Van Ness in TNA, the first WWE Women's "
               "United States Champion, a tag title with Sonya Deville and Piper Niven, and WWE "
               "Women's Champion in 2026. Full sourced record."),
    og_desc=("From a five-second Rumble to WWE Women's Champion: Laurel Van Ness, the first "
             "Women's U.S. Champion, and the 2026 title run that ended at Crown Jewel."),
    tw_desc="Chelsea Green: first Women's U.S. Champion, 2x U.S. title reigns, WWE Women's Champion 2026. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2014",
    height_imp="5&#8242;7&#8243;",
    weight_lb="125",
    world_titles="1",
    vitals_tagline="Do you know who I am?",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE Superstar Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/chelsea-green"),
        dict(ic="CJ", title="Crown Jewel 2026 report", sub="POST Wrestling, November 7, 2026", tag="Read",
             href="https://www.postwrestling.com/2026/11/07/tiffany-stratton-turns-on-chelsea-green-at-crown-jewel-cashes-in-to-win-wwe-womens-championship/"),
        dict(ic="2K", title="WWE 2K", sub="Playable in WWE 2K24, 2K25 and 2K26", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="First Women's U.S. Champion &middot; WWE Women's Champion 2026 &middot; Knockouts Champion &middot; Tough Enough 2015",
    hero_tag="Born in Victoria, British Columbia &middot; <em>WWE 2018&ndash;2021, 2023&ndash;present "
             "&middot; TNA as Laurel Van Ness</em>",
    now_label="NOW",
    now_bold="WWE, SmackDown",
    now_tail=(" &middot; won the Women's Crown Jewel Championship from Liv Morgan on November 7, "
              "then lost the WWE Women's Championship to Tiffany Stratton's cash-in the same night"),
    hstats=[
        dict(value="2",   x=True,  label="Women's U.S. Title Reigns"),
        dict(value="97",  x=False, label="Days as WWE Women's Champion"),
        dict(value="154", x=False, label="Day Tag Title Reign, 2023"),
        dict(value="5",   x=False, label="Seconds in the 2023 Rumble"),
    ],
    ghost_link="From a Tough Enough cut to WWE Women's Champion",
    vlabel="Est. 2014 &middot; Victoria, British Columbia",
    mono="CG",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Chelsea Green</b> is Chelsea Anne Green, born in Victoria, British Columbia on April "
        "4, 1991. She trained under Lance Storm and wrestled her first match on May 31, 2014, as "
        "Jaida, in a six-person tag at ECCW. That August she stood on Raw as Megan Miller, Daniel "
        "Bryan's on-screen physical therapist. In 2015 she was a contestant on Tough Enough under "
        "her own name and finished fourth among the women.",

        "TNA signed her in June 2016. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2017</span>'
        '<span class="pull-cap">Laurel Van Ness, jilted at the altar in February, Knockouts Champion by December</span></span>'
        "On September 29 she debuted on Impact as Laurel Van Ness, a heel who beat Madison Rayne. "
        "Braxton Sutter left her at the altar on February 23, 2017. A second engagement, to "
        "Grado, ended when he found out she was Canadian. She won the vacant Knockouts "
        'Championship over Rosemary at a November 8, 2017 taping, and <a href="/promotions/tna/">'
        "Impact</a> released her on January 15, 2018. Lucha Underground cast her as Reklusa that "
        "year.",

        "WWE signed her on August 3, 2018. In NXT she broke her wrist in her first TV match, on "
        "March 13, 2019. She lost to Charlotte Flair on Raw that December, worked the 2020 Royal "
        "Rumble, and broke the same wrist again in her SmackDown debut on November 13, 2020. WWE "
        "released her on April 15, 2021. She went back to Impact with her fiance Matt Cardona, "
        "won the 2021 NWA Women's Invitational Cup, and held the Knockouts World Tag Team "
        "Championship with Deonna Purrazzo as VXT for 56 days in 2022.",

        "Her WWE return lasted five seconds. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5</span>'
        '<span class="pull-cap">seconds before Rhea Ripley eliminated her from the 2023 Royal Rumble</span></span>'
        "She entered the January 28, 2023 Royal Rumble at No. 20 and Rhea Ripley threw her out at "
        "once, a record for the women's match. She built a Raw heel act around demanding to see "
        "the manager. With Sonya Deville she beat Liv Morgan and Raquel Rodriguez for the WWE "
        "Women's Tag Team Championship on July 17, 2023. When Deville tore her ACL, Piper Niven "
        "took her place, and Green's personal reign ran 154 days. On December 14, 2024 she beat "
        "Michin at Saturday Night's Main Event to become the first Women's United States "
        "Champion. She won it a second time from Giulia on November 7, 2025.",

        "One point needs care: her WWE Women's Championship. Rhea Ripley was hurt, so on August "
        "2, 2026 Green won an interim version of the title in a five-way ladder match at "
        "SummerSlam. Five days later an orbital bone injury put her out, and SmackDown GM Nick "
        "Aldis gave her 30 days to be cleared and defend. On September 11, 2026 WWE ended "
        "Ripley's reign retroactively and recognized Green as the full champion from August 2. "
        "That is the count used here. The 97 days is computed from August 2 to November 7.",

        '<span class="pull" aria-hidden="true"><span class="pull-fig">97</span>'
        '<span class="pull-cap">days as WWE Women&#39;s Champion, August 2 to November 7, 2026</span></span>'
        "Wearing a protective mask, she beat Nia Jax on the September 11 SmackDown. She then "
        "beat Roxanne Perez on October 23 and Nikki Bella on October 30. At Crown Jewel in Riyadh "
        "on November 7, 2026 she pinned Liv Morgan for the Women's Crown Jewel Championship. Her "
        "partner Tiffany Stratton then hit her with the Money in the Bank briefcase, cashed in, "
        "and took the title. As of November 9, 2026 she is on SmackDown, without the belt.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["IND", "TNA", "LU", "NXT", "WWE", "AAA"],
        promo_labels={"IND": "Independent", "TNA": "TNA / Impact", "LU": "Lucha Underground",
                      "NXT": "NXT", "WWE": "WWE main roster", "AAA": "AAA"},
        stats=[
            ("2&times;", "Women's U.S. titles"),
            ("1&times;", "WWE Women's title"),
            ("97",       "Day reign, 2026"),
            ("154",      "Day tag reign, 2023"),
            ("5",        "Title promotions"),
            ("2026",     "Most recent result"),
        ],
        lead=("Every row here is sourced in the research file, from her debut as Jaida in 2014 to "
              "Crown Jewel on November 7, 2026. It is a documented subset, not a career count, and "
              "no career win&ndash;loss total is printed because none was verified. Royal Rumbles "
              "and multi-person matches she did not win are filed as losses. Matches with no exact "
              "date or opponent in a source, such as her 2024 tournament semifinal with Bayley, "
              "have no row. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1", "WWE Women's title reign"),
            ("2", "Women's U.S. title reigns"),
            ("1", "WWE Women's tag reign"),
            ("4", "Titles outside WWE"),
        ],
        lead=("WWE.com lists her as WWE Women's Champion, two-time Women's United States Champion "
              "and WWE Women's Tag Team Champion. Her TNA, AAA and independent titles follow."),
        rows=[
            dict(ic="W", name="WWE Women's Championship", count="1",
                 sub="August 2, 2026, won the interim title in a five-way ladder match at SummerSlam "
                     "Night 2 &middot; recognized on September 11, 2026 as lineal champion from "
                     "August 2 &middot; retained against Nia Jax, Roxanne Perez and Nikki Bella "
                     "&middot; lost to Tiffany Stratton's cash-in at Crown Jewel on November 7, "
                     "2026, <b>97 days</b> by date"),
            dict(ic="US", name="WWE Women's United States Championship", count="2",
                 sub="December 14, 2024, beat Michin at Saturday Night's Main Event, the inaugural "
                     "champion &middot; lost to Zelina Vega April 25, 2025 after <b>132 days</b> "
                     "&middot; November 7, 2025, beat Giulia on SmackDown, the first two-time "
                     "champion &middot; lost back to Giulia January 2, 2026 after 56 days"),
            dict(ic="TT", name="WWE Women's Tag Team Championship", count="1",
                 sub="July 17, 2023, with Sonya Deville, beat Liv Morgan and Raquel Rodriguez on "
                     "Raw &middot; Piper Niven replaced the injured Deville on August 14 and WWE "
                     "kept it as one reign &middot; lost to Kayden Carter and Katana Chance on "
                     "December 19, 2023. Her personal reign: <b>154 days</b>"),
            dict(ic="CJ", name="Women's Crown Jewel Championship", count="1",
                 sub="2026 &middot; beat Liv Morgan in Riyadh on November 7. Stratton walked off "
                     "with the belt and ring after the cash-in"),
            dict(ic="K", name="Impact Knockouts Championship", count="1",
                 sub="As Laurel Van Ness &middot; won the vacant title over Rosemary, taped "
                     "November 8, 2017, aired December 14 &middot; lost to Allie"),
            dict(ic="KT", name="Impact Knockouts World Tag Team Championship", count="1",
                 sub="With Deonna Purrazzo as VXT &middot; August 12, 2022 over Rosemary and Taya "
                     "Valkyrie &middot; lost to The Death Dollz at Bound for Glory after 56 days"),
            dict(ic="AAA", name="AAA World Mixed Tag Team Championship", count="1",
                 sub="With Ethan Page &middot; November 2, 2025 over La Hiedra and Mr. Iguana "
                     "&middot; lost to Mr. Iguana and Lola Vice on February 7, 2026 after 97 days"),
            dict(ic="&#9733;", name="Other honors", count="&mdash;",
                 sub="NWA Women's Invitational Cup 2021 &middot; QOC Tag Team Championship with "
                     "Taeler Hendrix, the first champions, 2017 &middot; PW2.0 Women's Tag Team "
                     "Championship with Santana Garrett &middot; PWI Female 50: No. 26 in 2017 and "
                     "2019"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Every partner who shared a title with her, and the one who took hers.",
        cards=[
            dict(era="WWE &middot; 2023",
                 name="Chelsea Green & Sonya Deville",
                 members="Chelsea Green, Sonya Deville",
                 desc="WrestleMania 39 Showcase team, then WWE Women's Tag Team Champions on July "
                      "17, 2023. Deville tore her ACL on August 7, 28 days into the reign."),
            dict(era="WWE &middot; 2023&ndash;2025",
                 name="Green, Niven and the Secret Hervice",
                 members="Chelsea Green, Piper Niven, Alba Fyre",
                 desc="Niven named herself Green's partner on August 14, 2023 and kept the tag "
                      "titles to December 19. She became the bodyguard of the head-of-state act, "
                      "and Fyre joined on March 7, 2025. Wikipedia files the group as The Green Regime."),
            dict(era="Impact &middot; 2022",
                 name="VXT",
                 members="Chelsea Green, Deonna Purrazzo",
                 desc="Knockouts World Tag Team Champions from August 12 to October 7, 2022."),
            dict(era="Impact, AAA &middot; 2021&ndash;",
                 name="Married to Matt Cardona",
                 members="Chelsea Green, Matt Cardona",
                 desc="Together since January 2017 and married in Las Vegas on December 31, 2021. "
                      "They teamed at Slammiversary 2021. Wikipedia says they were the first "
                      "husband and wife to both hold U.S. titles. She also held AAA gold with "
                      "Ethan Page."),
            dict(era="WWE &middot; 2026",
                 name="With Tiffany Stratton",
                 members="Chelsea Green, Tiffany Stratton",
                 desc="Her first babyface run since 2022. They teamed through August 2026. "
                      "Stratton turned on her at Crown Jewel and cashed in for the title."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Six ring names. Two characters made her.",
        cards=[
            dict(mono="JA", era="ECCW &middot; 2014", name="Jaida",
                 desc="Her first ring name, used in her debut on May 31, 2014."),
            dict(mono="MM", era="Raw &middot; 2014", name="Megan Miller",
                 desc="Daniel Bryan's on-screen physical therapist, August 11, 2014. Her first "
                      "WWE appearance."),
            dict(mono="LV", era="TNA / Impact &middot; 2016&ndash;2018", name="Laurel Van Ness",
                 desc="The bride left at the altar by Braxton Sutter, dumped again by Grado, and "
                      "then Knockouts Champion."),
            dict(mono="RK", era="Lucha Underground &middot; 2018", name="Reklusa",
                 desc="A masked role, debuting February 25, 2018. Wikipedia also lists Princesa "
                      "Gate as a ring name."),
            dict(mono="KA", era="Raw &middot; 2023", name="The Karen",
                 desc="The heel who wanted to speak to the manager. Catchphrase: \"Do you know "
                      "who I am?\""),
            dict(mono="HS", era="SmackDown &middot; 2024&ndash;2025", name="America's head of state",
                 desc="The first Women's U.S. Champion, with Piper Niven as her Secret Hervice."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="ECCW, Tough Enough, TNA, two WWE runs and a release in between.",
        rows=[
            dict(year="2014", title="Debut",
                 desc="First match as Jaida on May 31; on Raw as Megan Miller on August 11."),
            dict(year="2015", title="Tough Enough",
                 desc="Contestant on season 6 under her own name, fourth among the women."),
            dict(year="2016", title="TNA and Stardom",
                 desc="TNA debut January 7, two Stardom tours, and the Laurel Van Ness debut on "
                      "September 29."),
            dict(year="2017", title="The wedding, then the title",
                 desc="Left at the altar on February 23; wins the vacant Knockouts Championship "
                      "at a November 8 taping."),
            dict(year="2018", title="Reklusa, then WWE",
                 desc="Released by Impact January 15, debuts in Lucha Underground, signs with WWE "
                      "August 3."),
            dict(year="2019", title="Broken wrist",
                 desc="Breaks her wrist in her first NXT TV match on March 13 and loses to "
                      "Charlotte Flair on Raw on December 23."),
            dict(year="2020", title="Rumble and SmackDown",
                 desc="Works the Royal Rumble, fires manager Robert Stone, and breaks her wrist "
                      "again in her SmackDown debut on November 13."),
            dict(year="2021", title="Released",
                 desc="WWE releases her April 15. Back in Impact at Slammiversary on July 17. "
                      "Marries Matt Cardona on December 31."),
            dict(year="2022", title="VXT",
                 desc="Heel turn on Mickie James in March and 56 days as Knockouts tag champion "
                      "with Deonna Purrazzo."),
            dict(year="2023", title="Five seconds, then gold",
                 desc="Returns at the Royal Rumble on January 28 and wins the WWE Women's tag "
                      "title with Sonya Deville on July 17."),
            dict(year="2024", title="First Women's U.S. Champion",
                 desc="Moves to SmackDown, works Money in the Bank, and wins the Women's U.S. title "
                      "from Michin on December 14."),
            dict(year="2025", title="Two-time U.S. Champion",
                 desc="Loses the title to Zelina Vega April 25, wins AAA mixed tag gold with Ethan "
                      "Page November 2, and regains the U.S. title November 7."),
            dict(year="2026", title="WWE Women's Champion",
                 desc="Loses the U.S. title January 2, has heart surgery in May, wins the "
                      "SummerSlam ladder match August 2, and loses the title at Crown Jewel on "
                      "November 7."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents her record keeps returning to.",
        cards=[
            dict(name="Tiffany Stratton",
                 desc="Ladder match opponent and tag partner in 2026. At Crown Jewel she hit Green "
                      "with the briefcase, cashed in, and took the WWE Women's title."),
            dict(name="Michin",
                 desc="Three title matches: the December 14, 2024 tournament final, a January 2025 "
                      "rematch, and a Philadelphia Street Fight on March 7, 2025. Green won all three."),
            dict(name="Giulia",
                 desc="They traded the Women's U.S. title: Green on November 7, 2025, Giulia back "
                      "on January 2, 2026."),
            dict(name="Liv Morgan",
                 desc="Won the 2020 qualifier that broke Green's wrist. Lost the tag titles to "
                      "Green in 2023 and the Crown Jewel title to her in 2026."),
            dict(name="Nia Jax",
                 desc="Beat Green in a tag match on August 28, 2026. Green kept the WWE Women's "
                      "title against her on September 11."),
            dict(name="Zelina Vega",
                 desc="Ended Green's first U.S. title reign on April 25, 2025 and beat her again "
                      "on May 24."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Reality TV first, then film, tabletop and games.",
        rows=[
            dict(when="2015", title="Tough Enough", kind="TV",
                 desc="Season 6 contestant."),
            dict(when="2016", title="Chokeslam!", kind="Film",
                 desc="As Angel. Later films: Parallel Minds (2020), Last Date (2022), A "
                      "Bluegrass Christmas (2024)."),
            dict(when="2023", title="American Nightmare: Becoming Cody Rhodes", kind="Film",
                 desc="Documentary appearance."),
            dict(when="2025", title="Dimension 20", kind="TV",
                 desc="Four episodes. Also Watch What Happens Live with Andy Cohen and WWE Unreal."),
            dict(when="2019&ndash;", title="WWE games", kind="Game",
                 desc="WWE SuperCard from 2019; WWE 2K24, 2K25 and 2K26."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The marks, with the counting rules that make them true.",
        stats=[
            ("1st", "Women's U.S. Champion"),
            ("5",   "Seconds, 2023 Rumble"),
            ("5",   "Promotions with a title"),
        ],
        rows=[
            dict(name="First WWE Women's United States Champion",
                 sub="December 14, 2024, over Michin at Saturday Night's Main Event. She was also "
                     "the first to hold it twice, from November 7, 2025."),
            dict(name="Shortest stay in a women's Royal Rumble",
                 sub="Five seconds, January 28, 2023, from entry No. 20. Rhea Ripley eliminated her. "
                     "Wikipedia records it as the women's Rumble record."),
            dict(name="A husband-and-wife first",
                 sub="With Matt Cardona, the first married couple to hold both the men's and "
                     "women's U.S. titles, per Wikipedia."),
            dict(name="WWE Women's Champion through the interim route",
                 sub="Interim champion on August 2, 2026, recognized as lineal on September 11. "
                     "She defended it inside a 30-day medical window while wearing a mask."),
            dict(name="Over 26 minutes in the 2025 Rumble",
                 sub="Entered No. 5 and eliminated Lash Legend and B-Fab. Two years after the "
                     "five-second exit."),
            dict(name="Champion in five promotions",
                 sub="WWE, TNA/Impact, AAA, QOC and PW2.0. She also won the 2021 NWA Women's "
                     "Invitational Cup, a tournament, not a title."),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Chelsea_Green"),
        dict(k="WWE.com", v="Superstar profile", href="https://www.wwe.com/superstars/chelsea-green"),
        dict(k="POST Wrestling", v="Crown Jewel 2026: Stratton cashes in on Green",
             href="https://www.postwrestling.com/2026/11/07/tiffany-stratton-turns-on-chelsea-green-at-crown-jewel-cashes-in-to-win-wwe-womens-championship/"),
        dict(k="WWE.com", v="SmackDown results, September 11, 2026",
             href="https://www.wwe.com/shows/smackdown/2026-09-11/results"),
        dict(k="WWE.com", v="SmackDown results, October 23, 2026",
             href="https://www.wwe.com/shows/smackdown/2026-10-23/results"),
        dict(k="Wrestling Inc", v="Green beats Nikki Bella, October 30, 2026",
             href="https://www.wrestlinginc.com/2303186/wwe-smackdown-chelsea-green-defeats-nikki-bella-womens-title/"),
        dict(k="Wrestling Inc", v="Inaugural Women's U.S. Champion at SNME",
             href="https://www.wrestlinginc.com/1738603/chelsea-green-becomes-inaugural-wwe-womens-united-states-champion-snme"),
        dict(k="Fightful", v="Green and Deville win the tag titles, July 17, 2023",
             href="https://www.fightful.com/wrestling/chelsea-green-sonya-deville-win-wwe-women-s-tag-team-championships-717-wwe-raw"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/chelsea-green.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Chelsea Green still WWE Women's Champion?",
            a="No. Tiffany Stratton cashed in Money in the Bank on her at Crown Jewel in Riyadh on "
              "<b>November 7, 2026</b>, minutes after Green beat Liv Morgan for the Women's Crown "
              "Jewel Championship. As of November 9, 2026 she is on SmackDown without the title.",
            q_ld="Is Chelsea Green still WWE Women's Champion?",
            a_ld="No. Chelsea Green lost the WWE Women's Championship to Tiffany Stratton's Money in "
                 "the Bank cash-in at Crown Jewel in Riyadh on November 7, 2026, after beating Liv "
                 "Morgan for the Women's Crown Jewel Championship that night."),
        dict(
            q="Who was the first WWE Women's United States Champion?",
            a="Chelsea Green. She beat Michin in the tournament final at Saturday Night's Main Event "
              "on <b>December 14, 2024</b>. She held it 132 days, lost it to Zelina Vega, and won "
              "it again from Giulia on November 7, 2025.",
            q_ld="Who was the first WWE Women's United States Champion?",
            a_ld="Chelsea Green became the first WWE Women's United States Champion by beating "
                 "Michin at Saturday Night's Main Event on December 14, 2024. She won the title a "
                 "second time from Giulia on November 7, 2025."),
        dict(
            q="How did Chelsea Green become WWE Women's Champion?",
            a="Rhea Ripley was injured, so WWE put an interim title in a five-way ladder match at "
              "SummerSlam on August 2, 2026. Green won it. On September 11, 2026 WWE recognized "
              "her as the full champion from August 2, and she beat Nia Jax that night.",
            q_ld="How did Chelsea Green become WWE Women's Champion?",
            a_ld="Chelsea Green won an interim WWE Women's Championship in a five-way ladder match "
                 "at SummerSlam on August 2, 2026 while Rhea Ripley was injured. WWE recognized her "
                 "as lineal champion from August 2 on September 11, 2026."),
        dict(
            q="Was Chelsea Green on Tough Enough?",
            a="Yes. She was a contestant on the 2015 season of Tough Enough under her real name and "
              "finished fourth among the women. She had already appeared on Raw in 2014 as Daniel "
              "Bryan's physical therapist.",
            q_ld="Was Chelsea Green on WWE Tough Enough?",
            a_ld="Yes. Chelsea Green competed on the 2015 season of WWE Tough Enough and finished "
                 "fourth among the female contestants."),
        dict(
            q="Is Chelsea Green Laurel Van Ness?",
            a="Yes. She wrestled as <b>Laurel Van Ness</b> in TNA and Impact from 2016 to 2018. "
              "The character was left at the altar by Braxton Sutter and won the Knockouts "
              "Championship over Rosemary at a November 8, 2017 taping.",
            q_ld="Is Chelsea Green the same wrestler as Laurel Van Ness?",
            a_ld="Yes. Chelsea Green wrestled as Laurel Van Ness in TNA/Impact Wrestling from 2016 "
                 "to 2018 and won the Impact Knockouts Championship in that role."),
        dict(
            q="Who did Chelsea Green win the tag titles with?",
            a="Sonya Deville and Piper Niven, in one reign. Green and Deville beat Liv Morgan and "
              "Raquel Rodriguez on July 17, 2023. Deville tore her ACL and Niven took her place on "
              "August 14. They lost to Kayden Carter and Katana Chance on December 19, 2023.",
            q_ld="Who did Chelsea Green win the WWE Women's Tag Team Championship with?",
            a_ld="Chelsea Green won the WWE Women's Tag Team Championship with Sonya Deville on July "
                 "17, 2023. After Deville's injury Piper Niven replaced her, and Green and Niven "
                 "held the titles until December 19, 2023."),
        dict(
            q="Why was Chelsea Green released by WWE?",
            a="WWE released her on April 15, 2021 after a run in NXT slowed by two broken wrists. "
              "She returned to Impact that July and came back to WWE at the 2023 Royal Rumble.",
            q_ld="When was Chelsea Green released by WWE?",
            a_ld="WWE released Chelsea Green on April 15, 2021. She returned to WWE at the Royal "
                 "Rumble on January 28, 2023."),
        dict(
            q="How long did Chelsea Green last in the 2023 Royal Rumble?",
            a="<b>Five seconds.</b> She entered at No. 20 on January 28, 2023 and Rhea Ripley "
              "eliminated her, which Wikipedia lists as a women's Rumble record.",
            q_ld="How long did Chelsea Green last in the 2023 Royal Rumble?",
            a_ld="Chelsea Green lasted five seconds in the January 28, 2023 Royal Rumble, entering at "
                 "No. 20 before Rhea Ripley eliminated her."),
        dict(
            q="Who is Chelsea Green married to?",
            a="Matt Cardona. They began dating in January 2017, announced their engagement on her "
              "birthday in 2019, and married in Las Vegas on December 31, 2021.",
            q_ld="Who is Chelsea Green married to?",
            a_ld="Chelsea Green is married to wrestler Matt Cardona. They married in Las Vegas on "
                 "December 31, 2021."),
        dict(
            q="Where is Chelsea Green from?",
            a="Victoria, British Columbia, Canada, where she was born on April 4, 1991. She spent "
              "about a year at primary school in Devon, England, and announced a U.S. green card "
              "in January 2024.",
            q_ld="Where is Chelsea Green from?",
            a_ld="Chelsea Green was born in Victoria, British Columbia, Canada on April 4, 1991."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Chelsea Anne Green", sub="married name Cardona"),
        dict(label="Born", value="April 4, 1991", sub="Victoria, British Columbia &middot; age 35"),
        dict(label="Billed from", value="Victoria, British Columbia", sub="WWE.com"),
        dict(label="Height", value="5&#8242;7&#8243;", sub="170 cm &middot; Wikipedia billing"),
        dict(label="Weight", value="125 lb", sub="57 kg &middot; Wikipedia billing"),
        dict(label="Trained by", value="Lance Storm", sub="and the WWE Performance Center"),
        dict(label="Spouse", value="Matt Cardona", sub="married December 31, 2021"),
        dict(label="Debut", value="May 31, 2014", sub="as Jaida, ECCW"),
        dict(label="Last result", value="November 7, 2026",
             sub="L to Tiffany Stratton's cash-in, WWE Women's title, Crown Jewel"),
        dict(label="Finisher", value="Unprettier", sub="WWE.com: Un-Pretty-Her"),
        dict(label="Also known as", value="Laurel Van Ness &middot; Jaida &middot; Reklusa &middot; Megan Miller"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1991-04-04",
    bornplace="Victoria, British Columbia, Canada",
    nationality="Canada",
    height_cm=170,
    weight_kg=57,
    ld=dict(
        alternateName=["Chelsea Anne Green", "Chelsea Cardona", "Laurel Van Ness", "Jaida",
                       "Reklusa", "Megan Miller", "Princesa Gate"],
        award=["WWE Women's Championship (1 reign, 2026)",
               "WWE Women's United States Championship (2 reigns; inaugural champion)",
               "WWE Women's Tag Team Championship (1 reign, with Sonya Deville and Piper Niven)",
               "Women's Crown Jewel Championship (2026)",
               "Impact Knockouts Championship (1 reign)",
               "Impact Knockouts World Tag Team Championship (1 reign, with Deonna Purrazzo)",
               "AAA World Mixed Tag Team Championship (1 reign, with Ethan Page)"],
        knowsAbout=["Professional wrestling", "WWE", "TNA Wrestling"],
        description="Chelsea Green is a Canadian professional wrestler signed to WWE. She was the "
                    "first WWE Women's United States Champion, held the WWE Women's Tag Team "
                    "Championship with Sonya Deville and Piper Niven, and was WWE Women's Champion "
                    "from August 2 to November 7, 2026. In TNA she wrestled as Laurel Van Ness "
                    "and held the Knockouts Championship.",
        sameAs=["https://en.wikipedia.org/wiki/Chelsea_Green",
                "https://www.wwe.com/superstars/chelsea-green"],
    ),
)
