# -*- coding: utf-8 -*-
"""Nikita Koloff - dossier data.

Compiled November 16, 2026, FROM data/nikita-koloff.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: his podcast It's Time To Man Up! posted
episodes on November 10 and November 14, 2026 (libsyn feed). Wikipedia says
he runs a ministry and the Universal Wrestling Alliance.

Sections and deliberate omissions:
  * No Signature section: no star rating for a Koloff match was confirmed in
    an opened source.
  * No walk-out band: no entrance theme was verified.
  * No x_url / ig_url: handles not verified.
  * Tag titles are exact to the Mid-Atlantic lineage (wrestling-titles.com):
    two NWA World Tag reigns with Ivan. Reign 1 ended in a match Nikita was
    not in (Ivan and Krusher Khruschev vs the Rock 'n' Roll Express); the date
    is July 8 or 9, 1985 depending on source, so it is a titles line and not a
    row. The disputed 1987 Ivan Koloff and Manny Fernandez reign is Ivan's,
    not Nikita's.
  * Six-Man reign dates were not found; titles only.
  * The brief's "1987 unification as TV/US champion": he lost the US title on
    July 11, 1987. The 1987 unification was the NWA and UWF TV titles at
    Starrcade '87. The US/National unification was September 28, 1986. Both
    are rows.
  * Starrcade '86 is dated November 27, 1986 (F4W); Wikipedia's Koloff
    article says November 26. Flagged in the .md.
  * Magnum T.A.'s page is built in the same wave (/wrestlers/magnum-ta/).
"""

ROWS = [
    # ---- Jim Crockett Promotions: the Russians
    dict(result="W", date="1985-03-18", promo="JCP", type="tag", landmark=True,
         event="Fayetteville, North Carolina", opponent="Dusty Rhodes & Manny Fernandez",
         stip="With Ivan Koloff; first reign", title="NWA World Tag Team Championship"),
    dict(result="L", date="1985-07-06", promo="JCP", landmark=True,
         event="Great American Bash 1985, Charlotte Memorial Stadium", opponent="Ric Flair",
         stip="He called it his favorite match", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1985-10-13", promo="JCP", type="tag",
         event="Charlotte, North Carolina", opponent="The Rock 'n' Roll Express",
         stip="With Ivan Koloff; second reign", title="NWA World Tag Team Championship"),
    dict(result="L", date="1985-11-28", promo="JCP", type="tag", landmark=True,
         event="Starrcade '85, Greensboro", opponent="The Rock 'n' Roll Express",
         stip="Steel cage, with Ivan; Morton rolls up Ivan", title="NWA World Tag Team Championship"),
    dict(result="L", date="1986-02-15", promo="JCP",
         event="House show, Norfolk Scope", opponent="Magnum T.A.",
         stip="Lumberjack match", title=""),
    dict(result="L", date="1986-03-07", promo="JCP",
         event="House show, Norfolk Scope", opponent="Magnum T.A.",
         stip="Steel cage match", title=""),
    dict(result="L", date="1986-07-03", promo="JCP", type="tag",
         event="Great American Bash tour, Washington, D.C.",
         opponent="Road Warrior Hawk, Road Warrior Animal & Magnum T.A.",
         stip="Steel cage six-man, with Ivan and Krusher Khruschev", title=""),
    dict(result="L", date="1986-07-04", promo="JCP",
         event="Great American Bash tour, Memphis", opponent="Ric Flair",
         stip="Singles", title=""),
    dict(result="L", date="1986-07-05", promo="JCP", type="tag",
         event="Great American Bash tour, Charlotte", opponent="Road Warrior Hawk & Road Warrior Animal",
         stip="Double Russian chain match, with Ivan", title=""),
    dict(result="L", date="1986-07-21", promo="JCP", type="tag",
         event="Great American Bash tour, Fayetteville", opponent="Road Warrior Hawk & Road Warrior Animal",
         stip="Steel cage, with Ivan", title=""),
    dict(result="L", date="1986-08-02", promo="JCP",
         event="Great American Bash tour, Atlanta", opponent="Magnum T.A.",
         stip="Best-of-seven; Magnum ties the series", title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1986-08-17", promo="JCP", landmark=True,
         event="Charlotte, North Carolina", opponent="Magnum T.A.",
         stip="Game seven; chain shot while Ivan distracts the referee",
         title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1986-09-28", promo="JCP",
         event="Jim Crockett Promotions", opponent="Wahoo McDaniel",
         stip="Unifies the US and National titles", title="NWA National Heavyweight Championship"),
    # ---- Super Powers
    dict(result="W", date="1986-10-24", promo="JCP", type="tag", landmark=True,
         event="Charlotte, North Carolina", opponent="Ole Anderson & J.J. Dillon",
         stip="Steel cage, with Dusty Rhodes; the face turn", title=""),
    dict(result="D", date="1986-11-27", promo="JCP",
         event="Starrcade '86", opponent="Ric Flair",
         stip="Double disqualification", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1987-04-11", promo="JCP", type="tag", landmark=True,
         event="Jim Crockett Sr. Memorial Cup, final", opponent="Lex Luger & Tully Blanchard",
         stip="With Dusty Rhodes", title=""),
    dict(result="W", date="1987-07-02", promo="JCP", type="tag",
         event="Great American Bash tour, Landover", opponent="Ric Flair, Arn Anderson, Lex Luger & Tully Blanchard",
         stip="Eight-man, with Rhodes and the Road Warriors", title=""),
    dict(result="W", date="1987-07-04", promo="JCP", type="tag", landmark=True,
         event="Great American Bash tour, Atlanta", opponent="The Four Horsemen & J.J. Dillon",
         stip="WarGames, with Rhodes, the Road Warriors and Paul Ellering", title=""),
    dict(result="L", date="1987-07-11", promo="JCP", landmark=True,
         event="Great American Bash tour, Greensboro", opponent="Lex Luger",
         stip="Steel cage; chair shot; reign of nearly 11 months ends",
         title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1987-07-18", promo="JCP",
         event="Great American Bash tour, Charlotte", opponent="Lex Luger",
         stip="By disqualification; no title change", title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1987-07-31", promo="JCP", type="tag",
         event="Great American Bash tour, Miami", opponent="The Four Horsemen & the War Machine",
         stip="WarGames, with Rhodes, the Road Warriors and Ellering", title=""),
    dict(result="W", date="1987-08-27", promo="JCP",
         event="Jim Crockett Promotions", opponent="Tully Blanchard",
         stip="Title change", title="NWA World Television Championship"),
    dict(result="W", date="1987-11-26", promo="JCP", landmark=True,
         event="Starrcade '87, UIC Pavilion, Chicago", opponent="Terry Taylor",
         stip="NWA vs UWF TV title unification; Russian Sickle, 18:58",
         title="NWA World Television Championship"),
    dict(result="L", date="1988-01-30", promo="JCP",
         event="Jim Crockett Promotions", opponent="Mike Rotunda",
         stip="Title change", title="NWA World Television Championship"),
    # ---- WCW
    dict(result="W", date="1991-07-14", promo="WCW", landmark=True,
         event="The Great American Bash 1991, Baltimore Arena", opponent="Sting",
         stip="Russian chain match, as a heel", title=""),
    dict(result="W", date="1992-07-12", promo="WCW", type="tag",
         event="The Great American Bash 1992, Albany, Georgia", opponent="Jushin Liger & Brian Pillman",
         stip="With Ricky Steamboat; tag tournament quarterfinal", title="NWA World Tag Team Championship"),
    dict(result="L", date="1992-07-12", promo="WCW", type="tag",
         event="The Great American Bash 1992, Albany, Georgia", opponent="Terry Gordy & Steve Williams",
         stip="With Steamboat; tournament semifinal", title="NWA World Tag Team Championship"),
    dict(result="L", date="1992-11-08", promo="WCW", landmark=True,
         event="WCW", opponent="Vader",
         stip="Last match, after a herniated neck disc at Halloween Havoc", title=""),
]

DATA = dict(
    slug="nikita-koloff",
    name="Nikita Koloff",
    realname="Nelson Scott Simpson",
    epithet="The Russian Nightmare",
    hook="The Russians, the Super Powers &amp; the US Title",
    art="nikita-koloff",

    meta_desc=("Nikita Koloff: two NWA World Tag Team reigns with Ivan Koloff, the 1986 "
               "best-of-seven with Magnum T.A. for the US title, the Super Powers with Dusty "
               "Rhodes, WarGames, the Lex Luger cage match and the Starrcade '87 TV title "
               "unification. Full sourced record."),
    og_desc=("A Minneapolis kid billed from Moscow. The Russians' tag belts, game seven against "
             "Magnum and the night he walked out next to Dusty Rhodes. Sourced."),
    tw_desc="Nikita Koloff: the Russian Nightmare who won the US title, then became the crowd's Super Power.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1984",
    height_imp="6&#8242;2&#8243;",
    weight_lb="275",
    vitals_tagline="The Russian Nightmare",
    support_note="Listen &middot; Read",
    sp_items=[
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Nikita_Koloff"),
        dict(ic="SP", title="The Super Powers", sub="With Dusty Rhodes", tag="Read",
             href="https://en.wikipedia.org/wiki/The_Super_Powers"),
        dict(ic="MU", title="It's Time To Man Up!", sub="His podcast", tag="Listen", charity=True,
             href="https://sites.libsyn.com/298064/2026"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="2&times; NWA World Tag Team Champion &middot; US Champion 1986 &middot; TV Champion 1987 &middot; 1987 Crockett Cup",
    hero_tag="Minneapolis, Minnesota &middot; billed from Russia &middot; <em>Jim Crockett Promotions "
             "&middot; WCW &middot; 1984&ndash;1992</em>",
    now_label="NOW",
    now_bold="Ministry and podcast",
    now_tail=(" &middot; hosts It's Time To Man Up!, with new episodes in November 2026; runs a "
              "ministry and the Universal Wrestling Alliance"),
    hstats=[
        dict(value="2",    x=True,  label="NWA World Tag Reigns"),
        dict(value="4",    x=True,  label="Six-Man Tag Reigns"),
        dict(value="1986", x=False, label="US Champion"),
        dict(value="1987", x=False, label="Crockett Cup"),
    ],
    ghost_link="From Ivan's nephew to Dusty's partner in ten days",
    vlabel="Est. 1984 &middot; Minneapolis, Minnesota",
    mono="NK",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Nikita Koloff</b> was born Nelson Scott Simpson in Minneapolis and legally took his "
        "ring name in 1984. Jim Crockett Promotions billed him from Russia as Ivan Koloff's "
        "nephew. On March 18, 1985 in Fayetteville, North Carolina, Ivan and Nikita beat Dusty "
        "Rhodes and Manny Fernandez for the NWA World Tag Team Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">NWA World Tag Team reigns with Ivan Koloff, both in 1985</span></span>'
        "Krusher Khruschev joined, and any two of the three defended. Ivan and Khruschev lost "
        "the belts to the Rock 'n' Roll Express that July. Ivan and Nikita won them back on "
        "October 13, 1985 in Charlotte. The Express took them for good in a steel cage at "
        "Starrcade '85 on November 28. He also held the NWA World Six-Man title four times.",

        "In singles he lost to Ric Flair at the first Great American Bash on July 6, 1985, a "
        "match he called his favorite. In 1986 Magnum T.A. was stripped of the United States "
        "title, and the belt went into a best-of-seven series between them. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">8.17.86</span>'
        '<span class="pull-cap">Game seven in Charlotte: Koloff wins the US title</span></span>'
        "Koloff won the first three, Magnum the next three. In Charlotte on August 17, 1986, "
        "Ivan distracted the referee and Nikita hit Magnum with a chain. On September 28 he "
        "beat Wahoo McDaniel to fold the National title into the US title.",

        "Magnum's car crash on October 14, 1986 ended his career. Ten days later in Charlotte, "
        "Dusty Rhodes walked out with Koloff as his partner, and they beat Ole Anderson and "
        "J.J. Dillon in a cage. The Super Powers won the 1987 Crockett Cup over Lex Luger and "
        "Tully Blanchard. With the Road Warriors they beat the Four Horsemen in WarGames. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1987</span>'
        '<span class="pull-cap">PWI Feud of the Year and Most Inspirational Wrestler</span></span>'
        "Luger took his US title in a Greensboro cage on July 11, 1987, after a chair shot. "
        "Koloff won the NWA TV title from Blanchard on August 27. At Starrcade '87 he beat Terry "
        "Taylor with the Russian Sickle to unify the NWA and UWF TV titles.",

        "His first wife, Mandy, had Hodgkin's disease. He left in November 1988 to care for her, "
        "and she died on June 14, 1989. He came back to WCW as a heel in 1991 and beat Sting in "
        "a Russian chain match at the Great American Bash. In 1992 he teamed with Ricky "
        "Steamboat and feuded with Rick Rude and Vader. A herniated neck disc at Halloween Havoc "
        "led to his last match, a loss to Vader on November 8, 1992. He became a born-again "
        "Christian in 1993. In November 2026 he is still hosting his podcast, It's Time To Man Up!",

        "Some details need care. Wikipedia's infobox dates his debut to June 24, 1984 and its "
        "text says June 5. Sources put the first tag title loss on July 8 or July 9, 1985, and "
        "Nikita was not in that match. Wikipedia's Koloff article dates Starrcade '86 to November "
        "26. F4W lists it on November 27, which this page uses. Wikipedia also says the "
        "best-of-seven was tied after six matches &ldquo;with one no contest.&rdquo;",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["JCP", "WCW"],
        promo_labels={"JCP": "Jim Crockett / NWA", "WCW": "WCW"},
        stats=[
            ("2&times;", "NWA World Tag titles"),
            ("4&times;", "Six-Man titles"),
            ("1&times;", "US title"),
            ("1&times;", "TV title"),
            ("1987",     "Crockett Cup"),
            ("1992",     "Last match"),
        ],
        lead=("Twenty-eight documented bouts and title changes from 1985 to 1992, a highlight set "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. Filter by promotion or match type, tap a column header to sort, and "
              "turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",    "NWA World Tag reigns"),
            ("4",    "Six-Man reigns"),
            ("1",    "US Heavyweight reign"),
            ("1",    "World TV reign"),
        ],
        lead="Tag gold first, with Ivan. Singles gold after.",
        rows=[
            dict(ic="T", name="NWA World Tag Team Championship", count="2",
                 sub="With Ivan Koloff, Mid-Atlantic lineage &middot; March 18, 1985, Fayetteville, over "
                     "Dusty Rhodes and Manny Fernandez; Krusher Khruschev also defended &middot; lost "
                     "when Ivan and Khruschev fell to the Rock 'n' Roll Express in Shelby, July 8 or 9, "
                     "1985 &middot; October 13, 1985, Charlotte, over the Rock 'n' Roll Express "
                     "&middot; lost in the Starrcade '85 cage, November 28, 1985"),
            dict(ic="6", name="NWA World Six-Man Tag Team Championship", count="4",
                 sub="With Ivan and Don Kernodle, with Ivan and Krusher Khruschev, and with Ivan and "
                     "Baron von Raschke"),
            dict(ic="US", name="NWA United States Heavyweight Championship", count="1",
                 sub="August 17, 1986, game seven over Magnum T.A. &middot; lost to Lex Luger in a "
                     "Greensboro cage July 11, 1987, nearly 11 months"),
            dict(ic="NA", name="NWA National Heavyweight Championship", count="1",
                 sub="September 28, 1986, over Wahoo McDaniel; unified with the US title"),
            dict(ic="TV", name="NWA World Television Championship", count="1",
                 sub="August 27, 1987, from Tully Blanchard &middot; lost to Mike Rotunda January 30, 1988"),
            dict(ic="UT", name="UWF World Television Championship", count="1",
                 sub="Unified November 26, 1987 at Starrcade '87 over Terry Taylor"),
            dict(ic="CC", name="Jim Crockett Sr. Memorial Cup", count="1",
                 sub="April 11, 1987, with Dusty Rhodes, over Lex Luger and Tully Blanchard"),
            dict(ic="HOF", name="Halls of Fame", count="2",
                 sub="George Tragos/Lou Thesz, 2006, with the Frank Gotch Award &middot; NWA Hall of Fame, 2008"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Two teams, on opposite sides of the Cold War angle. The man he beat for the US title '
              'has his own dossier: <a class="opp-link" href="/wrestlers/magnum-ta/">Magnum T.A.</a>.'),
        cards=[
            dict(era="JCP &middot; 1984&ndash;1986",
                 name="The Russians",
                 members="Ivan Koloff, Nikita Koloff, Krusher Khruschev",
                 desc="Two NWA World Tag Team reigns for Ivan and Nikita in 1985, with Khruschev as the "
                      "third man under a rule that let any two defend. Four Six-Man title reigns. Lost "
                      "repeatedly to the Road Warriors on the 1986 Bash tour."),
            dict(era="JCP &middot; 1986&ndash;1988",
                 name="The Super Powers",
                 members="Dusty Rhodes, Nikita Koloff",
                 desc="Formed October 24, 1986 in Charlotte. Won the 1987 Crockett Cup and, with the "
                      "Road Warriors and Paul Ellering, beat the Four Horsemen in WarGames. Split in "
                      "early 1988. Reunited in NWA:TNA in 2003."),
            dict(era="WCW &middot; 1992",
                 name="With Ricky Steamboat",
                 members="Nikita Koloff, Ricky Steamboat",
                 desc="Reached the semifinal of the NWA World Tag Team title tournament at the July 12, "
                      "1992 Great American Bash."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name on the poster, three different men under it.",
        cards=[
            dict(mono="RN", era="1984&ndash;1986", name="The Russian Nightmare",
                 desc="Ivan Koloff's kayfabe nephew, billed from Russia. Finisher: the Russian Sickle clothesline."),
            dict(mono="SP", era="1986&ndash;1988", name="Super Power",
                 desc="Dusty Rhodes's partner and a fan favorite. PWI's Most Inspirational Wrestler of 1987."),
            dict(mono="LT", era="1991&ndash;1992", name="Billed from Lithuania",
                 desc="A heel again in 1991, then a fan favorite in 1992. Billed from Lithuania after "
                      "the Soviet Union dissolved."),
            dict(mono="W4", era="NWA:TNA &middot; 2003", name="Mr. Wrestling IV",
                 desc="Masked attacker of Rhodes, unmasked as Koloff, then Rhodes's ally against S.E.X."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Minneapolis, the Carolinas, WCW, then the pulpit.",
        rows=[
            dict(year="1984", title="Debut",
                 desc="Changes his legal name to Nikita Koloff; briefly trained by Eddie Sharkey."),
            dict(year="1985", title="The Russians",
                 desc="Tag champions with Ivan March 18 and again October 13; lose to Flair at the first "
                      "Bash; lose the belts in the Starrcade cage."),
            dict(year="1986", title="US Champion",
                 desc="Wins game seven over Magnum August 17; unifies the National title September 28."),
            dict(year="1986", title="The turn",
                 desc="Walks out with Dusty Rhodes October 24 in Charlotte."),
            dict(year="1987", title="Super Powers",
                 desc="Crockett Cup April 11; WarGames July 4 and 31; loses the US title to Luger July 11; "
                      "TV Champion August 27; unifies the UWF TV title November 26."),
            dict(year="1988", title="Leave",
                 desc="Loses the TV title January 30; leaves in November to care for his wife."),
            dict(year="1991", title="WCW return",
                 desc="Back as a heel February 24; beats Sting in a Russian chain match July 14."),
            dict(year="1992", title="Last run",
                 desc="Returns in February; feuds with Rick Rude and Vader; last match November 8."),
            dict(year="1993", title="Faith",
                 desc="Becomes a born-again Christian and starts a ministry."),
            dict(year="2003", title="Mr. Wrestling IV",
                 desc="Reunites with Dusty Rhodes in NWA:TNA."),
            dict(year="2006", title="Hall of Fame",
                 desc="George Tragos/Lou Thesz class; Frank Gotch Award July 15. NWA Hall of Fame in 2008."),
            dict(year="2024", title="Sting's last match",
                 desc="In the AEW Revolution crowd March 3 with Magnum T.A."),
            dict(year="2026", title="Man Up",
                 desc="Posts Q&amp;A With Koloff episode 300 on November 10."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who he fought as a Russian, and who he fought as a Super Power.",
        cards=[
            dict(name="Magnum T.A.",
                 desc="The 1986 best-of-seven for the vacant US title. Koloff won game seven on August "
                      "17. After Magnum's crash, Koloff took his spot next to Dusty Rhodes."),
            dict(name="The Rock 'n' Roll Express",
                 desc="Took the tag belts from the Russians in July 1985, lost them back October 13, "
                      "and won them for good in the Starrcade '85 cage."),
            dict(name="Lex Luger",
                 desc="Lost the Crockett Cup final to the Super Powers, then took Koloff's US title in a "
                      "Greensboro cage on July 11, 1987."),
            dict(name="Ric Flair",
                 desc="Beat Koloff at the first Great American Bash in 1985. Double DQ at Starrcade '86. "
                      "Led the Horsemen against the Super Powers in WarGames."),
            dict(name="Road Warrior Hawk",
                 desc="The Road Warriors beat the Russians across the 1986 Bash tour, then teamed with "
                      "Koloff in WarGames in 1987."),
            dict(name="Vader",
                 desc="His last feud. Vader beat him on November 8, 1992 in his final match."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Books, Screen &amp; Podcast",
        lead="After wrestling he kept talking, mostly about faith.",
        rows=[
            dict(when="Various", title="Three books", kind="Books",
                 desc="Wikipedia credits him with three books."),
            dict(when="Various", title="America's Funniest People", kind="TV",
                 desc="One of a few TV and film appearances."),
            dict(when="2004", title="Showdown: Legends of Wrestling", kind="Game",
                 desc="Playable legend."),
            dict(when="2021", title="Retromania Wrestling", kind="Game",
                 desc="Playable legend."),
            dict(when="2026", title="It's Time To Man Up!", kind="Podcast",
                 desc="Host. Episode 300 of Q&amp;A With Koloff posted November 10, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("1987", "PWI Feud of the Year"),
            ("1987", "Most Inspirational"),
            ("2",    "Halls of Fame"),
        ],
        rows=[
            dict(name="Won the best-of-seven",
                 sub="Game seven over Magnum T.A., August 17, 1986."),
            dict(name="Two unifications",
                 sub="US and National titles, September 28, 1986; NWA and UWF TV titles, November 26, 1987."),
            dict(name="1987 Crockett Cup",
                 sub="With Dusty Rhodes, four wins from the second round on."),
            dict(name="Unbeaten in WarGames",
                 sub="The Super Powers won every four-on-four match they worked in 1987 and 1988."),
            dict(name="PWI Feud of the Year 1987",
                 sub="With Rhodes and the Road Warriors against the Four Horsemen."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Tag reigns follow "
                  "the Mid-Atlantic lineage on wrestling-titles.com and Wikipedia."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Nikita Koloff", href="https://en.wikipedia.org/wiki/Nikita_Koloff"),
        dict(k="Wrestling Titles", v="NWA World Tag Team title history",
             href="https://mail.wrestling-titles.com/us/midatlantic/nwa/ma-nwa-t.html"),
        dict(k="Wikipedia", v="The Super Powers", href="https://en.wikipedia.org/wiki/The_Super_Powers"),
        dict(k="WWE.com", v="Great American Bash results, 1985&ndash;1992",
             href="https://www.wwe.com/shows/thebash/wcwera/results"),
        dict(k="PWInsider", v="Best-of-seven, August 17, 1986",
             href="https://pwinsider.com/article/26041/this-day-in-history-nikita-koloff-and-magnum-ta-conclude-their-famous-best-of-seven-series.html?p=1"),
        dict(k="Wikipedia", v="Starrcade '87", href="https://en.wikipedia.org/wiki/Starrcade_%2787:_Chi-Town_Heat"),
        dict(k="Podcast", v="It's Time To Man Up!", href="https://sites.libsyn.com/298064/2026"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/nikita-koloff.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Nikita Koloff really Russian?",
            a="No. He was born Nelson Scott Simpson in Minneapolis, Minnesota, on March 9, 1959. He "
              "changed his legal name to Nikita Koloff in 1984.",
            q_ld="What is Nikita Koloff's real name?",
            a_ld="Nikita Koloff was born Nelson Scott Simpson on March 9, 1959 in Minneapolis, "
                 "Minnesota, and legally changed his name to Nikita Koloff in 1984."),
        dict(
            q="Was Nikita Koloff related to Ivan Koloff?",
            a="Only in storyline. He was billed as Ivan's nephew.",
            q_ld="Were Nikita and Ivan Koloff related?",
            a_ld="No. Nikita Koloff was billed as Ivan Koloff's nephew, but the relationship was a "
                 "storyline."),
        dict(
            q="How many times did Nikita Koloff win the NWA World Tag Team title?",
            a="Twice, both with Ivan Koloff in 1985. They won it March 18 in Fayetteville over Dusty "
              "Rhodes and Manny Fernandez and again October 13 in Charlotte over the Rock 'n' Roll "
              "Express. Krusher Khruschev also defended the belts.",
            q_ld="How many times was Nikita Koloff NWA World Tag Team Champion?",
            a_ld="Nikita Koloff held the NWA World Tag Team Championship twice with Ivan Koloff, "
                 "winning on March 18, 1985 and October 13, 1985."),
        dict(
            q="Who won the Nikita Koloff vs Magnum T.A. best-of-seven?",
            a="Koloff. He won the first three, Magnum the next three, and Koloff took game seven in "
              "Charlotte on August 17, 1986 for the vacant US title.",
            q_ld="Who won the 1986 best of seven series between Nikita Koloff and Magnum T.A.?",
            a_ld="Nikita Koloff won the best-of-seven series on August 17, 1986 in Charlotte, North "
                 "Carolina, and with it the NWA United States Heavyweight Championship."),
        dict(
            q="Who were the Super Powers?",
            a="Dusty Rhodes and Nikita Koloff. They formed on October 24, 1986, after Magnum T.A.'s "
              "car crash, and won the 1987 Crockett Cup.",
            q_ld="Who were the Super Powers in wrestling?",
            a_ld="The Super Powers were Dusty Rhodes and Nikita Koloff, a tag team formed in Jim "
                 "Crockett Promotions on October 24, 1986 that won the 1987 Jim Crockett Sr. "
                 "Memorial Cup."),
        dict(
            q="How did Nikita Koloff lose the US title?",
            a="Lex Luger beat him in a steel cage in Greensboro on July 11, 1987, after a chair shot. "
              "Koloff had held it nearly 11 months.",
            q_ld="When did Nikita Koloff lose the NWA United States title?",
            a_ld="Nikita Koloff lost the NWA United States Heavyweight Championship to Lex Luger on "
                 "July 11, 1987 in Greensboro, North Carolina."),
        dict(
            q="What titles did Nikita Koloff unify?",
            a="Two pairs. He beat Wahoo McDaniel on September 28, 1986 to merge the National title "
              "into the US title. At Starrcade '87 on November 26, 1987 he beat Terry Taylor to unify "
              "the NWA and UWF Television titles.",
            q_ld="Which championships did Nikita Koloff unify?",
            a_ld="Nikita Koloff unified the NWA United States and National Heavyweight titles on "
                 "September 28, 1986 and the NWA and UWF World Television titles at Starrcade '87 on "
                 "November 26, 1987."),
        dict(
            q="Why did Nikita Koloff retire?",
            a="He herniated a disc in his neck at Halloween Havoc on October 25, 1992. His last match "
              "was a loss to Vader on November 8, 1992.",
            q_ld="When did Nikita Koloff wrestle his last match?",
            a_ld="Nikita Koloff's last match was a loss to Vader on November 8, 1992, after a "
                 "herniated neck disc at Halloween Havoc 1992."),
        dict(
            q="What was Nikita Koloff's finisher?",
            a="The Russian Sickle, a clothesline. He won the Starrcade '87 unification match with it.",
            q_ld="What was Nikita Koloff's finishing move?",
            a_ld="Nikita Koloff's finishing move was the Russian Sickle, a clothesline."),
        dict(
            q="What is Nikita Koloff doing now?",
            a="Ministry. He became a born-again Christian in 1993, runs a ministry and the Universal "
              "Wrestling Alliance, and hosts the podcast It's Time To Man Up!, which posted new "
              "episodes in November 2026.",
            q_ld="What does Nikita Koloff do now?",
            a_ld="As of November 2026 Nikita Koloff runs a Christian ministry and hosts the podcast "
                 "It's Time To Man Up!"),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Nelson Scott Simpson", sub="legally Nikita Koloff since 1984"),
        dict(label="Born", value="March 9, 1959", sub="Minneapolis, Minnesota &middot; age 67"),
        dict(label="Billed from", value="Russia", sub="later Lithuania"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="188 cm, as billed"),
        dict(label="Weight", value="275 lb", sub="125 kg &middot; as billed"),
        dict(label="Trained by", value="Eddie Sharkey", sub="briefly"),
        dict(label="Debut", value="1984"),
        dict(label="Last match", value="November 8, 1992", sub="vs Vader"),
        dict(label="Finisher", value="Russian Sickle"),
        dict(label="Teams", value="The Russians &middot; The Super Powers"),
        dict(label="Also known as", value="Mr. Wrestling IV"),
        dict(label="Now", value="Ministry and podcast", sub="It's Time To Man Up!"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1959-03-09",
    bornplace="Minneapolis, Minnesota, United States",
    nationality="United States",
    height_cm=188,
    weight_kg=125,
    ld=dict(
        alternateName=["Nelson Scott Simpson", "Nikita S. Koloff", "The Russian Nightmare", "Mr. Wrestling IV"],
        award=["NWA World Tag Team Championship (2 reigns, with Ivan Koloff)",
               "NWA World Six-Man Tag Team Championship (4 reigns)",
               "NWA United States Heavyweight Championship (1 reign)",
               "NWA National Heavyweight Championship (1 reign)",
               "NWA World Television Championship (1 reign)",
               "UWF World Television Championship (1 reign)",
               "Jim Crockett Sr. Memorial Cup (1987, with Dusty Rhodes)",
               "PWI Feud of the Year (1987)",
               "PWI Most Inspirational Wrestler of the Year (1987)",
               "NWA Hall of Fame (2008)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "Jim Crockett Promotions",
                    "World Championship Wrestling", "Christian ministry"],
        description="Nikita Koloff (born Nelson Scott Simpson) is a retired American professional "
                    "wrestler billed as a Russian. He held the NWA World Tag Team Championship twice "
                    "with Ivan Koloff, won the NWA United States title from Magnum T.A. in a 1986 "
                    "best-of-seven series, formed the Super Powers with Dusty Rhodes and unified the "
                    "NWA and UWF Television titles at Starrcade 1987. He retired in 1992 and leads a "
                    "Christian ministry.",
        sameAs=["https://en.wikipedia.org/wiki/Nikita_Koloff"],
    ),
)
