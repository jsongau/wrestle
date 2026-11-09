# -*- coding: utf-8 -*-
"""William Regal - dossier data.

Compiled November 9, 2026, from data/william-regal.md (every fact there carries a
URL). New page: no old Wrestle Lore page existed to harvest. He retired from the
ring after a December 25, 2013 NXT loss to Antonio Cesaro and has worked as a
general manager, coach, scout and on-screen authority since. The "now" fields
describe what 2026 reporting supports: back in WWE since January 2023, on NXT
television with Fit Finlay and his son's stable Birthright from March 10, 2026,
latest dated appearance found September 8, 2026. No 2026 job title is printed
because no 2026 report states one.

Deliberate omissions:
  * No career win-loss total. Cagematch is JavaScript-gated and none was verified.
  * No Signature section. No star rating for any Regal match was opened in a source.
  * No walk-out band. WWE.com links an album titled "WWE: Regality" but does not say
    it is his entrance theme, and no credit was confirmed.
  * No Hardcore title rows. His five 2002 reigns were all at untelevised house shows
    and the dates were not individually verified.
  * British circuit bouts (1983-1992) are in prose and the timeline only; none had a
    verified date and result together.
  * Survivor Series 1998 (double countout with X-Pac) is in prose; the date was not
    confirmed in an opened source this pass.
  * The 1997 car crash passengers are not named (standing site rule on one of them).
  * Regal holds no WWE Hall of Fame induction as of November 9, 2026, so no HOF row.
"""

ROWS = [
    # ---- WCW
    dict(result="W", date="1993-09-19", promo="WCW", landmark=True,
         event="Fall Brawl 1993", opponent="Ricky Steamboat",
         stip="Title change, first reign, with Sir William's help; 225 days",
         title="WCW World Television Championship"),
    dict(result="L", date="1994-05-02", promo="WCW",
         event="Saturday Night (aired May 28)", opponent="Larry Zbyszko",
         stip="Title change", title="WCW World Television Championship"),
    dict(result="W", date="1994-06-23", promo="WCW",
         event="Clash of the Champions XXVII", opponent="Larry Zbyszko",
         stip="Title change, second reign; 87 days", title="WCW World Television Championship"),
    dict(result="L", date="1994-09-18", promo="WCW",
         event="Fall Brawl 1994", opponent="Johnny B. Badd",
         stip="Title change", title="WCW World Television Championship"),
    dict(result="W", date="1996-08-20", promo="WCW", landmark=True,
         event="Saturday Night (aired August 31)", opponent="Lex Luger",
         stip="Title change, third reign; 181 days", title="WCW World Television Championship"),
    dict(result="L", date="1997-02-17", promo="WCW",
         event="Nitro, Tampa", opponent="Prince Iaukea",
         stip="Title change", title="WCW World Television Championship"),
    dict(result="W", date="1997-05-18", promo="WCW",
         event="Slamboree 1997", opponent="Ultimo Dragon",
         stip="Title change, fourth reign; 65 days", title="WCW World Television Championship"),
    dict(result="L", date="1997-07-22", promo="WCW",
         event="Nitro, Jacksonville", opponent="Ultimo Dragon",
         stip="Title change", title="WCW World Television Championship"),
    dict(result="L", date="1998-02-09", promo="WCW",
         event="Nitro", opponent="Goldberg",
         stip="Singles; his last WCW match before he was fired", title=""),
    # ---- WWF
    dict(result="W", date="1998-06-29", promo="WWF",
         event="Raw Is War", opponent="Droz",
         stip="WWF debut", title=""),
    dict(result="W", date="2000-10-16", promo="WWF", landmark=True,
         event="Raw Is War", opponent="Al Snow",
         stip="Title change, first reign", title="WWF European Championship"),
    dict(result="L", date="2000-12-02", promo="WWF",
         event="Rebellion 2000", opponent="Crash Holly",
         stip="Title change", title="WWF European Championship"),
    dict(result="W", date="2000-12-04", promo="WWF",
         event="Raw Is War", opponent="Crash Holly",
         stip="Regains the title two days later", title="WWF European Championship"),
    dict(result="L", date="2001-01-22", promo="WWF",
         event="Raw Is War", opponent="Test",
         stip="Title change", title="WWF European Championship"),
    dict(result="W", date="2002-01-20", promo="WWF", landmark=True,
         event="Royal Rumble 2002", opponent="Edge",
         stip="Title change, first reign", title="WWF Intercontinental Championship"),
    dict(result="L", date="2002-03-17", promo="WWF", landmark=True,
         event="WrestleMania X8", opponent="Rob Van Dam",
         stip="Title change", title="WWF Intercontinental Championship"),
    dict(result="W", date="2002-03-21", promo="WWF",
         event="SmackDown (taped March 19)", opponent="Diamond Dallas Page",
         stip="Title change, third reign", title="WWF European Championship"),
    dict(result="L", date="2002-04-08", promo="WWF",
         event="Raw, Phoenix", opponent="Spike Dudley",
         stip="Title change, about three seconds, with Regal's own brass knuckles",
         title="WWF European Championship"),
    # ---- WWE
    dict(result="W", date="2002-05-06", promo="WWE",
         event="Raw", opponent="Spike Dudley",
         stip="Title change, fourth reign", title="WWE European Championship"),
    dict(result="L", date="2002-07-08", promo="WWE",
         event="Raw", opponent="Jeff Hardy",
         stip="Title change", title="WWE European Championship"),
    dict(result="W", date="2003-01-06", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Booker T & Goldust",
         stip="Tag, with Lance Storm; title change", title="World Tag Team Championship"),
    dict(result="L", date="2003-01-19", promo="WWE", type="tag",
         event="Royal Rumble 2003", opponent="The Dudley Boyz",
         stip="Tag, with Lance Storm; title change", title="World Tag Team Championship"),
    dict(result="W", date="2003-01-20", promo="WWE", type="tag",
         event="Raw", opponent="The Dudley Boyz",
         stip="Tag, with Lance Storm; regain the titles the next night",
         title="World Tag Team Championship"),
    dict(result="W", date="2004-11-15", promo="WWE", type="tag",
         event="Raw", opponent="La Résistance",
         stip="Tag, with Eugene; title change", title="World Tag Team Championship"),
    dict(result="L", date="2005-01-16", promo="WWE", type="tag",
         event="House show, Winnipeg", opponent="La Résistance",
         stip="Tag, with Eugene; title change", title="World Tag Team Championship"),
    dict(result="W", date="2005-02-07", promo="WWE", type="tag",
         event="Raw", opponent="La Résistance",
         stip="Tag, with Tajiri; title change", title="World Tag Team Championship"),
    dict(result="L", date="2005-05-01", promo="WWE", type="tag",
         event="Backlash 2005", opponent="Tag team elimination field",
         stip="Tag, with Tajiri; eliminated, titles lost", title="World Tag Team Championship"),
    dict(result="W", date="2008-04-21", promo="WWE",
         event="King of the Ring 2008 (Raw)", opponent="Hornswoggle",
         stip="Quarterfinal, Regal Stretch, 0:18", title="King of the Ring"),
    dict(result="W", date="2008-04-21", promo="WWE",
         event="King of the Ring 2008 (Raw)", opponent="Finlay",
         stip="Semifinal, technical submission, 3:37", title="King of the Ring"),
    dict(result="W", date="2008-04-21", promo="WWE", landmark=True,
         event="King of the Ring 2008 (Raw)", opponent="CM Punk",
         stip="Final, Regal Stretch, 4:07; wins the tournament", title="King of the Ring"),
    dict(result="L", date="2008-05-19", promo="WWE", landmark=True,
         event="Raw", opponent="Mr. Kennedy",
         stip="Loser Gets Fired; wrote him off TV during a real 60-day suspension", title=""),
    dict(result="L", date="2008-07-28", promo="WWE",
         event="Raw", opponent="CM Punk",
         stip="Return match after the suspension", title=""),
    dict(result="W", date="2008-11-10", promo="WWE", landmark=True,
         event="Raw, Manchester", opponent="Santino Marella",
         stip="Title change, pinfall, 0:30, second reign", title="WWE Intercontinental Championship"),
    dict(result="L", date="2009-01-19", promo="WWE",
         event="Raw", opponent="CM Punk",
         stip="Title change", title="WWE Intercontinental Championship"),
    dict(result="L", date="2009-08-23", promo="WWE",
         event="SummerSlam 2009", opponent="Christian",
         stip="Eight seconds", title="ECW Championship"),
    # ---- NXT
    dict(result="W", date="2013-04-10", promo="NXT",
         event="NXT", opponent="Kassius Ohno",
         stip="Singles", title=""),
    dict(result="L", date="2013-12-25", promo="NXT", landmark=True,
         event="NXT", opponent="Antonio Cesaro",
         stip="Singles; his last match", title=""),
]

DATA = dict(
    slug="william-regal",
    name="William Regal",
    realname="Darren Kenneth Matthews",
    epithet="The Gentleman Villain",
    hook="Record, Titles & the Office",
    art="william-regal",

    meta_desc=("William Regal: Blackpool fairground wrestler, four-time WCW Television Champion "
               "as Lord Steven Regal, four-time European and two-time Intercontinental "
               "Champion, King of the Ring 2008, Raw and NXT General Manager, AEW's Blackpool "
               "Combat Club founder. Full sourced record."),
    og_desc=("Lord Steven Regal, the Real Man's Man, King Regal, Raw GM, NXT GM, the Blackpool "
             "Combat Club and the 2026 NXT return with Fit Finlay, all sourced."),
    tw_desc="William Regal: 4 WCW TV titles, 4 European titles, 2 IC titles, King of the Ring 2008, and the man who scouted a generation.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1983",
    height_imp="6&#8242;3&#8243;",
    weight_lb="243",
    vitals_tagline="Blackpool, by way of the fairground booth",
    support_note="Merch &middot; Book &middot; Watch",
    x_url="https://x.com/RealKingRegal",
    sp_items=[
        dict(ic="WWE", title="Legends Merch", sub="WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="GM", title="Walking a Golden Mile", sub="His 2005 autobiography",
             tag="Read", href="https://en.wikipedia.org/wiki/William_Regal"),
        dict(ic="X", title="@RealKingRegal", sub="Official X",
             tag="Follow", href="https://x.com/RealKingRegal"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/william-regal"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="King of the Ring 2008 &middot; 4&times; WCW TV champion &middot; Raw GM &middot; NXT GM",
    hero_tag="Codsall, Staffordshire &middot; billed from Blackpool, England &middot; <em>British circuit "
             "&middot; WCW &middot; WWF/WWE &middot; AEW &middot; 1983&ndash;2013 in the ring</em>",
    now_label="NOW",
    now_bold="WWE, on NXT television",
    now_tail=(" &middot; back with WWE since January 2023; walked out with Fit Finlay on March 10, "
              "2026 as his son Charlie Dempsey joined Birthright; latest dated appearance found "
              "September 8, 2026"),
    hstats=[
        dict(value="4",    x=True,  label="WCW TV Titles"),
        dict(value="4",    x=True,  label="European Titles"),
        dict(value="2",    x=True,  label="Intercontinental Titles"),
        dict(value="2008", x=False, label="King of the Ring"),
    ],
    ghost_link="From a Blackpool fairground booth to the man who signs the next generation",
    vlabel="Est. 1983 &middot; Blackpool, England",
    mono="WR",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>William Regal</b> learned to wrestle at 15 in a fairground booth on Blackpool "
        "Pleasure Beach, taking on members of the public for promoter Bobby Barron in 1983. "
        "He was born Darren Kenneth Matthews in Codsall, Staffordshire, on May 10, 1968, and "
        "moved to Blackpool at 16. Marty Jones trained him. He worked the British circuit as "
        "Steve Regal, a name he took from an American magazine, and teamed with Robbie "
        "Brookside as The Golden Boys on ITV in 1987 and 1988. In Wales he was Steve Jones, "
        "billed from Cardiff.",

        "WCW signed him after he contacted Bill Watts in the fall of 1992. On June 12, 1993 he "
        "became the snob aristocrat Lord Steven Regal, with Sir William Dundee as his manager. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4&times;</span>'
        '<span class="pull-cap">WCW World Television Championship reigns, 1993&ndash;1997</span></span>'
        "On September 19, 1993 at Fall Brawl he beat Ricky Steamboat for the WCW World "
        "Television Championship, and he broke his neck in that match without knowing it. He "
        "held the TV title four times between 1993 and 1997. With Bobby Eaton, then David "
        "Taylor, he formed the Blue Bloods, who chased the WCW tag titles and never won them.",

        "The WWF brought him in as the Real Man's Man in 1998, a lumberjack parody that went "
        "nowhere. He went to rehab in January 1999 and was released that April. He came back "
        "on September 18, 2000 as Steven William Regal and stayed for 13 years. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4&times;</span>'
        '<span class="pull-cap">WWF/WWE European Championship reigns, 2000&ndash;2002</span></span>'
        "He won the European Championship four times, the Intercontinental Championship twice "
        "and the World Tag Team Championship four times, with Lance Storm, Eugene and Tajiri. "
        "He served as Commissioner in 2001 and as Raw General Manager from July 2007. On April "
        "21, 2008 he won the King of the Ring tournament, beating Hornswoggle, Finlay and CM "
        "Punk in one night, and called himself King Regal. A heart defect kept him out from "
        "2003 until April 2004.",

        "Two things about Regal get repeated wrong. First, he is not in the WWE Hall of Fame. "
        "A 2017 induction was rumored and then reported as not happening, and the 2026 class "
        "of Stephanie McMahon, AJ Styles, Demolition, Dennis Rodman, Sid and Bad News Brown "
        "did not include him. Second, his May 19, 2008 loss to Mr. Kennedy in a Loser Gets "
        "Fired match was not a real firing. WWE suspended him for 60 days the next day for a "
        "second Wellness Policy violation, and the match wrote him off television. He returned "
        "on July 28, 2008 and won the Intercontinental title again that November in "
        "Manchester.",

        "His last match was a loss to Antonio Cesaro on NXT on December 25, 2013. By then he "
        "was the voice of NXT, and he won the Wrestling Observer's Best Television Announcer "
        "award in 2013 and 2014. He became NXT General Manager in 2014, coached at the "
        "Performance Center and from 2018 ran talent development and global recruiting. WWE "
        "released him on January 5, 2022. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">BCC</span>'
        '<span class="pull-cap">The Blackpool Combat Club, named for his hometown, AEW 2022</span></span>'
        "Two months later, on March 6, 2022, he walked into AEW at Revolution and made Jon "
        "Moxley and Bryan Danielson shake hands. That became the Blackpool Combat Club. At Full "
        "Gear in November he handed MJF the brass knuckles that won MJF the world title. He "
        "left AEW at the end of 2022 and rejoined WWE in January 2023.",

        "His son Bailey wrestles in NXT as Charlie Dempsey. In December 2024 Regal's "
        "interference cost Dempsey the NXT Heritage Cup to Lexis King. On March 10, 2026 Regal "
        "walked out on NXT with Fit Finlay, and Dempsey turned on his partner to join "
        "Birthright. On September 8, 2026 Regal ordered his son to face Zilla Fatu, citing his "
        "own history with Fatu's father, Umaga. That is the latest dated appearance found as "
        "of November 9, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WCW", "WWF", "WWE", "NXT"],
        promo_labels={"WCW": "WCW", "WWF": "WWF", "WWE": "WWE", "NXT": "NXT"},
        stats=[
            ("4&times;", "WCW TV titles"),
            ("4&times;", "European titles"),
            ("2&times;", "IC titles"),
            ("4&times;", "World Tag titles"),
            ("2008",     "King of the Ring"),
            ("2013",     "Last match"),
        ],
        lead=("Thirty-seven documented bouts and title changes from 1993 to 2013, a highlight "
              "subset and not a career count. No career win&ndash;loss total is published "
              "because none was verified. His British circuit years and his five 2002 Hardcore "
              "title reigns at house shows are not in the table because no date and result were "
              "confirmed together. Filter by promotion or match type, tap a column header to "
              "sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "World title reigns"),
            ("4&times;", "WCW Television"),
            ("4&times;", "European"),
            ("2&times;", "Intercontinental"),
        ],
        lead=("He never held a world title. He was the best midcard champion of his era and "
              "the man the office trusted to run its shows."),
        rows=[
            dict(ic="TV", name="WCW World Television Championship", count="4",
                 sub="September 19, 1993, Fall Brawl, from Ricky Steamboat, 225 days &middot; June "
                     "23, 1994, Clash of the Champions XXVII, from Larry Zbyszko, 87 days &middot; "
                     "August 20, 1996, from Lex Luger, 181 days &middot; May 18, 1997, Slamboree, "
                     "from Ultimo Dragon, 65 days"),
            dict(ic="EU", name="WWF/WWE European Championship", count="4",
                 sub="October 16, 2000, from Al Snow &middot; December 4, 2000, from Crash Holly "
                     "&middot; March 21, 2002, from Diamond Dallas Page &middot; May 6, 2002, from "
                     "Spike Dudley; last lost to Jeff Hardy, July 8, 2002"),
            dict(ic="IC", name="WWF/WWE Intercontinental Championship", count="2",
                 sub="January 20, 2002, Royal Rumble, from Edge; lost to Rob Van Dam at WrestleMania "
                     "X8 &middot; November 10, 2008, Raw in Manchester, from Santino Marella in 30 "
                     "seconds; lost to CM Punk, January 19, 2009"),
            dict(ic="T", name="World Tag Team Championship", count="4",
                 sub="With Lance Storm, January 6 and January 20, 2003 &middot; with Eugene, November "
                     "15, 2004 &middot; with Tajiri, February 7, 2005; lost at Backlash, May 1, 2005"),
            dict(ic="HC", name="WWF Hardcore Championship", count="5",
                 sub="All in April 2002, all at untelevised house shows under the 24/7 rule"),
            dict(ic="K", name="King of the Ring", count="1",
                 sub="April 21, 2008, Greenville, South Carolina &middot; beat Hornswoggle, Finlay and "
                     "CM Punk"),
            dict(ic="GM", name="Authority roles", count="5",
                 sub="WWF Commissioner and Alliance Commissioner (2001) &middot; Raw General Manager "
                     "(2007&ndash;2008) &middot; NXT General Manager (from 2014) &middot; 205 Live "
                     "General Manager (from April 2020)"),
            dict(ic="WON", name="Wrestling Observer Best Television Announcer", count="2",
                 sub="2013 and 2014, for his NXT commentary"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He was usually the one doing the teaching.",
        cards=[
            dict(era="British circuit &middot; 1987&ndash;1988",
                 name="The Golden Boys",
                 members="Steve Regal, Robbie Brookside",
                 desc="His All Star Wrestling team, seen on ITV in 1987 and 1988."),
            dict(era="WCW &middot; 1990s",
                 name="The Blue Bloods",
                 members="Lord Steven Regal, Bobby Eaton, later David Taylor; with Jeeves",
                 desc="The aristocrat unit. They challenged for the WCW World Tag Team "
                      "Championship several times and never won it."),
            dict(era="WWF &middot; 2001",
                 name="The Alliance",
                 members="Regal as the Alliance's Commissioner",
                 desc="He turned face during the Invasion, then went back to heel and joined the "
                      "WCW and ECW side as its commissioner."),
            dict(era="WWE &middot; 2003&ndash;2005",
                 name="Tag partners",
                 members="Lance Storm, Eugene, Tajiri",
                 desc="Four World Tag Team Championship reigns with three partners, from January "
                      "2003 to May 2005."),
            dict(era="AEW &middot; 2022",
                 name="Blackpool Combat Club",
                 members="Jon Moxley, Bryan Danielson, Wheeler Yuta, Claudio Castagnoli; William Regal as founder",
                 desc="Formed after Revolution on March 6, 2022 and named for his hometown. Yuta "
                      "joined April 8 and Castagnoli June 26. Regal betrayed Moxley at Full Gear on "
                      "November 19, 2022."),
            dict(era="WWE NXT &middot; 2026",
                 name="Birthright",
                 members="Lexis King, Stacks, Arianna Grace, Uriah Connors, Charlie Dempsey; with Regal and Fit Finlay",
                 desc="His son joined on March 10, 2026, the night Regal and Finlay walked out "
                      "together."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Many names, one Blackpool brawler underneath.",
        cards=[
            dict(mono="SR", era="British circuit &middot; 1983&ndash;1992", name="Steve Regal",
                 desc="Fairground booths, All Star Wrestling, The Golden Boys. Also Roy Regal on "
                      "Joint Promotions TV in 1986 and Steve Jones on S4C's Reslo."),
            dict(mono="LR", era="WCW &middot; 1993&ndash;1998, 1999&ndash;2000", name="Lord Steven Regal",
                 desc="The snob aristocrat with Sir William Dundee, then Jeeves. Four TV titles "
                      "and the Blue Bloods."),
            dict(mono="RM", era="WWF &middot; 1998&ndash;1999", name="The Real Man's Man",
                 desc="A tough-guy parody that lasted until his rehab and release in April 1999."),
            dict(mono="SW", era="WWF &middot; 2000&ndash;2002", name="Steven William Regal",
                 desc="The return as a stiff-upper-lip goodwill ambassador and then Commissioner. "
                      "European and Intercontinental gold."),
            dict(mono="KR", era="WWE &middot; 2007&ndash;2008", name="King Regal",
                 desc="Raw General Manager and the 2008 King of the Ring, until the Kennedy "
                      "storyline wrote him off TV."),
            dict(mono="GM", era="NXT &middot; 2010&ndash;2022", name="The voice and the GM",
                 desc="NXT pro, commentator, General Manager from 2014, coach and head of global "
                      "recruiting."),
            dict(mono="GV", era="AEW &middot; 2022", name="The Gentleman Villain",
                 desc="Founder of the Blackpool Combat Club and the man behind MJF's brass "
                      "knuckles. Also the name of his podcast."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Fairground booth to the office, and back on TV at 57.",
        rows=[
            dict(year="1983", title="The Blackpool booth",
                 desc="Debuts at 15 in Bobby Barron's wrestling challenge booth at the Horseshoe "
                      "Showbar on Blackpool Pleasure Beach. Marty Jones trains him."),
            dict(year="1986", title="On television as Roy Regal",
                 desc="Two televised Joint Promotions matches. He marries Christina Beddoes in "
                      "November."),
            dict(year="1987", title="The Golden Boys",
                 desc="Teams with Robbie Brookside in All Star Wrestling, on ITV through 1988."),
            dict(year="1991", title="American promotions come calling",
                 desc="A WWF UK Rampage dark match on April 24 and six matches on WCW's UK tour "
                      "late in the year."),
            dict(year="1993", title="Lord Steven Regal",
                 desc="TV debut in WCW on January 30. Becomes Lord Steven Regal on June 12 and "
                      "beats Ricky Steamboat for the TV title at Fall Brawl on September 19."),
            dict(year="1994", title="Second TV title",
                 desc="Loses to Larry Zbyszko, wins it back June 23, loses it to Johnny B. Badd "
                      "on September 18."),
            dict(year="1996", title="Third TV title",
                 desc="Beats Lex Luger on August 20 and holds the belt 181 days."),
            dict(year="1997", title="Fourth TV title",
                 desc="Beats Ultimo Dragon at Slamboree on May 18; loses it back on July 22."),
            dict(year="1998", title="Fired, then the Real Man's Man",
                 desc="Loses to Goldberg on Nitro on February 9 and is fired. WWF debut June 29 "
                      "with a win over Droz."),
            dict(year="1999", title="Rehab and release",
                 desc="Enters rehab in January, is released in April, and returns to WCW as Lord "
                      "Steven Regal."),
            dict(year="2000", title="Steven William Regal",
                 desc="Loses a career match to Jim Duggan in WCW in February. Returns to the WWF "
                      "on September 18 and wins the European title October 16."),
            dict(year="2001", title="Commissioner",
                 desc="WWF Commissioner, then the Alliance's commissioner in the Invasion."),
            dict(year="2002", title="IC and European champion",
                 desc="Beats Edge for the IC title at the Royal Rumble, loses it to Rob Van Dam at "
                      "WrestleMania X8, then trades the European title with Spike Dudley."),
            dict(year="2003", title="Tag champion, then the heart",
                 desc="Wins the World Tag titles twice with Lance Storm in January. A heart defect "
                      "keeps him out until April 2004."),
            dict(year="2005", title="Tag champion with Eugene and Tajiri",
                 desc="Loses the titles with Eugene in January, wins them with Tajiri February 7, "
                      "loses them at Backlash May 1. His autobiography comes out May 3."),
            dict(year="2007", title="Raw General Manager",
                 desc="Interim GM from July 2."),
            dict(year="2008", title="King Regal",
                 desc="Wins the King of the Ring on April 21. Suspended 60 days on May 20, written "
                      "off in a loss to Mr. Kennedy. Wins the IC title in Manchester November 10."),
            dict(year="2009", title="ECW",
                 desc="Loses the IC title to CM Punk January 19 and is traded to ECW on June 29."),
            dict(year="2010", title="NXT pro",
                 desc="Mentors Skip Sheffield in the first NXT season from March 2."),
            dict(year="2013", title="Last match",
                 desc="Beats Kassius Ohno in April and loses to Antonio Cesaro on NXT on December 25. "
                      "Wins Best Television Announcer from the Wrestling Observer, and again in 2014."),
            dict(year="2014", title="NXT General Manager",
                 desc="Becomes the brand's on-screen GM."),
            dict(year="2018", title="Head of recruiting",
                 desc="Director of Talent Development and Head of Global Recruiting."),
            dict(year="2022", title="Released, then AEW",
                 desc="WWE releases him January 5. He debuts at AEW Revolution March 6, forms the "
                      "Blackpool Combat Club, helps MJF win the world title November 19, and leaves "
                      "at year's end."),
            dict(year="2023", title="Back to WWE",
                 desc="Rejoins in January in talent development, under a one-year TV restriction."),
            dict(year="2024", title="On NXT television",
                 desc="Introduces Ava as NXT GM on January 23. In December his interference costs his "
                      "son the Heritage Cup."),
            dict(year="2026", title="With Finlay and Birthright",
                 desc="Walks out with Fit Finlay on March 10 as Charlie Dempsey joins Birthright. On "
                      "September 8 he orders Dempsey to face Zilla Fatu."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The people who got the hardest forearms.",
        cards=[
            dict(name="Ricky Steamboat", slug="ricky-steamboat",
                 desc="Regal took the WCW TV title from him at Fall Brawl on September 19, 1993, "
                      "with Sir William's help. It made Lord Steven Regal."),
            dict(name="Fit Finlay",
                 desc="Regal beat him by technical submission in the 2008 King of the Ring "
                      "semifinal. In 2026 the two veterans walked out together on NXT."),
            dict(name="CM Punk", slug="cm-punk",
                 desc="Regal beat him in the 2008 King of the Ring final, then lost to him on his "
                      "return from suspension on July 28, 2008 and again for the IC title on "
                      "January 19, 2009."),
            dict(name="Spike Dudley", slug="spike-dudley",
                 desc="Took the European title from Regal in about three seconds with Regal's own "
                      "brass knuckles on April 8, 2002. Regal won it back on May 6."),
            dict(name="Mr. Kennedy",
                 desc="Interrupted the King's coronation on April 28, 2008 and beat him in the "
                      "Loser Gets Fired match on May 19."),
            dict(name="MJF", slug="mjf",
                 desc="Regal slipped him the brass knuckles at Full Gear on November 19, 2022. MJF "
                      "used them on Regal on November 30."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Books",
        lead="The talker had a second career on the headset.",
        rows=[
            dict(when="2001", title="The Weakest Link", kind="TV",
                 desc="Finished third on an episode of the quiz show."),
            dict(when="2005", title="Walking a Golden Mile", kind="Book",
                 desc="His autobiography, written with Neil Chandler, released May 3, 2005."),
            dict(when="2011&ndash;14", title="NXT and FCW commentary", kind="TV",
                 desc="Color commentator for NXT and FCW. Wrestling Observer Best Television "
                      "Announcer in 2013 and 2014."),
            dict(when="2022", title="The Gentleman Villain", kind="Podcast",
                 desc="The podcast he co-hosted during his AEW year."),
            dict(when="1999&ndash;2025", title="WWF and WWE video games", kind="Game",
                 desc="Playable across the series, through WWE 2K25."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("225", "Day first TV title reign"),
            ("0:30", "IC title win, 2008"),
            ("3",   "KOTR wins in one night"),
        ],
        rows=[
            dict(name="Four WCW World Television Championships",
                 sub="1993, 1994, 1996 and 1997; 558 days in all by the title history's day counts."),
            dict(name="1993 Fall Brawl, wrestled with a broken neck",
                 sub="He did not know until later."),
            dict(name="Four European Championships",
                 sub="October 2000 to July 2002."),
            dict(name="King of the Ring 2008 in one night",
                 sub="Hornswoggle in 18 seconds, Finlay, then CM Punk in the final."),
            dict(name="A 30-second Intercontinental title win",
                 sub="Over Santino Marella in Manchester, November 10, 2008."),
            dict(name="Four World Tag Team title reigns with three partners",
                 sub="Lance Storm (2), Eugene, Tajiri."),
            dict(name="Two Wrestling Observer Best Television Announcer awards",
                 sub="2013 and 2014."),
            dict(name="Founder of the Blackpool Combat Club",
                 sub="AEW, March 2022, named for his hometown."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. He is not a WWE "
                  "Hall of Famer as of November 9, 2026."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/william-regal"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/William_Regal"),
        dict(k="Wikipedia", v="WCW TV title history", href="https://en.wikipedia.org/wiki/List_of_WCW_World_Television_Champions"),
        dict(k="Wikipedia", v="King of the Ring 2008", href="https://en.wikipedia.org/wiki/King_of_the_Ring_(2008)"),
        dict(k="Wikipedia", v="Blackpool Combat Club (Death Riders)", href="https://en.wikipedia.org/wiki/Death_Riders"),
        dict(k="Wrestling Inc.", v="Regal and Finlay return to NXT, March 11, 2026",
             href="https://www.wrestlinginc.com/2121137/william-regal-appear-regularly-wwe-nxt-lengthy-backstage-absence"),
        dict(k="Wrestling Inc.", v="Regal books Dempsey vs Zilla Fatu, September 8, 2026",
             href="https://www.wrestlinginc.com/2253191/william-regal-charlie-dempsey-zilla-fatu-wwe-nxt/"),
        dict(k="POST Wrestling", v="William Regal news archive", href="https://www.postwrestling.com/tag/william-regal"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/william-regal.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is William Regal in the WWE Hall of Fame?",
            a="No, not as of November 9, 2026. A 2017 induction was rumored and then reported as not "
              "happening, and the 2026 class did not include him.",
            q_ld="Is William Regal in the WWE Hall of Fame?",
            a_ld="No. As of November 9, 2026, William Regal has not been inducted into the WWE Hall "
                 "of Fame. He was not part of the 2026 class, and a rumored 2017 induction did not "
                 "happen."),
        dict(
            q="What is William Regal's real name?",
            a="Darren Kenneth Matthews. He was born May 10, 1968 in Codsall, Staffordshire, and "
              "moved to Blackpool at 16.",
            q_ld="What is William Regal's real name?",
            a_ld="William Regal's real name is Darren Kenneth Matthews. He was born on May 10, 1968 "
                 "in Codsall, Staffordshire, England."),
        dict(
            q="How many times was Regal the WCW Television Champion?",
            a="Four, as Lord Steven Regal: from Ricky Steamboat at Fall Brawl 1993, from Larry "
              "Zbyszko in June 1994, from Lex Luger in August 1996 and from Ultimo Dragon at "
              "Slamboree 1997.",
            q_ld="How many times did William Regal win the WCW World Television Championship?",
            a_ld="William Regal won the WCW World Television Championship four times as Lord Steven "
                 "Regal, in 1993, 1994, 1996 and 1997. His first win was over Ricky Steamboat at "
                 "Fall Brawl on September 19, 1993."),
        dict(
            q="When did William Regal win the King of the Ring?",
            a="April 21, 2008, on a special Raw in Greenville, South Carolina. He beat Hornswoggle, "
              "Finlay and CM Punk, all by submission.",
            q_ld="When did William Regal win King of the Ring?",
            a_ld="William Regal won the 2008 King of the Ring tournament on April 21, 2008 on Raw in "
                 "Greenville, South Carolina, beating Hornswoggle, Finlay and CM Punk."),
        dict(
            q="Was Regal really fired as Raw General Manager in 2008?",
            a="No. He lost a Loser Gets Fired match to Mr. Kennedy on May 19, 2008 as a storyline. "
              "The next day WWE suspended him for 60 days for a second Wellness Policy violation. "
              "He was back on July 28.",
            q_ld="Was William Regal fired from WWE in 2008?",
            a_ld="No. William Regal lost a storyline Loser Gets Fired match to Mr. Kennedy on May 19, "
                 "2008. WWE suspended him for 60 days on May 20, 2008 for a second Wellness Policy "
                 "violation, and he returned on July 28, 2008."),
        dict(
            q="What is the Blackpool Combat Club?",
            a="The AEW group Regal formed after Revolution on March 6, 2022, around Jon Moxley and "
              "Bryan Danielson, named for his hometown. Wheeler Yuta and Claudio Castagnoli joined "
              "later. Regal betrayed Moxley at Full Gear that November and left AEW at year's end.",
            q_ld="What is the Blackpool Combat Club?",
            a_ld="The Blackpool Combat Club is an AEW stable formed in March 2022 with William Regal "
                 "as founder and Jon Moxley and Bryan Danielson as its first members, later joined "
                 "by Wheeler Yuta and Claudio Castagnoli. It is named after Regal's hometown of "
                 "Blackpool, England."),
        dict(
            q="Why did William Regal leave AEW?",
            a="He asked not to renew his contract so he could return to WWE. His last appearance "
              "aired December 7, 2022, and he posted a farewell statement on December 30, 2022.",
            q_ld="Why did William Regal leave AEW?",
            a_ld="William Regal asked not to renew his AEW contract so he could return to WWE. His "
                 "AEW tenure ended in December 2022, and he rejoined WWE in January 2023."),
        dict(
            q="Is Charlie Dempsey William Regal's son?",
            a="Yes. Dempsey, born Bailey Matthews, wrestles in NXT. In 2026 he joined Birthright on "
              "the night Regal and Fit Finlay walked out together.",
            q_ld="Is Charlie Dempsey William Regal's son?",
            a_ld="Yes. NXT wrestler Charlie Dempsey is William Regal's son, Bailey Matthews. He joined "
                 "the NXT stable Birthright on March 10, 2026."),
        dict(
            q="What is William Regal doing in 2026?",
            a="He is with WWE and back on NXT television. He walked out with Fit Finlay on March 10, "
              "2026, and on September 8 he ordered his son to face Zilla Fatu. No 2026 report "
              "states his current job title.",
            q_ld="What is William Regal doing in 2026?",
            a_ld="As of November 9, 2026, William Regal works for WWE and appears on NXT alongside Fit "
                 "Finlay and the Birthright stable, which includes his son Charlie Dempsey. His most "
                 "recent reported appearance was on September 8, 2026."),
        dict(
            q="What was William Regal's finishing move?",
            a="The Regal Stretch, a cross-legged STF. He also used the Regal-Plex, the Knee Trembler "
              "and the knuckle-duster Power of the Punch.",
            q_ld="What was William Regal's finishing move?",
            a_ld="William Regal's best-known finisher is the Regal Stretch, a cross-legged STF. He "
                 "also used the Regal-Plex suplex and the Knee Trembler."),
        dict(
            q="When was William Regal's last match?",
            a="December 25, 2013, a loss to Antonio Cesaro on NXT. He confirmed his retirement in "
              "2017.",
            q_ld="When was William Regal's last match?",
            a_ld="William Regal's last match was a loss to Antonio Cesaro on the December 25, 2013 "
                 "episode of NXT."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Darren Kenneth Matthews"),
        dict(label="Born", value="May 10, 1968",
             sub="Codsall, Staffordshire, England &middot; age 58"),
        dict(label="Billed from", value="Blackpool, England", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="191 cm, as billed by WWE.com"),
        dict(label="Weight", value="243 lb", sub="110 kg &middot; as billed"),
        dict(label="Trained by", value="Marty Jones"),
        dict(label="Debut", value="1983", sub="age 15, Blackpool Pleasure Beach booth"),
        dict(label="WWF debut", value="June 29, 1998", sub="Raw Is War, over Droz"),
        dict(label="Last match", value="December 25, 2013", sub="L to Antonio Cesaro, NXT"),
        dict(label="Finisher", value="Regal Stretch", sub="cross-legged STF"),
        dict(label="Hall of Fame", value="Not inducted", sub="as of November 9, 2026"),
        dict(label="Also known as", value="Lord Steven Regal &middot; Steven William Regal &middot; King Regal"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1968-05-10",
    bornplace="Codsall, Staffordshire, England",
    nationality="United Kingdom",
    height_cm=191,
    weight_kg=110,
    ld=dict(
        alternateName=["Darren Matthews", "Lord Steven Regal", "Steve Regal", "Steven William Regal",
                       "Sir William Regal", "King Regal", "Roy Regal"],
        award=["WCW World Television Championship (4 reigns, 1993-1997)",
               "WWF/WWE European Championship (4 reigns, 2000-2002)",
               "WWF/WWE Intercontinental Championship (2 reigns, 2002 and 2008)",
               "World Tag Team Championship (4 reigns, with Lance Storm, Eugene and Tajiri)",
               "WWF Hardcore Championship (5 reigns, 2002)",
               "King of the Ring (2008)",
               "Wrestling Observer Newsletter Best Television Announcer (2013, 2014)"],
        knowsAbout=["Professional wrestling", "WWE", "WCW", "AEW", "Talent development",
                    "Wrestling commentary"],
        description="William Regal is an English retired professional wrestler and WWE executive. "
                    "He started in Blackpool fairground booths in 1983, won the WCW World "
                    "Television Championship four times as Lord Steven Regal, and in WWE won the "
                    "European Championship four times, the Intercontinental Championship twice, "
                    "the World Tag Team Championship four times and the 2008 King of the Ring. He "
                    "was Raw General Manager and NXT General Manager, founded AEW's Blackpool "
                    "Combat Club in 2022, and rejoined WWE in 2023.",
        sameAs=["https://en.wikipedia.org/wiki/William_Regal",
                "https://www.wwe.com/superstars/william-regal",
                "https://x.com/RealKingRegal"],
    ),
)
