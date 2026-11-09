# -*- coding: utf-8 -*-
"""Junkyard Dog - dossier data.

Compiled November 9, 2026, from data/junkyard-dog.md (every fact there carries a
URL). Sylvester Ritter died on June 2, 1998. The page states the date and the
cause as WWE.com and the AP reported it (a single-car accident near Forest,
Mississippi). Wikipedia's June 1 date is flagged in the .md and in the tape.
Status fields describe legacy only: the 2004 Hall of Fame and later tributes.

Deliberate omissions:
  * No career win-loss total. None was verified.
  * No Signature section. No star rating for any JYD match was verified.
  * No social links. He died in 1998.
  * No video games row. The only WWE 2K26 listing found is a fan database.
  * Undated bouts (the Mid-South loser-leaves-town loss to DiBiase, the win over
    Nick Bockwinkel, his Clash IV debut) are in the prose, not the table.
  * The walk-out band has no Spotify player. No track id was verified, so it
    ships links only.
"""

ROWS = [
    # ---- Mid-South
    dict(result="W", date="1980-04", promo="MSW", type="tag",
         event="Mid-South", opponent="The Fabulous Freebirds",
         stip="With Buck Robley; his first Mid-South Tag Team title", title="Mid-South Tag Team"),
    dict(result="W", date="1980-08-02", promo="MSW", landmark=True,
         event="Louisiana Superdome", opponent="Michael Hayes",
         stip="Steel cage dog collar match, his return after the blinding angle", title=""),
    dict(result="W", date="1980-11-04", promo="MSW", type="tag",
         event="Riverside Centroplex, Baton Rouge", opponent="Michael Hayes & Terry Gordy",
         stip="With Bill Watts; lights-out no-DQ match", title=""),
    dict(result="L", date="1982-06-23", promo="MSW", landmark=True,
         event="Mid-South, Shreveport", opponent="Ted DiBiase",
         stip="Loses the title two days into his first reign, after DiBiase's turn",
         title="North American Heavyweight"),
    dict(result="W", date="1982-11-25", promo="MSW", landmark=True,
         event="Mid-South, New Orleans", opponent="Ted DiBiase",
         stip="Title change won by the masked Stagger Lee", title="North American Heavyweight"),
    dict(result="W", date="1983-04-16", promo="MSW",
         event="Mid-South, New Orleans", opponent="Mr. Olympia",
         stip="Rematch after Olympia's tournament win was reversed; third reign",
         title="North American Heavyweight"),
    dict(result="L", date="1983-07-16", promo="MSW",
         event="Mid-South", opponent="Butch Reed",
         stip="Title change after 91 days", title="North American Heavyweight"),
    dict(result="W", date="1983-10-26", promo="MSW",
         event="Mid-South, Shreveport", opponent="Butch Reed",
         stip="Dusty Rhodes as special referee; fourth reign", title="North American Heavyweight"),
    dict(result="L", date="1984-03-12", promo="MSW",
         event="Mid-South", opponent="Mr. Wrestling II",
         stip="Title change after 138 days", title="North American Heavyweight"),
    # ---- WWF
    dict(result="W", date="1985-03-31", promo="WWF", landmark=True,
         event="WrestleMania I", opponent="Greg Valentine",
         stip="Countout; Valentine walked out and kept the belt", title="WWF Intercontinental"),
    dict(result="L", date="1985-07-08", promo="WWF",
         event="King of the Ring 1985, Foxborough", opponent="Don Muraco",
         stip="First round of the first King of the Ring, a non-televised show", title=""),
    dict(result="W", date="1985-11-07", promo="WWF",
         event="The Wrestling Classic", opponent="The Iron Sheik",
         stip="First round, headbutt, 3:25", title=""),
    dict(result="W", date="1985-11-07", promo="WWF",
         event="The Wrestling Classic", opponent="Moondog Spot",
         stip="Headbutt, 0:45; with no referee, he counted the three himself", title=""),
    dict(result="W", date="1985-11-07", promo="WWF", landmark=True,
         event="The Wrestling Classic", opponent="Randy Savage",
         stip="Tournament final, countout, 9:00", title="Wrestling Classic"),
    dict(result="L", date="1986-04-07", promo="WWF", type="tag", landmark=True,
         event="WrestleMania 2, Los Angeles", opponent="Terry Funk & Hoss Funk",
         stip="With Tito Santana; Jimmy Hart's megaphone", title=""),
    dict(result="L", date="1987-03-29", promo="WWF", landmark=True,
         event="WrestleMania III", opponent="Harley Race",
         stip="Loser must bow to the winner", title=""),
    dict(result="L", date="1988-01-24", promo="WWF",
         event="Royal Rumble", opponent="The 1988 Rumble field",
         stip="Eliminated by Dino Bravo", title=""),
    dict(result="L", date="1988-08-29", promo="WWF",
         event="SummerSlam", opponent="Rick Rude",
         stip="Disqualification after Jake Roberts attacked Rude", title=""),
    dict(result="L", date="1988-10-16", promo="WWF", type="tag",
         event="Rome", opponent="Akeem & Harley Race",
         stip="With Brian Blair; his last WWF match", title=""),
    # ---- WCW
    dict(result="W", date="1989-04-02", promo="WCW",
         event="Clash of the Champions VI", opponent="Butch Reed",
         stip="Singles", title=""),
    dict(result="W", date="1990-06-13", promo="WCW", landmark=True,
         event="Clash of the Champions XI", opponent="Ric Flair",
         stip="Disqualification; no title change", title="NWA World Heavyweight"),
    dict(result="W", date="1990-11-24", promo="WCW",
         event="WCW house show", opponent="The Iron Sheik",
         stip="Singles", title=""),
    dict(result="W", date="1991-02-17", promo="WCW", type="tag", landmark=True,
         event="House show, Atlanta", opponent="Buddy Landel, Dutch Mantel & Dr. X",
         stip="With Ricky Morton and Tommy Rich; the title's first reign",
         title="WCW World Six-Man Tag Team"),
    dict(result="L", date="1991-06-03", promo="WCW", type="tag",
         event="Birmingham, Alabama", opponent="The Fabulous Freebirds",
         stip="Badstreet, Jimmy Garvin and Michael Hayes end a 106-day reign",
         title="WCW World Six-Man Tag Team"),
]

DATA = dict(
    slug="junkyard-dog",
    name="Junkyard Dog",
    realname="Sylvester Ritter",
    epithet="JYD",
    hook="Record, Titles & the Thump",
    art="junkyard-dog",

    meta_desc=("Junkyard Dog: Fayetteville State football, Bill Watts' Mid-South star, the "
               "Freebirds and Ted DiBiase feuds, the 1985 Wrestling Classic winner, WrestleMania "
               "I, 2 and III, WCW six-man champion and 2004 WWE Hall of Famer. Full sourced record."),
    og_desc=("JYD: the dog collar match in the Superdome, Stagger Lee, Grab Them Cakes, the "
             "Wrestling Classic and the Hall of Fame, all sourced."),
    tw_desc="Junkyard Dog: the biggest star in New Orleans, then a WWF pay-per-view tournament winner.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1977",
    height_imp="6&#8242;3&#8243;",
    weight_lb="280",
    vitals_tagline="Thump",
    support_note="Merch &middot; Watch &middot; Read",
    sp_items=[
        dict(ic="$", title="Legends Merch", sub="WWE Shop", tag="Shop",
             href="https://shop.wwe.com/"),
        dict(ic="DS", title="Dark Side of the Ring", sub="Season 4, Episode 5", tag="Review",
             href="https://www.postwrestling.com/2023/06/29/dark-side-of-the-ring-the-junkyard-dog-review-double-shot/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/junkyarddog"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2004 &middot; Wrestling Classic 1985 &middot; the King of New Orleans",
    hero_tag="Wadesboro, North Carolina &middot; billed from Charlotte &middot; <em>Stampede &middot; "
             "Mid-South &middot; WWF &middot; WCW &middot; 1977&ndash;1990s</em>",
    now_label="LEGACY",
    now_bold="WWE Hall of Fame, Class of 2004",
    now_tail=(" &middot; died June 2, 1998, at 45, in a single-car accident in Mississippi; "
              "inducted by Ernie Ladd, with his daughter LaToya accepting"),
    hstats=[
        dict(value="8",    x=True,  label="Mid-South Tag Titles"),
        dict(value="4",    x=True,  label="N. American Reigns"),
        dict(value="1985", x=False, label="Wrestling Classic"),
        dict(value="2004", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From Fayetteville State to the Superdome",
    vlabel="Est. 1977 &middot; Wadesboro, North Carolina",
    mono="JYD",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Junkyard Dog</b> was the biggest wrestling star New Orleans ever had. Bill Watts gave "
        "Sylvester Ritter the name in Mid-South in September 1979, borrowing the idea from Jim "
        "Croce's &ldquo;Bad, Bad Leroy Brown.&rdquo; Within two years a survey of New Orleans "
        "schoolchildren ranked him above Archie Manning and Pete Maravich as the local sports star "
        "they most wanted to meet. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">8&times;</span>'
        '<span class="pull-cap">Mid-South Tag Team Championship reigns, with six different partners</span></span>'
        "He came out to Queen's &ldquo;Another One Bites the Dust&rdquo; and George Clinton's "
        "&ldquo;Atomic Dog.&rdquo; He bodyslammed men far bigger than he was and finished them "
        "with a powerslam he called the Thump, a word he wore on his trunks.",

        "Ritter was born in Wadesboro, North Carolina, on December 13, 1952. He was twice an "
        "honorable mention All-American in football at Fayetteville State and graduated in 1975 "
        "with a political science degree. The Green Bay Packers signed him in April 1976. A knee "
        "injury put him on injured reserve, and the team waived him that October. He debuted in "
        "Tennessee in 1977 and wrestled as Big Daddy Ritter in Stampede, where he held the North "
        "American title twice. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4&times;</span>'
        '<span class="pull-cap">Mid-South North American Heavyweight reigns, 1982&ndash;1984, one of them under a mask</span></span>'
        "In Mid-South, Michael Hayes of the Fabulous Freebirds blinded him with hair-removal "
        "cream in June 1980. JYD came back on August 2 and beat Hayes in a steel cage dog collar "
        "match at the Louisiana Superdome. In 1982 his friend Ted DiBiase turned on him, took his "
        "North American title and beat him in a loser-leaves-town match with a loaded glove. A "
        "masked man called Stagger Lee then appeared and took the belt from DiBiase. The Observer "
        "named it Feud of the Year.",

        "He reached the WWF in the summer of 1984 and sang his own theme, &ldquo;Grab Them "
        "Cakes,&rdquo; on The Wrestling Album. He beat Greg Valentine by countout at the first "
        "WrestleMania, though Valentine kept the Intercontinental title by walking out. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">wins on November 7, 1985 to take the Wrestling Classic, the WWF&rsquo;s second pay-per-view</span></span>'
        "He lost to Don Muraco in the first round of the first King of the Ring, a non-televised "
        "show in Foxborough. Four months later he won the Wrestling Classic, beating The Iron "
        "Sheik, Moondog Spot and Randy Savage in one night. At WrestleMania 2 he and Tito Santana "
        "lost to Terry and Hoss Funk, and at WrestleMania III he lost to Harley Race. In WCW he "
        "beat Ric Flair by disqualification at Clash of the Champions XI on June 13, 1990, and "
        "won the WCW World Six-Man Tag Team Championship with Ricky Morton and Tommy Rich on "
        "February 17, 1991.",

        "Junkyard Dog died on June 2, 1998, at 45, in a single-car accident on an interstate near "
        "Forest, Mississippi. He was driving home from his daughter LaToya's high school "
        "graduation in North Carolina. Wikipedia gives the date as June 1; WWE.com and the "
        "Associated Press account point to June 2. The WWF aired a tribute on Raw on June 8. In "
        "2004 Ernie Ladd inducted him into the WWE Hall of Fame, and LaToya accepted for him.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["MSW", "WWF", "WCW"],
        promo_labels={"MSW": "Mid-South", "WWF": "WWF", "WCW": "WCW"},
        stats=[
            ("4&times;", "N. American reigns"),
            ("8&times;", "Mid-South Tag titles"),
            ("1985",     "Wrestling Classic"),
            ("3",        "WrestleManias"),
            ("106",      "Day six-man reign"),
            ("2004",     "Hall of Fame"),
        ],
        lead=("Twenty-four documented bouts and title changes from 1980 to 1991, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none was "
              "verified. The Stagger Lee title win is listed under JYD because the title history "
              "counts it as his reign. Filter by promotion or match type, tap a column header to "
              "sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "WWE titles"),
            ("4&times;", "N. American (Mid-South)"),
            ("8&times;", "Mid-South Tag Team"),
            ("2004",     "Hall of Fame"),
        ],
        lead=("WWE.com notes that he never won a WWE championship. His belts came from Bill Watts' "
              "territory, Stampede and WCW."),
        rows=[
            dict(ic="NA", name="Mid-South North American Heavyweight Championship", count="4",
                 sub="June 21, 1982, lost to Ted DiBiase two days later &middot; November 25, 1982 as "
                     "Stagger Lee, vacated February 1983 &middot; April 16, 1983 over Mr. Olympia, lost "
                     "to Butch Reed July 16 &middot; October 26, 1983 over Reed, lost to Mr. Wrestling "
                     "II March 12, 1984"),
            dict(ic="T", name="Mid-South Tag Team Championship", count="8",
                 sub="With Buck Robley, Terry Orndorff, Killer Karl Kox, Dick Murdoch (three times), "
                     "Mike George and Mr. Olympia &middot; first won April 1980 with Robley over the "
                     "Fabulous Freebirds"),
            dict(ic="LA", name="Mid-South Louisiana Championship", count="3",
                 sub="Three reigns; dates not published in the sources consulted"),
            dict(ic="ST", name="Stampede North American Heavyweight Championship", count="2",
                 sub="1978, as Big Daddy Ritter"),
            dict(ic="6", name="WCW World Six-Man Tag Team Championship", count="1",
                 sub="With Ricky Morton and Tommy Rich &middot; February 17, 1991, Atlanta, the "
                     "title&rsquo;s first reign &middot; lost to the Fabulous Freebirds June 3, 1991 "
                     "&middot; 106 days"),
            dict(ic="WC", name="The Wrestling Classic", count="1",
                 sub="November 7, 1985, Rosemont Horizon &middot; beat The Iron Sheik, Moondog Spot "
                     "and Randy Savage"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2004 &middot; March 13, 2004, New York City &middot; inducted by Ernie "
                     "Ladd; daughter LaToya Ritter accepted"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Partners, from Watts himself to a six-man trio.",
        cards=[
            dict(era="Mid-South &middot; 1980",
                 name="JYD and Bill Watts",
                 members="Junkyard Dog, Bill Watts",
                 desc="The booker teamed with his star to end the Freebirds feud. They beat Michael "
                      "Hayes and Terry Gordy in a lights-out match in Baton Rouge on November 4, 1980."),
            dict(era="Mid-South &middot; 1980&ndash;1984",
                 name="Mid-South tag champions",
                 members="With Buck Robley, Terry Orndorff, Killer Karl Kox, Dick Murdoch, Mike George, Mr. Olympia",
                 desc="Eight Mid-South Tag Team title reigns, three of them with Dick Murdoch."),
            dict(era="WCW &middot; 1990",
                 name="Dudes with Attitudes",
                 members="Sting, Paul Orndorff, El Gigante, Junkyard Dog",
                 desc="A short-lived WCW group in 1990, during his feud with Ric Flair."),
            dict(era="WCW &middot; 1991",
                 name="Six-man champions",
                 members="Junkyard Dog, Ricky Morton, Tommy Rich",
                 desc="The first holders of the WCW World Six-Man Tag Team Championship. They lost it "
                      "to the Fabulous Freebirds after 106 days."),
            dict(era="Louisiana &middot; 1990s",
                 name="The Dog Pound",
                 members="Led by Junkyard Dog",
                 desc="His stable on the Louisiana independent circuit after WCW."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names before the one that stuck, and a mask during it.",
        cards=[
            dict(mono="SR", era="Tennessee &middot; 1977", name="Sylvester Ritter",
                 desc="Debuted under his own name for NWA Tri-State, the CWA and Southeastern."),
            dict(mono="LR", era="NWA Mid America &middot; 1977", name="Leroy Rochester",
                 desc="His name for Nick Gulas's promotion late in 1977."),
            dict(mono="BD", era="Stampede &middot; 1978", name="Big Daddy Ritter",
                 desc="Two Stampede North American title reigns for Stu Hart, and a feud with Jake "
                      "Roberts."),
            dict(mono="JYD", era="Mid-South, WWF, WCW &middot; 1979&ndash;1990s", name="Junkyard Dog",
                 desc="Bill Watts' creation, after &ldquo;Bad, Bad Leroy Brown.&rdquo; The dog collar, "
                      "the headbutts and the Thump."),
            dict(mono="SL", era="Mid-South &middot; 1982&ndash;1983", name="Stagger Lee",
                 desc="The masked man who appeared while JYD was barred from town. He beat Ted "
                      "DiBiase for the North American title and vanished when the clause expired."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A Packers signing to the WWE Hall of Fame.",
        rows=[
            dict(year="1975", title="Fayetteville State graduate",
                 desc="Twice an honorable mention All-American in football; political science degree."),
            dict(year="1976", title="Green Bay Packers",
                 desc="Signs in April, injures a knee, goes on injured reserve and is waived in October."),
            dict(year="1977", title="Debut",
                 desc="Starts in Tennessee under his own name, then works as Leroy Rochester."),
            dict(year="1978", title="Big Daddy Ritter",
                 desc="Two Stampede North American title reigns in Calgary."),
            dict(year="1979", title="Becomes the Junkyard Dog",
                 desc="Bill Watts names him in Mid-South in September."),
            dict(year="1980", title="The Freebirds",
                 desc="Wins the tag title over the Freebirds in April, is blinded by Michael Hayes on "
                      "June 9, beats Hayes in a dog collar cage match at the Superdome on August 2, "
                      "and beats Hayes and Gordy with Watts on November 4. PWI Inspirational Wrestler "
                      "of the Year."),
            dict(year="1982", title="DiBiase and Stagger Lee",
                 desc="Wins the North American title on June 21 and loses it to DiBiase on June 23. "
                      "Stagger Lee takes it from DiBiase on November 25. Observer Feud of the Year."),
            dict(year="1983", title="North American champion again",
                 desc="Reigns from April 16 to July 16 and from October 26 to March 12, 1984."),
            dict(year="1984", title="WWF debut",
                 desc="Arrives in the WWF in the summer."),
            dict(year="1985", title="WrestleMania and the Wrestling Classic",
                 desc="Beats Greg Valentine by countout at WrestleMania I on March 31, loses to Don "
                      "Muraco at the first King of the Ring on July 8, and wins the Wrestling Classic "
                      "on November 7. &ldquo;Grab Them Cakes&rdquo; appears on The Wrestling Album."),
            dict(year="1986", title="WrestleMania 2",
                 desc="Loses with Tito Santana to Terry and Hoss Funk on April 7. Wins a Slammy."),
            dict(year="1987", title="WrestleMania III",
                 desc="Loses to Harley Race on March 29 with a bow stipulation."),
            dict(year="1988", title="Out of the WWF, into WCW",
                 desc="Last WWF match in Rome on October 16; WCW debut at Clash of the Champions IV "
                      "on December 7."),
            dict(year="1990", title="The Flair feud",
                 desc="Returns at Capital Combat on May 19 and beats Ric Flair by disqualification at "
                      "Clash XI on June 13."),
            dict(year="1991", title="Six-man champion",
                 desc="Wins the new title with Ricky Morton and Tommy Rich on February 17; loses it "
                      "to the Freebirds on June 3."),
            dict(year="1993", title="Leaves WCW",
                 desc="Departs in July after tag runs with Ron Simmons, Barry Windham and others."),
            dict(year="1998", title="Death",
                 desc="Appears at ECW Wrestlepalooza on May 3. Dies June 2 in a single-car accident "
                      "near Forest, Mississippi. Raw airs a tribute on June 8."),
            dict(year="2004", title="Hall of Fame",
                 desc="Inducted posthumously by Ernie Ladd on March 13 in New York City."),
            dict(year="2023", title="Dark Side of the Ring",
                 desc="Season 4, Episode 5 covers his life and decline."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who made New Orleans boo.",
        cards=[
            dict(name="The Fabulous Freebirds",
                 desc="Michael Hayes blinded him with hair-removal cream on June 9, 1980. JYD beat Hayes "
                      "in a dog collar cage match at the Superdome on August 2. The Freebirds took the "
                      "WCW six-man title from him in 1991."),
            dict(name="Ted DiBiase", slug="ted-dibiase",
                 desc="His friend turned on him in 1982, took the North American title on June 23 and "
                      "beat him in a loser-leaves-town match with a loaded glove. Then Stagger Lee beat "
                      "DiBiase for the belt. Observer Feud of the Year, 1982."),
            dict(name="Butch Reed",
                 desc="Took the North American title from him on July 16, 1983, and lost it back on "
                      "October 26 with Dusty Rhodes refereeing. JYD beat him again at Clash VI in 1989."),
            dict(name="Terry Funk", slug="terry-funk",
                 desc="Terry and Hoss Funk beat JYD and Tito Santana at WrestleMania 2 with Jimmy Hart's "
                      "megaphone."),
            dict(name="Harley Race",
                 desc="Beat him at WrestleMania III in a match where the loser had to bow, and was on "
                      "the winning side of his last WWF match."),
            dict(name="Ric Flair", slug="ric-flair",
                 desc="JYD scored non-title wins and beat Flair by disqualification at Clash XI on June "
                      "13, 1990. The Observer voted it Worst Feud of the Year."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Tributes",
        lead="A record, a documentary and a book.",
        rows=[
            dict(when="1985", title="Grab Them Cakes", kind="Music",
                 desc="Track 2 on The Wrestling Album, Epic Records, November 9, 1985. The album reached "
                      "No. 84 on the Billboard album chart."),
            dict(when="1998", title="Raw tribute", kind="TV",
                 desc="The WWF paid tribute on Raw on June 8, 1998."),
            dict(when="2004", title="WWE Hall of Fame", kind="Honor",
                 desc="Inducted by Ernie Ladd; LaToya Ritter accepted."),
            dict(when="2023", title="Dark Side of the Ring", kind="Documentary",
                 desc="Season 4, Episode 5, with Jim Ross among the contributors."),
            dict(when="Book", title="The King of New Orleans", kind="Book",
                 desc="A biography by Greg Klein."),
        ],
    ),

    # ---------------------------------------------------------------- walk-out
    theme=dict(
        kicker="Entrance theme",
        since="WWF &middot; 1985",
        track="Grab Them Cakes",
        artist="Junkyard Dog",
        meta="The Wrestling Album, Epic Records, 1985 &middot; 3:27",
        note=("WWE.com names &ldquo;Grab Them Cakes&rdquo; as his entrance theme. It was written by "
              "David Wolff, George Pavlis and Vernie &ldquo;Butch&rdquo; Taylor and released on The "
              "Wrestling Album on November 9, 1985."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="WWE.com", sub="Profile naming the theme",
                 href="https://www.wwe.com/superstars/junkyarddog"),
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=Junkyard+Dog+Grab+Them+Cakes"),
            dict(svc="Spotify", sub="Search the track",
                 href="https://open.spotify.com/search/Grab%20Them%20Cakes"),
        ],
        lineage=[
            dict(date="Mid-South", title="Another One Bites the Dust", who="Queen"),
            dict(date="Mid-South", title="Atomic Dog", who="George Clinton"),
            dict(date="WWF 1985", title="Grab Them Cakes", who="Junkyard Dog"),
        ],
        foot=("Sources: WWE.com profile and Wikipedia&rsquo;s Wrestling Album and Junkyard Dog "
              "articles. No Spotify track id was verified, so the band ships links only."),
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("3",    "Wrestling Classic wins in a night"),
            ("1982", "Observer Feud of the Year"),
            ("#51",  "PWI Years singles ranking"),
        ],
        rows=[
            dict(name="Won the Wrestling Classic",
                 sub="November 7, 1985, the WWF&rsquo;s second pay-per-view: The Iron Sheik, Moondog "
                     "Spot and Randy Savage."),
            dict(name="First WCW World Six-Man Tag Team champions",
                 sub="With Ricky Morton and Tommy Rich, February 17, 1991."),
            dict(name="New Orleans' favorite",
                 sub="A 1981&ndash;82 survey of New Orleans schoolchildren put him ahead of Archie "
                     "Manning and Pete Maravich."),
            dict(name="Wrestled on the first WrestleMania",
                 sub="Beat Greg Valentine by countout, March 31, 1985, Madison Square Garden."),
            dict(name="In the first King of the Ring",
                 sub="July 8, 1985, Sullivan Stadium; lost to the eventual winner, Don Muraco."),
            dict(name="Awards",
                 sub="PWI Inspirational Wrestler of the Year 1980; Slammy for Best Single Performer "
                     "1986; Observer Feud of the Year 1982."),
            dict(name="Halls of fame",
                 sub="WWE (2004), Professional Wrestling Hall of Fame, Memphis Wrestling Hall of Fame "
                     "(2022)."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. His last match "
                  "date is disputed: WWE.com says he retired in 1993, Wikipedia says 1995 or 1997."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/junkyarddog"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Junkyard_Dog"),
        dict(k="Wikipedia", v="The Wrestling Classic", href="https://en.wikipedia.org/wiki/The_Wrestling_Classic"),
        dict(k="Wikipedia", v="King of the Ring 1985", href="https://en.wikipedia.org/wiki/King_of_the_Ring_(1985)"),
        dict(k="Wikipedia", v="WWE Hall of Fame 2004", href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2004)"),
        dict(k="AP via Minnesota Daily", v="Death report, June 4, 1998",
             href="https://mndaily.com/230265/uncategorized/professional-wrestler-dies-mississippi-crash/"),
        dict(k="POST Wrestling", v="Dark Side of the Ring review",
             href="https://www.postwrestling.com/2023/06/29/dark-side-of-the-ring-the-junkyard-dog-review-double-shot/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/junkyard-dog.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What was the Junkyard Dog's real name?",
            a="Sylvester Ritter. He was born December 13, 1952, in Wadesboro, North Carolina.",
            q_ld="What was the Junkyard Dog's real name?",
            a_ld="The Junkyard Dog's real name was Sylvester Ritter. He was born on December 13, 1952, "
                 "in Wadesboro, North Carolina."),
        dict(
            q="How did the Junkyard Dog die?",
            a="He died in a single-car accident on an interstate near Forest, Mississippi, while driving "
              "home from his daughter LaToya's high school graduation. He was 45. WWE.com dates it "
              "June 2, 1998; Wikipedia says June 1.",
            q_ld="How did the Junkyard Dog die?",
            a_ld="Junkyard Dog (Sylvester Ritter) died at age 45 in a single-car accident near Forest, "
                 "Mississippi, while returning from his daughter's high school graduation. WWE dates his "
                 "death June 2, 1998."),
        dict(
            q="Did the Junkyard Dog play pro football?",
            a="He played college football at Fayetteville State, where he was twice an honorable mention "
              "All-American. The Green Bay Packers signed him in April 1976, but a knee injury put him on "
              "injured reserve and he was waived that October.",
            q_ld="Did the Junkyard Dog play in the NFL?",
            a_ld="Sylvester Ritter signed with the Green Bay Packers in April 1976 after starring at "
                 "Fayetteville State, but a knee injury put him on injured reserve and he was waived in "
                 "October 1976."),
        dict(
            q="Who gave him the name Junkyard Dog?",
            a="Bill Watts, in Mid-South Wrestling in September 1979. The idea came from Jim Croce's "
              "&ldquo;Bad, Bad Leroy Brown.&rdquo;",
            q_ld="Who named the Junkyard Dog?",
            a_ld="Bill Watts named Sylvester Ritter the Junkyard Dog in Mid-South Wrestling in September "
                 "1979, inspired by the Jim Croce song Bad, Bad Leroy Brown."),
        dict(
            q="Who was Stagger Lee?",
            a="A masked wrestler who looked a lot like JYD. He appeared in Mid-South in 1982 after JYD lost "
              "a loser-leaves-town match to Ted DiBiase, beat DiBiase for the North American title on "
              "November 25, 1982, and disappeared when the clause ran out.",
            q_ld="Who was Stagger Lee in Mid-South Wrestling?",
            a_ld="Stagger Lee was a masked wrestler in Mid-South Wrestling in 1982 and 1983 who resembled "
                 "the Junkyard Dog. He appeared while JYD was barred by a loser-leaves-town stipulation, "
                 "won the North American title from Ted DiBiase on November 25, 1982, and vanished when "
                 "the stipulation expired."),
        dict(
            q="Did the Junkyard Dog ever win a WWF title?",
            a="No. WWE.com notes he never won a WWE championship. He did win the Wrestling Classic "
              "tournament on November 7, 1985, beating Randy Savage in the final.",
            q_ld="Did the Junkyard Dog win a championship in the WWF?",
            a_ld="No. The Junkyard Dog never held a WWF championship. He won the 1985 Wrestling Classic "
                 "pay-per-view tournament, beating Randy Savage by countout in the final."),
        dict(
            q="What happened at WrestleMania 2?",
            a="JYD and Tito Santana lost to Terry Funk and Hoss Funk (Dory Funk Jr.), managed by Jimmy "
              "Hart, on April 7, 1986. Hart's megaphone came into play.",
            q_ld="Who did the Junkyard Dog face at WrestleMania 2?",
            a_ld="At WrestleMania 2 on April 7, 1986, the Junkyard Dog and Tito Santana lost a tag team "
                 "match to Terry Funk and Hoss Funk, managed by Jimmy Hart."),
        dict(
            q="Was the Junkyard Dog in the first King of the Ring?",
            a="Yes. The first King of the Ring was a non-televised show at Sullivan Stadium in Foxborough "
              "on July 8, 1985. JYD lost to Don Muraco in the first round, and Muraco won the tournament.",
            q_ld="Did the Junkyard Dog compete in the 1985 King of the Ring?",
            a_ld="Yes. At the first King of the Ring on July 8, 1985, a non-televised event at Sullivan "
                 "Stadium in Foxborough, Massachusetts, the Junkyard Dog lost to eventual winner Don "
                 "Muraco in the first round."),
        dict(
            q="What was his entrance theme?",
            a="&ldquo;Grab Them Cakes,&rdquo; from The Wrestling Album (1985). In Mid-South he used "
              "Queen's &ldquo;Another One Bites the Dust&rdquo; and George Clinton's &ldquo;Atomic "
              "Dog.&rdquo;",
            q_ld="What was the Junkyard Dog's entrance music?",
            a_ld="In the WWF the Junkyard Dog used Grab Them Cakes, released on The Wrestling Album in "
                 "1985. In Mid-South he used Another One Bites the Dust by Queen and Atomic Dog by George "
                 "Clinton."),
        dict(
            q="When was he inducted into the WWE Hall of Fame?",
            a="March 13, 2004, in New York City. Ernie Ladd inducted him, and his daughter LaToya accepted.",
            q_ld="When was the Junkyard Dog inducted into the WWE Hall of Fame?",
            a_ld="The Junkyard Dog was inducted posthumously into the WWE Hall of Fame on March 13, 2004, in "
                 "New York City. Ernie Ladd inducted him and his daughter LaToya Ritter accepted."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Sylvester Ritter"),
        dict(label="Born", value="December 13, 1952", sub="Wadesboro, North Carolina"),
        dict(label="Died", value="June 2, 1998",
             sub="age 45, near Forest, Mississippi &middot; per WWE.com; Wikipedia says June 1"),
        dict(label="Billed from", value="Charlotte, North Carolina", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="191 cm, as billed"),
        dict(label="Weight", value="280 lb", sub="127 kg &middot; as billed"),
        dict(label="College", value="Fayetteville State", sub="football, class of 1975"),
        dict(label="Debut", value="1977", sub="Tennessee, under his own name"),
        dict(label="WWF debut", value="Summer 1984", sub="exact date not verified"),
        dict(label="Finisher", value="The Thump", sub="powerslam"),
        dict(label="Hall of Fame", value="Class of 2004", sub="inducted by Ernie Ladd"),
        dict(label="Also known as", value="JYD &middot; Big Daddy Ritter &middot; Leroy Rochester"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1952-12-13",
    bornplace="Wadesboro, North Carolina, United States",
    nationality="United States",
    height_cm=191,
    weight_kg=127,
    ld=dict(
        alternateName=["JYD", "Sylvester Ritter", "Big Daddy Ritter", "Leroy Rochester"],
        award=["Mid-South North American Heavyweight Championship (4 reigns)",
               "Mid-South Tag Team Championship (8 reigns)",
               "Mid-South Louisiana Championship (3 reigns)",
               "Stampede North American Heavyweight Championship (2 reigns)",
               "WCW World Six-Man Tag Team Championship (1 reign, with Ricky Morton and Tommy Rich)",
               "The Wrestling Classic (1985)",
               "WWE Hall of Fame (Class of 2004)"],
        knowsAbout=["Professional wrestling", "Mid-South Wrestling", "WWE", "WCW", "American football"],
        description="Junkyard Dog (Sylvester Ritter, 1952-1998) was an American professional wrestler. "
                    "A Fayetteville State football player signed by the Green Bay Packers, he became "
                    "the top star of Bill Watts' Mid-South Wrestling, feuding with the Fabulous "
                    "Freebirds and Ted DiBiase. In the WWF he won the 1985 Wrestling Classic and "
                    "appeared at WrestleMania I, 2 and III. In WCW he won the World Six-Man Tag Team "
                    "Championship in 1991. He died in a car accident in Mississippi in June 1998 and "
                    "was inducted into the WWE Hall of Fame in 2004.",
        sameAs=["https://en.wikipedia.org/wiki/Junkyard_Dog",
                "https://www.wwe.com/superstars/junkyarddog"],
    ),
)
