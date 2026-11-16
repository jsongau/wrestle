# -*- coding: utf-8 -*-
"""Jimmy Hart - dossier data.

Compiled November 16, 2026, from data/jimmy-hart.md (every fact there carries a URL).
New page: there was no old Wrestle Lore page to harvest.

Living subject. Status as of 2026-11-16: signed to WWE on a Legends deal; inducted the
Hogan vs Andre WrestleMania III Immortal Moment in April 2026; attended the Jerry Lawler
street renaming in Memphis on August 20, 2026. No report of death or hospitalization
was found in searches run that day.

He was a manager first. The record table is honest about that: two rows are his own
dated matches (stip starts "Wrestled") and the rest are landmark matches he managed
(stip starts "Managed"; the W/L is his client's result). The record lead says so.

Deliberate omissions:
  * No career win-loss total. None is published or verifiable.
  * No Signature section. No star rating for a match he managed was verified.
  * No walk-out theme band. He wrote themes for others; his own entrance theme was not
    verified.
  * No social links and no "Right Now" pulse; status lives in the hero line.
  * Fall Brawl 1995 and Starrcade 1995 are not rows: the Dungeon of Doom article and the
    Halloween Havoc 1995 article disagree on where the belt shot happened, and the
    Starrcade claim is single-source (both flagged in the .md).
  * The 1981 AWA Southern title win and any Hart vs Andy Kaufman match are undated in the
    sources, so they stay in prose.
"""

ROWS = [
    # ---- WWF, 1985-1993
    dict(result="L", date="1985-03-31", promo="WWF", landmark=True,
         event="WrestleMania I", opponent="Junkyard Dog",
         stip="Managed: Greg Valentine loses by countout and keeps the title; Hart's first WrestleMania",
         title="Intercontinental Championship"),
    dict(result="W", date="1985-03-31", promo="WWF",
         event="WrestleMania I", opponent="S. D. Jones",
         stip="Managed: King Kong Bundy wins, billed by WWE at nine seconds",
         title=""),
    dict(result="W", date="1986-04-07", promo="WWF", type="tag",
         event="WrestleMania 2", opponent="Junkyard Dog & Tito Santana",
         stip="Managed: Terry and Hoss Funk win; Hart's megaphone comes into play",
         title=""),
    dict(result="W", date="1986-07-12", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Battle royal field",
         stip="Wrestled: wins a battle royal and the $50,000 prize",
         title=""),
    dict(result="W", date="1987-01-26", promo="WWF", type="tag", landmark=True,
         event="Superstars taping, Tampa", opponent="British Bulldogs",
         stip="Managed: the Hart Foundation win the titles with help from referee Danny Davis; aired February 7",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1987-03-29", promo="WWF", type="tag",
         event="WrestleMania III", opponent="British Bulldogs & Tito Santana",
         stip="Managed: the Hart Foundation and Danny Davis win a six-man, 8:52",
         title=""),
    dict(result="W", date="1987-03-29", promo="WWF",
         event="WrestleMania III", opponent="Jake Roberts",
         stip="Managed: Honky Tonk Man wins, 7:04, after Hart pulls Roberts' legs; Alice Cooper puts Damien on Hart",
         title=""),
    dict(result="W", date="1987-06-02", promo="WWF", landmark=True,
         event="Superstars taping, Buffalo", opponent="Ricky Steamboat",
         stip="Managed: Honky Tonk Man wins the title and holds it 454 days; aired June 13",
         title="Intercontinental Championship"),
    dict(result="L", date="1987-10-27", promo="WWF", type="tag",
         event="WWF", opponent="Strike Force",
         stip="Managed: the Hart Foundation lose the titles after 274 days; Neidhart submits to a Boston crab",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1988-08-29", promo="WWF", landmark=True,
         event="SummerSlam", opponent="Ultimate Warrior",
         stip="Managed: Honky Tonk Man's 454-day reign ends in 31 seconds",
         title="Intercontinental Championship"),
    dict(result="L", date="1989-04-02", promo="WWF", type="tag",
         event="WrestleMania V", opponent="The Hart Foundation",
         stip="Managed: Rhythm and Blues lose to the team Hart used to manage",
         title=""),
    dict(result="W", date="1991-03-24", promo="WWF", type="tag", landmark=True,
         event="WrestleMania VII", opponent="The Hart Foundation",
         stip="Managed: the Nasty Boys win the titles; Neidhart is hit with Hart's motorcycle helmet",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1991-03-24", promo="WWF",
         event="WrestleMania VII", opponent="Tito Santana",
         stip="Managed: the Mountie wins in about a minute with a cattle prod",
         title=""),
    dict(result="L", date="1991-08-26", promo="WWF", type="tag",
         event="SummerSlam", opponent="Legion of Doom",
         stip="Managed: the Nasty Boys lose the titles, no disqualification, no countout",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1992-01-17", promo="WWF", landmark=True,
         event="WWF", opponent="Bret Hart",
         stip="Managed: the Mountie wins the title",
         title="Intercontinental Championship"),
    dict(result="L", date="1992-01-19", promo="WWF",
         event="Royal Rumble", opponent="Roddy Piper",
         stip="Managed: the Mountie loses the title two days later, submission, 5:21",
         title="Intercontinental Championship"),
    dict(result="W", date="1992-02-07", promo="WWF", type="tag", landmark=True,
         event="House show, Denver", opponent="Legion of Doom",
         stip="Managed: Money Inc. win the titles after Hart sells them the shot",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1992-04-05", promo="WWF", type="tag",
         event="WrestleMania VIII", opponent="Natural Disasters",
         stip="Managed: Money Inc. lose by countout and keep the titles",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1992-10-13", promo="WWF", type="tag",
         event="Wrestling Challenge taping", opponent="Natural Disasters",
         stip="Managed: Money Inc. regain the titles",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1993-04-04", promo="WWF", type="tag", landmark=True,
         event="WrestleMania IX", opponent="Money Inc.",
         stip="Managed: the Mega-Maniacs are disqualified after Hart, in a striped shirt, counts a pin for them",
         title="WWF Tag Team Championship"),
    # ---- WCW
    dict(result="W", date="1994-07-17", promo="WCW", landmark=True,
         event="Bash at the Beach", opponent="Ric Flair",
         stip="Managed: Hulk Hogan wins his first WCW world title, leg drop, 21:50",
         title="WCW World Heavyweight Championship"),
    dict(result="L", date="1995-10-29", promo="WCW", landmark=True,
         event="Halloween Havoc", opponent="The Giant",
         stip="Managed, then turned: Hart hits the referee and then Hogan with the belt and joins the Dungeon of Doom",
         title="WCW World Heavyweight Championship"),
    # ---- Memphis
    dict(result="L", date="2003-08-02", promo="MEM", landmark=True,
         event="Memphis Wrestling", opponent="Jimmy Valiant",
         stip="Wrestled: loses a Loser Eats Dog Food match",
         title=""),
]

_WRESTLED = len([r for r in ROWS if r["stip"].startswith("Wrestled")])
_MANAGED = len(ROWS) - _WRESTLED

DATA = dict(
    slug="jimmy-hart",
    name="Jimmy Hart",
    realname="James Ray Hart",
    epithet="The Mouth of the South",
    hook="Record, Clients &amp; the Megaphone",
    art="jimmy-hart",

    meta_desc=("Jimmy Hart, the Mouth of the South: Gentrys singer on the 1965 hit \"Keep On "
               "Dancing,\" Memphis First Family manager, WWF manager of the Hart Foundation, "
               "Honky Tonk Man, the Nasty Boys and Money Inc., Hulk Hogan's WCW manager, theme "
               "writer, 2005 Hall of Famer. Sourced record and career."),
    og_desc=("The Mouth of the South: a top-five record in 1965, Memphis with Lawler and "
             "Kaufman, four WWF tag title wins as a manager, Hogan in WCW and the Halloween "
             "Havoc turn, all sourced."),
    tw_desc="Jimmy Hart sang on a top-five hit, then picked up a megaphone and managed champions for three decades.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1978",
    height_imp="5&#8242;10&#8243;",
    weight_lb="166",
    vitals_tagline="The Mouth of the South",
    support_note="Profile &middot; History &middot; Read",
    sp_items=[
        dict(ic="WW", title="WWE.com profile", sub="Hall of Fame, Class of 2005",
             tag="Read", href="https://www.wwe.com/superstars/jimmyhart"),
        dict(ic="KD", title="Keep On Dancing", sub="The Gentrys, No. 4, 1965",
             tag="Read", href="https://en.wikipedia.org/wiki/Keep_On_Dancing_(The_Gentrys_song)"),
        dict(ic="MI", title="Money Inc.", sub="His last WWF heel team",
             tag="Read", href="https://en.wikipedia.org/wiki/Money_Inc."),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2005 &middot; the Gentrys &middot; Memphis, the WWF and WCW",
    hero_tag="Jackson, Mississippi &middot; billed from Memphis, Tennessee &middot; <em>CWA &middot; "
             "WWF &middot; WCW &middot; Memphis Wrestling &middot; 1978&ndash;</em>",
    now_label="Status &middot; November 2026",
    now_bold="WWE Legends deal",
    now_tail=(" &middot; inducted the Hogan vs Andre Immortal Moment, April 2026 &middot; WWE "
              "Hall of Fame, Class of 2005, inducted by Jerry Lawler"),
    hstats=[
        dict(value="4",    x=True,  label="WWF Tag Title Wins Managed"),
        dict(value="No. 4", x=False, label="Billboard Peak, 1965"),
        dict(value="454",  x=False, label="Day Honky Tonk Reign"),
        dict(value="2005", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From a Memphis garage band to the Hall of Fame",
    vlabel="Est. 1978 &middot; Memphis, Tennessee",
    mono="JH",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Jimmy Hart</b> had a hit record before he had a wrestler. He sang with the Gentrys, "
        "the Memphis band whose &ldquo;Keep On Dancing&rdquo; reached No. 4 on the Billboard "
        "Hot 100 on October 30, 1965. Then Jerry Lawler brought him into wrestling, and he "
        "became the Mouth of the South: a small man in loud jackets with a megaphone, talking "
        "for men twice his size. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">No. 4</span>'
        '<span class="pull-cap">the Gentrys&rsquo; &ldquo;Keep On Dancing&rdquo; on the Billboard Hot 100, October 30, 1965</span></span>'
        "In the WWF he managed the Hart Foundation, the Nasty Boys and Money Inc. to the tag "
        "team titles. He managed The Honky Tonk Man to an Intercontinental reign of 454 days. "
        "In WCW he walked Hulk Hogan to his first world title there.",

        "He was born James Ray Hart in Jackson, Mississippi, on January 1, 1944, and grew up in "
        "Memphis. In the late 1970s he built the First Family in the Memphis territory to take "
        "the title from Lawler. Its members over the years included King Kong Bundy, Rick Rude, "
        "Randy Savage, Jim Neidhart, Kamala and the Honky Tonk Man. In 1982 Lawler piledrove "
        "Andy Kaufman and slapped him on Late Night with David Letterman. Kaufman sided with "
        "Hart&rsquo;s group, and the three-way feud ran more than a year. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">454</span>'
        '<span class="pull-cap">days of The Honky Tonk Man&rsquo;s Intercontinental reign with Hart in his corner, 1987&ndash;1988</span></span>'
        "He even held a title himself, the AWA Southern Heavyweight Championship, for five days "
        "in 1981.",

        "One correction to the usual story. Hart was one of the Gentrys&rsquo; regular lead "
        "singers, but Larry Raspberry sang lead on &ldquo;Keep On Dancing.&rdquo; And WWE.com "
        "says he managed Greg Valentine to the Intercontinental title, but Valentine won it in "
        "September 1984 under Captain Lou Albano. Hart came in just before WrestleMania I and "
        "managed the defense.",

        "Hart turned on Money Inc. on Raw on February 15, 1993 and joined Hogan and Brutus "
        "Beefcake as the Mega-Maniacs. At WrestleMania IX he put on a striped shirt and counted "
        "a pin for them himself. He followed Hogan to WCW, and Hogan beat Ric Flair at Bash at "
        "the Beach on July 17, 1994. At Halloween Havoc on October 29, 1995 Hart hit the "
        "referee and then Hogan with the belt and joined the Dungeon of Doom. He later revived "
        "the First Family in WCW and launched 3 Count, a boy-band parody.",

        "He also wrote the music. Wikipedia credits him with themes for the Hart Foundation, "
        "Hulk Hogan, Sting, the Big Boss Man, the Legion of Doom, the Nasty Boys and Ted "
        "DiBiase, and with the SummerSlam &rsquo;88 and WrestleMania VI themes. WWE inducted "
        "him into its Hall of Fame on April 2, 2005, with Lawler giving the speech. He is "
        "signed to a WWE Legends deal. In April 2026 he inducted Hogan&rsquo;s WrestleMania III "
        "match with Andre the Giant into the Hall of Fame, nine months after Hogan&rsquo;s "
        "death.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "WCW", "MEM"],
        promo_labels={"WWF": "WWF", "WCW": "WCW", "MEM": "Memphis"},
        stats=[
            (str(_WRESTLED), "Matches he wrestled here"),
            (str(_MANAGED),  "Managed matches here"),
            ("4",    "WWF tag title wins managed"),
            ("2",    "IC title wins managed"),
            ("1",    "WCW world title managed"),
            ("1",    "Title as a wrestler"),
        ],
        lead=("He was a manager, so this table is two lists in one, labelled row by row. Rows "
              "marked &ldquo;Wrestled&rdquo; are his own dated matches. Rows marked "
              "&ldquo;Managed&rdquo; are landmark matches of his clients, and the result shown "
              "is the client&rsquo;s. It is a highlight set, not a career count. No "
              "win&ndash;loss total is published because none was verified. His 1981 AWA "
              "Southern title win is undated in the sources and stays in the prose."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",        "Title as a wrestler"),
            ("2&times;", "PWI Manager of the Year"),
            ("4",        "Halls of fame"),
            ("2005",     "WWE Hall of Fame"),
        ],
        lead=("One belt was his own. The honors are his own. The titles below them belonged to "
              "the men and women he managed, listed because they were won with him in the "
              "corner."),
        rows=[
            dict(ic="AS", name="AWA Southern Heavyweight Championship", count="1",
                 sub="1981 &middot; five days &middot; date and opponent not given in sources"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2005 &middot; April 2, 2005, Los Angeles &middot; inducted by Jerry Lawler"),
            dict(ic="WO", name="Wrestling Observer Newsletter Hall of Fame", count="1",
                 sub="Class of 2018"),
            dict(ic="MW", name="Memphis Wrestling Hall of Fame", count="1", sub="Class of 2017"),
            dict(ic="MM", name="Memphis Music Hall of Fame", count="1",
                 sub="Class of 2017, per Wikipedia &middot; the hall lists the Gentrys as inductees"),
            dict(ic="MY", name="PWI Manager of the Year", count="2", sub="1987 &middot; 1994"),
            dict(ic="WM", name="Wrestling Observer Manager of the Year", count="1", sub="1983"),
            dict(ic="BI", name="Wrestling Observer Best on Interviews", count="1", sub="1984"),
            dict(ic="CA", name="Cauliflower Alley Club Manager's Award", count="1", sub="2015"),
            dict(ic="TT", name="Managed: WWF Tag Team Championship", count="4",
                 sub="Hart Foundation, January 26, 1987 &middot; Nasty Boys, March 24, 1991 "
                     "&middot; Money Inc., February 7, 1992 and October 13, 1992"),
            dict(ic="IC", name="Managed: Intercontinental Championship", count="2",
                 sub="The Honky Tonk Man, June 2, 1987, 454 days &middot; the Mountie, January "
                     "17, 1992"),
            dict(ic="WC", name="Managed: WCW World Heavyweight Championship", count="1",
                 sub="Hulk Hogan, July 17, 1994, Bash at the Beach"),
            dict(ic="WT", name="Managed: WWF Women's Tag Team Championship", count="&middot;",
                 sub="The Glamour Girls, per WWE.com &middot; no date given"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('He named his stables, and some of the names stuck. His first great tag team has '
              'its own page: <a class="opp-link" href="/tag-teams/the-hart-foundation/">The Hart '
              'Foundation</a>.'),
        cards=[
            dict(era="Memphis &middot; late 1970s&ndash;1985",
                 name="The First Family",
                 members="King Kong Bundy, Rick Rude, Randy Savage, Lanny Poffo, Jim Neidhart, Kamala, Eddie Gilbert, Kevin Sullivan, Wayne Ferris, Andy Kaufman and more",
                 desc="Built to take the title from Jerry Lawler, his former protégé. The feud ran "
                      "into the 1980s and pulled in Andy Kaufman."),
            dict(era="WWF &middot; 1985&ndash;1988",
                 name="The Hart Foundation",
                 members="Bret Hart, Jim Neidhart; Danny Davis in 1987",
                 desc="The name first belonged to Hart's stable. The team won the WWF Tag Team "
                      "Championship on January 26, 1987 and held it 274 days. They split from Hart "
                      "in 1988."),
            dict(era="WWF &middot; 1988&ndash;1990",
                 name="Rhythm and Blues",
                 members="The Honky Tonk Man, Greg Valentine",
                 desc="Two of his singles clients in matching Elvis gear. They lost to the Hart "
                      "Foundation at WrestleMania V."),
            dict(era="WWF &middot; 1990&ndash;1992",
                 name="The Nasty Boys",
                 members="Brian Knobbs, Jerry Sags",
                 desc="Debuted with Hart on December 29, 1990, won the tag titles at WrestleMania "
                      "VII and lost them to the Legion of Doom at SummerSlam 1991. They dumped Hart "
                      "in fall 1992."),
            dict(era="WWF &middot; 1992&ndash;1993",
                 name="Money Inc.",
                 members="Ted DiBiase, IRS",
                 desc="Hart dropped the Natural Disasters and sold Money Inc. a title shot. Two tag "
                      "title wins followed before he turned on them in February 1993."),
            dict(era="WWF &middot; 1993",
                 name="The Mega-Maniacs",
                 members="Hulk Hogan, Brutus Beefcake",
                 desc="His first run as a fan favorite. At WrestleMania IX he refereed his own "
                      "count and got his team disqualified."),
            dict(era="WCW &middot; 1995&ndash;1997",
                 name="The Dungeon of Doom",
                 members="Kevin Sullivan's stable; The Giant, Lex Luger and others",
                 desc="Hart joined after turning on Hogan at Halloween Havoc 1995. The stable ended "
                      "on July 13, 1997."),
            dict(era="WCW &middot; 1998&ndash;2001",
                 name="The First Family (WCW) &middot; 3 Count",
                 members="Meng, the Barbarian, Hugh Morrus, Brian Knobbs, Jerry Flynn &middot; Shannon Moore, Shane Helms, Evan Karagias",
                 desc="He revived his Memphis stable name in late 1998. 3 Count, his boy-band "
                      "parody, debuted on Thunder on December 23, 1999."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="A singer, a wimp, a mouth and a Hall of Famer.",
        cards=[
            dict(mono="GE", era="The Gentrys &middot; 1960s", name="The singer",
                 desc="One of the band's usual lead singers. &ldquo;Keep On Dancing&rdquo; went to "
                      "No. 4 in 1965 and sold over a million copies."),
            dict(mono="W", era="Memphis &middot; 1980s", name="&ldquo;The Wimp&rdquo;",
                 desc="His Memphis nickname. A parody song, "
                      "&ldquo;Wimpbusters,&rdquo; was written to mock him."),
            dict(mono="MS", era="1978&ndash;", name="The Mouth of the South",
                 desc="The name that stuck. Loud jackets, nonstop talk, and the megaphone he used "
                      "to direct his men and sometimes to hit people."),
            dict(mono="CO", era="Also billed", name="The Colonel &middot; The Memphis Chicken",
                 desc="Two more names Wikipedia lists among his billings."),
            dict(mono="MM", era="WWF &middot; 1993", name="The fan favorite",
                 desc="After his February 15, 1993 change of heart, the manager of Hulk Hogan and "
                      "Brutus Beefcake."),
            dict(mono="HF", era="2005&ndash;", name="The Hall of Famer",
                 desc="Inducted by Jerry Lawler in 2005. He has since inducted Greg Valentine, The "
                      "Honky Tonk Man and the Hogan vs Andre Immortal Moment."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A top-five record to the Hall of Fame.",
        rows=[
            dict(year="1944", title="Born in Jackson",
                 desc="James Ray Hart is born January 1 and grows up in Memphis, where he "
                      "graduates from Treadwell High School."),
            dict(year="1965", title="Keep On Dancing",
                 desc="The Gentrys' single peaks at No. 4 on the Billboard Hot 100 on October 30."),
            dict(year="1978", title="Into wrestling",
                 desc="Jerry Lawler brings him in. He forms the First Family to chase Lawler's "
                      "title."),
            dict(year="1981", title="A belt of his own",
                 desc="Holds the AWA Southern Heavyweight Championship for five days."),
            dict(year="1982", title="Lawler and Kaufman",
                 desc="Lawler piledrives Andy Kaufman on April 5 and slaps him on Letterman on "
                      "July 29. Kaufman sides with Hart's group."),
            dict(year="1985", title="To the WWF",
                 desc="Arrives just before WrestleMania I, with Greg Valentine and King Kong Bundy. "
                      "Trades Bundy to Bobby Heenan in September."),
            dict(year="1986", title="Battle royal winner",
                 desc="Wins a $50,000 battle royal at Madison Square Garden on July 12."),
            dict(year="1987", title="Two champions",
                 desc="The Hart Foundation win the tag titles on January 26. The Honky Tonk Man "
                      "wins the Intercontinental title on June 2."),
            dict(year="1988", title="End of two runs",
                 desc="The Hart Foundation split from him. Honky's 454-day reign ends at SummerSlam "
                      "on August 29."),
            dict(year="1991", title="The Nasty Boys",
                 desc="They take the tag titles from the Hart Foundation at WrestleMania VII on "
                      "March 24."),
            dict(year="1992", title="The Mountie and Money Inc.",
                 desc="The Mountie wins the Intercontinental title on January 17. Money Inc. win "
                      "the tag titles on February 7 and again on October 13."),
            dict(year="1993", title="Change of heart",
                 desc="Turns on Money Inc. on February 15 and manages the Mega-Maniacs at "
                      "WrestleMania IX."),
            dict(year="1994", title="Hogan in WCW",
                 desc="Hogan beats Ric Flair for the WCW world title at Bash at the Beach on "
                      "July 17."),
            dict(year="1995", title="The turn on Hogan",
                 desc="Hits Hogan with the belt at Halloween Havoc on October 29 and joins the "
                      "Dungeon of Doom."),
            dict(year="1998", title="The First Family returns",
                 desc="Revives the stable name in WCW with Meng, the Barbarian and Hugh Morrus."),
            dict(year="1999", title="3 Count",
                 desc="His boy-band parody debuts on Thunder on December 23."),
            dict(year="2001", title="Booking committee",
                 desc="Joins WCW's booking committee in February."),
            dict(year="2003", title="Memphis Wrestling",
                 desc="Loses a Loser Eats Dog Food match to Jimmy Valiant on August 2."),
            dict(year="2004", title="The book",
                 desc="The Mouth of the South is released on November 18."),
            dict(year="2005", title="Hall of Fame",
                 desc="Inducted April 2 in Los Angeles by Jerry Lawler, the same night as Hogan."),
            dict(year="2010", title="Wrestlicious",
                 desc="Launches an all-female promotion."),
            dict(year="2025", title="Losing Hogan",
                 desc="Hogan dies July 24. Hart appears on the SmackDown tribute the next night and "
                      "attends the first Real American Freestyle event on August 30."),
            dict(year="2026", title="Still on call",
                 desc="Inducts the Hogan vs Andre Immortal Moment in April. Attends the Jerry "
                      "Lawler street renaming in Memphis on August 20."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The friend who started it, the friend who kept him, and the teams in his way.",
        cards=[
            dict(name="Jerry Lawler", slug="jerry-lawler",
                 desc="Lawler brought him into wrestling, and Hart built the First Family to take "
                      "his title. The Kaufman angle ran through both of them. Lawler inducted him "
                      "into the Hall of Fame in 2005."),
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="His Mega-Maniac in 1993 and his champion at Bash at the Beach 1994. Hart "
                      "turned on him at Halloween Havoc 1995, and the two stayed close friends "
                      "until Hogan's death in 2025."),
            dict(name="Bret Hart", slug="bret-hart",
                 desc="His client in the Hart Foundation until 1988. Hart's later teams took the "
                      "tag titles from Bret's team at WrestleMania VII, and the Mountie took the "
                      "Intercontinental title from Bret in 1992."),
            dict(name="Legion of Doom",
                 desc="The Nasty Boys lost the tag titles to them at SummerSlam 1991. Money Inc. "
                      "took the titles from them on February 7, 1992."),
            dict(name="Ultimate Warrior", slug="ultimate-warrior",
                 desc="Pinned The Honky Tonk Man in 31 seconds at SummerSlam 1988 and ended "
                      "Hart's longest title run as a manager."),
            dict(name="Jake Roberts", slug="jake-roberts",
                 desc="Lost to Honky at WrestleMania III when Hart pulled his legs. Alice Cooper "
                      "dropped the python Damien on Hart afterward."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Music, Books &amp; TV",
        lead="The musician never left.",
        rows=[
            dict(when="1965", title="Keep On Dancing", kind="Single",
                 desc="The Gentrys, Youngstown then MGM. No. 4 Billboard, No. 5 Cashbox, over a "
                      "million sold. Larry Raspberry sang lead."),
            dict(when="1985", title="Outrageous Conduct", kind="Album",
                 desc="His solo record."),
            dict(when="1985&ndash;2001", title="Entrance themes", kind="Music",
                 desc="Credited with themes for the Hart Foundation, Hulk Hogan, Sting, the Big Boss "
                      "Man, the Legion of Doom, the Nasty Boys and Ted DiBiase, and the SummerSlam "
                      "'88 and WrestleMania VI themes."),
            dict(when="2004", title="The Mouth of the South", kind="Book",
                 desc="Autobiography, released November 18, 2004."),
            dict(when="2010", title="Wrestlicious", kind="TV",
                 desc="The all-female promotion he launched."),
            dict(when="Film &amp; TV", title="Monster Brawl &middot; Big Money Rustlas &middot; Legends' House", kind="Screen",
                 desc="Film roles and the WWE Legends' House series."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("4",   "WWF tag title wins managed"),
            ("3",   "Different tag teams"),
            ("454", "Day IC reign managed"),
        ],
        rows=[
            dict(name="A top-five pop record before wrestling",
                 sub="&ldquo;Keep On Dancing,&rdquo; No. 4 on the Billboard Hot 100, October 30, 1965."),
            dict(name="Three different teams to the WWF Tag Team Championship",
                 sub="The Hart Foundation (1987), the Nasty Boys (1991), Money Inc. (1992, twice)."),
            dict(name="The longest Intercontinental reign of its era",
                 sub="The Honky Tonk Man, 454 days, June 2, 1987 to August 29, 1988, with Hart in "
                     "his corner."),
            dict(name="Managed Hogan to his first WCW world title",
                 sub="Bash at the Beach, July 17, 1994, Orlando."),
            dict(name="Counted his own pin at WrestleMania",
                 sub="WrestleMania IX, April 4, 1993, in a striped shirt."),
            dict(name="PWI Manager of the Year in two promotions",
                 sub="1987 in the WWF and 1994 in WCW."),
            dict(name="Four halls of fame",
                 sub="WWE (2005), Memphis Wrestling (2017), Memphis Music (2017), Wrestling "
                     "Observer (2018)."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The theme "
                  "song credits come from a single source and do not name co-writers."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Jimmy_Hart"),
        dict(k="WWE.com", v="Hall of Fame profile", href="https://www.wwe.com/superstars/jimmyhart"),
        dict(k="Wikipedia", v="Keep On Dancing", href="https://en.wikipedia.org/wiki/Keep_On_Dancing_(The_Gentrys_song)"),
        dict(k="Wikipedia", v="WWE Hall of Fame (2005)", href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2005)"),
        dict(k="Wikipedia", v="The First Family", href="https://en.wikipedia.org/wiki/First_Family_(professional_wrestling)"),
        dict(k="Wikipedia", v="The Nasty Boys", href="https://en.wikipedia.org/wiki/The_Nasty_Boys"),
        dict(k="Wikipedia", v="Money Inc.", href="https://en.wikipedia.org/wiki/Money_Inc."),
        dict(k="Wikipedia", v="Bash at the Beach 1994", href="https://en.wikipedia.org/wiki/Bash_at_the_Beach_(1994)"),
        dict(k="Wikipedia", v="Halloween Havoc 1995", href="https://en.wikipedia.org/wiki/Halloween_Havoc_(1995)"),
        dict(k="Wikipedia", v="Dungeon of Doom", href="https://en.wikipedia.org/wiki/Dungeon_of_Doom"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/jimmy-hart.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Jimmy Hart sing \"Keep On Dancing\"?",
            a="He was a lead singer in the Gentrys, the band that recorded it, but Larry Raspberry "
              "sang lead on that song. It reached No. 4 on the Billboard Hot 100 on October 30, "
              "1965.",
            q_ld="Did Jimmy Hart sing Keep On Dancing?",
            a_ld="Jimmy Hart was one of the Gentrys' usual lead singers, but guitarist Larry "
                 "Raspberry sang lead on \"Keep On Dancing,\" which reached No. 4 on the Billboard "
                 "Hot 100 on October 30, 1965."),
        dict(
            q="Is Jimmy Hart still alive?",
            a="Yes, as of November 16, 2026. He is signed to a WWE Legends deal, inducted the Hogan "
              "vs Andre Immortal Moment in April 2026, and attended the Jerry Lawler street "
              "renaming in Memphis on August 20, 2026.",
            q_ld="Is Jimmy Hart still alive?",
            a_ld="Yes. As of November 2026 Jimmy Hart is alive and signed to a WWE Legends deal. "
                 "In April 2026 he inducted Hulk Hogan vs Andre the Giant from WrestleMania III "
                 "into the WWE Hall of Fame."),
        dict(
            q="Which tag teams did Jimmy Hart manage to the WWF titles?",
            a="Three: the Hart Foundation on January 26, 1987, the Nasty Boys at WrestleMania VII "
              "on March 24, 1991, and Money Inc. on February 7, 1992 and again on October 13, "
              "1992.",
            q_ld="Which tag teams did Jimmy Hart manage to the WWF Tag Team Championship?",
            a_ld="Jimmy Hart managed the Hart Foundation (won January 26, 1987), the Nasty Boys "
                 "(won March 24, 1991 at WrestleMania VII) and Money Inc. (won February 7, 1992 and "
                 "October 13, 1992) to the WWF Tag Team Championship."),
        dict(
            q="Is Jimmy Hart related to Bret Hart?",
            a="No. He managed Bret and Jim Neidhart as the Hart Foundation, but he is no relation "
              "to the Hart family. The team name first belonged to his stable.",
            q_ld="Is Jimmy Hart related to Bret Hart?",
            a_ld="No. Jimmy Hart managed the Hart Foundation, Bret Hart and Jim Neidhart, but he is "
                 "not related to the Hart family."),
        dict(
            q="When did Jimmy Hart turn on Hulk Hogan?",
            a="At WCW Halloween Havoc on October 29, 1995. He hit the referee with "
              "the title belt to cause a disqualification, then hit Hogan and joined the Dungeon of "
              "Doom. The Giant left with the belt but was stripped a week later.",
            q_ld="When did Jimmy Hart turn on Hulk Hogan?",
            a_ld="Jimmy Hart turned on Hulk Hogan at WCW Halloween Havoc on October 29, 1995, "
                 "hitting the referee and then Hogan with the title belt and joining the Dungeon "
                 "of Doom."),
        dict(
            q="What entrance themes did Jimmy Hart write?",
            a="Wikipedia credits him with themes for the Hart Foundation, Hulk Hogan, Sting, the Big "
              "Boss Man, the Legion of Doom, the Nasty Boys and Ted DiBiase, plus the SummerSlam '88 "
              "and WrestleMania VI themes. WWE.com says he wrote many WCW themes.",
            q_ld="What wrestling entrance themes did Jimmy Hart write?",
            a_ld="Jimmy Hart is credited with entrance themes for the Hart Foundation, Hulk Hogan, "
                 "Sting, the Big Boss Man, the Legion of Doom, the Nasty Boys and Ted DiBiase, and "
                 "with the event themes for SummerSlam 1988 and WrestleMania VI."),
        dict(
            q="When was Jimmy Hart inducted into the WWE Hall of Fame?",
            a="April 2, 2005, at the Universal Amphitheatre in Los Angeles. Jerry Lawler inducted "
              "him. Hulk Hogan went in the same night.",
            q_ld="When was Jimmy Hart inducted into the WWE Hall of Fame?",
            a_ld="Jimmy Hart was inducted into the WWE Hall of Fame on April 2, 2005, in Los "
                 "Angeles, as part of the Class of 2005. Jerry Lawler inducted him."),
        dict(
            q="What was Jimmy Hart's role in the Lawler and Andy Kaufman feud?",
            a="He led the First Family, the heel stable chasing Lawler in Memphis, and Kaufman "
              "sided with it. Wikipedia says the Lawler, Kaufman and Hart feud ran more than a "
              "year from 1982.",
            q_ld="What was Jimmy Hart's role in the Jerry Lawler and Andy Kaufman feud?",
            a_ld="Jimmy Hart led the First Family, the Memphis stable feuding with Jerry Lawler. "
                 "Andy Kaufman sided with Hart's group, and the three-way feud ran for more than "
                 "a year from 1982."),
        dict(
            q="Did Jimmy Hart ever wrestle?",
            a="Rarely. He held the AWA Southern Heavyweight Championship for five days in 1981, won "
              "a $50,000 battle royal at Madison Square Garden on July 12, 1986, and lost a Loser "
              "Eats Dog Food match to Jimmy Valiant on August 2, 2003.",
            q_ld="Did Jimmy Hart ever wrestle?",
            a_ld="Occasionally. Jimmy Hart was AWA Southern Heavyweight Champion for five days in "
                 "1981, won a battle royal at Madison Square Garden on July 12, 1986, and wrestled "
                 "for Memphis Wrestling from 2003 to 2005."),
        dict(
            q="Who did Jimmy Hart manage to the Intercontinental title?",
            a="The Honky Tonk Man, who won it from Ricky Steamboat in June 1987 and held it 454 "
              "days, and the Mountie, who beat Bret Hart on January 17, 1992. Greg Valentine "
              "already held it when Hart took him on.",
            q_ld="Who did Jimmy Hart manage to the Intercontinental Championship?",
            a_ld="Jimmy Hart managed The Honky Tonk Man to the Intercontinental Championship in "
                 "June 1987, a 454-day reign, and the Mountie, who won it from Bret Hart on "
                 "January 17, 1992."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="James Ray Hart"),
        dict(label="Born", value="January 1, 1944", sub="Jackson, Mississippi"),
        dict(label="Billed from", value="Memphis, Tennessee"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm &middot; as billed"),
        dict(label="Weight", value="166 lb", sub="75 kg &middot; as billed"),
        dict(label="Band", value="The Gentrys", sub="&ldquo;Keep On Dancing,&rdquo; No. 4, 1965"),
        dict(label="WWF debut", value="1985", sub="just before WrestleMania I"),
        dict(label="WCW", value="1994&ndash;2001", sub="Hogan's manager, then the Dungeon of Doom"),
        dict(label="Hall of Fame", value="WWE, 2005", sub="inducted by Jerry Lawler"),
        dict(label="Status", value="WWE Legends deal", sub="as of November 2026"),
        dict(label="Also known as", value="The Mouth of the South &middot; The Colonel &middot; The Memphis Chicken"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1944-01-01",
    bornplace="Jackson, Mississippi, United States",
    nationality="United States",
    height_cm=178,
    weight_kg=75,
    ld=dict(
        alternateName=["The Mouth of the South", "James Ray Hart", "The Colonel",
                       "The Memphis Chicken"],
        award=["WWE Hall of Fame (Class of 2005)",
               "Wrestling Observer Newsletter Hall of Fame (2018)",
               "Memphis Wrestling Hall of Fame (2017)",
               "Pro Wrestling Illustrated Manager of the Year (1987, 1994)",
               "Wrestling Observer Manager of the Year (1983)",
               "Cauliflower Alley Club Manager's Award (2015)"],
        knowsAbout=["Professional wrestling", "Wrestling management", "Songwriting",
                    "WWE", "World Championship Wrestling", "Memphis wrestling"],
        description="Jimmy Hart (born 1944) is an American professional wrestling manager and "
                    "musician known as \"The Mouth of the South.\" A singer with the Gentrys, whose "
                    "\"Keep On Dancing\" reached No. 4 in 1965, he managed the Hart Foundation, "
                    "The Honky Tonk Man, the Nasty Boys and Money Inc. in the WWF and Hulk Hogan in "
                    "WCW, and wrote many entrance themes. He was inducted into the WWE Hall of Fame "
                    "in 2005.",
        sameAs=["https://en.wikipedia.org/wiki/Jimmy_Hart",
                "https://www.wwe.com/superstars/jimmyhart"],
    ),
)
