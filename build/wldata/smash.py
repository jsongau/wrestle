# -*- coding: utf-8 -*-
"""Smash (Barry Darsow) - dossier data.

Compiled November 16, 2026, FROM data/smash.md (every claim is sourced there).
New page: no old Wrestle Lore page existed to harvest. Darsow is alive; the
"now" fields describe his 2026 WWE Hall of Fame induction and retirement.

Sections and deliberate omissions:
  * No Signature section: no star rating for a Smash match was confirmed.
  * No walk-out band: Demolition's and Repo Man's themes were not verified in
    an opened source.
  * No social links and no finisher line: none verified.
  * The brief asked about a "2008 WWE lawsuit and settlement." No source was
    found. One neutral line covers the 2016 head-injury class action instead.
  * Blacktop Bully: stated once, neutrally (both men bled against WCW policy
    at Uncensored 1995 and both were released). No added detail.
  * Birthplace conflicts inside Wikipedia (Buffalo vs Minneapolis), so the page
    says Minnesota.
  * This Tuesday in Texas: the opponent billed as El Matador was Tito Santana's
    ring name at the time (wrestlingrecaps). Wikipedia calls him Tito Santana.
  * The 478-day record: WWE.com says The New Day passed it; they held a
    different title lineage, so the page states both facts.
"""

ROWS = [
    # ---- Mid-South and Florida
    dict(result="W", date="1984-05-02", promo="MS", landmark=True,
         event="Mid-South Wrestling", opponent="Terry Taylor",
         stip="Tournament final; first champion, as Krusher Darsow", title="Mid-South Television Championship"),
    dict(result="L", date="1984-06-16", promo="MS",
         event="Mid-South Wrestling", opponent="Terry Taylor",
         stip="Title change", title="Mid-South Television Championship"),
    dict(result="W", date="1984-10-11", promo="FLA", type="tag",
         event="Championship Wrestling from Florida", opponent="Hector Guerrero & Cocoa Samoa",
         stip="With Jim Neidhart", title="NWA United States Tag Team Championship (Florida)"),
    dict(result="L", date="1984-12", promo="FLA", type="tag",
         event="Championship Wrestling from Florida", opponent="Mark & Jay Youngblood",
         stip="With Jim Neidhart", title="NWA United States Tag Team Championship (Florida)"),
    # ---- Jim Crockett Promotions, Krusher Khruschev
    dict(result="L", date="1985-07-09", promo="JCP", type="tag",
         event="Jim Crockett Promotions", opponent="The Rock 'n' Roll Express",
         stip="With Ivan Koloff, defending under the Freebird Rule", title="NWA World Tag Team Championship (Mid-Atlantic)"),
    dict(result="W", date="1985-11-28", promo="JCP", landmark=True,
         event="Starrcade 1985", opponent="Sam Houston",
         stip="For the vacant title", title="NWA Mid-Atlantic Heavyweight Championship"),
    dict(result="L", date="1986-01-11", promo="JCP",
         event="TBS taping", opponent="Sam Houston",
         stip="Knee injury; out about six months", title="NWA Mid-Atlantic Heavyweight Championship"),
    dict(result="W", date="1986-09-26", promo="JCP", type="tag", landmark=True,
         event="Jim Crockett Promotions", opponent="Kansas Jayhawks",
         stip="With Ivan Koloff; tournament final, the first champions", title="NWA United States Tag Team Championship"),
    dict(result="L", date="1986-12-09", promo="JCP", type="tag",
         event="Jim Crockett Promotions", opponent="Ron Garvin & Barry Windham",
         stip="With Ivan Koloff", title="NWA United States Tag Team Championship"),
    # ---- WWF, Demolition
    dict(result="W", date="1988-03-27", promo="WWF", type="tag", landmark=True,
         event="WrestleMania IV, Atlantic City", opponent="Strike Force",
         stip="With Ax; beat Tito Santana &amp; Rick Martel; the 478-day reign begins",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1989-04-02", promo="WWF", type="tag",
         event="WrestleMania V, Atlantic City", opponent="Powers of Pain & Mr. Fuji",
         stip="Handicap match, with Ax; title retained", title="WWF Tag Team Championship"),
    dict(result="L", date="1989-07-18", promo="WWF", type="tag", landmark=True,
         event="Saturday Night's Main Event XXII, Worcester (aired July 29)", opponent="The Brain Busters",
         stip="With Ax; two out of three falls; 478-day reign ends", title="WWF Tag Team Championship"),
    dict(result="W", date="1989-10-02", promo="WWF", type="tag", landmark=True,
         event="Superstars taping, Wheeling (aired November 4)", opponent="The Brain Busters",
         stip="With Ax; second reign", title="WWF Tag Team Championship"),
    dict(result="L", date="1989-12-13", promo="WWF", type="tag",
         event="Superstars taping, Huntsville (aired December 30)", opponent="Colossal Connection",
         stip="With Ax; lost to Andr&eacute; the Giant &amp; Haku after 72 days", title="WWF Tag Team Championship"),
    dict(result="W", date="1990-04-01", promo="WWF", type="tag", landmark=True,
         event="WrestleMania VI, Toronto", opponent="Colossal Connection",
         stip="With Ax; third reign, later shared with Crush", title="WWF Tag Team Championship"),
    dict(result="L", date="1990-08-27", promo="WWF", type="tag",
         event="SummerSlam 1990, Philadelphia", opponent="The Hart Foundation",
         stip="With Crush under the Freebird Rule; 2 falls to 1", title="WWF Tag Team Championship"),
    dict(result="L", date="1991-08-24", promo="WWF",
         event="WWF", opponent="British Bulldog",
         stip="His last WWF match as Smash", title=""),
    # ---- Repo Man
    dict(result="W", date="1991-12-03", promo="WWF", type="tag",
         event="This Tuesday in Texas, San Antonio", opponent="Virgil & El Matador",
         stip="As Repo Man, with Ted DiBiase; El Matador was Tito Santana", title=""),
    dict(result="L", date="1992-08-29", promo="WWF",
         event="SummerSlam 1992, Wembley Stadium", opponent="Crush",
         stip="As Repo Man, against his former Demolition partner", title=""),
    # ---- WCW
    dict(result="W", date="1995-03-19", promo="WCW", landmark=True,
         event="Uncensored 1995", opponent="Dustin Rhodes",
         stip="King of the Road match on a moving truck, as the Blacktop Bully", title=""),
    dict(result="L", date="1998-03-09", promo="WCW",
         event="WCW Monday Nitro", opponent="Goldberg",
         stip="Singles", title=""),
    dict(result="L", date="1998-04-16", promo="WCW",
         event="WCW Thunder", opponent="Goldberg",
         stip="Singles", title=""),
    dict(result="L", date="1999-08-28", promo="WCW", type="tag",
         event="WCW", opponent="Harlem Heat",
         stip="With Bobby Eaton", title=""),
    dict(result="L", date="1999-12-18", promo="WCW",
         event="WCW Worldwide", opponent="William Regal",
         stip="Billed as Steven Regal; his last WCW match", title=""),
    # ---- Independents
    dict(result="W", date="2009-10-28", promo="IND", type="tag",
         event="KSWA", opponent="Shawn Blanchard & Lou Martin",
         stip="With Ax", title="KSWA Tag Team Championship"),
    dict(result="L", date="2012-09-16", promo="IND", type="tag",
         event="Chikara", opponent="Powers of Pain",
         stip="Gauntlet, with Ax; eliminated the Devastation Corporation first", title=""),
]

DATA = dict(
    slug="smash",
    name="Smash",
    realname="Barry Allen Darsow",
    epithet="Demolition",
    hook="Krusher, Demolition &amp; Repo Man",
    art="smash",

    meta_desc=("Smash (Barry Darsow): Krusher Khruschev with the Koloffs, then half of Demolition "
               "with Ax. Three WWF Tag Team reigns, the record 478 days from WrestleMania IV, Repo "
               "Man, and the WWE Hall of Fame in 2026. Full sourced record."),
    og_desc=("Barry Darsow was a Russian heel with the Koloffs, Smash of Demolition for 478 days of "
             "tag gold, and the Repo Man. His career, sourced."),
    tw_desc="Smash of Demolition: Krusher Khruschev, three-time WWF Tag Team Champion, Repo Man, WWE Hall of Fame 2026.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1983",
    height_imp="6&#8242;2&#8243;",
    weight_lb="290",
    vitals_tagline="Minnesota",
    support_note="Read",
    sp_items=[
        dict(ic="WWE", title="WWE Hall of Fame", sub="Demolition, Class of 2026", tag="Read",
             href="https://www.wwe.com/article/demolition-to-be-inducted-into-the-wwe-hall-of-fame-class-of-2026"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Smash_(wrestler)"),
        dict(ic="TT", title="Tag title lineage", sub="World Tag Team Champions list", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/List_of_World_Tag_Team_Champions_(WWE,_1971%E2%80%932010)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="3&times; WWF Tag Team Champion &middot; 478-Day Reign &middot; WWE Hall of Fame 2026",
    hero_tag="Minnesota &middot; <em>Mid-South &middot; Crockett &middot; WWF &middot; WCW "
             "&middot; 1983&ndash;2017</em>",
    now_label="NOW",
    now_bold="WWE Hall of Fame, April 17, 2026",
    now_tail=(" &middot; inducted with Ax as Demolition in Las Vegas; autobiography published "
              "October 2025; retired from the ring since 2017"),
    hstats=[
        dict(value="3",    x=True,  label="WWF Tag Team Reigns"),
        dict(value="478",  x=False, label="Days, First Reign"),
        dict(value="1986", x=False, label="First NWA US Tag Champions"),
        dict(value="2026", x=False, label="WWE Hall of Fame"),
    ],
    ghost_link="From the Koloffs' corner to the longest tag reign in WWF history",
    vlabel="Est. 1983 &middot; Minnesota",
    mono="SM",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Barry Darsow</b> went to Robbinsdale High in Minnesota with Curt Hennig and Rick Rude, "
        "and worked the door at bars with the Road Warriors. Eddie Sharkey trained him. In 1983 he "
        "worked Georgia, then Mid-South as a Soviet-sympathizing heel beside Nikolai Volkoff. On "
        "May 2, 1984, he beat Terry Taylor to become the first Mid-South Television Champion. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1986</span>'
        '<span class="pull-cap">First NWA United States Tag Team Champions, with Ivan Koloff</span></span>'
        "In December 1984 he joined Jim Crockett Promotions as Krusher Khruschev, the third man "
        "with Ivan and Nikita Koloff.",

        "With the Koloffs he shared the NWA World Six-Man and World Tag titles under the Freebird "
        "Rule. At Starrcade on November 28, 1985, he won the vacant Mid-Atlantic Heavyweight title "
        "from Sam Houston. A knee injury in January 1986 cost him the belt and six months. On "
        "September 26, 1986, he and Ivan became the first NWA United States Tag Team Champions. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">478</span>'
        '<span class="pull-cap">Days Demolition held the WWF Tag Team Championship, from WrestleMania IV</span></span>'
        "In the WWF he replaced Randy Colley as Smash beside Ax. On March 27, 1988, at "
        "WrestleMania IV, Demolition beat Strike Force for the WWF Tag Team Championship.",

        "They held it 478 days, until the Brain Busters won it on July 18, 1989. Demolition won it "
        "back on October 2 and lost it to the Colossal Connection on December 13. They beat "
        "Andr&eacute; the Giant and Haku at WrestleMania VI on April 1, 1990. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">WWF Tag Team reigns: 478, 72 and 148 days</span></span>'
        "Crush joined that June. Smash and Crush lost the belts to the Hart Foundation at "
        "SummerSlam on August 27, 1990. In November 1991 he came back as Repo Man, a gimmick he "
        "built from an old job repossessing cars, and lost to Crush at SummerSlam 1992.",

        "In WCW he became the Blacktop Bully. At Uncensored on March 19, 1995, he beat Dustin "
        "Rhodes on a moving truck; both men bled against WCW policy and both were released. He "
        "returned to WCW from 1997 to 1999, including a run as Mr. Hole-In-One. He reunited with "
        "Ax in 2007 and retired in 2017. He was named in the 2016 head-injury class action against "
        "WWE, which was dismissed in 2018. Demolition signed WWE Legends deals in February 2025 and "
        "entered the WWE Hall of Fame on April 17, 2026, inducted by Haku, The Warlord and Arn "
        "Anderson.",

        "Some details need care. Wikipedia gives two birthplaces, Buffalo and Minneapolis. WWE.com "
        "says The New Day passed the 478-day reign, but they held a later title; in the original "
        "World Tag Team lineage Demolition's reign is still the longest. The This Tuesday in Texas "
        "opponent was billed as El Matador, Tito Santana's name at the time.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["MS", "FLA", "JCP", "WWF", "WCW", "IND"],
        promo_labels={"MS": "Mid-South", "FLA": "Florida", "JCP": "Crockett", "WWF": "WWF",
                      "WCW": "WCW", "IND": "Independents"},
        stats=[
            ("3&times;", "WWF Tag Team"),
            ("478",      "Days, first reign"),
            ("1&times;", "NWA US Tag"),
            ("1&times;", "Mid-Atlantic Heavyweight"),
            ("1&times;", "Mid-South TV"),
            ("1999",     "Last WCW match"),
        ],
        lead=("Twenty-six documented bouts and title changes from 1984 to 2012, a highlight set and "
              "not a career count. No career win&ndash;loss total is published. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",    "WWF Tag reigns"),
            ("478",  "Days, record reign"),
            ("2",    "NWA Six-Man reigns"),
            ("2026", "WWE Hall of Fame"),
        ],
        lead="Most of his gold came in teams.",
        rows=[
            dict(ic="WWF", name="WWF Tag Team Championship", count="3",
                 sub="With Ax &middot; March 27, 1988, WrestleMania IV, 478 days &middot; October 2, 1989, "
                     "72 days &middot; April 1, 1990, WrestleMania VI, 148 days, shared with Crush"),
            dict(ic="US", name="NWA United States Tag Team Championship", count="1",
                 sub="With Ivan Koloff, the first champions, September 26 to December 9, 1986"),
            dict(ic="6M", name="NWA World Six-Man Tag Team Championship", count="2",
                 sub="With Ivan and Nikita Koloff"),
            dict(ic="NW", name="NWA World Tag Team Championship (Mid-Atlantic)", count="1",
                 sub="With the Koloffs under the Freebird Rule &middot; lost July 9, 1985"),
            dict(ic="MA", name="NWA Mid-Atlantic Heavyweight Championship", count="1",
                 sub="Starrcade, November 28, 1985, to January 11, 1986"),
            dict(ic="TV", name="Mid-South Television Championship", count="1",
                 sub="The first champion, May 2 to June 16, 1984"),
            dict(ic="FL", name="NWA United States Tag Team Championship (Florida)", count="1",
                 sub="With Jim Neidhart, October 11 to December 1984"),
            dict(ic="+", name="Other titles", count="6",
                 sub="IAW Tag with Paul Roma 1993 &middot; KSWA, GLCW and USXW Tag with Ax &middot; NWA "
                     "Hawaii Tag &middot; New Zealand British Commonwealth Heavyweight"),
            dict(ic="HOF", name="Halls of Fame", count="2",
                 sub="WWE 2026 with Ax &middot; New England Pro Wrestling 2020"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Smash is half of <a class="opp-link" href="/tag-teams/demolition/">Demolition</a>. '
              'His partner has his own dossier: <a class="opp-link" href="/wrestlers/ax/">Ax</a>. '
              'Before that he rode with <a class="opp-link" href="/wrestlers/nikita-koloff/">Nikita Koloff</a>. '
              'Demolition beat Strike Force, <a class="opp-link" href="/wrestlers/tito-santana/">Tito Santana</a> '
              'and Rick Martel, at WrestleMania IV, lost the belts to '
              '<a class="opp-link" href="/tag-teams/the-hart-foundation/">the Hart Foundation</a> and feuded with '
              '<a class="opp-link" href="/tag-teams/legion-of-doom/">the Legion of Doom</a>.'),
        cards=[
            dict(era="WWF &middot; 1987&ndash;1991",
                 name="Demolition",
                 members="Ax, Smash; Crush from June 1990",
                 desc="Three WWF Tag Team reigns, the first lasting 478 days. Smash and Crush lost the "
                      "last one at SummerSlam 1990; the team split in spring 1991."),
            dict(era="Crockett &middot; 1984&ndash;1986",
                 name="The Russians",
                 members="Krusher Khruschev, Ivan Koloff, Nikita Koloff",
                 desc="Six-Man and World Tag titles under the Freebird Rule; the first US Tag champions "
                      "with Ivan in 1986."),
            dict(era="Florida &middot; 1984",
                 name="With Jim Neidhart",
                 members="Barry Darsow, Jim Neidhart",
                 desc="Florida's US Tag title from October to December 1984."),
            dict(era="WWF &middot; 1991&ndash;1992",
                 name="With Ted DiBiase",
                 members="Repo Man, Ted DiBiase",
                 desc="Repo Man worked for the Million Dollar Man and won with him at This Tuesday in Texas."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="A Minnesota strongman with more faces than most.",
        cards=[
            dict(mono="KK", era="1984&ndash;1986", name="Krusher Khruschev",
                 desc="The Koloffs' third man in Jim Crockett Promotions."),
            dict(mono="SM", era="1987&ndash;2017", name="Smash",
                 desc="Demolition's paint and leather, beside Ax."),
            dict(mono="RM", era="1991&ndash;1993", name="Repo Man",
                 desc="His own idea, from repossessing cars. TV debut November 9, 1991."),
            dict(mono="BB", era="WCW &middot; 1994&ndash;1995, 1999", name="The Blacktop Bully",
                 desc="A trucker heel managed by Col. Rob Parker."),
            dict(mono="H1", era="WCW &middot; 1998&ndash;1999", name="Mr. Hole-In-One",
                 desc="A golfer who offered putting challenges, then attacked."),
            dict(mono="TM", era="Early 1980s", name="Tsar Mongo",
                 desc="His first name, in Hawaii."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Forty years of reinventions, with one constant partner.",
        rows=[
            dict(year="1978", title="Robbinsdale",
                 desc="Graduates with Curt Hennig and Rick Rude in his class."),
            dict(year="1983", title="Debut",
                 desc="Hawaii and New Zealand, then Georgia and Mid-South."),
            dict(year="1984", title="Mid-South TV",
                 desc="First TV champion May 2; Florida US Tag with Jim Neidhart in October; joins Crockett in December."),
            dict(year="1985", title="Starrcade",
                 desc="Mid-Atlantic Heavyweight title November 28."),
            dict(year="1986", title="US Tag champions",
                 desc="Knee injury in January; first US Tag champions with Ivan Koloff September 26."),
            dict(year="1987", title="Smash",
                 desc="Joins Ax in Demolition."),
            dict(year="1988", title="WrestleMania IV",
                 desc="Tag titles March 27 over Strike Force."),
            dict(year="1989", title="Second reign",
                 desc="Loses July 18; regains October 2; loses December 13."),
            dict(year="1990", title="Third reign",
                 desc="WrestleMania VI April 1; Crush joins; SummerSlam loss August 27."),
            dict(year="1991", title="Repo Man",
                 desc="Last match as Smash August 24; Repo Man on TV November 9."),
            dict(year="1995", title="Blacktop Bully",
                 desc="Uncensored, March 19; released by WCW."),
            dict(year="1998", title="Mr. Hole-In-One",
                 desc="Golf gimmick from October 17."),
            dict(year="2007", title="Reunion",
                 desc="Back with Ax in Windsor, Ontario."),
            dict(year="2017", title="Retires",
                 desc="Steps away after Ax retires."),
            dict(year="2025", title="Book and Legends deal",
                 desc="WWE Legends deal in February; autobiography October 10."),
            dict(year="2026", title="Hall of Fame",
                 desc="Inducted April 17 in Las Vegas with Ax."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Opponents, and a few former partners.",
        cards=[
            dict(name="Tito Santana",
                 desc="Strike Force lost the belts to Demolition at WrestleMania IV. Santana, as El "
                      "Matador, lost to Repo Man and Ted DiBiase in 1991."),
            dict(name="Arn Anderson",
                 desc="The Brain Busters ended the 478-day reign. Anderson helped induct Demolition in 2026."),
            dict(name="Andre the Giant",
                 desc="With Haku, the Colossal Connection took the belts in 1989 and lost them at WrestleMania VI."),
            dict(name="Bret Hart",
                 desc="The Hart Foundation beat Smash and Crush at SummerSlam 1990."),
            dict(name="British Bulldog",
                 desc="Beat Smash in his last match under that name and won every match of their 1992 Repo Man feud."),
            dict(name="Randy Savage",
                 desc="Beat Repo Man in their January 1993 feud and eliminated him from the Royal Rumble."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Book, Games &amp; the Hall",
        lead="A memoir, a few video games and the call from The Undertaker.",
        rows=[
            dict(when="1991", title="WWF WrestleFest", kind="Game",
                 desc="His video game debut."),
            dict(when="2015", title="Cauliflower Alley Club Tag Team Award", kind="Award",
                 desc="With Ax."),
            dict(when="2025", title="WWE Legends deal", kind="Contract",
                 desc="Reported February 13, 2025."),
            dict(when="2025", title="Sickles, Studs &amp; Stolen Cars", kind="Book",
                 desc="His autobiography, released October 10, 2025."),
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
            ("478",  "Days, first WWF reign"),
            ("3",    "WWF Tag reigns"),
            ("1984", "First Mid-South TV champion"),
        ],
        rows=[
            dict(name="The longest reign in the World Tag Team title's lineage",
                 sub="478 days with Ax, March 27, 1988 to July 18, 1989."),
            dict(name="Three WWF Tag Team reigns",
                 sub="All with Ax; he and Crush defended the third."),
            dict(name="The first NWA United States Tag Team Champions",
                 sub="With Ivan Koloff, September 26, 1986."),
            dict(name="The first Mid-South Television Champion",
                 sub="May 2, 1984, over Terry Taylor."),
            dict(name="A Starrcade title win",
                 sub="NWA Mid-Atlantic Heavyweight, November 28, 1985."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Smash (wrestler)", href="https://en.wikipedia.org/wiki/Smash_(wrestler)"),
        dict(k="Wikipedia", v="World Tag Team Champions list",
             href="https://en.wikipedia.org/wiki/List_of_World_Tag_Team_Champions_(WWE,_1971%E2%80%932010)"),
        dict(k="WWE.com", v="Demolition to be inducted, Class of 2026",
             href="https://www.wwe.com/article/demolition-to-be-inducted-into-the-wwe-hall-of-fame-class-of-2026"),
        dict(k="WWE.com", v="2026 Hall of Fame ceremony recap", href="https://www.wwe.com/wwe-hall-of-fame-2026-04-17/recap"),
        dict(k="Wrestling Inc", v="Hall of Fame announcement, March 2, 2026",
             href="https://www.wrestlinginc.com/2113594/wwe-hall-fame-2026-demolition-ax-smash-induction"),
        dict(k="Fightful", v="Demolition sign Legends deals",
             href="https://www.fightful.com/wrestling/report-demolition-signed-wwe-legends-deals"),
        dict(k="Wrestling Recaps", v="This Tuesday in Texas, December 3, 1991",
             href="https://wrestlingrecaps.com/2010/08/05/wwf-this-tuesday-in-texas-1231991/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/smash.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who is Smash from Demolition?",
            a="Barry Darsow, born October 6, 1959, in Minnesota. He was Krusher Khruschev with the "
              "Koloffs before joining Ax in Demolition.",
            q_ld="What is Smash from Demolition's real name?",
            a_ld="Smash of Demolition is Barry Darsow (Barry Allen Darsow), born October 6, 1959, in "
                 "Minnesota."),
        dict(
            q="Was Smash also the Repo Man?",
            a="Yes. Darsow debuted Repo Man on WWF television on November 9, 1991. He based it on a "
              "past job repossessing cars.",
            q_ld="Was Barry Darsow the Repo Man?",
            a_ld="Yes. Barry Darsow wrestled as Repo Man in the WWF from 1991 to 1993."),
        dict(
            q="Was Smash Krusher Khruschev?",
            a="Yes. From December 1984 he was Krusher Khruschev in Jim Crockett Promotions, the third "
              "man with Ivan and Nikita Koloff.",
            q_ld="Who played Krusher Khruschev?",
            a_ld="Barry Darsow wrestled as Krusher Khruschev with Ivan and Nikita Koloff in Jim "
                 "Crockett Promotions from 1984 to 1986."),
        dict(
            q="How long was Demolition's first tag title reign?",
            a="478 days, from WrestleMania IV on March 27, 1988, to July 18, 1989.",
            q_ld="How many days did Demolition hold the WWF Tag Team Championship?",
            a_ld="Demolition's first WWF Tag Team Championship reign lasted 478 days, from March 27, "
                 "1988 to July 18, 1989."),
        dict(
            q="Who did Demolition beat at WrestleMania IV?",
            a="Strike Force, Tito Santana and Rick Martel, on March 27, 1988.",
            q_ld="Who did Demolition defeat at WrestleMania IV?",
            a_ld="Demolition beat Strike Force (Tito Santana and Rick Martel) for the WWF Tag Team "
                 "Championship at WrestleMania IV on March 27, 1988."),
        dict(
            q="Who lost the tag titles at SummerSlam 1990?",
            a="Smash and Crush, defending for Demolition under the Freebird Rule. The Hart Foundation "
              "won two falls to one on August 27, 1990.",
            q_ld="Who did the Hart Foundation beat at SummerSlam 1990?",
            a_ld="The Hart Foundation beat Demolition (Smash and Crush) for the WWF Tag Team "
                 "Championship at SummerSlam on August 27, 1990."),
        dict(
            q="Why did WCW fire the Blacktop Bully?",
            a="At Uncensored on March 19, 1995, Darsow and Dustin Rhodes both bled during their King "
              "of the Road match, which broke WCW's no-blood policy. Both were released.",
            q_ld="What happened in the King of the Road match at Uncensored 1995?",
            a_ld="Barry Darsow, as the Blacktop Bully, beat Dustin Rhodes on a moving truck at WCW "
                 "Uncensored on March 19, 1995. Both men bled against WCW policy and were released."),
        dict(
            q="Is Smash in the WWE Hall of Fame?",
            a="Yes. He and Ax were inducted as Demolition on April 17, 2026, in Las Vegas.",
            q_ld="Is Barry Darsow in the WWE Hall of Fame?",
            a_ld="Yes. Barry Darsow was inducted into the WWE Hall of Fame Class of 2026 as Smash of "
                 "Demolition."),
        dict(
            q="Did Barry Darsow write a book?",
            a="Yes. His autobiography, Sickles, Studs &amp; Stolen Cars: The Many Faces of Barry "
              "Darsow, came out on October 10, 2025.",
            q_ld="What is Barry Darsow's autobiography called?",
            a_ld="Barry Darsow's autobiography is Sickles, Studs & Stolen Cars: The Many Faces of "
                 "Barry Darsow, released October 10, 2025."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Barry Allen Darsow"),
        dict(label="Born", value="October 6, 1959", sub="Minnesota"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="as billed"),
        dict(label="Weight", value="290 lb", sub="as billed"),
        dict(label="Debut", value="1983", sub="as Tsar Mongo, in Hawaii"),
        dict(label="Trained by", value="Eddie Sharkey"),
        dict(label="Team", value="Demolition", sub="with Ax; Crush in 1990"),
        dict(label="Also known as", value="Krusher Khruschev &middot; Repo Man &middot; Blacktop Bully"),
        dict(label="Retired", value="2017", sub="after Ax"),
        dict(label="Hall of Fame", value="WWE, 2026", sub="with Ax"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1959-10-06",
    bornplace="Minnesota, United States",
    nationality="United States",
    height_cm=188,
    weight_kg=132,
    ld=dict(
        alternateName=["Barry Darsow", "Barry Allen Darsow", "Repo Man", "Krusher Khruschev",
                       "Demolition Smash"],
        award=["WWF Tag Team Championship (3 reigns, with Ax)",
               "NWA United States Tag Team Championship (1 reign, with Ivan Koloff)",
               "NWA World Six-Man Tag Team Championship (2 reigns)",
               "NWA Mid-Atlantic Heavyweight Championship (1 reign)",
               "Mid-South Television Championship (1 reign)",
               "WWE Hall of Fame (2026, Demolition)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "World Wrestling Federation",
                    "Jim Crockett Promotions", "World Championship Wrestling"],
        description="Barry Darsow (born 1959) is an American retired professional wrestler, "
                    "Krusher Khruschev with the Koloffs, Smash of Demolition and the Repo Man. With "
                    "Ax he held the WWF Tag Team Championship three times, including a 478-day "
                    "reign from WrestleMania IV. He entered the WWE Hall of Fame in 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Smash_(wrestler)"],
    ),
)
