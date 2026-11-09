# -*- coding: utf-8 -*-
"""Masato Tanaka - dossier data.

Compiled November 9, 2026, from data/masato-tanaka.md (every fact there carries a
URL). New page; there was no old Wrestle Lore page to harvest. He is active: he
lost the ZERO1 World Heavyweight Championship to Junya Matsunaga on April 3,
2026, then had surgery on both elbows in September 2026. ZERO1 planned a return
for October 17, 2026; no report confirming the return was found, so the page
says "planned."

Deliberate omissions:
  * No Signature section. No verified star rating for any Tanaka match.
  * No walk-out band. His entrance theme was not verified.
  * No social links. No official account was verified.
  * No career win-loss total. Cagematch is JS-gated; record.total is the row count.
  * Undated bouts (his July 23, 1993 debut against Ricky Fuji, whose result is
    not in the source, and the September 1997 FMW Double Championship win over
    Mike Awesome, month only) are in the prose, not the record table.
  * Four ZERO1 title wins name the previous champion only through the title
    lineage (flagged in the .md); their rows say "from the reigning champion."
  * The 2026 WrestleCon match with Mark Davis is headline-only and left off.
"""

ROWS = [
    # ---- ECW
    dict(result="W", date="1998-03-01", promo="ECW", landmark=True,
         event="Living Dangerously 1998", opponent="Doug Furnas",
         stip="ECW debut", title=""),
    dict(result="W", date="1998-08-02", promo="ECW", landmark=True,
         event="Heat Wave 1998, Dayton", opponent="Mike Awesome",
         stip="Singles, 11:49", title=""),
    dict(result="W", date="1998-11-01", promo="ECW", type="tag", landmark=True,
         event="November to Remember 1998", opponent="The Dudley Boyz",
         stip="Tag, with Balls Mahoney; title change", title="ECW World Tag Team Championship"),
    dict(result="L", date="1998-11-06", promo="ECW", type="tag",
         event="ECW event", opponent="The Dudley Boyz",
         stip="The Dudleys regain the titles five days later", title="ECW World Tag Team Championship"),
    dict(result="L", date="1999-09-19", promo="ECW", type="tag",
         event="Anarchy Rulz 1999", opponent="Mike Awesome & Taz",
         stip="Three-way dance; Awesome wins the title from Taz", title="ECW World Heavyweight Championship"),
    dict(result="L", date="1999-11-07", promo="ECW",
         event="November to Remember 1999", opponent="Mike Awesome",
         stip="Title match", title="ECW World Heavyweight Championship"),
    dict(result="W", date="1999-12-17", promo="ECW", landmark=True,
         event="ECW on TNN taping, Nashville", opponent="Mike Awesome",
         stip="Title change; aired December 24", title="ECW World Heavyweight Championship"),
    dict(result="L", date="1999-12-23", promo="ECW", landmark=True,
         event="ECW on TNN taping, White Plains", opponent="Mike Awesome",
         stip="Awesome regains the title after six days", title="ECW World Heavyweight Championship"),
    dict(result="W", date="2000-02-26", promo="ECW", type="tag",
         event="Hardcore TV taping, Cincinnati", opponent="Lance Storm & Justin Credible",
         stip="Tag, with Tommy Dreamer; beats the Impact Players", title="ECW World Tag Team Championship"),
    dict(result="L", date="2000-03-04", promo="ECW", type="tag",
         event="ECW Arena, Philadelphia", opponent="Mike Awesome & Raven",
         stip="Tag, with Tommy Dreamer; titles lost after seven days", title="ECW World Tag Team Championship"),
    dict(result="L", date="2000-03-12", promo="ECW", type="tag",
         event="Living Dangerously 2000", opponent="Lance Storm & Justin Credible; Mike Awesome & Raven",
         stip="Three-way dance, with Tommy Dreamer; the Impact Players win", title="ECW World Tag Team Championship"),
    # ---- ROH
    dict(result="W", date="2002-11-09", promo="ROH", type="tag",
         event="ROH debut", opponent="Steve Corino & Low Ki",
         stip="Tag, with Shinjiro Otani", title=""),
    # ---- WWE
    dict(result="L", date="2005-06-12", promo="WWE", landmark=True,
         event="ECW One Night Stand 2005", opponent="Mike Awesome",
         stip="Awesome Bomb through a table, then the Awesome Splash", title=""),
    dict(result="L", date="2006-06-11", promo="WWE",
         event="ECW One Night Stand 2006", opponent="Balls Mahoney",
         stip="Extreme Rules match", title=""),
    # ---- ZERO1 / NOAH / indies
    dict(result="W", date="2007-10-26", promo="IND", landmark=True,
         event="ZERO1 Innovation, Tokyo", opponent="Takao Omori",
         stip="Wins the AWA title that ZERO1 renamed its World title; 353 days",
         title="ZERO1 World Heavyweight title"),
    dict(result="L", date="2008-10-13", promo="NJPW",
         event="NJPW Destruction '08", opponent="Yuji Nagata",
         stip="First reign ends", title="ZERO1 World Heavyweight title"),
    dict(result="W", date="2009-07-01", promo="IND",
         event="ZERO1 Wrestler's 4, Tokyo", opponent="Ryouji Sai",
         stip="Second reign, from the reigning champion", title="ZERO1 World Heavyweight title"),
    dict(result="L", date="2009-10-24", promo="IND",
         event="ZERO1 Wrestler's 6, Tokyo", opponent="Toshiaki Kawada",
         stip="Second reign ends after 115 days", title="ZERO1 World Heavyweight title"),
    dict(result="W", date="2017-03-26", promo="IND",
         event="ZERO1 14th Yamato Shinshu Chikara Matsuri", opponent="Kohei Sato",
         stip="Third reign, from the reigning champion; 281 days", title="ZERO1 World Heavyweight title"),
    dict(result="L", date="2018-01-01", promo="IND",
         event="ZERO1 Kinga Shinnen, Tokyo", opponent="Yusaku Obata",
         stip="Third reign ends", title="ZERO1 World Heavyweight title"),
    dict(result="W", date="2018-06-03", promo="IND",
         event="ZERO1, Sapporo", opponent="Yusaku Obata",
         stip="Fourth reign, from the reigning champion", title="ZERO1 World Heavyweight title"),
    dict(result="L", date="2018-11-24", promo="IND",
         event="ZERO1 Dream Series, Tokyo", opponent="Daisuke Sekimoto",
         stip="Fourth reign ends after 174 days", title="ZERO1 World Heavyweight title"),
    dict(result="W", date="2021-01-01", promo="IND",
         event="ZERO1 Happy New Year 2021", opponent="Hayato Tamura",
         stip="Fifth reign, from the reigning champion", title="ZERO1 World Heavyweight title"),
    dict(result="L", date="2021-08-15", promo="IND",
         event="NOAH Kawasaki GO!", opponent="Takashi Sugiura",
         stip="Winner takes all, with Sugiura's GHC National title", title="ZERO1 World Heavyweight title"),
    dict(result="W", date="2022-06-04", promo="IND",
         event="ZERO1 Shinjiro Otani benefit show", opponent="Takashi Sugiura",
         stip="Sixth reign, from the reigning champion; 356 days", title="ZERO1 World Heavyweight title"),
    dict(result="L", date="2023-05-26", promo="IND",
         event="ZERO1 Fibromyalgia Charity Show", opponent="Chris Vice",
         stip="Sixth reign ends", title="ZERO1 World Heavyweight title"),
    dict(result="W", date="2025-11-10", promo="IND", landmark=True,
         event="ZERO1 First Advance To The Holy Land", opponent="Atsushi Kotoge",
         stip="Seventh reign, for the vacant title", title="ZERO1 World Heavyweight title"),
    dict(result="L", date="2026-04-03", promo="IND", landmark=True,
         event="ZERO1 25th Anniversary, Tokyo", opponent="Junya Matsunaga",
         stip="Seventh reign ends after 144 days", title="ZERO1 World Heavyweight title"),
    # ---- NJPW
    dict(result="W", date="2011-10-10", promo="NJPW", landmark=True,
         event="Destruction '11", opponent="MVP",
         stip="Title change; second champion in the title's history", title="IWGP Intercontinental Championship"),
    dict(result="W", date="2011-11-12", promo="NJPW",
         event="Power Struggle 2011", opponent="Hirooki Goto",
         stip="First defense", title="IWGP Intercontinental Championship"),
    dict(result="L", date="2012-01-04", promo="NJPW", type="tag",
         event="Wrestle Kingdom VI", opponent="MVP & Shelton Benjamin",
         stip="Tag, with Yujiro Takahashi", title=""),
    dict(result="L", date="2012-02-12", promo="NJPW",
         event="The New Beginning 2012", opponent="Hirooki Goto",
         stip="Title change", title="IWGP Intercontinental Championship"),
    dict(result="W", date="2012-11-19", promo="NJPW", landmark=True,
         event="NEVER title tournament final", opponent="Karl Anderson",
         stip="Becomes the first NEVER Openweight Champion", title="NEVER Openweight Championship"),
    dict(result="W", date="2013-01-04", promo="NJPW",
         event="Wrestle Kingdom 7", opponent="Shelton Benjamin",
         stip="Title defense", title="NEVER Openweight Championship"),
    dict(result="W", date="2013-02-03", promo="NJPW",
         event="NJPW event", opponent="Tomohiro Ishii",
         stip="Title defense", title="NEVER Openweight Championship"),
    dict(result="W", date="2013-05-03", promo="NJPW",
         event="Wrestling Dontaku 2013", opponent="Tomoaki Honma",
         stip="Title defense", title="NEVER Openweight Championship"),
    dict(result="W", date="2013-07-20", promo="NJPW",
         event="NJPW event", opponent="Tetsuya Naito",
         stip="Title defense", title="NEVER Openweight Championship"),
    dict(result="L", date="2013-09-29", promo="NJPW", landmark=True,
         event="Destruction 2013", opponent="Tetsuya Naito",
         stip="Rematch; ends a 314-day reign", title="NEVER Openweight Championship"),
    # ---- NOAH tag
    dict(result="W", date="2014-05-31", promo="IND", type="tag", landmark=True,
         event="Pro Wrestling NOAH", opponent="Maybach Taniguchi & Takeshi Morishima",
         stip="Tag, with Takashi Sugiura as Dangan Yankies", title="GHC Tag Team Championship"),
    dict(result="L", date="2015-01-10", promo="IND", type="tag",
         event="Pro Wrestling NOAH", opponent="TMDK",
         stip="Tag, with Takashi Sugiura", title="GHC Tag Team Championship"),
    # ---- US indies
    dict(result="W", date="2014-04-04", promo="IND",
         event="WrestleCon", opponent="Kevin Steen",
         stip="Singles", title=""),
    dict(result="L", date="2024-10-13", promo="IND",
         event="Deadlock Pro-Wrestling", opponent="Adam Priest",
         stip="Title match", title="DPW National Championship"),
    dict(result="L", date="2024-10-18", promo="IND",
         event="House of Glory", opponent="Mike Santana",
         stip="Title match, about 15 minutes", title="HOG World Championship"),
]

DATA = dict(
    slug="masato-tanaka",
    name="Masato Tanaka",
    realname="Masato Tanaka",
    epithet="Dangan",
    hook="Record, Titles & the Awesome Wars",
    art="masato-tanaka",

    meta_desc=("Masato Tanaka: FMW deathmatch veteran, Mike Awesome's great rival, ECW World "
               "Heavyweight Champion for six days in December 1999, two-time ECW tag champion, "
               "first NEVER Openweight Champion, seven-time ZERO1 World champion. Full sourced "
               "record and career."),
    og_desc=("The Mike Awesome series from FMW to One Night Stand, the six-day ECW title, the "
             "first NEVER Openweight reign, seven ZERO1 World titles and 33 years in the ring, all "
             "sourced."),
    tw_desc="Masato Tanaka: ECW World Champion for six days, first NEVER Openweight Champion, and still wrestling 33 years in.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1993",
    height_imp="5&#8242;11&#8243;",
    weight_lb="209",
    vitals_tagline="Dangan",
    support_note="Official &middot; Watch",
    sp_items=[
        dict(ic="WP", title="Career reference", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Masato_Tanaka"),
        dict(ic="WWE", title="One Night Stand 2005", sub="WWE all-time results", tag="Visit",
             href="https://www.wwe.com/shows/onenightstand/history/alltimeresults"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="ECW World Champion 1999 &middot; first NEVER Openweight Champion &middot; seven-time ZERO1 World Champion",
    hero_tag="Wakayama, Japan &middot; billed from Tokyo &middot; <em>FMW &middot; ECW &middot; ZERO1 "
             "&middot; NJPW &middot; NOAH &middot; 1993&ndash;present</em>",
    now_label="NOW",
    now_bold="Active, ZERO1, recovering from elbow surgery",
    now_tail=(" &middot; lost the ZERO1 World title to Junya Matsunaga on April 3, 2026; had surgery on "
              "both elbows in September 2026, with a return planned for October 17 that no report "
              "had confirmed as of November 9"),
    hstats=[
        dict(value="7",   x=True,  label="ZERO1 World Reigns"),
        dict(value="6",   x=False, label="Day ECW World Reign"),
        dict(value="314", x=False, label="Day NEVER Reign"),
        dict(value="33",  x=False, label="Years in the Ring"),
    ],
    ghost_link="From FMW's barbed wire to the first NEVER belt",
    vlabel="Est. 1993 &middot; Wakayama, Japan",
    mono="MT",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Masato Tanaka</b> is the Japanese wrestler American fans know from one long fight. "
        "For about ten years, in FMW and then in ECW, he and Mike Awesome threw each other "
        "through tables and off apron edges in a series that ran across two continents. "
        "Tanaka beat Awesome at Heat Wave on August 2, 1998, lost to him in a three-way at "
        "Anarchy Rulz in September 1999 and again at November to Remember, then took the ECW "
        "World Heavyweight Championship from him at a TV taping in Nashville on December 17, "
        "1999. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">6</span>'
        '<span class="pull-cap">days as ECW World Heavyweight Champion, December 17&ndash;23, 1999</span></span>'
        "Awesome took it back six days later in White Plains. Wikipedia counts Tanaka as the "
        "first ECW World Champion born outside the United States. Their last meeting came on "
        "June 12, 2005, at WWE's ECW One Night Stand, where Awesome won with the Awesome Bomb "
        "through a table.",

        "He started in FMW, trained by Atsushi Onita, and debuted against Ricky Fuji on July "
        "23, 1993. FMW's explosion and barbed wire matches left him heavily scarred. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">ECW World Tag Team Championship reigns, with Balls Mahoney (1998) and Tommy Dreamer (2000)</span></span>'
        "ECW used him in tag teams as well. He and Balls Mahoney took the ECW World Tag Team "
        "Championship from The Dudley Boyz at November to Remember 1998 and lost it five days "
        "later. In February 2000 he and Tommy Dreamer beat the Impact Players for the same "
        "belts and held them seven days. He left ECW in mid-2000 and FMW in February 2001.",

        "One fact about the ECW title gets blurred. It is often remembered as a week-long reign "
        "because of how it aired. Tanaka won on December 17, 1999 and the match aired on TNN on "
        "December 24; he lost on December 23 and that match aired on New Year's Eve. The reign "
        "itself lasted six days, and both changes happened at television tapings, not on "
        "pay-per-view.",

        "In Japan the second half of his career was bigger than the first. In ZERO1 he won the "
        "Fire Festival four times and took the AWA World Heavyweight title from Takao Omori on "
        "October 26, 2007, a belt ZERO1 adopted as its own world title that "
        "December. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">7&times;</span>'
        '<span class="pull-cap">ZERO1 world title reigns, 2007&ndash;2026</span></span>'
        "He held that title seven times between 2007 and 2026. New Japan brought him in as an "
        "outsider in 2009, the year of his only G1 Climax, where he scored 7 points and missed "
        "the final on a tie. He became the second IWGP Intercontinental Champion by beating "
        "MVP on October 10, 2011, and on November 19, 2012 he beat Karl Anderson to become the "
        "first NEVER Openweight Champion. He kept that belt 314 days, until Tetsuya Naito beat "
        "him at Destruction on September 29, 2013.",

        "With Takashi Sugiura as Dangan Yankies he won two Global Tag Leagues for Pro Wrestling "
        "NOAH and the GHC Tag Team Championship on May 31, 2014. In the 2010s and 2020s he "
        "worked US dates for ROH, GCW, Deadlock Pro-Wrestling and House of Glory. His seventh "
        "ZERO1 World title reign began with a win over Atsushi Kotoge on November 10, 2025 and "
        "ended against Junya Matsunaga at the promotion's 25th anniversary show on April 3, "
        "2026. In August 2026 ZERO1 announced surgery on both of his elbows for cubital tunnel "
        "syndrome and planned his return for October 17. No report had confirmed that return as "
        "of November 9, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["ECW", "ROH", "WWE", "IND", "NJPW"],
        promo_labels={"ECW": "ECW", "ROH": "ROH", "WWE": "WWE",
                      "IND": "ZERO1, NOAH &amp; indies", "NJPW": "New Japan"},
        stats=[
            ("1&times;", "ECW World title"),
            ("2&times;", "ECW Tag titles"),
            ("7&times;", "ZERO1 World titles"),
            ("1st",      "NEVER champion"),
            ("4&times;", "Fire Festival wins"),
            ("1993",     "Debut"),
        ],
        lead=("Forty-three documented bouts and title changes from 1998 to 2026, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. His 1993 debut and his FMW title wins are in the prose because their "
              "results or exact dates were not confirmed. Filter by promotion or match type, tap a "
              "column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "ECW World"),
            ("7&times;", "ZERO1 World"),
            ("1&times;", "NEVER Openweight"),
            ("1&times;", "IWGP Intercontinental"),
        ],
        lead=("A world champion in ECW for six days and in ZERO1 seven times, and the first man to "
              "hold New Japan's NEVER Openweight belt."),
        rows=[
            dict(ic="E", name="ECW World Heavyweight Championship", count="1",
                 sub="Won December 17, 1999 from Mike Awesome at an ECW on TNN taping in Nashville; "
                     "lost back to Awesome December 23, 1999 in White Plains &middot; <b>6 days</b>"),
            dict(ic="ET", name="ECW World Tag Team Championship", count="2",
                 sub="With Balls Mahoney, November 1, 1998, November to Remember, from The Dudley "
                     "Boyz, who regained it five days later &middot; with Tommy Dreamer, February 26, "
                     "2000, Cincinnati, from the Impact Players; lost March 4, 2000 to Mike Awesome "
                     "and Raven"),
            dict(ic="Z1", name="ZERO1 World Heavyweight Championship", count="7",
                 sub="October 26, 2007, from Takao Omori, as the AWA title ZERO1 renamed that "
                     "December, 353 days &middot; July 1, 2009, 115 days &middot; March 26, 2017, 281 "
                     "days &middot; June 3, 2018, 174 days &middot; January 1, 2021, 226 days "
                     "&middot; June 4, 2022, 356 days &middot; November 10, 2025, vacant title, over "
                     "Atsushi Kotoge, 144 days, lost to Junya Matsunaga April 3, 2026"),
            dict(ic="NV", name="NEVER Openweight Championship", count="1",
                 sub="Inaugural champion &middot; beat Karl Anderson in the tournament final, November "
                     "19, 2012 &middot; beat Shelton Benjamin, Tomohiro Ishii, Tomoaki Honma and "
                     "Tetsuya Naito &middot; lost to Naito September 29, 2013 &middot; <b>314 days</b>"),
            dict(ic="IC", name="IWGP Intercontinental Championship", count="1",
                 sub="Second champion &middot; beat MVP October 10, 2011, Destruction &middot; lost to "
                     "Hirooki Goto February 12, 2012, The New Beginning"),
            dict(ic="GT", name="GHC Tag Team Championship", count="1",
                 sub="With Takashi Sugiura &middot; May 31, 2014, from Maybach Taniguchi and Takeshi "
                     "Morishima &middot; lost January 10, 2015 to TMDK"),
            dict(ic="NT", name="NWA Intercontinental Tag Team Championship", count="3",
                 sub="Twice with Shinjiro Otani as Emblem &middot; May 6, 2014 with Takashi Sugiura"),
            dict(ic="FF", name="Fire Festival", count="4",
                 sub="ZERO1&rsquo;s singles tournament &middot; 2006, 2008, 2012, 2017"),
            dict(ic="FR", name="Furinkazan tag tournament", count="3",
                 sub="2011 with Fujita Hayato &middot; 2014 with Takashi Sugiura &middot; 2023 with "
                     "Yoshikazu Yokoyama"),
            dict(ic="GL", name="Global Tag League (NOAH)", count="2",
                 sub="With Takashi Sugiura &middot; 2014 and 2015"),
            dict(ic="F", name="FMW singles titles", count="4",
                 sub="Brass Knuckles Heavyweight &times;1, Independent Heavyweight &times;2, WEW "
                     "Heavyweight &times;1 &middot; the September 1997 Double Championship win over "
                     "Mike Awesome is reported by month only"),
            dict(ic="FT", name="FMW tag and trios titles", count="8",
                 sub="Brass Knuckles Tag &times;2 (with Hayabusa, with Tetsuhiro Kuroda), World "
                     "Street Fight 6-Man &times;4, WEW World Tag &times;1 (with Gedo), WEW 6-Man "
                     "&times;1 (with Gedo and Jado)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Most of his best work came with a partner beside him.",
        cards=[
            dict(era="FMW &middot; ZERO-ONE &middot; early 2000s",
                 name="Complete Players",
                 members="Masato Tanaka, Gedo, Jado, Kaori Nakayama",
                 desc="The group he formed on the way out of FMW. He joined ZERO-ONE after an "
                      "anniversary match against Shinya Hashimoto."),
            dict(era="ZERO-ONE &middot; from 2002",
                 name="Emblem",
                 members="Masato Tanaka, Shinjiro Otani",
                 desc="Formed in January 2002. They won ZERO-ONE's Intercontinental Tag Team "
                      "Championship twice and made their Ring of Honor debut on November 9, 2002 "
                      "with a win over Steve Corino and Low Ki."),
            dict(era="ZERO-ONE &middot; 2004",
                 name="Apache Army",
                 members="Masato Tanaka and the Apache Army",
                 desc="He turned heel and joined the group in February 2004."),
            dict(era="ZERO1 &middot; from 2007",
                 name="Sword Army",
                 members="Led by Masato Tanaka",
                 desc="The stable he led from late 2007, the period of his first World "
                      "Heavyweight reign."),
            dict(era="NJPW &middot; 2009",
                 name="The outsiders",
                 members="Masato Tanaka, Jado, Gedo",
                 desc="His New Japan return in 2009 as an invader, the year he entered the G1 "
                      "Climax."),
            dict(era="ZERO1 &middot; NOAH &middot; 2014&ndash;2015",
                 name="Dangan Yankies",
                 members="Masato Tanaka, Takashi Sugiura",
                 desc="Won the 2014 Furinkazan, the 2014 and 2015 Global Tag Leagues, ZERO1's "
                      "Intercontinental Tag Team Championship on May 6, 2014 and the GHC Tag Team "
                      "Championship on May 31, 2014."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="The same man under three names, and a style that changed in the middle.",
        cards=[
            dict(mono="FM", era="FMW &middot; 1993&ndash;1997", name="The FMW deathmatch kid",
                 desc="Onita's trainee, Young Spirit Tournament winner in 1995, and a regular in "
                      "explosion and barbed wire matches against Mr. Pogo, Mr. Gannosuke, Terry "
                      "Funk and Mike Awesome."),
            dict(mono="EC", era="ECW &middot; 1998&ndash;2000", name="The ECW import",
                 desc="Mike Awesome's opponent, "
                      "a world champion for six days, and a tag champion twice."),
            dict(mono="Z1", era="ZERO1 &middot; 2001&ndash;present", name="The ZERO1 ace",
                 desc="Seven World Heavyweight reigns and four Fire Festivals. He rebuilt his body "
                      "after a shoulder injury and his matches came to center on the Sliding D."),
            dict(mono="NJ", era="NJPW &middot; 2009&ndash;2013", name="The New Japan outsider",
                 desc="G1 Climax entrant in 2009, then IWGP Intercontinental Champion and the first "
                      "NEVER Openweight Champion."),
            dict(mono="SW", era="MAKAI &middot; 2017", name="SWORD",
                 desc="The name he used in June 2017 for MAKAI's iZANAGI theatrical series."),
            dict(mono="US", era="US independents &middot; 2014&ndash;2024", name="The traveling veteran",
                 desc="WrestleCon, GCW, Deadlock Pro-Wrestling, Wrestling Revolver and House of "
                      "Glory, with title shots into his fifties."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Saga City in 1993 to a seventh world title in 2025.",
        rows=[
            dict(year="1993", title="FMW debut",
                 desc="Trained by Atsushi Onita, he debuts against Ricky Fuji in Saga City on July 23."),
            dict(year="1995", title="Young Spirit Tournament",
                 desc="Wins FMW's young wrestlers' tournament. The Mike Awesome series begins with a "
                      "tag match at FMW's anniversary show."),
            dict(year="1997", title="Double champion, then out",
                 desc="Takes FMW's Double Championship from Awesome in September and leaves for ECW "
                      "in December."),
            dict(year="1998", title="ECW arrives",
                 desc="Beats Doug Furnas in his debut on March 1, beats Awesome at Heat Wave on "
                      "August 2, and wins the tag titles with Balls Mahoney on November 1."),
            dict(year="1999", title="Six days as ECW World Champion",
                 desc="Loses to Awesome at Anarchy Rulz and November to Remember, then beats him for "
                      "the title on December 17 and loses it back on December 23."),
            dict(year="2000", title="Tag champion with Dreamer",
                 desc="Wins the tag titles with Tommy Dreamer on February 26 and loses them on March "
                      "4. Leaves ECW in mid-2000."),
            dict(year="2001", title="Out of FMW, into ZERO-ONE",
                 desc="Leaves FMW in February, reportedly over Kodo Fuyuki's booking role."),
            dict(year="2002", title="Emblem and ROH",
                 desc="Teams with Shinjiro Otani as Emblem and debuts for Ring of Honor on November 9."),
            dict(year="2005", title="ECW One Night Stand",
                 desc="Loses to Mike Awesome at the Hammerstein Ballroom on June 12, their last match "
                      "together."),
            dict(year="2006", title="First Fire Festival",
                 desc="Wins ZERO1's Fire Festival and loses to Balls Mahoney at One Night Stand 2006."),
            dict(year="2007", title="First world title in ZERO1",
                 desc="Beats Takao Omori for the AWA title on October 26; ZERO1 adopts it as its world "
                      "title in December. Named ZERO1 MVP."),
            dict(year="2009", title="G1 Climax",
                 desc="Enters New Japan as an outsider with Jado and Gedo, scores 7 points in the G1, "
                      "and wins his second ZERO1 World title on July 1."),
            dict(year="2011", title="IWGP Intercontinental Champion",
                 desc="Beats MVP on October 10 and retains against Hirooki Goto and MVP."),
            dict(year="2012", title="First NEVER champion",
                 desc="Loses the Intercontinental title to Goto on February 12, wins a third Fire "
                      "Festival, and beats Karl Anderson for the new NEVER title on November 19."),
            dict(year="2013", title="Naito ends the reign",
                 desc="Defends against Shelton Benjamin, Tomohiro Ishii, Tomoaki Honma and Tetsuya "
                      "Naito, then loses to Naito on September 29 after 314 days."),
            dict(year="2014", title="Dangan Yankies",
                 desc="Wins the Global Tag League on April 27 and the GHC Tag Team Championship on "
                      "May 31 with Takashi Sugiura."),
            dict(year="2017", title="SWORD, and a fourth Fire Festival",
                 desc="Third ZERO1 World title on March 26; plays SWORD for MAKAI in June; beats "
                      "Yusaku Obata in the Fire Festival final."),
            dict(year="2021", title="Fifth reign",
                 desc="Wins the title on January 1 and loses it to Takashi Sugiura in a winner-takes-"
                      "all match at NOAH's Kawasaki show on August 15."),
            dict(year="2022", title="Sixth reign and NOAH",
                 desc="Beats Sugiura on June 4, challenges Kazuyuki Fujita for the GHC Heavyweight "
                      "title, and pins champion Kenoh in the N1."),
            dict(year="2024", title="US title shots",
                 desc="Loses to Adam Priest for the DPW National title on October 13 and to Mike "
                      "Santana for the HOG World title on October 18."),
            dict(year="2025", title="Seventh reign",
                 desc="Beats Atsushi Kotoge for the vacant ZERO1 World title on November 10."),
            dict(year="2026", title="Title loss and surgery",
                 desc="Loses to Junya Matsunaga at the ZERO1 25th anniversary show on April 3. Has "
                      "surgery on both elbows in September, with a return planned for October 17."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he kept running into.",
        cards=[
            dict(name="Mike Awesome",
                 desc="About ten years across FMW and ECW. Tanaka took the FMW Double Championship "
                      "from him in 1997, beat him at Heat Wave 1998, lost to him twice in late 1999, "
                      "held the ECW World title for six days in between, and lost to him at One Night "
                      "Stand 2005."),
            dict(name="Tetsuya Naito",
                 desc="Tanaka beat him in a NEVER Openweight defense on July 20, 2013. Naito won "
                      "the rematch at Destruction on September 29 and ended the 314-day reign."),
            dict(name="Hirooki Goto",
                 desc="Tanaka retained the IWGP Intercontinental title against him at Power "
                      "Struggle 2011. Goto took it at The New Beginning on February 12, 2012."),
            dict(name="Takashi Sugiura",
                 desc="Partner first, as Dangan Yankies with two Global Tag Leagues and the GHC Tag "
                      "titles. Then rival: Sugiura took the ZERO1 World title from him in 2021, and "
                      "Tanaka took it back on June 4, 2022."),
            dict(name="The Dudley Boyz",
                 desc="Tanaka and Balls Mahoney took the ECW World Tag Team Championship from them "
                      "at November to Remember 1998. The Dudleys had it back five days later."),
            dict(name="Balls Mahoney",
                 desc="His 1998 tag partner and his opponent at One Night Stand 2006, where Mahoney "
                      "beat him in an Extreme Rules match."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="TV, PPV &amp; Stage",
        lead="Where American audiences saw him, and the one time he played a part.",
        rows=[
            dict(when="1999", title="ECW on TNN", kind="TV",
                 desc="His ECW World title win aired on December 24, 1999 and the loss on New "
                      "Year's Eve."),
            dict(when="2005", title="ECW One Night Stand", kind="PPV",
                 desc="WWE's ECW reunion at the Hammerstein Ballroom, June 12, 2005. He lost to Mike "
                      "Awesome."),
            dict(when="2006", title="ECW One Night Stand 2006", kind="PPV",
                 desc="June 11, 2006. He lost to Balls Mahoney in an Extreme Rules match."),
            dict(when="2017", title="MAKAI: iZANAGI", kind="Stage",
                 desc="He took the name SWORD for MAKAI's iZANAGI series in June 2017."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("1st", "NEVER Openweight Champion"),
            ("7",   "ZERO1 World reigns"),
            ("4",   "Fire Festival wins"),
        ],
        rows=[
            dict(name="First NEVER Openweight Champion",
                 sub="Beat Karl Anderson in the tournament final on November 19, 2012, then held the "
                     "title 314 days."),
            dict(name="First ECW World Champion born outside the United States",
                 sub="December 17, 1999, per Wikipedia. The reign lasted six days."),
            dict(name="Second IWGP Intercontinental Champion",
                 sub="Beat MVP, the first champion, on October 10, 2011."),
            dict(name="First ZERO1 World Heavyweight Champion",
                 sub="ZERO1 recognized his AWA title reign as the first under its own name in "
                     "December 2007."),
            dict(name="Seven ZERO1 World Heavyweight reigns",
                 sub="2007, 2009, 2017, 2018, 2021, 2022 and 2025."),
            dict(name="Four Fire Festival wins",
                 sub="2006, 2008, 2012 and 2017."),
            dict(name="Three Furinkazan and two Global Tag League wins",
                 sub="With Fujita Hayato, Takashi Sugiura and Yoshikazu Yokoyama in the Furinkazan; "
                     "with Sugiura in NOAH's league in 2014 and 2015."),
            dict(name="Two ECW tag title reigns with two partners",
                 sub="Balls Mahoney in 1998 and Tommy Dreamer in 2000."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Wikipedia does "
                  "not say whether seven reigns is the ZERO1 record, so the page does not claim it."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Masato_Tanaka"),
        dict(k="Wikipedia", v="ZERO1 World Heavyweight Championship history",
             href="https://en.wikipedia.org/wiki/World_Heavyweight_Championship_(Zero1)"),
        dict(k="Wikipedia", v="ECW World Tag Team Champions",
             href="https://en.wikipedia.org/wiki/List_of_ECW_World_Tag_Team_Champions"),
        dict(k="Wikipedia", v="NEVER Openweight Championship",
             href="https://en.wikipedia.org/wiki/NEVER_Openweight_Championship"),
        dict(k="WWE.com", v="One Night Stand all-time results",
             href="https://www.wwe.com/shows/onenightstand/history/alltimeresults"),
        dict(k="Fightful", v="Elbow surgery announcement, August 17, 2026",
             href="https://www.fightful.com/wrestling-news/masato-tanaka-undergoing-nerve-decompression-surgery/"),
        dict(k="eWrestlingNews", v="The Mike Awesome vs. Masato Tanaka rivalry",
             href="https://www.ewrestlingnews.com/editorial/wrestling-feuds-the-mike-awesome-vs-masato-tanaka-rivalry"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/masato-tanaka.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Was Masato Tanaka ECW World Heavyweight Champion?",
            a="Yes, for six days. He beat Mike Awesome at an ECW on TNN taping in Nashville on "
              "December 17, 1999, and Awesome won the title back at a taping in White Plains on "
              "December 23, 1999.",
            q_ld="Was Masato Tanaka ECW World Heavyweight Champion?",
            a_ld="Yes. Masato Tanaka won the ECW World Heavyweight Championship from Mike Awesome on "
                 "December 17, 1999 at a TV taping in Nashville, Tennessee, and lost it back to "
                 "Awesome on December 23, 1999 in White Plains, New York, a reign of six days."),
        dict(
            q="Why do some fans remember his ECW title reign as a week?",
            a="Because of the air dates. The win aired on TNN on December 24, 1999 and the loss on "
              "New Year's Eve. The reign itself ran from December 17 to December 23.",
            q_ld="How long was Masato Tanaka's ECW World title reign?",
            a_ld="Masato Tanaka's ECW World Heavyweight Championship reign lasted six days, from "
                 "December 17 to December 23, 1999. The matches aired a week apart on TNN, on "
                 "December 24 and December 31, 1999."),
        dict(
            q="Did Masato Tanaka hold the ECW tag titles with Balls Mahoney?",
            a="Yes. Tanaka and Balls Mahoney beat The Dudley Boyz for the ECW World Tag Team "
              "Championship at November to Remember on November 1, 1998, and the Dudleys took it "
              "back five days later. He won the belts again with Tommy Dreamer on February 26, 2000.",
            q_ld="Did Masato Tanaka win the ECW World Tag Team Championship with Balls Mahoney?",
            a_ld="Yes. Masato Tanaka and Balls Mahoney won the ECW World Tag Team Championship from "
                 "The Dudley Boyz at November to Remember on November 1, 1998, and lost it back to "
                 "them five days later. Tanaka won it a second time with Tommy Dreamer on February "
                 "26, 2000."),
        dict(
            q="Was Masato Tanaka the first NEVER Openweight Champion?",
            a="Yes. He beat Karl Anderson in the tournament final on November 19, 2012. He defended "
              "the title four times and lost it to Tetsuya Naito at Destruction on September 29, "
              "2013, after 314 days.",
            q_ld="Who was the first NEVER Openweight Champion?",
            a_ld="Masato Tanaka was the first NEVER Openweight Champion in New Japan Pro-Wrestling. "
                 "He beat Karl Anderson in the tournament final on November 19, 2012 and held the "
                 "title for 314 days, until Tetsuya Naito beat him on September 29, 2013."),
        dict(
            q="How many times has Masato Tanaka been ZERO1 World Heavyweight Champion?",
            a="Seven, from October 26, 2007 to April 3, 2026. His first reign began as the AWA World "
              "Heavyweight title, which ZERO1 renamed in December 2007. His seventh ended against "
              "Junya Matsunaga at the ZERO1 25th anniversary show.",
            q_ld="How many times has Masato Tanaka held the ZERO1 World Heavyweight Championship?",
            a_ld="Masato Tanaka has held the ZERO1 World Heavyweight Championship seven times, "
                 "between October 26, 2007 and April 3, 2026, when he lost it to Junya Matsunaga."),
        dict(
            q="What happened at ECW One Night Stand 2005?",
            a="Mike Awesome beat him on June 12, 2005 at the Hammerstein Ballroom, with an Awesome "
              "Bomb through a table and an Awesome Splash. It was their last match together. A year "
              "later, at One Night Stand 2006, he lost to Balls Mahoney in an Extreme Rules match.",
            q_ld="Who won Masato Tanaka vs. Mike Awesome at ECW One Night Stand 2005?",
            a_ld="Mike Awesome beat Masato Tanaka at ECW One Night Stand on June 12, 2005 at the "
                 "Hammerstein Ballroom in New York, finishing with an Awesome Bomb through a table "
                 "and an Awesome Splash."),
        dict(
            q="Did Masato Tanaka wrestle in the G1 Climax?",
            a="Yes, in 2009. He finished Block A with 7 points, three wins, two losses and a draw. "
              "Togi Makabe and Hiroshi Tanahashi also had 7, and he did not advance.",
            q_ld="Did Masato Tanaka compete in the G1 Climax?",
            a_ld="Yes. Masato Tanaka competed in the 2009 G1 Climax in Block A, scoring 7 points "
                 "with three wins, two losses and one draw. He did not advance to the final."),
        dict(
            q="Who was Masato Tanaka's biggest rival?",
            a="Mike Awesome. Their series ran about ten years across FMW and ECW, from a 1995 tag "
              "match to One Night Stand 2005, and included both of Tanaka's major title wins over "
              "him: the FMW Double Championship in 1997 and the ECW World title in 1999.",
            q_ld="Who was Masato Tanaka's biggest rival?",
            a_ld="Masato Tanaka's best-known rival was Mike Awesome. They wrestled for about ten "
                 "years in FMW and ECW, and Tanaka beat Awesome for the ECW World Heavyweight "
                 "Championship on December 17, 1999."),
        dict(
            q="What is Masato Tanaka's finishing move?",
            a="The Sliding D, a sliding elbow strike. His shout during matches is &ldquo;Dangan.&rdquo;",
            q_ld="What is Masato Tanaka's finishing move?",
            a_ld="Masato Tanaka's finishing move is the Sliding D, a sliding elbow strike."),
        dict(
            q="Is Masato Tanaka still wrestling in 2026?",
            a="Yes. He is a ZERO1 regular and held its World title until April 3, 2026. In August "
              "ZERO1 announced surgery on both elbows for cubital tunnel syndrome, scheduled for "
              "September, and planned his return for October 17. No report had confirmed that "
              "return as of November 9, 2026.",
            q_ld="Is Masato Tanaka still wrestling in 2026?",
            a_ld="As of November 9, 2026, Masato Tanaka is an active ZERO1 wrestler. He lost the "
                 "ZERO1 World Heavyweight Championship on April 3, 2026 and had surgery on both "
                 "elbows in September 2026, with a return planned for October 17, 2026."),
        dict(
            q="Where is Masato Tanaka from, and how old is he?",
            a="He was born February 28, 1973 in Wakayama, Japan, which makes him 53. He is billed "
              "from Tokyo.",
            q_ld="How old is Masato Tanaka?",
            a_ld="Masato Tanaka was born on February 28, 1973 in Wakayama, Japan, and is 53 years "
                 "old as of November 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Name", value="Masato Tanaka",
             sub="legal name 田中 正人; ring name 田中 将斗"),
        dict(label="Born", value="February 28, 1973",
             sub="Wakayama, Japan &middot; age 53"),
        dict(label="Billed from", value="Tokyo, Japan"),
        dict(label="Height", value="5&#8242;11&#8243;", sub="181 cm, as billed"),
        dict(label="Weight", value="209 lb", sub="95 kg &middot; as billed"),
        dict(label="Trained by", value="Atsushi Onita", sub="FMW; earlier a Pro Wrestling Crusaders trainee"),
        dict(label="Debut", value="July 23, 1993", sub="vs Ricky Fuji, FMW, Saga City"),
        dict(label="ECW debut", value="March 1, 1998", sub="W over Doug Furnas, Living Dangerously"),
        dict(label="Finisher", value="Sliding D", sub="sliding elbow"),
        dict(label="Home promotion", value="ZERO1"),
        dict(label="Also known as", value="Masa Tanaka &middot; SWORD &middot; Dangan"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1973-02-28",
    bornplace="Wakayama, Wakayama, Japan",
    nationality="Japan",
    height_cm=181,
    weight_kg=95,
    ld=dict(
        alternateName=["Masa Tanaka", "SWORD", "Dangan", "田中将斗"],
        award=["ECW World Heavyweight Championship (1 reign, 1999)",
               "ECW World Tag Team Championship (2 reigns, with Balls Mahoney and Tommy Dreamer)",
               "ZERO1 World Heavyweight Championship (7 reigns, 2007-2026)",
               "NEVER Openweight Championship (1 reign, inaugural champion, 2012-2013)",
               "IWGP Intercontinental Championship (1 reign, 2011-2012)",
               "GHC Tag Team Championship (1 reign, with Takashi Sugiura)",
               "NWA Intercontinental Tag Team Championship",
               "Fire Festival (2006, 2008, 2012, 2017)",
               "Global Tag League (2014, 2015, with Takashi Sugiura)"],
        knowsAbout=["Professional wrestling", "Hardcore wrestling", "FMW", "Extreme Championship Wrestling",
                    "Pro Wrestling ZERO1", "New Japan Pro-Wrestling", "Pro Wrestling NOAH"],
        description="Masato Tanaka is a Japanese professional wrestler who debuted in FMW in 1993. "
                    "Known for his rivalry with Mike Awesome, he held the ECW World Heavyweight "
                    "Championship for six days in December 1999 and the ECW World Tag Team "
                    "Championship twice. In Japan he has held the ZERO1 World Heavyweight "
                    "Championship seven times, was the second IWGP Intercontinental Champion, and "
                    "was the first NEVER Openweight Champion in New Japan Pro-Wrestling.",
        sameAs=["https://en.wikipedia.org/wiki/Masato_Tanaka"],
    ),
)
