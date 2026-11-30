# -*- coding: utf-8 -*-
"""Chris Sabin - dossier data.

Compiled November 30, 2026 FROM data/chris-sabin.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest. Researched with
Alex Shelley (build/wldata/alex_shelley.py); the Motor City Machine Guns rows
are shared, and Sabin's X Division and world title rows are added.

Status was searched, not recalled: as of 2026-11-30 Sabin is signed to AEW with
Shelley. MCMG won the best-of-five with FTR 3-2 on November 11, 2026 and are No.
1 contenders; they are booked with the Young Bucks at Winter Is Coming on
December 9, 2026. No date for the tag title shot was found (flagged).

Sections and deliberate omissions:
  * No Signature section: no star rating for a Sabin match was opened.
  * No walk-out theme band: theme not verified.
  * No MCMG tag-team page exists; the factions slot links Alex Shelley's page.
  * X Division reigns 6 and 9 lack an exact win day, so they appear in the
    titles section only.
  * No x_url / ig_url; no career win-loss total.
"""

ROWS = [
    # ---- TNA X Division, 2003-2007
    dict(result="W", date="2003-05-14", promo="TNA", type="tag", landmark=True,
         event="TNA weekly PPV", opponent="Amazing Red & Jerry Lynn",
         stip="Three-way; first X Division title", title="TNA X Division Championship"),
    dict(result="L", date="2003-08-20", promo="TNA", type="tag", landmark=True,
         event="TNA weekly PPV", opponent="Michael Shane and field",
         stip="The first Ultimate X", title="TNA X Division Championship"),
    dict(result="W", date="2004-01-07", promo="TNA", type="tag",
         event="TNA weekly PPV", opponent="Michael Shane, Christopher Daniels, Low Ki",
         stip="Second Ultimate X; second reign", title="TNA X Division Championship"),
    dict(result="L", date="2005-01-16", promo="TNA", type="tag",
         event="Final Resolution", opponent="AJ Styles and field",
         stip="Ultimate X", title="TNA X Division Championship"),
    dict(result="L", date="2005-09-09", promo="TNA", type="tag",
         event="Chris Candido Memorial Tournament", opponent="Alex Shelley & Sean Waltman",
         stip="Tournament final, with Shocker", title=""),
    dict(result="W", date="2006-05-18", promo="TNA",
         event="World X Cup", opponent="Petey Williams",
         stip="Sudden death; Team USA wins the Cup", title=""),
    dict(result="W", date="2006-07-16", promo="TNA", type="tag",
         event="TNA", opponent="Alex Shelley & Kevin Nash",
         stip="With Jay Lethal", title=""),
    dict(result="W", date="2006-08-25", promo="IND", type="tag",
         event="Zero1-Max, Korakuen Hall", opponent="Ikuto Hidaka & Minoru Fujita",
         stip="With Alex Shelley", title="NWA International Lightweight Tag Team Championship"),
    dict(result="W", date="2006-10-22", promo="TNA", landmark=True,
         event="Bound for Glory", opponent="Senshi",
         stip="Third reign", title="TNA X Division Championship"),
    dict(result="L", date="2006-11-02", promo="TNA",
         event="TNA Impact", opponent="AJ Styles",
         stip="Fight for the Right tournament", title="TNA X Division Championship"),
    dict(result="W", date="2007-01-14", promo="TNA", type="tag",
         event="Final Resolution", opponent="Christopher Daniels & Jerry Lynn",
         stip="Three-way; fourth reign", title="TNA X Division Championship"),
    dict(result="W", date="2007-03-11", promo="TNA",
         event="Destination X", opponent="Jerry Lynn",
         stip="Two out of three falls", title="TNA X Division Championship"),
    # ---- MCMG, 2009-2012
    dict(result="W", date="2009-01-04", promo="NJPW", type="tag", landmark=True,
         event="Wrestle Kingdom III", opponent="No Limit",
         stip="With Shelley", title="IWGP Junior Heavyweight Tag Team Championship"),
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
         stip="Reign ends", title="TNA World Tag Team Championship"),
    dict(result="L", date="2012-04-15", promo="TNA", type="tag",
         event="Lockdown", opponent="Magnus & Samoa Joe",
         stip="Steel cage", title="TNA World Tag Team Championship"),
    dict(result="L", date="2012-06-14", promo="TNA", type="tag",
         event="TNA Impact", opponent="Austin Aries and field",
         stip="Ultimate X; Sabin tears his left ACL", title="TNA X Division Championship"),
    # ---- 2013: the X Division and the world title
    dict(result="W", date="2013-06-02", promo="TNA", type="tag", landmark=True,
         event="Slammiversary XI", opponent="Kenny King & Suicide",
         stip="Ultimate X; fifth reign", title="TNA X Division Championship"),
    dict(result="L", date="2013-06-27", promo="TNA", type="tag",
         event="TNA Impact", opponent="Austin Aries & Suicide",
         stip="Three-way; Aries posed as Suicide", title="TNA X Division Championship"),
    dict(result="W", date="2013-07-18", promo="TNA", landmark=True,
         event="Impact: Destination X", opponent="Bully Ray",
         stip="Louisville; sixth TNA Triple Crown winner", title="TNA World Heavyweight Championship"),
    dict(result="L", date="2013-08-15", promo="TNA", landmark=True,
         event="Impact: Hardcore Justice", opponent="Bully Ray",
         stip="Steel cage, Norfolk, Virginia", title="TNA World Heavyweight Championship"),
    dict(result="W", date="2013-10-20", promo="TNA", type="tag", landmark=True,
         event="Bound for Glory", opponent="Austin Aries, Jeff Hardy, Manik, Samoa Joe",
         stip="Ultimate X; seventh reign", title="TNA X Division Championship"),
    dict(result="L", date="2014-01-16", promo="TNA",
         event="Genesis", opponent="Austin Aries",
         stip="Eighth reign ends", title="TNA X Division Championship"),
    # ---- ROH reunion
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
    # ---- Impact, 2020-2024
    dict(result="W", date="2020-07-18", promo="TNA", type="tag",
         event="Slammiversary", opponent="The Rascalz",
         stip="MCMG return to Impact", title=""),
    dict(result="W", date="2020-07-21", promo="TNA", type="tag", landmark=True,
         event="Impact!", opponent="The North",
         stip="Second tag reign (date flagged in the .md)", title="Impact World Tag Team Championship"),
    dict(result="L", date="2022-07-21", promo="TNA",
         event="Impact!", opponent="Alex Shelley",
         stip="No. 1 contender's match", title=""),
    dict(result="W", date="2022-12-09", promo="TNA", type="tag",
         event="Impact", opponent="Heath & Rhino",
         stip="Third tag reign", title="Impact World Tag Team Championship"),
    dict(result="L", date="2023-03-02", promo="TNA", type="tag",
         event="Impact", opponent="Ace Austin & Chris Bey",
         stip="Reign ends", title="Impact World Tag Team Championship"),
    dict(result="L", date="2023-07-15", promo="TNA",
         event="Slammiversary", opponent="Lio Rush",
         stip="Ninth reign ends at 36 days", title="TNA X Division Championship"),
    dict(result="W", date="2023-09-09", promo="TNA", landmark=True,
         event="Impact 1000 (taping)", opponent="Lio Rush",
         stip="Record tenth reign", title="TNA X Division Championship"),
    dict(result="W", date="2023-10-21", promo="TNA",
         event="Bound for Glory", opponent="Kenta",
         stip="Title defense", title="TNA X Division Championship"),
    dict(result="W", date="2023-10-28", promo="NJPW", type="tag",
         event="Rumble on 44th Street", opponent="Aussie Open and another team",
         stip="Three-way, with Shelley", title="Strong Openweight Tag Team Championship"),
    dict(result="L", date="2023-12-09", promo="TNA", type="tag",
         event="Final Resolution", opponent="Josh Alexander & Zack Sabre Jr.",
         stip="With Shelley", title=""),
    dict(result="L", date="2024-02-23", promo="TNA",
         event="No Surrender", opponent="Mustafa Ali",
         stip="Tenth reign ends at 167 days", title="TNA X Division Championship"),
    # ---- WWE
    dict(result="W", date="2024-10-25", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="The Bloodline",
         stip="Tama Tonga & Tonga Loa; a week after the debut", title="WWE Tag Team Championship"),
    dict(result="NC", date="2024-11-15", promo="WWE", type="tag",
         event="SmackDown", opponent="The Street Profits",
         stip="Tommaso Ciampa interferes", title="WWE Tag Team Championship"),
    dict(result="L", date="2024-12-06", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="DIY",
         stip="Gargano low blow on Sabin; reign ends at 42 days", title="WWE Tag Team Championship"),
    dict(result="L", date="2025-02-01", promo="WWE", type="tag",
         event="Royal Rumble", opponent="DIY",
         stip="Two out of three falls (opponent inferred, see the Shelley .md)", title="WWE Tag Team Championship"),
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
         stip="Best of five, match two (flagged in the Shelley .md)", title=""),
    dict(result="W", date="2026-10-28", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="FTR",
         stip="Best of five, match three; 2-1", title=""),
    dict(result="L", date="2026-11-07", promo="AEW", type="tag",
         event="AEW Collision", opponent="FTR",
         stip="Best of five, match four; 2-2", title=""),
    dict(result="W", date="2026-11-11", promo="AEW", type="tag", landmark=True,
         event="AEW Dynamite & Collision", opponent="FTR",
         stip="Match five; Shelley pins Harwood; No. 1 contenders", title=""),
]
ROWS.sort(key=lambda r: r["date"])

DATA = dict(
    slug="chris-sabin",
    name="Chris Sabin",
    realname="Joshua Harter",
    epithet="The Ten-Time X Division Champion",
    hook="Record, Titles & the Machine Guns",
    art="chris-sabin",

    meta_desc=("Chris Sabin: a record ten TNA X Division title reigns, the 2013 TNA World Heavyweight "
               "Championship from Bully Ray, and tag titles in TNA, ROH, NJPW and WWE with Alex Shelley as "
               "the Motor City Machine Guns. Sourced record."),
    og_desc=("The first Ultimate X, ten X Division reigns, a world title won and lost to Bully Ray, three ACL "
             "tears and the Motor City Machine Guns. All sourced."),
    tw_desc="Chris Sabin: ten-time X Division Champion, 2013 TNA World Champion, half of the Motor City Machine Guns.",

    debut_label="EST.",
    debut_year="2000",
    vitals_tagline="Motor City Machine Guns",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW Shop", sub="Official merch", tag="Shop",
             href="https://www.shopaew.com/"),
        dict(ic="AEW", title="All Elite Wrestling", sub="Official site", tag="Watch",
             href="https://www.allelitewrestling.com/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Chris_Sabin"),
    ],

    hero_kick="10&times; X Division Champion &middot; TNA World Champion 2013 &middot; Motor City Machine Guns",
    hero_tag="Pinckney, Michigan &middot; billed from Detroit &middot; <em>TNA &middot; NJPW &middot; ROH "
             "&middot; WWE &middot; AEW &middot; 2000&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, with Alex Shelley",
    now_tail=(" &middot; won the best-of-five series with FTR 3-2 on November 11, 2026 for a tag title shot; "
              "booked with the Young Bucks for Winter Is Coming, December 9"),
    hstats=[
        dict(value="10",   x=True,  label="X Division Reigns"),
        dict(value="1",    x=True,  label="World Title Reign"),
        dict(value="3",    x=True,  label="TNA Tag Title Reigns"),
        dict(value="2000", x=False, label="Pro Debut"),
    ],
    ghost_link="Ten X Division reigns across 21 years",
    vlabel="Est. 2000 &middot; Pinckney, Michigan",
    mono="CS",

    correction=3,
    overview=[
        "<b>Chris Sabin</b> was born Joshua Harter on February 4, 1982 in Pinckney, Michigan. He took his "
        "ring name from a Final Fantasy VI character, trained under Scott D'Amore at the Can-Am Wrestling "
        "School in Windsor, Ontario, and debuted for Border City Wrestling in 2000. He joined TNA in April "
        "2003 and won the X Division title on May 14, 2003 in a three-way with Amazing Red and Jerry Lynn.",

        "On August 20, 2003 he lost that title to Michael Shane in the first Ultimate X match, then won the "
        "second one on January 7, 2004. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">10&times;</span>'
        '<span class="pull-cap">TNA X Division Championship reigns, a record, 2003 to 2024</span></span>'
        "He won Ultimate X matches again at Slammiversary XI and Bound for Glory in 2013, and his tenth "
        "reign began on September 9, 2023. In the summer of 2007 he and Alex Shelley became the Motor City "
        "Machine Guns, IWGP Junior tag champions at Wrestle Kingdom III and TNA tag champions from July 11, "
        "2010.",

        "His world title came in 2013. He vacated the X Division title on July 11, then beat Bully Ray for "
        "the TNA World Heavyweight Championship on Impact: Destination X in Louisville on July 18. That made "
        "him TNA's sixth Triple Crown winner. Bully Ray took the belt back in a cage on August 15. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">torn ACLs: 2011, 2012 and 2019</span></span>'
        "Knee injuries cost him long stretches: an ACL and MCL tear in 2011, a left ACL tear in an Ultimate X "
        "match on June 14, 2012, and a full ACL tear at ROH tapings on January 12, 2019.",

        "Some things this page does not claim. It gives no exact debut date, because the source gives only "
        "the year. Two X Division reigns, the sixth and the ninth, have no exact start date here. The 2020 "
        "Impact tag title win is dated July 21, the Impact episode, not Slammiversary.",

        "As of November 30, 2026 Sabin is signed to AEW with Shelley. MCMG left WWE after Sabin's last match "
        "there on April 17, 2026, came back to AEW on Collision in Detroit on July 30, and won the "
        "best-of-five series with FTR 3-2 on November 11, which made them No. 1 contenders for the AEW World "
        "Tag Team Championship. They are booked with the Young Bucks for Winter Is Coming on December 9.",
    ],

    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["TNA", "NJPW", "ROH", "WWE", "AEW", "IND"],
        promo_labels={"TNA": "TNA &amp; Impact", "NJPW": "New Japan", "ROH": "Ring of Honor",
                      "WWE": "WWE", "AEW": "AEW", "IND": "Zero1"},
        stats=[
            ("10&times;", "X Division"),
            ("1&times;", "TNA World"),
            ("3&times;", "TNA tag titles"),
            ("1&times;", "IWGP Jr. tag"),
            ("1&times;", "ROH tag"),
            ("1&times;", "WWE tag"),
        ],
        lead=("Documented bouts and title changes from 2003 to 2026, a highlight set and not a career count. "
              "Singles rows are mostly X Division title matches; tag rows are with Alex Shelley unless noted. "
              "No career win&ndash;loss total is published because none was verified. Filter by promotion or "
              "match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    titles=dict(
        stats=[
            ("10&times;", "X Division, a record"),
            ("1&times;",  "TNA World Heavyweight"),
            ("6th",       "TNA Triple Crown"),
            ("2010",      "PWI Tag Team of the Year"),
        ],
        lead="Tag titles were all won with Alex Shelley. Counts follow Wikipedia's championship list.",
        rows=[
            dict(ic="W", name="TNA World Heavyweight Championship", count="1",
                 sub="Jul 18, 2013 from Bully Ray on Impact: Destination X &middot; lost to him in a cage "
                     "Aug 15, 2013 at Hardcore Justice"),
            dict(ic="X", name="TNA X Division Championship", count="10",
                 sub="2003 &middot; 2004 &middot; Bound for Glory 2006 &middot; Final Resolution 2007 &middot; "
                     "Slammiversary XI 2013 &middot; July 2013 &middot; Bound for Glory 2013 &middot; Dec 2013 "
                     "&middot; 2023 from Trey Miguel &middot; Sep 9, 2023 from Lio Rush, lost to Mustafa Ali "
                     "Feb 23, 2024"),
            dict(ic="T", name="TNA / Impact World Tag Team Championship", count="3",
                 sub="Jul 11, 2010 from Beer Money &middot; Jul 21, 2020 from The North &middot; Dec 9, 2022 "
                     "from Heath and Rhino"),
            dict(ic="IW", name="IWGP Junior Heavyweight Tag Team Championship", count="1",
                 sub="Jan 4, 2009 at Wrestle Kingdom III from No Limit &middot; lost to Apollo 55 Jul 5, 2009"),
            dict(ic="R", name="ROH World Tag Team Championship", count="1",
                 sub="Sep 22, 2017 from the Young Bucks &middot; lost to the Briscoes Mar 9, 2018"),
            dict(ic="WW", name="WWE Tag Team Championship", count="1",
                 sub="Oct 25, 2024 from The Bloodline &middot; lost to DIY Dec 6, 2024, 42 days"),
            dict(ic="S", name="Strong Openweight Tag Team Championship", count="1",
                 sub="Oct 28, 2023 at Rumble on 44th Street &middot; lost to Aussie Open at Capital Collision"),
            dict(ic="Z1", name="NWA International Lightweight Tag Team Championship", count="1",
                 sub="Zero1-Max, Aug 25, 2006 &middot; lost Apr 6, 2008"),
            dict(ic="WC", name="WWA International Cruiserweight Championship", count="1",
                 sub="May 2003, from Jerry Lynn; unified with the X Division title at Reckoning"),
        ],
    ),

    slot5=dict(
        id="factions",
        lead=('Since 2007 his career has been shared with '
              '<a class="opp-link" href="/wrestlers/alex-shelley/">Alex Shelley</a> as the Motor City Machine '
              'Guns. Before that he was a four-time X Division Champion and a World X Cup winner.'),
        cards=[
            dict(era="2007&ndash;present",
                 name="Motor City Machine Guns",
                 members="Chris Sabin, Alex Shelley",
                 desc="TNA from 2007, then reunions in ROH (2016), Impact (2020 and 2022), WWE (2024) and AEW (2026)."),
            dict(era="TNA &middot; 2004 &amp; 2006",
                 name="Team TNA, Team USA",
                 members="With Jerry Lynn, Christopher Daniels and Elix Skipper in 2004",
                 desc="World X Cup winners in 2004; Sabin beat Petey Williams in sudden death to win it in 2006."),
            dict(era="TNA &middot; 2003",
                 name="Triple X",
                 members="Sports Entertainment Xtreme",
                 desc="A TNA stable he was part of in 2003."),
            dict(era="TNA &middot; 2008&ndash;2009",
                 name="The Frontline",
                 members="TNA's younger roster, MCMG among them",
                 desc="Listed among his factions for 2008 and 2009."),
            dict(era="ROH &middot; 2015&ndash;2016",
                 name="Knights of the Rising Dawn, Search and Destroy",
                 members="KRD with Daniels and Kazarian; S&amp;D with Shelley, Jay White, Jonathan Gresham, Lio Rush",
                 desc="He turned on Daniels and Kazarian on February 26, 2016 to reform MCMG."),
        ],
    ),

    personas=dict(
        lead="One name since 2000, borrowed from a video game.",
        cards=[
            dict(mono="X", era="TNA &middot; 2003&ndash;2007", name="The X Division original",
                 desc="Champion in 2003, loser of the first Ultimate X, winner of the second."),
            dict(mono="MG", era="2007&ndash;present", name="Motor City Machine Gun",
                 desc="Half of the team with Alex Shelley."),
            dict(mono="WC", era="TNA &middot; 2013", name="The comeback champion",
                 desc="Back from two ACL tears to win the world title from Bully Ray."),
            dict(mono="JG", era="Listed alias", name="Josh Green",
                 desc="A ring name Wikipedia lists without detail."),
        ],
    ),

    career=dict(
        lead="The X Division's longest-running champion, and a tag specialist with Shelley.",
        rows=[
            dict(year="2000", title="Debut", desc="Border City Wrestling, after four months of training."),
            dict(year="2003", title="TNA", desc="First X Division title May 14; loses it in the first Ultimate X August 20."),
            dict(year="2004", title="Second Ultimate X", desc="Wins it January 7; stripped with a knee injury March 31; World X Cup."),
            dict(year="2006", title="World X Cup and gold", desc="Beats Petey Williams May 18; X Division title at Bound for Glory October 22."),
            dict(year="2007", title="Motor City Machine Guns", desc="Fourth X Division reign at Final Resolution; MCMG form."),
            dict(year="2009", title="Tokyo Dome", desc="IWGP Junior tag titles at Wrestle Kingdom III."),
            dict(year="2010", title="TNA tag champions", desc="Beat Beer Money July 11; PWI Tag Team of the Year."),
            dict(year="2011", title="Knee", desc="Lose the titles January 9; torn ACL and MCL announced June 2."),
            dict(year="2012", title="Second ACL", desc="Tears the left ACL in Ultimate X June 14."),
            dict(year="2013", title="World champion", desc="Ultimate X at Slammiversary; beats Bully Ray July 18; loses the cage rematch August 15; Ultimate X at Bound for Glory."),
            dict(year="2016", title="MCMG in ROH", desc="Turns on Daniels and Kazarian February 26."),
            dict(year="2017", title="ROH tag champions", desc="Beat the Young Bucks September 22."),
            dict(year="2019", title="Third ACL", desc="Full ACL tear January 12; leaves ROH in March."),
            dict(year="2020", title="Impact", desc="MCMG return July 18; tag titles July 21."),
            dict(year="2023", title="Tenth reign", desc="X Division title from Lio Rush September 9; beats Kenta at Bound for Glory."),
            dict(year="2024", title="WWE", desc="Last TNA match March 23; SmackDown debut October 18; WWE tag titles."),
            dict(year="2026", title="AEW", desc="Last WWE match April 17; AEW July 30; beats FTR 3-2."),
        ],
    ),

    rivalries=dict(
        lead="The men he traded the X Division title with, and one world champion.",
        cards=[
            dict(name="Austin Aries",
                 desc="Traded the X Division title back and forth in 2013 and 2014. Aries won the June 14, 2012 "
                      "Ultimate X where Sabin tore his ACL."),
            dict(name="Bully Ray",
                 desc="Sabin took the TNA World Heavyweight Championship from him on July 18, 2013. Bully Ray won "
                      "it back in a steel cage on August 15."),
            dict(name="AJ Styles",
                 desc="Won the Final Resolution 2005 Ultimate X and took the X Division title from Sabin on "
                      "November 2, 2006."),
            dict(name="Jerry Lynn",
                 desc="The 2003 cruiserweight exchange, the Final Resolution 2007 three-way and a two out of "
                      "three falls match at Destination X 2007."),
            dict(name="Beer Money",
                 desc="Bobby Roode and James Storm. MCMG beat them for the tag titles in 2010 and lost them back "
                      "at Genesis 2011."),
            dict(name="FTR",
                 desc="MCMG won the 2026 best-of-five 3-2 to earn a tag title shot."),
        ],
    ),

    media=dict(
        h2="Outside the Ring",
        lead="Bass guitar, reality TV and a game roster.",
        rows=[
            dict(when="2010", title="The High Crusade", kind="Music",
                 desc="Bassist; debut album It's Not What You Think, September 7, 2010."),
            dict(when="Now", title="GRPPLNG", kind="Music",
                 desc="Bassist, with Alex Shelley."),
            dict(when="2008", title="MTV's MADE", kind="TV",
                 desc="Appeared on the MTV series."),
            dict(when="Games", title="Video games", kind="Game",
                 desc="TNA Impact!, TNA Impact!: Cross the Line, TNA Wrestling Impact!, WWE 2K25 and WWE 2K26."),
            dict(when="2003", title="TNA year-end awards", kind="Award",
                 desc="Match of the Year and Memorable Moment of the Year, for the first Ultimate X."),
        ],
    ),

    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("10", "X Division reigns"),
            ("6th", "TNA Triple Crown"),
            ("5", "Ultimate X wins listed"),
        ],
        rows=[
            dict(name="Record ten X Division title reigns",
                 sub="From May 14, 2003 to February 23, 2024."),
            dict(name="In the first Ultimate X",
                 sub="August 20, 2003. TNA's Memorable Moment of the Year."),
            dict(name="Sixth TNA Triple Crown winner",
                 sub="Completed with the world title on July 18, 2013."),
            dict(name="Tag champion in four companies",
                 sub="TNA, New Japan, ROH and WWE, all with Shelley."),
            dict(name="Two World X Cups",
                 sub="2004 and 2006."),
            dict(name="PWI Tag Team of the Year 2010",
                 sub="With Shelley; also the Baltimore Sun's pick."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The Ultimate X count is "
                  "the wins listed in the Wikipedia article."),
    ),

    reference=[
        dict(k="Wikipedia", v="Chris Sabin", href="https://en.wikipedia.org/wiki/Chris_Sabin"),
        dict(k="Wikipedia", v="Alex Shelley", href="https://en.wikipedia.org/wiki/Alex_Shelley"),
        dict(k="Wikipedia", v="Final Resolution 2007", href="https://en.wikipedia.org/wiki/Final_Resolution_(2007)"),
        dict(k="Sacnilk", v="MCMG vs FTR match five", href="https://www.sacnilk.com/news/aew-dynamite-collision-november-11-2026-results-winners-full-recap"),
        dict(k="Fightful", v="Winter Is Coming eight-man", href="https://www.fightful.com/wrestling-news/339834-ftr-kasper-aew-winter-is-coming"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/chris-sabin.md"),
    ],

    faq=[
        dict(q="What is Chris Sabin's real name?",
             a="Joshua Harter. He was born on February 4, 1982 in Pinckney, Michigan.",
             q_ld="What is Chris Sabin's real name?",
             a_ld="Chris Sabin's real name is Joshua Harter. He was born on February 4, 1982 in Pinckney, Michigan."),
        dict(q="How many times has Chris Sabin won the X Division Championship?",
             a="Ten times, a record. The first was May 14, 2003 and the tenth began September 9, 2023.",
             q_ld="How many times was Chris Sabin TNA X Division Champion?",
             a_ld="Chris Sabin held the TNA X Division Championship a record ten times, from 2003 to 2024."),
        dict(q="Was Chris Sabin a world champion?",
             a="Yes. He beat Bully Ray for the TNA World Heavyweight Championship on July 18, 2013 and lost it "
               "back to him in a cage on August 15.",
             q_ld="When did Chris Sabin win the TNA World Heavyweight Championship?",
             a_ld="Chris Sabin won the TNA World Heavyweight Championship from Bully Ray on Impact: Destination X "
                  "on July 18, 2013 and lost it to Bully Ray in a steel cage on August 15, 2013."),
        dict(q="Was Chris Sabin in the first Ultimate X match?",
             a="Yes. He lost the X Division title to Michael Shane in it on August 20, 2003, and won the second "
               "Ultimate X on January 7, 2004.",
             q_ld="Who won the first Ultimate X match in TNA?",
             a_ld="Michael Shane won the first Ultimate X match on August 20, 2003, taking the TNA X Division "
                  "Championship from Chris Sabin."),
        dict(q="Who is Chris Sabin's tag partner?",
             a="Alex Shelley. They have been the Motor City Machine Guns since 2007.",
             q_ld="Who is in the Motor City Machine Guns with Chris Sabin?",
             a_ld="Chris Sabin's partner in the Motor City Machine Guns is Alex Shelley; they formed the team in "
                  "TNA in 2007."),
        dict(q="How many times has Chris Sabin torn his ACL?",
             a="Three times by the sources: an ACL and MCL tear announced in June 2011, a left ACL tear on June "
               "14, 2012, and a full tear on January 12, 2019.",
             q_ld="What knee injuries has Chris Sabin had?",
             a_ld="Chris Sabin tore his ACL and MCL in 2011, his left ACL on June 14, 2012, and his ACL again on "
                  "January 12, 2019."),
        dict(q="Did Chris Sabin win a title in WWE?",
             a="Yes. With Shelley he won the WWE Tag Team Championship from The Bloodline on October 25, 2024 and "
               "lost it to DIY on December 6.",
             q_ld="Did Chris Sabin hold the WWE Tag Team Championship?",
             a_ld="Yes. Chris Sabin and Alex Shelley won the WWE Tag Team Championship on October 25, 2024 and "
                  "lost it to DIY on December 6, 2024."),
        dict(q="Where does the name Chris Sabin come from?",
             a="From Sabin Rene Figaro, a character in Final Fantasy VI.",
             q_ld="Where did Chris Sabin get his ring name?",
             a_ld="Chris Sabin's ring name comes from Sabin Rene Figaro, a character in the video game Final Fantasy VI."),
        dict(q="Where is Chris Sabin now?",
             a="In AEW with Shelley as of November 30, 2026. They won the best-of-five with FTR on November 11 "
               "and are No. 1 contenders for the AEW tag titles.",
             q_ld="Is Chris Sabin in AEW?",
             a_ld="Yes. As of November 30, 2026 Chris Sabin wrestles for AEW with Alex Shelley as the Motor City "
                  "Machine Guns."),
    ],

    tape=[
        dict(label="Real name", value="Joshua Harter"),
        dict(label="Born", value="February 4, 1982", sub="Pinckney, Michigan &middot; age 44"),
        dict(label="Billed", value="5 ft 10 in &middot; 205 lb", sub="from Detroit, Michigan"),
        dict(label="Trained by", value="Scott D'Amore", sub="Can-Am Wrestling School; also Nate Mattson, Bobo Brown"),
        dict(label="Debut", value="2000", sub="Border City Wrestling"),
        dict(label="Tag partner", value="Alex Shelley", sub="Motor City Machine Guns since 2007"),
        dict(label="X Division", value="10 reigns", sub="a TNA record"),
        dict(label="Also known as", value="Josh Green"),
    ],

    born_iso="1982-02-04",
    bornplace="Pinckney, Michigan, United States",
    nationality="United States",
    height_cm=178,
    weight_kg=93,
    ld=dict(
        alternateName=["Joshua Harter", "Josh Green", "Motor City Machine Guns"],
        award=["TNA World Heavyweight Championship (1 reign, 2013)",
               "TNA X Division Championship (10 reigns, a record)",
               "TNA / Impact World Tag Team Championship (3 reigns, with Alex Shelley)",
               "IWGP Junior Heavyweight Tag Team Championship (1 reign, with Alex Shelley)",
               "ROH World Tag Team Championship (1 reign, with Alex Shelley)",
               "WWE Tag Team Championship (1 reign, with Alex Shelley)",
               "Strong Openweight Tag Team Championship (1 reign, with Alex Shelley)",
               "TNA Triple Crown (sixth)",
               "PWI Tag Team of the Year (2010)"],
        knowsAbout=["Professional wrestling", "TNA X Division", "Tag team wrestling", "TNA Wrestling"],
        description="Chris Sabin is an American professional wrestler, a record ten-time TNA X Division Champion "
                    "and the 2013 TNA World Heavyweight Champion. With Alex Shelley as the Motor City Machine "
                    "Guns he has held tag team titles in TNA, Ring of Honor, New Japan and WWE, and he signed "
                    "with AEW in 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Chris_Sabin"],
    ),
)
