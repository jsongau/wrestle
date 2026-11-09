# -*- coding: utf-8 -*-
"""Big Show (Paul Wight) - dossier data.

Compiled November 9, 2026 from data/big-show.md (every fact there carries a URL).
Sources opened for this build: Wikipedia (Big Show, WCW World Heavyweight and
Tag Team champion lists, Hardcore champion list, The Big Show Show, WrestleDream
2026, AEW Collision), WWE.com (profile, WrestleMania 31 battle royal, Brand New
Sin feature, 2018 Hall of Fame), Sports Illustrated, Fox Sports, Fightful, F4W,
Wrestling News Source, Cultaholic, Last Word on Sports, KB Wrestling Reviews,
News4JAX and WhatCulture.

The old page (~605 words) was harvested and checked line by line. It was wrong
on most numbers: five WWF/WWE title reigns (two), World Heavyweight reigns in
2006 and 2009 (2011 and 2012), the ECW title in 2008 (2006), two US titles (one),
a 2021 Hall of Fame induction (he has never been inducted), a Survivor Series
2002 loss to Brock Lesnar (he won the title), a "No Mercy 2012" title win over
John Cena (it was Hell in a Cell 2012 over Sheamus), a 498-287-12 record and a
method breakdown with no source. All of it is corrected or dropped.

Status as of 2026-11-09: AEW commentator on Collision, contract extended in
May 2026, last match November 15, 2023. No activity is invented.

The ECW title rows say "ECW Championship (WWE brand)" on purpose. The site's
/titles/ecw-world-championship/ page covers the original 1992-2001 belt and says
WWE's 2006-2010 revival title is a different championship, so the reign is
never linked there. A first prose mention of ECW auto-links /promotions/ecw/,
which does describe the 2006-2010 WWE brand.

Deliberate omissions:
  * No career win-loss total: none verified.
  * No pulse section and no X / Instagram links: no handle was verified.
  * No Spotify id in the walk-out band: links only, no guessed track id.
  * Signature cards carry no star ratings: no Observer grade was verified for
    any of them, so each shows a dash.
"""

ROWS = [
    # ------------------------------------------------------------ WCW
    dict(result="W", date="1995-10-29", promo="WCW", landmark=True,
         event="Halloween Havoc, Detroit", opponent="Hulk Hogan",
         stip="His first match. Wins by disqualification under a contract clause; stripped 8 days later",
         title="WCW World Heavyweight Championship"),
    dict(result="L", date="1995-11-26", promo="WCW", type="tag",
         event="World War 3", opponent="Three-ring battle royal field",
         stip="One of the final six; Randy Savage wins", title=""),
    dict(result="W", date="1996-04-22", promo="WCW", landmark=True,
         event="Nitro, Albany, Georgia", opponent="Ric Flair",
         stip="Singles, aired April 29. His first full reign",
         title="WCW World Heavyweight Championship"),
    dict(result="L", date="1996-08-10", promo="WCW",
         event="Hog Wild, Sturgis", opponent="Hulk Hogan",
         stip="Singles. Hollywood Hogan ends the 110-day reign",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="1996-11-24", promo="WCW", type="tag",
         event="World War 3", opponent="Three-ring battle royal field",
         stip="Wins the battle royal", title=""),
    dict(result="W", date="1997-02-23", promo="WCW", type="tag",
         event="SuperBrawl VII, Daly City", opponent="The Outsiders",
         stip="With Lex Luger. Belts returned the next night because Luger was not cleared",
         title="WCW World Tag Team Championship"),
    dict(result="W", date="1998-05-17", promo="WCW", type="tag",
         event="Slamboree, Worcester", opponent="Scott Hall & Kevin Nash",
         stip="With Sting. Hall hits Nash with a belt and the Outsiders split",
         title="WCW World Tag Team Championship"),
    dict(result="W", date="1998-07-20", promo="WCW", type="tag",
         event="Nitro, Salt Lake City", opponent="Sting & Kevin Nash",
         stip="With Scott Hall. A third WCW tag reign",
         title="WCW World Tag Team Championship"),
    dict(result="L", date="1998-10-12", promo="WCW",
         event="Nitro", opponent="Goldberg",
         stip="No disqualification", title=""),
    dict(result="L", date="1998-10-25", promo="WCW", type="tag",
         event="Halloween Havoc, Las Vegas", opponent="Rick Steiner & Buff Bagwell",
         stip="With Scott Steiner standing in for the injured Hall",
         title="WCW World Tag Team Championship"),
    # ------------------------------------------------------------ WWF / WWE
    dict(result="L", date="1999-03-28", promo="WWE",
         event="WrestleMania XV", opponent="Mankind",
         stip="Disqualification. The winner refereed the main event", title=""),
    dict(result="W", date="1999-08-22", promo="WWE", type="tag",
         event="SummerSlam", opponent="Kane & X-Pac",
         stip="With The Undertaker", title="WWF Tag Team Championship"),
    dict(result="W", date="1999-11-14", promo="WWE", type="tag", landmark=True,
         event="Survivor Series", opponent="Triple H & The Rock",
         stip="Triple threat. Replaces the injured Steve Austin and wins nine months after his debut",
         title="WWF Championship"),
    dict(result="L", date="2000-01-03", promo="WWE",
         event="Raw", opponent="Triple H",
         stip="Singles. The first WWF reign ends", title="WWF Championship"),
    dict(result="L", date="2000-04-02", promo="WWE", type="tag",
         event="WrestleMania 2000", opponent="Triple H, The Rock & Mick Foley",
         stip="Fatal four-way elimination; he goes out first", title="WWF Championship"),
    dict(result="W", date="2001-02-25", promo="WWE",
         event="No Way Out", opponent="Raven",
         stip="Hardcore. The first of three Hardcore reigns", title="WWF Hardcore Championship"),
    dict(result="W", date="2002-11-17", promo="WWE", landmark=True,
         event="Survivor Series, New York", opponent="Brock Lesnar",
         stip="Singles. Paul Heyman turns on Lesnar", title="WWE Championship"),
    dict(result="L", date="2002-12-15", promo="WWE",
         event="Armageddon", opponent="Kurt Angle",
         stip="Singles. The second WWE reign ends", title="WWE Championship"),
    dict(result="L", date="2003-03-30", promo="WWE", type="tag",
         event="WrestleMania XIX", opponent="The Undertaker",
         stip="Handicap, with A-Train", title=""),
    dict(result="W", date="2003-10-19", promo="WWE",
         event="No Mercy", opponent="Eddie Guerrero",
         stip="Singles", title="WWE United States Championship"),
    dict(result="L", date="2004-03-14", promo="WWE",
         event="WrestleMania XX", opponent="John Cena",
         stip="Singles. Cena's first WWE title", title="WWE United States Championship"),
    dict(result="L", date="2005-04-03", promo="WWE",
         event="WrestleMania 21", opponent="Akebono",
         stip="Sumo match", title=""),
    dict(result="W", date="2005-11-01", promo="WWE", type="tag",
         event="Taboo Tuesday", opponent="Lance Cade & Trevor Murdoch",
         stip="With Kane", title="World Tag Team Championship"),
    dict(result="W", date="2006-07-04", promo="WWE", landmark=True,
         event="ECW on Sci Fi", opponent="Rob Van Dam",
         stip="Extreme rules. Paul Heyman turns on Van Dam",
         title="ECW Championship (WWE brand)"),
    dict(result="L", date="2006-12-03", promo="WWE", type="tag",
         event="December to Dismember", opponent="Bobby Lashley and four others",
         stip="Six-man extreme elimination chamber match. Lashley wins the title",
         title="ECW Championship (WWE brand)"),
    dict(result="L", date="2008-03-30", promo="WWE", landmark=True,
         event="WrestleMania XXIV, Orlando", opponent="Floyd Mayweather Jr.",
         stip="No holds barred. Knocked out by a brass-knuckle right hand in front of 74,635",
         title=""),
    dict(result="L", date="2009-04-05", promo="WWE", type="tag",
         event="WrestleMania 25", opponent="John Cena & Edge",
         stip="Triple threat. Cena wins", title="World Heavyweight Championship"),
    dict(result="L", date="2009-12-13", promo="WWE", type="tag",
         event="TLC", opponent="D-Generation X",
         stip="With Chris Jericho. Tables, ladders and chairs",
         title="Unified WWE Tag Team Championship"),
    dict(result="W", date="2010-02-08", promo="WWE", type="tag",
         event="Raw", opponent="D-Generation X & the Straight Edge Society",
         stip="With The Miz. Triple threat elimination",
         title="Unified WWE Tag Team Championship"),
    dict(result="W", date="2010-03-28", promo="WWE", type="tag",
         event="WrestleMania XXVI", opponent="John Morrison & R-Truth",
         stip="With The Miz. Title retained", title="Unified WWE Tag Team Championship"),
    dict(result="W", date="2011-04-03", promo="WWE", type="tag",
         event="WrestleMania XXVII", opponent="The Corre",
         stip="With Kane, Santino Marella and Kofi Kingston", title=""),
    dict(result="W", date="2011-12-18", promo="WWE", landmark=True,
         event="TLC", opponent="Mark Henry",
         stip="Chairs match. The reign lasts 45 seconds", title="World Heavyweight Championship"),
    dict(result="L", date="2011-12-18", promo="WWE",
         event="TLC", opponent="Daniel Bryan",
         stip="Money in the Bank cash-in. The shortest reign in the title's history",
         title="World Heavyweight Championship"),
    dict(result="W", date="2012-04-01", promo="WWE", landmark=True,
         event="WrestleMania XXVIII", opponent="Cody Rhodes",
         stip="Singles. Completes the Triple Crown and Grand Slam",
         title="WWE Intercontinental Championship"),
    dict(result="W", date="2012-10-28", promo="WWE",
         event="Hell in a Cell", opponent="Sheamus",
         stip="Singles. A second World Heavyweight reign", title="World Heavyweight Championship"),
    dict(result="L", date="2013-01-11", promo="WWE",
         event="SmackDown", opponent="Alberto Del Rio",
         stip="Last Man Standing. The 72-day reign ends", title="World Heavyweight Championship"),
    dict(result="L", date="2013-04-07", promo="WWE", type="tag",
         event="WrestleMania 29", opponent="The Shield",
         stip="Six-man, with Randy Orton and Sheamus", title=""),
    dict(result="L", date="2014-04-06", promo="WWE", type="tag",
         event="WrestleMania XXX", opponent="Cesaro",
         stip="Andre the Giant Memorial Battle Royal; last eliminated", title=""),
    dict(result="W", date="2015-03-29", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 31", opponent="Damien Mizdow and the battle royal field",
         stip="Andre the Giant Memorial Battle Royal, kickoff. Wins the trophy", title=""),
    dict(result="L", date="2016-04-03", promo="WWE", type="tag",
         event="WrestleMania 32", opponent="Andre the Giant Memorial Battle Royal field",
         stip="Eliminated together with Shaquille O'Neal", title=""),
    dict(result="L", date="2017-04-02", promo="WWE", type="tag",
         event="WrestleMania 33", opponent="Braun Strowman",
         stip="Andre the Giant Memorial Battle Royal; eliminated by Strowman", title=""),
    dict(result="L", date="2020-07-20", promo="WWE", landmark=True,
         event="Raw", opponent="Randy Orton",
         stip="Unsanctioned match. His last WWE match", title=""),
    # ------------------------------------------------------------ AEW
    dict(result="W", date="2021-09-05", promo="AEW", landmark=True,
         event="All Out", opponent="QT Marshall",
         stip="Singles. His first AEW match", title=""),
    dict(result="W", date="2022-03-30", promo="AEW",
         event="Dark: Elevation (taping)", opponent="Austin Green",
         stip="Singles", title=""),
    dict(result="W", date="2023-11-15", promo="AEW", type="tag", landmark=True,
         event="Dynamite", opponent="The Don Callis Family",
         stip="Eight-man street fight with Kenny Omega, Chris Jericho and Kota Ibushi. His most recent match",
         title=""),
]

DATA = dict(
    slug="big-show",
    name="Big Show",
    realname="Paul Donald Wight II",
    epithet="The World's Largest Athlete",
    hook="Record & Titles",
    art="big-show",

    meta_desc=("Big Show, Paul Wight, won seven world title reigns across WCW, the WWF/WWE and WWE's ECW "
               "brand, completed the Grand Slam and now calls AEW Collision. Full record, titles, "
               "WrestleMania history and career."),
    og_desc=("The Giant in WCW, Big Show in WWE, Paul Wight in AEW: seven world title reigns, the first man "
             "to hold the WWE, WCW and ECW titles, Mayweather at WrestleMania XXIV and the 2015 Andre "
             "the Giant Memorial Battle Royal."),
    tw_desc="Big Show: 7 world title reigns, Grand Slam in 2012, Mayweather at WrestleMania XXIV, AEW since 2021.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1995",
    height_imp="7&#8242;0&#8243;",
    weight_lb="383",
    world_titles="7",
    vitals_tagline="The World's Largest Athlete",
    support_note="Watch &middot; Shop &middot; Profile",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com alumni page", tag="Visit",
             href="https://www.wwe.com/superstars/big-show"),
        dict(ic="BS", title="The Big Show Show", sub="Netflix sitcom, 2020", tag="Read",
             href="https://en.wikipedia.org/wiki/The_Big_Show_Show"),
        dict(ic="WS", title="WWE Shop", sub="Legends merchandise", tag="Shop",
             href="https://shop.wwe.com/"),
        dict(ic="AEW", title="AEW", sub="Collision commentary", tag="Watch", charity=True,
             href="https://www.allelitewrestling.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="The Giant &middot; Big Show &middot; Paul Wight &middot; seven world title reigns",
    hero_tag="Aiken, South Carolina &middot; billed from Tampa, Florida &middot; "
             "<em>WCW &middot; WWF/WWE &middot; AEW &middot; 1995&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW commentator on Collision",
    now_tail=(" &middot; contract extended in May 2026, called WrestleDream on October 17, and has not "
              "wrestled since November 15, 2023"),
    hstats=[
        dict(value="7",  x=True,  label="World Title Reigns"),
        dict(value="11", x=True,  label="Tag Title Reigns"),
        dict(value="23", x=False, label="Age at First World Title"),
        dict(value="45", x=False, label="Seconds, 2011 Title Reign"),
    ],
    ghost_link="From Halloween Havoc to the AEW booth",
    vlabel="Est. 1995 &middot; via WCW",
    mono="BS",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Big Show</b> had a career that started at the top. His first match, at Halloween Havoc on "
        "October 29, 1995, took the WCW World Heavyweight Championship from Hulk Hogan, and he was 23. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">7</span>'
        '<span class="pull-cap">world title reigns across WCW, the WWF/WWE and WWE&rsquo;s ECW brand</span></span>'
        "Between 1995 and 2013 he held seven world title reigns: two in WCW as The Giant, two WWF/WWE "
        "Championships, two World Heavyweight Championships and one ECW Championship on WWE's revived ECW "
        "brand. WWE.com credits him as the first wrestler to win the WWE, WCW and ECW titles. He also "
        "completed the Triple Crown and Grand Slam at WrestleMania XXVIII in 2012.",

        "Two claims about him need fixing, and this site's old page made both. First, Big Show is "
        "<b>not in the WWE Hall of Fame</b>. He inducted Mark Henry in 2018, but he has never been "
        "inducted himself, and the 2026 class did not include him. Second, his ECW title is not the "
        "original ECW belt. He won the ECW Championship on July 4, 2006, on WWE's ECW brand, which ran "
        "from 2006 to 2010. That is a different championship from the one Shane Douglas and Taz held "
        "in the original promotion, and Big Show never wrestled for the original ECW. The "
        "old page also listed five WWF/WWE title reigns. The true count is two.",

        "He was born Paul Donald Wight II on February 8, 1972, in Aiken, South Carolina. He was born "
        "with acromegaly, and surgery on his pituitary gland in the early 1990s stopped his growth. He "
        "played college basketball before training at Larry Sharpe's Monster Factory. WCW debuted him at "
        "Slamboree on May 21, 1995, billed as the son of Andre the Giant. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1999</span>'
        '<span class="pull-cap">WWF debut at St. Valentine&rsquo;s Day Massacre, and the WWF Championship at Survivor Series nine months later</span></span>'
        "He beat Ric Flair for a full title reign in April 1996, joined the nWo that September and won "
        "three WCW tag titles with Lex Luger, Sting and Scott Hall. In February 1999 he walked into the "
        "WWF at St. Valentine's Day Massacre as part of Mr. McMahon's Corporation, and he won the WWF "
        "Championship at Survivor Series that November.",

        "The WWE years ran from 1999 to 2021. He beat Brock Lesnar for the WWE Championship in 2002, "
        "boxed Floyd Mayweather at WrestleMania XXIV, held the World Heavyweight Championship for 45 "
        "seconds at TLC in 2011 and won the Andre the Giant Memorial Battle Royal at WrestleMania 31. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2021</span>'
        '<span class="pull-cap">the year he signed with AEW under his own name, Paul Wight</span></span>'
        "His last WWE match was a loss to Randy Orton on Raw in July 2020. In February 2021 he signed "
        "with AEW as Paul Wight. He won his first AEW match at All Out that September, and his last "
        "match so far was an eight-man street fight win on November 15, 2023. As of November 9, 2026 "
        "he calls AEW Collision with Tony Schiavone, signed a new AEW deal in May, and says he still "
        "wants one more run in the ring.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WCW", "WWE", "AEW"],
        promo_labels={"WCW": "WCW", "WWE": "WWF/WWE", "AEW": "AEW"},
        stats=[
            ("7&times;",  "World title reigns"),
            ("11&times;", "Tag title reigns"),
            ("3&times;",  "Hardcore reigns"),
            ("15",        "WrestleMania matches"),
            ("2012",      "Grand Slam"),
            ("2023",      "Most recent match"),
        ],
        lead=("Forty-five documented bouts from 1995 to 2023. This is a highlight set, not a career "
              "count, and no win&ndash;loss total is published because none was verified. Every world "
              "title change he was part of is here, along with every WrestleMania and all three of his "
              "AEW matches. The ECW rows are WWE's ECW brand, not the original promotion. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("Six nights the career is built on. No Wrestling Observer rating was verified for "
                    "any of them, so none is quoted."),
    signature=[
        dict(rating="&mdash;", event="Halloween Havoc 1995", opponent="Hulk Hogan",
             stip="His first match, and a world title by disqualification at 23"),
        dict(rating="&mdash;", event="Survivor Series 1999", opponent="Triple H & The Rock",
             stip="WWF Championship in his first year with the company"),
        dict(rating="&mdash;", event="Survivor Series 2002", opponent="Brock Lesnar",
             stip="WWE Championship after Paul Heyman's turn"),
        dict(rating="&mdash;", event="WrestleMania XXIV", opponent="Floyd Mayweather Jr.",
             stip="No holds barred, at the Citrus Bowl in front of 74,635"),
        dict(rating="&mdash;", event="WrestleMania XXVIII", opponent="Cody Rhodes",
             stip="Intercontinental title, Triple Crown and Grand Slam on one night"),
        dict(rating="&mdash;", event="WrestleMania 31", opponent="Damien Mizdow",
             stip="Wins the Andre the Giant Memorial Battle Royal"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("7&times;",  "World title reigns"),
            ("11&times;", "Tag title reigns"),
            ("1&times;",  "Intercontinental"),
            ("1&times;",  "United States"),
        ],
        lead=("Seven world title reigns across four championships, eleven tag reigns across three "
              "belts, and the Triple Crown and Grand Slam on April 1, 2012. One WCW reign was vacated "
              "after eight days, and WCW's list still counts it."),
        rows=[
            dict(ic="W", name="WCW World Heavyweight Championship", count="2",
                 sub="October 29, 1995, Halloween Havoc, over Hulk Hogan by disqualification under a "
                     "contract clause; stripped November 6 &middot; April 22, 1996, Nitro, over Ric Flair; "
                     "lost to Hollywood Hogan at Hog Wild on August 10 after 110 days &middot; the "
                     "youngest champion in the title's history"),
            dict(ic="W", name="WWF/WWE Championship", count="2",
                 sub="November 14, 1999, Survivor Series triple threat over Triple H and The Rock; lost to "
                     "Triple H on January 3, 2000 &middot; November 17, 2002, Survivor Series, over Brock "
                     "Lesnar; lost to Kurt Angle at Armageddon on December 15"),
            dict(ic="W", name="World Heavyweight Championship", count="2",
                 sub="December 18, 2011, TLC, over Mark Henry; lost 45 seconds later to Daniel Bryan's "
                     "cash-in, the shortest reign in the title's history &middot; October 28, 2012, Hell "
                     "in a Cell, over Sheamus; lost to Alberto Del Rio on January 11, 2013 after 72 days"),
            dict(ic="E", name="ECW Championship (WWE brand)", count="1",
                 sub="July 4, 2006, ECW on Sci Fi, over Rob Van Dam; lost to Bobby Lashley in an extreme "
                     "elimination chamber match at December to Dismember on December 3 &middot; this is the "
                     "2006&ndash;2010 WWE brand title, not the original ECW World Heavyweight belt"),
            dict(ic="I", name="WWE Intercontinental Championship", count="1",
                 sub="April 1, 2012, WrestleMania XXVIII, over Cody Rhodes; lost back to Rhodes on April "
                     "29 &middot; completed his Triple Crown (24th) and Grand Slam (12th)"),
            dict(ic="U", name="WWE United States Championship", count="1",
                 sub="October 19, 2003, No Mercy, over Eddie Guerrero; lost to John Cena at WrestleMania "
                     "XX on March 14, 2004"),
            dict(ic="H", name="WWF/WWE Hardcore Championship", count="3",
                 sub="February 25, 2001, No Way Out, over Raven &middot; May 21, 2001, Raw is War "
                     "&middot; July 12, 2002, a Lakeland house show, held under a day"),
            dict(ic="T", name="WWF/World Tag Team Championship", count="5",
                 sub="Twice with The Undertaker in 1999 &middot; with Kane from Taboo Tuesday 2005 "
                     "&middot; with Chris Jericho &middot; with The Miz"),
            dict(ic="T", name="WWE Tag Team Championship", count="3",
                 sub="With Chris Jericho (Jeri-Show, 2009) &middot; with The Miz (ShoMiz, 2010) "
                     "&middot; with Kane, April 22 to May 23, 2011"),
            dict(ic="T", name="WCW World Tag Team Championship", count="3",
                 sub="With Lex Luger at SuperBrawl VII in 1997, one day &middot; with Sting at "
                     "Slamboree 1998 &middot; with Scott Hall from the July 20, 1998 Nitro"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="The groups and partnerships, from the nWo to two tag teams with portmanteau names.",
        cards=[
            dict(era="WCW &middot; 1996&ndash;1998",
                 name="nWo",
                 members="Hulk Hogan, Kevin Nash, Scott Hall, The Giant and others",
                 desc="He joined the New World Order in September 1996 and was thrown out on December "
                      "30, 1996. He came back to the group later. The nWo's 1996 war with WCW was the "
                      "Wrestling Observer's Feud of the Year, and the nWo won Best Gimmick."),
            dict(era="WWF &middot; 1999",
                 name="The Corporation",
                 members="Mr. McMahon and his enforcers",
                 desc="His WWF entrance. He came through the ring at St. Valentine's Day Massacre on "
                      "February 14, 1999 as Mr. McMahon's new enforcer in the Steve Austin feud."),
            dict(era="WWF &middot; 1999",
                 name="Big Show & The Undertaker",
                 members="Big Show, The Undertaker",
                 desc="Two WWF Tag Team Championship reigns in 1999. The first came at SummerSlam over "
                      "Kane and X-Pac, the second in a Buried Alive match on SmackDown on September 9."),
            dict(era="WWE &middot; 2005&ndash;2006, 2011",
                 name="Big Show & Kane",
                 members="Big Show, Kane",
                 desc="World Tag Team champions from Taboo Tuesday on November 1, 2005 until the Spirit "
                      "Squad took the belts on April 3, 2006. They won the WWE Tag Team Championship "
                      "again on April 22, 2011."),
            dict(era="WWE &middot; 2009",
                 name="Jeri-Show",
                 members="Chris Jericho, Big Show",
                 desc="Unified tag champions from Night of Champions on July 26, 2009 until D-Generation "
                      "X beat them in a TLC match on December 13. They were the 2009 Slammy Tag Team of "
                      "the Year."),
            dict(era="WWE &middot; 2010",
                 name="ShoMiz",
                 members="The Miz, Big Show",
                 desc="Won the unified titles on Raw on February 8, 2010, kept them at WrestleMania "
                      "XXVI and lost them to The Hart Dynasty on April 26."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names on one man. The Giant, Big Show and Paul Wight.",
        cards=[
            dict(mono="TG", era="WCW &middot; 1995&ndash;1999", name="The Giant",
                 desc="Billed as Andre the Giant's son, which was a storyline. He won Hogan's title in "
                      "his first match, a full reign from Ric Flair in 1996, PWI Rookie of the Year and "
                      "Wrestler of the Year in 1996, and three tag reigns."),
            dict(mono="PW", era="WWF &middot; 1999", name="Paul Wight, then The Big Show",
                 desc="Debuted under his real name as Mr. McMahon's Corporation enforcer, became The "
                      "Big Show, and was WWF Champion by November."),
            dict(mono="BS", era="WWF/WWE &middot; 2000&ndash;2021", name="Big Show",
                 desc="Two decades of title runs and constant turns, which fan sites put at about 34 by "
                      "2018. In 2000 he did comedy impressions of other wrestlers as Showkishi, Shonan "
                      "the Barbarian and the Big Showbowski."),
            dict(mono="PW", era="AEW &middot; 2021&ndash;present", name="Paul Wight",
                 desc="His own name again. Commentary on Dark: Elevation and later Collision, three "
                      "AEW wins between 2021 and 2023, and a mentor role he described in 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From a first-match world title in 1995 to the AEW commentary desk in 2026.",
        rows=[
            dict(year="1995", title="Debut, and a world title in his first match",
                 desc="WCW debuts The Giant at Slamboree on May 21. On October 29 at Halloween Havoc he "
                      "beats Hulk Hogan for the WCW World Heavyweight Championship by disqualification, "
                      "and he is stripped on November 6."),
            dict(year="1996", title="A full reign and the nWo",
                 desc="Beats Ric Flair on the April 22 Nitro, loses to Hollywood Hogan at Hog Wild on "
                      "August 10, joins the nWo in September and wins World War 3 in November."),
            dict(year="1997", title="Tag gold for one night",
                 desc="Wins the WCW tag titles with Lex Luger at SuperBrawl VII on February 23. The belts "
                      "go back to the Outsiders the next night because Luger was not cleared."),
            dict(year="1998", title="Two more tag reigns",
                 desc="Wins the tag titles with Sting at Slamboree on May 17 and with Scott Hall on the "
                      "July 20 Nitro. Goldberg beats him in a no-disqualification match on October 12."),
            dict(year="1999", title="WWF debut and WWF Champion",
                 desc="Comes through the ring at St. Valentine's Day Massacre on February 14, loses to "
                      "Mankind by disqualification at WrestleMania XV, wins tag gold with The Undertaker, "
                      "and wins the WWF Championship at Survivor Series on November 14."),
            dict(year="2001", title="Hardcore champion",
                 desc="Takes the Hardcore title from Raven at No Way Out on February 25, the first of "
                      "three Hardcore reigns through July 2002."),
            dict(year="2002", title="The Lesnar upset",
                 desc="Beats Brock Lesnar for the WWE Championship at Survivor Series on November 17, then "
                      "loses it to Kurt Angle at Armageddon on December 15."),
            dict(year="2003", title="United States champion",
                 desc="Wins the US title from Eddie Guerrero at No Mercy on October 19 and drops it to "
                      "John Cena at WrestleMania XX the following March."),
            dict(year="2006", title="ECW Championship on WWE's ECW brand",
                 desc="Beats Rob Van Dam on ECW on Sci Fi on July 4 and holds the brand's title until "
                      "Bobby Lashley wins the six-man extreme elimination chamber match on December 3."),
            dict(year="2008", title="Mayweather",
                 desc="Loses to Floyd Mayweather Jr. by knockout in a no-holds-barred match at "
                      "WrestleMania XXIV in front of 74,635 at the Citrus Bowl."),
            dict(year="2009", title="Jeri-Show",
                 desc="Teams with Chris Jericho as unified tag champions from July until D-Generation X "
                      "wins the TLC match in December. ShoMiz with The Miz follows in February 2010."),
            dict(year="2011", title="Forty-five seconds",
                 desc="Wins the World Heavyweight Championship from Mark Henry at TLC on December 18, then "
                      "loses it to Daniel Bryan's Money in the Bank cash-in 45 seconds later."),
            dict(year="2012", title="Grand Slam",
                 desc="Beats Cody Rhodes for the Intercontinental title at WrestleMania XXVIII on April 1, "
                      "completing the Triple Crown and Grand Slam, then wins the World Heavyweight "
                      "Championship from Sheamus at Hell in a Cell on October 28."),
            dict(year="2015", title="The Andre trophy",
                 desc="Wins the Andre the Giant Memorial Battle Royal at WrestleMania 31 on March 29, last "
                      "eliminating Damien Mizdow."),
            dict(year="2020", title="Sitcom and a last WWE match",
                 desc="The Big Show Show premieres on Netflix on April 6. On July 20 he loses an "
                      "unsanctioned match to Randy Orton on Raw, his last WWE match."),
            dict(year="2021", title="AEW",
                 desc="Appears on Raw Legends Night on January 4, leaves WWE in February, and signs with "
                      "AEW as Paul Wight. Beats QT Marshall at All Out on September 5 in his first AEW match."),
            dict(year="2023", title="The street fight",
                 desc="Teams with Kenny Omega, Chris Jericho and Kota Ibushi to beat the Don Callis Family "
                      "on the November 15 Dynamite. It is his most recent match."),
            dict(year="2026", title="Back on the call",
                 desc="Returns to Collision commentary on January 24, says in April he will not chase "
                      "titles but wants to wrestle again, signs a new AEW deal reported May 17, and calls "
                      "WrestleDream on October 17."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men on the other side of his biggest nights.",
        cards=[
            dict(name="Hulk Hogan",
                 desc="The rivalry that made him. He took Hogan's WCW title in his first match at "
                      "Halloween Havoc 1995, and Hollywood Hogan took the title from him at Hog Wild in "
                      "August 1996, the night Hogan won his first title as an nWo heel."),
            dict(name="Kevin Nash",
                 desc="Nash no-showed their Starrcade 1997 match. When they finally wrestled at Souled Out "
                      "in January 1998, a botched powerbomb injured the Giant's neck. A few months later "
                      "he and Sting took Nash's tag titles at Slamboree."),
            dict(name="Brock Lesnar",
                 desc="At Survivor Series 2002 in New York, Paul Heyman turned on Lesnar and Big Show won "
                      "the WWE Championship."),
            dict(name="Floyd Mayweather Jr.",
                 desc="The boxer knocked him out with brass knuckles in a no-holds-barred match at "
                      "WrestleMania XXIV in 2008. It drew 74,635 to the Citrus Bowl, per Sports "
                      "Illustrated."),
            dict(name="Cody Rhodes",
                 desc="Traded the Intercontinental title in April 2012. Big Show won it at WrestleMania "
                      "XXVIII for the Grand Slam and lost it back to Rhodes four weeks later."),
            dict(name="Randy Orton",
                 desc="The last WWE opponent. Orton beat him in an unsanctioned match on Raw on July 20, "
                      "2020 with a DDT off the ropes and a second RKO."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Screen",
        lead="Film with Schwarzenegger and Sandler, a Netflix sitcom, and two entrance themes by the same singer.",
        rows=[
            dict(when="1996", title="Jingle All the Way", kind="Film",
                 desc="A Santa in the Arnold Schwarzenegger Christmas comedy."),
            dict(when="1998", title="The Waterboy", kind="Film",
                 desc="Captain Insano, the TV wrestler in the Adam Sandler comedy."),
            dict(when="2004", title="Star Trek: Enterprise", kind="TV",
                 desc="An Orion slaver in a guest role."),
            dict(when="2006", title="Crank It Up, Brand New Sin version", kind="Music",
                 desc="His entrance theme re-recorded for the WWE: Wreckless Intent album."),
            dict(when="2010", title="Knucklehead", kind="Film",
                 desc="The WWE Studios comedy where he plays the lead, Walter Krunk."),
            dict(when="2010", title="MacGruber", kind="Film",
                 desc="Brick Hughes, one of the wrestlers in MacGruber's team."),
            dict(when="2010", title="Royal Pains", kind="TV",
                 desc="Guest role as Donald Green."),
            dict(when="2015", title="Vendetta", kind="Film",
                 desc="Victor Abbott in the WWE Studios action film."),
            dict(when="2020", title="The Big Show Show", kind="TV",
                 desc="Netflix sitcom with Wight as a fictional version of himself. Eight episodes on "
                      "April 6 and a Christmas special on December 9. Netflix did not renew it."),
            dict(when="2021", title="New Room, New View", kind="Music",
                 desc="His AEW theme, sung by Brand New Sin's Joe Altier."),
            dict(when="2024", title="No Time to Spy", kind="Film",
                 desc="Voice of Ham Hand."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Records and firsts, each with the rule that makes it true.",
        stats=[
            ("23", "Age at first WCW title"),
            ("45", "Seconds, shortest World Heavyweight reign"),
            ("12th", "Grand Slam champion"),
        ],
        rows=[
            dict(name="Youngest WCW World Heavyweight Champion",
                 sub="23 at Halloween Havoc on October 29, 1995, per Wikipedia's champion list. That reign "
                     "was vacated after eight days and is still counted."),
            dict(name="First to win the WWE, WCW and ECW Championships",
                 sub="WWE.com's wording. The ECW title is the 2006 WWE brand championship, not the "
                     "original ECW belt."),
            dict(name="Shortest World Heavyweight Championship reign",
                 sub="45 seconds at TLC on December 18, 2011, between beating Mark Henry and losing to "
                     "Daniel Bryan's cash-in."),
            dict(name="24th Triple Crown and 12th Grand Slam champion",
                 sub="Both completed with the Intercontinental title at WrestleMania XXVIII on April 1, 2012."),
            dict(name="Andre the Giant Memorial Battle Royal winner, 2015",
                 sub="WrestleMania 31 kickoff, March 29, 2015, last eliminating Damien Mizdow. He was last "
                     "eliminated the year before by Cesaro."),
            dict(name="PWI Rookie of the Year and Wrestler of the Year, 1996",
                 sub="Both in his first full year, plus No. 2 in the 1996 PWI 500 and the Observer's 1996 "
                     "Rookie of the Year."),
            dict(name="Heaviest Hardcore Champion",
                 sub="Billed at 500 lb, per Wikipedia's Hardcore Championship article."),
        ],
        footnote=("No win-loss total appears here because none is verified. The old page's 498-287-12 "
                  "record had no source. Billed weight varied from 383 to 500 lb, and WWE.com lists 383 lb. "
                  "The count of about 34 face and heel turns is a fan-site estimate."),
    ),

    # ---------------------------------------------------------------- walk-out
    theme=dict(
        kicker="Entrance theme",
        since="WWE &middot; 2006 version",
        track="Crank It Up",
        artist="Brand New Sin",
        meta="WWE: Wreckless Intent &middot; 2006",
        note=("Brand New Sin re-recorded Big Show's theme for the 2006 WWE: Wreckless Intent album. The "
              "band said they made it slower and darker to fit his angrier ECW-era character. When he "
              "moved to AEW in 2021, Brand New Sin singer Joe Altier sang his new theme, New Room, New "
              "View, which keeps the familiar opening call."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="WWE.com", sub="Brand New Sin meets Big Show",
                 href="https://www.wwe.com/inside/wwemusic/wrecklessintent/brandnewsinmeetsbigshow"),
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=Big+Show+Crank+It+Up+Brand+New+Sin"),
            dict(svc="WhatCulture", sub="The AEW theme story",
                 href="https://whatculture.com/wwe/the-cool-hidden-story-behind-paul-wights-aew-entrance-music"),
        ],
        lineage=[
            dict(date="2006", title="Crank It Up", who="Brand New Sin &middot; WWE"),
            dict(date="2021", title="New Room, New View", who="Joe Altier &middot; AEW", now=True),
        ],
        foot=("Sources: WWE.com, June 21, 2006, and WhatCulture, August 13, 2021. No Spotify id was "
              "verified, so the band ships links only."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Big_Show"),
        dict(k="WWE.com", v="Alumni profile", href="https://www.wwe.com/superstars/big-show"),
        dict(k="Wikipedia", v="WCW World Heavyweight champions",
             href="https://en.wikipedia.org/wiki/List_of_WCW_World_Heavyweight_Champions"),
        dict(k="Sports Illustrated", v="WrestleMania XXIV and Mayweather, 2008",
             href="https://www.si.com/more-sports/2008/03/31/wrestlemania"),
        dict(k="WWE.com", v="WrestleMania 31 battle royal",
             href="https://www.wwe.com/shows/wrestlemania/31/andre-the-giant-memorial-battle-royal"),
        dict(k="Wrestling News Source", v="New AEW contract, May 2026",
             href="https://www.wrestlingnewssource.com/news/98744/Paul-Wight-Signs-New-AEW-Contract-Extension/"),
        dict(k="Fightful", v="Collision commentary return, January 2026",
             href="https://www.fightful.com/?p=284483"),
        dict(k="Fightful", v="Last match, November 15, 2023",
             href="https://www.fightful.com/?p=139987"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/big-show.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Big Show still wrestling?",
            a="Not right now. His most recent match was an eight-man street fight win on AEW Dynamite on "
              "<b>November 15, 2023</b>. As of November 9, 2026 he works as a commentator on AEW "
              "Collision with Tony Schiavone, and he signed a new AEW contract reported in May 2026. In "
              "2026 interviews he said he still plans to wrestle again but will not chase championships.",
            q_ld="Is Big Show still wrestling?",
            a_ld="Big Show, now known as Paul Wight in AEW, last wrestled on November 15, 2023 on AEW "
                 "Dynamite. As of November 9, 2026 he is an AEW commentator on Collision, signed a new AEW "
                 "contract in May 2026, and has said he plans to wrestle again without chasing titles."),
        dict(
            q="Is Big Show in the WWE Hall of Fame?",
            a="No. He inducted Mark Henry in 2018, but he has not been inducted himself. He left WWE for "
              "AEW in 2021, and the 2026 class was Stephanie McMahon, AJ Styles, Demolition, Dennis "
              "Rodman, Sid and Bad News Brown. Some older pages, including this site's previous version, "
              "wrongly listed him as a 2021 inductee.",
            q_ld="Is Big Show in the WWE Hall of Fame?",
            a_ld="No. Big Show inducted Mark Henry into the WWE Hall of Fame in 2018 but has not been "
                 "inducted himself as of November 2026. He was not part of the 2026 class."),
        dict(
            q="How many world titles did Big Show win?",
            a="Seven world title reigns: the <b>WCW World Heavyweight Championship</b> twice (1995 and "
              "1996), the <b>WWF/WWE Championship</b> twice (1999 and 2002), the <b>World Heavyweight "
              "Championship</b> twice (2011 and 2012) and the <b>ECW Championship</b> once on WWE's ECW "
              "brand (2006). His 1995 WCW reign was vacated after eight days but is still on the list.",
            q_ld="How many world championships did Big Show win?",
            a_ld="Big Show held seven world title reigns: two WCW World Heavyweight Championships (1995, "
                 "1996), two WWF/WWE Championships (1999, 2002), two World Heavyweight Championships (2011, "
                 "2012) and one ECW Championship on WWE's ECW brand (2006)."),
        dict(
            q="Did Big Show wrestle for the original ECW?",
            a="No. His ECW Championship came on <b>July 4, 2006</b>, on WWE's revived ECW brand, when he "
              "beat Rob Van Dam on ECW on Sci Fi. WWE ran that brand from 2006 to 2010. It is a different "
              "title from the original ECW World Heavyweight Championship, and no source places him in the "
              "original promotion.",
            q_ld="Did Big Show wrestle for the original ECW?",
            a_ld="No. Big Show won the ECW Championship on July 4, 2006 on WWE's revived ECW brand, which "
                 "ran from 2006 to 2010. That title is separate from the original ECW World Heavyweight "
                 "Championship."),
        dict(
            q="What was Big Show's first match?",
            a="Halloween Havoc on <b>October 29, 1995</b>, against Hulk Hogan for the WCW World Heavyweight "
              "Championship. A contract clause let the title change hands by disqualification, and he won "
              "when Jimmy Hart interfered. WCW stripped him on November 6. He had debuted at Slamboree that "
              "May, billed as the son of Andre the Giant.",
            q_ld="What was Big Show's first match?",
            a_ld="Big Show's first match, as The Giant, was against Hulk Hogan at WCW Halloween Havoc on "
                 "October 29, 1995. He won the WCW World Heavyweight Championship by disqualification and "
                 "was stripped of it on November 6, 1995."),
        dict(
            q="When did Big Show debut in the WWF?",
            a="At St. Valentine's Day Massacre on <b>February 14, 1999</b>, during the Steve Austin and "
              "Mr. McMahon cage match, as part of McMahon's Corporation. Nine months later, on November "
              "14, 1999, he won the WWF Championship at Survivor Series.",
            q_ld="When did Big Show debut in the WWF?",
            a_ld="Big Show debuted in the WWF on February 14, 1999 at St. Valentine's Day Massacre as part "
                 "of Mr. McMahon's Corporation, and won the WWF Championship at Survivor Series on November "
                 "14, 1999."),
        dict(
            q="Who won Big Show vs. Floyd Mayweather?",
            a="Mayweather, by knockout. At WrestleMania XXIV on <b>March 30, 2008</b>, in a no-holds-barred "
              "match at the Citrus Bowl, Mayweather put on brass knuckles and knocked him out. Sports "
              "Illustrated reported 74,635 in attendance.",
            q_ld="Who won Big Show vs. Floyd Mayweather at WrestleMania XXIV?",
            a_ld="Floyd Mayweather Jr. beat Big Show by knockout with brass knuckles in a no-holds-barred "
                 "match at WrestleMania XXIV on March 30, 2008, at the Citrus Bowl in Orlando."),
        dict(
            q="Is Big Show a Grand Slam champion?",
            a="Yes. Beating Cody Rhodes for the Intercontinental Championship at WrestleMania XXVIII on "
              "<b>April 1, 2012</b> made him WWE's 24th Triple Crown and 12th Grand Slam champion. He also "
              "held the United States, Hardcore and both WWE tag titles.",
            q_ld="Is Big Show a Grand Slam champion?",
            a_ld="Yes. Big Show became WWE's 24th Triple Crown and 12th Grand Slam champion when he won the "
                 "Intercontinental Championship at WrestleMania XXVIII on April 1, 2012."),
        dict(
            q="Did Big Show win the Andre the Giant Memorial Battle Royal?",
            a="Yes, at WrestleMania 31 on <b>March 29, 2015</b>, last eliminating Damien Mizdow. He had been "
              "the last man eliminated in the first one, by Cesaro, the year before.",
            q_ld="Did Big Show win the Andre the Giant Memorial Battle Royal?",
            a_ld="Yes. Big Show won the Andre the Giant Memorial Battle Royal at WrestleMania 31 on March 29, "
                 "2015, last eliminating Damien Mizdow."),
        dict(
            q="What is Big Show's real name, and how tall is he?",
            a="<b>Paul Donald Wight II</b>, born February 8, 1972 in Aiken, South Carolina. WWE.com bills "
              "him at 7 ft 0 in and 383 lb. Other billings ran up to 7 ft 2 in and 500 lb. He was born with "
              "acromegaly, and pituitary surgery in the early 1990s stopped his growth.",
            q_ld="What is Big Show's real name and height?",
            a_ld="Big Show's real name is Paul Donald Wight II. He was born February 8, 1972 in Aiken, South "
                 "Carolina, and WWE.com bills him at 7 ft 0 in and 383 lb."),
        dict(
            q="What was The Big Show Show?",
            a="A Netflix sitcom from WWE Studios with Wight playing a fictional version of himself. All "
              "eight episodes came out on <b>April 6, 2020</b>, with a Christmas special on December 9, "
              "2020. Netflix did not order a second season.",
            q_ld="What was The Big Show Show?",
            a_ld="The Big Show Show was a 2020 Netflix sitcom produced by WWE Studios, starring Paul Wight as "
                 "a fictional version of himself. It ran eight episodes plus a Christmas special and was not "
                 "renewed."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Paul Donald Wight II"),
        dict(label="Born", value="February 8, 1972", sub="Aiken, South Carolina &middot; age 54"),
        dict(label="Billed from", value="Tampa, Florida", sub="per WWE.com"),
        dict(label="Height", value="7&#8242;0&#8243;", sub="213 cm &middot; billed up to 7&#8242;2&#8243;"),
        dict(label="Weight", value="383 lb", sub="174 kg &middot; billed up to 500 lb"),
        dict(label="Debut", value="May 21, 1995", sub="WCW Slamboree, as The Giant"),
        dict(label="First match", value="October 29, 1995", sub="Halloween Havoc vs Hulk Hogan"),
        dict(label="WWF debut", value="February 14, 1999", sub="St. Valentine's Day Massacre"),
        dict(label="Trained at", value="Larry Sharpe's Monster Factory"),
        dict(label="Last match", value="November 15, 2023",
             sub="W, AEW Dynamite eight-man street fight"),
        dict(label="Signature moves", value="Chokeslam &middot; KO Punch &middot; Colossal Clutch"),
        dict(label="Now", value="AEW commentator", sub="Collision &middot; as of November 2026"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1972-02-08",
    bornplace="Aiken, South Carolina, United States",
    nationality="United States",
    height_cm=213,
    weight_kg=174,
    ld=dict(
        alternateName=["Paul Wight", "Paul Donald Wight II", "The Giant", "The Big Show",
                       "The World's Largest Athlete"],
        award=["WCW World Heavyweight Championship (2 reigns, 1995-1996)",
               "WWF/WWE Championship (2 reigns, 1999, 2002)",
               "World Heavyweight Championship (2 reigns, 2011, 2012)",
               "ECW Championship, WWE brand (1 reign, 2006)",
               "WWE Intercontinental Championship (1 reign, 2012)",
               "WWE United States Championship (1 reign, 2003)",
               "24th WWE Triple Crown and 12th Grand Slam champion (2012)",
               "Andre the Giant Memorial Battle Royal winner (2015)",
               "PWI Rookie of the Year and Wrestler of the Year (1996)"],
        knowsAbout=["Professional wrestling", "WWE", "WCW", "AEW", "Wrestling commentary", "Acting"],
        description="Big Show, born Paul Donald Wight II, is an American professional wrestler and actor. "
                    "As The Giant in WCW and Big Show in the WWF/WWE he held seven world title reigns, "
                    "including two WCW World Heavyweight, two WWF/WWE and two World Heavyweight "
                    "Championships and one ECW Championship on WWE's ECW brand, and he completed the "
                    "Grand Slam in 2012. He joined AEW as Paul Wight in 2021 and is a commentator on AEW "
                    "Collision as of November 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Big_Show",
                "https://www.wwe.com/superstars/big-show"],
    ),
)
