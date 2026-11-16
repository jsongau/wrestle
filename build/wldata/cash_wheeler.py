# -*- coding: utf-8 -*-
"""Cash Wheeler - dossier data.

Compiled November 16, 2026, FROM data/cash-wheeler.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest. Researched
together with Dax Harwood (build/wldata/dax_harwood.py); the FTR tag rows are
shared, and Cash's 2018 pin of Roman Reigns is added as his own row.

Status was searched, not recalled: as of 2026-11-16 FTR are active in AEW. They
lost a best-of-five series to the Motor City Machine Guns 3-2 on November 11,
2026. They hold the RevPro Undisputed British Tag Team Championship (won
August 29, 2026; no later defense found, flagged).

Sections and deliberate omissions:
  * No Signature section: no star-rated match that is Cash's own was
    confirmed; the trilogy ratings live in the rivalry copy.
  * No walk-out theme band: no entrance-theme credit was verified.
  * No AEW singles rows: none was confirmed in an opened source. Wrazzlin's
    "9-7 singles record" contradicts its own timeline and is not used. The
    page says this plainly rather than padding.
  * Legal case: one neutral sentence with the outcome (charge dropped, May
    2024), per the brief, sourced to Fox 35 Orlando and Wikipedia.
  * The 2022 Crockett Cup was a Briscoes win; FTR were not in it.
  * No x_url / ig_url: handles not verified. No career win-loss total.
  * The AAA title loss (December 2022) has conflicting dates, so it is in the
    titles section and not the record table.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- NXT: The Mechanics, Dash and Dawson, The Revival
    dict(result="L", date="2014-07-17", promo="NXT", type="tag",
         event="NXT", opponent="Bull Dempsey & Mojo Rawley",
         stip="First televised team match (date flagged in the .md)", title=""),
    dict(result="W", date="2015-07-29", promo="NXT", type="tag",
         event="NXT", opponent="Enzo Amore & Colin Cassady",
         stip="First televised team win", title=""),
    dict(result="W", date="2015-11-11", promo="NXT", type="tag", landmark=True,
         event="NXT", opponent="The Vaudevillains",
         stip="As Dash and Dawson; first reign (aired date)", title="NXT Tag Team Championship"),
    dict(result="L", date="2016-04-01", promo="NXT", type="tag",
         event="NXT TakeOver: Dallas", opponent="American Alpha",
         stip="First reign ends", title="NXT Tag Team Championship"),
    dict(result="W", date="2016-06-08", promo="NXT", type="tag",
         event="NXT TakeOver: The End", opponent="American Alpha",
         stip="As The Revival; second reign", title="NXT Tag Team Championship"),
    dict(result="L", date="2016-11-19", promo="NXT", type="tag", landmark=True,
         event="NXT TakeOver: Toronto", opponent="DIY",
         stip="Two out of three falls; 2016 NXT Match of the Year", title="NXT Tag Team Championship"),
    dict(result="L", date="2017-04-01", promo="NXT", type="tag",
         event="NXT TakeOver: Orlando", opponent="Authors of Pain, DIY",
         stip="Triple threat elimination", title="NXT Tag Team Championship"),
    # ---- WWE main roster
    dict(result="W", date="2017-04-03", promo="WWE", type="tag",
         event="Raw", opponent="The New Day",
         stip="Open challenge; Raw debut (year flagged in the .md)", title=""),
    dict(result="W", date="2019-02-11", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Bobby Roode & Chad Gable",
         stip="First Raw reign", title="Raw Tag Team Championship"),
    dict(result="L", date="2019-04-07", promo="WWE", type="tag",
         event="WrestleMania 35", opponent="Curt Hawkins & Zack Ryder",
         stip="Pre-show; first reign ends", title="Raw Tag Team Championship"),
    dict(result="W", date="2019-06-10", promo="WWE", type="tag",
         event="Raw", opponent="Curt Hawkins & Zack Ryder, The Usos",
         stip="Triple threat; second Raw reign", title="Raw Tag Team Championship"),
    dict(result="L", date="2019-07-29", promo="WWE", type="tag",
         event="Raw", opponent="Luke Gallows & Karl Anderson",
         stip="Second Raw reign ends", title="Raw Tag Team Championship"),
    dict(result="W", date="2019-09-15", promo="WWE", type="tag", landmark=True,
         event="Clash of Champions", opponent="The New Day",
         stip="Submission; first WWE Tag Team Triple Crown", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2019-11-08", promo="WWE", type="tag",
         event="SmackDown", opponent="Big E & Kofi Kingston",
         stip="Manchester, England", title="SmackDown Tag Team Championship"),
    # ---- AEW
    dict(result="W", date="2020-06-10", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="The Butcher & The Blade",
         stip="AEW in-ring debut", title=""),
    dict(result="W", date="2020-08-27", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="Gauntlet field",
         stip="Gauntlet for a title shot", title=""),
    dict(result="W", date="2020-09-05", promo="AEW", type="tag", landmark=True,
         event="All Out", opponent="Kenny Omega & Hangman Page",
         stip="First AEW reign; first team with WWE and AEW tag titles", title="AEW World Tag Team Championship"),
    dict(result="L", date="2020-11-07", promo="AEW", type="tag", landmark=True,
         event="Full Gear", opponent="The Young Bucks",
         stip="First AEW reign ends", title="AEW World Tag Team Championship"),
    dict(result="W", date="2021-10-16", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="Lucha Brothers",
         stip="As Las Super Ranas", title="AAA World Tag Team Championship"),
    dict(result="W", date="2022-04-01", promo="ROH", type="tag", landmark=True,
         event="Supercard of Honor XV", opponent="The Briscoes",
         stip="Briscoes I; 27:25", title="ROH World Tag Team Championship"),
    dict(result="W", date="2022-04-06", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="The Young Bucks",
         stip="ROH and AAA titles retained", title="ROH World Tag Team Championship"),
    dict(result="W", date="2022-06-26", promo="AEW", type="tag", landmark=True,
         event="Forbidden Door", opponent="United Empire, Roppongi Vice",
         stip="Three-way; triple tag champions", title="IWGP Tag Team Championship"),
    dict(result="W", date="2022-07-23", promo="ROH", type="tag", landmark=True,
         event="Death Before Dishonor", opponent="The Briscoes",
         stip="Briscoes II; two out of three falls, 2-1, 43:26", title="ROH World Tag Team Championship"),
    dict(result="L", date="2022-12-07", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="The Acclaimed",
         stip="Title match", title="AEW World Tag Team Championship"),
    dict(result="L", date="2022-12-10", promo="ROH", type="tag", landmark=True,
         event="Final Battle", opponent="The Briscoes",
         stip="Briscoes III; Double Dog Collar match; reign ends at 253 days", title="ROH World Tag Team Championship"),
    dict(result="L", date="2023-01-04", promo="NJPW", type="tag",
         event="Wrestle Kingdom 17", opponent="Bishamon",
         stip="Reign ends at 192 days", title="IWGP Tag Team Championship"),
    dict(result="W", date="2023-04-05", promo="AEW", type="tag", landmark=True,
         event="AEW Dynamite", opponent="The Gunns",
         stip="Titles vs FTR's AEW careers; second AEW reign", title="AEW World Tag Team Championship"),
    dict(result="W", date="2023-08-27", promo="AEW", type="tag", landmark=True,
         event="All In", opponent="The Young Bucks",
         stip="Wembley Stadium", title="AEW World Tag Team Championship"),
    dict(result="W", date="2023-10-01", promo="AEW", type="tag",
         event="WrestleDream", opponent="Aussie Open",
         stip="Title defense", title="AEW World Tag Team Championship"),
    dict(result="L", date="2023-10-07", promo="AEW", type="tag",
         event="AEW Collision", opponent="Ricky Starks & Big Bill",
         stip="Second AEW reign ends at 185 days", title="AEW World Tag Team Championship"),
    dict(result="W", date="2023-12-15", promo="ROH", type="tag", landmark=True,
         event="Final Battle", opponent="Blackpool Combat Club",
         stip="With Mark Briscoe; Fight Without Honor; honored Jay Briscoe", title=""),
    dict(result="L", date="2024-03-03", promo="AEW", type="tag",
         event="Revolution", opponent="Jon Moxley & Claudio Castagnoli",
         stip="Tag", title=""),
    dict(result="L", date="2024-04-21", promo="AEW", type="tag", landmark=True,
         event="Dynasty", opponent="The Young Bucks",
         stip="Ladder match final for the vacant titles; Jack Perry interferes", title="AEW World Tag Team Championship"),
    dict(result="L", date="2025-04-06", promo="AEW", type="tag",
         event="Dynasty", opponent="Death Riders",
         stip="Trios with Adam Copeland; FTR turn on Copeland afterward", title="AEW World Trios Championship"),
    dict(result="W", date="2025-05-25", promo="AEW", type="tag",
         event="Double or Nothing", opponent="Daniel Garcia & Nigel McGuinness",
         stip="Tag", title=""),
    dict(result="W", date="2025-07-12", promo="AEW", type="tag",
         event="All In Zero Hour", opponent="The Outrunners",
         stip="Tag", title=""),
    dict(result="L", date="2025-09-20", promo="AEW", type="tag",
         event="All Out", opponent="Adam Copeland & Christian Cage",
         stip="Toronto", title=""),
    dict(result="W", date="2025-11-22", promo="AEW", type="tag", landmark=True,
         event="Full Gear", opponent="Brodido",
         stip="Third AEW reign", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-12-27", promo="AEW", type="tag",
         event="Worlds End", opponent="Austin Gunn & Juice Robinson",
         stip="Title defense", title="AEW World Tag Team Championship"),
    dict(result="W", date="2026-03-15", promo="AEW", type="tag", landmark=True,
         event="Revolution", opponent="The Young Bucks",
         stip="FTR vs Young Bucks V; title defense", title="AEW World Tag Team Championship"),
    dict(result="W", date="2026-04-12", promo="AEW", type="tag",
         event="Dynasty", opponent="Adam Copeland & Christian Cage",
         stip="Vancouver; title defense", title="AEW World Tag Team Championship"),
    dict(result="L", date="2026-05-24", promo="AEW", type="tag", landmark=True,
         event="Double or Nothing", opponent="Adam Copeland & Christian Cage",
         stip="I Quit match; third reign ends at 183 days", title="AEW World Tag Team Championship"),
    dict(result="W", date="2026-08-29", promo="IND", type="tag",
         event="RevPro 14 Year Anniversary", opponent="Title match (opponent flagged in the .md)",
         stip="OVO Arena Wembley, London", title="RevPro Undisputed British Tag Team Championship"),
    dict(result="L", date="2026-09-26", promo="AEW", type="tag",
         event="All Out", opponent="The Young Bucks, Adam Copeland & Christian Cage",
         stip="Three-team ladder match; the Bucks win", title="AEW World Tag Team Championship"),
    dict(result="L", date="2026-10-17", promo="AEW", type="tag",
         event="WrestleDream", opponent="Motor City Machine Guns",
         stip="Best of five, match one", title=""),
    dict(result="W", date="2026-10-24", promo="AEW", type="tag",
         event="AEW Collision", opponent="Motor City Machine Guns",
         stip="Best of five, match two (flagged in the .md)", title=""),
    dict(result="L", date="2026-10-28", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="Motor City Machine Guns",
         stip="Best of five, match three; MCMG lead 2-1", title=""),
    dict(result="W", date="2026-11-07", promo="AEW", type="tag",
         event="AEW Collision", opponent="Motor City Machine Guns",
         stip="Best of five, match four; series tied 2-2", title=""),
    dict(result="L", date="2026-11-11", promo="AEW", type="tag", landmark=True,
         event="AEW Dynamite & Collision", opponent="Motor City Machine Guns",
         stip="Match five; Shelley sunset flip on Harwood; No. 1 contender stakes", title=""),
    # ---- Cash's own row
    dict(result="W", date="2018-06-25", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Roman Reigns",
         stip="Tag match; Wheeler, as Dash Wilder, pins Reigns", title=""),
]
ROWS.sort(key=lambda r: r["date"])

DATA = dict(
    slug="cash-wheeler",
    name="Cash Wheeler",
    realname="Daniel Marshall Wheeler",
    epithet="The Asheville Half of FTR",
    hook="Record, Titles & the Tag Team",
    art="cash-wheeler",

    meta_desc=("Cash Wheeler of FTR: three-time AEW World Tag Team Champion, NXT, Raw and SmackDown "
               "tag champion as Dash Wilder of The Revival, the Briscoes trilogy and the Young Bucks "
               "series. Sourced record, titles and career timeline."),
    og_desc=("Dash Wilder in WWE, Cash Wheeler in AEW: the first WWE Tag Team Triple Crown, three AEW "
             "tag title reigns and the 2022 trilogy with the Briscoes. All sourced."),
    tw_desc="Cash Wheeler: half of FTR and The Revival, a three-time AEW World Tag Team Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2005",
    vitals_tagline="FTR",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW Shop", sub="Official merch", tag="Shop",
             href="https://www.shopaew.com/"),
        dict(ic="AEW", title="All Elite Wrestling", sub="Official site", tag="Watch",
             href="https://www.allelitewrestling.com/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Cash_Wheeler"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="3&times; AEW World Tag Team Champion &middot; First WWE Tag Team Triple Crown &middot; FTR",
    hero_tag="Asheville, North Carolina &middot; <em>NXT &middot; WWE &middot; AEW &middot; ROH "
             "&middot; NJPW &middot; AAA &middot; 2005&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, with Dax Harwood as FTR",
    now_tail=(" &middot; lost the best-of-five series to the Motor City Machine Guns 3-2 on November 11, "
              "2026; RevPro Undisputed British Tag Team Champions since August 29, 2026"),
    hstats=[
        dict(value="3",    x=True,  label="AEW Tag Title Reigns"),
        dict(value="5",    x=True,  label="WWE Tag Title Reigns"),
        dict(value="3",    x=False, label="Briscoes Trilogy Bouts"),
        dict(value="2005", x=False, label="Pro Debut"),
    ],
    ghost_link="Named Dash by Dusty Rhodes, Cash by choice",
    vlabel="Est. 2005 &middot; Asheville, North Carolina",
    mono="CW",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Cash Wheeler</b> is one half of FTR with Dax Harwood. Born Daniel Marshall Wheeler on May "
        "17, 1987 in Asheville, North Carolina, he debuted in 2005 and wrestled as Steven Walters on "
        "the independents, winning the NWA Anarchy Television and tag titles. WWE signed him in 2014. "
        "Dusty Rhodes named him Dash Wilder; Wheeler wanted Cash, but Rhodes liked Dash. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">NXT Tag Team Championship reigns, 2015 and 2016</span></span>'
        "With Harwood as Scott Dawson he was in The Mechanics, Dash and Dawson and The Revival, and "
        "won the NXT Tag Team Championship twice. He fractured his jaw in a match on April 14, 2016, "
        "two weeks after the first reign ended, and was out about eight weeks.",

        "On the main roster Wheeler pinned Roman Reigns in a tag match on Raw on June 25, 2018. The "
        "Revival won the Raw Tag Team Championship twice in 2019 and beat The New Day for the SmackDown "
        "Tag Team Championship on September 15, 2019, the first Tag Team Triple Crown. WWE released "
        "them on April 10, 2020. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">AEW World Tag Team Championship reigns: 2020, 2023 and 2025 to 2026</span></span>'
        "As FTR in AEW they won the tag titles at All Out 2020, again from The Gunns in 2023, and a "
        "third time at Full Gear 2025. In 2022 they held the AAA, ROH and IWGP tag titles at once.",

        "That ROH title came from the Briscoes on April 1, 2022, when Wheeler broke up the Doomsday "
        "Device. FTR won the July 23 rematch in two out of three falls, and the Briscoes won the "
        "Double Dog Collar match on December 10, 2022. It was the Observer's Feud of the Year. The "
        "Young Bucks series runs from Full Gear 2020 to All Out 2026. On August 18, 2023 Wheeler was "
        "arrested in Florida and charged with aggravated assault with a firearm over a July 2023 road "
        "incident in Orlando; he pleaded not guilty, and prosecutors dropped the charge in May 2024.",

        "Some things this page does not claim. No AEW singles match for Wheeler was confirmed in a "
        "source opened for this page, so the record lists none; he has said a planned singles match "
        "with CM Punk was canceled. FTR did not compete in the 2022 Crockett Cup, which the Briscoes "
        "won. The AAA title loss in December 2022 carries no exact date because two sources disagree.",

        "As of November 16, 2026 Wheeler and Harwood are active in AEW. Their third AEW reign ended in "
        "an I Quit match against Adam Copeland and Christian Cage on May 24, 2026, and the team took "
        "its first break in 12 years that summer. They returned at All In on August 30 and hold the "
        "RevPro Undisputed British Tag Team Championship. They lost a best-of-five series to the Motor "
        "City Machine Guns 3-2 on November 11.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NXT", "WWE", "AEW", "ROH", "NJPW", "IND"],
        promo_labels={"NXT": "NXT", "WWE": "WWE Raw &amp; SmackDown", "AEW": "AEW",
                      "ROH": "Ring of Honor", "NJPW": "New Japan", "IND": "RevPro"},
        stats=[
            ("3&times;", "AEW tag titles"),
            ("2&times;", "NXT tag titles"),
            ("2&times;", "Raw tag titles"),
            ("1&times;", "SmackDown tag"),
            ("3", "Briscoes bouts"),
            ("6", "Bucks bouts listed"),
        ],
        lead=("Documented bouts and title changes from 2014 to 2026, a highlight set and not a career "
              "count. Every row is a tag or trios match with Dax Harwood; no Wheeler singles match was "
              "verified. No career win&ndash;loss total is published because none was verified. "
              "Filter by promotion or match type, tap a column header to sort, and turn spoilers on "
              "to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "AEW World Tag Team"),
            ("5&times;", "WWE main-roster and NXT tag"),
            ("2022",     "Observer Feud of the Year"),
            ("1st",      "WWE Tag Team Triple Crown"),
        ],
        lead=("Every major title here was won with Dax Harwood. Counts follow Wikipedia's title lists; "
              "the 24/7 co-reign is left out."),
        rows=[
            dict(ic="T", name="AEW World Tag Team Championship", count="3",
                 sub="Sep 5, 2020 from Omega and Page &middot; Apr 5, 2023 from The Gunns, 185 days "
                     "&middot; Nov 22, 2025 from Brodido, 183 days, lost in an I Quit match May 24, 2026"),
            dict(ic="R", name="ROH World Tag Team Championship", count="1",
                 sub="Apr 1, 2022 from the Briscoes &middot; lost to them Dec 10, 2022, 253 days"),
            dict(ic="IW", name="IWGP Tag Team Championship", count="1",
                 sub="Jun 26, 2022 at Forbidden Door &middot; lost to Bishamon Jan 4, 2023, 192 days"),
            dict(ic="AAA", name="AAA World Tag Team Championship", count="1",
                 sub="Oct 16, 2021 as Las Super Ranas from the Lucha Brothers &middot; lost December 2022 "
                     "to Dralístico and Dragon Lee"),
            dict(ic="SD", name="SmackDown Tag Team Championship", count="1",
                 sub="Sep 15, 2019 at Clash of Champions from The New Day &middot; lost Nov 8, 2019"),
            dict(ic="RW", name="Raw Tag Team Championship", count="2",
                 sub="Feb 11, 2019 from Roode and Gable &middot; Jun 10, 2019 triple threat, lost Jul 29"),
            dict(ic="NX", name="NXT Tag Team Championship", count="2",
                 sub="Nov 11, 2015 from The Vaudevillains &middot; Jun 8, 2016 from American Alpha, lost "
                     "to DIY Nov 19, 2016"),
            dict(ic="RP", name="RevPro Undisputed British Tag Team Championship", count="1",
                 sub="Aug 29, 2026 in London &middot; current"),
            dict(ic="+", name="Independent titles", count="3",
                 sub="NWA Anarchy Television and Tag Team Championships &middot; WrestleForce Tag Team "
                     "Championship with John Skyler"),
            dict(ic="TC", name="WWE Tag Team Triple Crown", count="1st",
                 sub="With Harwood, the first team to hold the NXT, Raw and SmackDown tag titles"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Always half of a team. The team has its own page: '
              '<a class="opp-link" href="/tag-teams/ftr/">FTR</a>. Their trilogy was with '
              '<a class="opp-link" href="/wrestlers/jay-briscoe/">Jay Briscoe</a> and '
              '<a class="opp-link" href="/wrestlers/mark-briscoe/">Mark Briscoe</a>, and their '
              'longest rivalry is with '
              '<a class="opp-link" href="/wrestlers/matt-jackson/">Matt Jackson</a> and '
              '<a class="opp-link" href="/wrestlers/nick-jackson/">Nick Jackson</a> of '
              '<a class="opp-link" href="/tag-teams/the-young-bucks/">The Young Bucks</a>.'),
        cards=[
            dict(era="2014&ndash;present",
                 name="FTR",
                 members="Cash Wheeler, Dax Harwood",
                 desc="The Mechanics, then Dash and Dawson, then The Revival in WWE. FTR in AEW since "
                      "May 27, 2020."),
            dict(era="AEW &middot; 2021",
                 name="The Pinnacle",
                 members="MJF, Wardlow, Shawn Spears, FTR, Tully Blanchard",
                 desc="Formed March 10, 2021. FTR turned face and sided with CM Punk after it broke up."),
            dict(era="AEW &middot; 2024&ndash;2025",
                 name="Rated FTR",
                 members="FTR with Adam Copeland",
                 desc="Formed at Worlds End on December 28, 2024. FTR turned on Copeland after Dynasty on "
                      "April 6, 2025."),
            dict(era="AEW &middot; managers",
                 name="Tully Blanchard, Stokely Hathaway",
                 members="Blanchard from August 2020; Hathaway from April 23, 2025",
                 desc="Blanchard came with the August 12, 2020 heel turn on the Rock 'n' Roll Express."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="The name he wanted took six years to arrive.",
        cards=[
            dict(mono="SW", era="Independents &middot; 2005&ndash;2014", name="Steven Walters",
                 desc="NWA Anarchy, OMEGA, Dragon Gate USA and tours abroad. Also Brett Storm and Daniel "
                      "Wheeler."),
            dict(mono="DW", era="WWE &middot; 2014&ndash;2020", name="Dash Wilder",
                 desc="Dusty Rhodes picked Dash over Cash. Half of The Mechanics, Dash and Dawson and The "
                      "Revival."),
            dict(mono="CW", era="AEW &middot; 2020&ndash;present", name="Cash Wheeler",
                 desc="Half of FTR."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Old-school tag wrestling, done for 12 straight years before the first break.",
        rows=[
            dict(year="2005", title="Debut", desc="Starts as Steven Walters on the independents."),
            dict(year="2014", title="WWE", desc="Signs; named Dash Wilder; The Mechanics with Scott Dawson."),
            dict(year="2015", title="NXT champions", desc="Renamed Dash and Dawson October 21; tag champions November 11."),
            dict(year="2016", title="Broken jaw", desc="Fractures his jaw April 14; regain the titles June 8; lose them to DIY at TakeOver: Toronto."),
            dict(year="2017", title="Raw", desc="Beat The New Day on April 3."),
            dict(year="2018", title="Pins Reigns", desc="Pins Roman Reigns in a tag match on Raw, June 25."),
            dict(year="2019", title="Triple Crown", desc="Raw titles February 11 and June 10; SmackDown titles September 15."),
            dict(year="2020", title="FTR", desc="Released April 10; AEW debut May 27; AEW tag champions at All Out; lose to the Bucks at Full Gear."),
            dict(year="2021", title="Las Super Ranas", desc="Join The Pinnacle; AAA tag titles October 16."),
            dict(year="2022", title="The Briscoes", desc="ROH and IWGP titles; the trilogy ends December 10."),
            dict(year="2023", title="Second AEW reign", desc="Win the titles April 5; beat the Bucks at All In; arrested August 18; lose the titles October 7; win at Final Battle with Mark Briscoe."),
            dict(year="2024", title="Charge dropped", desc="Lose the Dynasty ladder final April 21; prosecutors drop the charge in May; form Rated FTR December 28."),
            dict(year="2025", title="Third AEW reign", desc="Turn on Copeland in April; win the titles from Brodido November 22."),
            dict(year="2026", title="A break and a series", desc="Beat the Bucks at Revolution; lose the I Quit match May 24; break in June; RevPro titles August 29; lose the MCMG series November 11."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams that defined FTR.",
        cards=[
            dict(name="The Briscoes",
                 desc="FTR won on April 1 and July 23, 2022. The Briscoes won the Double Dog Collar match "
                      "on December 10. Observer Feud of the Year."),
            dict(name="The Young Bucks",
                 desc="Bucks won at Full Gear 2020, Dynasty 2024 and the All Out 2026 ladder match. FTR won "
                      "on April 6, 2022, at All In 2023 and at Revolution 2026."),
            dict(name="American Alpha",
                 desc="Took the NXT titles at TakeOver: Dallas in 2016 and lost them back at TakeOver: The "
                      "End. Wheeler calls the Dallas match his favorite."),
            dict(name="DIY",
                 desc="Johnny Gargano and Tommaso Ciampa took the NXT titles in two out of three falls at "
                      "TakeOver: Toronto in 2016."),
            dict(name="Adam Copeland",
                 desc="Partner as Rated FTR, then the opponent. He and Christian Cage ended the third AEW "
                      "reign in an I Quit match on May 24, 2026."),
            dict(name="Motor City Machine Guns",
                 desc="Won the 2026 best-of-five 3-2. Wheeler and Harwood won matches two and four."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Outside the Ring",
        lead="Off-camera facts the sources support.",
        rows=[
            dict(when="2014", title="Named by Dusty Rhodes", kind="Name",
                 desc="Rhodes chose Dash Wilder; Wheeler had asked for Cash."),
            dict(when="2016", title="NXT Match of the Year", kind="Award",
                 desc="For the TakeOver: Toronto loss to DIY, with Tag Team of the Year."),
            dict(when="2017&ndash;2020", title="WWE 2K", kind="Game",
                 desc="Playable as Dash Wilder in WWE 2K17 through WWE 2K20; later in AEW Fight Forever."),
            dict(when="2023&ndash;2024", title="Florida case", kind="Legal",
                 desc="Charged in August 2023; pleaded not guilty; charge dropped in May 2024."),
            dict(when="After 2024", title="Back to North Carolina", kind="Life",
                 desc="Moved home from Florida after the case. He said Harwood talked him out of retiring."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1st", "WWE Tag Team Triple Crown"),
            ("3", "AEW tag reigns"),
            ("2", "Observer Tag Teams of the Year"),
        ],
        rows=[
            dict(name="First WWE Tag Team Triple Crown",
                 sub="With Harwood, NXT, Raw and SmackDown tag titles, completed September 15, 2019."),
            dict(name="First team with WWE and AEW tag titles",
                 sub="Wikipedia credits the All Out 2020 win as that first."),
            dict(name="Three tag titles at once",
                 sub="AAA, ROH and IWGP in mid-2022."),
            dict(name="Observer Feud of the Year 2022",
                 sub="The Briscoes trilogy."),
            dict(name="No. 1 on the first PWI Tag Team 50",
                 sub="The inaugural list in 2020."),
            dict(name="Sports Illustrated top 10",
                 sub="No. 9 in 2022; SI Tag Team of the Year in 2025."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Award lines come "
                  "from the Wikipedia accomplishments list."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Cash Wheeler", href="https://en.wikipedia.org/wiki/Cash_Wheeler"),
        dict(k="Wikipedia", v="FTR", href="https://en.wikipedia.org/wiki/FTR_(professional_wrestling)"),
        dict(k="Fox 35 Orlando", v="Charge dropped, May 2024", href="https://www.fox35orlando.com/news/charges-dropped-against-pro-wrestler-cash-wheeler-after-road-rage-arrest-in-orlando"),
        dict(k="Brad Garoon", v="FTR vs the Briscoes", href="https://bradgaroon.com/2022/12/11/ftr-vs-briscoes/"),
        dict(k="Wrestling Inc.", v="FTR's 2026 break", href="https://www.wrestlinginc.com/2198441/aew-ftr-announces-hiatus-wrestling/"),
        dict(k="Fightful", v="MCMG series, match four", href="https://fightful.com/wrestling/aew-collision-rock-wrestling-rager-results-11-7-2026-andrade-vs-tommaso-ciampa-ftr-vs-mcmg-persephone-vs-mina-shirakawa-more"),
        dict(k="Sacnilk", v="MCMG vs FTR match five", href="https://www.sacnilk.com/news/aew-dynamite-collision-november-11-2026-results-winners-full-recap"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/cash-wheeler.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(q="When was Cash Wheeler born?",
             a="May 17, 1987, in Asheville, North Carolina. His real name is Daniel Marshall Wheeler.",
             q_ld="When and where was Cash Wheeler born?",
             a_ld="Cash Wheeler, born Daniel Marshall Wheeler, was born on May 17, 1987 in Asheville, "
                  "North Carolina."),
        dict(q="What was Cash Wheeler called in WWE?",
             a="Dash Wilder. Dusty Rhodes picked the name; Wheeler had wanted Cash.",
             q_ld="What was Cash Wheeler's name in WWE?",
             a_ld="Cash Wheeler wrestled in WWE as Dash Wilder, one half of The Revival with Scott Dawson, "
                  "now known as Dax Harwood. Dusty Rhodes gave him the name."),
        dict(q="How many times has FTR won the AEW World Tag Team Championship?",
             a="Three: from Kenny Omega and Hangman Page at All Out 2020, from The Gunns on April 5, 2023, "
               "and from Brodido at Full Gear on November 22, 2025.",
             q_ld="How many AEW World Tag Team Championship reigns does FTR have?",
             a_ld="FTR, Cash Wheeler and Dax Harwood, have held the AEW World Tag Team Championship three "
                  "times. The third reign ended on May 24, 2026 at Double or Nothing."),
        dict(q="What tag titles did The Revival win in WWE?",
             a="The NXT titles twice, the Raw titles twice and the SmackDown titles once. The SmackDown win "
               "on September 15, 2019 made them the first Tag Team Triple Crown winners.",
             q_ld="What championships did The Revival win in WWE?",
             a_ld="The Revival won the NXT Tag Team Championship twice, the Raw Tag Team Championship twice "
                  "and the SmackDown Tag Team Championship once, becoming WWE's first Tag Team Triple "
                  "Crown winners on September 15, 2019."),
        dict(q="What happened in FTR vs the Briscoes?",
             a="FTR won the ROH tag titles on April 1, 2022 and the two out of three falls rematch on July "
               "23. The Briscoes won the Double Dog Collar match on December 10, 2022.",
             q_ld="What was the FTR and Briscoes trilogy?",
             a_ld="FTR and the Briscoes wrestled three ROH tag title matches in 2022: Supercard of Honor "
                  "XV on April 1, Death Before Dishonor on July 23 and a Double Dog Collar match at Final "
                  "Battle on December 10. FTR won the first two and the Briscoes won the third."),
        dict(q="What happened with Cash Wheeler's 2023 arrest?",
             a="He was charged in Florida in August 2023 with aggravated assault with a firearm over a "
               "road incident. He pleaded not guilty, and prosecutors dropped the charge in May 2024.",
             q_ld="Was the charge against Cash Wheeler dropped?",
             a_ld="Yes. Cash Wheeler was arrested in Orange County, Florida on August 18, 2023 and charged "
                  "with aggravated assault with a firearm. He pleaded not guilty, and the state attorney "
                  "dropped the charge in May 2024."),
        dict(q="Has Cash Wheeler had singles matches?",
             a="None in AEW was confirmed for this page. He has said a planned singles match with CM Punk "
               "was canceled. In WWE he pinned Roman Reigns in a tag match on Raw on June 25, 2018.",
             q_ld="Does Cash Wheeler wrestle singles matches?",
             a_ld="Cash Wheeler has wrestled almost entirely as half of FTR. He pinned Roman Reigns in a tag "
                  "match on WWE Raw on June 25, 2018, and has said a planned AEW singles match with CM Punk "
                  "was canceled."),
        dict(q="Did FTR win the Crockett Cup?",
             a="No. FTR were not in the 2022 Crockett Cup. The Briscoes won it on March 20, 2022, twelve "
               "days before they met FTR.",
             q_ld="Did FTR compete in the 2022 NWA Crockett Cup?",
             a_ld="No. FTR did not compete in the 2022 Crockett Cup. The Briscoe Brothers won the "
                  "tournament on March 20, 2022 in Nashville."),
        dict(q="Where is Cash Wheeler now?",
             a="In AEW with Dax Harwood as of November 16, 2026. They lost the Motor City Machine Guns "
               "series 3-2 on November 11 and hold the RevPro British tag titles.",
             q_ld="Is Cash Wheeler still in AEW?",
             a_ld="Yes. As of November 16, 2026 Cash Wheeler wrestles for AEW as half of FTR. On November "
                  "11, 2026 FTR lost a best-of-five series to the Motor City Machine Guns."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Daniel Marshall Wheeler"),
        dict(label="Born", value="May 17, 1987", sub="Asheville, North Carolina &middot; age 39"),
        dict(label="Billed", value="5 ft 10 in &middot; 223 lb"),
        dict(label="Trained by", value="Matt Bloom", sub="WWE Performance Center"),
        dict(label="Debut", value="2005"),
        dict(label="Tag partner", value="Dax Harwood", sub="FTR since 2014"),
        dict(label="Title now", value="RevPro British Tag Team", sub="since Aug 29, 2026"),
        dict(label="Also known as", value="Dash Wilder &middot; Steven Walters"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1987-05-17",
    bornplace="Asheville, North Carolina, United States",
    nationality="United States",
    ld=dict(
        alternateName=["Daniel Marshall Wheeler", "Dash Wilder", "Steven Walters", "FTR", "The Revival"],
        award=["AEW World Tag Team Championship (3 reigns, with Dax Harwood)",
               "ROH World Tag Team Championship (1 reign)",
               "IWGP Tag Team Championship (1 reign)",
               "AAA World Tag Team Championship (1 reign)",
               "WWE Raw Tag Team Championship (2 reigns)",
               "WWE SmackDown Tag Team Championship (1 reign)",
               "NXT Tag Team Championship (2 reigns)",
               "WWE Tag Team Triple Crown (first)",
               "Wrestling Observer Feud of the Year (2022)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "All Elite Wrestling", "WWE", "Ring of Honor"],
        description="Cash Wheeler is an American professional wrestler and one half of FTR with Dax "
                    "Harwood. As Dash Wilder of The Revival he was part of WWE's first Tag Team Triple "
                    "Crown winners, and in AEW he has won the AEW World Tag Team Championship three times.",
        sameAs=["https://en.wikipedia.org/wiki/Cash_Wheeler"],
    ),
)
