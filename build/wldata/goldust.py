# -*- coding: utf-8 -*-
"""Goldust (Dustin Rhodes) - dossier data.

Compiled November 9, 2026 from data/goldust.md (every fact there carries a URL).
Sources: Wikipedia (biography, the IC, Hardcore, WCW US, WCW World Tag, WCW Six-Man,
WWE Tag, AEW TNT, ROH Tag and ROH Six-Man title lists, and the event page for every
dated row), WWE.com profile, Online World of Wrestling, POST Wrestling, TPWW,
WrestleZone, Fightful, WrestlingNewsSource, Cultaholic and Sportskeeda.

Scope: this one page covers Dustin Runnels's whole career. There is no
/wrestlers/dustin-rhodes/ page, so "Dustin Rhodes" is a persona card here and the
overview says so.

Status as of November 9, 2026: under AEW contract and working as a producer, but out
of the ring since July 31, 2025 (double knee replacements). POST Wrestling's October 27,
2026 report finds no 2026 match. No activity beyond that is implied.

Deliberate omissions:
  * No walk-out theme band. No source checked (WWE.com, Wikipedia, the Jim Johnston
    page) names the Goldust entrance theme, so no title or link is guessed.
  * No social links. No account was verified as his in this pass.
  * No career win-loss total. Cagematch is JS-gated; record.total is the row count.
  * No TNA record rows. The sources name his TNA dates but no full match with an event.
  * Signature ratings: only Double or Nothing 2019 has a verified Meltzer grade (five
    stars). The other cards carry a dash, not an invented number.
  * Old page errors removed: the "vs. Booker T, WrestleMania X-Seven, 2001" match
    (both men were in WCW then), the invented 76-54 record and finish percentages, an
    unverified February 1996 In Your House IC win over Razor Ramon, a dateless "Raw 1997
    vs Triple H" row, "two IC reigns" (three), and "Hardcore reigns 1999-2002" (seven,
    all in 2002). See data/goldust.md.
"""

ROWS = [
    dict(result="W", date="1988-09-13", promo="NWA", landmark=True,
         event="Championship Wrestling from Florida", opponent="Bob Cook",
         stip="Pro debut, age 19", title=""),
    dict(result="W", date="1989-05-23", promo="NWA",
         event="Championship Wrestling from Florida", opponent="Al Perez",
         stip="Singles. His first singles title", title="NWA Florida Heavyweight Championship"),
    dict(result="L", date="1989-06-27", promo="NWA",
         event="Championship Wrestling from Florida", opponent="Kendall Windham",
         stip="Singles. Ends a 35-day reign", title="NWA Florida Heavyweight Championship"),
    dict(result="L", date="1991-01-19", promo="WWF", type="tag",
         event="Royal Rumble, Miami", opponent="Ted DiBiase & Virgil",
         stip="Tag, with Dusty Rhodes. DiBiase pinned Dusty, 9:57", title=""),
    dict(result="W", date="1991-11-19", promo="WCW", type="tag", landmark=True,
         event="Clash of the Champions XVII, Savannah",
         opponent="The Enforcers (Arn Anderson & Larry Zbyszko)",
         stip="Tag, with Ricky Steamboat as his surprise partner", title="WCW World Tag Team Championship"),
    dict(result="W", date="1992-09-21", promo="WCW", type="tag", landmark=True,
         event="Saturday Night taping, Atlanta", opponent="Steve Williams & Terry Gordy",
         stip="Tag, with Barry Windham. Aired October 3. The biography dates the taping September 2",
         title="WCW and NWA World Tag Team Championships"),
    dict(result="L", date="1992-11-18", promo="WCW", type="tag",
         event="Clash of the Champions XXI, Macon", opponent="Ricky Steamboat & Shane Douglas",
         stip="Tag, with Barry Windham, who turned on him afterward", title="WCW World Tag Team Championship"),
    dict(result="W", date="1993-01-11", promo="WCW", landmark=True,
         event="Saturday Night taping, Atlanta", opponent="Ricky Steamboat",
         stip="Singles, first booked as a No. 1 contender match. Aired January 16",
         title="WCW United States Heavyweight Championship"),
    dict(result="D", date="1993-07-18", promo="WCW",
         event="Beach Blast, Biloxi", opponent="Rick Rude",
         stip="30-minute Iron Man match, 1-1. His fall came at 26:56 with a running bulldog",
         title="WCW United States Heavyweight Championship"),
    dict(result="W", date="1993-08-30", promo="WCW",
         event="Saturday Night taping, Atlanta", opponent="Rick Rude",
         stip="Rematch for the vacant title. Aired September 11",
         title="WCW United States Heavyweight Championship"),
    dict(result="L", date="1993-12-27", promo="WCW", landmark=True,
         event="Starrcade, Charlotte", opponent="Steve Austin",
         stip="Two out of three falls. Austin's roll-up with a handful of tights",
         title="WCW United States Heavyweight Championship"),
    dict(result="L", date="1995-03-19", promo="WCW",
         event="Uncensored, Tupelo", opponent="The Blacktop Bully",
         stip="King of the Road, on a moving truck, 13:06. Both men were fired for blading",
         title=""),
    dict(result="W", date="1995-10-22", promo="WWF", landmark=True,
         event="In Your House 4, Winnipeg", opponent="Marty Jannetty",
         stip="Goldust's in-ring TV debut, 11:15", title=""),
    dict(result="W", date="1995-11-19", promo="WWF",
         event="Survivor Series, Landover", opponent="Bam Bam Bigelow",
         stip="Running bulldog, 8:18. Bigelow's last WWF match", title=""),
    dict(result="W", date="1996-01-21", promo="WWF", landmark=True,
         event="Royal Rumble, Fresno", opponent="Razor Ramon",
         stip="Singles, 14:17. Marlena's debut night", title="WWF Intercontinental Championship"),
    dict(result="L", date="1996-03-31", promo="WWF", landmark=True,
         event="WrestleMania XII, Anaheim", opponent="Roddy Piper",
         stip="Hollywood Backlot Brawl, 16:47. Piper tore off the bodysuit", title=""),
    dict(result="W", date="1996-04-01", promo="WWF",
         event="Raw, San Bernardino", opponent="Savio Vega",
         stip="Rematch for the held-up title. Aired April 22", title="WWF Intercontinental Championship"),
    dict(result="L", date="1996-06-23", promo="WWF",
         event="King of the Ring, Milwaukee", opponent="Ahmed Johnson",
         stip="Singles, 15:34. A sitout Pearl River Plunge", title="WWF Intercontinental Championship"),
    dict(result="L", date="1997-03-23", promo="WWF",
         event="WrestleMania 13, Rosemont", opponent="Hunter Hearst Helmsley",
         stip="Singles, 14:29. Chyna distracted him; the Pedigree", title=""),
    dict(result="L", date="1997-07-06", promo="WWF", type="tag",
         event="Canadian Stampede, Calgary", opponent="The Hart Foundation",
         stip="Ten-man tag, with Steve Austin, Ken Shamrock and the Legion of Doom", title=""),
    dict(result="W", date="1997-08-03", promo="WWF",
         event="SummerSlam, East Rutherford", opponent="Brian Pillman",
         stip="Singles, 7:17. The loser had to wear a dress", title=""),
    dict(result="L", date="1997-09-07", promo="WWF",
         event="Ground Zero, Louisville", opponent="Brian Pillman",
         stip="Marlena went to Pillman for 30 days, 11:06", title=""),
    dict(result="L", date="1998-03-29", promo="WWF", type="tag",
         event="WrestleMania XIV, Boston", opponent="Marc Mero & Sable",
         stip="Mixed tag, as The Artist Formerly Known As Goldust with Luna Vachon", title=""),
    dict(result="W", date="1999-03-29", promo="WWF", landmark=True,
         event="Raw, East Rutherford", opponent="Road Dogg",
         stip="Singles. His third and last IC reign", title="WWF Intercontinental Championship"),
    dict(result="L", date="1999-04-12", promo="WWF",
         event="Raw, Detroit", opponent="The Godfather",
         stip="Singles. Ends a 14-day reign", title="WWF Intercontinental Championship"),
    dict(result="W", date="2001-03-18", promo="WCW", type="tag", landmark=True,
         event="Greed, Jacksonville", opponent="Ric Flair & Jeff Jarrett",
         stip="Tag, with Dusty Rhodes, 9:58. WCW's final pay-per-view", title=""),
    dict(result="L", date="2002-02-17", promo="WWF",
         event="No Way Out", opponent="Rob Van Dam",
         stip="Singles, a month after his Rumble return", title=""),
    dict(result="W", date="2002-02-26", promo="WWF",
         event="SmackDown!, Boston", opponent="Maven",
         stip="The first of seven Hardcore reigns, all in 2002", title="WWF Hardcore Championship"),
    dict(result="W", date="2002-12-15", promo="WWE", type="tag", landmark=True,
         event="Armageddon, Sunrise", opponent="Jericho & Christian, the Dudley Boyz, Storm & Regal",
         stip="Four-way elimination, with Booker T. Booker pinned Jericho after a Book End",
         title="World Tag Team Championship"),
    dict(result="L", date="2003-01-06", promo="WWE", type="tag",
         event="Raw", opponent="William Regal & Lance Storm",
         stip="Tag, with Booker T", title="World Tag Team Championship"),
    dict(result="W", date="2013-10-06", promo="WWE", type="tag", landmark=True,
         event="Battleground, Buffalo", opponent="Seth Rollins & Roman Reigns",
         stip="With Cody Rhodes. The family's jobs on the line, 13:55", title=""),
    dict(result="W", date="2013-10-14", promo="WWE", type="tag", landmark=True,
         event="Raw, St. Louis", opponent="Seth Rollins & Roman Reigns",
         stip="No disqualification, with Cody Rhodes", title="WWE Tag Team Championship"),
    dict(result="L", date="2014-01-26", promo="WWE", type="tag",
         event="Royal Rumble Kickoff, Pittsburgh", opponent="New Age Outlaws",
         stip="With Cody Rhodes. Ends a 104-day reign", title="WWE Tag Team Championship"),
    dict(result="L", date="2014-01-26", promo="WWE", type="tag",
         event="Royal Rumble, Pittsburgh", opponent="Royal Rumble field",
         stip="Eliminated his brother Cody, then went out to Roman Reigns", title=""),
    dict(result="W", date="2014-09-21", promo="WWE", type="tag", landmark=True,
         event="Night of Champions, Nashville", opponent="The Usos",
         stip="With Stardust, 12:47. Stardust rolled up Jey", title="WWE Tag Team Championship"),
    dict(result="L", date="2014-11-23", promo="WWE", type="tag",
         event="Survivor Series, St. Louis", opponent="The Miz & Damien Mizdow",
         stip="Four-way, with Stardust. Mizdow stole the pin on Goldust", title="WWE Tag Team Championship"),
    dict(result="W", date="2016-06-19", promo="WWE", type="tag",
         event="Money in the Bank", opponent="Breezango",
         stip="Golden Truth, with R-Truth", title=""),
    dict(result="W", date="2017-11-25", promo="WWE",
         event="Starrcade (WWE live event)", opponent="Dash Wilder",
         stip="As \"The Natural\" Dustin Rhodes, the bulldog. A tribute to his father", title=""),
    dict(result="L", date="2019-05-25", promo="AEW", landmark=True,
         event="Double or Nothing, Paradise", opponent="Cody Rhodes",
         stip="Brother vs. brother, 22:30. Meltzer five stars; PWI Match of the Year", title=""),
    dict(result="L", date="2020-02-29", promo="AEW",
         event="Revolution, Chicago", opponent="Jake Hager",
         stip="Hager's AEW debut. Low blow, then an arm triangle", title=""),
    dict(result="W", date="2020-05-23", promo="AEW",
         event="Double or Nothing, Jacksonville", opponent="Shawn Spears",
         stip="The Final Reckoning, 3:20", title=""),
    dict(result="L", date="2022-01-08", promo="AEW",
         event="Battle of the Belts, Charlotte", opponent="Sammy Guevara",
         stip="Singles, 16:15", title="Interim AEW TNT Championship"),
    dict(result="W", date="2024-07-27", promo="AEW", type="tag",
         event="Battle of the Belts XI, Arlington", opponent="The Undisputed Kingdom",
         stip="Sons of Texas, with Marshall and Ross Von Erich", title="ROH World Six-Man Tag Team Championship"),
    dict(result="W", date="2024-08-17", promo="AEW", type="tag", landmark=True,
         event="Collision, Arlington", opponent="The Undisputed Kingdom",
         stip="Sons of Texas, with Sammy Guevara. A 376-day reign", title="ROH World Tag Team Championship"),
    dict(result="W", date="2024-12-20", promo="ROH", type="tag",
         event="Final Battle, New York", opponent="The Righteous",
         stip="Texas Bullrope match, with Sammy Guevara", title="ROH World Tag Team Championship"),
    dict(result="W", date="2025-07-12", promo="AEW", type="tag", landmark=True,
         event="All In: Texas, Arlington", opponent="Daniel Garcia, Kyle Fletcher & Sammy Guevara",
         stip="Four-way for the title Adam Cole vacated. A flash pin on Garcia, at 56",
         title="AEW TNT Championship"),
    dict(result="L", date="2025-07-31", promo="AEW", landmark=True,
         event="Collision, Chicago", opponent="Kyle Fletcher",
         stip="Chicago Street Fight. His most recent match as of November 9, 2026",
         title="AEW TNT Championship"),
]

DATA = dict(
    slug="goldust",
    name="Goldust",
    realname="Dustin Patrick Runnels",
    epithet="The Bizarre One",
    hook="Record & Titles",
    art="goldust",

    meta_desc=("Goldust and Dustin Rhodes on one page: three Intercontinental titles, two WCW US "
               "titles, tag gold with Booker T and Cody, the Double or Nothing classic and the 2025 "
               "TNT title. Full sourced record, titles and career."),
    og_desc=("Dustin Runnels, all of it: The Natural in WCW, Goldust in WWE, the five-star Double or "
             "Nothing match with Cody, and a TNT title at 56."),
    tw_desc="Goldust / Dustin Rhodes: 3 IC titles, 2 WCW US titles, tag gold in five promotions, TNT champ at 56.",

    debut_label="EST.",
    debut_year="1988",
    height_imp="6&#8242;6&#8243;",
    weight_lb="232",
    vitals_tagline="The Bizarre One",
    support_note="Read &middot; Watch &middot; Verify",
    sp_items=[
        dict(ic="WWE", title="Goldust on WWE.com", sub="Official profile and title history",
             tag="Visit", href="https://www.wwe.com/superstars/goldust"),
        dict(ic="PW", title="Second book in progress", sub="POST Wrestling, October 27, 2026",
             tag="Read", href="https://www.postwrestling.com/2026/10/27/dustin-rhodes-working-on-a-second-book-my-hands-were-tied-with-the-other-company/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Dustin_Rhodes"),
    ],

    hero_kick="The Natural &middot; Goldust &middot; three-time Intercontinental Champion &middot; AEW TNT Champion 2025",
    hero_tag="Born in Dallas, raised in Austin &middot; billed from Hollywood as Goldust &middot; "
             "<em>CWF &middot; WWF/WWE &middot; WCW &middot; TNA &middot; AEW &middot; ROH &middot; 1988&ndash;present</em>",
    now_label="NOW",
    now_bold="Recovering from double knee replacements",
    now_tail=(" &middot; last match July 31, 2025; under AEW contract and producing; told TPWW in June "
              "2026 he was &ldquo;very close&rdquo; to clearance and is writing a second book"),
    hstats=[
        dict(value="3", x=True, label="Intercontinental Titles"),
        dict(value="2", x=True, label="WCW US Titles"),
        dict(value="7", x=True, label="Hardcore Titles"),
        dict(value="1988", x=False, label="Pro Debut"),
    ],
    ghost_link="From The Natural to the gold paint and back",
    vlabel="Est. 1988 &middot; via Florida",
    mono="GD",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Goldust</b> is the best-known name of Dustin Runnels, and this page covers all of "
        "his names. Wrestle Lore has no separate Dustin Rhodes page, so the WCW years as "
        "&ldquo;The Natural,&rdquo; the AEW years under his own name, and the short-lived Seven "
        "and Black Reign characters all live here. He is the son of Dusty Rhodes and the "
        "half-brother of Cody Rhodes. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">Intercontinental Championship reigns, two in 1996 and one in 1999</span></span>'
        "The record in short: two WCW United States titles, WCW tag gold with Ricky Steamboat "
        "and Barry Windham, three Intercontinental Championship reigns, seven Hardcore reigns, "
        "the World Tag Team title with Booker T, two WWE Tag Team reigns with Cody, and, at 56, "
        "the AEW TNT Championship.",

        "One correction comes first. Wrestle Lore's old Goldust page listed a signature match "
        "against Booker T at WrestleMania X-Seven in 2001. That match never happened. "
        "WrestleMania X-Seven was April 1, 2001, and both men were in WCW at the time. Dustin "
        "wrestled on WCW's final pay-per-view, Greed, on March 18, 2001, and did not re-sign "
        "with the WWF until December 2001. He and Booker T became partners in 2002 and won the "
        "World Tag Team Championship at Armageddon that December. The old page's 76-54 record "
        "and finish percentages had no source either. They are gone, along with an unverified "
        "February 1996 title win over Razor Ramon.",

        "He debuted on September 13, 1988 in Florida, trained by his father, Steve Keirn and "
        "Harley Race. WCW made him &ldquo;The Natural&rdquo;: tag champion with Ricky Steamboat "
        "in November 1991, champion again with Barry Windham in 1992, and twice United States "
        "Champion in 1993, a year built on a long series with Rick Rude. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1995</span>'
        '<span class="pull-cap">fired by WCW in March, Goldust on WWF television by October</span></span>'
        "WCW fired him in 1995 for blading in a King of the Road match. By October he was "
        "Goldust, a gold-painted, film-quoting provocateur built to make 1990s crowds "
        "uncomfortable. He beat Razor Ramon for the Intercontinental title at the 1996 Royal "
        "Rumble, the night Marlena debuted, and lost to Roddy Piper in the Hollywood Backlot "
        "Brawl at WrestleMania XII.",

        "The character outlived several departures. He left in 1999, tried the Seven gimmick in "
        "WCW, came back in 2002 for seven Hardcore reigns and the Booker T team, and returned "
        "again in 2013 to win the WWE Tag Team Championship with Cody. Golden Truth with "
        "R-Truth followed in 2016. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5&#9733;</span>'
        '<span class="pull-cap">Dave Meltzer&rsquo;s grade for Cody vs. Dustin at Double or Nothing 2019</span></span>'
        "In 2019 he left WWE and lost to Cody at AEW's first pay-per-view, Double or Nothing, "
        "in a bloody brother-against-brother match that Dave Meltzer rated five stars. In AEW "
        "and ROH he won the ROH tag and six-man titles in 2024 and the TNT Championship on "
        "July 12, 2025. He lost it 19 days later and had both knees replaced. As of November "
        "9, 2026 he has not wrestled again, though he says a farewell run is coming.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NWA", "WWF", "WCW", "WWE", "AEW", "ROH"],
        promo_labels={"NWA": "Florida", "WWF": "WWF", "WCW": "WCW", "WWE": "WWE",
                      "AEW": "AEW", "ROH": "ROH"},
        stats=[
            ("3&times;", "Intercontinental"),
            ("2&times;", "WCW US"),
            ("7&times;", "Hardcore"),
            ("5&#9733;", "Double or Nothing 2019"),
            ("56", "Age at TNT title"),
            ("2025", "Most recent match"),
        ],
        lead=("Forty-seven documented bouts from 1988 to 2025. This is a highlight set, not a "
              "career count, and there is no win-loss total because none could be verified. "
              "Every title change with a sourced date is here, plus the pay-per-view matches "
              "that define each era. Two dates follow the title lists rather than the "
              "biography: the September 1992 tag win and the August 1993 US title win. The "
              "data file explains both. Filter by promotion or match type, sort by any "
              "column, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("Six matches the reputation rests on. Only one has a verified Wrestling "
                    "Observer grade: Meltzer's five stars for Double or Nothing 2019. The rest "
                    "carry a dash instead of a made-up number."),
    signature=[
        dict(rating="5.0", event="AEW Double or Nothing 2019", opponent="Cody Rhodes",
             stip="Brother vs. brother at AEW's first pay-per-view. PWI Match of the Year"),
        dict(rating="&mdash;", event="Royal Rumble 1996", opponent="Razor Ramon",
             stip="The first Intercontinental title, and Marlena's first night"),
        dict(rating="&mdash;", event="WrestleMania XII", opponent="Roddy Piper",
             stip="The Hollywood Backlot Brawl, from a parking lot to the ring"),
        dict(rating="&mdash;", event="Beach Blast 1993", opponent="Rick Rude",
             stip="30-minute Iron Man match for the vacant US title, a 1-1 draw"),
        dict(rating="&mdash;", event="Battleground 2013", opponent="Seth Rollins & Roman Reigns",
             stip="With Cody, the Rhodes family's jobs on the line"),
        dict(rating="&mdash;", event="AEW All In: Texas 2025", opponent="Garcia, Fletcher & Guevara",
             stip="A four-way for the TNT title, won at 56 in his home state"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "Intercontinental"),
            ("7&times;", "Hardcore"),
            ("8", "Tag reigns incl. six-man"),
            ("1&times;", "AEW TNT"),
        ],
        lead=("Every reign below is dated from a title-history list. Where WWE's official "
              "count of days differs from the list, both numbers are given. The eight tag "
              "reigns: two WCW World Tag, one WWF/WWE World Tag, two WWE Tag Team, ROH tag "
              "and six-man, and the 1991 WCW six-man title. The 1992 Windham reign also "
              "carried the NWA World Tag title."),
        rows=[
            dict(ic="IC", name="WWF Intercontinental Championship", count="3",
                 sub="January 21, 1996, Royal Rumble, Fresno, over Razor Ramon (71 days; WWE "
                     "counts 63) &middot; April 1, 1996, Raw, San Bernardino, over Savio Vega "
                     "after the title was held up (83 days), lost to Ahmed Johnson at King of the "
                     "Ring on June 23 &middot; March 29, 1999, Raw, over Road Dogg (14 days), lost "
                     "to The Godfather on April 12"),
            dict(ic="US", name="WCW United States Heavyweight Championship", count="2",
                 sub="January 11, 1993, over Ricky Steamboat (138 days; WWE lists 109), held up "
                     "May 29 after a disputed match with Rick Rude &middot; August 30, 1993, over "
                     "Rude for the vacant title (119 days), lost to Steve Austin at Starrcade on "
                     "December 27"),
            dict(ic="H", name="WWF/WWE Hardcore Championship", count="7",
                 sub="All in 2002 under the 24/7 rule: February 26 on SmackDown in Boston (13 "
                     "days, from Maven), then six house-show reigns of zero days between April 7 "
                     "and May 1, the last in Cologne, Germany. Wikipedia's biography says nine; "
                     "its infobox and the title list say seven"),
            dict(ic="WT", name="WCW World Tag Team Championship", count="2",
                 sub="With Ricky Steamboat, November 19, 1991, Clash of the Champions XVII, "
                     "over the Enforcers (58 days) &middot; with Barry Windham, September 1992, "
                     "over Steve Williams &amp; Terry Gordy (58 days), lost to Steamboat &amp; "
                     "Shane Douglas on November 18, 1992. The Windham win also carried the NWA "
                     "World Tag Team title, a reign the NWA does not recognize"),
            dict(ic="WT", name="World Tag Team Championship", count="1",
                 sub="With Booker T, December 15, 2002, Armageddon, in a four-way elimination "
                     "&middot; lost to William Regal &amp; Lance Storm on Raw, January 6, 2003"),
            dict(ic="TT", name="WWE Tag Team Championship", count="2",
                 sub="With Cody Rhodes, October 14, 2013, Raw, over Seth Rollins &amp; Roman "
                     "Reigns (104 days), lost to the New Age Outlaws at the 2014 Royal Rumble "
                     "Kickoff &middot; with Stardust, September 21, 2014, Night of Champions, over "
                     "the Usos (63 days), lost at Survivor Series to The Miz &amp; Damien Mizdow"),
            dict(ic="TNT", name="AEW TNT Championship", count="1",
                 sub="July 12, 2025, All In: Texas, Arlington, a four-way for the vacant title "
                     "&middot; lost to Kyle Fletcher in a Chicago Street Fight on July 31, 2025, "
                     "after 19 days"),
            dict(ic="ROH", name="ROH World Tag Team &amp; Six-Man Tag Team Championships", count="2",
                 sub="Sons of Texas. Six-man with Marshall and Ross Von Erich from July 27, 2024 "
                     "(398 days) &middot; tag with Sammy Guevara from August 17, 2024 (376 days), "
                     "including a Texas Bullrope defense at Final Battle. Both vacated August 28, "
                     "2025 for his knee surgery"),
            dict(ic="6M", name="WCW World Six-Man Tag Team Championship", count="1",
                 sub="With Big Josh and Tom Zenk, August 5, 1991, Worldwide taping, St. Joseph, "
                     "Missouri (64 days)"),
            dict(ic="FL", name="NWA Florida Heavyweight Championship", count="1",
                 sub="May 23, 1989, over Al Perez &middot; lost to Kendall Windham on June 27, "
                     "1989. He also held the PWF Florida tag title with Mike Graham that May"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="He was never a stable man. His career runs through partners: a father, a "
             "brother, a manager and a string of tag teams in six promotions.",
        cards=[
            dict(era="WCW &middot; 1991&ndash;92",
                 name="With Steamboat, then Windham",
                 members="Dustin Rhodes, Ricky Steamboat; then Barry Windham",
                 desc="Ricky Steamboat debuted in WCW as his surprise partner on November 19, "
                      "1991 and they won the tag titles that night. In 1992 he won them again "
                      "with Barry Windham, who turned on him after the November loss to "
                      "Steamboat and Shane Douglas."),
            dict(era="WWF &middot; 1996&ndash;97",
                 name="Goldust & Marlena",
                 members="Goldust, Marlena",
                 desc="Marlena, played by his then-wife Terri Runnels, debuted at the 1996 "
                      "Royal Rumble with a director's chair and a cigar. The pairing carried "
                      "the Helmsley feud and the Brian Pillman storyline in 1997. They split "
                      "that November."),
            dict(era="WWE &middot; 2002&ndash;03",
                 name="Booker T & Goldust",
                 members="Booker T, Goldust",
                 desc="A comedy team that won the World Tag Team Championship at Armageddon on "
                      "December 15, 2002 and lost it on January 6, 2003. Raw GM Eric Bischoff "
                      "split them on February 3, 2003."),
            dict(era="WWE &middot; 2013&ndash;14",
                 name="The Rhodes brothers",
                 members="Goldust, Cody Rhodes (later Stardust)",
                 desc="Built on a storyline firing. They beat The Shield at Battleground to save "
                      "the family's jobs, won the WWE Tag Team Championship eight days later, "
                      "and won it again in 2014 with Cody as Stardust."),
            dict(era="WWE &middot; 2016&ndash;17",
                 name="Golden Truth",
                 members="Goldust, R-Truth",
                 desc="A comedy team that beat Breezango at Money in the Bank 2016. It ended in "
                      "May 2017 when Goldust attacked R-Truth and turned heel."),
            dict(era="AEW / ROH &middot; 2024&ndash;25",
                 name="Sons of Texas",
                 members="Dustin Rhodes, Sammy Guevara; Marshall and Ross Von Erich",
                 desc="Two ROH title teams under one name: tag champions with Sammy Guevara and "
                      "six-man champions with the Von Erich brothers. Both reigns ran more than "
                      "a year and ended when he vacated for knee surgery."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Five names for one man. Dustin Rhodes is on this list because this page is "
             "his whole career; Wrestle Lore has no separate Dustin Rhodes page.",
        cards=[
            dict(mono="DR", era="1988&ndash;95 &middot; 1999&ndash;2005 &middot; 2019&ndash;",
                 name="Dustin Rhodes",
                 desc="\"The Natural\" in Florida, the WWF and WCW, with two US titles and two "
                      "WCW tag reigns. \"The American Nightmare\" in WCW from 1999 to 2001, "
                      "\"The Lone Star\" in TNA in 2004, and The Natural again in AEW since "
                      "2019."),
            dict(mono="GD", era="WWF/WWE &middot; 1995&ndash;2019", name="Goldust",
                 desc="Gold paint, a platinum wig, film quotes and deliberate discomfort. Three "
                      "Intercontinental titles, seven Hardcore reigns and three tag reigns, "
                      "across five separate WWE runs. He has since said, \"Goldust is "
                      "retired.\""),
            dict(mono="AF", era="WWF &middot; 1997&ndash;98", name="The Artist Formerly Known As Goldust",
                 desc="A heel reinvention from December 1997, managed by Luna Vachon, that "
                      "spun off parody looks like \"Chynadust\" and \"Vaderdust.\" Lost a "
                      "mixed tag to Marc Mero and Sable at WrestleMania XIV."),
            dict(mono="7", era="WCW &middot; November 1999", name="Seven",
                 desc="Face-painted, black-cloaked, modeled on the Strangers from Dark City. "
                      "One vignette showed him outside a child's bedroom window, Turner "
                      "Standards and Practices objected, and he dropped the act in a worked "
                      "shoot."),
            dict(mono="BR", era="TNA &middot; 2007&ndash;08", name="Black Reign",
                 desc="A dark character aligned with Christian Cage from July 15, 2007. "
                      "Released after a January 6, 2008 loss to Kaz and months of inactivity."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Thirty-eight years, six major companies, and at least five returns to WWE.",
        rows=[
            dict(year="1988", title="Debut in Florida",
                 desc="Beats Bob Cook on September 13 for Championship Wrestling from Florida. "
                      "Joins Jim Crockett Promotions in December with Kendall Windham."),
            dict(year="1990", title="WWF with his father",
                 desc="Dark match April 24, TV debut September 21. Teams with Dusty Rhodes "
                      "against Ted DiBiase and Virgil at the 1991 Royal Rumble."),
            dict(year="1991", title="The Natural in WCW",
                 desc="Arrives in February. Six-man champion in August, World Tag champion with "
                      "Ricky Steamboat on November 19."),
            dict(year="1993", title="United States Champion",
                 desc="Wins the US title in January, fights Rick Rude to an Iron Man draw in "
                      "July, wins the vacant title back in August, and loses it to Steve Austin "
                      "at Starrcade on December 27."),
            dict(year="1995", title="Fired, then Goldust",
                 desc="WCW fires him for blading in the King of the Road match at Uncensored "
                      "in March. Debuts Goldust on WWF TV and beats Marty Jannetty at In Your "
                      "House 4 on October 22."),
            dict(year="1996", title="Intercontinental Champion",
                 desc="Beats Razor Ramon at the Royal Rumble on January 21 with Marlena at his "
                      "side. Loses to Roddy Piper at WrestleMania XII and the title to Ahmed "
                      "Johnson on June 23."),
            dict(year="1997", title="Marlena, Pillman, the Artist",
                 desc="Loses to Hunter Hearst Helmsley at WrestleMania 13, beats Brian Pillman "
                      "at SummerSlam, splits with Marlena in November and becomes The Artist "
                      "Formerly Known As Goldust in December."),
            dict(year="1999", title="Third IC title, then Seven",
                 desc="Wins the Intercontinental title from Road Dogg on March 29 and loses it "
                      "to The Godfather on April 12. Leaves in June. Seven appears on Nitro on "
                      "November 8 and is quickly dropped."),
            dict(year="2001", title="WCW's last pay-per-view",
                 desc="Teams with Dusty to beat Ric Flair and Jeff Jarrett at Greed on March "
                      "18. Takes a buyout in December and re-signs with the WWF."),
            dict(year="2002", title="Hardcore, then Booker T",
                 desc="Returns in the Royal Rumble on January 20. Seven Hardcore reigns between "
                      "February and May, then the World Tag Team title with Booker T at "
                      "Armageddon on December 15."),
            dict(year="2004", title="TNA, twice",
                 desc="Debuts in TNA on February 4, 2004 as The Lone Star and leaves in April "
                      "2005. Returns on July 15, 2007 as Black Reign and is released after a "
                      "January 2008 loss."),
            dict(year="2008", title="Back to WWE",
                 desc="Returns at Cyber Sunday on October 26. Moves to ECW in 2009, publishes "
                      "his autobiography in December 2010, and works as a producer from July "
                      "2011 until his May 2012 departure."),
            dict(year="2013", title="Brothers and champions",
                 desc="Returns in the Royal Rumble on January 27. With Cody, beats The Shield at "
                      "Battleground on October 6 and wins the WWE Tag Team Championship on "
                      "October 14."),
            dict(year="2014", title="With Stardust",
                 desc="Loses the titles on January 26, then wins them back with Cody as Stardust "
                      "at Night of Champions on September 21. Loses them at Survivor Series on "
                      "November 23."),
            dict(year="2016", title="Golden Truth",
                 desc="Teams with R-Truth and beats Breezango at Money in the Bank on June 19. "
                      "Turns on him in May 2017."),
            dict(year="2019", title="AEW and the Cody match",
                 desc="His WWE contract expires in March. Loses to Cody at Double or Nothing on "
                      "May 25 in a five-star match, then signs a multi-year deal as wrestler and "
                      "coach."),
            dict(year="2024", title="Sons of Texas",
                 desc="Wins the ROH six-man title on July 27 and the ROH tag title on August "
                      "17. Launches the Rhodes Wrestling Association in Leander, Texas."),
            dict(year="2025", title="TNT Champion at 56",
                 desc="Wins the vacant TNT title at All In: Texas on July 12 and loses it to Kyle "
                      "Fletcher on July 31. Has both knees replaced and vacates his ROH titles "
                      "on August 28."),
            dict(year="2026", title="The comeback that has not happened yet",
                 desc="Says in March he will be back in weeks, in June that he is close to "
                      "clearance, in July that a \"One Last Ride\" is coming. No match is "
                      "reported as of November 9. In October he says he is writing a second "
                      "book."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who he fought, and who he fought for.",
        cards=[
            dict(name="Cody Rhodes", slug="cody-rhodes",
                 desc="Half-brother, partner and opponent. Two WWE Tag Team reigns in 2013 and "
                      "2014, one with Cody as Stardust. Then Double or Nothing 2019: Cody won in "
                      "22:30, both men bled, and Meltzer gave it five stars. PWI named it Match "
                      "of the Year."),
            dict(name="Razor Ramon", slug="razor-ramon",
                 desc="Goldust lost a dark match to Razor in August 1995, then beat him for the "
                      "Intercontinental title at the 1996 Royal Rumble. The WrestleMania XII "
                      "rematch was cancelled when Razor was suspended."),
            dict(name="Rick Rude", slug="rick-rude",
                 desc="The 1993 US title series: an Iron Man draw at Beach Blast, a held-up "
                      "title and a rematch Dustin won. The longest sustained program of his "
                      "WCW years."),
            dict(name="Roddy Piper", slug="roddy-piper",
                 desc="Piper replaced the suspended Razor at WrestleMania XII and won the "
                      "Hollywood Backlot Brawl by stripping Goldust to his lingerie. Runnels "
                      "said in 2018 that the lingerie was his idea."),
            dict(name="Brian Pillman", slug="brian-pillman",
                 desc="Goldust won at SummerSlam 1997 and Pillman had to wear a dress. Pillman "
                      "won at Ground Zero and took Marlena for 30 days. Pillman died on October "
                      "5, 1997, with the story unfinished."),
            dict(name="Hunter Hearst Helmsley", slug="triple-h",
                 desc="The 1997 feud over Marlena that brought Chyna to television. Helmsley "
                      "won at the Royal Rumble, WrestleMania 13 and In Your House 14."),
            dict(name="Steve Austin", slug="stone-cold-steve-austin",
                 desc="Took the US title from Dustin at Starrcade 1993 in a two-out-of-three "
                      "falls match, with a roll-up and a handful of tights."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="Books, films, games, and one indie promotion of his own.",
        rows=[
            dict(when="2010", title="Cross Rhodes: Goldust, Out of the Darkness", kind="Book",
                 desc="His autobiography with Mark Vancil, from Gallery Books, released in "
                      "December 2010."),
            dict(when="2026&ndash;", title="Second book (in progress)", kind="Book",
                 desc="Announced on X in October 2026. He says it goes deeper than the first "
                      "and that his hands were tied with \"the other company\" last time."),
            dict(when="2014&ndash;20", title="Film work", kind="Film",
                 desc="Meet Me There (2014), The Murders of Brandywine Theater (2015), Scare "
                      "Package (2019) and Copper Bill (2020)."),
            dict(when="2016", title="Scooby-Doo! and WWE: Curse of the Speed Demon", kind="Film",
                 desc="Voices Goldust in the animated WWE crossover."),
            dict(when="2020&ndash;21", title="Misanthrope &middot; Rhodes To The Top", kind="TV",
                 desc="A role in Misanthrope (2020) and an appearance in Rhodes To The Top, the "
                      "2021 TNT reality series about Cody and Brandi Rhodes."),
            dict(when="1994&ndash;2023", title="Video games", kind="Game",
                 desc="WCW: The Main Event (1994) as Dustin Rhodes; Goldust from WWF In Your "
                      "House (1996) through WWE 2K19; AEW Fight Forever (2023)."),
            dict(when="2003", title="The Howard Stern Show", kind="Radio",
                 desc="An in-character appearance in March 2003, during the stutter angle."),
            dict(when="2013", title="Black Moth Super Rainbow, \"Hairspray Heart\"", kind="Music",
                 desc="Appears as Goldust in the band's music video."),
            dict(when="2024&ndash;", title="Rhodes Wrestling Association", kind="Promotion",
                 desc="His own promotion in Leander, Texas, announced in September 2024 with a "
                      "first show set for November 21."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("8", "Tag reigns incl. six-man"),
            ("5&#9733;", "At age 50"),
            ("56", "TNT champion"),
        ],
        rows=[
            dict(name="Tag gold in six title lineages",
                 sub="WCW World Tag (twice), NWA World Tag, WWF World Tag, WWE Tag (twice), ROH "
                     "World Tag and ROH Six-Man, plus the WCW Six-Man title in 1991."),
            dict(name="A five-star match at 50",
                 sub="Double or Nothing, May 25, 2019, against Cody. Dave Meltzer rated it five "
                     "stars and Pro Wrestling Illustrated named it Match of the Year."),
            dict(name="TNT Champion at 56",
                 sub="Won the vacant AEW TNT Championship at All In: Texas on July 12, 2025, "
                     "nearly 37 years after his debut. AEW noted it came after three matches in 24 "
                     "hours."),
            dict(name="Three Intercontinental reigns",
                 sub="Two in 1996, one in 1999. The first came at the 1996 Royal Rumble, three "
                     "months after Goldust's TV debut."),
            dict(name="Seven Hardcore reigns in nine weeks",
                 sub="February 26 to May 1, 2002, all but one at house shows under the 24/7 "
                     "rule."),
            dict(name="Bigelow's last WWF opponent",
                 sub="Beat Bam Bam Bigelow at Survivor Series 1995, Bigelow's final WWF match."),
            dict(name="On WCW's final pay-per-view",
                 sub="Teamed with his father to beat Ric Flair and Jeff Jarrett at Greed, March "
                     "18, 2001."),
        ],
        footnote=("No win-loss total appears on this page; none was verified. Wikipedia lists a "
                  "PWI Comeback of the Year award, but gives 2013 in one place and 2014 in "
                  "another, so it is left out of the feats list."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Goldust profile", href="https://www.wwe.com/superstars/goldust"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Dustin_Rhodes"),
        dict(k="POST Wrestling", v="TNT title win, July 12, 2025",
             href="https://www.postwrestling.com/2025/07/12/dustin-rhodes-wins-vacated-tnt-championship-at-aew-all-in-texas/"),
        dict(k="POST Wrestling", v="Second book, October 27, 2026",
             href="https://www.postwrestling.com/2026/10/27/dustin-rhodes-working-on-a-second-book-my-hands-were-tied-with-the-other-company/"),
        dict(k="TPWW", v="Recovery update, June 2026",
             href="https://www.tpww.net/2026/06/dustin-rhodes-provides-update-on-double-knee-replacement-surgery-and-return-plans-potential-retirement-match-plans/"),
        dict(k="WrestleZone", v="\"One Last Ride\" and the world title goal, July 2026",
             href="https://www.wrestlezone.com/news/1652178-dustin-rhodes-aew-in-ring-return-world-title-goal"),
        dict(k="Wikipedia", v="Intercontinental title history",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Intercontinental_Champions"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/goldust.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Goldust the same person as Dustin Rhodes?",
            a="Yes. Both are <b>Dustin Runnels</b>, the son of Dusty Rhodes. He wrestled as "
              "Dustin Rhodes in WCW from 1991 to 1995, became Goldust in the WWF in 1995, went "
              "back to Dustin Rhodes in WCW and TNA, and has used Dustin Rhodes in AEW since "
              "2019. This page covers the whole career.",
            q_ld="Is Goldust the same person as Dustin Rhodes?",
            a_ld="Yes. Goldust and Dustin Rhodes are both Dustin Runnels, the son of Dusty Rhodes. "
                 "He wrestled as Dustin Rhodes in WCW from 1991 to 1995, became Goldust in the "
                 "WWF in 1995, and has wrestled as Dustin Rhodes in AEW since 2019."),
        dict(
            q="Is Dustin Rhodes still wrestling?",
            a="He is still under AEW contract, but he has not wrestled since losing the TNT "
              "Championship to Kyle Fletcher on <b>July 31, 2025</b>. He had both knees replaced "
              "that August. In June 2026 he said he was &ldquo;very close&rdquo; to being "
              "cleared, and in July he promised a &ldquo;One Last Ride.&rdquo; As of November 9, "
              "2026 no return match has been reported. He works as an AEW producer in the "
              "meantime.",
            q_ld="Is Dustin Rhodes (Goldust) still wrestling?",
            a_ld="Dustin Rhodes is under contract with AEW but has not wrestled since losing the "
                 "TNT Championship to Kyle Fletcher on July 31, 2025. He had double knee "
                 "replacement surgery in August 2025, said in June 2026 he was very close to "
                 "being cleared, and as of November 9, 2026 no return match had been reported."),
        dict(
            q="Did Goldust wrestle Booker T at WrestleMania X-Seven?",
            a="No. An earlier version of this page said so, and it was wrong. WrestleMania "
              "X-Seven was April 1, 2001, and both men were in WCW then. Dustin wrestled at WCW "
              "Greed on March 18, 2001 and did not re-sign with the WWF until December. He and "
              "Booker T teamed in 2002 and won the World Tag Team Championship at "
              "<b>Armageddon on December 15, 2002</b>.",
            q_ld="Did Goldust wrestle Booker T at WrestleMania X-Seven?",
            a_ld="No. WrestleMania X-Seven took place on April 1, 2001, when both Goldust (as "
                 "Dustin Rhodes) and Booker T were in WCW. Goldust and Booker T were partners in "
                 "2002 and won the World Tag Team Championship at Armageddon on December 15, "
                 "2002."),
        dict(
            q="Are Goldust and Cody Rhodes brothers?",
            a="Half-brothers. Both are sons of Dusty Rhodes; Dustin's mother is Dusty's first "
              "wife, Sandra. They won the WWE Tag Team Championship together twice, in 2013 and "
              "2014, and faced each other at AEW Double or Nothing in 2019.",
            q_ld="Are Goldust and Cody Rhodes brothers?",
            a_ld="Goldust (Dustin Rhodes) and Cody Rhodes are half-brothers, both sons of Dusty "
                 "Rhodes. They won the WWE Tag Team Championship together in 2013 and 2014 and "
                 "wrestled each other at AEW Double or Nothing on May 25, 2019."),
        dict(
            q="How many times was Goldust Intercontinental Champion?",
            a="Three. He beat Razor Ramon at the <b>1996 Royal Rumble</b>, won the title back "
              "from Savio Vega on April 1, 1996 after it was held up, and beat Road Dogg on Raw "
              "on March 29, 1999. The third reign lasted 14 days before The Godfather took it.",
            q_ld="How many times was Goldust Intercontinental Champion?",
            a_ld="Goldust was Intercontinental Champion three times: from the 1996 Royal Rumble "
                 "(over Razor Ramon), from April 1, 1996 (over Savio Vega, after the title was "
                 "held up), and from March 29, 1999 (over Road Dogg)."),
        dict(
            q="What happened in Cody vs. Dustin Rhodes at Double or Nothing 2019?",
            a="Cody won in 22:30 with a second Cross Rhodes at AEW's first pay-per-view, at the "
              "MGM Grand Garden Arena on <b>May 25, 2019</b>. Both men bled heavily. Dave Meltzer "
              "rated it five stars, and Pro Wrestling Illustrated named it Match of the Year.",
            q_ld="What happened in Cody vs. Dustin Rhodes at AEW Double or Nothing 2019?",
            a_ld="Cody Rhodes defeated Dustin Rhodes in 22:30 at AEW Double or Nothing on May 25, "
                 "2019. Dave Meltzer of the Wrestling Observer rated the match five stars and Pro "
                 "Wrestling Illustrated named it Match of the Year."),
        dict(
            q="What was Seven?",
            a="A WCW character from <b>November 1999</b>: face paint and a black cloak, "
              "modeled on the Strangers in the film Dark City. A vignette showed him outside a "
              "child's bedroom window. Turner's Standards and Practices department worried it "
              "read as child abduction, and the character was dropped. He took off the costume "
              "in a worked shoot and became &ldquo;The American Nightmare&rdquo; Dustin Rhodes.",
            q_ld="What was Dustin Rhodes's Seven character?",
            a_ld="Seven was a face-painted WCW character introduced on Nitro on November 8, "
                 "1999, based on the Strangers from the film Dark City. It was dropped after "
                 "Turner Standards and Practices raised concerns, and Dustin Rhodes abandoned "
                 "the costume in a worked shoot."),
        dict(
            q="Who was Marlena?",
            a="Goldust's on-screen manager from the <b>1996 Royal Rumble</b> to November 1997, "
              "played by his then-wife, Terri Runnels. She was at ringside for his first "
              "Intercontinental title win and at the center of the 1997 storylines with Hunter "
              "Hearst Helmsley and Brian Pillman.",
            q_ld="Who was Marlena in WWE?",
            a_ld="Marlena was Goldust's on-screen manager from the 1996 Royal Rumble to November "
                 "1997, played by his then-wife Terri Runnels. She debuted the night Goldust "
                 "won his first Intercontinental Championship."),
        dict(
            q="Why did WCW fire Dustin Rhodes in 1995?",
            a="For blading. His King of the Road match with the Blacktop Bully, aired at "
              "Uncensored on <b>March 19, 1995</b>, was fought in a moving truck trailer and "
              "taped days earlier. WCW had a no-blood policy, and both men were fired for "
              "cutting themselves. By October he was Goldust in the WWF.",
            q_ld="Why did WCW fire Dustin Rhodes in 1995?",
            a_ld="WCW fired Dustin Rhodes and the Blacktop Bully for blading during their King "
                 "of the Road match, taped days before it aired at Uncensored on March 19, 1995, "
                 "in violation of WCW's no-blood policy."),
        dict(
            q="What titles has Dustin Rhodes won in AEW and ROH?",
            a="Three. The <b>ROH World Six-Man Tag Team Championship</b> with Marshall and Ross "
              "Von Erich (July 27, 2024), the <b>ROH World Tag Team Championship</b> with Sammy "
              "Guevara (August 17, 2024), both as the Sons of Texas, and the <b>AEW TNT "
              "Championship</b> at All In: Texas on July 12, 2025. He vacated both ROH titles on "
              "August 28, 2025 for knee surgery.",
            q_ld="What titles has Dustin Rhodes won in AEW and ROH?",
            a_ld="Dustin Rhodes won the ROH World Six-Man Tag Team Championship with Marshall and "
                 "Ross Von Erich on July 27, 2024, the ROH World Tag Team Championship with Sammy "
                 "Guevara on August 17, 2024, and the AEW TNT Championship at All In: Texas on "
                 "July 12, 2025. He vacated the ROH titles on August 28, 2025 for double knee "
                 "replacement surgery."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Dustin Patrick Runnels",
             sub="Wikipedia's lead also gives a birth name of Virgil Riley Runnels III (single source)"),
        dict(label="Born", value="April 11, 1969",
             sub="Dallas, Texas, per Wikipedia &middot; raised in Austin &middot; age 57"),
        dict(label="Billed from", value="Austin, Texas",
             sub="Hollywood, California as Goldust, per WWE.com"),
        dict(label="Height", value="6&#8242;6&#8243;", sub="198 cm, billed"),
        dict(label="Weight", value="232 lb", sub="105 kg, billed, per WWE.com"),
        dict(label="Debut", value="September 13, 1988", sub="def. Bob Cook, Championship Wrestling from Florida"),
        dict(label="Trained by", value="Dusty Rhodes &middot; Steve Keirn &middot; Harley Race"),
        dict(label="Family", value="Son of Dusty Rhodes", sub="half-brother of Cody Rhodes"),
        dict(label="Finishers", value="Final Cut &middot; Curtain Call &middot; Final Reckoning",
             sub="running bulldog throughout; Shattered Dreams as a signature"),
        dict(label="Last match", value="July 31, 2025",
             sub="L, Kyle Fletcher, Chicago Street Fight, AEW Collision (TNT title)"),
        dict(label="Status", value="AEW, injured",
             sub="double knee replacements, August 2025 &middot; producer &middot; as of November 9, 2026"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1969-04-11",
    bornplace="Dallas, Texas, United States",
    nationality="United States",
    height_cm=198,
    weight_kg=105,
    ld=dict(
        alternateName=["Dustin Rhodes", "Dustin Runnels", "Dustin Patrick Runnels",
                       "The Natural", "The Artist Formerly Known As Goldust", "Seven",
                       "Black Reign", "The Bizarre One", "The American Nightmare"],
        award=["WWF Intercontinental Championship (3 reigns, 1996-1999)",
               "WCW United States Heavyweight Championship (2 reigns, 1993)",
               "WWF/WWE Hardcore Championship (7 reigns, 2002)",
               "WCW World Tag Team Championship (2 reigns, with Ricky Steamboat and Barry Windham)",
               "World Tag Team Championship (1 reign, with Booker T, 2002)",
               "WWE Tag Team Championship (2 reigns, with Cody Rhodes / Stardust, 2013-2014)",
               "AEW TNT Championship (1 reign, 2025)",
               "ROH World Tag Team Championship (1 reign, with Sammy Guevara, 2024-2025)",
               "ROH World Six-Man Tag Team Championship (1 reign, with Marshall and Ross Von Erich, 2024-2025)",
               "WCW World Six-Man Tag Team Championship (1 reign, 1991)",
               "Pro Wrestling Illustrated Match of the Year (2019, vs. Cody)"],
        knowsAbout=["Professional wrestling", "WWE", "WCW", "AEW", "Ring of Honor",
                    "Character work in professional wrestling", "Tag team wrestling"],
        description="Goldust is the best-known ring name of Dustin Runnels (Dustin Rhodes), an "
                    "American professional wrestler born April 11, 1969, the son of Dusty Rhodes "
                    "and half-brother of Cody Rhodes. He was a two-time WCW United States "
                    "Champion as Dustin Rhodes, a three-time WWF Intercontinental Champion and "
                    "seven-time Hardcore Champion as Goldust, and won tag titles with Ricky "
                    "Steamboat, Barry Windham, Booker T, Cody Rhodes and Sammy Guevara. In AEW "
                    "his 2019 Double or Nothing match with Cody received five stars from Dave "
                    "Meltzer, and he won the TNT Championship on July 12, 2025.",
        sameAs=["https://en.wikipedia.org/wiki/Dustin_Rhodes",
                "https://www.wwe.com/superstars/goldust"],
    ),
)
