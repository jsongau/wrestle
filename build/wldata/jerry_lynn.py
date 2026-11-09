# -*- coding: utf-8 -*-
"""Jerry Lynn - dossier data.

Compiled November 9, 2026, from data/jerry-lynn.md (every fact there carries a
URL). New page; there was no earlier Wrestle Lore page to harvest. He has been
retired from the ring since March 23, 2013. The "now" fields describe his actual
standing: an AEW coach and producer (Wrestling Inc., October 25, 2026) and a
member of the ROH Board of Directors since June 8, 2023. He is NOT in the TNA
Hall of Fame; the 2026 class was Konnan, ODB and Amazing Red.

Corrections built in:
  * The ECW World Heavyweight title was won at Anarchy Rulz, October 1, 2000,
    not at Guilty as Charged 2001 (he lost that main event to Rob Van Dam).
  * He never held the ECW World Television title. At Living Dangerously 1999 the
    referee awarded it to him on a time-limit draw; he refused, and RVD retained.
  * RVD won at Hardcore Heaven 1999 (26:57). Lynn won the rematch at Hardcore
    Heaven 2000 (19:54).

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * Signature cards carry no star ratings. None was verified in an opened source.
  * No walk-out band. His entrance theme was not verified.
  * No social links. No official account was verified.
  * Undated bouts (GWF title, the WWA cruiserweight exchange, Sacrifice 2007,
    House Party 1998) are in the prose, not the record table.
"""

ROWS = [
    # ---- ECW
    dict(result="L", date="1999-03-21", promo="ECW", landmark=True,
         event="Living Dangerously", opponent="Rob Van Dam",
         stip="Time-limit draw at 20:00; awarded the title, refused it, restart; RVD retains, 22:18",
         title="ECW World Television Championship"),
    dict(result="L", date="1999-05-16", promo="ECW", landmark=True,
         event="Hardcore Heaven 1999", opponent="Rob Van Dam",
         stip="Singles, 26:57, Van Daminator and Five-Star Frog Splash",
         title="ECW World Television Championship"),
    dict(result="W", date="2000-05-14", promo="ECW", landmark=True,
         event="Hardcore Heaven 2000", opponent="Rob Van Dam",
         stip="Singles, 19:54, two cradle piledrivers; RVD's first loss in two years", title=""),
    dict(result="W", date="2000-10-01", promo="ECW", landmark=True,
         event="Anarchy Rulz, Saint Paul", opponent="Justin Credible",
         stip="Title change in his home state", title="ECW World Heavyweight Championship"),
    dict(result="L", date="2000-11-05", promo="ECW",
         event="November to Remember", opponent="Steve Corino",
         stip="Title change after 35 days", title="ECW World Heavyweight Championship"),
    dict(result="L", date="2001-01-07", promo="ECW",
         event="Guilty as Charged", opponent="Rob Van Dam",
         stip="Main event of ECW's last pay-per-view", title=""),
    # ---- WWF
    dict(result="W", date="2001-04-29", promo="WWF", landmark=True,
         event="Sunday Night Heat", opponent="Crash Holly",
         stip="Title change in his WWF debut match", title="WWF Light Heavyweight Championship"),
    dict(result="L", date="2001-06-05", promo="WWF",
         event="WWF television", opponent="Jeff Hardy",
         stip="Title change after 37 days", title="WWF Light Heavyweight Championship"),
    # ---- TNA
    dict(result="L", date="2002-06-19", promo="TNA", landmark=True,
         event="TNA Weekly PPV #2, Huntsville", opponent="AJ Styles, Low Ki & Psicosis",
         stip="Four-way double elimination for the new title; Styles won", title="X Division Championship"),
    dict(result="W", date="2002-07-03", promo="TNA", type="tag", landmark=True,
         event="TNA Weekly PPV #3, Nashville", opponent="The Rainbow Express",
         stip="Tournament final, with AJ Styles, for the vacant titles",
         title="NWA World Tag Team Championship"),
    dict(result="NC", date="2002-08-14", promo="TNA", type="tag",
         event="TNA Weekly PPV", opponent="Jeff Jarrett & Ron Killings",
         stip="With AJ Styles; double pin, titles vacated by Bob Armstrong",
         title="NWA World Tag Team Championship"),
    dict(result="W", date="2002-08-21", promo="TNA", landmark=True,
         event="TNA Weekly PPV #11, Nashville", opponent="AJ Styles",
         stip="Three-way ladder match; first X Division reign", title="X Division Championship"),
    dict(result="L", date="2002-12-11", promo="TNA",
         event="TNA Weekly PPV #25, Nashville", opponent="Sonny Siaki",
         stip="Ends his second reign after 35 days", title="X Division Championship"),
    dict(result="W", date="2003-04-16", promo="TNA", type="tag",
         event="TNA Weekly PPV #41, Nashville", opponent="Christopher Daniels & Elix Skipper",
         stip="With Amazing Red; second NWA tag reign", title="NWA World Tag Team Championship"),
    dict(result="W", date="2005-08-14", promo="TNA",
         event="Sacrifice 2005", opponent="Sean Waltman",
         stip="Singles, against his old GWF rival", title=""),
    dict(result="L", date="2007-01-14", promo="TNA",
         event="Final Resolution 2007", opponent="Chris Sabin & Christopher Daniels",
         stip="Three-way; Sabin pinned Lynn to take the title from Daniels",
         title="X Division Championship"),
    dict(result="L", date="2007-03-11", promo="TNA",
         event="Destination X 2007", opponent="Chris Sabin",
         stip="Two out of three falls", title=""),
    dict(result="L", date="2013-01-12", promo="TNA",
         event="One Night Only: X-Travaganza", opponent="Rob Van Dam",
         stip="No Disqualification; their last match", title=""),
    # ---- ROH
    dict(result="W", date="2009-04-03", promo="ROH", landmark=True,
         event="Supercard of Honor IV, Houston", opponent="Nigel McGuinness",
         stip="Title change at 45", title="ROH World Championship"),
    dict(result="L", date="2009-06-13", promo="ROH", landmark=True,
         event="Manhattan Mayhem III", opponent="Austin Aries & Tyler Black",
         stip="Three-way dance; Aries took the title", title="ROH World Championship"),
    dict(result="L", date="2012-12-16", promo="ROH",
         event="ROH", opponent="Mike Bennett",
         stip="His last ROH match", title=""),
    # ---- indies
    dict(result="L", date="2008-03-22", promo="IND",
         event="Majestic Twelve, Yonkers", opponent="Kenny Omega",
         stip="Tournament, round two elimination", title=""),
    dict(result="L", date="2008-09-13", promo="IND",
         event="IWC", opponent="Johnny Gargano",
         stip="Title change", title="IWC Super Indy Championship"),
    dict(result="W", date="2012-11-10", promo="IND",
         event="MPX, Bedford, Texas", opponent="Fatal four-way field",
         stip="Won the title, then vacated it", title="MPX Championship"),
    dict(result="W", date="2013-02-09", promo="IND",
         event="Pro Wrestling Syndicate", opponent="Lance Storm",
         stip="His last PWS match", title=""),
    dict(result="W", date="2013-03-23", promo="IND", landmark=True,
         event="Minneapolis Convention Center", opponent="Horace the Psychopath, JB Trask & Sean Waltman",
         stip="Four-way; retirement match, 25 years to the day after his debut", title=""),
]

DATA = dict(
    slug="jerry-lynn",
    name="Jerry Lynn",
    realname="Jeremy Lynn",
    epithet="The New F'N Show",
    hook="Record, Titles &amp; the RVD Series",
    art="jerry-lynn",

    meta_desc=("Jerry Lynn: Minnesota indie product, WCW's Mr. J.L., Rob Van Dam's great ECW "
               "rival, ECW World champion in 2000, WWF Light Heavyweight champion, two-time TNA "
               "X Division and NWA tag champion, ROH World champion in 2009. Full sourced record."),
    og_desc=("The RVD series, the ECW World title at Anarchy Rulz, a title in his WWF debut, "
             "TNA's first X Division era, the ROH World title at 45, and a retirement match 25 "
             "years to the day after his debut."),
    tw_desc="Jerry Lynn: the supporting actor who kept stealing the show, and won world titles in ECW and ROH.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1988",
    height_imp="5&#8242;11&#8243;",
    weight_lb="212",
    world_titles="2",
    vitals_tagline="The New F'N Show",
    support_note="Watch &middot; Read &middot; Learn",
    sp_items=[
        dict(ic="AEW", title="All Elite Wrestling", sub="Coach and producer since 2019",
             tag="Visit", href="https://www.allelitewrestling.com/"),
        dict(ic="WI", title="The Cornette pitch", sub="Wrestling Inc., October 25, 2026",
             tag="Read", href="https://www.wrestlinginc.com/2294980/wwe-jerry-lynn-jim-cornette-gangrel-brood-pitched-leading-attitude-era-faction/"),
        dict(ic="IHF", title="Indie Wrestling Hall of Fame", sub="Inaugural class, inducted by Sean Waltman",
             tag="Read", charity=True,
             href="https://www.wrestlinginc.com/news/2021/11/jerry-lynn-to-be-inducted-into-indie-hall-of-fame-by-sean-waltman"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="ECW World champion &middot; ROH World champion &middot; Rob Van Dam&rsquo;s best opponent",
    hero_tag=("Duluth, Minnesota &middot; billed from Minneapolis &middot; <em>AWA &middot; GWF &middot; "
              "WCW &middot; ECW &middot; WWF &middot; TNA &middot; ROH &middot; 1988&ndash;2013</em>"),
    now_label="NOW",
    now_bold="AEW coach and producer",
    now_tail=(" &middot; retired from the ring since March 23, 2013; on the ROH Board of Directors "
              "since June 2023; not a TNA Hall of Famer as of the 2026 class"),
    hstats=[
        dict(value="2",  x=True,  label="World Titles"),
        dict(value="2",  x=True,  label="X Division Titles"),
        dict(value="2",  x=True,  label="NWA World Tag Titles"),
        dict(value="25", x=False, label="Years, Debut to Retirement"),
    ],
    ghost_link="From Duluth to the main event of ECW's last pay-per-view",
    vlabel="Est. 1988 &middot; Duluth, Minnesota",
    mono="JL",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Jerry Lynn</b> spent most of his career making other people look great, then won two "
        "world titles anyway. He was born Jeremy Lynn in Duluth, Minnesota on June 12, 1963, "
        "trained under Eddie Sharkey, Brad Rheingans and Francisco Abarca, and debuted on March "
        "23, 1988 on the Minnesota and Michigan independents. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">25</span>'
        '<span class="pull-cap">years from his debut on March 23, 1988 to his retirement match on March 23, 2013</span></span>'
        "By late 1990 he was the last challenger for Larry Zbyszko's AWA World title. He won the "
        "GWF Light Heavyweight title in Dallas in 1991 and spent two years trading holds with The "
        "Lightning Kid, later known as Sean Waltman. He worked Japan for Michinoku Pro, wrestled "
        "Mexico as Sultan Gargola, and lost a mask as Golgotha Cross.",

        "WCW signed him in September 1995 for its cruiserweight division, sometimes under a mask as "
        "Mr. J.L. He broke his arm against Dean Malenko on December 18, 1995 and was fired in July "
        "1997 while injured. ECW picked him up two months later. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">26:57</span>'
        '<span class="pull-cap">his loss to Rob Van Dam at Hardcore Heaven, May 16, 1999, for the ECW TV title</span></span>'
        "His series with Rob Van Dam became ECW's answer to its own reputation: long, fast, clean "
        "wrestling matches in a building famous for tables and blood. He called himself &ldquo;The "
        "New F'N Show&rdquo; to needle Van Dam, and on May 14, 2000 he beat him at Hardcore Heaven "
        "with two cradle piledrivers, Van Dam's first loss in two years.",

        "Two details about the Lynn and Van Dam story are often told wrong. He never held the ECW "
        "World Television title. At Living Dangerously on March 21, 1999, their match hit the "
        "20-minute limit and the referee awarded him the belt; Lynn refused to take it that way, "
        "the match restarted, and Van Dam won. And his ECW World Heavyweight title did not come at "
        "Guilty as Charged 2001. He won it from Justin Credible at Anarchy Rulz in Saint Paul on "
        "October 1, 2000, held it 35 days, and lost it to Steve Corino. At Guilty as Charged on "
        "January 7, 2001, ECW's last pay-per-view, he lost the main event to Van Dam.",

        "After ECW folded he won the WWF Light Heavyweight title from Crash Holly in his debut match "
        "on April 29, 2001 and held it 37 days. In June 2002 he wrestled in TNA's first-ever match "
        "and in the four-way that crowned the first X Division champion, AJ Styles. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">X Division title reigns and NWA World Tag title reigns each, 2002&ndash;2003</span></span>'
        "He then won the X Division title twice and the NWA World Tag Team title twice, first with "
        "Styles and then with Amazing Red. In 2009, at 45, he beat Nigel McGuinness for the ROH "
        "World title and held it until Austin Aries won a three-way on June 13. PWI named it the "
        "Comeback of the Year.",

        "He retired where he started. On March 23, 2013, exactly 25 years after his debut, he won a "
        "four-way at the Minneapolis Convention Center that included Waltman. Since then he has "
        "worked as an agent and producer for ROH and, from 2019, a coach and producer for AEW, "
        "where Wrestling Inc. still described him that way on October 25, 2026. He joined the ROH "
        "Board of Directors in June 2023 and entered the inaugural Indie Wrestling Hall of Fame "
        "class, inducted by Waltman. Lance Storm once called him an &ldquo;Academy Award winning "
        "supporting actor&rdquo; who was never cast in the lead.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["ECW", "WWF", "TNA", "ROH", "IND"],
        promo_labels={"ECW": "ECW", "WWF": "WWF", "TNA": "TNA", "ROH": "ROH", "IND": "Indies"},
        stats=[
            ("1&times;", "ECW World title"),
            ("1&times;", "ROH World title"),
            ("1&times;", "WWF Light Heavyweight"),
            ("2&times;", "X Division titles"),
            ("2&times;", "NWA World Tag titles"),
            ("2013",     "Retirement match"),
        ],
        lead=("Twenty-six documented bouts and title changes from 1999 to 2013, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. His early indie, WCW and Japan years are in the career timeline "
              "because the sources give few dated results. Filter by promotion or match type, tap "
              "a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("Five matches his reputation rests on. No Wrestling Observer star rating was "
                    "verified for any of them in this pass, so none is printed."),
    signature=[
        dict(rating="&mdash;", event="Living Dangerously 1999", opponent="Rob Van Dam",
             stip="ECW TV title, 22:18; awarded the belt on the time limit and refused it"),
        dict(rating="&mdash;", event="Hardcore Heaven 1999", opponent="Rob Van Dam",
             stip="ECW TV title, 26:57, no time limit"),
        dict(rating="&mdash;", event="Hardcore Heaven 2000", opponent="Rob Van Dam",
             stip="Singles, 19:54; Lynn wins with two cradle piledrivers"),
        dict(rating="&mdash;", event="Anarchy Rulz 2000", opponent="Justin Credible",
             stip="ECW World Heavyweight title change in Saint Paul"),
        dict(rating="&mdash;", event="Supercard of Honor IV 2009", opponent="Nigel McGuinness",
             stip="ROH World title change in Houston"),
    ],
    signature_count_word="five",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",        "World title reigns"),
            ("2&times;", "TNA X Division"),
            ("2&times;", "NWA World Tag"),
            ("1&times;", "WWF Light Heavyweight"),
        ],
        lead=("Two world titles, in ECW and ROH, nine years apart. The rest are "
              "cruiserweight, tag and independent belts."),
        rows=[
            dict(ic="ECW", name="ECW World Heavyweight Championship", count="1",
                 sub="Won October 1, 2000 from Justin Credible at Anarchy Rulz, Saint Paul &middot; "
                     "lost to Steve Corino at November to Remember, November 5, 2000 &middot; 35 days"),
            dict(ic="ROH", name="ROH World Championship", count="1",
                 sub="Won from Nigel McGuinness at Supercard of Honor IV, Houston, April 3, 2009 "
                     "&middot; lost to Austin Aries in a three-way with Tyler Black at Manhattan "
                     "Mayhem III, June 13, 2009"),
            dict(ic="X", name="NWA-TNA X Division Championship", count="2",
                 sub="August 21, 2002, three-way ladder match, vacated through injury October 9 "
                     "&middot; November 6, 2002, lost to Sonny Siaki December 11 &middot; 49 and "
                     "35 days"),
            dict(ic="T", name="NWA World Tag Team Championship", count="2",
                 sub="With AJ Styles, July 3, 2002, tournament final over the Rainbow Express, "
                     "stripped August 14 &middot; with Amazing Red, April 16, 2003, over Christopher "
                     "Daniels and Elix Skipper, 21 days"),
            dict(ic="LH", name="WWF Light Heavyweight Championship", count="1",
                 sub="Won from Crash Holly in his debut match, Sunday Night Heat, April 29, 2001 "
                     "&middot; lost to Jeff Hardy after 37 days"),
            dict(ic="WWA", name="WWA International Cruiserweight Championship", count="1",
                 sub="May 2003, over Chris Sabin for the vacant title &middot; lost to Sabin four "
                     "days later at Reckoning, where Sabin unified it with the X Division title"),
            dict(ic="GWF", name="GWF Light Heavyweight Championship", count="1",
                 sub="June 1991, Dallas &middot; then a two-year feud with The Lightning Kid"),
            dict(ic="XC", name="World X Cup", count="1",
                 sub="2004, Team USA, with Chris Sabin, Christopher Daniels and Elix Skipper"),
            dict(ic="IN", name="Independent titles", count="4",
                 sub="ACW Heavyweight (2007&ndash;2008) &middot; ACW Tag, with Scot Summers "
                     "(2008&ndash;2010) &middot; IWC Super Indy (2008) &middot; MPX (2012, vacated)"),
            dict(ic="HOF", name="Halls of fame", count="3",
                 sub="Hardcore Hall of Fame (2010) &middot; Heavy On Wrestling (2013) &middot; "
                     "Indie Wrestling Hall of Fame, inaugural class (inducted January 2022)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Mostly a singles wrestler. These are the partners and corners that mattered.",
        cards=[
            dict(era="TNA &middot; 2002",
                 name="AJ Styles &amp; Jerry Lynn",
                 members="AJ Styles, Jerry Lynn",
                 desc="Won the tournament for the vacant NWA World Tag Team titles on July 3, 2002, "
                      "weeks after facing each other in the first X Division match. Stripped on "
                      "August 14 after a double pin with Jeff Jarrett and Ron Killings."),
            dict(era="TNA &middot; 2003",
                 name="Amazing Red &amp; Jerry Lynn",
                 members="Amazing Red, Jerry Lynn",
                 desc="Took the NWA tag titles from Triple X on April 16, 2003 and held them 21 days. "
                      "Red was named to the TNA Hall of Fame class of 2026."),
            dict(era="TNA &middot; 2004",
                 name="Team USA, World X Cup",
                 members="Jerry Lynn, Chris Sabin, Christopher Daniels, Elix Skipper",
                 desc="Won TNA's 2004 World X Cup, the international X Division team tournament."),
            dict(era="ECW &middot; 2000&ndash;2001",
                 name="Cyrus in his corner",
                 members="Jerry Lynn; managed by Cyrus (Don Callis)",
                 desc="After losing the ECW World title in November 2000 he aligned with Cyrus, who "
                      "had been in the middle of the Network run-in during his Hardcore Heaven win over RVD."),
            dict(era="Chikara &middot; 2012",
                 name="The Extreme Trio",
                 members="Jerry Lynn, Too Cold Scorpio, Tommy Dreamer",
                 desc="His farewell-year team at King of Trios on September 14, 2012."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Mostly one name. The masks came early.",
        cards=[
            dict(mono="JL", era="Minnesota &middot; 1988&ndash;1995", name="Jerry Lynn, indie worker",
                 desc="Pro Wrestling America titles, the AWA, the GWF light heavyweight title and "
                      "stops in Memphis and Smoky Mountain. Also billed as Jerry the Ram."),
            dict(mono="SG", era="CMLL &middot; 1994", name="Sultan Gargola",
                 desc="His Mexico identity, in July 1994."),
            dict(mono="GC", era="Michinoku Pro &middot; 1995", name="Golgotha Cross",
                 desc="A masked character in Japan in July 1995. He lost the mask to Gran Naniwa "
                      "less than a month later."),
            dict(mono="MJ", era="WCW &middot; 1995&ndash;1997", name="Mr. J.L.",
                 desc="The masked cruiserweight he played in WCW alongside appearances as Jerry "
                      "Lynn. Also billed as J.L."),
            dict(mono="NS", era="ECW &middot; 1999&ndash;2001", name="The New F'N Show",
                 desc="The nickname he took to mock Rob Van Dam during their series. He is also "
                      "known as the Godfather of Anarchy."),
            dict(mono="CP", era="2014&ndash;present", name="The coach",
                 desc="ROH agent and producer from 2016, AEW coach and producer from 2019, and ROH "
                      "board member from June 2023."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Duluth to Minneapolis, the long way round.",
        rows=[
            dict(year="1988", title="Debut",
                 desc="Debuts on March 23 in Minnesota and Michigan after training with Eddie "
                      "Sharkey, Brad Rheingans and Francisco Abarca."),
            dict(year="1990", title="AWA's last challenger",
                 desc="Becomes the final challenger for Larry Zbyszko's AWA World title and makes "
                      "his first trip to Japan."),
            dict(year="1991", title="GWF light heavyweight champion",
                 desc="Wins the title in Dallas in June and starts a two-year feud with The "
                      "Lightning Kid."),
            dict(year="1994", title="Mexico and Japan",
                 desc="Wrestles CMLL as Sultan Gargola in July; a year later he is Golgotha Cross "
                      "in Michinoku Pro."),
            dict(year="1995", title="WCW and Mr. J.L.",
                 desc="Joins WCW in September and breaks his arm against Dean Malenko on December "
                      "18."),
            dict(year="1997", title="Fired, then ECW",
                 desc="WCW lets him go in July while injured. He debuts in ECW on September 20 at "
                      "As Good as It Gets."),
            dict(year="1999", title="The Van Dam series",
                 desc="Refuses a time-limit title award at Living Dangerously on March 21 and loses "
                      "a 26:57 classic at Hardcore Heaven on May 16. PWI names him Most Improved."),
            dict(year="2000", title="ECW World champion",
                 desc="Beats Van Dam at Hardcore Heaven on May 14 and wins the world title from "
                      "Justin Credible at Anarchy Rulz on October 1. Loses it to Steve Corino on "
                      "November 5."),
            dict(year="2001", title="ECW's last main event, then the WWF",
                 desc="Loses to Van Dam at Guilty as Charged on January 7. Wins the WWF Light "
                      "Heavyweight title in his debut match on April 29."),
            dict(year="2002", title="TNA from day one",
                 desc="Released by the WWF in February. In June he wrestles in TNA's first match "
                      "and the first X Division match, then wins the NWA tag titles with AJ Styles "
                      "and two X Division titles."),
            dict(year="2003", title="Tag champion with Amazing Red",
                 desc="Wins the NWA tag titles on April 16 and trades the WWA cruiserweight title "
                      "with Chris Sabin in May."),
            dict(year="2004", title="Injury, then road agent",
                 desc="Wins the World X Cup with Team USA, tears a rotator cuff tendon in February "
                      "and becomes a TNA road agent late in the year."),
            dict(year="2007", title="Back in the ring, then out of TNA",
                 desc="Loses to Sabin two falls to one at Destination X on March 11 and leaves TNA "
                      "at his request in August."),
            dict(year="2009", title="ROH World champion at 45",
                 desc="Beats Nigel McGuinness at Supercard of Honor IV and loses the title to "
                      "Austin Aries on June 13. PWI Comeback of the Year."),
            dict(year="2011", title="One more RVD feud",
                 desc="Returns to TNA in 2010 and 2011 for a feud with Van Dam and turns heel in "
                      "September 2011."),
            dict(year="2013", title="Retirement",
                 desc="Loses to Van Dam one last time on January 12, then retires with a four-way "
                      "win in Minneapolis on March 23, 25 years to the day after his debut."),
            dict(year="2019", title="AEW coach",
                 desc="Joins AEW as a coach and producer, after three years as an ROH agent."),
            dict(year="2023", title="ROH board",
                 desc="Named to the ROH Board of Directors with Stokely Hathaway on June 8."),
            dict(year="2026", title="Still coaching",
                 desc="Described as an AEW coach and producer on October 25. Not part of the TNA "
                      "Hall of Fame class of 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="He was at his best across the ring from someone faster or bigger.",
        cards=[
            dict(name="Rob Van Dam", slug="rob-van-dam",
                 desc="ECW's most praised workrate series. Van Dam won at Living Dangerously and "
                      "Hardcore Heaven in 1999 and at Guilty as Charged in 2001. Lynn won at "
                      "Hardcore Heaven 2000. They met again in TNA in 2010 and 2011 and for the "
                      "last time on January 12, 2013."),
            dict(name="Justin Credible",
                 desc="Lynn's first ECW feud, from his 1997 debut to Heat Wave 1998. He took the "
                      "ECW World title from Credible on October 1, 2000 and faced him again on his "
                      "2005 comeback."),
            dict(name="AJ Styles", slug="aj-styles",
                 desc="Opponent in the first X Division match, partner for the first TNA-era NWA "
                      "tag title reign, and the man who beat him in the WWA cruiserweight "
                      "tournament final."),
            dict(name="Chris Sabin",
                 desc="Traded the WWA cruiserweight title with him in May 2003, pinned him at Final "
                      "Resolution 2007, and beat him two falls to one at Destination X 2007."),
            dict(name="Steve Corino",
                 desc="Lynn beat him in a title defense, then lost the ECW World title to him at "
                      "November to Remember 2000."),
            dict(name="Sean Waltman",
                 desc="The Lightning Kid in the GWF from 1991, his Sacrifice 2005 opponent, part of "
                      "his retirement four-way, and the man who inducted him into the Indie "
                      "Wrestling Hall of Fame."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Backstage",
        lead="The second career is behind the curtain.",
        rows=[
            dict(when="1992", title="Crossing the Bridge", kind="Film",
                 desc="Appears as an unnamed high school senior and works as a stuntman."),
            dict(when="2016&ndash;", title="ROH agent and producer", kind="Backstage",
                 desc="Back in ROH from December 2015, on commentary at Final Battle 2015, and on "
                      "staff from 2016."),
            dict(when="2019&ndash;", title="AEW coach and producer", kind="Backstage",
                 desc="Signed in 2019. Judged ROH Pure Championship matches on Dynamite in "
                      "September 2022 and at Final Battle 2022."),
            dict(when="2023&ndash;", title="ROH Board of Directors", kind="Board",
                 desc="Named on June 8, 2023, with Stokely Hathaway."),
            dict(when="2026", title="What Happened When", kind="Podcast",
                 desc="Guest on the Patreon podcast; said Jim Cornette once pitched him to lead an "
                      "Attitude Era faction (Wrestling Inc., October 25, 2026)."),
            dict(when="Revolver", title="Jerry Lynn Invitational", kind="Event",
                 desc="A Wrestling Revolver tournament named for him. Fightful's results headline "
                      "credits Rich Swann with winning it."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("26:57", "Hardcore Heaven 1999"),
            ("45",    "Age at his ROH World title"),
            ("No. 29", "PWI 500, 2003"),
        ],
        rows=[
            dict(name="Won a WWF title in his debut match",
                 sub="Beat Crash Holly for the Light Heavyweight title on Sunday Night Heat, April "
                     "29, 2001."),
            dict(name="In TNA's first-ever match",
                 sub="A six-man tag against the Flying Elvises in June 2002, and in the four-way "
                     "that crowned the first X Division champion."),
            dict(name="Ended Rob Van Dam's two-year unbeaten run",
                 sub="Hardcore Heaven, May 14, 2000, 19:54."),
            dict(name="Main event of ECW's last pay-per-view",
                 sub="Guilty as Charged, January 7, 2001, against Van Dam."),
            dict(name="World champion in two promotions",
                 sub="ECW in 2000 and ROH in 2009."),
            dict(name="Two PWI year-end awards, ten years apart",
                 sub="Most Improved Wrestler of 1999 and Comeback of the Year 2009."),
            dict(name="Retired on his 25th anniversary",
                 sub="March 23, 2013, in Minneapolis, winning a four-way."),
            dict(name="Indie Wrestling Hall of Fame, inaugural class",
                 sub="Inducted by Sean Waltman; also the Hardcore Hall of Fame (2010)."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Dave "
                  "Meltzer called him one of the most underrated workers of the last quarter "
                  "century."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Jerry_Lynn"),
        dict(k="Wikipedia", v="Hardcore Heaven 1999 results", href="https://en.wikipedia.org/wiki/Hardcore_Heaven_(1999)"),
        dict(k="Wikipedia", v="Hardcore Heaven 2000 results", href="https://en.wikipedia.org/wiki/Hardcore_Heaven_(2000)"),
        dict(k="Wikipedia", v="Living Dangerously 1999 results", href="https://en.wikipedia.org/wiki/Living_Dangerously_(1999)"),
        dict(k="Wikipedia", v="List of TNA X Division champions", href="https://en.wikipedia.org/wiki/List_of_TNA_X_Division_Champions"),
        dict(k="Wikipedia", v="List of NWA World Tag Team champions", href="https://en.wikipedia.org/wiki/List_of_NWA_World_Tag_Team_Champions"),
        dict(k="Wrestling Inc.", v="ROH World title win, April 2009",
             href="https://www.wrestlinginc.com/news/2009/04/new-roh-world-champion-crowned-jerry-lynn-517638/"),
        dict(k="Wrestling Inc.", v="AEW coach and producer, October 25, 2026",
             href="https://www.wrestlinginc.com/2294980/wwe-jerry-lynn-jim-cornette-gangrel-brood-pitched-leading-attitude-era-faction/"),
        dict(k="Wrestling Inc.", v="TNA Hall of Fame 2026 class",
             href="https://www.wrestlinginc.com/2282725/tna-bound-for-glory-2026-hall-of-fame-inductors/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/jerry-lynn.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="When did Jerry Lynn win the ECW World Heavyweight Championship?",
            a="On October 1, 2000, at Anarchy Rulz in Saint Paul, Minnesota, beating Justin "
              "Credible. He held it 35 days and lost it to Steve Corino at November to Remember on "
              "November 5, 2000. It was not at Guilty as Charged 2001; he lost that main event to "
              "Rob Van Dam.",
            q_ld="When did Jerry Lynn win the ECW World Heavyweight Championship?",
            a_ld="Jerry Lynn won the ECW World Heavyweight Championship from Justin Credible at "
                 "Anarchy Rulz in Saint Paul, Minnesota on October 1, 2000. He lost it to Steve "
                 "Corino at November to Remember on November 5, 2000, after 35 days."),
        dict(
            q="Did Jerry Lynn ever hold the ECW Television Championship?",
            a="No. At Living Dangerously on March 21, 1999, his match with champion Rob Van Dam "
              "reached the 20-minute time limit and the referee awarded Lynn the title. Lynn "
              "insisted on winning it cleanly, the match restarted, and Van Dam retained with the "
              "Five-Star Frog Splash.",
            q_ld="Did Jerry Lynn ever hold the ECW World Television Championship?",
            a_ld="No. Jerry Lynn was awarded the ECW World Television Championship by the referee "
                 "after a time-limit draw with Rob Van Dam at Living Dangerously on March 21, 1999, "
                 "but he refused it and asked to continue. Van Dam won the restarted match and "
                 "kept the title."),
        dict(
            q="Who won Rob Van Dam vs. Jerry Lynn at Hardcore Heaven?",
            a="Both men won one. Van Dam beat Lynn in 26:57 at Hardcore Heaven on May 16, 1999 in "
              "Poughkeepsie, New York. Lynn beat Van Dam in 19:54 at Hardcore Heaven on May 14, 2000 "
              "in Milwaukee, with two cradle piledrivers, handing Van Dam his first loss in two years.",
            q_ld="Who won Rob Van Dam vs. Jerry Lynn at ECW Hardcore Heaven?",
            a_ld="Rob Van Dam beat Jerry Lynn in 26:57 at ECW Hardcore Heaven on May 16, 1999. Jerry "
                 "Lynn beat Rob Van Dam in 19:54 at Hardcore Heaven on May 14, 2000, Van Dam's first "
                 "loss in two years."),
        dict(
            q="Was Jerry Lynn the first TNA X Division Champion?",
            a="No. AJ Styles was, winning a four-way double elimination over Lynn, Low Ki and "
              "Psicosis on June 19, 2002. Lynn won the title on August 21, 2002 in a three-way "
              "ladder match and again on November 6, 2002, two reigns in all.",
            q_ld="Was Jerry Lynn the first TNA X Division Champion?",
            a_ld="No. AJ Styles became the first X Division Champion on June 19, 2002 by beating "
                 "Jerry Lynn, Low Ki and Psicosis. Jerry Lynn won the X Division Championship twice, "
                 "on August 21, 2002 and November 6, 2002."),
        dict(
            q="Who did Jerry Lynn win tag titles with in TNA?",
            a="AJ Styles and Amazing Red. Lynn and Styles won the vacant NWA World Tag Team titles "
              "in a tournament final on July 3, 2002 and were stripped on August 14. Lynn and Red "
              "beat Christopher Daniels and Elix Skipper for them on April 16, 2003.",
            q_ld="Who did Jerry Lynn win the NWA World Tag Team Championship with?",
            a_ld="Jerry Lynn won the NWA World Tag Team Championship twice in TNA: with AJ Styles on "
                 "July 3, 2002 and with Amazing Red on April 16, 2003."),
        dict(
            q="When was Jerry Lynn ROH World Champion?",
            a="In 2009. He beat Nigel McGuinness at Supercard of Honor IV in Houston and lost the "
              "title to Austin Aries in a three-way with Tyler Black at Manhattan Mayhem III on June "
              "13, 2009. He was 45 when he won it.",
            q_ld="When was Jerry Lynn ROH World Champion?",
            a_ld="Jerry Lynn won the ROH World Championship from Nigel McGuinness at Supercard of "
                 "Honor IV in Houston in April 2009 and lost it to Austin Aries at Manhattan Mayhem "
                 "III on June 13, 2009."),
        dict(
            q="Was Jerry Lynn Mr. J.L. in WCW?",
            a="Yes. In WCW's cruiserweight division from September 1995 to July 1997 he wrestled as "
              "Jerry Lynn and as the masked Mr. J.L. Eric Bischoff fired him in July 1997 while he "
              "was injured.",
            q_ld="Was Jerry Lynn Mr. J.L. in WCW?",
            a_ld="Yes. Jerry Lynn wrestled in WCW from September 1995 to July 1997, both under his "
                 "own name and as the masked cruiserweight Mr. J.L."),
        dict(
            q="Did Jerry Lynn win a title in the WWF?",
            a="Yes. He beat Crash Holly for the WWF Light Heavyweight Championship in his debut "
              "match on Sunday Night Heat on April 29, 2001, held it 37 days, and lost it to Jeff "
              "Hardy.",
            q_ld="Did Jerry Lynn win a championship in the WWF?",
            a_ld="Yes. Jerry Lynn won the WWF Light Heavyweight Championship from Crash Holly in his "
                 "WWF debut match on April 29, 2001 and held it for 37 days before losing it to Jeff "
                 "Hardy."),
        dict(
            q="When did Jerry Lynn retire?",
            a="On March 23, 2013, 25 years to the day after his debut. He won a four-way over Horace "
              "the Psychopath, JB Trask and Sean Waltman at the Minneapolis Convention Center. His "
              "last match with Rob Van Dam was on January 12, 2013.",
            q_ld="When did Jerry Lynn retire from wrestling?",
            a_ld="Jerry Lynn wrestled his retirement match on March 23, 2013 at the Minneapolis "
                 "Convention Center, the 25th anniversary of his debut, winning a four-way match "
                 "that included Sean Waltman."),
        dict(
            q="Is Jerry Lynn in the TNA Hall of Fame?",
            a="No, as of November 9, 2026. The TNA Hall of Fame class for Bound for Glory 2026 was "
              "Konnan, ODB and his old tag partner Amazing Red. He is in the Hardcore Hall of Fame "
              "(2010) and the inaugural Indie Wrestling Hall of Fame class.",
            q_ld="Is Jerry Lynn in the TNA Hall of Fame?",
            a_ld="No. As of November 9, 2026, Jerry Lynn had not been inducted into the TNA Hall of "
                 "Fame; the 2026 class was Konnan, ODB and Amazing Red. He is a member of the "
                 "Hardcore Hall of Fame and the Indie Wrestling Hall of Fame."),
        dict(
            q="What is Jerry Lynn doing in 2026?",
            a="He works for AEW as a coach and producer, a job he took in 2019, and Wrestling Inc. "
              "described him that way on October 25, 2026. He has sat on the ROH Board of Directors "
              "since June 2023. He has not wrestled since 2013.",
            q_ld="What is Jerry Lynn doing in 2026?",
            a_ld="As of November 9, 2026, Jerry Lynn works for AEW as a coach and producer and sits "
                 "on the ROH Board of Directors. He retired from wrestling in March 2013."),
        dict(
            q="What was Jerry Lynn's finishing move?",
            a="The cradle piledriver. Nova suggested it to him, inspired by Dynamite Kid.",
            q_ld="What was Jerry Lynn's finishing move?",
            a_ld="Jerry Lynn's finishing move was the cradle piledriver."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Jeremy Lynn"),
        dict(label="Born", value="June 12, 1963", sub="Duluth, Minnesota &middot; age 63"),
        dict(label="Billed from", value="Minneapolis, Minnesota"),
        dict(label="Height", value="5&#8242;11&#8243;", sub="180 cm, as billed"),
        dict(label="Weight", value="212 lb", sub="96 kg &middot; as billed"),
        dict(label="Trained by", value="Eddie Sharkey &middot; Brad Rheingans &middot; Francisco Abarca"),
        dict(label="Debut", value="March 23, 1988", sub="Minnesota and Michigan independents"),
        dict(label="ECW debut", value="September 20, 1997", sub="As Good as It Gets, ECW Arena"),
        dict(label="Last match", value="March 23, 2013",
             sub="W, four-way, Minneapolis Convention Center"),
        dict(label="Finisher", value="Cradle piledriver"),
        dict(label="Also known as", value="Mr. J.L. &middot; J.L. &middot; Golgotha Cross &middot; Sultan Gargola &middot; Jerry the Ram"),
        dict(label="Nicknames", value="The New F'N Show &middot; Godfather of Anarchy"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1963-06-12",
    bornplace="Duluth, Minnesota, United States",
    nationality="United States",
    height_cm=180,
    weight_kg=96,
    ld=dict(
        alternateName=["Jeremy Lynn", "Mr. J.L.", "J.L.", "Golgotha Cross", "Sultan Gargola",
                       "Jerry the Ram", "The New F'N Show", "Godfather of Anarchy"],
        award=["ECW World Heavyweight Championship (1 reign, 2000)",
               "ROH World Championship (1 reign, 2009)",
               "WWF Light Heavyweight Championship (1 reign, 2001)",
               "NWA-TNA X Division Championship (2 reigns, 2002)",
               "NWA World Tag Team Championship (2 reigns, with AJ Styles and Amazing Red)",
               "WWA International Cruiserweight Championship (1 reign, 2003)",
               "GWF Light Heavyweight Championship (1 reign, 1991)",
               "TNA World X Cup (2004, Team USA)",
               "PWI Most Improved Wrestler of the Year (1999)",
               "PWI Comeback of the Year (2009)",
               "Hardcore Hall of Fame (2010)",
               "Indie Wrestling Hall of Fame (inaugural class)"],
        knowsAbout=["Professional wrestling", "Extreme Championship Wrestling", "Total Nonstop Action Wrestling",
                    "Ring of Honor", "Cruiserweight wrestling", "Wrestling coaching"],
        description="Jerry Lynn is an American retired professional wrestler from Duluth, Minnesota. "
                    "Known for his ECW series with Rob Van Dam, he won the ECW World Heavyweight "
                    "Championship in 2000, the WWF Light Heavyweight Championship in 2001, two "
                    "NWA-TNA X Division Championships and two NWA World Tag Team Championships in "
                    "TNA, and the ROH World Championship in 2009. He retired on March 23, 2013 and "
                    "works for AEW as a coach and producer.",
        sameAs=["https://en.wikipedia.org/wiki/Jerry_Lynn"],
    ),
)
