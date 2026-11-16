# -*- coding: utf-8 -*-
"""Michael Hayes - dossier data.

Compiled November 16, 2026, FROM data/michael-hayes.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: on October 28, 2026 Wrestling Inc. reported
Hayes, still a WWE producer, saying Triple H asked him to groom Bobby Roode as
his successor. He has worked backstage since 1999.

Sections and deliberate omissions:
  * No Signature section: no star rating for a Hayes match was confirmed in an
    opened source. The 1984 Observer Match of the Year sits in feats instead.
  * Walk-out band: "Badstreet USA." Hayes wrote it and recorded it as a single
    in 1983 (411mania, Wikipedia). No Spotify id was verified, so links only.
  * No x_url / ig_url: handles not verified.
  * No finisher line: no opened source listed his moves.
  * DOA: the task brief named DOA. No opened source ties Hayes to the
    Disciples of Apocalypse, so it is not printed (flagged in the .md).
  * The January 2025 civil lawsuit mention is single-source (Wikipedia) and an
    allegation, so it stays in the .md with a flag and is not on the page.
  * No career win-loss total. record.total is the honest row count.
  * The July 4, 1984 Anything Goes six-man and the 1988 hair match with Gordy
    have no confirmed result or date, so they are prose, not rows.
  * The first US Tag reign (SuperBrawl I, May 19, 1991) has no opponent in an
    opened source, so it is in titles only.
  * Terry Gordy's page is built in the same wave (/wrestlers/terry-gordy/);
    the generator auto-links his first prose mention. There is no Freebirds
    tag-team page on disk, so the factions lead links Gordy's dossier.
"""

ROWS = [
    # ---- Mid-South
    dict(result="L", date="1980-08-02", promo="MS", landmark=True,
         event="Mid-South, Louisiana Superdome", opponent="Junkyard Dog",
         stip="Steel cage dog collar match, after Hayes blinded JYD in June", title=""),
    dict(result="L", date="1980-11-04", promo="MS", type="tag",
         event="Mid-South, Riverside Centroplex, Baton Rouge", opponent="Junkyard Dog & Bill Watts",
         stip="Lights-out match, with Terry Gordy; ends the feud", title=""),
    # ---- WCCW
    dict(result="L", date="1983-11-24", promo="WCCW", landmark=True,
         event="World Class Championship Wrestling", opponent="Kerry Von Erich",
         stip="Loser leaves Texas, steel cage", title=""),
    dict(result="L", date="1984-05-06", promo="WCCW", type="tag",
         event="1st Von Erich Memorial Parade of Champions", opponent="Fritz, Kevin & Mike Von Erich",
         stip="Six-man, as the Freebirds; 7:37 at Texas Stadium", title="WCCW Six-Man Tag Team Championship"),
    # ---- AWA
    dict(result="L", date="1986-04-20", promo="AWA", type="tag",
         event="AWA WrestleRock", opponent="Road Warrior Hawk & Road Warrior Animal",
         stip="Steel cage, with Jimmy Garvin", title=""),
    # ---- WCW
    dict(result="W", date="1989-05-07", promo="WCW", landmark=True,
         event="WrestleWar 1989, Nashville", opponent="Lex Luger",
         stip="Terry Gordy helps him win", title="NWA United States Heavyweight Championship"),
    dict(result="L", date="1989-05-22", promo="WCW",
         event="House show, Bluefield, WV", opponent="Lex Luger",
         stip="Reign ends after 15 days", title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1989-06-14", promo="WCW", type="tag", landmark=True,
         event="Tournament final, Fort Bragg, NC", opponent="The Midnight Express",
         stip="With Jimmy Garvin; eight-team tournament for the vacant belts",
         title="NWA World Tag Team Championship"),
    dict(result="L", date="1989-07-23", promo="WCW", type="tag", landmark=True,
         event="The Great American Bash 1989", opponent="Road Warriors, Midnight Express & Steve Williams",
         stip="WarGames, the Freebirds with the Samoan SWAT Team; 22:18", title=""),
    dict(result="W", date="1989-09-12", promo="WCW", type="tag",
         event="Clash of the Champions VIII", opponent="The Steiner Brothers",
         stip="As the Freebirds", title=""),
    dict(result="L", date="1989-11-01", promo="WCW", type="tag",
         event="Taping, Atlanta (aired November 18)", opponent="The Steiner Brothers",
         stip="With Garvin; reign ends after 140 days", title="NWA World Tag Team Championship"),
    dict(result="L", date="1990-02-12", promo="WCW", type="tag",
         event="World Wide Wrestling taping, Rainsville, AL", opponent="Brian Pillman & Tom Zenk",
         stip="Tournament final for the revived title, with Garvin; aired February 24",
         title="NWA United States Tag Team Championship"),
    dict(result="L", date="1990-02-25", promo="WCW", type="tag",
         event="WrestleWar 1990", opponent="Brian Pillman & Tom Zenk",
         stip="Title match, with Garvin", title="NWA United States Tag Team Championship"),
    dict(result="W", date="1991-02-24", promo="WCW", type="tag", landmark=True,
         event="WrestleWar 1991, Phoenix", opponent="Doom",
         stip="With Garvin; Butch Reed hit Ron Simmons by accident", title="WCW World Tag Team Championship"),
    dict(result="W", date="1991-06-03", promo="WCW", type="tag",
         event="Main Event taping, Birmingham, AL", opponent="Junkyard Dog, Ricky Morton & Tommy Rich",
         stip="Six-man, with Garvin and Badstreet; aired June 30", title="WCW World Six-Man Tag Team Championship"),
    dict(result="W", date="1992-05-17", promo="WCW", type="tag",
         event="WrestleWar 1992", opponent="Greg Valentine & Terry Taylor",
         stip="With Garvin; second US Tag reign", title="WCW United States Tag Team Championship"),
    # ---- WWF / WWE
    dict(result="W", date="1995-02-21", promo="WWF",
         event="WWF tryout, Augusta, Georgia", opponent="Ken Raper",
         stip="Tryout match; Dok Hendrix debuted on TV in April", title=""),
    dict(result="L", date="1999-07-25", promo="WWF", type="tag",
         event="Fully Loaded 1999", opponent="The Acolytes",
         stip="No-DQ handicap, Hayes with the Hardy Boyz", title="WWF Tag Team Championship"),
    dict(result="L", date="2001-04-01", promo="WWF",
         event="WrestleMania X-Seven", opponent="Gimmick Battle Royal field",
         stip="Eliminated by One Man Gang", title=""),
]

DATA = dict(
    slug="michael-hayes",
    name="Michael Hayes",
    realname="Michael Seitz",
    epithet="The Freebird",
    hook="Freebirds, Tag Titles &amp; Badstreet",
    art="michael-hayes",

    meta_desc=("Michael \"P.S.\" Hayes: leader of the Fabulous Freebirds with Terry Gordy and "
               "Buddy Roberts, the Von Erich war, two NWA/WCW World Tag Team reigns with Jimmy "
               "Garvin, the US title, \"Badstreet USA,\" Dok Hendrix and decades as a WWE "
               "producer. Full sourced record."),
    og_desc=("The Freebirds' leader: the 1982 cage door, the Von Erichs, WCW tag gold with "
             "Jimmy Garvin, the song he wrote in 1983 and the WWE Hall of Fame in 2016. Sourced."),
    tw_desc="Michael Hayes: the Freebird who talked, wrote \"Badstreet USA\" and then ran the room backstage at WWE.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1977",
    height_imp="6&#8242;1&#8243;",
    weight_lb="255",
    vitals_tagline="Badstreet U.S.A.",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="WWE", title="WWE Hall of Fame", sub="The Fabulous Freebirds, 2016", tag="Read",
             href="https://www.wwe.com/superstars/fabulous-freebirds"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Michael_Hayes_(wrestler)"),
        dict(ic="FB", title="The Freebirds", sub="Team history", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Fabulous_Freebirds"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="2&times; NWA/WCW World Tag Team Champion &middot; US Champion 1989 &middot; WWE Hall of Fame 2016",
    hero_tag="Pensacola, Florida &middot; billed from Badstreet U.S.A., Atlanta &middot; <em>Mid-South "
             "&middot; WCCW &middot; AWA &middot; WCW &middot; WWF &middot; 1977&ndash;1999</em>",
    now_label="NOW",
    now_bold="WWE producer",
    now_tail=(" &middot; backstage since 1999; in an October 2026 interview he said Triple H asked "
              "him to groom Bobby Roode as his successor"),
    hstats=[
        dict(value="2",    x=True,  label="NWA/WCW World Tag Reigns"),
        dict(value="2",    x=True,  label="US Tag Reigns"),
        dict(value="1983", x=False, label="Badstreet USA"),
        dict(value="2016", x=False, label="WWE Hall of Fame"),
    ],
    ghost_link="From the Freebirds' mouthpiece to the man behind the SmackDown script",
    vlabel="Est. 1977 &middot; Pensacola, Florida",
    mono="MH",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Michael Hayes</b> founded the Fabulous Freebirds with Terry Gordy in 1978 in NWA "
        "Mid-America. Buddy Roberts joined in Bill Watts's Mid-South Wrestling, and the team "
        "became a trio. Hayes did the talking. They took their name from Lynyrd Skynyrd's "
        "&ldquo;Free Bird&rdquo; and walked out to it for years. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1983</span>'
        '<span class="pull-cap">Hayes wrote and recorded &ldquo;Badstreet USA,&rdquo; the Freebirds&rsquo; theme</span></span>'
        "Wikipedia credits the team with the Freebird Rule, which lets any two of three "
        "members defend the belts. In 1983 Hayes wrote &ldquo;Badstreet USA&rdquo; and "
        "released it as a single. It became their entrance theme.",

        "In Mid-South in 1980 the Freebirds feuded with Junkyard Dog. On June 9, Hayes blinded "
        "JYD with hair-removal cream after a hair match in New Orleans. JYD beat him in a steel "
        "cage dog collar match at the Superdome on August 2. On Christmas night 1982 at Star "
        "Wars in Dallas, fans voted Hayes special referee for Kerry Von Erich's NWA title match "
        "with Ric Flair. Gordy slammed the cage door on Kerry's head, and the Freebirds' war "
        "with the Von Erichs began. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1984</span>'
        '<span class="pull-cap">Wrestling Observer Match of the Year: the Freebirds vs Kerry, Kevin and Mike Von Erich, July 4</span></span>'
        "Kerry beat Hayes in a loser-leaves-Texas cage match on November 24, 1983. The Freebirds "
        "faced three Von Erichs in Fort Worth on July 4, 1984, the Observer's Match of the Year. "
        "The feud ran on and off until 1993.",

        "WCW gave Hayes his biggest belts. He beat Lex Luger for the NWA United States "
        "Heavyweight Championship at WrestleWar on May 7, 1989, with Gordy's help, and held it "
        "15 days. On June 14, 1989 he and Jimmy Garvin beat the Midnight Express in a "
        "tournament final for the vacant NWA World Tag Team Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">NWA/WCW World Tag Team title reigns with Jimmy Garvin, 1989 and 1991</span></span>'
        "The Steiner Brothers took those belts on November 1, 1989. Hayes and Garvin won them "
        "again from Doom at WrestleWar on February 24, 1991. They also held the US Tag title "
        "twice, and with Brad Armstrong as the masked Badstreet they won the WCW Six-Man title "
        "on June 3, 1991.",

        "In April 1995 he became Dok Hendrix in the WWF, co-hosting Action Zone and calling "
        "matches with Vince McMahon. He held the microphone at the 1996 King of the Ring when "
        "Steve Austin first said &ldquo;Austin 3:16.&rdquo; In 1999 he managed the Hardy Boyz, "
        "then moved backstage as a producer. He became SmackDown's head writer in October "
        "2006. On April 2, 2016 The New Day inducted the Freebirds into the WWE Hall of Fame in "
        "Dallas. As of November 2026 he is still a WWE producer.",

        "Some counts need care. Wikipedia's Hayes article credits him with seven WCCW Six-Man "
        "reigns, six with Gordy and Roberts, while the Freebirds article counts five for that "
        "trio. Wikipedia lists the end of the 1991 tag reign as February 18, a date before the "
        "WrestleWar win. The Steiners' title change was taped that day and aired in March. His "
        "retirement year is also loose: he mostly stopped wrestling in 1995 after a back injury, "
        "then worked a few matches through 1999.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["MS", "WCCW", "AWA", "WCW", "WWF"],
        promo_labels={"MS": "Mid-South", "WCCW": "World Class", "AWA": "AWA",
                      "WCW": "NWA / WCW", "WWF": "WWF / WWE"},
        stats=[
            ("2&times;", "World Tag titles"),
            ("1&times;", "US title"),
            ("2&times;", "US Tag titles"),
            ("1&times;", "WCW Six-Man title"),
            ("1980",     "JYD feud"),
            ("1982",     "Von Erich war"),
        ],
        lead=("Nineteen documented bouts and title changes from 1980 to 2001, a highlight set "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. Filter by promotion or match type, tap a column header to sort, "
              "and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",    "NWA/WCW World Tag reigns"),
            ("1",    "US Heavyweight reign"),
            ("7",    "WCCW Six-Man, per Wikipedia"),
            ("2016", "WWE Hall of Fame"),
        ],
        lead="Almost all of it won as a Freebird. The 1989 US title is his alone.",
        rows=[
            dict(ic="T", name="NWA/WCW World Tag Team Championship", count="2",
                 sub="With Jimmy Garvin &middot; June 14, 1989, tournament final over the Midnight Express, "
                     "Fort Bragg &middot; lost to the Steiner Brothers November 1, 1989 &middot; February 24, "
                     "1991, WrestleWar, over Doom"),
            dict(ic="US", name="NWA United States Heavyweight Championship", count="1",
                 sub="May 7, 1989, WrestleWar, from Lex Luger &middot; lost back to Luger May 22, 1989 "
                     "&middot; 15 days"),
            dict(ic="UT", name="WCW United States Tag Team Championship", count="2",
                 sub="With Garvin &middot; May 1991, SuperBrawl I &middot; May 17, 1992, WrestleWar, over "
                     "Greg Valentine and Terry Taylor"),
            dict(ic="6", name="WCW World Six-Man Tag Team Championship", count="1",
                 sub="With Garvin and Badstreet &middot; June 3, 1991, over Junkyard Dog, Ricky Morton and "
                     "Tommy Rich"),
            dict(ic="WC", name="WCCW Six-Man Tag Team Championship", count="7",
                 sub="Six with Gordy and Roberts, one with Kerry and Kevin Von Erich, per Wikipedia "
                     "&middot; the Freebirds article counts five for the trio"),
            dict(ic="WT", name="WCWA World Tag Team Championship", count="2",
                 sub="With Steve Cox"),
            dict(ic="AT", name="NWA American Tag Team Championship", count="1",
                 sub="With Terry Gordy, in World Class"),
            dict(ic="NT", name="NWA National Tag Team Championship", count="4",
                 sub="Three with Gordy, one with Otis Sistrunk"),
            dict(ic="MS", name="Mid-South Tag Team Championship", count="2",
                 sub="With Gordy, per the Hayes article; the Freebirds article credits one reign to Gordy and Roberts"),
            dict(ic="+", name="Other regional titles", count="4",
                 sub="NWA Georgia Tag Team with Gordy &middot; NWA Mid-America Tag Team &times;2 with Gordy "
                     "&middot; NWA United National (All Japan), January 28, 1984"),
            dict(ic="HOF", name="Halls of Fame", count="3",
                 sub="WWE, April 2, 2016 &middot; Professional Wrestling Hall of Fame, 2015 &middot; "
                     "Wrestling Observer, 2005 &middot; all with the Freebirds"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('The Freebirds were his life\'s work. His original partner has his own dossier: '
              '<a class="opp-link" href="/wrestlers/terry-gordy/">Terry Gordy</a>.'),
        cards=[
            dict(era="1978&ndash;1992",
                 name="The Fabulous Freebirds",
                 members="Michael Hayes, Terry Gordy, Buddy Roberts",
                 desc="Hayes and Gordy started in NWA Mid-America in 1978. Roberts joined in "
                      "Mid-South. They fought Junkyard Dog in 1980 and the Von Erichs from 1982, "
                      "and appeared in the opening of Highlander in 1986."),
            dict(era="WCW &middot; 1989&ndash;1992",
                 name="Hayes and Garvin",
                 members="Michael Hayes, Jimmy Garvin, Badstreet (Brad Armstrong)",
                 desc="Two NWA/WCW World Tag reigns, two US Tag reigns and the 1991 Six-Man title. "
                      "Diamond Dallas Page managed them from February 1991."),
            dict(era="WWF &middot; 1999",
                 name="Manager of the Hardy Boyz",
                 members="Michael Hayes, Matt Hardy, Jeff Hardy",
                 desc="On TV from July to August 1999, including a Fully Loaded handicap title "
                      "match with the Acolytes."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="A rock-and-roll heel, a cartoon commentator, then the man in the headset.",
        cards=[
            dict(mono="PS", era="1977&ndash;1994", name="Michael &ldquo;P.S.&rdquo; Hayes",
                 desc="The Freebirds' leader and voice, billed from Badstreet U.S.A. in Atlanta."),
            dict(mono="DH", era="WWF &middot; 1995&ndash;2001", name="Dok Hendrix",
                 desc="Debuted April 14, 1995 as co-host of Action Zone; called WWF Superstars and "
                      "In Your House 1; Sunday Night Heat color in 2000&ndash;2001."),
            dict(mono="LM", era="Listed names", name="Lord Michael Hayes &middot; Screaming Eagle",
                 desc="Other ring names Wikipedia lists for him."),
            dict(mono="HW", era="WWE &middot; 1999&ndash;present", name="Producer and head writer",
                 desc="Road agent from 1999; SmackDown head writer from October 2006; still a "
                      "producer in 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Tennessee, Germany, the Gulf Coast, Texas, Atlanta and Stamford.",
        rows=[
            dict(year="1977", title="Debut",
                 desc="Starts in Tennessee; trained by Afa and Sika Anoa'i and Mike Boyette. Works "
                      "Germany in 1978."),
            dict(year="1978", title="The Freebirds",
                 desc="Begins teaming with Terry Gordy in NWA Mid-America."),
            dict(year="1980", title="Mid-South and Junkyard Dog",
                 desc="Blinds JYD in June; loses the Superdome cage dog collar match August 2; "
                      "Georgia Championship Wrestling from October."),
            dict(year="1982", title="Star Wars",
                 desc="Re-formed in World Class; the Christmas cage door turns the Freebirds "
                      "against the Von Erichs."),
            dict(year="1983", title="Badstreet USA",
                 desc="Writes and releases the single. Loses to Kerry Von Erich in a "
                      "loser-leaves-Texas cage match November 24."),
            dict(year="1984", title="Match of the Year",
                 desc="Lose the six-man titles at Texas Stadium May 6; the July 4 Fort Worth match "
                      "with the Von Erichs is the Observer's Match of the Year."),
            dict(year="1985", title="AWA",
                 desc="Joins the AWA; Freebirds interference helps Garvin and Steve Regal win the "
                      "AWA tag titles September 29."),
            dict(year="1987", title="Off the Streets",
                 desc="Releases an album with the Badstreet Band."),
            dict(year="1989", title="WCW gold",
                 desc="US Champion May 7 to 22; World Tag Champion with Garvin from June 14 until the "
                      "Steiners win November 1."),
            dict(year="1991", title="Second tag reign",
                 desc="Beats Doom at WrestleWar February 24; US Tag title at SuperBrawl I; Six-Man "
                      "title June 3."),
            dict(year="1992", title="Last WCW gold",
                 desc="Second US Tag reign at WrestleWar May 17. The Freebirds disband in August."),
            dict(year="1995", title="Dok Hendrix",
                 desc="WWF tryout February 21; debuts on Action Zone April 14."),
            dict(year="1999", title="Backstage",
                 desc="Manages the Hardy Boyz in July and August, then becomes a road agent."),
            dict(year="2006", title="Head writer",
                 desc="Takes over SmackDown's creative team in October."),
            dict(year="2016", title="Hall of Fame",
                 desc="The New Day induct the Freebirds on April 2 in Dallas."),
            dict(year="2026", title="Grooming a successor",
                 desc="Says in October that Triple H asked him to groom Bobby Roode for his job."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who the Freebirds fought, and who fought back.",
        cards=[
            dict(name="Kerry Von Erich",
                 desc="Hayes refereed the 1982 cage match where Gordy slammed the door on Kerry. "
                      "Kerry beat Hayes in a loser-leaves-Texas cage on November 24, 1983. In 2009 "
                      "Hayes inducted the Von Erich family into the WWE Hall of Fame."),
            dict(name="Junkyard Dog",
                 desc="Mid-South 1980: the hair-cream blinding, the Superdome dog collar match and "
                      "the Baton Rouge lights-out match. In 1991 the Freebirds took the WCW Six-Man "
                      "title from JYD's team."),
            dict(name="The Steiner Brothers",
                 desc="Lost to the Freebirds at Clash VIII, then took the NWA tag belts from Hayes "
                      "and Garvin on November 1, 1989."),
            dict(name="Lex Luger",
                 desc="Hayes took his US title at WrestleWar 1989. Luger won it back 15 days later."),
            dict(name="Road Warrior Hawk",
                 desc="The Road Warriors beat Hayes and Garvin in a cage at WrestleRock in 1986 and "
                      "led the winning side in the 1989 WarGames."),
            dict(name="Doom",
                 desc="Lost the WCW World Tag titles to Hayes and Garvin at WrestleWar 1991."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Music, Film &amp; Broadcast",
        lead="He made records before most wrestlers had entrance music of their own.",
        rows=[
            dict(when="1983", title="Badstreet USA", kind="Single",
                 desc="Written and recorded by Hayes; the Freebirds' theme. Jim Ross appears in the video."),
            dict(when="1986", title="Highlander", kind="Film",
                 desc="The Freebirds wrestle in the opening sequence."),
            dict(when="1987", title="Off the Streets", kind="Album",
                 desc="With the Badstreet Band, on Grand Theft Records."),
            dict(when="1992", title="Freebird Forever", kind="Song",
                 desc="Duet with Darwin Conort on WCW's Slam Jam Volume 1."),
            dict(when="1995", title="WWF Action Zone", kind="TV",
                 desc="Co-host as Dok Hendrix with Todd Pettengill."),
            dict(when="1996", title="Austin 3:16 interview", kind="TV",
                 desc="He interviewed Steve Austin at King of the Ring when Austin first said it."),
            dict(when="2011", title="Freebird Road", kind="Song",
                 desc="A tribute to Terry Gordy, made with Darwin Conort."),
        ],
    ),

    # ---------------------------------------------------------------- walk-out
    theme=dict(
        kicker="Entrance theme",
        since="The Freebirds &middot; 1983",
        track="Badstreet USA",
        artist="Michael Hayes",
        meta="Single, 1983",
        note=("Hayes wrote &ldquo;Badstreet USA&rdquo; and released it as a single in 1983, and it "
              "replaced Lynyrd Skynyrd&rsquo;s &ldquo;Free Bird&rdquo; as the Freebirds&rsquo; "
              "entrance music. The video features all three Freebirds and Jimmy Garvin."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="411Mania", sub="Credits Hayes as writer",
                 href="https://411mania.com/wrestling/michael-hayes-wwe-badstreet"),
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=Badstreet+USA+Michael+Hayes"),
            dict(svc="Spotify", sub="Search the track",
                 href="https://open.spotify.com/search/Badstreet%20USA"),
        ],
        lineage=[
            dict(date="Early years", title="Free Bird", who="Lynyrd Skynyrd"),
            dict(date="1983", title="Badstreet USA", who="Michael Hayes", now=True),
        ],
        foot=("Sources: 411Mania and Wikipedia&rsquo;s Michael Hayes and Fabulous Freebirds "
              "articles. No opened source names the session players. No Spotify track id was "
              "verified, so the band ships links only."),
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1984", "Observer Match of the Year"),
            ("3",    "Halls of Fame"),
            ("1981", "PWI Tag Team of the Year"),
        ],
        rows=[
            dict(name="Observer Match of the Year 1984",
                 sub="The Freebirds vs Kerry, Kevin and Mike Von Erich, July 4, Fort Worth."),
            dict(name="The Freebird Rule",
                 sub="Any two of three members defend the belts; Wikipedia credits the Freebirds with it."),
            dict(name="Wrote his own entrance theme",
                 sub="&ldquo;Badstreet USA,&rdquo; a single in 1983."),
            dict(name="Tag gold in five territories and WCW",
                 sub="Mid-America, Mid-South, Georgia, World Class and the NWA National titles, then the "
                     "NWA/WCW World Tag Team title."),
            dict(name="PWI Tag Team of the Year 1981",
                 sub="With Terry Gordy. PWI Years ranks them No. 3 among tag teams."),
            dict(name="Lou Thesz Award",
                 sub="Cauliflower Alley Club, 2014."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Title counts "
                  "follow Wikipedia and note where its two articles disagree."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Michael Hayes", href="https://en.wikipedia.org/wiki/Michael_Hayes_(wrestler)"),
        dict(k="Wikipedia", v="The Fabulous Freebirds", href="https://en.wikipedia.org/wiki/Fabulous_Freebirds"),
        dict(k="WWE.com", v="Freebirds Hall of Fame induction, April 2, 2016",
             href="https://www.wwe.com/shows/wwe-hall-fame/wwe-hall-fame-2016/article/fabulous-free-birds-inducted-2016"),
        dict(k="Wrestling Inc.", v="Hayes on grooming Bobby Roode, October 28, 2026",
             href="https://www.wrestlinginc.com/2300498/wwe-nxt-michael-ps-hayes-bobby-roode-former-champ-training-replacement/"),
        dict(k="Wrestling Titles", v="NWA World Tag Team title history",
             href="https://mail.wrestling-titles.com/us/midatlantic/nwa/ma-nwa-t.html"),
        dict(k="Wikipedia", v="WCCW Star Wars 1982", href="https://en.wikipedia.org/wiki/WCCW_Star_Wars_(1982)"),
        dict(k="411Mania", v="Badstreet USA", href="https://411mania.com/wrestling/michael-hayes-wwe-badstreet"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/michael-hayes.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who were the Fabulous Freebirds?",
            a="Michael Hayes, Terry Gordy and Buddy Roberts. Hayes and Gordy started teaming in NWA "
              "Mid-America in 1978, and Roberts joined in Mid-South. Jimmy Garvin is called the "
              "fourth Freebird.",
            q_ld="Who were the members of the Fabulous Freebirds?",
            a_ld="The Fabulous Freebirds were Michael Hayes, Terry Gordy and Buddy Roberts. Hayes and "
                 "Gordy formed the team in NWA Mid-America in 1978 and Roberts joined in Mid-South "
                 "Wrestling. Jimmy Garvin is considered the fourth Freebird."),
        dict(
            q="Did Michael Hayes sing Badstreet USA?",
            a="He wrote it and recorded it. Hayes released &ldquo;Badstreet USA&rdquo; as a single "
              "in 1983 and it became the Freebirds' entrance theme. No source opened for this page "
              "names the session musicians.",
            q_ld="Who wrote and recorded Badstreet USA?",
            a_ld="Michael Hayes of the Fabulous Freebirds wrote Badstreet USA and recorded and "
                 "released it as a single in 1983. It became the Freebirds' entrance theme."),
        dict(
            q="How did the Freebirds and Von Erichs feud start?",
            a="At Star Wars in Dallas on December 25, 1982. Hayes was special referee for Kerry Von "
              "Erich's NWA title match with Ric Flair, and Terry Gordy slammed the cage door on "
              "Kerry's head. The feud ran until 1993.",
            q_ld="How did the Fabulous Freebirds vs Von Erichs feud begin?",
            a_ld="The feud began at WCCW Christmas Star Wars on December 25, 1982, when Terry Gordy "
                 "slammed the cage door on Kerry Von Erich during his NWA World title match with "
                 "Ric Flair, with Michael Hayes as special referee."),
        dict(
            q="How many times did Michael Hayes win the NWA/WCW World Tag Team title?",
            a="Twice, both with Jimmy Garvin. They won the vacant belts over the Midnight Express on "
              "June 14, 1989 and beat Doom at WrestleWar on February 24, 1991.",
            q_ld="How many times was Michael Hayes NWA/WCW World Tag Team Champion?",
            a_ld="Michael Hayes held the NWA/WCW World Tag Team Championship twice with Jimmy "
                 "Garvin, winning a tournament final over the Midnight Express on June 14, 1989 "
                 "and beating Doom at WrestleWar on February 24, 1991."),
        dict(
            q="Did Michael Hayes hold the United States Championship?",
            a="Yes. He beat Lex Luger at WrestleWar on May 7, 1989, with Terry Gordy's help. Luger "
              "won it back on May 22, 1989.",
            q_ld="Was Michael Hayes the NWA United States Heavyweight Champion?",
            a_ld="Yes. Michael Hayes won the NWA United States Heavyweight Championship from Lex "
                 "Luger at WrestleWar on May 7, 1989 and lost it back to Luger on May 22, 1989."),
        dict(
            q="Who was Dok Hendrix?",
            a="Hayes's WWF character from April 14, 1995: a co-host of Action Zone and a color "
              "commentator. As Dok Hendrix he interviewed Steve Austin at the 1996 King of the Ring "
              "when Austin first said &ldquo;Austin 3:16.&rdquo;",
            q_ld="Who played Dok Hendrix in the WWF?",
            a_ld="Dok Hendrix was played by Michael Hayes, who debuted the character on April 14, "
                 "1995 as co-host of WWF Action Zone and later worked as a color commentator."),
        dict(
            q="Was Michael Hayes a WWE writer?",
            a="Yes. He became SmackDown's head writer in October 2006 and has worked backstage at "
              "WWE since 1999, mostly as a producer.",
            q_ld="What is Michael Hayes's role at WWE?",
            a_ld="Michael Hayes has worked backstage at WWE since 1999. He became head writer of "
                 "SmackDown in October 2006 and remained a WWE producer as of November 2026."),
        dict(
            q="When were the Freebirds inducted into the WWE Hall of Fame?",
            a="April 2, 2016, in Dallas. The New Day inducted Hayes, Gordy, Roberts and Garvin. "
              "Hayes and Garvin accepted, and the sons of Gordy and Roberts paid tribute.",
            q_ld="When did the Fabulous Freebirds enter the WWE Hall of Fame?",
            a_ld="The Fabulous Freebirds (Michael Hayes, Terry Gordy, Buddy Roberts and Jimmy "
                 "Garvin) were inducted into the WWE Hall of Fame on April 2, 2016 by The New Day."),
        dict(
            q="Is Michael Hayes still with WWE in 2026?",
            a="Yes. In an October 28, 2026 Wrestling Inc. report he said Triple H asked him to "
              "groom Bobby Roode as his successor. He said, &ldquo;I'm not going to be here "
              "forever.&rdquo;",
            q_ld="Does Michael Hayes still work for WWE?",
            a_ld="Yes. As of November 2026 Michael Hayes is a WWE producer. In October 2026 he said "
                 "Triple H asked him to groom Bobby Roode as his eventual replacement."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Michael Seitz"),
        dict(label="Born", value="March 29, 1959", sub="Pensacola, Florida &middot; age 67"),
        dict(label="Billed from", value="Badstreet U.S.A.", sub="Atlanta, Georgia"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed"),
        dict(label="Weight", value="255 lb", sub="116 kg &middot; as billed"),
        dict(label="Trained by", value="Afa Anoa'i &middot; Sika Anoa'i &middot; Mike Boyette"),
        dict(label="Debut", value="1977", sub="Tennessee"),
        dict(label="Team", value="The Fabulous Freebirds", sub="with Terry Gordy and Buddy Roberts"),
        dict(label="Also known as", value="Dok Hendrix &middot; Lord Michael Hayes"),
        dict(label="Theme", value="Badstreet USA", sub="written and recorded by Hayes, 1983"),
        dict(label="Hall of Fame", value="WWE, 2016", sub="with the Freebirds"),
        dict(label="Now", value="WWE producer", sub="backstage since 1999"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1959-03-29",
    bornplace="Pensacola, Florida, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=116,
    ld=dict(
        alternateName=["Michael Seitz", "Michael P.S. Hayes", "Dok Hendrix", "Freebird Michael Hayes"],
        award=["NWA United States Heavyweight Championship (1 reign, 1989)",
               "NWA/WCW World Tag Team Championship (2 reigns, with Jimmy Garvin)",
               "WCW United States Tag Team Championship (2 reigns, with Jimmy Garvin)",
               "WCW World Six-Man Tag Team Championship (1 reign, 1991)",
               "WCCW Six-Man Tag Team Championship (7 reigns)",
               "NWA National Tag Team Championship (4 reigns)",
               "Wrestling Observer Newsletter Match of the Year (1984)",
               "WWE Hall of Fame (2016, Fabulous Freebirds)",
               "Professional Wrestling Hall of Fame (2015)",
               "Wrestling Observer Newsletter Hall of Fame (2005)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "World Class Championship Wrestling",
                    "World Championship Wrestling", "WWE"],
        description="Michael Hayes (Michael Seitz) is an American professional wrestling producer "
                    "and retired wrestler who led the Fabulous Freebirds with Terry Gordy and "
                    "Buddy Roberts. He held the NWA/WCW World Tag Team Championship twice with "
                    "Jimmy Garvin, wrote the Freebirds' theme Badstreet USA, worked as Dok Hendrix "
                    "in the WWF and became a WWE producer and SmackDown head writer. The Freebirds "
                    "entered the WWE Hall of Fame in 2016.",
        sameAs=["https://en.wikipedia.org/wiki/Michael_Hayes_(wrestler)"],
    ),
)
