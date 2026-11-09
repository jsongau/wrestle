# -*- coding: utf-8 -*-
"""Vader (Leon White) - dossier data.

Built from data/vader.md (web-verified November 9, 2026). Sources: Wikipedia (Vader; the IWGP
tag, WCW World and WCW United States title lists; the Triple Crown and Champion Carnival pages;
the event pages for Great American Bash 1990 and 1992, SuperBrawl III, Halloween Havoc 1993,
Starrcade 1993 and 1994, SuperBrawl V, Bash at the Beach 1995, Royal Rumble 1996 and 1997,
WrestleMania XII, SummerSlam 1996, WrestleMania 13, Canadian Stampede, Over the Edge 1998; WWE
Hall of Fame 2022; the Meltzer five-star list), Wrestling-Titles.com (IWGP heavyweight and tag
histories), WWE.com (2022 induction; the 2016 Stan Hansen induction), University of Colorado
Athletics, Prowrestling.net, PWInsider, POST Wrestling, TJR Wrestling, Wrestling Inc and Fightful.

Memorial page. Leon White died June 18, 2018, at 63, after a month in hospital with pneumonia,
following heart surgery that March. The place of death differs between sources (Denver per
Wikipedia, Dallas per the University of Colorado) and is deliberately not published.

Harvest audit: the old page claimed two IWGP reigns (1987, 1989), an AWA world title (1990), a
1994 WCW title reign, a SuperBrawl II title win over Sting, and a Starrcade 1993 "defense" against
Ric Flair. All wrong and corrected (three IWGP reigns from 1989; he lost to Hansen for the AWA
title; reigns began 1992, 1992, 1993; Flair won at Starrcade). Its 756-289 record and method
breakdown were placeholders and are gone.

Deliberate omissions:
  * No career win-loss total. None is published or verifiable.
  * No walk-out theme band. No entrance-theme title with a streaming link was verified.
  * No social links in the identity bar. The @itsvadertime account belonged to a man who has died.
  * No "Right Now" pulse. Legacy items live in the career, media and FAQ sections.
  * The Munich ear match (March 16, 1994) has no record row: the result was not verified. It is
    covered in the overview, rivalries, career and FAQ.
  * No AWA row: the Hansen title challenge is undated in every source found.

Generator notes: phrases like "CWA World Heavyweight" are written as "world title" because the
autolinker maps the bare phrase "World Heavyweight Championship" to WWE's current title page.
"""

ROWS = [
    dict(result="W", date="1987-12-27", promo="NJPW", landmark=True,
         event="Year End in Kokugikan, Sumo Hall, Tokyo", opponent="Antonio Inoki",
         stip="New Japan debut, under three minutes. The crowd riots", title=""),
    dict(result="L", date="1988-05-08", promo="NJPW",
         event="New Japan, Tokyo", opponent="Tatsumi Fujinami",
         stip="Disqualification. Fujinami wins the vacant title", title="IWGP Heavyweight Championship"),
    dict(result="L", date="1988-06-26", promo="NJPW",
         event="New Japan", opponent="Tatsumi Fujinami",
         stip="Rematch. His first pinfall loss in New Japan", title=""),
    dict(result="W", date="1989-04-24", promo="NJPW", landmark=True,
         event="Battle Satellite, Tokyo Dome", opponent="Shinya Hashimoto",
         stip="Eight-man tournament final, Lou Thesz refereeing. First non-Japanese champion",
         title="IWGP Heavyweight Championship"),
    dict(result="L", date="1989-05-25", promo="NJPW",
         event="New Japan", opponent="Salman Hashimikov",
         stip="Singles. The first reign ends after a month", title="IWGP Heavyweight Championship"),
    dict(result="W", date="1989-08-10", promo="NJPW", landmark=True,
         event="New Japan, Tokyo", opponent="Riki Choshu",
         stip="Singles. Second reign, just over a year", title="IWGP Heavyweight Championship"),
    dict(result="W", date="1989-11-12", promo="MEX",
         event="UWA, Mexico", opponent="El Canek",
         stip="Singles", title="UWA World Heavyweight title"),
    dict(result="D", date="1990-02-10", promo="NJPW",
         event="Super Fight in Tokyo Dome", opponent="Stan Hansen",
         stip="Double count-out. Vader works through a severe eye injury", title=""),
    dict(result="W", date="1990-07-07", promo="WCW",
         event="Great American Bash, Baltimore", opponent="Tom Zenk",
         stip="WCW debut, 2:16", title=""),
    dict(result="L", date="1990-08-19", promo="NJPW",
         event="New Japan, Tokyo", opponent="Riki Choshu",
         stip="Singles", title="IWGP Heavyweight Championship"),
    dict(result="L", date="1990-12-09", promo="MEX",
         event="UWA, Mexico", opponent="El Canek",
         stip="Singles", title="UWA World Heavyweight title"),
    dict(result="W", date="1991-01-17", promo="NJPW", landmark=True,
         event="New Japan, Yokohama", opponent="Tatsumi Fujinami",
         stip="Singles. Third reign", title="IWGP Heavyweight Championship"),
    dict(result="L", date="1991-03-04", promo="NJPW",
         event="New Japan, Hiroshima", opponent="Tatsumi Fujinami",
         stip="Singles", title="IWGP Heavyweight Championship"),
    dict(result="L", date="1991-08-09", promo="NJPW", landmark=True,
         event="G1 Climax 1991", opponent="Keiji Mutoh",
         stip="Tournament match, cradle at 13:54. Five stars from Meltzer", title=""),
    dict(result="W", date="1992-03-01", promo="NJPW", landmark=True, type="tag",
         event="NJPW 20th Anniversary Show, Yokohama", opponent="Hiroshi Hase & Keiji Mutoh",
         stip="With Bam Bam Bigelow as Big, Bad and Dangerous", title="IWGP Tag Team Championship"),
    dict(result="L", date="1992-06-26", promo="NJPW", type="tag",
         event="Masters of Wrestling, Tokyo", opponent="The Steiner Brothers",
         stip="With Bam Bam Bigelow. The reign ends at 117 days", title="IWGP Tag Team Championship"),
    dict(result="W", date="1992-07-12", promo="WCW", landmark=True,
         event="Great American Bash, Albany, Georgia", opponent="Sting",
         stip="Singles, 17:17. First WCW world title", title="WCW World Heavyweight Championship"),
    dict(result="L", date="1992-08-02", promo="WCW",
         event="WCW Main Event taping, Baltimore", opponent="Ron Simmons",
         stip="Simmons replaces the injured Sting. Aired August 16", title="WCW World Heavyweight Championship"),
    dict(result="W", date="1992-12-30", promo="WCW",
         event="House show, Baltimore", opponent="Ron Simmons",
         stip="Second reign", title="WCW World Heavyweight Championship"),
    dict(result="W", date="1993-02-21", promo="WCW", landmark=True,
         event="SuperBrawl III, Asheville", opponent="Sting",
         stip="White Castle of Fear strap match, 20:54. Non-title", title=""),
    dict(result="L", date="1993-03-11", promo="WCW",
         event="House show, London", opponent="Sting",
         stip="Singles", title="WCW World Heavyweight Championship"),
    dict(result="W", date="1993-03-17", promo="WCW",
         event="House show, Dublin", opponent="Sting",
         stip="Third reign, six days later. Lasts 285 days", title="WCW World Heavyweight Championship"),
    dict(result="L", date="1993-05-23", promo="WCW",
         event="Slamboree, Atlanta", opponent="Davey Boy Smith",
         stip="Disqualification for a chair. Title retained", title="WCW World Heavyweight Championship"),
    dict(result="W", date="1993-10-24", promo="WCW", landmark=True,
         event="Halloween Havoc, New Orleans", opponent="Cactus Jack",
         stip="Texas Death match, 15:59, with Harley Race's cattle prod", title=""),
    dict(result="L", date="1993-12-27", promo="WCW", landmark=True,
         event="Starrcade, Charlotte", opponent="Ric Flair",
         stip="Flair's career against the title. Roll-up", title="WCW World Heavyweight Championship"),
    dict(result="L", date="1994-05-22", promo="WCW",
         event="Slamboree, Philadelphia", opponent="Sting",
         stip="For the vacant WCW International world title", title=""),
    dict(result="W", date="1994-12-27", promo="WCW", landmark=True,
         event="Starrcade, Nashville", opponent="Jim Duggan",
         stip="Singles. Held until he is stripped April 23, 1995", title="WCW United States Heavyweight title"),
    dict(result="L", date="1995-02-19", promo="WCW",
         event="SuperBrawl V, Baltimore", opponent="Hulk Hogan",
         stip="Disqualification after Ric Flair interferes, 15:09", title="WCW World Heavyweight Championship"),
    dict(result="L", date="1995-07-16", promo="WCW",
         event="Bash at the Beach, Huntington Beach", opponent="Hulk Hogan",
         stip="Steel cage, 13:23. Hogan escapes", title="WCW World Heavyweight Championship"),
    dict(result="L", date="1996-01-21", promo="WWF", landmark=True, type="tag",
         event="Royal Rumble, Fresno", opponent="The 1996 Royal Rumble field",
         stip="WWF debut. Four eliminations before Shawn Michaels throws him out", title=""),
    dict(result="W", date="1996-03-31", promo="WWF", type="tag",
         event="WrestleMania XII, Anaheim", opponent="Yokozuna, Ahmed Johnson & Jake Roberts",
         stip="With Owen Hart and the British Bulldog. Vader Bomb on Roberts, 13:08", title=""),
    dict(result="L", date="1996-08-18", promo="WWF", landmark=True,
         event="SummerSlam, Cleveland", opponent="Shawn Michaels",
         stip="Two restarts after a count-out and a DQ. Moonsault, 22:58", title="WWF Championship"),
    dict(result="W", date="1997-01-19", promo="WWF",
         event="Royal Rumble, San Antonio", opponent="The Undertaker",
         stip="Paul Bearer interferes, 13:19", title=""),
    dict(result="D", date="1997-03-23", promo="WWF", type="tag",
         event="WrestleMania 13, Rosemont", opponent="Owen Hart & British Bulldog",
         stip="With Mankind. Double count-out, 16:08", title="WWF Tag Team Championship"),
    dict(result="L", date="1997-07-06", promo="WWF",
         event="Canadian Stampede, Calgary", opponent="The Undertaker",
         stip="Tombstone", title="WWF Championship"),
    dict(result="L", date="1997-11-09", promo="WWF", type="tag",
         event="Survivor Series, Montreal", opponent="Team Canada",
         stip="Team USA elimination match. The Bulldog pins him for the win", title=""),
    dict(result="L", date="1998-05-31", promo="WWF", landmark=True,
         event="Over the Edge, Milwaukee", opponent="Kane",
         stip="Mask vs mask. Vader is unmasked", title=""),
    dict(result="L", date="1998-10-11", promo="WWF",
         event="Sunday Night Heat", opponent="Edge",
         stip="His last televised WWF match", title=""),
    dict(result="W", date="1999-03-06", promo="AJPW", landmark=True,
         event="Excite Series, Tokyo", opponent="Akira Taue",
         stip="For the vacant title", title="Triple Crown Heavyweight title"),
    dict(result="W", date="1999-04-16", promo="AJPW", landmark=True,
         event="Champion Carnival 1999 final", opponent="Kenta Kobashi",
         stip="Wins the tournament in his first try. Dated to the tour's last night", title=""),
    dict(result="L", date="1999-05-02", promo="AJPW",
         event="Giant Baba memorial show, Tokyo", opponent="Mitsuharu Misawa",
         stip="The first reign ends at 57 days", title="Triple Crown Heavyweight title"),
    dict(result="W", date="1999-10-30", promo="AJPW",
         event="October Giant Series, Tokyo", opponent="Mitsuharu Misawa",
         stip="Second reign, 120 days", title="Triple Crown Heavyweight title"),
    dict(result="L", date="2000-02-27", promo="AJPW",
         event="Excite Series, Tokyo", opponent="Kenta Kobashi",
         stip="Singles", title="Triple Crown Heavyweight title"),
    dict(result="W", date="2001-10-19", promo="NOAH", type="tag",
         event="Pro Wrestling Noah", opponent="Jun Akiyama & Akitoshi Saito",
         stip="With 2 Cold Scorpio. Tournament final", title="GHC Tag Team title"),
    dict(result="L", date="2001-11-30", promo="NOAH", type="tag",
         event="Pro Wrestling Noah", opponent="Mitsuharu Misawa & Yoshinari Ogawa",
         stip="With 2 Cold Scorpio", title="GHC Tag Team title"),
    dict(result="L", date="2001-12-09", promo="NOAH",
         event="Pro Wrestling Noah", opponent="Jun Akiyama",
         stip="Submission", title="GHC Heavyweight title"),
    dict(result="W", date="2012-06-11", promo="WWE",
         event="Raw", opponent="Heath Slater",
         stip="One-night return", title=""),
]

DATA = dict(
    slug="vader",
    name="Vader",
    realname="Leon Allen White",
    epithet="The Mastodon",
    hook="Record & Legacy",
    art="vader",

    meta_desc=("Vader (Leon White), 1955-2018: three IWGP Heavyweight reigns, three WCW World "
               "Heavyweight reigns, two Triple Crowns, the 1987 Sumo Hall riot, Sting, Cactus "
               "Jack, SummerSlam 1996, and the 2022 WWE Hall of Fame."),
    og_desc=("A Colorado All-American and Rams draft pick who became Big Van Vader: world champion "
             "in New Japan, WCW, All Japan, Europe and Mexico. He died June 18, 2018, at 63, and "
             "entered the WWE Hall of Fame in 2022."),
    tw_desc="Vader, 1955-2018: IWGP, WCW and Triple Crown champion, WWE Hall of Fame 2022.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1985",
    height_imp="6&#8242;5&#8243;",
    weight_lb="450",
    world_titles="8",
    vitals_tagline="Vader Time",
    support_note="Read &middot; Watch &middot; Remember",
    sp_items=[
        dict(ic="HOF", title="WWE Hall of Fame 2022", sub="The induction announcement on WWE.com",
             tag="Read", href="https://www.wwe.com/shows/wwe-hall-of-fame/article/vader-to-be-inducted-into-the-wwe-hall-of-fame-class-of-2022"),
        dict(ic="CU", title="University of Colorado", sub="The CU Athletics obituary, June 2018",
             tag="Read", href="https://cubuffs.com/news/2018/6/20/cu-football-pro-wrestling-great-leon-white-passes-away.aspx"),
        dict(ic="WP", title="Full biography", sub="Wikipedia, with the full title list",
             tag="Read", href="https://en.wikipedia.org/wiki/Vader_(wrestler)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Big Van Vader &middot; Super Vader &middot; The Man They Call Vader",
    hero_tag="Boulder, Colorado &middot; <em>New Japan &middot; WCW &middot; WWF &middot; All Japan &middot; 1985&ndash;2017</em>",
    now_label="1955&ndash;2018",
    now_bold="Died June 18, 2018, at 63",
    now_tail=(" &middot; after a month in hospital with pneumonia &middot; inducted into the WWE "
              "Hall of Fame by his son Jesse in 2022"),
    hstats=[
        dict(value="3", x=True,  label="IWGP Heavyweight reigns"),
        dict(value="3", x=True,  label="WCW World Heavyweight reigns"),
        dict(value="2", x=True,  label="Triple Crown reigns"),
        dict(value="2022", x=False, label="WWE Hall of Fame"),
    ],
    ghost_link="From Boulder to Sumo Hall to the Hall of Fame",
    vlabel="Est. 1985 &middot; Boulder, Colorado",
    mono="V",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Vader</b> was born Leon Allen White on May 14, 1955, in Lynwood, California, and was a "
        "football player first. At the University of Colorado he lettered at guard, tackle and "
        "center, and in 1977 he was a first-team All-American at center. The Los Angeles Rams "
        "drafted him in the third round in 1978. Knee trouble kept him off the field, and a "
        "ruptured patella ended his football career. He trained to wrestle under Brad Rheingans, "
        "debuted in 1985, and got his first national exposure in the AWA as Leon “Baby "
        "Bull” White, where he challenged Stan Hansen for the AWA title and lost.",

        '<span class="pull" aria-hidden="true"><span class="pull-fig">1987</span>'
        '<span class="pull-cap">December 27, Sumo Hall: the debut that got New Japan barred from '
        'the building until February 1989</span></span>'
        "Japan made him. Giant Baba traded his All Japan contract to New Japan, which put him under "
        "a black mask as Big Van Vader. On December 27, 1987, at Sumo Hall in Tokyo, he beat "
        "Antonio Inoki in under three minutes, minutes after Inoki had wrestled Riki Choshu. The "
        "crowd rioted, and New Japan was barred from the building until February 22, 1989. On April "
        "24, 1989, he beat Shinya Hashimoto in a one-night tournament final at the Tokyo Dome to "
        "become the first non-Japanese IWGP Heavyweight Champion. He won the title twice more, from "
        "Choshu in August 1989 and from Tatsumi Fujinami in January 1991. With Bam Bam Bigelow he "
        "held the IWGP Tag Team Championship from March 1, 1992 until the Steiner Brothers took it "
        "on June 26. Over the same years he held the CWA world title three times in Austria and "
        "Germany and the UWA world title in Mexico.",

        '<span class="pull" aria-hidden="true"><span class="pull-fig">377</span>'
        '<span class="pull-cap">days as WCW World Heavyweight Champion, across three reigns in '
        '1992 and 1993</span></span>'
        "In WCW, managed by Harley Race, he won the WCW World Heavyweight Championship from Sting at "
        "the Great American Bash on July 12, 1992. He lost it to Ron Simmons, won it back that "
        "December, traded it with Sting over six days in March 1993, and held it until Ric Flair "
        "beat him at Starrcade on December 27, 1993. His series with Cactus Jack was as violent as "
        "anything WCW aired. During a WCW tour match in Munich on March 16, 1994, Mick Foley’s "
        "head was caught in the ropes and most of his right ear was torn off. Vader won the United "
        "States title from Jim Duggan at Starrcade 1994 and left WCW in 1995 after a backstage fight "
        "with Paul Orndorff.",

        "The WWF brought him in at the 1996 Royal Rumble as Vader, with Jim Cornette. He challenged "
        "Shawn Michaels for the WWF Championship at SummerSlam on August 18, 1996, beat the "
        "Undertaker at the 1997 Royal Rumble, and lost a mask vs mask match to Kane at Over the "
        "Edge in 1998. He went back to Japan and won the All Japan Triple Crown twice in 1999, plus "
        "the Champion Carnival, then worked for Pro Wrestling Noah until 2003. He revealed a "
        "congestive heart failure diagnosis in 2016 and wrestled his last match on August 26, "
        "2017. Leon White died on June 18, 2018, at 63, after a month in hospital with pneumonia. "
        "He had heart surgery that March. WWE inducted him into its Hall of Fame on April 1, 2022, "
        "in Dallas, and his son Jesse White made the induction.",

        "One correction. The old version of this page credited Vader with an AWA world title in "
        "1990, two IWGP reigns in 1987 and 1989, and a WCW title win over Sting at SuperBrawl II. "
        "None of that is right. He lost his AWA title shot to Stan Hansen. He never held the IWGP "
        "title in 1987; his three reigns began in April 1989, August 1989 and January 1991. His first "
        "WCW title came at the Great American Bash in July 1992. The old page also listed his "
        "Starrcade 1993 match with Ric Flair as a win. Flair won it and took the title.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["NJPW", "MEX", "WCW", "WWF", "AJPW", "NOAH", "WWE"],
        promo_labels={"NJPW": "New Japan", "MEX": "Mexico", "WCW": "WCW", "WWF": "WWF",
                      "AJPW": "All Japan", "NOAH": "Noah", "WWE": "WWE"},
        stats=[
            ("3&times;", "IWGP Heavyweight"),
            ("3&times;", "WCW World Heavyweight"),
            ("2&times;", "Triple Crown"),
            ("377",      "Days as WCW champion"),
            ("1999",     "Champion Carnival"),
            ("5.0",      "vs Mutoh, G1 1991"),
        ],
        lead=("Forty-seven documented bouts, from the 1987 Sumo Hall debut to a one-night WWE "
              "return in 2012. Every world title change he was part of is here, in four countries, "
              "with the PPV matches that defined him. This is a selected ledger, not a career "
              "count. No verified win&ndash;loss total exists, and none is published. The Munich "
              "match with Cactus Jack has no row because its result is not verified. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the reputation rests on. Only the Mutoh match carries a verified "
                    "Wrestling Observer grade. Where the rating shows a dash, no grade was "
                    "verified, so none is claimed."),
    signature=[
        dict(rating="5.0", event="G1 Climax 1991, New Japan", opponent="Keiji Mutoh",
             stip="Tournament match. Meltzer’s five stars"),
        dict(rating="&mdash;", event="Great American Bash 1992, Albany", opponent="Sting",
             stip="First WCW World Heavyweight title"),
        dict(rating="&mdash;", event="SuperBrawl III 1993, Asheville", opponent="Sting",
             stip="White Castle of Fear strap match"),
        dict(rating="&mdash;", event="Halloween Havoc 1993, New Orleans", opponent="Cactus Jack",
             stip="Texas Death match"),
        dict(rating="&mdash;", event="SummerSlam 1996, Cleveland", opponent="Shawn Michaels",
             stip="WWF Championship, two restarts"),
        dict(rating="&mdash;", event="Sumo Hall 1987, Tokyo", opponent="Antonio Inoki",
             stip="The debut that started a riot"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "IWGP Heavyweight"),
            ("3&times;", "WCW World Heavyweight"),
            ("2&times;", "Triple Crown"),
            ("3&times;", "CWA world"),
        ],
        lead=("World titles on three continents, plus tag gold in New Japan, All Japan and Noah. "
              "Dates come from the published title histories. The CWA dates rest on a single "
              "source."),
        rows=[
            dict(ic="I", name="IWGP Heavyweight Championship", count="3",
                 sub="April 24, 1989, Tokyo Dome tournament final over Shinya Hashimoto, the first "
                     "non-Japanese champion; lost to Salman Hashimikov May 25 &middot; August 10, "
                     "1989, def. Riki Choshu; lost to Choshu August 19, 1990 &middot; January 17, "
                     "1991, def. Tatsumi Fujinami in Yokohama; lost to Fujinami March 4, 1991"),
            dict(ic="W", name="WCW World Heavyweight Championship", count="3",
                 sub="July 12, 1992, def. Sting at the Great American Bash, 21 days &middot; "
                     "December 30, 1992, def. Ron Simmons, 71 days &middot; March 17, 1993, def. "
                     "Sting in Dublin, 285 days, until Ric Flair won it at Starrcade on December 27"),
            dict(ic="T", name="Triple Crown Heavyweight title, All Japan", count="2",
                 sub="March 6, 1999, def. Akira Taue for the vacant title; lost to Mitsuharu "
                     "Misawa May 2 &middot; October 30, 1999, def. Misawa; lost to Kenta Kobashi "
                     "February 27, 2000"),
            dict(ic="C", name="CWA world title, Austria and Germany", count="3",
                 sub="Won from Otto Wanz March 22, 1987 and August 21, 1989 in Vienna, then the "
                     "vacant title from Rambo; the last reign ended July 6, 1991 in Graz. He was "
                     "also the first CWA Intercontinental champion"),
            dict(ic="M", name="UWA world title, Mexico", count="1",
                 sub="November 12, 1989, def. El Canek; lost to Canek December 9, 1990"),
            dict(ic="U", name="UWFi world title", count="1",
                 sub="Won through the 1994 Best of the World tournament; lost to Nobuhiko Takada "
                     "April 20, 1995"),
            dict(ic="S", name="WCW United States Heavyweight title", count="1",
                 sub="December 27, 1994, def. Jim Duggan at Starrcade in Nashville; stripped April "
                     "23, 1995"),
            dict(ic="T", name="IWGP Tag Team Championship", count="1",
                 sub="With Bam Bam Bigelow: March 1, 1992 from Hiroshi Hase and Keiji Mutoh, 117 "
                     "days, lost to the Steiner Brothers June 26, 1992"),
            dict(ic="T", name="AJPW World Tag Team and GHC Tag Team titles", count="2",
                 sub="With Steve Williams, February 20, 2000 &middot; With 2 Cold Scorpio in Noah, "
                     "October 19 to November 30, 2001"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=("Vader mostly worked alone, behind a manager. These are the partners and corners "
              "that mattered."),
        cards=[
            dict(era="New Japan &middot; 1987",
                 name="Takeshi’s Puroresu Gundan",
                 members="Big Van Vader, fronted by comedian Takeshi Kitano",
                 desc=("The stable that introduced him at Sumo Hall on December 27, 1987. The riot "
                       "that followed his win over Antonio Inoki got New Japan barred from the "
                       "building for more than a year.")),
            dict(era="New Japan &middot; 1992",
                 name="Big, Bad and Dangerous",
                 members="Big Van Vader, Bam Bam Bigelow",
                 desc=("IWGP Tag Team Champions for 117 days from March 1, 1992. The Steiner "
                       "Brothers ended the reign in Tokyo on June 26.")),
            dict(era="WCW &middot; 1992&ndash;1994",
                 name="With Harley Race",
                 members="Big Van Vader, managed by Harley Race",
                 desc=("Race managed him through his WCW title years. His cattle "
                       "prod decided the Halloween Havoc 1993 Texas Death match with Cactus Jack. "
                       "Race left WCW in January 1995 after a car crash.")),
            dict(era="WWF &middot; 1996&ndash;1997",
                 name="Camp Cornette",
                 members="Vader, Owen Hart, British Bulldog, with Jim Cornette",
                 desc=("Cornette brought him into the WWF. The three won the WrestleMania XII "
                       "six-man on March 31, 1996, with Vader pinning Jake Roberts.")),
            dict(era="WWF &middot; 1997",
                 name="With Paul Bearer and Mankind",
                 members="Vader, Mankind, with Paul Bearer",
                 desc=("Bearer helped him beat the Undertaker at the 1997 Royal Rumble and became "
                       "his manager. He and Mankind fought Owen Hart and the Bulldog to a double "
                       "count-out for the tag titles at WrestleMania 13.")),
            dict(era="All Japan &middot; 1998",
                 name="With Stan Hansen",
                 members="Vader, Stan Hansen",
                 desc=("Finalists in the 1998 World’s Strongest Tag Determination League and "
                       "Tokyo Sports’ Best Tag Team of 1998. Vader later inducted Hansen into "
                       "the WWE Hall of Fame, on April 2, 2016.")),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Five names in thirty years, on four continents.",
        cards=[
            dict(mono="BB", era="AWA &middot; 1985&ndash;1986", name="Baby Bull",
                 desc=("Leon “Baby Bull” White, later Bull Power. The football "
                       "lineman turned heavyweight who came up short against Stan Hansen.")),
            dict(mono="BV", era="New Japan, WCW &middot; 1987&ndash;1995", name="Big Van Vader",
                 desc=("The black mask, the Vader Bomb and the Vader Sault moonsault. "
                       "Champion in New Japan, Europe, Mexico and WCW, and the Wrestling "
                       "Observer’s 1993 Wrestler of the Year.")),
            dict(mono="SV", era="UWFi &middot; 1993&ndash;1995", name="Super Vader",
                 desc=("The shoot-style version. He won the 1994 Best of the World tournament and "
                       "the UWFi title, and lost it to Nobuhiko Takada in April 1995.")),
            dict(mono="V", era="WWF &middot; 1996&ndash;1998", name="The Man They Call Vader",
                 desc=("The WWF billing, from the Rocky Mountains, with Jim Cornette and then Paul "
                       "Bearer. The run ended with the mask lost to Kane at Over the Edge in 1998.")),
            dict(mono="V", era="All Japan, Noah &middot; 1998&ndash;2003", name="Vader",
                 desc=("Back in Japan as a two-time Triple Crown champion, 1999 Champion Carnival "
                       "winner and GHC tag champion with 2 Cold Scorpio.")),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From the offensive line in Boulder to Sumo Hall, WCW, the WWF and back to Tokyo.",
        rows=[
            dict(year="1977", title="All-American at Colorado",
                 desc="First-team All-American center and first-team All-Big Eight as a senior."),
            dict(year="1978", title="Drafted by the Rams",
                 desc=("The Los Angeles Rams take him in the third round. Knee injuries and a "
                       "ruptured patella end his football career.")),
            dict(year="1985", title="Debut, and the AWA",
                 desc="Trained by Brad Rheingans. Works the AWA as Baby Bull and challenges Stan Hansen."),
            dict(year="1987", title="CWA champion, and Sumo Hall",
                 desc=("Wins the CWA world title from Otto Wanz on March 22. Beats Antonio Inoki "
                       "on December 27 in his New Japan debut, and the crowd riots.")),
            dict(year="1989", title="First non-Japanese IWGP champion",
                 desc=("Wins the Tokyo Dome tournament on April 24, loses to Salman Hashimikov on "
                       "May 25, and wins the title back from Riki Choshu on August 10. UWA title in "
                       "Mexico on November 12.")),
            dict(year="1990", title="Hansen, and WCW",
                 desc=("Double count-out with Stan Hansen at the Tokyo Dome on February 10. WCW "
                       "debut at the Great American Bash on July 7. Loses the IWGP title to Choshu "
                       "on August 19.")),
            dict(year="1991", title="Third IWGP reign",
                 desc=("Beats Tatsumi Fujinami on January 17 and loses to him on March 4. The G1 "
                       "Climax match with Keiji Mutoh gets five stars from Dave Meltzer.")),
            dict(year="1992", title="Tag gold, then the WCW title",
                 desc=("IWGP tag champion with Bam Bam Bigelow from March 1 to June 26. Beats Sting "
                       "for the WCW World title on July 12, loses it to Ron Simmons, and wins it back "
                       "on December 30.")),
            dict(year="1993", title="Wrestler of the Year",
                 desc=("Strap match win over Sting at SuperBrawl III. Trades the title with Sting in "
                       "March. Texas Death match with Cactus Jack at Halloween Havoc. Loses to Ric "
                       "Flair at Starrcade on December 27.")),
            dict(year="1994", title="Munich, and the US title",
                 desc=("Mick Foley loses most of his right ear in their match in Munich on March 16. "
                       "Beats Jim Duggan for the US title at Starrcade.")),
            dict(year="1995", title="Hogan, then out",
                 desc=("Loses to Hulk Hogan at SuperBrawl V and in a cage at Bash at the Beach. "
                       "Stripped of the US title in April. Leaves WCW after a fight with Paul "
                       "Orndorff.")),
            dict(year="1996", title="The WWF",
                 desc=("Debuts in the Royal Rumble on January 21. Wins at WrestleMania XII. Loses "
                       "the WWF title match to Shawn Michaels at SummerSlam on August 18.")),
            dict(year="1997", title="Undertaker and Mankind",
                 desc=("Beats the Undertaker at the Royal Rumble, draws with Mankind at "
                       "WrestleMania 13, and loses to the Undertaker for the title at Canadian "
                       "Stampede on July 6.")),
            dict(year="1998", title="Unmasked, and gone",
                 desc=("Loses the mask to Kane at Over the Edge on May 31. Last televised WWF match "
                       "on October 11. Joins All Japan.")),
            dict(year="1999", title="Triple Crown, twice",
                 desc=("Beats Akira Taue on March 6, wins the Champion Carnival, loses to Mitsuharu "
                       "Misawa on May 2, and beats Misawa for the title on October 30.")),
            dict(year="2001", title="Noah",
                 desc=("GHC tag champion with 2 Cold Scorpio from October 19. Loses a GHC "
                       "Heavyweight title match to Jun Akiyama on December 9.")),
            dict(year="2016", title="Hansen’s inductor",
                 desc=("Inducts Stan Hansen into the WWE Hall of Fame on April 2. Reveals a "
                       "congestive heart failure diagnosis.")),
            dict(year="2017", title="Last match",
                 desc="Wrestles for the last time on August 26, for Top Rope Promotions."),
            dict(year="2018", title="June 18",
                 desc=("Dies at 63 after a month in hospital with pneumonia. His son Jesse "
                       "announces it.")),
            dict(year="2022", title="WWE Hall of Fame",
                 desc="Inducted posthumously on April 1 in Dallas. Jesse White makes the induction."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Sting first. Then the men who took the worst of it, and the legends who beat him.",
        cards=[
            dict(name="Sting",
                 desc=("The WCW series that made both men. Vader took the title from Sting at the "
                       "1992 Great American Bash, beat him in the SuperBrawl III strap match, "
                       "traded the title with him in London and Dublin in March 1993, and lost to "
                       "him at Slamboree 1994.")),
            dict(name="Mick Foley",
                 desc=("As Cactus Jack, Foley took a powerbomb onto the concrete in April 1993 and "
                       "a concussion with it, lost a Texas Death match at Halloween Havoc 1993, and "
                       "lost most of his right ear in their match in Munich on March 16, 1994.")),
            dict(name="Ric Flair",
                 desc=("Starrcade 1993 in Charlotte, Flair’s career against Vader’s "
                       "title. Flair won with a roll-up and ended the 285-day reign.")),
            dict(name="Hulk Hogan",
                 desc=("Hogan kept the WCW title against him twice in 1995: by disqualification at "
                       "SuperBrawl V and by escaping the cage at Bash at the Beach.")),
            dict(name="Shawn Michaels",
                 desc=("Michaels eliminated him from the 1996 Royal Rumble, then beat him at "
                       "SummerSlam 1996 after Vader won by count-out and by DQ and Jim Cornette "
                       "had the match restarted both times.")),
            dict(name="The Undertaker",
                 desc=("Vader beat him at the 1997 Royal Rumble with Paul Bearer’s help and "
                       "lost to him for the WWF Championship at Canadian Stampede in July.")),
            dict(name="Kane",
                 desc=("Kane beat him at No Way Out of Texas in 1998 and again at Over the Edge on "
                       "May 31, 1998, in a mask vs mask match that ended with Vader unmasked.")),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Memory",
        lead="Film, television, games and the Hall of Fame. Verified entries only.",
        rows=[
            dict(when="1995", title="Fist of the North Star", kind="Film",
                 desc="Plays Goliath in the live-action adaptation."),
            dict(when="1995&ndash;1996", title="Boy Meets World", kind="TV",
                 desc="Three episodes as Frankie Stecchino Sr."),
            dict(when="1996", title="Baywatch", kind="TV",
                 desc="Appears as himself."),
            dict(when="1998", title="Hitman Hart: Wrestling with Shadows", kind="Film",
                 desc="Appears as himself in the Bret Hart documentary."),
            dict(when="1990s&ndash;2020s", title="Video games", kind="Games",
                 desc=("Playable in WCW Wrestling, WCW SuperBrawl Wrestling and WWF In Your House, "
                       "and in WWE games from SmackDown vs. Raw 2009 through WWE 2K25.")),
            dict(when="2022", title="WWE Hall of Fame", kind="Tribute",
                 desc=("Inducted posthumously on April 1, 2022, at the American Airlines Center in "
                       "Dallas. His son Jesse White made the induction.")),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The honors and firsts the sources support.",
        stats=[
            ("8",    "World title reigns"),
            ("3",    "Continents with a world title"),
            ("1993", "Observer Wrestler of the Year"),
        ],
        rows=[
            dict(name="First non-Japanese IWGP Heavyweight Champion",
                 sub="April 24, 1989, at the Tokyo Dome, beating Shinya Hashimoto in the tournament final."),
            dict(name="World champion in the US, Japan, Europe and Mexico",
                 sub=("IWGP, Triple Crown and UWFi in Japan; WCW in the US; CWA in Austria and "
                      "Germany; UWA in Mexico.")),
            dict(name="Wrestling Observer Wrestler of the Year, 1993",
                 sub="The Vader Sault won the Observer's Best Wrestling Maneuver award the same year."),
            dict(name="Five stars against Keiji Mutoh",
                 sub="The G1 Climax 1991 match is on Dave Meltzer's five-star list."),
            dict(name="1999 Champion Carnival winner",
                 sub="Won in his first appearance, beating Kenta Kobashi in the final."),
            dict(name="All-American lineman",
                 sub="First-team All-American center at Colorado in 1977, drafted by the Rams in 1978."),
            dict(name="Two Halls of Fame",
                 sub="Wrestling Observer Hall of Fame (1996) and WWE Hall of Fame (2022)."),
        ],
        footnote=("The world-title count adds three IWGP, three WCW and two Triple Crown reigns. "
                  "The CWA, UWA and UWFi world titles are listed in Championships and not counted "
                  "in it. No career win-loss total is published because none can be verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Vader_(wrestler)"),
        dict(k="WWE.com", v="Hall of Fame 2022",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/article/vader-to-be-inducted-into-the-wwe-hall-of-fame-class-of-2022"),
        dict(k="CU Athletics", v="Obituary, June 2018",
             href="https://cubuffs.com/news/2018/6/20/cu-football-pro-wrestling-great-leon-white-passes-away.aspx"),
        dict(k="Wrestling-Titles", v="IWGP Heavyweight history",
             href="https://www.wrestling-titles.com/japan/newjapan/iwgp-h.html"),
        dict(k="Wikipedia", v="WCW World Heavyweight Champions",
             href="https://en.wikipedia.org/wiki/List_of_WCW_World_Heavyweight_Champions"),
        dict(k="Wikipedia", v="SummerSlam 1996", href="https://en.wikipedia.org/wiki/SummerSlam_(1996)"),
        dict(k="Prowrestling.net", v="Death report, June 2018",
             href="https://prowrestling.net/site/2018/06/20/leon-vader-white-dead-at-age-63/"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="When did Vader die?",
            a=("Leon White died on <b>June 18, 2018</b>, at 63. He had spent about a month in "
               "hospital with pneumonia, after heart surgery that March, and had disclosed a "
               "congestive heart failure diagnosis in 2016. His son Jesse announced the death and "
               "wrote that his father’s heart “had enough.”"),
            q_ld="When did Vader die?",
            a_ld=("Vader, Leon White, died on June 18, 2018, at age 63, after about a month in "
                  "hospital with pneumonia. He had heart surgery in March 2018. His son Jesse "
                  "White announced his death.")),
        dict(
            q="Is Vader in the WWE Hall of Fame?",
            a=("Yes. WWE announced in March 2022 that he would be inducted posthumously, and the "
               "ceremony was held on April 1, 2022, at the American Airlines Center in Dallas. His "
               "son Jesse White made the induction. He was already in the Wrestling Observer Hall "
               "of Fame, from 1996."),
            q_ld="Is Vader in the WWE Hall of Fame?",
            a_ld=("Yes. Vader was posthumously inducted into the WWE Hall of Fame Class of 2022 on "
                  "April 1, 2022, in Dallas, Texas. His son Jesse White inducted him. He entered "
                  "the Wrestling Observer Hall of Fame in 1996.")),
        dict(
            q="How many world titles did Vader win?",
            a=("Three IWGP Heavyweight Championships (1989, 1989, 1991), three WCW World "
               "Heavyweight Championships (1992, 1992, 1993) and two All Japan Triple Crowns "
               "(both 1999). He also held the CWA world title three times, the UWA world title in "
               "Mexico and the UWFi title."),
            q_ld="How many world titles did Vader win?",
            a_ld=("Vader won the IWGP Heavyweight Championship three times, the WCW World "
                  "Heavyweight Championship three times and the AJPW Triple Crown Heavyweight "
                  "Championship twice. He also held the CWA, UWA and UWFi world titles.")),
        dict(
            q="Did Vader play in the NFL?",
            a=("He was drafted by the Los Angeles Rams in the third round of the 1978 NFL Draft, "
               "out of the University of Colorado, where he was a first-team All-American center. "
               "Sources differ on whether he ever played a regular-season down. Wikipedia says knee "
               "injuries kept him on injured reserve; the CU obituary says he played two seasons. "
               "A ruptured patella ended his career."),
            q_ld="Did Vader play in the NFL?",
            a_ld=("Leon White was drafted by the Los Angeles Rams in the third round of the 1978 NFL "
                  "Draft after an All-American career at center for the University of Colorado. "
                  "Knee injuries, including a ruptured patella, ended his football career. Sources "
                  "differ on whether he played in a regular-season game.")),
        dict(
            q="What happened at Vader’s New Japan debut?",
            a=("On December 27, 1987, at Sumo Hall in Tokyo, Big Van Vader beat Antonio Inoki in "
               "under three minutes, right after Inoki’s match with Riki Choshu. Fans rioted, "
               "and New Japan was barred from the building until February 22, 1989."),
            q_ld="What happened at Vader's New Japan debut?",
            a_ld=("At Vader's New Japan Pro-Wrestling debut on December 27, 1987, at Sumo Hall in "
                  "Tokyo, he beat Antonio Inoki in under three minutes. The crowd rioted, and New "
                  "Japan was barred from the venue until February 22, 1989.")),
        dict(
            q="How did Mick Foley lose his ear against Vader?",
            a=("In a WCW tour match in Munich on March 16, 1994, Foley, as Cactus Jack, got his "
               "head caught between the ring ropes, which had been pulled very tight. Most of his "
               "right ear was torn off. The match continued. Foley has said he remembers the date as "
               "March 14; a fan recording is dated March 16."),
            q_ld="How did Mick Foley lose his ear against Vader?",
            a_ld=("During a WCW match against Vader in Munich, Germany, in March 1994, Mick Foley's "
                  "head was caught in tightened ring ropes and most of his right ear was torn off. "
                  "The date is usually given as March 16, 1994.")),
        dict(
            q="Who beat Vader at SummerSlam 1996?",
            a=("Shawn Michaels, on August 18, 1996, in Cleveland, to keep the WWF Championship. "
               "Vader won first by count-out and then by disqualification, but Jim Cornette had the "
               "match restarted both times because the title changes only on a pin or submission. "
               "Michaels won with a moonsault after 22:58."),
            q_ld="Who beat Vader at SummerSlam 1996?",
            a_ld=("Shawn Michaels beat Vader at SummerSlam on August 18, 1996, in Cleveland, Ohio, "
                  "to retain the WWF Championship after two restarts.")),
        dict(
            q="Who was Vader’s tag partner in New Japan?",
            a=("Bam Bam Bigelow. As Big, Bad and Dangerous they won the IWGP Tag Team Championship "
               "from Hiroshi Hase and Keiji Mutoh on March 1, 1992, and held it 117 days until the "
               "Steiner Brothers beat them in Tokyo on June 26, 1992."),
            q_ld="Who was Vader's tag partner in New Japan?",
            a_ld=("Vader teamed with Bam Bam Bigelow as Big, Bad and Dangerous. They held the IWGP "
                  "Tag Team Championship from March 1 to June 26, 1992, losing it to the Steiner "
                  "Brothers.")),
        dict(
            q="Who is Vader’s son?",
            a=("Jesse White, born in 1986. He wrestled in WWE’s developmental system as Jake "
               "Carter from 2011 until his release on September 16, 2013, and inducted his father "
               "into the WWE Hall of Fame in 2022."),
            q_ld="Who is Vader's son?",
            a_ld=("Vader's son is Jesse White, who wrestled in WWE developmental as Jake Carter from "
                  "2011 to 2013 and inducted his father into the WWE Hall of Fame in 2022.")),
        dict(
            q="Why did Vader leave WCW?",
            a=("He was let go in 1995 after a backstage fight with Paul Orndorff. He arrived in the "
               "WWF at the Royal Rumble in January 1996."),
            q_ld="Why did Vader leave WCW?",
            a_ld=("Vader left WCW in 1995 after a backstage fight with Paul Orndorff, and debuted in "
                  "the WWF at the 1996 Royal Rumble.")),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Leon Allen White"),
        dict(label="Born", value="May 14, 1955", sub="Lynwood, California"),
        dict(label="Died", value="June 18, 2018",
             sub="age 63 &middot; after a month in hospital with pneumonia &middot; sources differ on the city"),
        dict(label="Billed from", value="Boulder, Colorado", sub="also billed from the Rocky Mountains"),
        dict(label="Height", value="6&#8242;5&#8243;", sub="196 cm, billed"),
        dict(label="Weight", value="450 lb", sub="204 kg, billed"),
        dict(label="College", value="University of Colorado",
             sub="first-team All-American center, 1977"),
        dict(label="NFL", value="Los Angeles Rams", sub="third round, 1978 draft"),
        dict(label="Debut", value="1985", sub="trained by Brad Rheingans"),
        dict(label="Finishers", value="Vader Bomb &middot; Vader Sault"),
        dict(label="Family", value="Son Jesse White", sub="wrestled as Jake Carter in WWE developmental"),
        dict(label="Hall of Fame", value="WWE, 2022", sub="Wrestling Observer, 1996"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1955-05-14",
    bornplace="Lynwood, California, United States",
    nationality="United States",
    alumni="University of Colorado",
    height_cm=196,
    weight_kg=204,
    ld=dict(
        alternateName=["Leon White", "Leon Allen White", "Big Van Vader", "Super Vader",
                       "Baby Bull", "Bull Power"],
        award=["IWGP Heavyweight Championship (3 reigns)",
               "WCW World Heavyweight Championship (3 reigns)",
               "Triple Crown Heavyweight Championship (2 reigns)",
               "IWGP Tag Team Championship (1 reign, with Bam Bam Bigelow)",
               "WCW United States Heavyweight Championship (1 reign)",
               "Champion Carnival (1999)",
               "Wrestling Observer Wrestler of the Year (1993)",
               "Wrestling Observer Hall of Fame (1996)",
               "WWE Hall of Fame (2022)"],
        knowsAbout=["Professional wrestling", "New Japan Pro-Wrestling", "World Championship Wrestling",
                    "WWF", "All Japan Pro Wrestling", "American football"],
        description=("Vader, born Leon Allen White in Lynwood, California, was an American "
                     "professional wrestler and former University of Colorado All-American "
                     "drafted by the Los Angeles Rams. He held the IWGP Heavyweight Championship "
                     "three times, the WCW World Heavyweight Championship three times and the AJPW "
                     "Triple Crown twice. He died on June 18, 2018, and was inducted into the WWE "
                     "Hall of Fame in 2022."),
        sameAs=["https://en.wikipedia.org/wiki/Vader_(wrestler)"],
    ),
)
