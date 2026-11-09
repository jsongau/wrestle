# -*- coding: utf-8 -*-
"""The Miz - dossier data.

Compiled November 9, 2026 from data/the-miz.md, which carries a URL for every
claim (Wikipedia's The Miz, Awesome Truth and John Morrison and the Miz pages,
WWE.com match pages, Fightful, Wrestling Inc, WhatCulture, SEScoops, Prime
Video series page) plus this repo's data/john-cena-matches.csv for the Cena
singles bouts. New page: there was no previous /wrestlers/the-miz/ to harvest.

Status as of November 9, 2026 (searched, not assumed): active on SmackDown,
teaming with Kit Wilson since March 2026. Most recent verified result is the
October 23, 2026 Main Event win over Fraxiom (aired October 28) that ended a
long losing streak. He also hosts American Gladiators on Prime Video.

Deliberate omissions:
  * No Signature section. No star rating for any Miz match was verified in
    this pass, and this dossier does not invent editorial grades.
  * No X / Instagram links and no live pulse: no handle was opened and
    verified in this pass.
  * No Spotify player: no track id verified for "I Came to Play." The walk-out
    band ships listen links only, which is its designed fallback.
  * No career win-loss total. record.total is the honest row count.
  * The losing-streak length is disputed (Fightful 45, WhatCulture about 32)
    and is printed as a dispute, never as one number.
"""

ROWS = [
    # ------------------------------------------------------------ developmental
    dict(result="L", date="2004-12-12", promo="WWE", landmark=True,
         event="Armageddon", opponent="Daniel Puder",
         stip="Tough Enough season 4 final, the \"Dixie Dogfight\" boxing match. Finished runner-up", title=""),
    dict(result="W", date="2005-12-01", promo="IND",
         event="Deep South Wrestling", opponent="Mike Knox",
         stip="Becomes the first DSW Heavyweight Champion", title="DSW Heavyweight Championship"),
    # ------------------------------------------------------------ WWE 2006-2009
    dict(result="W", date="2006-09-01", promo="WWE", landmark=True,
         event="SmackDown!", opponent="Tatanka",
         stip="WWE in-ring debut, three months after debuting as the show's host", title=""),
    dict(result="L", date="2007-10-28", promo="WWE",
         event="Cyber Sunday", opponent="CM Punk",
         stip="Fan-voted challenger for the ECW title", title="ECW Championship"),
    dict(result="W", date="2007-11-16", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Matt Hardy & MVP",
         stip="With John Morrison. MVP turned on Hardy. First WWE title", title="WWE Tag Team Championship"),
    dict(result="L", date="2008-07-20", promo="WWE", type="tag",
         event="The Great American Bash", opponent="Curt Hawkins & Zack Ryder and two other teams",
         stip="Four-team match, with Morrison. The reign ends at 250 days", title="WWE Tag Team Championship"),
    dict(result="W", date="2008-12-13", promo="WWE", type="tag",
         event="House show, Hamilton, Ontario", opponent="Kofi Kingston & CM Punk",
         stip="With Morrison. Won off television", title="World Tag Team Championship"),
    dict(result="L", date="2009-04-05", promo="WWE", type="tag",
         event="WrestleMania 25 pre-show", opponent="The Colons",
         stip="Lumberjack unification match, with Morrison", title="World Tag Team Championship"),
    dict(result="L", date="2009-06-28", promo="WWE",
         event="The Bash", opponent="John Cena",
         stip="Singles. The first pay-per-view meeting", title=""),
    dict(result="W", date="2009-10-05", promo="WWE", landmark=True,
         event="Raw", opponent="Kofi Kingston",
         stip="First singles title in WWE", title="United States Championship"),
    # ------------------------------------------------------------ 2010-2011
    dict(result="W", date="2010-02-08", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="D-Generation X & the Straight Edge Society",
         stip="With Big Show as ShoMiz. Holds three titles at once", title="Unified WWE Tag Team Championship"),
    dict(result="W", date="2010-03-28", promo="WWE", type="tag",
         event="WrestleMania XXVI", opponent="John Morrison & R-Truth",
         stip="With Big Show. Title retained", title="Unified WWE Tag Team Championship"),
    dict(result="L", date="2010-04-26", promo="WWE", type="tag",
         event="Raw", opponent="The Hart Dynasty",
         stip="With Big Show. ShoMiz loses the belts", title="Unified WWE Tag Team Championship"),
    dict(result="L", date="2010-05-17", promo="WWE",
         event="Raw", opponent="Bret Hart",
         stip="Singles. The first US title reign ends", title="United States Championship"),
    dict(result="W", date="2010-06-14", promo="WWE", type="tag",
         event="Raw", opponent="R-Truth and two others",
         stip="Fatal four-way. Second US title", title="United States Championship"),
    dict(result="W", date="2010-07-18", promo="WWE", type="tag", landmark=True,
         event="Money in the Bank", opponent="The Raw ladder match field",
         stip="Raw Money in the Bank ladder match", title=""),
    dict(result="L", date="2010-09-19", promo="WWE",
         event="Night of Champions", opponent="Daniel Bryan",
         stip="Singles, by submission", title="United States Championship"),
    dict(result="W", date="2010-11-22", promo="WWE", landmark=True,
         event="Raw", opponent="Randy Orton",
         stip="Money in the Bank cash-in. First WWE Championship", title="WWE Championship"),
    dict(result="W", date="2011-02-21", promo="WWE", type="tag",
         event="Raw", opponent="Heath Slater & Justin Gabriel",
         stip="With John Cena. They lost the immediate rematch", title="WWE Tag Team Championship"),
    dict(result="L", date="2011-02-21", promo="WWE", type="tag",
         event="Raw", opponent="Heath Slater & Justin Gabriel",
         stip="Rematch the same night. Wikipedia counts a 9-minute reign", title="WWE Tag Team Championship"),
    dict(result="W", date="2011-04-03", promo="WWE", landmark=True,
         event="WrestleMania XXVII", opponent="John Cena",
         stip="Main event, Georgia Dome. The Rock restarted it after a double count-out", title="WWE Championship"),
    dict(result="L", date="2011-05-01", promo="WWE", type="tag", landmark=True,
         event="Extreme Rules", opponent="John Cena & John Morrison",
         stip="Triple threat steel cage. The reign ends at 160 days", title="WWE Championship"),
    dict(result="L", date="2011-05-22", promo="WWE",
         event="Over the Limit", opponent="John Cena",
         stip="I Quit match", title="WWE Championship"),
    dict(result="L", date="2011-07-25", promo="WWE",
         event="Raw", opponent="Rey Mysterio",
         stip="Tournament final for the vacant title", title="WWE Championship"),
    dict(result="L", date="2011-11-20", promo="WWE", type="tag", landmark=True,
         event="Survivor Series", opponent="John Cena & The Rock",
         stip="Main event, as Awesome Truth with R-Truth", title=""),
    # ------------------------------------------------------------ 2012-2015
    dict(result="W", date="2012-07-23", promo="WWE", landmark=True,
         event="Raw 1000", opponent="Christian",
         stip="Completes the Triple Crown and the Grand Slam", title="Intercontinental Championship"),
    dict(result="L", date="2012-10-17", promo="WWE",
         event="Main Event", opponent="Kofi Kingston",
         stip="Singles. The first IC reign ends at 85 days", title="Intercontinental Championship"),
    dict(result="W", date="2013-04-07", promo="WWE",
         event="WrestleMania 29 pre-show", opponent="Wade Barrett",
         stip="Singles. Second IC title", title="Intercontinental Championship"),
    dict(result="L", date="2013-04-08", promo="WWE",
         event="Raw", opponent="Wade Barrett",
         stip="Rematch the next night", title="Intercontinental Championship"),
    dict(result="W", date="2014-07-20", promo="WWE", type="tag",
         event="Battleground", opponent="The battle royal field",
         stip="Battle royal for the vacant title. Third IC title", title="Intercontinental Championship"),
    dict(result="L", date="2014-08-17", promo="WWE",
         event="SummerSlam", opponent="Dolph Ziggler",
         stip="Singles", title="Intercontinental Championship"),
    dict(result="W", date="2014-09-21", promo="WWE",
         event="Night of Champions", opponent="Dolph Ziggler",
         stip="Singles. Fourth IC title", title="Intercontinental Championship"),
    dict(result="L", date="2014-09-22", promo="WWE",
         event="Raw", opponent="Dolph Ziggler",
         stip="Rematch the next night", title="Intercontinental Championship"),
    dict(result="W", date="2014-11-23", promo="WWE", type="tag",
         event="Survivor Series", opponent="The Usos, Goldust & Stardust, Los Matadores",
         stip="Four-way, with Damien Mizdow", title="WWE Tag Team Championship"),
    dict(result="L", date="2014-12-29", promo="WWE", type="tag",
         event="Raw", opponent="The Usos",
         stip="With Mizdow", title="WWE Tag Team Championship"),
    dict(result="L", date="2015-03-29", promo="WWE", type="tag",
         event="WrestleMania 31 pre-show", opponent="Andre the Giant Memorial Battle Royal field",
         stip="Eliminated by his own stunt double, Damien Mizdow", title=""),
    # ------------------------------------------------------------ 2016-2019
    dict(result="L", date="2016-04-03", promo="WWE", type="tag",
         event="WrestleMania 32", opponent="Zack Ryder and five others",
         stip="Seven-man ladder match won by Ryder", title="Intercontinental Championship"),
    dict(result="W", date="2016-04-04", promo="WWE", landmark=True,
         event="Raw", opponent="Zack Ryder",
         stip="Singles, the night after WrestleMania. Fifth IC title, held 188 days", title="Intercontinental Championship"),
    dict(result="L", date="2016-10-09", promo="WWE",
         event="No Mercy", opponent="Dolph Ziggler",
         stip="Title vs. career", title="Intercontinental Championship"),
    dict(result="W", date="2016-11-15", promo="WWE",
         event="SmackDown 900", opponent="Dolph Ziggler",
         stip="Singles. Sixth IC title", title="Intercontinental Championship"),
    dict(result="L", date="2017-01-03", promo="WWE",
         event="SmackDown", opponent="Dean Ambrose",
         stip="Singles", title="Intercontinental Championship"),
    dict(result="L", date="2017-04-02", promo="WWE", type="tag",
         event="WrestleMania 33", opponent="John Cena & Nikki Bella",
         stip="Mixed tag, with Maryse", title=""),
    dict(result="W", date="2017-06-04", promo="WWE",
         event="Extreme Rules", opponent="Dean Ambrose",
         stip="Singles. Seventh IC title, held 169 days", title="Intercontinental Championship"),
    dict(result="L", date="2017-11-20", promo="WWE",
         event="Raw", opponent="Roman Reigns",
         stip="Singles", title="Intercontinental Championship"),
    dict(result="W", date="2018-01-22", promo="WWE", landmark=True,
         event="Raw 25", opponent="Roman Reigns",
         stip="Singles. Eighth IC title", title="Intercontinental Championship"),
    dict(result="L", date="2018-04-08", promo="WWE", type="tag",
         event="WrestleMania 34", opponent="Seth Rollins & Finn Balor",
         stip="Triple threat. Rollins took the title", title="Intercontinental Championship"),
    dict(result="W", date="2019-01-27", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The Bar",
         stip="With Shane McMahon", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2019-02-17", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="The Usos",
         stip="With Shane McMahon. The reign ends at 21 days", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2019-04-07", promo="WWE",
         event="WrestleMania 35", opponent="Shane McMahon",
         stip="Falls count anywhere", title=""),
    # ------------------------------------------------------------ 2020-2023
    dict(result="W", date="2020-02-27", promo="WWE", type="tag",
         event="Super ShowDown", opponent="The New Day",
         stip="With John Morrison", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2020-04-17", promo="WWE", type="tag",
         event="SmackDown", opponent="The New Day",
         stip="Triple threat, Miz defending alone. The reign ends at 50 days", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2020-10-25", promo="WWE",
         event="Hell in a Cell", opponent="Otis",
         stip="Wins Otis's Money in the Bank contract", title=""),
    dict(result="W", date="2021-02-21", promo="WWE", landmark=True,
         event="Elimination Chamber", opponent="Drew McIntyre",
         stip="Money in the Bank cash-in. Second WWE title, second Grand Slam", title="WWE Championship"),
    dict(result="L", date="2021-03-01", promo="WWE",
         event="Raw", opponent="Bobby Lashley",
         stip="Lumberjack match. The reign ends at 8 days", title="WWE Championship"),
    dict(result="L", date="2021-04-10", promo="WWE", type="tag",
         event="WrestleMania 37 Night 1", opponent="Bad Bunny & Damian Priest",
         stip="With John Morrison", title=""),
    dict(result="L", date="2021-05-16", promo="WWE",
         event="WrestleMania Backlash", opponent="Damian Priest",
         stip="Singles. Tore his ACL, his first legitimate injury in WWE", title=""),
    dict(result="W", date="2022-04-02", promo="WWE", type="tag",
         event="WrestleMania 38 Night 1", opponent="Rey Mysterio & Dominik Mysterio",
         stip="With Logan Paul", title=""),
    dict(result="L", date="2023-04-01", promo="WWE",
         event="WrestleMania 39 Night 1", opponent="Pat McAfee",
         stip="Impromptu match while hosting the show", title=""),
    dict(result="L", date="2023-09-02", promo="WWE",
         event="Payback", opponent="LA Knight",
         stip="Singles, John Cena as special guest referee", title=""),
    dict(result="L", date="2023-11-25", promo="WWE",
         event="Survivor Series: WarGames", opponent="Gunther",
         stip="Singles", title="Intercontinental Championship"),
    # ------------------------------------------------------------ 2024-2026
    dict(result="W", date="2024-01-01", promo="WWE", type="tag",
         event="Raw: Day 1", opponent="Dominik Mysterio & JD McDonagh",
         stip="With R-Truth, their first match together since 2019", title=""),
    dict(result="W", date="2024-02-05", promo="WWE",
         event="Raw", opponent="JD McDonagh",
         stip="Singles. His last singles win as of November 2026", title=""),
    dict(result="W", date="2024-04-06", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XL Night 1", opponent="Five other teams",
         stip="Six-pack ladder match with R-Truth, who pulled down the Raw belts", title="Raw Tag Team Championship"),
    dict(result="L", date="2024-06-24", promo="WWE", type="tag",
         event="Raw", opponent="Finn Balor & JD McDonagh",
         stip="With R-Truth. The reign ends at 79 days", title="World Tag Team Championship"),
    dict(result="L", date="2024-09-30", promo="WWE", type="tag",
         event="Raw", opponent="The Authors of Pain",
         stip="With R-Truth. Miz attacked Truth and walked out", title=""),
    dict(result="L", date="2026-01-31", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2026 men's Rumble field",
         stip="Entered No. 23, eliminated by Roman Reigns", title=""),
    dict(result="L", date="2026-05-09", promo="WWE", type="tag",
         event="Backlash", opponent="Danhausen & a Minihausen",
         stip="With Kit Wilson. Danhausen pinned Miz", title=""),
    dict(result="L", date="2026-09-04", promo="WWE", type="tag",
         event="SmackDown", opponent="Bakusai (Shinsuke Nakamura & Kyoki)",
         stip="With Kit Wilson. Bakusai's first match", title=""),
    dict(result="W", date="2026-10-23", promo="WWE", type="tag", landmark=True,
         event="Main Event (aired Oct 28)", opponent="Fraxiom",
         stip="With Kit Wilson, who scored the pin. Ends the losing streak", title=""),
]

_SRC_W = "https://en.wikipedia.org/wiki/The_Miz"

DATA = dict(
    slug="the-miz",
    name="The Miz",
    realname="Michael Gregory Mizanin",
    epithet="The A-Lister",
    hook="Record & Titles",
    art="the-miz",

    meta_desc=("The Miz went from The Real World to the WrestleMania XXVII main event: two WWE "
               "Championships, eight Intercontinental titles, two Grand Slams and tag titles with "
               "six partners. Full record, titles, career and 2026 status."),
    og_desc=("Reality TV kid to WWE Champion: 8 Intercontinental reigns, two Money in the Bank "
             "cash-ins, a WrestleMania main event win over John Cena, and 20 years on WWE TV."),
    tw_desc="The Miz: 2 WWE titles, 8 IC titles, the first two-time Grand Slam champion, and still on SmackDown.",

    # ---------------------------------------------------------------- identity bar
    debut_label="WWE",
    debut_year="2006",
    height_imp="6&#8242;2&#8243;",
    weight_lb="221",
    world_titles="2",
    vitals_tagline="Because I'm the Miz",
    support_note="Merch &middot; Watch &middot; Play",
    sp_items=[
        dict(ic="MZ", title="The Miz Merch", sub="Official gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="AG", title="American Gladiators", sub="He hosts it · Prime Video",
             tag="Watch", href="https://www.amazon.com/primevideo"),
        dict(ic="2K", title="WWE 2K", sub="In every WWE game since 2008, including WWE 2K26",
             tag="Play", href="https://wwe.2k.com/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/the-miz"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Two-time WWE Champion &middot; eight-time Intercontinental Champion &middot; the reality star who stayed",
    hero_tag="Parma, Ohio &middot; <em>WWE &middot; 2006&ndash;present &middot; SmackDown</em>",
    now_label="NOW",
    now_bold="SmackDown, teaming with Kit Wilson",
    now_tail=(" &middot; snapped a long losing streak with Wilson on the October 23, 2026 Main Event; "
              "still chasing his first singles win since February 2024; hosts American Gladiators on Prime Video"),
    hstats=[
        dict(value="8",   x=True,  label="Intercontinental Titles"),
        dict(value="2",   x=True,  label="WWE Championships"),
        dict(value="2",   x=True,  label="Grand Slams"),
        dict(value="160", x=False, label="Day WWE Title Reign"),
    ],
    ghost_link="From The Real World to the WrestleMania main event",
    vlabel="WWE since 2006 &middot; Parma, Ohio",
    mono="MZ",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>The Miz</b> is the wrestler nobody expected to last. He arrived as a cast member of "
        "MTV's <i>The Real World</i>, lost the Tough Enough final in 2004, and was handed a "
        "microphone before he was trusted with a match. Twenty years later he is a <b>two-time "
        "WWE Champion</b>, an <b>eight-time Intercontinental Champion</b>, and the first wrestler "
        "to complete WWE's Grand Slam twice. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">8</span>'
        '<span class="pull-cap">Intercontinental Championship reigns, 2012&ndash;2018</span></span>'
        "The headline night is April 3, 2011. He walked into the Georgia Dome as WWE Champion and "
        "left still holding the belt after beating John Cena in the main event of WrestleMania "
        "XXVII, in front of more than 71,000 people. He had won that title on November 22, 2010, "
        "cashing in Money in the Bank on Randy Orton. He did it again a decade later, cashing in "
        "on Drew McIntyre at Elimination Chamber on February 21, 2021.",

        "The WrestleMania XXVII win needs its asterisk. The first finish was a double count-out, "
        "which would have kept the title on Miz anyway. Host The Rock then restarted the match "
        "with no count-outs or disqualifications, hit Cena with a Rock Bottom, and Miz covered "
        "him. WWE.com's own recap tells it that way. The Rock gave Miz a People's Elbow after the "
        "bell, and the year that followed was built around Cena and The Rock. So the honest "
        "version is narrow and still rare: Miz main-evented WrestleMania as champion and left "
        "as champion. The second WWE title reign lasted 8 days. Both cash-ins count. Neither "
        "reign was long.",

        "He was born Michael Gregory Mizanin on October 8, 1980, in Parma, Ohio, and studied "
        "business at Miami University before leaving for television. After the Real World and "
        "five Challenge seasons came Tough Enough, a WWE contract, and developmental stops at "
        "Ultimate Pro Wrestling, Deep South Wrestling (its first heavyweight champion) and Ohio "
        "Valley Wrestling. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2006</span>'
        '<span class="pull-cap">debut year: SmackDown host on June 2, first match September 1</span></span>'
        "He debuted as the host of SmackDown on June 2, 2006 and beat Tatanka in his first match "
        "on September 1. The tag team with John Morrison won the WWE and World tag titles in "
        "2007 and 2008. Then came ShoMiz with Big Show, the US title, the briefcase and the WWE "
        "Championship. Raw 1000 in 2012 brought his first Intercontinental title and made him "
        "a Grand Slam champion.",

        "The middle years are the Intercontinental years. He won that title eight times between "
        "2012 and 2018, traded it with Dolph Ziggler twice, and treated it as the main prize on "
        "his shows. He also took the tag titles with Damien Mizdow, Shane McMahon and Morrison "
        "again, married Maryse in 2014, and put their family on USA Network in <i>Miz &amp; "
        "Mrs.</i> "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">79</span>'
        '<span class="pull-cap">days as tag champions with R-Truth after WrestleMania XL, 2024</span></span>'
        "Since 2023 he has been a host as often as a wrestler: WrestleMania 39, SummerSlam 2024 "
        "in Cleveland, the 2026 Hall of Fame ceremony with Michael Cole, and American Gladiators "
        "on Prime Video. In the ring the record has thinned. He won the Raw tag titles with "
        "R-Truth at WrestleMania XL, held them 79 days, then turned on Truth. He has not won a "
        "singles match since February 5, 2024. As of November 9, 2026 he is on SmackDown with "
        "Kit Wilson, who scored the pin when they beat Fraxiom on October 23 to end the losing "
        "streak.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE", "IND"],
        promo_labels={"WWE": "WWE", "IND": "Developmental"},
        stats=[
            ("2&times;", "WWE titles"),
            ("8&times;", "IC titles"),
            ("2&times;", "US titles"),
            ("9",        "Tag title reigns"),
            ("2&times;", "Money in the Bank"),
            ("2026",     "Latest win"),
        ],
        lead=("Sixty-nine documented bouts across twenty-two years. This is a highlight set built "
              "around every title change, every WrestleMania and the turning points of his career. "
              "It is not a career count, and no win&ndash;loss total is published because none "
              "was verified. Filter by match type, tap any column header to sort, and turn "
              "spoilers on to reveal results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "WWE Championship"),
            ("8&times;", "Intercontinental"),
            ("2&times;", "United States"),
            ("2&times;", "Grand Slam"),
        ],
        lead=("The WWE Championship, both secondary singles titles twice or more, "
              "and tag titles with six partners. Reign dates follow Wikipedia's title "
              "histories."),
        rows=[
            dict(ic="W", name="WWE Championship", count="2",
                 sub="Nov 22, 2010, cashed in on Randy Orton on Raw &middot; retained over John Cena "
                     "in the WrestleMania XXVII main event &middot; lost to Cena at Extreme Rules, "
                     "May 1, 2011, <b>160 days</b> &middot; Feb 21, 2021, cashed in on Drew McIntyre "
                     "at Elimination Chamber &middot; lost to Bobby Lashley on Raw, Mar 1, 2021, 8 days"),
            dict(ic="IC", name="Intercontinental Championship", count="8",
                 sub="Raw 1000 from Christian, 2012 &middot; WrestleMania 29 pre-show from Wade "
                     "Barrett, 2013 &middot; Battleground battle royal, 2014 &middot; Night of "
                     "Champions from Dolph Ziggler, 2014 &middot; Raw from Zack Ryder, 2016 (188 "
                     "days) &middot; SmackDown 900 from Ziggler, 2016 &middot; Extreme Rules from "
                     "Dean Ambrose, 2017 (169 days) &middot; Raw 25 from Roman Reigns, 2018; lost "
                     "to Seth Rollins at WrestleMania 34"),
            dict(ic="US", name="United States Championship", count="2",
                 sub="Oct 5, 2009 from Kofi Kingston, lost to Bret Hart May 17, 2010 &middot; Jun 14, "
                     "2010 fatal four-way, lost to Daniel Bryan at Night of Champions"),
            dict(ic="T", name="WWE Tag Team / World Tag Team Championship (current lineage)", count="5",
                 sub="With John Morrison, 2007&ndash;08, 250 days &middot; with Big Show as part of "
                     "the 2010 unified reign &middot; with John Cena for minutes on Feb 21, 2011 "
                     "&middot; with Damien Mizdow, 2014 &middot; with R-Truth, 2024, 79 days"),
            dict(ic="T", name="World Tag Team Championship (1971&ndash;2010)", count="2",
                 sub="With John Morrison, Dec 13, 2008, house show in Hamilton, Ontario &middot; with "
                     "Big Show, Feb 8, 2010, as unified champions"),
            dict(ic="SD", name="SmackDown Tag Team Championship", count="2",
                 sub="With Shane McMahon, Royal Rumble 2019, 21 days &middot; with John Morrison, "
                     "Super ShowDown 2020, 50 days"),
            dict(ic="$", name="Money in the Bank", count="2",
                 sub="Raw ladder match, Jul 18, 2010 &middot; took Otis's 2020 contract at Hell in "
                     "a Cell, Oct 25, 2020. Both cash-ins won the WWE Championship"),
            dict(ic="GS", name="Triple Crown and Grand Slam", count="2",
                 sub="25th Triple Crown and fifth Grand Slam champion at Raw 1000, 2012 &middot; the "
                     "first two-time Grand Slam champion, completed by the 2021 WWE title win"),
            dict(ic="D", name="Developmental titles", count="2",
                 sub="First DSW Heavyweight Champion, Dec 1, 2005 &middot; OVW Southern Tag Team "
                     "Champion with Chris Cage, Feb 8, 2006"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="Partners did a lot of his best work. He outlasted almost every one of them.",
        cards=[
            dict(era="WWE &middot; 2007&ndash;09, 2020&ndash;21",
                 name="John Morrison & The Miz",
                 members="The Miz, John Morrison",
                 desc="Formed November 16, 2007 and won the WWE Tag Team titles that night. They "
                      "added the World Tag titles in December 2008 and won the 2008 Observer Tag "
                      "Team of the Year. Their WWE.com show, The Dirt Sheet, won a Slammy. Miz "
                      "attacked Morrison when the 2009 draft split them. They reunited in 2020, won "
                      "the SmackDown tag titles, and broke up for good on August 23, 2021."),
            dict(era="WWE &middot; 2010",
                 name="ShoMiz",
                 members="The Miz, Big Show",
                 desc="Won the unified tag titles from D-Generation X and the Straight Edge "
                      "Society on February 8, 2010. That night Miz held three titles at once, a "
                      "WWE first. They retained at WrestleMania XXVI and lost to The Hart Dynasty "
                      "on April 26."),
            dict(era="WWE &middot; 2011, 2024",
                 name="Awesome Truth",
                 members="The Miz, R-Truth",
                 desc="Debuted August 22, 2011, got storyline-fired by Triple H, and main-evented "
                      "Survivor Series against John Cena and The Rock. Miz ended it the next "
                      "night. The 2024 reunion won the Raw tag titles at WrestleMania XL. Miz walked "
                      "out on Truth on September 30, 2024."),
            dict(era="WWE &middot; 2014&ndash;15",
                 name="The Miz & Damien Mizdow",
                 members="The Miz, Damien Mizdow (Damien Sandow)",
                 desc="Sandow as Miz's stunt double, copying every move from the apron. Crowds "
                      "took the double's side. They won the tag titles at Survivor Series 2014, "
                      "and Mizdow eliminated Miz in the WrestleMania 31 battle royal."),
            dict(era="WWE &middot; 2019",
                 name="The Miz & Shane McMahon",
                 members="The Miz, Shane McMahon",
                 desc="Won the SmackDown tag titles at the 2019 Royal Rumble and lost them 21 days "
                      "later. Shane then turned on him, and Miz lost a falls count anywhere match "
                      "to him at WrestleMania 35."),
            dict(era="WWE &middot; 2025&ndash;present",
                 name="Melo Don't Miz, then Kit Wilson",
                 members="The Miz with Carmelo Hayes (2025); with Kit Wilson (2026&ndash;)",
                 desc="Paired with Carmelo Hayes on SmackDown from February 21, 2025 until Miz "
                      "attacked him that September. Since March 2026 he has teamed with Kit "
                      "Wilson, formerly of Pretty Deadly. Wilson says Miz is teaching him how to "
                      "create his own chances."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name the whole way. The man wearing it kept changing.",
        cards=[
            dict(mono="RW", era="MTV &middot; 2001&ndash;05", name="The reality star",
                 desc="The Real World: Back to New York, then five Challenge seasons and two "
                      "wins. \"The Miz\" was a loud character he played on camera before "
                      "wrestling gave it a ring."),
            dict(mono="TE", era="WWE &middot; 2004&ndash;06", name="The Tough Enough runner-up",
                 desc="Lost the 2004 final to Daniel Puder, then signed anyway. Developmental at "
                      "DSW and OVW, then a SmackDown hosting job in 2006 before he wrestled on TV."),
            dict(mono="AW", era="WWE &middot; 2009&ndash;12", name="The awesome champion",
                 desc="The heel who talked his way to the top: US champion, Money in the Bank "
                      "winner, WWE Champion, and the WrestleMania XXVII main event. PWI ranked "
                      "him No. 1 in the 2011 PWI 500 and named him Most Hated."),
            dict(mono="AL", era="WWE &middot; 2016&ndash;18", name="The A-Lister",
                 desc="Billed from Hollywood, built around Maryse and the Intercontinental "
                      "title, and PWI's Most Improved of 2016. Four of his eight IC reigns came "
                      "here."),
            dict(mono="HO", era="WWE &middot; 2023&ndash;present", name="The host",
                 desc="WrestleMania 39, SummerSlam 2024, the 2026 Hall of Fame, American "
                      "Gladiators. In the ring, a tag veteran mentoring Kit Wilson and still "
                      "looking for a singles win."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="MTV to the WrestleMania main event in ten years. Then a second decade nobody predicted.",
        rows=[
            dict(year="2001", title="The Real World",
                 desc="Cast in The Real World: Back to New York, the show's 10th season. Five "
                      "Challenge seasons follow, with wins in Battle of the Seasons and The "
                      "Inferno II."),
            dict(year="2004", title="Tough Enough",
                 desc="Runner-up in season 4, losing the boxing final to Daniel Puder at "
                      "Armageddon on December 12. WWE signs him."),
            dict(year="2005", title="Deep South and OVW",
                 desc="First DSW Heavyweight Champion on December 1. Moves to Ohio Valley "
                      "Wrestling in January 2006 and wins its Southern tag titles with Chris Cage."),
            dict(year="2006", title="SmackDown debut",
                 desc="Hosts SmackDown from June 2. First WWE match September 1, a win over "
                      "Tatanka."),
            dict(year="2007", title="Tag champion with Morrison",
                 desc="Loses an ECW title shot to CM Punk at Cyber Sunday, then wins the WWE Tag "
                      "Team titles with John Morrison on November 16."),
            dict(year="2009", title="Raw and the US title",
                 desc="Drafted to Raw in April and turns on Morrison. Adopts the Skull Crushing "
                      "Finale and \"I Came to Play.\" Wins the US title from Kofi Kingston on "
                      "October 5."),
            dict(year="2010", title="WWE Champion",
                 desc="ShoMiz with Big Show, Raw Money in the Bank on July 18, and the cash-in on "
                      "Randy Orton on November 22."),
            dict(year="2011", title="The WrestleMania main event",
                 desc="Retains over John Cena at WrestleMania XXVII on April 3. Loses the title in "
                      "the Extreme Rules cage on May 1 after 160 days. Forms Awesome Truth and "
                      "main-events Survivor Series."),
            dict(year="2012", title="Raw 1000 and the Grand Slam",
                 desc="Beats Christian for the Intercontinental title on July 23. That completes "
                      "the Triple Crown and the Grand Slam."),
            dict(year="2014", title="Marriage and Mizdow",
                 desc="Marries Maryse on February 20 in the Bahamas. Two IC reigns and tag titles "
                      "with Damien Mizdow at Survivor Series."),
            dict(year="2016", title="The Intercontinental run",
                 desc="Takes the IC title from Zack Ryder the night after WrestleMania 32 and holds "
                      "it 188 days. Loses it to Ziggler in a title vs. career match and wins it back "
                      "a month later."),
            dict(year="2018", title="Eighth IC title",
                 desc="Beats Roman Reigns at Raw 25 on January 22 for his eighth "
                      "reign. Loses it to Seth Rollins at WrestleMania 34. Miz &amp; Mrs. premieres "
                      "on USA Network."),
            dict(year="2019", title="Shane McMahon",
                 desc="SmackDown tag titles with Shane at the Royal Rumble, a betrayal, and a "
                      "falls count anywhere loss to him at WrestleMania 35."),
            dict(year="2021", title="Second WWE title",
                 desc="Cashes in on Drew McIntyre on February 21 and loses to Bobby Lashley 8 days "
                      "later. Tears his ACL in May. Dances on Dancing with the Stars season 30 and "
                      "places 9th."),
            dict(year="2023", title="Host, then challenger",
                 desc="Hosts WrestleMania 39. Loses to LA Knight at Payback with John Cena "
                      "refereeing, then challenges Gunther for the IC title at Survivor Series."),
            dict(year="2024", title="Awesome Truth again",
                 desc="Wins the Raw tag titles with R-Truth at WrestleMania XL, hosts SummerSlam in "
                      "Cleveland, and walks out on Truth on September 30."),
            dict(year="2025", title="SmackDown",
                 desc="Moves to SmackDown in January and teams with Carmelo Hayes until turning on "
                      "him in September."),
            dict(year="2026", title="Kit Wilson and a long-awaited win",
                 desc="Hosts the Hall of Fame and American Gladiators in April. Teams with Kit "
                      "Wilson, loses at Backlash and to Bakusai, then beats Fraxiom on the October "
                      "23 Main Event to end the losing streak."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The people who defined him, most of them more than once.",
        cards=[
            dict(name="John Cena", slug="john-cena",
                 desc="The rivalry that made him. Miz lost to Cena at The Bash in 2009 and beat him "
                      "in the WrestleMania XXVII main event in 2011. Cena took the title back in the "
                      "Extreme Rules cage and won the I Quit rematch at Over the Limit. They were "
                      "briefly tag champions together in February 2011. Cena beat Miz and Maryse in "
                      "the WrestleMania 33 mixed tag and refereed his Payback loss in 2023."),
            dict(name="Dolph Ziggler",
                 desc="The Intercontinental title changed hands between them five times. Ziggler "
                      "beat Miz at SummerSlam 2014 and lost it at Night of Champions, then took it back the next night. Ziggler "
                      "won it at No Mercy 2016 with his career on the line, and Miz regained it a "
                      "month later."),
            dict(name="R-Truth", slug="r-truth",
                 desc="Partner twice and foe twice. They fought over the US title in 2010, became "
                      "Awesome Truth in 2011 until Miz turned on him, then won the Raw tag titles at "
                      "WrestleMania XL. Miz walked out on him again in September 2024."),
            dict(name="Daniel Bryan", slug="daniel-bryan",
                 desc="Took the US title from Miz by submission at Night of Champions on September 19, "
                      "2010, ending his second reign."),
            dict(name="John Morrison",
                 desc="Rival for the ECW title in 2007, then partner. Two tag title runs twelve "
                      "years apart, ended both times by Miz attacking him."),
            dict(name="Gunther", slug="gunther",
                 desc="The 2023 test. Miz challenged Gunther's record Intercontinental reign at "
                      "Survivor Series: WarGames and lost."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Hosting",
        lead="Reality TV first, wrestling second, and hosting work in every era since.",
        rows=[
            dict(when="2001&ndash;05", title="The Real World and The Challenge", kind="TV",
                 desc="Back to New York in 2001, then five Challenge seasons with two wins. He "
                      "later hosted Challenge reunions, including Battle of the Exes in 2012."),
            dict(when="2013&ndash;18", title="The Marine films", kind="Film",
                 desc="Lead role as Jake Carter in The Marine 3 through The Marine 6. Also "
                      "Christmas Bounty (2013) and Santa's Little Helper (2015)."),
            dict(when="2018&ndash;22", title="Miz &amp; Mrs.", kind="TV",
                 desc="USA Network reality series with Maryse and their daughters, three seasons. "
                      "In 2023 he called a fourth season \"up in the air.\""),
            dict(when="2021", title="Dancing with the Stars", kind="TV",
                 desc="Season 30 with Witney Carson. Eliminated and placed 9th."),
            dict(when="2023&ndash;26", title="WWE hosting", kind="Host",
                 desc="WrestleMania 39, SummerSlam 2024 in Cleveland, and the 2026 Hall of Fame "
                      "ceremony with Michael Cole on April 17 in Las Vegas."),
            dict(when="2026&ndash;", title="American Gladiators", kind="Host",
                 desc="Host of the Prime Video reboot, which premiered April 17, 2026, with Rocsi "
                      "Diaz as co-host. Ten episodes in season 1."),
            dict(when="2008&ndash;", title="WWE video games", kind="Game",
                 desc="Debuted in WWE SmackDown vs. Raw 2009 and has appeared in every WWE game "
                      "since, through WWE 2K26."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records, with the counting rules that make them true.",
        stats=[
            ("8",  "IC title reigns"),
            ("2",  "Grand Slams"),
            ("71K", "WrestleMania XXVII crowd"),
        ],
        rows=[
            dict(name="Eight Intercontinental Championship reigns",
                 sub="July 23, 2012 to April 8, 2018, per Wikipedia's title history. This page does not "
                     "call eight a record; it did not verify the all-time count."),
            dict(name="First two-time Grand Slam champion",
                 sub="First completed at Raw 1000 in 2012. Completed again under the 2015 format "
                     "with the WWE Championship win on February 21, 2021."),
            dict(name="Main-evented WrestleMania as champion and left as champion",
                 sub="WrestleMania XXVII, April 3, 2011, over John Cena, with The Rock's help after "
                     "a restart."),
            dict(name="Two Money in the Bank cash-ins, two WWE Championships",
                 sub="On Randy Orton in 2010 and Drew McIntyre in 2021. Both cash-ins succeeded."),
            dict(name="Three titles at once",
                 sub="February 8, 2010: US Champion plus both halves of the unified tag titles. "
                     "Wikipedia records him as the first WWE wrestler to hold all three at once."),
            dict(name="No. 1 in the 2011 PWI 500",
                 sub="The year of the WrestleMania XXVII win. PWI also named him Most Hated that year."),
            dict(name="Tag titles with six partners",
                 sub="John Morrison (twice, in two lineages), Big Show, John Cena, Damien Mizdow, Shane "
                     "McMahon and R-Truth. Nine tag title reigns in all, counting each lineage separately."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. His 2025-26 losing "
                  "streak is disputed: Fightful counts 45 straight losses, WhatCulture about 32. Both "
                  "agree he has not won a singles match since February 5, 2024."),
    ),

    # ---------------------------------------------------------------- walk-out theme
    theme=dict(
        kicker="Entrance theme",
        since="WWE &middot; 2009",
        track="I Came to Play",
        artist="Downstait",
        meta="WWE Music &middot; 2009",
        note=("Miz wanted Hollywood Undead for his first big theme. WWE could not get the band, so "
              "the job went to Downstait, then unknown, and \"I Came to Play\" came out of it. He "
              "adopted it in 2009, the same year as the Skull Crushing Finale, and has used it on WWE "
              "television ever since."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=I+Came+to+Play+Downstait+The+Miz"),
            dict(svc="Fightful", sub="Miz on how he got the song",
                 href="https://www.fightful.com/wrestling-news/the-miz-says-he-initially-wanted-hollywood-undead-for-his-wwe-theme/"),
        ],
        lineage=[
            dict(date="2009", title="I Came to Play", who="Downstait &middot; Raw", now=True),
        ],
        foot=('Sources: <a href="https://www.fightful.com/wrestling-news/the-miz-says-he-initially-wanted-hollywood-undead-for-his-wwe-theme/" '
              'target="_blank" rel="noopener">Fightful, August 7, 2026</a> and '
              '<a href="https://en.wikipedia.org/wiki/The_Miz" target="_blank" rel="noopener">Wikipedia</a> for the 2009 date.'),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/the-miz"),
        dict(k="Wikipedia", v="Full biography", href=_SRC_W),
        dict(k="WWE.com", v="WrestleMania XXVII: Miz vs. Cena",
             href="https://www.wwe.com/shows/wrestlemania/27/miz-cena"),
        dict(k="WWE.com", v="Elimination Chamber 2021 cash-in",
             href="https://www.wwe.com/shows/eliminationchamber/2021/miz-cashes-in"),
        dict(k="Wikipedia", v="Awesome Truth", href="https://en.wikipedia.org/wiki/Awesome_Truth"),
        dict(k="Wikipedia", v="John Morrison and the Miz",
             href="https://en.wikipedia.org/wiki/John_Morrison_and_the_Miz"),
        dict(k="Fightful", v="On the losing streak, November 5, 2026",
             href="https://www.fightful.com/wrestling-news/337556-the-miz-losing-streak"),
        dict(k="Wrestling Inc", v="Kit Wilson on teaming with Miz, November 7, 2026",
             href="https://www.wrestlinginc.com/2306293/kit-wilson-discusses-working-miz-wwe/"),
        dict(k="Fightful", v="2026 Hall of Fame hosts",
             href="https://www.fightful.com/wrestling/the-miz-michael-cole-hosting-2026-wwe-hall-of-fame-ceremony"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/the-miz.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is The Miz still wrestling in 2026?",
            a="Yes. As of November 9, 2026 he is on <b>SmackDown</b>, teaming with Kit Wilson since "
              "March. They beat Fraxiom on the October 23 Main Event taping, aired October 28, with "
              "Wilson scoring the pin. Miz has not won a singles match since February 5, 2024. "
              "&ldquo;I still need a solo win,&rdquo; he told Z100 in November.",
            q_ld="Is The Miz still wrestling in 2026?",
            a_ld="Yes. As of November 9, 2026, The Miz is an active WWE wrestler on SmackDown, teaming "
                 "with Kit Wilson since March 2026. They beat Fraxiom on WWE Main Event, taped October "
                 "23 and aired October 28, 2026, ending a long losing streak. The Miz has not won a "
                 "singles match since February 5, 2024."),
        dict(
            q="How many times has The Miz been Intercontinental Champion?",
            a="<b>Eight.</b> From Christian at Raw 1000 in 2012, Wade Barrett at the WrestleMania 29 "
              "pre-show, the 2014 Battleground battle royal, Dolph Ziggler at Night of Champions "
              "2014, Zack Ryder in 2016, Ziggler again at SmackDown 900, Dean Ambrose at Extreme "
              "Rules 2017, and Roman Reigns at Raw 25 in 2018. The longest was 188 days in 2016.",
            q_ld="How many times has The Miz been Intercontinental Champion?",
            a_ld="The Miz has been WWE Intercontinental Champion eight times, between July 23, 2012 "
                 "and April 8, 2018. His longest reign was 188 days in 2016, and his eighth reign "
                 "began when he beat Roman Reigns at Raw 25 on January 22, 2018."),
        dict(
            q="Did The Miz really main event WrestleMania?",
            a="Yes. He defended the WWE Championship against John Cena in the main event of "
              "<b>WrestleMania XXVII</b> on April 3, 2011, at the Georgia Dome. The first finish was "
              "a double count-out. Host The Rock restarted it, hit Cena with a Rock Bottom, and Miz "
              "pinned Cena to retain.",
            q_ld="Did The Miz main event WrestleMania?",
            a_ld="Yes. The Miz retained the WWE Championship against John Cena in the main event of "
                 "WrestleMania XXVII on April 3, 2011 in Atlanta. After a double count-out, host The "
                 "Rock restarted the match and hit Cena with a Rock Bottom, and The Miz pinned Cena."),
        dict(
            q="How many times has The Miz been WWE Champion?",
            a="<b>Twice</b>, both by Money in the Bank cash-in. He cashed in on Randy Orton on Raw on "
              "November 22, 2010 and held it 160 days. He cashed in on Drew McIntyre at Elimination "
              "Chamber on February 21, 2021 and lost it to Bobby Lashley 8 days later.",
            q_ld="How many times has The Miz been WWE Champion?",
            a_ld="The Miz has been WWE Champion twice. He cashed in Money in the Bank on Randy Orton "
                 "on November 22, 2010 and held the title for 160 days, then cashed in on Drew "
                 "McIntyre at Elimination Chamber on February 21, 2021 and lost the title to Bobby "
                 "Lashley eight days later."),
        dict(
            q="Is The Miz a Grand Slam champion?",
            a="Twice, and he was the first to do it twice. The Raw 1000 Intercontinental win in 2012 "
              "completed his first Grand Slam and made him the 25th Triple Crown champion. The 2021 "
              "WWE Championship completed a second set under the format WWE adopted in 2015.",
            q_ld="Is The Miz a Grand Slam champion?",
            a_ld="Yes. The Miz completed WWE's Grand Slam at Raw 1000 in 2012, when he also became the "
                 "25th Triple Crown champion, and became the first two-time Grand Slam champion when "
                 "he won the WWE Championship on February 21, 2021."),
        dict(
            q="Was The Miz on The Real World and Tough Enough?",
            a="Both. He was a cast member of <i>The Real World: Back to New York</i> in 2001 and "
              "competed in five Challenge seasons, winning two. On Tough Enough in 2004 he reached "
              "the final and lost a boxing match to Daniel Puder at Armageddon. WWE signed him anyway.",
            q_ld="Was The Miz on The Real World and Tough Enough?",
            a_ld="Yes. The Miz was on The Real World: Back to New York in 2001 and five seasons of The "
                 "Challenge. He was runner-up on WWE Tough Enough in 2004, losing the final to Daniel "
                 "Puder at Armageddon on December 12, 2004, and then signed with WWE."),
        dict(
            q="Who is The Miz married to?",
            a="Former WWE Divas Champion <b>Maryse Ouellet</b>. They married on February 20, 2014 in "
              "the Bahamas and have two daughters, Monroe Sky (2018) and Madison Jade (2019). Their "
              "home life was the subject of USA Network's <i>Miz &amp; Mrs.</i> from 2018 to 2022.",
            q_ld="Who is The Miz married to?",
            a_ld="The Miz is married to Maryse Ouellet. They married on February 20, 2014 in the "
                 "Bahamas, have two daughters, Monroe Sky and Madison Jade, and starred in the USA "
                 "Network reality series Miz & Mrs. from 2018 to 2022."),
        dict(
            q="How long was The Miz's losing streak?",
            a="The count is disputed. Fightful puts it at <b>45 straight losses</b>, from August 26, "
              "2025 to October 23, 2026. WhatCulture counted about 32. Miz called it &ldquo;the "
              "longest losing streak that anyone in WWE history has ever been a part of,&rdquo; a "
              "claim this page has not verified.",
            q_ld="How long was The Miz's losing streak?",
            a_ld="Reports differ. Fightful counted 45 consecutive losses from August 26, 2025 to "
                 "October 23, 2026, while WhatCulture counted about 32. The streak ended when The Miz "
                 "and Kit Wilson beat Fraxiom on WWE Main Event, taped October 23, 2026."),
        dict(
            q="What is The Miz's entrance theme?",
            a="&ldquo;I Came to Play&rdquo; by Downstait, his theme since 2009. He has said he wanted "
              "Hollywood Undead first and got Downstait when WWE could not sign them.",
            q_ld="What is The Miz's entrance theme?",
            a_ld="The Miz's entrance theme is \"I Came to Play\" by Downstait, which he has used since "
                 "2009. He has said he originally wanted the band Hollywood Undead."),
        dict(
            q="What shows does The Miz host?",
            a="He hosts the Prime Video reboot of <b>American Gladiators</b>, which premiered April "
              "17, 2026. For WWE he hosted WrestleMania 39, SummerSlam 2024 and, with Michael Cole, "
              "the 2026 Hall of Fame ceremony. He also hosted USA Network's Cannonball in 2020.",
            q_ld="What shows does The Miz host?",
            a_ld="The Miz hosts American Gladiators on Prime Video, which premiered on April 17, 2026. "
                 "He also hosted WWE WrestleMania 39, SummerSlam 2024 and the 2026 WWE Hall of Fame "
                 "ceremony with Michael Cole, and the USA Network game show Cannonball in 2020."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Michael Gregory Mizanin"),
        dict(label="Born", value="October 8, 1980", sub="Parma, Ohio &middot; age 46"),
        dict(label="Billed from", value="Cleveland, Ohio",
             sub="also billed from Hollywood, California, and from Calgary as the early \"Calgary Kid\""),
        dict(label="Height", value="6&#8242;2&#8243;",
             sub="188 cm &middot; Wikipedia's billed figure; listings vary by source"),
        dict(label="Weight", value="221 lb", sub="100 kg &middot; billed"),
        dict(label="WWE debut", value="June 2, 2006", sub="as SmackDown host &middot; first match Sept 1, 2006 vs Tatanka"),
        dict(label="Trained by", value="Ultimate University", sub="UPW, plus Al Snow and Bill DeMott"),
        dict(label="Finisher", value="Skull Crushing Finale", sub="since 2009 &middot; figure-four learned from Ric Flair"),
        dict(label="Theme", value="I Came to Play", sub="Downstait &middot; since 2009"),
        dict(label="Latest win", value="October 23, 2026", sub="with Kit Wilson over Fraxiom, Main Event"),
        dict(label="Also known as", value="Mike Mizanin &middot; The A-Lister &middot; The Calgary Kid"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1980-10-08",
    bornplace="Parma, Ohio, USA",
    nationality="United States",
    alumni="Miami University",
    height_cm=188,
    weight_kg=100,
    ld=dict(
        alternateName=["Mike Mizanin", "Michael Gregory Mizanin", "Mike The Miz", "The A-Lister"],
        award=["WWE Championship (2 reigns, 2010-2011 and 2021)",
               "WWE Intercontinental Championship (8 reigns, 2012-2018)",
               "WWE United States Championship (2 reigns, 2009-2010)",
               "WWE Tag Team / World Tag Team Championship (5 reigns)",
               "World Tag Team Championship 1971-2010 (2 reigns)",
               "WWE SmackDown Tag Team Championship (2 reigns)",
               "Money in the Bank (2010, 2020)",
               "WWE Triple Crown Champion (25th)",
               "First two-time WWE Grand Slam Champion",
               "Pro Wrestling Illustrated PWI 500 No. 1 (2011)"],
        knowsAbout=["Professional wrestling", "WWE", "Reality television", "Television hosting"],
        description="The Miz (Michael Gregory Mizanin, born October 8, 1980 in Parma, Ohio) is an "
                    "American professional wrestler and television host signed to WWE. A former "
                    "Real World cast member and Tough Enough runner-up, he is a two-time WWE "
                    "Champion, an eight-time Intercontinental Champion and the first two-time Grand "
                    "Slam champion, and he retained the WWE Championship against John Cena in the "
                    "main event of WrestleMania XXVII in 2011. As of November 2026 he wrestles on "
                    "SmackDown with Kit Wilson and hosts American Gladiators on Prime Video.",
        sameAs=["https://en.wikipedia.org/wiki/The_Miz",
                "https://www.wwe.com/superstars/the-miz"],
    ),
)
