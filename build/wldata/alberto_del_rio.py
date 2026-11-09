# -*- coding: utf-8 -*-
"""Alberto Del Rio - dossier data.

Compiled November 9, 2026, FROM data/alberto-del-rio.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: as of 2026-11-09 he is not signed to WWE, AAA
or TNA. AAA exiled him after the El Mesias loss on July 25, 2025. Cronica
(September 30, 2026) reports him free and working Mexican independent shows.
The most recent dated match found is a WWC win on January 24, 2026 (single
source, flagged in the .md). He lost a celebrity boxing bout on March 15, 2026.

Legal matters are stated once, in neutral sentences, with only the sourced
outcome: the 2020 San Antonio charges were dismissed in December 2021, and the
April 2026 San Luis Potosi case was conditionally suspended on April 11, 2026.

Sections and deliberate omissions:
  * Slot 5 is "before" (lucha family, amateur career, Japan, CMLL), the focus of
    this page. The League of Nations has no page and is covered in prose.
  * Slot 10 is "mma" with h2 "MMA Record": 15 pro fights, the full Sherdog
    ledger (9-6). He never fought in the UFC; he was a UFC Spanish-language
    commentator from 2022.
  * No Signature section: no sourced star ratings were gathered this pass.
  * No walk-out theme band: entrance theme credit not verified.
  * No x_url / ig_url: handles not verified, omitted rather than guessed.
  * No career win-loss total: none verified. record.total is the honest row count.
  * Some 2014 PPV rows (Elimination Chamber vs Batista, the Money in the Bank
    title ladder) and the opponent in his 2007 CMLL title win are left out: the
    web budget ran out before a date or name could be sourced.
  * World-title count "4" is WWE's own count (2 WWE + 2 World Heavyweight).
    CMLL, AAA Mega and GFW world titles are listed separately and explained.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- WWE, first run (2010-2014)
    dict(result="W", date="2010-08-20", promo="WWE", landmark=True,
         event="SmackDown", opponent="Rey Mysterio",
         stip="Singles. In-ring TV debut, won by cross armbreaker", title=""),
    dict(result="W", date="2011-01-30", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 40-man Rumble field",
         stip="Royal Rumble match. Last eliminated Santino Marella", title="Royal Rumble"),
    dict(result="L", date="2011-04-03", promo="WWE", landmark=True,
         event="WrestleMania XXVII", opponent="Edge",
         stip="Singles. His Rumble title shot", title="World Heavyweight Championship"),
    dict(result="L", date="2011-05-01", promo="WWE", type="tag",
         event="Extreme Rules", opponent="Christian",
         stip="Ladder match for the title Edge vacated", title="World Heavyweight Championship"),
    dict(result="W", date="2011-07-17", promo="WWE", type="tag", landmark=True,
         event="Money in the Bank", opponent="Raw MITB field (The Miz, Kofi Kingston, Rey Mysterio and five more)",
         stip="Raw Money in the Bank ladder match", title="Money in the Bank contract"),
    dict(result="W", date="2011-08-14", promo="WWE", landmark=True,
         event="SummerSlam", opponent="CM Punk",
         stip="Money in the Bank cash-in after Kevin Nash attacked Punk. First Mexican-born WWE Champion",
         title="WWE Championship"),
    dict(result="W", date="2011-08-15", promo="WWE",
         event="Raw", opponent="Rey Mysterio",
         stip="Singles. First defense", title="WWE Championship"),
    dict(result="L", date="2011-09-18", promo="WWE", landmark=True,
         event="Night of Champions", opponent="John Cena",
         stip="Singles. Ended a 35-day reign", title="WWE Championship"),
    dict(result="W", date="2011-10-02", promo="WWE", type="tag", landmark=True,
         event="Hell in a Cell", opponent="John Cena & CM Punk",
         stip="Triple threat inside Hell in a Cell. Second WWE title", title="WWE Championship"),
    dict(result="W", date="2011-10-23", promo="WWE",
         event="Vengeance", opponent="John Cena",
         stip="Last Man Standing", title="WWE Championship"),
    dict(result="L", date="2011-11-20", promo="WWE", landmark=True,
         event="Survivor Series", opponent="CM Punk",
         stip="Singles. Ended a 49-day reign", title="WWE Championship"),
    dict(result="L", date="2011-12-18", promo="WWE", type="tag",
         event="TLC", opponent="CM Punk & The Miz",
         stip="Triple threat Tables, Ladders and Chairs", title="WWE Championship"),
    dict(result="L", date="2012-05-20", promo="WWE", type="tag",
         event="Over the Limit", opponent="Sheamus, Chris Jericho & Randy Orton",
         stip="Fatal four-way. Sheamus retained", title="World Heavyweight Championship"),
    dict(result="L", date="2012-07-15", promo="WWE",
         event="Money in the Bank", opponent="Sheamus",
         stip="Singles", title="World Heavyweight Championship"),
    dict(result="L", date="2012-08-19", promo="WWE",
         event="SummerSlam", opponent="Sheamus",
         stip="Singles. The referee missed his foot on the rope", title="World Heavyweight Championship"),
    dict(result="L", date="2012-09-16", promo="WWE",
         event="Night of Champions", opponent="Sheamus",
         stip="Singles. Brogue Kick", title="World Heavyweight Championship"),
    dict(result="L", date="2012-10-28", promo="WWE",
         event="Hell in a Cell", opponent="Randy Orton",
         stip="Singles", title=""),
    dict(result="W", date="2012-11-18", promo="WWE", type="tag",
         event="Survivor Series", opponent="Five-on-five elimination",
         stip="His team won; Orton eliminated him", title=""),
    dict(result="W", date="2013-01-11", promo="WWE", landmark=True,
         event="SmackDown", opponent="Big Show",
         stip="Last Man Standing. First world heavyweight title", title="World Heavyweight Championship"),
    dict(result="W", date="2013-01-27", promo="WWE",
         event="Royal Rumble", opponent="Big Show",
         stip="Last Man Standing", title="World Heavyweight Championship"),
    dict(result="W", date="2013-02-17", promo="WWE",
         event="Elimination Chamber", opponent="Big Show",
         stip="Singles. Cross armbreaker", title="World Heavyweight Championship"),
    dict(result="W", date="2013-04-07", promo="WWE", landmark=True,
         event="WrestleMania 29", opponent="Jack Swagger",
         stip="Singles. Won by submission", title="World Heavyweight Championship"),
    dict(result="L", date="2013-04-08", promo="WWE", landmark=True,
         event="Raw", opponent="Dolph Ziggler",
         stip="Money in the Bank cash-in, the night after WrestleMania", title="World Heavyweight Championship"),
    dict(result="W", date="2013-05-19", promo="WWE",
         event="Extreme Rules", opponent="Jack Swagger",
         stip="I Quit match", title=""),
    dict(result="W", date="2013-06-16", promo="WWE", landmark=True,
         event="Payback", opponent="Dolph Ziggler",
         stip="Singles. Second world heavyweight title", title="World Heavyweight Championship"),
    dict(result="W", date="2013-07-14", promo="WWE",
         event="Money in the Bank", opponent="Dolph Ziggler",
         stip="Won by disqualification after AJ Lee's belt shot", title="World Heavyweight Championship"),
    dict(result="W", date="2013-08-18", promo="WWE",
         event="SummerSlam", opponent="Christian",
         stip="Singles", title="World Heavyweight Championship"),
    dict(result="L", date="2013-09-15", promo="WWE",
         event="Night of Champions", opponent="Rob Van Dam",
         stip="Lost by disqualification; kept the title", title="World Heavyweight Championship"),
    dict(result="W", date="2013-10-06", promo="WWE",
         event="Battleground", opponent="Rob Van Dam",
         stip="Hardcore match", title="World Heavyweight Championship"),
    dict(result="L", date="2013-10-27", promo="WWE", landmark=True,
         event="Hell in a Cell", opponent="John Cena",
         stip="Singles. Ended a 133-day reign", title="World Heavyweight Championship"),
    dict(result="L", date="2013-11-24", promo="WWE",
         event="Survivor Series", opponent="John Cena",
         stip="Singles rematch", title="World Heavyweight Championship"),
    dict(result="L", date="2014-01-26", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The Rumble field",
         stip="Entrant 27; eliminated by Batista", title=""),
    dict(result="L", date="2014-04-06", promo="WWE", type="tag",
         event="WrestleMania XXX", opponent="The battle royal field",
         stip="Andre the Giant Memorial Battle Royal; eliminated by Sheamus", title=""),
    dict(result="L", date="2014-07-08", promo="WWE",
         event="Main Event", opponent="Sheamus",
         stip="Last Man Standing", title="WWE United States Championship"),
    # ---- Away from WWE (2014-2015)
    dict(result="W", date="2014-11-01", promo="IND",
         event="Wrestle-1, Japan", opponent="Masakatsu Funaki",
         stip="Singles. Wrestle-1 debut, as Alberto", title=""),
    dict(result="W", date="2014-12-07", promo="AAA", landmark=True,
         event="Guerra de Titanes", opponent="El Texano Jr.",
         stip="Singles. First Mega title", title="AAA Mega Championship"),
    dict(result="W", date="2015-01-03", promo="ROH",
         event="Ring of Honor", opponent="Christopher Daniels",
         stip="Singles. ROH debut", title=""),
    dict(result="L", date="2015-03-01", promo="ROH",
         event="Ring of Honor", opponent="Jay Lethal",
         stip="Singles", title="ROH World Television Championship"),
    dict(result="W", date="2015-05-24", promo="AAA", type="tag", landmark=True,
         event="Lucha Libre World Cup", opponent="The tournament field",
         stip="Trios, with Myzteziz and Rey Mysterio Jr. Won the cup", title="Lucha Libre World Cup"),
    dict(result="W", date="2015-08-09", promo="AAA", landmark=True,
         event="Triplemania XXIII", opponent="Brian Cage",
         stip="Hair vs. hair", title=""),
    # ---- WWE return (2015-2016)
    dict(result="W", date="2015-10-25", promo="WWE", landmark=True,
         event="Hell in a Cell", opponent="John Cena",
         stip="Singles. WWE return, with Zeb Colter",
         title="WWE United States Championship"),
    dict(result="L", date="2015-11-22", promo="WWE",
         event="Survivor Series", opponent="Roman Reigns",
         stip="Tournament semifinal", title="WWE World Heavyweight Championship"),
    dict(result="L", date="2016-01-11", promo="WWE",
         event="Raw", opponent="Kalisto",
         stip="Singles", title="WWE United States Championship"),
    dict(result="W", date="2016-01-14", promo="WWE",
         event="SmackDown", opponent="Kalisto",
         stip="Singles. Second US title", title="WWE United States Championship"),
    dict(result="L", date="2016-01-24", promo="WWE",
         event="Royal Rumble", opponent="Kalisto",
         stip="Singles", title="WWE United States Championship"),
    dict(result="W", date="2016-04-03", promo="WWE", type="tag",
         event="WrestleMania 32", opponent="The New Day",
         stip="Six-man, League of Nations with Sheamus and Rusev; Sheamus pinned Xavier Woods", title=""),
    dict(result="L", date="2016-08-16", promo="WWE", landmark=True,
         event="SmackDown Live", opponent="John Cena",
         stip="Singles. Last WWE match", title=""),
    # ---- Impact / GFW (2017)
    dict(result="W", date="2017-05-11", promo="TNA", landmark=True,
         event="Impact Wrestling", opponent="Magnus",
         stip="Singles", title="GFW Global Championship"),
    dict(result="W", date="2017-07-02", promo="TNA", landmark=True,
         event="Slammiversary XV", opponent="Bobby Lashley",
         stip="Title unification, 18:05, with Dos Caras in his corner",
         title="Unified GFW World Heavyweight Championship"),
    # ---- AAA again (2024-2025)
    dict(result="L", date="2024-04-27", promo="AAA",
         event="Triplemania XXXII, Monterrey", opponent="Nic Nemeth",
         stip="Singles for the vacant title", title="AAA Mega Championship"),
    dict(result="W", date="2024-08-17", promo="AAA", landmark=True,
         event="Triplemania XXXII, Mexico City", opponent="Nic Nemeth",
         stip="Singles. JBL was in Nemeth's corner; second Mega title", title="AAA Mega Championship"),
    dict(result="L", date="2025-05-31", promo="AAA", landmark=True,
         event="AAA Alianzas", opponent="El Hijo del Vikingo",
         stip="Singles. Ended a 287-day reign", title="AAA Mega Championship"),
    dict(result="L", date="2025-06-15", promo="AAA",
         event="Triplemania Regia", opponent="El Hijo del Vikingo",
         stip="Steel cage, the trilogy match", title="AAA Mega Championship"),
    dict(result="L", date="2025-07-25", promo="AAA", landmark=True,
         event="AAA Alianzas", opponent="El Mesias",
         stip="Loser leaves AAA. Exiled from the promotion", title=""),
    # ---- Independents (2026)
    dict(result="W", date="2026-01-24", promo="IND",
         event="WWC Euphoria, Puerto Rico", opponent="Gilbert",
         stip="Singles. Most recent dated match found (single source)", title=""),
]

DATA = dict(
    slug="alberto-del-rio",
    name="Alberto Del Rio",
    realname="Jose Alberto Rodriguez Chucuan",
    epithet="El Patron",
    hook="Record, Titles & MMA",
    art="alberto-del-rio",

    meta_desc=("Alberto Del Rio: son of Dos Caras, nephew of Mil Mascaras, 2011 Royal Rumble and "
               "Money in the Bank winner, four-time WWE world champion, AAA Mega and GFW champion, "
               "and a 9-6 MMA fighter. The sourced record."),
    og_desc=("El Patron: lucha royalty, Pride veteran, 2011 Rumble winner, two WWE titles, two "
             "World Heavyweight titles, two AAA Mega titles and the 2017 GFW unification."),
    tw_desc="Alberto Del Rio: 4 WWE world titles, 2 AAA Mega titles, 9-6 in MMA. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2000",
    height_imp="6&#8242;5&#8243;",
    weight_lb="239",
    world_titles="4",
    vitals_tagline="El Patron",
    support_note="Profiles &middot; Records",
    sp_items=[
        dict(ic="WWE", title="WWE Alumni Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/alberto-del-rio"),
        dict(ic="MMA", title="Sherdog Fight Record", sub="9-6, all 15 bouts", tag="Read",
             href="https://www.sherdog.com/fighter/Alberto-Rodriguez-2269"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Alberto_Del_Rio"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Son of Dos Caras &middot; Pride veteran &middot; 2011 Royal Rumble winner &middot; WWE, AAA and GFW gold",
    hero_tag="San Luis Potosi, Mexico &middot; <em>Dos Caras Jr. 2000&ndash;2009, WWE 2010&ndash;2014 and "
             "2015&ndash;2016, Alberto El Patron in AAA and Impact</em>",
    now_label="NOW",
    now_bold="Mexican independents",
    now_tail=(" &middot; exiled from AAA in July 2025; working independent shows in Mexico as of "
              "September 2026"),
    hstats=[
        dict(value="4",   x=True,  label="WWE World Titles"),
        dict(value="2",   x=True,  label="AAA Mega Titles"),
        dict(value="287", x=False, label="Day AAA Mega Reign"),
        dict(value="9",   x=False, label="Pro MMA Wins"),
    ],
    ghost_link="From Dos Caras Jr. to WWE Champion in 2011",
    vlabel="Est. 2000 &middot; San Luis Potosi, Mexico",
    mono="AR",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Alberto Del Rio</b> was born Jose Alberto Rodriguez on May 25, 1977 in San Luis "
        "Potosi, Mexico, into one of lucha libre's best-known families. His father is Dos Caras. "
        "His uncles are Mil Mascaras and Sicodelico Sr. Before he wrestled for money he was a "
        "Greco-Roman wrestler who medaled at the 1997 World Junior Championships and won at the "
        "Central American and Caribbean Games. He was on track for the 2000 Olympics, but Mexico "
        "sent no wrestling team to Sydney.",

        "He debuted in 2000 under a mask as Dos Caras Jr., saving his father at an AAA show. "
        "Japan came next: Battlarts, Zero1, All Japan and Hustle, where he also worked as Hustle "
        "Kamen Gold. In CMLL he won La Copa Junior in 2006 and the CMLL World Heavyweight "
        "Championship on July 8, 2007, holding it 533 days. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">533</span>'
        '<span class="pull-cap">days as CMLL World Heavyweight Champion, from July 8, 2007</span></span>'
        "WWE signed him on June 17, 2009. The deal let him keep the rights to his name, mask and "
        "image.",

        "WWE unmasked him as Alberto Del Rio, a rich aristocrat with a ring announcer and a "
        "luxury car. He beat Rey Mysterio with the cross armbreaker in his first TV match on "
        "August 20, 2010. Five months later he won the 40-man Royal Rumble on January 30, 2011. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2011</span>'
        '<span class="pull-cap">Royal Rumble and Raw Money in the Bank winner in the same year</span></span>'
        "He lost to Edge at WrestleMania XXVII, then won Raw's Money in the Bank ladder match and "
        "cashed it in on CM Punk at SummerSlam on August 14, 2011. That made him the first "
        "Mexican-born WWE Champion. He won the title twice that fall and the World Heavyweight "
        "Championship twice in 2013, which WWE counts as four world titles.",

        "One point needs care. He fought professional MMA, but never in the UFC. As Dos Caras Jr. "
        "he went 9&ndash;6 per Sherdog, mostly in Japan's DEEP and in Pride, where Mirko Cro Cop "
        "knocked him out in 46 seconds in 2003. His last fight was a loss to Tito Ortiz in "
        "Combate Americas in December 2019. His only UFC job was in the broadcast booth, as a "
        "Spanish-language commentator from March 2022.",

        "WWE released him on August 7, 2014 for unprofessional conduct after a backstage "
        "altercation with an employee. As Alberto El Patron he won the AAA Mega Championship "
        "that December and the 2015 Lucha Libre World Cup with Myzteziz and Rey Mysterio Jr. He "
        "returned to WWE at Hell in a Cell on October 25, 2015, took the United States title "
        "from John Cena, and joined the League of Nations. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Jul 2, 2017</span>'
        '<span class="pull-cap">beat Bobby Lashley at Slammiversary XV to unify the Impact and GFW world titles</span></span>'
        "He left again in September 2016. In Impact he won the GFW Global Championship and beat "
        "Bobby Lashley at Slammiversary XV on July 2, 2017 to unify the world titles. Impact "
        "suspended him that July and stripped him of the title on August 14.",

        "The last AAA run brought a second Mega Championship, won from Nic Nemeth at "
        "Triplemania XXXII on August 17, 2024 and lost to El Hijo del Vikingo after 287 days. "
        "On July 25, 2025 he lost to El Mesias and was exiled from AAA. He lost a celebrity "
        "boxing bout to Chuy Almada in March 2026. He was arrested in San Antonio in May 2020, "
        "and those charges were dismissed in December 2021. He was arrested in San Luis Potosi "
        "in April 2026 on a family-violence complaint and released on April 11 after a judge "
        "conditionally suspended the case. As of November 9, 2026 he works Mexican independent "
        "shows.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["WWE", "AAA", "TNA", "ROH", "IND"],
        promo_labels={"WWE": "WWE", "AAA": "AAA", "TNA": "Impact / GFW", "ROH": "ROH",
                      "IND": "Independents"},
        stats=[
            ("2&times;", "WWE Championships"),
            ("2&times;", "World Heavyweight titles"),
            ("2&times;", "US titles"),
            ("2&times;", "AAA Mega titles"),
            ("133",      "Longest WWE world reign (days)"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row is sourced in the research file, from his 2010 SmackDown debut to a "
              "WWC win in January 2026. It is a documented subset, not a career count, and no "
              "career win&ndash;loss total is printed because none was verified. His early "
              "masked years in AAA, Japan and CMLL are in Before WWE, and his MMA fights have "
              "their own table further down. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("4",   "WWE world titles"),
            ("133", "Longest WWE world reign (days)"),
            ("5",   "Promotions with a top title"),
            ("2011", "Rumble and MITB winner"),
        ],
        lead=("WWE counts four world titles. He also held the top titles of CMLL, AAA, GFW and "
              "WWL, listed separately below."),
        rows=[
            dict(ic="W", name="WWE Championship", count="2",
                 sub="August 14, 2011, SummerSlam, Money in the Bank cash-in on CM Punk &middot; "
                     "lost to John Cena at Night of Champions on September 18 (35 days) &middot; "
                     "October 2, 2011, won it back inside Hell in a Cell over Cena and Punk "
                     "&middot; lost to Punk at Survivor Series on November 20 (49 days)"),
            dict(ic="WH", name="World Heavyweight Championship", count="2",
                 sub="January 11, 2013, SmackDown, beat Big Show in a Last Man Standing match "
                     "&middot; lost to Dolph Ziggler's cash-in on April 8, 2013 &middot; June 16, "
                     "2013, beat Ziggler at Payback &middot; lost to John Cena at Hell in a Cell "
                     "on October 27, 2013 after <b>133 days</b>. See the "
                     '<a href="/titles/world-heavyweight-championship/">World Heavyweight '
                     "Championship</a> page"),
            dict(ic="US", name="WWE United States Championship", count="2",
                 sub="October 25, 2015, beat John Cena at Hell in a Cell &middot; lost to Kalisto "
                     "on January 11, 2016, won it back three nights later, lost it to Kalisto at "
                     'the Royal Rumble on January 24. See the <a href="/titles/united-states-'
                     'championship/">United States Championship</a> page'),
            dict(ic="M", name="AAA Mega Championship", count="2",
                 sub="December 7, 2014, beat El Texano Jr. at Guerra de Titanes, stripped November "
                     "9, 2015 &middot; August 17, 2024, beat Nic Nemeth at Triplemania XXXII in "
                     "Mexico City &middot; lost to El Hijo del Vikingo on May 31, 2025 after "
                     "<b>287 days</b>"),
            dict(ic="G", name="GFW Global and Unified GFW World Heavyweight Championships", count="2",
                 sub="May 11, 2017, beat Magnus for the Global title &middot; July 2, 2017, beat "
                     "Bobby Lashley at Slammiversary XV to unify it with the Impact World "
                     "Heavyweight title &middot; stripped August 14, 2017. The lineage continues as "
                     'the <a href="/titles/tna-world-championship/">TNA World Championship</a>'),
            dict(ic="C", name="CMLL World Heavyweight Championship", count="1",
                 sub="July 8, 2007, on his third try &middot; four defenses &middot; lost to "
                     "Ultimo Guerrero after 533 days"),
            dict(ic="WL", name="WWL World Heavyweight Championship", count="1",
                 sub="Won January 2015, vacated September 19, 2015"),
            dict(ic="&#9733;", name="Royal Rumble and Money in the Bank, 2011", count="2",
                 sub="Won the 40-man Royal Rumble on January 30, 2011 and Raw's Money in the "
                     "Bank ladder match on July 17, 2011. Also on the winning Team SmackDown at "
                     "Bragging Rights 2010"),
            dict(ic="&#9733;", name="Lucha Libre World Cup and La Copa Junior", count="2",
                 sub="2015 World Cup with Myzteziz and Rey Mysterio Jr. &middot; CMLL La Copa "
                     "Junior, March 31, 2006"),
        ],
    ),

    # ---------------------------------------------------------------- 05 before WWE
    slot5=dict(
        id="before",
        lead="A lucha family, a Greco-Roman wrestling room, and nine years under a mask.",
        cards=[
            dict(era="The family",
                 name="Son of Dos Caras",
                 members="Father Dos Caras &middot; uncles Mil Mascaras and Sicodelico Sr. &middot; brother El Hijo de Dos Caras",
                 desc="WWE's own bio opens with his father. His brother Guillermo was signed by "
                      "WWE in 2012 as Memo Montenegro. Dos Caras stood in his corner when he "
                      "unified the GFW titles in 2017."),
            dict(era="1990s&ndash;2000",
                 name="Greco-Roman amateur",
                 members="Trained under Leonel Kolesni and Juan Fernandez",
                 desc="A medal at the 1997 World Junior Championships, three wins at the Central "
                      "American and Caribbean Games and a Pan American Games medal. Mexico sent "
                      "no wrestling team to the 2000 Olympics."),
            dict(era="2000&ndash;2004",
                 name="Dos Caras Jr. in AAA and Japan",
                 members="AAA &middot; Battlarts &middot; Zero1 &middot; All Japan &middot; Hustle",
                 desc="Debuted masked in AAA in 2000. In Japan he wrestled for Battlarts, Zero1 "
                      "and All Japan, and in Hustle as Hustle Kamen Gold, while fighting MMA in "
                      "DEEP and Pride."),
            dict(era="2005&ndash;2009",
                 name="CMLL heavyweight champion",
                 members="Consejo Mundial de Lucha Libre",
                 desc="Won La Copa Junior on March 31, 2006 and the CMLL World Heavyweight "
                      "Championship on July 8, 2007, holding it 533 days. He turned rudo on April "
                      "11, 2009, two months before WWE signed him."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four names. The surname on his birth certificate is the only one he never used.",
        cards=[
            dict(mono="DC", era="2000&ndash;2009", name="Dos Caras Jr.",
                 desc="The masked second generation, in AAA, Japan and CMLL, and the name on his "
                      "MMA record."),
            dict(mono="HK", era="Hustle &middot; to 2004", name="Hustle Kamen Gold",
                 desc="A masked character in the Japanese promotion Hustle, which he used until "
                      "October 2004."),
            dict(mono="AD", era="WWE &middot; 2010&ndash;2016", name="Alberto Del Rio",
                 desc="The unmasked aristocrat, later El Presidente. WWE's bio calls him the "
                      "Essence of Excellence. Cross armbreaker finish."),
            dict(mono="EP", era="AAA, Impact &middot; 2014&ndash;", name="Alberto El Patron",
                 desc="The name he has used outside WWE since 2014, in AAA, ROH, Lucha "
                      "Underground, Impact and on the independents. In Wrestle-1 he was billed "
                      "simply as Alberto."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Amateur mat, masked lucha, Japan, CMLL, WWE twice, AAA twice, Impact, and the independents.",
        rows=[
            dict(year="1997", title="World Junior medal",
                 desc="Medals at the Greco-Roman World Junior Championships in the Czech Republic."),
            dict(year="2000", title="Dos Caras Jr. debuts",
                 desc="Debuts in AAA under a mask, saving his father. Mexico sends no wrestlers "
                      "to the Sydney Olympics that year."),
            dict(year="2001&ndash;04", title="Japan and MMA",
                 desc="Wrestles for Battlarts, Zero1, All Japan and Hustle. Starts 2-0 in DEEP in "
                      "2001 and 2002, and loses to Mirko Cro Cop at Pride Bushido 1 in 2003."),
            dict(year="2006&ndash;07", title="CMLL",
                 desc="Wins La Copa Junior on March 31, 2006 and the CMLL World Heavyweight "
                      "Championship on July 8, 2007."),
            dict(year="2009", title="Signs with WWE",
                 desc="Turns rudo in CMLL in April and signs a three-year WWE deal on June 17."),
            dict(year="2010", title="Alberto Del Rio",
                 desc="Debuts on SmackDown on August 20 by beating Rey Mysterio with the cross "
                      "armbreaker."),
            dict(year="2011", title="Rumble, briefcase, WWE Champion",
                 desc="Wins the Royal Rumble, loses to Edge at WrestleMania XXVII, wins Money in "
                      "the Bank, and cashes in on CM Punk at SummerSlam. Holds the WWE title twice."),
            dict(year="2012", title="Chasing Sheamus",
                 desc="Challenges Sheamus for the World Heavyweight title four times, including "
                      "SummerSlam and Night of Champions."),
            dict(year="2013", title="World Heavyweight Champion",
                 desc="Beats Big Show on January 11, loses to Ziggler's cash-in on April 8, wins "
                      "it back at Payback, and loses to John Cena at Hell in a Cell."),
            dict(year="2014", title="Released, then AAA",
                 desc="WWE releases him on August 7. He returns to AAA at Triplemania XXII and "
                      "wins the Mega title on December 7."),
            dict(year="2015", title="World Cup and WWE return",
                 desc="Wins the Lucha Libre World Cup, beats Brian Cage in a hair match, and "
                      "returns to WWE at Hell in a Cell to beat Cena for the US title."),
            dict(year="2016", title="League of Nations, then gone",
                 desc="Wins at WrestleMania 32 with Sheamus and Rusev. WWE announces his release "
                      "on September 9."),
            dict(year="2017", title="GFW world champion",
                 desc="Wins the GFW Global title in May and unifies it with the Impact title by "
                      "beating Bobby Lashley at Slammiversary XV. Stripped in August."),
            dict(year="2019", title="Last MMA fight",
                 desc="Co-founds Nacion Lucha Libre with Chavo Guerrero Jr. and loses to Tito "
                      "Ortiz in Combate Americas on December 7."),
            dict(year="2022", title="UFC broadcast booth",
                 desc="Debuts as a UFC Spanish-language commentator on March 19."),
            dict(year="2024", title="Second AAA Mega title",
                 desc="Loses the vacant-title match to Nic Nemeth in April, then beats him for "
                      "the belt in Mexico City on August 17."),
            dict(year="2025", title="Exiled from AAA",
                 desc="Loses the Mega title to El Hijo del Vikingo on May 31, then loses to El "
                      "Mesias on July 25 and leaves AAA."),
            dict(year="2026", title="Boxing and the independents",
                 desc="Wins at WWC in January, loses a boxing bout to Chuy Almada in March, and "
                      "works independent shows in Mexico."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents his record keeps returning to.",
        cards=[
            dict(name="John Cena",
                 desc="They traded the WWE title in 2011, Cena took his World Heavyweight title in "
                      "2013, Del Rio took Cena's US title in 2015, and Cena beat him in his last "
                      "WWE match in 2016."),
            dict(name="CM Punk",
                 desc="Del Rio cashed in on him at SummerSlam 2011 and lost the title to him at "
                      "Survivor Series that November."),
            dict(name="Sheamus",
                 desc="Four World Heavyweight title losses to him in 2012. Three years later they "
                      "were partners in the League of Nations."),
            dict(name="Big Show",
                 desc="Three straight wins in early 2013, two of them Last Man Standing matches, "
                      "for and with the World Heavyweight title."),
            dict(name="Dolph Ziggler",
                 desc="Ziggler cashed in on him the night after WrestleMania 29. Del Rio took the "
                      "belt back at Payback. As Nic Nemeth, they split two AAA Mega title matches "
                      "in 2024."),
            dict(name="Rey Mysterio",
                 desc="His first WWE TV opponent in 2010 and his first WWE title defense in 2011. "
                      "Partners in the 2015 Lucha Libre World Cup."),
            dict(name="El Hijo del Vikingo",
                 desc="Took the Mega title from him on May 31, 2025 and beat him again in a "
                      "steel cage at Triplemania Regia."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Outside the Ring",
        lead="Promotion offices, a broadcast booth, reality TV and a boxing ring.",
        rows=[
            dict(when="2016&ndash;17", title="Combate Americas president", kind="MMA",
                 desc="Named president of the Hispanic MMA promotion on October 11, 2016, a "
                      "figurehead role. He stepped down on July 20, 2017."),
            dict(when="2016&ndash;17", title="La Cantinita", kind="Business",
                 desc="A restaurant in San Antonio, opened in 2016 and closed in November 2017."),
            dict(when="2019", title="Nacion Lucha Libre", kind="Promotion",
                 desc="Co-founded with Chavo Guerrero Jr."),
            dict(when="2022&ndash;", title="UFC Spanish commentary", kind="TV",
                 desc="Debuted on the Spanish-language call of UFC Fight Night: Volkov vs. "
                      "Aspinall on March 19, 2022."),
            dict(when="Before 2026", title="La Granja VIP", kind="TV",
                 desc="A contestant on TV Azteca's reality series."),
            dict(when="2026", title="Ring Royale", kind="Boxing",
                 desc="Lost to influencer Chuy Almada on March 15, 2026. A brawl between both "
                      "teams broke out in the second round."),
        ],
    ),

    # ---------------------------------------------------------------- 10 mma
    slot10=dict(
        id="mma",
        h2="MMA Record",
        lead=("Fifteen professional fights, 2001&ndash;2019, per Sherdog: 9 wins (3 KO/TKO, 6 "
              "submissions) and 6 losses. None were in the UFC. He fought in DEEP and Pride in "
              "Japan, on Mexican and Spanish cards, and once in Combate Americas."),
        stats=[
            ("9&ndash;6", "Pro record"),
            ("9", "Finishes"),
            ("2", "Pride fights"),
            ("0", "UFC fights"),
        ],
        rows=[
            dict(result="W", date="2001-08-18", event="DEEP 2nd Impact", opponent="Kengo Watanabe",
                 method="TKO (broken arm), R1 0:50", notes="Debut"),
            dict(result="L", date="2002-03-30", event="DEEP 4th Impact", opponent="Kengo Watanabe",
                 method="Submission (rear-naked choke), R2 3:52", notes="Rematch"),
            dict(result="W", date="2002-09-07", event="DEEP 6th Impact", opponent="Tatsuaki Nakano",
                 method="Submission (rear-naked choke), R1 4:05", notes=""),
            dict(result="L", date="2003-05-05", event="DEEP 9th Impact", opponent="Hiroyuki Ito",
                 method="DQ (grabbing the ropes), R1 3:21", notes=""),
            dict(result="W", date="2003-09-15", event="DEEP 12th Impact", opponent="Brad Kohler",
                 method="TKO (shoulder injury), R1 1:25", notes=""),
            dict(result="L", date="2003-10-05", event="Pride Bushido 1", opponent="Mirko Cro Cop",
                 method="KO (head kick), R1 0:46", notes="Pride debut"),
            dict(result="L", date="2004-02-01", event="Pride 27", opponent="Kazuhiro Nakamura",
                 method="Decision (unanimous), R3", notes=""),
            dict(result="W", date="2006-05-27", event="Vale Tudo Fighters Mexico", opponent="George Kiriakou",
                 method="Submission (rear-naked choke), R1 4:00", notes="Date per Sherdog"),
            dict(result="W", date="2007-10-13", event="MMA Xtreme 14", opponent="Joao Tua",
                 method="Submission (guillotine), R1 2:41", notes=""),
            dict(result="W", date="2007-12-15", event="MMA Xtreme 17", opponent="Hato Kiyoshi",
                 method="Submission (rear-naked choke), R2 2:31", notes=""),
            dict(result="W", date="2008-12-15", event="Berkman MMA Promotions 1", opponent="Ignacio Laguna",
                 method="Submission (rear-naked choke), R2 2:36", notes=""),
            dict(result="W", date="2009-12-26", event="Cage of Combat 1", opponent="Toshiyuki Moriya",
                 method="Submission (neck crank), R1 3:17", notes="While signed to WWE"),
            dict(result="W", date="2010-02-13", event="Cage of Combat 3", opponent="Arthur Bart",
                 method="KO (head kick), R1 3:51", notes="Torreon"),
            dict(result="L", date="2010-02-27", event="Cage of Combat 4", opponent="Mamoru Yamamoto",
                 method="TKO (punches), R2 2:47", notes="Madrid"),
            dict(result="L", date="2019-12-07", event="Combate Americas: Tito vs. Alberto", opponent="Tito Ortiz",
                 method="Submission (rear-naked choke), R1 3:10", notes="Last fight; 210 lb catchweight"),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Alberto_Del_Rio"),
        dict(k="WWE.com", v="Alumni profile", href="https://www.wwe.com/superstars/alberto-del-rio"),
        dict(k="Sherdog", v="MMA record, 9-6", href="https://www.sherdog.com/fighter/Alberto-Rodriguez-2269"),
        dict(k="Wikipedia", v="Slammiversary XV, the GFW unification",
             href="https://en.wikipedia.org/wiki/Slammiversary_XV"),
        dict(k="WWE.com", v="Payback 2013: Del Rio vs. Ziggler",
             href="https://www.wwe.com/shows/wwepayback/2013/world-heavyweight-champion-dolph-ziggler-vs-alberto-del-rio"),
        dict(k="Fightful", v="Triplemania XXXII: wins the AAA Mega title",
             href="https://www.fightful.com/?p=190599"),
        dict(k="Fightful", v="Exiled from AAA, July 25, 2025",
             href="https://www.fightful.com/wrestling/alberto-el-patron-loses-to-el-mesias-exiled-from-aaa/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/alberto-del-rio.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Alberto Del Rio doing in 2026?",
            a="He works independent shows in Mexico. AAA exiled him after he lost to El Mesias on "
              "July 25, 2025. He won at WWC in Puerto Rico in January 2026 and lost a celebrity "
              "boxing bout to Chuy Almada on March 15, 2026. As of <b>November 9, 2026</b> he is not "
              "signed to WWE, AAA or TNA.",
            q_ld="What is Alberto Del Rio doing in 2026?",
            a_ld="As of November 9, 2026, Alberto Del Rio works independent wrestling shows in "
                 "Mexico. AAA exiled him after he lost to El Mesias on July 25, 2025, and he lost "
                 "a celebrity boxing bout to Chuy Almada on March 15, 2026. He is not signed to "
                 "WWE, AAA or TNA."),
        dict(
            q="Who is Alberto Del Rio's father?",
            a="The luchador <b>Dos Caras</b>. Mil Mascaras and Sicodelico Sr. are his uncles. "
              "Alberto wrestled as Dos Caras Jr. from 2000 to 2009, and his brother wrestled in "
              "WWE as Memo Montenegro.",
            q_ld="Who is Alberto Del Rio's father?",
            a_ld="Alberto Del Rio's father is the Mexican luchador Dos Caras, and his uncles are "
                 "Mil Mascaras and Sicodelico Sr. Del Rio wrestled under a mask as Dos Caras Jr. "
                 "from 2000 to 2009."),
        dict(
            q="Did Alberto Del Rio fight in the UFC?",
            a="No. He went <b>9&ndash;6</b> in professional MMA per Sherdog, in DEEP, Pride, "
              "regional cards and Combate Americas. Mirko Cro Cop knocked him out at Pride "
              "Bushido 1 in 2003, and Tito Ortiz submitted him in his last fight in 2019. His UFC "
              "work was as a Spanish-language commentator from 2022.",
            q_ld="Did Alberto Del Rio fight in the UFC?",
            a_ld="No. Alberto Del Rio's professional MMA record is 9-6 according to Sherdog, with "
                 "fights in DEEP, Pride, regional promotions and Combate Americas. He never fought "
                 "in the UFC, but worked as a UFC Spanish-language commentator from March 2022."),
        dict(
            q="How many times was Alberto Del Rio a world champion in WWE?",
            a="Four. He won the WWE Championship twice in 2011 and the World Heavyweight "
              "Championship twice in 2013. His longest reign was <b>133 days</b>, from Payback on "
              "June 16, 2013 to Hell in a Cell on October 27, 2013.",
            q_ld="How many times was Alberto Del Rio a world champion in WWE?",
            a_ld="Alberto Del Rio was a four-time world champion in WWE: two WWE Championship "
                 "reigns in 2011 and two World Heavyweight Championship reigns in 2013. The "
                 "longest lasted 133 days, from June 16 to October 27, 2013."),
        dict(
            q="How did Alberto Del Rio first win the WWE Championship?",
            a="He cashed in his Money in the Bank contract on CM Punk at SummerSlam on August 14, "
              "2011, right after Kevin Nash attacked Punk. He was the first Mexican-born WWE "
              "Champion.",
            q_ld="How did Alberto Del Rio first win the WWE Championship?",
            a_ld="Alberto Del Rio cashed in his Money in the Bank contract on CM Punk at SummerSlam "
                 "on August 14, 2011, after Kevin Nash attacked Punk. He became the first "
                 "Mexican-born WWE Champion."),
        dict(
            q="Did Alberto Del Rio win the Royal Rumble?",
            a="Yes. He won the 40-man Royal Rumble on January 30, 2011, eliminating Santino "
              "Marella last. He lost the title match it earned him to Edge at WrestleMania XXVII.",
            q_ld="Did Alberto Del Rio win the Royal Rumble?",
            a_ld="Yes. Alberto Del Rio won the 40-man 2011 Royal Rumble on January 30, 2011, last "
                 "eliminating Santino Marella, and lost to Edge for the World Heavyweight "
                 "Championship at WrestleMania XXVII."),
        dict(
            q="Why did WWE release Alberto Del Rio in 2014?",
            a="WWE released him on August 7, 2014, citing unprofessional conduct after a backstage "
              "altercation with an employee. He returned to WWE at Hell in a Cell on October 25, "
              "2015 and left again in September 2016.",
            q_ld="Why did WWE release Alberto Del Rio in 2014?",
            a_ld="WWE released Alberto Del Rio on August 7, 2014 for unprofessional conduct after "
                 "a backstage altercation with an employee. He returned on October 25, 2015 and "
                 "his second release was announced on September 9, 2016."),
        dict(
            q="Did Alberto Del Rio hold the TNA world title?",
            a="Yes, under the GFW name. As Alberto El Patron he won the GFW Global Championship from "
              "Magnus on May 11, 2017, then beat Bobby Lashley at Slammiversary XV on July 2, 2017 "
              "to unify it with the Impact World Heavyweight Championship. He was stripped on "
              "August 14, 2017.",
            q_ld="Did Alberto Del Rio hold the TNA world title?",
            a_ld="Yes. As Alberto El Patron, he won the GFW Global Championship on May 11, 2017 and "
                 "beat Bobby Lashley at Slammiversary XV on July 2, 2017 to unify it with the "
                 "Impact World Heavyweight Championship. He was stripped of the unified title on "
                 "August 14, 2017."),
        dict(
            q="How many times did Alberto El Patron win the AAA Mega Championship?",
            a="Twice. He beat El Texano Jr. on December 7, 2014 and was stripped in November 2015. "
              "He beat Nic Nemeth at Triplemania XXXII on August 17, 2024 and lost to El Hijo del "
              "Vikingo on May 31, 2025, after <b>287 days</b>.",
            q_ld="How many times did Alberto El Patron win the AAA Mega Championship?",
            a_ld="Alberto El Patron won the AAA Mega Championship twice: from El Texano Jr. on "
                 "December 7, 2014, and from Nic Nemeth at Triplemania XXXII on August 17, 2024. "
                 "The second reign ended against El Hijo del Vikingo on May 31, 2025 after 287 days."),
        dict(
            q="Why is he called El Patron?",
            a="El Patron, Spanish for the boss, is the ring name he has used outside WWE since "
              "2014, in AAA, Impact and on the independents. In WWE he was Alberto Del Rio, also "
              "called El Presidente.",
            q_ld="Why is Alberto Del Rio called El Patron?",
            a_ld="El Patron is the ring name Alberto Del Rio has used outside WWE since 2014, in "
                 "AAA, Impact Wrestling and on the independent circuit. In WWE he wrestled as "
                 "Alberto Del Rio, nicknamed El Presidente."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Jose Alberto Rodriguez Chucuan"),
        dict(label="Born", value="May 25, 1977", sub="San Luis Potosi, Mexico &middot; age 49"),
        dict(label="Height", value="6&#8242;5&#8243;", sub="196 cm &middot; WWE.com billing"),
        dict(label="Weight", value="239 lb", sub="108 kg &middot; WWE.com billing"),
        dict(label="Family", value="Son of Dos Caras",
             sub="nephew of Mil Mascaras and Sicodelico Sr."),
        dict(label="Amateur", value="Greco-Roman",
             sub="1997 World Junior medalist &middot; Wikipedia's own pages differ on bronze or gold"),
        dict(label="Debut", value="2000, AAA", sub="as Dos Caras Jr. &middot; sources give May 9 and September 29"),
        dict(label="WWE debut", value="August 20, 2010", sub="SmackDown, beat Rey Mysterio"),
        dict(label="MMA", value="9&ndash;6", sub="Sherdog &middot; 2001&ndash;2019 &middot; never in the UFC"),
        dict(label="Finisher", value="Cross armbreaker", sub="signature: backstabber (WWE.com)"),
        dict(label="World titles", value="4 in WWE",
             sub="2 WWE + 2 World Heavyweight &middot; also CMLL, AAA Mega x2, GFW"),
        dict(label="Also known as", value="El Patron &middot; Dos Caras Jr. &middot; El Presidente"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1977-05-25",
    bornplace="San Luis Potosi, Mexico",
    nationality="Mexico",
    alumni="Universidad Autonoma de San Luis Potosi",
    height_cm=196,
    weight_kg=108,
    ld=dict(
        alternateName=["Jose Alberto Rodriguez Chucuan", "Alberto El Patron", "El Patron",
                       "Dos Caras Jr.", "Hustle Kamen Gold", "Alberto Rodriguez"],
        award=["WWE Championship (2 reigns, 2011)",
               "World Heavyweight Championship (2 reigns, 2013)",
               "WWE United States Championship (2 reigns, 2015-2016)",
               "Royal Rumble winner (2011)",
               "Money in the Bank winner (2011)",
               "AAA Mega Championship (2 reigns)",
               "GFW Global Championship (2017)",
               "Unified GFW World Heavyweight Championship (2017)",
               "CMLL World Heavyweight Championship (2007-2008)",
               "Lucha Libre World Cup (2015)"],
        knowsAbout=["Professional wrestling", "Lucha libre", "Greco-Roman wrestling",
                    "Mixed martial arts", "WWE", "Lucha Libre AAA Worldwide", "Impact Wrestling"],
        description="Alberto Del Rio, born Jose Alberto Rodriguez, is a Mexican professional "
                    "wrestler and former mixed martial artist, the son of Dos Caras. He won the "
                    "2011 Royal Rumble and Money in the Bank, two WWE Championships, two World "
                    "Heavyweight Championships, two AAA Mega Championships and the unified GFW "
                    "World Heavyweight Championship, and went 9-6 in professional MMA. As of "
                    "November 2026 he works independent shows in Mexico.",
        sameAs=["https://en.wikipedia.org/wiki/Alberto_Del_Rio",
                "https://www.wwe.com/superstars/alberto-del-rio",
                "https://www.sherdog.com/fighter/Alberto-Rodriguez-2269"],
    ),
)
