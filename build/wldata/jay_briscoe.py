# -*- coding: utf-8 -*-
"""Jay Briscoe - dossier data.

Compiled November 16, 2026, from data/jay-briscoe.md (every fact there carries a
URL). Jamin Pugh died in a car crash in Delaware on January 17, 2023, at 38. The
"now" fields describe legacy only: Hall of Fame classes and the tributes.

Deliberate omissions:
  * No career win-loss total. None was verified.
  * No walk-out band. His entrance theme's title and credits were not confirmed
    in an opened source.
  * No social links. The subject is deceased.
  * No AAW Tag Team Championship. The task brief named it, but the AAW title
    history lists no Briscoe reign and neither Wikipedia article lists it.
  * The House of Glory tag title loss to Mane Event, about a week after Final
    Battle 2022, is in prose only. Sportskeeda calls it his last official match
    but gives no date, so it has no record row.
  * The 2013 social-media controversy is one neutral overview paragraph and one
    FAQ, per the brief.
  * Signature ratings are Dave Meltzer's, from WrestleTalk's list of every
    Meltzer five-star rating of 2022. Only those three matches carry a rating.
"""

ROWS = [
    # ---- early indies
    dict(result="W", date="2001-07-14", promo="IND", type="tag",
         event="CZW H8 Club: Dead?", opponent="The H8 Club",
         stip="With Mark; first CZW World Tag Team title", title="CZW World Tag Team"),
    dict(result="L", date="2002-02-23", promo="ROH", landmark=True,
         event="ROH The Era of Honor Begins", opponent="Amazing Red",
         stip="Singles; on Ring of Honor's first show", title=""),
    # ---- ROH tag reigns
    dict(result="W", date="2003-11-01", promo="ROH", type="tag", landmark=True,
         event="ROH Main Event Spectacles", opponent="Tag champions",
         stip="With Mark, Elizabeth NJ; tag reign 1 of 13, held 175 days",
         title="ROH World Tag Team"),
    dict(result="L", date="2004-04-24", promo="ROH", type="tag",
         event="ROH Reborn: Stage Two", opponent="CM Punk & Colt Cabana",
         stip="The Second City Saints end reign 1", title="ROH World Tag Team"),
    dict(result="W", date="2004-05-15", promo="ROH", type="tag",
         event="ROH Round Robin Challenge III", opponent="Dan Maff & B.J. Whitmer",
         stip="With Mark; reign 2, lost the same night", title="ROH World Tag Team"),
    dict(result="L", date="2004-05-15", promo="ROH", type="tag",
         event="ROH Round Robin Challenge III", opponent="CM Punk & Colt Cabana",
         stip="Reign 2 ends in under a day", title="ROH World Tag Team"),
    dict(result="W", date="2007-01-07", promo="NOAH", type="tag",
         event="Pro Wrestling Noah", opponent="Takashi Sugiura & Yoshinobu Kanemaru",
         stip="With Mark; GHC Junior Heavyweight Tag title", title="GHC Junior Heavyweight Tag"),
    dict(result="W", date="2007-02-24", promo="ROH", type="tag",
         event="ROH Fifth Year Festival: Chicago", opponent="Christopher Daniels & Matt Sydal",
         stip="With Mark; reign 3", title="ROH World Tag Team"),
    dict(result="L", date="2007-03-03", promo="ROH", type="tag",
         event="ROH Fifth Year Festival: Liverpool", opponent="Naruki Doi & Shingo",
         stip="Reign 3 ends after 7 days", title="ROH World Tag Team"),
    dict(result="W", date="2007-03-30", promo="ROH", type="tag",
         event="ROH All Star Extravaganza III", opponent="Naruki Doi & Shingo",
         stip="With Mark, Detroit; reign 4, held 275 days", title="ROH World Tag Team"),
    dict(result="L", date="2007-12-30", promo="ROH", type="tag",
         event="ROH", opponent="Age of the Fall",
         stip="Reign 4 ends", title="ROH World Tag Team"),
    dict(result="W", date="2008-04-12", promo="ROH", type="tag",
         event="ROH Injustice", opponent="Davey Richards & Rocky Romero",
         stip="With Mark, Edison NJ; reign 5, vacated May 11 after Mark's injury",
         title="ROH World Tag Team"),
    dict(result="W", date="2009-12-19", promo="ROH", type="tag", landmark=True,
         event="ROH Final Battle 2009", opponent="The American Wolves",
         stip="With Mark, New York; a record sixth reign", title="ROH World Tag Team"),
    dict(result="L", date="2010-04-03", promo="ROH", type="tag",
         event="ROH The Big Bang!", opponent="Kings of Wrestling",
         stip="Chris Hero and Claudio Castagnoli end reign 6 after 105 days",
         title="ROH World Tag Team"),
    dict(result="W", date="2011-02-12", promo="IND", type="tag",
         event="CZW Twelve", opponent="Philly's Most Wanted",
         stip="With Mark; second CZW World Tag Team title", title="CZW World Tag Team"),
    dict(result="W", date="2011-12-23", promo="ROH", type="tag",
         event="ROH Final Battle 2011", opponent="Charlie Haas & Shelton Benjamin",
         stip="With Mark, New York; reign 7", title="ROH World Tag Team"),
    dict(result="L", date="2012-05-12", promo="ROH", type="tag",
         event="ROH Border Wars 2012", opponent="Charlie Haas & Shelton Benjamin",
         stip="Reign 7 ends after 141 days", title="ROH World Tag Team"),
    dict(result="W", date="2012-12-16", promo="ROH", type="tag",
         event="ROH Final Battle 2012: Doomsday", opponent="Three-way, with Caprice Coleman & Cedric Alexander",
         stip="With Mark, New York; reign 8", title="ROH World Tag Team"),
    dict(result="L", date="2013-03-02", promo="ROH", type="tag",
         event="ROH 11th Anniversary Show", opponent="Bobby Fish & Kyle O'Reilly",
         stip="reDRagon end reign 8 after 76 days", title="ROH World Tag Team"),
    # ---- ROH World Championship
    dict(result="W", date="2013-04-05", promo="ROH", landmark=True,
         event="ROH Supercard of Honor VII", opponent="Kevin Steen",
         stip="First ROH World Championship; stripped July 3 after an injury absence",
         title="ROH World Championship"),
    dict(result="W", date="2014-09-06", promo="ROH", landmark=True,
         event="ROH All Star Extravaganza 6", opponent="Michael Elgin",
         stip="Second ROH World Championship", title="ROH World Championship"),
    dict(result="W", date="2014-12-07", promo="ROH",
         event="ROH Final Battle 2014", opponent="Adam Cole",
         stip="Fight Without Honor; retains", title="ROH World Championship"),
    dict(result="L", date="2015-06-19", promo="ROH", landmark=True,
         event="ROH Best in the World 2015", opponent="Jay Lethal",
         stip="Loses the title after 286 days", title="ROH World Championship"),
    # ---- NJPW
    dict(result="W", date="2016-01-04", promo="NJPW", type="tag", landmark=True,
         event="NJPW Wrestle Kingdom 10", opponent="Inaugural title bout",
         stip="With Mark and Toru Yano; NJPW debut, first NEVER six-man champions",
         title="NEVER Openweight 6-Man Tag"),
    dict(result="L", date="2016-02-20", promo="NJPW", type="tag",
         event="Honor Rising: Japan 2016", opponent="The Elite",
         stip="Second six-man reign ends", title="NEVER Openweight 6-Man Tag"),
    dict(result="W", date="2016-06-19", promo="NJPW", type="tag", landmark=True,
         event="NJPW Dominion 6.19", opponent="Guerrillas of Destiny",
         stip="With Mark, Osaka-jo Hall", title="IWGP Tag Team Championship"),
    dict(result="W", date="2016-08-14", promo="NJPW", type="tag",
         event="NJPW", opponent="Hangman Page & Yujiro Takahashi",
         stip="With Mark; first defense", title="IWGP Tag Team Championship"),
    dict(result="L", date="2016-10-10", promo="NJPW", type="tag",
         event="NJPW King of Pro-Wrestling 2016", opponent="Guerrillas of Destiny",
         stip="Tama Tonga and Tanga Loa take the belts back", title="IWGP Tag Team Championship"),
    # ---- ROH 2017-2021
    dict(result="W", date="2017-03-11", promo="ROH", type="tag",
         event="ROH TV taping, Las Vegas", opponent="The Kingdom",
         stip="With Mark and Bully Ray", title="ROH World Six-Man Tag Team"),
    dict(result="L", date="2017-06-23", promo="ROH", type="tag",
         event="ROH Best in the World 2017", opponent="Dalton Castle & The Boys",
         stip="Six-man titles change hands", title="ROH World Six-Man Tag Team"),
    dict(result="W", date="2017-12-15", promo="ROH", type="tag",
         event="ROH Final Battle 2017", opponent="Bully Ray & Tommy Dreamer",
         stip="With Mark; New York Street Fight; Jay pinned Ray", title=""),
    dict(result="W", date="2018-03-09", promo="ROH", type="tag",
         event="ROH 16th Anniversary Show", opponent="Motor City Machine Guns",
         stip="With Mark, Las Vegas area; reign 9, held 219 days", title="ROH World Tag Team"),
    dict(result="L", date="2018-10-14", promo="ROH", type="tag",
         event="ROH", opponent="SoCal Uncensored",
         stip="Reign 9 ends", title="ROH World Tag Team"),
    dict(result="W", date="2018-12-14", promo="ROH", type="tag",
         event="ROH Final Battle 2018", opponent="Ladder War IX, with The Young Bucks",
         stip="With Mark, New York; reign 10", title="ROH World Tag Team"),
    dict(result="L", date="2019-03-15", promo="ROH", type="tag",
         event="ROH 17th Anniversary Show", opponent="Villain Enterprises",
         stip="Reign 10 ends after 91 days", title="ROH World Tag Team"),
    dict(result="W", date="2019-07-20", promo="ROH", type="tag",
         event="ROH Manhattan Mayhem 2019", opponent="Guerrillas of Destiny",
         stip="With Mark; New York City Street Fight; reign 11", title="ROH World Tag Team"),
    dict(result="L", date="2019-12-13", promo="ROH", type="tag",
         event="ROH Final Battle 2019", opponent="Jay Lethal & Jonathan Gresham",
         stip="The Foundation end reign 11 after 146 days", title="ROH World Tag Team"),
    dict(result="W", date="2021-12-11", promo="ROH", type="tag", landmark=True,
         event="ROH Final Battle 2021", opponent="The Kingdom",
         stip="With Mark, Baltimore; reign 12",
         title="ROH World Tag Team"),
    # ---- 2022
    dict(result="W", date="2022-03-20", promo="IND", type="tag",
         event="NWA Crockett Cup 2022", opponent="Tournament final",
         stip="With Mark; wins the Crockett Cup on night two", title=""),
    dict(result="L", date="2022-04-01", promo="ROH", type="tag", landmark=True,
         event="ROH Supercard of Honor XV", opponent="FTR",
         stip="Trilogy I; 27:25; reign 12 ends after 111 days", title="ROH World Tag Team"),
    dict(result="W", date="2022-05-07", promo="IMPACT", type="tag",
         event="Impact Under Siege 2022", opponent="Violent By Design",
         stip="With Mark", title="Impact World Tag Team"),
    dict(result="L", date="2022-06-19", promo="IMPACT", type="tag",
         event="Impact Slammiversary 2022", opponent="The Good Brothers",
         stip="Loses the titles after 43 days", title="Impact World Tag Team"),
    dict(result="L", date="2022-07-23", promo="ROH", type="tag", landmark=True,
         event="ROH Death Before Dishonor 2022", opponent="FTR",
         stip="Trilogy II; two out of three falls, 1-2, 43:26", title="ROH World Tag Team"),
    dict(result="W", date="2022-12-10", promo="ROH", type="tag", landmark=True,
         event="ROH Final Battle 2022", opponent="FTR",
         stip="Trilogy III; Double Dog Collar match, 22:20; a record 13th reign; his last ROH match",
         title="ROH World Tag Team"),
]

DATA = dict(
    slug="jay-briscoe",
    name="Jay Briscoe",
    realname="Jamin Dale Pugh",
    epithet="The Briscoes",
    hook="Record, Titles & the Tag Team Record",
    art="jay-briscoe",

    meta_desc=("Jay Briscoe (Jamin Pugh, 1984-2023): a record 13 ROH World Tag Team "
               "Championship reigns with his brother Mark, two ROH World titles, IWGP Tag "
               "champion, the 2022 FTR trilogy, Final Battle 2022, and the tributes after his "
               "death. Full sourced record."),
    og_desc=("Thirteen ROH tag title reigns, two ROH World titles, IWGP and Impact tag gold, "
             "and three five-star matches with FTR in 2022. Jay Briscoe's career, sourced."),
    tw_desc="Jay Briscoe: on Ring of Honor's first show in 2002 and its tag champion a record 13 times.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2000",
    height_imp="6&#8242;1&#8243;",
    weight_lb="231",
    vitals_tagline="Sandy Fork, Delaware",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="ROH", title="Ring of Honor", sub="Watch the Briscoes on Honor Club",
             tag="Watch", href="https://www.rohwrestling.com/"),
        dict(ic="WP", title="Jay Briscoe", sub="Wikipedia biography",
             tag="Read", href="https://en.wikipedia.org/wiki/Jay_Briscoe"),
        dict(ic="BB", title="The Briscoes", sub="Team history",
             tag="Read", charity=True, href="https://en.wikipedia.org/wiki/Briscoe_Brothers"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="13&times; ROH World Tag Team Champion &middot; 2&times; ROH World Champion &middot; ROH Hall of Fame 2022",
    hero_tag="Salisbury, Maryland &middot; billed from Sandy Fork, Delaware &middot; <em>ROH &middot; "
             "NJPW &middot; Noah &middot; Impact &middot; CZW &middot; 2000&ndash;2022</em>",
    now_label="LEGACY",
    now_bold="Died January 17, 2023, at 38",
    now_tail=(" &middot; killed in a car crash in Laurel, Delaware; ROH Hall of Fame Class of 2022 "
              "and Indie Wrestling Hall of Fame Class of 2024, both with his brother Mark"),
    hstats=[
        dict(value="13",   x=True,  label="ROH Tag Title Reigns"),
        dict(value="2",    x=True,  label="ROH World Titles"),
        dict(value="1486", x=False, label="Days as ROH Tag Champs"),
        dict(value="3",    x=False, label="Five-Star Matches vs FTR"),
    ],
    ghost_link="From Ring of Honor's first show to its most decorated tag team",
    vlabel="Est. 2000 &middot; Sandy Fork, Delaware",
    mono="JB",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Jay Briscoe</b> and his younger brother Mark won the ROH World Tag Team Championship "
        "13 times, more than any other team in the title's history. The first reign began on "
        "November 1, 2003. The last began on December 10, 2022, at Final Battle in Arlington, "
        "Texas, when they beat FTR in a Double Dog Collar match. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">13&times;</span>'
        '<span class="pull-cap">ROH World Tag Team Championship reigns, 2003&ndash;2022, the record for the title</span></span>'
        "Across those 13 reigns the Briscoes held the belts for 1,486 days. Jay also held the "
        "ROH World Championship twice. He beat Kevin Steen for it at Supercard of Honor VII on "
        "April 5, 2013, and beat Michael Elgin for it again on September 6, 2014.",

        "He was born Jamin Dale Pugh in Salisbury, Maryland, on January 25, 1984. Ring of Honor "
        "billed him from Sandy Fork, Delaware. He wrestled his first match on May 20, 2000, at "
        "16, beside Mark. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2002</span>'
        '<span class="pull-cap">Ring of Honor&rsquo;s first show, February 23: Jay lost to Amazing Red</span></span>'
        "They won CZW tag gold in 2001. On February 23, 2002, Jay wrestled on Ring of Honor's "
        "first show, The Era of Honor Begins, and lost to Amazing Red. The Briscoes were the Wrestling Observer Tag "
        "Team of the Year in 2007, the year they also held Pro Wrestling Noah's GHC Junior "
        "Heavyweight Tag Team title.",

        "In New Japan they were the first NEVER Openweight 6-Man Tag Team Champions, with Toru "
        "Yano, at Wrestle Kingdom 10 on January 4, 2016. On June 19, 2016 they took the IWGP Tag "
        "Team Championship from Guerrillas of Destiny in Osaka-jo Hall. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5.5</span>'
        '<span class="pull-cap">Dave Meltzer&rsquo;s rating for the Final Battle 2022 Dog Collar match with FTR</span></span>'
        "In 2022 they won the NWA Crockett Cup and the Impact World Tag Team title. That year "
        "also gave them the trilogy with FTR. FTR took the ROH belts at Supercard of Honor XV "
        "on April 1 and kept them in a 43-minute two out of three falls match at Death Before "
        "Dishonor on July 23. The Briscoes won them back at Final Battle on December 10. Dave "
        "Meltzer rated the first two matches five stars and the third 5.5. The series was the "
        "Observer's Feud of the Year.",

        "Final Battle 2022 was his last ROH match. About a week later the Briscoes lost the "
        "House of Glory tag title to Mane Event, a match Sportskeeda calls his last. On the "
        "evening of January 17, 2023, Jay Briscoe died in a head-on collision on Laurel Road "
        "in Sussex County, Delaware. Delaware State Police said an oncoming truck crossed the "
        "center line into his lane. He was 38. Two of his daughters were with him and were "
        "hospitalized. Ring of Honor and Tony Khan announced his death that night. NJPW and "
        "Noah held a ten-bell salute at Wrestle Kingdom 17 Night Two, and WWE paid tribute on "
        "SmackDown. On January 25, 2023, what would have been his 39th birthday, Mark made his "
        "AEW debut in the main event of Dynamite and beat Jay Lethal with the Jay Driller. "
        "The locker room came out to applaud, and Mark held up both tag belts.",

        "His public record also includes social-media posts. In May 2013 he tweeted against "
        "Delaware's same-sex marriage bill, which drew wide criticism. He apologized on ROH's "
        "website and at a house show, and ROH said he would donate his pay from two shows. In "
        "early 2022 he apologized again on the Battlegrounds podcast. Fightful reported that "
        "the 2013 tweets had kept the Briscoes off AEW television. Wikipedia, citing Dave "
        "Meltzer, says he had changed his views by the time of his death.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["ROH", "NJPW", "NOAH", "IMPACT", "IND"],
        promo_labels={"ROH": "Ring of Honor", "NJPW": "New Japan", "NOAH": "Noah",
                      "IMPACT": "Impact", "IND": "CZW, NWA &amp; indies"},
        stats=[
            ("13&times;", "ROH tag reigns"),
            ("1,486",     "Days as tag champs"),
            ("2&times;",  "ROH World titles"),
            ("1&times;",  "IWGP Tag title"),
            ("3",         "FTR trilogy bouts"),
            ("2022",      "Last ROH match"),
        ],
        lead=("Every ROH World Tag Team title change the Briscoes were part of, both ROH World "
              "title wins, the NJPW and Impact title changes, and the FTR trilogy, from 2001 to "
              "2022. This is a highlight set, not a career count. No win&ndash;loss total is "
              "published because none was verified. Two title losses (2007 and 2018) took place "
              "on shows whose names the title history does not record. Filter by promotion or "
              "match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature=[
        dict(rating="5.5", event="ROH Final Battle 2022, Arlington", opponent="FTR",
             stip="Double Dog Collar match. A record 13th tag title reign"),
        dict(rating="5.0", event="ROH Death Before Dishonor 2022, Lowell", opponent="FTR",
             stip="Two out of three falls, 43:26. Jay kicked out of the Big Rig"),
        dict(rating="5.0", event="ROH Supercard of Honor XV 2022, Garland", opponent="FTR",
             stip="The first meeting. FTR take the belts after 27:25"),
        dict(rating="&mdash;", event="ROH Supercard of Honor VII 2013", opponent="Kevin Steen",
             stip="His first ROH World Championship"),
        dict(rating="&mdash;", event="ROH Final Battle 2014", opponent="Adam Cole",
             stip="Fight Without Honor, ROH World title retained"),
        dict(rating="&mdash;", event="NJPW Dominion 2016, Osaka", opponent="Guerrillas of Destiny",
             stip="IWGP Tag Team Championship won in Osaka-jo Hall"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("13&times;", "ROH World Tag Team"),
            ("2&times;",  "ROH World"),
            ("1&times;",  "IWGP Tag Team"),
            ("2022",      "ROH Hall of Fame"),
        ],
        lead=("Every tag title here was won with his brother Mark. Dates come from the published "
              "title histories. Day counts for the ROH World title are computed from the dates."),
        rows=[
            dict(ic="T", name="ROH World Tag Team Championship", count="13",
                 sub="With Mark, the record for the title &middot; 1,486 combined days &middot; "
                     "Nov 1, 2003 (175 days) &middot; May 15, 2004 (under a day) &middot; Feb 24, 2007 "
                     "(7) &middot; Mar 30, 2007 (275) &middot; Apr 12, 2008 (29, vacated) &middot; "
                     "Dec 19, 2009 (105) &middot; Dec 23, 2011 (141) &middot; Dec 16, 2012 (76) "
                     "&middot; Mar 9, 2018 (219) &middot; Dec 14, 2018 (91) &middot; Jul 20, 2019 "
                     "(146) &middot; Dec 11, 2021 (111) &middot; Dec 10, 2022 (111, vacated March 31, "
                     "2023 after his death)"),
            dict(ic="W", name="ROH World Championship", count="2",
                 sub="April 5, 2013, Supercard of Honor VII, from Kevin Steen; stripped July 3, 2013 "
                     "(89 days) &middot; September 6, 2014, All Star Extravaganza 6, from Michael "
                     "Elgin; lost to Jay Lethal June 19, 2015 (286 days)"),
            dict(ic="6", name="ROH World Six-Man Tag Team Championship", count="1",
                 sub="With Mark and Bully Ray &middot; March 11, 2017, from The Kingdom; lost June 23, "
                     "2017 to Dalton Castle and The Boys"),
            dict(ic="IW", name="IWGP Tag Team Championship", count="1",
                 sub="June 19, 2016, Dominion 6.19, from Guerrillas of Destiny; lost October 10, 2016 "
                     "back to Tama Tonga and Tanga Loa"),
            dict(ic="NV", name="NEVER Openweight 6-Man Tag Team Championship", count="2",
                 sub="With Mark and Toru Yano, the inaugural champions &middot; January 4, 2016, "
                     "Wrestle Kingdom 10 &middot; regained February 14, 2016; lost February 20, 2016 "
                     "to The Elite"),
            dict(ic="IM", name="Impact World Tag Team Championship", count="1",
                 sub="May 7, 2022, Under Siege, from Violent By Design; lost to The Good Brothers at "
                     "Slammiversary after 43 days"),
            dict(ic="GH", name="GHC Junior Heavyweight Tag Team Championship", count="1",
                 sub="Pro Wrestling Noah &middot; January 7, 2007, from Takashi Sugiura and Yoshinobu "
                     "Kanemaru; lost about two weeks later"),
            dict(ic="CZ", name="CZW World Tag Team Championship", count="2",
                 sub="July 14, 2001, from the H8 Club; lost July 28, 2001 to Johnny Kashmere and Justice "
                     "Pain &middot; February 12, 2011, from Philly's Most Wanted; lost back to them May 14, 2011"),
            dict(ic="CC", name="NWA Crockett Cup", count="1",
                 sub="2022, won on night two, March 20"),
            dict(ic="+", name="Other tag titles", count="&mdash;",
                 sub="GCW (3 reigns), JAPW (with Insane Dragon, 2002), FIP, HOG, NWA Wildside, PWU, "
                     "2CW, UXW"),
            dict(ic="HOF", name="Halls of Fame", count="2",
                 sub="ROH Hall of Fame, Class of 2022 &middot; Indie Wrestling Hall of Fame, Class of "
                     "2024 &middot; both with Mark"),
            dict(ic="WO", name="Wrestling Observer awards", count="2",
                 sub="Tag Team of the Year 2007 &middot; Feud of the Year 2022, vs FTR"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He was half of a tag team for his whole career.",
        cards=[
            dict(era="2000&ndash;2023",
                 name="The Briscoes",
                 members="Jay Briscoe, Mark Briscoe",
                 desc="Brothers from Delaware who started together in 2000. Thirteen ROH World Tag "
                      "Team title reigns, IWGP and Impact tag gold, and the 2007 Observer Tag Team of "
                      "the Year. Their finisher was the Doomsday Device."),
            dict(era="NJPW &middot; 2016",
                 name="The Briscoes &amp; Toru Yano",
                 members="Jay Briscoe, Mark Briscoe, Toru Yano",
                 desc="The first NEVER Openweight 6-Man Tag Team Champions, crowned at Wrestle "
                      "Kingdom 10. They held the belts twice in February 2016 before losing to The "
                      "Elite."),
            dict(era="ROH &middot; 2017",
                 name="The Briscoes &amp; Bully Ray",
                 members="Jay Briscoe, Mark Briscoe, Bully Ray",
                 desc="ROH World Six-Man Tag Team Champions from March 11 to June 23, 2017. Jay "
                      "turned on Ray that September, and the Briscoes beat Ray and Tommy Dreamer in a "
                      "street fight at Final Battle 2017."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for almost all of it.",
        cards=[
            dict(mono="JB", era="2000&ndash;2022", name="Jay Briscoe",
                 desc="The ring name he used from his debut at 16 to his last match. Mark wrestled as "
                      "Mark Briscoe, and their father was billed as Papa Briscoe."),
            dict(mono="KM", era="Early career", name="Kenny Murdoch",
                 desc="An alternate ring name listed in his Wikipedia biography. No dated use was "
                      "confirmed."),
            dict(mono="W", era="ROH &middot; 2013&ndash;2015", name="ROH World Champion",
                 desc="The singles run: Kevin Steen in 2013, Michael Elgin in 2014, and a Fight "
                      "Without Honor with Adam Cole before Jay Lethal ended the second reign."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Delaware farm kid to the most decorated tag team in Ring of Honor.",
        rows=[
            dict(year="2000", title="Debut at 16",
                 desc="Wrestles his first match on May 20, 2000, with Mark, in ECWA and MCW."),
            dict(year="2001", title="CZW tag champions",
                 desc="CZW debut January 20; first CZW World Tag Team title July 14. JAPW debut "
                      "March 24."),
            dict(year="2002", title="Ring of Honor's first show",
                 desc="Loses to Amazing Red at The Era of Honor Begins on February 23."),
            dict(year="2003", title="First ROH tag title",
                 desc="The Briscoes win it on November 1 and hold it 175 days."),
            dict(year="2007", title="Tag Team of the Year",
                 desc="GHC Junior tag title in Noah in January, ROH reigns three and four, and the "
                      "Wrestling Observer award."),
            dict(year="2009", title="A record sixth reign",
                 desc="Beat The American Wolves at Final Battle on December 19."),
            dict(year="2011", title="Final Battle again",
                 desc="Reign seven, from Charlie Haas and Shelton Benjamin, on December 23."),
            dict(year="2013", title="ROH World Champion",
                 desc="Beats Kevin Steen on April 5 at Supercard of Honor VII. Stripped on July 3 "
                      "after an injury absence. Tweets against same-sex marriage in May draw "
                      "criticism and an apology."),
            dict(year="2014", title="Second world title",
                 desc="Beats Michael Elgin on September 6 and keeps the belt against Adam Cole in "
                      "December."),
            dict(year="2015", title="Lethal takes it",
                 desc="Loses the ROH World Championship to Jay Lethal on June 19 after 286 days."),
            dict(year="2016", title="New Japan gold",
                 desc="NJPW debut at Wrestle Kingdom 10 as an inaugural NEVER six-man champion. IWGP "
                      "Tag Team Champions from June 19 to October 10."),
            dict(year="2017", title="Six-man champions with Bully Ray",
                 desc="Win the six-man title on March 11, lose it June 23, then beat Ray and Tommy "
                      "Dreamer at Final Battle on December 15."),
            dict(year="2018", title="Reigns nine and ten",
                 desc="Beat the Motor City Machine Guns on March 9 and win Ladder War IX at Final "
                      "Battle on December 14."),
            dict(year="2019", title="Reign eleven",
                 desc="Beat Guerrillas of Destiny in a street fight on July 20; lose to The "
                      "Foundation at Final Battle on December 13."),
            dict(year="2021", title="Reign twelve",
                 desc="Beat The Kingdom at Final Battle in Baltimore on December 11. Tony Khan buys "
                      "ROH during the reign."),
            dict(year="2022", title="The FTR trilogy",
                 desc="Crockett Cup on March 20. Lose the ROH belts to FTR April 1. Impact tag "
                      "champions May 7. Lose the falls rematch July 23. Win the Dog Collar match and a "
                      "13th reign at Final Battle on December 10. Enter the ROH Hall of Fame."),
            dict(year="2023", title="Death and tributes",
                 desc="Dies in a car crash in Laurel, Delaware, on January 17. Mark beats Jay Lethal "
                      "on Dynamite on January 25 in his honor. ROH vacates the tag titles March 31."),
            dict(year="2024", title="Indie Wrestling Hall of Fame",
                 desc="Inducted with Mark."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams that took the belts, and the one that gave them back.",
        cards=[
            dict(name="FTR",
                 desc="Three ROH tag title matches in 2022: a loss at Supercard of Honor XV on "
                      "April 1, a 43-minute falls loss at Death Before Dishonor on July 23, and the "
                      "Double Dog Collar win at Final Battle on December 10. Meltzer gave them 5, 5 "
                      "and 5.5 stars. FTR later put tributes to Jay on their AEW tag belts."),
            dict(name="Charlie Haas & Shelton Benjamin",
                 desc="The Briscoes took the ROH tag titles from them at Final Battle 2011 and "
                      "lost them back at Border Wars on May 12, 2012."),
            dict(name="Kings of Wrestling",
                 desc="Chris Hero and Claudio Castagnoli ended the record sixth reign at The Big "
                      "Bang! on April 3, 2010 and went on to hold the belts 363 days."),
            dict(name="Jay Lethal",
                 desc="Took Jay's ROH World Championship on June 19, 2015, and with Jonathan "
                      "Gresham ended reign eleven at Final Battle 2019. Mark beat him in the AEW "
                      "tribute match on January 25, 2023."),
            dict(name="CM Punk & Colt Cabana",
                 desc="The Second City Saints ended the Briscoes' first two ROH tag reigns in "
                      "2004, the second on the same night it began."),
            dict(name="Guerrillas of Destiny",
                 desc="Lost the IWGP Tag Team titles to the Briscoes in 2016 and took them back "
                      "in October. The Briscoes beat them again in a New York street fight for "
                      "ROH reign eleven in 2019."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Tributes &amp; Legacy",
        lead="What the business did in the weeks after January 17, 2023.",
        rows=[
            dict(when="Jan 18, 2023", title="Jay Briscoe Tribute and Celebration of Life", kind="ROH",
                 desc="A tribute show on ROH's Honor Club."),
            dict(when="Jan 20, 2023", title="SmackDown tribute", kind="WWE",
                 desc="Michael Cole paid tribute on SmackDown. Triple H posted one on Twitter."),
            dict(when="Jan 21, 2023", title="Ten-bell salute", kind="NJPW &amp; Noah",
                 desc="At Wrestle Kingdom 17 Night Two."),
            dict(when="Jan 25, 2023", title="AEW Dynamite", kind="AEW",
                 desc="A career video, then Mark's AEW debut win over Jay Lethal in the main event, "
                      "on what would have been Jay's 39th birthday."),
            dict(when="Jan 29, 2023", title="Funeral", kind="Family",
                 desc="At Laurel High School, with eulogies from his parents, Mark, and Caprice "
                      "Coleman."),
            dict(when="Apr 2023", title="FTR's nameplates", kind="AEW",
                 desc="FTR added tributes to Jay to the AEW Tag Team Championship nameplates after "
                      "winning the belts."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("13",    "ROH tag reigns, a record"),
            ("1,486", "Combined days"),
            ("3",     "Meltzer 5-star+ in 2022"),
        ],
        rows=[
            dict(name="Most ROH World Tag Team Championship reigns",
                 sub="Thirteen with Mark, 2003 to 2022. No other team has more."),
            dict(name="Most combined days as ROH World Tag Team Champions",
                 sub="1,486 days in the team ranking. The same list's individual ranking gives "
                     "1,485 each."),
            dict(name="On Ring of Honor's first show",
                 sub="Lost to Amazing Red at The Era of Honor Begins, February 23, 2002."),
            dict(name="Two-time ROH World Champion",
                 sub="2013 and 2014&ndash;2015."),
            dict(name="Inaugural NEVER Openweight 6-Man Tag Team Champion",
                 sub="With Mark and Toru Yano, Wrestle Kingdom 10, January 4, 2016."),
            dict(name="Three matches rated five stars or more in one year",
                 sub="All three against FTR in 2022: 5, 5 and 5.5 from Dave Meltzer."),
            dict(name="Observer Tag Team of the Year and Feud of the Year",
                 sub="Tag Team of the Year 2007; Feud of the Year 2022, against FTR."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Day counts "
                  "for single ROH World title reigns are computed from the title dates."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Jay Briscoe biography", href="https://en.wikipedia.org/wiki/Jay_Briscoe"),
        dict(k="Wikipedia", v="The Briscoes", href="https://en.wikipedia.org/wiki/Briscoe_Brothers"),
        dict(k="Wikipedia", v="ROH World Tag Team Champions", href="https://en.wikipedia.org/wiki/List_of_ROH_World_Tag_Team_Champions"),
        dict(k="FOX 29", v="Delaware State Police account of the crash",
             href="https://www.fox29.com/news/sussex-county-pro-wrestling-star-jay-briscoe-dies-at-38-ring-of-honor-wrestling-says"),
        dict(k="F4W", v="The AEW Dynamite tribute match",
             href="https://www.f4wonline.com/news/aew/mark-briscoe-defeats-jay-lethal-in-jay-briscoe-tribute-match-on-aew-dynamite"),
        dict(k="WrestleTalk", v="Every Meltzer five-star rating of 2022",
             href="https://wrestletalk.com/stats/every-dave-meltzer-5-star-rating-of-2022/"),
        dict(k="Brad Garoon", v="The FTR trilogy, match by match",
             href="https://bradgaroon.com/2022/12/11/ftr-vs-briscoes/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/jay-briscoe.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times did the Briscoes win the ROH World Tag Team Championship?",
            a="Thirteen, the record for the title. The first reign began November 1, 2003 and the "
              "last at Final Battle on December 10, 2022. They held the belts for 1,486 days in all.",
            q_ld="How many times did the Briscoes win the ROH World Tag Team Championship?",
            a_ld="Jay and Mark Briscoe won the ROH World Tag Team Championship 13 times, the most in "
                 "the title's history, from November 1, 2003 to December 10, 2022, for 1,486 "
                 "combined days."),
        dict(
            q="How did Jay Briscoe die?",
            a="In a car crash on January 17, 2023, on Laurel Road in Sussex County, Delaware. "
              "Delaware State Police said an oncoming truck crossed the center line and hit his "
              "truck head-on. He was 38.",
            q_ld="How did Jay Briscoe die?",
            a_ld="Jay Briscoe died on January 17, 2023, at age 38, in a head-on car crash on Laurel "
                 "Road in Sussex County, Delaware. Delaware State Police said the other vehicle "
                 "crossed the center line into his lane."),
        dict(
            q="What was Jay Briscoe's last match?",
            a="His last ROH match was the Double Dog Collar win over FTR at Final Battle on "
              "December 10, 2022, which began a 13th tag title reign. About a week later the "
              "Briscoes lost the House of Glory tag title to Mane Event, which Sportskeeda calls "
              "his last official match.",
            q_ld="What was Jay Briscoe's last match?",
            a_ld="Jay Briscoe's last Ring of Honor match was a Double Dog Collar match win over FTR "
                 "at Final Battle on December 10, 2022. About a week later he and Mark lost the "
                 "House of Glory Tag Team Championship to Mane Event, reported as his final match."),
        dict(
            q="What happened in the FTR vs. Briscoes trilogy?",
            a="FTR won the ROH tag titles from the Briscoes at Supercard of Honor XV on April 1, "
              "2022 and kept them in a two out of three falls match at Death Before Dishonor on July "
              "23. The Briscoes won them back in a Double Dog Collar match at Final Battle on "
              "December 10. Dave Meltzer rated the matches 5, 5 and 5.5 stars.",
            q_ld="What happened in the FTR vs. Briscoes trilogy?",
            a_ld="In 2022 FTR beat the Briscoes for the ROH World Tag Team Championship on April 1 "
                 "and again in a two out of three falls match on July 23. The Briscoes regained the "
                 "titles in a Double Dog Collar match at Final Battle on December 10. Dave Meltzer "
                 "rated them 5, 5 and 5.5 stars."),
        dict(
            q="How did AEW pay tribute to Jay Briscoe?",
            a="On the January 25, 2023 Dynamite, what would have been his 39th birthday, AEW aired "
              "a career video. Mark Briscoe made his AEW debut in the main event and beat Jay Lethal "
              "with the Jay Driller. The locker room came out to applaud.",
            q_ld="How did AEW pay tribute to Jay Briscoe?",
            a_ld="On AEW Dynamite on January 25, 2023, AEW aired a tribute video, and Mark Briscoe "
                 "beat Jay Lethal in the main event with the Jay Driller in his brother's honor while "
                 "the AEW locker room applauded."),
        dict(
            q="Was Jay Briscoe a world champion?",
            a="Yes, the ROH World Champion twice. He beat Kevin Steen on April 5, 2013 and was "
              "stripped July 3, 2013. He beat Michael Elgin on September 6, 2014 and lost to Jay "
              "Lethal on June 19, 2015.",
            q_ld="Was Jay Briscoe a world champion?",
            a_ld="Yes. Jay Briscoe was a two-time ROH World Champion, beating Kevin Steen in April "
                 "2013 and Michael Elgin in September 2014. Jay Lethal ended his second reign on "
                 "June 19, 2015."),
        dict(
            q="Did the Briscoes win titles in New Japan?",
            a="Yes. With Toru Yano they were the first NEVER Openweight 6-Man Tag Team Champions, "
              "crowned at Wrestle Kingdom 10 on January 4, 2016, and held that title twice. They "
              "won the IWGP Tag Team Championship from Guerrillas of Destiny on June 19, 2016 and "
              "held it until October 10.",
            q_ld="Did the Briscoes win titles in NJPW?",
            a_ld="Yes. The Briscoes and Toru Yano were the inaugural NEVER Openweight 6-Man Tag Team "
                 "Champions in January 2016, and the Briscoes held the IWGP Tag Team Championship "
                 "from June 19 to October 10, 2016."),
        dict(
            q="Why was Jay Briscoe controversial?",
            a="In May 2013 he posted tweets against Delaware's same-sex marriage bill. He "
              "apologized on ROH's website and at a show, and ROH said he would donate his pay from "
              "two shows. He apologized again in early 2022. Fightful reported the tweets kept the "
              "Briscoes off AEW television.",
            q_ld="Why was Jay Briscoe controversial?",
            a_ld="Jay Briscoe posted tweets opposing Delaware's same-sex marriage bill in May 2013. "
                 "He apologized publicly that month and again in 2022, and the tweets were reported "
                 "to have kept the Briscoes off AEW television."),
        dict(
            q="Was Jay Briscoe on Ring of Honor's first show?",
            a="Yes. He lost to Amazing Red at The Era of Honor Begins on February 23, 2002.",
            q_ld="Was Jay Briscoe on Ring of Honor's first show?",
            a_ld="Yes. Jay Briscoe wrestled Amazing Red on Ring of Honor's first event, The Era of "
                 "Honor Begins, on February 23, 2002, and lost."),
        dict(
            q="Is Jay Briscoe in a Hall of Fame?",
            a="Yes, two, both with Mark: the ROH Hall of Fame (Class of 2022) and the Indie "
              "Wrestling Hall of Fame (Class of 2024).",
            q_ld="Is Jay Briscoe in a Hall of Fame?",
            a_ld="Jay Briscoe was inducted into the ROH Hall of Fame in 2022 and the Indie Wrestling "
                 "Hall of Fame in 2024, both alongside his brother Mark Briscoe."),
    ],

    # ---------------------------------------------------------------- tale of the tape
    tape=[
        dict(label="Real name", value="Jamin Dale Pugh"),
        dict(label="Born", value="January 25, 1984", sub="Salisbury, Maryland"),
        dict(label="Died", value="January 17, 2023",
             sub="Laurel, Delaware &middot; age 38 &middot; car crash"),
        dict(label="Billed from", value="Sandy Fork, Delaware"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed"),
        dict(label="Weight", value="231 lb", sub="105 kg, as billed"),
        dict(label="Trained by", value="Eddie Valentine &middot; Glen Osbourne &middot; Jim Kettner"),
        dict(label="Debut", value="May 20, 2000", sub="at 16, with his brother Mark"),
        dict(label="ROH debut", value="February 23, 2002", sub="The Era of Honor Begins, L to Amazing Red"),
        dict(label="Last ROH match", value="December 10, 2022",
             sub="W with Mark over FTR, Double Dog Collar, Final Battle"),
        dict(label="Finisher", value="Jay Driller", sub="with Mark: the Doomsday Device"),
        dict(label="Tag partner", value="Mark Briscoe", sub="his younger brother"),
        dict(label="Hall of Fame", value="ROH, Class of 2022", sub="Indie Wrestling HOF 2024, with Mark"),
        dict(label="Also known as", value="Kenny Murdoch"),
    ],

    born_iso="1984-01-25",
    bornplace="Salisbury, Maryland, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=105,

    ld=dict(
        alternateName=["Jamin Pugh", "Jamin Dale Pugh", "Kenny Murdoch"],
        award=["ROH World Tag Team Championship (13 reigns, with Mark Briscoe, 2003-2022)",
               "ROH World Championship (2 reigns, 2013 and 2014-2015)",
               "ROH World Six-Man Tag Team Championship (1 reign, with Mark Briscoe and Bully Ray, 2017)",
               "IWGP Tag Team Championship (1 reign, with Mark Briscoe, 2016)",
               "NEVER Openweight 6-Man Tag Team Championship (2 reigns, with Mark Briscoe and Toru Yano, 2016)",
               "Impact World Tag Team Championship (1 reign, with Mark Briscoe, 2022)",
               "GHC Junior Heavyweight Tag Team Championship (1 reign, with Mark Briscoe, 2007)",
               "NWA Crockett Cup (2022, with Mark Briscoe)",
               "Wrestling Observer Newsletter Tag Team of the Year (2007)",
               "Wrestling Observer Newsletter Feud of the Year (2022, vs FTR)",
               "ROH Hall of Fame (Class of 2022)",
               "Indie Wrestling Hall of Fame (Class of 2024)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "Ring of Honor",
                    "New Japan Pro-Wrestling"],
        description="Jay Briscoe (Jamin Pugh, 1984-2023) was an American professional wrestler "
                    "who, with his brother Mark Briscoe, won the ROH World Tag Team Championship "
                    "a record 13 times. He was a two-time ROH World Champion, an IWGP Tag Team "
                    "Champion, and an Impact World Tag Team Champion. His 2022 trilogy with FTR "
                    "was the Wrestling Observer Feud of the Year. He died in a car crash in "
                    "Delaware on January 17, 2023.",
        sameAs=["https://en.wikipedia.org/wiki/Jay_Briscoe"],
    ),
)
