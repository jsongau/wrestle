# -*- coding: utf-8 -*-
"""Paul Heyman - dossier data.

Compiled November 9, 2026, from data/paul-heyman.md (every fact there carries a
URL). Heyman is a manager, promoter, writer and executive, not a full-time
wrestler, so the template is adapted:

  * The record table mixes two kinds of rows. Rows whose stipulation begins
    "In ring" are the rare matches he wrestled himself. Rows whose stipulation
    begins "Managed" are landmark matches of his clients; the result shown is
    the client's, not his. The record lead says so in plain words.
  * The Championships section lists honors (two halls of fame, Observer and PWI
    awards). He never held a wrestling title, and the section says that.
  * "Now" describes his real standing as last reported: a WWE on-screen manager
    with no active client since Brock Lesnar retired in August 2026, last seen
    offering his services to Oba Femi on Raw on October 12, 2026.

Deliberate omissions:
  * No career win-loss total. None was verified.
  * No Signature section. No star rating was verified for a match he wrestled.
  * No walk-out band. No entrance theme was confirmed in an opened source.
  * No height or weight in the identity bar. Not confirmed in an opened source.
  * No social links. Not verified this pass.
  * Undated in-ring bouts (the Jim Cornette tuxedo match, the Madusa time-limit
    draw at Clash XXI) are in prose, not the table. Two ambiguous bouts from a
    single review (August 29, 2006 ECW; October 25, 2013 SmackDown) are left out.
  * The brief named a "WarGames 2023" match. No Heyman involvement in the 2023
    Survivor Series: WarGames was found; the WarGames match in his story is
    November 30, 2024, which he did not wrestle. The correction paragraph says so.
"""

ROWS = [
    # ---- WCW
    dict(result="W", date="1991-11-19", promo="WCW", landmark=True,
         event="Clash of the Champions XVII", opponent="Sting",
         stip="Managed: Rick Rude wins through Dangerously's contract loophole; the Dangerous Alliance's launch night",
         title="WCW United States Heavyweight"),
    dict(result="L", date="1991-07-14", promo="WCW", type="tag",
         event="The Great American Bash 1991", opponent="Rick Steiner & Missy Hyatt",
         stip="In ring: mixed tag with Arn Anderson; Heyman pinned after a clothesline", title=""),
    dict(result="L", date="1992-05-17", promo="WCW", type="tag", landmark=True,
         event="WrestleWar 1992, Jacksonville", opponent="Sting's Squadron",
         stip="Managed: Dangerous Alliance in WarGames; Eaton submits to Sting's armbar, 23:27",
         title=""),
    # ---- WWE 2002-2006
    dict(result="W", date="2002-05-19", promo="WWE", type="tag", landmark=True,
         event="Judgment Day 2002", opponent="Matt Hardy & Jeff Hardy",
         stip="In ring: with Brock Lesnar; Heyman pins Jeff after the F5", title=""),
    dict(result="W", date="2002-08-25", promo="WWE", landmark=True,
         event="SummerSlam 2002", opponent="The Rock",
         stip="Managed: Brock Lesnar becomes the youngest Undisputed Champion at the time",
         title="WWE Undisputed Championship"),
    dict(result="L", date="2003-03-06", promo="WWE",
         event="SmackDown", opponent="Brock Lesnar",
         stip="In ring: steel cage, Team Angle in his corner, F5 finish; title shot at stake (single source)",
         title=""),
    dict(result="W", date="2006-06-11", promo="ECW", landmark=True,
         event="ECW One Night Stand 2006", opponent="John Cena",
         stip="As ECW Representative: Rob Van Dam wins and Heyman counts the pin after the referee is down",
         title="WWE Championship"),
    # ---- WWE 2012-2020
    dict(result="W", date="2013-08-18", promo="WWE",
         event="SummerSlam 2013", opponent="CM Punk",
         stip="Managed: Brock Lesnar wins a no disqualification match over Heyman's former client",
         title=""),
    dict(result="W", date="2013-09-15", promo="WWE", type="tag", landmark=True,
         event="Night of Champions 2013", opponent="CM Punk",
         stip="In ring: no DQ handicap elimination with Curtis Axel; Heyman pins Punk at 15:56 after Ryback interferes",
         title=""),
    dict(result="W", date="2014-04-06", promo="WWE", landmark=True,
         event="WrestleMania XXX", opponent="The Undertaker",
         stip="Managed: Brock Lesnar ends the 21-0 WrestleMania streak", title=""),
    dict(result="W", date="2014-08-17", promo="WWE",
         event="SummerSlam 2014", opponent="John Cena",
         stip="Managed: Brock Lesnar takes the title", title="WWE World Heavyweight Championship"),
    dict(result="W", date="2017-04-02", promo="WWE",
         event="WrestleMania 33", opponent="Goldberg",
         stip="Managed: Brock Lesnar starts a 504-day reign", title="WWE Universal Championship"),
    # ---- WWE 2020-2026
    dict(result="W", date="2020-08-30", promo="WWE", landmark=True,
         event="Payback 2020", opponent="The Fiend & Braun Strowman",
         stip="Managed: triple threat; Roman Reigns wins with Heyman as special counsel",
         title="WWE Universal Championship"),
    dict(result="W", date="2022-04-03", promo="WWE",
         event="WrestleMania 38, Night 2", opponent="Brock Lesnar",
         stip="Managed: Roman Reigns unifies the titles against Heyman's old client",
         title="Undisputed WWE Universal Championship"),
    dict(result="W", date="2023-04-02", promo="WWE",
         event="WrestleMania 39, Night 2", opponent="Cody Rhodes",
         stip="Managed: Roman Reigns retains", title="Undisputed WWE Universal Championship"),
    dict(result="L", date="2024-04-07", promo="WWE", landmark=True,
         event="WrestleMania XL, Night 2", opponent="Cody Rhodes",
         stip="Managed: Roman Reigns' 1,316-day reign ends", title="Undisputed WWE Universal Championship"),
    dict(result="W", date="2024-11-30", promo="WWE", type="tag", landmark=True,
         event="Survivor Series: WarGames 2024", opponent="The new Bloodline (Solo Sikoa, Jacob Fatu, Bronson Reed, Tama Tonga)",
         stip="Managed: OG Bloodline with CM Punk as the fifth man; Reigns spears Sikoa; Heyman outside the cage",
         title=""),
    dict(result="W", date="2025-04-19", promo="WWE", landmark=True,
         event="WrestleMania 41, Night 1", opponent="Roman Reigns & CM Punk",
         stip="Managed: walked out with Punk, then handed Seth Rollins the win in the triple threat",
         title=""),
    dict(result="L", date="2026-04-19", promo="WWE",
         event="WrestleMania 42", opponent="Oba Femi",
         stip="Managed: Brock Lesnar loses, leaves his gear in the ring and embraces Heyman", title=""),
    dict(result="W", date="2026-05-31", promo="WWE",
         event="Clash in Italy", opponent="Oba Femi",
         stip="Managed: Brock Lesnar wins with Heyman at ringside", title=""),
    dict(result="L", date="2026-08-01", promo="WWE", landmark=True,
         event="SummerSlam 2026, Night 1", opponent="Oba Femi",
         stip="Managed: Hell in a Cell; Lesnar announced his retirement three days later", title=""),
]

DATA = dict(
    slug="paul-heyman",
    name="Paul Heyman",
    realname="Paul Heyman",
    epithet="The Wiseman",
    hook="Clients, Promotions & the Record",
    art="paul-heyman",

    meta_desc=("Paul Heyman: Paul E. Dangerously and the Dangerous Alliance in WCW, ECW booker and "
               "owner from 1993 to 2001, SmackDown head writer, advocate for Brock Lesnar and CM "
               "Punk, Wiseman to Roman Reigns, 2024 WWE Hall of Famer. Sourced record and career."),
    og_desc=("Paul Heyman's sourced dossier: the Dangerous Alliance, ECW from booker to bankruptcy, "
             "Lesnar's advocate, CM Punk, The Bloodline, WarGames 2024, the Hall of Fame and The "
             "Vision."),
    tw_desc="Paul Heyman: ran ECW, wrote SmackDown, talked for Lesnar, counseled Reigns, and is in two halls of fame.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1987",
    vitals_tagline="Advocate, promoter, Wiseman",
    support_note="Merch &middot; Site &middot; Watch",
    sp_items=[
        dict(ic="PH", title="Paul Heyman Merch", sub="WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="HH", title="heymanhustle.com", sub="His site",
             tag="Visit", href="https://www.heymanhustle.com/"),
        dict(ic="ECW", title="ECW on Wrestle Lore", sub="The promotion he ran",
             tag="Read", href="/promotions/ecw/"),
        dict(ic="WWE", title="WWE.com", sub="Official site", tag="Visit", charity=True,
             href="https://www.wwe.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2024 &middot; ECW owner 1995&ndash;2001 &middot; the voice behind Lesnar and Reigns",
    hero_tag="The Bronx, New York &middot; <em>WCW &middot; ECW &middot; WWE &middot; manager since 1987</em>",
    now_label="NOW",
    now_bold="WWE manager, no client as last reported",
    now_tail=(" &middot; left The Vision on Raw on July 13, 2026; Brock Lesnar retired on August 4; "
              "Oba Femi turned down his offer on Raw on October 12, 2026"),
    hstats=[
        dict(value="2024",  x=False, label="WWE Hall of Fame Class"),
        dict(value="1,316", x=False, label="Day Reign He Counseled"),
        dict(value="8",     x=False, label="Years Running ECW"),
        dict(value="2005",  x=False, label="Observer Hall of Fame"),
    ],
    ghost_link="From a press pass at 14 to the man every champion wants talking for him",
    vlabel="Est. 1987 &middot; The Bronx, New York",
    mono="PH",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Paul Heyman</b> has spent four decades as the man who talks so the wrestler does not "
        "have to. He was born in the Bronx on September 11, 1965. At 14 he had a press pass to "
        "Madison Square Garden. At 20 he was a photographer and then a producer at Studio 54, "
        "where his Wrestle Party '85 show featured Bam Bam Bigelow's debut. He made his "
        "managerial debut on January 2, 1987 and by February he was <b>Paul E. Dangerously</b>, "
        "the heel manager, in Florida, Memphis and the AWA. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1992</span>'
        '<span class="pull-cap">PWI Manager of the Year, the year the Dangerous Alliance held the U.S. and world tag titles</span></span>'
        "In WCW he managed the Original Midnight Express, sat beside Jim Ross on commentary, and "
        "in November 1991 launched the Dangerous Alliance: Rick Rude, Arn Anderson, Bobby Eaton, "
        "Larry Zbyszko, Steve Austin and Madusa. Rude beat Sting for the United States title on "
        "launch night. The group lost the 1992 WarGames match and was gone by the end of that "
        "year. Heyman left WCW in early 1993 after clashing with Bill Watts.",

        "Then came the promotion he is most tied to. He joined Eastern Championship Wrestling in "
        "1993 as a promo coach and became head booker that September. In August 1994 Shane "
        "Douglas threw down the NWA title, and the company became Extreme Championship "
        "Wrestling. Heyman bought out Tod Gordon in May 1995 and ran "
        '<a href="/promotions/ecw/">ECW</a> as sole owner until its last show on April 4, 2001. '
        '<span class="pull" aria-hidden="true"><span class="pull-fig">$7M+</span>'
        '<span class="pull-cap">liabilities cited when ECW filed for bankruptcy in 2001</span></span>'
        "The Observer named him Best Booker four years running, 1994 to 1997. ECW reached "
        "pay-per-view with Barely Legal in April 1997. It went bankrupt in 2001 with more than $7 "
        "million in liabilities, and WWE bought what was left in bankruptcy court on January 28, "
        "2003. The Dangerous Alliance name came with him: in February 1995 "
        '<a href="/wrestlers/taz/">Taz</a>, then the Tazmaniac, won the ECW tag titles with Sabu '
        "under it. When WWE revived ECW as a brand in 2006, Heyman's two storyline draft picks "
        "were Rob Van Dam and Kurt Angle.",

        "WWE hired him in 2001, first as a Raw commentator and then as the voice of the ECW side of "
        "the Invasion. In 2002 he became Brock Lesnar's agent and, from July 2002 to February 2003, "
        "head writer of SmackDown. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">21&ndash;0</span>'
        '<span class="pull-cap">The Undertaker&rsquo;s WrestleMania streak, ended by Heyman&rsquo;s client at WrestleMania XXX</span></span>'
        "Lesnar beat The Rock at SummerSlam 2002 with Heyman in his corner. Heyman ran the "
        "revived ECW brand in 2006 and counted the pin himself when Rob Van Dam beat John Cena "
        "for the WWE title at One Night Stand. He was sent home that December. He came back in "
        "2012 as Lesnar's advocate and CM Punk's, and from 2014 to 2020 his client ended the "
        "streak, beat John Cena and Goldberg for world titles, and held the Universal title for "
        "504 days. He was executive director of Raw from 2019 to June 2020.",

        "One correction that matters: Heyman did not wrestle in WarGames. The WarGames match in "
        "his story is Survivor Series on November 30, 2024. He revealed CM Punk as the fifth man "
        "for the original Bloodline, walked out to make Punk and Roman Reigns work together before "
        "the cage portion began, and watched the win from outside the cage. Punk then reminded "
        "him of the favor he was owed. No Heyman role was found in the 2023 WarGames event. His "
        "real in-ring résumé is short: a 1991 mixed tag loss with Arn Anderson, a 2002 tag win "
        "beside Lesnar, a 2003 cage loss to Lesnar, and a 2013 pinfall over CM Punk.",

        "In August 2020 he became <b>special counsel</b> to Roman Reigns, the Wiseman of The "
        "Bloodline, for a title reign that ran 1,316 days until Cody Rhodes ended it at "
        "WrestleMania XL. WWE announced him first for its 2024 Hall of Fame class, and Reigns "
        "inducted him in Philadelphia. At WrestleMania 41 he walked out with Punk and handed the "
        "main event to Seth Rollins, then rebranded as the Oracle of The Vision. Rollins was "
        "pushed out of the group in October 2025 and attacked Heyman in March 2026. Heyman was "
        "beside Lesnar for his final run against Oba Femi in 2026, left The Vision on July 13, "
        "and lost his client when Lesnar retired in August. On October 12, 2026 he tried to sign "
        "Femi on Raw and got turned down.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WCW", "ECW", "WWE"],
        promo_labels={"WCW": "WCW", "ECW": "ECW brand", "WWE": "WWE"},
        stats=[
            ("4",    "Dated in-ring bouts"),
            ("17",   "Managed landmarks"),
            ("1991", "First dated bout"),
            ("2013", "Pinned CM Punk"),
            ("2002", "Pinned Jeff Hardy"),
            ("0",    "Titles held"),
        ],
        lead=("He is a manager first, so this table holds two kinds of rows. Rows marked "
              "&ldquo;In ring&rdquo; are the four dated matches he wrestled himself. Rows marked "
              "&ldquo;Managed&rdquo; are landmark matches of his clients, and the result shown is "
              "the client&rsquo;s. This is a highlight set, not a career count, and no win&ndash;loss "
              "total is published because none was verified. Filter by promotion or match type, "
              "tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",    "Wrestling titles"),
            ("2",    "Halls of fame"),
            ("5",    "Observer Best Booker"),
            ("2",    "PWI Manager of the Year"),
        ],
        lead=("He never held a wrestling championship. His honors are for the jobs he actually "
              "did: booking, talking and managing."),
        rows=[
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2024 &middot; first inductee announced &middot; inducted by Roman "
                     "Reigns in Philadelphia, April 5, 2024"),
            dict(ic="WO", name="Wrestling Observer Newsletter Hall of Fame", count="1",
                 sub="Class of 2005"),
            dict(ic="BK", name="Observer Best Booker", count="5",
                 sub="1994, 1995, 1996, 1997 (ECW) and 2002 (SmackDown head writer)"),
            dict(ic="NW", name="Observer Best Non-Wrestler", count="&ndash;",
                 sub="Multiple years between 2001 and 2024 &middot; also Best Non-Wrestler of the "
                     "Decade, 2010s"),
            dict(ic="MI", name="Observer Best on Interviews", count="2",
                 sub="2013 and 2014 &middot; also Best on Interviews of the Decade, 2010s"),
            dict(ic="CC", name="Observer Best Color Commentator", count="1", sub="1991"),
            dict(ic="FY", name="Observer Feud of the Year", count="1",
                 sub="2023, The Bloodline vs. Kevin Owens and Sami Zayn"),
            dict(ic="PW", name="PWI Manager of the Year", count="2", sub="1992 and 2020"),
            dict(ic="PW", name="PWI Faction of the Year", count="1", sub="2022, The Bloodline"),
            dict(ic="PW", name="PWI Best Promo Artist", count="1", sub="2025"),
            dict(ic="SL", name="Slammy and WWE Year-End Awards", count="3",
                 sub="Best on the Mic 2018 (Slammy and Year-End Award) &middot; Mic Drop of the Year 2024"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He has always been the one holding the microphone for the group.",
        cards=[
            dict(era="WCW &middot; 1988&ndash;1990",
                 name="The Original Midnight Express",
                 members="Dennis Condrey, Randy Rose; manager Paul E. Dangerously",
                 desc="His first WCW act, and a direct answer to Jim Cornette's Midnight Express. "
                      "At Chi-Town Rumble Heyman teamed with Jack Victory and Randy Rose in a six-man tag against Cornette's team and lost when Rose was pinned."),
            dict(era="WCW &middot; 1991&ndash;1992",
                 name="The Dangerous Alliance",
                 members="Rick Rude, Arn Anderson, Bobby Eaton, Larry Zbyszko, Steve Austin, Madusa",
                 desc="Launched after Rude took the U.S. title from Sting on November 19, 1991. "
                      "Anderson and Eaton won the world tag titles. The group lost WarGames on May "
                      "17, 1992 and was gone by the end of November."),
            dict(era="ECW &middot; 1993&ndash;2001",
                 name="Extreme Championship Wrestling",
                 members="Booker from September 1993, sole owner from May 1995",
                 desc="Not a stable but his company. He renamed it in 1994, took it to pay-per-view "
                      "in 1997, and ran it until the last show on April 4, 2001."),
            dict(era="WWF &middot; 2001",
                 name="The Alliance",
                 members="Spokesman for the ECW side of the Invasion",
                 desc="ECW merged with the WCW invaders into The Alliance, which the WWF beat at "
                      "Survivor Series 2001."),
            dict(era="WWE &middot; 2020&ndash;2025",
                 name="The Bloodline",
                 members="Roman Reigns, The Usos, Solo Sikoa, Sami Zayn; Wiseman Paul Heyman",
                 desc="Special counsel from August 2020. PWI Faction of the Year 2022. The new "
                      "Bloodline turned on him in June 2024, and he led the original group's "
                      "WarGames win that November."),
            dict(era="WWE &middot; 2025&ndash;2026",
                 name="The Vision",
                 members="Seth Rollins, Bron Breakker, Bronson Reed; later Logan Paul, Austin Theory",
                 desc="Formed after WrestleMania 41, with Heyman as the Oracle. Rollins was exiled "
                      "in October 2025. Heyman walked away on Raw on July 13, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One voice, many job titles.",
        cards=[
            dict(mono="PE", era="CWF &middot; CWA &middot; AWA &middot; WCW &middot; 1987&ndash;1993",
                 name="Paul E. Dangerously",
                 desc="The heel manager, from February 1987. He managed the "
                      "Midnight Express, called WCW on TBS, and built the Dangerous Alliance."),
            dict(mono="EC", era="ECW &middot; 1993&ndash;2001", name="Paul E., the ECW boss",
                 desc="Head booker, then sole owner. Five Observer Best Booker awards cover his ECW "
                      "and SmackDown years together."),
            dict(mono="HW", era="WWE &middot; 2002&ndash;2003", name="SmackDown head writer",
                 desc="Head writer from July 2002 to February 2003 while managing Lesnar on screen, "
                      "then SmackDown General Manager from October 2003 to March 2004."),
            dict(mono="AD", era="WWE &middot; 2012&ndash;2020", name="The advocate",
                 desc="Lesnar's on-screen legal representative from May 2012, and CM Punk's, "
                      "Curtis Axel's and Cesaro's. A client of his became a Heyman Guy."),
            dict(mono="WM", era="WWE &middot; 2020&ndash;2025", name="The Wiseman",
                 desc="Special counsel to Roman Reigns for the 1,316-day reign and through The "
                      "Bloodline's split."),
            dict(mono="OR", era="WWE &middot; 2025&ndash;2026", name="The Oracle",
                 desc="The name he took for The Vision after WrestleMania 41."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Ringside photographer to Hall of Famer, without ever needing a title belt.",
        rows=[
            dict(year="1980", title="Press pass at 14",
                 desc="The WWWF gives him a press pass to Madison Square Garden."),
            dict(year="1985", title="Studio 54",
                 desc="Photographer, then producer. His Wrestle Party '85 features Bam Bam Bigelow's debut."),
            dict(year="1987", title="Paul E. Dangerously",
                 desc="Managerial debut on January 2; Championship Wrestling from Florida in February; then Memphis, the AWA and Windy City Wrestling."),
            dict(year="1988", title="Jim Crockett Promotions",
                 desc="Joins the company that becomes WCW, managing the Original Midnight Express."),
            dict(year="1991", title="The Dangerous Alliance",
                 desc="Rick Rude beats Sting for the U.S. title at Clash XVII on November 19, and the group is announced."),
            dict(year="1992", title="WarGames, then the exit",
                 desc="The Alliance loses WarGames on May 17. He fires Madusa at Halloween Havoc. The group is gone by the end of November."),
            dict(year="1993", title="ECW booker",
                 desc="Leaves WCW early in the year, joins Eastern Championship Wrestling, and becomes head booker in September."),
            dict(year="1994", title="Extreme",
                 desc="Shane Douglas throws down the NWA title in August, and the promotion becomes Extreme Championship Wrestling."),
            dict(year="1995", title="Sole owner",
                 desc="Buys Tod Gordon's remaining interest in May."),
            dict(year="1997", title="Barely Legal",
                 desc="ECW's first pay-per-view, in April."),
            dict(year="2001", title="ECW closes; WWF calls",
                 desc="Replaces Jerry Lawler on Raw commentary in March. ECW's last show is April 4, and the company files for bankruptcy."),
            dict(year="2002", title="Lesnar and SmackDown",
                 desc="Lesnar's agent. Head writer of SmackDown from July. Lesnar beats The Rock at SummerSlam. Heyman turns on him at Survivor Series."),
            dict(year="2003", title="General Manager",
                 desc="WWE buys ECW's assets on January 28. Heyman becomes SmackDown General Manager in October."),
            dict(year="2005", title="ECW One Night Stand",
                 desc="Head writer of Ohio Valley Wrestling, where he backs CM Punk. The ECW reunion show runs June 12."),
            dict(year="2006", title="The ECW brand",
                 desc="Counts the pin as Rob Van Dam beats John Cena on June 11. Sent home after December to Dismember; leaves WWE on December 17."),
            dict(year="2012", title="The advocate returns",
                 desc="Back in May as Brock Lesnar's representative. Later that year he partners with WWE Champion CM Punk."),
            dict(year="2013", title="Punk versus his old client",
                 desc="Lesnar beats Punk at SummerSlam. Heyman pins Punk himself at Night of Champions on September 15."),
            dict(year="2014", title="The streak",
                 desc="Lesnar ends The Undertaker's streak at WrestleMania XXX and beats John Cena for the title at SummerSlam."),
            dict(year="2017", title="Universal Champion's advocate",
                 desc="Lesnar beats Goldberg at WrestleMania 33 and holds the title for 504 days."),
            dict(year="2019", title="Executive Director of Raw",
                 desc="Runs Raw creative until June 2020, when Bruce Prichard replaces him."),
            dict(year="2020", title="Special counsel",
                 desc="Joins Roman Reigns in August. Reigns wins the Universal title at Payback on August 30."),
            dict(year="2022", title="Undisputed",
                 desc="Betrays Lesnar at the Royal Rumble. Reigns beats Lesnar at WrestleMania 38 to unify the titles."),
            dict(year="2024", title="Hall of Fame, then WarGames",
                 desc="Inducted by Reigns on April 5. Reigns loses to Cody Rhodes on April 7. The new Bloodline attacks Heyman in June. He leads the original group to the WarGames win on November 30."),
            dict(year="2025", title="The Oracle",
                 desc="Turns on Punk and Reigns at WrestleMania 41 on April 19 and forms The Vision with Seth Rollins."),
            dict(year="2026", title="Lesnar's last run",
                 desc="Written off TV in March after a Rollins attack. Beside Lesnar against Oba Femi at WrestleMania 42, Clash in Italy and SummerSlam. Leaves The Vision on July 13. Lesnar retires August 4. Femi turns him down on October 12."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="His feuds are with the clients he lost and the ones he left.",
        cards=[
            dict(name="CM Punk", slug="cm-punk",
                 desc="He backed Punk in OVW in 2005 and became his advocate in 2012. Then he chose "
                      "Lesnar, pinned Punk himself at Night of Champions 2013, called in Punk for "
                      "WarGames 2024, and turned on him at WrestleMania 41."),
            dict(name="Brock Lesnar", slug="brock-lesnar",
                 desc="His client in 2002, betrayed at Survivor Series 2002, beaten in a 2003 cage "
                      "match, his client again from 2012, betrayed at the 2022 Royal Rumble, and back "
                      "beside him for the last run in 2026."),
            dict(name="Roman Reigns", slug="roman-reigns",
                 desc="Special counsel for the 1,316-day reign and the man who inducted him into the "
                      "Hall of Fame. Heyman walked out on him at WrestleMania 41."),
            dict(name="Seth Rollins", slug="seth-rollins",
                 desc="Cashed in on Lesnar at WrestleMania 31, then became Heyman's partner in The "
                      "Vision in 2025. He was pushed out in October 2025 and attacked Heyman in March "
                      "2026."),
            dict(name="Sting", slug="sting",
                 desc="Lost the U.S. title to Rick Rude through Dangerously's contract trick in 1991 "
                      "and led the team that beat the Alliance in WarGames in 1992."),
            dict(name="Jim Cornette",
                 desc="The rival manager. Two Midnight Expresses, a six-man tag at Chi-Town Rumble "
                      "that Cornette's side won, and a tuxedo match that Cornette also won."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="The rest of the résumé.",
        rows=[
            dict(when="2002", title="Rollerball", kind="Film",
                 desc="Plays a sports announcer."),
            dict(when="2013", title="WWE 2K14", kind="Game",
                 desc="Cover star. He has appeared in WWE games through WWE 2K26."),
            dict(when="Book", title="Death Clutch", kind="Book",
                 desc="Collaborated on Brock Lesnar's autobiography."),
            dict(when="2016", title="Countdown", kind="Film",
                 desc="An uncredited role."),
            dict(when="Film", title="Tony n' Tina's Wedding", kind="Film",
                 desc="Plays Gino in the film adaptation."),
            dict(when="Agency", title="The Looking4Larry Agency", kind="Business",
                 desc="Co-founder of the New York City firm."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("2",   "Halls of fame"),
            ("5",   "Observer Best Booker"),
            ("8",   "Years running ECW"),
        ],
        rows=[
            dict(name="Managed the man who ended the streak",
                 sub="Brock Lesnar beat The Undertaker at WrestleMania XXX on April 6, 2014, ending a 21-0 run."),
            dict(name="Counseled a 1,316-day title reign",
                 sub="Roman Reigns, from Payback on August 30, 2020 to WrestleMania XL on April 7, 2024."),
            dict(name="Ran a national promotion for eight years",
                 sub="ECW head booker from September 1993, sole owner from May 1995, last show April 4, 2001."),
            dict(name="Five Observer Best Booker awards",
                 sub="1994 through 1997 for ECW and 2002 for SmackDown."),
            dict(name="First inductee of the 2024 WWE Hall of Fame class",
                 sub="Inducted by Roman Reigns in Philadelphia."),
            dict(name="Observer Hall of Fame, 2005",
                 sub="Nineteen years before WWE's."),
            dict(name="Counted the pin on a WWE title change",
                 sub="As ECW Representative at One Night Stand, June 11, 2006, when Rob Van Dam beat John Cena."),
            dict(name="Pinned CM Punk",
                 sub="Night of Champions, September 15, 2013, at 15:56 of a handicap elimination match."),
            dict(name="Manager of the Year in two eras",
                 sub="PWI, 1992 with the Dangerous Alliance and 2020 with Roman Reigns."),
        ],
        footnote=("No win-loss total appears on this page. The four dated bouts he wrestled are in the "
                  "record table; the 2003 cage match rests on one review."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Paul_Heyman"),
        dict(k="Wikipedia", v="The Dangerous Alliance", href="https://en.wikipedia.org/wiki/Dangerous_Alliance"),
        dict(k="Wrestle Lore", v="ECW promotion hub", href="/promotions/ecw/"),
        dict(k="WWE.com", v="Night of Champions 2013 handicap match",
             href="https://www.wwe.com/shows/nightofchampions/2013/cm-punk-vs-intercontinental-champion-curtis-axel-paul-heyman-handicap-eliminatio"),
        dict(k="F4W", v="WarGames 2024 result",
             href="https://www.f4wonline.com/news/wwe/results/og-bloodline-wins-wargames-match-at-wwe-survivor-series"),
        dict(k="F4W", v="Roman Reigns to induct Heyman into the Hall of Fame",
             href="https://www.f4wonline.com/?p=113814"),
        dict(k="Fightful", v="WrestleMania 41 Night 1 results",
             href="https://www.fightful.com/wrestling/results/wwe-wrestlemania-41-saturday-4192025-results-seth-rollins-vs-roman-reigns-vs-cm-punk-more"),
        dict(k="Wrestling Inc", v="Status report, October 30, 2026",
             href="https://www.wrestlinginc.com/2301927/paul-heyman-return-wwe-tv-vision-bron-breakker/"),
        dict(k="Heyman Hustle", v="His site", href="https://www.heymanhustle.com/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/paul-heyman.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Paul Heyman own ECW?",
            a="Yes. He joined Eastern Championship Wrestling in 1993, became head booker that "
              "September, and bought Tod Gordon's remaining interest in May 1995 to become sole "
              "owner. ECW held its last event on April 4, 2001 and filed for bankruptcy that year, "
              "citing more than $7 million in liabilities. WWE bought its remaining assets on "
              "January 28, 2003.",
            q_ld="Did Paul Heyman own ECW?",
            a_ld="Yes. Paul Heyman became ECW's head booker in September 1993 and its sole owner in "
                 "May 1995. ECW held its last event on April 4, 2001 and filed for bankruptcy in "
                 "2001. WWE acquired ECW's remaining assets on January 28, 2003."),
        dict(
            q="Who was in the Dangerous Alliance?",
            a="Rick Rude, Arn Anderson, Bobby Eaton, Larry Zbyszko, Steve Austin and Madusa, managed "
              "by Paul E. Dangerously in WCW from November 1991. Rude won the U.S. title, Anderson "
              "and Eaton won the world tag titles, and the group lost WarGames to Sting's Squadron at "
              "WrestleWar on May 17, 1992.",
            q_ld="Who was in Paul Heyman's Dangerous Alliance?",
            a_ld="The WCW Dangerous Alliance, managed by Paul E. Dangerously (Paul Heyman), was Rick "
                 "Rude, Arn Anderson, Bobby Eaton, Larry Zbyszko, Steve Austin and Madusa. It formed "
                 "in November 1991 and lost the WarGames match at WrestleWar on May 17, 1992."),
        dict(
            q="Was Paul Heyman the head writer of SmackDown?",
            a="Yes, from July 2002 to February 2003, while he managed Brock Lesnar on screen. The "
              "Observer named him Best Booker for 2002. He was later SmackDown General Manager on "
              "screen from October 2003 to March 2004.",
            q_ld="Was Paul Heyman the head writer of SmackDown?",
            a_ld="Yes. Paul Heyman was head writer of WWE SmackDown from July 2002 to February 2003. "
                 "The Wrestling Observer Newsletter named him Best Booker for 2002."),
        dict(
            q="Did Paul Heyman wrestle in WarGames?",
            a="No. At Survivor Series on November 30, 2024 he revealed CM Punk as the fifth member of "
              "the original Bloodline team, came out to unite Punk and Roman Reigns before the cage "
              "portion, and watched from outside the cage as Reigns pinned Solo Sikoa. No role for "
              "him was found in the 2023 WarGames event.",
            q_ld="Did Paul Heyman compete in the WarGames match?",
            a_ld="No. Paul Heyman did not wrestle in WarGames. At Survivor Series: WarGames on "
                 "November 30, 2024 he managed the original Bloodline team, with CM Punk as its fifth "
                 "member, and watched from outside the cage as the team won."),
        dict(
            q="Has Paul Heyman ever wrestled a match?",
            a="A few. He and Arn Anderson lost to Rick Steiner and Missy Hyatt at the 1991 Great "
              "American Bash. He and Brock Lesnar beat the Hardy Boyz at Judgment Day 2002, with "
              "Heyman pinning Jeff. Lesnar beat him in a 2003 cage match. He and Curtis Axel beat CM "
              "Punk at Night of Champions 2013, and Heyman got the pin.",
            q_ld="Has Paul Heyman ever wrestled a match?",
            a_ld="Yes, rarely. Paul Heyman's dated matches include a tag loss with Arn Anderson at "
                 "WCW's Great American Bash on July 14, 1991, a tag win with Brock Lesnar over the "
                 "Hardy Boyz at Judgment Day on May 19, 2002, and a handicap win with Curtis Axel "
                 "over CM Punk at Night of Champions on September 15, 2013."),
        dict(
            q="When did Paul Heyman go into the WWE Hall of Fame?",
            a="Class of 2024. WWE announced him as the first inductee, and Roman Reigns inducted him "
              "in Philadelphia on April 5, 2024, two nights before WrestleMania XL Night 2. He was "
              "already in the Wrestling Observer Hall of Fame, class of 2005.",
            q_ld="When was Paul Heyman inducted into the WWE Hall of Fame?",
            a_ld="Paul Heyman was inducted into the WWE Hall of Fame as the headliner of the Class of "
                 "2024, in Philadelphia on April 5, 2024. Roman Reigns inducted him."),
        dict(
            q="Why did Paul Heyman turn on Roman Reigns and CM Punk?",
            a="At WrestleMania 41 on April 19, 2025 he walked out with Punk in the triple threat main "
              "event, then turned on both Punk and Reigns and helped Seth Rollins win. He and Rollins "
              "then formed The Vision with Bron Breakker and Bronson Reed.",
            q_ld="When did Paul Heyman betray Roman Reigns and CM Punk?",
            a_ld="Paul Heyman betrayed Roman Reigns and CM Punk at WrestleMania 41 Night 1 on April "
                 "19, 2025, helping Seth Rollins win the triple threat main event. He then formed The "
                 "Vision with Rollins, Bron Breakker and Bronson Reed."),
        dict(
            q="Did Paul Heyman manage Brock Lesnar?",
            a="Twice over. He was Lesnar's agent from 2002 until he turned on him at Survivor Series "
              "2002, then his advocate from May 2012 to 2020, when he ended The Undertaker's streak "
              "and held the Universal title for 504 days. He rejoined Lesnar for the 2026 run against "
              "Oba Femi, which ended with Lesnar's retirement in August.",
            q_ld="Did Paul Heyman manage Brock Lesnar?",
            a_ld="Yes. Paul Heyman managed Brock Lesnar in 2002 and again from 2012 to 2020, including "
                 "Lesnar's win over The Undertaker at WrestleMania XXX. He was at Lesnar's side again "
                 "in 2026 before Lesnar retired in August 2026."),
        dict(
            q="What is Paul Heyman doing in November 2026?",
            a="He is a WWE on-screen manager without a client as last reported. He left The Vision on "
              "Raw on July 13, 2026, and Brock Lesnar retired on August 4. On Raw on October 12 he "
              "tried to offer Oba Femi a deal and Femi turned him down. Wrestling Inc reported on "
              "October 30, citing Fightful Select, that he is expected back on TV soon.",
            q_ld="What is Paul Heyman doing in 2026?",
            a_ld="As of November 9, 2026, Paul Heyman is a WWE on-screen manager without an active "
                 "client. He left The Vision on July 13, 2026, Brock Lesnar retired in August 2026, "
                 "and Oba Femi rejected his offer on Raw on October 12, 2026."),
        dict(
            q="Did Paul Heyman run Raw?",
            a="Yes. He was executive director of Raw from 2019 until June 2020, when Bruce Prichard "
              "replaced him. He stayed on as an advisor.",
            q_ld="Was Paul Heyman the executive director of WWE Raw?",
            a_ld="Yes. Paul Heyman was executive director of WWE Raw from 2019 to June 2020, when "
                 "Bruce Prichard replaced him."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Name", value="Paul Heyman"),
        dict(label="Born", value="September 11, 1965", sub="the Bronx, New York City &middot; age 61"),
        dict(label="Education", value="SUNY Purchase", sub="Edgemont High School"),
        dict(label="Debut", value="January 2, 1987", sub="as a manager; Paul E. Dangerously from February 1987"),
        dict(label="ECW", value="1993&ndash;2001", sub="head booker September 1993, sole owner May 1995"),
        dict(label="SmackDown head writer", value="July 2002 &ndash; February 2003"),
        dict(label="Raw executive director", value="2019 &ndash; June 2020"),
        dict(label="Hall of Fame", value="WWE 2024 &middot; Observer 2005", sub="inducted by Roman Reigns"),
        dict(label="Also known as", value="Paul E. Dangerously &middot; The Wiseman &middot; The Oracle"),
        dict(label="Website", value="heymanhustle.com"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1965-09-11",
    bornplace="The Bronx, New York City, United States",
    nationality="United States",
    ld=dict(
        alternateName=["Paul E. Dangerously", "The Wiseman", "The Wise Man", "The Oracle"],
        award=["WWE Hall of Fame (Class of 2024)",
               "Wrestling Observer Newsletter Hall of Fame (2005)",
               "Wrestling Observer Best Booker (1994, 1995, 1996, 1997, 2002)",
               "PWI Manager of the Year (1992, 2020)",
               "PWI Faction of the Year (2022, The Bloodline)"],
        knowsAbout=["Professional wrestling", "Wrestling management", "Wrestling booking",
                    "Extreme Championship Wrestling", "WWE", "World Championship Wrestling"],
        description="Paul Heyman is an American professional wrestling manager, promoter and "
                    "executive. As Paul E. Dangerously he led the Dangerous Alliance in WCW. He was "
                    "head booker of ECW from 1993 and its owner from 1995 until it closed in 2001. "
                    "In WWE he was SmackDown head writer from 2002 to 2003, the advocate of Brock "
                    "Lesnar and CM Punk, executive director of Raw, and special counsel to Roman "
                    "Reigns. He was inducted into the WWE Hall of Fame in 2024.",
        sameAs=["https://en.wikipedia.org/wiki/Paul_Heyman",
                "https://www.heymanhustle.com/"],
    ),
)
