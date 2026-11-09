# -*- coding: utf-8 -*-
"""Hiroshi Tanahashi - dossier data.

Compiled November 9, 2026, from data/hiroshi-tanahashi.md (every fact there carries
a URL or points to a sibling data file that does). New page: no old Wrestle Lore
page existed to harvest. He retired from the ring on January 4, 2026, losing to
Kazuchika Okada at Wrestle Kingdom 20, and has been NJPW president since December
23, 2023. The "now" fields describe that standing as of November 9, 2026.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No walk-out band. No opened source named his entrance theme or its composer.
  * No social links. No official handle was verified.
  * Title bouts whose event name was not captured print "NJPW" plus the city or
    nothing, never a guessed show name.
  * Wrestle Kingdom 15/16 bouts (Great-O-Khan, Kenta, the Muto six-man) are not in
    the table: the Wikipedia fetch's year labels for them conflict with its own
    title history. The Kenta US title win is described in Championships instead.
  * The March 6, 2025 IWGP title match with Hirooki Goto is not in the table; only a
    citation title was seen and the result was not captured.
  * Signature has two cards, the only two Meltzer grades confirmed in an opened source.
"""

ROWS = [
    # ---- early NJPW
    dict(result="L", date="1999-10-10", promo="NJPW", landmark=True,
         event="NJPW", opponent="Shinya Makabe",
         stip="Pro debut, a Young Lion loss to the future Togi Makabe", title=""),
    dict(result="L", date="2005-01-04", promo="NJPW",
         event="Tokyo Dome", opponent="Shinsuke Nakamura",
         stip="Singles against his regular tag partner", title="IWGP U-30 Openweight Championship"),
    dict(result="W", date="2005-07-17", promo="NJPW", landmark=True,
         event="Vacant-title tournament", opponent="Giant Bernard",
         stip="Wins the vacant title for his first reign, 270 days", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2007-10-08", promo="NJPW",
         event="NJPW", opponent="Yuji Nagata",
         stip="Pins Nagata for his second reign, the year he won his first G1", title="IWGP Heavyweight Championship"),
    dict(result="L", date="2008-01-04", promo="NJPW",
         event="Wrestle Kingdom II", opponent="Shinsuke Nakamura",
         stip="Loses the title at the Tokyo Dome", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2009-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom III", opponent="Keiji Muto",
         stip="Third reign, the 50th reign in the title's history", title="IWGP Heavyweight Championship"),
    dict(result="L", date="2009-05-06", promo="NJPW",
         event="NJPW", opponent="Manabu Nakanishi",
         stip="Title change", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2009-06-20", promo="NJPW",
         event="NJPW", opponent="Manabu Nakanishi",
         stip="Fourth reign; vacated August 17 with an eye fracture", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2010-01-04", promo="NJPW",
         event="Wrestle Kingdom IV", opponent="Go Shiozaki",
         stip="Billed as Ace vs. Ace", title=""),
    # ---- the Ace era and the Okada series
    dict(result="W", date="2011-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom V", opponent="Satoshi Kojima",
         stip="Fifth reign begins; it lasts 404 days", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2012-01-04", promo="NJPW",
         event="Wrestle Kingdom VI", opponent="Minoru Suzuki",
         stip="Title defense", title="IWGP Heavyweight Championship"),
    dict(result="L", date="2012-02-12", promo="NJPW", landmark=True,
         event="The New Beginning", opponent="Kazuchika Okada",
         stip="The Rainmaker Shock: Okada, 24, ends the 404-day reign", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2012-06-16", promo="NJPW", landmark=True,
         event="Dominion 6.16", opponent="Kazuchika Okada",
         stip="Takes the title back; sixth reign", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2013-01-04", promo="NJPW",
         event="Wrestle Kingdom 7", opponent="Kazuchika Okada",
         stip="Title defense at the Tokyo Dome", title="IWGP Heavyweight Championship"),
    dict(result="L", date="2013-04-07", promo="NJPW",
         event="Invasion Attack", opponent="Kazuchika Okada",
         stip="Title change", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2014-01-04", promo="NJPW",
         event="Wrestle Kingdom 8", opponent="Shinsuke Nakamura",
         stip="First Intercontinental reign", title="IWGP Intercontinental title"),
    dict(result="L", date="2014-04-06", promo="NJPW",
         event="Invasion Attack 2014", opponent="Shinsuke Nakamura",
         stip="Title change", title="IWGP Intercontinental title"),
    dict(result="W", date="2014-10-13", promo="NJPW", landmark=True,
         event="King of Pro-Wrestling 2014", opponent="AJ Styles",
         stip="Seventh reign, 121 days", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2015-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom 9", opponent="Kazuchika Okada",
         stip="Title defense at the Tokyo Dome", title="IWGP Heavyweight Championship"),
    dict(result="L", date="2015-02-11", promo="NJPW",
         event="The New Beginning 2015", opponent="AJ Styles",
         stip="Title change", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2015-08-16", promo="NJPW", landmark=True,
         event="G1 Climax 25 final", opponent="Shinsuke Nakamura",
         stip="Tournament final; second G1 Climax win", title=""),
    dict(result="L", date="2016-01-04", promo="NJPW",
         event="Wrestle Kingdom 10", opponent="Kazuchika Okada",
         stip="Title challenge at the Tokyo Dome", title="IWGP Heavyweight Championship"),
    dict(result="L", date="2017-01-04", promo="NJPW",
         event="Wrestle Kingdom 11", opponent="Tetsuya Naito",
         stip="Title challenge", title="IWGP Intercontinental title"),
    dict(result="W", date="2017-06-11", promo="NJPW",
         event="NJPW", opponent="Tetsuya Naito",
         stip="Second Intercontinental reign", title="IWGP Intercontinental title"),
    dict(result="W", date="2018-01-04", promo="NJPW",
         event="Wrestle Kingdom 12", opponent="Jay White",
         stip="Singles at the Tokyo Dome", title=""),
    dict(result="L", date="2018-05-04", promo="NJPW",
         event="Wrestling Dontaku 2018, Fukuoka", opponent="Kazuchika Okada",
         stip="Title challenge, 34:36; rated 5.5 stars by Dave Meltzer", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2018-08-12", promo="NJPW", landmark=True,
         event="G1 Climax 28 final, Budokan Hall", opponent="Kota Ibushi",
         stip="Third G1 Climax win; rated 5.75 stars by Dave Meltzer", title=""),
    dict(result="W", date="2018-09-23", promo="NJPW",
         event="NJPW", opponent="Kazuchika Okada",
         stip="Keeps his G1 title-shot contract", title=""),
    dict(result="W", date="2019-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom 13", opponent="Kenny Omega",
         stip="Record eighth reign", title="IWGP Heavyweight Championship"),
    dict(result="L", date="2019-02-11", promo="NJPW",
         event="NJPW", opponent="Jay White",
         stip="Eighth reign ends after 38 days", title="IWGP Heavyweight Championship"),
    dict(result="L", date="2020-01-05", promo="NJPW",
         event="Wrestle Kingdom 14, night 2", opponent="Chris Jericho",
         stip="Singles at the Tokyo Dome", title=""),
    # ---- veteran years, AEW crossover, president
    dict(result="W", date="2021-08-14", promo="NJPW",
         event="NJPW", opponent="Lance Archer",
         stip="First US title reign, 84 days", title="IWGP United States Heavyweight Championship"),
    dict(result="W", date="2022-05-01", promo="NJPW",
         event="NJPW", opponent="Tomohiro Ishii",
         stip="Third US title reign, 13 days", title="IWGP United States Heavyweight Championship"),
    dict(result="W", date="2022-06-12", promo="NJPW",
         event="Dominion", opponent="Hirooki Goto",
         stip="Earns the Forbidden Door spot after CM Punk's injury", title=""),
    dict(result="L", date="2022-06-26", promo="AEW", landmark=True,
         event="AEW x NJPW Forbidden Door", opponent="Jon Moxley",
         stip="For the interim AEW World Championship", title="AEW World Championship (interim)"),
    dict(result="L", date="2023-06-25", promo="AEW",
         event="Forbidden Door 2023", opponent="MJF",
         stip="Title challenge", title="AEW World Championship"),
    dict(result="W", date="2024-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom 18", opponent="Zack Sabre Jr.",
         stip="Wins a title eleven days into his presidency", title="NJPW World Television Championship"),
    dict(result="L", date="2024-02-11", promo="NJPW",
         event="The New Beginning in Osaka", opponent="Kazuchika Okada",
         stip="Billed as their last match before Okada left NJPW", title=""),
    dict(result="L", date="2024-02-23", promo="NJPW",
         event="The New Beginning in Sapporo", opponent="Matt Riddle",
         stip="Title change", title="NJPW World Television Championship"),
    dict(result="L", date="2024-05-03", promo="NJPW",
         event="Wrestling Dontaku 2024, night 1", opponent="Nic Nemeth",
         stip="Main event, title challenge", title="IWGP Global Heavyweight Championship"),
    dict(result="L", date="2024-06-09", promo="NJPW", type="tag",
         event="Dominion 6.9", opponent="Yota Tsuji, Bushi & Hiromu Takahashi",
         stip="With Boltin Oleg and Toru Yano; Tsuji pins Tanahashi", title="NEVER Openweight 6-Man Tag Team Championship"),
    dict(result="L", date="2024-06-30", promo="AEW", type="tag",
         event="Forbidden Door 2024", opponent="The Elite",
         stip="With The Acclaimed", title=""),
    dict(result="W", date="2025-01-04", promo="NJPW",
         event="Wrestle Kingdom 19", opponent="Evil",
         stip="His last Wrestle Kingdom before the farewell", title=""),
    dict(result="W", date="2025-08-24", promo="AEW", type="tag",
         event="Forbidden Door, London", opponent="Matt Jackson's team",
         stip="Lights Out steel cage with the Golden Lovers, Darby Allin and Will Ospreay; "
              "pins Matt Jackson; his final UK match", title=""),
    dict(result="L", date="2025-11-02", promo="NJPW",
         event="Tanahashi Final Homecoming", opponent="Yota Tsuji",
         stip="Title challenge on his farewell tour", title="IWGP Global Heavyweight Championship"),
    dict(result="L", date="2026-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom 20", opponent="Kazuchika Okada",
         stip="Retirement match, main event, 33:04, before 46,913", title=""),
]

DATA = dict(
    slug="hiroshi-tanahashi",
    name="Hiroshi Tanahashi",
    realname="Hiroshi Tanahashi",
    epithet="The Ace",
    hook="Record, Titles & the Okada Series",
    art="hiroshi-tanahashi",

    meta_desc=("Hiroshi Tanahashi, the Ace of New Japan: a record eight IWGP Heavyweight "
               "Championship reigns, three G1 Climax wins, the Okada rivalry, his Wrestle "
               "Kingdom 20 retirement match on January 4, 2026, and NJPW president since 2023. "
               "Full sourced record and career."),
    og_desc=("The Ace of NJPW: eight IWGP Heavyweight reigns, three G1 Climax wins, 17 singles "
             "matches with Okada, and a retirement match before 46,913 at the Tokyo Dome. All sourced."),
    tw_desc="Hiroshi Tanahashi: eight IWGP Heavyweight reigns, three G1s, then the president's office.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1999",
    height_imp="5&#8242;11&#8243;",
    weight_lb="223",
    world_titles="8",
    vitals_tagline="The Ace of New Japan",
    support_note="Watch &middot; Official",
    sp_items=[
        dict(ic="NJ", title="NJPW World", sub="Watch the matches", tag="Watch",
             href="https://njpwworld.com/"),
        dict(ic="NJ", title="New Japan Pro-Wrestling", sub="Official site", tag="Visit",
             href="https://www.njpw1972.com/"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Hiroshi_Tanahashi"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="8&times; IWGP Heavyweight Champion &middot; 3&times; G1 Climax &middot; NJPW president",
    hero_tag="&Omacr;gaki, Gifu, Japan &middot; <em>New Japan Pro-Wrestling &middot; 1999&ndash;2026 in the ring</em>",
    now_label="NOW",
    now_bold="Retired, NJPW president",
    now_tail=(" &middot; last match January 4, 2026, a loss to Kazuchika Okada at Wrestle Kingdom 20; "
              "president since December 23, 2023; Tanahashi Jam 2 announced for November 19, 2026"),
    hstats=[
        dict(value="8",      x=True,  label="World Title Reigns (IWGP)"),
        dict(value="3",      x=True,  label="G1 Climax Wins"),
        dict(value="17",     x=False, label="Singles Matches vs. Okada"),
        dict(value="46,913", x=False, label="Fans at His Farewell"),
    ],
    ghost_link="From a Young Lion loss in 1999 to the president's chair",
    vlabel="Est. 1999 &middot; &Omacr;gaki, Gifu",
    mono="HT",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Hiroshi Tanahashi</b> held the IWGP Heavyweight Championship eight times, more than "
        "anyone in the title's history. He won it first on July 17, 2005, beating Giant Bernard for "
        "the vacant belt, and last on January 4, 2019, beating Kenny Omega at Wrestle Kingdom 13. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">8&times;</span>'
        '<span class="pull-cap">IWGP Heavyweight Championship reigns, 2005&ndash;2019, a record</span></span>'
        "In between he won the G1 Climax in 2007, 2015 and 2018, the New Japan Cup in 2005 and 2008, "
        "and the Wrestling Observer's Wrestler of the Year award three years running, 2011 to 2013. "
        "The Observer later named him Wrestler of the Decade for the 2010s.",

        "He was the babyface NJPW was rebuilt around. He told crowds &ldquo;I love you&rdquo; and "
        "played air guitar after matches, two habits nobody in the company had before him, and "
        "after his first title defense against Shinsuke Nakamura he called himself the ace of the "
        "universe. The name stuck as The Ace. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">17</span>'
        '<span class="pull-cap">singles matches against Kazuchika Okada, three of them Wrestle Kingdom title matches</span></span>'
        "His defining opponent was Kazuchika Okada. Okada took the title from him on February 12, "
        "2012, ending a 404-day reign. Tanahashi took it back that June, beat Okada at Wrestle "
        "Kingdom 7 and Wrestle Kingdom 9, and lost to him at Wrestle Kingdom 10. Their series won "
        "the Observer's Feud of the Year in 2012 and 2013 and Match of the Year in 2013 and 2016.",

        "The second half of the career was wider. He won the Intercontinental title twice, the "
        "United States title three times, and the NEVER Openweight title, which made him NJPW's "
        "fourth Triple Crown champion. He won the IWGP tag titles with Kota Ibushi as Golden&star;Ace "
        "in 2020. His 2018 G1 final against Ibushi drew a 5.75-star grade from Dave Meltzer. In "
        "AEW he lost to Jon Moxley for the interim world title at the first Forbidden Door in 2022 "
        "and to MJF at the second in 2023.",

        "NJPW made him president and representative director on December 23, 2023, and he kept "
        "wrestling. Eleven days later he won the NJPW World Television title at Wrestle Kingdom "
        "18. He announced on October 14, 2024 that 2025 would be his last year. On January 4, "
        "2026, at Wrestle Kingdom 20, Okada pinned him with a Rainmaker after 33:04 in front of "
        "46,913 fans at the Tokyo Dome. Okada thanked him on the microphone, and former NJPW stars "
        "from Keiji Muto to Kenny Omega brought flowers. He is retired from the ring and works full "
        "time as president. In May 2026 Bushiroad agreed to sell its NJPW stake to TV Asahi and "
        "CyberAgent, and Tanahashi said the company's mission was unchanged.",

        "He came to wrestling through amateur freestyle at Ritsumeikan University, where he studied "
        "law, and passed the NJPW Dojo tryout in February 1998. He debuted on October 10, 1999 and "
        "lost to Shinya Makabe. By his final night POST Wrestling counted more than 2,800 NJPW "
        "appearances and more than 30 at the Tokyo Dome. Outside the ring he played the Golden "
        "Knight in Garo: Ashura, starred in My Dad Is a Heel Wrestler in 2018, and has hosted "
        "Podcast Off since 2010.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NJPW", "AEW"],
        promo_labels={"NJPW": "NJPW", "AEW": "AEW &amp; Forbidden Door"},
        stats=[
            ("8&times;", "IWGP Heavyweight"),
            ("3&times;", "G1 Climax"),
            ("2&times;", "New Japan Cup"),
            ("404",      "Day reign, 2011&ndash;12"),
            ("1999",     "Debut"),
            ("2026",     "Last match"),
        ],
        lead=("Forty-six documented bouts from his 1999 debut to his 2026 retirement match: every "
              "IWGP Heavyweight title change, his Wrestle Kingdom nights, both G1 finals that were "
              "captured, and the AEW crossover. It is a highlight set, not a career count, and no "
              "win&ndash;loss total is published because none was verified. Bouts marked NJPW in the "
              "event column are title changes whose show name was not confirmed. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("Two of his matches carry a confirmed Dave Meltzer grade above five stars. "
                    "Ratings are Meltzer's as published by the Wrestling Observer, reported rather "
                    "than re-audited."),
    signature=[
        dict(rating="5.75", event="G1 Climax 28 final, Budokan Hall, 2018", opponent="Kota Ibushi",
             stip="Tournament final; Tanahashi wins his third G1 Climax"),
        dict(rating="5.5", event="Wrestling Dontaku 2018, Fukuoka", opponent="Kazuchika Okada",
             stip="IWGP Heavyweight Championship, 34:36"),
    ],
    signature_count_word="two",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("8&times;", "IWGP Heavyweight"),
            ("2&times;", "Intercontinental"),
            ("3&times;", "United States"),
            ("3&times;", "G1 Climax"),
        ],
        lead=("The record eight IWGP Heavyweight reigns lead a list that runs through every major "
              "NJPW singles title of his era. Wikipedia counts 26 or 27 reigns depending on the "
              "paragraph, so this page prints no total."),
        rows=[
            dict(ic="H", name="IWGP Heavyweight Championship", count="8",
                 sub="2005, def. Giant Bernard for the vacant title &middot; 2007, def. Yuji Nagata "
                     "&middot; 2009, def. Keiji Muto at Wrestle Kingdom III &middot; 2009, def. Manabu "
                     "Nakanishi, vacated with an eye fracture &middot; 2011, def. Satoshi Kojima, "
                     "<b>404 days</b> &middot; 2012, def. Kazuchika Okada &middot; 2014, def. AJ Styles "
                     "&middot; 2019, def. Kenny Omega at Wrestle Kingdom 13 &middot; <b>a record</b>"),
            dict(ic="IC", name="IWGP Intercontinental Championship", count="2",
                 sub="January 4, 2014, from Shinsuke Nakamura at Wrestle Kingdom 8, lost back to him "
                     "April 6 &middot; June 11, 2017, from Tetsuya Naito"),
            dict(ic="US", name="IWGP United States Heavyweight Championship", count="3",
                 sub="August 14, 2021, from Lance Archer, lost to Kenta after 84 days &middot; regained "
                     "from Kenta at Wrestle Kingdom 16, lost to Sanada after 45 days &middot; May 1, "
                     "2022, from Tomohiro Ishii, lost to Juice Robinson after 13 days"),
            dict(ic="NV", name="NEVER Openweight Championship", count="1",
                 sub="From Shingo Takagi, making him NJPW's fourth Triple Crown champion &middot; lost "
                     "to Jay White after 93 days"),
            dict(ic="TV", name="NJPW World Television Championship", count="1",
                 sub="January 4, 2024, from Zack Sabre Jr. at Wrestle Kingdom 18 &middot; lost to Matt "
                     "Riddle February 23, 2024"),
            dict(ic="T", name="IWGP Tag Team Championship", count="3",
                 sub="With Yutaka Yoshie &middot; with Shinsuke Nakamura &middot; with Kota Ibushi as "
                     "Golden&star;Ace, February 21 to July 12, 2020, 142 days"),
            dict(ic="6", name="NEVER Openweight 6-Man Tag Team Championship", count="6",
                 sub="With Michael Elgin and Yoshitatsu &middot; Manabu Nakanishi and Ryusuke Taguchi "
                     "&middot; Ricochet and Taguchi &middot; Kazuchika Okada and Tomohiro Ishii "
                     "&middot; Toru Yano and Boltin Oleg, twice"),
            dict(ic="U", name="IWGP U-30 Openweight Championship", count="2",
                 sub="The first and the last champion &middot; regained from Toru Yano June 18, 2005"),
            dict(ic="G1", name="G1 Climax", count="3",
                 sub="2007 &middot; 2015, final over Shinsuke Nakamura &middot; 2018, final over Kota "
                     "Ibushi, with a record points total for the 20-man format &middot; runner-up 2010 "
                     "and 2013"),
            dict(ic="NC", name="New Japan Cup", count="2",
                 sub="2005 and 2008, the first two-time winner"),
            dict(ic="UK", name="RevPro British Heavyweight Championship", count="1",
                 sub="Won August 31, 2019 &middot; lost to Zack Sabre Jr. in 2019"),
            dict(ic="MX", name="CMLL and Noah titles", count="&ndash;",
                 sub="CMLL World Tag Team, CMLL World Trios, the 2013 CMLL Universal Championship "
                     "tournament, and the GHC Tag Team Championship"),
            dict(ic="HOF", name="Wrestling Observer Hall of Fame", count="1",
                 sub="Class of 2013 &middot; Observer Wrestler of the Year 2011, 2012, 2013 and "
                     "Wrestler of the Decade for the 2010s"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Partners",
        lead="The Ace mostly stood alone. These are the partners he won gold with.",
        cards=[
            dict(era="NJPW &middot; 2000s",
                 name="Tanahashi &amp; Shinsuke Nakamura",
                 members="Hiroshi Tanahashi, Shinsuke Nakamura",
                 desc="IWGP tag champions together before they became the decade's main rivalry. "
                      "Nakamura beat him for the U-30 title in 2005 and the IWGP title in 2008, and "
                      "Tanahashi beat Nakamura in the 2015 G1 final."),
            dict(era="NJPW &middot; 2000s",
                 name="Tanahashi &amp; Yutaka Yoshie",
                 members="Hiroshi Tanahashi, Yutaka Yoshie",
                 desc="One of his three IWGP Tag Team Championship reigns."),
            dict(era="NJPW &middot; 2020",
                 name="Golden&star;Ace",
                 members="Hiroshi Tanahashi, Kota Ibushi",
                 desc="IWGP tag champions from February 21 to July 12, 2020, 142 days. Two years "
                      "earlier Tanahashi had beaten Ibushi in the 2018 G1 final."),
            dict(era="NJPW &middot; 2010s&ndash;2020s",
                 name="NEVER 6-Man partners",
                 members="Michael Elgin, Yoshitatsu, Manabu Nakanishi, Ryusuke Taguchi, Ricochet, "
                         "Kazuchika Okada, Tomohiro Ishii, Toru Yano, Boltin Oleg",
                 desc="Six NEVER Openweight 6-Man Tag Team Championship reigns with five different "
                      "trios, including one with his old rival Okada."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for 26 years. The role around it changed four times.",
        cards=[
            dict(mono="YL", era="NJPW &middot; 1999&ndash;2004", name="The Young Lion",
                 desc="A Ritsumeikan law student who passed the Dojo tryout in 1998 and lost his "
                      "debut to Shinya Makabe. He won the 2003 G2 U-30 Climax."),
            dict(mono="A", era="NJPW &middot; 2005&ndash;2011", name="The Ace",
                 desc="First IWGP champion at 28. The &ldquo;I love you,&rdquo; the air guitar, and "
                      "the line about being the ace of the universe."),
            dict(mono="HF", era="NJPW &middot; 2011&ndash;2019", name="The Ace vs. the Rainmaker",
                 desc="The Okada series, three Observer Wrestler of the Year awards, two more IWGP "
                      "reigns, and the record eighth over Kenny Omega."),
            dict(mono="P", era="NJPW &middot; 2023&ndash;present", name="The President",
                 desc="President and representative director from December 23, 2023. He wrestled "
                      "while running the company until January 4, 2026, and now works full time in "
                      "the office."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Dojo tryout to the Tokyo Dome to the president's office.",
        rows=[
            dict(year="1998", title="Passes the NJPW Dojo tryout",
                 desc="In February, while studying law at Ritsumeikan University."),
            dict(year="1999", title="Debut",
                 desc="Loses to Shinya Makabe on October 10."),
            dict(year="2003", title="G2 U-30 Climax",
                 desc="Wins the under-30 tournament; marries the same year."),
            dict(year="2005", title="First IWGP Heavyweight title",
                 desc="Wins the New Japan Cup, then beats Giant Bernard for the vacant title on July 17."),
            dict(year="2007", title="First G1 Climax",
                 desc="Wins the tournament and, on October 8, a second IWGP reign over Yuji Nagata."),
            dict(year="2008", title="Second New Japan Cup",
                 desc="The first man to win it twice. He lost the IWGP title to Nakamura at Wrestle Kingdom II."),
            dict(year="2009", title="Two reigns in one year",
                 desc="Beats Keiji Muto at Wrestle Kingdom III, loses to Manabu Nakanishi, takes the "
                      "belt back on June 20, and vacates it on August 17 with an eye fracture."),
            dict(year="2011", title="The 404-day reign",
                 desc="Beats Satoshi Kojima at Wrestle Kingdom V and starts the first of three "
                      "straight Observer Wrestler of the Year awards."),
            dict(year="2012", title="The Rainmaker Shock",
                 desc="Okada takes the title on February 12. Tanahashi takes it back at Dominion on June 16."),
            dict(year="2013", title="Hall of Fame, and the belt to Okada again",
                 desc="Beats Okada at Wrestle Kingdom 7, loses to him on April 7, and enters the "
                      "Wrestling Observer Hall of Fame."),
            dict(year="2014", title="Intercontinental and a seventh reign",
                 desc="Takes the IC title from Nakamura at Wrestle Kingdom 8 and the IWGP title from "
                      "AJ Styles on October 13."),
            dict(year="2015", title="Second G1 Climax",
                 desc="Beats Okada at Wrestle Kingdom 9 and Nakamura in the G1 final on August 16."),
            dict(year="2016", title="Okada wins at the Dome",
                 desc="Loses to Okada at Wrestle Kingdom 10. He also plays the Golden Knight in Garo: Ashura."),
            dict(year="2018", title="Third G1 Climax",
                 desc="Beats Kota Ibushi in the final at Budokan Hall on August 12, a 5.75-star match per Meltzer."),
            dict(year="2019", title="Record eighth reign",
                 desc="Beats Kenny Omega at Wrestle Kingdom 13; loses the belt to Jay White on February 11."),
            dict(year="2020", title="Golden&star;Ace",
                 desc="IWGP tag champion with Kota Ibushi from February 21 to July 12."),
            dict(year="2022", title="Forbidden Door",
                 desc="Third US title reign; loses to Jon Moxley for the interim AEW World Championship on June 26."),
            dict(year="2023", title="President",
                 desc="Loses to MJF at Forbidden Door on June 25. On December 23 NJPW names him "
                      "president and representative director."),
            dict(year="2024", title="Champion and president",
                 desc="Wins the World TV title at Wrestle Kingdom 18 and, on October 14, announces "
                      "his retirement date."),
            dict(year="2025", title="The farewell year",
                 desc="Beats Evil at Wrestle Kingdom 19, wrestles his final UK match at Forbidden Door "
                      "in London, and loses to Yota Tsuji at his Final Homecoming on November 2."),
            dict(year="2026", title="Retirement, then the office",
                 desc="Loses to Okada at Wrestle Kingdom 20 on January 4. In May he addresses Bushiroad's "
                      "sale of NJPW to TV Asahi and CyberAgent, and in October he announces Tanahashi "
                      "Jam 2 for November 19."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who made the Ace look like one.",
        cards=[
            dict(name="Kazuchika Okada",
                 desc="Seventeen singles matches, from the 2012 Rainmaker Shock to the 2026 retirement "
                      "match. Two IWGP title changes each way, three Wrestle Kingdom title matches, two "
                      "Observer Feuds of the Year and two Matches of the Year."),
            dict(name="Shinsuke Nakamura",
                 desc="Tag partner, then rival. Nakamura beat him in 2005 and 2008. Tanahashi beat him for "
                      "the IC title at Wrestle Kingdom 8 and in the 2015 G1 final, and paid tribute with "
                      "Nakamura's finisher in his last match."),
            dict(name="AJ Styles",
                 desc="Traded the IWGP title with him: Tanahashi won it on October 13, 2014, and Styles "
                      "took it back on February 11, 2015."),
            dict(name="Kenny Omega",
                 desc="Tanahashi ended Omega's reign at Wrestle Kingdom 13 for his record eighth "
                      "title. Omega left for AEW that month and brought flowers to the 2026 farewell."),
            dict(name="Kota Ibushi",
                 desc="The 2018 G1 final, graded 5.75 stars by Meltzer, then a tag title run together "
                      "as Golden&star;Ace in 2020."),
            dict(name="Tetsuya Naito",
                 desc="Beat him for the IC title at Wrestle Kingdom 11. Tanahashi took it from Naito "
                      "on June 11, 2017."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Film, games and a long-running podcast.",
        rows=[
            dict(when="2010&ndash;", title="Podcast Off", kind="Podcast",
                 desc="His podcast, running since 2010."),
            dict(when="2014", title="Why Hiroshi Tanahashi Was Able To Change NJPW", kind="Book",
                 desc="His account of rebuilding the company."),
            dict(when="2016", title="Garo: Ashura", kind="Film",
                 desc="Played the Golden Knight. The same year he appeared in Doraemon: Nobita and the "
                      "Birth of Japan 2016 and a Kamen Rider Heisei Generations film."),
            dict(when="2016", title="Yakuza 6: The Song of Life", kind="Game",
                 desc="Appears as a member of the Justis gang."),
            dict(when="2016&ndash;17", title="Tiger Mask W", kind="Anime",
                 desc="A character based on him, voiced by Kenichi Suzumura."),
            dict(when="2017", title="Tekken 7", kind="Game",
                 desc="Lars Alexandersson's look, theme and moves drew on Tanahashi."),
            dict(when="2018", title="My Dad Is a Heel Wrestler", kind="Film",
                 desc="His lead acting debut, released in September 2018."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("8",      "IWGP Heavyweight reigns"),
            ("2,800+", "NJPW appearances"),
            ("30+",    "Tokyo Dome appearances"),
        ],
        rows=[
            dict(name="Most IWGP Heavyweight Championship reigns",
                 sub="Eight, from July 17, 2005 to February 11, 2019."),
            dict(name="Wrestling Observer Wrestler of the Decade",
                 sub="For the 2010s, plus Most Charismatic of the Decade."),
            dict(name="Three straight Observer Wrestler of the Year awards",
                 sub="2011, 2012 and 2013."),
            dict(name="First two-time New Japan Cup winner",
                 sub="2005 and 2008."),
            dict(name="Record points total in a 20-man G1 Climax",
                 sub="Set in 2018, the year he won the tournament for the third time."),
            dict(name="NJPW's fourth Triple Crown champion",
                 sub="IWGP Heavyweight, IWGP Intercontinental and NEVER Openweight."),
            dict(name="Three Observer Matches of the Year",
                 sub="2012 against Minoru Suzuki; 2013 and 2016 against Kazuchika Okada."),
            dict(name="A farewell before 46,913",
                 sub="Wrestle Kingdom 20, January 4, 2026, his last match after 25 years."),
            dict(name="Champion while company president",
                 sub="Won the NJPW World Television title on January 4, 2024, eleven days after taking office."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 2,800 and 30 "
                  "figures are POST Wrestling's, published the night of his retirement."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Hiroshi_Tanahashi"),
        dict(k="Wikipedia", v="Wrestle Kingdom 20", href="https://en.wikipedia.org/wiki/Wrestle_Kingdom_20"),
        dict(k="POST Wrestling", v="Retirement match report, January 4, 2026",
             href="https://www.postwrestling.com/?p=127733"),
        dict(k="POST Wrestling", v="Named NJPW president, December 2023",
             href="https://www.postwrestling.com/2023/12/22/njpw-makes-changes-in-company-management-hiroshi-tanahashi-appointed-as-president/"),
        dict(k="Fightful", v="Statement on the NJPW share transfer, May 27, 2026",
             href="https://www.fightful.com/wrestling/hiroshi-tanahashi-issues-statement-about-bushiroad-transferring-all-njpw-shares-to-tv-asahi-cyberagent/"),
        dict(k="Fightful", v="Tanahashi Jam 2 announced, October 12, 2026",
             href="https://www.fightful.com/tag/tanahashi-jam-2/"),
        dict(k="Wrestling Observer", v="Meltzer on the 2018 Okada match",
             href="https://www.f4wonline.com/news/other-wrestling/dave-meltzers-top-rated-matches-2018-tanahashi-vs-okada-273456"),
        dict(k="Wrestling Observer", v="Meltzer on the 2018 G1 final",
             href="https://test4.f4wonline.com/news/other-wrestling/dave-meltzers-top-rated-matches-2018-tanahashi-vs-ibushi-273461"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/hiroshi-tanahashi.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times was Hiroshi Tanahashi IWGP Heavyweight Champion?",
            a="Eight, a record. His reigns began in 2005, 2007, 2009 (twice), 2011, 2012, 2014 and 2019. "
              "The first came against Giant Bernard for the vacant title and the last against Kenny "
              "Omega at Wrestle Kingdom 13.",
            q_ld="How many times was Hiroshi Tanahashi IWGP Heavyweight Champion?",
            a_ld="Hiroshi Tanahashi held the IWGP Heavyweight Championship eight times, more than any "
                 "other wrestler. His first reign began on July 17, 2005 and his eighth on January 4, "
                 "2019, when he beat Kenny Omega at Wrestle Kingdom 13."),
        dict(
            q="Who did Tanahashi wrestle in his retirement match?",
            a="Kazuchika Okada, in the main event of Wrestle Kingdom 20 at the Tokyo Dome on January 4, "
              "2026. Okada won by pinfall after a top-rope elbow drop and a Rainmaker, at 33:04 by POST "
              "Wrestling's clock. The attendance was 46,913.",
            q_ld="Who did Hiroshi Tanahashi face in his retirement match?",
            a_ld="Hiroshi Tanahashi lost to Kazuchika Okada in his retirement match, the main event of "
                 "NJPW Wrestle Kingdom 20 at the Tokyo Dome on January 4, 2026, in front of 46,913 fans."),
        dict(
            q="Is Tanahashi the president of NJPW?",
            a="Yes. NJPW named him president and representative director effective December 23, 2023, "
              "replacing Takami Ohbari. He kept wrestling until January 4, 2026 and now works in the "
              "role full time.",
            q_ld="Is Hiroshi Tanahashi the president of New Japan Pro-Wrestling?",
            a_ld="Yes. Hiroshi Tanahashi became president and representative director of New Japan "
                 "Pro-Wrestling effective December 23, 2023, replacing Takami Ohbari. He retired from "
                 "wrestling on January 4, 2026 and continues as president."),
        dict(
            q="How many G1 Climax tournaments did Tanahashi win?",
            a="Three: 2007, 2015 (beating Shinsuke Nakamura in the final) and 2018 (beating Kota Ibushi). "
              "He was runner-up in 2010 and 2013.",
            q_ld="How many times did Hiroshi Tanahashi win the G1 Climax?",
            a_ld="Hiroshi Tanahashi won the G1 Climax three times, in 2007, 2015 and 2018. He beat "
                 "Shinsuke Nakamura in the 2015 final and Kota Ibushi in the 2018 final."),
        dict(
            q="How many times did Tanahashi and Okada wrestle?",
            a="Seventeen singles matches by POST Wrestling's count, three of them Wrestle Kingdom title "
              "matches. Okada won the first title change in 2012 and the last match, the 2026 retirement bout.",
            q_ld="How many singles matches did Hiroshi Tanahashi and Kazuchika Okada have?",
            a_ld="According to POST Wrestling, Hiroshi Tanahashi and Kazuchika Okada had 17 singles "
                 "matches, including three Wrestle Kingdom title matches. Okada won their final match "
                 "at Wrestle Kingdom 20 on January 4, 2026."),
        dict(
            q="Why is Tanahashi called The Ace?",
            a="He was the top babyface NJPW built its revival around. After his first IWGP title defense, "
              "against Shinsuke Nakamura, he called himself the ace of the universe, and the name stuck.",
            q_ld="Why is Hiroshi Tanahashi called The Ace?",
            a_ld="Hiroshi Tanahashi called himself the ace of the universe after his first IWGP "
                 "Heavyweight Championship defense against Shinsuke Nakamura. He became known as The Ace "
                 "of New Japan Pro-Wrestling."),
        dict(
            q="What was Tanahashi's finishing move?",
            a="The High Fly Flow, a frog splash. He also used the Sling Blade, a dragon suplex and the "
              "Texas cloverleaf hold.",
            q_ld="What was Hiroshi Tanahashi's finishing move?",
            a_ld="Hiroshi Tanahashi's finishing move was the High Fly Flow, a frog splash from the top rope."),
        dict(
            q="Did Tanahashi ever wrestle in AEW?",
            a="Yes, on the Forbidden Door shows. He lost to Jon Moxley for the interim AEW World "
              "Championship on June 26, 2022, lost to MJF for the AEW World Championship on June 25, 2023, "
              "and won a Lights Out steel cage match in London on August 24, 2025.",
            q_ld="Did Hiroshi Tanahashi wrestle in AEW?",
            a_ld="Yes. Hiroshi Tanahashi lost to Jon Moxley for the interim AEW World Championship at "
                 "Forbidden Door on June 26, 2022 and to MJF for the AEW World Championship at Forbidden "
                 "Door on June 25, 2023. His final UK match was a winning steel cage match at Forbidden "
                 "Door in London on August 24, 2025."),
        dict(
            q="When did Tanahashi debut?",
            a="October 10, 1999, a loss to Shinya Makabe. He had passed the NJPW Dojo tryout in February "
              "1998 while studying law at Ritsumeikan University.",
            q_ld="When did Hiroshi Tanahashi make his wrestling debut?",
            a_ld="Hiroshi Tanahashi debuted for New Japan Pro-Wrestling on October 10, 1999, losing to "
                 "Shinya Makabe."),
        dict(
            q="What is Tanahashi doing in 2026?",
            a="He is retired from the ring and works full time as NJPW president. In May he issued a "
              "statement on Bushiroad's sale of its NJPW shares to TV Asahi and CyberAgent. In October "
              "he announced Tanahashi Jam 2 for November 19, 2026.",
            q_ld="What is Hiroshi Tanahashi doing in 2026?",
            a_ld="As of November 9, 2026, Hiroshi Tanahashi is retired from wrestling and serves as "
                 "president of New Japan Pro-Wrestling. He addressed the May 2026 sale of Bushiroad's "
                 "NJPW shares to TV Asahi and CyberAgent and announced the Tanahashi Jam 2 event for "
                 "November 19, 2026."),
        dict(
            q="Is Tanahashi in a Hall of Fame?",
            a="Yes, the Wrestling Observer Newsletter Hall of Fame, class of 2013. He was never a WWE "
              "wrestler, so he is not in the WWE Hall of Fame.",
            q_ld="Is Hiroshi Tanahashi in a Hall of Fame?",
            a_ld="Hiroshi Tanahashi was inducted into the Wrestling Observer Newsletter Hall of Fame in 2013."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Name", value="Hiroshi Tanahashi", sub="棚橋 弘至"),
        dict(label="Born", value="November 13, 1976", sub="&Omacr;gaki, Gifu, Japan &middot; age 49"),
        dict(label="Height", value="5&#8242;11&#8243;", sub="1.81 m &middot; as billed"),
        dict(label="Weight", value="223 lb", sub="101 kg &middot; as billed"),
        dict(label="Trained by", value="NJPW Dojo",
             sub="Keiji Muto, Kensuke Sasaki, Kotetsu Yamamoto, Tatsumi Fujinami"),
        dict(label="Education", value="Ritsumeikan University", sub="law"),
        dict(label="Debut", value="October 10, 1999", sub="L to Shinya Makabe"),
        dict(label="Last match", value="January 4, 2026",
             sub="L to Kazuchika Okada, Wrestle Kingdom 20"),
        dict(label="Finisher", value="High Fly Flow", sub="frog splash"),
        dict(label="Office", value="NJPW president", sub="since December 23, 2023"),
        dict(label="Also known as", value="The Ace &middot; Golden&star;Ace (with Ibushi)"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1976-11-13",
    bornplace="Ogaki, Gifu, Japan",
    nationality="Japan",
    height_cm=181,
    weight_kg=101,
    alumni="Ritsumeikan University",
    ld=dict(
        alternateName=["The Ace", "棚橋弘至", "Tanahashi"],
        award=["IWGP Heavyweight Championship (8 reigns, a record)",
               "IWGP Intercontinental Championship (2 reigns)",
               "IWGP United States Heavyweight Championship (3 reigns)",
               "NEVER Openweight Championship (1 reign)",
               "NJPW World Television Championship (1 reign)",
               "IWGP Tag Team Championship (3 reigns)",
               "NEVER Openweight 6-Man Tag Team Championship (6 reigns)",
               "G1 Climax (2007, 2015, 2018)",
               "New Japan Cup (2005, 2008)",
               "Wrestling Observer Newsletter Hall of Fame (2013)",
               "Wrestling Observer Wrestler of the Decade (2010s)"],
        knowsAbout=["Professional wrestling", "New Japan Pro-Wrestling", "Wrestling promotion management"],
        description="Hiroshi Tanahashi is a Japanese retired professional wrestler known as The Ace of "
                    "New Japan Pro-Wrestling. He held the IWGP Heavyweight Championship a record eight "
                    "times, won the G1 Climax in 2007, 2015 and 2018, and had a long rivalry with "
                    "Kazuchika Okada. He became NJPW president in December 2023 and retired after losing "
                    "to Okada at Wrestle Kingdom 20 on January 4, 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Hiroshi_Tanahashi"],
    ),
)
