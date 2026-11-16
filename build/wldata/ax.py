# -*- coding: utf-8 -*-
"""Ax (Bill Eadie) - dossier data.

Compiled November 16, 2026, FROM data/ax.md (every claim is sourced there).
New page: no old Wrestle Lore page existed to harvest. Eadie is alive; the
"now" fields describe his 2026 WWE Hall of Fame induction and retirement.

Sections and deliberate omissions:
  * No Signature section: no star rating for an Ax match was confirmed.
  * No walk-out band: Demolition's entrance theme was not verified in an
    opened source.
  * No social links: none verified.
  * No finisher line: Wikipedia lists no formal finisher, only the cobra
    clutch and a corkscrew neckbreaker.
  * The brief asked about a "2008 WWE lawsuit and settlement." No source was
    found. The page carries one neutral line on the 2016 head-injury class
    action (dismissed 2018) instead, plus the mid-1990s name dispute.
  * The 1990 heart scare is "citation needed" on Wikipedia; not printed.
  * Rows use month precision (YYYY-MM) where Wikipedia gives only a month.
    Year-only titles (1984 National Tag with Bundy, 1986 Southern title) are in
    the titles section, not the record.
  * The 478-day record: WWE.com says it stood 28 years until The New Day. The
    New Day held a different title lineage, so the page states both facts.
"""

ROWS = [
    # ---- Mid-Atlantic, 1980-81
    dict(result="W", date="1980-03", promo="MA", type="tag",
         event="Mid-Atlantic Championship Wrestling", opponent="Dino Bravo & Ricky Steamboat",
         stip="As the Masked Superstars, with Masked Superstar 2", title="NWA Mid-Atlantic Tag Team Championship"),
    dict(result="W", date="1980-03", promo="MA",
         event="Mid-Atlantic Championship Wrestling", opponent="Blackjack Mulligan",
         stip="For the vacant title", title="NWA Television Championship"),
    dict(result="W", date="1980-11", promo="MA", type="tag", landmark=True,
         event="Mid-Atlantic Championship Wrestling", opponent="Jimmy Snuka & Ray Stevens",
         stip="Cage match, with Paul Jones", title="NWA World Tag Team Championship (Mid-Atlantic)"),
    dict(result="L", date="1981-03", promo="MA", type="tag",
         event="Mid-Atlantic Championship Wrestling", opponent="Ray Stevens & Ivan Koloff",
         stip="With Paul Jones", title="NWA World Tag Team Championship (Mid-Atlantic)"),
    dict(result="W", date="1981-03", promo="MA", type="tag",
         event="Mid-Atlantic Championship Wrestling", opponent="Ivan Koloff & Ray Stevens",
         stip="With Paul Jones; second reign", title="NWA World Tag Team Championship (Mid-Atlantic)"),
    dict(result="L", date="1981-05", promo="MA", type="tag",
         event="Mid-Atlantic Championship Wrestling", opponent="Minnesota Wrecking Crew",
         stip="With Paul Jones", title="NWA World Tag Team Championship (Mid-Atlantic)"),
    # ---- Georgia, 1981-82
    dict(result="W", date="1981-08", promo="GCW", landmark=True,
         event="Georgia Championship Wrestling", opponent="Steve O",
         stip="First reign", title="NWA National Heavyweight Championship"),
    dict(result="W", date="1981-09", promo="GCW",
         event="Georgia Championship Wrestling", opponent="Tommy Rich",
         stip="Unifies the Georgia Heavyweight title", title="NWA Georgia Heavyweight Championship"),
    dict(result="L", date="1981-09", promo="GCW",
         event="Georgia Championship Wrestling", opponent="Tommy Rich",
         stip="Mask vs. hair cage match", title="NWA National Heavyweight Championship"),
    dict(result="W", date="1981-11", promo="GCW",
         event="Georgia Championship Wrestling", opponent="Tommy Rich",
         stip="Texas death match; second reign", title="NWA National Heavyweight Championship"),
    dict(result="L", date="1982-01", promo="GCW",
         event="Georgia Championship Wrestling", opponent="Tommy Rich",
         stip="Cage match", title="NWA National Heavyweight Championship"),
    dict(result="W", date="1982-01", promo="GCW", type="tag",
         event="Georgia Championship Wrestling", opponent="Bob & Brad Armstrong",
         stip="With The Super Destroyer", title="NWA National Tag Team Championship"),
    dict(result="W", date="1982-10", promo="GCW",
         event="Georgia Championship Wrestling", opponent="Paul Orndorff",
         stip="Third reign", title="NWA National Heavyweight Championship"),
    dict(result="L", date="1982-11", promo="GCW",
         event="Georgia Championship Wrestling", opponent="Paul Orndorff",
         stip="No disqualification match", title="NWA National Heavyweight Championship"),
    # ---- WWF, Demolition
    dict(result="W", date="1988-03-27", promo="WWF", type="tag", landmark=True,
         event="WrestleMania IV, Atlantic City", opponent="Strike Force",
         stip="With Smash; beat Tito Santana &amp; Rick Martel; the 478-day reign begins",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1989-04-02", promo="WWF", type="tag",
         event="WrestleMania V, Atlantic City", opponent="Powers of Pain & Mr. Fuji",
         stip="Handicap match, with Smash; title retained", title="WWF Tag Team Championship"),
    dict(result="L", date="1989-07-18", promo="WWF", type="tag", landmark=True,
         event="Saturday Night's Main Event XXII, Worcester (aired July 29)", opponent="The Brain Busters",
         stip="With Smash; two out of three falls; 478-day reign ends", title="WWF Tag Team Championship"),
    dict(result="W", date="1989-10-02", promo="WWF", type="tag", landmark=True,
         event="Superstars taping, Wheeling (aired November 4)", opponent="The Brain Busters",
         stip="With Smash; second reign", title="WWF Tag Team Championship"),
    dict(result="L", date="1989-12-13", promo="WWF", type="tag",
         event="Superstars taping, Huntsville (aired December 30)", opponent="Colossal Connection",
         stip="With Smash; lost to Andr&eacute; the Giant &amp; Haku after 72 days", title="WWF Tag Team Championship"),
    dict(result="W", date="1990-04-01", promo="WWF", type="tag", landmark=True,
         event="WrestleMania VI, Toronto", opponent="Colossal Connection",
         stip="With Smash; third reign, later shared with Crush", title="WWF Tag Team Championship"),
    dict(result="L", date="1990-08-27", promo="WWF", type="tag",
         event="SummerSlam 1990, Philadelphia", opponent="The Hart Foundation",
         stip="Smash and Crush defended under the Freebird Rule; 2 falls to 1", title="WWF Tag Team Championship"),
    # ---- Later
    dict(result="L", date="1997-08-15", promo="IND",
         event="IWA Night of the Legends, Kannapolis, NC", opponent="Jimmy Snuka",
         stip="Disqualified for hitting guest referee Ricky Steamboat", title=""),
    dict(result="W", date="1998-03-01", promo="IND",
         event="UCW, Fredericksburg, VA", opponent="Vladimir Koloff",
         stip="Title win", title="UCW Heavyweight Championship"),
    dict(result="W", date="1999-03-14", promo="IND", type="tag",
         event="NAWA, Columbia, SC", opponent="Kane & Abel Atoms",
         stip="With Ben Steele", title="NAWA United States Tag Team Championship"),
    dict(result="L", date="2012-09-16", promo="IND", type="tag",
         event="Chikara", opponent="Powers of Pain",
         stip="Gauntlet, with Smash; eliminated the Devastation Corporation first", title=""),
    dict(result="W", date="2017-08-12", promo="IND", type="tag", landmark=True,
         event="Georgia Premier Wrestling, Canton, GA", opponent="Six-man team (not named in source)",
         stip="Six-man tag; his last match", title=""),
]

DATA = dict(
    slug="ax",
    name="Ax",
    realname="William Reid Eadie",
    epithet="Demolition",
    hook="The Masked Superstar &amp; the 478-Day Reign",
    art="ax",

    meta_desc=("Ax (Bill Eadie): the Masked Superstar of Mid-Atlantic and Georgia, then half of "
               "Demolition with Smash. Three WWF Tag Team reigns, the record 478 days from "
               "WrestleMania IV, and the WWE Hall of Fame in 2026. Full sourced record."),
    og_desc=("Bill Eadie wore the Masked Superstar hood for a decade, then painted his face as Ax "
             "and held the WWF tag titles for 478 days with Smash. His career, sourced."),
    tw_desc="Ax of Demolition: Masked Superstar, three-time WWF Tag Team Champion, WWE Hall of Fame 2026.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1972",
    height_imp="6&#8242;3&#8243;",
    weight_lb="291",
    vitals_tagline="Brownsville, Pennsylvania",
    support_note="Read",
    sp_items=[
        dict(ic="WWE", title="WWE Hall of Fame", sub="Demolition, Class of 2026", tag="Read",
             href="https://www.wwe.com/article/demolition-to-be-inducted-into-the-wwe-hall-of-fame-class-of-2026"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Ax_(wrestler)"),
        dict(ic="TT", title="Tag title lineage", sub="World Tag Team Champions list", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/List_of_World_Tag_Team_Champions_(WWE,_1971%E2%80%932010)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="3&times; WWF Tag Team Champion &middot; 478-Day Reign &middot; WWE Hall of Fame 2026",
    hero_tag="Brownsville, Pennsylvania &middot; <em>Mid-Atlantic &middot; Georgia &middot; WWF "
             "&middot; 1972&ndash;2017</em>",
    now_label="NOW",
    now_bold="WWE Hall of Fame, April 17, 2026",
    now_tail=(" &middot; inducted with Smash as Demolition in Las Vegas; retired from the ring "
              "since August 2017"),
    hstats=[
        dict(value="3",    x=True,  label="WWF Tag Team Reigns"),
        dict(value="478",  x=False, label="Days, First Reign"),
        dict(value="3",    x=True,  label="NWA National Heavyweight"),
        dict(value="2026", x=False, label="WWE Hall of Fame"),
    ],
    ghost_link="From the Masked Superstar to the longest tag reign in WWF history",
    vlabel="Est. 1972 &middot; Brownsville, Pennsylvania",
    mono="AX",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Bill Eadie</b> was a high school football coach in Ohio before he wrestled. He debuted "
        "on December 15, 1972, and in 1976 Mid-Atlantic booker George Scott gave him a hood and a "
        "name: the Masked Superstar. Managed by Boris Malenko, he locked in the cobra clutch and "
        "offered $10,000 to anyone who could break it. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1978</span>'
        '<span class="pull-cap">The first one-hour cage matches with Blackjack Mulligan, then twelve at ninety minutes</span></span>'
        "In 1978 he and Blackjack Mulligan wrestled the first one-hour cage matches, then twelve "
        "more at ninety minutes. In November 1980 he and Paul Jones beat Jimmy Snuka and Ray "
        "Stevens in a cage for the NWA World Tag Team title.",

        "In Georgia Championship Wrestling he won the Georgia Heavyweight title four times and the "
        "NWA National Heavyweight title three times. He traded the National title with Tommy Rich "
        "in 1981 and 1982, through a mask vs. hair cage match and a Texas death match. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">478</span>'
        '<span class="pull-cap">Days Demolition held the WWF Tag Team Championship, from WrestleMania IV</span></span>'
        "In January 1987 the WWF put him in face paint as Ax, half of Demolition. Barry Darsow "
        "soon replaced Randy Colley as Smash. On March 27, 1988, at WrestleMania IV in Atlantic "
        "City, they beat Strike Force, Tito Santana and Rick Martel, for the WWF Tag Team "
        "Championship.",

        "They held it for 478 days. The Brain Busters took it on July 18, 1989, in a match aired "
        "July 29. Demolition won it back on October 2 and lost it to the Colossal Connection on "
        "December 13. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">WWF Tag Team reigns: 478, 72 and 148 days</span></span>'
        "At WrestleMania VI on April 1, 1990, they beat Andr&eacute; the Giant and Haku for a third "
        "reign. That June, Crush joined, and Demolition defended as a trio under the Freebird Rule. "
        "Smash and Crush lost the belts to the Hart Foundation at SummerSlam on August 27, 1990.",

        "Survivor Series 1990 was Eadie's last WWF appearance. He kept wrestling on independent "
        "shows, reunited with Smash in 2007 and had his last match on August 12, 2017, in Canton, "
        "Georgia. He was named in the 2016 head-injury class action against WWE, which was "
        "dismissed in 2018. In February 2025 he and Darsow signed WWE Legends deals. The Undertaker "
        "announced their Hall of Fame induction on March 2, 2026, and Haku, The Warlord and Arn "
        "Anderson inducted them in Las Vegas on April 17.",

        "Some details need care. WWE.com says the 478-day reign stood for 28 years until The New "
        "Day passed it, but The New Day held a later title. In the original World Tag Team "
        "Championship's lineage, which ended in 2010, Demolition's reign is still the longest. "
        "Wikipedia dates the Brain Busters loss to July 29, the air date; the taping was July 18.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["MA", "GCW", "WWF", "IND"],
        promo_labels={"MA": "Mid-Atlantic", "GCW": "Georgia", "WWF": "WWF", "IND": "Independents"},
        stats=[
            ("3&times;", "WWF Tag Team"),
            ("478",      "Days, first reign"),
            ("2&times;", "NWA World Tag (Mid-Atlantic)"),
            ("3&times;", "NWA National Heavyweight"),
            ("1&times;", "NWA Television"),
            ("2017",     "Last match"),
        ],
        lead=("Twenty-six documented bouts and title changes from 1980 to 2017, a highlight set and "
              "not a career count. Rows from the territory years carry the month only, because the "
              "source gives no day. No career win&ndash;loss total is published. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",    "WWF Tag reigns"),
            ("478",  "Days, record reign"),
            ("4",    "Georgia Heavyweight"),
            ("2026", "WWE Hall of Fame"),
        ],
        lead="A singles headliner in the territories who became a record tag champion in the WWF.",
        rows=[
            dict(ic="WWF", name="WWF Tag Team Championship", count="3",
                 sub="With Smash &middot; March 27, 1988, WrestleMania IV, 478 days &middot; October 2, "
                     "1989, 72 days &middot; April 1, 1990, WrestleMania VI, 148 days, shared with Crush"),
            dict(ic="NW", name="NWA World Tag Team Championship (Mid-Atlantic)", count="2",
                 sub="With Paul Jones, November 1980 and March 1981"),
            dict(ic="NH", name="NWA National Heavyweight Championship", count="3",
                 sub="August 1981 from Steve O &middot; November 1981 from Tommy Rich &middot; October 1982 "
                     "from Paul Orndorff"),
            dict(ic="GA", name="NWA Georgia Heavyweight Championship", count="4",
                 sub="Unified with the National title in September 1981"),
            dict(ic="NT", name="NWA National Tag Team Championship", count="2",
                 sub="With The Super Destroyer, January 1982 &middot; with King Kong Bundy, 1984, from the "
                     "Road Warriors"),
            dict(ic="TV", name="NWA Television Championship", count="1",
                 sub="March 1980, over Blackjack Mulligan for the vacant title"),
            dict(ic="MA", name="NWA Mid-Atlantic Tag Team Championship", count="1",
                 sub="With Masked Superstar 2, March 1980, from Dino Bravo and Ricky Steamboat"),
            dict(ic="SO", name="NWA Southern Heavyweight Championship (Florida)", count="1",
                 sub="Late 1986, from Lex Luger, about two weeks"),
            dict(ic="+", name="Independent titles", count="9",
                 sub="UCW Heavyweight 1998 &middot; NAWA US Tag 1999 &middot; KSWA, GLCW and USXW Tag with "
                     "Smash &middot; Mid-Atlantic Heritage 2007 &middot; others"),
            dict(ic="HOF", name="Halls of Fame", count="5",
                 sub="WWE 2026 with Smash &middot; Professional Wrestling 2014 as the Masked Superstar "
                     "&middot; New England 2020 &middot; Ohio 2023 &middot; KSWA 2009"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Ax is half of <a class="opp-link" href="/tag-teams/demolition/">Demolition</a>. '
              'His partner has his own dossier: <a class="opp-link" href="/wrestlers/smash/">Smash</a>. '
              'Their WrestleMania IV win came over Strike Force, '
              '<a class="opp-link" href="/wrestlers/tito-santana/">Tito Santana</a> and Rick Martel. '
              'They lost the belts to <a class="opp-link" href="/tag-teams/the-hart-foundation/">the Hart '
              'Foundation</a> and later feuded with <a class="opp-link" href="/tag-teams/legion-of-doom/">the '
              'Legion of Doom</a>.'),
        cards=[
            dict(era="WWF &middot; 1987&ndash;1990",
                 name="Demolition",
                 members="Ax, Smash; Crush from June 1990",
                 desc="Three WWF Tag Team reigns, the first lasting 478 days. Managed by Johnny V, then "
                      "Mr. Fuji until Fuji turned on them at Survivor Series 1988."),
            dict(era="Mid-Atlantic &middot; 1980&ndash;1981",
                 name="With Paul Jones",
                 members="Masked Superstar, Paul Jones",
                 desc="Two NWA World Tag Team reigns (Mid-Atlantic), starting with a cage win over Jimmy "
                      "Snuka and Ray Stevens."),
            dict(era="WWF &middot; 1986",
                 name="The Machines",
                 members="Super Machine, Giant Machine, Big Machine",
                 desc="Eadie talked for the trio with Andr&eacute; the Giant and Blackjack Mulligan, against "
                      "Bobby Heenan's Big John Studd and King Kong Bundy."),
            dict(era="Mid-1970s",
                 name="The Mongols",
                 members="Bolo Mongol, Geeto Mongol",
                 desc="His trainer's team, in Pittsburgh, Detroit, the WWWF and the IWA."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One man under a hood, then under paint.",
        cards=[
            dict(mono="MS", era="1976&ndash;1986", name="The Masked Superstar",
                 desc="George Scott's idea for Mid-Atlantic. The cobra clutch and the $10,000 challenge."),
            dict(mono="BM", era="Mid-1970s", name="Bolo Mongol",
                 desc="Billed from Mongolia, teaming with Geeto Mongol."),
            dict(mono="SM", era="WWF &middot; 1986", name="Super Machine",
                 desc="Modeled on New Japan's Super Strong Machine."),
            dict(mono="AX", era="1987&ndash;2017", name="Ax",
                 desc="Demolition's paint and leather, billed from parts unknown."),
            dict(mono="PM", era="1972&ndash;1973", name="The Paramedic",
                 desc="His debut name, then half of the masked Para-Medics in Detroit."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A coach from western Pennsylvania who wrestled for 45 years.",
        rows=[
            dict(year="1968", title="West Virginia",
                 desc="Physical education degree after a track scholarship; then coaching in Ohio."),
            dict(year="1972", title="Debut",
                 desc="December 15, as The Paramedic."),
            dict(year="1976", title="Masked Superstar",
                 desc="Enters Mid-Atlantic under Boris Malenko."),
            dict(year="1978", title="Cage marathons",
                 desc="One-hour and ninety-minute cage matches with Blackjack Mulligan; Georgia from 1978."),
            dict(year="1980", title="Mid-Atlantic gold",
                 desc="Mid-Atlantic Tag and Television titles in March; World Tag with Paul Jones in November."),
            dict(year="1981", title="Georgia",
                 desc="National Heavyweight title from Steve O; trades it with Tommy Rich."),
            dict(year="1983", title="WWF",
                 desc="Masked Superstar faces Bob Backlund, Hulk Hogan and Jimmy Snuka."),
            dict(year="1986", title="Super Machine",
                 desc="The Machines with Andr&eacute; the Giant; Southern title from Lex Luger in Florida."),
            dict(year="1987", title="Demolition",
                 desc="Forms the team in January; Barry Darsow becomes Smash."),
            dict(year="1988", title="WrestleMania IV",
                 desc="Beats Strike Force on March 27 for the tag titles; turns fan favorite in November."),
            dict(year="1989", title="Second reign",
                 desc="Loses to the Brain Busters July 18; regains October 2; loses to the Colossal Connection December 13."),
            dict(year="1990", title="Third reign",
                 desc="WrestleMania VI win April 1; Crush joins; SummerSlam loss August 27; leaves after Survivor Series."),
            dict(year="2007", title="Reunion",
                 desc="Reunites with Smash in Windsor, Ontario, on April 1."),
            dict(year="2017", title="Last match",
                 desc="August 12, a six-man win in Canton, Georgia."),
            dict(year="2026", title="Hall of Fame",
                 desc="Announced March 2; inducted April 17 in Las Vegas with Smash."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men across the ring, in the territories and the WWF.",
        cards=[
            dict(name="Blackjack Mulligan",
                 desc="The cage marathons of 1978. Mulligan later stood beside him as Big Machine."),
            dict(name="Tommy Rich",
                 desc="Traded the National title in 1981 and 1982, through a mask vs. hair cage match "
                      "and a Texas death match."),
            dict(name="Tito Santana",
                 desc="Strike Force lost the tag titles to Demolition at WrestleMania IV."),
            dict(name="Arn Anderson",
                 desc="The Brain Busters ended the 478-day reign. Anderson helped induct Demolition in 2026."),
            dict(name="Andre the Giant",
                 desc="A friend and his daughters' godfather. As the Colossal Connection, he and Haku took "
                      "the belts in December 1989 and lost them at WrestleMania VI."),
            dict(name="Bret Hart",
                 desc="The Hart Foundation ended Demolition's last reign at SummerSlam 1990."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Screen, Honors &amp; the Hall",
        lead="A film role, a few halls of fame and a long road back to WWE.",
        rows=[
            dict(when="1989", title="No Holds Barred", kind="Film",
                 desc="Played Jake Bullet opposite Hulk Hogan."),
            dict(when="2014", title="Professional Wrestling Hall of Fame", kind="Honor",
                 desc="Inducted as the Masked Superstar."),
            dict(when="2015", title="Cauliflower Alley Club Tag Team Award", kind="Award",
                 desc="With Smash."),
            dict(when="2025", title="WWE Legends deal", kind="Contract",
                 desc="Reported February 13, 2025, after years apart from the company."),
            dict(when="2026", title="WWE Hall of Fame", kind="Honor",
                 desc="Announced by The Undertaker March 2. Inducted April 17 at Dolby Live at Park MGM, Las Vegas."),
            dict(when="2026", title="WWE 2K26", kind="Game",
                 desc="Demolition added as downloadable content."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("478", "Days, first WWF reign"),
            ("3",   "WWF Tag reigns"),
            ("45",  "Years, debut to last match"),
        ],
        rows=[
            dict(name="The longest reign in the World Tag Team title's lineage",
                 sub="478 days, March 27, 1988 to July 18, 1989."),
            dict(name="Three WWF Tag Team reigns",
                 sub="All with Smash, the third shared with Crush."),
            dict(name="The first one-hour cage matches with Blackjack Mulligan",
                 sub="1978, followed by twelve at ninety minutes."),
            dict(name="Three NWA National Heavyweight reigns",
                 sub="1981 to 1982, in Georgia."),
            dict(name="Halls of Fame under two names",
                 sub="Professional Wrestling HOF as the Masked Superstar, WWE as Ax."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 45 years "
                  "run from December 1972 to August 2017."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Ax (wrestler)", href="https://en.wikipedia.org/wiki/Ax_(wrestler)"),
        dict(k="Wikipedia", v="World Tag Team Champions list",
             href="https://en.wikipedia.org/wiki/List_of_World_Tag_Team_Champions_(WWE,_1971%E2%80%932010)"),
        dict(k="WWE.com", v="Demolition to be inducted, Class of 2026",
             href="https://www.wwe.com/article/demolition-to-be-inducted-into-the-wwe-hall-of-fame-class-of-2026"),
        dict(k="WWE.com", v="2026 Hall of Fame ceremony recap", href="https://www.wwe.com/wwe-hall-of-fame-2026-04-17/recap"),
        dict(k="Wrestling Inc", v="Hall of Fame announcement, March 2, 2026",
             href="https://www.wrestlinginc.com/2113594/wwe-hall-fame-2026-demolition-ax-smash-induction"),
        dict(k="Fightful", v="Demolition sign Legends deals",
             href="https://www.fightful.com/wrestling/report-demolition-signed-wwe-legends-deals"),
        dict(k="WWE.com", v="WrestleMania V results", href="https://www.wwe.com/shows/wrestlemania/5/results"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/ax.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who is Ax from Demolition?",
            a="Bill Eadie, born December 27, 1947, in Brownsville, Pennsylvania. He wrestled as the "
              "Masked Superstar before forming Demolition with Smash in 1987.",
            q_ld="What is Ax from Demolition's real name?",
            a_ld="Ax of Demolition is Bill Eadie (William Reid Eadie), born December 27, 1947, in "
                 "Brownsville, Pennsylvania."),
        dict(
            q="How long was Demolition's first tag title reign?",
            a="478 days, from WrestleMania IV on March 27, 1988, to July 18, 1989, when the Brain "
              "Busters won the belts.",
            q_ld="How many days did Demolition hold the WWF Tag Team Championship?",
            a_ld="Demolition's first WWF Tag Team Championship reign lasted 478 days, from March 27, "
                 "1988 to July 18, 1989."),
        dict(
            q="Did The New Day break Demolition's record?",
            a="WWE.com says the 478-day record stood for 28 years until The New Day's 484-day reign "
              "in 2015&ndash;16. That was a later title. In the original World Tag Team title's "
              "lineage, Demolition's reign is still the longest.",
            q_ld="Who broke Demolition's tag team title record?",
            a_ld="WWE credits The New Day's 484-day reign in 2015-16 with passing Demolition's 478 "
                 "days, though The New Day held the later WWE Tag Team Championship."),
        dict(
            q="Who did Demolition beat at WrestleMania IV?",
            a="Strike Force, Tito Santana and Rick Martel, on March 27, 1988, in Atlantic City.",
            q_ld="Who did Demolition defeat for the WWF Tag Team Championship?",
            a_ld="Demolition beat Strike Force (Tito Santana and Rick Martel) at WrestleMania IV on "
                 "March 27, 1988."),
        dict(
            q="How many times did Ax win the WWF tag titles?",
            a="Three, all with Smash: March 27, 1988; October 2, 1989; and April 1, 1990, at "
              "WrestleMania VI.",
            q_ld="How many times were Demolition WWF Tag Team Champions?",
            a_ld="Demolition (Ax and Smash) were WWF Tag Team Champions three times, in 1988, 1989 "
                 "and 1990."),
        dict(
            q="Was Ax the Masked Superstar?",
            a="Yes. Eadie wrestled as the Masked Superstar from 1976 in Mid-Atlantic and Georgia, and "
              "was inducted into the Professional Wrestling Hall of Fame under that name in 2014.",
            q_ld="Was Bill Eadie the Masked Superstar?",
            a_ld="Yes. Bill Eadie wrestled as the Masked Superstar in Mid-Atlantic Championship "
                 "Wrestling and Georgia Championship Wrestling from 1976."),
        dict(
            q="Where did Crush fit in?",
            a="Crush joined in June 1990 during the third reign, and the team defended as a trio "
              "under the Freebird Rule. Smash and Crush lost the belts at SummerSlam 1990.",
            q_ld="When did Crush join Demolition?",
            a_ld="Crush joined Demolition in June 1990, during their third WWF Tag Team Championship "
                 "reign, and defended the titles under the Freebird Rule."),
        dict(
            q="Is Ax in the WWE Hall of Fame?",
            a="Yes. He and Smash were inducted as Demolition on April 17, 2026, in Las Vegas, by "
              "Haku, The Warlord and Arn Anderson.",
            q_ld="Is Demolition in the WWE Hall of Fame?",
            a_ld="Yes. Demolition (Ax and Smash) were inducted into the WWE Hall of Fame Class of "
                 "2026 on April 17, 2026."),
        dict(
            q="Is Ax still wrestling?",
            a="No. His last match was on August 12, 2017, in Canton, Georgia.",
            q_ld="When did Bill Eadie retire?",
            a_ld="Bill Eadie wrestled his last match on August 12, 2017, for Georgia Premier Wrestling."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="William Reid Eadie"),
        dict(label="Born", value="December 27, 1947", sub="Brownsville, Pennsylvania"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="as billed"),
        dict(label="Weight", value="291 lb", sub="as billed"),
        dict(label="Debut", value="December 15, 1972", sub="as The Paramedic"),
        dict(label="Trained by", value="Boris Malenko &middot; Geeto Mongol"),
        dict(label="Team", value="Demolition", sub="with Smash; Crush in 1990"),
        dict(label="Also known as", value="Masked Superstar &middot; Bolo Mongol &middot; Super Machine"),
        dict(label="Last match", value="August 12, 2017", sub="Canton, Georgia"),
        dict(label="Hall of Fame", value="WWE, 2026", sub="with Smash"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1947-12-27",
    bornplace="Brownsville, Pennsylvania, United States",
    nationality="United States",
    height_cm=191,
    weight_kg=132,
    ld=dict(
        alternateName=["Bill Eadie", "William Reid Eadie", "Masked Superstar", "Demolition Ax"],
        award=["WWF Tag Team Championship (3 reigns, with Smash)",
               "NWA World Tag Team Championship, Mid-Atlantic (2 reigns, with Paul Jones)",
               "NWA National Heavyweight Championship (3 reigns)",
               "NWA Georgia Heavyweight Championship (4 reigns)",
               "NWA Television Championship (1 reign)",
               "WWE Hall of Fame (2026, Demolition)",
               "Professional Wrestling Hall of Fame (2014)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "World Wrestling Federation",
                    "Mid-Atlantic Championship Wrestling", "Georgia Championship Wrestling"],
        description="Bill Eadie (born 1947) is an American retired professional wrestler, the "
                    "Masked Superstar of Mid-Atlantic and Georgia and Ax of Demolition, who held "
                    "the WWF Tag Team Championship three times with Smash, including a 478-day "
                    "reign from WrestleMania IV. He entered the WWE Hall of Fame in 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Ax_(wrestler)"],
    ),
)
