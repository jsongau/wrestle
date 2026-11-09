# -*- coding: utf-8 -*-
"""X-Pac (Sean Waltman) - dossier data.

Compiled November 9, 2026, from data/x-pac.md (every fact there carries a URL).
New page: no earlier Wrestle Lore page existed to harvest.

Status: his last match found is March 31, 2022 (GCW Spring Break 6). The latest
report found: on April 17, 2026 he and Kevin Nash inducted Dennis Rodman into the
WWE Hall of Fame (Wrestling Inc, April 18, 2026). Before that, March 2025
(Meltzer: reviewing WWE ID talent footage).

Health: only what he has said himself (1996 rehab, the 2022 torn biceps, the
2024 diverticulitis). Other personal material on Wikipedia is left out on
purpose; see the .md.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No star ratings. The Signature section uses dashes, as abyss.py does; no
    Meltzer rating for any of these matches was confirmed in an opened source.
  * No walk-out band. His entrance theme was not confirmed in an opened source.
  * No social links. No account was verified.
  * Bouts with no exact day or no named opponent in the sources (June 1997
    Cruiserweight loss, Judgment Day 1998, the August 9, 1999 tag win, the
    2007 NWA Heritage win, the April 2019 WrestleCon six-man, the July 8, 2002
    last WWE match, Survivor Series 1999) are in prose or titles, not the table.
  * The WCW World Tag Team title under "Wolfpac Rules" is not counted as a reign.
  * Chris Benoit: the No Way Out 2001 four-way is left out (site rule; not a
    career-defining bout).
"""

ROWS = [
    # ---- WWF, first run
    dict(result="L", date="1993-05-03", promo="WWF", landmark=True,
         event="WWF TV (taped April 26)", opponent="Doink the Clown",
         stip="TV debut as the Kamikaze Kid", title=""),
    dict(result="W", date="1993-05-17", promo="WWF", landmark=True,
         event="Raw", opponent="Razor Ramon",
         stip="Pinfall upset; the win that named the 1-2-3 Kid", title=""),
    dict(result="L", date="1993-08-30", promo="WWF",
         event="SummerSlam", opponent="Mike Rotunda", stip="Singles", title=""),
    dict(result="W", date="1993-11-24", promo="WWF", type="tag",
         event="Survivor Series", opponent="Four-on-four elimination",
         stip="On Razor Ramon's team; sole survivors with Marty Jannetty", title=""),
    dict(result="W", date="1994-01-10", promo="WWF", type="tag", landmark=True,
         event="Raw", opponent="The Quebecers",
         stip="With Marty Jannetty; first tag title reign", title="WWF Tag Team Championship"),
    dict(result="L", date="1994-01-17", promo="WWF", type="tag",
         event="Madison Square Garden", opponent="The Quebecers",
         stip="With Marty Jannetty; titles lost after about a week", title="WWF Tag Team Championship"),
    dict(result="L", date="1994-06-19", promo="WWF",
         event="King of the Ring", opponent="Owen Hart",
         stip="Tournament semifinal", title=""),
    dict(result="L", date="1994-07-11", promo="WWF", landmark=True,
         event="Raw", opponent="Bret Hart",
         stip="Title match WWE later ranked third best in Raw history", title="WWF Championship"),
    dict(result="W", date="1995-01-22", promo="WWF", type="tag", landmark=True,
         event="Royal Rumble", opponent="Bam Bam Bigelow & Tatanka",
         stip="With Bob Holly; tournament final for the vacant titles", title="WWF Tag Team Championship"),
    dict(result="L", date="1995-01-23", promo="WWF", type="tag",
         event="Raw", opponent="The Smoking Gunns",
         stip="With Bob Holly; a one-day reign ends", title="WWF Tag Team Championship"),
    dict(result="L", date="1995-08-27", promo="WWF",
         event="SummerSlam", opponent="Hakushi", stip="Singles", title=""),
    dict(result="L", date="1995-10-22", promo="WWF", type="tag",
         event="In Your House 4", opponent="The Smoking Gunns",
         stip="With Razor Ramon", title="WWF Tag Team Championship"),
    dict(result="W", date="1995-11-19", promo="WWF", type="tag",
         event="Survivor Series", opponent="Marty Jannetty's team",
         stip="Sole survivor, pinned Jannetty after Sycho Sid interfered", title=""),
    dict(result="L", date="1995-12-17", promo="WWF", type="tag",
         event="In Your House 5", opponent="Razor Ramon & Marty Jannetty",
         stip="With Sycho Sid", title=""),
    dict(result="L", date="1996-02-18", promo="WWF",
         event="In Your House 6", opponent="Razor Ramon",
         stip="Crybaby match", title=""),
    dict(result="L", date="1996-05-20", promo="WWF",
         event="Raw", opponent="Savio Vega",
         stip="Last match of his first WWF run", title=""),
    # ---- WCW
    dict(result="W", date="1996-09-23", promo="WCW", landmark=True,
         event="Nitro", opponent="Jim Duggan",
         stip="First WCW match, as Syxx of the nWo", title=""),
    dict(result="L", date="1996-10-27", promo="WCW",
         event="Halloween Havoc", opponent="Chris Jericho", stip="Singles", title=""),
    dict(result="W", date="1997-02-23", promo="WCW", landmark=True,
         event="SuperBrawl VII", opponent="Dean Malenko",
         stip="Pinfall", title="WCW Cruiserweight Championship"),
    dict(result="L", date="1997-08-09", promo="WCW",
         event="Road Wild", opponent="Ric Flair", stip="Singles", title=""),
    dict(result="W", date="1997-09-14", promo="WCW", type="tag",
         event="Fall Brawl", opponent="The Four Horsemen",
         stip="WarGames, with Kevin Nash, Buff Bagwell and Konnan", title=""),
    dict(result="L", date="1997-10-13", promo="WCW", type="tag",
         event="WCW", opponent="The Steiner Brothers",
         stip="With Scott Hall under Wolfpac Rules; not counted as a reign here",
         title="WCW World Tag Team Championship"),
    # ---- WWF, X-Pac
    dict(result="L", date="1998-07-26", promo="WWF",
         event="Fully Loaded", opponent="D'Lo Brown", stip="Singles", title=""),
    dict(result="W", date="1998-08-30", promo="WWF",
         event="SummerSlam", opponent="Jeff Jarrett", stip="Hair vs hair", title=""),
    dict(result="W", date="1998-09-21", promo="WWF", landmark=True,
         event="Raw", opponent="D'Lo Brown",
         stip="First European title reign", title="WWF European Championship"),
    dict(result="NC", date="1998-11-15", promo="WWF",
         event="Survivor Series", opponent="Steven Regal",
         stip="Double countout in the title tournament", title="WWF Championship (vacant)"),
    dict(result="L", date="1998-12-06", promo="WWF",
         event="Capital Carnage", opponent="The Rock",
         stip="Title match", title="WWF Championship"),
    dict(result="L", date="1999-02-15", promo="WWF",
         event="Raw", opponent="Shane McMahon",
         stip="Second reign ends", title="WWF European Championship"),
    dict(result="L", date="1999-03-28", promo="WWF",
         event="WrestleMania XV", opponent="Shane McMahon",
         stip="Title match lost after Triple H's Pedigree; Triple H turns on DX",
         title="WWF European Championship"),
    dict(result="W", date="1999-04-05", promo="WWF", type="tag", landmark=True,
         event="Raw", opponent="Jeff Jarrett & Owen Hart",
         stip="With Kane; first reign together", title="WWF Tag Team Championship"),
    dict(result="L", date="1999-04-25", promo="WWF",
         event="Backlash", opponent="Triple H", stip="Singles", title=""),
    dict(result="W", date="1999-05-23", promo="WWF", type="tag",
         event="Over the Edge", opponent="D'Lo Brown & Mark Henry",
         stip="With Kane; titles retained", title="WWF Tag Team Championship"),
    dict(result="L", date="1999-05-31", promo="WWF", type="tag",
         event="Raw", opponent="The Acolytes",
         stip="With Kane; titles lost", title="WWF Tag Team Championship"),
    dict(result="L", date="1999-06-27", promo="WWF",
         event="King of the Ring", opponent="Billy Gunn",
         stip="Tournament final", title=""),
    dict(result="L", date="1999-08-22", promo="WWF", type="tag",
         event="SummerSlam", opponent="Big Show & The Undertaker",
         stip="With Kane; second reign ends", title="WWF Tag Team Championship"),
    dict(result="L", date="1999-12-12", promo="WWF",
         event="Armageddon", opponent="Kane", stip="Steel cage", title=""),
    dict(result="W", date="2000-02-27", promo="WWF",
         event="No Way Out", opponent="Kane", stip="No Holds Barred", title=""),
    dict(result="L", date="2000-04-02", promo="WWF", type="tag",
         event="WrestleMania 2000", opponent="Kane & Rikishi",
         stip="With Road Dogg", title=""),
    dict(result="W", date="2000-06-25", promo="WWF", type="tag",
         event="King of the Ring", opponent="The Dudley Boyz",
         stip="Dumpster match, with Road Dogg and Tori", title=""),
    dict(result="W", date="2000-08-27", promo="WWF",
         event="SummerSlam", opponent="Road Dogg",
         stip="Low blow; the end of D-Generation X", title=""),
    dict(result="L", date="2000-09-24", promo="WWF",
         event="Unforgiven", opponent="Chris Jericho", stip="Singles", title=""),
    dict(result="L", date="2000-10-22", promo="WWF",
         event="No Mercy", opponent="Chris Jericho", stip="Steel cage", title=""),
    dict(result="W", date="2001-04-29", promo="WWF", type="tag",
         event="Backlash", opponent="The Dudley Boyz",
         stip="X-Factor", title=""),
    dict(result="L", date="2001-06-24", promo="WWF",
         event="King of the Ring", opponent="Jeff Hardy",
         stip="Title match", title="WWF Light Heavyweight Championship"),
    dict(result="W", date="2001-06-25", promo="WWF", landmark=True,
         event="Raw", opponent="Jeff Hardy",
         stip="Rematch the next night; first Light Heavyweight reign",
         title="WWF Light Heavyweight Championship"),
    dict(result="W", date="2001-07-30", promo="WWF",
         event="WWF TV", opponent="Billy Kidman",
         stip="Holds both lighter-weight titles at once", title="WCW Cruiserweight Championship"),
    dict(result="W", date="2001-08-19", promo="WWF",
         event="SummerSlam", opponent="Tajiri",
         stip="Second Light Heavyweight reign", title="WWF Light Heavyweight Championship"),
    dict(result="L", date="2001-10-11", promo="WWF",
         event="SmackDown", opponent="Billy Kidman",
         stip="Title lost", title="WCW Cruiserweight Championship"),
    # ---- TNA
    dict(result="L", date="2002-09-18", promo="TNA",
         event="TNA weekly PPV", opponent="Gauntlet field",
         stip="TNA debut, gauntlet match", title=""),
    dict(result="W", date="2002-10-09", promo="TNA", landmark=True,
         event="TNA weekly PPV", opponent="Eight-man ladder field",
         stip="Ladder match", title="TNA X Division Championship"),
    dict(result="W", date="2002-11-06", promo="TNA",
         event="TNA weekly PPV", opponent="Brian Lawler",
         stip="NWA World title tournament, first round; he left TNA after", title=""),
    dict(result="L", date="2003-06-18", promo="TNA", type="tag",
         event="TNA weekly PPV", opponent="Jeff Jarrett & Sting",
         stip="With AJ Styles", title=""),
    dict(result="W", date="2005-04-24", promo="TNA", type="tag",
         event="Lockdown", opponent="Planet Jarrett",
         stip="Lethal Lockdown, with B.G. James and Diamond Dallas Page", title=""),
    dict(result="L", date="2005-05-15", promo="TNA",
         event="Hard Justice", opponent="Raven",
         stip="Clockwork Orange House of Fun, replacing Jeff Hardy", title=""),
    dict(result="L", date="2005-07-17", promo="TNA",
         event="No Surrender", opponent="AJ Styles", stip="Singles", title=""),
    dict(result="L", date="2005-08-14", promo="TNA",
         event="Sacrifice", opponent="Jerry Lynn", stip="Singles", title=""),
    dict(result="W", date="2006-01-15", promo="TNA",
         event="Final Resolution", opponent="Raven", stip="Singles", title=""),
    dict(result="L", date="2010-01-17", promo="TNA", type="tag",
         event="Genesis", opponent="Beer Money",
         stip="With Kevin Nash", title=""),
    dict(result="L", date="2010-03-21", promo="TNA", type="tag",
         event="Destination X", opponent="Kevin Nash & Eric Young",
         stip="With Scott Hall; Nash then turned on Young", title=""),
    # ---- Independents
    dict(result="L", date="2011-04-16", promo="IND",
         event="Chikara, Rey de Voladores", opponent="El Generico",
         stip="Tournament final, as the 1-2-3 Kid", title=""),
    dict(result="L", date="2012-12-02", promo="IND", type="tag",
         event="Chikara, Under the Hood", opponent="The Young Bucks",
         stip="With Marty Jannetty", title="Chikara tag titles"),
    dict(result="L", date="2013-11-09", promo="IND", type="tag",
         event="House of Hardcore 3", opponent="Tommy Dreamer & Terry Funk",
         stip="With Lance Storm", title=""),
    dict(result="W", date="2014-06-14", promo="IND", type="tag",
         event="House of Hardcore 6", opponent="Gangrel & Matt Striker",
         stip="With Rikishi", title=""),
    dict(result="W", date="2022-02-25", promo="IND", type="tag",
         event="GCW Welcome to Heartbreak", opponent="Matt Cardona & Brian Myers",
         stip="With Joey Janela; he tore a biceps in this match", title=""),
    dict(result="L", date="2022-03-31", promo="IND", landmark=True,
         event="GCW Spring Break 6, Part 1", opponent="Joey Janela",
         stip="Wrestled with the torn biceps; his last match found", title=""),
]

DATA = dict(
    slug="x-pac",
    name="X-Pac",
    realname="Sean Michael Waltman",
    epithet="The 1-2-3 Kid",
    hook="Record, Titles & the Three Names",
    art="x-pac",

    meta_desc=("X-Pac (Sean Waltman): the 1-2-3 Kid who upset Razor Ramon on Raw in 1993, Syxx "
               "of the nWo and WCW Cruiserweight champion, D-Generation X, four WWF tag titles, "
               "TNA X Division champion, and a WWE Hall of Famer twice. Full sourced record."),
    og_desc=("1-2-3 Kid, Syxx, X-Pac: the Razor Ramon upset, the Kliq, the nWo, DX, tag titles "
             "with Jannetty, Holly and Kane, and Hall of Fame classes in 2019 and 2020, all sourced."),
    tw_desc="X-Pac: a 20-year-old upset Razor Ramon on Raw, then joined the nWo and DX and went into the Hall of Fame with both.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1991",
    height_imp="6&#8242;1&#8243;",
    weight_lb="212",
    vitals_tagline="1-2-3 Kid &middot; Syxx &middot; X-Pac",
    support_note="DX &middot; nWo &middot; Profile",
    sp_items=[
        dict(ic="DX", title="D-Generation X", sub="Hall of Fame 2019 · Wrestle Lore",
             tag="Read", href="/factions/d-generation-x/"),
        dict(ic="nWo", title="New World Order", sub="Hall of Fame Class of 2020 · Wrestle Lore",
             tag="Read", href="/factions/nwo/"),
        dict(ic="RR", title="Razor Ramon", sub="The 1993 upset · Wrestle Lore",
             tag="Read", href="/wrestlers/razor-ramon/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/x-pac"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2019 with DX &middot; Class of 2020 with the nWo &middot; 4&times; WWF tag champion",
    hero_tag="Minneapolis, Minnesota &middot; <em>PWA &middot; GWF &middot; WWF &middot; WCW &middot; "
             "TNA &middot; Chikara &middot; GCW &middot; 1991&ndash;2022 in the ring</em>",
    now_label="NOW",
    now_bold="Two-time Hall of Famer, podcaster",
    now_tail=(" &middot; inducted Dennis Rodman into the WWE Hall of Fame with Kevin Nash in "
              "April 2026; last match found March 31, 2022; hosts X-Pac 1, 2, 360"),
    hstats=[
        dict(value="4",    x=True,  label="WWF Tag Titles"),
        dict(value="2",    x=False, label="Hall of Fame Classes"),
        dict(value="1993", x=False, label="The Razor Upset"),
        dict(value="2",    x=True,  label="Cruiserweight Titles"),
    ],
    ghost_link="From the Lightning Kid to the only man inducted two years running",
    vlabel="Est. 1991 &middot; Minneapolis, Minnesota",
    mono="X",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Sean Waltman</b> got his WWF name from a single night. On Raw on May 17, 1993, a "
        "20-year-old billed as the Kid pinned Razor Ramon. The upset made him the "
        "<b>1-2-3 Kid</b>, and Razor took him under his wing. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">May 17, 1993</span>'
        '<span class="pull-cap">Raw: the Kid pins Razor Ramon and becomes the 1-2-3 Kid</span></span>'
        "He had debuted on WWF television two weeks earlier as the Kamikaze Kid, losing to Doink "
        "the Clown. Before that he was the Lightning Kid, a Minneapolis teenager trained by Boris "
        "and Joe Malenko, Masami Soranaka and Karl Gotch, who won light heavyweight titles in "
        "Minnesota's PWA and Texas' GWF. Within a year of the upset he was a tag champion twice "
        "over: with Marty Jannetty on January 10, 1994, and with Bob Holly at the 1995 Royal "
        "Rumble. On July 11, 1994 he lost to Bret Hart on Raw in a WWF title match that WWE later "
        "ranked third best in the show's history.",

        "Offstage he belonged to the Kliq, with Kevin Nash, Scott Hall, Shawn Michaels and Triple "
        "H. In November 1995 he turned on Razor with a fast count and joined Ted DiBiase's Million "
        "Dollar Corporation. He was in drug rehab in May 1996 and missed the Curtain Call. Then he "
        "followed Hall and Nash to <a href=\"/promotions/wcw/\">WCW</a>. On September 16, 1996 he "
        "was revealed as <b>Syxx</b>, a member of the <a href=\"/factions/nwo/\">nWo</a>. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">SuperBrawl VII</span>'
        '<span class="pull-cap">February 23, 1997: Syxx pins Dean Malenko for the WCW Cruiserweight title</span></span>'
        "He pinned Dean Malenko for the WCW Cruiserweight Championship at SuperBrawl VII on "
        "February 23, 1997, and lost it to Chris Jericho that June. Eric Bischoff fired him by "
        "FedEx in late 1997 while he was recovering from a neck injury. Waltman has said the "
        "firing was aimed at Hall and Nash.",

        "He came back to the WWF on Raw on March 30, 1998, the night after WrestleMania XIV, as "
        "<b>X-Pac</b> of <a href=\"/factions/d-generation-x/\">D-Generation X</a>. He beat Jeff "
        "Jarrett in a hair match at SummerSlam, won the European title twice from September 1998, "
        "and won the tag titles twice with Kane in 1999. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4&times;</span>'
        '<span class="pull-cap">WWF Tag Team Championship reigns: Jannetty, Holly, and Kane twice</span></span>'
        "He ended DX himself with a low blow on Road Dogg at SummerSlam 2000. In 2001 he formed "
        "X-Factor and held the WWF Light Heavyweight and WCW Cruiserweight titles at the same "
        "time, the first man to do it. Crowds booed him so steadily that year that the reaction "
        "got its own name: X-Pac heat. He left WWE in August 2002 and won the X Division "
        "Championship in <a href=\"/promotions/tna/\">TNA</a> on October 9, 2002.",

        "Two corrections to the usual summary. He is often listed as a WCW tag champion. He did "
        "defend the WCW World Tag Team Championship with Scott Hall under &ldquo;Wolfpac "
        "Rules,&rdquo; and they lost it to the Steiner Brothers on October 13, 1997, but this page "
        "does not count it as a reign of his. He is also often called retired since 2019. He said "
        "his April 2019 WrestleCon six-man tag was his last match, then wrestled twice for GCW in "
        "2022. The second of those, a loss to Joey Janela on March 31, 2022, is the last match "
        "found. He wrestled it with a biceps he had torn the month before.",

        "WWE inducted him twice in two years: with D-Generation X on April 6, 2019 in Brooklyn, "
        "and with the nWo in the Class of 2020, whose ceremony was held in 2021. Wikipedia "
        "records him as the first person inducted in consecutive years. He has hosted the "
        "podcast X-Pac 1, 2, 360 since September 2016. In January 2025 he said a 2024 bout of "
        "diverticulitis kept him in hospital for eight days and &ldquo;almost killed me,&rdquo; "
        "and that he was &ldquo;doing great now.&rdquo; In March 2025 the Wrestling Observer "
        "reported that he was reviewing footage of WWE ID talent for the company. In April 2026 "
        "he was back on the Hall of Fame stage, inducting Dennis Rodman with Kevin Nash as the "
        "Wolfpac theme played. That is the latest appearance found as of November 9, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "WCW", "TNA", "IND"],
        promo_labels={"WWF": "WWF", "WCW": "WCW", "TNA": "TNA", "IND": "Indies"},
        stats=[
            ("4&times;", "WWF Tag titles"),
            ("2&times;", "European titles"),
            ("2&times;", "Light Heavyweight"),
            ("2&times;", "Cruiserweight"),
            ("1&times;", "X Division"),
            ("2022",     "Last match found"),
        ],
        lead=("Sixty-five documented bouts and title changes from 1993 to 2022, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. Bouts with no exact date or no named opponent in the sources stay "
              "in the prose. Filter by promotion or match type, tap a column header to sort, and "
              "turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The nights the three names rest on. No Dave Meltzer star rating was verified "
                    "for any of them, so none is printed."),
    signature=[
        dict(rating="&mdash;", event="Raw 1993", opponent="Razor Ramon",
             stip="The upset that named the 1-2-3 Kid"),
        dict(rating="&mdash;", event="Raw 1994", opponent="Bret Hart",
             stip="WWF title match WWE ranked third best in Raw history"),
        dict(rating="&mdash;", event="SuperBrawl VII", opponent="Dean Malenko",
             stip="Syxx wins the WCW Cruiserweight title"),
        dict(rating="&mdash;", event="SummerSlam 1998", opponent="Jeff Jarrett",
             stip="Hair vs hair in his first summer as X-Pac"),
        dict(rating="&mdash;", event="No Way Out 2000", opponent="Kane",
             stip="No Holds Barred, the win in the Kane feud"),
        dict(rating="&mdash;", event="TNA 2002", opponent="Eight-man ladder field",
             stip="The X Division title in his first month"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("4&times;", "WWF Tag Team"),
            ("2&times;", "WWF European"),
            ("2&times;", "Light Heavyweight"),
            ("2",        "Hall of Fame classes"),
        ],
        lead=("No world title. He made his name in the tag ranks and the lighter divisions, and "
              "in three different companies' versions of them."),
        rows=[
            dict(ic="T", name="WWF Tag Team Championship", count="4",
                 sub="With Marty Jannetty, January 10, 1994, from the Quebecers, about a week "
                     "&middot; with Bob Holly, January 22, 1995, Royal Rumble, lost the next night "
                     "to the Smoking Gunns &middot; with Kane, April 5 to May 31, 1999 &middot; "
                     "with Kane, August 9 to August 22, 1999"),
            dict(ic="EU", name="WWF European Championship", count="2",
                 sub="September 21, 1998, from D&rsquo;Lo Brown, lost two weeks later &middot; "
                     "regained October 18, 1998 at Judgment Day, lost to Shane McMahon February "
                     "15, 1999"),
            dict(ic="LH", name="WWF Light Heavyweight Championship", count="2",
                 sub="June 25, 2001, from Jeff Hardy on Raw &middot; August 19, 2001, from Tajiri "
                     "at SummerSlam &middot; the title was retired in March 2002"),
            dict(ic="CW", name="WCW Cruiserweight Championship", count="2",
                 sub="February 23, 1997, SuperBrawl VII, from Dean Malenko; lost to Chris Jericho "
                     "in June 1997 &middot; July 30, 2001, from Billy Kidman under the WWF; lost to "
                     "Kidman October 11, 2001"),
            dict(ic="X", name="TNA X Division Championship", count="1",
                 sub="October 9, 2002, ladder match; lost to AJ Styles in a No DQ match about two "
                     "weeks later"),
            dict(ic="NH", name="NWA Heritage Championship", count="1",
                 sub="April 21, 2007; lost in a rematch a week later"),
            dict(ic="XP", name="XPW Television Championship", count="1",
                 sub="February 2003"),
            dict(ic="LK", name="Regional titles as the Lightning Kid", count="&mdash;",
                 sub="PWA Light Heavyweight and Iron Horse TV titles, GWF Light Heavyweight title, "
                     "and PWA tag titles twice with Jerry Lynn in 1993"),
            dict(ic="HOF", name="WWE Hall of Fame", count="2",
                 sub="D-Generation X, April 6, 2019, Barclays Center &middot; nWo, Class of 2020, "
                     "ceremony held in 2021 &middot; the first person inducted in consecutive years"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He spent most of his career in somebody's group, and two of them are in the Hall of Fame.",
        cards=[
            dict(era="WWF &middot; 1990s",
                 name="The Kliq",
                 members="Shawn Michaels, Kevin Nash, Scott Hall, Triple H, Sean Waltman",
                 desc="The backstage circle. He was the only member not in the May 1996 Curtain "
                      "Call because he was in rehab."),
            dict(era="WWF &middot; 1995&ndash;1996",
                 name="The Million Dollar Corporation",
                 members="Ted DiBiase's stable; the 1-2-3 Kid joined after his November 1995 heel turn",
                 desc="He joined after the fast count on Razor Ramon and worked with Sycho Sid "
                      "until he left the WWF in May 1996."),
            dict(era="WCW &middot; 1996&ndash;1997",
                 name="The nWo",
                 members="Hulk Hogan, Kevin Nash, Scott Hall, Syxx and others",
                 desc="Revealed as a member on September 16, 1996. The group won the Wrestling "
                      "Observer's Best Gimmick award for 1996, and WWE inducted it in the Class "
                      "of 2020."),
            dict(era="WWF &middot; 1998&ndash;2000",
                 name="D-Generation X",
                 members="Triple H, Shawn Michaels, Chyna, Road Dogg, Billy Gunn, X-Pac",
                 desc="He returned to it on March 30, 1998 and ended it at SummerSlam 2000. The "
                      "2019 Hall of Fame induction covered these six members."),
            dict(era="WWF &middot; 2001",
                 name="X-Factor",
                 members="X-Pac, Justin Credible, Albert",
                 desc="His own trio. It beat the Dudley Boyz at Backlash 2001 and broke up when "
                      "Credible joined the Alliance."),
            dict(era="TNA &middot; 2010",
                 name="The Band",
                 members="Scott Hall, Kevin Nash, Sean Waltman",
                 desc="The nWo trio reunited in TNA in early 2010. He was written off in April and "
                      "released in June."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Ten names on record. Three of them stuck.",
        cards=[
            dict(mono="LK", era="PWA &middot; GWF &middot; 1991&ndash;1993", name="The Lightning Kid",
                 desc="The Minneapolis teenager who won light heavyweight titles in Minnesota and "
                      "Texas and worked NJPW's 1993 Top of the Super Juniors."),
            dict(mono="KK", era="WWF &middot; 1993", name="The Kamikaze Kid / The Kid",
                 desc="His first WWF names: the TV debut against Doink the Clown on May 3, 1993, "
                      "then the Kid who beat Razor Ramon. The Cannonball Kid is another early name "
                      "on record."),
            dict(mono="123", era="WWF &middot; 1993&ndash;1996", name="The 1-2-3 Kid",
                 desc="Named for the upset. Two tag title reigns, the Bret Hart match, the heel "
                      "turn on Razor. He used the name again in Chikara from 2011 to 2016."),
            dict(mono="6", era="WCW &middot; 1996&ndash;1997", name="Syxx",
                 desc="The sixth man of the nWo. WCW Cruiserweight champion in 1997."),
            dict(mono="X", era="WWF &middot; 1998&ndash;2002", name="X-Pac",
                 desc="D-Generation X, the European, tag and Light Heavyweight titles, X-Factor, "
                      "and X-Pac heat. The name WWE inducted twice."),
            dict(mono="SP", era="TNA &middot; indies &middot; 2002&ndash;2022", name="Syxx-Pac, 6-Pac, X",
                 desc="Later variants: 6-Pac in Wrestling Society X, X-Pac in AAA, and Syxx-Pac "
                      "and X on the independents."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Light heavyweight prodigy to the only man inducted two years running.",
        rows=[
            dict(year="1991", title="The Lightning Kid",
                 desc="Starts in Minnesota's PWA and the Texas-based GWF, winning light heavyweight titles in both."),
            dict(year="1992", title="Head injury",
                 desc="A serious head injury in New Jersey on November 28 keeps him out about four months."),
            dict(year="1993", title="The upset",
                 desc="WWF TV debut as the Kamikaze Kid on May 3; pins Razor Ramon on Raw on May 17 and becomes the 1-2-3 Kid. "
                      "Survivor Series sole survivor with Marty Jannetty in November."),
            dict(year="1994", title="Tag champion, then Bret",
                 desc="Wins the tag titles with Jannetty on January 10; loses to Owen Hart in the King of the Ring semifinal; "
                      "loses a WWF title match to Bret Hart on Raw on July 11."),
            dict(year="1995", title="Holly, then the heel turn",
                 desc="Wins the tag titles with Bob Holly at the Royal Rumble and loses them the next night. "
                      "Fast-counts Razor in November and joins the Million Dollar Corporation."),
            dict(year="1996", title="Rehab, then Syxx",
                 desc="Misses the Curtain Call while in rehab; last WWF match May 20. Revealed as nWo member Syxx on "
                      "September 16 and beats Jim Duggan in his first WCW match."),
            dict(year="1997", title="Cruiserweight champion",
                 desc="Beats Dean Malenko at SuperBrawl VII on February 23; loses the title to Chris Jericho in June. "
                      "Wins WarGames at Fall Brawl. Fired by FedEx late in the year with a neck injury."),
            dict(year="1998", title="X-Pac and DX",
                 desc="Returns on Raw March 30, beats Jeff Jarrett hair vs hair at SummerSlam, and wins the European title "
                      "on September 21 and again on October 18."),
            dict(year="1999", title="Tag champion with Kane",
                 desc="Loses the European title to Shane McMahon; Triple H turns on him at WrestleMania XV. "
                      "Tag titles with Kane on April 5 and August 9; King of the Ring finalist."),
            dict(year="2000", title="The Kane feud and the end of DX",
                 desc="Beats Kane No Holds Barred at No Way Out, then ends DX with a low blow on Road Dogg at SummerSlam."),
            dict(year="2001", title="Two titles at once",
                 desc="Forms X-Factor; wins the Light Heavyweight title on June 25 and the Cruiserweight title on July 30, "
                      "the first to hold both together."),
            dict(year="2002", title="Out of WWE, into TNA",
                 desc="Rejoins the nWo in March; last WWE match July 8; parts ways in August. Wins the TNA X Division title "
                      "on October 9 and leaves TNA after November 6."),
            dict(year="2005", title="TNA again",
                 desc="Wins Lethal Lockdown at Lockdown on April 24 with B.G. James and Diamond Dallas Page."),
            dict(year="2007", title="NWA Heritage champion",
                 desc="Wins the title on April 21 and loses it in a rematch a week later."),
            dict(year="2010", title="The Band",
                 desc="Reunites with Scott Hall and Kevin Nash in TNA; released in June."),
            dict(year="2011", title="Chikara",
                 desc="Back as the 1-2-3 Kid; reaches the Rey de Voladores final on April 16."),
            dict(year="2012", title="Raw 1000",
                 desc="Part of the DX reunion on July 23."),
            dict(year="2016", title="The podcast",
                 desc="X-Pac 1, 2, 360 begins on September 1."),
            dict(year="2019", title="Hall of Fame with DX",
                 desc="Inducted April 6 in Brooklyn; calls his WrestleCon six-man that weekend his last match."),
            dict(year="2021", title="Hall of Fame with the nWo",
                 desc="Inducted with the Class of 2020, whose ceremony was postponed to 2021."),
            dict(year="2022", title="One more run",
                 desc="Tears a biceps at GCW on February 25 and wrestles Joey Janela on March 31, the last match found."),
            dict(year="2025", title="Behind the scenes",
                 desc="Says in January he survived a 2024 diverticulitis hospitalization; reported in March to be "
                      "reviewing WWE ID talent footage."),
            dict(year="2026", title="Inducting Rodman",
                 desc="Inducts his old nWo stablemate Dennis Rodman into the WWE Hall of Fame with Kevin Nash in April."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Mentors, partners and the men he kept losing to on pay-per-view.",
        cards=[
            dict(name="Razor Ramon", slug="razor-ramon",
                 desc="The upset on May 17, 1993, then mentor and partner. The Kid turned on him "
                      "with a fast count in November 1995 and lost to him in a Crybaby match at "
                      "In Your House 6."),
            dict(name="Kane", slug="kane",
                 desc="Tag champions twice in 1999, then enemies. Kane beat him in a cage at "
                      "Armageddon 1999; X-Pac won No Holds Barred at No Way Out 2000."),
            dict(name="Chris Jericho", slug="chris-jericho",
                 desc="Beat him at Halloween Havoc 1996, took the Cruiserweight title from him in "
                      "June 1997, and beat him twice more in 2000, the second time in a cage."),
            dict(name="D'Lo Brown",
                 desc="Beat him at Fully Loaded 1998. X-Pac took the European title from him on "
                      "September 21, 1998."),
            dict(name="Jeff Jarrett", slug="jeff-jarrett",
                 desc="Lost their hair match at SummerSlam 1998. The 1999 tag title win with Kane "
                      "came from Jarrett and Owen Hart."),
            dict(name="Road Dogg", slug="road-dogg",
                 desc="His DX partner, until the low blow at SummerSlam 2000 that ended the group."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Podcast",
        lead="The microphone kept him in the business between runs.",
        rows=[
            dict(when="2005", title="The Surreal Life", kind="TV",
                 desc="Cast member on the reality series."),
            dict(when="2012", title="Raw 1000", kind="TV",
                 desc="Part of the D-Generation X reunion on July 23, 2012."),
            dict(when="2016&ndash;", title="X-Pac 1, 2, 360", kind="Podcast",
                 desc="His podcast, running since September 1, 2016."),
            dict(when="2019&ndash;21", title="Hall of Fame ceremonies", kind="TV",
                 desc="On stage with DX in Brooklyn in 2019 and with the nWo for the Class of 2020."),
            dict(when="2026", title="WWE Hall of Fame 2026", kind="TV",
                 desc="Inducted Dennis Rodman with Kevin Nash, walking out to the Wolfpac theme."),
            dict(when="2025", title="WWE ID", kind="Coaching",
                 desc="The Wrestling Observer reported he was reviewing ID talent footage and "
                      "advising performers. No formal title was reported."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("2",  "Hall of Fame classes"),
            ("4",  "WWF Tag reigns"),
            ("20", "Age at the Razor upset"),
        ],
        rows=[
            dict(name="First person inducted into the WWE Hall of Fame in consecutive years",
                 sub="D-Generation X in 2019 and the nWo in the Class of 2020; also the first "
                     "inducted twice as part of a group."),
            dict(name="First to hold the WCW Cruiserweight and WWF Light Heavyweight titles at once",
                 sub="Per WWE.com, from July 30, 2001."),
            dict(name="Upset Razor Ramon on Raw at 20",
                 sub="May 17, 1993, two weeks after his WWF TV debut."),
            dict(name="Bret Hart match ranked third best in Raw history",
                 sub="July 11, 1994, per WWE's ranking as cited by Wikipedia."),
            dict(name="Tag champion with four partners in two promotions",
                 sub="Jannetty, Holly and Kane in the WWF; Jerry Lynn in PWA."),
            dict(name="PWI Comeback of the Year, 1998",
                 sub="For the return as X-Pac."),
            dict(name="PWI Tag Team of the Year, 1999",
                 sub="With Kane."),
            dict(name="Wrestling Observer Best Gimmick, 1996",
                 sub="As part of the nWo, which also shared Feud of the Year."),
            dict(name="Slammy Award, Biggest Heart, 1994",
                 sub="As the 1-2-3 Kid."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. His PWI 500 "
                  "high was No. 21, in 1997."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/x-pac"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/X-Pac"),
        dict(k="Wikipedia", v="WWE Hall of Fame (2019)", href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2019)"),
        dict(k="WWE.com", v="Class of 2020 induction",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2021/article/wwe-hall-of-fame-class-of-2020-induction"),
        dict(k="Wrestling News Source", v="WWE ID role, March 2025",
             href="https://www.wrestlingnewssource.com/news/92442/Sean-Waltman-Returns-to-WWE-in-New-Role"),
        dict(k="Wrestling News Source", v="Diverticulitis interview, January 2025",
             href="https://www.wrestlingnewssource.com/news/91002/Sean-Waltman-Details-Diverticulitis-Struggle-and-Recovery-Journey/"),
        dict(k="F4W", v="Torn biceps at GCW, 2022",
             href="https://www.f4wonline.com/news/other-wrestling/x-pac-worked-gcw-spring-break-with-torn-biceps-will-require-surgery"),
        dict(k="Wrestling Inc", v="Inducting Dennis Rodman, April 2026",
             href="https://www.wrestlinginc.com/2151149/wwe-hall-of-fame-dennis-rodman-kevin-nash-x-pac/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/x-pac.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How did X-Pac get the name 1-2-3 Kid?",
            a="From an upset. On Raw on May 17, 1993, the young wrestler billed as the Kid pinned "
              "Razor Ramon, and the WWF renamed him the 1-2-3 Kid after the three count. He had "
              "debuted on WWF television two weeks earlier as the Kamikaze Kid.",
            q_ld="How did Sean Waltman get the name 1-2-3 Kid?",
            a_ld="Sean Waltman became the 1-2-3 Kid after pinning Razor Ramon in an upset on WWF "
                 "Raw on May 17, 1993. He had debuted on WWF television on May 3, 1993 as the "
                 "Kamikaze Kid."),
        dict(
            q="What is X-Pac's real name?",
            a="Sean Michael Waltman. He was born on July 13, 1972 in Minneapolis, Minnesota.",
            q_ld="What is X-Pac's real name?",
            a_ld="X-Pac's real name is Sean Michael Waltman. He was born on July 13, 1972 in "
                 "Minneapolis, Minnesota."),
        dict(
            q="Was X-Pac in the nWo?",
            a="Yes, as Syxx. He was revealed as a member on Nitro on September 16, 1996, won the "
              "WCW Cruiserweight title at SuperBrawl VII in February 1997, and was fired late in "
              "1997. WWE inducted him with the nWo in the Class of 2020.",
            q_ld="Was X-Pac a member of the nWo?",
            a_ld="Yes. Sean Waltman joined the nWo in WCW as Syxx, revealed on Nitro on September "
                 "16, 1996. He won the WCW Cruiserweight Championship on February 23, 1997 and was "
                 "inducted into the WWE Hall of Fame with the nWo as part of the Class of 2020."),
        dict(
            q="Is X-Pac in the WWE Hall of Fame?",
            a="Twice. He went in with D-Generation X on April 6, 2019 at the Barclays Center, and "
              "with the nWo in the Class of 2020, whose ceremony was held in 2021. He was the first "
              "person inducted in consecutive years.",
            q_ld="Is X-Pac in the WWE Hall of Fame?",
            a_ld="Yes, twice. X-Pac was inducted with D-Generation X on April 6, 2019 in Brooklyn "
                 "and with the nWo as part of the Class of 2020. He was the first person inducted "
                 "into the WWE Hall of Fame in two consecutive years."),
        dict(
            q="How many tag titles did X-Pac win in the WWF?",
            a="Four WWF Tag Team Championship reigns: with Marty Jannetty in January 1994, with "
              "Bob Holly at the 1995 Royal Rumble, and twice with Kane in 1999.",
            q_ld="How many WWF Tag Team Championships did X-Pac win?",
            a_ld="X-Pac won the WWF Tag Team Championship four times: with Marty Jannetty on "
                 "January 10, 1994, with Bob Holly on January 22, 1995, and with Kane on April 5, "
                 "1999 and August 9, 1999."),
        dict(
            q="What is X-Pac heat?",
            a="The name for the steady booing X-Pac drew in 2001, during his run with X-Factor "
              "and the lighter-weight titles. It became shorthand for crowds rejecting a "
              "wrestler regardless of what he did in the ring.",
            q_ld="What does X-Pac heat mean?",
            a_ld="X-Pac heat is a wrestling term that comes from the booing fans gave X-Pac during "
                 "his 2001 WWF run. It describes a crowd rejecting a wrestler rather than reacting "
                 "to his character as intended."),
        dict(
            q="Did X-Pac hold the TNA X Division title?",
            a="Yes. He won it in a ladder match against eight other wrestlers on October 9, 2002, "
              "about three weeks into his TNA run, and lost it to AJ Styles in a No DQ match "
              "about two weeks later.",
            q_ld="Did X-Pac win the TNA X Division Championship?",
            a_ld="Yes. X-Pac won the TNA X Division Championship in a ladder match on October 9, "
                 "2002 and lost it to AJ Styles about two weeks later."),
        dict(
            q="Why did X-Pac miss the Curtain Call?",
            a="He was in drug rehab. He was the only member of the Kliq not involved in the May "
              "1996 Madison Square Garden moment.",
            q_ld="Why was X-Pac not part of the Curtain Call?",
            a_ld="Sean Waltman, then the 1-2-3 Kid, was in drug rehab in May 1996 and was the only "
                 "member of the Kliq not involved in the Curtain Call."),
        dict(
            q="When was X-Pac's last match?",
            a="The last one found is March 31, 2022, a loss to Joey Janela at GCW's Spring Break "
              "6. He had called an April 2019 WrestleCon six-man tag his last match, then came "
              "back for two GCW matches in 2022 and wrestled the second with a torn biceps.",
            q_ld="When was X-Pac's last wrestling match?",
            a_ld="X-Pac's last match found is a loss to Joey Janela at GCW Joey Janela's Spring "
                 "Break 6 Part 1 on March 31, 2022. He had earlier said an April 2019 WrestleCon "
                 "six-man tag would be his last match."),
        dict(
            q="What is X-Pac doing in 2026?",
            a="In April 2026 he and Kevin Nash inducted Dennis Rodman into the WWE Hall of Fame. "
              "In March 2025 the Wrestling Observer reported he was reviewing footage of WWE ID "
              "talent. He hosts the podcast X-Pac 1, 2, 360. His last match found is from March "
              "2022.",
            q_ld="What is X-Pac doing in 2026?",
            a_ld="As of November 9, 2026, the latest report found is from April 2026, when Sean "
                 "Waltman and Kevin Nash inducted Dennis Rodman into the WWE Hall of Fame. He hosts "
                 "the podcast X-Pac 1, 2, 360, and his last match found was on March 31, 2022."),
        dict(
            q="What were X-Pac's finishing moves?",
            a="The X-Factor, a sitout facebuster, and the Bronco Buster as his signature.",
            q_ld="What were X-Pac's finishing moves?",
            a_ld="X-Pac's finishing move was the X-Factor, a sitout facebuster. His signature move "
                 "was the Bronco Buster."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Sean Michael Waltman"),
        dict(label="Born", value="July 13, 1972", sub="Minneapolis, Minnesota &middot; age 54"),
        dict(label="Billed from", value="Minneapolis", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed by WWE.com"),
        dict(label="Weight", value="212 lb", sub="96 kg &middot; as billed by WWE.com"),
        dict(label="Trained by", value="Boris Malenko &middot; Joe Malenko &middot; Masami Soranaka &middot; Karl Gotch"),
        dict(label="Debut", value="1991", sub="as the Lightning Kid"),
        dict(label="WWF TV debut", value="May 3, 1993", sub="as the Kamikaze Kid, taped April 26"),
        dict(label="Last match found", value="March 31, 2022", sub="L to Joey Janela, GCW Spring Break 6"),
        dict(label="Finisher", value="X-Factor", sub="sitout facebuster; Bronco Buster as signature"),
        dict(label="Hall of Fame", value="2019 (DX) &middot; Class of 2020 (nWo)"),
        dict(label="Also known as", value="1-2-3 Kid &middot; Syxx &middot; Lightning Kid &middot; Kamikaze Kid &middot; Cannonball Kid &middot; The Kid &middot; Syxx-Pac &middot; 6-Pac &middot; X"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1972-07-13",
    bornplace="Minneapolis, Minnesota, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=96,
    ld=dict(
        alternateName=["Sean Waltman", "Sean Michael Waltman", "1-2-3 Kid", "Syxx", "The Lightning Kid",
                       "The Kamikaze Kid", "The Cannonball Kid", "The Kid", "Syxx-Pac", "6-Pac", "X"],
        award=["WWF Tag Team Championship (4 reigns: with Marty Jannetty, Bob Holly, and Kane twice)",
               "WWF European Championship (2 reigns, 1998)",
               "WWF Light Heavyweight Championship (2 reigns, 2001)",
               "WCW Cruiserweight Championship (2 reigns, 1997 and 2001)",
               "TNA X Division Championship (1 reign, 2002)",
               "NWA Heritage Championship (1 reign, 2007)",
               "WWE Hall of Fame (2019, as a member of D-Generation X)",
               "WWE Hall of Fame (Class of 2020, as a member of the nWo)",
               "PWI Comeback of the Year (1998)",
               "PWI Tag Team of the Year (1999, with Kane)"],
        knowsAbout=["Professional wrestling", "WWE", "WCW", "TNA Wrestling", "Cruiserweight wrestling",
                    "Podcasting"],
        description="X-Pac (Sean Waltman) is an American professional wrestler who became the 1-2-3 "
                    "Kid after upsetting Razor Ramon on WWF Raw in 1993. He won the WWF Tag Team "
                    "Championship with Marty Jannetty and Bob Holly, joined the nWo in WCW as Syxx "
                    "and won the WCW Cruiserweight Championship, then returned to the WWF in 1998 "
                    "as X-Pac of D-Generation X, winning the European, Light Heavyweight and tag "
                    "titles. He won the TNA X Division Championship in 2002 and was inducted into "
                    "the WWE Hall of Fame with D-Generation X in 2019 and the nWo in the Class of 2020.",
        sameAs=["https://en.wikipedia.org/wiki/X-Pac",
                "https://www.wwe.com/superstars/x-pac"],
    ),
)
