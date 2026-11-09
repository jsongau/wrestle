# -*- coding: utf-8 -*-
"""Tommy Dreamer (Thomas Laughlin) - dossier data.

Built FROM data/tommy-dreamer.md (compiled November 9, 2026). Every fact traces to a source
listed there: Wikipedia's Tommy Dreamer biography and the ECW tag, WWE Hardcore, CyberSlam
2000, Wrestlepalooza 1997, Last Show at the Madhouse, WrestleMania 23, TLC 2015 and Victory
Road 2023 pages; WWE.com; POST Wrestling; WhatCulture; eWrestlingNews; Wrestling Inc;
Sacnilk; and the shared cluster files data/ecw.md, data/bully-ray.md, data/christian.md
and data/cm-punk.md. Shared facts (Madhouse 1999, One Night Stand 2005, BFG 2014, Final
Battle 2017, Sacrifice 2023, Extreme Rules and Night of Champions 2009) match those files.

New page: there was no earlier /wrestlers/tommy-dreamer/ to harvest.

Status, verified for November 9, 2026: left TNA on June 17, 2026 (announced on Busted
Open, mutual by his account; a later report disputes that, flagged in the .md). Performer
allegations followed on June 20-21, 2026; they are stated once, as allegations, with
POST Wrestling as the source and his non-comment noted. On Busted Open After Dark as of
September 1, 2026. No retirement announced; no 2026 match verified.

Corrections to the brief: the ECW World title win was April 22, 2000, not 2001. The 14
Hardcore reigns are real but not the record (Raven has more), so "record" is never used.
The 2009 title is shown as WWE's ECW brand championship, a distinct era, with WWE's
single-lineage view stated.

Deliberate omissions:
  * No career win-loss total. Cagematch is JS-gated and no verified total exists.
  * No star ratings on signature cards. No Observer rating was verified.
  * No walk-out theme band. No entrance theme or Spotify id was verified.
  * No Right Now (pulse) section. No verified posts were collected.
  * Hardcore reigns 2-13 have no rows: the title list does not name who he beat.
  * The 2000 tag reign with Masato Tanaka has no row: opponents not named in the list.
  * Slammiversary 2018 (Eddie Edwards) and Heat Wave 2000 (Justin Credible) have no rows:
    exact dates were not verified this session. Both are in the prose.
"""

ROWS = [
    # Independents
    dict(result="W", date="1992-11-05", promo="IND",
         event="CWA, Wallingford, Connecticut", opponent="Tony Atlas",
         stip="Tournament final", title="CWA Heavyweight Championship"),
    # ECW
    dict(result="W", date="1993-11-13", promo="ECW", type="tag",
         event="November to Remember, Philadelphia", opponent="Johnny Hotbody & Tony Stetson",
         stip="Tag, with Johnny Gunn. Won in nine seconds", title="ECW World Tag Team Championship"),
    dict(result="W", date="1997-06-06", promo="ECW", landmark=True,
         event="Wrestlepalooza, ECW Arena", opponent="Raven",
         stip="Loser Leaves Town. First pinfall over Raven, 16:06", title=""),
    dict(result="W", date="1998-08-02", promo="ECW", landmark=True, type="tag",
         event="Heat Wave, Hara Arena, Dayton", opponent="The Dudleys",
         stip="Street fight, with The Sandman and Spike Dudley. First Heat Wave on PPV", title=""),
    dict(result="W", date="1999-08-26", promo="ECW", landmark=True, type="tag",
         event="The Last Show at the Madhouse, Queens", opponent="The Dudley Boyz",
         stip="Impromptu tag, with Raven. Both pinned both Dudleys", title="ECW World Tag Team Championship"),
    dict(result="W", date="2000-04-22", promo="ECW", landmark=True,
         event="CyberSlam, ECW Arena", opponent="Taz",
         stip="Singles, sunset flip", title="ECW World Heavyweight Championship"),
    dict(result="L", date="2000-04-22", promo="ECW", landmark=True,
         event="CyberSlam, ECW Arena", opponent="Justin Credible",
         stip="Impromptu title match minutes later. Francine low blow", title="ECW World Heavyweight Championship"),
    dict(result="W", date="2001-01-07", promo="ECW",
         event="Guilty as Charged, Hammerstein Ballroom", opponent="C.W. Anderson",
         stip="I Quit match, on ECW's last PPV", title=""),
    # WWF / WWE
    dict(result="W", date="2002-04-15", promo="WWE",
         event="Raw, College Station, Texas", opponent="Opponent not named in the title list",
         stip="First of 14 Hardcore reigns, all in 2002", title="WWE Hardcore Championship"),
    dict(result="W", date="2002-06-24", promo="WWE",
         event="Raw", opponent="Raven",
         stip="Loser Leaves Raw", title=""),
    dict(result="W", date="2002-08-19", promo="WWE", type="tag",
         event="Raw, Norfolk, Virginia", opponent="Hardcore battle royal field",
         stip="Battle royal. Fourteenth reign", title="WWE Hardcore Championship"),
    dict(result="L", date="2002-08-26", promo="WWE", landmark=True,
         event="Raw, Madison Square Garden", opponent="Rob Van Dam",
         stip="Unification with the Intercontinental title. The last Hardcore Champion",
         title="WWE Hardcore Championship"),
    dict(result="L", date="2005-06-12", promo="WWE", landmark=True, type="tag",
         event="ECW One Night Stand, Hammerstein Ballroom", opponent="The Dudley Boyz",
         stip="Main event, with The Sandman. Dreamer organized the show", title=""),
    dict(result="L", date="2006-06-11", promo="WWE", type="tag",
         event="ECW One Night Stand, Hammerstein Ballroom", opponent="Edge, Mick Foley & Lita",
         stip="Six-person, with Terry Funk and Beulah McGillicutty", title=""),
    dict(result="W", date="2007-03-20", promo="WWE", type="tag",
         event="ECW on Sci Fi", opponent="Elijah Burke & Marcus Cor Von",
         stip="Tag, with CM Punk", title=""),
    dict(result="W", date="2007-04-01", promo="WWE", landmark=True, type="tag",
         event="WrestleMania 23, Ford Field, Detroit", opponent="The New Breed",
         stip="Eight-man, as the ECW Originals. His only WrestleMania match", title=""),
    dict(result="W", date="2007-06-03", promo="WWE", type="tag",
         event="One Night Stand", opponent="Elijah Burke, Marcus Cor Von & Matt Striker",
         stip="Tables match, with The Sandman and CM Punk", title=""),
    dict(result="W", date="2009-06-07", promo="WWE", landmark=True, type="tag",
         event="Extreme Rules", opponent="Christian & Jack Swagger",
         stip="Hardcore triple threat. Pinned Swagger", title="ECW Championship (WWE brand)"),
    dict(result="L", date="2009-07-26", promo="WWE", landmark=True,
         event="Night of Champions, Philadelphia", opponent="Christian",
         stip="Singles. The 49-day reign ends", title="ECW Championship (WWE brand)"),
    dict(result="L", date="2009-12-29", promo="WWE",
         event="ECW on Syfy", opponent="Zack Ryder",
         stip="Stipulation that he leave. Farewell speech after", title=""),
    # 2010: indies and TNA
    dict(result="L", date="2010-03-27", promo="IND",
         event="Dragon Gate USA", opponent="Jon Moxley",
         stip="Hardcore match", title=""),
    dict(result="L", date="2010-08-08", promo="TNA", landmark=True,
         event="Hardcore Justice", opponent="Raven",
         stip="Final Showdown, Mick Foley refereeing", title=""),
    dict(result="L", date="2010-09-05", promo="TNA",
         event="No Surrender", opponent="AJ Styles",
         stip="I Quit match", title=""),
    dict(result="W", date="2010-10-10", promo="TNA", type="tag",
         event="Bound for Glory", opponent="Fortune",
         stip="Lethal Lockdown, with EV 2.0. Dreamer pinned Styles", title=""),
    dict(result="W", date="2011-03-13", promo="TNA",
         event="Victory Road", opponent="Bully Ray",
         stip="Falls count anywhere", title=""),
    dict(result="W", date="2011-05-15", promo="TNA",
         event="Sacrifice", opponent="AJ Styles",
         stip="Singles, with Bully Ray's help, as part of Immortal", title=""),
    dict(result="L", date="2012-10-06", promo="IND",
         event="House of Hardcore 1, Poughkeepsie", opponent="Carlito & Mike Knox",
         stip="Three-way, the promotion's first show", title="FWE Heavyweight Championship"),
    dict(result="L", date="2014-08-27", promo="TNA",
         event="Impact Wrestling", opponent="Bobby Lashley",
         stip="Street fight", title=""),
    dict(result="L", date="2014-10-12", promo="TNA", type="tag",
         event="Bound for Glory, Korakuen Hall, Tokyo", opponent="Team 3D",
         stip="Tag, with Abyss", title=""),
    dict(result="L", date="2015-12-13", promo="WWE", type="tag",
         event="TLC, TD Garden, Boston", opponent="The Wyatt Family",
         stip="Eight-man elimination tables, as the ECW Originals", title=""),
    # ROH
    dict(result="L", date="2017-12-15", promo="ROH", type="tag",
         event="Final Battle, Hammerstein Ballroom", opponent="The Briscoes",
         stip="New York Street Fight, with Bully Ray", title=""),
    dict(result="L", date="2018-03-24", promo="IND",
         event="House of Hardcore, the night after HOH 38", opponent="Nick Aldis",
         stip="Singles", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2019-01-11", promo="IND",
         event="MLW", opponent="Brian&nbsp;Pillman Jr.", opponent_html=True,
         stip="Singapore Cane match", title=""),
    dict(result="L", date="2019-05-25", promo="AEW", type="tag",
         event="Double or Nothing", opponent="Casino Battle Royale field",
         stip="Battle royal, eliminated by Jimmy Havoc", title=""),
    # Impact / TNA
    dict(result="L", date="2021-02-13", promo="TNA", landmark=True,
         event="No Surrender", opponent="Rich Swann",
         stip="Singles, on his 50th birthday", title="Impact World Championship"),
    dict(result="L", date="2023-03-24", promo="TNA",
         event="Sacrifice", opponent="Bully Ray",
         stip="Busted Open match", title=""),
    dict(result="W", date="2023-09-08", promo="TNA", landmark=True,
         event="Victory Road, White Plains", opponent="Kenny King",
         stip="Title vs Career, 12:14", title="Impact Digital Media Championship"),
    dict(result="L", date="2024-01-13", promo="TNA",
         event="Hard To Kill", opponent="Crazzy Steve",
         stip="Singles. The 127-day reign ends", title="Impact Digital Media Championship"),
]

DATA = dict(
    slug="tommy-dreamer",
    art="tommy-dreamer",
    name="Tommy Dreamer",
    realname="Thomas Laughlin",
    epithet="The Innovator of Violence",
    hook="Record & Titles",

    meta_desc=("Tommy Dreamer, the Innovator of Violence: ECW World Champion in 2000, WWE-brand ECW "
               "Champion in 2009, 14 Hardcore reigns, House of Hardcore and Busted Open."),
    og_desc=("The heart and soul of ECW: the Raven feud, the CyberSlam 2000 title, One Night Stand "
             "2005, 14 Hardcore reigns, the 2009 ECW Championship and two decades in TNA."),
    tw_desc="Tommy Dreamer: ECW Champion in two eras, 14-time Hardcore Champion, House of Hardcore founder.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1989",
    height_imp="6&#8242;2&#8243;",
    weight_lb="265",
    world_titles="2",
    vitals_tagline="Heart and soul of ECW",
    support_note="Listen &middot; Watch &middot; Games",
    sp_items=[
        dict(ic="BO", title="Busted Open", sub="SiriusXM wrestling talk, co-host",
             tag="Listen", href="https://www.iheart.com/podcast/867-busted-open-85810937/"),
        dict(ic="WWE", title="WWE.com profile", sub="Tommy Dreamer, alumni",
             tag="Visit", href="https://www.wwe.com/superstars/tommy-dreamer"),
        dict(ic="2K", title="WWE 2K", sub="Playable in several WWE titles",
             tag="Play", href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick=("ECW Original &middot; ECW Champion in two eras &middot; 14 Hardcore reigns &middot; "
               "House of Hardcore founder"),
    hero_tag=("Yonkers, New York &middot; <em>ECW &middot; WWF/WWE &middot; TNA/Impact &middot; ROH "
              "&middot; House of Hardcore &middot; 1989&ndash;</em>"),
    now_label="NOW",
    now_bold="Busted Open co-host. Left TNA in June 2026",
    now_tail=(" &middot; announced the exit on June 17, 2026 after eight years as producer, wrestler "
              "and creative staff; no retirement announced"),
    hstats=[
        dict(value="14",   x=True,  label="Hardcore Title Reigns"),
        dict(value="2",    x=False, label="ECW World Titles, Two Eras"),
        dict(value="3",    x=True,  label="ECW Tag Reigns"),
        dict(value="1989", x=False, label="Pro Debut"),
    ],
    ghost_link="From a green-suspendered pretty boy to the ECW Original",
    vlabel="Est. 1989 &middot; Yonkers, New York",
    mono="TD",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Tommy Dreamer</b> is Thomas Laughlin, born February 13, 1971 in Yonkers, New York. "
        "Trained by Johnny Rodz, he debuted on October 29, 1989 and became the wrestler most tied "
        "to Extreme Championship Wrestling: its Innovator of Violence, its heart and soul, and the "
        "man who stayed until the last pay-per-view. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2</span>'
        '<span class="pull-cap">ECW Championships in two eras: the original company in 2000 and WWE&rsquo;s ECW brand in 2009</span></span>'
        "He won the ECW World Heavyweight Championship from Taz at CyberSlam on April 22, 2000 and "
        "lost it to Justin Credible minutes later. Nine years later he won the ECW Championship of "
        "WWE&rsquo;s ECW brand at Extreme Rules. WWE.com calls him the first man to hold the ECW "
        "title in both the original ECW and the WWE version.",

        "He walked into ECW in October 1993 as a pretty boy in green suspenders, and the crowd "
        "booed him. The turn came in 1994. He lost a Singapore Cane match to The Sandman and asked "
        "for extra lashes, and the fans took his side. Then came Raven. Their feud started when Raven "
        "debuted on January 10, 1995 and ran for two years, through Beulah McGillicutty switching "
        "sides and Dreamer costing Raven the world title at Barely Legal. Dreamer did not pin Raven "
        "until Wrestlepalooza on June 6, 1997, in a Loser Leaves Town match. Two years later they "
        "won the ECW tag titles together from the Dudley Boyz at The Last Show at the Madhouse.",

        "WWE is where the numbers piled up. Dreamer debuted in the Invasion on July 9, 2001 and held "
        "the Hardcore Championship 14 times in 2002 under the 24/7 rule. He was the last Hardcore "
        "Champion; Rob Van Dam beat him on August 26, 2002 to fold it into the Intercontinental "
        "title. Off the roster in 2004, he worked in the office, including as second-in-command of "
        "Talent Relations. He organized ECW One Night Stand in 2005, which drew 325,000 buys, and "
        "lost its main event to the Dudleys. He wrestled at WrestleMania 23 with the ECW Originals, "
        "won the brand&rsquo;s title on June 7, 2009 and held it 49 days until Christian took it at "
        "Night of Champions. WWE released him on January 4, 2010.",

        "TNA came next, first as an ECW invader in 2010 and later as road agent, producer, creative "
        "staff and talent relations. He beat Kenny King for the Impact Digital Media Championship in "
        "a Title vs Career match on September 8, 2023. He founded House of Hardcore in 2012 and "
        "co-hosts Busted Open on SiriusXM. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">June 17, 2026</span>'
        '<span class="pull-cap">Dreamer announces on Busted Open that he and TNA have agreed to part ways</span></span>'
        "Two moments off-camera are part of the record. Impact suspended him indefinitely on "
        "September 17, 2021 over his Dark Side of the Ring comments defending Ric Flair, then brought "
        "him back that December. He announced his TNA exit on June 17, 2026. In the days after, "
        "several performers posted allegations about his conduct on social media. POST Wrestling "
        "reported them as allegations. Dreamer had not commented, and no investigation was reported.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["ECW", "WWE", "TNA", "ROH", "AEW", "IND"],
        promo_labels={"ECW": "ECW", "WWE": "WWF/WWE", "TNA": "TNA/Impact", "ROH": "ROH",
                      "AEW": "AEW", "IND": "Indies/HOH"},
        stats=[
            ("14",    "Hardcore reigns, 2002"),
            ("3",     "ECW tag reigns"),
            ("&lt;1", "Day, ECW world reign"),
            ("49",    "Days, ECW title 2009"),
            ("127",   "Days, Digital Media title"),
            ("2012",  "House of Hardcore founded"),
        ],
        lead=("Thirty-eight documented bouts from the CWA in 1992 to Hard To Kill in 2024, with "
              "ECW and the WWE ECW years in the most detail. It is a selected ledger, not a career "
              "count. No verified win&ndash;loss total exists, so none is shown. Hardcore reigns "
              "2 through 13 and the 2000 tag reign with Masato Tanaka have no rows, because the "
              "title lists do not name his opponents. Filter by promotion or match type, tap a "
              "column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the reputation rests on. No Dave Meltzer star rating was verified "
                    "for these, so none is shown. The dash means no verified rating."),
    signature=[
        dict(rating="&mdash;", event="Wrestlepalooza 1997", opponent="Raven",
             stip="Loser Leaves Town. Two years to get one pinfall"),
        dict(rating="&mdash;", event="CyberSlam 2000", opponent="Taz",
             stip="The ECW World title, held for minutes"),
        dict(rating="&mdash;", event="The Last Show at the Madhouse 1999", opponent="The Dudley Boyz",
             stip="With Raven, for the ECW tag titles"),
        dict(rating="&mdash;", event="Extreme Rules 2009", opponent="Christian, Jack Swagger",
             stip="Hardcore triple threat for the WWE-brand ECW title"),
    ],
    signature_count_word="four",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",         "ECW titles, two eras"),
            ("14&times;", "WWE Hardcore"),
            ("3&times;",  "ECW World Tag"),
            ("1",         "Impact Digital Media"),
        ],
        lead=("WWE keeps the original ECW title and its 2006&ndash;2010 brand title in one "
              "numbered lineage. They are listed here separately, by era. The 14 Hardcore reigns "
              "are not the most for that title; Raven held it more often."),
        rows=[
            dict(ic="E", name="ECW World Heavyweight Championship", count="1",
                 sub=("The original company. Won April 22, 2000 at CyberSlam in the ECW Arena, pinning "
                      "Taz with a sunset flip. Lost minutes later the same night to Justin Credible in "
                      "an impromptu match. A reign of less than one day")),
            dict(ic="E", name="ECW Championship (WWE&rsquo;s ECW brand)", count="1",
                 sub=("A distinct era. Won June 7, 2009 at Extreme Rules in a hardcore triple threat "
                      "over Christian and Jack Swagger, pinning Swagger. Lost July 26, 2009 to "
                      "Christian at Night of Champions in Philadelphia (49 days)")),
            dict(ic="T", name="ECW World Tag Team Championship", count="3",
                 sub=("164 combined days. With Johnny Gunn, November 13, 1993, November to Remember "
                      "(21 days). With Raven, August 26, 1999, The Last Show at the Madhouse (136 "
                      "days). With Masato Tanaka, February 26, 2000, Hardcore TV in Cincinnati (7 days)")),
            dict(ic="H", name="WWE Hardcore Championship", count="14",
                 sub=("All in 2002, from April 15 on Raw in College Station, Texas, to a battle royal "
                      "win on August 19 in Norfolk. Rob Van Dam beat him on August 26, 2002 to unify "
                      "it with the Intercontinental title, so he was its last champion")),
            dict(ic="D", name="Impact Digital Media Championship", count="1",
                 sub=("Won September 8, 2023 at Victory Road in White Plains, New York, beating "
                      "Kenny King in a Title vs Career match. Lost January 13, 2024 to Crazzy Steve "
                      "at Hard To Kill (127 days)")),
            dict(ic="C", name="CWA Heavyweight Championship", count="1",
                 sub=("Tournament final over Tony Atlas, November 5, 1992, Wallingford, Connecticut. "
                      "Lost to The Iron Sheik in March 1993")),
            dict(ic="I", name="IWCCW Tag Team Championship", count="3",
                 sub="1991, as T.D. Madison with storyline brother G.Q. Madison"),
            dict(ic="B", name="BCW Can-Am Heavyweight Championship", count="1",
                 sub="March 7 to April 18, 2001, won in a three-way over Scott D'Amore and Rhino"),
            dict(ic="&#9733;", name="Hardcore Hall of Fame", count="2010",
                 sub="Class of 2010. He also won ECW&rsquo;s Lights Out Battle Royal in 1993"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Teams &amp; Factions",
        lead=("No regular partner, but one family of opponents. The Dudleys were his rivals in 1997, "
              "1998, 1999 and 2005, his partners and opponents in TNA, and have their own page: "
              '<a href="/tag-teams/the-dudley-boyz/">The Dudley Boyz and Team 3D</a>.'),
        cards=[
            dict(era="ECW &middot; 1995&ndash;1997",
                 name="Dreamer and Beulah",
                 members="Tommy Dreamer, Beulah McGillicutty",
                 desc=("Beulah left Raven and became Dreamer&rsquo;s valet during the feud. They married "
                       "on October 12, 2002.")),
            dict(era="ECW &middot; 1999&ndash;2000",
                 name="Dreamer and Raven",
                 members="Tommy Dreamer, Raven",
                 desc=("Former enemies who won the ECW tag titles together on August 26, 1999 and held "
                       "them 136 days.")),
            dict(era="WWE &middot; 2007, 2015",
                 name="The ECW Originals",
                 members="Rob Van Dam, Tommy Dreamer, Sabu, The Sandman; in 2015 with the Dudley Boyz and Rhyno",
                 desc=("Beat the New Breed at WrestleMania 23 on April 1, 2007. Lost an elimination "
                       "tables match to the Wyatt Family at TLC on December 13, 2015.")),
            dict(era="TNA &middot; 2010",
                 name="EV 2.0",
                 members="ECW alumni including Dreamer, Raven, Rhino and Brother Ray",
                 desc=("The ECW invaders. Beat Fortune in Lethal Lockdown at Bound for Glory on October "
                       "10, 2010, Dreamer pinning AJ Styles.")),
            dict(era="TNA &middot; 2011",
                 name="Immortal",
                 members="Hulk Hogan, Eric Bischoff, Bully Ray, Tommy Dreamer and others",
                 desc=("He joined in May 2011 to keep his job and turned heel, beating AJ Styles at "
                       "Sacrifice on May 15 with Bully Ray&rsquo;s help.")),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead=("One name since 1992, worn several ways: the pretty boy, the <b>Innovator of "
              "Violence</b>, the Regular Guy and the <b>ECW Original</b>."),
        cards=[
            dict(mono="TM", era="IWCCW &middot; 1989&ndash;1992", name="T.D. Madison",
                 desc=("Three IWCCW tag titles with storyline brother G.Q. Madison, then a rename to "
                       "Tommy Dreamer, partly in tribute to Dusty Rhodes.")),
            dict(mono="ID", era="ECW &middot; 1993&ndash;2001", name="The Innovator of Violence",
                 desc=("Started booed in green suspenders, won the crowd under The Sandman&rsquo;s "
                       "cane, and stayed to the last ECW pay-per-view in January 2001.")),
            dict(mono="RG", era="WWE &middot; 2002", name="Just a Regular Guy",
                 desc=("A short face gimmick in March 2002. By summer he was the Innovator of Violence "
                       "again and the Hardcore title&rsquo;s busiest holder that year.")),
            dict(mono="EO", era="WWE ECW &middot; 2006&ndash;2009", name="The ECW Original",
                 desc=("The bandana came from a young boy with a brain tumor. He won the brand&rsquo;s "
                       "title in 2009.")),
            dict(mono="HH", era="Independents &middot; 2012&ndash;", name="House of Hardcore promoter",
                 desc=("Owner and top name of his own company, named after ECW&rsquo;s old wrestling "
                       "school.")),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From a Johnny Rodz class to the Busted Open microphone.",
        rows=[
            dict(year="1989", title="Debut",
                 desc="Trained by Johnny Rodz, he debuts on October 29 and works as T.D. Madison."),
            dict(year="1992", title="Tommy Dreamer",
                 desc=("Renamed in the CWA. Beats Tony Atlas in a tournament final for the CWA "
                       "Heavyweight title on November 5.")),
            dict(year="1993", title="ECW",
                 desc=("Loses a WWF dark match on August 17. Debuts in ECW at NWA Bloodfest in October "
                       "and wins the tag titles with Johnny Gunn on November 13.")),
            dict(year="1994", title="The cane",
                 desc=("Loses a Singapore Cane match to The Sandman and asks for more lashes. The crowd "
                       "turns to his side.")),
            dict(year="1995", title="Raven arrives",
                 desc="Raven debuts on January 10. The feud runs two years."),
            dict(year="1997", title="Finally",
                 desc=("Beats D-Von Dudley on WWF Raw on February 24, costs Raven the world title at "
                       "Barely Legal, then pins him in a Loser Leaves Town match at Wrestlepalooza on "
                       "June 6.")),
            dict(year="1998", title="Heat Wave",
                 desc=("Wins the August 2 street fight with The Sandman and Spike Dudley over the "
                       "Dudleys, the first Heat Wave on pay-per-view.")),
            dict(year="1999", title="Madhouse",
                 desc=("Wins the ECW tag titles with Raven from the Dudley Boyz at The Last Show at the "
                       "Madhouse in Queens on August 26.")),
            dict(year="2000", title="World champion for minutes",
                 desc=("Tag titles with Masato Tanaka on February 26. Beats Taz for the ECW World title "
                       "at CyberSlam on April 22 and loses it to Justin Credible the same night.")),
            dict(year="2001", title="Last PPV, then the WWF",
                 desc=("Beats C.W. Anderson in an I Quit match at Guilty as Charged on January 7. Debuts "
                       "on WWF Raw in the Invasion on July 9.")),
            dict(year="2002", title="Fourteen Hardcore titles",
                 desc=("First Hardcore reign on April 15. Beats Raven in a Loser Leaves Raw match on June "
                       "24. Loses the unification to Rob Van Dam on August 26.")),
            dict(year="2005", title="One Night Stand",
                 desc=("Organizes the ECW reunion at the Hammerstein Ballroom on June 12 and loses the "
                       "main event with The Sandman to the Dudley Boyz.")),
            dict(year="2007", title="WrestleMania 23",
                 desc=("The ECW Originals beat the New Breed at Ford Field on April 1. A tables match win "
                       "with Sandman and CM Punk follows at One Night Stand.")),
            dict(year="2009", title="ECW Champion again",
                 desc=("Wins the WWE-brand ECW title at Extreme Rules on June 7 and loses it to Christian "
                       "on July 26. Says goodbye after a loss to Zack Ryder on December 29.")),
            dict(year="2010", title="TNA and EV 2.0",
                 desc=("Released by WWE on January 4. Loses to Raven at Hardcore Justice on August 8 and "
                       "pins AJ Styles in the Lethal Lockdown win at Bound for Glory on October 10.")),
            dict(year="2011", title="Immortal",
                 desc=("Beats Bully Ray, falls count anywhere, on March 13. Joins Immortal in May and "
                       "beats Styles at Sacrifice on May 15.")),
            dict(year="2012", title="House of Hardcore",
                 desc=("Launches his own promotion. The first show is October 6 at the Mid-Hudson Civic "
                       "Center in Poughkeepsie.")),
            dict(year="2014", title="Road agent",
                 desc=("Back in TNA as a road agent. Loses to Team 3D with Abyss at Bound for Glory in "
                       "Tokyo on October 12.")),
            dict(year="2015", title="One more WWE night",
                 desc=("The ECW Originals lose an elimination tables match to the Wyatt Family at TLC on "
                       "December 13.")),
            dict(year="2017", title="Ring of Honor",
                 desc=("Sides with Bully Ray against the Briscoes and loses a New York Street Fight to "
                       "them at Final Battle on December 15.")),
            dict(year="2019", title="Impact creative",
                 desc=("Named to Impact&rsquo;s creative team on January 23 after working as a producer. "
                       "Enters AEW&rsquo;s Casino Battle Royale on May 25.")),
            dict(year="2021", title="Suspension",
                 desc=("Loses to Rich Swann for the Impact World title on his 50th birthday. Suspended by "
                       "Impact on September 17 over his Dark Side of the Ring comments, then back as a "
                       "producer in December.")),
            dict(year="2023", title="Title vs Career",
                 desc=("Beats Kenny King for the Digital Media title at Victory Road on September 8, with "
                       "his career at stake.")),
            dict(year="2024", title="Belt to Crazzy Steve",
                 desc="Loses the Digital Media title at Hard To Kill on January 13."),
            dict(year="2026", title="Out of TNA",
                 desc=("Announces his TNA exit on Busted Open on June 17. Booked for WrestleCon on July "
                       "31. Still on Busted Open After Dark in September.")),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The feuds that built the Innovator of Violence.",
        cards=[
            dict(name="Raven",
                 desc=("The defining feud. Two years without a pinfall, from January 1995 to the Loser "
                       "Leaves Town win on June 6, 1997. Partners for the 1999 tag titles, then opponents "
                       "again in WWE in 2002 and TNA in 2010.")),
            dict(name="The Sandman",
                 desc=("The 1994 Singapore Cane match made Dreamer a fan favorite. Later a partner at Heat "
                       "Wave 1998, One Night Stand 2005 and WrestleMania 23.")),
            dict(name="Bully Ray",
                 desc=("Opponent in 1997, 1998, 1999 and 2005 as Buh Buh Ray. In TNA a falls count "
                       "anywhere opponent in 2011, an Immortal ally, then foe again in 2014 and in the "
                       "Busted Open match on March 24, 2023. Partner in the 2017 ROH street fight.")),
            dict(name="D-Von Dudley",
                 desc=("Dreamer beat him on WWF Raw on February 24, 1997. The Dudleys beat Dreamer and "
                       "The Sandman in the One Night Stand main event in 2005.")),
            dict(name="Justin Credible",
                 desc=("Took the ECW World title from him minutes after he won it at CyberSlam 2000, then "
                       "beat him again in a Stairway to Hell match at Heat Wave.")),
            dict(name="Christian",
                 desc=("Dreamer took the WWE-brand ECW title from him at Extreme Rules on June 7, 2009. "
                       "Christian took it back at Night of Champions on July 26.")),
            dict(name="AJ Styles",
                 desc=("Beat Dreamer in an I Quit match in September 2010. Dreamer pinned him in Lethal "
                       "Lockdown that October and beat him at Sacrifice in May 2011.")),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="Radio host, promoter, actor and producer.",
        rows=[
            dict(when="Ongoing", title="Busted Open", kind="Radio",
                 desc=("Co-host of SiriusXM&rsquo;s daily wrestling show with Dave LaGreca and Bully Ray. "
                       "On Busted Open After Dark as of September 2026.")),
            dict(when="2012&ndash;", title="House of Hardcore", kind="Promotion",
                 desc=("Founded in 2012 and named after ECW&rsquo;s old school. First show October 6, "
                       "2012 in Poughkeepsie, New York.")),
            dict(when="2005", title="ECW One Night Stand", kind="Event",
                 desc=("Organized the WWE-produced reunion at the Hammerstein Ballroom: 2,500 fans and "
                       "325,000 buys.")),
            dict(when="2011&ndash;", title="The Tommy Dreamer TV", kind="YouTube",
                 desc="His own channel, started in October 2011."),
            dict(when="2013&ndash;2017", title="Film and TV", kind="Screen",
                 desc=("Impractical Jokers (2014, 2017), Army of the Damned (2013), The Bet (2016) and "
                       "The Abduction of Jennifer Grayson (2017).")),
            dict(when="1999&ndash;", title="Video games", kind="Game",
                 desc="ECW Anarchy Rulz, ECW Hardcore Revolution, several WWE games, TNA Impact! and RetroMania Wrestling."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records the sources support.",
        stats=[
            ("2",  "ECW title eras"),
            ("14", "Hardcore reigns"),
            ("325K", "One Night Stand 2005 buys"),
        ],
        rows=[
            dict(name="ECW Champion in both eras",
                 sub=("The original ECW World title in 2000 and the WWE-brand ECW title in 2009. WWE.com "
                      "calls him the first to hold both.")),
            dict(name="The last Hardcore Champion",
                 sub=("Rob Van Dam beat him on August 26, 2002 to unify the Hardcore title with the "
                      "Intercontinental title.")),
            dict(name="14 Hardcore Championship reigns in one year",
                 sub="All between April 15 and August 26, 2002. Raven held the title more often overall."),
            dict(name="A world title reign of minutes",
                 sub="Won and lost the ECW World title at CyberSlam on April 22, 2000."),
            dict(name="Three ECW tag reigns, three partners",
                 sub="Johnny Gunn in 1993, Raven in 1999 and Masato Tanaka in 2000."),
            dict(name="Organizer of ECW One Night Stand 2005",
                 sub="2,500 fans at the Hammerstein Ballroom and 325,000 buys."),
            dict(name="Hardcore Hall of Fame",
                 sub="Class of 2010."),
        ],
        footnote=("No career win-loss total is shown. None can be verified across ECW, WWE, TNA and "
                  "the independents."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Tommy_Dreamer"),
        dict(k="WWE.com", v="Tommy Dreamer alumni profile", href="https://www.wwe.com/superstars/tommy-dreamer"),
        dict(k="Wikipedia", v="CyberSlam 2000", href="https://en.wikipedia.org/wiki/CyberSlam_(2000)"),
        dict(k="Wikipedia", v="Wrestlepalooza 1997", href="https://en.wikipedia.org/wiki/Wrestlepalooza_(1997)"),
        dict(k="Wikipedia", v="ECW World Tag Team Champions list",
             href="https://en.wikipedia.org/wiki/List_of_ECW_World_Tag_Team_Champions"),
        dict(k="Wikipedia", v="WWE Hardcore Champions list",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Hardcore_Champions"),
        dict(k="POST Wrestling", v="Dreamer announces his TNA exit, June 17, 2026",
             href="https://www.postwrestling.com/2026/06/17/tommy-dreamer-announces-his-exit-from-tna/"),
        dict(k="Busted Open", v="SiriusXM show, on iHeart", href="https://www.iheart.com/podcast/867-busted-open-85810937/"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Tommy Dreamer win the ECW World Heavyweight Championship?",
            a=("Yes, once, for a few minutes. He pinned Taz at CyberSlam on <b>April 22, 2000</b> in the "
               "ECW Arena, and Justin Credible beat him for it the same night in an impromptu match."),
            q_ld="Did Tommy Dreamer win the ECW World Heavyweight Championship?",
            a_ld=("Yes. Tommy Dreamer won the ECW World Heavyweight Championship by pinning Taz at "
                  "CyberSlam on April 22, 2000, in Philadelphia. Justin Credible beat him for the title "
                  "minutes later the same night.")),
        dict(
            q="Is the 2009 ECW Championship the same title?",
            a=("WWE treats it as one lineage. Dreamer won the title of WWE&rsquo;s ECW brand at Extreme "
               "Rules on <b>June 7, 2009</b>, nine years after his original ECW reign, and lost it to "
               "Christian on July 26. This page lists the two eras separately."),
            q_ld="Is Tommy Dreamer's 2009 ECW Championship the same as the original ECW title?",
            a_ld=("WWE counts the original ECW World Heavyweight Championship and the 2006 to 2010 ECW "
                  "brand title as one lineage. Tommy Dreamer won the brand title at Extreme Rules on "
                  "June 7, 2009 and lost it to Christian at Night of Champions on July 26, 2009. WWE.com "
                  "calls him the first man to hold the title in both eras.")),
        dict(
            q="How many times was Tommy Dreamer Hardcore Champion?",
            a=("Fourteen, all in 2002. The first came on April 15 and the last on August 19. Rob Van Dam "
               "beat him on August 26, 2002 to unify the title with the Intercontinental Championship. "
               "Raven held the Hardcore title more often."),
            q_ld="How many times was Tommy Dreamer WWE Hardcore Champion?",
            a_ld=("Tommy Dreamer held the WWE Hardcore Championship 14 times, all in 2002. He was the last "
                  "Hardcore Champion: Rob Van Dam beat him on August 26, 2002 to unify the title with the "
                  "Intercontinental Championship. Raven holds more Hardcore title reigns.")),
        dict(
            q="When did Tommy Dreamer finally beat Raven?",
            a=("At Wrestlepalooza on <b>June 6, 1997</b>, in a Loser Leaves Town match. It was his first "
               "pinfall over Raven after a feud that started in January 1995, and Raven left ECW."),
            q_ld="When did Tommy Dreamer beat Raven in ECW?",
            a_ld=("Tommy Dreamer first pinned Raven at ECW Wrestlepalooza on June 6, 1997, in a Loser "
                  "Leaves Town match at the ECW Arena, ending a feud that began in January 1995. Raven "
                  "left ECW afterward.")),
        dict(
            q="Did Tommy Dreamer and Raven win the ECW tag titles?",
            a=("Yes. At The Last Show at the Madhouse on <b>August 26, 1999</b>, they both pinned both "
               "Dudleys in an impromptu match. They held the belts 136 days. Dreamer had two other ECW "
               "tag reigns, with Johnny Gunn and Masato Tanaka."),
            q_ld="Did Tommy Dreamer and Raven hold the ECW Tag Team Championship?",
            a_ld=("Yes. Tommy Dreamer and Raven beat the Dudley Boyz for the ECW World Tag Team "
                  "Championship at The Last Show at the Madhouse on August 26, 1999, in Queens, New "
                  "York, and held it 136 days. Dreamer also held the title with Johnny Gunn in 1993 and "
                  "Masato Tanaka in 2000.")),
        dict(
            q="Did Tommy Dreamer organize ECW One Night Stand?",
            a=("Yes. He organized the 2005 reunion at the Hammerstein Ballroom on June 12, which drew "
               "2,500 fans and 325,000 buys. He and The Sandman lost the main event to the Dudley Boyz."),
            q_ld="Did Tommy Dreamer organize ECW One Night Stand 2005?",
            a_ld=("Yes. Tommy Dreamer organized ECW One Night Stand on June 12, 2005, at the Hammerstein "
                  "Ballroom in New York. It drew 2,500 fans and 325,000 pay-per-view buys, and Dreamer "
                  "and The Sandman lost the main event to the Dudley Boyz.")),
        dict(
            q="What is House of Hardcore?",
            a=("Dreamer&rsquo;s own promotion, founded in 2012 and named after ECW&rsquo;s old wrestling "
               "school. The first show was <b>October 6, 2012</b> at the Mid-Hudson Civic Center in "
               "Poughkeepsie, New York."),
            q_ld="What is Tommy Dreamer's House of Hardcore?",
            a_ld=("House of Hardcore is the wrestling promotion Tommy Dreamer founded in 2012, named after "
                  "ECW's former wrestling school. Its first show was October 6, 2012, at the Mid-Hudson "
                  "Civic Center in Poughkeepsie, New York.")),
        dict(
            q="Why did Tommy Dreamer leave TNA?",
            a=("He announced on Busted Open on <b>June 17, 2026</b> that he and TNA had mutually agreed "
               "to part ways, saying there were no issues and no malice. He had worked there since 2018 "
               "as producer, wrestler, creative staff and talent relations. A later report cited TNA "
               "sources who disputed his account. In the days after, several performers posted "
               "allegations about his conduct; POST Wrestling reported them, and he had not commented."),
            q_ld="Why did Tommy Dreamer leave TNA Wrestling in 2026?",
            a_ld=("Tommy Dreamer announced on Busted Open Radio on June 17, 2026 that he and TNA had "
                  "mutually agreed to part ways, after working there since 2018 as a producer, wrestler, "
                  "creative staff member and in talent relations. A later report cited TNA sources who "
                  "disputed his account. Several performers then posted allegations about his conduct, "
                  "which POST Wrestling reported on June 22, 2026; Dreamer had not commented at that time.")),
        dict(
            q="Why was Tommy Dreamer suspended in 2021?",
            a=("Impact suspended him indefinitely on <b>September 17, 2021</b> over comments on Dark Side "
               "of the Ring defending Ric Flair against a flight attendant&rsquo;s allegation. He was off "
               "Busted Open until October 27, 2021 and returned to Impact as a producer that December."),
            q_ld="Why was Tommy Dreamer suspended by Impact Wrestling in 2021?",
            a_ld=("Impact Wrestling suspended Tommy Dreamer indefinitely on September 17, 2021 over comments "
                  "on Dark Side of the Ring in which he defended Ric Flair against a flight attendant's "
                  "allegation from a 2002 flight. He returned to Busted Open on October 27, 2021 and to "
                  "Impact as a producer in December 2021.")),
        dict(
            q="What is Tommy Dreamer doing now?",
            a=("As of November 2026 he is on SiriusXM&rsquo;s <b>Busted Open</b>, including Busted Open "
               "After Dark, and runs House of Hardcore. He left TNA in June 2026 and has not announced "
               "a retirement."),
            q_ld="What is Tommy Dreamer doing in 2026?",
            a_ld=("In 2026 Tommy Dreamer appears on SiriusXM's Busted Open and Busted Open After Dark. He "
                  "left TNA Wrestling in June 2026, made a WrestleCon appearance on July 31, 2026, and has "
                  "not announced a retirement from wrestling.")),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Thomas James Laughlin"),
        dict(label="Born", value="February 13, 1971", sub="Yonkers, New York &middot; age 55"),
        dict(label="Billed from", value="Yonkers, N.Y.", sub="WWE billing"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="188 cm (billed)"),
        dict(label="Weight", value="265 lb", sub="120 kg (billed)"),
        dict(label="Debut", value="October 29, 1989"),
        dict(label="Trained by", value="Johnny Rodz"),
        dict(label="Ring names", value="Tommy Dreamer", sub="earlier T.D. Madison"),
        dict(label="Finishers", value="Dreamer Driver &middot; DDT"),
        dict(label="Promotion", value="House of Hardcore", sub="founded 2012"),
        dict(label="Hall of Fame", value="Hardcore Hall of Fame 2010"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1971-02-13",
    bornplace="Yonkers, New York",
    nationality="United States",
    height_cm=188,
    weight_kg=120,
    ld=dict(
        alternateName=["Thomas Laughlin", "Thomas James Laughlin", "T.D. Madison",
                       "The Innovator of Violence"],
        award=["ECW World Heavyweight Champion (1 reign, 2000)",
               "ECW Championship, WWE ECW brand (1 reign, 2009)",
               "ECW World Tag Team Championship (3 reigns)",
               "WWE Hardcore Championship (14 reigns, 2002)",
               "Impact Digital Media Championship (1 reign, 2023-2024)",
               "CWA Heavyweight Championship (1992)",
               "Hardcore Hall of Fame (2010)"],
        knowsAbout=["Professional wrestling", "Hardcore wrestling", "ECW", "WWE", "TNA",
                    "House of Hardcore", "Wrestling radio"],
        description=("Tommy Dreamer, born Thomas Laughlin on February 13, 1971 in Yonkers, New York, is "
                     "an American professional wrestler known as the Innovator of Violence of ECW. He "
                     "won the ECW World Heavyweight Championship in 2000, the ECW Championship of WWE's "
                     "ECW brand in 2009 and the WWE Hardcore Championship 14 times in 2002. He founded "
                     "House of Hardcore in 2012, worked for TNA and Impact from 2018 until June 2026, "
                     "and appears on SiriusXM's Busted Open."),
        sameAs=["https://en.wikipedia.org/wiki/Tommy_Dreamer",
                "https://www.wwe.com/superstars/tommy-dreamer"],
    ),
)
