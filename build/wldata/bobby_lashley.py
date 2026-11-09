# -*- coding: utf-8 -*-
"""Bobby Lashley - dossier data.

Compiled November 9, 2026, FROM data/bobby-lashley.md (every claim is sourced
there). Status was searched, not recalled: as of 2026-11-09 he is an active AEW
wrestler with The Hurt Syndicate; his most recent documented match was taped
October 28, 2026 in St. Louis and aired on Collision on October 31 (PWTorch).

The old page (~924 words) was harvested and then verified. It carried several
errors that are corrected here, not carried over: an unsourced 78-34 "record"
and method percentages, a 2018 TNA title reign that never happened, a Day 1 2022
"vs Roman Reigns" row, a Royal Rumble 2022 "loss" (he won the WWE title that
night), an Elimination Chamber 2021 "win over Seth Rollins", and unsourced star
ratings. Full list in the .md.

Sections and deliberate omissions:
  * Slot 10 is "mma": 17 pro fights, the full Sherdog ledger (15-2). He never
    fought in the UFC. The generator's SEC_META heading for "mma" is hard-coded
    "MMA Record - UFC"; slot10["h2"] below carries the correct heading for when
    sec_slot10 honours an override the way sec_media does. The lead says it
    plainly in the meantime.
  * No Signature section: no sourced star ratings exist for his matches, and the
    old page's ratings were unsourced.
  * No walk-out theme band: no entrance-theme credit was verified this pass.
  * No x_url / ig_url: handles not verified this pass, omitted rather than guessed.
  * No career win-loss total: none verified. record.total is the honest row count.
  * World-title count "8" counts WWE's ECW World Championship as a world title
    (2 WWE + 2 ECW + 4 TNA). Without ECW it is 6. The rule is printed on the page.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- WWE, first run (2005-2008). ECW-brand matches are WWE matches.
    dict(result="W", date="2005-09-23", promo="WWE", landmark=True,
         event="SmackDown", opponent="Simon Dean",
         stip="Singles. Televised WWE debut", title=""),
    dict(result="L", date="2006-01-29", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2006 Rumble field",
         stip="First SmackDown qualifier; eliminated by Big Show and Kane", title=""),
    dict(result="L", date="2006-05-21", promo="WWE", landmark=True,
         event="Judgment Day", opponent="Booker T",
         stip="King of the Ring final. Finlay's shillelagh, then Booker's scissors kick",
         title="King of the Ring"),
    dict(result="W", date="2006-05-26", promo="WWE", landmark=True,
         event="SmackDown", opponent="JBL",
         stip="Singles. First championship in WWE", title="WWE United States Championship"),
    dict(result="W", date="2006-12-03", promo="WWE", type="tag", landmark=True,
         event="December to Dismember", opponent="Big Show, CM Punk, Test, Rob Van Dam & Hardcore Holly",
         stip="Extreme Elimination Chamber on WWE's ECW brand; speared Big Show last",
         title="ECW World Championship"),
    dict(result="W", date="2007-04-01", promo="WWE", landmark=True,
         event="WrestleMania 23", opponent="Umaga",
         stip="Battle of the Billionaires, Hair vs. Hair, for Donald Trump vs. Mr. McMahon; Stone Cold Steve Austin refereed",
         title=""),
    dict(result="L", date="2007-04-29", promo="WWE", type="tag",
         event="Backlash", opponent="Mr. McMahon, Shane McMahon & Umaga",
         stip="3-on-1 handicap; McMahon took the title", title="ECW World Championship"),
    dict(result="W", date="2007-06-03", promo="WWE", landmark=True,
         event="One Night Stand", opponent="Mr. McMahon",
         stip="Street Fight. Second ECW reign; stripped after the June 11 draft to Raw",
         title="ECW World Championship"),
    # ---- TNA (2014-2017)
    dict(result="W", date="2014-06-19", promo="TNA", landmark=True,
         event="Impact Wrestling", opponent="Eric Young",
         stip="Singles. First world title reign", title="TNA World Heavyweight Championship"),
    dict(result="L", date="2014-09-18", promo="TNA",
         event="Impact Wrestling (taping)", opponent="Bobby Roode",
         stip="Singles. Taped September 18, aired later", title="TNA World Heavyweight Championship"),
    dict(result="W", date="2015-01-07", promo="TNA", landmark=True,
         event="Impact Wrestling", opponent="Bobby Roode",
         stip="Singles. Second reign", title="TNA World Heavyweight Championship"),
    dict(result="L", date="2015-10-04", promo="TNA",
         event="Bound for Glory", opponent="Bobby Roode",
         stip="Singles challenge", title="TNA King of the Mountain Championship"),
    dict(result="W", date="2016-06-12", promo="TNA", landmark=True,
         event="Slammiversary", opponent="Drew Galloway",
         stip="Tap Out or Knockout. Won by knockout; third reign",
         title="TNA World Heavyweight Championship"),
    dict(result="W", date="2016-07-21", promo="TNA", landmark=True,
         event="Impact Wrestling", opponent="Eddie Edwards",
         stip="Six Sides of Steel. World and X Division titles at once",
         title="TNA X Division Championship"),
    dict(result="W", date="2016-08-11", promo="TNA",
         event="Impact Wrestling", opponent="James Storm",
         stip="Title vs. title", title="TNA King of the Mountain Championship"),
    dict(result="W", date="2017-01-08", promo="TNA", landmark=True,
         event="Impact Wrestling (taping)", opponent="Eddie Edwards",
         stip="30-minute Iron Man match. Fourth reign", title="TNA World Heavyweight Championship"),
    dict(result="L", date="2017-07-02", promo="TNA", landmark=True,
         event="Slammiversary XV", opponent="Alberto El Patron",
         stip="Singles. Ended his fourth and last TNA world reign",
         title="TNA World Heavyweight Championship"),
    # ---- WWE, return (2018-2024)
    dict(result="W", date="2018-07-15", promo="WWE", landmark=True,
         event="Extreme Rules", opponent="Roman Reigns",
         stip="Singles", title=""),
    dict(result="W", date="2019-01-14", promo="WWE", landmark=True,
         event="Raw", opponent="Dean Ambrose",
         stip="Singles. First Intercontinental title", title="WWE Intercontinental Championship"),
    dict(result="L", date="2019-02-17", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="Finn Balor",
         stip="2-on-1 handicap, with Lio Rush", title="WWE Intercontinental Championship"),
    dict(result="W", date="2019-03-11", promo="WWE",
         event="Raw", opponent="Finn Balor",
         stip="Singles. Second Intercontinental reign", title="WWE Intercontinental Championship"),
    dict(result="L", date="2019-04-07", promo="WWE",
         event="WrestleMania 35", opponent="Finn Balor",
         stip="Singles", title="WWE Intercontinental Championship"),
    dict(result="L", date="2019-07-14", promo="WWE",
         event="Extreme Rules", opponent="Braun Strowman",
         stip="Last Man Standing", title=""),
    dict(result="W", date="2019-12-15", promo="WWE",
         event="TLC", opponent="Rusev",
         stip="Tables match. The Lana storyline", title=""),
    dict(result="L", date="2020-04-05", promo="WWE",
         event="WrestleMania 36 Night 2", opponent="Aleister Black",
         stip="Singles", title=""),
    dict(result="L", date="2020-06-14", promo="WWE",
         event="Backlash", opponent="Drew McIntyre",
         stip="Singles. Lana interfered", title="WWE Championship"),
    dict(result="W", date="2020-08-30", promo="WWE", landmark=True,
         event="Payback", opponent="Apollo Crews",
         stip="Singles", title="WWE United States Championship"),
    dict(result="W", date="2020-11-22", promo="WWE",
         event="Survivor Series", opponent="Sami Zayn",
         stip="Champion vs. champion", title=""),
    dict(result="L", date="2021-02-21", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="Riddle & John Morrison",
         stip="Triple threat. Riddle won the title", title="WWE United States Championship"),
    dict(result="W", date="2021-03-01", promo="WWE", landmark=True,
         event="Raw", opponent="The Miz",
         stip="Lumberjack match, won by Hurt Lock. First WWE Championship",
         title="WWE Championship"),
    dict(result="W", date="2021-04-10", promo="WWE", landmark=True,
         event="WrestleMania 37 Night 1", opponent="Drew McIntyre",
         stip="Singles. Retained with the Hurt Lock", title="WWE Championship"),
    dict(result="W", date="2021-06-20", promo="WWE",
         event="Hell in a Cell", opponent="Drew McIntyre",
         stip="Last Chance Hell in a Cell", title="WWE Championship"),
    dict(result="W", date="2021-08-21", promo="WWE", landmark=True,
         event="SummerSlam", opponent="Goldberg",
         stip="Singles. Referee stoppage", title="WWE Championship"),
    dict(result="L", date="2021-09-13", promo="WWE", landmark=True,
         event="Raw", opponent="Big E",
         stip="Money in the Bank cash-in. Ended a 196-day reign", title="WWE Championship"),
    dict(result="L", date="2021-10-21", promo="WWE",
         event="Crown Jewel", opponent="Goldberg",
         stip="No Holds Barred", title=""),
    dict(result="L", date="2022-01-01", promo="WWE", type="tag",
         event="Day 1", opponent="Brock Lesnar, Seth Rollins, Kevin Owens & Big E",
         stip="Fatal five-way. Lesnar won", title="WWE Championship"),
    dict(result="W", date="2022-01-29", promo="WWE", landmark=True,
         event="Royal Rumble", opponent="Brock Lesnar",
         stip="Singles. Roman Reigns interfered; second WWE Championship",
         title="WWE Championship"),
    dict(result="L", date="2022-02-19", promo="WWE", type="tag",
         event="Elimination Chamber, Jeddah", opponent="Brock Lesnar, Seth Rollins, Riddle, AJ Styles & Austin Theory",
         stip="Elimination Chamber. Pulled from the match; Lesnar won the title",
         title="WWE Championship"),
    dict(result="W", date="2022-04-03", promo="WWE",
         event="WrestleMania 38 Night 2", opponent="Omos",
         stip="Singles", title=""),
    dict(result="W", date="2022-07-02", promo="WWE", landmark=True,
         event="Money in the Bank", opponent="Austin Theory",
         stip="Singles. Third US title", title="WWE United States Championship"),
    dict(result="W", date="2022-07-30", promo="WWE",
         event="SummerSlam", opponent="Austin Theory",
         stip="Singles", title="WWE United States Championship"),
    dict(result="L", date="2022-10-10", promo="WWE",
         event="Raw", opponent="Seth Rollins",
         stip="Singles. Ended a 100-day reign", title="WWE United States Championship"),
    dict(result="L", date="2022-11-05", promo="WWE",
         event="Crown Jewel", opponent="Brock Lesnar",
         stip="Singles", title=""),
    dict(result="W", date="2023-02-18", promo="WWE",
         event="Elimination Chamber", opponent="Brock Lesnar",
         stip="Singles. Won by disqualification after a low blow", title=""),
    dict(result="W", date="2023-03-31", promo="WWE", type="tag", landmark=True,
         event="SmackDown (WrestleMania 39 week)", opponent="The battle royal field",
         stip="Andre the Giant Memorial Battle Royal", title="Andre the Giant Memorial Trophy"),
    dict(result="W", date="2024-04-07", promo="WWE", type="tag",
         event="WrestleMania XL Night 2", opponent="The Final Testament",
         stip="Philadelphia Street Fight, with The Street Profits; Bubba Ray Dudley refereed",
         title=""),
    dict(result="W", date="2024-05-05", promo="WWE",
         event="House show", opponent="Santos Escobar",
         stip="Singles. Last WWE match; contract expired August 16, 2024", title=""),
    # ---- AEW (2024-present)
    dict(result="W", date="2024-11-20", promo="AEW", type="tag",
         event="Dynamite", opponent="Cheeseburger & Joe Keys",
         stip="2-on-1 handicap. AEW in-ring debut", title=""),
    dict(result="W", date="2024-11-23", promo="AEW", landmark=True,
         event="Full Gear", opponent="Swerve Strickland",
         stip="Singles. Three weeks after his AEW debut", title=""),
    dict(result="W", date="2025-01-22", promo="AEW", type="tag", landmark=True,
         event="Dynamite", opponent="Private Party",
         stip="Tag, with Shelton Benjamin. First tag title in a major promotion",
         title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-03-09", promo="AEW", type="tag",
         event="Revolution", opponent="The Outrunners",
         stip="Tag, with Shelton Benjamin", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-04-06", promo="AEW", type="tag",
         event="Dynasty", opponent="Big Bill & Bryan Keith",
         stip="Tag, with Shelton Benjamin; MJF helped", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-05-25", promo="AEW", type="tag",
         event="Double or Nothing", opponent="Sons of Texas",
         stip="Tag, with Shelton Benjamin", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-07-12", promo="AEW", type="tag",
         event="All In", opponent="JetSpeed & The Patriarchy",
         stip="Three-way tag, with Shelton Benjamin", title="AEW World Tag Team Championship"),
    dict(result="L", date="2025-08-24", promo="AEW", type="tag", landmark=True,
         event="Forbidden Door", opponent="Brodido",
         stip="Three-way tag. Ended a 214-day reign", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-10-12", promo="AEW", type="tag",
         event="WrestleDream", opponent="The Demand",
         stip="Tornado trios, with MVP & Shelton Benjamin. Earned a trios title shot", title=""),
    dict(result="L", date="2025-10-22", promo="AEW", type="tag",
         event="Dynamite", opponent="The Opps",
         stip="Trios, with MVP & Shelton Benjamin. Samoa Joe beat MVP for the fall",
         title="AEW World Trios Championship"),
    dict(result="L", date="2025-11-22", promo="AEW", type="tag",
         event="Full Gear", opponent="The Casino Gauntlet field",
         stip="Opened the gauntlet; taken out by Gates of Agony. Ricochet won",
         title="AEW National Championship"),
    dict(result="W", date="2026-05-24", promo="AEW", type="tag",
         event="Double or Nothing", opponent="Ricochet's team",
         stip="Stadium Stampede, on Chris Jericho's team",
         title=""),
    dict(result="W", date="2026-10-28", promo="AEW", type="tag",
         event="Collision, St. Louis", opponent="Aaron Solo & Nick Comoroto",
         stip="Tag, with Shelton Benjamin. Taped October 28, aired October 31; most recent documented match",
         title=""),
]

DATA = dict(
    slug="bobby-lashley",
    name="Bobby Lashley",
    realname="Franklin Roberto Lashley",
    epithet="The All Mighty",
    hook="Record, Titles & MMA",
    art="bobby-lashley",

    meta_desc=("Bobby Lashley: three-time NAIA champion, Army sergeant, two-time WWE Champion, "
               "four-time TNA world champion and a 15-2 MMA fighter. Full sourced record, titles, "
               "the Hurt Business and his AEW run."),
    og_desc=("The All Mighty: NAIA champion, WWE Champion in 2021 and 2022, four TNA world titles, "
             "15-2 in MMA, and now The Hurt Syndicate in AEW."),
    tw_desc="Bobby Lashley: 2 WWE titles, 4 TNA world titles, 15-2 in MMA. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2005",
    height_imp="6&#8242;3&#8243;",
    weight_lb="273",
    world_titles="8",
    vitals_tagline="The All Mighty",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="WWE", title="WWE Alumni Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/bobby-lashley"),
        dict(ic="MMA", title="Sherdog Fight Record", sub="15-2, all 17 bouts", tag="Read",
             href="https://www.sherdog.com/fighter/Bobby-Lashley-39806"),
        dict(ic="2K", title="WWE 2K", sub="Playable across the 2K series", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Three-time NAIA champion &middot; Army sergeant &middot; WWE, TNA and AEW gold &middot; 15&ndash;2 in MMA",
    hero_tag="Junction City, Kansas &middot; <em>billed from Colorado Springs &middot; WWE "
             "2005&ndash;2008, TNA, MMA, WWE 2018&ndash;2024, AEW 2024&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, The Hurt Syndicate",
    now_tail=(" &middot; teams with Shelton Benjamin under MVP; back from a late-2025 injury, "
              "most recently beating Aaron Solo &amp; Nick Comoroto on the October 31, 2026 Collision"),
    hstats=[
        dict(value="8",   x=True,  label="World Titles"),
        dict(value="15",  x=False, label="Pro MMA Wins"),
        dict(value="196", x=False, label="Day WWE Title Reign"),
        dict(value="3",   x=True,  label="NAIA National Titles"),
    ],
    ghost_link="From the Army wrestling room to WWE Champion at 44",
    vlabel="Est. 2005 &middot; Junction City, Kansas",
    mono="BL",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Bobby Lashley</b> is the rare wrestler whose credentials came first. Before WWE he "
        "won three NAIA national titles at 177 pounds for Missouri Valley College, in 1996, 1997 "
        "and 1998, and wrestled for the U.S. Army's World Class Athlete Program as a sergeant. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">NAIA national titles at 177 lb, 1996&ndash;1998, Missouri Valley College</span></span>'
        "A 2003 knee injury, suffered diving for cover during a bank robbery in Colorado Springs, "
        "ended his Olympic bid. WWE signed him, and he debuted on SmackDown on September 23, 2005 "
        "by beating Simon Dean.",

        "The first WWE run moved fast. He reached the 2006 King of the Ring final and lost it to "
        "Booker T at Judgment Day after Finlay's shillelagh. He won the United States title from "
        "JBL five days later. On December 3, 2006 he won the ECW World Championship in the Extreme "
        "Elimination Chamber by spearing Big Show. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">WM 23</span>'
        '<span class="pull-cap">Lashley beat Umaga for Donald Trump, and Mr. McMahon lost his hair</span></span>'
        "At WrestleMania 23 he was Donald Trump's man in the Battle of the Billionaires, beating "
        "Umaga with Stone Cold Steve Austin refereeing, which got Mr. McMahon's head shaved. "
        "McMahon took the ECW title from him, Lashley took it back at One Night Stand, and then "
        "McMahon stripped him after the June 2007 draft sent him to Raw. WWE released him on "
        "February 4, 2008.",

        "One point needs care. That ECW title was WWE's revival of the ECW belt on its own ECW "
        "brand, which ran from 2006 to 2010. It was not the championship of the original Extreme "
        "Championship Wrestling, the Philadelphia promotion that closed in 2001, and Lashley never "
        "worked for that company. WWE billed the belt as the ECW World Championship, which is why "
        "this page counts eight world titles: two WWE Championships, two ECW World Championships "
        "and four TNA World Heavyweight Championships. Leave out the ECW reigns and the count is six.",

        "The decade away is the part most profiles rush. He went 15&ndash;2 as a professional "
        "mixed martial artist between 2008 and 2016, per Sherdog, with wins over Bob Sapp and Wes "
        "Sims, regional heavyweight titles in Shark Fights and Xtreme Fight Night, and a perfect "
        "5&ndash;0 in Bellator. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">15&ndash;2</span>'
        '<span class="pull-cap">pro MMA record per Sherdog, 2008&ndash;2016; 5&ndash;0 in Bellator</span></span>'
        "In between he wrestled for TNA, where he won the TNA World Heavyweight Championship four "
        "times from 2014 to 2017, plus the X Division and King of the Mountain titles in 2016.",

        "WWE brought him back on April 9, 2018. The second run found its shape in June 2020, when "
        "MVP formed The Hurt Business around him. He won the United States title that August and "
        "the WWE Championship from The Miz on March 1, 2021, with the Hurt Lock in a lumberjack "
        "match. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">196</span>'
        '<span class="pull-cap">days as WWE Champion, March 1 to September 13, 2021</span></span>'
        "That reign lasted 196 days and ran through Drew McIntyre at WrestleMania 37 and Goldberg "
        "at SummerSlam before Big E cashed in on him. He beat Brock Lesnar for the title again at "
        "the 2022 Royal Rumble and lost it three weeks later in the Elimination Chamber. A third US "
        "title, the 2023 Andre the Giant Memorial Battle Royal and The Pride with The Street "
        "Profits followed before his contract ran out on August 16, 2024.",

        "He signed with AEW in September 2024 and debuted on October 30 by attacking Swerve "
        "Strickland, reuniting with MVP and Shelton Benjamin as The Hurt Syndicate. Lashley and "
        "Benjamin held the AEW World Tag Team Championship for 214 days in 2025. An undisclosed "
        "injury kept him out from late November 2025 until spring 2026. As of November 9, 2026 he "
        "is active on AEW television, mostly on Collision, where he and Benjamin beat Aaron Solo "
        "and Nick Comoroto on the October 31 episode.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["WWE", "TNA", "AEW"],
        promo_labels={"WWE": "WWE", "TNA": "TNA", "AEW": "AEW"},
        stats=[
            ("2&times;", "WWE Championships"),
            ("4&times;", "TNA world titles"),
            ("3&times;", "US titles"),
            ("2&times;", "ECW titles"),
            ("214",      "Day AEW tag reign"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row here is sourced in the research file, from the 2005 SmackDown debut to a "
              "Collision tag win taped October 28, 2026. It is a documented subset, not a career "
              "count, and no career win&ndash;loss total is printed because none was verified. "
              "ECW-brand matches from 2006 and 2007 are filed under WWE, because WWE ran that "
              "brand. His MMA fights have their own table further down. Turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("8",   "World titles (ECW counted)"),
            ("196", "Longest WWE title reign (days)"),
            ("3",   "Promotions with gold"),
            ("2",   "MMA regional titles"),
        ],
        lead=("Gold in WWE, TNA and AEW, plus two regional MMA belts. The world-title count "
              "depends on one counting rule, stated below the ECW row."),
        rows=[
            dict(ic="W", name="WWE Championship", count="2",
                 sub="March 1, 2021, beat The Miz in a lumberjack match on Raw &middot; "
                     "<b>196 days</b>, lost to Big E's Money in the Bank cash-in on September 13, "
                     "2021 &middot; January 29, 2022, beat Brock Lesnar at the Royal Rumble &middot; "
                     "lost in the Elimination Chamber in Jeddah on February 19, 2022"),
            dict(ic="E", name="ECW World Championship (WWE's ECW brand)", count="2",
                 sub="December 3, 2006, Extreme Elimination Chamber at December to Dismember "
                     "&middot; lost to Mr. McMahon at Backlash 2007 &middot; regained at One Night "
                     "Stand on June 3, 2007, stripped after the draft to Raw. This was WWE's "
                     "2006&ndash;2010 revival of the belt, not the original promotion's title. "
                     'See the <a href="/titles/ecw-world-championship/">ECW World Heavyweight '
                     "Championship</a> page for the full lineage. Count it as a world title and he "
                     "has eight; leave it out and he has six"),
            dict(ic="T", name="TNA World Heavyweight Championship", count="4",
                 sub="June 19, 2014, beat Eric Young &middot; January 7, 2015, beat Bobby Roode "
                     "&middot; June 12, 2016, knocked out Drew Galloway at Slammiversary &middot; "
                     "January 2017, beat Eddie Edwards in a 30-minute Iron Man match, lost to "
                     "Alberto El Patron at Slammiversary XV on July 2, 2017. The lineage continues "
                     'as the <a href="/titles/tna-world-championship/">TNA World Championship</a>'),
            dict(ic="US", name="WWE United States Championship", count="3",
                 sub="May 26, 2006, beat JBL &middot; August 30, 2020, beat Apollo Crews at "
                     "Payback &middot; July 2, 2022, beat Austin Theory at Money in the Bank, lost "
                     "to Seth Rollins after 100 days"),
            dict(ic="IC", name="WWE Intercontinental Championship", count="2",
                 sub="January 14, 2019, beat Dean Ambrose &middot; March 11, 2019, beat Finn Balor "
                     "&middot; both reigns ended by Balor, the second at WrestleMania 35"),
            dict(ic="X", name="TNA X Division Championship", count="1",
                 sub="July 21, 2016, beat Eddie Edwards inside Six Sides of Steel while also "
                     "holding the world title"),
            dict(ic="K", name="TNA King of the Mountain Championship", count="1",
                 sub="August 11, 2016, beat James Storm in a title-for-title match"),
            dict(ic="TT", name="AEW World Tag Team Championship", count="1",
                 sub="With Shelton Benjamin &middot; January 22, 2025, beat Private Party &middot; "
                     "<b>214 days</b>, lost to Brodido at Forbidden Door on August 24, 2025"),
            dict(ic="M", name="Shark Fights and XFN Heavyweight Championships (MMA)", count="2",
                 sub="Shark Fights 21, November 11, 2011 &middot; Xtreme Fight Night 15, November 8, "
                     "2013, a five-round decision over Tony Melton"),
            dict(ic="&#9733;", name="Andre the Giant Memorial Battle Royal", count="1",
                 sub="March 31, 2023, on the WrestleMania 39 edition of SmackDown. Also the 2006 "
                     "King of the Ring runner-up and the 2009 TNA Championship Series winner"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Three groups, two of them built by MVP.",
        cards=[
            dict(era="WWE &middot; 2020&ndash;2021",
                 name="The Hurt Business",
                 members="MVP, Bobby Lashley, Shelton Benjamin, Cedric Alexander",
                 desc="Formed on Raw on June 22, 2020, with MVP as the talker and Lashley as the "
                      "muscle. WWE.com called him the Chief Hurt Officer. The group carried him "
                      "to the US title in 2020 and the WWE Championship in 2021."),
            dict(era="WWE &middot; 2023&ndash;2024",
                 name="The Pride",
                 members="Bobby Lashley, The Street Profits",
                 desc="His last WWE alliance. Lashley turned babyface in January 2024, and the group won the "
                      "Philadelphia Street Fight against The Final Testament at WrestleMania XL, "
                      "with Bubba Ray Dudley as guest referee."),
            dict(era="AEW &middot; 2024&ndash;present",
                 name="The Hurt Syndicate",
                 members="Bobby Lashley, Shelton Benjamin, MVP; MJF in 2025",
                 desc="The Hurt Business rebuilt in AEW. Lashley and Benjamin won the AEW World "
                      "Tag Team Championship on January 22, 2025 and held it 214 days. MJF joined "
                      "on May 14, 2025 and was thrown out on August 6."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name the whole way. The presentation changed four times.",
        cards=[
            dict(mono="AM", era="1995&ndash;2003", name="The amateur",
                 desc="Three NAIA titles at Missouri Valley College, then the Army's World Class "
                      "Athlete Program. The Olympic plan ended with a 2003 knee injury."),
            dict(mono="DM", era="WWE &middot; 2005&ndash;2008", name="The Dominator",
                 desc="The power wrestler with the Dominator powerslam. He was a King of "
                      "the Ring finalist, US Champion, ECW Champion and Donald Trump's WrestleMania "
                      "23 proxy inside two years."),
            dict(mono="FT", era="MMA and TNA &middot; 2008&ndash;2018", name="The fighter",
                 desc="15-2 in MMA and a four-time TNA world champion. In 2016 he won the TNA "
                      "title by knockout in a Tap Out or Knockout match."),
            dict(mono="AL", era="WWE and AEW &middot; 2018&ndash;present", name="The All Mighty",
                 desc="The nickname came from Lio Rush. The Hurt Lock full nelson, the spear and "
                      "MVP's promos made him a WWE Champion at 44 and carried into AEW."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Wrestling room, Army, WWE, the cage, TNA, WWE again, and AEW.",
        rows=[
            dict(year="1996&ndash;98", title="Three NAIA national titles",
                 desc="Wins the 177-pound title three straight years for Missouri Valley College "
                      "and is named KWCA Collegiate Wrestler of the Year in 1998."),
            dict(year="1999&ndash;2002", title="U.S. Army",
                 desc="Serves as a sergeant in the World Class Athlete Program and medals at CISM "
                      "military events, including 2002 silver per WWE.com."),
            dict(year="2005", title="WWE debut",
                 desc="Starts in Ohio Valley Wrestling in January as Blaster Lashley and debuts on "
                      "SmackDown on September 23 against Simon Dean."),
            dict(year="2006", title="King of the Ring final, US and ECW titles",
                 desc="Loses the King of the Ring final to Booker T on May 21, beats JBL for the US "
                      "title on May 26, and wins the ECW World Championship on December 3."),
            dict(year="2007", title="WrestleMania 23",
                 desc="Beats Umaga in the Battle of the Billionaires on April 1, loses and regains "
                      "the ECW title against Mr. McMahon, and is stripped after the June draft."),
            dict(year="2008", title="Released, then into MMA",
                 desc="WWE releases him on February 4. His MMA debut is a 41-second TKO on "
                      "December 13."),
            dict(year="2009&ndash;10", title="TNA, first stint",
                 desc="Debuts in July 2009 and wins the TNA Championship Series on November 26 "
                      "before leaving to fight full time."),
            dict(year="2010", title="Strikeforce",
                 desc="Stops Wes Sims in January, then suffers his first loss when he cannot "
                      "answer the third round against Chad Griggs in August."),
            dict(year="2014", title="TNA world champion",
                 desc="Returns to TNA in March, wins the world title from Eric Young on June 19, "
                      "and goes 2-0 in Bellator in the fall."),
            dict(year="2016", title="Three TNA titles in one summer",
                 desc="Knocks out Drew Galloway for the world title at Slammiversary, adds the X "
                      "Division title in July and King of the Mountain in August, and closes his "
                      "MMA career 15-2 in October."),
            dict(year="2017", title="Fourth TNA world title",
                 desc="Wins an Iron Man match against Eddie Edwards and holds the title until "
                      "Slammiversary XV on July 2."),
            dict(year="2018", title="WWE return",
                 desc="Comes back on Raw on April 9 and beats Roman Reigns at Extreme Rules on "
                      "July 15."),
            dict(year="2019", title="Intercontinental Champion",
                 desc="Wins the title twice, beating Dean Ambrose and Finn Balor, and loses it to "
                      "Balor both times."),
            dict(year="2020", title="The Hurt Business",
                 desc="MVP builds the group around him in June. He wins the US title from Apollo "
                      "Crews at Payback on August 30."),
            dict(year="2021", title="WWE Champion",
                 desc="Beats The Miz on March 1, then Drew McIntyre at WrestleMania 37 and "
                      "Goldberg at SummerSlam. Big E's cash-in ends the reign on September 13."),
            dict(year="2022", title="Second WWE title and third US title",
                 desc="Beats Brock Lesnar at the Royal Rumble, loses the belt in the Chamber, then "
                      "beats Austin Theory for the US title on July 2."),
            dict(year="2023", title="Battle royal win",
                 desc="Beats Lesnar by disqualification in February and wins the Andre the Giant "
                      "Memorial Battle Royal on March 31."),
            dict(year="2024", title="WrestleMania XL, then AEW",
                 desc="Wins the WrestleMania XL street fight, leaves WWE when his deal expires on "
                      "August 16, and debuts in AEW on October 30."),
            dict(year="2025", title="AEW tag champion",
                 desc="Holds the AEW World Tag Team Championship with Shelton Benjamin from "
                      "January 22 to August 24, then is injured after Full Gear in November."),
            dict(year="2026", title="Back on Collision",
                 desc="Returns in April, wins the Stadium Stampede at Double or Nothing on May 24, "
                      "and is active on AEW TV as of November."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents his record keeps returning to.",
        cards=[
            dict(name="Brock Lesnar",
                 desc="Five matches in 14 months. Lesnar won the Day 1 2022 five-way, Lashley took "
                      "the WWE title from him at the 2022 Royal Rumble, Lesnar won the Chamber "
                      "that February and Crown Jewel that November, and Lashley won by "
                      "disqualification at Elimination Chamber 2023. Lashley also eliminated him "
                      "from the 2023 Rumble."),
            dict(name="Drew McIntyre",
                 desc="McIntyre beat him at Backlash 2020. Lashley answered as champion with wins "
                      "at WrestleMania 37, WrestleMania Backlash and the Last Chance Hell in a Cell "
                      "in 2021."),
            dict(name="Goldberg",
                 desc="Lashley retained the WWE Championship at SummerSlam 2021 when the referee "
                      "stopped the match. Goldberg won the No Holds Barred rematch at Crown Jewel "
                      "two months later."),
            dict(name="Mr. McMahon",
                 desc="The 2007 feud. Lashley beat Umaga for Donald Trump at WrestleMania 23, "
                      "McMahon took his ECW title in a handicap match, and Lashley pinned McMahon "
                      "to win it back at One Night Stand."),
            dict(name="Finn Balor",
                 desc="They traded the Intercontinental title in early 2019. Balor ended both "
                      "Lashley reigns, the second at WrestleMania 35."),
            dict(name="Booker T",
                 desc="Booker beat him in the 2006 King of the Ring final with help from Finlay. "
                      "Lashley speared him through the throne afterward."),
            dict(name="Swerve Strickland",
                 desc="His AEW arrival. Lashley attacked Strickland on October 30, 2024 and beat "
                      "him at Full Gear three weeks later."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Action films, game shows and two decades of video games.",
        rows=[
            dict(when="2007", title="Deal or No Deal", kind="TV",
                 desc="A game-show appearance during his first WWE run."),
            dict(when="2009&ndash;11", title="Action films", kind="Film",
                 desc="The Way of War (2009), Beatdown (2010) and Blood Out (2011)."),
            dict(when="2016", title="Rush Hour", kind="TV",
                 desc="A television guest appearance."),
            dict(when="2022", title="Green Ghost and the Masters of the Stone", kind="Film",
                 desc="Feature film role. Walk-ins Welcome is also on his credits."),
            dict(when="2024", title="Celebrity Family Feud", kind="TV",
                 desc="A game-show appearance."),
            dict(when="2006&ndash;", title="WWE games", kind="Game",
                 desc="Playable from WWE SmackDown vs. Raw 2007 onward, including the WWE 2K series."),
        ],
    ),

    # ---------------------------------------------------------------- 10 mma
    slot10=dict(
        id="mma",
        h2="MMA Record",
        lead=("Seventeen professional fights, 2008&ndash;2016, per Sherdog: 15 wins (6 KO/TKO, 6 "
              "submissions, 3 decisions) and 2 losses. None were in the UFC. He fought in "
              "Strikeforce, Bellator and regional promotions, and confirmed his retirement from "
              "MMA in February 2022."),
        stats=[
            ("15&ndash;2", "Pro record"),
            ("12", "Finishes"),
            ("5&ndash;0", "In Bellator"),
            ("2", "Regional titles"),
        ],
        cards=[
            dict(era="Per Sherdog", name="American Top Team Altitude",
                 members="Team affiliation per Sherdog",
                 desc="Sherdog lists him with ATT Altitude and the nickname The Dominator."),
        ],
        rows=[
            dict(result="W", date="2008-12-13", event="MFA: There Will Be Blood", opponent="Joshua Franklin",
                 method="TKO (doctor stoppage), R1 0:41", notes="Debut"),
            dict(result="W", date="2009-03-21", event="SRP: March Badness", opponent="Jason Guida",
                 method="Decision (unanimous), R3", notes=""),
            dict(result="W", date="2009-05-15", event="MFC 21: Hard Knocks", opponent="Mike Cook",
                 method="Technical submission (guillotine), R1 0:24", notes=""),
            dict(result="W", date="2009-06-27", event="FFI: Ultimate Chaos", opponent="Bob Sapp",
                 method="TKO (submission to punches), R1 3:17", notes=""),
            dict(result="W", date="2010-01-30", event="Strikeforce: Miami", opponent="Wes Sims",
                 method="TKO (punches), R1 2:06", notes="Strikeforce debut"),
            dict(result="L", date="2010-08-21", event="Strikeforce: Houston", opponent="Chad Griggs",
                 method="TKO (retirement), R2 5:00", notes="First loss"),
            dict(result="W", date="2011-03-25", event="Titan FC 17", opponent="John Ott",
                 method="Decision (unanimous), R3", notes=""),
            dict(result="W", date="2011-11-11", event="Shark Fights 21", opponent="Karl Knothe",
                 method="Submission (keylock), R1 3:44", notes="Shark Fights heavyweight title"),
            dict(result="L", date="2012-05-06", event="SFL 3", opponent="James Thompson",
                 method="Decision (unanimous), R3", notes=""),
            dict(result="W", date="2013-06-07", event="Titan FC 25", opponent="Kevin Asplund",
                 method="Submission (keylock), R2 1:23", notes=""),
            dict(result="W", date="2013-06-29", event="GWC: The British Invasion", opponent="Matt Larson",
                 method="Submission (rear-naked choke), R1 1:38", notes=""),
            dict(result="W", date="2013-11-08", event="Xtreme Fight Night 15", opponent="Tony Melton",
                 method="Decision (unanimous), 5 rounds", notes="XFN heavyweight title"),
            dict(result="W", date="2014-09-05", event="Bellator 123", opponent="Josh Burns",
                 method="Submission (rear-naked choke), R2 3:54", notes="Bellator debut"),
            dict(result="W", date="2014-10-24", event="Bellator 130", opponent="Karl Etherington",
                 method="TKO (submission to punches), R1 1:31", notes=""),
            dict(result="W", date="2015-06-19", event="Bellator 138", opponent="Dan Charles",
                 method="TKO (punches), R2 4:14", notes=""),
            dict(result="W", date="2015-11-06", event="Bellator 145", opponent="James Thompson",
                 method="TKO (punches), R1 0:54", notes="Avenged the 2012 loss"),
            dict(result="W", date="2016-10-21", event="Bellator 162", opponent="Josh Appelt",
                 method="Submission (rear-naked choke), R2 1:30", notes="Last fight"),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Bobby_Lashley"),
        dict(k="WWE.com", v="Alumni profile", href="https://www.wwe.com/superstars/bobby-lashley"),
        dict(k="Sherdog", v="MMA record, 15-2", href="https://www.sherdog.com/fighter/Bobby-Lashley-39806"),
        dict(k="WWE.com", v="WrestleMania 23, Lashley vs. Umaga",
             href="https://wwe.com/shows/wrestlemania/23/matches/39161842"),
        dict(k="WWE.com", v="Raw, March 1, 2021: WWE Championship win",
             href="https://www.wwe.com/shows/raw/article/results-bobby-lashley-the-miz-wwe-title"),
        dict(k="WWE.com", v="Royal Rumble 2022: Lashley def. Lesnar",
             href="https://www.wwe.com/index%2Ephp/shows/royalrumble/2022/brock-lesnar-vs-bobby-lashley-results"),
        dict(k="PWTorch", v="Collision results, October 31, 2026",
             href="https://www.pwtorch.com/site/2026/10/31/aew-collision-results-10-31-the-cut-vs-the-conglomeration-triangle-of-madness-defend-stardom-titles-hurt-syndicate-takeshita-speedball-and-dragunov-in-action/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/bobby-lashley.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Bobby Lashley still wrestling in 2026?",
            a="Yes. As of November 9, 2026 he is an active AEW wrestler with The Hurt Syndicate. "
              "An undisclosed injury kept him out from late November 2025 until spring 2026. He "
              "won the Stadium Stampede at Double or Nothing on May 24, 2026, and his most recent "
              "documented match was a tag win with Shelton Benjamin over Aaron Solo and Nick "
              "Comoroto, taped October 28 and aired on Collision on <b>October 31, 2026</b>.",
            q_ld="Is Bobby Lashley still wrestling in 2026?",
            a_ld="Yes. As of November 9, 2026, Bobby Lashley is an active AEW wrestler in The Hurt "
                 "Syndicate with Shelton Benjamin and MVP. After an injury absence from late "
                 "November 2025, he returned in spring 2026, won the Stadium Stampede at Double or "
                 "Nothing on May 24, 2026, and teamed with Benjamin to beat Aaron Solo and Nick "
                 "Comoroto on the October 31, 2026 episode of AEW Collision."),
        dict(
            q="What was Bobby Lashley's MMA record?",
            a="<b>15&ndash;2</b> in professional MMA, per Sherdog, from 2008 to 2016: six wins by "
              "knockout or TKO, six by submission and three by decision. His losses were to Chad "
              "Griggs in Strikeforce in 2010 and James Thompson in 2012. He went 5&ndash;0 in "
              "Bellator, including a first-round stoppage of Thompson in the rematch. He never "
              "fought in the UFC.",
            q_ld="What was Bobby Lashley's MMA record?",
            a_ld="Bobby Lashley finished his professional MMA career 15-2, according to Sherdog, "
                 "with six KO or TKO wins, six submission wins and three decision wins between "
                 "2008 and 2016. He lost to Chad Griggs in Strikeforce in 2010 and to James "
                 "Thompson in 2012, went 5-0 in Bellator, and never fought in the UFC."),
        dict(
            q="How many times was Bobby Lashley WWE Champion?",
            a="Twice. He beat The Miz in a lumberjack match on Raw on March 1, 2021 and held the "
              "title <b>196 days</b> until Big E cashed in Money in the Bank on September 13, 2021. "
              "He won it again from Brock Lesnar at the Royal Rumble on January 29, 2022 and lost "
              "it in the Elimination Chamber match on February 19, 2022.",
            q_ld="How many times was Bobby Lashley WWE Champion?",
            a_ld="Bobby Lashley was WWE Champion twice. He won the title from The Miz on Raw on "
                 "March 1, 2021 and held it 196 days until Big E's Money in the Bank cash-in on "
                 "September 13, 2021. He won it again from Brock Lesnar at the Royal Rumble on "
                 "January 29, 2022 and lost it in the Elimination Chamber match on February 19, "
                 "2022, which Lesnar won."),
        dict(
            q="Was Bobby Lashley's ECW title the original ECW championship?",
            a="No. He won the ECW World Championship twice in 2006 and 2007 on <b>WWE's ECW "
              "brand</b>, WWE's 2006&ndash;2010 revival of the name. The original Extreme "
              "Championship Wrestling promotion had closed in 2001, and Lashley never worked "
              "there. He won the belt in the Extreme Elimination Chamber on December 3, 2006, "
              "lost it to Mr. McMahon, won it back at One Night Stand, and was stripped after the "
              "June 2007 draft sent him to Raw.",
            q_ld="Was Bobby Lashley's ECW title the original ECW championship?",
            a_ld="No. Bobby Lashley won the ECW World Championship twice in 2006 and 2007 on "
                 "WWE's ECW brand, which WWE ran from 2006 to 2010. The original Extreme "
                 "Championship Wrestling promotion closed in 2001 and Lashley never worked for it."),
        dict(
            q="How many world titles has Bobby Lashley won?",
            a="It depends on one counting rule. He has two WWE Championships, two ECW World "
              "Championships on WWE's ECW brand and four TNA World Heavyweight Championships. "
              "Count the ECW title as a world title, as WWE's billing did, and the total is "
              "<b>eight</b>. Leave it out and the total is six.",
            q_ld="How many world titles has Bobby Lashley won?",
            a_ld="Bobby Lashley has won two WWE Championships, two ECW World Championships on "
                 "WWE's ECW brand and four TNA World Heavyweight Championships. That is eight "
                 "world titles if the ECW title is counted as a world championship, or six if it "
                 "is not."),
        dict(
            q="Who did Bobby Lashley face at WrestleMania 23?",
            a="Umaga, in the Battle of the Billionaires on April 1, 2007. Lashley represented "
              "Donald Trump and Umaga represented Mr. McMahon in a Hair vs. Hair match with Stone "
              "Cold Steve Austin as guest referee. Lashley won, and McMahon's head was shaved.",
            q_ld="Who did Bobby Lashley face at WrestleMania 23?",
            a_ld="Bobby Lashley beat Umaga at WrestleMania 23 on April 1, 2007 in the Battle of the "
                 "Billionaires, a Hair vs. Hair match in which Lashley represented Donald Trump "
                 "and Umaga represented Mr. McMahon. Stone Cold Steve Austin was the guest "
                 "referee, and McMahon's head was shaved after the match."),
        dict(
            q="Did Bobby Lashley win King of the Ring?",
            a="No. He reached the 2006 final by beating Mark Henry and Finlay, then lost to "
              "Booker T at Judgment Day on May 21, 2006 after Finlay hit him with a shillelagh. "
              "Lashley speared him through the throne after the match.",
            q_ld="Did Bobby Lashley win King of the Ring?",
            a_ld="No. Bobby Lashley reached the 2006 King of the Ring final but lost to Booker T at "
                 "Judgment Day on May 21, 2006, after Finlay interfered with a shillelagh."),
        dict(
            q="What titles did Bobby Lashley win in TNA?",
            a="The TNA World Heavyweight Championship four times between 2014 and 2017, the X "
              "Division Championship once (July 21, 2016, from Eddie Edwards inside Six Sides of "
              "Steel) and the King of the Mountain Championship once (August 11, 2016, from James "
              "Storm). He also won the 2009 TNA Championship Series.",
            q_ld="What titles did Bobby Lashley win in TNA?",
            a_ld="In TNA, Bobby Lashley won the TNA World Heavyweight Championship four times "
                 "between 2014 and 2017, the X Division Championship once in July 2016 and the King "
                 "of the Mountain Championship once in August 2016. He also won the 2009 TNA "
                 "Championship Series tournament."),
        dict(
            q="What was The Hurt Business?",
            a="MVP's WWE stable, formed on Raw on June 22, 2020 with Lashley and Shelton Benjamin "
              "and later Cedric Alexander. It took Lashley to the US title in 2020 and the WWE "
              "Championship in 2021. Lashley, Benjamin and MVP reunited in AEW in 2024 as The Hurt "
              "Syndicate.",
            q_ld="What was The Hurt Business?",
            a_ld="The Hurt Business was a WWE stable led by MVP, formed on Raw on June 22, 2020 "
                 "with Bobby Lashley and Shelton Benjamin and later Cedric Alexander. Lashley won "
                 "the United States and WWE Championships with the group. Lashley, Benjamin and "
                 "MVP reunited in AEW in 2024 as The Hurt Syndicate."),
        dict(
            q="When did Bobby Lashley join AEW?",
            a="He signed in September 2024 after his WWE contract expired on August 16, and "
              "debuted on October 30, 2024 at Fright Night Dynamite by attacking Swerve "
              "Strickland. His first AEW match was November 20, 2024. So the move was 2024, not "
              "2025; 2025 was his first full AEW year, when he held the tag titles.",
            q_ld="When did Bobby Lashley join AEW?",
            a_ld="Bobby Lashley signed with AEW in September 2024 after his WWE contract expired on "
                 "August 16, 2024. He debuted at Fright Night Dynamite on October 30, 2024 by "
                 "attacking Swerve Strickland and wrestled his first AEW match on November 20, 2024."),
        dict(
            q="Did Bobby Lashley really serve in the Army?",
            a="Yes. He served from 1999 to 2002 as a sergeant in the U.S. Army's World Class "
              "Athlete Program and won medals at CISM military events. Some profiles call him a "
              "drill sergeant. His father was the drill sergeant.",
            q_ld="Did Bobby Lashley serve in the U.S. Army?",
            a_ld="Yes. Bobby Lashley served in the U.S. Army from 1999 to 2002 as a sergeant in the "
                 "World Class Athlete Program, winning medals at CISM military competitions. His "
                 "father was a U.S. Army drill sergeant."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Franklin Roberto Lashley"),
        dict(label="Born", value="July 16, 1976", sub="Junction City, Kansas &middot; age 50"),
        dict(label="Billed from", value="Colorado Springs, Colorado"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="191 cm &middot; WWE.com billing"),
        dict(label="Weight", value="273 lb", sub="124 kg &middot; WWE.com billing"),
        dict(label="College", value="Missouri Valley College",
             sub="NAIA champion 1996, 1997, 1998 &middot; BA 1999"),
        dict(label="Military", value="U.S. Army, 1999&ndash;2002",
             sub="Sergeant, World Class Athlete Program"),
        dict(label="Debut", value="September 23, 2005", sub="SmackDown, beat Simon Dean"),
        dict(label="MMA", value="15&ndash;2", sub="Sherdog &middot; 2008&ndash;2016 &middot; never in the UFC"),
        dict(label="Last match", value="October 28, 2026",
             sub="W with Shelton Benjamin, AEW Collision, aired October 31"),
        dict(label="Finishers", value="Hurt Lock &middot; Spear",
             sub="earlier: the Dominator, a front powerslam or inverted powerbomb"),
        dict(label="World titles", value="8",
             sub="2 WWE + 2 ECW (WWE brand) + 4 TNA &middot; 6 without ECW"),
        dict(label="Also known as", value="The All Mighty &middot; The Dominator"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1976-07-16",
    bornplace="Junction City, Kansas, USA",
    nationality="United States",
    alumni="Missouri Valley College",
    height_cm=191,
    weight_kg=124,
    ld=dict(
        alternateName=["Franklin Roberto Lashley", "The All Mighty", "The Dominator", "Blaster Lashley"],
        award=["WWE Championship (2 reigns, 2021-2022)",
               "ECW World Championship on WWE's ECW brand (2 reigns, 2006-2007)",
               "TNA World Heavyweight Championship (4 reigns, 2014-2017)",
               "WWE United States Championship (3 reigns)",
               "WWE Intercontinental Championship (2 reigns, 2019)",
               "TNA X Division Championship (1 reign, 2016)",
               "TNA King of the Mountain Championship (1 reign, 2016)",
               "AEW World Tag Team Championship (1 reign, with Shelton Benjamin, 2025)",
               "Andre the Giant Memorial Battle Royal (2023)",
               "NAIA national wrestling champion (1996, 1997, 1998)"],
        knowsAbout=["Professional wrestling", "Amateur wrestling", "Mixed martial arts",
                    "WWE", "TNA Wrestling", "All Elite Wrestling"],
        description="Bobby Lashley is an American professional wrestler and former mixed martial "
                    "artist. A three-time NAIA national wrestling champion and U.S. Army veteran, "
                    "he is a two-time WWE Champion, a two-time ECW World Champion on WWE's ECW "
                    "brand, a four-time TNA World Heavyweight Champion and a former AEW World Tag "
                    "Team Champion, and he went 15-2 in professional MMA. As of November 2026 he "
                    "wrestles for AEW as part of The Hurt Syndicate.",
        sameAs=["https://en.wikipedia.org/wiki/Bobby_Lashley",
                "https://www.wwe.com/superstars/bobby-lashley",
                "https://www.sherdog.com/fighter/Bobby-Lashley-39806"],
    ),
)
