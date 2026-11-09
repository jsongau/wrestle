# -*- coding: utf-8 -*-
"""Scott Steiner - dossier data.

Compiled November 9, 2026, FROM data/scott-steiner.md (every fact there carries a
source). New page; nothing harvested. Status was searched, not recalled: he is
effectively retired from the ring (last match in 2023 per TJR Wrestling, and his
own "probably not" on a return), a 2022 WWE Hall of Famer with Rick, and still
posts Steiner Math on X (January 1, 2026). No dated 2026 match or WWE appearance
was found; the web budget ran out before a deeper sweep, so the status is "as last
reported."

Sections and deliberate omissions:
  * Slot 5 is "factions": the Steiner Brothers (links /tag-teams/the-steiner-brothers/
    by autolink), nWo Hollywood, the Magnificent Seven, Main Event Mafia, Immortal.
  * Signature section ships with dash ratings. No Observer star rating was verified
    for any Steiner match (the Royal Rumble 2003 one-star figure is secondhand).
    Cards are chosen by award or weight, and signature_lead says so. The Royal
    Rumble 2003 card links the site's moment page explicitly.
  * No walk-out band: no entrance theme title or credit verified.
  * No x_url / ig_url: he posts on X, but the handle was not confirmed in an opened source.
  * No career win-loss total. record.total is the honest row count.
  * Undated or result-unknown bouts (SuperBrawl I 1991, Unbreakable 2019, NWA Hard
    Times 2020, the 2023 last match) are in prose, not the table.
  * Health: only facts of record and his own words (2007 trachea injury, 2003 foot,
    March 6, 2020 collapse and his Fightful quotes). No speculation.
  * The 2015 Hall of Fame ceremony incident (contested, personal) is left out.
"""

ROWS = [
    # ---- WWA / indies, early
    dict(result="W", date="1986-08-14", promo="IND", landmark=True,
         event="WWA, Dearborn, Michigan", opponent="The Great Wojo",
         stip="Wins the WWA World Heavyweight title in his debut year", title="WWA World Heavyweight"),
    dict(result="L", date="1987-05-03", promo="IND",
         event="WWA, Toledo", opponent="The Great Wojo",
         stip="Title change", title="WWA World Heavyweight"),
    # ---- NWA / WCW, first run
    dict(result="W", date="1989-11-01", promo="WCW", type="tag", landmark=True,
         event="NWA, Atlanta", opponent="The Fabulous Freebirds",
         stip="With Rick; first world tag title", title="NWA World Tag Team"),
    dict(result="L", date="1990-05-19", promo="WCW", type="tag",
         event="Capital Combat", opponent="Doom",
         stip="With Rick; title change", title="NWA World Tag Team"),
    dict(result="W", date="1990-08-24", promo="WCW", type="tag",
         event="East Rutherford, New Jersey", opponent="The Midnight Express",
         stip="With Rick", title="NWA US Tag Team"),
    dict(result="D", date="1991-01-30", promo="WCW",
         event="Clash of the Champions XIV", opponent="Ric Flair",
         stip="Time-limit draw", title="WCW World Heavyweight"),
    dict(result="L", date="1991-02-24", promo="WCW", type="tag",
         event="WrestleWar, Phoenix", opponent="Ric Flair, Barry Windham, Sid Vicious & Larry Zbyszko",
         stip="WarGames, with Rick, Sting and Brian Pillman", title=""),
    dict(result="W", date="1991-03-21", promo="NJPW", type="tag", landmark=True,
         event="WCW/New Japan Supershow, Tokyo Dome", opponent="Hiroshi Hase & Kensuke Sasaki",
         stip="With Rick; Observer Match of the Year 1991", title="IWGP Tag Team"),
    dict(result="L", date="1991-11-05", promo="NJPW", type="tag",
         event="New Japan", opponent="Hiroshi Hase & Keiji Muto",
         stip="With Rick; title change", title="IWGP Tag Team"),
    dict(result="L", date="1992-02-29", promo="WCW", type="tag",
         event="SuperBrawl II, Milwaukee", opponent="Arn Anderson & Bobby Eaton",
         stip="With Rick; disqualification after a reversed pinfall, 20:06", title="WCW World Tag Team"),
    dict(result="W", date="1992-05-03", promo="WCW", type="tag",
         event="WCW", opponent="Arn Anderson & Bobby Eaton",
         stip="With Rick; title change", title="WCW World Tag Team"),
    dict(result="W", date="1992-06-26", promo="NJPW", type="tag",
         event="Masters of Wrestling, Tokyo", opponent="Big Van Vader & Bam Bam Bigelow",
         stip="With Rick; second reign", title="IWGP Tag Team"),
    dict(result="L", date="1992-11-22", promo="NJPW", type="tag",
         event="New Japan", opponent="Scott Norton & Tony Halme",
         stip="With Rick; title change", title="IWGP Tag Team"),
    # ---- WWF
    dict(result="W", date="1993-01-24", promo="WWF", type="tag",
         event="Royal Rumble", opponent="The Beverly Brothers",
         stip="With Rick; WWF pay-per-view debut", title=""),
    dict(result="W", date="1993-04-04", promo="WWF", type="tag",
         event="WrestleMania IX", opponent="The Headshrinkers",
         stip="With Rick", title=""),
    dict(result="W", date="1993-06-14", promo="WWF", type="tag", landmark=True,
         event="Raw taping, Columbus", opponent="Money Inc.",
         stip="With Rick; title change", title="WWF Tag Team"),
    dict(result="L", date="1993-06-16", promo="WWF", type="tag",
         event="House show, Rockford", opponent="Money Inc.",
         stip="With Rick; title change", title="WWF Tag Team"),
    dict(result="W", date="1993-06-19", promo="WWF", type="tag",
         event="House show, St. Louis", opponent="Money Inc.",
         stip="With Rick; second reign", title="WWF Tag Team"),
    dict(result="W", date="1993-08-30", promo="WWF", type="tag",
         event="SummerSlam", opponent="The Heavenly Bodies",
         stip="With Rick; title defense", title="WWF Tag Team"),
    dict(result="L", date="1993-09-13", promo="WWF", type="tag",
         event="Raw", opponent="The Quebecers",
         stip="With Rick; title change", title="WWF Tag Team"),
    dict(result="W", date="1993-11-24", promo="WWF", type="tag",
         event="Survivor Series", opponent="The Foreign Fanatics",
         stip="All-Americans with Rick, Lex Luger and The Undertaker; main event", title=""),
    dict(result="L", date="1994-01-22", promo="WWF", type="tag",
         event="Royal Rumble", opponent="The 1994 Rumble field",
         stip="Entrant No. 1, eliminated by Diesel after nine minutes", title=""),
    # ---- WCW, second run
    dict(result="W", date="1996-07-24", promo="WCW", type="tag",
         event="WCW house show", opponent="Harlem Heat",
         stip="With Rick; a three-day reign", title="WCW World Tag Team"),
    dict(result="W", date="1997-01-25", promo="WCW", type="tag",
         event="Souled Out, Cedar Rapids", opponent="The Outsiders",
         stip="With Rick; stripped the next Nitro", title="WCW World Tag Team"),
    dict(result="W", date="1997-10-13", promo="WCW", type="tag",
         event="Nitro, Tampa", opponent="Scott Hall & Syxx",
         stip="With Rick", title="WCW World Tag Team"),
    dict(result="L", date="1998-01-12", promo="WCW", type="tag",
         event="Nitro, Jacksonville", opponent="The Outsiders",
         stip="With Rick; title change", title="WCW World Tag Team"),
    dict(result="W", date="1998-02-09", promo="WCW", type="tag",
         event="Nitro, El Paso", opponent="The Outsiders",
         stip="With Rick; seventh and last reign", title="WCW World Tag Team"),
    dict(result="L", date="1998-02-22", promo="WCW", type="tag", landmark=True,
         event="SuperBrawl VIII, Daly City", opponent="The Outsiders",
         stip="Scott attacks Rick, hands over the belts and joins the nWo", title="WCW World Tag Team"),
    dict(result="L", date="1998-10-25", promo="WCW", type="tag",
         event="Halloween Havoc", opponent="Rick Steiner & Buff Bagwell",
         stip="With The Giant, replacing the injured Scott Hall; title change", title="WCW World Tag Team"),
    dict(result="L", date="1999-03-14", promo="WCW",
         event="Uncensored, Louisville", opponent="Booker T",
         stip="Title change", title="WCW World Television"),
    dict(result="W", date="2000-04-16", promo="WCW",
         event="Spring Stampede", opponent="Mike Awesome",
         stip="US title tournament; Kevin Nash hit Awesome with a crutch", title="WCW United States (vacant)"),
    dict(result="W", date="2000-04-16", promo="WCW", landmark=True,
         event="Spring Stampede", opponent="Sting",
         stip="Tournament final, Vampiro interfered; second US title", title="WCW United States (vacant)"),
    dict(result="L", date="2000-05-24", promo="WCW",
         event="Thunder, Saginaw", opponent="Kevin Nash & Jeff Jarrett",
         stip="Triangle match won by Nash", title="WCW World Heavyweight"),
    dict(result="W", date="2000-11-26", promo="WCW", landmark=True,
         event="Mayhem, Milwaukee", opponent="Booker T",
         stip="Straitjacket Caged Heat, technical submission (Steiner Recliner), 13:10",
         title="WCW World Heavyweight"),
    dict(result="W", date="2000-12-17", promo="WCW",
         event="Starrcade", opponent="Sid Vicious",
         stip="Technical submission (Steiner Recliner), 10:12", title="WCW World Heavyweight"),
    dict(result="W", date="2001-01-14", promo="WCW",
         event="Sin, Indianapolis", opponent="Sid Vicious, Jeff Jarrett & Road Warrior Animal",
         stip="Four corners; Sid broke his leg in the match", title="WCW World Heavyweight"),
    dict(result="L", date="2001-03-05", promo="WCW", type="tag",
         event="Nitro", opponent="Booker T & Diamond Dallas Page",
         stip="With Rick; the Steiners' last WCW match as a team", title=""),
    dict(result="L", date="2001-03-26", promo="WCW", landmark=True,
         event="Nitro, final episode, Panama City Beach", opponent="Booker T",
         stip="Winner take all with the US title; ends a 120-day reign", title="WCW World Heavyweight"),
    # ---- WWA / NJPW 2002
    dict(result="W", date="2002-04-12", promo="IND", landmark=True,
         event="WWA The Eruption, Melbourne", opponent="Nathan Jones",
         stip="Title win", title="WWA World Heavyweight"),
    dict(result="W", date="2002-05-02", promo="NJPW", type="tag",
         event="NJPW 30th Anniversary", opponent="Hiroshi Tanahashi & Kensuke Sasaki",
         stip="With Rick", title=""),
    # ---- WWE
    dict(result="W", date="2003-01-19", promo="WWE", landmark=True,
         event="Royal Rumble, Boston", opponent="Triple H",
         stip="Disqualification after the sledgehammer, 17:03; Triple H retains",
         title="World Heavyweight Championship"),
    dict(result="NC", date="2003-01-20", promo="WWE",
         event="Raw, Providence", opponent="Batista",
         stip="Ends at 1:29 in the beatdown that assembles Evolution (no contest or DQ by source)", title=""),
    dict(result="W", date="2003-02-03", promo="WWE",
         event="Raw, Washington", opponent="Chris Jericho",
         stip="Earns the No Way Out title shot", title=""),
    dict(result="W", date="2003-02-17", promo="WWE", type="tag",
         event="Raw, Columbus", opponent="Triple H & Batista",
         stip="With Booker T, who pinned Triple H", title=""),
    dict(result="L", date="2003-02-23", promo="WWE", landmark=True,
         event="No Way Out, Montreal", opponent="Triple H",
         stip="Pinfall after Evolution's interference and the Pedigree, 13:01",
         title="World Heavyweight Championship"),
    dict(result="L", date="2003-05-18", promo="WWE", type="tag",
         event="Judgment Day", opponent="La Resistance",
         stip="With Test", title=""),
    dict(result="W", date="2003-06-15", promo="WWE",
         event="Bad Blood, Houston", opponent="Test",
         stip="Wins Stacy Keibler's managerial services", title=""),
    dict(result="L", date="2003-09-21", promo="WWE",
         event="Unforgiven, Hershey", opponent="Test",
         stip="Test wins control of Keibler and Steiner", title=""),
    dict(result="L", date="2003-11-16", promo="WWE", type="tag",
         event="Survivor Series", opponent="The opposing team",
         stip="First man eliminated from Team Bischoff", title=""),
    dict(result="L", date="2004-01-19", promo="WWE",
         event="Raw", opponent="Goldberg",
         stip="Triple threat", title=""),
    dict(result="L", date="2004-01-25", promo="WWE", landmark=True,
         event="Royal Rumble", opponent="The 2004 Rumble field",
         stip="Eliminated by Booker T after about six minutes; last WWE match", title=""),
    # ---- TNA
    dict(result="L", date="2006-05-14", promo="TNA", type="tag",
         event="Sacrifice", opponent="Sting & Samoa Joe",
         stip="Tag", title=""),
    dict(result="L", date="2006-06-18", promo="TNA",
         event="Slammiversary", opponent="Samoa Joe",
         stip="Singles", title=""),
    dict(result="L", date="2007-03-11", promo="TNA",
         event="Destination X", opponent="Kurt Angle",
         stip="Singles", title=""),
    dict(result="W", date="2007-10-14", promo="TNA", type="tag", landmark=True,
         event="Bound for Glory, Duluth", opponent="Team 3D",
         stip="With Rick; two-out-of-three-falls tables match", title=""),
    dict(result="W", date="2007-12-02", promo="TNA",
         event="Turning Point", opponent="The Feast or Fired field",
         stip="Grabs a briefcase", title="Feast or Fired"),
    dict(result="W", date="2008-02-10", promo="TNA",
         event="Against All Odds", opponent="Petey Williams",
         stip="Wins both Feast or Fired briefcases", title=""),
    dict(result="L", date="2008-05-11", promo="TNA", landmark=True,
         event="Sacrifice", opponent="Samoa Joe",
         stip="The Steiner Math title shot", title="TNA World Heavyweight"),
    dict(result="L", date="2009-01-11", promo="TNA", type="tag",
         event="Genesis", opponent="Mick Foley, AJ Styles & Brother Devon",
         stip="With Booker T and Cute Kip, Main Event Mafia", title=""),
    dict(result="W", date="2009-07-19", promo="TNA", type="tag", landmark=True,
         event="Victory Road", opponent="Beer Money, Inc.",
         stip="With Booker T; title change", title="TNA World Tag Team"),
    dict(result="L", date="2009-10-18", promo="TNA", type="tag",
         event="Bound for Glory, Irvine", opponent="The British Invasion, Beer Money & Team 3D",
         stip="Four-way Full Metal Mayhem; title change", title="TNA World Tag Team"),
    dict(result="W", date="2009-11-15", promo="TNA",
         event="Turning Point", opponent="Bobby Lashley",
         stip="Falls Count Anywhere", title=""),
    dict(result="L", date="2009-12-20", promo="TNA",
         event="Final Resolution", opponent="Bobby Lashley",
         stip="Last Man Standing", title=""),
    # ---- indies 2010s
    dict(result="W", date="2010-04-24", promo="IND",
         event="WWC, Puerto Rico", opponent="Ray Gonzalez",
         stip="Title change", title="WWC Universal Heavyweight"),
    dict(result="L", date="2015-06-07", promo="IND",
         event="Legends of Wrestling, Citi Field", opponent="Rob Van Dam",
         stip="Pinfall; Goldberg speared Steiner afterward", title=""),
    # ---- Impact 2017-2019
    dict(result="W", date="2018-04-22", promo="TNA", type="tag",
         event="Impact Redemption", opponent="The tag champions",
         stip="With Eli Drake; title change", title="Impact World Tag Team"),
    dict(result="L", date="2018-05-17", promo="TNA", type="tag",
         event="Impact", opponent="DJZ & Andrew Everett",
         stip="With Eli Drake; title change", title="Impact World Tag Team"),
    dict(result="L", date="2018-05-31", promo="TNA",
         event="Impact", opponent="Eli Drake",
         stip="Singles, after the split", title=""),
    dict(result="L", date="2019-03-23", promo="IND", type="tag",
         event="Grind City Wrestling, Memphis", opponent="Jerry Lawler & Rikishi",
         stip="With Rick; inaugural GCW tag titles", title=""),
]

DATA = dict(
    slug="scott-steiner",
    name="Scott Steiner",
    realname="Scott Rechsteiner",
    epithet="Big Poppa Pump",
    hook="Record, Titles &amp; the Freak",
    art="scott-steiner",

    meta_desc=("Scott Steiner, Big Poppa Pump: Michigan All-American, seven-time WCW World Tag "
               "champion with Rick, WCW World Heavyweight Champion, two-time US and TV champion, "
               "the 2003 Triple H feud, TNA tag gold, Steiner Math, 2022 Hall of Famer, Bron "
               "Breakker's uncle. Sourced record."),
    og_desc=("Big Poppa Pump: the Steiner Brothers, the 1998 nWo turn, the WCW World title at "
             "Mayhem 2000, Triple H at the Royal Rumble, Steiner Math and the Hall of Fame, all sourced."),
    tw_desc="Scott Steiner: Michigan suplex machine, tag team great, then Big Poppa Pump and a WCW world champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1986",
    height_imp="6&#8242;1&#8243;",
    weight_lb="276",
    world_titles="1",
    vitals_tagline="Freak genetics",
    support_note="Shop &middot; Watch &middot; Profile",
    sp_items=[
        dict(ic="BP", title="Big Poppa Pump Merch", sub="Legends gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="HOF", title="Hall of Fame 2022", sub="The Steiner Brothers · WWE.com",
             tag="Watch", href="https://www.wwe.com/shows/wwe-hall-of-fame/class-of-2022/article/wwe-hall-of-fame-class-of-2022-induction-ceremony"),
        dict(ic="M", title="Michigan Wrestling", sub="U-M on the Steiners",
             tag="Read", href="https://mgoblue.com/news/2022/3/28/u-m-alums-pro-wrestling-legends-steiner-brothers-to-be-inducted-to-wwe-hof"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/scott-steiner"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2022 &middot; WCW World Champion 2000 &middot; Michigan All-American",
    hero_tag="Bay City, Michigan &middot; billed from Detroit &middot; <em>WCW &middot; New Japan &middot; "
             "WWF/WWE &middot; TNA &middot; 1986&ndash;2023 in the ring</em>",
    now_label="NOW",
    now_bold="Retired from the ring, Hall of Famer",
    now_tail=(" &middot; last match in 2023 as reported; said &ldquo;probably not&rdquo; to a return; "
              "still posts Steiner Math, and has said he would help nephew Bron Breakker on WWE TV"),
    hstats=[
        dict(value="7",    x=True,  label="WCW World Tag Titles"),
        dict(value="1",    x=True,  label="WCW World Heavyweight"),
        dict(value="11",   x=True,  label="Tag Titles, 3 Promotions"),
        dict(value="2022", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From the Michigan mat to Big Poppa Pump",
    vlabel="Est. 1986 &middot; Bay City, Michigan",
    mono="BP",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Scott Steiner</b> had two careers. "
        "The first was as Rick Steiner's partner in the <b>Steiner Brothers</b>, the suplex team "
        "that won the NWA/WCW World Tag Team Championship seven times, the IWGP tag titles twice "
        "and the WWF tag titles twice. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">11&times;</span>'
        '<span class="pull-cap">world tag team title reigns with Rick across WCW, New Japan and the WWF</span></span>'
        "The second began at SuperBrawl VIII on February 22, 1998, when he attacked Rick in the "
        "middle of a title defense, handed the belts to The Outsiders and joined the nWo. Within "
        "months he was blond, enormous and calling himself <b>Big Poppa Pump</b>. On November 26, "
        "2000 at Mayhem he choked out Booker T in a cage to become WCW World Heavyweight "
        "Champion, and he held the title until the last Nitro on March 26, 2001.",

        "He was born Scott Rechsteiner in Bay City, Michigan, on July 29, 1962, and wrestled on "
        "scholarship at the University of Michigan. He was a Big Ten runner-up three straight "
        "years and an NCAA All-American in 1986, sixth in the country as a senior. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1986</span>'
        '<span class="pull-cap">NCAA Division I All-American, sixth as a Michigan senior</span></span>'
        "He debuted the same year in the Indianapolis WWA and won its world title from The Great "
        "Wojo on August 14, 1986. By 1989 he was in WCW beside Rick. The Wrestling Observer twice "
        "named the Frankensteiner, his flipping huracanrana, the Best Wrestling Maneuver, and the "
        "brothers' March 21, 1991 Tokyo Dome win over Hiroshi Hase and Kensuke Sasaki was its "
        "Match of the Year.",

        "The singles years ran hot. He held the WCW United States title twice, from April 11, "
        "1999 and from the April 16, 2000 Spring Stampede tournament, and the Television title "
        "twice. He came to WWE at Survivor Series 2002, beat Triple H in an arm-wrestling match "
        "and then by disqualification at the Royal Rumble on January 19, 2003, and lost the "
        "rematch at No Way Out. That feud has "
        '<a href="/moments/triple-h-vs-scott-steiner-2002/">its own page on this site</a>. '
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2009</span>'
        '<span class="pull-cap">TNA World Tag Team champion with Booker T, Victory Road, July 19</span></span>'
        "In TNA he joined the Main Event Mafia, won the TNA World Tag Team title with Booker T in "
        "2009 and the Impact tag title with Eli Drake in 2018, and cut the May 2008 promo fans "
        "still quote as Steiner Math.",

        "The Royal Rumble 2003 match is often blamed on Triple H, with fan videos claiming he "
        "sabotaged it. No primary source supports that. Jim Ross, asked whether Triple H "
        "sandbagged Steiner, said &ldquo;Hell no.&rdquo; Steiner's own explanation is his body: "
        "&ldquo;My foot was totally paralysed, that was before I got the surgery on it.&rdquo; "
        "He had foot surgery in July 2004 and spent about eight months in a cast. The match did "
        "win the Observer's Worst Worked Match award for 2003, and both of those things are true "
        "at once.",

        "He has spoken openly about his health. A kick to the throat at a June 3, 2007 house "
        "show tore his trachea. On March 6, 2020 he collapsed backstage at an Impact taping in "
        "Atlanta and needed a heart procedure; he said afterward, &ldquo;I actually do not "
        "remember walking to the ring, talking, walking back to the ring, collapsing.&rdquo; "
        "WWE inducted the Steiner Brothers into its Hall of Fame on April 1, 2022, and the man "
        "who inducted them was Rick's son, Bron Breakker, who uses his uncle's Steiner Recliner. "
        "Steiner last wrestled in 2023, as reported, and when asked about a return he said "
        "&ldquo;Probably not. Let the younger guys do their thing.&rdquo;",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "WCW", "NJPW", "WWF", "WWE", "TNA"],
        promo_labels={"IND": "Indies &amp; WWA", "WCW": "NWA / WCW", "NJPW": "New Japan",
                      "WWF": "WWF", "WWE": "WWE", "TNA": "TNA / Impact"},
        stats=[
            ("7&times;", "WCW World Tag"),
            ("1&times;", "WCW World title"),
            ("2&times;", "US titles"),
            ("2&times;", "TV titles"),
            ("2009",     "TNA Tag title"),
            ("2004",     "Last WWE match"),
        ],
        lead=("Documented bouts and title changes from 1986 to 2019, a highlight subset and not a "
              "career count. No career win&ndash;loss total is published because none was verified. "
              "Matches with no confirmed result, like SuperBrawl I in 1991 and his final TNA bout in "
              "2019, stay in the prose. Filter by promotion or match type, tap a column header to "
              "sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("No Observer star rating was verified for any of these, so each card carries a "
                    "dash. They are here for what they won or what they changed."),
    signature=[
        dict(rating="&mdash;", event="WCW/New Japan Supershow, Tokyo Dome", opponent="Hiroshi Hase & Kensuke Sasaki",
             stip="IWGP tag titles, March 21, 1991; Observer Match of the Year"),
        dict(rating="&mdash;", event="SuperBrawl I", opponent="Lex Luger & Sting",
             stip="With Rick; PWI Match of the Year 1991"),
        dict(rating="&mdash;", event="SuperBrawl VIII", opponent="The Outsiders",
             stip="February 22, 1998; he turns on Rick and joins the nWo"),
        dict(rating="&mdash;", event="Mayhem 2000", opponent="Booker T",
             stip="Straitjacket Caged Heat; wins the WCW World Heavyweight Championship"),
        dict(rating="&mdash;", event="Royal Rumble 2003", opponent="Triple H",
             stip="World title match, won by DQ; the Observer's Worst Worked Match of 2003",
             url="/moments/triple-h-vs-scott-steiner-2002/"),
        dict(rating="&mdash;", event="Bound for Glory 2007", opponent="Team 3D",
             stip="With Rick; two-out-of-three-falls tables match"),
    ],

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",         "WCW World title"),
            ("7&times;",  "WCW World Tag"),
            ("2&times;",  "WWF Tag"),
            ("2&times;",  "IWGP Tag"),
        ],
        lead=("One major world title, the WCW World Heavyweight Championship. Wikipedia calls him a "
              "four-time world champion by adding the WWA (twice) and WWC Universal titles; this page "
              "counts only WCW's. The tag record is the deepest in the family: eleven world tag reigns "
              "with Rick across three promotions."),
        rows=[
            dict(ic="W", name="WCW World Heavyweight Championship", count="1",
                 sub="November 26, 2000, Mayhem, Milwaukee, over Booker T &middot; lost to Booker T on the "
                     "final Nitro, March 26, 2001 &middot; made him WCW&rsquo;s eighth Triple Crown champion"),
            dict(ic="US", name="WCW United States Heavyweight Championship", count="2",
                 sub="April 11, 1999, stripped mid-1999 after a back injury &middot; April 16, 2000, Spring "
                     "Stampede, tournament final over Sting"),
            dict(ic="TV", name="WCW World Television Championship", count="2",
                 sub="Fall 1992, from Ricky Steamboat, vacated when the Steiners left for the WWF &middot; "
                     "early 1999, lost to Booker T at Uncensored, March 14, 1999"),
            dict(ic="T", name="NWA/WCW World Tag Team Championship", count="7",
                 sub="With Rick &middot; first November 1, 1989, Atlanta, from the Fabulous Freebirds &middot; "
                     "last won February 9, 1998, lost February 22, 1998 when Scott turned on Rick"),
            dict(ic="UT", name="NWA/WCW United States Tag Team Championship", count="1",
                 sub="With Rick &middot; August 24, 1990, East Rutherford, from the Midnight Express"),
            dict(ic="IW", name="IWGP Tag Team Championship", count="2",
                 sub="With Rick &middot; March 21, 1991 from Hase and Sasaki &middot; June 26, 1992 from "
                     "Vader and Bam Bam Bigelow"),
            dict(ic="WF", name="WWF Tag Team Championship", count="2",
                 sub="With Rick &middot; June 14, 1993, Columbus, from Money Inc. &middot; June 19, 1993, "
                     "St. Louis &middot; lost to the Quebecers September 13, 1993"),
            dict(ic="TN", name="TNA World Tag Team Championship", count="1",
                 sub="With Booker T &middot; July 19, 2009, Victory Road, from Beer Money, Inc. &middot; "
                     "lost October 18, 2009, Bound for Glory"),
            dict(ic="IM", name="Impact World Tag Team Championship", count="1",
                 sub="With Eli Drake &middot; April 22, 2018, Redemption &middot; lost May 17, 2018 to DJZ "
                     "and Andrew Everett"),
            dict(ic="WA", name="WWA World Heavyweight Championship", count="2",
                 sub="Indianapolis WWA, August 14, 1986, from The Great Wojo &middot; World Wrestling "
                     "All-Stars, April 12, 2002, Melbourne, over Nathan Jones"),
            dict(ic="PR", name="WWC Universal Heavyweight Championship", count="1",
                 sub="April 24, 2010, from Ray Gonz&aacute;lez; stripped May 29, 2010"),
            dict(ic="CW", name="CWA World Tag Team Championship", count="3",
                 sub="Memphis, 1988&ndash;1989 &middot; twice with Billy Joe Travis, once with Jed Grundy"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2022, with Rick, as the Steiner Brothers &middot; April 1, 2022, Dallas, "
                     "inducted by Bron Breakker &middot; also Tragos/Thesz (2014) and Memphis (2021) halls"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Rick first, then everyone who needed muscle.",
        cards=[
            dict(era="WCW &middot; WWF &middot; NJPW &middot; 1989&ndash;1998",
                 name="The Steiner Brothers",
                 members="Rick Steiner, Scott Steiner",
                 desc="Seven WCW World Tag reigns, two IWGP, two WWF, one US Tag. Two Michigan amateur "
                      "wrestlers built around suplexes. Reunited in TNA in 2007 and inducted into "
                      "the WWE Hall of Fame in 2022."),
            dict(era="WCW &middot; 1998&ndash;1999",
                 name="nWo Hollywood",
                 members="Hollywood Hogan, Scott Hall, The Giant, Buff Bagwell, Scott Steiner",
                 desc="He joined by betraying Rick at SuperBrawl VIII and led the group from November "
                      "1998 while Hogan was away. He turned on Buff Bagwell in March 1999."),
            dict(era="WCW &middot; 2001",
                 name="The Magnificent Seven",
                 members="Led by Ric Flair; Scott Steiner as world champion",
                 desc="Flair's last WCW stable, formed in January 2001 around Steiner's title reign. "
                      "WCW closed two months later."),
            dict(era="TNA &middot; 2008&ndash;2009",
                 name="Main Event Mafia",
                 members="Kurt Angle, Sting, Kevin Nash, Booker T, Scott Steiner",
                 desc="He joined on October 30, 2008 and turned on his old partner Petey Williams on "
                      "November 13. With Booker T he won the TNA World Tag Team title in July 2009."),
            dict(era="TNA &middot; 2011&ndash;2012",
                 name="Immortal",
                 members="Joined June 30, 2011",
                 desc="His last TNA group before his March 2012 release and the lawsuits that followed."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="The amateur, the partner, the Freak, the mathematician.",
        cards=[
            dict(mono="UM", era="Michigan &middot; 1981&ndash;1986", name="The All-American",
                 desc="Scholarship wrestler, three-time Big Ten runner-up, sixth at the 1986 NCAAs. "
                      "Graduated with an education degree."),
            dict(mono="SR", era="WWA &middot; CWA &middot; 1986&ndash;1989", name="Scott Rechsteiner",
                 desc="Trained by Jerry Graham Jr. and The Sheik. Wrestled under his real name and "
                      "won the WWA world title in his first year."),
            dict(mono="SB", era="WCW &middot; WWF &middot; 1989&ndash;1997", name="The younger Steiner",
                 desc="The Frankensteiner and the suplexes. Half of a tag team that held "
                      "titles in WCW, New Japan and the WWF."),
            dict(mono="BP", era="WCW &middot; 1998&ndash;2001", name="Big Poppa Pump",
                 desc="Blond, goateed and huge after his 1997 transformation. Briefly White Thunder and "
                      "Superstar, then Big Poppa Pump, the Big Bad Booty Daddy and a world champion."),
            dict(mono="FR", era="WWE &middot; 2002&ndash;2004", name="The Freak",
                 desc="Returned at Survivor Series 2002 as a face, strong enough to beat Triple H at "
                      "arm wrestling and hurt enough that the matches fell short."),
            dict(mono="SM", era="TNA &middot; 2006&ndash;2019", name="Steiner Math",
                 desc="Jeff Jarrett's bodyguard, Christian Cage's consultant, a Main Event Mafia "
                      "member, and the author of the May 1, 2008 odds promo."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Ann Arbor to the Hall of Fame, by way of WCW, the WWF, New Japan and TNA.",
        rows=[
            dict(year="1986", title="All-American, then pro",
                 desc="Sixth at the NCAA championships for Michigan; debuts in the WWA and takes its "
                      "world title from The Great Wojo on August 14."),
            dict(year="1989", title="Into WCW with Rick",
                 desc="Debuts at Chi-Town Rumble at his brother's side. First World Tag title November 1 "
                      "in Atlanta."),
            dict(year="1991", title="Tokyo Dome",
                 desc="Draws Ric Flair for the world title on January 30. Takes the IWGP tag titles from "
                      "Hase and Sasaki on March 21, the Observer's Match of the Year."),
            dict(year="1992", title="TV champion, then gone",
                 desc="Second IWGP reign June 26, WCW TV title in the fall, then leaves for the WWF in "
                      "November over a dispute with Bill Watts."),
            dict(year="1993", title="WWF tag champions",
                 desc="Appear on the first Monday Night Raw; beat the Headshrinkers at WrestleMania IX; win the "
                      "WWF tag titles twice in June; headline Survivor Series."),
            dict(year="1995", title="ECW",
                 desc="A three-month ECW run from July 28 to October 28."),
            dict(year="1996", title="Back in WCW",
                 desc="Returns on the March 11 Nitro; tag title wars with Harlem Heat and The Outsiders."),
            dict(year="1998", title="The turn",
                 desc="Attacks Rick at SuperBrawl VIII on February 22 and joins the nWo. Becomes Big "
                      "Poppa Pump and leads nWo Hollywood by November."),
            dict(year="1999", title="US and TV champion",
                 desc="Wins the US title April 11; loses the TV title to Booker T March 14. A back injury "
                      "costs him the US belt."),
            dict(year="2000", title="World champion",
                 desc="Wins the Spring Stampede US title tournament April 16, turns on Kevin Nash July 9, "
                      "and beats Booker T for the WCW title at Mayhem on November 26."),
            dict(year="2001", title="The last Nitro",
                 desc="Loses the title to Booker T on March 26 as WCW closes."),
            dict(year="2002", title="WWA and WWE",
                 desc="WWA world champion April 12 in Melbourne; signs with WWE in October and returns at "
                      "Survivor Series on November 17."),
            dict(year="2003", title="Triple H",
                 desc="Beats him by DQ at the Royal Rumble, loses at No Way Out, then the Test and Stacy "
                      "Keibler storyline."),
            dict(year="2004", title="Released",
                 desc="Last WWE match at the Royal Rumble January 25; foot surgery in July; released "
                      "August 17."),
            dict(year="2006", title="TNA",
                 desc="Debuts at Destination X on March 12 as Jeff Jarrett's muscle."),
            dict(year="2007", title="The Steiners reunite",
                 desc="Trachea torn at a June 3 house show; beats Team 3D with Rick at Bound for Glory."),
            dict(year="2008", title="Steiner Math",
                 desc="The May 1 promo, a world title loss to Samoa Joe at Sacrifice, then the Main Event "
                      "Mafia in October."),
            dict(year="2009", title="TNA tag champion",
                 desc="Wins the TNA World Tag Team title with Booker T on July 19."),
            dict(year="2018", title="Impact tag champion",
                 desc="With Eli Drake at Redemption on April 22, lost May 17."),
            dict(year="2020", title="The collapse",
                 desc="Collapses at an Impact taping on March 6 and has a heart procedure."),
            dict(year="2022", title="Hall of Fame",
                 desc="Inducted with Rick on April 1 in Dallas by Bron Breakker."),
            dict(year="2026", title="Steiner Math lives",
                 desc="Retired from the ring as last reported; opens the year with a Steiner Math post "
                      "on X and talks up his nephew."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Family first. Then everyone else.",
        cards=[
            dict(name="Rick Steiner",
                 desc="Partner from 1989 until Scott attacked him at SuperBrawl VIII on February 22, "
                      "1998. Rick and Buff Bagwell then beat Scott and The Giant for the tag titles at "
                      "Halloween Havoc 1998. They reunited in TNA in 2007."),
            dict(name="Triple H", slug="triple-h",
                 desc="An arm-wrestling loss on December 23, 2002 Raw, a bench-press brawl, a DQ loss "
                      "at the 2003 Royal Rumble, and a pinfall win at No Way Out on February 23, 2003."),
            dict(name="Booker T", slug="booker-t",
                 desc="Took the TV title from Steiner in 1999, lost the WCW title to him at Mayhem 2000, "
                      "won it back on the final Nitro, and later held TNA tag gold with him."),
            dict(name="Samoa Joe", slug="samoa-joe",
                 desc="Beat him at Slammiversary 2006 and in the Sacrifice 2008 world title match that "
                      "Steiner Math was written for."),
            dict(name="Sid Vicious", slug="sycho-sid",
                 desc="Steiner attacked him on the night of his fake December 1999 retirement, then beat "
                      "him at Starrcade 2000 and in the Sin 2001 four corners match."),
            dict(name="Test",
                 desc="Tag partner turned rival over Stacy Keibler: Steiner won her services at Bad "
                      "Blood 2003, Test won them back and beat him at Unforgiven."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Steiner Math",
        lead="The promos outlived the matches.",
        rows=[
            dict(when="2000", title="Charmed", kind="TV",
                 desc="Season 3, episode &ldquo;Wrestling with Demons.&rdquo;"),
            dict(when="2001", title="The Jersey", kind="TV",
                 desc="Episode &ldquo;The Sadie Incident,&rdquo; with Booker T."),
            dict(when="2008", title="Steiner Math", kind="Promo",
                 desc="The May 1, 2008 TNA promo on his odds against Samoa Joe. He still revives the bit "
                      "on X, most recently on January 1, 2026."),
            dict(when="2017", title="1 Chor 2 Mastikhor", kind="Film",
                 desc="A Costa Rican and Indian film."),
            dict(when="2022", title="Judge Steve Harvey", kind="TV",
                 desc="A cameo with promoter Ronnie Gossett, reported March 30, 2022."),
            dict(when="2025&ndash;26", title="Interviews", kind="Talk",
                 desc="Casual Conversations (a ring return: &ldquo;Probably not&rdquo;), a Geek'd Con "
                      "panel, and CBS Sports' Shak Wrestling on Bron Breakker."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("11",   "World tag reigns with Rick"),
            ("2&times;", "Observer Best Maneuver"),
            ("8th",  "WCW Triple Crown champion"),
        ],
        rows=[
            dict(name="NCAA Division I All-American, 1986",
                 sub="Sixth as a Michigan senior; Big Ten runner-up in 1984, 1985 and 1986."),
            dict(name="WCW Triple Crown champion",
                 sub="World, US and TV titles; the eighth man to complete it, per Wikipedia."),
            dict(name="Tag titles in WCW, New Japan and the WWF",
                 sub="Seven WCW World, two IWGP and two WWF reigns with Rick."),
            dict(name="Observer Match of the Year, 1991",
                 sub="With Rick over Hiroshi Hase and Kensuke Sasaki, Tokyo Dome, March 21, 1991."),
            dict(name="PWI Match of the Year, 1991",
                 sub="With Rick against Lex Luger and Sting at SuperBrawl I."),
            dict(name="The Frankensteiner",
                 sub="Wrestling Observer Best Wrestling Maneuver in 1989 and 1990."),
            dict(name="PWI and Observer Tag Team of the Year",
                 sub="PWI 1990 and 1993; Observer 1990."),
            dict(name="No. 6 in the 1991 PWI 500",
                 sub="As a tag team wrestler, the year of the Tokyo Dome match."),
            dict(name="Three halls of fame",
                 sub="George Tragos/Lou Thesz (2014), Memphis (2021), WWE (2022)."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The Observer's "
                  "Worst Worked Match award for 2003 is on the record too."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/scott-steiner"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Scott_Steiner"),
        dict(k="WWE.com", v="Hall of Fame 2022 ceremony",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/class-of-2022/article/wwe-hall-of-fame-class-of-2022-induction-ceremony"),
        dict(k="Michigan Athletics", v="The Steiners at U-M",
             href="https://mgoblue.com/news/2022/3/28/u-m-alums-pro-wrestling-legends-steiner-brothers-to-be-inducted-to-wwe-hof"),
        dict(k="Fightful", v="His account of the 2020 health scare",
             href="https://fightful.com/wrestling/scott-steiner-uses-steiner-math-address-health-scare-says-he-doesn-t-remember-what-happened"),
        dict(k="TJR Wrestling", v="On a ring return: probably not",
             href="https://tjrwrestling.net/news/in-ring-career-over-for-wwe-hall-of-famer"),
        dict(k="Ringside News", v="Steiner Math, January 1, 2026",
             href="https://www.ringsidenews.com/scott-steiner-drops-savage-steiner-math-promo-destroy-lazy-new-year-resolutions"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/scott-steiner.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Scott Steiner retired?",
            a="From the ring, effectively yes. TJR Wrestling reported his last match was in 2023, and asked "
              "about a return he said &ldquo;Probably not. Let the younger guys do their thing.&rdquo; He "
              "has said he would appear on WWE TV to help his nephew Bron Breakker. No 2026 match had been "
              "reported as of November 9, 2026.",
            q_ld="Is Scott Steiner retired from wrestling?",
            a_ld="Scott Steiner is effectively retired from in-ring competition. His last reported match was "
                 "in 2023, and when asked about returning he said probably not. As of November 9, 2026 no "
                 "new match had been reported, though he has said he would help his nephew Bron Breakker "
                 "on WWE programming."),
        dict(
            q="How is Scott Steiner related to Bron Breakker?",
            a="He is Bron Breakker's uncle. Breakker, born Bronson Rechsteiner, is the son of Rick Steiner, "
              "Scott's older brother. Breakker inducted the <b>Steiner Brothers</b> into the WWE Hall of "
              "Fame on April 1, 2022, and uses his uncle's Steiner Recliner.",
            q_ld="How is Scott Steiner related to Bron Breakker?",
            a_ld="Scott Steiner is Bron Breakker's uncle. Bron Breakker, born Bronson Rechsteiner, is the son "
                 "of Rick Steiner, Scott's brother. Breakker inducted the Steiner Brothers into the WWE Hall "
                 "of Fame on April 1, 2022."),
        dict(
            q="When did Scott Steiner win the WCW World Heavyweight Championship?",
            a="On November 26, 2000 at Mayhem in Milwaukee, beating Booker T in a Straitjacket Caged Heat "
              "match with the Steiner Recliner. He lost it back to Booker T on the final Nitro, March 26, "
              "2001.",
            q_ld="When did Scott Steiner win the WCW World Heavyweight Championship?",
            a_ld="Scott Steiner won the WCW World Heavyweight Championship on November 26, 2000 at WCW Mayhem "
                 "in Milwaukee, defeating Booker T. He lost it to Booker T on the final episode of WCW "
                 "Monday Nitro on March 26, 2001."),
        dict(
            q="Why did Scott Steiner turn on Rick Steiner?",
            a="As a storyline, at SuperBrawl VIII on February 22, 1998, he attacked Rick during a tag title "
              "defense against The Outsiders, handed them the belts and joined the nWo. He had changed his "
              "look in 1997 and had been leaving Rick alone in tag matches for weeks before it.",
            q_ld="When did Scott Steiner turn on Rick Steiner?",
            a_ld="Scott Steiner turned on his brother Rick at WCW SuperBrawl VIII on February 22, 1998, during "
                 "a tag team title defense against The Outsiders, and joined the nWo."),
        dict(
            q="Did Scott Steiner beat Triple H?",
            a="Yes, by disqualification, at the Royal Rumble on January 19, 2003, so Triple H kept the World "
              "Heavyweight Championship. He also won their arm-wrestling match on the December 23, 2002 Raw. "
              "Triple H pinned him at No Way Out on February 23, 2003.",
            q_ld="Did Scott Steiner ever beat Triple H?",
            a_ld="Scott Steiner beat Triple H by disqualification at the Royal Rumble on January 19, 2003, "
                 "and Triple H retained the World Heavyweight Championship. Triple H pinned Steiner at No "
                 "Way Out on February 23, 2003."),
        dict(
            q="What is Steiner Math?",
            a="A TNA promo from May 1, 2008, before his Sacrifice title match with Samoa Joe, in which Steiner "
              "worked out his odds with invented percentages. It became one of the most quoted promos in "
              "wrestling, and he still posts new versions on X.",
            q_ld="What is Steiner Math?",
            a_ld="Steiner Math is a TNA Wrestling promo Scott Steiner cut in May 2008 before his title match "
                 "against Samoa Joe at Sacrifice, built around nonsensical percentages about his odds of "
                 "winning. It remains one of wrestling's most quoted promos."),
        dict(
            q="What happened to Scott Steiner in 2020?",
            a="He collapsed backstage at an Impact taping in Atlanta on March 6, 2020, was hospitalized and "
              "had a heart procedure. He told Fightful he did not remember walking to the ring or "
              "collapsing. A week later he appeared at an independent show and cut a promo instead of "
              "wrestling.",
            q_ld="What happened to Scott Steiner in 2020?",
            a_ld="On March 6, 2020, Scott Steiner collapsed backstage at an Impact Wrestling taping in Atlanta, "
                 "was hospitalized and underwent a heart procedure. He later said he did not remember the "
                 "collapse."),
        dict(
            q="How many tag team titles did the Steiner Brothers win?",
            a="Seven NWA/WCW World Tag Team reigns, two IWGP and two WWF, plus one US Tag reign. Scott added "
              "a TNA World Tag title with Booker T in 2009 and the Impact tag title with Eli Drake in 2018.",
            q_ld="How many tag team championships did Scott Steiner win?",
            a_ld="With Rick Steiner, Scott Steiner won the NWA/WCW World Tag Team Championship seven times, "
                 "the IWGP Tag Team Championship twice, the WWF Tag Team Championship twice and the US Tag "
                 "Team Championship once. He also won the TNA World Tag Team Championship with Booker T in "
                 "2009 and the Impact World Tag Team Championship with Eli Drake in 2018."),
        dict(
            q="Did Scott Steiner wrestle in college?",
            a="Yes, at the University of Michigan on scholarship. He was a Big Ten runner-up in 1984, 1985 "
              "and 1986 and an NCAA Division I All-American in 1986, placing sixth.",
            q_ld="Did Scott Steiner wrestle at the University of Michigan?",
            a_ld="Yes. Scott Steiner wrestled for the University of Michigan, finished as Big Ten runner-up "
                 "three times and was a 1986 NCAA Division I All-American, placing sixth."),
        dict(
            q="Is Scott Steiner in the WWE Hall of Fame?",
            a="Yes, Class of 2022, with Rick as the Steiner Brothers. They opened the ceremony in Dallas on "
              "April 1, 2022.",
            q_ld="Is Scott Steiner in the WWE Hall of Fame?",
            a_ld="Yes. Scott Steiner was inducted into the WWE Hall of Fame on April 1, 2022 in Dallas, as "
                 "part of the Steiner Brothers with his brother Rick, inducted by Bron Breakker."),
        dict(
            q="What were Scott Steiner's finishing moves?",
            a="The Frankensteiner, the Steiner Screwdriver and the Steiner Recliner, a camel clutch.",
            q_ld="What were Scott Steiner's finishing moves?",
            a_ld="Scott Steiner's signature moves were the Frankensteiner, the Steiner Screwdriver and the "
                 "Steiner Recliner camel clutch."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Scott Rechsteiner", sub="per Wikipedia"),
        dict(label="Born", value="July 29, 1962", sub="Bay City, Michigan &middot; age 64"),
        dict(label="Billed from", value="Detroit, Michigan", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed by WWE.com"),
        dict(label="Weight", value="276 lb", sub="125 kg &middot; as billed"),
        dict(label="College", value="University of Michigan", sub="1986 NCAA All-American"),
        dict(label="Trained by", value="Jerry Graham Jr. &middot; The Sheik"),
        dict(label="Debut", value="1986", sub="Indianapolis WWA"),
        dict(label="Last WWE match", value="January 25, 2004", sub="Royal Rumble"),
        dict(label="Last match", value="2023", sub="as reported by TJR Wrestling; details unconfirmed"),
        dict(label="Finisher", value="Steiner Recliner", sub="camel clutch; also the Frankensteiner"),
        dict(label="Hall of Fame", value="WWE Class of 2022", sub="with Rick, inducted by Bron Breakker"),
        dict(label="Family", value="Brother Rick Steiner &middot; nephew Bron Breakker"),
        dict(label="Also known as", value="Big Poppa Pump &middot; Big Bad Booty Daddy"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1962-07-29",
    bornplace="Bay City, Michigan, United States",
    nationality="United States",
    alumni="University of Michigan",
    height_cm=185,
    weight_kg=125,
    ld=dict(
        alternateName=["Big Poppa Pump", "Scott Rechsteiner", "Big Bad Booty Daddy"],
        award=["WCW World Heavyweight Championship (1 reign, 2000-2001)",
               "WCW United States Heavyweight Championship (2 reigns)",
               "WCW World Television Championship (2 reigns)",
               "NWA/WCW World Tag Team Championship (7 reigns, with Rick Steiner)",
               "NWA/WCW United States Tag Team Championship (1 reign, with Rick Steiner)",
               "IWGP Tag Team Championship (2 reigns, with Rick Steiner)",
               "WWF Tag Team Championship (2 reigns, with Rick Steiner)",
               "TNA World Tag Team Championship (1 reign, with Booker T, 2009)",
               "Impact World Tag Team Championship (1 reign, with Eli Drake, 2018)",
               "WWE Hall of Fame (Class of 2022, as the Steiner Brothers)",
               "NCAA Division I All-American (1986)"],
        knowsAbout=["Professional wrestling", "Amateur wrestling", "WCW", "WWE", "TNA Wrestling",
                    "New Japan Pro-Wrestling"],
        description="Scott Steiner is an American professional wrestler known as Big Poppa Pump. A 1986 "
                    "NCAA All-American at the University of Michigan, he won seven WCW World Tag Team "
                    "Championships, two IWGP and two WWF tag titles with his brother Rick as the Steiner "
                    "Brothers. He turned on Rick in 1998, joined the nWo, and won the WCW World "
                    "Heavyweight Championship in 2000, along with two US and two Television titles. He "
                    "feuded with Triple H in WWE in 2003, won tag titles in TNA, and was inducted into the "
                    "WWE Hall of Fame in 2022. He is the uncle of Bron Breakker.",
        sameAs=["https://en.wikipedia.org/wiki/Scott_Steiner",
                "https://www.wwe.com/superstars/scott-steiner"],
    ),
)
