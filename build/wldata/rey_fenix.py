# -*- coding: utf-8 -*-
"""Rey Fenix - dossier data.

Compiled November 16, 2026, FROM data/rey-fenix.md (every claim is sourced
there). New page: nothing to harvest. Status was searched, not recalled: as of
2026-11-16 he wrestles on both Raw and SmackDown (no formal brand confirmed) and is the No. 1 contender to Ethan Page's
Intercontinental Championship after pinning Chad Gable in a triple threat with
Big Cass on the November 9, 2026 Raw (Fightful, Sacnilk, WWE.com). No date for
the Page match had been announced. He is not confirmed for Team Mexico at
Survivor Series (November 28); Penta is.

Verified for the Chad Gable page: the November 9 pin, and the June 5, 2026
SmackDown apology (Wrestling Inc. recap, not headline-only).

Sections and deliberate omissions:
  * No Signature section: no Observer star rating verified.
  * No walk-out theme band: entrance theme not verified.
  * No social links: handles not verified.
  * Lucha Underground: no opened source documents Penta and Fenix as a team
    there, so the LU titles are his own (singles, and trios with Aero Star and
    Drago). The page says so instead of inventing an LU tag run.
  * Guerra de Titanes 2025 has no record row: the two Wikipedia articles
    disagree on whether Penta wrestled.
  * LU rows use Wikipedia's taping dates.
  * Promo keys LU, PWG, AAW, MLW and Impact may have no pchip colour class in
    dossier.css (Penta precedent).
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- AAA, early
    dict(result="W", date="2013-03-17", promo="AAA", landmark=True,
         event="Rey de Reyes", opponent="Daga, Crazy Boy & Juventud Guerrera",
         stip="Four-way, crowned the first champion", title="AAA Fusión Championship"),
    dict(result="W", date="2014-03-16", promo="AAA",
         event="Rey de Reyes", opponent="Domo de la Muerte field",
         stip="Keeps his mask, Steve Pain is shaved", title=""),
    # ---- Lucha Underground (taping dates)
    dict(result="W", date="2015-04-19", promo="LU",
         event="Ultima Lucha", opponent="Six Azteca Medallion holders",
         stip="Crowned the first champion", title="Gift of the Gods Championship"),
    dict(result="W", date="2015-11-22", promo="LU", landmark=True,
         event="Lucha Underground", opponent="Mil Muertes",
         stip="Singles, title change", title="Lucha Underground Championship"),
    dict(result="L", date="2015-12-12", promo="LU",
         event="Lucha Underground", opponent="Aztec Warfare field",
         stip="20-man Aztec Warfare, Matanza wins the title",
         title="Lucha Underground Championship"),
    dict(result="W", date="2016-01-31", promo="LU", type="tag", landmark=True,
         event="Ultima Lucha Dos", opponent="Jack Evans, Johnny Mundo & P.J. Black",
         stip="Trios, with Aero Star & Drago, completes the first LU Triple Crown",
         title="Lucha Underground Trios Championship"),
    # ---- Lucha Brothers on the indies
    dict(result="W", date="2017-03-18", promo="PWG", type="tag", landmark=True,
         event="PWG", opponent="The Young Bucks & Matt Sydal and Ricochet",
         stip="Three-way tag, with Penta, title change", title="PWG World Tag Team Championship"),
    dict(result="W", date="2017-08-31", promo="AAW",
         event="AAW", opponent="Sami Callihan",
         stip="Mask vs. title", title="AAW Heavyweight Championship"),
    dict(result="W", date="2018-08-25", promo="AAA", landmark=True,
         event="Triplemanía XXVI", opponent="Jeff Jarrett",
         stip="Pins the champion", title="AAA Mega Championship"),
    dict(result="W", date="2019-01-12", promo="Impact", type="tag",
         event="Impact, Mexico City", opponent="LAX",
         stip="Tag, with Penta, title change", title="Impact World Tag Team Championship"),
    dict(result="L", date="2019-02-02", promo="MLW", type="tag",
         event="SuperFight", opponent="Teddy Hart & Davey Boy Smith Jr.",
         stip="Tag, with Penta, the reign ends", title="MLW World Tag Team Championship"),
    dict(result="L", date="2019-03-16", promo="AAA", type="tag",
         event="Rey de Reyes", opponent="The Young Bucks",
         stip="Tag, with Penta, minutes after winning the belts", title="AAA World Tag Team Championship"),
    dict(result="L", date="2019-04-28", promo="Impact", type="tag",
         event="Rebellion", opponent="LAX",
         stip="Full Metal Mayhem, with Penta", title="Impact World Tag Team Championship"),
    # ---- AEW era
    dict(result="L", date="2019-05-25", promo="AEW", type="tag", landmark=True,
         event="Double or Nothing", opponent="The Young Bucks",
         stip="Tag, with Penta, AEW's first show", title="AAA World Tag Team Championship"),
    dict(result="W", date="2019-06-16", promo="AAA", type="tag", landmark=True,
         event="Verano de Escándalo", opponent="The Young Bucks",
         stip="Tag, with Penta, starts the record 853-day reign",
         title="AAA World Tag Team Championship"),
    dict(result="W", date="2019-08-31", promo="AEW", type="tag",
         event="All Out", opponent="The Young Bucks",
         stip="Ladder match, with Penta, retains", title="AAA World Tag Team Championship"),
    dict(result="L", date="2019-10-19", promo="AAA",
         event="Héroes Inmortales XIII", opponent="Kenny Omega",
         stip="Singles, the reign ends", title="AAA Mega Championship"),
    dict(result="L", date="2019-10-30", promo="AEW", type="tag",
         event="Dynamite", opponent="SoCal Uncensored",
         stip="Tournament final, with Penta", title="AEW World Tag Team Championship"),
    dict(result="W", date="2019-11-20", promo="AEW",
         event="Dynamite", opponent="Nick Jackson",
         stip="Singles, Mexican Muscle Buster", title=""),
    dict(result="L", date="2021-01-06", promo="AEW",
         event="Dynamite", opponent="Kenny Omega",
         stip="Singles title challenge", title="AEW World Championship"),
    dict(result="W", date="2021-03-07", promo="AEW", type="tag",
         event="Revolution", opponent="Casino Tag Team Royale field",
         stip="With Pac, earns a tag title shot", title=""),
    dict(result="W", date="2021-09-05", promo="AEW", type="tag", landmark=True,
         event="All Out", opponent="The Young Bucks",
         stip="Steel cage, with Penta, Observer Match of the Year",
         title="AEW World Tag Team Championship"),
    dict(result="L", date="2021-10-16", promo="AEW", type="tag",
         event="Dynamite", opponent="FTR (as Las Super Ranas)",
         stip="Tag, with Penta, the 853-day reign ends", title="AAA World Tag Team Championship"),
    dict(result="L", date="2022-01-05", promo="AEW", type="tag",
         event="Dynamite", opponent="Jurassic Express",
         stip="Tag, with Penta, dislocated left elbow", title="AEW World Tag Team Championship"),
    dict(result="W", date="2022-09-07", promo="AEW", type="tag", landmark=True,
         event="Dynamite", opponent="Best Friends",
         stip="Trios, with Pac & Penta as Death Triangle, vacant titles",
         title="AEW World Trios Championship"),
    dict(result="L", date="2023-01-11", promo="AEW", type="tag",
         event="Dynamite", opponent="The Elite",
         stip="Ladder match, seventh match of the series, the 126-day reign ends",
         title="AEW World Trios Championship"),
    dict(result="W", date="2023-03-31", promo="ROH", type="tag",
         event="Supercard of Honor", opponent="Five-team ladder field",
         stip="Reach for the Sky ladder match, with Penta", title="ROH World Tag Team Championship"),
    dict(result="L", date="2023-07-21", promo="ROH", type="tag",
         event="Death Before Dishonor", opponent="Aussie Open",
         stip="Four-way, with Penta, the reign ends (date disputed)",
         title="ROH World Tag Team Championship"),
    dict(result="W", date="2023-09-20", promo="AEW", landmark=True,
         event="Dynamite Grand Slam", opponent="Jon Moxley",
         stip="Singles, title change", title="AEW International Championship"),
    dict(result="W", date="2023-10-04", promo="AEW",
         event="Dynamite", opponent="Nick Jackson",
         stip="Singles defense", title="AEW International Championship"),
    dict(result="L", date="2023-10-10", promo="AEW",
         event="Title Tuesday", opponent="Orange Cassidy",
         stip="The 20-day reign ends", title="AEW International Championship"),
    dict(result="W", date="2024-04-27", promo="AEW",
         event="Collision", opponent="The Beast Mortos",
         stip="Return match", title=""),
    dict(result="L", date="2024-05-26", promo="AEW", type="tag",
         event="Double or Nothing", opponent="Bang Bang Gang",
         stip="Trios, with Pac & Penta", title="AEW World Trios Championship"),
    dict(result="W", date="2024-07-20", promo="AEW",
         event="Collision", opponent="Tony Nese",
         stip="Singles, his last AEW match", title=""),
    # ---- WWE
    dict(result="W", date="2025-04-04", promo="WWE", landmark=True,
         event="SmackDown", opponent="Nathan Frazer",
         stip="Singles, WWE debut", title=""),
    dict(result="L", date="2025-04-19", promo="WWE", landmark=True,
         event="WrestleMania 41 Night 1", opponent="El Grande Americano",
         stip="Singles, replacing the injured Rey Mysterio", title=""),
    dict(result="L", date="2025-06-07", promo="WWE",
         event="Worlds Collide", opponent="Ethan Page, Je'Von Evans & Laredo Kid",
         stip="Four-way, Page retains", title="NXT North American Championship"),
    dict(result="L", date="2025-08-03", promo="WWE", type="tag",
         event="SummerSlam Night 2", opponent="Six-team TLC field",
         stip="TLC, with Andrade", title="WWE Tag Team Championship"),
    dict(result="L", date="2025-09-12", promo="WWE",
         event="SmackDown", opponent="Sami Zayn",
         stip="Open challenge", title="United States Championship"),
    dict(result="L", date="2026-01-31", promo="WWE",
         event="Royal Rumble", opponent="The 2026 Royal Rumble field",
         stip="Entered No. 24, eliminated by Brock Lesnar", title=""),
    dict(result="L", date="2026-01-09", promo="WWE",
         event="SmackDown", opponent="Trick Williams",
         stip="Singles, Williams' main-roster debut", title=""),
    dict(result="W", date="2026-05-30", promo="AAA", landmark=True,
         event="Noche de los Grandes", opponent="Laredo Kid",
         stip="Singles, second reign", title="AAA World Cruiserweight Championship"),
    dict(result="W", date="2026-08-17", promo="WWE",
         event="Raw", opponent="El Fiscal",
         stip="World title No. 1 Contender's Tournament quarterfinal", title=""),
    dict(result="W", date="2026-08-24", promo="WWE",
         event="Raw", opponent="Dragon Lee",
         stip="Tournament semifinal", title=""),
    dict(result="L", date="2026-08-31", promo="WWE", landmark=True,
         event="Raw", opponent="Penta",
         stip="Tournament final against his brother, Penta earns Roman Reigns", title=""),
    dict(result="W", date="2026-09-26", promo="WWE", type="tag",
         event="Worlds Collide, Chicago", opponent="Daga & Berto",
         stip="Tag, with Penta, by DQ after a low blow (date from WWE.com metadata)", title=""),
    dict(result="L", date="2026-09-18", promo="WWE",
         event="SmackDown", opponent="Trick Williams & Randy Orton",
         stip="Money in the Bank qualifier, Williams wins", title=""),
    dict(result="L", date="2026-10-12", promo="WWE",
         event="Raw, Bossier City", opponent="Chad Gable",
         stip="Main event, ankle lock", title="Intercontinental Championship"),
    dict(result="W", date="2026-10-23", promo="WWE", type="tag",
         event="SmackDown", opponent="Johnny Gargano & Sami Zayn",
         stip="Tag, with Trick Williams, by DQ after Ricky Saints attacks", title=""),
    dict(result="W", date="2026-10-23", promo="WWE", type="tag",
         event="SmackDown", opponent="Johnny Gargano, Sami Zayn & Ricky Saints",
         stip="Six-man, with Trick Williams & Penta", title=""),
    dict(result="W", date="2026-11-09", promo="WWE", landmark=True,
         event="Raw", opponent="Chad Gable & Big Cass",
         stip="No. 1 contenders triple threat, pins Gable", title=""),
]

DATA = dict(
    slug="rey-fenix",
    name="Rey Fenix",
    realname="Not publicly disclosed",
    epithet="El Rey",
    hook="Record, Titles & the Lucha Brothers",
    art="rey-fenix",

    meta_desc=("Rey Fenix, the masked luchador from Mexico City: AAA Mega champion, the first "
               "Lucha Underground Triple Crown champion, AEW tag, trios and International "
               "champion, and now Ethan Page's No. 1 contender on Raw. Full sourced record."),
    og_desc=("The Lucha Brothers with Penta: tag gold in six promotions, an 853-day AAA reign, "
             "the All Out cage against the Young Bucks, and trios gold with Pac. All sourced."),
    tw_desc="Rey Fenix: 853 days as AAA tag champ with Penta, and Raw's new No. 1 IC contender.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2005",
    height_imp="5&#8242;9&#189;&#8243;",
    weight_lb="182",
    vitals_tagline="El Rey",
    support_note="Merch &middot; Watch &middot; Profile",
    sp_items=[
        dict(ic="RF", title="WWE Shop", sub="Official gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="LU", title="Lucha Underground", sub="Where he won the first Triple Crown",
             tag="Watch", href="https://en.wikipedia.org/wiki/Lucha_Underground"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/rey-fenix"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="F&eacute;nix &middot; King Phoenix &middot; one half of the Lucha Brothers",
    hero_tag="Mexico City &middot; <em>AAA &middot; Lucha Underground &middot; PWG &middot; "
             "Impact &middot; AEW &middot; WWE &middot; 2005&ndash;present</em>",
    now_label="NOW",
    now_bold="No. 1 IC contender",
    now_tail=(" &middot; pinned Chad Gable in a triple threat with Big Cass on November 9, "
              "2026 to earn a shot at Ethan Page's Intercontinental Championship; no date set "
              "yet"),
    hstats=[
        dict(value="853", x=True,  label="Day AAA Tag Reign"),
        dict(value="6",   x=False, label="Promotions, Tag Gold with Penta"),
        dict(value="1st", x=False, label="LU Triple Crown"),
        dict(value="2005", x=False, label="Debut Year"),
    ],
    ghost_link="From Mexico City to the Raw title picture",
    vlabel="Est. 2005 &middot; Mexico City",
    mono="RF",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Rey Fenix</b> is a masked luchador from Mexico City, billed from Ecatepec, and the "
        "younger brother of Penta. He debuted on April 19, 2005. His real name has never been "
        "made public. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">853</span>'
        '<span class="pull-cap">days as AAA World Tag Team Champion with Penta, the longest reign in the title&rsquo;s history</span></span>'
        "In AAA he won the first Fusión title and the Mega Championship. In Lucha Underground "
        "he became the first Triple Crown champion. With Penta, as the Lucha Brothers, he won "
        "tag titles in PWG, MLW, Impact, AAA, AEW and Ring of Honor. Alone, he held the AEW "
        "International Championship. WWE signed him in March 2025.",

        "On November 9, 2026, Ethan Page came out to celebrate the Intercontinental title he "
        "had won the week before. Chad Gable, Big Cass and Fenix all came out to challenge "
        "him. Adam Pearce made a triple threat on the spot. Fenix splashed Big Cass off a "
        "pin attempt on Gable, then pinned Gable himself. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">No. 1</span>'
        '<span class="pull-cap">contender to the Intercontinental Championship as of November 9, 2026</span></span>'
        "WWE named him the new No. 1 contender. No date for the Page match had been announced. "
        "It closed a loop with Gable that started at WrestleMania 41, when Gable, masked as El "
        "Grande Americano, beat him.",

        "Some dates on this page need a note. Lucha Underground dates are Wikipedia&rsquo;s "
        "taping dates, and the shows aired later. The two Wikipedia articles put the Death "
        "Triangle trios title win on September 7 and September 8, 2022. This page uses "
        "September 7. The ROH tag title loss is dated July 21, 2023 in one place and July 23 "
        "in another. WWE.com does not print the date of Worlds Collide 2026, so September 26 "
        "comes from the page&rsquo;s metadata. And no source we opened shows Penta and Fenix "
        "as a team in Lucha Underground. His titles there were his own.",

        "The tag team is the heart of the story. The Lucha Brothers won the PWG tag titles in "
        "a three-way with the Young Bucks, Matt Jackson and Nick Jackson, on March 18, 2017. In 2019 the Bucks took the AAA "
        "tag titles from them minutes after they won them at Rey de Reyes, and beat them again "
        "at Double or Nothing, AEW&rsquo;s first show. The brothers won the belts back at "
        "Verano de Escándalo on June 16 and kept them for 853 days, including a ladder match "
        "with the Bucks at All Out. On September 5, 2021 they beat the Bucks in a steel cage "
        "at All Out for the AEW World Tag Team Championship. The Wrestling Observer named it "
        "Match of the Year.",

        "With PAC they formed Death Triangle on March 4, 2020. They won the AEW World Trios "
        "Championship in September 2022 and lost it to The Elite in the seventh match of a "
        "best-of-seven series on January 11, 2023. Fenix took the International title from "
        "Jon Moxley on September 20, 2023 and lost it to Orange Cassidy 20 days later. He "
        "left AEW in early 2025. He debuted on SmackDown on April 4, 2025, beating Nathan "
        "Frazer. In August 2026 he reached the final of the World title No. 1 Contender&rsquo;s "
        "Tournament on Raw and lost it to Penta, who went on to face Roman Reigns.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["WWE", "AEW", "ROH", "AAA", "Impact", "MLW", "AAW", "PWG", "LU"],
        promo_labels={"WWE": "WWE", "AEW": "AEW", "ROH": "ROH", "AAA": "AAA",
                      "Impact": "Impact", "MLW": "MLW", "AAW": "AAW", "PWG": "PWG",
                      "LU": "Lucha Underground"},
        stats=[
            ("853",  "Day AAA tag reign"),
            ("6",    "Promotions, tag gold with Penta"),
            ("20",   "Day International reign"),
            ("126",  "Day trios reign"),
            ("3",    "LU titles"),
            ("2005", "Debut year"),
        ],
        lead=("Fifty-one documented matches across nine promotions: the AAA and Lucha "
              "Underground title changes, every Lucha Brothers title match with the Young "
              "Bucks we could source, Death Triangle&rsquo;s trios reign, the International "
              "title, and the WWE run on Raw and SmackDown through November 9, 2026. This is a selected ledger, not "
              "a career count. No verified win&ndash;loss total exists, and none is invented. "
              "Filter by promotion, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "AAA World Tag, with Penta"),
            ("1",        "AAA Mega reign"),
            ("3",        "Lucha Underground titles"),
            ("1",        "AEW International reign"),
        ],
        lead=("Gold in AAA, Lucha Underground, PWG, MLW, Impact, AEW and Ring of Honor. End "
              "dates are given where an opened source gives them."),
        rows=[
            dict(ic="T", name="AAA World Tag Team Championship", count="2",
                 sub="With Penta &middot; won and lost March 16, 2019 at Rey de Reyes, the "
                     "shortest reign in the title&rsquo;s history &middot; regained from the "
                     "Young Bucks June 16, 2019 at Verano de Escándalo, lost to FTR as Las "
                     "Super Ranas October 16, 2021 &middot; <b>853 days</b>, the longest"),
            dict(ic="M", name="AAA Mega Championship", count="1",
                 sub="August 25, 2018 &ndash; October 19, 2019 &middot; pinned Jeff Jarrett at "
                     "Triplemanía XXVI, lost to Kenny Omega at Héroes Inmortales XIII"),
            dict(ic="C", name="AAA World Cruiserweight Championship", count="2",
                 sub="Won June 18, 2022 at Triplemanía XXX Tijuana, relinquished on leaving "
                     "AAA &middot; won again from Laredo Kid May 30, 2026 at Noche de los "
                     "Grandes &middot; still champion per WWE.com on September 30, 2026"),
            dict(ic="F", name="AAA Fusión and Latin American Championships", count="2",
                 sub="First Fusión champion, March 17, 2013, lost in the Triplemanía XXII "
                     "unification August 17, 2014 &middot; Latin American title won June 18, "
                     "2022 in the same five-way as the Cruiserweight title"),
            dict(ic="L", name="Lucha Underground Championship", count="1",
                 sub="Won from Mil Muertes, lost in Aztec Warfare to Matanza &middot; taped "
                     "November 22 and December 12, 2015"),
            dict(ic="G", name="Gift of the Gods Championship", count="2",
                 sub="First champion, taped April 19, 2015 at Ultima Lucha &middot; lost to and "
                     "regained from King Cuerno in November 2015"),
            dict(ic="3", name="Lucha Underground Trios Championship", count="1",
                 sub="With Aero Star and Drago, taped January 31 &ndash; May 7, 2016 &middot; "
                     "ended when Drago turned on the team &middot; made him the first LU "
                     "Triple Crown champion"),
            dict(ic="A", name="AEW World Tag Team Championship", count="1",
                 sub="September 5, 2021 &ndash; January 5, 2022, with Penta &middot; won from "
                     "the Young Bucks in the All Out cage, lost to Jurassic Express"),
            dict(ic="D", name="AEW World Trios Championship", count="1",
                 sub="With Pac and Penta as Death Triangle &middot; won from Best Friends "
                     "September 7, 2022, lost to The Elite January 11, 2023 &middot; "
                     "<b>126 days</b>"),
            dict(ic="I", name="AEW International Championship", count="1",
                 sub="September 20 &ndash; October 10, 2023 &middot; won from Jon Moxley at "
                     "Grand Slam, defended against Nick Jackson, lost to Orange Cassidy"),
            dict(ic="R", name="ROH World Tag Team Championship", count="1",
                 sub="With Penta &middot; won March 31, 2023 in a ladder match at Supercard of "
                     "Honor, lost to Aussie Open at Death Before Dishonor in July"),
            dict(ic="X", name="PWG, MLW and Impact tag championships", count="3",
                 sub="All with Penta &middot; PWG, March 18 &ndash; October 20, 2017 (216 "
                     "days) &middot; MLW, the first holders of the restarted title, lost "
                     "February 2, 2019 &middot; Impact, January 12 &ndash; April 28, 2019"),
            dict(ic="+", name="Independent titles and honors", count="&mdash;",
                 sub="AAW Heavyweight, won in a mask vs. title match with Sami Callihan &middot; "
                     "Chikara King of Trios 2015 &middot; Observer Tag Team of the Year 2019, "
                     "Mexico MVP 2019 and 2020, Best Flying Wrestler 2020 and 2021"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions &amp; Teams",
        lead="His brother, then a trio.",
        cards=[
            dict(era="Everywhere &middot; 2015&ndash;present",
                 name="The Lucha Brothers",
                 members="Penta, Rey Fenix",
                 desc="Tag champions in PWG, MLW, Impact, AAA, AEW and Ring of Honor. They "
                      "held the AAA belts for 853 days, a record, and beat the Young Bucks in "
                      "the 2021 All Out cage, the Observer&rsquo;s Match of the Year. In WWE "
                      "they first wrestled each other, in the August 31, 2026 tournament "
                      "final. Their first official WWE-era tag came at Worlds Collide 2026, a "
                      "DQ win over Los Perros del Mal."),
            dict(era="AEW &middot; 2020&ndash;24",
                 name="Death Triangle",
                 members="Pac, Penta, Rey Fenix",
                 desc="Formed on Dynamite on March 4, 2020. Won the vacant AEW World Trios "
                      "Championship from Best Friends in September 2022 and lost it to The "
                      "Elite in the seventh match of their series, a ladder match on January "
                      "11, 2023. Lost a trios title shot to the Bang Bang Gang at Double or "
                      "Nothing 2024."),
            dict(era="Lucha Underground &middot; 2016",
                 name="Fenix, Aero Star &amp; Drago",
                 members="Rey Fenix, Aero Star, Drago",
                 desc="Lucha Underground Trios Champions from Ultima Lucha Dos until Drago "
                      "turned on them. The same three won Chikara&rsquo;s King of Trios in "
                      "2015 as Team AAA."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One mask, several names.",
        cards=[
            dict(mono="MO", era="Mexico &middot; 2005&ndash;", name="Máscara Oriental",
                 desc="One of the early ring names Wikipedia lists before the Fénix "
                      "character. He debuted on April 19, 2005."),
            dict(mono="FX", era="AAA, LU &middot; 2011&ndash;", name="Fénix",
                 desc="The name he took to AAA in 2011 and to Lucha Underground, where he won "
                      "the first Triple Crown."),
            dict(mono="KP", era="CMLL &middot; 2018&ndash;19", name="King Phoenix",
                 desc="His CMLL name, debuting June 8, 2018 with Carístico and Místico. A hip "
                      "or pelvic injury cut his Leyenda de Plata run short."),
            dict(mono="RF", era="AAA, AEW, WWE &middot; 2019&ndash;present", name="Rey Fénix",
                 desc="The name on the Lucha Brothers&rsquo; title runs in AAA and AEW. WWE "
                      "spells it Rey Fenix. In CMLL in 2024 he was announced as King."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Mexico City to the Raw title picture in twenty-one years.",
        rows=[
            dict(year="2005", title="Debut",
                 desc="In-ring debut April 19. Trained by El Apache, Cuchillo Pequeño, Black "
                      "Shadow, Skayde and Tony Salazar."),
            dict(year="2011&ndash;14", title="AAA",
                 desc="AAA debut January 27, 2011. First Fusión champion March 17, 2013. Saves "
                      "his mask in the Domo de la Muerte at Rey de Reyes on March 16, 2014."),
            dict(year="2015&ndash;16", title="Lucha Underground Triple Crown",
                 desc="First Gift of the Gods champion, Lucha Underground champion, then Trios "
                      "champion with Aero Star and Drago. The first man to hold all three."),
            dict(year="2017", title="PWG tag champions",
                 desc="Wins the PWG tag titles with Penta in a three-way with the Young Bucks "
                      "on March 18. Wins the AAW title from Sami Callihan, mask vs. title."),
            dict(year="2018", title="AAA Mega Champion",
                 desc="Debuts in CMLL as King Phoenix. Pins Jeff Jarrett for the Mega title at "
                      "Triplemanía XXVI on August 25."),
            dict(year="2019", title="The Bucks, all year",
                 desc="Impact tag titles in January. Loses the AAA tag titles to the Bucks at "
                      "Rey de Reyes and Double or Nothing, wins them back June 16, retains in "
                      "the All Out ladder match. Loses the Mega title to Kenny Omega. Observer "
                      "Tag Team of the Year."),
            dict(year="2020", title="Death Triangle",
                 desc="Forms the trio with Pac and Penta on March 4. Returns as a babyface "
                      "unit in November."),
            dict(year="2021", title="The cage",
                 desc="Beats the Young Bucks in the All Out steel cage on September 5 for the "
                      "AEW World Tag Team Championship. Loses the AAA titles to FTR in "
                      "October after 853 days."),
            dict(year="2022", title="Elbow, then trios gold",
                 desc="Dislocates his left elbow losing the tag titles to Jurassic Express on "
                      "January 5. Wins the AEW World Trios title in September."),
            dict(year="2023", title="ROH and the International title",
                 desc="Loses the Elite series in January. ROH tag titles in March. Beats Jon "
                      "Moxley for the International title September 20, loses it October 10."),
            dict(year="2024&ndash;25", title="AEW exit, WWE debut",
                 desc="Last AEW match July 20, 2024. Released in early 2025. Debuts on "
                      "SmackDown April 4, 2025 and loses to El Grande Americano at "
                      "WrestleMania 41."),
            dict(year="2026", title="Raw contender",
                 desc="Gable apologizes on June 5. Second AAA Cruiserweight title May 30. "
                      "Tournament finalist against Penta August 31. Loses a SmackDown Money in "
                      "the Bank qualifier September 18. Loses to Gable for the IC title "
                      "October 12. Wins a tag and a six-man on SmackDown October 23. Pins Gable to become No. 1 contender November 9."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who he went to war with.",
        cards=[
            dict(name="The Young Bucks",
                 desc="The rivalry of his career. PWG gold in a 2017 three-way, the AAA belts "
                      "traded at Rey de Reyes and Verano de Escándalo in 2019, a ladder match "
                      "at All Out 2019, and the 2021 All Out cage for the AEW titles. He also "
                      "beat Nick Jackson twice in singles, in 2019 and in a 2023 International "
                      "title defense."),
            dict(name="Penta",
                 desc="Brother and partner. They had wrestled each other before, including at "
                      "MLW Zero Hour in 2018, but the August 31, 2026 Raw final was the big "
                      "one. Penta won and went on to face Roman Reigns. A month later they "
                      "teamed at Worlds Collide."),
            dict(name="Chad Gable",
                 desc="Gable, masked as El Grande Americano, beat him at WrestleMania 41. On "
                      "June 5, 2026 Gable apologized for mocking lucha libre, and Fenix "
                      "forgave him. Gable beat him for the IC title on October 12. Fenix "
                      "pinned Gable on November 9 to become No. 1 contender."),
            dict(name="Kenny Omega",
                 desc="Omega took the AAA Mega title from him at Héroes Inmortales XIII in "
                      "2019 and beat him for the AEW World title on January 6, 2021. With the "
                      "Bucks as The Elite, he also beat Death Triangle in the trios series."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Honors",
        lead="Off the cards, on the record.",
        rows=[
            dict(when="2019", title="Tag Team of the Year", kind="Award",
                 desc="Wrestling Observer and CBS Sports both named the Lucha Brothers their "
                      "team of the year."),
            dict(when="2021", title="Match of the Year", kind="Award",
                 desc="The Observer gave Match of the Year to the All Out cage match against "
                      "the Young Bucks. PWI ranked the brothers No. 2 in its Tag Team 50."),
            dict(when="2025", title="WWE signing", kind="Press",
                 desc="Fightful Select reported the signing March 21. Sports Illustrated "
                      "called it official the next day."),
            dict(when="2026", title="Gable's apology", kind="TV",
                 desc="On SmackDown on June 5, Gable said he had flown to Europe to apologize "
                      "in person. Fenix said he forgave him."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("853", "Day AAA tag reign"),
            ("6",   "Promotions, tag gold with Penta"),
            ("1st", "LU Triple Crown"),
        ],
        rows=[
            dict(name="Longest AAA World Tag Team reign",
                 sub="853 days with Penta, June 16, 2019 to October 16, 2021."),
            dict(name="Shortest AAA World Tag Team reign too",
                 sub="About five minutes at Rey de Reyes, March 16, 2019."),
            dict(name="First Lucha Underground Triple Crown champion",
                 sub="Gift of the Gods, Lucha Underground and Trios titles."),
            dict(name="Observer Match of the Year, 2021",
                 sub="With Penta against the Young Bucks, All Out cage."),
            dict(name="First AAA Fusión champion",
                 sub="Rey de Reyes, March 17, 2013."),
            dict(name="Observer Best Flying Wrestler, twice",
                 sub="2020 and 2021, plus Mexico MVP in 2019 and 2020."),
        ],
        footnote=("Deliberately absent: a career win-loss total, never verified; star ratings, "
                  "none verified; and an entrance theme credit, not confirmed."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/rey-fenix"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Rey_F%C3%A9nix"),
        dict(k="Wikipedia", v="The Lucha Brothers", href="https://en.wikipedia.org/wiki/Lucha_Bros"),
        dict(k="Wikipedia", v="AAA World Tag Team title history",
             href="https://en.wikipedia.org/wiki/AAA_World_Tag_Team_Championship"),
        dict(k="Fightful", v="No. 1 contender, November 9, 2026",
             href="https://www.fightful.com/?p=338266"),
        dict(k="Wrestling Inc.", v="Gable apologizes, June 5, 2026",
             href="https://www.wrestlinginc.com/2188833/wwe-smackdown-chad-gable-main-roster-rey-fenix/"),
        dict(k="Wrestling Inc.", v="International title win, 2023",
             href="https://www.wrestlinginc.com/1400097/rey-fenix-defeats-jon-moxley-wins-aew-international-title-dynamite-grand-slam"),
        dict(k="WWE.com", v="Worlds Collide 2026 results",
             href="https://www.wwe.com/shows/wwe-worlds-collide/2026/results"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Are Rey Fenix and Penta really brothers?",
            a="Yes. Rey Fenix is Penta&rsquo;s younger brother. As the Lucha Brothers they "
              "won tag titles in PWG, MLW, Impact, AAA, AEW and Ring of Honor.",
            q_ld="Are Rey Fenix and Penta brothers?",
            a_ld="Yes. Rey Fenix is the younger brother of Penta. Together, as the Lucha "
                 "Brothers, they won tag team titles in PWG, MLW, Impact, AAA, AEW and Ring of "
                 "Honor."),
        dict(
            q="Who is Rey Fenix facing next?",
            a="He pinned Chad Gable in a No. 1 contenders triple threat with Big Cass on the "
              "<b>November 9, 2026</b> Raw, earning a shot at Intercontinental Champion Ethan "
              "Page. No date had been announced for that match.",
            q_ld="Who is Rey Fenix facing next in WWE?",
            a_ld="As of November 16, 2026, Rey Fenix is the No. 1 contender to Ethan Page's "
                 "Intercontinental Championship after pinning Chad Gable in a triple threat "
                 "with Big Cass on the November 9, 2026 episode of Raw. No match date had been "
                 "announced."),
        dict(
            q="When did Rey Fenix debut in WWE?",
            a="On SmackDown on <b>April 4, 2025</b>, beating Nathan Frazer. Fifteen days later "
              "he lost to El Grande Americano at WrestleMania 41, replacing the injured Rey "
              "Mysterio.",
            q_ld="When did Rey Fenix debut in WWE?",
            a_ld="Rey Fenix debuted in WWE on the April 4, 2025 episode of SmackDown, defeating "
                 "Nathan Frazer."),
        dict(
            q="How many times did the Lucha Brothers beat the Young Bucks for a title?",
            a="Three times that we could source. The PWG tag titles in a 2017 three-way, the "
              "AAA tag titles at Verano de Escándalo on June 16, 2019, and the AEW World Tag "
              "Team Championship in the All Out cage on September 5, 2021. The Bucks beat them "
              "for the AAA titles at Rey de Reyes and Double or Nothing in 2019.",
            q_ld="How many times did the Lucha Brothers beat the Young Bucks for a title?",
            a_ld="The Lucha Brothers beat the Young Bucks for a title three times in sourced "
                 "records: the PWG World Tag Team Championship in a three-way on March 18, "
                 "2017, the AAA World Tag Team Championship on June 16, 2019, and the AEW "
                 "World Tag Team Championship in a steel cage at All Out on September 5, 2021."),
        dict(
            q="Was Rey Fenix part of Death Triangle?",
            a="Yes. Death Triangle was Pac, Penta and Fenix, formed on Dynamite on March 4, "
              "2020. They won the AEW World Trios Championship from Best Friends in September "
              "2022 and held it 126 days, losing it to The Elite in a ladder match on January "
              "11, 2023.",
            q_ld="Was Rey Fenix a member of Death Triangle?",
            a_ld="Yes. Death Triangle was the AEW trio of Pac, Penta and Rey Fenix, formed on "
                 "March 4, 2020. They held the AEW World Trios Championship for 126 days, from "
                 "September 2022 until The Elite beat them in a ladder match on January 11, 2023."),
        dict(
            q="Did Rey Fenix hold the AEW International Championship?",
            a="Yes, for 20 days. He beat Jon Moxley at Grand Slam on <b>September 20, 2023</b>, "
              "defended against Nick Jackson, and lost to Orange Cassidy at Title Tuesday on "
              "October 10.",
            q_ld="Did Rey Fenix win the AEW International Championship?",
            a_ld="Yes. Rey Fenix won the AEW International Championship from Jon Moxley at "
                 "Dynamite Grand Slam on September 20, 2023 and lost it to Orange Cassidy on "
                 "October 10, 2023."),
        dict(
            q="Who won the Penta vs. Rey Fenix tournament final?",
            a="Penta. On the <b>August 31, 2026</b> Raw he beat his brother in the final of the "
              "World Heavyweight Championship No. 1 Contender&rsquo;s Tournament and earned a "
              "match with Roman Reigns. Fenix had beaten El Fiscal and Dragon Lee to get there.",
            q_ld="Who won the Penta vs. Rey Fenix tournament final on WWE Raw?",
            a_ld="Penta defeated Rey Fenix in the World Heavyweight Championship No. 1 "
                 "Contender's Tournament final on the August 31, 2026 episode of Raw, earning a "
                 "title match against Roman Reigns."),
        dict(
            q="Why did Chad Gable apologize to Rey Fenix?",
            a="Gable, as El Grande Americano, had beaten Fenix at WrestleMania 41. Back as "
              "himself on the June 5, 2026 SmackDown, he said he had mocked luchadors and "
              "Mexican fans out of frustration and had flown to Europe to say sorry in person. "
              "Fenix forgave him.",
            q_ld="Why did Chad Gable apologize to Rey Fenix?",
            a_ld="On the June 5, 2026 episode of SmackDown, Chad Gable apologized to Rey Fenix "
                 "for mocking luchadors and Mexican fans during his El Grande Americano run, "
                 "which included a win over Fenix at WrestleMania 41. Fenix said he forgave "
                 "him."),
        dict(
            q="What is Rey Fenix&rsquo;s real name?",
            a="It is not public. He is a masked luchador, and no source we opened gives it. He "
              "was born December 30, 1990 in Mexico City.",
            q_ld="What is Rey Fenix's real name?",
            a_ld="Rey Fenix's real name is not a matter of public record. He is a masked "
                 "luchador born on December 30, 1990 in Mexico City."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Not publicly disclosed", sub="masked luchador"),
        dict(label="Born", value="December 30, 1990", sub="Mexico City &middot; age 35"),
        dict(label="Billed from", value="Ecatepec, State of Mexico"),
        dict(label="Height", value="5&#8242;9&#189;&#8243;", sub="1.77 m, billed, per Wikipedia"),
        dict(label="Weight", value="182 lb", sub="82.6 kg, billed"),
        dict(label="Debut", value="April 19, 2005"),
        dict(label="Family", value="Younger brother of Penta"),
        dict(label="Finisher", value="Mexican Muscle Buster"),
        dict(label="Ring names", value="Fénix &middot; King Phoenix &middot; Máscara Oriental",
             sub="Rey Fenix in WWE"),
        dict(label="Shows", value="Raw &middot; SmackDown", sub="wrestled on both in fall 2026"),
        dict(label="Teams", value="Lucha Brothers &middot; Death Triangle"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1990-12-30",
    bornplace="Mexico City, Mexico",
    nationality="Mexico",
    height_cm=177,
    weight_kg=83,
    ld=dict(
        alternateName=["Fenix", "Rey Fénix", "King Phoenix", "Mascara Oriental", "Fenix el Rey"],
        award=["AAA World Tag Team Championship (2 reigns, with Penta)",
               "AAA Mega Championship (1 reign)",
               "AAA World Cruiserweight Championship (2 reigns)",
               "AAA Fusion Championship (1 reign)",
               "Lucha Underground Championship (1 reign)",
               "Lucha Underground Trios Championship (1 reign)",
               "Gift of the Gods Championship (2 reigns)",
               "AEW World Tag Team Championship (1 reign, with Penta)",
               "AEW World Trios Championship (1 reign, with Pac and Penta)",
               "AEW International Championship (1 reign)",
               "ROH World Tag Team Championship (1 reign, with Penta)",
               "Impact World Tag Team Championship (1 reign, with Penta)",
               "PWG World Tag Team Championship (1 reign, with Penta)",
               "MLW World Tag Team Championship (1 reign, with Penta)",
               "Wrestling Observer Newsletter Tag Team of the Year (2019, with Penta)"],
        knowsAbout=["Professional wrestling", "Lucha libre", "WWE", "AAA", "AEW",
                    "Lucha Underground"],
        description="Rey Fenix is a masked Mexican luchador in WWE and the younger "
                    "brother of Penta, with whom he formed the Lucha Brothers. A former AAA "
                    "Mega Champion, the first Lucha Underground Triple Crown Champion, and an "
                    "AEW World Tag Team, Trios and International Champion, he became the No. 1 "
                    "contender to the Intercontinental Championship in November 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Rey_F%C3%A9nix",
                "https://www.wwe.com/superstars/rey-fenix"],
    ),
)
