# -*- coding: utf-8 -*-
"""Santos Escobar - dossier data.

Compiled November 30, 2026, FROM data/santos-escobar.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: WWE released him on April 24, 2026, after
triceps surgery (Sports Illustrated). He renamed himself Romeo Malverde in July
2026, wrestled his first post-WWE match on September 27, 2026 in Ciudad Juarez,
and won the Jericho Cruise Oceanic Championship from Mo Jabari, reported by
Fightful on November 10, 2026. He is a free agent.

Sections and deliberate omissions:
  * Slot 5 is "factions": Legado del Fantasma, the Latino World Order and the
    AAA groups. The LWO faction page is being built in parallel and is not on
    disk yet, so it is named in plain text; Mike adds the link.
  * Slot 10 is "feats".
  * No Signature section: no star rating was found in an opened source.
  * No walk-out theme band, finisher, nicknames, x_url / ig_url: not verified.
  * The 321-day NXT Cruiserweight reign length from Wikipedia does not match
    the dates, so no reign length is printed.
  * CMLL trios dates conflict in the source; the reigns are counted, not dated.
  * The Jericho Cruise title row carries the report date (November 10, 2026);
    the exact match date was not given. It says so in the row.
  * No world_titles in the identity bar: no world title held.
  * No career win-loss total. record.total is the honest row count.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- CMLL (2008-2013)
    dict(result="W", date="2009-07-21", promo="CMLL", landmark=True,
         event="CMLL", opponent="Averno",
         stip="Singles, as El Hijo del Fantasma", title="CMLL World Middleweight Championship"),
    dict(result="L", date="2010-02-14", promo="CMLL",
         event="CMLL", opponent="Negro Casas",
         stip="Singles", title="CMLL World Middleweight Championship"),
    # ---- AAA, Lucha Underground, Impact (2013-2019)
    dict(result="W", date="2014-08-17", promo="AAA", landmark=True,
         event="Triplemania XXII", opponent="Title unification match",
         stip="First AAA World Cruiserweight Champion; unified with the Fusion title",
         title="AAA World Cruiserweight Championship"),
    dict(result="W", date="2015-01-21", promo="LU",
         event="Lucha Underground", opponent="Drago",
         stip="Last Man Standing, as King Cuerno", title=""),
    dict(result="L", date="2015-11-21", promo="LU",
         event="Lucha Underground", opponent="Fenix",
         stip="Ladder match. Lost the title back a week after winning it",
         title="Gift of the Gods Championship"),
    dict(result="L", date="2017-03-19", promo="AAA",
         event="Rey de Reyes", opponent="Johnny Mundo",
         stip="Singles", title="AAA World Cruiserweight Championship"),
    dict(result="W", date="2017-10-01", promo="AAA", type="tag", landmark=True,
         event="Heroes Inmortales XI", opponent="The Copa Antonio Pena field",
         stip="Tournament win; the vacant Latin American title came with it",
         title="AAA Latin American Championship"),
    dict(result="L", date="2017-11-05", promo="TNA", type="tag",
         event="Bound for Glory", opponent="Team Impact",
         stip="Team AAA vs. Team Impact", title=""),
    dict(result="W", date="2018-03-04", promo="AAA",
         event="Rey de Reyes", opponent="Texano Jr.",
         stip="Bet match. Texano Jr.'s head was shaved", title=""),
    dict(result="W", date="2018-04-22", promo="TNA", type="tag",
         event="Impact", opponent="Aero Star, Drago & Taiji Ishimori",
         stip="Four-way. Earned an X Division title shot", title=""),
    dict(result="L", date="2018-08-26", promo="AAA", type="tag", landmark=True,
         event="Triplemania XXVI", opponent="L.A. Park",
         stip="Poker de Ases. Lost the El Hijo del Fantasma mask and revealed his name",
         title=""),
    dict(result="L", date="2018-12-12", promo="AAA",
         event="AAA", opponent="Drago",
         stip="Singles", title="AAA Latin American Championship"),
    # ---- NXT (2020-2022)
    dict(result="W", date="2020-04-22", promo="NXT",
         event="NXT", opponent="Jack Gallagher",
         stip="Interim Cruiserweight tournament, masked. Televised WWE debut", title=""),
    dict(result="W", date="2020-08-26", promo="NXT",
         event="NXT", opponent="Isaiah \"Swerve\" Scott",
         stip="Singles. Retained", title="NXT Cruiserweight Championship"),
    dict(result="W", date="2020-10-04", promo="NXT",
         event="NXT", opponent="Isaiah \"Swerve\" Scott",
         stip="Rematch. Retained", title="NXT Cruiserweight Championship"),
    dict(result="W", date="2021-01-06", promo="NXT",
         event="NXT", opponent="Gran Metalik",
         stip="Singles. Retained", title="NXT Cruiserweight Championship"),
    dict(result="W", date="2021-04-08", promo="NXT", landmark=True,
         event="NXT TakeOver: Stand & Deliver", opponent="Jordan Devlin",
         stip="Ladder match. Became undisputed champion", title="NXT Cruiserweight Championship"),
    dict(result="L", date="2021-04-13", promo="NXT",
         event="NXT", opponent="Kushida",
         stip="Singles. Reign ends", title="NXT Cruiserweight Championship"),
    dict(result="L", date="2022-02-15", promo="NXT",
         event="NXT", opponent="Bron Breakker",
         stip="Singles", title="NXT Championship"),
    dict(result="L", date="2022-04-02", promo="NXT", type="tag",
         event="NXT Stand & Deliver", opponent="The ladder match field",
         stip="Ladder match", title="NXT North American Championship"),
    dict(result="L", date="2022-08-16", promo="NXT",
         event="NXT Heatwave", opponent="Tony D'Angelo",
         stip="Street Fight. Barred from NXT", title=""),
    # ---- WWE main roster (2022-2025)
    dict(result="L", date="2022-12-02", promo="WWE",
         event="SmackDown", opponent="Ricochet",
         stip="SmackDown World Cup final, after wins over Shinsuke Nakamura and Butch", title=""),
    dict(result="L", date="2023-01-28", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2023 Rumble field",
         stip="Entry 10. Eliminated by Brock Lesnar", title=""),
    dict(result="L", date="2023-03-03", promo="WWE", landmark=True,
         event="SmackDown", opponent="Dominik Mysterio",
         stip="Rhea Ripley interfered. Dominik tore up the mask Rey gave him", title=""),
    dict(result="L", date="2023-07-01", promo="WWE", type="tag",
         event="Money in the Bank", opponent="The ladder match field",
         stip="Damian Priest won", title=""),
    dict(result="W", date="2023-07-28", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="The Invitational field",
         stip="Won the US Championship Invitational. Rey Mysterio took the title shot",
         title="US Championship Invitational"),
    dict(result="L", date="2023-09-29", promo="WWE",
         event="SmackDown", opponent="Rey Mysterio",
         stip="Singles, against his LWO leader", title="WWE United States Championship"),
    dict(result="W", date="2023-12-08", promo="WWE",
         event="SmackDown", opponent="Dragon Lee",
         stip="Number one contender's tournament", title=""),
    dict(result="L", date="2024-01-05", promo="WWE",
         event="SmackDown: New Year's Revolution", opponent="Kevin Owens",
         stip="Tournament final, after beating Bobby Lashley", title=""),
    dict(result="L", date="2024-01-27", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2024 Rumble field",
         stip="Entry 7. Eliminated by Carlito", title=""),
    dict(result="L", date="2024-04-06", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XL Night 1", opponent="Rey Mysterio & Andrade",
         stip="Tag, with Dominik Mysterio", title=""),
    dict(result="W", date="2024-08-09", promo="WWE",
         event="SmackDown", opponent="Andrade",
         stip="Number one contender's match", title=""),
    dict(result="L", date="2024-08-23", promo="WWE",
         event="SmackDown", opponent="LA Knight",
         stip="Singles", title="WWE United States Championship"),
    dict(result="L", date="2024-11-22", promo="WWE",
         event="SmackDown", opponent="LA Knight",
         stip="Rematch", title="WWE United States Championship"),
    dict(result="W", date="2025-06-07", promo="WWE", type="tag",
         event="Worlds Collide", opponent="El Hijo de Dr. Wagner Jr., Pagano & Psycho Clown",
         stip="Trios, as Legado del Fantasma", title=""),
    # ---- AAA under WWE, then free agent (2026)
    dict(result="W", date="2026-03-07", promo="AAA", type="tag",
         event="AAA", opponent="Abismo Negro Jr., Mr. Iguana & Psycho Clown",
         stip="Four-way. Qualified for the Rey de Reyes final", title=""),
    dict(result="L", date="2026-03-14", promo="AAA", type="tag", landmark=True,
         event="Rey de Reyes", opponent="La Parka & two El Grande Americanos",
         stip="Fatal four-way won by El Grande Americano. Last match before his WWE release",
         title="Rey de Reyes"),
    dict(result="W", date="2026-09-27", promo="IND", type="tag", landmark=True,
         event="International Lucha Libre Festival, Ciudad Juarez", opponent="Magno & Steven Juarez",
         stip="Tag, with Blue Demon Jr. First match as Romeo Malverde", title=""),
    dict(result="W", date="2026-11-10", promo="IND", landmark=True,
         event="Jericho Cruise, Rager at Sea", opponent="Mo Jabari",
         stip="Reported November 10; exact match date not given. Beat Ricky Knight Jr. for the shot",
         title="Jericho Cruise Oceanic Championship"),
]

DATA = dict(
    slug="santos-escobar",
    name="Santos Escobar",
    realname="Jorge Luis Alcantar Bolly",
    epithet="El Hijo del Fantasma",
    hook="El Hijo del Fantasma, NXT Cruiserweight Champion & Legado",
    art="santos-escobar",

    meta_desc=("Santos Escobar: El Hijo del Fantasma in CMLL and AAA, King Cuerno in Lucha "
               "Underground, undisputed NXT Cruiserweight Champion, Legado del Fantasma and the LWO. "
               "Now Romeo Malverde. The sourced record."),
    og_desc=("A second-generation luchador who lost his mask in AAA, wore it again in NXT and "
             "became undisputed Cruiserweight Champion. Now Romeo Malverde."),
    tw_desc="Santos Escobar: El Hijo del Fantasma, NXT Cruiserweight Champion, now Romeo Malverde.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2000",
    height_imp="6&#8242;1&#8243;",
    weight_lb="204",
    vitals_tagline="Legado del Fantasma",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="WWE", title="WWE Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/santos-escobar"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Santos_Escobar"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="El Hijo del Fantasma &middot; King Cuerno &middot; NXT Cruiserweight Champion "
              "&middot; Legado del Fantasma &middot; Romeo Malverde",
    hero_tag="Mexico City &middot; <em>CMLL 2008&ndash;2013, AAA 2013&ndash;2019, WWE "
             "2019&ndash;2026, independent 2026&ndash;present</em>",
    now_label="NOW",
    now_bold="Free agent, wrestling as Romeo Malverde",
    now_tail=(" &middot; released by WWE on April 24, 2026; won the Jericho Cruise Oceanic "
              "Championship, reported November 10, 2026"),
    hstats=[
        dict(value="6",    x=False, label="Ring Names"),
        dict(value="7",    x=False, label="Years Under WWE Contract"),
        dict(value="2018", x=False, label="Mask Lost"),
        dict(value="2000", x=False, label="Debut Year"),
    ],
    ghost_link="From the Phantom's mask to Romeo Malverde",
    vlabel="Est. 2000 &middot; Mexico City",
    mono="SE",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Santos Escobar</b> is Jorge Luis Alcantar Bolly, born April 30, 1984 in Mexico City. "
        "His father is the wrestler El Fantasma, who now heads the Mexico City boxing and wrestling "
        "commission. He debuted in 2000 as Top Secret, in a black mask with gold trim. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2003</span>'
        '<span class="pull-cap">the year he became El Hijo del Fantasma and revealed whose son he was</span></span>'
        "In 2003 he put on a Phantom-style mask as El Hijo del Fantasma and revealed that El "
        "Fantasma was his father.",

        "CMLL brought him in on April 11, 2008. He won the CMLL World Middleweight title from "
        "Averno and two World Trios title reigns with Hector Garza and La Mascara, and was part "
        "of the 2009 Trio of the Year. AAA signed him in October 2013. At Triplemania XXII on "
        "August 17, 2014 he became the first AAA World Cruiserweight Champion. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2018</span>'
        '<span class="pull-cap">L.A. Park took the El Hijo del Fantasma mask at Triplemania XXVI</span></span>'
        "On August 26, 2018 he lost a Poker de Ases match to L.A. Park at Triplemania XXVI and "
        "had to unmask.",

        "He was also King Cuerno in Lucha Underground from 2014, where he briefly took the Gift of "
        "the Gods title from Fenix, and he wrestled for Impact Wrestling from 2017. He sued El Rey "
        "Network over his Lucha Underground contract in February 2019 and was released from it "
        "that March. WWE signed him on August 14, 2019.",

        "The NXT run needs a careful read. He entered the 2020 interim Cruiserweight tournament "
        "under the El Hijo del Fantasma mask and won it. On June 10, 2020 he unmasked on NXT as "
        "Santos Escobar and formed Legado del Fantasma with Raul Mendoza and Joaquin Wilde. "
        "Wikipedia lists the reign at 321 days, which does not fit its own dates, so this page "
        "prints no length.",

        "He beat Jordan Devlin in a ladder match at TakeOver: Stand &amp; Deliver on April 8, 2021 "
        "to become undisputed champion, then lost to Kushida five days later. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2023</span>'
        '<span class="pull-cap">joined Rey Mysterio in the Latino World Order, then turned on him in November</span></span>'
        "On SmackDown from "
        "October 2022 he swapped masks with Rey Mysterio, turned on Dominik Mysterio, and brought "
        "Legado into Rey's reformed Latino World Order in March 2023. He won the US Championship "
        "Invitational that July. On November 10, 2023 he attacked Rey and left the group. At "
        "WrestleMania XL he and Dominik lost to Rey and Andrade.",

        "His last WWE contract kept him in AAA. He lost the Rey de Reyes four-way on March 14, "
        "2026, then had triceps surgery. WWE released him on April 24, 2026. In July he became "
        "Romeo Malverde. He won his first match under that name on September 27 in Ciudad Juarez "
        "and took the Jericho Cruise Oceanic Championship from Mo Jabari in November.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["CMLL", "AAA", "LU", "TNA", "NXT", "WWE", "IND"],
        promo_labels={"CMLL": "CMLL", "AAA": "AAA", "LU": "Lucha Underground", "TNA": "Impact",
                      "NXT": "NXT", "WWE": "WWE", "IND": "Indies"},
        stats=[
            ("1&times;", "NXT Cruiserweight"),
            ("1&times;", "AAA Cruiserweight"),
            ("1&times;", "AAA Latin American"),
            ("1&times;", "CMLL Middleweight"),
            ("2018",     "Mask lost"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row is sourced in the research file, from his 2009 CMLL title win to the "
              "Jericho Cruise title in November 2026. It is a documented subset, not a career count, "
              "and no career win&ndash;loss total is printed because none was verified. Turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("4", "Promotions with singles gold"),
            ("1", "NXT Cruiserweight reign"),
            ("2", "CMLL trios reigns"),
            ("1st", "AAA Cruiserweight Champion"),
        ],
        lead=("Singles gold in CMLL, AAA, Lucha Underground and NXT, plus a cruise title as Romeo "
              "Malverde."),
        rows=[
            dict(ic="NXT", name="NXT Cruiserweight Championship", count="1",
                 sub="Won the 2020 interim tournament final over Drake Maverick &middot; beat Jordan "
                     "Devlin in a ladder match for the undisputed title, April 8, 2021 &middot; lost "
                     "to Kushida, April 13, 2021"),
            dict(ic="C", name="AAA World Cruiserweight Championship", count="1",
                 sub="First champion, Triplemania XXII, August 17, 2014, unified with the Fusion "
                     "title &middot; lost to Johnny Mundo at Rey de Reyes, March 19, 2017"),
            dict(ic="LA", name="AAA Latin American Championship", count="1",
                 sub="Won with the Copa Antonio Pena, October 1, 2017 &middot; lost to Drago, "
                     "December 12, 2018"),
            dict(ic="F", name="AAA Fusion Championship", count="1",
                 sub="Triplemania XXII, 2014"),
            dict(ic="M", name="CMLL World Middleweight Championship", count="1",
                 sub="Beat Averno, July 21, 2009 &middot; lost to Negro Casas, February 14, 2010"),
            dict(ic="TR", name="CMLL World Trios Championship", count="2",
                 sub="With Hector Garza and La Mascara &middot; second reign ended May 7, 2010"),
            dict(ic="G", name="Gift of the Gods Championship", count="1",
                 sub="Lucha Underground, as King Cuerno &middot; won from Fenix and lost it back in "
                     "a ladder match a week later"),
            dict(ic="J", name="Jericho Cruise Oceanic Championship", count="1",
                 sub="As Romeo Malverde, beat Mo Jabari, reported November 10, 2026"),
            dict(ic="&#9733;", name="Tournaments", count="6",
                 sub="Copa Antonio Pena 2017 &middot; Copa La Polar 2017 &middot; Torneo Generacion "
                     "75 &middot; 2008 CMLL Trios tournament &middot; Yamaha Cup 2010 with Angelico "
                     "&middot; WWE US Championship Invitational 2023"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=("Groups in AAA, then his own in NXT, then a seat in Rey Mysterio's Latino World Order "
              "until he walked out."),
        cards=[
            dict(era="WWE &middot; 2020&ndash;2025",
                 name="Legado del Fantasma",
                 members="Santos Escobar, Raul Mendoza, Joaquin Wilde",
                 desc="Formed the night he unmasked on NXT, June 10, 2020. Still wrestling as a unit "
                      "at Worlds Collide on June 7, 2025."),
            dict(era="WWE &middot; 2023",
                 name="Latino World Order",
                 members="Rey Mysterio and invited Legado members",
                 desc="Rey reformed it on March 31, 2023. Escobar attacked Rey and left on "
                      "November 10, 2023, then threw Zelina Vega, Joaquin Wilde and Cruz Del Toro "
                      "out of Legado."),
            dict(era="AAA &middot; 2018",
                 name="Los Mercenarios",
                 members="El Hijo del Fantasma, Texano Jr., Rey Escorpion, La Mascara",
                 desc="Formed the year he lost his mask."),
            dict(era="AAA &middot; 2013&ndash;2018",
                 name="El Consejo, then La Sociedad",
                 members="Joined El Consejo at Heroes Inmortales VII",
                 desc="He arrived in AAA in October 2013 as part of El Consejo and later led La "
                      "Sociedad."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Six names in 26 years, three of them under a mask.",
        cards=[
            dict(mono="TS", era="2000", name="Top Secret",
                 desc="The first character, in a black mask with gold trim."),
            dict(mono="HF", era="2003&ndash;2020", name="El Hijo del Fantasma",
                 desc="The Phantom-style mask that told fans whose son he was. Lost to L.A. Park in "
                      "2018, worn again in NXT's 2020 tournament."),
            dict(mono="KC", era="Lucha Underground &middot; 2014&ndash;2019", name="King Cuerno",
                 desc="Briefly Gift of the Gods Champion."),
            dict(mono="JB", era="Unmasked", name="Jorge Bolly",
                 desc="His own name, listed as a ring name. He debuted in NXT under it in February "
                      "2020."),
            dict(mono="SE", era="WWE &middot; 2020&ndash;2026", name="Santos Escobar",
                 desc="Unmasked on NXT on June 10, 2020, as leader of Legado del Fantasma."),
            dict(mono="RM", era="2026&ndash;present", name="Romeo Malverde",
                 desc="Confirmed July 24, 2026 after the WWE release. He has said he will not return "
                      "to the El Hijo del Fantasma name."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Mexico City, CMLL, AAA, Lucha Underground, NXT, SmackDown and back to the indies.",
        rows=[
            dict(year="2000", title="Debut as Top Secret",
                 desc="Trained by his father, Franco Columbo and El Hijo del Gladiador."),
            dict(year="2003", title="El Hijo del Fantasma",
                 desc="Takes the Phantom-style mask and reveals El Fantasma as his father."),
            dict(year="2008", title="CMLL",
                 desc="Debuts on April 11 and wins the CMLL Trios tournament."),
            dict(year="2009", title="CMLL Middleweight Champion",
                 desc="Beats Averno on July 21 and is part of the CMLL Trio of the Year."),
            dict(year="2013", title="To AAA",
                 desc="Last CMLL match on October 15; joins El Consejo in AAA three days later."),
            dict(year="2014", title="First AAA Cruiserweight Champion",
                 desc="Wins and unifies the title at Triplemania XXII and starts as King Cuerno in "
                      "Lucha Underground."),
            dict(year="2017", title="Impact and the Copa",
                 desc="Loses the Cruiserweight title to Johnny Mundo, debuts at Slammiversary and "
                      "wins the Copa Antonio Pena."),
            dict(year="2018", title="Unmasked",
                 desc="Loses the Poker de Ases match to L.A. Park at Triplemania XXVI on August 26."),
            dict(year="2019", title="Signs with WWE",
                 desc="Leaves AAA in March, wins release from Lucha Underground, signs on August 14."),
            dict(year="2020", title="Santos Escobar",
                 desc="Wins the interim Cruiserweight tournament masked, then unmasks on June 10 and "
                      "forms Legado del Fantasma."),
            dict(year="2021", title="Undisputed, then dethroned",
                 desc="Beats Jordan Devlin in a ladder match on April 8 and loses to Kushida on April 13."),
            dict(year="2022", title="SmackDown",
                 desc="Barred from NXT after a Street Fight loss in August; debuts on SmackDown on "
                      "October 7."),
            dict(year="2023", title="LWO, then the turn",
                 desc="Joins Rey Mysterio's LWO in March, wins the US Invitational in July, and "
                      "attacks Rey in November."),
            dict(year="2024", title="WrestleMania XL",
                 desc="Loses with Dominik Mysterio to Rey and Andrade, then two US title matches to "
                      "LA Knight."),
            dict(year="2025", title="Worlds Collide and a new deal",
                 desc="Legado win at Worlds Collide in June. He re-signs in October."),
            dict(year="2026", title="Released; Romeo Malverde",
                 desc="Triceps surgery after Rey de Reyes, released April 24, renamed in July, and "
                      "a cruise title in November."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names his record keeps returning to.",
        cards=[
            dict(name="Rey Mysterio",
                 desc="A mask exchange, a seat in his LWO, a US title loss to him on September 29, "
                      "2023, the attack that ended the alliance, and a WrestleMania XL loss."),
            dict(name="Dominik Mysterio",
                 desc="Beat Escobar in March 2023 with Rhea Ripley's help. A year later they were "
                      "partners at WrestleMania XL."),
            dict(name="LA Knight",
                 desc="Beat him in two US title matches on SmackDown in 2024."),
            dict(name="Andrade", slug="andrade",
                 desc="On the other side at WrestleMania XL. Escobar beat him for a US title shot in "
                      "August 2024."),
            dict(name="Isaiah \"Swerve\" Scott", slug="swerve-strickland",
                 desc="Two NXT Cruiserweight title challenges in 2020. Escobar retained both."),
            dict(name="L.A. Park",
                 desc="Won the Poker de Ases at Triplemania XXVI that cost Escobar his mask."),
            dict(name="Drago",
                 desc="Lost a Last Man Standing match to King Cuerno in 2015 and took the AAA Latin "
                      "American title in 2018."),
            dict(name="Tony D'Angelo",
                 desc="Beat him in a Street Fight at Heatwave 2022 that barred him from NXT."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Film &amp; Games",
        lead="Lucha films from the El Hijo del Fantasma years and the WWE game credits.",
        rows=[
            dict(when="2007", title="El Fantasma Vs La Maldicion de la Piramide", kind="Film",
                 desc="As El Hijo del Fantasma."),
            dict(when="2007", title="El Fantasma Vs La Aldea de los Zoombies", kind="Film",
                 desc="As El Hijo del Fantasma."),
            dict(when="2008", title="El Fantasma Vs El Secreto de la Urna Maldita", kind="Film",
                 desc="As El Hijo del Fantasma."),
            dict(when="2021&ndash;26", title="WWE 2K22 to WWE 2K26", kind="Video game",
                 desc="Playable in five editions, after his debut in WWE SuperCard."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("1st", "AAA Cruiserweight Champion"),
            ("6", "Ring names"),
            ("4", "Promotions with singles gold"),
        ],
        rows=[
            dict(name="Undisputed NXT Cruiserweight Champion",
                 sub="Beat Jordan Devlin in a ladder match at TakeOver: Stand & Deliver on April 8, "
                     "2021."),
            dict(name="First AAA World Cruiserweight Champion",
                 sub="Won it at Triplemania XXII on August 17, 2014."),
            dict(name="Won a WWE tournament under a mask",
                 sub="Took the 2020 interim Cruiserweight tournament as El Hijo del Fantasma, then "
                     "unmasked on NXT."),
            dict(name="2023 US Championship Invitational winner",
                 sub="Rey Mysterio took the title shot after Austin Theory's attack."),
            dict(name="Champion in CMLL, AAA, Lucha Underground and NXT",
                 sub="Plus a cruise title as Romeo Malverde in 2026."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Santos_Escobar"),
        dict(k="WWE.com", v="Profile", href="https://www.wwe.com/superstars/santos-escobar"),
        dict(k="Sports Illustrated", v="WWE release while injured, April 2026",
             href="https://www.si.com/fannation/wrestling/wwe/new-details-on-wwe-releasing-santos-escobar-while-injured"),
        dict(k="Fightful", v="Romeo Malverde wins the Jericho Cruise Oceanic title",
             href="https://www.fightful.com/wrestling/romeo-malverde-santos-escobar-wins-jericho-cruise-oceanic-championship/"),
        dict(k="Fightful", v="Romeo Malverde confirmed as new ring name",
             href="https://www.fightful.com/wrestling-news/santos-escobar-confirms-romeo-malverde-as-new-ring-name"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/santos-escobar.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Santos Escobar still in WWE?",
            a="No. WWE released him on <b>April 24, 2026</b>, after triceps surgery. His last match "
              "under contract was the Rey de Reyes four-way in AAA on March 14, 2026. He now "
              "wrestles as Romeo Malverde.",
            q_ld="Is Santos Escobar still in WWE?",
            a_ld="No. WWE released Santos Escobar on April 24, 2026, after triceps surgery. He now "
                 "wrestles as Romeo Malverde."),
        dict(
            q="What is Santos Escobar's new name?",
            a="Romeo Malverde. He confirmed it on July 24, 2026. He wrestled his first match under "
              "it on September 27, 2026 in Ciudad Juarez, teaming with Blue Demon Jr.",
            q_ld="What is Santos Escobar's new ring name?",
            a_ld="Santos Escobar wrestles as Romeo Malverde, a name he confirmed on July 24, 2026."),
        dict(
            q="Is Santos Escobar El Hijo del Fantasma?",
            a="Yes. He wrestled as El Hijo del Fantasma from 2003 to 2020. L.A. Park took the mask at "
              "Triplemania XXVI in 2018. He wore it again in NXT's 2020 interim Cruiserweight "
              "tournament and unmasked as Santos Escobar on June 10, 2020.",
            q_ld="Is Santos Escobar El Hijo del Fantasma?",
            a_ld="Yes. Santos Escobar wrestled as El Hijo del Fantasma from 2003 to 2020 and unmasked "
                 "as Santos Escobar on WWE NXT on June 10, 2020."),
        dict(
            q="Who is Santos Escobar's father?",
            a="El Fantasma, a Mexican wrestler who heads the Mexico City Boxing and Professional "
              "Wrestling commission. Escobar took the name El Hijo del Fantasma in 2003 "
              "and revealed whose son he was.",
            q_ld="Who is Santos Escobar's father?",
            a_ld="Santos Escobar's father is the Mexican wrestler El Fantasma, who heads the Mexico "
                 "City Boxing and Professional Wrestling commission."),
        dict(
            q="Was Santos Escobar NXT Cruiserweight Champion?",
            a="Yes, once. He won the 2020 interim tournament final over Drake Maverick, beat Jordan "
              "Devlin in a ladder match for the undisputed title on April 8, 2021, and lost to "
              "Kushida on April 13, 2021.",
            q_ld="Was Santos Escobar NXT Cruiserweight Champion?",
            a_ld="Yes. Santos Escobar held the NXT Cruiserweight Championship once, became undisputed "
                 "champion by beating Jordan Devlin on April 8, 2021, and lost to Kushida on April "
                 "13, 2021."),
        dict(
            q="Who was in Legado del Fantasma?",
            a="Escobar formed it on NXT on June 10, 2020 with Raul Mendoza and Joaquin Wilde. Zelina "
              "Vega and Cruz Del Toro were later linked to it. He threw Vega, Wilde and Del Toro out "
              "in November 2023.",
            q_ld="Who was in Legado del Fantasma?",
            a_ld="Legado del Fantasma was formed by Santos Escobar with Raul Mendoza and Joaquin Wilde "
                 "on WWE NXT on June 10, 2020."),
        dict(
            q="Why did Santos Escobar turn on Rey Mysterio?",
            a="In the storyline he cost Rey the US title by accident at Crown Jewel on November 4, "
              "2023. On November 10 he attacked Rey and left the Latino World Order. They met at "
              "WrestleMania XL, where Rey and Andrade beat Escobar and Dominik Mysterio.",
            q_ld="When did Santos Escobar turn on Rey Mysterio?",
            a_ld="Santos Escobar attacked Rey Mysterio and left the Latino World Order on November 10, "
                 "2023, days after accidentally costing Rey the US title at Crown Jewel."),
        dict(
            q="Was Santos Escobar King Cuerno?",
            a="Yes. He was King Cuerno in Lucha Underground from 2014 to 2019 and held the Gift of "
              "the Gods title for a week after taking it from Fenix. He sued El Rey Network over the "
              "contract in 2019 and was released from it that March.",
            q_ld="Was Santos Escobar King Cuerno in Lucha Underground?",
            a_ld="Yes. Santos Escobar wrestled as King Cuerno in Lucha Underground from 2014 to 2019."),
        dict(
            q="What titles has Santos Escobar won?",
            a="The NXT Cruiserweight, AAA World Cruiserweight (its first holder), AAA Latin American, "
              "AAA Fusion and CMLL World Middleweight titles, two CMLL World Trios reigns, Lucha "
              "Underground's Gift of the Gods title, and in 2026 the Jericho Cruise Oceanic title.",
            q_ld="What titles has Santos Escobar won?",
            a_ld="Santos Escobar has held the NXT Cruiserweight, AAA World Cruiserweight, AAA Latin "
                 "American, AAA Fusion, CMLL World Middleweight and CMLL World Trios titles, the "
                 "Gift of the Gods Championship and the Jericho Cruise Oceanic Championship."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Jorge Luis Alcantar Bolly"),
        dict(label="Born", value="April 30, 1984", sub="Mexico City &middot; age 42"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm &middot; billed, per Wikipedia"),
        dict(label="Weight", value="204 lb", sub="93 kg &middot; billed, per Wikipedia"),
        dict(label="Debut", value="2000", sub="as Top Secret"),
        dict(label="Trained by", value="El Fantasma &middot; Franco Columbo",
             sub="also El Hijo del Gladiador"),
        dict(label="Mask", value="Lost August 26, 2018", sub="to L.A. Park, Triplemania XXVI"),
        dict(label="Last match", value="November 2026",
             sub="W Mo Jabari, Jericho Cruise Oceanic title"),
        dict(label="Also known as", value="El Hijo del Fantasma &middot; King Cuerno &middot; Romeo Malverde"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1984-04-30",
    bornplace="Mexico City, Mexico",
    nationality="Mexico",
    height_cm=185,
    weight_kg=93,
    ld=dict(
        alternateName=["Jorge Luis Alcantar Bolly", "El Hijo del Fantasma", "King Cuerno",
                       "Top Secret", "Jorge Bolly", "Romeo Malverde"],
        award=["NXT Cruiserweight Championship (1 reign)",
               "AAA World Cruiserweight Championship (1 reign, first champion)",
               "AAA Latin American Championship (1 reign)",
               "AAA Fusion Championship (1 reign)",
               "CMLL World Middleweight Championship (1 reign)",
               "CMLL World Trios Championship (2 reigns)",
               "Lucha Underground Gift of the Gods Championship (1 reign)",
               "Jericho Cruise Oceanic Championship (2026)"],
        knowsAbout=["Professional wrestling", "Lucha libre", "CMLL", "AAA", "WWE"],
        description="Santos Escobar is a Mexican professional wrestler, born Jorge Luis Alcantar "
                    "Bolly, the son of El Fantasma. He wrestled masked as El Hijo del Fantasma in "
                    "CMLL and AAA, was King Cuerno in Lucha Underground, held the NXT Cruiserweight "
                    "Championship and led Legado del Fantasma in WWE. Released in April 2026, he "
                    "now wrestles as Romeo Malverde.",
        sameAs=["https://en.wikipedia.org/wiki/Santos_Escobar",
                "https://www.wwe.com/superstars/santos-escobar"],
    ),
)
