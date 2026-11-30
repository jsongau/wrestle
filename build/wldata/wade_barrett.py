# -*- coding: utf-8 -*-
"""Wade Barrett - dossier data.

Compiled November 30, 2026, from data/wade-barrett.md (every fact there carries
a URL). New page, nothing harvested. Stuart Bennett is active as a WWE
commentator: on the November 6, 2026 SmackDown he opened the broadcast with Joe
Tessitore. The "now" fields describe that role.

Deliberate omissions:
  * No career win-loss total. The table is a highlight set of dated bouts with a
    sourced result.
  * Out of the table: Bragging Rights 2010 against Randy Orton (the two opened
    sources disagree on who won by DQ), the 2008 FCW tag title win (opponents
    not stated), Money in the Bank 2013 (no sourced date), the 2014 IC
    tournament final over Rob Van Dam (no date), and the 2011 Elimination
    Chamber (sources disagree on which chamber).
  * No Signature section. No star rating for any Barrett match was verified.
  * No walk-out band. Wikipedia says he got a custom theme in April 2010 but
    no title or artist was confirmed.
  * WWE.com profile not opened (fetch blocked), so billed height and weight
    rest on Wikipedia.
  * The OVW tournament with Paul Burchill is not counted as a title reign.
  * Slot 5 is "factions": The Empire, The Nexus, The Corre, The League of
    Nations. The site's /factions/the-new-nexus/ page covers what came after
    his exile and says so; it is linked from the reference list.
"""

ROWS = [
    dict(result="W", date="2010-07-19", promo="WWE",
         event="Raw", opponent="Mark Henry",
         stip="Singles Raw debut", title=""),
    dict(result="L", date="2010-08-15", promo="WWE", type="tag", landmark=True,
         event="SummerSlam 2010", opponent="Team WWE",
         stip="7-on-7 elimination, The Nexus; last man, submitted to John Cena's STF", title=""),
    dict(result="L", date="2010-09-19", promo="WWE",
         event="Night of Champions 2010", opponent="Randy Orton",
         stip="Six-pack challenge; eliminated Cena, then eliminated by Orton, who won",
         title="WWE Championship"),
    dict(result="W", date="2010-10-03", promo="WWE", landmark=True,
         event="Hell in a Cell 2010", opponent="John Cena",
         stip="Singles; Cena forced to join The Nexus", title=""),
    dict(result="L", date="2010-11-21", promo="WWE", landmark=True,
         event="Survivor Series 2010", opponent="Randy Orton",
         stip="Title challenge, Cena as special referee; Cena fired in the storyline",
         title="WWE Championship"),
    dict(result="L", date="2010-12-19", promo="WWE",
         event="TLC 2010", opponent="John Cena",
         stip="Chairs match", title=""),
    dict(result="W", date="2011-03-25", promo="WWE", landmark=True,
         event="SmackDown", opponent="Kofi Kingston",
         stip="Title change (taping date)", title="Intercontinental Championship"),
    dict(result="L", date="2011-04-03", promo="WWE", type="tag",
         event="WrestleMania XXVII", opponent="Big Show, Kane, Santino Marella & Kofi Kingston",
         stip="Eight-man tag, The Corre", title=""),
    dict(result="L", date="2011-06-19", promo="WWE",
         event="Capitol Punishment 2011", opponent="Ezekiel Jackson",
         stip="Title change", title="Intercontinental Championship"),
    dict(result="L", date="2012-01-29", promo="WWE",
         event="Royal Rumble 2012", opponent="Royal Rumble field",
         stip="Eliminated Road Dogg; eliminated by Randy Orton", title=""),
    dict(result="L", date="2012-02-19", promo="WWE",
         event="Elimination Chamber 2012", opponent="Daniel Bryan",
         stip="SmackDown Elimination Chamber; eliminated by Santino Marella, Bryan retained",
         title="World Heavyweight title (2002–2013 lineage)"),
    dict(result="W", date="2012-12-31", promo="WWE",
         event="Raw", opponent="Kofi Kingston",
         stip="Title change", title="Intercontinental Championship"),
    dict(result="L", date="2013-04-07", promo="WWE",
         event="WrestleMania 29 pre-show", opponent="The Miz",
         stip="Title change", title="Intercontinental Championship"),
    dict(result="W", date="2013-04-08", promo="WWE",
         event="Raw", opponent="The Miz",
         stip="Title change, the next night", title="Intercontinental Championship"),
    dict(result="L", date="2013-06-16", promo="WWE",
         event="Payback 2013", opponent="Curtis Axel & The Miz",
         stip="Triple threat, Axel won the title", title="Intercontinental Championship"),
    dict(result="W", date="2014-05-04", promo="WWE", landmark=True,
         event="Extreme Rules 2014", opponent="Big E",
         stip="Title change, as Bad News Barrett", title="Intercontinental Championship"),
    dict(result="W", date="2015-01-05", promo="WWE",
         event="Raw", opponent="Dolph Ziggler",
         stip="Two out of three falls, title change", title="Intercontinental Championship"),
    dict(result="L", date="2015-03-29", promo="WWE",
         event="WrestleMania 31", opponent="Daniel Bryan",
         stip="Seven-man ladder match, title change", title="Intercontinental Championship"),
    dict(result="W", date="2015-04-28", promo="WWE",
         event="King of the Ring 2015", opponent="R-Truth",
         stip="Tournament semifinal", title=""),
    dict(result="W", date="2015-04-28", promo="WWE", landmark=True,
         event="King of the Ring 2015", opponent="Neville",
         stip="Tournament final, all-British; becomes King Barrett", title=""),
]

DATA = dict(
    slug="wade-barrett",
    name="Wade Barrett",
    realname="Stuart Alexander Bennett",
    epithet="Bad News",
    hook="The Nexus, Five IC Titles &amp; the Commentary Desk",
    art="wade-barrett",

    meta_desc=("Wade Barrett: NXT season one winner, leader of The Nexus in 2010, five-time "
               "Intercontinental Champion, Bad News Barrett, King of the Ring 2015, and now a "
               "SmackDown commentator. Sourced record and career."),
    og_desc=("A marine biology graduate and former bare-knuckle boxer from Lancashire who led The "
             "Nexus against John Cena, won five Intercontinental titles and became King Barrett."),
    tw_desc="Wade Barrett led The Nexus, won five IC titles and now calls SmackDown.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2004",
    height_imp="6&#8242;7&#8243;",
    weight_lb="246",
    world_titles="",
    vitals_tagline="Bad News Barrett",
    support_note="Commentary &middot; Film",
    sp_items=[
        dict(ic="NXT", title="NXT commentary deal", sub="WWE.com, 2020", tag="Read",
             href="https://www.wwe.com/shows/wwenxt/article/wade-barrett-officially-signs-nxt-commentary"),
        dict(ic="KOTR", title="King of the Ring 2015", sub="WWE.com results", tag="Read",
             href="https://wwe.com/shows/kingofthering/2015-04-28/wwe-king-of-the-ring-live-results"),
        dict(ic="WM", title="WrestleMania 31 ladder match", sub="WWE.com", tag="Watch",
             href="https://www.wwe.com/shows/wrestlemania/31/intercontinental-championship-ladder-match"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="5&times; Intercontinental Champion &middot; NXT season one winner &middot; King of the Ring 2015",
    hero_tag="Penwortham, Lancashire &middot; billed from Preston and Manchester &middot; <em>UK independents "
             "&middot; FCW &middot; NXT &middot; WWE &middot; 2004&ndash;2016 in the ring</em>",
    now_label="NOW",
    now_bold="SmackDown commentator with Joe Tessitore",
    now_tail=(" &middot; on the call for the November 6, 2026 SmackDown; back on SmackDown since "
              "January 5, 2026"),
    hstats=[
        dict(value="5",    x=True,  label="Intercontinental Titles"),
        dict(value="2010", x=False, label="NXT Season One Winner"),
        dict(value="2015", x=False, label="King of the Ring"),
        dict(value="2020", x=False, label="Back in WWE on Commentary"),
    ],
    ghost_link="From bare-knuckle fights in Budapest to the SmackDown announce desk",
    vlabel="Est. 2004 &middot; Preston, England",
    mono="WB",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Wade Barrett</b> won the first season of NXT on June 1, 2010. Six days later he led the "
        "season&rsquo;s rookies in an attack on Raw. That group became The Nexus, and "
        "Barrett spent the rest of 2010 at war with John Cena. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5</span>'
        '<span class="pull-cap">Intercontinental Championship reigns, 2011 to 2015</span></span>'
        "He beat Cena at Hell in a Cell on October 3, 2010, which forced Cena to join The Nexus. He "
        "challenged Randy Orton for the WWE Championship at Survivor Series with Cena as the referee.",

        "He was born Stuart Alexander Bennett in Penwortham, Lancashire, on August 10, 1980. He grew "
        "up in Preston and moved to Wales at six. He earned a marine biology degree at the "
        "University of Liverpool. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">6&#8242;7&#8243;</span>'
        '<span class="pull-cap">billed height, 246 lb</span></span>'
        "In his early twenties he fought bare-knuckle in Liverpool and around Europe, including a "
        "Budapest bout billed as The Battle of Buda. Wikipedia says his finisher Wasteland is named "
        "after the site of many of those fights.",

        "Trained by Al Snow and Jon Ritchie, he debuted as Stu Sanders in June 2004. WWE signed him "
        "in October 2007. In FCW he won the Florida tag titles with Drew McIntyre as The Empire, and "
        "he became Wade Barrett in August 2009. "
        '<span class="pull pull--q" aria-hidden="true"><span class="pull-quote">&ldquo;A complete '
        'non-story. The end.&rdquo; Barrett on a 2025 commentary report</span></span>'
        "After CM Punk took The Nexus from him on January 3, 2011, he formed The Corre on SmackDown "
        "with Ezekiel Jackson, Justin Gabriel and Heath Slater.",

        "His five Intercontinental reigns came between March 2011 and March 2015. He returned on "
        "December 2, 2013 as Bad News Barrett. His fourth reign, won from Big E at Extreme Rules "
        "2014, ended when injury forced him to vacate it. He won the King of the Ring on April 28, "
        "2015, beating Neville in the final. As King Barrett he joined Sheamus, Alberto Del Rio and "
        "Rusev in the League of Nations.",

        "WWE announced his release on May 6, 2016, by early agreement. He acted, ran WhatCulture "
        "Pro Wrestling as general manager, and called NWA shows. He came back to WWE as an NXT "
        "commentator on August 26, 2020, moved to SmackDown in October 2022, and called his first "
        "WrestleMania at WrestleMania 41. As of November 2026 he calls SmackDown with Joe Tessitore.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE"],
        promo_labels={"WWE": "WWE"},
        stats=[
            ("5&times;", "Intercontinental"),
            ("9",        "IC title matches listed"),
            ("2015",     "King of the Ring"),
            ("2",        "WWE title challenges"),
            ("3",        "WrestleMania-card matches"),
            ("2016",     "Release"),
        ],
        lead=("Twenty documented bouts from 2010 to 2015, a highlight subset and not a career count. "
              "No career win&ndash;loss total is published because none was verified. The Bragging "
              "Rights 2010 match with Randy Orton is left out because sources disagree on the result. "
              "Filter by match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("5&times;", "Intercontinental"),
            ("1&times;", "FCW Florida Tag"),
            ("2010",     "NXT season one"),
            ("2015",     "King of the Ring"),
        ],
        lead=("Five Intercontinental reigns, two tournaments and an NXT season. Dates follow the "
              "dated title changes; the 2011 win was taped on March 25."),
        rows=[
            dict(ic="IC", name="Intercontinental Championship", count="5",
                 sub="<b>2011</b> from Kofi Kingston, lost to Ezekiel Jackson at Capitol Punishment "
                     "&middot; <b>2012</b> from Kingston, lost to The Miz at WrestleMania 29 &middot; "
                     "<b>2013</b> from The Miz, lost to Curtis Axel at Payback &middot; <b>2014</b> from "
                     "Big E at Extreme Rules, vacated June 30 &middot; <b>2015</b> from Dolph Ziggler, "
                     "lost in the WrestleMania 31 ladder match"),
            dict(ic="K", name="King of the Ring", count="1",
                 sub="April 28, 2015: beat R-Truth, then Neville in the final"),
            dict(ic="NXT", name="NXT season one winner", count="1",
                 sub="June 1, 2010, over Justin Gabriel and David Otunga in the finale"),
            dict(ic="T", name="FCW Florida Tag Team Championship", count="1",
                 sub="With Drew McIntyre as The Empire, May 6 to July 17, 2008"),
            dict(ic="1C", name="Intercontinental No. 1 contender tournament", count="1",
                 sub="2014, beat Rob Van Dam in the final"),
            dict(ic="UK", name="Dropkixx IWC Heavyweight Championship", count="1",
                 sub="June 2005, from Danny Beckwith"),
            dict(ic="PWI", name="PWI awards", count="2",
                 sub="Feud of the Year 2010 (The Nexus vs WWE) &middot; Most Hated Wrestler 2010 "
                     "&middot; No. 19 in the PWI 500, 2011"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He led two invasions and joined a third.",
        cards=[
            dict(era="FCW &middot; 2008",
                 name="The Empire",
                 members="Wade Barrett &middot; Drew McIntyre",
                 desc="Florida Championship Wrestling tag champions from May 6 to July 17, 2008."),
            dict(era="2010&ndash;2011",
                 name="The Nexus",
                 members="Barrett (leader), Daniel Bryan, Darren Young, David Otunga, Heath Slater, "
                         "Justin Gabriel, Michael Tarver, Skip Sheffield",
                 desc="NXT season one&rsquo;s rookies, debuting on Raw on June 7, 2010. PWI Feud of the "
                      "Year. CM Punk took over on January 3, 2011 and renamed it The New Nexus."),
            dict(era="2011",
                 name="The Corre",
                 members="Barrett &middot; Ezekiel Jackson &middot; Justin Gabriel &middot; Heath Slater",
                 desc="Formed on SmackDown in January 2011. Lost an eight-man tag at WrestleMania "
                      "XXVII on April 3, 2011."),
            dict(era="2015&ndash;2016",
                 name="The League of Nations",
                 members="Sheamus &middot; Alberto Del Rio &middot; Rusev &middot; King Barrett",
                 desc="Formed on Raw on November 30, 2015 and ended in April 2016."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Five names across two decades.",
        cards=[
            dict(mono="SS", era="2004&ndash;2009", name="Stu Sanders",
                 desc="His first ring name, from a 30-man battle royal in June 2004."),
            dict(mono="WB", era="2009&ndash;2013", name="Wade Barrett",
                 desc="Renamed in FCW in August 2009. NXT winner, Nexus leader, Corre founder."),
            dict(mono="BN", era="2013&ndash;2015", name="Bad News Barrett",
                 desc="Returned under this name on December 2, 2013. Won the IC title at Extreme Rules "
                      "2014."),
            dict(mono="KB", era="2015&ndash;2016", name="King Barrett",
                 desc="Crowned after the King of the Ring final on April 28, 2015. Later in the "
                      "League of Nations."),
            dict(mono="MIC", era="2019&ndash;now", name="Stu Bennett, broadcaster",
                 desc="NWA from December 2019; back in WWE as Wade Barrett on NXT commentary from "
                      "August 26, 2020; on SmackDown in 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Preston to Liverpool to the main event, and on to the announce desk.",
        rows=[
            dict(year="1980", title="Born in Penwortham", desc="August 10, as Stuart Alexander Bennett."),
            dict(year="2004", title="Debut", desc="June, as Stu Sanders."),
            dict(year="2007", title="WWE contract", desc="Developmental deal in October."),
            dict(year="2008", title="The Empire", desc="FCW tag champion with Drew McIntyre, May 6 to July 17."),
            dict(year="2009", title="Wade Barrett", desc="FCW commentator in February; renamed in August."),
            dict(year="2010", title="NXT, then The Nexus", desc="Wins NXT season one June 1. Leads the Raw attack June 7. Beats Cena at Hell in a Cell October 3."),
            dict(year="2011", title="The Corre and IC gold", desc="Exiled from The Nexus January 3. Intercontinental Champion March 25 to June 19."),
            dict(year="2012", title="Second IC reign", desc="Beats Kofi Kingston on Raw, December 31."),
            dict(year="2013", title="Bad News", desc="Trades the IC title with The Miz April 7 and 8; loses it at Payback June 16. Returns as Bad News Barrett December 2."),
            dict(year="2014", title="Fourth IC reign", desc="Beats Big E at Extreme Rules May 4; vacates June 30 through injury."),
            dict(year="2015", title="King Barrett", desc="Fifth IC reign from January 5. WrestleMania 31 ladder match March 29. King of the Ring April 28. League of Nations from November 30."),
            dict(year="2016", title="Release", desc="Last WWE appearance April 4; release announced May 6."),
            dict(year="2018", title="Acting and WOS", desc="I Am Vengeance; World of Sport Wrestling executive and commentator."),
            dict(year="2019", title="NWA", desc="Colour commentary from December."),
            dict(year="2020", title="Back in WWE", desc="NXT commentary from August 26."),
            dict(year="2022", title="SmackDown", desc="Joins Michael Cole on October 6."),
            dict(year="2023", title="Raw", desc="Moves to Raw on August 5."),
            dict(year="2024", title="Back to SmackDown", desc="With Corey Graves after Pat McAfee takes the Raw seat on January 29."),
            dict(year="2026", title="SmackDown with Tessitore", desc="From January 5; on the call November 6."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The face of the company, the champion, and the men who traded his belt.",
        cards=[
            dict(name="John Cena",
                 desc="The Nexus storyline of 2010: Cena submitted Barrett at SummerSlam, lost to him "
                      "at Hell in a Cell, and beat him in a chairs match at TLC."),
            dict(name="Randy Orton",
                 desc="Won the WWE Championship in the 2010 Night of Champions six-pack that Barrett was "
                      "in, retained it against him at Survivor Series, and eliminated him from the 2012 "
                      "Royal Rumble."),
            dict(name="Kofi Kingston",
                 desc="Lost the Intercontinental title to Barrett in 2011 and again on Raw on "
                      "December 31, 2012."),
            dict(name="The Miz",
                 desc="Took the IC title at the WrestleMania 29 pre-show on April 7, 2013 and lost it "
                      "back on Raw the next night."),
            dict(name="CM Punk",
                 desc="Took The Nexus away from him on Raw on January 3, 2011."),
            dict(name="Dolph Ziggler",
                 desc="Lost the IC title to Barrett in two out of three falls on Raw, January 5, 2015."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Film",
        lead="Action films, a reality guest spot, and two acting awards.",
        rows=[
            dict(when="2013", title="Dead Man Down", kind="Film", desc="Kilroy, credited as Wade Barrett."),
            dict(when="2015", title="Total Divas", kind="TV", desc="Guest, as himself."),
            dict(when="2016", title="Eliminators", kind="Film", desc="George &ldquo;Bishop&rdquo; Edwards."),
            dict(when="2017", title="Fanged Up", kind="Film", desc="Viktor."),
            dict(when="2018", title="I Am Vengeance", kind="Film",
                 desc="John Gold, credited as Stuart Bennett. Best Actor at the Urban Action Showcase."),
            dict(when="2020", title="I Am Vengeance: Retaliation", kind="Film",
                 desc="John Gold again. Shared a British Film Festival stunt-acting award with Vinnie Jones."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("5",    "IC reigns"),
            ("2010", "NXT winner"),
            ("No. 19", "PWI 500, 2011"),
        ],
        rows=[
            dict(name="First winner of NXT",
                 sub="Season one, June 1, 2010, over Justin Gabriel and David Otunga."),
            dict(name="Beat John Cena at Hell in a Cell",
                 sub="October 3, 2010. The stipulation forced Cena into The Nexus."),
            dict(name="Five Intercontinental Championship reigns",
                 sub="From March 25, 2011 to March 29, 2015."),
            dict(name="King of the Ring 2015",
                 sub="Beat R-Truth and Neville on April 28, 2015."),
            dict(name="PWI Feud of the Year and Most Hated, 2010",
                 sub="Both for The Nexus."),
            dict(name="Called WrestleMania 41",
                 sub="His first WrestleMania as a commentator, alongside Michael Cole and Pat McAfee."),
        ],
        footnote=("Wikipedia also lists one Slammy Award without a year. It is not printed as a dated "
                  "fact above."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Wade_Barrett"),
        dict(k="Wikipedia", v="The Nexus", href="https://en.wikipedia.org/wiki/The_Nexus_(professional_wrestling)"),
        dict(k="Wrestle Lore", v="The New Nexus, the 2011 group after his exile", href="/factions/the-new-nexus/"),
        dict(k="WWE.com", v="King of the Ring 2015 results",
             href="https://wwe.com/shows/kingofthering/2015-04-28/wwe-king-of-the-ring-live-results"),
        dict(k="WWE.com", v="NXT commentary signing, 2020",
             href="https://www.wwe.com/shows/wwenxt/article/wade-barrett-officially-signs-nxt-commentary"),
        dict(k="Sports Illustrated", v="2025 commentary report and his reply",
             href="https://www.si.com/fannation/wrestling/wwe/latest-wwe-commentary-reshuffle-reportedly-ends-wade-barrett-run-on-main-roster"),
        dict(k="Wrestling Inc.", v="SmackDown, November 6, 2026",
             href="https://wrestlinginc.com/2309607/wwe-smackdown-november-6-2026-results/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/wade-barrett.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Wade Barrett doing now?",
            a="He is a WWE commentator. He calls SmackDown with Joe Tessitore and opened the "
              "November 6, 2026 broadcast with him.",
            q_ld="Is Wade Barrett still a WWE commentator?",
            a_ld="Yes. As of November 2026 Wade Barrett calls WWE SmackDown with Joe Tessitore."),
        dict(
            q="Who was in The Nexus?",
            a="Wade Barrett as leader, with Daniel Bryan, Darren Young, David Otunga, Heath Slater, "
              "Justin Gabriel, Michael Tarver and Skip Sheffield. They debuted on Raw on June 7, 2010.",
            q_ld="Who were the original members of The Nexus?",
            a_ld="The Nexus debuted on June 7, 2010, led by Wade Barrett with Daniel Bryan, Darren Young, "
                 "David Otunga, Heath Slater, Justin Gabriel, Michael Tarver and Skip Sheffield."),
        dict(
            q="How many times was Wade Barrett Intercontinental Champion?",
            a="Five, between March 2011 and March 2015. He won it from Kofi Kingston twice, The Miz, "
              "Big E and Dolph Ziggler.",
            q_ld="How many times did Wade Barrett win the Intercontinental Championship?",
            a_ld="Wade Barrett won the WWE Intercontinental Championship five times between 2011 and 2015."),
        dict(
            q="Did Wade Barrett win NXT?",
            a="Yes. He won the first season of NXT on June 1, 2010, ahead of Justin Gabriel and David "
              "Otunga in the finale.",
            q_ld="Who won the first season of WWE NXT?",
            a_ld="Wade Barrett won the first season of WWE NXT on June 1, 2010."),
        dict(
            q="When did Wade Barrett win King of the Ring?",
            a="April 28, 2015. He beat R-Truth and then Neville in the final and became King Barrett.",
            q_ld="When did Wade Barrett win King of the Ring?",
            a_ld="Wade Barrett won the 2015 King of the Ring tournament on April 28, 2015, beating "
                 "Neville in the final."),
        dict(
            q="Did Wade Barrett beat John Cena?",
            a="Yes, at Hell in a Cell on October 3, 2010. The win forced Cena to join The Nexus. Cena "
              "beat him at SummerSlam and in a chairs match at TLC.",
            q_ld="When did Wade Barrett beat John Cena?",
            a_ld="Wade Barrett beat John Cena at Hell in a Cell on October 3, 2010, forcing Cena to join "
                 "The Nexus."),
        dict(
            q="Why did Wade Barrett leave WWE in 2016?",
            a="WWE announced his release on May 6, 2016, agreed early. He cited creative burnout and a "
              "grueling schedule.",
            q_ld="When did Wade Barrett leave WWE?",
            a_ld="WWE announced Wade Barrett's release on May 6, 2016. He returned in 2020 as an NXT "
                 "commentator."),
        dict(
            q="What is Wade Barrett's real name?",
            a="Stuart Alexander Bennett. He was born in Penwortham, Lancashire, on August 10, 1980.",
            q_ld="What is Wade Barrett's real name?",
            a_ld="Wade Barrett's real name is Stuart Alexander Bennett. He was born on August 10, 1980."),
        dict(
            q="Was Wade Barrett a bare-knuckle boxer?",
            a="Yes. In his early twenties he fought bare-knuckle in Liverpool and across Europe, "
              "including a Budapest fight billed as The Battle of Buda.",
            q_ld="Did Wade Barrett fight bare-knuckle?",
            a_ld="Yes. Wade Barrett fought bare-knuckle in Liverpool and across Europe in his early "
                 "twenties before becoming a wrestler."),
        dict(
            q="What was The Corre?",
            a="Barrett's SmackDown group after his Nexus exile, formed in January 2011 with Ezekiel "
              "Jackson, Justin Gabriel and Heath Slater.",
            q_ld="Who was in The Corre in WWE?",
            a_ld="The Corre was Wade Barrett, Ezekiel Jackson, Justin Gabriel and Heath Slater, formed on "
                 "SmackDown in January 2011."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Stuart Alexander Bennett"),
        dict(label="Born", value="August 10, 1980", sub="Penwortham, Lancashire, England"),
        dict(label="Billed from", value="Preston &middot; Manchester", sub="per Wikipedia"),
        dict(label="Height", value="6&#8242;7&#8243;", sub="201 cm &middot; as billed"),
        dict(label="Weight", value="246 lb", sub="112 kg &middot; as billed"),
        dict(label="Trained by", value="Al Snow &middot; Jon Ritchie"),
        dict(label="Debut", value="June 2004", sub="as Stu Sanders"),
        dict(label="Education", value="Marine biology", sub="University of Liverpool"),
        dict(label="Signature", value="Wasteland &middot; big boot", sub="per Wikipedia"),
        dict(label="Factions", value="The Nexus &middot; The Corre &middot; League of Nations"),
        dict(label="Role", value="SmackDown commentator", sub="with Joe Tessitore, November 2026"),
        dict(label="Also known as", value="Bad News Barrett &middot; King Barrett &middot; Stu Bennett"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1980-08-10",
    bornplace="Penwortham, Lancashire, England",
    nationality="United Kingdom",
    height_cm=201,
    weight_kg=112,
    ld=dict(
        alternateName=["Stu Bennett", "Stuart Bennett", "Bad News Barrett", "King Barrett",
                       "Stu Sanders"],
        award=["WWE Intercontinental Championship (5 reigns, 2011-2015)",
               "King of the Ring (2015)",
               "WWE NXT season one winner (2010)",
               "FCW Florida Tag Team Championship (with Drew McIntyre, 2008)",
               "PWI Feud of the Year (2010, The Nexus vs WWE)",
               "PWI Most Hated Wrestler of the Year (2010)"],
        knowsAbout=["Professional wrestling", "WWE", "Sports commentary", "Acting"],
        description="Wade Barrett (Stuart Alexander Bennett) is an English professional wrestler, actor "
                    "and commentator from Lancashire. He won the first season of NXT in 2010, led The "
                    "Nexus, held the WWE Intercontinental Championship five times and won the 2015 King "
                    "of the Ring. Since 2020 he has worked as a WWE commentator and calls SmackDown with "
                    "Joe Tessitore.",
        sameAs=["https://en.wikipedia.org/wiki/Wade_Barrett"],
    ),
)
