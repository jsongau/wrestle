# -*- coding: utf-8 -*-
"""Speedball Mike Bailey - dossier data.

Compiled November 30, 2026, FROM data/mike-bailey.md (every claim is sourced
there). New page, nothing to harvest. Status was searched, not recalled: as of
2026-11-30 he is active in AEW and 1-1 with 3 points in the Gold League of the
2026 Continental Classic, where all six entrants were tied on 3 after the
November 26 Collision. He lost to Nick Wayne on November 18 and beat Orange
Cassidy on November 25.

Deliberate omissions:
  * No Signature section: no star ratings opened.
  * No walk-out band: no entrance theme verified.
  * No finisher names: none listed in the opened source.
  * No world_titles: he has not held a world title.
  * TNA rows only where the source gives a date (Slammiversary 2022, Victory
    Road 2024, the November 7, 2024 loss). Bound for Glory 2022 and 2024 and
    Slammiversary 2024 are in the titles section.
  * Grand Slam Mexico (August 5, 2026) is a headline-only result; the row says so.
  * No x_url / ig_url.
  * Five rows (Dynasty 2025 three-way, All In 2025, November 19 2025, WrestleDream
    and October 21 2026) come from other site dossiers' cited sources, found
    while checking crosslinks. Listed in the .md.
"""

ROWS = [
    # ---- Canada and the independents
    dict(result="W", date="2013-06-15", promo="IND", type="tag",
         event="C4", opponent="Three-way field",
         stip="First C4 title", title="C4 Championship"),
    dict(result="W", date="2014-09-20", promo="IND", landmark=True,
         event="IWS, Montreal", opponent="The Green Phantom",
         stip="Singles", title="IWS World Heavyweight Championship"),
    dict(result="L", date="2015-02-27", promo="IND",
         event="PWG", opponent="Biff Busick",
         stip="PWG debut", title=""),
    dict(result="W", date="2021-09-04", promo="IND",
         event="IWS", opponent="Matt Angel",
         stip="Second reign", title="IWS World Heavyweight Championship"),
    dict(result="W", date="2021-09-18", promo="IND",
         event="C4", opponent="Daniel Garcia",
         stip="Second reign", title="C4 Championship"),
    dict(result="W", date="2021-11-06", promo="IND", type="tag",
         event="British J-Cup", opponent="Tournament field",
         stip="Won the tournament", title=""),
    dict(result="W", date="2021-11-12", promo="IND",
         event="C4", opponent="Kevin Blackwood",
         stip="Singles", title="C4 Underground Championship"),
    dict(result="L", date="2022-06-25", promo="IND",
         event="IWS", opponent="Matt Falco",
         stip="Singles", title="IWS World Heavyweight Championship"),
    dict(result="L", date="2025-08-29", promo="IND", type="tag",
         event="CMLL International Grand Prix", opponent="Místico and the field",
         stip="CMLL debut. Eliminated in the final two by Místico", title=""),
    dict(result="L", date="2025-12-19", promo="IND",
         event="CMLL", opponent="Máscara Dorada",
         stip="Singles", title="NWA World Historic Light Heavyweight Championship"),
    # ---- TNA / Impact
    dict(result="W", date="2022-06-19", promo="TNA", type="tag", landmark=True,
         event="Slammiversary", opponent="Ultimate X field",
         stip="Ultimate X. First X Division title", title="Impact X Division Championship"),
    dict(result="W", date="2024-09-13", promo="TNA", landmark=True,
         event="Victory Road", opponent="Zachary Wentz",
         stip="Singles. Third reign", title="TNA X Division Championship"),
    dict(result="L", date="2024-11-07", promo="TNA",
         event="Impact!", opponent="Moose",
         stip="Singles. Ended the third reign", title="TNA X Division Championship"),
    # ---- NJPW
    dict(result="W", date="2023-08-19", promo="NJPW", landmark=True,
         event="All Star Junior Festival USA", opponent="Kevin Knight",
         stip="Tournament final", title=""),
    dict(result="L", date="2023-10-09", promo="NJPW", type="tag",
         event="Destruction in Ryogoku", opponent="Multi-way field incl. Hiromu Takahashi and YOH",
         stip="Multi-way title match", title="IWGP Junior Heavyweight Championship"),
    dict(result="L", date="2023-11-10", promo="NJPW",
         event="NJPW", opponent="Zack Sabre Jr.",
         stip="Singles", title="NJPW World Television Championship"),
    # ---- AEW
    dict(result="W", date="2025-03-12", promo="AEW", landmark=True,
         event="Dynamite", opponent="International title eliminator",
         stip="AEW debut. Advanced to the four-way final", title=""),
    dict(result="L", date="2025-04-06", promo="AEW", type="tag",
         event="Dynasty", opponent="Kenny Omega & Ricochet",
         stip="Three-way; Omega won", title="AEW International Championship"),
    dict(result="L", date="2025-05-25", promo="AEW",
         event="Double or Nothing", opponent="Kazuchika Okada",
         stip="Singles", title="AEW Continental Championship"),
    dict(result="L", date="2025-07-12", promo="AEW", type="tag",
         event="All In: Texas", opponent="The Hurt Syndicate & The Patriarchy",
         stip="Three-way, as JetSpeed with Kevin Knight", title="AEW World Tag Team Championship"),
    dict(result="L", date="2025-11-19", promo="AEW",
         event="Dynamite", opponent="Shelton Benjamin",
         stip="Singles", title=""),
    dict(result="L", date="2025-09-20", promo="AEW", type="tag",
         event="All Out", opponent="Brodido, The Young Bucks, Hechicero & Josh Alexander",
         stip="Four-way ladder match, as JetSpeed with Kevin Knight", title="AEW World Tag Team Championship"),
    dict(result="W", date="2026-01-14", promo="AEW", type="tag", landmark=True,
         event="Collision: Maximum Carnage", opponent="The Opps",
         stip="Trios with Adam Page and Kevin Knight as Jet Set Rodeo. Taped, aired January 17",
         title="AEW World Trios Championship"),
    dict(result="L", date="2026-03-04", promo="AEW", type="tag",
         event="Dynamite", opponent="The Don Callis Family",
         stip="Trios. MJF interfered. AEW counts the reign as 46 days", title="AEW World Trios Championship"),
    dict(result="W", date="2026-03-15", promo="AEW", type="tag", landmark=True,
         event="Revolution", opponent="The Don Callis Family",
         stip="Trios with Kevin Knight and Místico. Second reign", title="AEW World Trios Championship"),
    dict(result="W", date="2026-04-03", promo="IND", type="tag",
         event="CMLL Viernes Espectacular", opponent="El Clon, Hechicero & Volador Jr.",
         stip="Title defense", title="AEW World Trios Championship"),
    dict(result="L", date="2026-04-08", promo="AEW", type="tag",
         event="AEW TV taping", opponent="The Dogs",
         stip="Aired April 11. AEW counts the reign as 27 days", title="AEW World Trios Championship"),
    dict(result="L", date="2026-04-12", promo="AEW", type="tag",
         event="Dynasty", opponent="Casino Gauntlet field",
         stip="Kevin Knight won the vacant title", title="AEW TNT Championship"),
    dict(result="L", date="2026-05-20", promo="AEW", landmark=True,
         event="AEW TV", opponent="Darby Allin",
         stip="Singles. First AEW World title match", title="AEW World Championship"),
    dict(result="L", date="2026-06-03", promo="AEW", landmark=True,
         event="Dynamite", opponent="Kevin Knight",
         stip="Singles against his former partner. Don Callis interfered", title="AEW TNT Championship"),
    dict(result="W", date="2026-07-26", promo="AEW", type="tag", landmark=True,
         event="Redemption, Montreal", opponent="Six-way ladder field",
         stip="Won an International title shot. Wrestling Inc called it a hometown win", title=""),
    dict(result="L", date="2026-08-05", promo="AEW",
         event="Dynamite: Grand Slam Mexico", opponent="Kyle Fletcher",
         stip="Singles. Result from headlines only", title="AEW International Championship"),
    dict(result="L", date="2026-10-17", promo="AEW", type="tag",
         event="WrestleDream, Orlando", opponent="Clockwork Carnage field",
         stip="First eliminated, by Konosuke Takeshita. Will Ospreay retained", title="AEW World Championship"),
    dict(result="L", date="2026-10-21", promo="AEW",
         event="Dynamite", opponent="Ilja Dragunov",
         stip="Main event. Dragunov's AEW in-ring debut", title=""),
    dict(result="L", date="2026-11-18", promo="AEW",
         event="Dynamite, Denver", opponent="Nick Wayne",
         stip="Continental Classic, Gold League", title=""),
    dict(result="W", date="2026-11-25", promo="AEW",
         event="Dynamite, Omaha", opponent="Orange Cassidy",
         stip="Continental Classic, Gold League", title=""),
]

DATA = dict(
    slug="mike-bailey",
    name="Mike Bailey",
    realname="Émile Charles Baillargeon-Laberge",
    epithet="Speedball",
    hook="Record, Titles & the Continental Classic",
    art="mike-bailey",

    meta_desc=("Speedball Mike Bailey: the Laval high flyer with three TNA X Division "
               "titles, a PWG Battle of Los Angeles win, two AEW World Trios title reigns in 2026, "
               "and a 2026 Continental Classic run. Sourced record."),
    og_desc=("Three X Division titles, two AEW Trios reigns, and a former partner who turned on "
             "him. Speedball's sourced record."),
    tw_desc="Speedball Mike Bailey: 3x X Division, 2x AEW Trios, 2023 BOLA. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2006",
    height_imp="5&#8242;8&#8243;",
    weight_lb="174",
    vitals_tagline="Laval, Quebec",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Mike_Bailey_(wrestler)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Three-time X Division Champion &middot; two-time AEW World Trios Champion &middot; 2023 Battle of Los Angeles winner",
    hero_tag="Laval, Quebec, Canada &middot; <em>independents 2006&ndash;, TNA 2021&ndash;2024, AEW 2025&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, Continental Classic",
    now_tail=(" &middot; 1-1 with 3 points in the Gold League, where all six entrants were tied "
              "after the November 26, 2026 Collision"),
    hstats=[
        dict(value="3",    x=True,  label="X Division Titles"),
        dict(value="2",    x=True,  label="AEW Trios Titles"),
        dict(value="2023", x=False, label="Battle of Los Angeles"),
        dict(value="15",   x=False, label="Age at Debut"),
    ],
    ghost_link="From a 15-year-old Mike Sydal in Quebec to AEW Trios gold",
    vlabel="Est. 2006 &middot; Laval, Quebec",
    mono="MB",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Speedball Mike Bailey</b> is a Quebec wrestler who has won titles in AEW, TNA, Japan and "
        "Britain. &Eacute;mile "
        "Charles Baillargeon-Laberge was born in Laval on July 16, 1990, trained under Fred La "
        "Merveille and Lex Lerman, and debuted on January 6, 2006 as Mike Sydal. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">15</span>'
        '<span class="pull-cap">his age at his debut as Mike Sydal, January 6, 2006</span></span>'
        "He came up in Montreal's IWS and Ottawa's C4, winning the C4 title in 2013 and the IWS "
        "World Heavyweight title in 2014. He is married to Veda Scott.",

        "His wider career started in 2015. He debuted in PWG that February and reached the "
        "Battle of Los Angeles final. In March 2016 he was arrested trying to enter the United "
        "States for an Evolve booking and was banned from the country for five years. He went to "
        "Japan instead. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2016</span>'
        '<span class="pull-cap">DDT debut, DNA Grand Prix win and KO-D tag title with Konosuke Takeshita</span></span>'
        "DDT signed him that August, and he won the DNA Grand Prix and the KO-D Tag Team title "
        "with Konosuke Takeshita.",

        "Impact Wrestling signed him on October 31, 2021, after a match with Josh Alexander. He "
        "won the X Division Championship in Ultimate X at Slammiversary on June 19, 2022, and won "
        "it twice more in 2024. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">X Division title reigns, 2022 and 2024</span></span>'
        "In 2023 he won PWG's Battle of Los Angeles and topped his block in NJPW's Best of the "
        "Super Juniors with 14 points. He beat Kevin Knight in the final of the All Star Junior "
        "Festival USA that August. His matches with Josh Alexander and Will Ospreay were Impact's "
        "Matches of the Year for 2022 and 2023.",

        "Two counts here need care. AEW recognizes his trios reigns as 46 and 27 days, while "
        "Wikipedia's own count is 49 and 25, because the first win was taped on January 14 and "
        "aired January 17. Wikipedia also states that Bailey is non-binary and uses he/him and "
        "they/them pronouns. This page uses he/him.",

        "AEW debuted him on Dynamite on March 12, 2025. He lost to Kenny Omega at Dynasty and to "
        "Kazuchika Okada for the Continental title, then formed JetSpeed with Kevin Knight. With "
        "Hangman Adam Page they won the AEW World Trios Championship in January 2026 as Jet Set "
        "Rodeo. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2</span>'
        '<span class="pull-cap">AEW World Trios title reigns, both in 2026</span></span>'
        "They lost it to the Don Callis Family on March 4 and won it back with M&iacute;stico at "
        "Revolution 11 days later.",

        "Knight attacked him on the May 27, 2026 Dynamite and beat him for the TNT title on June 3 "
        "after Don Callis interfered. Bailey lost to Darby Allin for the AEW World Championship on "
        "May 20, won a ladder match at Redemption in Montreal for an International title shot, and "
        "lost to Kyle Fletcher at Grand Slam Mexico. In October he was the first man out of the "
        "Clockwork Carnage world title match at WrestleDream and lost to Ilja Dragunov in Dragunov's "
        "AEW debut. As of November 30, 2026 he is 1-1 in the "
        "Continental Classic Gold League, with a loss to Nick Wayne and a win over Orange Cassidy.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["AEW", "TNA", "NJPW", "IND"],
        promo_labels={"AEW": "AEW", "TNA": "TNA / Impact", "NJPW": "NJPW", "IND": "Independents &amp; CMLL"},
        stats=[
            ("3&times;", "X Division titles"),
            ("2&times;", "AEW Trios titles"),
            ("2&times;", "IWS titles"),
            ("2&times;", "C4 titles"),
            ("2&times;", "KO-D Tag titles"),
            ("3",        "Continental Classic points"),
        ],
        lead=("Every row is sourced in the research file, from a 2013 C4 title win to a "
              "Continental Classic win over Orange Cassidy on November 25, 2026. It is a "
              "documented subset, not a career count. No career win&ndash;loss total is printed "
              "because none was verified. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",  "X Division reigns"),
            ("2",  "AEW Trios reigns"),
            ("46", "First Trios reign (AEW count, days)"),
            ("4",  "Impact year-end awards"),
        ],
        lead="Gold in AEW, TNA, Japan, Britain and both ends of Canada.",
        rows=[
            dict(ic="T3", name="AEW World Trios Championship", count="2",
                 sub="With Adam Page and Kevin Knight as Jet Set Rodeo, taped January 14, 2026 "
                     "&middot; lost March 4, 46 days by AEW's count &middot; with Kevin Knight and "
                     "M&iacute;stico, March 15, 2026 at Revolution &middot; lost to The Dogs at an "
                     "April 8 taping, 27 days by AEW's count"),
            dict(ic="X", name="TNA / Impact X Division Championship", count="3",
                 sub="June 19, 2022, Ultimate X at Slammiversary &middot; lost to Frankie Kazarian at "
                     "Bound for Glory 2022 &middot; Slammiversary 2024 from Mustafa Ali &middot; lost "
                     "to Zachary Wentz at Emergence 2024 &middot; September 13, 2024 from Wentz at "
                     "Victory Road &middot; lost to Moose on November 7, 2024"),
            dict(ic="B", name="PWG Battle of Los Angeles", count="1",
                 sub="2023. Runner-up in 2015 and 2022"),
            dict(ic="I", name="IWS World Heavyweight Championship", count="2",
                 sub="September 20, 2014 from The Green Phantom &middot; September 4, 2021 from Matt Angel"),
            dict(ic="C4", name="C4 Championship", count="2",
                 sub="June 15, 2013 &middot; September 18, 2021 from Daniel Garcia &middot; plus the "
                     "C4 Tag Team title with Kevin Steen (2011) and C4 Underground (2021)"),
            dict(ic="K", name="DDT KO-D Tag Team Championship", count="2",
                 sub="With Konosuke Takeshita, December 4, 2016 &middot; with Mao, July 22, 2018"),
            dict(ic="J", name="Tournaments", count="5",
                 sub="CZW Best of the Best 14 (2015) &middot; DDT DNA Grand Prix (2016) &middot; "
                     "British J-Cup (2021) &middot; BOLA (2023) &middot; NJPW All Star Jr. USA (2023)"),
            dict(ic="&#9733;", name="Impact year-end awards", count="4",
                 sub="X Division Star of the Year 2022 and 2023 &middot; Match of the Year 2022 vs "
                     "Josh Alexander &middot; Match of the Year 2023 vs Will Ospreay"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=("His AEW years were spent on teams. One partner is now his rival: "
              '<a class="opp-link" href="/wrestlers/kevin-knight/">Kevin Knight</a>.'),
        cards=[
            dict(era="AEW &middot; 2025&ndash;2026",
                 name="JetSpeed",
                 members="Mike Bailey, Kevin Knight",
                 desc="Formed after Double or Nothing 2025. Lost tag title matches at All In and All "
                      "Out 2025. Ended when Knight turned on Bailey in May 2026."),
            dict(era="AEW &middot; 2026",
                 name="Jet Set Rodeo",
                 members="Mike Bailey, Kevin Knight, Adam Page",
                 desc="Won the AEW World Trios Championship from The Opps at a January 14, 2026 "
                      "taping and lost it to the Don Callis Family on March 4."),
            dict(era="AEW &middot; 2026",
                 name="JetSpeed and Místico",
                 members="Mike Bailey, Kevin Knight, Místico",
                 desc="Won the trios titles back at Revolution on March 15, defended them in Arena "
                      "México on April 3, and lost them to The Dogs."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four names in twenty years.",
        cards=[
            dict(mono="MS", era="2006&ndash;", name="Mike Sydal",
                 desc="The debut name, at an FLQ house show on January 6, 2006."),
            dict(mono="MB", era="Independents", name="Mike Bailey",
                 desc="The name he used in IWS, C4, PWG, DDT, RevPro and Impact."),
            dict(mono="SP", era="AEW &middot; 2025&ndash;present", name="Speedball",
                 desc="The billing on AEW television: Speedball Mike Bailey."),
            dict(mono="KI", era="Listed alias", name="Kitsune",
                 desc="Listed by Wikipedia among his ring names. No dates are given."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Quebec, Japan, Impact, NJPW and AEW.",
        rows=[
            dict(year="2006", title="Debut", desc="Wrestles as Mike Sydal on January 6, at 15."),
            dict(year="2013&ndash;14", title="Canadian titles",
                 desc="Wins the C4 title in June 2013 and the IWS World Heavyweight title in September 2014."),
            dict(year="2015", title="PWG", desc="Debuts in February and reaches the BOLA final."),
            dict(year="2016", title="Banned, then Japan",
                 desc="Banned from entering the US for five years after a March arrest. Debuts in "
                      "DDT and wins the DNA Grand Prix and the KO-D tag title."),
            dict(year="2021", title="Impact signing",
                 desc="Wins the British J-Cup and Canadian titles, then signs with Impact on October 31."),
            dict(year="2022", title="X Division Champion",
                 desc="Wins Ultimate X at Slammiversary on June 19 and marries Veda Scott."),
            dict(year="2023", title="BOLA and BOSJ",
                 desc="Wins BOLA, tops his Best of the Super Juniors block, and beats Kevin Knight "
                      "for the All Star Jr. USA trophy."),
            dict(year="2024", title="Two more reigns",
                 desc="Wins the X Division title twice more and leaves TNA in November."),
            dict(year="2025", title="AEW",
                 desc="Debuts on March 12, forms JetSpeed with Kevin Knight, and debuts in CMLL."),
            dict(year="2026", title="Trios gold and a betrayal",
                 desc="Two trios reigns, a world title match with Darby Allin, Knight's attack, "
                      "and a 1-1 Continental Classic start."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents his record keeps returning to.",
        cards=[
            dict(name="Kevin Knight", slug="kevin-knight",
                 desc="Bailey beat him for the All Star Jr. USA trophy in 2023. They became JetSpeed "
                      "and won trios gold twice. Knight attacked him on May 27, 2026 and beat him "
                      "for the TNT title on June 3."),
            dict(name="Daniel Garcia",
                 desc="Bailey took the C4 title from him in 2021. Garcia beat him in the 2022 BOLA "
                      "final and in the 2023 PWG World title Iron Man match."),
            dict(name="Kazuchika Okada",
                 desc="Beat him for the Continental title at Double or Nothing 2025. Okada was part "
                      "of the Don Callis Family team that took the trios titles in March 2026."),
            dict(name="Josh Alexander",
                 desc="Their 2021 match led to the Impact signing, and their 2022 match was Impact's "
                      "Match of the Year."),
            dict(name="Will Ospreay",
                 desc="Their Bound for Glory 2023 match was Impact's Match of the Year. Ospreay "
                      "retained the AEW World title in the WrestleDream 2026 Clockwork Carnage match "
                      "Bailey was in."),
            dict(name="Kyle Fletcher",
                 desc="Bailey won a title shot at Redemption 2026 and called for Fletcher. Fletcher "
                      "kept the International title at Grand Slam Mexico."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="One documentary and a run of awards.",
        rows=[
            dict(when="2025", title="Keep It Kayfabe", kind="Film",
                 desc="A documentary that premiered at San Diego Comic-Con in July 2025."),
            dict(when="2022&ndash;23", title="Impact year-end awards", kind="Award",
                 desc="X Division Star of the Year twice and Match of the Year twice."),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Mike_Bailey_(wrestler)"),
        dict(k="Wrestling Inc", v="Knight joins the Don Callis Family, beats Bailey",
             href="https://www.wrestlinginc.com/2187196/kevin-knight-don-callis-family-retains-aew-tnt-title/"),
        dict(k="POST Wrestling", v="AEW Redemption 2026 results", href="https://www.postwrestling.com/?p=138557"),
        dict(k="TPWW", v="Continental Classic results through November 25",
             href="https://www.tpww.net/2026/11/aew-dynamite-thanksgiving-eve-2026-notes-updated-2026-continental-classic-standings-athena-appars-don-callis-tells-ilja-dragunov-he-wants-answer-on-him-joining-don-callis-family-mjf-vs-will-ospre/"),
        dict(k="Wrestling Attitude", v="Standings after November 26",
             href="https://www.wrestlingattitude.com/2026/11/continental-classic-2026-standings-collision-2.html"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/mike-bailey.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How is Mike Bailey doing in the 2026 Continental Classic?",
            a="He is <b>1-1 with 3 points</b> in the Gold League. He lost to Nick Wayne on November 18 "
              "and beat Orange Cassidy on November 25. After the November 26 Collision every Gold "
              "League entrant had 3 points.",
            q_ld="How is Speedball Mike Bailey doing in the 2026 AEW Continental Classic?",
            a_ld="As of November 30, 2026, Mike Bailey is 1-1 with 3 points in the Continental Classic "
                 "Gold League, after losing to Nick Wayne and beating Orange Cassidy. All six Gold "
                 "League wrestlers were tied on 3 points after the November 26 Collision."),
        dict(
            q="What is Mike Bailey's real name?",
            a="&Eacute;mile Charles Baillargeon-Laberge. He was born in Laval, Quebec on July 16, 1990.",
            q_ld="What is Speedball Mike Bailey's real name?",
            a_ld="Speedball Mike Bailey's legal name is Emile Charles Baillargeon-Laberge. He was born "
                 "on July 16, 1990 in Laval, Quebec, Canada."),
        dict(
            q="Why was Mike Bailey banned from the United States?",
            a="In March 2016 he was arrested trying to enter the US to work an Evolve show and was "
              "banned from entering the country for <b>five years</b>. He spent that period working "
              "in Japan for DDT and in Britain for RevPro.",
            q_ld="Why was Mike Bailey banned from entering the United States?",
            a_ld="Mike Bailey was arrested in March 2016 while trying to enter the United States for an "
                 "Evolve wrestling booking and was banned from entering the country for five years."),
        dict(
            q="How many times was Mike Bailey X Division Champion?",
            a="<b>Three.</b> He won it in Ultimate X at Slammiversary on June 19, 2022, from Mustafa "
              "Ali at Slammiversary 2024, and from Zachary Wentz at Victory Road on September 13, 2024. "
              "Moose ended the last reign on November 7, 2024.",
            q_ld="How many times was Mike Bailey TNA X Division Champion?",
            a_ld="Mike Bailey held the Impact and TNA X Division Championship three times, in 2022 and "
                 "twice in 2024."),
        dict(
            q="What happened between Mike Bailey and Kevin Knight?",
            a="They teamed as JetSpeed from 2025 and won the AEW World Trios Championship twice in "
              "2026. Knight attacked Bailey on the <b>May 27, 2026</b> Dynamite, joined the Don Callis "
              "Family, and beat him for the TNT title on June 3.",
            q_ld="What happened between Mike Bailey and Kevin Knight?",
            a_ld="Mike Bailey and Kevin Knight teamed as JetSpeed and won the AEW World Trios "
                 "Championship twice in 2026. Knight turned on Bailey in May 2026 and beat him for "
                 "the AEW TNT Championship on Dynamite on June 3, 2026."),
        dict(
            q="Has Mike Bailey challenged for the AEW World Championship?",
            a="Yes. He lost to Darby Allin for the AEW World Championship on May 20, 2026.",
            q_ld="Has Mike Bailey challenged for the AEW World Championship?",
            a_ld="Yes. Speedball Mike Bailey lost to Darby Allin in an AEW World Championship match on "
                 "May 20, 2026."),
        dict(
            q="When did Mike Bailey debut in AEW?",
            a="On Dynamite on <b>March 12, 2025</b>, winning his way into a four-way final for an "
              "International title shot. He lost to Kenny Omega at Dynasty that April.",
            q_ld="When did Speedball Mike Bailey debut in AEW?",
            a_ld="Speedball Mike Bailey debuted in AEW on Dynamite on March 12, 2025."),
        dict(
            q="Who is Mike Bailey married to?",
            a="Veda Scott. They were engaged in November 2020 and married in May 2022.",
            q_ld="Who is Mike Bailey married to?",
            a_ld="Mike Bailey is married to Veda Scott. They married in May 2022."),
        dict(
            q="Did Mike Bailey win the Battle of Los Angeles?",
            a="Yes, in 2023. He was runner-up in 2015 and lost the 2022 final to Daniel Garcia.",
            q_ld="Did Mike Bailey win PWG's Battle of Los Angeles?",
            a_ld="Yes. Mike Bailey won PWG's Battle of Los Angeles in 2023, after finishing runner-up "
                 "in 2015 and 2022."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="&Eacute;mile Charles Baillargeon-Laberge"),
        dict(label="Born", value="July 16, 1990", sub="Laval, Quebec, Canada &middot; age 36"),
        dict(label="Height", value="5&#8242;8&#8243;", sub="173 cm, billed"),
        dict(label="Weight", value="174 lb", sub="79 kg, billed"),
        dict(label="Trained by", value="Fred La Merveille &middot; Lex Lerman"),
        dict(label="Debut", value="January 6, 2006", sub="as Mike Sydal, FLQ house show"),
        dict(label="AEW debut", value="March 12, 2025", sub="Dynamite"),
        dict(label="Last match", value="November 25, 2026", sub="W, Orange Cassidy, Continental Classic"),
        dict(label="Spouse", value="Veda Scott", sub="married May 2022"),
        dict(label="Pronouns", value="he/him &middot; they/them", sub="per Wikipedia"),
        dict(label="Also known as", value="Mike Sydal &middot; Speedball &middot; Kitsune"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1990-07-16",
    bornplace="Laval, Quebec, Canada",
    nationality="Canada",
    height_cm=173,
    weight_kg=79,
    ld=dict(
        alternateName=["Speedball Mike Bailey", "Emile Charles Baillargeon-Laberge", "Mike Sydal",
                       "Speedball", "Kitsune"],
        award=["AEW World Trios Championship (2 reigns, 2026)",
               "TNA / Impact X Division Championship (3 reigns, 2022-2024)",
               "PWG Battle of Los Angeles (2023)",
               "IWS World Heavyweight Championship (2 reigns)",
               "C4 Championship (2 reigns)",
               "DDT KO-D Tag Team Championship (2 reigns)",
               "Impact X Division Star of the Year (2022, 2023)"],
        knowsAbout=["Professional wrestling", "All Elite Wrestling", "TNA Wrestling", "DDT Pro-Wrestling"],
        description="Speedball Mike Bailey is a Canadian professional wrestler from Laval, Quebec, "
                    "signed to All Elite Wrestling. He is a three-time TNA X Division Champion, a "
                    "two-time AEW World Trios Champion, and the 2023 winner of PWG's Battle of Los "
                    "Angeles.",
        sameAs=["https://en.wikipedia.org/wiki/Mike_Bailey_(wrestler)"],
    ),
)
