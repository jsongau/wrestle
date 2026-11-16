# -*- coding: utf-8 -*-
"""Ron Simmons (Faarooq) - dossier data.

Compiled November 16, 2026, from data/ron-simmons.md (every fact there carries a
URL). New page, nothing harvested. He is retired from the ring: his last match
was March 17, 2012 at Crossfire Wrestling in Nashville. The "now" fields describe
his standing: WWE Hall of Famer (2012), 2025 Frank Gotch Award and Georgia High
School Football Hall of Fame, convention and interview appearances. No 2026
match, WWE TV appearance or new role was found in searches on 2026-11-16.

Deliberate omissions:
  * No career win-loss total. None was verified. record.total is the row count.
  * No Signature section. No sourced star rating for any Simmons match.
  * No walk-out band. Entrance theme title and credits were not confirmed.
  * No social links. No official account verified.
  * Undated bouts (Halloween Havoc 1991 vs Lex Luger, Starrcade 1992 vs Steve
    Williams, November to Remember 1994 vs Shane Douglas, the 1996 IC final vs
    Marc Mero, No Way Out 2002, Survivor Series 2006) stay in prose, not the
    table, because no fetched source gave an exact date.
  * No official career finisher is named; the powerslam is credited only as the
    move that beat Vader on August 2, 1992.
"""

ROWS = [
    # ---- Jim Crockett Promotions / NWA / WCW
    dict(result="W", date="1987-07-01", promo="WCW", landmark=True,
         event="Great American Bash tour, Lakeland", opponent="The Tahitian Prince",
         stip="Pro debut, on the first Bash tour", title=""),
    dict(result="W", date="1987-08-07", promo="WCW",
         event="St. Louis", opponent="Ivan Koloff",
         stip="Biggest win of his rookie year", title=""),
    dict(result="L", date="1988-02-14", promo="WCW",
         event="House show, Omni, Atlanta", opponent="Ivan Koloff",
         stip="Ends his undefeated singles run", title=""),
    dict(result="L", date="1988-04-22", promo="WCW", type="tag",
         event="Crockett Cup, Greenville", opponent="Mike Rotunda & Kevin Sullivan",
         stip="With Steve Williams, opening round", title=""),
    dict(result="W", date="1989-04-29", promo="WCW",
         event="NWA card", opponent="Junkyard Dog",
         stip="Rule-breaking match, Teddy Long's fast count", title=""),
    dict(result="W", date="1989-10-28", promo="WCW", type="tag", landmark=True,
         event="Halloween Havoc 1989", opponent="The Steiner Brothers",
         stip="Doom's PPV debut, masked, with Butch Reed", title=""),
    dict(result="L", date="1990-02-06", promo="WCW", type="tag",
         event="Clash of the Champions X", opponent="The Steiner Brothers",
         stip="Doom loses and unmasks", title=""),
    dict(result="W", date="1990-05-19", promo="WCW", type="tag", landmark=True,
         event="Capital Combat, Washington, D.C.", opponent="The Steiner Brothers",
         stip="Title change with Butch Reed, 19:14", title="NWA World Tag Team Championship"),
    dict(result="W", date="1990-07-07", promo="WCW", type="tag",
         event="Great American Bash 1990, Baltimore", opponent="The Rock 'n' Roll Express",
         stip="Title defense", title="NWA World Tag Team Championship"),
    dict(result="D", date="1990-10-27", promo="WCW", type="tag",
         event="Halloween Havoc 1990, Chicago", opponent="Ric Flair & Arn Anderson",
         stip="Double countout, titles retained", title="NWA World Tag Team Championship"),
    dict(result="D", date="1990-12-16", promo="WCW", type="tag",
         event="Starrcade 1990, St. Louis", opponent="Arn Anderson & Barry Windham",
         stip="Street fight, double pin, no decision", title="NWA World Tag Team Championship"),
    dict(result="L", date="1991-02-24", promo="WCW", type="tag", landmark=True,
         event="WrestleWar 1991, Phoenix", opponent="The Fabulous Freebirds",
         stip="Titles lost; Reed hits Simmons, then turns on him", title="WCW World Tag Team Championship"),
    dict(result="W", date="1991-05-19", promo="WCW",
         event="SuperBrawl I", opponent="Butch Reed",
         stip="Steel cage, the Doom blow-off", title=""),
    dict(result="W", date="1991-07-14", promo="WCW",
         event="Great American Bash 1991, Baltimore", opponent="Oz",
         stip="Singles, 7:55; Oz was Kevin Nash", title=""),
    dict(result="W", date="1991-09-05", promo="WCW",
         event="Clash of the Champions XVI, Augusta", opponent="Diamond Studd",
         stip="Singles; the Studd was Scott Hall", title=""),
    dict(result="W", date="1992-08-02", promo="WCW", landmark=True,
         event="Baltimore Arena", opponent="Vader",
         stip="Won the contender raffle, then pinned Vader with a powerslam",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="1992-11-18", promo="WCW", type="tag",
         event="Clash of the Champions XXI", opponent="Tony Atlas, Cactus Jack & The Barbarian",
         stip="3-on-2, with 2 Cold Scorpio, his mystery partner", title=""),
    dict(result="L", date="1992-12-30", promo="WCW", landmark=True,
         event="House show, Baltimore", opponent="Vader",
         stip="Title lost after five months", title="WCW World Heavyweight Championship"),
    dict(result="L", date="1993-07-18", promo="WCW",
         event="Beach Blast 1993", opponent="Paul Orndorff",
         stip="Title match", title="WCW World Television Championship"),
    dict(result="W", date="1994-09-10", promo="WCW",
         event="WCW Worldwide", opponent="Scott Armstrong",
         stip="His last WCW match", title=""),
    # ---- ECW
    dict(result="W", date="1994-12-27", promo="ECW",
         event="ECW Hardcore TV", opponent="Extreme Warfare battle royal",
         stip="Wins the battle royal", title=""),
    # ---- WWF / WWE
    dict(result="NC", date="1996-11-17", promo="WWF", type="tag",
         event="Survivor Series, Madison Square Garden",
         opponent="Savio Vega, Flash Funk, Jimmy Snuka & Yokozuna",
         stip="4-on-4 beside Vader and two replacement partners; no contest, 9:48", title=""),
    dict(result="L", date="1997-01-19", promo="WWF",
         event="Royal Rumble 1997", opponent="Ahmed Johnson",
         stip="Disqualification", title=""),
    dict(result="L", date="1997-03-23", promo="WWF", type="tag", landmark=True,
         event="WrestleMania 13", opponent="Ahmed Johnson & Legion of Doom",
         stip="Chicago Street Fight, Nation with Crush and Savio Vega, 10:46", title=""),
    dict(result="L", date="1997-06-08", promo="WWF", landmark=True,
         event="King of the Ring 1997", opponent="The Undertaker",
         stip="Title match against the champion", title="WWF Championship"),
    dict(result="L", date="1997-09-07", promo="WWF",
         event="Ground Zero, Louisville", opponent="Savio Vega & Crush",
         stip="Triple threat; Vega pinned Crush, 11:37", title=""),
    dict(result="L", date="1997-10-05", promo="WWF",
         event="Badd Blood, St. Louis", opponent="Owen Hart",
         stip="Tournament final for the vacant title, Steve Austin interferes",
         title="WWF Intercontinental Championship"),
    dict(result="L", date="1998-01-18", promo="WWF",
         event="Royal Rumble 1998", opponent="The 1998 Rumble field",
         stip="Eliminated D'Lo Brown and Mark Henry, eliminated by The Rock", title=""),
    dict(result="L", date="1998-05-31", promo="WWF",
         event="Over the Edge 1998", opponent="The Rock",
         stip="Rollup with feet on the ropes", title="WWF Intercontinental Championship"),
    dict(result="W", date="1999-05-31", promo="WWF", type="tag", landmark=True,
         event="Raw Is War", opponent="Kane & X-Pac",
         stip="The Acolytes' first title, with Bradshaw", title="WWF Tag Team Championship"),
    dict(result="W", date="1999-07-25", promo="WWF", type="tag",
         event="Fully Loaded", opponent="The Hardy Boyz & Michael Hayes",
         stip="Handicap, no disqualification; second reign", title="WWF Tag Team Championship"),
    dict(result="L", date="1999-08-09", promo="WWF", type="tag",
         event="Raw Is War", opponent="Kane & X-Pac",
         stip="Second reign ends after 14 days", title="WWF Tag Team Championship"),
    dict(result="L", date="2000-01-23", promo="WWF", type="tag",
         event="Royal Rumble 2000", opponent="New Age Outlaws",
         stip="Title shot", title="WWF Tag Team Championship"),
    dict(result="W", date="2001-07-09", promo="WWF", type="tag", landmark=True,
         event="Raw Is War", opponent="The Dudley Boyz",
         stip="Third reign, as the APA", title="WWF Tag Team Championship"),
    dict(result="L", date="2001-08-09", promo="WWF", type="tag",
         event="SmackDown", opponent="Diamond Dallas Page & Kanyon",
         stip="Test interferes for the Alliance", title="WWF Tag Team Championship"),
    dict(result="L", date="2002-03-17", promo="WWF", type="tag",
         event="WrestleMania X8", opponent="Billy & Chuck, Dudley Boyz, Hardy Boyz",
         stip="Four Corners elimination, won by Billy and Chuck", title="WWF Tag Team Championship"),
    dict(result="L", date="2004-03-18", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Rikishi & Scotty 2 Hotty",
         stip="Paul Heyman fires the APA; Simmons retires and goes backstage", title=""),
    dict(result="W", date="2007-09-24", promo="WWE",
         event="Raw", opponent="Santino Marella",
         stip="Countout", title=""),
    # ---- independents
    dict(result="W", date="2012-03-17", promo="IND", type="tag", landmark=True,
         event="Crossfire Wrestling, Nashville", opponent="PG-13",
         stip="With Brian Christopher; his final match", title=""),
]

DATA = dict(
    slug="ron-simmons",
    name="Ron Simmons",
    realname="Ronald Kyle Simmons",
    epithet="Faarooq",
    hook="Record, Titles & the Raffle",
    art="ron-simmons",

    meta_desc=("Ron Simmons (Faarooq): two-time All-American at Florida State, Doom with Butch "
               "Reed, the first recognized Black world heavyweight champion after beating Vader "
               "on August 2, 1992, Nation of Domination leader, three WWF tag titles with "
               "Bradshaw as the APA, 2012 Hall of Famer. Full sourced record."),
    og_desc=("Florida State's No. 50, Doom, the night in Baltimore he beat Vader for the WCW "
             "title, the Nation of Domination, the APA and \"Damn!\", all sourced."),
    tw_desc="Ron Simmons: All-American nose guard, WCW World champion in 1992, Faarooq, the APA, and one word.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1987",
    height_imp="6&#8242;2&#8243;",
    weight_lb="270",
    world_titles="1",
    vitals_tagline="Damn!",
    support_note="Merch &middot; Watch &middot; Read",
    sp_items=[
        dict(ic="$", title="Legends Merch", sub="WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="JR", title="The night in Baltimore", sub="Jim Ross on WWE.com",
             tag="Read", href="https://wwe.com/classics/jim-ross/ron-simmons-20th-anniversary"),
        dict(ic="HOF", title="Hall of Fame 2012", sub="WWE.com inductors",
             tag="Visit", charity=True,
             href="https://www.wwe.com/classics/wwe-hall-of-fame/2012-wwe-hall-of-fame-inductors/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2012 &middot; WCW World Champion 1992 &middot; College Football Hall of Fame 2008",
    hero_tag="Perry, Georgia &middot; billed from Warner Robins, Georgia &middot; <em>NWA &middot; WCW "
             "&middot; ECW &middot; WWF &middot; 1987&ndash;2012 in the ring</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer",
    now_tail=(" &middot; last match March 17, 2012; 2025 Frank Gotch Award and Georgia High School "
              "Football Hall of Fame; appears at conventions and in interviews, with no in-ring "
              "or WWE TV activity found in 2026"),
    hstats=[
        dict(value="1",    x=True,  label="WCW World Title"),
        dict(value="3",    x=True,  label="WWF Tag Titles"),
        dict(value="2",    x=True,  label="Consensus All-American"),
        dict(value="2012", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From Florida State's No. 50 to the man who beat Vader",
    vlabel="Est. 1987 &middot; Perry, Georgia",
    mono="RS",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Ron Simmons</b> won the WCW World Heavyweight Championship on August 2, 1992, at "
        "the Baltimore Arena, and became the first Black wrestler recognized as world "
        "heavyweight champion in a major promotion. He got the shot by luck of the draw. "
        "Sting was out with a storyline injury, so booker Bill Watts held a raffle for the "
        "No. 1 contender spot, and Simmons won it. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">8.2.92</span>'
        '<span class="pull-cap">the night he powerslammed Vader in Baltimore for the WCW World title</span></span>'
        "Then he powerslammed Vader, a man WWE.com puts at more than 400 pounds, and pinned "
        "him. Jim Ross called the match. He later wrote that he never called one &ldquo;with "
        "more social significance.&rdquo; Simmons held the belt until Vader took it back on "
        "December 30, 1992.",

        "Football came first. Simmons was a nose guard at Florida State from 1977 to 1980 "
        "under Bobby Bowden and a consensus All-American in 1979 and 1980. He finished ninth "
        "in the 1979 Heisman voting. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">No. 50</span>'
        '<span class="pull-cap">retired by Florida State in 1988, the third number in school history</span></span>'
        "The Cleveland Browns drafted him in the sixth round in 1981 and cut him that August. "
        "He played six games for the Ottawa Rough Riders, then three seasons with the USFL's "
        "Tampa Bay Bandits beside Lex Luger. He entered the College Football Hall of Fame in 2008.",

        "He debuted for Jim Crockett Promotions on July 1, 1987. In 1989 he became Doom #1, "
        "masked, beside Butch Reed. Doom unmasked in February 1990 and beat the Steiner "
        "Brothers for the NWA World Tag Team Championship at Capital Combat on May 19, 1990. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">WWF Tag Team Championship reigns with Bradshaw, 1999&ndash;2001</span></span>'
        "In the WWF he became Faarooq, leader of the Nation of Domination, the group The Rock "
        "took from him in 1998. With Bradshaw, later known as JBL, he formed the Acolytes, enforcers for The "
        "Undertaker, and later the APA, a protection agency for hire. They won the WWF Tag "
        "Team Championship three times. In the APA years he started saying "
        "&ldquo;Damn!&rdquo; It became the thing fans still shout at him.",

        "Two details get blurred in retellings. The first is the word &ldquo;first.&rdquo; "
        "WWE.com calls him the first African American &ldquo;recognized&rdquo; as world "
        "heavyweight champion, and the National Wrestling Hall of Fame uses the same "
        "qualifier. Bobo Brazil's 1962 claim to the NWA title is not recognized, which is why "
        "the word matters. The second is football. He was drafted by an NFL team, but his "
        "professional games came in the CFL and the USFL.",

        "He retired from full-time work on March 18, 2004, when Paul Heyman fired the APA on "
        "SmackDown, and he went backstage as an agent. From October 2006 he made short Raw "
        "appearances to say his one word. WWE released him on January 13, 2009, but he kept "
        "returning for cameos, from Raw 1000 in 2012 to Raw is XXX in 2023. His last match was "
        "on March 17, 2012, in Nashville. JBL inducted him into the WWE Hall of Fame two weeks "
        "later, on March 31, 2012. In 2025 he received the Frank Gotch Award and went into the "
        "Georgia High School Football Hall of Fame with his 1976 Warner Robins team.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WCW", "ECW", "WWF", "WWE", "IND"],
        promo_labels={"WCW": "NWA &amp; WCW", "ECW": "ECW", "WWF": "WWF", "WWE": "WWE",
                      "IND": "Indies"},
        stats=[
            ("1&times;", "WCW World title"),
            ("150",      "Days as WCW champion"),
            ("3&times;", "WWF Tag titles"),
            ("281",      "Day Doom tag reign"),
            ("1987",     "Debut"),
            ("2012",     "Last match"),
        ],
        lead=("Thirty-nine documented bouts from his 1987 debut to his last match in 2012. This "
              "is a highlight set, not a career count. No career win&ndash;loss total is "
              "published because none was verified. Matches without an exact date in a source, "
              "such as Halloween Havoc 1991 against Lex Luger, are told in the career section "
              "instead. Filter by promotion or match type, tap a column header to sort, and turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "WCW World Heavyweight"),
            ("1&times;", "NWA/WCW World Tag"),
            ("3&times;", "WWF Tag Team"),
            ("2012",     "Hall of Fame"),
        ],
        lead=("One world title, a record-setting tag reign in WCW, and three WWF tag reigns with "
              "the same partner. Reign lengths marked as computed are counted from the dates "
              "below."),
        rows=[
            dict(ic="W", name="WCW World Heavyweight Championship", count="1",
                 sub="Won August 2, 1992, Baltimore Arena, over Vader by powerslam &middot; lost to "
                     "Vader December 30, 1992, house show, Baltimore &middot; 150 days, computed"),
            dict(ic="T", name="NWA / WCW World Tag Team Championship", count="1",
                 sub="With Butch Reed as Doom &middot; won May 19, 1990, Capital Combat, Washington, "
                     "D.C., from the Steiner Brothers &middot; renamed the WCW title in January 1991 "
                     "&middot; lost February 24, 1991, WrestleWar, Phoenix, to the Fabulous Freebirds "
                     "&middot; 281 days, computed"),
            dict(ic="US", name="WCW United States Tag Team Championship", count="1",
                 sub="With Big Josh &middot; won January 1992 from the Young Pistols; lost February "
                     "1992 to Greg Valentine and Terry Taylor"),
            dict(ic="T", name="WWF Tag Team Championship", count="3",
                 sub="With Bradshaw &middot; May 31, 1999, from Kane and X-Pac, lost to the Hardy "
                     "Boyz (June 29 per WWE.com) &middot; July 25, 1999, Fully Loaded, lost August 9 "
                     "to Kane and X-Pac &middot; July 9, 2001, from the Dudley Boyz, lost August 9, "
                     "2001 to Diamond Dallas Page and Kanyon"),
            dict(ic="EW", name="ECW Extreme Warfare battle royal", count="1",
                 sub="December 27, 1994, ECW Hardcore TV"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2012 &middot; March 31, 2012, American Airlines Arena, Miami "
                     "&middot; inducted by John &ldquo;Bradshaw&rdquo; Layfield"),
            dict(ic="CF", name="College Football Hall of Fame", count="1",
                 sub="Inducted 2008 &middot; two-time consensus All-American, 1979 and 1980"),
            dict(ic="FG", name="Frank Gotch Award", count="1",
                 sub="2025 &middot; George Tragos/Lou Thesz Hall of Fame, whose roll also includes him"),
            dict(ic="CAC", name="Cauliflower Alley Club Lifetime Achievement", count="1",
                 sub="Lou Thesz/Art Abrams award, 2023 &middot; International Professional "
                     "Wrestling Hall of Fame, also 2023"),
            dict(ic="GA", name="Georgia High School Football Hall of Fame", count="1",
                 sub="Class of 2025, with the undefeated 1976 Warner Robins team"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Two partners, two stables, and one door.",
        cards=[
            dict(era="NWA &middot; WCW &middot; 1989&ndash;1991",
                 name="Doom",
                 members="Ron Simmons, Butch Reed; managed by Woman, then Teddy Long",
                 desc="Debuted masked at Halloween Havoc 1989 by beating the Steiner Brothers. "
                      "They unmasked in February 1990, took the world tag titles at Capital "
                      "Combat, and held them for about nine months. Reed turned on Simmons after "
                      "WrestleWar 1991."),
            dict(era="WWF &middot; 1996&ndash;1998",
                 name="The Nation of Domination",
                 members="Faarooq, Crush, Savio Vega, then The Rock, D'Lo Brown, Kama, Mark Henry, Owen Hart",
                 desc="Formed in November 1996. Faarooq broke up the first version after King of "
                      "the Ring 1997 and rebuilt it. The Rock took it over the night after "
                      "WrestleMania XIV and threw Faarooq out."),
            dict(era="WWF &middot; 1998&ndash;1999",
                 name="The Acolytes",
                 members="Faarooq, Bradshaw; managed by The Jackyl",
                 desc="Formed in November 1998, then enforcers in The Undertaker's Ministry of "
                      "Darkness. Two WWF tag title reigns in 1999."),
            dict(era="WWF &middot; WWE &middot; 1999&ndash;2004",
                 name="The APA",
                 members="Faarooq, Bradshaw",
                 desc="The Acolytes Protection Agency, muscle for hire after the Ministry ended. "
                      "A third tag title reign in July 2001. Paul Heyman fired them on March 18, "
                      "2004, and Simmons retired. They reunited for Raw 1000 in 2012."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four looks, one name he kept coming back to.",
        cards=[
            dict(mono="RS", era="JCP &middot; WCW &middot; 1987&ndash;1994", name="Ron Simmons",
                 desc="The Florida State star as a babyface rookie, then a world champion. He "
                      "turned heel on Ice Train late in 1993."),
            dict(mono="D1", era="NWA &middot; WCW &middot; 1989&ndash;1990", name="Doom #1",
                 desc="Masked half of Doom beside Butch Reed, managed by Woman. Unmasked on "
                      "February 6, 1990."),
            dict(mono="FA", era="WWF &middot; 1996", name="Faarooq Asaad",
                 desc="A gladiator gimmick managed by Sunny, billed from the Mean Streets. It "
                      "lasted until November 1996."),
            dict(mono="F", era="WWF &middot; WWE &middot; 1996&ndash;2004", name="Faarooq",
                 desc="Leader of the Nation of Domination, then Bradshaw's partner in the "
                      "Acolytes and the APA."),
            dict(mono="!", era="WWE &middot; 2006&ndash;present", name="Damn!",
                 desc="The cameo character. He walks out, says one word, and leaves."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Nose guard, tag champion, world champion, and the word.",
        rows=[
            dict(year="1979", title="All-American",
                 desc="Consensus All-American at Florida State in 1979 and 1980, and ninth in the "
                      "1979 Heisman voting."),
            dict(year="1981", title="Browns, then Ottawa",
                 desc="Drafted by Cleveland in the sixth round, cut August 25. Six games with the "
                      "Ottawa Rough Riders."),
            dict(year="1983", title="Tampa Bay Bandits",
                 desc="Three USFL seasons, 1983 to 1985, with Lex Luger as a teammate."),
            dict(year="1987", title="Wrestling debut",
                 desc="Beats the Tahitian Prince in Lakeland on July 1, on the first Great "
                      "American Bash tour. Beats Ivan Koloff in St. Louis on August 7."),
            dict(year="1989", title="Doom",
                 desc="Turns heel in the spring, then debuts as masked Doom with Butch Reed and "
                      "beats the Steiner Brothers at Halloween Havoc."),
            dict(year="1990", title="World tag champions",
                 desc="Unmasked at Clash X on February 6. Wins the NWA World Tag Team title from "
                      "the Steiners at Capital Combat on May 19."),
            dict(year="1991", title="On his own",
                 desc="Loses the titles at WrestleWar on February 24, and Reed turns on him. Beats "
                      "Reed in a cage at SuperBrawl I, beats Oz in July, and loses to Lex Luger "
                      "in two out of three falls for the world title at Halloween Havoc."),
            dict(year="1992", title="WCW World Heavyweight Champion",
                 desc="Wins the contender raffle and beats Vader on August 2 in Baltimore. Loses "
                      "the title back to Vader on December 30."),
            dict(year="1993", title="Late WCW",
                 desc="Loses to Paul Orndorff for the TV title at Beach Blast and turns on Ice "
                      "Train late in the year."),
            dict(year="1994", title="Out of WCW, into ECW",
                 desc="Last WCW match September 10. Challenges Shane Douglas for the ECW title "
                      "and wins the Extreme Warfare battle royal on December 27."),
            dict(year="1995", title="New Japan",
                 desc="Two New Japan tours, the second with Arn Anderson and Steve Austin. Then a "
                      "warehouse job at a Coca-Cola plant outside Atlanta."),
            dict(year="1996", title="Faarooq",
                 desc="WWF debut on Raw July 22 with Sunny. Forms the Nation of Domination in "
                      "November."),
            dict(year="1997", title="Title shots",
                 desc="Loses to The Undertaker for the WWF title at King of the Ring on June 8 "
                      "and to Owen Hart in the Intercontinental tournament final on October 5."),
            dict(year="1998", title="The Rock takes the Nation",
                 desc="Walks out at WrestleMania XIV and is expelled the next night. Forms the "
                      "Acolytes with Bradshaw in November."),
            dict(year="1999", title="Two tag title reigns",
                 desc="Beat Kane and X-Pac on May 31 and the Hardy Boyz and Michael Hayes at "
                      "Fully Loaded on July 25. The APA follows after the Ministry ends."),
            dict(year="2001", title="Third tag title",
                 desc="Beat the Dudley Boyz on Raw on July 9 and lose to Diamond Dallas Page and "
                      "Kanyon on August 9."),
            dict(year="2002", title="SmackDown",
                 desc="Drafted to SmackDown, he teams with Reverend D-Von and leaves TV in "
                      "December. The APA reunites in June 2003."),
            dict(year="2004", title="Fired by Heyman",
                 desc="The APA loses on SmackDown on March 18 and Heyman fires them. Simmons "
                      "retires and becomes an agent."),
            dict(year="2006", title="Damn!",
                 desc="Short Raw appearances begin October 23. Replaces Roddy Piper on Ric "
                      "Flair's legends team at Survivor Series."),
            dict(year="2009", title="Released",
                 desc="WWE releases him on January 13 in budget cuts. Cameos continue for years."),
            dict(year="2012", title="Last match, Hall of Fame",
                 desc="Teams with Brian Christopher to beat PG-13 in Nashville on March 17. JBL "
                      "inducts him into the Hall of Fame in Miami on March 31."),
            dict(year="2023", title="Raw is XXX",
                 desc="A poker segment with Baron Corbin and JBL on January 23. Also honored by "
                      "the Cauliflower Alley Club that year."),
            dict(year="2025", title="More halls",
                 desc="The Frank Gotch Award, and the Georgia High School Football Hall of Fame "
                      "with his 1976 Warner Robins team."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who shaped his biggest nights, across the ring and beside him.",
        cards=[
            dict(name="Vader", slug="vader",
                 desc="Simmons pinned him for the WCW World title on August 2, 1992, in "
                      "Baltimore. Vader won it back on December 30 in the same city."),
            dict(name="JBL", slug="jbl",
                 desc="His partner, not his rival. As Bradshaw he teamed with Faarooq in the "
                      "Acolytes and the APA for three WWF tag title reigns, and in 2012 he "
                      "inducted Simmons into the WWE Hall of Fame."),
            dict(name="Butch Reed",
                 desc="His Doom partner for two years. After the WrestleWar 1991 loss Reed and "
                      "Teddy Long turned on him, and Simmons beat Reed in a cage at SuperBrawl I."),
            dict(name="The Steiner Brothers",
                 desc="Doom beat them in their debut, lost to them in the unmasking match, then "
                      "took the world tag titles from them at Capital Combat."),
            dict(name="Ahmed Johnson",
                 desc="Faarooq's first WWF feud, through the 1997 Royal Rumble and WrestleMania "
                      "13. In November 2025 Simmons said they had let their differences go."),
            dict(name="The Rock", slug="the-rock",
                 desc="A Nation member who took the group from him the night after WrestleMania "
                      "XIV. Faarooq lost to him for the Intercontinental title at Over the Edge "
                      "1998."),
            dict(name="Kane & X-Pac",
                 desc="The Acolytes took the tag titles from them on May 31, 1999, and lost them "
                      "back to them on August 9."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Screen &amp; the Catchphrase",
        lead="After 2004 most of his work was one word long.",
        rows=[
            dict(when="2006&ndash;", title="Damn! on Raw", kind="TV",
                 desc="Short Raw appearances from October 23, 2006. He walks in, says it, and "
                      "walks out."),
            dict(when="2008", title="Slammy Awards", kind="TV",
                 desc="Presented The Great Khali with the DAMN Moment of the Year."),
            dict(when="2012", title="Raw 1000", kind="TV",
                 desc="The APA reunited to protect Lita from Heath Slater."),
            dict(when="2019", title="Raw Reunion", kind="TV",
                 desc="A segment with Jimmy Hart on July 22, 2019."),
            dict(when="2023", title="Raw is XXX", kind="TV",
                 desc="A poker segment with Baron Corbin and JBL on January 23, 2023."),
            dict(when="2025", title="Insight with Chris Van Vliet", kind="Podcast",
                 desc="With JBL. He said the word began as something he muttered in the ring, "
                      "until fans near ringside started shouting it back."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1992", "First recognized Black world champion"),
            ("No. 50", "Retired at Florida State"),
            ("9th", "1979 Heisman vote"),
        ],
        rows=[
            dict(name="First recognized Black world heavyweight champion",
                 sub="WCW World title, August 2, 1992. WWE.com and the National Wrestling Hall of "
                     "Fame both use the word recognized; Bobo Brazil's 1962 claim is not."),
            dict(name="Won his title shot in a raffle",
                 sub="Bill Watts drew the No. 1 contender after Sting's storyline injury, and "
                     "Simmons won the draw."),
            dict(name="Longest reign in the NWA/WCW tag title's history",
                 sub="Doom, May 19, 1990 to February 24, 1991, per Wikipedia (281 days, computed)."),
            dict(name="Two-time consensus All-American",
                 sub="Florida State nose guard, 1979 and 1980; FSU went 39&ndash;8 in his four "
                     "seasons."),
            dict(name="Jersey retired at Florida State",
                 sub="No. 50, retired in 1988, the third number in school history."),
            dict(name="Three WWF tag title reigns with one partner",
                 sub="All with Bradshaw, 1999 to 2001, confirmed by WWE.com's title history."),
            dict(name="Halls on two sides of the line",
                 sub="College Football Hall of Fame (2008), WWE Hall of Fame (2012), and the "
                     "Georgia High School Football Hall of Fame (2025)."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 1992 "
                  "PWI Inspirational Wrestler of the Year award is noted in the source file."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Jim Ross on August 2, 1992",
             href="https://wwe.com/classics/jim-ross/ron-simmons-20th-anniversary"),
        dict(k="WWE.com", v="2012 Hall of Fame inductors",
             href="https://www.wwe.com/classics/wwe-hall-of-fame/2012-wwe-hall-of-fame-inductors/"),
        dict(k="WWE.com", v="World Tag Team title history",
             href="https://www.wwe.com/titlehistory/world-tag-team-championship"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Ron_Simmons"),
        dict(k="Wikipedia", v="Doom", href="https://en.wikipedia.org/wiki/Doom_(professional_wrestling)"),
        dict(k="Sports Illustrated", v="First Black world champion",
             href="https://www.si.com/college/fsu/college/fsu/football/ron-simmons-becomes-first-black-world-champion-in-pro-wrestling-history"),
        dict(k="National Wrestling HOF", v="Frank Gotch Award bio",
             href="https://api.nwhof.org/hall_of_fame/bio/16730"),
        dict(k="Wrestling Inc", v="The origin of Damn!",
             href="https://www.wrestlinginc.com/2250759/wwe-ron-simmons-damn-catchphrase-organic-origin/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/ron-simmons.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who was the first Black world champion in wrestling?",
            a="Ron Simmons is recognized as the first. He beat Vader for the WCW World Heavyweight "
              "Championship on August 2, 1992, in Baltimore. WWE.com calls him the first African "
              "American recognized as world heavyweight champion. Bobo Brazil claimed the NWA "
              "title in 1962, but that claim is not recognized.",
            q_ld="Who was the first recognized Black world heavyweight champion in wrestling?",
            a_ld="Ron Simmons became the first recognized African American world heavyweight "
                 "champion when he beat Vader for the WCW World Heavyweight Championship on "
                 "August 2, 1992, at the Baltimore Arena in Baltimore, Maryland."),
        dict(
            q="How did Ron Simmons get his WCW title shot?",
            a="By raffle. Sting was out with a storyline injury caused by Jake Roberts, so Bill "
              "Watts held a drawing for the No. 1 contender spot. Simmons won it and beat Vader "
              "with a powerslam that night.",
            q_ld="How did Ron Simmons get his WCW World title shot in 1992?",
            a_ld="Ron Simmons won a raffle held by Bill Watts for the No. 1 contender spot after "
                 "Sting's storyline injury, then beat Vader with a powerslam on August 2, 1992."),
        dict(
            q="How long was Ron Simmons WCW World Champion?",
            a="From August 2 to December 30, 1992, when Vader won the title back at a house show "
              "in Baltimore. That is 150 days by our count; sources say about five months.",
            q_ld="How long did Ron Simmons hold the WCW World Heavyweight Championship?",
            a_ld="Ron Simmons held the WCW World Heavyweight Championship from August 2, 1992 to "
                 "December 30, 1992, about five months, before losing it back to Vader."),
        dict(
            q="Did Ron Simmons play in the NFL?",
            a="He was drafted but did not play a regular-season NFL game. The Cleveland Browns "
              "took him in the sixth round in 1981 and cut him that August. He played six games "
              "for the CFL's Ottawa Rough Riders and three seasons for the USFL's Tampa Bay "
              "Bandits.",
            q_ld="Did Ron Simmons play in the NFL?",
            a_ld="Ron Simmons was drafted by the Cleveland Browns in the sixth round of the 1981 "
                 "NFL Draft but was cut in August 1981. He played for the Ottawa Rough Riders in "
                 "the CFL and the Tampa Bay Bandits in the USFL from 1983 to 1985."),
        dict(
            q="Was Ron Simmons an All-American at Florida State?",
            a="Yes, a consensus All-American nose guard in 1979 and 1980. Florida State retired "
              "his No. 50 in 1988, and he entered the College Football Hall of Fame in 2008.",
            q_ld="Was Ron Simmons an All-American at Florida State?",
            a_ld="Yes. Ron Simmons was a consensus All-American nose guard at Florida State in "
                 "1979 and 1980. His No. 50 was retired in 1988 and he was inducted into the "
                 "College Football Hall of Fame in 2008."),
        dict(
            q="Who was in Doom?",
            a="Ron Simmons and Butch Reed. They debuted masked at Halloween Havoc 1989, unmasked "
              "in February 1990, and won the NWA World Tag Team Championship from the Steiner "
              "Brothers at Capital Combat on May 19, 1990. Woman managed them first, then Teddy "
              "Long.",
            q_ld="Who were the members of the tag team Doom?",
            a_ld="Doom was Ron Simmons and Butch Reed. They won the NWA World Tag Team "
                 "Championship from the Steiner Brothers on May 19, 1990, and lost it to the "
                 "Fabulous Freebirds on February 24, 1991."),
        dict(
            q="How many tag titles did the APA win?",
            a="Three WWF Tag Team Championship reigns, Faarooq and Bradshaw: May 31, 1999 and "
              "July 25, 1999 as the Acolytes, and July 9, 2001 as the APA.",
            q_ld="How many times did the APA win the WWF Tag Team Championship?",
            a_ld="Faarooq and Bradshaw won the WWF Tag Team Championship three times: May 31, "
                 "1999, July 25, 1999, and July 9, 2001."),
        dict(
            q="Who led the Nation of Domination?",
            a="Faarooq founded and led it from November 1996. The Rock took it over the night "
              "after WrestleMania XIV in March 1998 and threw Faarooq out.",
            q_ld="Who was the leader of the Nation of Domination?",
            a_ld="Faarooq, Ron Simmons, founded and led the Nation of Domination from November "
                 "1996 until The Rock took over the group in March 1998."),
        dict(
            q="Where does Ron Simmons' \"Damn!\" come from?",
            a="He says it started on its own during the APA years. He said it when he pulled a "
              "muscle or something went wrong in a match, fans near ringside began shouting it, "
              "and WWE creative told him to walk out and say it. He has done short Raw "
              "appearances built on the word since October 2006.",
            q_ld="Where did Ron Simmons' Damn catchphrase come from?",
            a_ld="Ron Simmons has said his Damn catchphrase began naturally during the APA years "
                 "when he reacted to mishaps in the ring and fans repeated it. WWE then built "
                 "short Raw appearances around it from October 2006."),
        dict(
            q="When was Ron Simmons inducted into the WWE Hall of Fame?",
            a="March 31, 2012, at the American Airlines Arena in Miami, the weekend of "
              "WrestleMania XXVIII. His APA partner John &ldquo;Bradshaw&rdquo; "
              "Layfield inducted him.",
            q_ld="When was Ron Simmons inducted into the WWE Hall of Fame?",
            a_ld="Ron Simmons was inducted into the WWE Hall of Fame on March 31, 2012, in Miami, "
                 "Florida, by his former tag team partner John Bradshaw Layfield."),
        dict(
            q="What is Ron Simmons doing in 2026?",
            a="He is retired. His last match was March 17, 2012. In 2025 he received the Frank "
              "Gotch Award and entered the Georgia High School Football Hall of Fame, and he "
              "makes convention and interview appearances. No 2026 match or WWE TV appearance "
              "was found as of November 16, 2026.",
            q_ld="What is Ron Simmons doing in 2026?",
            a_ld="As of November 16, 2026, Ron Simmons is retired from wrestling, his last match "
                 "having been on March 17, 2012. He is a WWE Hall of Famer who received the Frank "
                 "Gotch Award in 2025 and appears at conventions and in interviews."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Ronald Kyle Simmons"),
        dict(label="Born", value="May 15, 1958", sub="Perry, Georgia &middot; age 68"),
        dict(label="Billed from", value="Warner Robins, Georgia",
             sub="as Faarooq Asaad: the Mean Streets"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="188 cm, as billed"),
        dict(label="Weight", value="270 lb", sub="122 kg &middot; as billed"),
        dict(label="College", value="Florida State", sub="nose guard, 1977&ndash;1980"),
        dict(label="Trained by", value="Hiro Matsuda", sub="per Wikipedia's infobox only"),
        dict(label="Debut", value="July 1, 1987", sub="Lakeland, Florida"),
        dict(label="Last match", value="March 17, 2012",
             sub="W with Brian Christopher over PG-13, Nashville"),
        dict(label="Catchphrase", value="Damn!"),
        dict(label="Hall of Fame", value="Class of 2012", sub="inducted by JBL"),
        dict(label="Also known as", value="Faarooq &middot; Faarooq Asaad &middot; Doom #1"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1958-05-15",
    bornplace="Perry, Georgia, United States",
    nationality="United States",
    height_cm=188,
    weight_kg=122,
    ld=dict(
        alternateName=["Faarooq", "Faarooq Asaad", "Faarooq Asad", "Doom #1", "Ronald Kyle Simmons"],
        award=["WCW World Heavyweight Championship (1 reign, 1992)",
               "NWA/WCW World Tag Team Championship (1 reign, with Butch Reed as Doom)",
               "WCW United States Tag Team Championship (1 reign, with Big Josh)",
               "WWF Tag Team Championship (3 reigns, with Bradshaw)",
               "WWE Hall of Fame (Class of 2012)",
               "College Football Hall of Fame (2008)",
               "Frank Gotch Award (2025)",
               "Cauliflower Alley Club Lou Thesz/Art Abrams Lifetime Achievement Award (2023)",
               "Georgia High School Football Hall of Fame (2025)"],
        knowsAbout=["Professional wrestling", "WCW", "WWE", "American football"],
        description="Ron Simmons is an American retired professional wrestler and former "
                    "football player. A two-time consensus All-American at Florida State, he "
                    "won the NWA World Tag Team Championship with Butch Reed as Doom and became "
                    "the first recognized African American world heavyweight champion by "
                    "beating Vader for the WCW World Heavyweight Championship on August 2, 1992. "
                    "As Faarooq in the WWF he led the Nation of Domination and won three WWF Tag "
                    "Team Championships with Bradshaw as the Acolytes and the APA. He was "
                    "inducted into the WWE Hall of Fame in 2012.",
        sameAs=["https://en.wikipedia.org/wiki/Ron_Simmons"],
    ),
)
