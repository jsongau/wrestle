# -*- coding: utf-8 -*-
"""Tajiri (Yoshihiro Tajiri) - dossier data.

Compiled November 9, 2026, from data/tajiri.md (every fact there carries a URL).
New page; there was no old page to harvest. Status: active, a full-time member of
Kyushu Pro-Wrestling since 2023, as last reported (Wrestling Inc, October 2025;
Fightful, February 2026). No retirement was found in searches on 2026-11-09.

Deliberate omissions:
  * No Signature section. No star rating for any Tajiri match was verified.
  * No walk-out band. Japanese Wikipedia names "Blut Im Auge" by Equilibrium
    (2017-); pixiv says his theme is called "Green Mist". Conflicting, unofficial.
  * No social links. No official X or Instagram account was verified.
  * No GLEAT content. The brief listed GLEAT, but no opened source (English or
    Japanese Wikipedia, pixiv, GLEAT's Wikipedia page, AJPW departure coverage)
    ties Tajiri to it. Treated as a possible false premise and flagged.
  * No Steven Richards content. The brief listed him; no opened source confirms
    an association. At CyberSlam 2000 he fought off Steve Corino and Jack Victory of
    The Network; that is the only ECW group the sources tie to him that year.
  * Title changes whose opponent the sources do not name (October 22, 2001
    Cruiserweight win, Midtown Massacre tag win, MLW and Wrestle-1 titles, the
    WNC win whose year is disputed) are in Titles and Career, not the record table.
  * ECW One Night Stand 2006 is in prose only: no opened source gave its date.
  * No career win-loss total. record.total is the honest row count.
"""

ROWS = [
    # ---- Japan & Mexico beginnings
    dict(result="L", date="1994-09-19", promo="IND", landmark=True,
         event="IWA Japan", opponent="Takashi Okano",
         stip="Pro debut", title=""),
    dict(result="W", date="1996-07-19", promo="IND",
         event="CMLL, Mexico", opponent="Dr. Wagner Jr.",
         stip="Title change; CMLL never recognized the reign, lost July 27",
         title="CMLL World Light Heavyweight Championship"),
    dict(result="L", date="1997-01-04", promo="NJPW",
         event="Big Japan vs. New Japan", opponent="Shinjiro Otani",
         stip="Interpromotional singles bout", title=""),
    # ---- ECW
    dict(result="W", date="1999-01-10", promo="ECW", landmark=True,
         event="Guilty as Charged 1999", opponent="Super Crazy",
         stip="Dragon suplex, 11:37", title=""),
    dict(result="L", date="1999-07-18", promo="ECW",
         event="Heat Wave 1999", opponent="Taz",
         stip="World title challenge", title="ECW World Heavyweight Championship"),
    dict(result="W", date="2000-04-08", promo="ECW", landmark=True, type="tag",
         event="ECW on TNN", opponent="Super Crazy & Little Guido",
         stip="Three-way dance; aired April 14", title="ECW World Television Championship"),
    dict(result="L", date="2000-04-22", promo="ECW", landmark=True,
         event="CyberSlam 2000", opponent="Rhino",
         stip="Two piledrivers; title lost after 13 days", title="ECW World Television Championship"),
    dict(result="W", date="2001-02-28", promo="IND",
         event="CZW", opponent="Nick Berk",
         stip="Title change", title="CZW World Heavyweight Championship"),
    dict(result="L", date="2001-02-28", promo="IND",
         event="CZW", opponent="Zandig",
         stip="Title lost the same night", title="CZW World Heavyweight Championship"),
    # ---- WWF / WWE 2001-2005
    dict(result="W", date="2001-08-06", promo="WWF", landmark=True,
         event="WWF television", opponent="X-Pac",
         stip="Title change", title="WWF Light Heavyweight Championship"),
    dict(result="W", date="2001-09-10", promo="WWF", landmark=True,
         event="WWF television", opponent="Chris Kanyon",
         stip="Title change", title="WCW United States Championship"),
    dict(result="L", date="2001-09-23", promo="WWF",
         event="Unforgiven 2001", opponent="Rhyno",
         stip="Title change", title="WCW United States Championship"),
    dict(result="L", date="2002-04-04", promo="WWF",
         event="WWF television", opponent="Billy Kidman",
         stip="Ends first reign", title="Cruiserweight Championship"),
    dict(result="W", date="2002-04-21", promo="WWF", landmark=True,
         event="Backlash 2002", opponent="Billy Kidman",
         stip="Regains the title 17 days later", title="Cruiserweight Championship"),
    dict(result="L", date="2002-05-16", promo="WWE", type="tag",
         event="SmackDown", opponent="The Hurricane & Billy Kidman",
         stip="Triple threat; The Hurricane wins", title="Cruiserweight Championship"),
    dict(result="W", date="2003-05-18", promo="WWE", landmark=True, type="tag",
         event="Judgment Day 2003", opponent="Team Angle (Charlie Haas & Shelton Benjamin)",
         stip="Ladder match, with Eddie Guerrero", title="WWE Tag Team Championship"),
    dict(result="L", date="2003-07-03", promo="WWE", type="tag",
         event="SmackDown", opponent="Team Angle (Charlie Haas & Shelton Benjamin)",
         stip="With Eddie Guerrero; titles lost", title="WWE Tag Team Championship"),
    dict(result="W", date="2003-09-25", promo="WWE", landmark=True,
         event="SmackDown", opponent="Rey Mysterio",
         stip="Third reign begins", title="Cruiserweight Championship"),
    dict(result="W", date="2003-10-19", promo="WWE",
         event="No Mercy 2003", opponent="Rey Mysterio",
         stip="Rematch; Akio and Sakoda interfere; title retained", title="Cruiserweight Championship"),
    dict(result="L", date="2004-01-01", promo="WWE",
         event="SmackDown", opponent="Rey Mysterio",
         stip="Third reign ends", title="Cruiserweight Championship"),
    dict(result="W", date="2005-02-04", promo="WWE", landmark=True, type="tag",
         event="Saitama Super Arena", opponent="La Résistance",
         stip="With William Regal, in Japan", title="World Tag Team Championship"),
    dict(result="L", date="2005-05-01", promo="WWE", type="tag",
         event="Backlash 2005", opponent="La Résistance",
         stip="Tag team turmoil; eliminated, titles lost", title="World Tag Team Championship"),
    dict(result="L", date="2005-06-12", promo="WWE", landmark=True, type="tag",
         event="ECW One Night Stand 2005", opponent="Super Crazy & Little Guido",
         stip="Three-way dance; Super Crazy wins", title=""),
    # ---- Japan, 2006-2015
    dict(result="W", date="2006-03-05", promo="IND", type="tag",
         event="Hustle", opponent="Kohei Sato, The Monster PTA & Yoji Anjo",
         stip="Six-man debut, with Hard Gay and Shinjiro Otani", title=""),
    dict(result="L", date="2010-02-14", promo="NJPW",
         event="NJPW", opponent="Yuji Nagata",
         stip="Singles", title=""),
    dict(result="L", date="2014-02-27", promo="IND",
         event="Wrestling New Classic", opponent="StarBuck",
         stip="Title change", title="WNC Championship"),
    # ---- WWE return 2016-2017
    dict(result="W", date="2016-06-23", promo="WWE",
         event="Cruiserweight Classic", opponent="Damian Slater",
         stip="First round", title=""),
    dict(result="L", date="2016-07-14", promo="WWE",
         event="Cruiserweight Classic", opponent="Gran Metalik",
         stip="Eliminated in round two", title=""),
    dict(result="L", date="2016-12-28", promo="WWE", type="tag",
         event="NXT", opponent="#DIY",
         stip="With Akira Tozawa", title="NXT Tag Team Championship"),
    # ---- All Japan 2017-2022
    dict(result="W", date="2017-07-30", promo="AJPW", landmark=True,
         event="All Japan", opponent="Hikaru Sato",
         stip="Title change on his first challenge", title="World Junior Heavyweight Championship"),
    dict(result="L", date="2017-08-27", promo="AJPW",
         event="All Japan, Ryogoku Kokugikan", opponent="Ultimo Dragon",
         stip="First defense; title lost", title="World Junior Heavyweight Championship"),
    dict(result="L", date="2018-02-03", promo="AJPW",
         event="All Japan", opponent="Atsushi Aoki",
         stip="Second reign ends", title="World Junior Heavyweight Championship"),
    dict(result="W", date="2018-07-15", promo="AJPW", landmark=True,
         event="All Japan, Korakuen Hall", opponent="Jun Akiyama",
         stip="Title change; six defenses followed", title="Gaora TV Championship"),
    # ---- Kyushu Pro and later
    dict(result="W", date="2023-01-03", promo="IND", landmark=True,
         event="Kyushu Pro-Wrestling, Shinjuku", opponent="Kodai Nozaki",
         stip="Title change; announces he is joining", title="Kyushu Pro-Wrestling Championship"),
    dict(result="L", date="2023-02-05", promo="IND",
         event="Kyushu Pro-Wrestling", opponent="Mentai Kid",
         stip="Title change", title="Kyushu Pro-Wrestling Championship"),
    dict(result="W", date="2024-05-04", promo="IND", type="tag",
         event="NOAH Wrestle Magic 2024", opponent="Naomichi Marufuji & Hajime Ohara",
         stip="Surprise appearance, with former student Jake Lee; Buzzsaw Kick", title=""),
]

DATA = dict(
    slug="tajiri",
    name="Tajiri",
    realname="Yoshihiro Tajiri",
    epithet="The Japanese Buzzsaw",
    hook="Record, Titles & the Green Mist",
    art="tajiri",

    meta_desc=("Tajiri, the Japanese Buzzsaw: ECW Television champion, three-time WWE "
               "Cruiserweight champion, WWE Tag Team champion with Eddie Guerrero, World Tag "
               "champion with William Regal, two-time AJPW World Junior champion. Full sourced "
               "record and career, 1994 to 2026."),
    og_desc=("The Japanese Buzzsaw: the green mist, the Tarantula, the Buzzsaw Kick, Super Crazy "
             "in ECW, tea for William Regal, a lowrider with Eddie Guerrero, and three decades in "
             "Japan, all sourced."),
    tw_desc="Tajiri: ECW's Japanese Buzzsaw, three-time Cruiserweight champion, Eddie Guerrero's partner, still wrestling 32 years in.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1994",
    height_imp="5&#8242;9&#8243;",
    weight_lb="190",
    vitals_tagline="Mist, then the kick",
    support_note="Watch &middot; Read &middot; Reference",
    sp_items=[
        dict(ic="KP", title="Joining Kyushu Pro", sub="Daily Sports, in Japanese",
             tag="Read", href="https://www.daily.co.jp/ring/2024/04/11/0017529461.shtml"),
        dict(ic="TV", title="ECW TV title history", sub="WWE.com",
             tag="Visit", href="https://www.wwe.com/titlehistory/ecw-world-television-championship"),
        dict(ic="WP", title="Biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Yoshihiro_Tajiri"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="ECW TV champion &middot; 3&times; Cruiserweight champion &middot; tag champion with Eddie Guerrero and William Regal",
    hero_tag="Tamana, Kumamoto &middot; billed from Yokohama and Tokyo &middot; <em>IWA Japan &middot; CMLL "
             "&middot; Big Japan &middot; ECW &middot; WWE &middot; Hustle &middot; All Japan &middot; "
             "Kyushu Pro &middot; 1994&ndash;present</em>",
    now_label="NOW",
    now_bold="Active, Kyushu Pro-Wrestling",
    now_tail=(" &middot; full-time member since January 2023; held the promotion&rsquo;s tag title as "
              "recently as September 2025; no retirement reported as of November 9, 2026"),
    hstats=[
        dict(value="3",    x=True,  label="Cruiserweight Titles"),
        dict(value="2",    x=True,  label="AJPW World Junior Titles"),
        dict(value="2",    x=True,  label="WWE Tag Titles"),
        dict(value="1994", x=False, label="Debut Year"),
    ],
    ghost_link="From a finance office in Kumamoto to the ECW Arena and back to Kyushu",
    vlabel="Est. 1994 &middot; Tamana, Kumamoto",
    mono="T",

    # ---------------------------------------------------------------- 01 overview
    overview=[
        "<b>Tajiri</b> is the Japanese wrestler American fans remember by a color. In ECW he spat "
        "green mist into Super Crazy's eyes, hung opponents upside down in the Tarantula, and "
        "finished them with the Buzzsaw Kick, a roundhouse to the head fast enough to give him his "
        "nickname, the Japanese Buzzsaw. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">Cruiserweight Championship reigns, 2001&ndash;2004</span></span>'
        "In WWE from 2001 to 2005 he held the Light Heavyweight, United States and Cruiserweight "
        "titles, the last one three times, and won tag gold with Eddie Guerrero and with William "
        "Regal. He did most of it while barely speaking English on camera, answering in gestures "
        "and Japanese.",

        "He was born Yoshihiro Tajiri in Tamana, Kumamoto, on September 29, 1970. He worked at a "
        "finance company after university, then trained at Animal Hamaguchi's gym. He debuted for "
        "IWA Japan on September 19, 1994 and lost to Takashi Okano. Mexico came next. On July 19, "
        "1996 he beat Dr. Wagner Jr. for the CMLL World Light Heavyweight title, a reign CMLL "
        "never recognized. In Big Japan he wrestled as Aquarius, won the tag title with Ryuji "
        "Yamakawa in 1997, and became the first BJW Junior Heavyweight champion. A loss to Shinjiro "
        "Otani on January 4, 1997 still impressed New Japan's fans.",

        "Paul Heyman brought him to ECW, where he debuted on television on December 24, 1998. He "
        "beat Super Crazy at Guilty as Charged on January 10, 1999 with a dragon suplex, and the two "
        "traded wins all year, including a Japanese death match. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Apr 2000</span>'
        '<span class="pull-cap">ECW World Television champion, won in a three-way with Super Crazy and Little Guido</span></span>'
        "In April 2000 he won the ECW World Television Championship in a three-way with Super Crazy "
        "and Little Guido, then lost it to Rhino at CyberSlam on April 22. He challenged Taz and "
        "Justin Credible for the world title and lost both times. With Mikey Whipwreck as the "
        "Unholy Alliance he won the vacant tag titles at Midtown Massacre in August 2000 and lost "
        "them to the Full Blooded Italians a day later. He worked ECW's last shows in January 2001.",

        "WWE debuted him on SmackDown on May 24, 2001 as Commissioner William Regal's comedic "
        "assistant, the man who served the tea. Crowds chanted &ldquo;ECW&rdquo; for him anyway. "
        "He won the Light Heavyweight title from X-Pac on August 6, 2001, the WCW United States "
        "title from Chris Kanyon on September 10, and his first Cruiserweight title on Raw on "
        "October 22. A romance angle with Torrie Wilson made him a fan favorite in 2002. In 2003 "
        "Eddie Guerrero picked him as a partner after Chavo Guerrero was hurt, and on May 18 they "
        "beat Team Angle in a ladder match at Judgment Day for the WWE Tag Team Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Saitama</span>'
        '<span class="pull-cap">World Tag Team champion with William Regal, February 4, 2005, in Japan</span></span>'
        "He took the Cruiserweight title from Rey Mysterio that September and held it until January "
        "1, 2004. On February 4, 2005, at Saitama Super Arena, he and Regal beat La R&eacute;sistance "
        "for the World Tag Team Championship. He left WWE in December 2005.",

        "Back in Japan he joined Hustle on March 5, 2006, trained a young Kushida there, and moved "
        "on to run his own companies: SMASH from 2010 to 2012 and Wrestling New Classic after it. "
        "WWE brought him back for the 2016 Cruiserweight Classic, where he beat Damian Slater "
        "before Gran Metalik eliminated him, and he worked 205 Live into April 2017. In All Japan "
        "he won the World Junior Heavyweight Championship twice in 2017 and the Gaora TV title from "
        "Jun Akiyama in 2018. He left All Japan at the end of 2022. On January 3, 2023 he beat "
        "Kodai Nozaki for the Kyushu Pro-Wrestling Championship and signed with the Fukuoka "
        "company, where he still works. He has also written seven books, which is why Japanese "
        "fans call him the literary wrestler.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "ECW", "WWF", "WWE", "NJPW", "AJPW"],
        promo_labels={"IND": "Japan, Mexico &amp; indies", "ECW": "ECW", "WWF": "WWF",
                      "WWE": "WWE", "NJPW": "NJPW", "AJPW": "All Japan"},
        stats=[
            ("3&times;", "Cruiserweight titles"),
            ("2&times;", "WWE tag titles"),
            ("1&times;", "ECW TV title"),
            ("2&times;", "AJPW World Junior"),
            ("1994",     "Debut"),
            ("2026",     "Still active"),
        ],
        lead=("Thirty-six documented bouts and title changes from 1994 to 2024, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none was "
              "verified. Title changes whose opponent no source names are listed under "
              "Championships instead. Filter by promotion or match type, tap a column header to "
              "sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "Cruiserweight"),
            ("1&times;", "ECW Television"),
            ("2&times;", "WWE tag titles"),
            ("2&times;", "AJPW World Junior"),
        ],
        lead=("Gold on three continents across four decades, almost all of it in the junior and "
              "tag divisions. He never held a recognized world heavyweight title in a major "
              "promotion."),
        rows=[
            dict(ic="TV", name="ECW World Television Championship", count="1",
                 sub="Won April 8, 2000 per WWE.com, aired April 14 on ECW on TNN, in a three-way with "
                     "Super Crazy and Little Guido &middot; lost to Rhino at CyberSlam, April 22, 2000 "
                     "&middot; 13 days"),
            dict(ic="UA", name="ECW World Tag Team Championship", count="1",
                 sub="With Mikey Whipwreck as the Unholy Alliance &middot; won the vacant titles at "
                     "Midtown Massacre, August 2000 &middot; lost to the Full Blooded Italians a day later"),
            dict(ic="CW", name="WCW / WWE Cruiserweight Championship", count="3",
                 sub="October 22, 2001, Raw, to April 4, 2002 (Billy Kidman) &middot; April 21, 2002, "
                     "Backlash, to May 16, 2002 (The Hurricane) &middot; September 25, 2003, from Rey "
                     "Mysterio, to January 1, 2004 (Mysterio)"),
            dict(ic="LH", name="WWF Light Heavyweight Championship", count="1",
                 sub="Won from X-Pac August 6, 2001 &middot; lost in a unification match at SummerSlam, "
                     "August 19, 2001"),
            dict(ic="US", name="WCW United States Championship", count="1",
                 sub="Won from Chris Kanyon September 10, 2001 &middot; lost to Rhyno at Unforgiven, "
                     "September 23, 2001"),
            dict(ic="TT", name="WWE Tag Team Championship", count="1",
                 sub="With Eddie Guerrero &middot; ladder match win over Team Angle at Judgment Day, May "
                     "18, 2003 &middot; lost to Team Angle July 3, 2003"),
            dict(ic="WT", name="World Tag Team Championship", count="1",
                 sub="With William Regal &middot; beat La R&eacute;sistance at Saitama Super Arena, "
                     "February 4, 2005 &middot; lost to them at Backlash, May 1, 2005"),
            dict(ic="WJ", name="AJPW World Junior Heavyweight Championship", count="2",
                 sub="July 30, 2017, from Hikaru Sato &middot; lost to Ultimo Dragon August 27, 2017 "
                     "&middot; regained October 21, 2017 &middot; lost to Atsushi Aoki February 3, 2018"),
            dict(ic="GA", name="Gaora TV Championship (AJPW)", count="1",
                 sub="Beat Jun Akiyama July 15, 2018 at Korakuen Hall &middot; six defenses"),
            dict(ic="KP", name="Kyushu Pro-Wrestling Championship", count="1",
                 sub="Beat Kodai Nozaki January 3, 2023 &middot; lost to Mentai Kid February 5, 2023"),
            dict(ic="KT", name="Kyushu Pro-Wrestling Tag Team Championship", count="2",
                 sub="With Shiho, and with Yuji Nagata &middot; held as recently as September 2025"),
            dict(ic="MW", name="MLW World Middleweight Championship", count="1",
                 sub="Won at Fightland, October 2, 2021 &middot; lost to Myron Reed in January 2022"),
            dict(ic="WN", name="WNC Championship", count="1",
                 sub="Won August 8 (sources split between 2012 and 2013) &middot; lost to StarBuck "
                     "February 27, 2014"),
            dict(ic="W1", name="Wrestle-1 titles", count="2",
                 sub="EWP Intercontinental, May 16, 2015 &middot; UWA World Trios with Kaz Hayashi and "
                     "Minoru Tanaka, January 31, 2016"),
            dict(ic="BJ", name="Big Japan titles", count="2",
                 sub="BJW Tag Team with Ryuji Yamakawa, July 23, 1997 &middot; first BJW Junior "
                     "Heavyweight champion, stripped when he left"),
            dict(ic="CZ", name="CZW World Heavyweight Championship", count="1",
                 sub="Won from Nick Berk February 28, 2001 and lost to Zandig the same night"),
            dict(ic="MX", name="CMLL World Light Heavyweight Championship", count="1",
                 sub="Beat Dr. Wagner Jr. July 19, 1996, lost July 27 &middot; never recognized by CMLL"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Partners, bosses and the men he answered to with gestures.",
        cards=[
            dict(era="ECW &middot; 2000",
                 name="The Unholy Alliance",
                 members="Tajiri, Mikey Whipwreck",
                 desc="Won the vacant ECW tag titles at Midtown Massacre in August 2000 and lost them "
                      "to the Full Blooded Italians a day later. They failed to win them back at "
                      "Anarchy Rulz and November to Remember."),
            dict(era="WWF &middot; 2001 &middot; WWE &middot; 2005",
                 name="With William Regal",
                 members="Tajiri, William Regal",
                 desc="First the commissioner's tea-serving assistant on his May 2001 debut, then his "
                      "partner. They won the World Tag Team Championship from La R&eacute;sistance in "
                      "Saitama on February 4, 2005."),
            dict(era="WWE &middot; 2003",
                 name="With Eddie Guerrero",
                 members="Tajiri, Eddie Guerrero",
                 desc="Eddie chose him after Chavo Guerrero was injured. They beat Team Angle in a "
                      "ladder match at Judgment Day on May 18, 2003 for the WWE Tag Team Championship "
                      "and held it until July 3."),
            dict(era="WWE &middot; 2003",
                 name="Kyo Dai",
                 members="Tajiri, Akio, Sakoda",
                 desc="Akio and Sakoda helped him keep the Cruiserweight title against Rey Mysterio at "
                      "No Mercy 2003. The group split after Tajiri refused a proposal to play Japanese "
                      "gangsters."),
            dict(era="Hustle &middot; 2006&ndash;2009",
                 name="Hustle Army, then the Monster Army",
                 members="The babyface Hustle Army, then Monster General and Monster K's Monster Army",
                 desc="He started with the babyface Hustle Army and was hypnotized by Yinling into "
                      "the Monster Army. Hustle folded in October 2009."),
            dict(era="SMASH &middot; 2010",
                 name="Tanasuma",
                 members="Tajiri, Hiroshi Tanahashi, Kushida",
                 desc="A unit with his G1 Climax 2009 rival and the student he trained in Hustle."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for most of it. The character changed around the kick.",
        cards=[
            dict(mono="YT", era="IWA Japan &middot; 1994&ndash;1995", name="Yoshihiro Tajiri",
                 desc="The rookie from Animal Hamaguchi's gym. Magazines called his early matches "
                      "weak, and he went to Mexico to fix that."),
            dict(mono="AQ", era="Big Japan &middot; 1996&ndash;1998", name="Aquarius",
                 desc="His Big Japan name. Tag champion with Ryuji Yamakawa and the first BJW Junior "
                      "Heavyweight champion."),
            dict(mono="JB", era="ECW &middot; 1998&ndash;2001", name="The Japanese Buzzsaw",
                 desc="A heel modeled on the Great Muta: green mist, the Tarantula, the Buzzsaw Kick, "
                      "and a colder, crueler way of working."),
            dict(mono="TJ", era="WWF/WWE &middot; 2001&ndash;2005", name="Tajiri",
                 desc="Regal's assistant, Torrie Wilson's boyfriend, Eddie Guerrero's partner and a "
                      "three-time Cruiserweight champion who answered in Japanese."),
            dict(mono="HB", era="Hustle &middot; 2006&ndash;2009", name="Hustle Buzzsaw",
                 desc="A comedic, crude character in the Hustle Army and then the Monster Army."),
            dict(mono="BW", era="2003&ndash;present", name="The literary wrestler",
                 desc="Bungo Wrestler, the nickname for an author of seven books, from a 2003 memoir "
                      "to a 2025 book about finding happiness in regional wrestling."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="IWA Japan to the ECW Arena to Kyushu, thirty-two years and counting.",
        rows=[
            dict(year="1994", title="Debut",
                 desc="Loses to Takashi Okano for IWA Japan on September 19."),
            dict(year="1996", title="Mexico and a WWF tryout",
                 desc="First WWF enhancement match April 22. Beats Dr. Wagner Jr. for the CMLL World "
                      "Light Heavyweight title on July 19, a reign CMLL never recognized."),
            dict(year="1997", title="Big Japan",
                 desc="Loses to Shinjiro Otani on January 4, works Best of the Super Juniors IV, and "
                      "wins the BJW tag title with Ryuji Yamakawa on July 23."),
            dict(year="1998", title="ECW",
                 desc="Debuts on Hardcore TV on December 24 after Paul Heyman scouts him in Mexico."),
            dict(year="1999", title="Super Crazy",
                 desc="Beats Super Crazy at Guilty as Charged on January 10, then trades wins with him "
                      "all year. Loses a world title match to Taz at Heat Wave on July 18."),
            dict(year="2000", title="TV champion, tag champion",
                 desc="Wins the TV title in a three-way with Super Crazy and Little Guido in April and "
                      "loses it to Rhino on April 22. Wins the tag titles with Mikey Whipwreck in August."),
            dict(year="2001", title="ECW closes, WWF opens",
                 desc="Works ECW's last shows in January. Debuts on SmackDown May 24 as Regal's "
                      "assistant, then wins the Light Heavyweight, United States and Cruiserweight titles "
                      "by October 22."),
            dict(year="2002", title="Kidman and The Hurricane",
                 desc="Loses the Cruiserweight title to Billy Kidman April 4, takes it back at Backlash "
                      "April 21, and loses it to The Hurricane May 16. Starts a romance angle with "
                      "Torrie Wilson."),
            dict(year="2003", title="Eddie Guerrero's partner",
                 desc="Wins the WWE Tag Team Championship with Eddie Guerrero in a Judgment Day ladder "
                      "match on May 18. Takes the Cruiserweight title from Rey Mysterio on September 25."),
            dict(year="2004", title="Rhyno",
                 desc="Loses the Cruiserweight title to Mysterio on January 1. Teams with Rhyno until a "
                      "failed World Tag title try at Unforgiven."),
            dict(year="2005", title="Saitama, then home",
                 desc="Wins the World Tag Team Championship with William Regal in Saitama on February 4 "
                      "and loses it at Backlash on May 1. Loses to Super Crazy at ECW One Night Stand on "
                      "June 12. Leaves WWE in December."),
            dict(year="2006", title="Hustle",
                 desc="Debuts March 5. Also returns for one night at ECW One Night Stand 2006, teaming "
                      "with Super Crazy against the Full Blooded Italians."),
            dict(year="2009", title="G1 Climax",
                 desc="Feuds with Hiroshi Tanahashi in New Japan. Hustle folds in October."),
            dict(year="2010", title="SMASH",
                 desc="Founds SMASH and wins the FCF Finnish Heavyweight title. Loses to Yuji Nagata in "
                      "New Japan on February 14."),
            dict(year="2012", title="Wrestling New Classic",
                 desc="SMASH runs its last show March 14. He founds Wrestling New Classic in April."),
            dict(year="2014", title="Wrestle-1",
                 desc="Loses the WNC title to StarBuck February 27 and joins Wrestle-1 on July 1."),
            dict(year="2016", title="Cruiserweight Classic",
                 desc="Beats Damian Slater, loses to Gran Metalik, and joins the WWE cruiserweight "
                      "division."),
            dict(year="2017", title="205 Live, then All Japan",
                 desc="Debuts on 205 Live January 3; his WWE exit is announced April 22. Wins the AJPW "
                      "World Junior title July 30, loses it August 27, regains it October 21."),
            dict(year="2018", title="Gaora TV champion",
                 desc="Loses the junior title to Atsushi Aoki February 3. Beats Jun Akiyama for the "
                      "Gaora TV title July 15 and wins the Jr. Tag Battle of Glory with Koji Iwamoto."),
            dict(year="2021", title="Signed by All Japan; MLW gold",
                 desc="All Japan announces him as a signed member January 2. Wins the MLW World "
                      "Middleweight title at Fightland on October 2."),
            dict(year="2022", title="Leaves All Japan",
                 desc="Departure announced December 8 with Jake Lee and Izanagi; his last match is "
                      "set for December 25."),
            dict(year="2023", title="Kyushu Pro-Wrestling",
                 desc="Beats Kodai Nozaki for the Kyushu Pro title January 3 and joins the company."),
            dict(year="2024", title="Thirty years",
                 desc="Teams with Jake Lee at NOAH Wrestle Magic on May 4 and marks 30 years in the "
                      "ring in September."),
            dict(year="2025", title="The ECW trio, reunited",
                 desc="Reunites with Super Crazy and Little Guido at GCW in New York, works NJPW "
                      "Wrestling Dontaku in May, and holds the Kyushu Pro tag title in September."),
            dict(year="2026", title="Still in Kyushu",
                 desc="Active with Kyushu Pro-Wrestling as last reported; in February he recalled "
                      "going four months unpaid in ECW."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who took the mist.",
        cards=[
            dict(name="Super Crazy",
                 desc="His ECW measuring stick. Tajiri beat him at Guilty as Charged 1999, traded wins "
                      "all year, met him in a Japanese death match, and took the TV title in their 2000 "
                      "three-way. Super Crazy won their One Night Stand 2005 three-way. They teamed at "
                      "One Night Stand 2006 and again at GCW in 2025."),
            dict(name="Little Guido",
                 desc="A 1999 singles feud, the third man in the TV title three-way, and the third man "
                      "again at One Night Stand 2005. His FBI took the tag titles from Tajiri in 2000 "
                      "and beat him again in 2006."),
            dict(name="Rey Mysterio",
                 desc="Tajiri took the Cruiserweight title from him on September 25, 2003, kept it at "
                      "No Mercy with help from Akio and Sakoda, and lost it back on January 1, 2004."),
            dict(name="Billy Kidman",
                 desc="Took the Cruiserweight title from Tajiri on April 4, 2002. Tajiri won it back at "
                      "Backlash 17 days later, then lost it in a triple threat Kidman was in."),
            dict(name="Rhyno",
                 desc="Beat him for the ECW TV title at CyberSlam 2000 and for the WCW United States "
                      "title at Unforgiven 2001. In 2004 they were partners."),
            dict(name="Hiroshi Tanahashi",
                 desc="His G1 Climax 2009 opponent in New Japan, then his partner in the SMASH unit "
                      "Tanasuma in 2010."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Books &amp; Media",
        lead="The literary wrestler has published more books than most wrestlers have read.",
        rows=[
            dict(when="2003", title="TAJIRI the Japanese Buzzsaw", kind="Book",
                 desc="His first book, from Magazine House, written during his WWE run."),
            dict(when="2006", title="Tajiri's Wrestling Wanderings", kind="Book",
                 desc="TAJIRIのプロレス放浪記, from Baseball Magazine Sha."),
            dict(when="2019", title="What Wrestlers Show the Audience", kind="Book",
                 desc="プロレスラーは観客に何を見せているのか, from Soshisha. Pixiv cites it for his "
                      "account of leaving WWE."),
            dict(when="2021&ndash;22", title="Pro Wrestling Midnight Express", kind="Books",
                 desc="Two travel books from Tokuma Shoten about wrestlers as touring entertainers, "
                      "the second titled War and Pro Wrestling."),
            dict(when="2023", title="The Boy and the Ring Crew", kind="Book",
                 desc="少年とリング屋, from East Press."),
            dict(when="2025", title="The Taste of Pro Wrestling", kind="Book",
                 desc="プロレスの味わい, published March 12, 2025 by Nishinippon Shimbun, about coming "
                      "home to regional wrestling."),
            dict(when="2026", title="Tokyo Sports blog", kind="Column",
                 desc="Fightful reported on February 28, 2026 that he recalled going four months "
                      "unpaid in ECW."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("3",  "Cruiserweight reigns"),
            ("5",  "WWE-era titles held"),
            ("7",  "Books published"),
        ],
        rows=[
            dict(name="Three WWE singles titles in 77 days",
                 sub="Light Heavyweight (August 6, 2001), WCW United States (September 10) and "
                     "Cruiserweight (October 22)."),
            dict(name="WWE Tag Team champion with Eddie Guerrero",
                 sub="Ladder match over Team Angle, Judgment Day, May 18, 2003."),
            dict(name="World Tag Team champion in Japan",
                 sub="With William Regal at Saitama Super Arena, February 4, 2005."),
            dict(name="ECW World Television champion",
                 sub="April 2000, in a three-way with Super Crazy and Little Guido."),
            dict(name="Two-time AJPW World Junior Heavyweight champion",
                 sub="Won on his first challenge, July 30, 2017; regained October 21, 2017."),
            dict(name="PWI 500 No. 23",
                 sub="Pro Wrestling Illustrated, 2002."),
            dict(name="Tokyo Sports Special Award",
                 sub="2001."),
            dict(name="Founded two promotions",
                 sub="SMASH (2010) and Wrestling New Classic (2012)."),
            dict(name="Thirty years in the ring",
                 sub="Debuted September 19, 1994; marked his 30th anniversary in September 2024."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Pixiv credits him "
                  "with inventing the handspring back elbow, a single-source claim this page does not "
                  "adopt."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Yoshihiro_Tajiri"),
        dict(k="WWE.com", v="ECW World Television title history",
             href="https://www.wwe.com/titlehistory/ecw-world-television-championship"),
        dict(k="Wikipedia", v="CyberSlam 2000", href="https://en.wikipedia.org/wiki/CyberSlam_(2000)"),
        dict(k="Wikipedia", v="Guilty as Charged 1999", href="https://en.wikipedia.org/wiki/Guilty_as_Charged_(1999)"),
        dict(k="Wrestling Inc", v="Still wrestling, October 2025",
             href="https://www.wrestlinginc.com/1987236/famous-2000s-wrestler-tajiri-dominates-ring-today"),
        dict(k="POST Wrestling", v="Leaving All Japan, December 2022", href="https://www.postwrestling.com/?p=65032"),
        dict(k="Daily Sports", v="Joining Kyushu Pro (Japanese)",
             href="https://www.daily.co.jp/ring/2024/04/11/0017529461.shtml"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/tajiri.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Tajiri's real name?",
            a="Yoshihiro Tajiri. He was born September 29, 1970 in Tamana, Kumamoto, Japan, and "
              "debuted under his real name for IWA Japan in 1994.",
            q_ld="What is Tajiri's real name?",
            a_ld="Tajiri's real name is Yoshihiro Tajiri. He was born on September 29, 1970 in "
                 "Tamana, Kumamoto, Japan, and debuted for IWA Japan on September 19, 1994."),
        dict(
            q="What is Tajiri's green mist?",
            a="Water mixed with green food coloring that he sprays into an opponent's face, who sells "
              "it as blinding. He took it from the Great Muta. His usual pattern is mist while the "
              "referee is distracted, then the Buzzsaw Kick.",
            q_ld="What is Tajiri's green mist?",
            a_ld="Tajiri's green mist, also called Asian mist, is water and green food coloring he "
                 "sprays into an opponent's face. He adopted it from the Great Muta and often follows "
                 "it with his finisher, the Buzzsaw Kick."),
        dict(
            q="Why is Tajiri called the Japanese Buzzsaw?",
            a="For the Buzzsaw Kick, a high-speed roundhouse kick to the head. He took the name in "
              "ECW, where it came with a crueler heel character built around the mist and the "
              "Tarantula.",
            q_ld="Why is Tajiri called the Japanese Buzzsaw?",
            a_ld="Tajiri is called the Japanese Buzzsaw after his finishing move, the Buzzsaw Kick, a "
                 "high-speed roundhouse kick to the head. He adopted the nickname in ECW."),
        dict(
            q="Did Tajiri win the ECW Television Championship?",
            a="Yes, once. He won it in a three-way with Super Crazy and Little Guido in April 2000 "
              "(WWE.com dates it April 8; it aired April 14) and lost it to Rhino at CyberSlam on "
              "April 22, 2000.",
            q_ld="Did Tajiri win the ECW World Television Championship?",
            a_ld="Yes. Tajiri won the ECW World Television Championship once, in a three-way dance "
                 "with Super Crazy and Little Guido in April 2000, and lost it to Rhino at CyberSlam "
                 "on April 22, 2000."),
        dict(
            q="How many times was Tajiri Cruiserweight Champion?",
            a="Three. He won it on Raw on October 22, 2001, again from Billy Kidman at Backlash on "
              "April 21, 2002, and from Rey Mysterio on September 25, 2003, holding that last reign "
              "until January 1, 2004.",
            q_ld="How many times was Tajiri WWE Cruiserweight Champion?",
            a_ld="Tajiri held the WCW and WWE Cruiserweight Championship three times: from October "
                 "22, 2001, from April 21, 2002 at Backlash, and from September 25, 2003 to January "
                 "1, 2004."),
        dict(
            q="Did Tajiri team with Eddie Guerrero?",
            a="Yes. Eddie picked him after Chavo Guerrero was injured in 2003. They beat Team Angle in "
              "a ladder match at Judgment Day on May 18, 2003 for the WWE Tag Team Championship and "
              "lost it back to them on July 3.",
            q_ld="Did Tajiri win the WWE Tag Team Championship with Eddie Guerrero?",
            a_ld="Yes. Tajiri and Eddie Guerrero beat Team Angle, Charlie Haas and Shelton Benjamin, "
                 "in a ladder match at WWE Judgment Day on May 18, 2003 to win the WWE Tag Team "
                 "Championship. They lost it to Team Angle on July 3, 2003."),
        dict(
            q="What was Tajiri's role with William Regal?",
            a="He debuted on SmackDown on May 24, 2001 as Commissioner Regal's comedic assistant. "
              "Years later they became partners and won the World Tag Team Championship from La "
              "R&eacute;sistance in Saitama, Japan on February 4, 2005.",
            q_ld="What was Tajiri's relationship with William Regal in WWE?",
            a_ld="Tajiri debuted in the WWF on May 24, 2001 as William Regal's comedic assistant. In "
                 "2005 they teamed up and won the World Tag Team Championship from La Resistance at "
                 "Saitama Super Arena on February 4, 2005."),
        dict(
            q="Why did Tajiri leave WWE in 2005?",
            a="He left in December 2005 and said he wanted more time with his wife and family in "
              "Japan. In a 2019 book he wrote that Eddie Guerrero's death was not the main "
              "reason.",
            q_ld="Why did Tajiri leave WWE in 2005?",
            a_ld="Tajiri left WWE in December 2005, citing a wish to spend more time with his wife and "
                 "family in Japan. In a 2019 book he said Eddie Guerrero's death was not the main "
                 "reason for his departure."),
        dict(
            q="Did Tajiri return to WWE?",
            a="Yes. He entered the 2016 Cruiserweight Classic, beat Damian Slater, and was eliminated "
              "by Gran Metalik. He joined 205 Live on January 3, 2017, and his departure was announced "
              "on April 22, 2017.",
            q_ld="Did Tajiri return to WWE after 2005?",
            a_ld="Yes. Tajiri competed in WWE's 2016 Cruiserweight Classic, beating Damian Slater "
                 "before losing to Gran Metalik, and wrestled on 205 Live from January 2017 until his "
                 "departure was announced on April 22, 2017."),
        dict(
            q="Where does Tajiri wrestle in 2026?",
            a="Kyushu Pro-Wrestling, based in Fukuoka, where he has been a full-time member since "
              "January 2023. He held its tag title as recently as September 2025, and no retirement "
              "had been reported as of November 9, 2026.",
            q_ld="Where does Tajiri wrestle in 2026?",
            a_ld="As of November 9, 2026, Tajiri was last reported as a full-time member of Kyushu "
                 "Pro-Wrestling in Fukuoka, Japan, which he joined in January 2023. No retirement had "
                 "been reported."),
        dict(
            q="Did Tajiri hold titles in All Japan?",
            a="Yes. He won the World Junior Heavyweight Championship twice in 2017, the Gaora TV "
              "Championship from Jun Akiyama on July 15, 2018, and the 2018 Jr. Tag Battle of Glory "
              "with Koji Iwamoto.",
            q_ld="What titles did Tajiri win in All Japan Pro Wrestling?",
            a_ld="In All Japan Pro Wrestling, Tajiri won the World Junior Heavyweight Championship "
                 "twice in 2017, the Gaora TV Championship in July 2018, and the 2018 Jr. Tag Battle "
                 "of Glory with Koji Iwamoto."),
        dict(
            q="Who is Tajiri married to?",
            a="Former wrestler Tomoe Shintani, according to Japanese Wikipedia.",
            q_ld="Who is Tajiri married to?",
            a_ld="According to Japanese Wikipedia, Tajiri is married to former professional wrestler "
                 "Tomoe Shintani."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Yoshihiro Tajiri", sub="田尻 義博"),
        dict(label="Born", value="September 29, 1970",
             sub="Tamana, Kumamoto, Japan &middot; age 56"),
        dict(label="Billed from", value="Yokohama &middot; Tokyo", sub="per Wikipedia"),
        dict(label="Height", value="5&#8242;9&#8243;", sub="175 cm, as billed"),
        dict(label="Weight", value="190 lb", sub="86 kg, as billed"),
        dict(label="Trained by", value="Animal Hamaguchi &middot; Great Kojika &middot; El Texano",
             sub="Wikipedia also lists Kendo Nagasaki, Miguel P&eacute;rez and Silver King"),
        dict(label="Debut", value="September 19, 1994", sub="IWA Japan, lost to Takashi Okano"),
        dict(label="ECW debut", value="December 24, 1998", sub="Hardcore TV"),
        dict(label="WWF debut", value="May 24, 2001", sub="SmackDown, as Regal's assistant"),
        dict(label="Finisher", value="Buzzsaw Kick", sub="roundhouse kick to the head"),
        dict(label="Signatures", value="Green mist &middot; Tarantula",
             sub="the Tarantula is a rope-hung Boston crab, broken before five"),
        dict(label="Promotion", value="Kyushu Pro-Wrestling", sub="since January 2023"),
        dict(label="Also known as", value="The Japanese Buzzsaw &middot; Aquarius"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1970-09-29",
    bornplace="Tamana, Kumamoto, Japan",
    nationality="Japan",
    height_cm=175,
    weight_kg=86,
    ld=dict(
        alternateName=["Yoshihiro Tajiri", "The Japanese Buzzsaw", "Aquarius", "TAJIRI"],
        award=["ECW World Television Championship (1 reign, 2000)",
               "ECW World Tag Team Championship (1 reign, with Mikey Whipwreck, 2000)",
               "WCW/WWE Cruiserweight Championship (3 reigns, 2001-2004)",
               "WWF Light Heavyweight Championship (1 reign, 2001)",
               "WCW United States Championship (1 reign, 2001)",
               "WWE Tag Team Championship (1 reign, with Eddie Guerrero, 2003)",
               "World Tag Team Championship (1 reign, with William Regal, 2005)",
               "AJPW World Junior Heavyweight Championship (2 reigns, 2017-2018)",
               "Gaora TV Championship (1 reign, 2018)",
               "MLW World Middleweight Championship (1 reign, 2021)",
               "Kyushu Pro-Wrestling Championship (1 reign, 2023)",
               "Kyushu Pro-Wrestling Tag Team Championship (2 reigns)",
               "PWI 500 No. 23 (2002)",
               "Tokyo Sports Special Award (2001)"],
        knowsAbout=["Professional wrestling", "Extreme Championship Wrestling", "WWE",
                    "All Japan Pro Wrestling", "Kyushu Pro-Wrestling", "Wrestling promotion"],
        description="Tajiri (Yoshihiro Tajiri) is a Japanese professional wrestler known as the "
                    "Japanese Buzzsaw. He debuted for IWA Japan in 1994, wrestled in Mexico and Big "
                    "Japan, and became an ECW star known for the green mist, winning the ECW World "
                    "Television Championship in 2000. In WWE from 2001 to 2005 he held the "
                    "Cruiserweight Championship three times and won tag titles with Eddie Guerrero "
                    "and William Regal. He later wrestled for Hustle, founded SMASH and Wrestling New "
                    "Classic, returned to WWE in 2016, won the AJPW World Junior Heavyweight "
                    "Championship twice, and has wrestled for Kyushu Pro-Wrestling since 2023.",
        sameAs=["https://en.wikipedia.org/wiki/Yoshihiro_Tajiri"],
    ),
)
