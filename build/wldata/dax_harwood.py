# -*- coding: utf-8 -*-
"""Dax Harwood - dossier data.

Compiled November 16, 2026, FROM data/dax-harwood.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest. Researched
together with Cash Wheeler (build/wldata/cash_wheeler.py); the FTR tag rows are
shared, and Dax's four confirmed singles matches are added.

Status was searched, not recalled: as of 2026-11-16 FTR are active in AEW. They
lost a best-of-five series to the Motor City Machine Guns 3-2 on November 11,
2026, when Alex Shelley pinned Harwood. They hold the RevPro Undisputed British
Tag Team Championship (won August 29, 2026; no later defense found, flagged).

Sections and deliberate omissions:
  * No Signature section: no star rating was confirmed in an opened source for
    a match that is Dax's own; the trilogy ratings live in the rivalry copy.
  * No walk-out theme band: no entrance-theme credit was verified.
  * Height and weight are billed figures (flagged in the .md).
  * Singles rows: Samoa Joe 2015, CM Punk 2022, Bryan Danielson 2022, Orange
    Cassidy 2026. All four are losses; the page says so.
  * The 2022 Crockett Cup was a Briscoes win; FTR were not in it. The page
    says that once, in the FAQ, and claims nothing else.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total. record.total is the honest row count.
  * The AAA title loss (December 2022) has conflicting dates, so it is in the
    titles section and not the record table. Double or Nothing 2024 and All In
    2024 Bucks matches lack dates in the opened excerpt; text only.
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
    # ---- Dax's singles matches
    dict(result="L", date="2015-06-10", promo="NXT",
         event="NXT", opponent="Samoa Joe",
         stip="Singles main event", title=""),
    dict(result="L", date="2022-03-23", promo="AEW", landmark=True,
         event="AEW Dynamite", opponent="CM Punk",
         stip="Singles; Harwood taps to the Anaconda Vise in Cedar Park, Texas", title=""),
    dict(result="L", date="2022-11-30", promo="AEW", landmark=True,
         event="AEW Dynamite", opponent="Bryan Danielson",
         stip="Singles", title=""),
    dict(result="L", date="2026-05-06", promo="AEW",
         event="AEW Dynamite", opponent="Orange Cassidy",
         stip="Double Jeopardy match; Cassidy earns a tag title shot", title=""),
]
ROWS.sort(key=lambda r: r["date"])

DATA = dict(
    slug="dax-harwood",
    name="Dax Harwood",
    realname="David Michael Harwood",
    epithet="The Hold-for-Hold Half of FTR",
    hook="Record, Titles & the Tag Team",
    art="dax-harwood",

    meta_desc=("Dax Harwood of FTR: three-time AEW World Tag Team Champion, NXT, Raw and SmackDown "
               "tag champion as Scott Dawson of The Revival, the Briscoes trilogy, the Young Bucks "
               "series and singles matches with CM Punk and Bryan Danielson. Sourced record."),
    og_desc=("Scott Dawson in WWE, Dax Harwood in AEW: the first WWE Tag Team Triple Crown, three AEW "
             "tag title reigns and the 2022 trilogy with the Briscoes. All sourced."),
    tw_desc="Dax Harwood: half of FTR and The Revival, a three-time AEW World Tag Team Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2004",
    vitals_tagline="FTR",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW Shop", sub="Official merch", tag="Shop",
             href="https://www.shopaew.com/"),
        dict(ic="AEW", title="All Elite Wrestling", sub="Official site", tag="Watch",
             href="https://www.allelitewrestling.com/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Dax_Harwood"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="3&times; AEW World Tag Team Champion &middot; First WWE Tag Team Triple Crown &middot; FTR",
    hero_tag="Whiteville, North Carolina &middot; <em>NXT &middot; WWE &middot; AEW &middot; ROH "
             "&middot; NJPW &middot; AAA &middot; 2004&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, with Cash Wheeler as FTR",
    now_tail=(" &middot; lost the best-of-five series to the Motor City Machine Guns 3-2 on November 11, "
              "2026; RevPro Undisputed British Tag Team Champions since August 29, 2026"),
    hstats=[
        dict(value="3",    x=True,  label="AEW Tag Title Reigns"),
        dict(value="5",    x=True,  label="WWE Tag Title Reigns"),
        dict(value="3",    x=False, label="Briscoes Trilogy Bouts"),
        dict(value="2004", x=False, label="Pro Debut"),
    ],
    ghost_link="Five WWE tag reigns, three AEW reigns, one partner",
    vlabel="Est. 2004 &middot; Whiteville, North Carolina",
    mono="DH",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Dax Harwood</b> is one half of FTR with Cash Wheeler. Born David Michael Harwood on June "
        "30, 1984 in Whiteville, North Carolina, he debuted on August 13, 2004 and worked North "
        "Carolina independents before WWE signed him in 2012. As Scott Dawson he first teamed with "
        "Garrett Dylan, then tore his ACL. In 2014 he and Wheeler became The Mechanics in NXT. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">NXT Tag Team Championship reigns, 2015 and 2016</span></span>'
        "As Dash and Dawson, then The Revival, they won the NXT Tag Team Championship twice. Their "
        "two out of three falls loss to DIY at TakeOver: Toronto on November 19, 2016 was NXT's Match "
        "of the Year.",

        "On the main roster The Revival won the Raw Tag Team Championship twice in 2019. On September "
        "15, 2019 they beat The New Day at Clash of Champions for the SmackDown Tag Team Championship "
        "and became the first team to hold the NXT, Raw and SmackDown tag titles. WWE released them on "
        "April 10, 2020. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">AEW World Tag Team Championship reigns: 2020, 2023 and 2025 to 2026</span></span>'
        "As FTR in AEW they took the tag titles from Kenny Omega and Hangman Page at All Out 2020, "
        "won them back from The Gunns in 2023, and won a third time from Brodido at Full Gear 2025. "
        "In 2022 they held the AAA, ROH and IWGP tag titles at once.",

        "That ROH title came from the Briscoes on April 1, 2022 and started a trilogy: FTR won again "
        "in two out of three falls on July 23, and the Briscoes won the Double Dog Collar match on "
        "December 10, 2022 when Harwood submitted. It was the Observer's Feud of the Year. The Young "
        "Bucks series runs from Full Gear 2020 to All Out 2026. In singles, Harwood tapped to CM Punk's "
        "Anaconda Vise on March 23, 2022, lost to Bryan Danielson on November 30, 2022, and lost a "
        "Double Jeopardy match to Orange Cassidy on May 6, 2026.",

        "Some things this page does not claim. FTR did not compete in the 2022 Crockett Cup; the "
        "Briscoes won it twelve days before the first trilogy match. The 24/7 Championship he co-held "
        "for a few minutes on August 12, 2019 is left out of the reign counts. The AAA title loss in "
        "December 2022 carries no exact date here because two sources disagree.",

        "As of November 16, 2026 Harwood and Wheeler are active in AEW. Their third AEW reign ended in "
        "an I Quit match against Adam Copeland and Christian Cage on May 24, 2026, and Harwood called "
        "the team's first break in 12 years on June 21. They returned at All In on August 30 and hold "
        "the RevPro Undisputed British Tag Team Championship. On November 11, Alex Shelley turned "
        "Harwood's Shatter Machine attempt into a sunset flip to win the Motor City Machine Guns "
        "series 3-2.",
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
            ("4", "Singles bouts listed"),
        ],
        lead=("Documented bouts and title changes from 2014 to 2026, a highlight set and not a career "
              "count. Four rows are Harwood's singles matches; the rest are tag and trios matches with "
              "Cash Wheeler. No career win&ndash;loss total is published because none was verified. "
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
        lead=("Every title here was won with Cash Wheeler. Counts follow Wikipedia's title lists; "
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
            dict(ic="TC", name="WWE Tag Team Triple Crown", count="1st",
                 sub="With Wheeler, the first team to hold the NXT, Raw and SmackDown tag titles"),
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
                 members="Dax Harwood, Cash Wheeler",
                 desc="The Mechanics, then Dash and Dawson, then The Revival in WWE. FTR in AEW since "
                      "May 27, 2020."),
            dict(era="NXT &middot; 2013",
                 name="Early NXT pairings",
                 members="Scott Dawson with Garrett Dylan, then Sylvester Lefort and Alexander Rusev",
                 desc="Dylan's release ended the first team. A torn ACL ended the second run."),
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
        lead="Five names, one style.",
        cards=[
            dict(mono="KC", era="Independents &middot; 2004&ndash;2012", name="KC McKnight",
                 desc="Also KC Anderson and Dennis Laundry on the North Carolina circuit."),
            dict(mono="SD", era="WWE &middot; 2012&ndash;2020", name="Scott Dawson",
                 desc="Half of The Mechanics, Dash and Dawson and The Revival."),
            dict(mono="DH", era="AEW &middot; 2020&ndash;present", name="Dax Harwood",
                 desc="Half of FTR, the name WWE did not own."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Old-school tag wrestling, done for 12 straight years before the first break.",
        rows=[
            dict(year="2004", title="Debut", desc="First match August 13."),
            dict(year="2012", title="WWE", desc="Signs and reports to the Performance Center as Scott Dawson."),
            dict(year="2013", title="NXT", desc="TV debut March 7; teams with Garrett Dylan; tears his ACL."),
            dict(year="2014", title="The Mechanics", desc="Teams with Dash Wilder in NXT."),
            dict(year="2015", title="NXT champions", desc="Renamed Dash and Dawson October 21; tag champions November 11."),
            dict(year="2016", title="The Revival", desc="Lose and regain the titles; lose them to DIY at TakeOver: Toronto, NXT's Match of the Year."),
            dict(year="2017", title="Raw", desc="Beat The New Day on April 3; a right bicep injury in August costs about five months."),
            dict(year="2019", title="Triple Crown", desc="Raw titles February 11 and June 10; SmackDown titles September 15."),
            dict(year="2020", title="FTR", desc="Released April 10; AEW debut May 27; AEW tag champions at All Out; lose to the Bucks at Full Gear."),
            dict(year="2021", title="Las Super Ranas", desc="Join The Pinnacle; AAA tag titles October 16."),
            dict(year="2022", title="The Briscoes", desc="Taps to CM Punk; ROH and IWGP titles; the trilogy ends December 10; loses to Danielson November 30."),
            dict(year="2023", title="Second AEW reign", desc="Win the titles April 5; beat the Bucks at All In; lose to Starks and Bill October 7; win at Final Battle with Mark Briscoe."),
            dict(year="2024", title="The Bucks again", desc="Lose the Dynasty ladder final April 21; form Rated FTR with Copeland December 28."),
            dict(year="2025", title="Third AEW reign", desc="Turn on Copeland in April; win the titles from Brodido November 22."),
            dict(year="2026", title="A break and a series", desc="Beat the Bucks at Revolution; loses the Double Jeopardy match to Orange Cassidy May 6; lose the I Quit match May 24; break June 21; RevPro titles August 29; lose the MCMG series November 11."),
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
            dict(name="DIY",
                 desc="Johnny Gargano and Tommaso Ciampa took the NXT titles in two out of three falls at "
                      "TakeOver: Toronto in 2016."),
            dict(name="Adam Copeland",
                 desc="Partner as Rated FTR, then the opponent. He and Christian Cage ended the third AEW "
                      "reign in an I Quit match on May 24, 2026."),
            dict(name="Motor City Machine Guns",
                 desc="Won the 2026 best-of-five 3-2. Alex Shelley pinned Harwood in match five on "
                      "November 11."),
            dict(name="CM Punk",
                 desc="Made Harwood tap to the Anaconda Vise on March 23, 2022, then teamed with FTR in "
                      "trios matches."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Outside the Ring",
        lead="Off-camera facts the sources support.",
        rows=[
            dict(when="2004", title="Debut", kind="Milestone", desc="First match August 13, 2004."),
            dict(when="2016", title="NXT Match of the Year", kind="Award",
                 desc="For the TakeOver: Toronto loss to DIY, with Tag Team of the Year."),
            dict(when="2017&ndash;2020", title="WWE 2K", kind="Game",
                 desc="Playable in WWE 2K17 through WWE 2K20; later in AEW Fight Forever."),
            dict(when="2018", title="Hurricane Florence", kind="Life",
                 desc="The storm badly damaged his family's home in Whiteville."),
            dict(when="2022&ndash;2023", title="FTR with Dax Harwood", kind="Podcast",
                 desc="17 episodes with Matt Koon on AdFreeShows. He ended it citing mental health strain."),
            dict(when="2023", title="Midnight Express campaign", kind="Advocacy",
                 desc="Publicly urged WWE to induct the Midnight Express into its Hall of Fame."),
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
                 sub="With Wheeler, NXT, Raw and SmackDown tag titles, completed September 15, 2019."),
            dict(name="First team with WWE and AEW tag titles",
                 sub="Wikipedia credits the All Out 2020 win as that first."),
            dict(name="Three tag titles at once",
                 sub="AAA, ROH and IWGP in mid-2022."),
            dict(name="Observer Feud of the Year 2022",
                 sub="The Briscoes trilogy."),
            dict(name="No. 1 on the first PWI Tag Team 50",
                 sub="The inaugural list in 2020."),
            dict(name="Sports Illustrated top 10",
                 sub="No. 8 in 2022; SI Tag Team of the Year in 2025."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Award lines come "
                  "from the Wikipedia accomplishments list."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Dax Harwood", href="https://en.wikipedia.org/wiki/Dax_Harwood"),
        dict(k="Wikipedia", v="FTR", href="https://en.wikipedia.org/wiki/FTR_(professional_wrestling)"),
        dict(k="AEW", v="CM Punk vs Dax Harwood results", href="https://allelitewrestling.com/post/aew-dynamite-results-for-march-23-2022"),
        dict(k="Fightful", v="Danielson defeats Harwood", href="https://www.fightful.com/wrestling/samoa-joe-retains-bryan-danielson-defeats-dax-harwood-aew-fight-size"),
        dict(k="Fightful", v="Orange Cassidy, Double Jeopardy", href="https://www.fightful.com/wrestling/orange-cassidy-tag-team-gold-304003/"),
        dict(k="Brad Garoon", v="FTR vs the Briscoes", href="https://bradgaroon.com/2022/12/11/ftr-vs-briscoes/"),
        dict(k="Wrestling Inc.", v="FTR's 2026 break", href="https://www.wrestlinginc.com/2198441/aew-ftr-announces-hiatus-wrestling/"),
        dict(k="Sacnilk", v="MCMG vs FTR match five", href="https://www.sacnilk.com/news/aew-dynamite-collision-november-11-2026-results-winners-full-recap"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/dax-harwood.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(q="When was Dax Harwood born?",
             a="June 30, 1984, in Whiteville, North Carolina. His real name is David Michael Harwood.",
             q_ld="When and where was Dax Harwood born?",
             a_ld="Dax Harwood, born David Michael Harwood, was born on June 30, 1984 in Whiteville, "
                  "North Carolina."),
        dict(q="What was Dax Harwood called in WWE?",
             a="Scott Dawson. He and Cash Wheeler (Dash Wilder) were The Mechanics, Dash and Dawson and "
               "The Revival.",
             q_ld="What was Dax Harwood's name in WWE?",
             a_ld="Dax Harwood wrestled in WWE as Scott Dawson, one half of The Revival with Dash Wilder, "
                  "now known as Cash Wheeler."),
        dict(q="How many times has FTR won the AEW World Tag Team Championship?",
             a="Three: from Kenny Omega and Hangman Page at All Out 2020, from The Gunns on April 5, 2023, "
               "and from Brodido at Full Gear on November 22, 2025.",
             q_ld="How many AEW World Tag Team Championship reigns does FTR have?",
             a_ld="FTR, Dax Harwood and Cash Wheeler, have held the AEW World Tag Team Championship three "
                  "times. The third reign ended on May 24, 2026 at Double or Nothing."),
        dict(q="What tag titles did The Revival win in WWE?",
             a="The NXT titles twice, the Raw titles twice and the SmackDown titles once. The SmackDown win "
               "on September 15, 2019 made them the first Tag Team Triple Crown winners.",
             q_ld="What championships did The Revival win in WWE?",
             a_ld="The Revival won the NXT Tag Team Championship twice, the Raw Tag Team Championship twice "
                  "and the SmackDown Tag Team Championship once, becoming WWE's first Tag Team Triple "
                  "Crown winners on September 15, 2019."),
        dict(q="What happened in FTR vs the Briscoes?",
             a="FTR won the ROH tag titles on April 1, 2022 and won the two out of three falls rematch on "
               "July 23. The Briscoes won the Double Dog Collar match on December 10, 2022 when Harwood "
               "submitted.",
             q_ld="What was the FTR and Briscoes trilogy?",
             a_ld="FTR and the Briscoes wrestled three ROH tag title matches in 2022: Supercard of Honor "
                  "XV on April 1, Death Before Dishonor on July 23 and a Double Dog Collar match at Final "
                  "Battle on December 10. FTR won the first two and the Briscoes won the third."),
        dict(q="Did FTR win the Crockett Cup?",
             a="No. FTR were not in the 2022 Crockett Cup. The Briscoes won it on March 20, 2022, twelve "
               "days before they met FTR.",
             q_ld="Did FTR compete in the 2022 NWA Crockett Cup?",
             a_ld="No. FTR did not compete in the 2022 Crockett Cup. The Briscoe Brothers won the "
                  "tournament on March 20, 2022 in Nashville."),
        dict(q="Has Dax Harwood wrestled CM Punk in singles?",
             a="Yes. CM Punk beat him by submission with the Anaconda Vise on Dynamite on March 23, 2022.",
             q_ld="Did Dax Harwood face CM Punk one on one?",
             a_ld="Yes. CM Punk defeated Dax Harwood by submission on AEW Dynamite on March 23, 2022 in "
                  "Cedar Park, Texas."),
        dict(q="What is the FTR vs Young Bucks record?",
             a="Bucks won at Full Gear 2020, Dynasty 2024 and the All Out 2026 ladder match. FTR won on "
               "April 6, 2022, at All In 2023 and at Revolution 2026.",
             q_ld="Who has won more matches between FTR and the Young Bucks?",
             a_ld="Among the documented matches, the Young Bucks beat FTR at Full Gear 2020 and Dynasty "
                  "2024 and won the All Out 2026 three-way, while FTR won on April 6, 2022, at All In 2023 "
                  "and at Revolution 2026."),
        dict(q="Where is Dax Harwood now?",
             a="In AEW with Cash Wheeler as of November 16, 2026. They lost the Motor City Machine Guns "
               "series 3-2 on November 11 and hold the RevPro British tag titles.",
             q_ld="Is Dax Harwood still in AEW?",
             a_ld="Yes. As of November 16, 2026 Dax Harwood wrestles for AEW as half of FTR. On November "
                  "11, 2026 FTR lost a best-of-five series to the Motor City Machine Guns."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="David Michael Harwood"),
        dict(label="Born", value="June 30, 1984", sub="Whiteville, North Carolina &middot; age 42"),
        dict(label="Billed", value="5 ft 10 in &middot; 223 lb"),
        dict(label="Trained by", value="The Maestro", sub="WWE Performance Center"),
        dict(label="Debut", value="August 13, 2004"),
        dict(label="Tag partner", value="Cash Wheeler", sub="FTR since 2014"),
        dict(label="Title now", value="RevPro British Tag Team", sub="since Aug 29, 2026"),
        dict(label="Also known as", value="Scott Dawson &middot; KC McKnight"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1984-06-30",
    bornplace="Whiteville, North Carolina, United States",
    nationality="United States",
    ld=dict(
        alternateName=["David Michael Harwood", "Scott Dawson", "KC McKnight", "FTR", "The Revival"],
        award=["AEW World Tag Team Championship (3 reigns, with Cash Wheeler)",
               "ROH World Tag Team Championship (1 reign)",
               "IWGP Tag Team Championship (1 reign)",
               "AAA World Tag Team Championship (1 reign)",
               "WWE Raw Tag Team Championship (2 reigns)",
               "WWE SmackDown Tag Team Championship (1 reign)",
               "NXT Tag Team Championship (2 reigns)",
               "WWE Tag Team Triple Crown (first)",
               "Wrestling Observer Feud of the Year (2022)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "All Elite Wrestling", "WWE", "Ring of Honor"],
        description="Dax Harwood is an American professional wrestler and one half of FTR with Cash "
                    "Wheeler. As Scott Dawson of The Revival he was part of WWE's first Tag Team Triple "
                    "Crown winners, and in AEW he has won the AEW World Tag Team Championship three times.",
        sameAs=["https://en.wikipedia.org/wiki/Dax_Harwood"],
    ),
)
