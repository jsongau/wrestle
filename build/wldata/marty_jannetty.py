# -*- coding: utf-8 -*-
"""Marty Jannetty - dossier data.

Compiled November 30, 2026 FROM data/marty-jannetty.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: retired, last match June 16, 2018, retirement
confirmed in a 2023 interview. The latest dated item found is a reported foot
amputation in May 2026; per the brief, health and personal life stay off the
page, so the status line describes his career standing only.

Sections and deliberate omissions:
  * slot5 = factions. The Rockers have no tag-team page on disk, so the lead
    links Shawn Michaels's wrestler page.
  * Legal matters, the 1990 Chuck Austin injury and lawsuit, and the 1992 and
    2005 arrests and releases are left out: none is career-defining here.
  * No Signature section: no star rating opened. The July 19, 1993 Raw match
    with Michaels (PWI Match of the Year) has no result in the opened text, so
    it is a feat, not a record row.
  * No walk-out band: theme not verified.
  * The 1998 WCW loss to Chris Benoit is omitted (not career-defining).
"""

ROWS = [
    # ---- Central States / Japan / AWA
    dict(result="W", date="1985-05-15", promo="IND", type="tag", landmark=True,
         event="Central States", opponent="The Batten Twins",
         stip="First title with Shawn Michaels", title="NWA Central States Tag Team Championship"),
    dict(result="L", date="1985-05-22", promo="IND", type="tag",
         event="Central States", opponent="The Batten Twins",
         stip="Title lost back a week later", title="NWA Central States Tag Team Championship"),
    dict(result="L", date="1985-09-05", promo="IND",
         event="All Japan Pro Wrestling", opponent="Tiger Mask II",
         stip="Singles", title=""),
    dict(result="L", date="1986-04-20", promo="AWA", type="tag",
         event="AWA WrestleRock", opponent="Doug Somers & Buddy Rose",
         stip="Midnight Rockers; crowd of 22,000", title=""),
    dict(result="W", date="1986-06-28", promo="AWA", type="tag",
         event="AWA Battle by the Bay", opponent="Doug Somers, Buddy Rose & Alexis Smirnoff",
         stip="Six-man, with Michaels and Curt Hennig", title=""),
    dict(result="W", date="1986-12-25", promo="AWA", type="tag",
         event="AWA Brawl in St. Paul", opponent="Doug Somers & Buddy Rose",
         stip="Non-title steel cage", title=""),
    dict(result="W", date="1987-01-27", promo="AWA", type="tag", landmark=True,
         event="AWA, Met Center, Bloomington", opponent="Buddy Rose & Doug Somers",
         stip="First AWA reign", title="AWA World Tag Team Championship"),
    dict(result="L", date="1987-05-25", promo="AWA", type="tag",
         event="AWA", opponent="Boris Zhukov & Soldat Ustinov",
         stip="Reign ends", title="AWA World Tag Team Championship"),
    dict(result="W", date="1987-06-03", promo="WWF", type="tag",
         event="WWF Wrestling Challenge", opponent="Jose Estrada Sr. & Jimmy Jack Funk",
         stip="First WWF stint, before both were fired", title=""),
    dict(result="W", date="1987-10-26", promo="AWA", type="tag",
         event="AWA", opponent="The Rock 'n' Roll RPMs",
         stip="Lane and Davis", title="AWA Southern Tag Team Championship"),
    dict(result="W", date="1987-12-27", promo="AWA", type="tag", landmark=True,
         event="AWA", opponent="The Midnight Express",
         stip="Dennis Condrey & Randy Rose; second AWA reign", title="AWA World Tag Team Championship"),
    dict(result="L", date="1988-03-19", promo="AWA", type="tag",
         event="AWA", opponent="Badd Company",
         stip="Pat Tanaka & Paul Diamond", title="AWA World Tag Team Championship"),
    # ---- The Rockers, WWF
    dict(result="W", date="1988-06-18", promo="WWF", type="tag",
         event="WWF Superstars", opponent="Iron Mike Sharpe & the Intruder",
         stip="Rockers TV debut (taped June 1)", title=""),
    dict(result="L", date="1989-01-23", promo="WWF", type="tag", landmark=True,
         event="Madison Square Garden", opponent="The Brain Busters",
         stip="Later rated among PWI's 50 greatest matches", title=""),
    dict(result="L", date="1989-08-28", promo="WWF", type="tag",
         event="SummerSlam", opponent="The Rougeau Brothers & Rick Martel",
         stip="Six-man, with Tito Santana", title=""),
    dict(result="L", date="1989-11-23", promo="WWF", type="tag",
         event="Survivor Series", opponent="The Heenan Family",
         stip="Four-on-four elimination; Bobby Heenan pins Jannetty", title=""),
    dict(result="W", date="1990-10-30", promo="WWF", type="tag", landmark=True,
         event="WWF taping, Fort Wayne", opponent="The Hart Foundation",
         stip="Two out of three falls; the top rope broke; change never recognized",
         title="WWF Tag Team Championship (voided)"),
    dict(result="W", date="1990-11-03", promo="WWF", type="tag",
         event="WWF", opponent="Power and Glory",
         stip="Defense that never aired", title="WWF Tag Team Championship (voided)"),
    dict(result="W", date="1991-08-02", promo="WWF", type="tag",
         event="WWF house show, Pittsburgh", opponent="The Orient Express",
         stip="With Shane Douglas", title=""),
    dict(result="L", date="1991-12-28", promo="WWF", type="tag",
         event="WWF Superstars", opponent="The Legion of Doom",
         stip="Miscommunication with Michaels", title=""),
    dict(result="L", date="1991-12-30", promo="WWF", type="tag", landmark=True,
         event="WWF house show, Green Bay", opponent="The Beverly Brothers",
         stip="The Rockers' last match", title=""),
    # ---- singles, WWF 1993-1996
    dict(result="W", date="1993-05-17", promo="WWF", landmark=True,
         event="Raw", opponent="Shawn Michaels",
         stip="Mr. Perfect involved", title="WWF Intercontinental Championship"),
    dict(result="W", date="1993-05-31", promo="WWF",
         event="Raw", opponent="Bam Bam Bigelow",
         stip="Countout; only TV defense", title="WWF Intercontinental Championship"),
    dict(result="L", date="1993-06-06", promo="WWF", landmark=True,
         event="WWF house show, Albany", opponent="Shawn Michaels",
         stip="Diesel interferes", title="WWF Intercontinental Championship"),
    dict(result="W", date="1993-06-21", promo="WWF",
         event="Raw", opponent="Doink the Clown",
         stip="Best of three falls, reversed decision", title=""),
    dict(result="W", date="1993-11-24", promo="WWF", type="tag",
         event="Survivor Series", opponent="Four-man team",
         stip="Elimination match; sole survivors with the 1-2-3 Kid", title=""),
    dict(result="W", date="1994-01-10", promo="WWF", type="tag", landmark=True,
         event="Raw", opponent="The Quebecers",
         stip="With the 1-2-3 Kid", title="WWF Tag Team Championship"),
    dict(result="L", date="1994-01-17", promo="WWF", type="tag",
         event="Madison Square Garden", opponent="The Quebecers",
         stip="Reign ends (date flagged in data/x-pac.md)", title="WWF Tag Team Championship"),
    # ---- ECW 1995
    dict(result="L", date="1995-02-25", promo="ECW",
         event="ECW Return of the Funker", opponent="Shane Douglas",
         stip="Title match", title="ECW World Heavyweight Championship"),
    dict(result="W", date="1995-04-29", promo="ECW",
         event="ECW", opponent="Shane Douglas",
         stip="Singles", title=""),
    dict(result="L", date="1995-05-13", promo="ECW",
         event="ECW Enter the Sandman", opponent="Eddie Guerrero",
         stip="Title match", title="ECW World Television Championship"),
    dict(result="L", date="1995-06-09", promo="ECW",
         event="ECW", opponent="The Sandman",
         stip="Title match", title="ECW World Heavyweight Championship"),
    # ---- WWF return 1995-1996
    dict(result="L", date="1995-10-22", promo="WWF",
         event="In Your House 4", opponent="Goldust",
         stip="Goldust's in-ring TV debut, Winnipeg", title=""),
    dict(result="L", date="1995-11-19", promo="WWF", type="tag",
         event="Survivor Series", opponent="The 1-2-3 Kid's team",
         stip="Elimination; the Kid beats Jannetty with Sid's help", title=""),
    dict(result="W", date="1995-12-17", promo="WWF", type="tag",
         event="In Your House 5", opponent="Sycho Sid & the 1-2-3 Kid",
         stip="With Razor Ramon", title=""),
    dict(result="L", date="1996-05-11", promo="WWF",
         event="WWF in Kuwait", opponent="Shawn Michaels",
         stip="Title match", title="WWF Championship"),
    dict(result="L", date="1996-12-23", promo="WWF", type="tag",
         event="Raw", opponent="Pierroth & Cibernetico",
         stip="Last WWF match", title=""),
    # ---- WCW / WWE returns / Chikara / end
    dict(result="W", date="1998-01-12", promo="WCW",
         event="WCW Nitro", opponent="Black Cat",
         stip="WCW debut", title=""),
    dict(result="L", date="1998-08-31", promo="WCW",
         event="WCW Nitro", opponent="Konnan",
         stip="Last WCW match", title=""),
    dict(result="W", date="2005-03-14", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="La Résistance",
         stip="One-night Rockers reunion with Michaels", title=""),
    dict(result="L", date="2005-03-15", promo="WWE",
         event="SmackDown", opponent="Kurt Angle",
         stip="Ankle lock after nearly 20 minutes", title=""),
    dict(result="L", date="2007-12-10", promo="WWE",
         event="Raw 15th Anniversary", opponent="Mr. Kennedy",
         stip="Singles", title=""),
    dict(result="L", date="2009-10-19", promo="WWE",
         event="Raw", opponent="The Miz",
         stip="Last WWE appearance", title=""),
    dict(result="W", date="2012-09-16", promo="IND", type="tag",
         event="Chikara King of Trios", opponent="Gauntlet field",
         stip="Gauntlet, with the 1-2-3 Kid", title=""),
    dict(result="L", date="2012-12-02", promo="IND", type="tag",
         event="Chikara Under the Hood", opponent="The Young Bucks",
         stip="With the 1-2-3 Kid", title="Chikara tag titles"),
    dict(result="W", date="2018-06-16", promo="IND", type="tag", landmark=True,
         event="Battle on the Border", opponent="Opposing four-man team",
         stip="Eight-man elimination as captain; final match", title=""),
]
ROWS.sort(key=lambda r: r["date"])

DATA = dict(
    slug="marty-jannetty",
    name="Marty Jannetty",
    realname="Fredrick Martin Jannetty",
    epithet="The Other Rocker",
    hook="Record, Titles & the Rockers",
    art="marty-jannetty",

    meta_desc=("Marty Jannetty: Shawn Michaels's partner in the Midnight Rockers and the Rockers, two AWA World "
               "Tag Team titles, the voided 1990 WWF title win, the Barber Shop split, the 1993 Intercontinental "
               "title and WWF tag titles with the 1-2-3 Kid. Sourced record."),
    og_desc=("The Rockers, the Barber Shop window, the night he beat Shawn Michaels for the Intercontinental title "
             "and the 1993 Match of the Year. All sourced."),
    tw_desc="Marty Jannetty: half of the Rockers, 1993 Intercontinental Champion, WWF Tag Team Champion with the 1-2-3 Kid.",

    debut_label="EST.",
    debut_year="1983",
    height_imp="5&#8242;11&#8243;",
    weight_lb="234",
    vitals_tagline="The Rockers",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="WWE", title="WWE.com", sub="Superstar profile", tag="Watch",
             href="https://www.wwe.com/superstars/marty-jannetty"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Marty_Jannetty"),
    ],

    hero_kick="Intercontinental Champion 1993 &middot; WWF Tag Team Champion 1994 &middot; 2&times; AWA World Tag Team Champion",
    hero_tag="Columbus, Georgia &middot; <em>Mid-South &middot; AWA &middot; WWF &middot; ECW &middot; WCW "
             "&middot; 1983&ndash;2018</em>",
    now_label="NOW",
    now_bold="Retired",
    now_tail=(" &middot; last match June 16, 2018; retirement confirmed in 2023; the 1989 Observer Tag Team of "
              "the Year with Shawn Michaels"),
    hstats=[
        dict(value="2",    x=True,  label="AWA World Tag Reigns"),
        dict(value="1",    x=True,  label="Intercontinental Reign"),
        dict(value="1",    x=True,  label="WWF Tag Title Reign"),
        dict(value="1983", x=False, label="Pro Debut"),
    ],
    ghost_link="Half of the Rockers, and the one who beat Michaels in 1993",
    vlabel="Est. 1983 &middot; Columbus, Georgia",
    mono="MJ",

    correction=3,
    overview=[
        "<b>Marty Jannetty</b> was born Fredrick Martin Jannetty on February 3, 1960 in Columbus, Georgia. He was "
        "a state-level amateur wrestler, a Golden Gloves boxer and a junior college national qualifier before "
        "Jerry and Ted Oates trained him. He debuted in Mid-South Wrestling on September 28, 1983 as Marty Oates, "
        "billed as Jerry's cousin. On May 15, 1985 he and Shawn Michaels won the Central States tag titles from the "
        "Batten Twins.",

        "The AWA paired them as the Midnight Rockers in early 1986. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">AWA World Tag Team reigns, 1987 and 1987 to 1988</span></span>'
        "They took the AWA World Tag Team Championship from Buddy Rose and Doug Somers on January 27, 1987 and from "
        "the Midnight Express on December 27, 1987. A first WWF run in 1987 ended with both men fired. They came back "
        "as the Rockers in 1988, and the Observer named them Tag Team of the Year in 1989. On October 30, 1990 they "
        "beat the Hart Foundation for the WWF titles in Fort Wayne, but the top rope broke, the change never aired, "
        "and the belts went back.",

        "The team split in December 1991. In a Barber Shop segment taped December 2 and aired in January 1992, "
        "Michaels superkicked Jannetty and threw him through a plate glass window. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1993</span>'
        '<span class="pull-cap">PWI Match of the Year: Jannetty vs Michaels, Raw, July 19</span></span>'
        "Jannetty lost to Michaels at the 1993 Royal Rumble, then beat him for the Intercontinental Championship on "
        "Raw on May 17, 1993. Michaels took it back at a house show on June 6. On January 10, 1994 Jannetty and the "
        "1-2-3 Kid won the WWF Tag Team Championship from the Quebecers.",

        "Some things this page does not claim. The Rockers never held a recognized WWF tag title; the 1990 win is "
        "listed as voided. Sources disagree on whether the Barber Shop aired on January 11 or January 12, 1992, so "
        "the page says January. Pay-per-view results the sources do not give, such as WrestleMania V and VI, are not "
        "printed.",

        "After 1994 he worked ECW in 1995, formed the New Rockers with Leif Cassidy in 1996, and wrestled for WCW in "
        "1998. He reunited with Michaels for one night on Raw on March 14, 2005 and last appeared for WWE on October "
        "19, 2009. As of November 30, 2026 he is retired. His final match was an eight-man tag win on June 16, 2018, "
        "and he confirmed his retirement in 2023.",
    ],

    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "AWA", "WWF", "ECW", "WCW", "WWE"],
        promo_labels={"IND": "Territories &amp; indies", "AWA": "AWA", "WWF": "WWF",
                      "ECW": "ECW", "WCW": "WCW", "WWE": "WWE"},
        stats=[
            ("2&times;", "AWA World tag"),
            ("1&times;", "Intercontinental"),
            ("1&times;", "WWF tag"),
            ("5&times;", "Central States tag"),
            ("1989", "Observer tag team"),
            ("2018", "Last match"),
        ],
        lead=("Documented bouts and title changes from 1985 to 2018, a highlight set and not a career count. Tag rows "
              "before 1992 are with Shawn Michaels unless noted. No career win&ndash;loss total is published because "
              "none was verified. Filter by promotion or match type, tap a column header to sort, and turn spoilers "
              "on to see results."),
        rows=ROWS,
    ),

    titles=dict(
        stats=[
            ("1&times;", "WWF Intercontinental"),
            ("1&times;", "WWF World Tag Team"),
            ("2&times;", "AWA World Tag Team"),
            ("1989",     "Observer Tag Team of the Year"),
        ],
        lead="Counts follow Wikipedia. The voided 1990 WWF tag title change is listed but not counted.",
        rows=[
            dict(ic="IC", name="WWF Intercontinental Championship", count="1",
                 sub="May 17, 1993 on Raw from Shawn Michaels &middot; lost to Michaels Jun 6, 1993 in Albany"),
            dict(ic="T", name="WWF World Tag Team Championship", count="1",
                 sub="With the 1-2-3 Kid, Jan 10, 1994 from the Quebecers &middot; lost Jan 17, 1994 at Madison "
                     "Square Garden"),
            dict(ic="T0", name="WWF World Tag Team Championship (voided)", count="0",
                 sub="With Michaels, Oct 30, 1990 over the Hart Foundation in Fort Wayne &middot; never recognized"),
            dict(ic="AW", name="AWA World Tag Team Championship", count="2",
                 sub="With Michaels &middot; Jan 27, 1987 from Rose and Somers, lost May 25, 1987 &middot; Dec 27, "
                     "1987 from the Midnight Express, lost Mar 19, 1988"),
            dict(ic="AS", name="AWA Southern Tag Team Championship", count="2",
                 sub="With Michaels, both over the Rock 'n' Roll RPMs; one dated Oct 26, 1987"),
            dict(ic="CS", name="NWA Central States Tag Team Championship", count="5",
                 sub="With Michaels from May 15, 1985; also with Tommy Rogers (2) and Bob Brown (2)"),
            dict(ic="CH", name="NWA Central States Heavyweight Championship", count="2",
                 sub="Dates not given in the source"),
            dict(ic="MT", name="MTW Heavyweight Championship", count="1",
                 sub="May 1995 from Bruiser Bedlam &middot; lost to Al Snow in August 1995"),
        ],
    ),

    slot5=dict(
        id="factions",
        lead=('He is best known as half of a team with '
              '<a class="opp-link" href="/wrestlers/shawn-michaels/">Shawn Michaels</a>: the Midnight Rockers in '
              'the AWA and the Rockers in the WWF.'),
        cards=[
            dict(era="AWA &middot; 1986&ndash;1988",
                 name="The Midnight Rockers",
                 members="Marty Jannetty, Shawn Michaels",
                 desc="Two AWA World Tag Team title reigns and two AWA Southern reigns."),
            dict(era="WWF &middot; 1988&ndash;1991",
                 name="The Rockers",
                 members="Marty Jannetty, Shawn Michaels",
                 desc="Observer Tag Team of the Year 1989. Split in December 1991; the Barber Shop aired in January 1992."),
            dict(era="WWF &middot; 1993&ndash;1994",
                 name="Jannetty and the 1-2-3 Kid",
                 members="Marty Jannetty, the 1-2-3 Kid",
                 desc="Sole survivors at Survivor Series 1993, then WWF Tag Team Champions on January 10, 1994."),
            dict(era="WWF &middot; 1996",
                 name="The New Rockers",
                 members="Marty Jannetty, Leif Cassidy",
                 desc="Formed in February 1996; ended when Jannetty left in December."),
            dict(era="Central States",
                 name="Uptown Boys",
                 members="Marty Jannetty, Tommy Rogers",
                 desc="Two Central States tag title reigns together."),
        ],
    ),

    personas=dict(
        lead="One name for most of 35 years.",
        cards=[
            dict(mono="MO", era="Mid-South &middot; 1983", name="Marty Oates",
                 desc="Billed as the cousin of his trainer Jerry Oates."),
            dict(mono="MR", era="AWA &middot; 1986&ndash;1988", name="Midnight Rocker",
                 desc="The name the AWA gave the team in 1986."),
            dict(mono="R", era="WWF &middot; 1988&ndash;1991", name="The Rocker",
                 desc="The high-flying half of the WWF's Rockers, with the Rocker Dropper as his finish."),
            dict(mono="MJ", era="1992&ndash;2018", name="Marty Jannetty",
                 desc="Singles run, Intercontinental champion, New Rocker, and a trainer at Chikara."),
            dict(mono="MS", era="Listed alias", name="Marty Scoot McFadden",
                 desc="A ring name Wikipedia lists without detail."),
        ],
    ),

    career=dict(
        lead="Thirty-five years from Mid-South to a last eight-man tag.",
        rows=[
            dict(year="1983", title="Debut", desc="Mid-South, September 28, as Marty Oates."),
            dict(year="1985", title="Michaels", desc="Central States tag titles May 15; loses to Tiger Mask II in All Japan."),
            dict(year="1986", title="Midnight Rockers", desc="The AWA pairs them; WrestleRock loss April 20; cage win December 25."),
            dict(year="1987", title="AWA champions", desc="Titles January 27 and December 27; first WWF stint ends with both fired."),
            dict(year="1988", title="The Rockers", desc="WWF return; TV debut aired June 18."),
            dict(year="1989", title="Tag Team of the Year", desc="The Brain Busters at MSG January 23; SummerSlam six-man loss."),
            dict(year="1990", title="The voided title", desc="Beat the Hart Foundation October 30; the change never airs."),
            dict(year="1991", title="Split", desc="Last Rockers match December 30 in Green Bay."),
            dict(year="1992", title="The Barber Shop", desc="Michaels throws him through the window on TV in January; returns in October."),
            dict(year="1993", title="Intercontinental champion", desc="Beats Michaels May 17; loses June 6; Match of the Year July 19."),
            dict(year="1994", title="Tag champion", desc="With the 1-2-3 Kid January 10; leaves the WWF in the spring."),
            dict(year="1995", title="ECW and back", desc="ECW title matches; WWF return; loses to the debuting Goldust."),
            dict(year="1996", title="New Rockers", desc="With Leif Cassidy; Kuwait title match with Michaels; last WWF match December 23."),
            dict(year="1998", title="WCW", desc="Debuts January 12; last match August 31."),
            dict(year="2005", title="Reunion", desc="Rockers beat La Résistance on Raw March 14."),
            dict(year="2009", title="Last WWE night", desc="Loses to The Miz on Raw October 19."),
            dict(year="2012", title="Chikara", desc="King of Trios gauntlet win; Young Bucks title match."),
            dict(year="2018", title="Final match", desc="Eight-man elimination win June 16."),
        ],
    ),

    rivalries=dict(
        lead="His partner, and the teams across the ring.",
        cards=[
            dict(name="Shawn Michaels",
                 desc="Partner for six years, then the Barber Shop. Jannetty beat him for the Intercontinental title "
                      "on May 17, 1993; their July 19, 1993 Raw match was PWI's Match of the Year."),
            dict(name="The Brain Busters",
                 desc="Arn Anderson and Tully Blanchard. Their January 23, 1989 MSG win over the Rockers is rated among "
                      "PWI's 50 greatest matches."),
            dict(name="The Hart Foundation",
                 desc="Lost the WWF titles to the Rockers on October 30, 1990, in a change WWF never recognized."),
            dict(name="The Quebecers",
                 desc="Lost the WWF titles to Jannetty and the 1-2-3 Kid on January 10, 1994 and won them back a week later."),
            dict(name="Doug Somers & Buddy Rose",
                 desc="The AWA rivals: WrestleRock 1986, the Christmas cage match, and the first AWA title win."),
        ],
    ),

    media=dict(
        h2="Outside the Ring",
        lead="Before and after the ring.",
        rows=[
            dict(when="High school", title="Amateur wrestling", kind="Sport",
                 desc="Georgia state qualifier three years running; later wrestled at Auburn."),
            dict(when="Youth", title="Golden Gloves", kind="Sport",
                 desc="Boxed in the Golden Gloves."),
            dict(when="2011&ndash;2012", title="Chikara", kind="Coaching",
                 desc="Signed as a trainer and wrestler; accompanied the Young Bucks at High Noon."),
            dict(when="2023", title="Bill Apter interview", kind="Interview",
                 desc="Confirmed his retirement, citing two ankle surgeries."),
        ],
    ),

    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1993", "PWI Match of the Year"),
            ("1989", "Observer Tag Team of the Year"),
            ("No. 13", "PWI 500, 1993"),
        ],
        rows=[
            dict(name="Beat Shawn Michaels for the Intercontinental title",
                 sub="Raw, May 17, 1993."),
            dict(name="PWI Match of the Year 1993",
                 sub="Against Michaels on Raw, July 19, 1993."),
            dict(name="Wrestling Observer Tag Team of the Year 1989",
                 sub="With Michaels as the Rockers."),
            dict(name="Two AWA World Tag Team title reigns",
                 sub="January 27, 1987 and December 27, 1987."),
            dict(name="WWF Tag Team Champion",
                 sub="With the 1-2-3 Kid, January 10 to 17, 1994."),
            dict(name="No. 33 among PWI's top 100 tag teams",
                 sub="The Rockers, in the 2003 PWI Years list."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    reference=[
        dict(k="Wikipedia", v="Marty Jannetty", href="https://en.wikipedia.org/wiki/Marty_Jannetty"),
        dict(k="Wikipedia", v="The Rockers", href="https://en.wikipedia.org/wiki/The_Rockers"),
        dict(k="WWE.com", v="Superstar profile", href="https://www.wwe.com/superstars/marty-jannetty"),
        dict(k="Wrestling Recaps", v="Survivor Series 1993", href="https://wrestlingrecaps.com/2010/08/13/wwf-survivor-series-1993-11241993/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/marty-jannetty.md"),
    ],

    faq=[
        dict(q="What is Marty Jannetty's real name?",
             a="Fredrick Martin Jannetty. He was born on February 3, 1960 in Columbus, Georgia.",
             q_ld="What is Marty Jannetty's real name?",
             a_ld="Marty Jannetty's real name is Fredrick Martin Jannetty. He was born on February 3, 1960 in "
                  "Columbus, Georgia."),
        dict(q="Who were the Rockers?",
             a="Marty Jannetty and Shawn Michaels. They were the Midnight Rockers in the AWA from 1986 and the Rockers "
               "in the WWF from 1988 to 1991.",
             q_ld="Who were the Rockers in the WWF?",
             a_ld="The Rockers were Marty Jannetty and Shawn Michaels, a WWF tag team from 1988 to 1991 who had been "
                  "the Midnight Rockers in the AWA."),
        dict(q="Did the Rockers ever win the WWF Tag Team Championship?",
             a="Not officially. They beat the Hart Foundation on October 30, 1990, but the top rope broke, the change "
               "never aired and the belts went back.",
             q_ld="Were the Rockers ever WWF Tag Team Champions?",
             a_ld="No. Marty Jannetty and Shawn Michaels beat the Hart Foundation on October 30, 1990, but the WWF "
                  "never recognized the title change."),
        dict(q="What happened at the Barber Shop?",
             a="On Brutus Beefcake's Barber Shop segment, taped December 2, 1991 and aired in January 1992, Michaels "
               "superkicked Jannetty and threw him through a plate glass window. It ended the Rockers.",
             q_ld="What was the Barber Shop window incident?",
             a_ld="On Brutus Beefcake's Barber Shop segment, aired in January 1992, Shawn Michaels superkicked Marty "
                  "Jannetty and threw him through a window, ending the Rockers."),
        dict(q="Did Marty Jannetty beat Shawn Michaels?",
             a="Yes. He won the Intercontinental Championship from Michaels on Raw on May 17, 1993. Michaels won it "
               "back on June 6.",
             q_ld="When did Marty Jannetty win the Intercontinental Championship?",
             a_ld="Marty Jannetty won the WWF Intercontinental Championship from Shawn Michaels on Raw on May 17, "
                  "1993 and lost it back to Michaels on June 6, 1993."),
        dict(q="Who did Marty Jannetty win the tag titles with?",
             a="The 1-2-3 Kid. They beat the Quebecers on Raw on January 10, 1994 and lost the belts a week later.",
             q_ld="Did Marty Jannetty hold the WWF Tag Team Championship?",
             a_ld="Yes. Marty Jannetty and the 1-2-3 Kid won the WWF Tag Team Championship from the Quebecers on "
                  "January 10, 1994."),
        dict(q="What was Marty Jannetty's finisher?",
             a="The Rocker Dropper, a leg drop bulldog.",
             q_ld="What was Marty Jannetty's finishing move?",
             a_ld="Marty Jannetty's finishing move was the Rocker Dropper, a leg drop bulldog."),
        dict(q="Who were the New Rockers?",
             a="Jannetty and Leif Cassidy, later known as Al Snow, from February to December 1996.",
             q_ld="Who were the New Rockers in the WWF?",
             a_ld="The New Rockers were Marty Jannetty and Leif Cassidy (Al Snow), a WWF tag team in 1996."),
        dict(q="Is Marty Jannetty retired?",
             a="Yes. His last match was on June 16, 2018, and he confirmed his retirement in a 2023 interview.",
             q_ld="When was Marty Jannetty's last match?",
             a_ld="Marty Jannetty's last match was an eight-man elimination tag on June 16, 2018. He confirmed his "
                  "retirement in 2023."),
    ],

    tape=[
        dict(label="Real name", value="Fredrick Martin Jannetty"),
        dict(label="Born", value="February 3, 1960", sub="Columbus, Georgia &middot; age 66"),
        dict(label="Height", value="5&#8242;11&#8243;", sub="1.80 m, as billed"),
        dict(label="Weight", value="234 lb", sub="106 kg, as billed"),
        dict(label="Trained by", value="Jerry Oates &middot; Ted Oates"),
        dict(label="Debut", value="September 28, 1983", sub="Mid-South, as Marty Oates"),
        dict(label="Finisher", value="Rocker Dropper", sub="leg drop bulldog"),
        dict(label="Tag partner", value="Shawn Michaels", sub="the Rockers, 1985&ndash;1991"),
        dict(label="Last match", value="June 16, 2018", sub="Battle on the Border, Ohio"),
        dict(label="Also known as", value="Marty Oates"),
    ],

    born_iso="1960-02-03",
    bornplace="Columbus, Georgia, United States",
    nationality="United States",
    height_cm=180,
    weight_kg=106,
    ld=dict(
        alternateName=["Fredrick Martin Jannetty", "Marty Oates", "The Rockers", "The Midnight Rockers"],
        award=["WWF Intercontinental Championship (1 reign, 1993)",
               "WWF World Tag Team Championship (1 reign, with the 1-2-3 Kid, 1994)",
               "AWA World Tag Team Championship (2 reigns, with Shawn Michaels)",
               "AWA Southern Tag Team Championship (2 reigns, with Shawn Michaels)",
               "NWA Central States Tag Team Championship (5 reigns)",
               "Wrestling Observer Newsletter Tag Team of the Year (1989)",
               "Pro Wrestling Illustrated Match of the Year (1993)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "WWF", "AWA"],
        description="Marty Jannetty is an American retired professional wrestler, best known as Shawn Michaels's "
                    "partner in the Midnight Rockers and the Rockers. He held the AWA World Tag Team Championship "
                    "twice, won the WWF Intercontinental Championship from Michaels in 1993, and held the WWF Tag "
                    "Team Championship with the 1-2-3 Kid in 1994.",
        sameAs=["https://en.wikipedia.org/wiki/Marty_Jannetty",
                "https://www.wwe.com/superstars/marty-jannetty"],
    ),
)
