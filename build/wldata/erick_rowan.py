# -*- coding: utf-8 -*-
"""Erick Rowan - dossier data.

Compiled November 30, 2026, FROM data/erick-rowan.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: WWE released him with the rest of the Wyatt
Sicks on April 24, 2026. As Erick Redbeard he debuted in TNA at Bound for Glory
on October 11, 2026, helping Syx beat The Hardys, and a November 27, 2026
report calls him part of Syx. He is booked with Braun Strowman for GLCW on
December 5, 2026.

Deliberate omissions:
  * No Signature section: no star rating was confirmed in an opened source.
  * No walk-out band: entrance theme credit not verified.
  * No finisher line: not named in an opened source.
  * No social links: handles not verified.
  * No career win-loss total. record.total is the honest row count.
  * Undated matches (TLC 2014 stairs loss to Big Show, Extreme Rules and
    SummerSlam 2018 defenses, the final WWE match with Drew McIntyre) are in
    prose, not the table. The BRCW six-man challenge of November 6, 2026 and
    the January 2022 WrestleFest booking have no verified result.
  * WWE TV rows whose show is not named in the source say "WWE TV".
  * Luke Harper's page is /wrestlers/brodie-lee/ (written in parallel). The
    generator links the "Brodie Lee" mention; the rivalry card links by slug.
    "Luke Harper" itself needs a link alias (Mike).
"""

ROWS = [
    # ---- NXT
    dict(result="W", date="2013-05-08", promo="NXT", type="tag", landmark=True,
         event="NXT (taped May 2)", opponent="Adrian Neville & Bo Dallas",
         stip="With Luke Harper, his first championship", title="NXT Tag Team Championship"),
    dict(result="L", date="2013-07-17", promo="NXT", type="tag",
         event="NXT (taped June 20)", opponent="Adrian Neville & Corey Graves",
         stip="With Harper, titles lost", title="NXT Tag Team Championship"),
    # ---- WWE, the Wyatt Family
    dict(result="W", date="2013-07-26", promo="WWE", type="tag",
         event="SmackDown", opponent="Tons of Funk",
         stip="With Harper, main roster in-ring debut", title=""),
    dict(result="L", date="2013-11-24", promo="WWE", type="tag",
         event="Survivor Series", opponent="Daniel Bryan & CM Punk",
         stip="With Harper", title=""),
    dict(result="W", date="2013-12-15", promo="WWE", type="tag",
         event="TLC", opponent="Daniel Bryan",
         stip="3-on-1 handicap, the Wyatt Family", title=""),
    dict(result="W", date="2014-02-23", promo="WWE", type="tag", landmark=True,
         event="Elimination Chamber", opponent="The Shield",
         stip="Six-man, with Bray Wyatt and Harper", title=""),
    dict(result="W", date="2014-03-03", promo="WWE", type="tag",
         event="Raw", opponent="The Shield",
         stip="Six-man rematch", title=""),
    dict(result="W", date="2014-06-02", promo="WWE", type="tag",
         event="Raw", opponent="The Usos",
         stip="With Harper", title=""),
    dict(result="L", date="2014-06-29", promo="WWE", type="tag",
         event="Money in the Bank", opponent="The Usos",
         stip="With Harper, title match", title="Raw Tag Team Championship"),
    dict(result="L", date="2014-07-20", promo="WWE", type="tag",
         event="Battleground", opponent="The Usos",
         stip="With Harper, title match", title="Raw Tag Team Championship"),
    # ---- WWE, Team Cena and the reunion
    dict(result="W", date="2014-11-23", promo="WWE", type="tag", landmark=True,
         event="Survivor Series", opponent="Team Authority",
         stip="Team Cena, elimination; Harper eliminated him; Slammy Match of the Year", title=""),
    dict(result="L", date="2015-01-05", promo="WWE",
         event="Raw", opponent="Luke Harper",
         stip="Singles", title=""),
    dict(result="W", date="2015-05-11", promo="WWE",
         event="Raw", opponent="Fandango",
         stip="30 seconds, then reunites with Harper", title=""),
    dict(result="W", date="2015-12-13", promo="WWE", type="tag",
         event="TLC", opponent="Team ECW",
         stip="Eight-man elimination tables match; the only Wyatt eliminated", title=""),
    dict(result="L", date="2016-01-24", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2016 Rumble field",
         stip="Eliminated by Brock Lesnar", title=""),
    dict(result="L", date="2016-02-21", promo="WWE", type="tag",
         event="Fastlane", opponent="Ryback, Big Show & Kane",
         stip="Six-man, with Braun Strowman and Harper", title=""),
    dict(result="L", date="2016-04-03", promo="WWE", landmark=True,
         event="WrestleMania 32", opponent="The Rock",
         stip="Six seconds, the quickest WrestleMania match", title=""),
    dict(result="W", date="2016-07-24", promo="WWE", type="tag",
         event="Battleground", opponent="The New Day",
         stip="Six-man, the Wyatt Family", title=""),
    dict(result="L", date="2017-04-25", promo="WWE",
         event="SmackDown Live", opponent="Randy Orton",
         stip="No disqualification", title=""),
    dict(result="W", date="2017-05-09", promo="WWE",
         event="SmackDown Live", opponent="Luke Harper",
         stip="Commentary confirms the Wyatt Family is done", title=""),
    dict(result="L", date="2017-05-21", promo="WWE",
         event="Backlash", opponent="Luke Harper",
         stip="Singles", title=""),
    # ---- WWE, the Bludgeon Brothers
    dict(result="W", date="2017-11-21", promo="WWE", type="tag",
         event="WWE TV", opponent="The Hype Bros",
         stip="Bludgeon Brothers debut, with Harper", title=""),
    dict(result="W", date="2017-12-17", promo="WWE", type="tag",
         event="Clash of Champions", opponent="Breezango",
         stip="With Harper", title=""),
    dict(result="W", date="2018-04-08", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 34", opponent="The Usos & The New Day",
         stip="Triple threat, Harper pins Kofi Kingston", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2018-04-27", promo="WWE", type="tag",
         event="Greatest Royal Rumble", opponent="The Usos",
         stip="Title defense, Jeddah", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2018-06-17", promo="WWE", type="tag",
         event="Money in the Bank", opponent="Luke Gallows & Karl Anderson",
         stip="Title defense", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2018-08-21", promo="WWE", type="tag", landmark=True,
         event="SmackDown Live", opponent="The New Day",
         stip="No DQ, titles lost after 135 days", title="SmackDown Tag Team Championship"),
    # ---- WWE, 2019-2020
    dict(result="W", date="2019-05-07", promo="WWE", type="tag", landmark=True,
         event="WWE TV", opponent="The Usos",
         stip="With Daniel Bryan, for the vacant titles", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2019-07-14", promo="WWE", type="tag",
         event="Extreme Rules", opponent="The New Day",
         stip="With Bryan, triple threat won by The New Day, titles lost after 68 days", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2019-09-15", promo="WWE", landmark=True,
         event="Clash of Champions", opponent="Roman Reigns",
         stip="No DQ, after Harper interfered", title=""),
    dict(result="L", date="2019-10-06", promo="WWE", type="tag",
         event="Hell in a Cell", opponent="Roman Reigns & Daniel Bryan",
         stip="Tornado tag, with Harper", title=""),
    dict(result="L", date="2020-01-26", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2020 Rumble field",
         stip="Entered No. 3, eliminated by Brock Lesnar", title=""),
    # ---- independents & AEW, as Erick Redbeard
    dict(result="L", date="2020-10-31", promo="IND",
         event="UWN title tournament", opponent="Fred Rosser",
         stip="First round, disqualification", title=""),
    dict(result="L", date="2022-03-06", promo="AEW", type="tag",
         event="AEW Revolution Buy-In", opponent="House of Black",
         stip="Six-man, with Death Triangle; pinned by Malakai Black", title=""),
    # ---- WWE, the Wyatt Sicks
    dict(result="W", date="2024-08-05", promo="WWE", type="tag", landmark=True,
         event="WWE TV", opponent="American Made",
         stip="With Dexter Lumis and Joe Gacy, in-ring return", title=""),
    dict(result="W", date="2024-09-09", promo="WWE", type="tag",
         event="WWE TV", opponent="American Made",
         stip="Street Fight, the Wyatt Sicks", title=""),
    dict(result="L", date="2024-12-09", promo="WWE", type="tag",
         event="WWE TV", opponent="The Miz & The Final Testament",
         stip="Eight-man, the stable's first loss", title=""),
]

DATA = dict(
    slug="erick-rowan",
    name="Erick Rowan",
    realname="Joseph Ruud",
    epithet="The Second Son",
    hook="Record, Titles & the Family",
    art="erick-rowan",

    meta_desc=("Erick Rowan, the Wyatt Family's second son: NXT Tag Team Champion with Luke Harper, "
               "SmackDown Tag Team Champion as a Bludgeon Brother and with Daniel Bryan, Erick Redbeard "
               "in AEW, the Wyatt Sicks, and his 2026 TNA debut. Sourced record and status."),
    og_desc=("The Wyatt Family's second son: NXT tag gold with Harper, the six seconds against The Rock, "
             "the Bludgeon Brothers, the 2019 Reigns feud, Erick Redbeard and the Wyatt Sicks, all sourced."),
    tw_desc="Erick Rowan: a founding Wyatt, three tag title reigns, and the last original member of the family still wrestling.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2003",
    height_imp="6&#8242;8&#8243;",
    weight_lb="315",
    vitals_tagline="The Second Son",
    support_note="Watch &middot; Shop",
    sp_items=[
        dict(ic="TNA", title="TNA Wrestling", sub="Syx, Bound for Glory 2026", tag="Watch",
             href="https://www.fightful.com/?p=333346"),
        dict(ic="WWE", title="WWE Shop", sub="Superstar merch", tag="Shop",
             href="https://shop.wwe.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="3&times; tag team champion &middot; founding member of the Wyatt Family &middot; the Bludgeon Brothers",
    hero_tag="Minneapolis, Minnesota &middot; <em>Midwest &middot; NOAH dojo &middot; FCW &middot; NXT &middot; "
             "WWE &middot; AEW &middot; TNA &middot; 2003&ndash;present</em>",
    now_label="NOW",
    now_bold="Erick Redbeard, with Syx in TNA",
    now_tail=(" &middot; released by WWE with the Wyatt Sicks on April 24, 2026; debuted at TNA Bound for "
              "Glory on October 11, 2026; booked with Braun Strowman against The Good Brothers in Milwaukee "
              "on December 5, 2026"),
    hstats=[
        dict(value="2",   x=True,  label="SmackDown Tag Titles"),
        dict(value="1",   x=True,  label="NXT Tag Title"),
        dict(value="135", x=False, label="Day Bludgeon Brothers Reign"),
        dict(value="2013", x=False, label="Observer Best Gimmick"),
    ],
    ghost_link="From Thoruf Marius to the Wyatt Family's last original still wrestling",
    vlabel="Est. 2003 &middot; Minneapolis, Minnesota",
    mono="ER",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Erick Rowan</b> was the second son. In December 2012 he walked out behind Bray Wyatt in "
        "NXT with Luke Harper, and the three of them became the Wyatt Family. He and Harper won the NXT "
        "Tag Team Championship from Adrian Neville and Bo Dallas in May 2013, his first title anywhere. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">tag team championship reigns: NXT and SmackDown with Luke Harper, SmackDown with Daniel Bryan</span></span>'
        "On July 8, 2013 the family arrived on Raw by attacking Kane. They beat The Shield in a six-man "
        "match at Elimination Chamber on February 23, 2014, and the Wrestling Observer named the "
        "Wyatt Family the Best Gimmick of 2013.",

        "Before WWE he was Thoruf Marius. Joseph Ruud was born in Minneapolis on November 28, 1981, "
        "trained under Eddie Sharkey, and debuted on September 3, 2003. He wrestled across the Midwest "
        "and lived and trained at Pro Wrestling NOAH's dojo in Japan before WWE signed him in February "
        "2011. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">6s</span>'
        '<span class="pull-cap">his WrestleMania 32 match with The Rock, the quickest in WrestleMania history</span></span>'
        "In WWE he was turned loose by Wyatt in 2014, joined Team Cena at Survivor Series, and went "
        "back to Harper in May 2015. At WrestleMania 32 on April 3, 2016 he lost to The Rock in six "
        "seconds.",

        "In October 2017 he and Harper came back as the Bludgeon Brothers, and his ring name was "
        "shortened to Rowan. They won the SmackDown Tag Team Championship in a triple threat at WrestleMania 34 "
        "on April 8, 2018 and held it for 135 days, until The New Day beat them in a no-DQ match on "
        "August 21, 2018. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">135</span>'
        '<span class="pull-cap">days as SmackDown Tag Team Champions with Harper, April 8 to August 21, 2018</span></span>'
        "In 2019 he won the same title with Daniel Bryan, then was revealed as the man who had "
        "attacked Roman Reigns. He beat Reigns in a no-DQ match at Clash of Champions after Harper "
        "came back to help him. WWE released him on April 15, 2020.",

        "He spent the next four years as Erick Redbeard. On AEW's Brodie Lee Celebration of Life on "
        "December 30, 2020, four days after Harper died, he protected the Dark Order from Wardlow in a "
        "six-man match and held a sign: "
        "&ldquo;Goodbye for now, my brother. See you down the road.&rdquo; WWE brought him back in June "
        "2024 inside the Wyatt Sicks, in a mask resembling Ramblin' Rabbit from Bray Wyatt's Firefly "
        "Fun House. Wyatt had died on August 24, 2023. The whole group was released on April 24, 2026. On October 11, "
        "2026 he debuted in TNA at Bound for Glory, helping his former stablemates in Syx beat The "
        "Hardys. A November 27 report described him as part of Syx, and he is booked to team with "
        "Braun Strowman at a GLCW show in Milwaukee on December 5, 2026.",

        "Outside the ring he has acted in the film Ghosts of the Ozarks (2021), in Mayor of Kingstown "
        "and in I Think You Should Leave, appeared in two Amon Amarth music videos, and competed on "
        "the Norwegian reality show Alt for Norge in 2010. A November 2026 promotion called him the "
        "last active original member of the Wyatt Family.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NXT", "WWE", "IND", "AEW"],
        promo_labels={"NXT": "NXT", "WWE": "WWE", "IND": "Independents", "AEW": "AEW"},
        stats=[
            ("1&times;", "NXT Tag title"),
            ("2&times;", "SmackDown Tag titles"),
            ("135",      "Day Bludgeon reign"),
            ("68",       "Day reign with Bryan"),
            ("2014",     "Slammy, Match of the Year"),
            ("2026",     "TNA debut"),
        ],
        lead=("Thirty-seven documented bouts from 2013 to 2024, a highlight subset and not a career count. "
              "No career win&ndash;loss total is published because none was verified. His TNA debut on "
              "October 11, 2026 was an interference, not a match, so it is not in the table. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "NXT Tag Team"),
            ("2&times;", "SmackDown Tag Team"),
            ("5",        "Independent titles"),
            ("2",        "Slammy Awards"),
        ],
        lead="Every WWE title he won, he won as half of a team. Two of the three were with Luke Harper.",
        rows=[
            dict(ic="NX", name="NXT Tag Team Championship", count="1",
                 sub="With Luke Harper &middot; won from Adrian Neville and Bo Dallas, aired May 8, 2013 "
                     "&middot; lost to Neville and Corey Graves, aired July 17, 2013"),
            dict(ic="SD", name="WWE SmackDown Tag Team Championship", count="2",
                 sub="With Harper as the Bludgeon Brothers, April 8, 2018, WrestleMania 34, lost August 21, "
                     "2018 to The New Day, <b>135 days</b> &middot; with Daniel Bryan, May 7, 2019, over The "
                     "Usos, lost at Extreme Rules on July 14, 2019, 68 days"),
            dict(ic="IN", name="Independent championships", count="5",
                 sub="WSW Tag Team (with Matt Basso), FLWA Heavyweight, IWR World Heavyweight, UCW "
                     "Heavyweight, and the Doublewide Bar Championship"),
            dict(ic="SL", name="Slammy Awards", count="2",
                 sub="Match of the Year 2014, Team Cena vs Team Authority &middot; WTF Moment of the Year "
                     "2025, the Wyatt Sicks' debut"),
            dict(ic="WO", name="Wrestling Observer Best Gimmick", count="1",
                 sub="2013, the Wyatt Family, shared with Bray Wyatt and Luke Harper"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('A founding member, and the last original still wrestling. The stable has its own page: '
              '<a class="opp-link" href="/factions/the-wyatt-family/">The Wyatt Family</a>, led by '
              '<a class="opp-link" href="/wrestlers/bray-wyatt/">Bray Wyatt</a>.'),
        cards=[
            dict(era="NXT &middot; WWE &middot; 2012&ndash;2017",
                 name="The Wyatt Family",
                 members="Bray Wyatt, Luke Harper, Erick Rowan; later Braun Strowman, Randy Orton; briefly Daniel Bryan",
                 desc="Founded in NXT with Harper. NXT Tag titles in 2013 and the Observer's Best Gimmick of "
                      "2013. Disbanded in spring 2017."),
            dict(era="WWE &middot; 2017&ndash;2019",
                 name="The Bludgeon Brothers",
                 members="Rowan, Harper",
                 desc="Debuted with a win over The Hype Bros on November 21, 2017. SmackDown Tag Team "
                      "Champions for 135 days in 2018."),
            dict(era="WWE &middot; 2019",
                 name="With Daniel Bryan",
                 members="Daniel Bryan, Rowan",
                 desc="Won the vacant SmackDown Tag titles on May 7, 2019 and lost them at Extreme Rules. "
                      "Rowan then turned on Bryan."),
            dict(era="AEW &middot; 2022",
                 name="With Death Triangle",
                 members="Pac, Penta Oscuro, Erick Redbeard",
                 desc="Aligned with them on Rampage on March 4, 2022 and lost a six-man to the House of "
                      "Black two days later."),
            dict(era="WWE &middot; 2024&ndash;2026",
                 name="The Wyatt Sicks",
                 members="Uncle Howdy, Erick Rowan, Dexter Lumis, Joe Gacy, Nikki Cross",
                 desc="Debuted on Raw on June 17, 2024, inspired by characters from Bray Wyatt's Firefly Fun "
                      "House segments. All released on April 24, 2026."),
            dict(era="TNA &middot; 2026",
                 name="Syx",
                 members="Joseph Sawyer, Samuel Shaw; Erick Redbeard",
                 desc="His former Wyatt Sicks stablemates. He debuted at Bound for Glory on October 11, 2026 "
                      "to help them beat The Hardys."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four ring names and seven characters in 23 years.",
        cards=[
            dict(mono="TM", era="Midwest &middot; Japan &middot; 2003&ndash;2010", name="Thoruf Marius",
                 desc="The Minnesota independent years, a stay at Pro Wrestling NOAH's dojo, and F1rst "
                      "Wrestling from 2008."),
            dict(mono="ER", era="FCW &middot; NXT &middot; WWE &middot; 2011&ndash;2014", name="The second son",
                 desc="Bray Wyatt's follower, introduced in NXT in December 2012. NXT Tag Team Champion "
                      "with Harper."),
            dict(mono="TC", era="WWE &middot; 2014&ndash;2015", name="Team Cena",
                 desc="Set free by Wyatt, he joined John Cena's Survivor Series team and won."),
            dict(mono="BB", era="WWE &middot; 2017&ndash;2019", name="Rowan, Bludgeon Brother",
                 desc="The first name dropped, Harper beside him again. SmackDown Tag Team Champion."),
            dict(mono="RR", era="WWE &middot; 2019&ndash;2020", name="Erick Rowan and the cage",
                 desc="Reigns' secret attacker, then a man carrying a covered cage. The creature inside was "
                      "a spider."),
            dict(mono="RB", era="AEW &middot; indies &middot; TNA &middot; 2020&ndash;2024, 2026", name="Erick Redbeard",
                 desc="The Brodie Lee tribute, Death Triangle, and the 2026 TNA debut with Syx."),
            dict(mono="WS", era="WWE &middot; 2024&ndash;2026", name="The rabbit",
                 desc="The Wyatt Sicks member in a Ramblin' Rabbit mask, unmasked in July 2024."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From Montrose, Minnesota to two Wyatt stables and three tag titles.",
        rows=[
            dict(year="2003", title="Debut as Thoruf Marius",
                 desc="Debuts on September 3 after training with Eddie Sharkey; later trains at NOAH's dojo."),
            dict(year="2010", title="Alt for Norge",
                 desc="Competes in the first season of the Norwegian reality show."),
            dict(year="2011", title="Signs with WWE",
                 desc="Assigned to FCW as Erick Rowan in February; TV debut in August."),
            dict(year="2012", title="The second son",
                 desc="Debuts in NXT on December 12 behind Bray Wyatt with Luke Harper."),
            dict(year="2013", title="NXT tag champion, then Raw",
                 desc="Wins the NXT Tag titles with Harper in May, loses them in July, and debuts on Raw on "
                      "July 8 by attacking Kane."),
            dict(year="2014", title="The Shield, then Team Cena",
                 desc="Beats The Shield at Elimination Chamber, loses two tag title matches to The Usos, and "
                      "wins with Team Cena at Survivor Series on November 23."),
            dict(year="2015", title="Back with Harper",
                 desc="Reunites with Harper on May 11, tears a bicep in June, returns October 19."),
            dict(year="2016", title="Six seconds",
                 desc="Loses to The Rock at WrestleMania 32 on April 3. Drafted to SmackDown July 19. "
                      "Rotator cuff surgery in October."),
            dict(year="2017", title="The Bludgeon Brothers",
                 desc="Returns April 4; the Wyatt Family ends that spring. Back with Harper as the Bludgeon "
                      "Brothers in October."),
            dict(year="2018", title="SmackDown tag champion",
                 desc="Wins the titles at WrestleMania 34 on April 8 and loses them August 21. Torn right "
                      "bicep announced August 22."),
            dict(year="2019", title="Bryan, then Reigns",
                 desc="Tag champion with Daniel Bryan from May 7 to July 14. Beats Roman Reigns at Clash of "
                      "Champions on September 15."),
            dict(year="2020", title="Released",
                 desc="Rumble entrant No. 3 on January 26. Released April 15. Becomes Erick Redbeard and "
                      "honors Harper on AEW on December 30."),
            dict(year="2021", title="Screen work",
                 desc="Film debut in Ghosts of the Ozarks; Mayor of Kingstown; You Bet Your Life."),
            dict(year="2022", title="Death Triangle",
                 desc="Booked with Braun Strowman at WrestleFest in January. Joins Death Triangle on AEW "
                      "Rampage on March 4."),
            dict(year="2023", title="Tribute to Bray Wyatt",
                 desc="Appears with Strowman on SmackDown on August 25, the day after Wyatt's death."),
            dict(year="2024", title="The Wyatt Sicks",
                 desc="Returns on Raw on June 17 in the rabbit mask. In-ring return August 5."),
            dict(year="2026", title="Released, then TNA",
                 desc="Released April 24. Debuts at TNA Bound for Glory on October 11 with Syx. Booked with "
                      "Strowman for December 5."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Mostly teams, and the one partner he fought most.",
        cards=[
            dict(name="Luke Harper", slug="brodie-lee",
                 desc="His partner for two tag titles and his opponent after the 2014 split: a disqualification "
                      "on December 8, 2014, a loss on January 5, 2015, then a win and a loss in May 2017. "
                      "Harper died on December 26, 2020, aged 41."),
            dict(name="The Usos",
                 desc="Beat Rowan and Harper for the Raw Tag titles at Money in the Bank and Battleground "
                      "2014. Lost the 2018 WrestleMania triple threat and the 2019 vacant title match."),
            dict(name="The New Day",
                 desc="Beaten in a six-man at Battleground 2016. Took the SmackDown Tag titles from Rowan in "
                      "2018 and again in 2019."),
            dict(name="Roman Reigns", slug="roman-reigns",
                 desc="Rowan was revealed as his 2019 attacker. He beat Reigns at Clash of Champions and lost "
                      "a tornado tag to Reigns and Bryan at Hell in a Cell."),
            dict(name="Daniel Bryan", slug="daniel-bryan",
                 desc="A 3-on-1 victim at TLC 2013, then a tag partner and champion in 2019, then the man "
                      "Rowan turned on."),
            dict(name="The Rock", slug="the-rock",
                 desc="Six seconds at WrestleMania 32, the quickest match in WrestleMania history."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="Horror, comedy and heavy metal, which fits.",
        rows=[
            dict(when="2010", title="Alt for Norge", kind="TV",
                 desc="Season 1 competitor on the Norwegian reality show."),
            dict(when="2019, 2022", title="Amon Amarth videos", kind="Music",
                 desc="Appears in &ldquo;Crack the Sky&rdquo; and &ldquo;Get in the Ring.&rdquo;"),
            dict(when="2021", title="Ghosts of the Ozarks", kind="Film",
                 desc="Film debut, as William, released October 2021."),
            dict(when="2021", title="Mayor of Kingstown", kind="TV",
                 desc="&ldquo;Big Beard,&rdquo; season 1. He was also a contestant on You Bet Your Life."),
            dict(when="2023", title="I Think You Should Leave", kind="TV",
                 desc="&ldquo;Toilet Truck,&rdquo; season 3."),
            dict(when="Games", title="WWE 2K series", kind="Game",
                 desc="Playable from WWE 2K15 through WWE 2K26."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("3",   "Tag title reigns"),
            ("135", "Day Bludgeon reign"),
            ("2",   "Slammys"),
        ],
        rows=[
            dict(name="Three tag team title reigns with two partners",
                 sub="NXT (2013) and SmackDown (2018) with Luke Harper, SmackDown (2019) with Daniel Bryan."),
            dict(name="Founding member of the Wyatt Family",
                 sub="With Bray Wyatt and Luke Harper in NXT, 2012. Observer Best Gimmick, 2013."),
            dict(name="Slammy Match of the Year, 2014",
                 sub="Team Cena over Team Authority at Survivor Series, November 23, 2014."),
            dict(name="On the wrong end of WrestleMania's quickest match",
                 sub="Six seconds against The Rock, WrestleMania 32, April 3, 2016."),
            dict(name="Member of two Wyatt stables",
                 sub="The Wyatt Family (2012&ndash;2017) and the Wyatt Sicks (2024&ndash;2026)."),
            dict(name="PWI 500 No. 57",
                 sub="2014, his highest listed placing in Wikipedia's Wyatt Family article."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Erick_Rowan"),
        dict(k="Wikipedia", v="The Wyatt Family", href="https://en.wikipedia.org/wiki/The_Wyatt_Family"),
        dict(k="Fightful", v="Redbeard helps Syx at Bound for Glory 2026", href="https://www.fightful.com/?p=333346"),
        dict(k="Wrestling Inc", v="TNA debut report",
             href="https://www.wrestlinginc.com/2283337/fka-erik-rowan-surprise-aid-syx-tna-bound-glory-2026/"),
        dict(k="Yahoo Sports", v="December 5, 2026 booking with Braun Strowman",
             href="https://sports.yahoo.com/wrestling/articles/former-wwe-star-braun-strowman-120644545.html"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/erick-rowan.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Where is Erick Rowan now?",
            a="In TNA, wrestling as Erick Redbeard. WWE released him with the Wyatt Sicks on April 24, 2026. "
              "He debuted at Bound for Glory on October 11, 2026, helping Syx beat The Hardys, and a November "
              "27 report described him as part of Syx.",
            q_ld="Where is Erick Rowan wrestling now?",
            a_ld="As of November 30, 2026, Erick Rowan wrestles as Erick Redbeard and is aligned with Syx in "
                 "TNA. He debuted at TNA Bound for Glory on October 11, 2026, after WWE released him with the "
                 "Wyatt Sicks on April 24, 2026."),
        dict(
            q="Is Erick Rowan teaming with Braun Strowman again?",
            a="Yes. GLCW booked them against The Good Brothers at Blizzard Brawl 21 in Milwaukee on December "
              "5, 2026. They were also booked together at Northeast Wrestling's WrestleFest in January 2022.",
            q_ld="Is Erick Rowan teaming with Braun Strowman?",
            a_ld="Yes. Erick Rowan and Braun Strowman are booked to face The Good Brothers at Great Lakes "
                 "Championship Wrestling's Blizzard Brawl 21 on December 5, 2026 in Milwaukee, Wisconsin."),
        dict(
            q="Who were the Bludgeon Brothers?",
            a="Rowan and Luke Harper, reunited as a team in October 2017. They won the SmackDown "
              "Tag Team Championship at WrestleMania 34 on April 8, 2018 and lost it to The New Day on "
              "August 21, 2018, after 135 days.",
            q_ld="Who were the Bludgeon Brothers in WWE?",
            a_ld="The Bludgeon Brothers were Erick Rowan and Luke Harper. They won the SmackDown Tag Team "
                 "Championship at WrestleMania 34 on April 8, 2018 and held it for 135 days until The New Day "
                 "beat them on August 21, 2018."),
        dict(
            q="Was Erick Rowan an original member of the Wyatt Family?",
            a="Yes. He and Luke Harper were the founding members with Bray Wyatt in NXT in 2012. Braun "
              "Strowman joined in 2015 and Randy Orton in 2016.",
            q_ld="Was Erick Rowan a founding member of the Wyatt Family?",
            a_ld="Yes. Erick Rowan was a founding member of the Wyatt Family with Bray Wyatt and Luke Harper "
                 "in NXT in 2012."),
        dict(
            q="How long was Erick Rowan's match with The Rock?",
            a="Six seconds, at WrestleMania 32 on April 3, 2016, the quickest match in WrestleMania history.",
            q_ld="How long was Erick Rowan's WrestleMania 32 match against The Rock?",
            a_ld="The Rock beat Erick Rowan in six seconds at WrestleMania 32 on April 3, 2016, the fastest "
                 "match in WrestleMania history."),
        dict(
            q="How many championships did Erick Rowan win in WWE?",
            a="Three tag team title reigns: the NXT Tag Team Championship with Luke Harper in 2013, and the "
              "SmackDown Tag Team Championship with Harper in 2018 and with Daniel Bryan in 2019.",
            q_ld="How many championships did Erick Rowan win in WWE?",
            a_ld="Erick Rowan won three tag team championships in WWE: the NXT Tag Team Championship with Luke "
                 "Harper in 2013 and the SmackDown Tag Team Championship with Harper in 2018 and Daniel Bryan "
                 "in 2019."),
        dict(
            q="Who is Erick Redbeard?",
            a="The same man. Erick Redbeard is the name Joseph Ruud has used outside WWE since 2020, in AEW, "
              "on independent shows and in TNA.",
            q_ld="Is Erick Redbeard the same person as Erick Rowan?",
            a_ld="Yes. Erick Redbeard is the ring name Joseph Ruud, formerly WWE's Erick Rowan, has used outside "
                 "WWE since 2020."),
        dict(
            q="Was Erick Rowan in the Wyatt Sicks?",
            a="Yes. He returned to WWE on Raw on June 17, 2024 in the Wyatt Sicks, wearing a mask based on "
              "Bray Wyatt's Ramblin' Rabbit. The group was released on April 24, 2026.",
            q_ld="Was Erick Rowan a member of the Wyatt Sicks?",
            a_ld="Yes. Erick Rowan joined the Wyatt Sicks at their debut on Raw on June 17, 2024. WWE released "
                 "the group on April 24, 2026."),
        dict(
            q="Why did Erick Rowan carry a cage in 2019?",
            a="It was a Raw storyline from November 2019. He squashed local opponents with a covered cage at "
              "ringside and revealed on March 2, 2020 that the creature inside was a spider.",
            q_ld="What was in Erick Rowan's cage?",
            a_ld="Erick Rowan revealed on March 2, 2020 that the creature in the cage he carried on Raw was a "
                 "spider."),
        dict(
            q="What is Erick Rowan's real name?",
            a="Joseph Ruud. He was born in Minneapolis on November 28, 1981.",
            q_ld="What is Erick Rowan's real name?",
            a_ld="Erick Rowan's real name is Joseph Ruud. He was born on November 28, 1981 in Minneapolis, "
                 "Minnesota."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Joseph Ruud"),
        dict(label="Born", value="November 28, 1981", sub="Minneapolis, Minnesota &middot; age 45"),
        dict(label="Billed from", value="Minneapolis, Minnesota"),
        dict(label="Height", value="6&#8242;8&#8243;", sub="203 cm &middot; as billed"),
        dict(label="Weight", value="315 lb", sub="143 kg &middot; as billed"),
        dict(label="Trained by", value="Eddie Sharkey &middot; Pro Wrestling NOAH Dojo"),
        dict(label="Debut", value="September 3, 2003", sub="as Thoruf Marius"),
        dict(label="NXT debut", value="December 12, 2012", sub="with Bray Wyatt"),
        dict(label="WWE releases", value="April 15, 2020 &middot; April 24, 2026"),
        dict(label="TNA debut", value="October 11, 2026", sub="Bound for Glory, with Syx"),
        dict(label="Also known as", value="Erick Redbeard &middot; Rowan &middot; Thoruf Marius"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1981-11-28",
    bornplace="Minneapolis, Minnesota, United States",
    nationality="United States",
    height_cm=203,
    weight_kg=143,
    ld=dict(
        alternateName=["Joseph Ruud", "Erick Redbeard", "Rowan", "Thoruf Marius"],
        award=["NXT Tag Team Championship (1 reign, with Luke Harper, 2013)",
               "WWE SmackDown Tag Team Championship (2 reigns, with Luke Harper in 2018 and Daniel Bryan in 2019)",
               "Slammy Award, Match of the Year (2014)",
               "Slammy Award, WTF Moment of the Year (2025)",
               "Wrestling Observer Newsletter Best Gimmick (2013, The Wyatt Family)"],
        knowsAbout=["Professional wrestling", "WWE", "The Wyatt Family", "TNA Wrestling"],
        description="Erick Rowan is an American professional wrestler, born Joseph Ruud, and a founding "
                    "member of the Wyatt Family. He won the NXT Tag Team Championship with Luke Harper in "
                    "2013, the SmackDown Tag Team Championship with Harper as the Bludgeon Brothers in 2018 "
                    "and with Daniel Bryan in 2019, wrestled as Erick Redbeard in AEW, returned to WWE in the "
                    "Wyatt Sicks from 2024 to 2026, and debuted in TNA in October 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Erick_Rowan"],
    ),
)
