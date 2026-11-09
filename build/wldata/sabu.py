# -*- coding: utf-8 -*-
"""Sabu - dossier data.

Compiled November 9, 2026, from data/sabu.md (every fact there carries a URL).
New page; there was no old Wrestle Lore page to harvest. Memorial page: Terry
Brunk died May 11, 2025, in Las Vegas, 23 days after his final match. No cause
was officially announced, so none is printed (one newspaper wrote "heart
failure"; that is flagged in the .md, not used here). He is not in the WWE Hall
of Fame as of November 9, 2026; he is in the Wrestling Observer (2025), Indie
Wrestling (2024) and Hardcore (2009) halls.

Deliberate omissions:
  * No career win-loss total. None was verified.
  * Signature cards carry a dash, not a star rating. No rating for any Sabu match
    was confirmed in an opened source.
  * No walk-out band. His entrance theme was not confirmed in an opened source.
  * Bouts with no stated result or an unstated event are in the prose, not the
    table: the 1992 FMW Fire Death Match, the 1994 November to Remember main event
    with Chris Benoit (plain text, never linked), the 1995 tag title loss, the 1996
    Van Dam singles matches, the Survivor Series 2006 elimination match and the
    2010 Turning Point ten-man tag.
  * The two tag title losses with Van Dam (October 1998, April 1999) are left out
    of the table because the Sabu article and the title list disagree on the dates.
  * The 2006 Ohio arrest is not printed. It is in the .md; it is not career-defining.

Known conflict outside this page: /matches/terry-funk-vs-sabu-born-to-be-wired-1997/
says Funk won, at Hammonton, NJ. Wikipedia's event page and the ECW title list both
say Sabu won the title, at the ECW Arena in Philadelphia. The signature card links
that page as briefed; its hover panel bakes the page's "Hammonton, NJ" until the
match page is fixed.
"""

ROWS = [
    # ---- ECW, first run
    dict(result="W", date="1993-10-01", promo="ECW", landmark=True,
         event="NWA Bloodfest, Philadelphia", opponent="The Tazmaniac",
         stip="ECW debut, as a heel with a handler, 911", title=""),
    dict(result="W", date="1993-10-02", promo="ECW", landmark=True,
         event="NWA Bloodfest, Philadelphia", opponent="Shane Douglas",
         stip="Title change in his second ECW match", title="ECW Heavyweight Championship"),
    dict(result="W", date="1993-11-13", promo="ECW",
         event="November to Remember 1993", opponent="Terry Funk",
         stip="Bundy turns on Funk; Sabu becomes a double champion", title="ECW Television Championship"),
    dict(result="L", date="1993-12-26", promo="ECW", landmark=True,
         event="Holiday Hell 1993", opponent="Terry Funk",
         stip="Title change after 85 days", title="ECW Heavyweight Championship"),
    dict(result="D", date="1994-02-05", promo="ECW", type="multi",
         event="ECW, Three Way Dance", opponent="Terry Funk & Shane Douglas",
         stip="Three Way Dance, a draw; Funk retains", title="ECW Heavyweight Championship"),
    dict(result="L", date="1994-03-15", promo="ECW",
         event="Hardcore TV", opponent="The Tazmaniac",
         stip="Title change", title="ECW Television Championship"),
    # ---- FMW
    dict(result="L", date="1994-08-28", promo="FMW",
         event="FMW Summer Spectacular", opponent="Hayabusa",
         stip="His last FMW match", title=""),
    # ---- ECW tag
    dict(result="W", date="1995-02-04", promo="ECW", type="tag",
         event="Double Tables", opponent="The Public Enemy",
         stip="Tag, with the Tazmaniac", title="ECW World Tag Team Championship"),
    dict(result="W", date="1995-03-28", promo="ECW",
         event="Hardcore TV", opponent="Mikey Whipwreck",
         stip="Last match of his first ECW run", title=""),
    # ---- New Japan
    dict(result="W", date="1995-05-03", promo="NJPW", landmark=True,
         event="Wrestling Dontaku, Fukuoka Dome", opponent="Koji Kanemoto",
         stip="Title change", title="IWGP Junior Heavyweight Championship"),
    dict(result="L", date="1995-06-14", promo="NJPW",
         event="Nippon Budokan", opponent="Koji Kanemoto",
         stip="Title change", title="IWGP Junior Heavyweight Championship"),
    # ---- WCW
    dict(result="L", date="1995-09-11", promo="WCW",
         event="Monday Nitro", opponent="Alex Wright",
         stip="WCW debut; his win was reversed after he put Wright through a table", title=""),
    dict(result="W", date="1995-10-09", promo="WCW",
         event="Monday Nitro", opponent="Mr. J.L.", stip="Singles", title=""),
    dict(result="W", date="1995-10-29", promo="WCW", landmark=True,
         event="Halloween Havoc 1995", opponent="Mr. J.L.",
         stip="The Sheik fireballed J.L. afterward", title=""),
    dict(result="W", date="1995-10-30", promo="WCW",
         event="Monday Nitro", opponent="Disco Inferno",
         stip="His last WCW match", title=""),
    # ---- ECW, second run / NJPW
    dict(result="W", date="1995-11-18", promo="ECW",
         event="November to Remember 1995", opponent="Hack Meyers",
         stip="ECW return", title=""),
    dict(result="W", date="1995-11-23", promo="NJPW",
         event="Todoroki Arena", opponent="Gran Hamada",
         stip="Title change", title="UWA World Junior Light Heavyweight"),
    dict(result="L", date="1995-12-01", promo="NJPW",
         event="Niigata", opponent="El Samurai",
         stip="Title change", title="UWA World Junior Light Heavyweight"),
    dict(result="L", date="1996-06-04", promo="BJW",
         event="Big Japan Pro Wrestling", opponent="Kendo Nagasaki",
         stip="Ends an 18-match Big Japan win streak", title=""),
    dict(result="L", date="1997-02-21", promo="ECW", type="tag", landmark=True,
         event="CyberSlam 1997", opponent="The Eliminators",
         stip="Tables and Ladders, with Rob Van Dam; WWE later cited it as a TLC precursor", title=""),
    dict(result="L", date="1997-04-13", promo="ECW", landmark=True,
         event="Barely Legal", opponent="Taz",
         stip="ECW's first pay-per-view", title=""),
    dict(result="W", date="1997-06-07", promo="ECW",
         event="Wrestlepalooza 1997", opponent="Taz",
         stip="Evens the series after Barely Legal", title=""),
    dict(result="W", date="1997-06-28", promo="ECW", type="tag",
         event="Orgy of Violence", opponent="Tommy Dreamer & The Sandman",
         stip="Tag, with Rob Van Dam, during the ECW invasion of the WWF", title=""),
    dict(result="W", date="1997-08-09", promo="ECW", landmark=True,
         event="Born to Be Wired", opponent="Terry Funk",
         stip="Barbed wire match, pinfall, 20:38; tore his bicep open on the wire",
         title="ECW World Heavyweight Championship"),
    dict(result="L", date="1997-08-17", promo="ECW", type="multi", landmark=True,
         event="Hardcore Heaven 1997", opponent="Shane Douglas & Terry Funk",
         stip="Three-way; Douglas takes the title after 8 days",
         title="ECW World Heavyweight Championship"),
    dict(result="W", date="1997-11-30", promo="ECW",
         event="November to Remember 1997", opponent="The Sandman",
         stip="Tables and Ladders match", title=""),
    dict(result="L", date="1998-01-10", promo="ECW",
         event="House Party 1998", opponent="The Sandman",
         stip="Stairway to Hell match", title=""),
    dict(result="W", date="1998-03-01", promo="ECW",
         event="Living Dangerously 1998", opponent="The Sandman",
         stip="Dueling Canes match", title=""),
    dict(result="W", date="1998-07-01", promo="ECW", type="tag", landmark=True,
         event="Hardcore TV", opponent="Chris Candido & Lance Storm",
         stip="Tag, with Rob Van Dam; first reign together", title="ECW World Tag Team Championship"),
    dict(result="W", date="1998-12-13", promo="ECW", type="tag",
         event="ECW/FMW Supershow II, Tokyo", opponent="The Dudley Boyz",
         stip="Tag, with Rob Van Dam; second reign", title="ECW World Tag Team Championship"),
    dict(result="W", date="1998-12-23", promo="ECW", type="multi",
         event="Hardcore TV", opponent="Taz & Justin Credible",
         stip="Three-way", title="FTW Heavyweight Championship"),
    dict(result="L", date="1999-03-21", promo="ECW", landmark=True,
         event="Living Dangerously 1999", opponent="Taz",
         stip="Falls count anywhere, unifies the FTW and ECW World titles",
         title="FTW / ECW World Heavyweight"),
    dict(result="W", date="1999-09-19", promo="ECW",
         event="Anarchy Rulz 1999", opponent="Justin Credible",
         stip="Back from a neck injury", title=""),
    dict(result="W", date="2000-01-29", promo="ECW",
         event="Hardcore TV", opponent="C.W. Anderson",
         stip="His last televised ECW match", title=""),
    # ---- indies
    dict(result="W", date="2002-06-10", promo="IND", type="multi",
         event="Hardcore Homecoming", opponent="Terry Funk & Shane Douglas",
         stip="Three-way barbed wire match", title=""),
    # ---- TNA
    dict(result="W", date="2002-07-17", promo="TNA", landmark=True,
         event="NWA-TNA", opponent="Malice",
         stip="TNA debut, ladder match", title=""),
    dict(result="L", date="2004-08-04", promo="TNA",
         event="TNA", opponent="Raven", stip="Singles", title=""),
    dict(result="L", date="2005-09-11", promo="TNA",
         event="Unbreakable 2005", opponent="Abyss", stip="Singles", title=""),
    dict(result="L", date="2005-11-13", promo="TNA",
         event="Genesis 2005", opponent="Abyss", stip="Singles", title=""),
    dict(result="W", date="2005-12-11", promo="TNA", landmark=True,
         event="Turning Point 2005", opponent="Abyss",
         stip="The first Barbed Wire Massacre; TNA Match of the Year 2005", title=""),
    dict(result="L", date="2006-04-23", promo="TNA",
         event="Lockdown 2006", opponent="Samoa Joe",
         stip="His last TNA match before WWE", title="TNA X Division Championship"),
    # ---- WWE
    dict(result="NC", date="2006-06-11", promo="WWE", landmark=True,
         event="ECW One Night Stand 2006", opponent="Rey Mysterio",
         stip="No contest after both men went through a table", title="World Heavyweight Championship"),
    dict(result="L", date="2006-06-25", promo="WWE",
         event="Vengeance 2006", opponent="John Cena",
         stip="Extreme Lumberjack match", title=""),
    dict(result="W", date="2006-08-15", promo="WWE",
         event="WWE ECW", opponent="Rob Van Dam",
         stip="Ladder match for an ECW title shot", title=""),
    dict(result="L", date="2006-08-20", promo="WWE", landmark=True,
         event="SummerSlam 2006", opponent="Big Show",
         stip="Title match", title="ECW World Championship"),
    dict(result="L", date="2007-01-28", promo="WWE", type="multi",
         event="Royal Rumble 2007", opponent="The 2007 Rumble field",
         stip="Entered No. 7, eliminated by Kane", title=""),
    dict(result="W", date="2007-04-01", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 23, Detroit", opponent="The New Breed",
         stip="ECW Originals, with Rob Van Dam, The Sandman and Tommy Dreamer", title=""),
    dict(result="L", date="2007-04-03", promo="WWE", type="tag",
         event="WWE ECW", opponent="The New Breed",
         stip="Rematch, two nights after WrestleMania", title=""),
    dict(result="L", date="2007-05-01", promo="WWE", type="multi",
         event="WWE ECW", opponent="Four-way field",
         stip="No. 1 contender four-way won by Rob Van Dam; his last WWE match", title=""),
    # ---- TNA 2010
    dict(result="L", date="2010-08-08", promo="TNA",
         event="Hardcore Justice 2010", opponent="Rob Van Dam", stip="Singles", title=""),
    dict(result="L", date="2010-09-05", promo="TNA",
         event="No Surrender 2010", opponent="Douglas Williams",
         stip="Title match", title="TNA X Division Championship"),
    # ---- later indies, Impact
    dict(result="W", date="2012-01-14", promo="IND",
         event="Evolve, ECW Arena", opponent="Justin Credible",
         stip="The last wrestling event in the ECW Arena", title=""),
    dict(result="W", date="2014-10-18", promo="IND",
         event="WWL", opponent="Balls Mahoney",
         stip="Title change", title="WWL Extreme Championship"),
    dict(result="L", date="2018-08-17", promo="IND",
         event="GCW", opponent="Nick Gage", stip="Singles", title=""),
    dict(result="L", date="2019-04-04", promo="TNA", type="tag",
         event="United We Stand 2019", opponent="The Lucha Bros",
         stip="Tag, with Rob Van Dam", title=""),
    dict(result="W", date="2020-03-24", promo="TNA", type="tag",
         event="Impact Wrestling", opponent="Ohio Versus Everything",
         stip="Tag, with Rhino; his last TNA match", title=""),
    # ---- the last one
    dict(result="W", date="2025-04-18", promo="IND", landmark=True,
         event="Joey Janela's Spring Break 9, Las Vegas", opponent="Joey Janela",
         stip="No-rope barbed wire, pinfall, 17:07, Arabian Facebuster; his final match", title=""),
]

DATA = dict(
    slug="sabu",
    name="Sabu",
    realname="Terrance Michael Brunk",
    epithet="The Homicidal, Suicidal, Genocidal Maniac",
    hook="Record, Titles & the Wire",
    art="sabu",

    meta_desc=("Sabu (Terry Brunk), 1963-2025: The Sheik's nephew, FMW, two-time ECW World "
               "champion, ECW tag champion with Rob Van Dam, the Born to Be Wired barbed-wire "
               "win over Terry Funk, IWGP Junior champion, TNA, WWE ECW, and a final match in 2025."),
    og_desc=("The Sheik's nephew who threw himself through tables for three decades: two ECW "
             "World titles, three ECW tag titles, the 1997 barbed-wire title win over Terry Funk, "
             "and a final win in April 2025, weeks before he died."),
    tw_desc="Sabu, 1963-2025: two-time ECW World champion, Rob Van Dam's partner, and the man who taped his own arm shut.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1985",
    height_imp="6&#8242;0&#8243;",
    weight_lb="235",
    vitals_tagline="Homicidal, suicidal, genocidal",
    support_note="Read &middot; Watch &middot; Remember",
    sp_items=[
        dict(ic="WWE", title="WWE's tribute", sub="WWE.com, May 11, 2025",
             tag="Read", href="https://www.wwe.com/article/sabu-passes-away"),
        dict(ic="DOC", title="SABU documentary", sub="Kinema, 2025",
             tag="Watch", href="https://kinema.com/films/sabu-4gd7a"),
        dict(ic="WP", title="Full biography", sub="Wikipedia, with the full title list",
             tag="Read", href="https://en.wikipedia.org/wiki/Sabu_(wrestler)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Two-time ECW World champion &middot; The Sheik&rsquo;s nephew &middot; Rob Van Dam&rsquo;s partner",
    hero_tag="Lansing, Michigan &middot; billed from Bombay, Michigan &middot; <em>FMW &middot; ECW &middot; "
             "New Japan &middot; WCW &middot; TNA &middot; WWE &middot; 1985&ndash;2025</em>",
    now_label="1963&ndash;2025",
    now_bold="Died May 11, 2025, at 60",
    now_tail=(" &middot; in Las Vegas, 23 days after his final match &middot; Wrestling Observer "
              "Hall of Fame, Class of 2025"),
    hstats=[
        dict(value="2", x=True,  label="ECW World Heavyweight reigns"),
        dict(value="3", x=True,  label="ECW Tag Team reigns"),
        dict(value="1", x=True,  label="IWGP Junior reign"),
        dict(value="40", x=False, label="Years from debut to last match"),
    ],
    ghost_link="From The Sheik's ring to the last barbed-wire match",
    vlabel="Est. 1985 &middot; Lansing, Michigan",
    mono="S",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Sabu</b> was Terry Brunk, born December 12, 1963, in Lansing, Michigan, and trained "
        "by his uncle, Ed Farhat, the original Sheik. He debuted in 1985 in Ontario as Terry "
        "S.R. and wrestled in his uncle's Big Time Wrestling. In 1991 he toured Japan with "
        "Farhat, and in FMW he learned the fire and barbed wire that defined him. On May 6, "
        "1992 he and The Sheik faced Atsushi Onita and Tarzan Goto in a Fire Death Match. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">ECW World Heavyweight Championship reigns, 1993 and 1997</span></span>'
        "He arrived in ECW on October 1, 1993 at NWA Bloodfest as a heel with a handler "
        "named 911. He won the title from Shane Douglas in his second match and added the "
        "Television title from Terry Funk on November 13. In 1994 he finished second to "
        "Toshiaki Kawada in the Wrestling Observer's Wrestler of the Year voting.",

        "His style was the draw. He leapt off chairs into corners and onto tables, then put the "
        "chair under his opponent and dropped a leg across it. Paul Heyman fired him publicly in "
        "April 1995 after he skipped an ECW title match to work for New Japan. That year he won "
        "the IWGP Junior Heavyweight Championship from Koji Kanemoto at the Fukuoka Dome and had "
        "a two-month WCW run that ended after his Halloween Havoc win over Mr. J.L. He came "
        "back to ECW at November to Remember 1995 and stayed until February 2000. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">20:38</span>'
        '<span class="pull-cap">Born to Be Wired, August 9, 1997: Sabu pins Terry Funk inside barbed-wire ropes for the ECW World title</span></span>'
        "The 1996 rivalry with Rob Van Dam, his training partner, turned into ECW's best-known "
        "team, managed by Bill Alfonso.",

        "Taz beat him at Barely Legal, ECW's first pay-per-view, in April 1997, and Sabu beat "
        "Taz back at Wrestlepalooza. On August 9, 1997, at the ECW Arena, he beat Terry Funk in "
        "a match with barbed wire in place of the ropes. He tore his bicep open on the wire and "
        "taped it shut to keep going, and he left as ECW World Heavyweight Champion. Shane "
        "Douglas took the belt eight days later. With Van Dam he won the ECW World Tag Team "
        "Championship twice in 1998, once in Tokyo. He lost the FTW title to Taz in a 1999 "
        "unification match.",

        "After ECW he was a touring headliner. He held the NWA World Heavyweight Championship "
        "for 38 days from November 14, 2000. In TNA he beat Abyss in the first Barbed Wire "
        "Massacre, the company's 2005 Match of the Year. WWE signed him in April 2006 for the "
        "revived ECW. He fought Rey Mysterio to a no contest at One Night Stand, lost to Big Show "
        "for the ECW Championship at SummerSlam, and won with the ECW Originals at WrestleMania "
        "23 in Detroit. WWE released him on May 16, 2007. He returned to TNA in 2010 and worked "
        "independents, Impact and one AEW night in 2023 as Chris Jericho's enforcer.",

        "Sabu wrestled his last match on April 18, 2025, at Joey Janela's Spring Break 9 in Las "
        "Vegas on WrestleMania 41 weekend. Janela said he did not know until hours before whether "
        "it would happen. Sabu won a no-rope barbed wire match with the Arabian Facebuster. Bill "
        "Alfonso and The Sandman came out, and Janela handed him his Indie Wrestling Hall of Fame "
        "plaque. Terry Brunk died on May 11, 2025, in Las Vegas, at 60. No cause of death was "
        "officially announced. WWE, AEW and GCW paid tribute that day. He is not in the WWE Hall "
        "of Fame. The Wrestling Observer inducted him in November 2025.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["ECW", "FMW", "NJPW", "WCW", "BJW", "TNA", "WWE", "IND"],
        promo_labels={"ECW": "ECW", "FMW": "FMW", "NJPW": "New Japan", "WCW": "WCW",
                      "BJW": "Big Japan", "TNA": "TNA / Impact", "WWE": "WWE", "IND": "Indies"},
        stats=[
            ("2&times;", "ECW World titles"),
            ("3&times;", "ECW Tag titles"),
            ("1&times;", "ECW TV title"),
            ("1&times;", "IWGP Junior title"),
            ("2005",     "TNA Match of the Year"),
            ("2025",     "Last match, a win"),
        ],
        lead=("Fifty-seven documented bouts from 1993 to 2025, a highlight subset and not a career "
              "count. No career win&ndash;loss total is published because none was verified. Bouts "
              "with no recorded result, such as the 1992 FMW Fire Death Match, are told in the "
              "overview instead. Filter by promotion or match type, tap a column header to sort, "
              "and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches that made Sabu. No star rating was confirmed for any of them, so "
                    "each card shows a dash."),
    signature=[
        dict(rating="&mdash;", event="Born to Be Wired 1997", opponent="Terry Funk",
             stip="Barbed-wire ropes, ECW World title", url="/matches/terry-funk-vs-sabu-born-to-be-wired-1997/"),
        dict(rating="&mdash;", event="CyberSlam 1997", opponent="The Eliminators",
             stip="Tables and Ladders, with Rob Van Dam"),
        dict(rating="&mdash;", event="Wrestlepalooza 1997", opponent="Taz",
             stip="The win after Barely Legal"),
        dict(rating="&mdash;", event="Turning Point 2005, TNA", opponent="Abyss",
             stip="First Barbed Wire Massacre"),
        dict(rating="&mdash;", event="Wrestling Dontaku 1995", opponent="Koji Kanemoto",
             stip="IWGP Junior Heavyweight title"),
        dict(rating="&mdash;", event="Spring Break 9, 2025", opponent="Joey Janela",
             stip="No-rope barbed wire, the final match"),
    ],

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "ECW World Heavyweight"),
            ("3&times;", "ECW World Tag Team"),
            ("1&times;", "NWA World Heavyweight"),
            ("0",        "WWE titles"),
        ],
        lead=("ECW gave him everything it had: the world title twice, the TV title, the tag titles "
              "with two partners and the FTW belt. He also held world titles in the NWA, XPW and "
              "3PW. He never won a WWE championship."),
        rows=[
            dict(ic="ECW", name="ECW World Heavyweight Championship", count="2",
                 sub="October 2, 1993, NWA Bloodfest, from Shane Douglas, 85 days, lost to Terry Funk at "
                     "Holiday Hell &middot; <b>August 9, 1997</b>, Born to Be Wired, from Funk, 8 days, "
                     "lost to Douglas in a three-way at Hardcore Heaven"),
            dict(ic="TV", name="ECW World Television Championship", count="1",
                 sub="November 13, 1993, November to Remember, from Terry Funk &middot; lost to the "
                     "Tazmaniac on Hardcore TV, March 15, 1994"),
            dict(ic="T", name="ECW World Tag Team Championship", count="3",
                 sub="With the Tazmaniac, February 4, 1995, Double Tables, over The Public Enemy &middot; "
                     "with Rob Van Dam, July 1, 1998, over Chris Candido and Lance Storm, lost October 1998 "
                     "&middot; with Van Dam, December 13, 1998 in Tokyo, over the Dudley Boyz, lost April "
                     "1999 &middot; 244 days for the two Van Dam reigns"),
            dict(ic="FTW", name="FTW Heavyweight Championship", count="1",
                 sub="December 23, 1998, over Taz and Justin Credible &middot; lost to Taz in the "
                     "unification match at Living Dangerously, March 21, 1999"),
            dict(ic="IW", name="IWGP Junior Heavyweight Championship", count="1",
                 sub="May 3, 1995, Fukuoka Dome, from Koji Kanemoto &middot; lost back to Kanemoto "
                     "June 14, 1995, Nippon Budokan"),
            dict(ic="UWA", name="UWA World Junior Light Heavyweight Championship", count="1",
                 sub="November 23, 1995, from Gran Hamada &middot; lost to El Samurai December 1, 1995"),
            dict(ic="NWA", name="NWA World Heavyweight Championship", count="1",
                 sub="November 14, 2000, Tampa, Florida &middot; 38 days, per the NWA"),
            dict(ic="XPW", name="XPW World Heavyweight Championship", count="1",
                 sub="Won a tournament for the vacant title April 29, 2000 &middot; stripped May 2001"),
            dict(ic="3PW", name="3PW World Heavyweight Championship", count="1",
                 sub="October 19, 2002 &middot; lost to Gary Wolfe, December 2002"),
            dict(ic="WWL", name="WWL Extreme Championship", count="1",
                 sub="October 18, 2014, from Balls Mahoney"),
            dict(ic="MY", name="TNA Match of the Year", count="1",
                 sub="2005 &middot; the first Barbed Wire Massacre, with Abyss, Turning Point"),
            dict(ic="HOF", name="Halls of fame", count="3",
                 sub="Hardcore Hall of Fame, 2009 &middot; Indie Wrestling Hall of Fame, 2024 &middot; "
                     "Wrestling Observer Hall of Fame, Class of 2025 &middot; not in the WWE Hall of Fame"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He wrestled alone and talked through other people. These are the partners.",
        cards=[
            dict(era="FMW &middot; 1991&ndash;1994",
                 name="The Sheik's corner",
                 members="Sabu, The Sheik",
                 desc="His uncle trained him and brought him to Japan. Together they faced Atsushi "
                      "Onita and Tarzan Goto in a Fire Death Match on May 6, 1992. In 1995 The Sheik "
                      "fireballed Mr. J.L. after Sabu's Halloween Havoc win."),
            dict(era="ECW &middot; 1995",
                 name="Sabu &amp; the Tazmaniac",
                 members="Sabu, the Tazmaniac",
                 desc="His first ECW opponent became his partner after the July 1994 face turn. They "
                      "won the tag titles from The Public Enemy on February 4, 1995 and lost them "
                      "about three weeks later."),
            dict(era="ECW &middot; 1996&ndash;1999",
                 name="Rob Van Dam &amp; Sabu",
                 members="Sabu, Rob Van Dam; managed by Bill Alfonso",
                 desc="Rivals in 1996, then partners. Two ECW tag title reigns in 1998, the second "
                      "won in Tokyo over the Dudley Boyz. Van Dam later executive-produced the 2025 "
                      "documentary about Sabu."),
            dict(era="WWE &middot; 2007",
                 name="The ECW Originals",
                 members="Sabu, Rob Van Dam, The Sandman, Tommy Dreamer",
                 desc="Beat the New Breed at WrestleMania 23 in Detroit on April 1, 2007 and lost "
                      "the rematch two nights later."),
            dict(era="AAA &middot; TNA &middot; 2007&ndash;2010",
                 name="La Legi&oacute;n Extranjera, then EV 2.0",
                 members="Konnan's group in AAA; EV 2.0 in TNA",
                 desc="Announced for Tripleman&iacute;a XV in July 2007, he joined Konnan's La Legi&oacute;n "
                      "Extranjera. In TNA in 2010 he joined EV 2.0."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for most of 40 years. The billing changed more than the man did.",
        cards=[
            dict(mono="SR", era="Ontario &middot; Michigan &middot; 1985&ndash;1990", name="Terry S.R.",
                 desc="His debut name in Midwest Championship Wrestling, and the years in his "
                      "uncle's Big Time Wrestling. He also worked as Terry Snuka."),
            dict(mono="EB", era="USWA &middot; Japan &middot; 1991&ndash;1992", name="Sabu the Elephant Boy",
                 desc="Also The Great Sabu, Samu and Sabu of the Jungle. Sources differ on where the "
                      "Sabu name started: Toledo, or a 1991 USWA tour by his own account."),
            dict(mono="911", era="ECW &middot; 1993&ndash;1994", name="The silent heel",
                 desc="Billed from Bombay, Michigan, and led to the ring by a handler, 911. He won "
                      "the title in his second ECW match."),
            dict(mono="HSG", era="ECW &middot; 1994&ndash;2000", name="The Homicidal, Suicidal, Genocidal Maniac",
                 desc="The face run with Bill Alfonso as manager, the chair launches and Rob Van Dam. "
                      "This is the Sabu of Born to Be Wired."),
            dict(mono="EO", era="TNA &middot; WWE &middot; 2002&ndash;2010", name="The ECW original",
                 desc="The barbed-wire specialist in TNA and the returning legend on WWE's ECW brand."),
            dict(mono="SG", era="Indies &middot; 2011&ndash;2025", name="The legend on tour",
                 desc="Managed by Melissa Coates, working independents, Impact and GCW, and the "
                      "author of a 2019 memoir, Scars, Silence, &amp; Superglue."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Michigan to Philadelphia to Las Vegas, with stops on three continents.",
        rows=[
            dict(year="1985", title="Debut",
                 desc="Trained by The Sheik, he debuts as Terry S.R. for Midwest Championship Wrestling in Ontario."),
            dict(year="1991", title="Japan with his uncle",
                 desc="Tours Japan with Farhat and works FMW, wrestling Atsushi Onita and Tarzan Goto "
                      "in a Fire Death Match on May 6, 1992."),
            dict(year="1993", title="ECW champion in his second match",
                 desc="Debuts at NWA Bloodfest on October 1, takes the title from Shane Douglas, adds "
                      "the TV title on November 13, and loses the big belt to Terry Funk on December 26."),
            dict(year="1994", title="Turns face",
                 desc="Teams with the Tazmaniac at Heat Wave on July 16, loses his last FMW match to "
                      "Hayabusa on August 28, and is runner-up for the Observer's Wrestler of the Year."),
            dict(year="1995", title="Fired, New Japan, WCW",
                 desc="Wins the ECW tag titles with the Tazmaniac on February 4. Heyman fires him in "
                      "April. He wins the IWGP Junior title on May 3, debuts on Nitro on September 11, "
                      "and returns to ECW on November 18."),
            dict(year="1996", title="Van Dam",
                 desc="Feuds with Rob Van Dam, which ends with the two as partners. Big Japan and All "
                      "Japan tours."),
            dict(year="1997", title="Born to Be Wired",
                 desc="Loses to Taz at Barely Legal on April 13 and beats him at Wrestlepalooza. On "
                      "August 9 he beats Terry Funk in the barbed-wire match for the ECW World title "
                      "and loses it to Shane Douglas on August 17."),
            dict(year="1998", title="Tag champions twice",
                 desc="Wins the ECW tag titles with Van Dam on July 1 and again on December 13 in "
                      "Tokyo; takes the FTW title on December 23."),
            dict(year="2000", title="Leaves ECW; NWA champion",
                 desc="Last ECW match on February 26. Wins the XPW title tournament on April 29 and "
                      "the NWA World Heavyweight Championship on November 14."),
            dict(year="2002", title="TNA",
                 desc="Wins a three-way barbed wire match over Funk and Douglas on June 10 and debuts "
                      "in TNA on July 17 with a ladder match win over Malice."),
            dict(year="2005", title="Barbed Wire Massacre",
                 desc="Beats Abyss at Turning Point on December 11, TNA's Match of the Year."),
            dict(year="2006", title="WWE's ECW",
                 desc="Signs April 23. No contest with Rey Mysterio at One Night Stand on June 11; "
                      "loses to Big Show for the ECW title at SummerSlam on August 20."),
            dict(year="2007", title="WrestleMania 23",
                 desc="Wins with the ECW Originals in Detroit on April 1. Released May 16. Joins AAA's "
                      "La Legi&oacute;n Extranjera."),
            dict(year="2010", title="Back to TNA",
                 desc="Loses to Van Dam at Hardcore Justice, joins EV 2.0, and is released after "
                      "Turning Point on November 7."),
            dict(year="2012", title="Last night at the ECW Arena",
                 desc="Beats Justin Credible on January 14 at the building's final wrestling event."),
            dict(year="2019", title="Memoir and Impact",
                 desc="Publishes Scars, Silence, &amp; Superglue and works Impact dates with Van Dam; "
                      "his last TNA match is March 24, 2020."),
            dict(year="2024", title="Indie Wrestling Hall of Fame",
                 desc="Inducted in Philadelphia on WrestleMania 40 weekend. He did not attend."),
            dict(year="2025", title="The final match, then his death",
                 desc="Beats Joey Janela in a no-rope barbed wire match on April 18 in Las Vegas. Dies "
                      "May 11 in Las Vegas. The SABU documentary premieres September 15. The Wrestling "
                      "Observer inducts him in November."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who bled with him.",
        cards=[
            dict(name="Taz",
                 desc="His ECW debut opponent as the Tazmaniac, the man who took his TV title, then "
                      "his tag partner. They split in 1997: Taz won at Barely Legal, Sabu at "
                      "Wrestlepalooza. Taz won the 1999 unification match. Taz wrote a foreword to "
                      "Sabu's memoir."),
            dict(name="Terry Funk",
                 desc="Took the ECW title from him in 1993. Lost it to him in 1997 inside barbed-wire "
                      "ropes at Born to Be Wired. They met again in a three-way barbed wire match in "
                      "2002."),
            dict(name="Rob Van Dam",
                 desc="Training partner, 1996 rival, two-time tag partner, and a WWE and TNA opponent. "
                      "Van Dam executive-produced the documentary about Sabu's last match."),
            dict(name="The Sandman",
                 desc="A three-match gimmick series: Tables and Ladders, Stairway to Hell and Dueling "
                      "Canes, 1997&ndash;1998. Sandman came out at Sabu's final match."),
            dict(name="Shane Douglas",
                 desc="Lost the title to Sabu in 1993 and took it from him in 1997, eight days into "
                      "his second reign."),
            dict(name="Abyss",
                 desc="Beat Sabu twice in TNA in 2005, then lost the first Barbed Wire Massacre, the "
                      "company's Match of the Year."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="A memoir, a documentary and a run of wrestling games.",
        rows=[
            dict(when="2019", title="Scars, Silence, &amp; Superglue", kind="Book",
                 desc="His memoir, written with Kenny Casanova, with forewords by Rob Van Dam and Taz."),
            dict(when="2025", title="SABU", kind="Film",
                 desc="Documentary directed by Joe Clarke, executive-produced by Rob Van Dam. It follows "
                      "him to his final match and covers his death. Premiered September 15, 2025 on Kinema."),
            dict(when="2016", title="Traveling the Stars", kind="TV",
                 desc="Guest on the Viceland series, September 8, 2016."),
            dict(when="2000", title="ECW Hardcore Revolution", kind="Game",
                 desc="Playable in the ECW games era, then in Legends of Wrestling and Legends of "
                      "Wrestling II."),
            dict(when="Games", title="Later video games", kind="Game",
                 desc="Showdown: Legends of Wrestling, Backyard Wrestling: Don't Try This at Home, and "
                      "WWE SmackDown vs. Raw 2008."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("2nd",  "1994 Wrestler of the Year vote"),
            ("8",    "Days, second ECW title reign"),
            ("2025", "Observer Hall of Fame"),
        ],
        rows=[
            dict(name="ECW champion in his second ECW match",
                 sub="Debuted October 1, 1993; beat Shane Douglas for the title on October 2."),
            dict(name="Runner-up for 1994 Wrestler of the Year",
                 sub="Wrestling Observer voting, behind Toshiaki Kawada."),
            dict(name="Won the ECW title inside barbed-wire ropes",
                 sub="Born to Be Wired, August 9, 1997, pinfall over Terry Funk at 20:38, after tearing "
                     "his bicep on the wire."),
            dict(name="World titles in four promotions",
                 sub="ECW (twice), NWA (2000), XPW (2000) and 3PW (2002)."),
            dict(name="IWGP Junior Heavyweight Champion",
                 sub="Beat Koji Kanemoto at the Fukuoka Dome, May 3, 1995."),
            dict(name="A tag title win in Tokyo",
                 sub="With Rob Van Dam over the Dudley Boyz at ECW/FMW Supershow II, December 13, 1998."),
            dict(name="Won the first Barbed Wire Massacre",
                 sub="Over Abyss at TNA Turning Point, December 11, 2005, the TNA Match of the Year."),
            dict(name="A WrestleMania win in his hometown",
                 sub="With the ECW Originals at WrestleMania 23 in Detroit, April 1, 2007."),
            dict(name="Won his final match",
                 sub="Pinned Joey Janela at Spring Break 9, April 18, 2025, 40 years after his debut."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Wikipedia lists "
                  "many more regional titles than shown here; that list was not verified line by line."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="WWE's statement on his passing", href="https://www.wwe.com/article/sabu-passes-away"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Sabu_(wrestler)"),
        dict(k="Wikipedia", v="Born to Be Wired (1997) card", href="https://en.wikipedia.org/wiki/Born_to_Be_Wired"),
        dict(k="ESPN", v="Obituary, May 11, 2025",
             href="https://www.espn.ph/wwe/story/_/id/45098970/hardcore-pro-wrestling-legend-sabu-dies-60"),
        dict(k="POST Wrestling", v="Spring Break 9 results, the final match", href="https://www.postwrestling.com/?p=114288"),
        dict(k="POST Wrestling", v="Wrestling Observer Hall of Fame, Class of 2025", href="https://www.postwrestling.com/?p=125379"),
        dict(k="NWA", v="Remembering Sabu, former NWA World champion",
             href="https://www.nationalwrestlingalliance.com/news/remembering-sabu-former-nwa-worlds-heavyweight-champion"),
        dict(k="Philadelphia Inquirer", v="The SABU documentary",
             href="https://www.inquirer.com/sports/ecw-legend-sabu-documentary-rob-van-dam-20250913.html"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/sabu.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="When did Sabu die?",
            a="Terry Brunk died on May 11, 2025, in Las Vegas, at 60, 23 days after his final match. "
              "WWE and AEW confirmed his death that day. No cause of death was officially announced.",
            q_ld="When did the wrestler Sabu die?",
            a_ld="Sabu, whose real name was Terry Brunk, died on May 11, 2025, in Las Vegas, Nevada, at "
                 "age 60, as widely reported. His death came 23 days after his final match. No cause of "
                 "death was officially announced."),
        dict(
            q="What was Sabu's last match?",
            a="A no-rope barbed wire match against Joey Janela at GCW's Joey Janela's Spring Break 9 in "
              "Las Vegas on April 18, 2025, WrestleMania 41 weekend. Sabu won by pinfall at 17:07 with "
              "the Arabian Facebuster. Bill Alfonso and The Sandman appeared.",
            q_ld="What was Sabu's final wrestling match?",
            a_ld="Sabu's final match was a no-rope barbed wire match against Joey Janela at GCW Joey "
                 "Janela's Spring Break 9 in Las Vegas on April 18, 2025. Sabu won by pinfall in 17 "
                 "minutes and 7 seconds."),
        dict(
            q="Was Sabu related to The Sheik?",
            a="Yes. Ed Farhat, the original Sheik, was his uncle and trained him. They toured Japan "
              "together and teamed in an FMW Fire Death Match in 1992.",
            q_ld="Was Sabu The Sheik's nephew?",
            a_ld="Yes. Sabu, Terry Brunk, was the nephew of Ed Farhat, the original Sheik, who trained "
                 "him and later accompanied him in FMW and WCW."),
        dict(
            q="Were Sabu and Rob Van Dam related?",
            a="No. They trained together and became partners after feuding in 1996. They won the ECW "
              "World Tag Team Championship twice in 1998. Van Dam executive-produced the 2025 SABU "
              "documentary.",
            q_ld="Were Sabu and Rob Van Dam brothers?",
            a_ld="No. Sabu and Rob Van Dam were training partners and tag team partners, not relatives. "
                 "They won the ECW World Tag Team Championship twice in 1998."),
        dict(
            q="Who won Terry Funk vs. Sabu at Born to Be Wired 1997?",
            a="Sabu. He pinned Terry Funk at 20:38 in the main event on August 9, 1997, at the ECW Arena "
              "in Philadelphia, and won the ECW World Heavyweight Championship. Barbed wire replaced "
              "the ropes. Sabu tore his bicep open on it and taped it shut to keep going.",
            q_ld="Who won the Terry Funk vs. Sabu barbed wire match at Born to Be Wired 1997?",
            a_ld="Sabu won. He pinned Terry Funk in a barbed wire match on August 9, 1997, at the ECW "
                 "Arena in Philadelphia and won the ECW World Heavyweight Championship. He lost the title "
                 "to Shane Douglas eight days later."),
        dict(
            q="How many times was Sabu ECW World Heavyweight Champion?",
            a="Twice: from October 2, 1993 (85 days, won from Shane Douglas) and from August 9, 1997 (8 "
              "days, won from Terry Funk). He also held the ECW TV title once, the ECW tag titles three "
              "times and the FTW title once.",
            q_ld="How many times was Sabu ECW World Heavyweight Champion?",
            a_ld="Sabu was ECW World Heavyweight Champion twice, winning the title on October 2, 1993 "
                 "and August 9, 1997. He also held the ECW World Television Championship once and the "
                 "ECW World Tag Team Championship three times."),
        dict(
            q="Is Sabu in the WWE Hall of Fame?",
            a="No, as of November 9, 2026. The Class of 2026 did not include him. He is in the Wrestling "
              "Observer Hall of Fame (Class of 2025), the Indie Wrestling Hall of Fame (2024) and the "
              "Hardcore Hall of Fame (2009).",
            q_ld="Is Sabu in the WWE Hall of Fame?",
            a_ld="No. As of November 9, 2026, Sabu has not been inducted into the WWE Hall of Fame. He "
                 "was inducted into the Wrestling Observer Hall of Fame in 2025 and the Indie Wrestling "
                 "Hall of Fame in 2024."),
        dict(
            q="Did Sabu wrestle in WCW?",
            a="Briefly, in 1995. He debuted on Nitro on September 11, beat Mr. J.L. at Halloween Havoc on "
              "October 29, and had his last WCW match against Disco Inferno on October 30.",
            q_ld="When did Sabu wrestle for WCW?",
            a_ld="Sabu wrestled for WCW from September to October 1995. He debuted on Monday Nitro on "
                 "September 11, 1995, and beat Mr. J.L. at Halloween Havoc on October 29, 1995."),
        dict(
            q="What did Sabu do in WWE?",
            a="He signed in April 2006 for the ECW revival. He fought Rey Mysterio to a no contest at One "
              "Night Stand, lost to John Cena at Vengeance and to Big Show for the ECW title at "
              "SummerSlam, and won with the ECW Originals at WrestleMania 23. WWE released him on May "
              "16, 2007.",
            q_ld="What did Sabu do in WWE?",
            a_ld="Sabu wrestled for WWE from 2006 to 2007 on the revived ECW brand. He challenged Rey "
                 "Mysterio for the World Heavyweight Championship and Big Show for the ECW Championship, "
                 "and won with the ECW Originals at WrestleMania 23. He was released on May 16, 2007."),
        dict(
            q="Did Sabu hold a TNA title?",
            a="No. He lost X Division title matches to Samoa Joe at Lockdown 2006 and to Douglas Williams "
              "in 2010. His TNA honor was the 2005 Match of the Year, the first Barbed Wire Massacre, "
              "won over Abyss.",
            q_ld="Did Sabu win a championship in TNA?",
            a_ld="No. Sabu challenged for the TNA X Division Championship in 2006 and 2010 but did not "
                 "win it. His win over Abyss in the first Barbed Wire Massacre in December 2005 was "
                 "named TNA Match of the Year."),
        dict(
            q="What were Sabu's signature moves?",
            a="The Air Sabu, a leap off a steel chair into a cornered opponent, and the Arabian Facebuster "
              "and Arabian Skullcrusher, leg drops with a steel chair. He won his final match with the "
              "Arabian Facebuster.",
            q_ld="What was Sabu's finishing move?",
            a_ld="Sabu's best-known moves were the Arabian Facebuster and Arabian Skullcrusher, leg drops "
                 "using a steel chair, and the Air Sabu, a chair-assisted leap into a cornered opponent."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Terrance Michael Brunk"),
        dict(label="Born", value="December 12, 1963", sub="Lansing, Michigan"),
        dict(label="Died", value="May 11, 2025",
             sub="Las Vegas &middot; age 60 as widely reported; court documents gave 61"),
        dict(label="Billed from", value="Bombay, Michigan", sub="also Bombay, India, and Saudi Arabia"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm, billed"),
        dict(label="Weight", value="235 lb", sub="107 kg, billed"),
        dict(label="Trained by", value="The Sheik", sub="his uncle, Ed Farhat"),
        dict(label="Debut", value="1985", sub="as Terry S.R., Ontario"),
        dict(label="Last match", value="April 18, 2025",
             sub="W over Joey Janela, Spring Break 9, Las Vegas"),
        dict(label="Signature", value="Arabian Facebuster &middot; Air Sabu"),
        dict(label="Managers", value="Bill Alfonso &middot; Melissa Coates"),
        dict(label="Hall of Fame", value="Wrestling Observer, 2025", sub="not in the WWE Hall of Fame"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1963-12-12",
    bornplace="Lansing, Michigan, United States",
    nationality="United States",
    height_cm=183,
    weight_kg=107,
    ld=dict(
        alternateName=["Terry Brunk", "Terrance Michael Brunk", "The Great Sabu", "Sabu the Elephant Boy",
                       "Terry S.R."],
        award=["ECW World Heavyweight Championship (2 reigns, 1993 and 1997)",
               "ECW World Television Championship (1 reign, 1993-1994)",
               "ECW World Tag Team Championship (3 reigns: 1 with the Tazmaniac, 2 with Rob Van Dam)",
               "FTW Heavyweight Championship (1 reign, 1998-1999)",
               "IWGP Junior Heavyweight Championship (1 reign, 1995)",
               "UWA World Junior Light Heavyweight Championship (1 reign, 1995)",
               "NWA World Heavyweight Championship (1 reign, 2000)",
               "XPW World Heavyweight Championship (1 reign, 2000)",
               "3PW World Heavyweight Championship (1 reign, 2002)",
               "TNA Match of the Year (2005)",
               "Hardcore Hall of Fame (2009)",
               "Indie Wrestling Hall of Fame (2024)",
               "Wrestling Observer Newsletter Hall of Fame (Class of 2025)"],
        knowsAbout=["Professional wrestling", "Hardcore wrestling", "Extreme Championship Wrestling",
                    "Frontier Martial-Arts Wrestling", "New Japan Pro-Wrestling", "TNA Wrestling", "WWE"],
        description="Sabu (Terry Brunk, 1963-2025) was an American professional wrestler, the nephew "
                    "and trainee of The Sheik. A star of FMW in Japan and of ECW, he was a two-time "
                    "ECW World Heavyweight Champion, won the ECW World Tag Team Championship three "
                    "times, twice with Rob Van Dam, and beat Terry Funk for the title in a barbed wire "
                    "match at Born to Be Wired in 1997. He also held the IWGP Junior Heavyweight and NWA "
                    "World Heavyweight titles, wrestled for WCW, TNA and WWE's ECW brand, and won his "
                    "final match on April 18, 2025. He died on May 11, 2025, and was inducted into the "
                    "Wrestling Observer Hall of Fame that year.",
        sameAs=["https://en.wikipedia.org/wiki/Sabu_(wrestler)"],
    ),
)
