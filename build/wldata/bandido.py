# -*- coding: utf-8 -*-
"""Bandido - dossier data.

Compiled November 30, 2026, FROM data/bandido.md (every claim is sourced
there). New page, nothing to harvest. Status was searched, not recalled: as of
2026-11-30 he is the reigning ROH World Champion (second reign, from April 6,
2025; record for combined days) and sits second in the Blue League of the 2026
Continental Classic, 1-0-1 with 4 points, after beating Hangman Adam Page on
November 18 and drawing Konosuke Takeshita on November 26.

Deliberate omissions:
  * No Signature section: no star ratings were opened for his matches.
  * No slot10: titles and the record carry the feats.
  * No walk-out band: the theme, "Cancion del Mariachi" (a tribute to Hector
    Garza), is named in Wikipedia but its performer is not credited in an
    opened source. It sits in the tape instead.
  * No world_titles: ROH World and PWG World are both "world" titles; a single
    number would invite dispute. The titles section lists each.
  * No real name: he is masked and it is not public.
  * No x_url / ig_url: not verified.
  * No All In 2018 row: the source gives no date. It is in the timeline.
  * Added after the first draft: two 2026 AEW World Trios title reigns with
    Hangman Adam Page and Brody King (August 5 to 30; October 17 to November
    14). The dates come from the site's own Wikipedia-sourced Hangman Page file
    plus outside headlines; the rows say "from headlines".
  * Rows for dates the source gives only loosely (BOLA 2018, Six-Man titles,
    Survival of the Fittest) are text only.
"""

ROWS = [
    # ---- Mexico and the independents
    dict(result="L", date="2015-10-05", promo="IND",
         event="Mexican independents", opponent="Ángel Blanco Jr.",
         stip="As Cielito", title="WWA World Welterweight Championship"),
    dict(result="W", date="2016-11-18", promo="IND", type="tag", landmark=True,
         event="Lucha Libre Elite", opponent="Torneo cibernético field",
         stip="First title as Bandido; inaugural champion", title="LLE Welterweight Championship"),
    dict(result="W", date="2017-09-28", promo="IND",
         event="WWA, Aguascalientes", opponent="Ángel Blanco Jr.",
         stip="Singles", title="WWA World Welterweight Championship"),
    dict(result="L", date="2018-03-23", promo="IND", type="tag",
         event="PWG", opponent="The Rascalz",
         stip="PWG debut, with Flamita", title=""),
    dict(result="L", date="2019-03-23", promo="IND", type="tag",
         event="The Crash", opponent="Jonathan Gresham and others",
         stip="Multi-person match; Gresham won", title="The Crash Cruiserweight Championship"),
    dict(result="L", date="2019-07-05", promo="IND",
         event="The Crash", opponent="Rey Horus",
         stip="Singles", title="The Crash Heavyweight Championship"),
    dict(result="W", date="2019-09-22", promo="IND", type="tag", landmark=True,
         event="PWG Battle of Los Angeles", opponent="Three-way final including Jonathan Gresham",
         stip="Won the tournament after beating Puma King, Brody King and Dragon Lee", title=""),
    dict(result="W", date="2019-12-20", promo="IND", landmark=True,
         event="PWG", opponent="Jeff Cobb",
         stip="Singles. Held the title until May 1, 2022", title="PWG World Championship"),
    dict(result="L", date="2021-12-04", promo="IND", type="tag",
         event="AAA Triplemanía Regia II", opponent="Five-way field",
         stip="El Hijo del Vikingo won the vacant title", title="AAA Mega Championship"),
    dict(result="L", date="2022-05-01", promo="IND",
         event="PWG", opponent="Daniel Garcia",
         stip="Singles. Ended a reign of over two years", title="PWG World Championship"),
    # ---- ROH
    dict(result="W", date="2019-01-12", promo="ROH", landmark=True,
         event="ROH TV taping", opponent="Mark Haskins",
         stip="ROH debut", title=""),
    dict(result="W", date="2019-01-13", promo="ROH",
         event="Honor Reigns Supreme", opponent="P.J. Black",
         stip="Singles", title=""),
    dict(result="W", date="2021-07-11", promo="ROH", landmark=True,
         event="Best in the World, Baltimore", opponent="Rush",
         stip="First major world title. Vacated December 10, 2021 after a positive COVID-19 test",
         title="ROH World Championship"),
    dict(result="L", date="2022-04-01", promo="ROH", landmark=True,
         event="Supercard of Honor XV", opponent="Jonathan Gresham",
         stip="Against the officially recognized champion", title="ROH World Championship"),
    dict(result="W", date="2025-07-11", promo="ROH",
         event="Supercard of Honor", opponent="Konosuke Takeshita",
         stip="Title defense", title="ROH World Championship"),
    dict(result="W", date="2025-08-29", promo="ROH",
         event="Death Before Dishonor", opponent="Hechicero",
         stip="Title defense", title="ROH World Championship"),
    dict(result="W", date="2026-05-15", promo="ROH",
         event="Supercard of Honor", opponent="Blake Chris<wbr>tian", opponent_html=True,
         stip="Title defense. Swerve Strickland attacked him afterward", title="ROH World Championship"),
    # ---- AEW
    dict(result="L", date="2022-09-28", promo="AEW", landmark=True,
         event="Dynamite", opponent="Chris Jericho",
         stip="AEW debut", title="ROH World Championship"),
    dict(result="L", date="2023-04-26", promo="AEW",
         event="AEW TV", opponent="Orange Cassidy",
         stip="Singles", title="AEW International Championship"),
    dict(result="L", date="2023-06-14", promo="AEW",
         event="Rampage", opponent="Konosuke Takeshita",
         stip="Singles. Wrist injury kept him out", title=""),
    dict(result="W", date="2025-02-08", promo="AEW",
         event="Collision", opponent="Bryan Keith",
         stip="In-ring return after a concussion (date computed, see .md)", title=""),
    dict(result="L", date="2025-02-22", promo="AEW",
         event="Collision", opponent="Chris Jericho",
         stip="Singles", title="ROH World Championship"),
    dict(result="W", date="2025-04-06", promo="AEW", landmark=True,
         event="Dynasty, Philadelphia", opponent="Chris Jericho",
         stip="Title vs. Mask. Second reign begins", title="ROH World Championship"),
    dict(result="W", date="2025-06-17", promo="IND",
         event="CMLL Martes de Arena México", opponent="Máscara Dorada II",
         stip="Title defense", title="ROH World Championship"),
    dict(result="W", date="2025-06-20", promo="IND", type="tag",
         event="CMLL Fantastica Mania México", opponent="Místico & Máscara Dorada",
         stip="With Hologram", title=""),
    dict(result="L", date="2025-07-12", promo="AEW", type="tag",
         event="All In", opponent="Casino Gauntlet field",
         stip="MJF won", title=""),
    dict(result="D", date="2025-07-31", promo="AEW", type="tag",
         event="Dynamite", opponent="FTR",
         stip="Eliminator final with Brody King, time-limit draw; both teams earned the title shot", title=""),
    dict(result="W", date="2025-08-24", promo="AEW", type="tag", landmark=True,
         event="Forbidden Door", opponent="FTR & The Hurt Syndicate",
         stip="Three-way, with Brody King as Brodido", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-09-12", promo="IND", type="tag",
         event="CMLL Viernes Espectacular", opponent="Galeón Fantasma",
         stip="With Brody King. Title defense", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-09-20", promo="AEW", type="tag",
         event="All Out", opponent="The Young Bucks, Hechicero & Josh Alexander, and JetSpeed",
         stip="Four-way ladder match, with Brody King", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-10-18", promo="AEW", type="tag",
         event="WrestleDream", opponent="Kazuchika Okada & Konosuke Takeshita",
         stip="With Brody King. Bandido pinned Okada", title="AEW World Tag Team Championship"),
    dict(result="L", date="2025-10-22", promo="AEW",
         event="Dynamite", opponent="Kazuchika Okada",
         stip="Singles", title="AEW Unified Championship"),
    dict(result="L", date="2025-11-22", promo="AEW", type="tag", landmark=True,
         event="Full Gear", opponent="FTR",
         stip="With Brody King. Ended a 90-day reign", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-12-24", promo="AEW",
         event="Dynamite on 34th Street", opponent="Ricochet",
         stip="Won the Dynamite Diamond Ring and a world title shot", title=""),
    dict(result="L", date="2026-01-14", promo="AEW", landmark=True,
         event="Dynamite: Maximum Carnage", opponent="MJF",
         stip="Singles", title="AEW World Championship"),
    dict(result="L", date="2026-01-18", promo="IND",
         event="CMLL Fin de Semana Internacional", opponent="Templario",
         stip="Singles", title="CMLL World Middleweight Championship"),
    dict(result="L", date="2026-03-15", promo="AEW",
         event="Revolution", opponent="Andrade El Idolo",
         stip="Non-title singles", title=""),
    dict(result="L", date="2026-05-24", promo="AEW",
         event="Double or Nothing", opponent="Swerve Strickland",
         stip="Owen Hart Cup quarterfinal", title=""),
    dict(result="L", date="2026-07-26", promo="AEW",
         event="Redemption, Montreal", opponent="Kyle Fletcher",
         stip="Singles, 26:14", title="AEW International Championship"),
    dict(result="W", date="2026-08-05", promo="AEW", type="tag", landmark=True,
         event="Dynamite: Grand Slam Mexico, Arena México", opponent="Trios title match (opponents not named in sources)",
         stip="With Hangman Adam Page and Brody King. Result from headlines", title="AEW World Trios Championship"),
    dict(result="L", date="2026-08-30", promo="AEW", type="tag",
         event="All In, Wembley Stadium", opponent="Trios Roulette Royale field",
         stip="Swerve Strickland and The New Level won. Ended a 25-day reign", title="AEW World Trios Championship"),
    dict(result="L", date="2026-09-26", promo="AEW", type="tag",
         event="All Out", opponent="Swerve Strickland & The New Level",
         stip="With Page and King. Result from a headline", title="AEW World Trios Championship"),
    dict(result="W", date="2026-10-17", promo="AEW", type="tag", landmark=True,
         event="WrestleDream, Orlando", opponent="Swerve Strickland & The New Level",
         stip="Two out of three falls, with Page and King. Result from headlines", title="AEW World Trios Championship"),
    dict(result="L", date="2026-11-14", promo="AEW", type="tag", landmark=True,
         event="Full Gear, Phoenix", opponent="Swerve Strickland, Kofi & Austin Creed",
         stip="Texas Death match. Ended a 28-day reign (computed). Result from headlines", title="AEW World Trios Championship"),
    dict(result="W", date="2026-10-06", promo="AEW", landmark=True,
         event="Dynamite: Grand Slam Paris", opponent="Kofi",
         stip="Title defense. The 19th of the reign by Wrestling Inc's count", title="ROH World Championship"),
    dict(result="W", date="2026-11-18", promo="AEW",
         event="Dynamite, Denver", opponent="Hangman Adam Page",
         stip="Continental Classic, Blue League", title=""),
    dict(result="D", date="2026-11-26", promo="AEW",
         event="Collision", opponent="Konosuke Takeshita",
         stip="Continental Classic, Blue League. 20-minute time-limit draw", title=""),
    dict(result="L", date="2026-12-04", promo="ROH", landmark=True,
         event="Final Battle, San Antonio", opponent="Mark Davis, Hechicero, Beast Mortos, Matt Sydal, Marcus Mathers",
         stip="Survival of the Fittest elimination match; Davis pinned him. Ends a 607-day reign",
         title="ROH World Championship"),
]

DATA = dict(
    slug="bandido",
    name="Bandido",
    realname="Not publicly disclosed",
    epithet="The Record Holder",
    hook="Record, ROH Reigns & Continental Classic",
    art="bandido",

    meta_desc=("Bandido: the masked Torreon luchador who won PWG's Battle of Los Angeles, holds "
               "the record for combined days as ROH World Champion, and won AEW tag gold as "
               "Brodido. Sourced record and his 2026 Continental Classic standing."),
    og_desc=("Two ROH World title reigns, a record 759 combined days, AEW tag gold with "
             "Brody King, and a 2026 Continental Classic run."),
    tw_desc="Bandido: 2 ROH World reigns, the combined-days record, AEW tag gold. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2011",
    height_imp="5&#8242;7&#8243;",
    weight_lb="211",
    vitals_tagline="Torreon, Coahuila",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Bandido_(wrestler)"),
        dict(ic="ROH", title="ROH World Champions", sub="Title history", tag="Read",
             href="https://en.wikipedia.org/wiki/List_of_ROH_World_Champions"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Two-time ROH World Champion &middot; PWG World Champion &middot; AEW Tag Team and two-time AEW Trios Champion",
    hero_tag="Torreón, Coahuila, Mexico &middot; <em>Mexican independents 2011&ndash;, ROH 2019&ndash;, "
             "AEW 2022&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW and ROH, former ROH World Champion",
    now_tail=(" &middot; lost the title to Mark Davis at Final Battle on December 4, 2026, ending a "
              "607-day reign"),
    hstats=[
        dict(value="2",    x=True,  label="ROH World Titles"),
        dict(value="759", x=False, label="Combined Days as ROH Champion"),
        dict(value="90",   x=False, label="Day AEW Tag Reign"),
        dict(value="2019", x=False, label="Battle of Los Angeles"),
    ],
    ghost_link="From Magnifico II in Torreon to the longest combined ROH World title run",
    vlabel="Est. 2011 &middot; Torreón, Coahuila",
    mono="BD",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Bandido</b> is a masked luchador from Torreón, Coahuila, born April 17, 1995. He "
        "trained at the CMLL school in Mexico City under Franco Columbo, Hijo del Gladiador and "
        "Último Guerrero, and debuted on June 19, 2011 as Magnífico II, teaming with his "
        "cousin. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2011</span>'
        '<span class="pull-cap">debut as Magnífico II, June 19</span></span>'
        "In 2015 he worked as Cielito for El Hijo del Santo's Todo x el Todo. The Bandido mask came "
        "in mid-2016 in Lucha Libre Elite, where he won that promotion's first welterweight title "
        "on November 18, 2016. His brother Gravity also wrestles.",

        "He broke out in 2018 as MexaBlood with Flamita. They won The Crash tag titles and the "
        "Progress tag titles, and Bandido reached the final round of PWG's Battle of Los Angeles. "
        "He signed with Ring of Honor late that year and beat Mark Haskins in his ROH debut on "
        "January 12, 2019. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2019</span>'
        '<span class="pull-cap">PWG Battle of Los Angeles winner, then PWG World Champion on December 20</span></span>'
        "In September 2019 he won the Battle of Los Angeles, and on December 20 he beat Jeff Cobb "
        "for the PWG World Championship. He held it until Daniel Garcia beat him on May 1, 2022.",

        "His first world title in a national promotion came on July 11, 2021, when he beat Rush for "
        "the ROH World Championship at Best in the World. He vacated it on December 10, 2021 after "
        "testing positive for COVID-19, and lost to Jonathan Gresham, the recognized champion, at "
        "Supercard of Honor XV. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">152</span>'
        '<span class="pull-cap">days in his first ROH World title reign, 2021</span></span>'
        "His AEW debut was a loss to Chris Jericho on Dynamite on September 28, 2022.",

        "Two counts on this page need care. Wikipedia's champions list credits his second ROH reign "
        "with 14 defenses as of October 16, 2026, while Wrestling Inc called his October 6 win over "
        "Kofi his 19th. His combined days are given as 710 or more by Wikipedia and Fightful, and as "
        "709 in the ROH post Fightful quoted. Either way he passed Jay Lethal's 707 days in October "
        "2026.",

        "A wrist injury in June 2023 and a concussion in December 2024 cost him most of two years. "
        "He came back in February 2025, lost to Jericho, and then took the ROH World Championship "
        "from him at Dynasty on April 6, 2025 in a Title vs. Mask match. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">90</span>'
        '<span class="pull-cap">days as AEW World Tag Team Champion with Brody King</span></span>'
        "With Brody King as Brodido he won the AEW World Tag Team Championship at Forbidden Door on "
        "August 24, 2025 and held it 90 days. He won the Dynamite Diamond Ring that December and "
        "lost to MJF for the AEW World Championship on January 14, 2026.",

        "He kept the ROH title through 2026, with defenses at Supercard of Honor in May and against "
        "Kofi at Grand Slam Paris on October 6. With Hangman Adam Page and Brody King he also held the "
        "AEW World Trios Championship twice, from August 5 to 30 and from October 17 until Swerve "
        "Strickland, Kofi and Austin Creed won it in a Texas Death match at Full Gear on November 14. "
        "He lost the ROH World title to Mark Davis in a Survival of the Fittest elimination match "
        "at Final Battle in San Antonio on December 4, 2026, ending a 607-day reign. "
        "In the Continental Classic he beat Hangman Adam Page on November 18 and drew Konosuke "
        "Takeshita over 20 minutes on November 26, which put him second in the Blue League with 4 "
        "points, behind Jay White.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["AEW", "ROH", "IND"],
        promo_labels={"AEW": "AEW", "ROH": "ROH", "IND": "Mexico, CMLL &amp; independents"},
        stats=[
            ("2&times;", "ROH World titles"),
            ("759",      "Combined ROH days"),
            ("19",       "Defenses, reign two (Wrestling Inc)"),
            ("1&times;", "AEW tag title"),
            ("2&times;", "AEW Trios titles"),
            ("4",        "Continental Classic points"),
        ],
        lead=("Every row is sourced in the research file, from a 2015 title match as Cielito to "
              "a Continental Classic draw on November 26, 2026. It is a documented subset, not a "
              "career count. No career win&ndash;loss total is printed because none was "
              "verified. Most ROH title defenses are not listed one by one. Turn spoilers on to "
              "see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",    "ROH World reigns"),
            ("759", "Combined ROH days (record)"),
            ("90",   "AEW tag reign (days)"),
            ("2",    "AEW Trios reigns"),
        ],
        lead=("World titles in ROH and PWG, tag and trios gold in AEW, and a Triple Crown in The Crash."),
        rows=[
            dict(ic="R", name="ROH World Championship", count="2",
                 sub="July 11, 2021, beat Rush at Best in the World &middot; 152 days, vacated "
                     "December 10, 2021 &middot; April 6, 2025, beat Chris Jericho in a Title vs. "
                     "Mask match at Dynasty &middot; lost to Mark Davis at Final Battle, December 4, 2026, "
                     "after 607 days &middot; combined days passed Jay Lethal's record of 707 in "
                     "October 2026"),
            dict(ic="T", name="AEW World Tag Team Championship", count="1",
                 sub="With Brody King as Brodido &middot; August 24, 2025, Forbidden Door, over FTR "
                     "and The Hurt Syndicate &middot; <b>90 days</b>, lost to FTR at Full Gear on "
                     "November 22, 2025"),
            dict(ic="T3", name="AEW World Trios Championship", count="2",
                 sub="With Hangman Adam Page and Brody King &middot; August 5, 2026 at Grand Slam Mexico, "
                     "lost August 30 at All In, 25 days &middot; October 17, 2026 at WrestleDream, two out "
                     "of three falls &middot; lost to Swerve Strickland, Kofi and Austin Creed in a Texas "
                     "Death match at Full Gear on November 14, 28 days (computed)"),
            dict(ic="P", name="PWG World Championship", count="1",
                 sub="December 20, 2019, beat Jeff Cobb &middot; lost to Daniel Garcia on May 1, 2022"),
            dict(ic="B", name="PWG Battle of Los Angeles", count="1",
                 sub="2019, over Puma King, Brody King, Dragon Lee and a three-way final"),
            dict(ic="6", name="ROH World Six-Man Tag Team Championship", count="1",
                 sub="With Rey Horus and Flamita as The Mexa Squad &middot; lost to Shane Taylor Promotions"),
            dict(ic="S", name="ROH Survival of the Fittest", count="2", sub="2021 and 2025"),
            dict(ic="D", name="Dynamite Diamond Ring", count="1",
                 sub="December 24, 2025, beat Ricochet"),
            dict(ic="C", name="The Crash Triple Crown", count="3",
                 sub="Tag Team with Flamita (March 17, 2018) &middot; Cruiserweight (2018) &middot; "
                     "Heavyweight (November 2019, Tijuana) &middot; the second Crash Triple Crown Champion"),
            dict(ic="PG", name="Progress Tag Team Championship", count="1",
                 sub="With Flamita &middot; lost to Aussie Open on September 30, 2018"),
            dict(ic="M", name="Mexican titles", count="3",
                 sub="LLE Welterweight (inaugural, 2016) &middot; WWA World Welterweight (2017) "
                     "&middot; AMLL Welterweight &middot; plus the 2017 Torneo Gran Alternativa with Laredo Kid"),
            dict(ic="&#9733;", name="Recognition", count="1",
                 sub="ESPN No. 18 of the 30 best wrestlers under 30, 2023"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Family first, then two partners who defined his tag years.",
        cards=[
            dict(era="Mexico &middot; 2011",
                 name="Los Magníficos",
                 members="Magnífico II and his cousin",
                 desc="His debut team, on June 19, 2011."),
            dict(era="2018&ndash;2020",
                 name="MexaBlood / The Mexa Squad",
                 members="Bandido, Flamita; Rey Horus in ROH",
                 desc="Crash and Progress tag titles in 2018, then the ROH Six-Man titles with Rey "
                      "Horus. The group split when Flamita turned on his partners."),
            dict(era="ROH &middot; 2019",
                 name="Lifeblood",
                 members="Bandido and others",
                 desc="The ROH group he joined soon after his January 2019 debut."),
            dict(era="AEW &middot; 2025&ndash;",
                 name="Brodido",
                 members="Bandido, Brody King",
                 desc="Formed for the July 31, 2025 tag eliminator. Won the AEW World Tag Team "
                      "Championship at Forbidden Door and held it 90 days. Both men are in the "
                      "2026 Continental Classic Blue League."),
            dict(era="AEW &middot; 2026",
                 name="With Hangman Adam Page",
                 members="Bandido, Brody King, Hangman Adam Page",
                 desc="Two AEW World Trios title reigns in 2026, against Swerve Strickland and The New "
                      "Level each time: won in Arena México, lost at All In, won back at WrestleDream, "
                      "lost at Full Gear."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names, one mask.",
        cards=[
            dict(mono="M2", era="2011", name="Magnífico II",
                 desc="The debut name, teaming with his cousin as Los Magníficos."),
            dict(mono="CI", era="2015", name="Cielito",
                 desc="For El Hijo del Santo's Todo x el Todo. Lost a WWA welterweight title match "
                      "to Ángel Blanco Jr. on October 5, 2015."),
            dict(mono="BD", era="2016&ndash;present", name="Bandido",
                 desc="Debuted in Lucha Libre Elite in mid-2016. The mask has never come off in the "
                      "ring, and he put it on the line against Chris Jericho at Dynasty 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Torreón, The Crash, PWG, ROH and AEW.",
        rows=[
            dict(year="2011", title="Debut",
                 desc="Wrestles his first match on June 19 as Magnífico II."),
            dict(year="2016", title="Bandido",
                 desc="Takes the Bandido mask in Lucha Libre Elite and wins its first welterweight title."),
            dict(year="2017", title="WWA title",
                 desc="Beats Ángel Blanco Jr. for the WWA World Welterweight title on September 28."),
            dict(year="2018", title="MexaBlood",
                 desc="Wins Crash and Progress tag titles with Flamita, debuts in PWG and AAA, and "
                      "teams with Rey Mysterio and Rey Fénix in the All In main-event six-man."),
            dict(year="2019", title="ROH and PWG",
                 desc="Debuts in ROH on January 12, debuts in NJPW, wins the Battle of Los Angeles, "
                      "and takes the PWG World title from Jeff Cobb on December 20."),
            dict(year="2021", title="ROH World Champion",
                 desc="Wins Survival of the Fittest and beats Rush for the title on July 11. Vacates "
                      "it on December 10."),
            dict(year="2022", title="AEW",
                 desc="Loses to Jonathan Gresham at Supercard XV and the PWG title to Daniel Garcia. "
                      "Debuts in AEW against Chris Jericho on September 28."),
            dict(year="2023&ndash;24", title="Injuries",
                 desc="A wrist injury on June 14, 2023, then a concussion on his ROH return at Final "
                      "Battle on December 20, 2024."),
            dict(year="2025", title="Title vs. Mask",
                 desc="Beats Jericho at Dynasty on April 6, wins the AEW tag titles with Brody King "
                      "on August 24, loses them November 22, and wins the Dynamite Diamond Ring."),
            dict(year="2026", title="The record",
                 desc="Loses to MJF for the AEW World title in January, holds the AEW Trios titles twice "
                      "with Page and King, passes Jay Lethal's combined ROH days in October, and is second in the Continental Classic Blue League as "
                      "of November 30."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents his record keeps returning to.",
        cards=[
            dict(name="Chris Jericho",
                 desc="Beat him in his AEW debut in 2022 and again in February 2025, then unmasked "
                      "his brother Gravity. Bandido took the ROH title from him at Dynasty 2025 with "
                      "his own mask at stake."),
            dict(name="Konosuke Takeshita",
                 desc="Injured his wrist in their 2023 Rampage match. Bandido beat him for the ROH "
                      "title in July 2025, and they drew over 20 minutes in the 2026 Continental "
                      "Classic."),
            dict(name="Kazuchika Okada",
                 desc="Bandido pinned him at WrestleDream 2025. Four days later Okada beat him for "
                      "the AEW Unified Championship."),
            dict(name="Jonathan Gresham",
                 desc="Took the Crash cruiserweight title from him in 2019, was in the Battle of Los "
                      "Angeles final that year, and beat him at Supercard of Honor XV."),
            dict(name="Swerve Strickland",
                 desc="Attacked Bandido after Supercard of Honor 2026 and eliminated him from the "
                      "Owen Hart Cup nine days later. With The New Level he traded the trios titles "
                      "with Bandido's team three times that autumn, ending with a Texas Death match "
                      "at Full Gear."),
            dict(name="FTR",
                 desc="A time-limit draw in the 2025 eliminator final, a title win over them at "
                      "Forbidden Door, and the title loss to them at Full Gear."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Recognition",
        lead="Little outside the ring has been documented. What is sourced is here.",
        rows=[
            dict(when="2023", title="ESPN under-30 list", kind="Press",
                 desc="No. 18 of the 30 best wrestlers under 30."),
            dict(when="2026", title="ROH record coverage", kind="Press",
                 desc="Fightful and ROH marked his passing Jay Lethal's combined-days record on "
                      "October 16, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Bandido_(wrestler)"),
        dict(k="Wikipedia", v="List of ROH World Champions",
             href="https://en.wikipedia.org/wiki/List_of_ROH_World_Champions"),
        dict(k="Fightful", v="Bandido passes Jay Lethal's record", href="https://www.fightful.com/?p=334201"),
        dict(k="Wrestling Inc", v="Kofi on the Grand Slam Paris loss",
             href="https://www.wrestlinginc.com/2280808/kofi-roh-world-title-bandido-aew-dynamite-grand-slam-paris/"),
        dict(k="Wrestling Attitude", v="Continental Classic standings after November 26",
             href="https://www.wrestlingattitude.com/2026/11/continental-classic-2026-standings-collision-2.html"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/bandido.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Bandido still ROH World Champion?",
            a="No. Mark Davis won the title at Final Battle on <b>December 4, 2026</b>, in a Survival "
              "of the Fittest elimination match. Bandido's second reign had begun on April 6, 2025 "
              "at Dynasty and lasted 607 days.",
            q_ld="Is Bandido still ROH World Champion?",
            a_ld="No. Bandido lost the ROH World Championship to Mark Davis at ROH Final Battle on "
                 "December 4, 2026, ending a 607-day reign that began at AEW Dynasty on April 6, 2025."),
        dict(
            q="How is Bandido doing in the 2026 Continental Classic?",
            a="He is in the Blue League. He beat Hangman Adam Page on November 18 and drew Konosuke "
              "Takeshita on November 26. That left him <b>second, 1-0-1 with 4 points</b>, behind Jay "
              "White's 6. The final is listed for Worlds End on December 19.",
            q_ld="How is Bandido doing in the 2026 AEW Continental Classic?",
            a_ld="After the November 26, 2026 AEW Collision, Bandido was second in the Continental "
                 "Classic Blue League with a 1-0-1 record and 4 points, behind Jay White. He beat "
                 "Hangman Adam Page and drew with Konosuke Takeshita."),
        dict(
            q="Who has held the ROH World title the longest in total?",
            a="Bandido. He passed Jay Lethal's 707 combined days in October 2026. Wikipedia counts "
              "his total at 710 or more days while the reign ran; by the dates the two reigns add to <b>759</b> days (152 and 607). Samoa Joe still holds the "
              "longest single reign, 645 days.",
            q_ld="Who has held the ROH World Championship for the most combined days?",
            a_ld="Bandido holds the record for most combined days as ROH World Champion, passing Jay "
                 "Lethal's 707 days in October 2026. Samoa Joe holds the longest single reign at 645 days."),
        dict(
            q="How many times has Bandido defended the ROH title in his second reign?",
            a="Sources differ. Wrestling Inc called his October 6, 2026 win over Kofi his <b>19th</b> "
              "defense, the sixth most for a single reign. Wikipedia's list showed 14 as of October 16.",
            q_ld="How many ROH World title defenses has Bandido made in his second reign?",
            a_ld="Wrestling Inc counted Bandido's October 6, 2026 win over Kofi as his 19th successful "
                 "defense of the second reign. Wikipedia's list of champions showed 14 defenses as of "
                 "October 16, 2026."),
        dict(
            q="Is Bandido an AEW World Trios Champion?",
            a="Not as of November 30, 2026. He won the trios titles twice in 2026 with Hangman Adam Page "
              "and Brody King, most recently at WrestleDream on October 17. Swerve Strickland, Kofi and "
              "Austin Creed took them in a Texas Death match at <b>Full Gear on November 14</b>.",
            q_ld="Is Bandido an AEW World Trios Champion?",
            a_ld="No. As of November 30, 2026, Bandido does not hold the AEW World Trios Championship. "
                 "He held it twice in 2026 with Hangman Adam Page and Brody King, losing it at AEW Full "
                 "Gear on November 14, 2026."),
        dict(
            q="Who is Bandido's tag partner in AEW?",
            a="Brody King. As Brodido they won the AEW World Tag Team Championship at Forbidden Door "
              "on August 24, 2025 and lost it to FTR at Full Gear after 90 days.",
            q_ld="Who is Bandido's AEW tag team partner?",
            a_ld="Bandido teams with Brody King as Brodido. They won the AEW World Tag Team "
                 "Championship at Forbidden Door on August 24, 2025 and held it for 90 days."),
        dict(
            q="What is Bandido's real name?",
            a="It is not public. He is a masked luchador and has never been unmasked in the ring. He "
              "risked the mask against Chris Jericho at Dynasty 2025 and won.",
            q_ld="What is Bandido's real name?",
            a_ld="Bandido's real name is not publicly known. He is a masked luchador from Torreon, "
                 "Coahuila, Mexico, born April 17, 1995."),
        dict(
            q="Is Gravity Bandido's brother?",
            a="Yes. Gravity is his younger brother. Chris Jericho unmasked Gravity at Revolution Zero "
              "Hour on March 9, 2025, which set up Bandido's Title vs. Mask win at Dynasty.",
            q_ld="Is Gravity related to Bandido?",
            a_ld="Yes. Gravity is Bandido's younger brother. Chris Jericho unmasked Gravity on March 9, "
                 "2025, before Bandido beat Jericho for the ROH World Championship at AEW Dynasty."),
        dict(
            q="Has Bandido challenged for the AEW World Championship?",
            a="Yes. He won the Dynamite Diamond Ring from Ricochet on December 24, 2025 and lost to "
              "MJF for the AEW World Championship on January 14, 2026.",
            q_ld="Has Bandido challenged for the AEW World Championship?",
            a_ld="Yes. Bandido lost to MJF in an AEW World Championship match on Dynamite on January "
                 "14, 2026, after winning the Dynamite Diamond Ring."),
        dict(
            q="What are Bandido's finishers?",
            a="The <b>X Knee</b> and the <b>21 Plex</b>, a rolling German suplex. His entrance theme is "
              "&ldquo;Canción del Mariachi,&rdquo; a tribute to Héctor Garza.",
            q_ld="What are Bandido's finishing moves?",
            a_ld="Bandido's finishers are the X Knee and the 21 Plex, a rolling German suplex."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Not public", sub="masked luchador"),
        dict(label="Born", value="April 17, 1995", sub="Torreón, Coahuila, Mexico &middot; age 31"),
        dict(label="Height", value="5&#8242;7&#8243;", sub="170 cm, billed"),
        dict(label="Weight", value="211 lb", sub="95.7 kg, billed"),
        dict(label="Trained by", value="Franco Columbo &middot; Hijo del Gladiador",
             sub="and Último Guerrero, CMLL school"),
        dict(label="Debut", value="June 19, 2011", sub="as Magnífico II"),
        dict(label="AEW debut", value="September 28, 2022", sub="Dynamite, vs Chris Jericho"),
        dict(label="Last match", value="November 26, 2026", sub="D, Takeshita, Continental Classic"),
        dict(label="Finishers", value="X Knee &middot; 21 Plex"),
        dict(label="Theme", value="Canción del Mariachi", sub="tribute to Héctor Garza"),
        dict(label="Family", value="Gravity (brother)", sub="cousins Magia Blanca and Myzteziz Jr."),
        dict(label="Also known as", value="Magnífico II &middot; Cielito"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1995-04-17",
    bornplace="Torreon, Coahuila, Mexico",
    nationality="Mexico",
    height_cm=170,
    weight_kg=96,
    ld=dict(
        alternateName=["El Bandido", "Magnifico II", "Cielito"],
        award=["ROH World Championship (2 reigns, 2021; 2025-2026)",
               "AEW World Tag Team Championship (1 reign, with Brody King, 2025)",
               "AEW World Trios Championship (2 reigns, with Hangman Adam Page and Brody King, 2026)",
               "PWG World Championship (1 reign, 2019-2022)",
               "PWG Battle of Los Angeles (2019)",
               "ROH World Six-Man Tag Team Championship (1 reign)",
               "ROH Survival of the Fittest (2021, 2025)",
               "Dynamite Diamond Ring (2025)"],
        knowsAbout=["Professional wrestling", "Lucha libre", "Ring of Honor", "All Elite Wrestling"],
        description="Bandido is a masked Mexican professional wrestler from Torreon, Coahuila, "
                    "signed to All Elite Wrestling and Ring of Honor. He is a two-time ROH World "
                    "Champion who holds the record for most combined days with the title, a former "
                    "AEW World Tag Team Champion with Brody King, and a former PWG World Champion.",
        sameAs=["https://en.wikipedia.org/wiki/Bandido_(wrestler)"],
    ),
)
