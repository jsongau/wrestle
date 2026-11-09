# -*- coding: utf-8 -*-
"""Molly Holly - dossier data.

Compiled November 9, 2026, from data/molly-holly.md (every fact there carries a
URL). New page: no earlier Wrestle Lore page existed to harvest. She is a WWE
Hall of Famer (Class of 2021) and, as of the latest report found (Wrestling Inc,
March 29, 2026), a full-time WWE backstage producer. Her last match was the
January 29, 2022 Royal Rumble. Nothing about her 2026 activity beyond those
reports is stated.

Deliberate omissions:
  * No Signature section. No Wrestling Observer or Cagematch rating for any of
    her matches was verified.
  * No walk-out band. Her entrance theme's title and credits were not
    confirmed in an opened source.
  * No weight. WWE.com's profile lists none.
  * No social links. No official account was verified.
  * No career win-loss total. The table is a highlight set.
  * The Survivor Series 2000 six-person tag, the January 2006 Northern IMPACT
    return and the 2018 Evolution battle royal are in the prose only: result or
    day not confirmed.
  * Wikipedia says she pinned Stacy Keibler three times in late 2004. Wrestle
    Lore's Keibler file records Keibler beating her on September 20 and October
    4, 2004. The "three times" claim is not printed.
  * Her 2024 divorce is in the .md and kept off the page.
"""

ROWS = [
    # ---- Independents
    dict(result="W", date="1998-08-21", promo="IND",
         event="NDW", opponent="Malia Hosaka",
         stip="Singles, title change", title="NDW Women's Championship"),
    dict(result="L", date="1998-08-22", promo="IND",
         event="NDW", opponent="Malia Hosaka",
         stip="Loses the title back the next day", title="NDW Women's Championship"),
    # ---- WWF / WWE
    dict(result="W", date="2000-11-16", promo="WWE", landmark=True,
         event="SmackDown", opponent="Trish Stratus",
         stip="Singles, ten days after her Raw debut with the Holly Cousins", title=""),
    dict(result="W", date="2001-08-20", promo="WWE", type="tag",
         event="Raw", opponent="Ivory, Stacy Keibler & Torrie Wilson",
         stip="Six-woman tag, with Jacqueline and Lita", title=""),
    dict(result="L", date="2001-11-03", promo="WWE", type="tag",
         event="Rebellion", opponent="Lita & Torrie Wilson",
         stip="Tag, as Mighty Molly with Stacy Keibler; Trish Stratus refereed", title=""),
    dict(result="L", date="2001-11-18", promo="WWE", type="tag",
         event="Survivor Series", opponent="Trish Stratus, Jazz, Jacqueline, Ivory & Lita",
         stip="Six-pack challenge for the vacant title, won by Trish Stratus",
         title="WWF Women's Championship"),
    dict(result="W", date="2002-03-17", promo="WWE", landmark=True,
         event="WrestleMania X8", opponent="The Hurricane",
         stip="24/7 rule; hit her own partner with a frying pan", title="WWF Hardcore Championship"),
    dict(result="L", date="2002-03-17", promo="WWE",
         event="WrestleMania X8", opponent="Christian",
         stip="24/7 rule, about an hour later; a door slammed into her face",
         title="WWF Hardcore Championship"),
    dict(result="W", date="2002-06-23", promo="WWE", landmark=True,
         event="King of the Ring", opponent="Trish Stratus",
         stip="Pinfall with a handful of tights, Columbus; her first Women's title",
         title="WWE Women's Championship"),
    dict(result="W", date="2002-07-09", promo="WWE",
         event="SmackDown (aired July 11)", opponent="Torrie Wilson",
         stip="Singles in Atlantic City; sources differ on whether the title was at stake",
         title=""),
    dict(result="W", date="2002-07-15", promo="WWE",
         event="Raw", opponent="Trish Stratus",
         stip="Title retained", title="WWE Women's Championship"),
    dict(result="L", date="2002-09-22", promo="WWE", landmark=True,
         event="Unforgiven", opponent="Trish Stratus",
         stip="Los Angeles; ends a 91-day reign", title="WWE Women's Championship"),
    dict(result="L", date="2003-06-30", promo="WWE", type="tag",
         event="Raw", opponent="Seven-woman battle royal",
         stip="Buffalo; won by Gail Kim", title="WWE Women's Championship"),
    dict(result="W", date="2003-07-28", promo="WWE", landmark=True,
         event="Raw", opponent="Gail Kim",
         stip="Colorado Springs; her second title, held 210 days", title="WWE Women's Championship"),
    dict(result="W", date="2003-11-16", promo="WWE",
         event="Survivor Series", opponent="Lita",
         stip="Title retained", title="WWE Women's Championship"),
    dict(result="L", date="2004-02-23", promo="WWE", type="tag",
         event="Raw", opponent="Victoria, Lita & Jazz",
         stip="Fatal four-way elimination in Omaha; Victoria pinned Lita last",
         title="WWE Women's Championship"),
    dict(result="L", date="2004-03-14", promo="WWE", landmark=True,
         event="WrestleMania XX", opponent="Victoria",
         stip="Hair vs. title, 4:52, backslide; Victoria shaved her head at Madison Square Garden",
         title="WWE Women's Championship"),
    dict(result="L", date="2004-04-05", promo="WWE", type="tag",
         event="Raw", opponent="Battle royal",
         stip="For a title shot, won by Lita", title=""),
    dict(result="W", date="2004-05-10", promo="WWE", type="tag",
         event="Raw", opponent="Stacy Keibler, Nidia & Victoria",
         stip="Six-woman tag, with Gail Kim and Jazz", title=""),
    dict(result="W", date="2004-06-14", promo="WWE", type="tag",
         event="Raw", opponent="Stacy Keibler & Nidia",
         stip="Tag, with Gail Kim; Keibler submitted to Kim", title=""),
    dict(result="L", date="2004-08-09", promo="WWE", type="tag",
         event="Raw", opponent="Stacy Keibler, Victoria & Nidia",
         stip="Six-woman tag, with Gail Kim and Jazz", title=""),
    dict(result="L", date="2004-09-13", promo="WWE", type="tag",
         event="Raw", opponent="Stacy Keibler, Victoria & Nidia",
         stip="Six-woman tag, with Trish Stratus and Gail Kim", title=""),
    dict(result="L", date="2004-09-20", promo="WWE", type="tag",
         event="Raw", opponent="Stacy Keibler & Victoria",
         stip="Tag, with Trish Stratus; Keibler pinned her with a backslide", title=""),
    dict(result="L", date="2004-10-04", promo="WWE",
         event="Raw", opponent="Stacy Keibler",
         stip="Singles, roll-up, Madison Square Garden", title=""),
    dict(result="L", date="2004-10-18", promo="WWE", type="tag",
         event="Raw", opponent="Stacy Keibler, Victoria & Nidia",
         stip="Six-woman tag, with Trish Stratus and Gail Kim", title=""),
    dict(result="L", date="2004-10-19", promo="WWE", type="tag", landmark=True,
         event="Taboo Tuesday", opponent="Fulfill Your Fantasy battle royal",
         stip="Eliminated Stacy Keibler, then eliminated by Trish Stratus; her last WWE PPV",
         title="WWE Women's Championship"),
    # ---- After WWE
    dict(result="W", date="2006-10-07", promo="IND",
         event="WCWA", opponent="Jonny Fairplay",
         stip="Singles", title=""),
    # ---- WWE returns
    dict(result="L", date="2009-04-05", promo="WWE", type="tag",
         event="WrestleMania 25", opponent="Miss WrestleMania battle royal",
         stip="Battle royal", title=""),
    dict(result="L", date="2018-01-28", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The first women's Royal Rumble field",
         stip="Entered No. 12; eliminated by Michelle McCool", title=""),
    dict(result="L", date="2020-01-26", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2020 women's Rumble field",
         stip="Entered No. 3 as Mighty Molly; eliminated by Bianca Belair", title=""),
    dict(result="L", date="2022-01-29", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 2022 women's Rumble field",
         stip="Surprise Mighty Molly entrant; eliminated by Nikki A.S.H.; her last match",
         title=""),
]

DATA = dict(
    slug="molly-holly",
    name="Molly Holly",
    realname="Nora Kristina Greenwald",
    epithet="Mighty Molly",
    hook="Record, Titles & the Shave",
    art="molly-holly",

    meta_desc=("Molly Holly (Nora Greenwald): WCW's Miss Madness, Spike Dudley's girlfriend, "
               "The Hurricane's sidekick Mighty Molly, WrestleMania X8 Hardcore Champion, "
               "two-time WWE Women's Champion, the WrestleMania XX head shave, 2021 Hall of "
               "Famer and WWE producer. Sourced record and career."),
    og_desc=("Miss Madness, Mighty Molly, two Women's title reigns, the frying pan at "
             "WrestleMania X8 and the hair vs. title match at WrestleMania XX, all sourced."),
    tw_desc="Molly Holly: two Women's titles, a frying-pan Hardcore win, and a WrestleMania head shave she pitched herself.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1997",
    height_imp="5&#8242;4&#8243;",
    vitals_tagline="Forest Lake, Minnesota",
    support_note="Merch &middot; Profile &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="Legends Merch", sub="WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="HOF", title="Hall of Fame Announcement", sub="WWE.com &middot; The Bump",
             tag="Read", href="https://www.wwe.com/article/molly-holly-shane-helms-wwe-hall-of-fame-wwe-the-bump"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/mollyholly"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2021 &middot; two-time Women&rsquo;s Champion &middot; Hardcore Champion at WrestleMania X8",
    hero_tag="Forest Lake, Minnesota &middot; <em>Florida indies &middot; WCW &middot; WWF/WWE &middot; "
             "1997&ndash;2005 full time, returns to 2022</em>",
    now_label="NOW",
    now_bold="Hall of Famer, WWE producer",
    now_tail=(" &middot; full-time backstage producer since 2021, per a March 2026 report; last "
              "match the 2022 Royal Rumble; she has ruled out another one"),
    hstats=[
        dict(value="2",    x=True,  label="Women&rsquo;s Titles"),
        dict(value="210",  x=False, label="Day Second Reign"),
        dict(value="1",    x=True,  label="Hardcore Title"),
        dict(value="2021", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From Starla Saxon to Mighty Molly to the producer's chair",
    vlabel="Est. 1997 &middot; Forest Lake, Minnesota",
    mono="MH",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Molly Holly</b> held the WWE Women's Championship twice in the early 2000s while the "
        "company handed her one character after another. She was a "
        "cousin, a girlfriend, a superhero sidekick and a prude. She won the WWE Women's "
        "Championship twice, took the Hardcore title from her own partner with a frying pan at "
        "WrestleMania X8, and lost her hair to Victoria at WrestleMania XX. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">210</span>'
        '<span class="pull-cap">days in her second Women&rsquo;s title reign, July 28, 2003 to February 23, 2004</span></span>'
        "Her second reign began on July 28, 2003 and lasted 210 days. WWE made her the first "
        "name in its 2021 Hall of Fame class, and she now works backstage as a producer.",

        "She was born Nora Greenwald in Forest Lake, Minnesota, on September 7, 1977. She set a "
        "state powerlifting record for her age group at 14, finished high school in 1996, and "
        "drove to Florida with $200 in a 1965 Oldsmobile. Dean Malenko trained her in Tampa, and "
        "she debuted on August 2, 1997 as Starla Saxon. In 1999 WCW made her Miss Madness, one "
        "of Randy Savage's valets in Team Madness, then Mona, a pageant-themed fan favorite. WCW "
        "released her in August 2000.",

        "The WWF debuted her on Raw on November 6, 2000 as Molly Holly, cousin of Hardcore Holly "
        "and Crash Holly. Ten days later she beat Trish Stratus on SmackDown. In 2001 she was "
        "half of a Romeo and Juliet story with Spike Dudley, whose brothers put her through a "
        "table; she later called it the best time of her career. In September she turned on "
        "Spike and became Mighty Molly, The Hurricane's sidekick. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Frying pan</span>'
        '<span class="pull-cap">how Mighty Molly took the Hardcore title from The Hurricane at WrestleMania X8</span></span>'
        "At WrestleMania X8 on March 17, 2002, she hit him with a frying pan to win the Hardcore "
        "title, then lost it to Christian about an hour later. In April she went solo as a "
        "self-righteous heel, and on June 23 she pinned Trish at King of the Ring for her first "
        "Women's Championship.",

        "One mix-up follows her name around. Molly Holly was not Madusa. In WCW she was Miss "
        "Madness, and Madusa, a different wrestler, was a fellow valet in the same Team Madness "
        "stable in 1999. The two trained WCW's women together at the Power Plant and later "
        "feuded. WWE.com's profile dates the Miss Madness run to 2000; the stable itself ran "
        "from April to July 1999, so this page uses 1999.",

        "She took the title back from Gail Kim on July 28, 2003, held it through a Survivor "
        "Series defense against Lita, and lost it in a four-way on February 23, 2004. Three "
        "weeks later, at Madison Square Garden, she challenged Victoria with her hair on the line. "
        "Victoria countered into a backslide in 4:52 and shaved her head. Greenwald has said the "
        "shave was her idea. She left WWE in April 2005, worked independents, earned a massage "
        "therapy license and went on a mission trip to Guatemala. WWE brought her back for the "
        "first women's Royal Rumble in 2018, as Mighty Molly in 2020 and 2022, and into the Hall "
        "of Fame in 2021. Asked about one more match, she said: &ldquo;I already had all the "
        "moments.&rdquo;",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "WWE"],
        promo_labels={"IND": "Independents", "WWE": "WWF / WWE"},
        stats=[
            ("2&times;", "Women&rsquo;s titles"),
            ("1&times;", "Hardcore title"),
            ("210",      "Day second reign"),
            ("2004",     "WrestleMania XX shave"),
            ("2021",     "Hall of Fame"),
            ("2022",     "Last match"),
        ],
        lead=("Thirty-one documented bouts and title changes from 1998 to 2022, a highlight "
              "subset and not a career count. No career win&ndash;loss total is published "
              "because none was verified. Her WCW matches are not listed because no dated "
              "results were confirmed. Filter by promotion or match type, tap a column header "
              "to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "WWE Women&rsquo;s"),
            ("1&times;", "WWF Hardcore"),
            ("301",      "Total days as Women&rsquo;s champion"),
            ("2021",     "Hall of Fame"),
        ],
        lead=("Two reigns with the original WWE Women's Championship, both ended by the two "
              "women who defined the division, plus a Hardcore title that lasted about an hour."),
        rows=[
            dict(ic="W", name="WWE Women&rsquo;s Championship", count="2",
                 sub="June 23, 2002, King of the Ring, Columbus, from Trish Stratus; lost to Stratus "
                     "at Unforgiven, September 22, 2002 (91 days) &middot; July 28, 2003, Raw, "
                     "Colorado Springs, from Gail Kim; lost February 23, 2004 in Omaha in a "
                     "four-way won by Victoria (<b>210 days</b>)"),
            dict(ic="H", name="WWF Hardcore Championship", count="1",
                 sub="WrestleMania X8, March 17, 2002, Toronto &middot; won from The Hurricane "
                     "under the 24/7 rule with a frying pan; lost to Christian about an hour later"),
            dict(ic="NDW", name="NDW Women&rsquo;s Championship", count="1",
                 sub="August 21, 1998, from Malia Hosaka; lost back to Hosaka the next day"),
            dict(ic="WP", name="WPWF Women&rsquo;s Championship", count="1",
                 sub="Florida, early in her career"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2021 &middot; announced March 10, 2021 on The Bump by The Hurricane "
                     "as the first inductee &middot; ceremony aired April 6, 2021"),
            dict(ic="CAC", name="Cauliflower Alley Club Women&rsquo;s Wrestling Award", count="1",
                 sub="2013"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Valet, cousin, girlfriend, sidekick. She was usually attached to someone.",
        cards=[
            dict(era="WCW &middot; 1999",
                 name="Team Madness",
                 members="Randy Savage, Gorgeous George, Madusa, Miss Madness, Sid Vicious",
                 desc="Savage's stable from April to July 1999. She was Miss Madness, one of his "
                      "three valets. Savage fired her and Madusa after they argued over who was to "
                      "blame for a title loss."),
            dict(era="WWF &middot; 2000&ndash;2001",
                 name="The Holly Cousins",
                 members="Hardcore Holly, Crash Holly, Molly Holly",
                 desc="Her WWF debut on Raw, November 6, 2000. The cousins feuded with Test, Albert "
                      "and Trish Stratus, and with the Dudleys once Molly started dating Spike."),
            dict(era="WWF &middot; 2001",
                 name="Molly &amp; Spike",
                 members="Spike Dudley, Molly Holly",
                 desc="A storyline romance both families opposed. Spike stood up to Steve Austin "
                      "for her, and Bubba Ray powerbombed her through a table onto Spike. She "
                      "turned on him in September 2001."),
            dict(era="WWF &middot; 2001&ndash;2002",
                 name="The Hurricane &amp; Mighty Molly",
                 members="The Hurricane, Mighty Molly",
                 desc="His superhero sidekick from September 2001. At WrestleMania X8 she hit him "
                      "with a frying pan, took his Hardcore title, and went solo in April."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Six names in eight years. The wrestling stayed the same.",
        cards=[
            dict(mono="SS", era="Florida &middot; 1997&ndash;1999", name="Starla Saxon",
                 desc="Her debut name, August 2, 1997, after training with Dean Malenko. She held "
                      "the WPWF and NDW women's titles."),
            dict(mono="MM", era="WCW &middot; 1999", name="Miss Madness",
                 desc="An evil valet for Randy Savage in Team Madness, beside Gorgeous George and "
                      "Madusa."),
            dict(mono="MO", era="WCW &middot; 1999&ndash;2000", name="Mona",
                 desc="A pageant-themed fan favorite after Savage fired her. Released in August 2000."),
            dict(mono="LO", era="Memphis &middot; 2000", name="Lady Ophelia",
                 desc="William Regal's manager in Memphis Championship Wrestling, where the WWF "
                      "sent her in 2000."),
            dict(mono="MH", era="WWF/WWE &middot; 2000&ndash;2005", name="Molly Holly",
                 desc="The cousin, then Spike Dudley's girlfriend, then from April 2002 a "
                      "self-righteous prude with darker hair and two Women's titles."),
            dict(mono="MiM", era="WWF &middot; 2001&ndash;2002, 2018&ndash;2022", name="Mighty Molly",
                 desc="The Hurricane's superhero sidekick. She brought the character back at Chikara in "
                      "2018 and in the 2020 and 2022 Royal Rumbles."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A Minnesota powerlifter to the Hall of Fame and the producer's chair.",
        rows=[
            dict(year="1997", title="Debut as Starla Saxon",
                 desc="Trains under Dean Malenko in Tampa and debuts August 2 in the World "
                      "Professional Wrestling Federation."),
            dict(year="1998", title="NDW champion for a day",
                 desc="Wins the NDW Women's title from Malia Hosaka on August 21 and loses it back "
                      "the next day."),
            dict(year="1999", title="WCW: Miss Madness, then Mona",
                 desc="Joins Randy Savage's Team Madness as a valet, then returns as the fan "
                      "favorite Mona after Savage fires her."),
            dict(year="2000", title="Released, then the Holly Cousins",
                 desc="WCW releases her in August. After Memphis as Lady Ophelia she debuts on Raw "
                      "November 6, beats Trish Stratus on November 16, and makes her PPV debut at "
                      "Survivor Series on November 19."),
            dict(year="2001", title="Spike, then The Hurricane",
                 desc="The Spike Dudley romance runs most of the year. In September she turns on "
                      "him and becomes Mighty Molly."),
            dict(year="2002", title="Hardcore and Women's champion",
                 desc="Wins and loses the Hardcore title at WrestleMania X8 on March 17, turns heel "
                      "in April, and holds the Women's title from June 23 to September 22."),
            dict(year="2003", title="Second reign",
                 desc="Beats Gail Kim on July 28 and retains against Lita at Survivor Series on "
                      "November 16."),
            dict(year="2004", title="The shave",
                 desc="Loses the title February 23, then loses hair vs. title to Victoria at "
                      "WrestleMania XX on March 14. Taboo Tuesday on October 19 is her last WWE PPV."),
            dict(year="2005", title="Leaves WWE",
                 desc="Departs in April and releases the DVD Shootin' the Shi Crap in August."),
            dict(year="2006", title="Independents and Guatemala",
                 desc="Returns to the ring for Northern IMPACT on January 8, beats Jonny Fairplay on "
                      "October 7, and goes on a mission trip in December."),
            dict(year="2009", title="WrestleMania 25",
                 desc="Back for the Miss WrestleMania battle royal on April 5."),
            dict(year="2013", title="Cauliflower Alley award",
                 desc="Receives the club's Women's Wrestling Award."),
            dict(year="2018", title="First women's Royal Rumble",
                 desc="Enters No. 12 on January 28, inducts Ivory into the Hall of Fame on April 6, "
                      "and works the Evolution battle royal in October."),
            dict(year="2020", title="Mighty Molly returns",
                 desc="Enters the Royal Rumble No. 3 on January 26."),
            dict(year="2021", title="Hall of Fame and producer",
                 desc="Announced March 10 as the first 2021 inductee; the ceremony airs April 6. "
                      "She becomes a full-time WWE producer."),
            dict(year="2022", title="Last match",
                 desc="A surprise Mighty Molly entrant in the Royal Rumble on January 29, eliminated "
                      "by Nikki A.S.H."),
            dict(year="2026", title="Still producing",
                 desc="Wrestling Inc describes her on March 29 as a WWE producer working with the "
                      "women's roster."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The women she traded the belt with, and the partners she turned on.",
        cards=[
            dict(name="Trish Stratus", slug="trish-stratus",
                 desc="Molly beat her on SmackDown ten days into her WWF career. She took the "
                      "Women's title from Trish at King of the Ring 2002 with a handful of tights, "
                      "kept it on Raw that July, and lost it back at Unforgiven. Trish also "
                      "eliminated her at Taboo Tuesday 2004."),
            dict(name="Victoria",
                 desc="Ended her second reign in the February 23, 2004 four-way, then beat her at "
                      "WrestleMania XX in a hair vs. title match and shaved her head."),
            dict(name="Gail Kim",
                 desc="Won the title in a seven-woman battle royal on June 30, 2003, with Molly in "
                      "the match. Molly took it from her four weeks later. They teamed through 2004."),
            dict(name="The Hurricane", slug="the-hurricane",
                 desc="Her superhero partner from September 2001 until WrestleMania X8, where she "
                      "hit him with a frying pan for the Hardcore title. He announced her Hall of "
                      "Fame induction in 2021."),
            dict(name="Spike Dudley", slug="spike-dudley",
                 desc="Her storyline boyfriend in 2001, against the wishes of both families. She "
                      "dumped him in September 2001 to join The Hurricane."),
            dict(name="Stacy Keibler", slug="stacy-keibler",
                 desc="Her partner at Rebellion 2001 and her most frequent Raw opponent in 2004. "
                      "Keibler beat her at Madison Square Garden on October 4, 2004; Molly "
                      "eliminated Keibler at Taboo Tuesday."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Life Outside",
        lead="TV, a DVD, a dozen games, and a long list of jobs outside wrestling.",
        rows=[
            dict(when="2002", title="Fear Factor", kind="TV",
                 desc="Second-round exit in a special edition; she won $10,000 for Prison "
                      "Fellowship Ministries."),
            dict(when="2005", title="Shootin' the Shi Crap", kind="DVD",
                 desc="An autobiographical DVD released in August 2005."),
            dict(when="Film", title="Bloodstained Memoirs", kind="Documentary",
                 desc="One of the wrestlers interviewed in the documentary."),
            dict(when="2016", title="Table for 3", kind="WWE Network",
                 desc="Two appearances, January 27 and May 18."),
            dict(when="Coach", title="The Academy: School of Professional Wrestling", kind="Coaching",
                 desc="Female lead coach at the Minnesota school."),
            dict(when="Games", title="WWE video games", kind="Game",
                 desc="Twelve WWE titles, from SmackDown! Just Bring It to WWE 2K26, plus WWE "
                      "Champions and WWE SuperCard."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("301", "Days as Women&rsquo;s champion"),
            ("4:52", "WrestleMania XX, hair on the line"),
            ("1st", "Name in the 2021 Hall of Fame class"),
        ],
        rows=[
            dict(name="Two WWE Women's Championship reigns",
                 sub="91 days in 2002 and 210 days in 2003&ndash;2004, per the title list; 301 in all."),
            dict(name="Hardcore Champion at WrestleMania X8",
                 sub="Won from The Hurricane under the 24/7 rule on March 17, 2002, with a "
                     "frying pan."),
            dict(name="Head shaved at WrestleMania XX",
                 sub="March 14, 2004, Madison Square Garden. She has said the stipulation was her idea."),
            dict(name="In the first women's Royal Rumble",
                 sub="January 28, 2018, entrant No. 12."),
            dict(name="Three Royal Rumbles after retiring",
                 sub="2018, 2020 and 2022, the last two as Mighty Molly."),
            dict(name="First inductee announced for the 2021 Hall of Fame",
                 sub="March 10, 2021, by her former partner The Hurricane."),
            dict(name="Inducted Ivory into the Hall of Fame",
                 sub="April 6, 2018."),
            dict(name="Cauliflower Alley Club Women's Wrestling Award",
                 sub="2013."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Day counts "
                  "come from a mirror of Wikipedia's older title list, not from WWE.com."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/mollyholly"),
        dict(k="WWE.com", v="Hall of Fame announcement on The Bump",
             href="https://www.wwe.com/article/molly-holly-shane-helms-wwe-hall-of-fame-wwe-the-bump"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Molly_Holly"),
        dict(k="Wikipedia", v="Team Madness", href="https://en.wikipedia.org/wiki/Team_Madness"),
        dict(k="Wikipedia", v="WWE Hall of Fame (2021)", href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2021)"),
        dict(k="Wikipedia", v="WrestleMania XX", href="https://en.wikipedia.org/wiki/WrestleMania_XX"),
        dict(k="Wrestling Inc", v="WWE producer, March 29, 2026",
             href="https://www.wrestlinginc.com/2133761/aew-wwe-mvp-molly-holly-unsung-hero"),
        dict(k="TJR Wrestling", v="Rules out a return",
             href="https://tjrwrestling.net/news/wwe-hall-of-famer-rules-out-return/"),
        dict(k="Ring the Damn Bell", v="Molly and Spike", href="https://ringthedamnbell.com/?p=1205"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/molly-holly.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Molly Holly's real name?",
            a="Nora Kristina Greenwald. She was born September 7, 1977 in Forest Lake, Minnesota.",
            q_ld="What is Molly Holly's real name?",
            a_ld="Molly Holly's real name is Nora Kristina Greenwald. She was born on September 7, "
                 "1977 in Forest Lake, Minnesota."),
        dict(
            q="Was Molly Holly Madusa in WCW?",
            a="No. She was Miss Madness. Madusa was a different wrestler who was also a valet in "
              "Randy Savage's Team Madness in 1999. After Savage fired her, Greenwald returned as "
              "Mona.",
            q_ld="Was Molly Holly Madusa in WCW?",
            a_ld="No. In WCW Molly Holly (Nora Greenwald) wrestled as Miss Madness and later Mona. "
                 "Madusa was a different wrestler; both were valets for Randy Savage in Team "
                 "Madness in 1999."),
        dict(
            q="How many times was Molly Holly Women's Champion?",
            a="Twice. She beat Trish Stratus at King of the Ring on June 23, 2002 and lost to her at "
              "Unforgiven on September 22. She beat Gail Kim on Raw on July 28, 2003 and held the "
              "title for 210 days, until a four-way won by Victoria on February 23, 2004.",
            q_ld="How many times was Molly Holly WWE Women's Champion?",
            a_ld="Molly Holly was WWE Women's Champion twice: from June 23, 2002 (King of the Ring, "
                 "over Trish Stratus) to September 22, 2002, and from July 28, 2003 (Raw, over Gail "
                 "Kim) to February 23, 2004."),
        dict(
            q="Why did Molly Holly shave her head at WrestleMania XX?",
            a="She lost a hair vs. title match to Victoria at Madison Square Garden on March 14, "
              "2004. Victoria countered into a backslide in 4:52, then caught Molly trying to run "
              "and shaved her head. Greenwald has said the stipulation was her own idea.",
            q_ld="Why did Molly Holly get her head shaved at WrestleMania XX?",
            a_ld="Molly Holly lost a hair vs. title match to WWE Women's Champion Victoria at "
                 "WrestleMania XX on March 14, 2004, and Victoria shaved her head afterward. "
                 "Molly Holly has said the head-shaving stipulation was her idea."),
        dict(
            q="Was Molly Holly Hardcore Champion?",
            a="Yes, for about an hour. At WrestleMania X8 on March 17, 2002, Mighty Molly hit The "
              "Hurricane with a frying pan to win the title under the 24/7 rule. Christian took it "
              "from her later that night after slamming a door into her face.",
            q_ld="Was Molly Holly ever WWF Hardcore Champion?",
            a_ld="Yes. Molly Holly, as Mighty Molly, won the WWF Hardcore Championship from The "
                 "Hurricane at WrestleMania X8 on March 17, 2002, and lost it to Christian about an "
                 "hour later."),
        dict(
            q="Who was Mighty Molly?",
            a="Molly Holly's superhero sidekick character, created when she turned on Spike Dudley "
              "and joined The Hurricane in September 2001. She revived it at Chikara in 2018 and "
              "in the 2020 and 2022 Royal Rumbles.",
            q_ld="Who was Mighty Molly in WWE?",
            a_ld="Mighty Molly was Molly Holly's superhero character as The Hurricane's "
                 "sidekick from September 2001 to March 2002. She brought the character back for "
                 "the 2020 and 2022 Royal Rumble matches."),
        dict(
            q="Did Molly Holly date Spike Dudley?",
            a="On screen, yes. In 2001 the two were a storyline couple opposed by the Hollys and "
              "the Dudleys; Bubba Ray powerbombed her through a table onto Spike. She has called it "
              "the best time of her career. She dumped him in September 2001.",
            q_ld="Did Molly Holly and Spike Dudley date?",
            a_ld="In a 2001 WWF storyline, Molly Holly and Spike Dudley were a couple opposed by "
                 "both of their on-screen families. Molly Holly ended the storyline relationship in "
                 "September 2001 to join The Hurricane."),
        dict(
            q="When was Molly Holly inducted into the WWE Hall of Fame?",
            a="Class of 2021. The Hurricane announced her as the first inductee on The Bump on March "
              "10, 2021. The ceremony was taped at the ThunderDome in St. Petersburg, Florida, and "
              "aired April 6, 2021 on Peacock.",
            q_ld="When was Molly Holly inducted into the WWE Hall of Fame?",
            a_ld="Molly Holly was inducted into the WWE Hall of Fame as part of the Class of 2021. "
                 "She was announced on March 10, 2021, and the ceremony aired on April 6, 2021."),
        dict(
            q="When was Molly Holly's last match?",
            a="The women's Royal Rumble on January 29, 2022, as a surprise Mighty Molly entrant. "
              "Nikki A.S.H. eliminated her. She has since said she does not want another match.",
            q_ld="When was Molly Holly's last match?",
            a_ld="Molly Holly's last match was the women's Royal Rumble on January 29, 2022, where "
                 "she entered as Mighty Molly and was eliminated by Nikki A.S.H."),
        dict(
            q="Why did Molly Holly leave WWE in 2005?",
            a="She left in April 2005. The reason reported at the time was disenchantment with "
              "WWE's focus on looks, but she has said that was not correct and has kept the real "
              "reason private.",
            q_ld="Why did Molly Holly leave WWE in 2005?",
            a_ld="Molly Holly left WWE in April 2005. She has said the commonly reported reason was "
                 "incorrect and has not made the real reason public."),
        dict(
            q="What is Molly Holly doing in 2026?",
            a="She works backstage as a WWE producer, a full-time job she took in 2021; Wrestling "
              "Inc described her that way on March 29, 2026. She has ruled out a return to the ring.",
            q_ld="What is Molly Holly doing in 2026?",
            a_ld="As of 2026, Molly Holly works as a backstage producer for WWE, a full-time role "
                 "she began in 2021. She has said she does not plan to wrestle again."),
        dict(
            q="What was Molly Holly's finishing move?",
            a="The Molly-Go-Round, first used on November 23, 2000.",
            q_ld="What was Molly Holly's finishing move?",
            a_ld="Molly Holly's finishing move was the Molly-Go-Round."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Nora Kristina Greenwald"),
        dict(label="Born", value="September 7, 1977",
             sub="Forest Lake, Minnesota &middot; age 49"),
        dict(label="Billed from", value="Forest Lake, Minnesota", sub="per WWE.com"),
        dict(label="Height", value="5&#8242;4&#8243;", sub="163 cm &middot; WWE.com and Wikipedia agree"),
        dict(label="Trained by", value="Dean Malenko", sub="Tampa, 1997; also Dave Finlay"),
        dict(label="Debut", value="August 2, 1997", sub="as Starla Saxon, Florida"),
        dict(label="WWF debut", value="November 6, 2000", sub="Raw, with the Holly Cousins"),
        dict(label="Last match", value="January 29, 2022", sub="Royal Rumble, as Mighty Molly"),
        dict(label="Finisher", value="Molly-Go-Round"),
        dict(label="Hall of Fame", value="Class of 2021", sub="announced first, by The Hurricane"),
        dict(label="Also known as", value="Mighty Molly &middot; Miss Madness &middot; Mona &middot; Starla Saxon"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1977-09-07",
    bornplace="Forest Lake, Minnesota, United States",
    nationality="United States",
    height_cm=163,
    ld=dict(
        alternateName=["Nora Greenwald", "Mighty Molly", "Miss Madness", "Mona", "Starla Saxon",
                       "Lady Ophelia"],
        award=["WWE Women's Championship (2 reigns, 2002 and 2003-2004)",
               "WWF Hardcore Championship (1 reign, 2002)",
               "NDW Women's Championship (1 reign, 1998)",
               "WPWF Women's Championship (1 reign)",
               "WWE Hall of Fame (Class of 2021)",
               "Cauliflower Alley Club Women's Wrestling Award (2013)"],
        knowsAbout=["Professional wrestling", "WWE", "WCW", "Wrestling production"],
        description="Molly Holly (Nora Greenwald) is an American professional wrestler and WWE "
                    "producer. After WCW runs as Miss Madness and Mona, she debuted in the WWF in "
                    "2000, wrestled as The Hurricane's sidekick Mighty Molly, won the WWF Hardcore "
                    "Championship at WrestleMania X8, and held the WWE Women's Championship twice. "
                    "She lost a hair vs. title match to Victoria at WrestleMania XX and was "
                    "inducted into the WWE Hall of Fame in 2021.",
        sameAs=["https://en.wikipedia.org/wiki/Molly_Holly",
                "https://www.wwe.com/superstars/mollyholly"],
    ),
)
