# -*- coding: utf-8 -*-
"""Alex Shelley - dossier data.

Compiled November 30, 2026 FROM data/alex-shelley.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest. Researched with
Chris Sabin (build/wldata/chris_sabin.py); the Motor City Machine Guns tag rows
are shared, and Shelley's own singles and Time Splitters rows are added.

Status was searched, not recalled: as of 2026-11-30 Shelley is signed to AEW.
MCMG won the best-of-five series with FTR 3-2 on November 11, 2026 (Shelley
pinned Harwood), which Excalibur said made them No. 1 contenders. They were not
on Full Gear (November 14). They are booked with the Young Bucks against FTR and
the Kasper Brothers at Winter Is Coming, December 9, 2026. No date for the tag
title shot was found (flagged).

Sections and deliberate omissions:
  * No Signature section: no star rating for a Shelley match was opened.
  * No walk-out theme band: entrance theme not verified.
  * No tag-team page exists for MCMG, so the factions slot links Chris Sabin's
    wrestler page instead.
  * The Genesis 2009 X Division win, the Bound for Glory 2020 tag title loss and
    the Capital Collision title loss have no exact date in the opened text, so
    they are in the titles and career sections, not the record table.
  * No x_url / ig_url: handles not verified. No career win-loss total.
  * Marriage and divorce left out as not career-defining.
"""

ROWS = [
    # ---- ROH / indies / Japan, early
    dict(result="L", date="2003-06-28", promo="ROH", type="tag",
         event="ROH WrestleRave", opponent="B.J. Whitmer and others",
         stip="Four Corners Survival; ROH debut", title=""),
    dict(result="L", date="2004-07-17", promo="ROH",
         event="ROH Reborn: Completion", opponent="Doug Williams",
         stip="Tournament final", title="ROH Pure Championship (inaugural)"),
    dict(result="L", date="2005-05-07", promo="ROH",
         event="ROH Manhattan Mayhem", opponent="Austin Aries",
         stip="Title match", title="ROH World Championship"),
    dict(result="L", date="2005-06-19", promo="TNA",
         event="Slammiversary", opponent="Shocker",
         stip="TNA return", title=""),
    dict(result="L", date="2005-08-07", promo="TNA",
         event="TNA Super X Cup", opponent="Samoa Joe",
         stip="Tournament semifinal", title=""),
    dict(result="W", date="2005-09-09", promo="TNA", type="tag",
         event="Chris Candido Memorial Tournament", opponent="Shocker & Chris Sabin",
         stip="Tournament final, with Sean Waltman", title=""),
    dict(result="W", date="2005-09-19", promo="IND",
         event="Pro Wrestling Zero1-Max", opponent="Sonjay Dutt",
         stip="Title change", title="Zero1-Max United States Openweight Championship"),
    dict(result="W", date="2006-08-25", promo="IND", type="tag",
         event="Zero1-Max, Korakuen Hall", opponent="Ikuto Hidaka & Minoru Fujita",
         stip="With Chris Sabin", title="NWA International Lightweight Tag Team Championship"),
    dict(result="L", date="2006-07-16", promo="TNA", type="tag",
         event="TNA", opponent="Chris Sabin & Jay Lethal",
         stip="With Kevin Nash", title=""),
    dict(result="L", date="2006-10-22", promo="TNA", type="tag",
         event="Bound for Glory", opponent="Austin Starr and field",
         stip="Kevin Nash's X Division battle royal", title=""),
    dict(result="W", date="2008-07-25", promo="IND",
         event="CMLL International Gran Prix", opponent="Último Guerrero and field",
         stip="Pins Último Guerrero to win", title=""),
    # ---- MCMG: TNA, NJPW
    dict(result="W", date="2009-01-04", promo="NJPW", type="tag", landmark=True,
         event="Wrestle Kingdom III", opponent="No Limit",
         stip="MCMG's first IWGP reign", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2009-07-05", promo="NJPW", type="tag",
         event="NJPW Circuit 2009", opponent="Apollo 55",
         stip="Reign ends", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="W", date="2010-07-11", promo="TNA", type="tag", landmark=True,
         event="Victory Road", opponent="Beer Money",
         stip="First TNA tag reign", title="TNA World Tag Team Championship"),
    dict(result="W", date="2010-08-12", promo="TNA", type="tag",
         event="TNA Impact", opponent="Beer Money",
         stip="Best of five series won", title="TNA World Tag Team Championship"),
    dict(result="W", date="2010-10-10", promo="TNA", type="tag",
         event="Bound for Glory", opponent="Generation Me",
         stip="Title defense", title="TNA World Tag Team Championship"),
    dict(result="W", date="2010-11-07", promo="TNA", type="tag",
         event="Turning Point", opponent="Team 3D",
         stip="Title defense", title="TNA World Tag Team Championship"),
    dict(result="W", date="2010-12-05", promo="TNA", type="tag",
         event="Final Resolution", opponent="Generation Me",
         stip="Full Metal Mayhem; title defense", title="TNA World Tag Team Championship"),
    dict(result="L", date="2011-01-09", promo="TNA", type="tag",
         event="Genesis", opponent="Beer Money",
         stip="First TNA tag reign ends", title="TNA World Tag Team Championship"),
    dict(result="L", date="2011-07-21", promo="TNA",
         event="TNA Impact", opponent="Brian Kendrick",
         stip="Title shot after the Destination X Ultimate X win", title="TNA X Division Championship"),
    dict(result="L", date="2012-02-12", promo="TNA",
         event="Against All Odds", opponent="Austin Aries",
         stip="Last Chancery", title="TNA X Division Championship"),
    dict(result="L", date="2012-04-15", promo="TNA", type="tag",
         event="Lockdown", opponent="Magnus & Samoa Joe",
         stip="Steel cage, with Sabin", title="TNA World Tag Team Championship"),
    # ---- Time Splitters / NJPW singles
    dict(result="W", date="2012-11-11", promo="NJPW", type="tag", landmark=True,
         event="Power Struggle", opponent="Forever Hooligans",
         stip="Time Splitters, with Kushida", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2013-04-05", promo="NJPW",
         event="NJPW", opponent="Prince Devitt",
         stip="Title match", title="IWGP Junior Heavyweight Championship"),
    dict(result="L", date="2013-05-03", promo="NJPW", type="tag",
         event="Wrestling Dontaku 2013", opponent="Forever Hooligans",
         stip="Reign ends", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2013-06-09", promo="NJPW", landmark=True,
         event="Best of the Super Juniors 2013", opponent="Prince Devitt",
         stip="Tournament final", title=""),
    dict(result="L", date="2014-01-04", promo="NJPW", type="tag",
         event="Wrestle Kingdom 8", opponent="The Young Bucks and two other teams",
         stip="Four-way, with Kushida", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="W", date="2014-06-21", promo="NJPW", type="tag",
         event="Dominion 6.21", opponent="The Young Bucks",
         stip="Second Time Splitters reign", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2014-11-08", promo="NJPW", type="tag",
         event="Power Struggle", opponent="reDRagon",
         stip="Reign ends", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2014-12-07", promo="ROH", type="tag",
         event="ROH Final Battle 2014", opponent="reDRagon",
         stip="With Kushida", title=""),
    dict(result="L", date="2015-05-03", promo="NJPW",
         event="Wrestling Dontaku 2015", opponent="Kenny Omega",
         stip="Title match", title="IWGP Junior Heavyweight Championship"),
    # ---- MCMG: ROH reunion
    dict(result="L", date="2016-06-24", promo="ROH", type="tag",
         event="ROH Best in the World '16", opponent="The Addiction",
         stip="Title match", title="ROH World Tag Team Championship"),
    dict(result="L", date="2016-09-30", promo="ROH", type="tag",
         event="ROH All Star Extravaganza VIII", opponent="The Young Bucks and The Addiction",
         stip="Three-way ladder match", title="ROH World Tag Team Championship"),
    dict(result="W", date="2017-09-22", promo="ROH", type="tag", landmark=True,
         event="ROH Death Before Dishonor XV", opponent="The Young Bucks",
         stip="Title change", title="ROH World Tag Team Championship"),
    dict(result="L", date="2018-03-09", promo="ROH", type="tag",
         event="ROH 16th Anniversary Show", opponent="The Briscoes",
         stip="Reign ends", title="ROH World Tag Team Championship"),
    dict(result="L", date="2019-08-09", promo="ROH",
         event="ROH Summer Supercard", opponent="Matt Taven",
         stip="Title match", title="ROH World Championship"),
    dict(result="L", date="2020-01-15", promo="WWE", type="tag",
         event="NXT", opponent="Grizzled Young Veterans",
         stip="Dusty Classic tag tournament, round one, with Kushida", title=""),
    # ---- Impact, 2020-2024
    dict(result="W", date="2020-07-18", promo="TNA", type="tag",
         event="Slammiversary", opponent="The Rascalz",
         stip="MCMG return to Impact", title=""),
    dict(result="W", date="2020-07-21", promo="TNA", type="tag", landmark=True,
         event="Impact!", opponent="The North",
         stip="Second tag reign (date flagged in the .md)", title="Impact World Tag Team Championship"),
    dict(result="L", date="2022-03-05", promo="TNA",
         event="Sacrifice", opponent="Jay White",
         stip="Against his former student", title=""),
    dict(result="W", date="2022-07-21", promo="TNA",
         event="Impact!", opponent="Chris Sabin",
         stip="No. 1 contender's match", title=""),
    dict(result="L", date="2022-08-12", promo="TNA",
         event="Emergence", opponent="Josh Alexander",
         stip="Title match", title="Impact World Championship"),
    dict(result="W", date="2022-12-09", promo="TNA", type="tag",
         event="Impact", opponent="Heath & Rhino",
         stip="Third tag reign", title="Impact World Tag Team Championship"),
    dict(result="L", date="2023-03-02", promo="TNA", type="tag",
         event="Impact", opponent="Ace Austin & Chris Bey",
         stip="Reign ends", title="Impact World Tag Team Championship"),
    dict(result="W", date="2023-05-26", promo="TNA",
         event="Under Siege", opponent="Eddie Edwards, Frankie Kazarian, Jonathan Gresham, Moose, Yuya Uemura",
         stip="Six-way No. 1 contender's match", title=""),
    dict(result="W", date="2023-06-09", promo="TNA", landmark=True,
         event="Against All Odds", opponent="Steve Maclin",
         stip="First world title; tenth Impact Triple Crown", title="Impact World Championship"),
    dict(result="W", date="2023-08-20", promo="TNA", landmark=True,
         event="Multiverse United 2", opponent="Hiroshi Tanahashi",
         stip="Title defense", title="Impact World Championship"),
    dict(result="W", date="2023-10-21", promo="TNA",
         event="Bound for Glory", opponent="Josh Alexander",
         stip="Title defense", title="Impact World Championship"),
    dict(result="W", date="2023-10-28", promo="NJPW", type="tag",
         event="Rumble on 44th Street", opponent="Aussie Open and another team",
         stip="Three-way, with Sabin", title="Strong Openweight Tag Team Championship"),
    dict(result="W", date="2023-11-09", promo="TNA",
         event="Impact", opponent="Jonathan Gresham",
         stip="Title defense", title="Impact World Championship"),
    dict(result="L", date="2023-12-09", promo="TNA", type="tag",
         event="Final Resolution", opponent="Josh Alexander & Zack Sabre Jr.",
         stip="With Sabin", title=""),
    dict(result="L", date="2024-01-13", promo="TNA", landmark=True,
         event="Hard To Kill", opponent="Moose",
         stip="Reign ends at 218 days", title="TNA World Championship"),
    dict(result="L", date="2024-02-23", promo="TNA",
         event="No Surrender", opponent="Moose",
         stip="Rematch", title="TNA World Championship"),
    # ---- WWE
    dict(result="W", date="2024-10-25", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="The Bloodline",
         stip="Tama Tonga & Tonga Loa; a week after the debut (date flagged in the .md)",
         title="WWE Tag Team Championship"),
    dict(result="NC", date="2024-11-15", promo="WWE", type="tag",
         event="SmackDown", opponent="The Street Profits",
         stip="Tommaso Ciampa interferes", title="WWE Tag Team Championship"),
    dict(result="L", date="2024-12-06", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="DIY",
         stip="Gargano low blow on Sabin; reign ends at 42 days", title="WWE Tag Team Championship"),
    dict(result="L", date="2025-02-01", promo="WWE", type="tag",
         event="Royal Rumble", opponent="DIY",
         stip="Two out of three falls (opponent inferred, see the .md)", title="WWE Tag Team Championship"),
    dict(result="L", date="2025-04-25", promo="WWE", type="tag",
         event="SmackDown", opponent="The Street Profits",
         stip="TLC match", title=""),
    dict(result="L", date="2025-08-03", promo="WWE", type="tag",
         event="SummerSlam", opponent="Six-team field",
         stip="Six-pack TLC match, night two", title=""),
    dict(result="L", date="2026-04-17", promo="WWE",
         event="André the Giant Memorial Battle Royal", opponent="Battle royal field",
         stip="Last WWE match", title=""),
    # ---- AEW
    dict(result="W", date="2026-09-05", promo="AEW", type="tag",
         event="AEW Collision", opponent="The Swirl",
         stip="First AEW match as signed talent", title=""),
    dict(result="W", date="2026-10-17", promo="AEW", type="tag",
         event="WrestleDream", opponent="FTR",
         stip="Best of five, match one", title=""),
    dict(result="L", date="2026-10-24", promo="AEW", type="tag",
         event="AEW Collision", opponent="FTR",
         stip="Best of five, match two (flagged in the .md)", title=""),
    dict(result="W", date="2026-10-28", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="FTR",
         stip="Best of five, match three; 2-1", title=""),
    dict(result="L", date="2026-11-07", promo="AEW", type="tag",
         event="AEW Collision", opponent="FTR",
         stip="Best of five, match four; 2-2", title=""),
    dict(result="W", date="2026-11-11", promo="AEW", type="tag", landmark=True,
         event="AEW Dynamite & Collision", opponent="FTR",
         stip="Match five; Shelley's sunset flip on Harwood; No. 1 contenders", title=""),
]
ROWS.sort(key=lambda r: r["date"])

DATA = dict(
    slug="alex-shelley",
    name="Alex Shelley",
    realname="Patrick Kenneth Martin",
    epithet="The Motor City Machine Gun",
    hook="Record, Titles & the Machine Guns",
    art="alex-shelley",

    meta_desc=("Alex Shelley of the Motor City Machine Guns: 2023 Impact World Champion, three TNA tag "
               "reigns and WWE, ROH and IWGP tag titles with Chris Sabin, the Time Splitters with Kushida, "
               "and the 2026 AEW series win over FTR. Sourced record."),
    og_desc=("Paparazzi Productions to world champion: Alex Shelley's TNA, ROH, NJPW, WWE and AEW record "
             "with Chris Sabin and Kushida, all sourced."),
    tw_desc="Alex Shelley: half of the Motor City Machine Guns and the 2023 Impact World Champion.",

    debut_label="EST.",
    debut_year="2002",
    vitals_tagline="Motor City Machine Guns",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW Shop", sub="Official merch", tag="Shop",
             href="https://www.shopaew.com/"),
        dict(ic="AEW", title="All Elite Wrestling", sub="Official site", tag="Watch",
             href="https://www.allelitewrestling.com/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Alex_Shelley"),
    ],

    hero_kick="Impact World Champion 2023 &middot; Motor City Machine Guns &middot; tag champion in TNA, ROH, NJPW and WWE",
    hero_tag="Detroit, Michigan &middot; <em>ROH &middot; TNA &middot; NJPW &middot; WWE &middot; AEW "
             "&middot; 2002&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, with Chris Sabin",
    now_tail=(" &middot; won the best-of-five series with FTR 3-2 on November 11, 2026 for a tag title shot; "
              "booked with the Young Bucks for Winter Is Coming, December 9"),
    hstats=[
        dict(value="1",    x=True,  label="World Title Reign"),
        dict(value="3",    x=True,  label="TNA Tag Title Reigns"),
        dict(value="3",    x=True,  label="IWGP Junior Tag Reigns"),
        dict(value="2002", x=False, label="Pro Debut"),
    ],
    ghost_link="Twenty-four years from Can-Am to AEW",
    vlabel="Est. 2002 &middot; Detroit, Michigan",
    mono="AS",

    correction=3,
    overview=[
        "<b>Alex Shelley</b> was born Patrick Kenneth Martin on May 23, 1983 in Detroit. Scott D'Amore "
        "and Joe E. Legend trained him at the Can-Am Wrestling School, and he debuted on March 2, 2002. "
        "About six months in, his jaw was shattered and repaired with steel plates. He reached Ring of "
        "Honor on June 28, 2003, formed Generation Next with Austin Aries, Jack Evans and Roderick Strong, "
        "and lost ROH World title matches to Aries in 2005 and Bryan Danielson in 2006.",

        "In TNA he was the camera-carrying heel of Paparazzi Productions, then Kevin Nash's sidekick. In "
        "the summer of 2007 he and Chris Sabin became the Motor City Machine Guns. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">TNA and Impact World Tag Team reigns with Sabin: 2010, 2020 and 2022</span></span>'
        "They won the IWGP Junior tag titles at Wrestle Kingdom III on January 4, 2009, took the TNA World "
        "Tag Team Championship from Beer Money at Victory Road on July 11, 2010, and were PWI's Tag Team of "
        "the Year. Shelley also held the X Division title once, from Genesis 2009 to Destination X.",

        "He left TNA in 2012 for New Japan, where he and Kushida won the junior tag titles twice as the "
        "Time Splitters. MCMG reunited in ROH and took the tag titles from the Young Bucks on September 22, "
        "2017. Back in Impact, Shelley won the Impact World Championship from Steve Maclin on June 9, 2023 "
        "and beat Hiroshi Tanahashi and Josh Alexander before Moose ended the reign at 218 days. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">218</span>'
        '<span class="pull-cap">days as Impact World Champion, June 9, 2023 to January 13, 2024</span></span>'
        "MCMG then signed with WWE, debuted on SmackDown on October 18, 2024, and won the WWE Tag Team "
        "Championship from The Bloodline a week later.",

        "Some things this page does not claim. It prints no exact day for the Genesis 2009 X Division win, "
        "the Bound for Glory 2020 tag title loss or the Strong tag title loss, because the opened sources do "
        "not give one. The 2020 Impact tag title win is dated July 21, the Impact episode; one source places "
        "it at Slammiversary, which MCMG spent beating The Rascalz.",

        "As of November 30, 2026 Shelley is signed to AEW. WWE released MCMG in late April 2026, and they "
        "appeared on Collision in Detroit on July 30. On November 11 Shelley rolled Dax Harwood up with a "
        "sunset flip to win the best-of-five series with FTR 3-2, which also made MCMG No. 1 contenders "
        "for the AEW World Tag Team Championship. They are booked with the Young Bucks against FTR and the "
        "Kasper Brothers at Winter Is Coming in Monterrey on December 9.",
    ],

    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["ROH", "TNA", "NJPW", "WWE", "AEW", "IND"],
        promo_labels={"ROH": "Ring of Honor", "TNA": "TNA &amp; Impact", "NJPW": "New Japan",
                      "WWE": "WWE", "AEW": "AEW", "IND": "Zero1 &amp; CMLL"},
        stats=[
            ("1&times;", "World title"),
            ("1&times;", "X Division"),
            ("3&times;", "TNA tag titles"),
            ("3&times;", "IWGP Jr. tag"),
            ("1&times;", "ROH tag"),
            ("1&times;", "WWE tag"),
        ],
        lead=("Documented bouts and title changes from 2003 to 2026, a highlight set and not a career count. "
              "Most rows are tag matches with Chris Sabin or Kushida. No career win&ndash;loss total is "
              "published because none was verified. Filter by promotion or match type, tap a column header "
              "to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    titles=dict(
        stats=[
            ("1&times;", "TNA / Impact World"),
            ("8&times;", "Major tag title reigns"),
            ("10th",     "Impact Triple Crown"),
            ("2010",     "PWI Tag Team of the Year"),
        ],
        lead=("Every tag title here except the Time Splitters reigns was won with Chris Sabin. Counts "
              "follow Wikipedia's championship list."),
        rows=[
            dict(ic="W", name="Impact World Championship", count="1",
                 sub="Jun 9, 2023 from Steve Maclin at Against All Odds &middot; lost Jan 13, 2024 to Moose "
                     "at Hard To Kill, <b>218 days</b>"),
            dict(ic="X", name="TNA X Division Championship", count="1",
                 sub="Genesis 2009, over Chris Sabin &middot; lost to Suicide in Ultimate X at Destination X, "
                     "March 2009"),
            dict(ic="T", name="TNA / Impact World Tag Team Championship", count="3",
                 sub="Jul 11, 2010 from Beer Money, lost Jan 9, 2011 &middot; Jul 21, 2020 from The North, "
                     "lost at Bound for Glory 2020 &middot; Dec 9, 2022 from Heath and Rhino, lost Mar 2, 2023"),
            dict(ic="IW", name="IWGP Junior Heavyweight Tag Team Championship", count="3",
                 sub="Jan 4, 2009 with Sabin &middot; Nov 11, 2012 and Jun 21, 2014 with Kushida"),
            dict(ic="R", name="ROH World Tag Team Championship", count="1",
                 sub="Sep 22, 2017 from the Young Bucks &middot; lost to the Briscoes Mar 9, 2018"),
            dict(ic="WW", name="WWE Tag Team Championship", count="1",
                 sub="Oct 25, 2024 from The Bloodline &middot; lost to DIY Dec 6, 2024, 42 days"),
            dict(ic="S", name="Strong Openweight Tag Team Championship", count="1",
                 sub="Oct 28, 2023 at Rumble on 44th Street &middot; lost to Aussie Open at Capital Collision"),
            dict(ic="Z1", name="NWA International Lightweight Tag Team Championship", count="1",
                 sub="Zero1-Max, Aug 25, 2006 &middot; lost Apr 6, 2008"),
            dict(ic="US", name="Zero1-Max United States Openweight Championship", count="1",
                 sub="Sep 19, 2005 from Sonjay Dutt &middot; lost to Christopher Daniels Nov 23, 2005"),
        ],
    ),

    slot5=dict(
        id="factions",
        lead=('Most of the record is shared with '
              '<a class="opp-link" href="/wrestlers/chris-sabin/">Chris Sabin</a>, his partner in the Motor '
              'City Machine Guns since 2007. His other long partnership was with Kushida in New Japan.'),
        cards=[
            dict(era="2007&ndash;present",
                 name="Motor City Machine Guns",
                 members="Alex Shelley, Chris Sabin",
                 desc="TNA from 2007, then reunions in ROH (2016), Impact (2020 and 2022), WWE (2024) and AEW (2026)."),
            dict(era="NJPW &middot; 2012&ndash;2015",
                 name="Time Splitters",
                 members="Alex Shelley, Kushida",
                 desc="Won the 2012 Super Jr. Tag Tournament and two IWGP Junior tag title reigns."),
            dict(era="ROH &middot; 2004",
                 name="Generation Next",
                 members="Austin Aries, Roderick Strong, Jack Evans, Alex Shelley",
                 desc="Formed May 22, 2004. Aries and Strong threw him out after Final Battle 2004."),
            dict(era="TNA &middot; 2005&ndash;2007",
                 name="Paparazzi Productions",
                 members="Alex Shelley, with Kevin Nash from 2006",
                 desc="The Shelley-cam heel act. He helped Nash against Sabin at Slammiversary 2006."),
            dict(era="ROH &middot; 2016&ndash;2017",
                 name="Search and Destroy",
                 members="MCMG, Jay White, Jonathan Gresham, Lio Rush",
                 desc="The ROH group that surrounded MCMG's 2017 tag title run."),
            dict(era="TNA &middot; 2008&ndash;2009",
                 name="The Frontline",
                 members="TNA's younger roster, MCMG among them",
                 desc="Shelley joined on October 30, 2008."),
        ],
    ),

    personas=dict(
        lead="One name for 24 years, with a few costumes along the way.",
        cards=[
            dict(mono="AS", era="ROH &middot; 2003&ndash;2006", name="Generation Next's technician",
                 desc="ROH World title challenger to Aries and Danielson; Embassy member from July 2005."),
            dict(mono="BB", era="TNA &middot; 2004", name="Baby Bear",
                 desc="Paired with Goldy Locks in his first TNA run, which he asked to leave late in 2004."),
            dict(mono="PC", era="TNA &middot; 2005&ndash;2007", name="The Paparazzi",
                 desc="The Shelley-cam and Paparazzi Productions; later Kevin Nash's helper."),
            dict(mono="MG", era="2007&ndash;present", name="Motor City Machine Gun",
                 desc="Half of the team with Chris Sabin, billed from Detroit in every company."),
            dict(mono="TS", era="NJPW &middot; 2012&ndash;2015", name="Time Splitter",
                 desc="Kushida's partner in the New Japan junior tag division."),
        ],
    ),

    career=dict(
        lead="From a broken jaw in year one to a world title in year 21.",
        rows=[
            dict(year="2002", title="Debut", desc="First match March 2; jaw shattered about six months later."),
            dict(year="2003", title="Ring of Honor", desc="Debuts June 28 at WrestleRave."),
            dict(year="2004", title="Generation Next", desc="Forms the group May 22; loses the Pure title final July 17; first TNA deal July 8."),
            dict(year="2005", title="TNA return", desc="Loses to Aries for the ROH World title; back in TNA at Slammiversary; wins the Candido tournament with Sean Waltman."),
            dict(year="2006", title="Paparazzi and Nash", desc="World X Cup with Team USA; Danielson title match; joins Kevin Nash; Zero1 tag titles with Sabin."),
            dict(year="2007", title="Motor City Machine Guns", desc="Teams with Sabin from the summer."),
            dict(year="2008", title="CMLL", desc="Wins the International Gran Prix July 25, pinning Último Guerrero."),
            dict(year="2009", title="Two titles", desc="IWGP Junior tag titles January 4; X Division title at Genesis."),
            dict(year="2010", title="TNA tag champions", desc="Beat Beer Money July 11 and win the best of five August 12."),
            dict(year="2011", title="Collarbone", desc="Lose the titles January 9; breaks his collarbone January 16."),
            dict(year="2012", title="Time Splitters", desc="Leaves TNA in May; wins the IWGP Junior tag titles with Kushida November 11."),
            dict(year="2013", title="Super Juniors final", desc="Loses the final to Prince Devitt June 9."),
            dict(year="2014", title="Second reign", desc="Time Splitters beat the Young Bucks June 21; lose to reDRagon November 8."),
            dict(year="2015", title="Omega", desc="Loses to Kenny Omega for the IWGP Junior title May 3; foot injury in May."),
            dict(year="2017", title="ROH tag champions", desc="MCMG beat the Young Bucks September 22."),
            dict(year="2018", title="Step away", desc="ROH contract ends July 20; announces a storyline retirement July 24; physical therapy clinical."),
            dict(year="2020", title="Impact again", desc="Return at Slammiversary July 18; tag titles July 21."),
            dict(year="2022", title="Back with Sabin", desc="Loses to Jay White; beats Sabin for a title shot; third tag reign December 9."),
            dict(year="2023", title="World champion", desc="Wins the Impact World title June 9; beats Tanahashi and Alexander."),
            dict(year="2024", title="WWE", desc="Loses the title to Moose January 13; SmackDown debut October 18; WWE tag titles."),
            dict(year="2025", title="Chasing DIY", desc="Royal Rumble two out of three falls loss; TLC losses in April and at SummerSlam."),
            dict(year="2026", title="AEW", desc="Released by WWE in April; AEW July 30; beats FTR 3-2 in the best-of-five."),
        ],
    ),

    rivalries=dict(
        lead="The teams and champions on the other side.",
        cards=[
            dict(name="Beer Money",
                 desc="Bobby Roode and James Storm. MCMG took the TNA tag titles from them on July 11, 2010, won "
                      "a best of five, then lost the belts back at Genesis 2011."),
            dict(name="The Young Bucks",
                 desc="Junior tag opponents in New Japan, beaten for the IWGP titles in 2014 and the ROH titles "
                      "in 2017. Partners at Winter Is Coming 2026."),
            dict(name="FTR",
                 desc="Beat MCMG and Jay Lethal at All Out 2022. MCMG won the 2026 best-of-five 3-2 when Shelley "
                      "pinned Dax Harwood on November 11."),
            dict(name="Moose",
                 desc="Ended the Impact World title reign at Hard To Kill on January 13, 2024 and won the No "
                      "Surrender rematch."),
            dict(name="Chris Sabin",
                 desc="His partner, and twice his opponent: the 2005 Candido tournament final and a No. 1 "
                      "contender's match on July 21, 2022."),
            dict(name="DIY",
                 desc="Johnny Gargano and Tommaso Ciampa took the WWE Tag Team Championship from MCMG on "
                      "December 6, 2024."),
        ],
    ),

    media=dict(
        h2="Outside the Ring",
        lead="A wrestler, a clinician and a singer.",
        rows=[
            dict(when="2010", title="The High Crusade", kind="Music",
                 desc="Singer in the band with Chris Sabin and Petey Williams."),
            dict(when="Now", title="GRPPLNG", kind="Music",
                 desc="Singer and guitarist, again with Sabin."),
            dict(when="2018&ndash;", title="Physical therapy", kind="Career",
                 desc="Began a year-long clinical after his ROH contract ended."),
            dict(when="Coach", title="Jay White", kind="Teaching",
                 desc="Wikipedia names White as his student; they met at Sacrifice 2022."),
            dict(when="Games", title="Video games", kind="Game",
                 desc="TNA Impact!, TNA Wrestling Impact! and WWE 2K25."),
        ],
    ),

    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("218", "Day world title reign"),
            ("4", "Companies with a tag title"),
            ("10th", "Impact Triple Crown"),
        ],
        rows=[
            dict(name="Tag champion in TNA, ROH, NJPW and WWE",
                 sub="With Sabin, plus two IWGP reigns with Kushida."),
            dict(name="Impact World Champion",
                 sub="June 9, 2023 to January 13, 2024, beating Tanahashi and Alexander along the way."),
            dict(name="Tenth Impact Triple Crown winner",
                 sub="World, X Division and tag titles."),
            dict(name="PWI Tag Team of the Year 2010",
                 sub="With Chris Sabin."),
            dict(name="2008 CMLL International Gran Prix",
                 sub="Pinned Último Guerrero on July 25."),
            dict(name="2026 best-of-five over FTR",
                 sub="Won 3-2, with Shelley scoring the deciding pin."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    reference=[
        dict(k="Wikipedia", v="Alex Shelley", href="https://en.wikipedia.org/wiki/Alex_Shelley"),
        dict(k="Wikipedia", v="Chris Sabin", href="https://en.wikipedia.org/wiki/Chris_Sabin"),
        dict(k="Sacnilk", v="MCMG vs FTR match five", href="https://www.sacnilk.com/news/aew-dynamite-collision-november-11-2026-results-winners-full-recap"),
        dict(k="Fightful", v="Winter Is Coming eight-man", href="https://www.fightful.com/wrestling-news/339834-ftr-kasper-aew-winter-is-coming"),
        dict(k="Wrestling Inc.", v="WrestleDream 2026 match one", href="https://www.wrestlinginc.com/2289656/aew-wrestledream-2026-motor-city-machine-guns-ftr-1-0-series-lead/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/alex-shelley.md"),
    ],

    faq=[
        dict(q="What is Alex Shelley's real name?",
             a="Patrick Kenneth Martin. He was born on May 23, 1983 in Detroit, Michigan.",
             q_ld="What is Alex Shelley's real name?",
             a_ld="Alex Shelley's real name is Patrick Kenneth Martin. He was born on May 23, 1983 in Detroit, Michigan."),
        dict(q="Who is Alex Shelley's tag team partner?",
             a="Chris Sabin. They have been the Motor City Machine Guns since 2007. In New Japan he also teamed "
               "with Kushida as the Time Splitters.",
             q_ld="Who are the Motor City Machine Guns?",
             a_ld="The Motor City Machine Guns are Alex Shelley and Chris Sabin, a tag team formed in TNA in 2007 "
                  "that has held tag titles in TNA, ROH, New Japan and WWE."),
        dict(q="Has Alex Shelley been a world champion?",
             a="Yes. He won the Impact World Championship from Steve Maclin on June 9, 2023 and held it 218 days "
               "until Moose beat him at Hard To Kill.",
             q_ld="Did Alex Shelley win the Impact World Championship?",
             a_ld="Yes. Alex Shelley won the Impact World Championship from Steve Maclin at Against All Odds on "
                  "June 9, 2023 and lost it to Moose at Hard To Kill on January 13, 2024, a 218-day reign."),
        dict(q="Did the Motor City Machine Guns win titles in WWE?",
             a="Yes. They won the WWE Tag Team Championship from The Bloodline a week after their October 18, "
               "2024 SmackDown debut and lost it to DIY on December 6, 2024.",
             q_ld="What titles did the Motor City Machine Guns win in WWE?",
             a_ld="Alex Shelley and Chris Sabin won the WWE Tag Team Championship in October 2024 and held it "
                  "42 days before losing to DIY on December 6, 2024."),
        dict(q="How many tag titles has Alex Shelley won in TNA?",
             a="Three TNA and Impact World Tag Team reigns, all with Sabin: 2010, 2020 and 2022.",
             q_ld="How many times did Alex Shelley hold the TNA World Tag Team Championship?",
             a_ld="Alex Shelley held the TNA and Impact World Tag Team Championship three times with Chris Sabin, "
                  "winning it in July 2010, July 2020 and December 2022."),
        dict(q="Who were the Time Splitters?",
             a="Shelley and Kushida in New Japan. They won the 2012 Super Jr. Tag Tournament and the IWGP Junior "
               "tag titles on November 11, 2012 and June 21, 2014.",
             q_ld="Who were the Time Splitters in New Japan Pro-Wrestling?",
             a_ld="The Time Splitters were Alex Shelley and Kushida, two-time IWGP Junior Heavyweight Tag Team "
                  "Champions in 2012 and 2014."),
        dict(q="Who won the 2026 MCMG vs FTR series?",
             a="MCMG, 3-2. Shelley pinned Dax Harwood with a sunset flip in match five on November 11, 2026.",
             q_ld="Who won the 2026 best-of-five series between the Motor City Machine Guns and FTR?",
             a_ld="The Motor City Machine Guns won the 2026 best-of-five series with FTR 3-2. Alex Shelley pinned "
                  "Dax Harwood in the fifth match on November 11, 2026."),
        dict(q="What does Alex Shelley do outside wrestling?",
             a="He is a physical therapy clinician and plays in the band GRPPLNG with Sabin.",
             q_ld="What is Alex Shelley's job outside wrestling?",
             a_ld="Alex Shelley works as a physical therapy clinician and is the singer and guitarist of the band "
                  "GRPPLNG with Chris Sabin."),
        dict(q="Where is Alex Shelley now?",
             a="In AEW with Sabin as of November 30, 2026. They are No. 1 contenders for the AEW tag titles and "
               "are booked for Winter Is Coming on December 9.",
             q_ld="Is Alex Shelley in AEW?",
             a_ld="Yes. As of November 30, 2026 Alex Shelley wrestles for AEW with Chris Sabin as the Motor City "
                  "Machine Guns, having signed in July 2026."),
    ],

    tape=[
        dict(label="Real name", value="Patrick Kenneth Martin"),
        dict(label="Born", value="May 23, 1983", sub="Detroit, Michigan &middot; age 43"),
        dict(label="Billed", value="5 ft 10 in &middot; 215 lb", sub="from Detroit, Michigan"),
        dict(label="Trained by", value="Scott D'Amore &middot; Joe E. Legend", sub="Can-Am Wrestling School"),
        dict(label="Debut", value="March 2, 2002"),
        dict(label="Tag partner", value="Chris Sabin", sub="Motor City Machine Guns since 2007"),
        dict(label="Signature", value="Sliced Bread #2", sub="Shiranui"),
        dict(label="Also known as", value="Baby Bear &middot; David Decker"),
    ],

    born_iso="1983-05-23",
    bornplace="Detroit, Michigan, United States",
    nationality="United States",
    height_cm=178,
    weight_kg=98,
    ld=dict(
        alternateName=["Patrick Kenneth Martin", "Patrick Martin", "Motor City Machine Guns", "Time Splitters"],
        award=["Impact World Championship (1 reign, 2023-2024)",
               "TNA X Division Championship (1 reign, 2009)",
               "TNA / Impact World Tag Team Championship (3 reigns, with Chris Sabin)",
               "IWGP Junior Heavyweight Tag Team Championship (3 reigns)",
               "ROH World Tag Team Championship (1 reign, with Chris Sabin)",
               "WWE Tag Team Championship (1 reign, with Chris Sabin)",
               "Strong Openweight Tag Team Championship (1 reign, with Chris Sabin)",
               "Impact Triple Crown (tenth)",
               "PWI Tag Team of the Year (2010)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "TNA Wrestling", "New Japan Pro-Wrestling",
                    "Physical therapy"],
        description="Alex Shelley is an American professional wrestler and half of the Motor City Machine Guns "
                    "with Chris Sabin. He won the Impact World Championship in 2023 and has held tag team titles "
                    "in TNA, Ring of Honor, New Japan and WWE. He signed with AEW in 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Alex_Shelley"],
    ),
)
