# -*- coding: utf-8 -*-
"""Ricochet - dossier data.

Compiled November 9, 2026, FROM data/ricochet.md (every claim is sourced there).
New page: nothing harvested. Status was searched, not recalled: as of 2026-11-09
he is an active AEW wrestler who leads The Demand with Gates of Agony. His most
recent verified match is the Clockwork Carnage for the AEW World Championship at
WrestleDream on October 17, 2026, which Will Ospreay won. No later match was found.

Sections and deliberate omissions:
  * slot5 is "before" (Chikara, Dragon Gate, Lucha Underground, NJPW, PWG). His
    one real faction, The Demand, sits in personas, career and the FAQ.
  * No Signature section: no star rating was confirmed in an opened source. The
    viral 2016 Ospreay match is in the prose, with no result, because the result
    was not confirmed either.
  * No walk-out theme band: entrance theme not verified.
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total. record.total is the honest row count.
  * Lucha Underground rows use air dates where the source gives them, and the
    taping dates are stated. The Ultima Lucha rows are flagged in the .md.
  * "4 world titles" counts each promotion's top title: Open the Dream Gate (1),
    Lucha Underground Championship (2), PWG World Championship (1). The rule is
    printed on the page. He has never held a WWE or AEW world title.
"""

ROWS = [
    # ---- Chikara, Evolve and other indies
    dict(result="W", date="2007-10-27", promo="IND", landmark=True,
         event="Chikara", opponent="Chuck Taylor",
         stip="Singles, wrestling as Helios", title="Chikara Young Lions Cup"),
    dict(result="L", date="2008-05-15", promo="IND",
         event="Chikara, Rey de Voladores", opponent="Incognito",
         stip="Tournament final", title=""),
    dict(result="W", date="2010-01-16", promo="IND",
         event="Evolve 1", opponent="Arik Cannon",
         stip="Singles. Evolve debut", title=""),
    dict(result="L", date="2012-01-14", promo="IND",
         event="Evolve", opponent="Johnny Gargano",
         stip="Singles challenge", title="Open the Freedom Gate"),
    # ---- Dragon Gate and DGUSA
    dict(result="W", date="2011-11-19", promo="DG", landmark=True,
         event="Dragon Gate", opponent="Pac",
         stip="Singles", title="Open the Brave Gate"),
    dict(result="L", date="2012-05-06", promo="DG",
         event="Dragon Gate", opponent="Dragon Kid",
         stip="Singles", title="Open the Brave Gate"),
    dict(result="W", date="2013-05-25", promo="DG", landmark=True,
         event="King of Gate 2013", opponent="Shingo Takagi",
         stip="Tournament final", title="King of Gate"),
    dict(result="L", date="2013-08-30", promo="DG", type="tag",
         event="Dragon Gate", opponent="Dragon Kid & K-Ness",
         stip="Tag, with Naruki Doi", title="Open the Twin Gate"),
    dict(result="W", date="2014-03-02", promo="DG", landmark=True,
         event="Dragon Gate", opponent="Masato Yoshino",
         stip="Singles. Dragon Gate's top title", title="Open the Dream Gate"),
    dict(result="W", date="2014-04-04", promo="DG", landmark=True,
         event="Dragon Gate USA", opponent="Johnny Gargano",
         stip="Singles. DGUSA's top title", title="Open the Freedom Gate"),
    dict(result="L", date="2014-05-05", promo="DG",
         event="Dragon Gate", opponent="Yamato",
         stip="Singles", title="Open the Dream Gate"),
    dict(result="L", date="2014-11-16", promo="DG",
         event="Dragon Gate USA", opponent="Johnny Gargano",
         stip="Singles", title="Open the Freedom Gate"),
    dict(result="W", date="2017-11-03", promo="DG",
         event="Dragon Gate", opponent="Eita",
         stip="Singles. Farewell tour return", title=""),
    # ---- PWG
    dict(result="L", date="2010-09-05", promo="PWG",
         event="Battle of Los Angeles 2010", opponent="Claudio Castagnoli",
         stip="Tournament. PWG debut", title=""),
    dict(result="W", date="2014-08-31", promo="PWG", type="tag", landmark=True,
         event="Battle of Los Angeles 2014", opponent="Johnny Gargano & Roderick Strong",
         stip="Three-way final", title="Battle of Los Angeles"),
    dict(result="W", date="2017-09-03", promo="PWG", type="tag", landmark=True,
         event="Battle of Los Angeles 2017", opponent="Jeff Cobb & Keith Lee",
         stip="Three-way final. First two-time winner", title="Battle of Los Angeles"),
    dict(result="W", date="2017-10-21", promo="PWG", landmark=True,
         event="PWG", opponent="Chuck Taylor",
         stip="Singles", title="PWG World Championship"),
    # ---- Lucha Underground (as Prince Puma)
    dict(result="L", date="2014-10-29", promo="LU", landmark=True,
         event="Lucha Underground, first episode", opponent="Johnny Mundo",
         stip="Singles, as Prince Puma", title=""),
    dict(result="W", date="2015-01-07", promo="LU", type="tag", landmark=True,
         event="Lucha Underground", opponent="The Aztec Warfare field",
         stip="20-person Aztec Warfare. Taped October 5, 2014; inaugural champion",
         title="Lucha Underground Championship"),
    dict(result="W", date="2015-01-14", promo="LU",
         event="Lucha Underground", opponent="Fenix",
         stip="Singles. First defense", title="Lucha Underground Championship"),
    dict(result="W", date="2015-03-25", promo="LU",
         event="Lucha Underground", opponent="Brian Cage",
         stip="Singles", title="Lucha Underground Championship"),
    dict(result="L", date="2015-04-19", promo="LU",
         event="Ultima Lucha", opponent="Mil Muertes",
         stip="Singles. Date as given by Wikipedia; it reads as the taping",
         title="Lucha Underground Championship"),
    dict(result="W", date="2017-10-18", promo="LU", landmark=True,
         event="Ultima Lucha Tres", opponent="Johnny Mundo",
         stip="Singles. Aired October 18, 2017, taped June 26, 2016; Pentagon Dark cashed in and took the title that night",
         title="Lucha Underground Championship"),
    # ---- NJPW
    dict(result="W", date="2014-06-08", promo="NJPW", landmark=True,
         event="Best of the Super Juniors XXI final", opponent="Kushida",
         stip="Tournament final, after beating Ryusuke Taguchi in the semifinal",
         title="Best of the Super Juniors"),
    dict(result="L", date="2014-06-21", promo="NJPW",
         event="Dominion 6.21", opponent="Kota Ibushi",
         stip="Singles", title="IWGP Junior Heavyweight Championship"),
    dict(result="L", date="2015-08-16", promo="NJPW",
         event="NJPW", opponent="Kushida",
         stip="Singles", title="IWGP Junior Heavyweight Championship"),
    dict(result="W", date="2015-11-07", promo="NJPW", type="tag",
         event="NJPW", opponent="Roppongi Vice",
         stip="Tournament final, with Matt Sydal", title="Super Jr. Tag Tournament"),
    dict(result="L", date="2016-04-10", promo="NJPW", type="tag",
         event="NJPW", opponent="Roppongi Vice",
         stip="Tag, with Matt Sydal", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2016-06-19", promo="NJPW", type="tag",
         event="NJPW", opponent="The Young Bucks and two other teams",
         stip="Four-way tag, with Matt Sydal. The Young Bucks won",
         title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="W", date="2016-07-03", promo="NJPW", type="tag", landmark=True,
         event="NJPW", opponent="The Elite",
         stip="Six-man, with Matt Sydal & Satoshi Kojima",
         title="NEVER Openweight 6-Man Tag Team Championship"),
    dict(result="W", date="2016-09-25", promo="NJPW", type="tag",
         event="NJPW", opponent="Adam Cole & The Young Bucks",
         stip="Six-man, with David Finlay & Satoshi Kojima",
         title="NEVER Openweight 6-Man Tag Team Championship"),
    dict(result="L", date="2017-01-04", promo="NJPW", type="tag",
         event="Wrestle Kingdom 11", opponent="Los Ingobernables de Japon",
         stip="Gauntlet, with David Finlay & Satoshi Kojima",
         title="NEVER Openweight 6-Man Tag Team Championship"),
    dict(result="W", date="2017-04-04", promo="NJPW", type="tag",
         event="NJPW", opponent="Los Ingobernables de Japon",
         stip="Six-man, with Ryusuke Taguchi & Hiroshi Tanahashi",
         title="NEVER Openweight 6-Man Tag Team Championship"),
    dict(result="L", date="2017-04-29", promo="NJPW",
         event="NJPW", opponent="Hiromu Takahashi",
         stip="Singles", title="IWGP Junior Heavyweight Championship"),
    dict(result="W", date="2017-08-13", promo="NJPW", type="tag",
         event="NJPW", opponent="The Young Bucks",
         stip="Tag, with Ryusuke Taguchi", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2017-10-09", promo="NJPW", type="tag",
         event="NJPW", opponent="Roppongi 3K",
         stip="Tag, with Ryusuke Taguchi", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2025-01-05", promo="NJPW",
         event="Wrestle Dynasty", opponent="Zack Sabre Jr.",
         stip="Singles. Answer to his Power Struggle 2024 challenge", title=""),
    dict(result="W", date="2026-02-27", promo="NJPW",
         event="The New Beginning USA", opponent="Taiji Ishimori",
         stip="Singles", title="AEW National Championship"),
    # ---- WWE: NXT
    dict(result="W", date="2018-02-02", promo="WWE",
         event="NXT (dark match)", opponent="Fabian Aichner",
         stip="Singles. First WWE match", title=""),
    dict(result="L", date="2018-04-07", promo="WWE", type="tag",
         event="NXT TakeOver: New Orleans", opponent="The ladder match field",
         stip="Six-man ladder match. Adam Cole won", title=""),
    dict(result="W", date="2018-06-16", promo="WWE",
         event="NXT TakeOver: Chicago II", opponent="Velveteen Dream",
         stip="Singles", title=""),
    dict(result="W", date="2018-08-18", promo="WWE", landmark=True,
         event="NXT TakeOver: Brooklyn IV", opponent="Adam Cole",
         stip="Singles. First WWE title", title="NXT North American Championship"),
    dict(result="W", date="2018-10-10", promo="WWE", type="tag",
         event="NXT", opponent="Adam Cole & Pete Dunne",
         stip="Triple threat", title="NXT North American Championship"),
    dict(result="W", date="2018-11-17", promo="WWE", type="tag",
         event="NXT TakeOver: WarGames", opponent="The Undisputed Era",
         stip="WarGames, with Pete Dunne & The War Raiders", title=""),
    dict(result="L", date="2019-01-26", promo="WWE", landmark=True,
         event="NXT TakeOver: Phoenix", opponent="Johnny Gargano",
         stip="Singles. Ended a 161-day reign", title="NXT North American Championship"),
    dict(result="L", date="2019-04-05", promo="WWE", type="tag",
         event="NXT TakeOver: New York", opponent="The War Raiders",
         stip="Tag, with Aleister Black. Last NXT match", title="NXT Tag Team Championship"),
    # ---- WWE: main roster
    dict(result="W", date="2019-02-18", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Bobby Lashley & Lio Rush",
         stip="Tag, with Finn Balor. Main roster debut", title=""),
    dict(result="W", date="2019-06-23", promo="WWE", landmark=True,
         event="Stomping Grounds", opponent="Samoa Joe",
         stip="Singles. First main roster title", title="WWE United States Championship"),
    dict(result="W", date="2019-07-01", promo="WWE",
         event="Raw", opponent="AJ Styles",
         stip="Singles. The O.C. attacked him afterward", title="WWE United States Championship"),
    dict(result="L", date="2019-07-14", promo="WWE",
         event="Extreme Rules", opponent="AJ Styles",
         stip="Singles. Ended a 21-day reign", title="WWE United States Championship"),
    dict(result="L", date="2019-08-11", promo="WWE",
         event="SummerSlam", opponent="AJ Styles",
         stip="Singles", title="WWE United States Championship"),
    dict(result="W", date="2020-02-03", promo="WWE", type="tag",
         event="Raw", opponent="Seth Rollins & Bobby Lashley",
         stip="Triple threat. Earned a WWE Championship match", title=""),
    dict(result="L", date="2020-02-27", promo="WWE", landmark=True,
         event="Super ShowDown", opponent="Brock Lesnar",
         stip="Singles. Over in under two minutes", title="WWE Championship"),
    dict(result="W", date="2021-06-21", promo="WWE",
         event="Raw", opponent="AJ Styles",
         stip="Money in the Bank qualifier", title=""),
    dict(result="W", date="2022-03-04", promo="WWE", landmark=True,
         event="SmackDown", opponent="Sami Zayn",
         stip="Singles. Johnny Knoxville helped", title="WWE Intercontinental Championship"),
    dict(result="W", date="2022-03-11", promo="WWE",
         event="SmackDown", opponent="Sami Zayn",
         stip="Singles rematch", title="WWE Intercontinental Championship"),
    dict(result="W", date="2022-04-01", promo="WWE", type="tag",
         event="SmackDown", opponent="Angel Garza & Humberto Carrillo",
         stip="Triple threat", title="WWE Intercontinental Championship"),
    dict(result="L", date="2022-06-10", promo="WWE", landmark=True,
         event="SmackDown", opponent="Gunther",
         stip="Singles. Ended a 98-day reign", title="WWE Intercontinental Championship"),
    dict(result="L", date="2022-06-24", promo="WWE",
         event="SmackDown", opponent="Gunther",
         stip="Singles rematch", title="WWE Intercontinental Championship"),
    dict(result="W", date="2022-12-02", promo="WWE", landmark=True,
         event="SmackDown", opponent="Santos Escobar",
         stip="Tournament final", title="SmackDown World Cup"),
    dict(result="L", date="2022-12-16", promo="WWE",
         event="SmackDown", opponent="Gunther",
         stip="Singles", title="WWE Intercontinental Championship"),
    dict(result="L", date="2023-02-10", promo="WWE", type="tag",
         event="SmackDown", opponent="The Usos",
         stip="Tag title shot, with Braun Strowman, after winning a contender tournament", title=""),
    dict(result="W", date="2023-05-29", promo="WWE",
         event="Raw", opponent="The Miz",
         stip="Money in the Bank qualifier", title=""),
    dict(result="L", date="2023-08-05", promo="WWE",
         event="SummerSlam", opponent="Logan Paul",
         stip="Singles. Paul used brass knuckles", title=""),
    dict(result="W", date="2024-05-03", promo="WWE", landmark=True,
         event="WWE Speed", opponent="Johnny Gargano",
         stip="Tournament final. Taped April 26; inaugural champion", title="WWE Speed Championship"),
    dict(result="L", date="2024-06-14", promo="WWE",
         event="WWE Speed", opponent="Andrade",
         stip="Singles. Taped June 7; ended a 42-day reign", title="WWE Speed Championship"),
    # ---- AEW, ROH and CMLL
    dict(result="L", date="2024-08-25", promo="AEW", type="tag", landmark=True,
         event="All In", opponent="The Casino Gauntlet field",
         stip="Casino Gauntlet. AEW debut", title=""),
    dict(result="L", date="2024-11-23", promo="AEW",
         event="Full Gear", opponent="Konosuke Takeshita",
         stip="Singles", title=""),
    dict(result="L", date="2024-12-28", promo="AEW",
         event="Worlds End", opponent="Kazuchika Okada",
         stip="Semifinal, after winning the Gold League", title="Continental Classic"),
    dict(result="W", date="2025-02-05", promo="AEW",
         event="Dynamite", opponent="Swerve Strickland",
         stip="Singles. Took the Embassy robe", title=""),
    dict(result="L", date="2025-03-09", promo="AEW",
         event="Revolution", opponent="Swerve Strickland",
         stip="Singles. Lost the robe back", title=""),
    dict(result="W", date="2025-03-15", promo="AEW",
         event="Collision", opponent="Katsuyori Shibata",
         stip="Eliminator semifinal", title=""),
    dict(result="L", date="2025-04-06", promo="AEW", type="tag",
         event="Dynasty", opponent="Kenny Omega & Mike Bailey",
         stip="Three-way. Omega retained", title="AEW International Championship"),
    dict(result="W", date="2025-05-25", promo="AEW",
         event="Double or Nothing", opponent="Mark Briscoe",
         stip="Stretcher match", title=""),
    dict(result="W", date="2025-06-26", promo="CMLL",
         event="Fantastica Mania", opponent="Volador Jr.",
         stip="Singles. CMLL debut", title=""),
    dict(result="W", date="2025-08-24", promo="AEW", type="tag",
         event="Forbidden Door", opponent="JetSpeed & Michael Oku",
         stip="Trios, with Gates of Agony", title=""),
    dict(result="W", date="2025-09-20", promo="AEW", type="tag",
         event="All Out", opponent="The Hurt Syndicate",
         stip="Trios, with Gates of Agony. Ricochet pinned MVP", title=""),
    dict(result="L", date="2025-10-07", promo="AEW", type="tag",
         event="Title Tuesday", opponent="The Hurt Syndicate",
         stip="Street fight, with Gates of Agony", title=""),
    dict(result="L", date="2025-10-18", promo="AEW", type="tag",
         event="WrestleDream", opponent="The Hurt Syndicate",
         stip="Tornado trios, with Gates of Agony", title=""),
    dict(result="W", date="2025-11-22", promo="AEW", type="tag", landmark=True,
         event="Full Gear", opponent="The Casino Gauntlet field",
         stip="Casino Gauntlet. Inaugural champion", title="AEW National Championship"),
    dict(result="W", date="2025-12-05", promo="ROH",
         event="ROH Final Battle", opponent="Dalton Castle",
         stip="Singles", title="AEW National Championship"),
    dict(result="W", date="2026-01-16", promo="CMLL",
         event="CMLL International Weekend", opponent="Titan",
         stip="Singles", title="AEW National Championship"),
    dict(result="L", date="2026-03-15", promo="AEW", type="tag", landmark=True,
         event="Revolution", opponent="The Blackjack battle royal field",
         stip="21-man battle royal. Jack Perry won; ended a 113-day reign",
         title="AEW National Championship"),
    dict(result="W", date="2026-04-12", promo="AEW", landmark=True,
         event="Dynasty", opponent="Chris Jericho",
         stip="Singles. Won with Jericho's Lionsault, renamed the Ricosault", title=""),
    dict(result="W", date="2026-04-25", promo="AEW",
         event="Collision", opponent="Chris Jericho",
         stip="Pinned Jericho again", title=""),
    dict(result="L", date="2026-05-24", promo="AEW", type="tag",
         event="Double or Nothing", opponent="Chris Jericho's team",
         stip="Stadium Stampede; Bobby Lashley was on Jericho's side", title=""),
    dict(result="W", date="2026-07-29", promo="AEW", type="tag", landmark=True,
         event="Dynamite", opponent="The Conglomeration",
         stip="Trios, with Gates of Agony", title="AEW World Trios Championship"),
    dict(result="L", date="2026-08-05", promo="AEW", type="tag",
         event="Grand Slam Mexico", opponent="Adam Page & Brodido",
         stip="Trios, with Gates of Agony", title="AEW World Trios Championship"),
    dict(result="L", date="2026-10-17", promo="AEW", type="tag", landmark=True,
         event="WrestleDream", opponent="The Clockwork Carnage field",
         stip="Eight-man Clockwork Carnage. Will Ospreay retained; most recent verified match",
         title="AEW World Championship"),
]

DATA = dict(
    slug="ricochet",
    name="Ricochet",
    realname="Trevor Mann",
    epithet="Formerly Prince Puma",
    hook="Record, Titles & Prince Puma",
    art="ricochet",

    meta_desc=("Ricochet (Trevor Mann): Helios in Chikara, Dream Gate champion, Prince Puma in "
               "Lucha Underground, 2014 Super Juniors winner, WWE US, IC and first Speed champion, "
               "and the first AEW National Champion. Sourced record and titles."),
    og_desc=("From Helios and Prince Puma to the 2014 Super Juniors, NXT, WWE's US and IC titles, "
             "and the first AEW National title. The sourced record."),
    tw_desc="Ricochet: Prince Puma, 2014 Super Juniors winner, WWE US and IC champion, first AEW National Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2003",
    height_imp="5&#8242;9&#8243;",
    weight_lb="188",
    world_titles="4",
    vitals_tagline="Three promotions, three inaugural titles",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="WWE", title="WWE Alumni Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/ricochet"),
        dict(ic="2K", title="WWE 2K", sub="Playable in 2K19 through 2K24", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Super Juniors 2014 &middot; Prince Puma &middot; WWE US, IC and Speed gold &middot; first AEW National Champion",
    hero_tag="Alton, Illinois &middot; <em>Chikara, Dragon Gate, Lucha Underground, NJPW, PWG, "
             "WWE 2018&ndash;2024, AEW 2024&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, leader of The Demand",
    now_tail=(" &middot; with Gates of Agony; most recently in the Clockwork Carnage for the AEW "
              "World Championship at WrestleDream on October 17, 2026"),
    hstats=[
        dict(value="4",   x=True,  label="World Titles"),
        dict(value="3",   x=True,  label="Inaugural Champion"),
        dict(value="161", x=False, label="Day NXT N.A. Reign"),
        dict(value="2",   x=True,  label="Battle of L.A. Wins"),
    ],
    ghost_link="From Helios and Prince Puma to the first AEW National title",
    vlabel="Est. 2003 &middot; Alton, Illinois",
    mono="R",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Ricochet</b> is Trevor Mann, born October 11, 1988 in Alton, Illinois. He debuted as "
        "a teenager in 2003 and spent fifteen years on the independent circuit and in Japan before "
        "WWE signed him. In Chikara he wrestled under a mask as Helios and won the Young Lions Cup "
        "from his trainer Chuck Taylor on October 27, 2007. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">inaugural titles: Lucha Underground 2015, WWE Speed 2024, AEW National 2025</span></span>'
        "Dragon Gate brought him to Japan in December 2010. He won the Open the Brave Gate title "
        "from Pac on November 19, 2011, and in 2014 he held Open the Dream Gate, the company's top "
        "title, and DGUSA's Open the Freedom Gate at the same time.",

        "In 2014 he became Prince Puma for Lucha Underground. Puma lost to "
        '<a href="/wrestlers/john-morrison/">Johnny Mundo</a> on the first episode and then won '
        "the 20-person Aztec Warfare to become the first Lucha Underground Champion, aired January "
        "7, 2015. Mil Muertes took the belt at Ultima Lucha. The show ended its third season where "
        "it began: Puma beat Mundo for the title at Ultima Lucha Tres and lost it the same night "
        "when Pentagon Dark cashed in.",

        "New Japan ran alongside. He won Best of the Super Juniors on June 8, 2014 by beating "
        "Kushida in the final, at the time the youngest winner of the tournament and its second "
        "American winner. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2014</span>'
        '<span class="pull-cap">Best of the Super Juniors winner, the youngest winner up to then</span></span>'
        "He held the IWGP Junior Heavyweight Tag Team Championship three times, twice with Matt "
        "Sydal and once with Ryusuke Taguchi, and the NEVER Openweight 6-Man title three times. "
        "His May 27, 2016 Super Juniors match with Will Ospreay went viral, and Ospreay was still "
        "talking about it on its tenth anniversary. He also won PWG's Battle of Los Angeles twice, "
        "in 2014 and 2017, the first man to do it.",

        "WWE announced his signing on January 16, 2018. He beat Adam Cole for the NXT North "
        "American Championship at TakeOver: Brooklyn IV on August 18, 2018 and held it 161 days. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">21</span>'
        '<span class="pull-cap">days as United States Champion, June 23 to July 14, 2019</span></span>'
        "On the main roster he beat Samoa Joe for the United States title at Stomping Grounds in "
        "2019, lost to Brock Lesnar in under two minutes in a 2020 WWE Championship match, and won "
        "the Intercontinental title from Sami Zayn on March 4, 2022. Gunther ended that reign after "
        "98 days. In 2024 he beat Johnny Gargano to become the first WWE Speed Champion, then left "
        "when his contract ended on June 30.",

        "One counting note. This page credits him with four world titles: one Open the Dream "
        "Gate, two Lucha Underground Championships and one PWG World Championship. Each was the "
        "top title of its promotion. He has never held the WWE Championship, the World "
        "Heavyweight Championship or the AEW World Championship.",

        "He debuted in AEW in the Casino Gauntlet at All In on August 25, 2024. He turned heel on "
        "January 1, 2025 by attacking Swerve Strickland with scissors, and formed The Demand with "
        "Gates of Agony. On November 22, 2025 he won the Casino Gauntlet at Full Gear to become "
        "the first AEW National Champion and held it 113 days. In 2026 he beat Chris Jericho at "
        "Dynasty with Jericho's own Lionsault, and he and Gates of Agony held the AEW World Trios "
        "Championship for one week. As of November 9, 2026 he is active in AEW. His latest "
        "verified match was the Clockwork Carnage at WrestleDream on October 17, 2026, which "
        "Will Ospreay won.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["IND", "DG", "PWG", "LU", "NJPW", "WWE", "AEW", "ROH", "CMLL"],
        promo_labels={"IND": "Indies", "DG": "Dragon Gate", "PWG": "PWG", "LU": "Lucha Underground",
                      "NJPW": "NJPW", "WWE": "WWE", "AEW": "AEW", "ROH": "ROH", "CMLL": "CMLL"},
        stats=[
            ("1&times;", "US title"),
            ("1&times;", "IC title"),
            ("1&times;", "NXT N.A. title"),
            ("3&times;", "IWGP Jr. tag reigns"),
            ("113",      "Day AEW National reign"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row is sourced in the research file, from the 2007 Young Lions Cup win as "
              "Helios to the Clockwork Carnage on October 17, 2026. It is a documented subset, "
              "not a career count, and no win&ndash;loss total is printed because none was "
              "verified. NXT matches are filed under WWE. Lucha Underground dates are air dates "
              "where the source gives them, with taping dates in the notes. Turn spoilers on to "
              "see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("4",   "World titles (top title of each promotion)"),
            ("161", "Longest WWE title reign (days)"),
            ("7",   "Promotions with gold"),
            ("3",   "Inaugural titles"),
        ],
        lead=("Gold in Chikara, Dragon Gate, Lucha Underground, NJPW, PWG, WWE and AEW. The "
              "world-title rule is stated on the Dream Gate row."),
        rows=[
            dict(ic="DG", name="Open the Dream Gate", count="1",
                 sub="March 2, 2014, beat Masato Yoshino &middot; lost to Yamato on May 5, 2014. "
                     "Dragon Gate's top title. With the two Lucha Underground reigns and the PWG "
                     "World title, this page counts four world titles; he has never held a WWE or "
                     "AEW world title"),
            dict(ic="LU", name="Lucha Underground Championship", count="2",
                 sub="Inaugural champion as Prince Puma, Aztec Warfare, aired January 7, 2015 "
                     "&middot; lost to Mil Muertes at Ultima Lucha &middot; beat Johnny Mundo at "
                     "Ultima Lucha Tres, aired October 18, 2017, and lost it the same night to "
                     "Pentagon Dark"),
            dict(ic="PW", name="PWG World Championship", count="1",
                 sub="October 21, 2017, beat Chuck Taylor &middot; lost it back to Taylor at "
                     "Mystery Vortex V, his last PWG appearance"),
            dict(ic="US", name="WWE United States Championship", count="1",
                 sub='June 23, 2019, beat Samoa Joe at Stomping Grounds &middot; lost to AJ Styles '
                     'at Extreme Rules on July 14 after 21 days. See the '
                     '<a href="/titles/united-states-championship/">United States Championship</a> lineage'),
            dict(ic="IC", name="WWE Intercontinental Championship", count="1",
                 sub='March 4, 2022, beat Sami Zayn on SmackDown with help from Johnny Knoxville '
                     '&middot; lost to Gunther on June 10 after 98 days. See the '
                     '<a href="/titles/intercontinental-championship/">Intercontinental Championship</a> lineage'),
            dict(ic="NA", name="NXT North American Championship", count="1",
                 sub="August 18, 2018, beat Adam Cole at TakeOver: Brooklyn IV &middot; "
                     "<b>161 days</b>, lost to Johnny Gargano at TakeOver: Phoenix on January 26, 2019"),
            dict(ic="SP", name="WWE Speed Championship", count="1",
                 sub="Inaugural champion &middot; beat Johnny Gargano in the tournament final, "
                     "taped April 26 and aired May 3, 2024 &middot; lost to Andrade after 42 days"),
            dict(ic="NT", name="AEW National Championship", count="1",
                 sub="Inaugural champion &middot; won the Casino Gauntlet at Full Gear on November "
                     "22, 2025 &middot; defended in ROH, CMLL and NJPW &middot; <b>113 days</b>, "
                     "lost at Revolution on March 15, 2026 in a battle royal Jack Perry won"),
            dict(ic="T3", name="AEW World Trios Championship", count="1",
                 sub="With Gates of Agony &middot; July 29, 2026, beat The Conglomeration &middot; "
                     "lost to Adam Page and Brodido at Grand Slam Mexico on August 5, 2026"),
            dict(ic="JT", name="IWGP Junior Heavyweight Tag Team Championship", count="3",
                 sub="With Matt Sydal: February 11, 2016 and May 3, 2016 &middot; with Ryusuke "
                     "Taguchi: August 13, 2017, beat The Young Bucks, lost to Roppongi 3K on October 9"),
            dict(ic="6M", name="NEVER Openweight 6-Man Tag Team Championship", count="3",
                 sub="With Sydal and Satoshi Kojima (July 2016) &middot; with David Finlay and "
                     "Kojima (September 2016) &middot; with Taguchi and Hiroshi Tanahashi (April 2017)"),
            dict(ic="FG", name="Open the Freedom Gate (DGUSA)", count="1",
                 sub="April 4, 2014, beat Johnny Gargano &middot; lost back to Gargano on November 16, 2014"),
            dict(ic="BG", name="Open the Brave Gate", count="1",
                 sub="November 19, 2011, beat Pac &middot; lost to Dragon Kid on May 6, 2012"),
            dict(ic="DG", name="Dragon Gate tag and trios titles", count="5",
                 sub="Open the Twin Gate twice (with Cima, 2011; with Naruki Doi, 2013), Open the "
                     "United Gate twice (with Cima, 2011; with Masato Yoshino, 2012), Open the "
                     "Triangle Gate once (with Cima and Dragon Kid, December 26, 2010)"),
            dict(ic="LT", name="Lucha Underground Trios Championship", count="1",
                 sub="With Dragon Azteca Jr. and Rey Mysterio Jr."),
            dict(ic="YL", name="Chikara Young Lions Cup", count="1",
                 sub="As Helios, October 27, 2007, beat Chuck Taylor"),
            dict(ic="&#9733;", name="Tournaments", count="6",
                 sub="Best of the Super Juniors 2014 &middot; Battle of Los Angeles 2014 and 2017 "
                     "&middot; King of Gate 2013 &middot; Dusty Rhodes Tag Team Classic 2019 with "
                     "Aleister Black &middot; SmackDown World Cup 2022. Also the 2015 Super Jr. Tag "
                     "Tournament with Matt Sydal"),
        ],
    ),

    # ---------------------------------------------------------------- 05 before WWE
    slot5=dict(
        id="before",
        lead="Fifteen years of indie, Japanese and lucha gold before WWE called.",
        cards=[
            dict(era="Chikara &middot; 2006&ndash;2009",
                 name="Helios",
                 members="Young Lions Cup; King of Trios semifinals 2008 and 2009",
                 desc="Lost the 2007 Cup final and a Cup-vs-career match to Chuck Taylor, came "
                      "back under a mask as Helios, and beat Taylor for the Cup on October 27, 2007."),
            dict(era="Dragon Gate &middot; 2010&ndash;2017",
                 name="Dragon Gate and DGUSA",
                 members="Brave, Dream, Freedom, Twin, United and Triangle Gate; King of Gate 2013",
                 desc="Debuted in Toyama in December 2010. Beat Pac for the Brave Gate in 2011 and "
                      "held the Dream Gate and Freedom Gate together in spring 2014."),
            dict(era="Lucha Underground &middot; 2014&ndash;2017",
                 name="Prince Puma",
                 members="Two Lucha Underground titles; Trios title with Rey Mysterio Jr. and Dragon Azteca Jr.",
                 desc="The show's first champion. Its story opened and closed with Puma against "
                      "Johnny Mundo."),
            dict(era="NJPW &middot; 2013&ndash;2017",
                 name="New Japan junior",
                 members="BOSJ 2014; three IWGP Jr. tag and three NEVER 6-man reigns",
                 desc="Won the 2014 Super Juniors over Kushida and challenged Kota Ibushi. Partners "
                      "included Matt Sydal, Ryusuke Taguchi and Hiroshi Tanahashi."),
            dict(era="PWG and Evolve &middot; 2010&ndash;2017",
                 name="Southern California and Evolve",
                 members="Battle of Los Angeles 2014 and 2017; PWG World Champion",
                 desc="Beat Arik Cannon at Evolve 1 in 2010. The first two-time Battle of Los "
                      "Angeles winner, he took the PWG title from Chuck Taylor weeks before WWE."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names, one style.",
        cards=[
            dict(mono="HE", era="Chikara &middot; 2007&ndash;2008", name="Helios",
                 desc="The masked identity he took after losing a Cup-vs-career match. He won the "
                      "Young Lions Cup in his first night under it."),
            dict(mono="PP", era="Lucha Underground &middot; 2014&ndash;2017", name="Prince Puma",
                 desc="The first Lucha Underground Champion. He lost to "
                      "Johnny Mundo on the first episode and beat him in the last."),
            dict(mono="RC", era="WWE &middot; 2018&ndash;2024", name="Ricochet, the high-flyer",
                 desc="The 630 splash and the Recoil. NXT Breakout Star of 2018, then US, "
                      "Intercontinental and Speed champion as a babyface."),
            dict(mono="TD", era="AEW &middot; 2025&ndash;present", name="The Demand",
                 desc="The heel turn with scissors on Swerve Strickland, then leader of a stable "
                      "with Gates of Agony. First AEW National Champion."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Chaos Pro Wrestling to AEW in twenty-three years.",
        rows=[
            dict(year="2003", title="Debut",
                 desc="Wrestles his first match as Ricochet for Chaos Pro Wrestling on October 11, 2003."),
            dict(year="2007", title="Helios",
                 desc="Loses the Young Lions Cup final and a career match to Chuck Taylor, then "
                      "beats Taylor for the Cup under a mask on October 27."),
            dict(year="2010", title="Evolve, DGUSA, PWG, Japan",
                 desc="Wins at Evolve 1 in January, debuts for DGUSA in July and PWG in September, "
                      "and reaches Dragon Gate in Japan in December."),
            dict(year="2011", title="Open the Brave Gate",
                 desc="Beats Pac for the title on November 19 and wins tag and trios gold with Cima."),
            dict(year="2013", title="King of Gate and NJPW",
                 desc="Debuts for New Japan in May and wins King of Gate over Shingo Takagi on May 25."),
            dict(year="2014", title="Dream Gate, Super Juniors, Prince Puma",
                 desc="Wins the Dream Gate and Freedom Gate in spring, the Super Juniors on June 8 "
                      "and the Battle of Los Angeles on August 31, then debuts as Prince Puma in October."),
            dict(year="2015", title="First Lucha Underground Champion",
                 desc="Aztec Warfare airs January 7. Wins the Super Jr. Tag Tournament with Matt Sydal in November."),
            dict(year="2016", title="Gold in New Japan",
                 desc="Two IWGP Jr. tag reigns with Sydal and two NEVER 6-man reigns, plus the "
                      "Super Juniors match with Will Ospreay on May 27."),
            dict(year="2017", title="Farewell tour",
                 desc="Third IWGP Jr. tag reign, second Battle of Los Angeles, PWG World title. "
                      "Ultima Lucha Tres airs October 18."),
            dict(year="2018", title="NXT North American Champion",
                 desc="Signs with WWE in January and beats Adam Cole for the title on August 18."),
            dict(year="2019", title="Main roster and US title",
                 desc="Wins the Dusty Rhodes Classic with Aleister Black, debuts on Raw on February "
                      "18, and beats Samoa Joe for the US title on June 23."),
            dict(year="2020", title="Lesnar",
                 desc="Earns a WWE Championship match and loses it to Brock Lesnar at Super ShowDown on February 27."),
            dict(year="2022", title="Intercontinental Champion",
                 desc="Beats Sami Zayn on March 4, loses to Gunther on June 10, and wins the "
                      "SmackDown World Cup in December."),
            dict(year="2023", title="With Braun Strowman",
                 desc="Challenges The Usos with Strowman, qualifies for Money in the Bank by "
                      "beating The Miz, and loses to Logan Paul at SummerSlam."),
            dict(year="2024", title="Speed title, then AEW",
                 desc="Becomes the first WWE Speed Champion, leaves WWE on June 30, debuts at All "
                      "In on August 25, and wins his Continental Classic league."),
            dict(year="2025", title="The Demand and the National title",
                 desc="Turns on Swerve Strickland on January 1, forms The Demand, and becomes the "
                      "first AEW National Champion on November 22."),
            dict(year="2026", title="Jericho and the trios titles",
                 desc="Loses the National title on March 15, beats Chris Jericho at Dynasty, holds "
                      "the trios titles for a week, and wrestles in the Clockwork Carnage on October 17."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names his record keeps returning to.",
        cards=[
            dict(name="Johnny Mundo", slug="john-morrison",
                 desc="Lucha Underground began with Mundo beating Prince Puma on the first episode "
                      "and ended its third season with Puma beating Mundo for the title."),
            dict(name="Johnny Gargano",
                 desc="Five chapters over fourteen years: Evolve, the Freedom Gate traded in 2014, "
                      "the 2014 Battle of Los Angeles final, the NXT North American title loss in "
                      "2019 and the Speed title final in 2024."),
            dict(name="Adam Cole",
                 desc="A 2016 NEVER six-man title win over Cole and The Young Bucks, then the NXT "
                      "North American title win at Brooklyn IV, a triple threat and WarGames in 2018."),
            dict(name="AJ Styles",
                 desc="Ricochet beat Styles on Raw as US Champion in 2019, lost the belt to him at "
                      "Extreme Rules, and lost again at SummerSlam."),
            dict(name="Gunther",
                 desc="Took the Intercontinental title on June 10, 2022 and beat him in two more "
                      "title matches that year."),
            dict(name="Swerve Strickland",
                 desc="The scissors attack on January 1, 2025 started Ricochet's heel run. They "
                      "traded the Embassy robe in February and March."),
            dict(name="Chris Jericho",
                 desc="Ricochet beat him at Dynasty 2026 with the Lionsault and again on Collision, "
                      "then lost the Stadium Stampede on May 24."),
            dict(name="Will Ospreay",
                 desc="The 2016 Super Juniors match that went viral, an AEW Dynamite meeting in "
                      "October 2024, and Ospreay's Clockwork Carnage win in October 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="One TV series in a mask and six years of WWE games.",
        rows=[
            dict(when="2014&ndash;17", title="Lucha Underground", kind="TV",
                 desc="Three seasons as Prince Puma. The final episode aired October 18, 2017."),
            dict(when="2018&ndash;23", title="WWE 2K series", kind="Game",
                 desc="Playable in WWE 2K19 (Rising Stars pack), 2K20, 2K Battlegrounds, 2K22, 2K23 and 2K24."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("3", "Inaugural titles"),
            ("2", "Battle of L.A. wins"),
            ("3", "Observer Best Flyer awards"),
        ],
        rows=[
            dict(name="First champion three times",
                 sub="Lucha Underground Championship (2015), WWE Speed Championship (2024) and AEW "
                     "National Championship (2025)."),
            dict(name="Youngest Best of the Super Juniors winner at the time",
                 sub="June 8, 2014, at 25, and the second American to win it. Will Ospreay, 23, won in 2016."),
            dict(name="First two-time Battle of Los Angeles winner",
                 sub="2014 over Johnny Gargano and Roderick Strong, 2017 over Jeff Cobb and Keith Lee."),
            dict(name="Dream Gate and Freedom Gate at once",
                 sub="Held both from April 4 to May 5, 2014."),
            dict(name="Wrestling Observer awards",
                 sub="Best Flying Wrestler 2011, 2014 and 2015; Best Wrestling Maneuver 2010 and "
                     "2011 for the double rotation moonsault; Match of the Year 2013 and 2016; Most "
                     "Underrated 2020 and 2021, per Wikipedia's list."),
            dict(name="NXT Breakout Star of the Year",
                 sub="2018 NXT Year-End Award."),
            dict(name="2024 Continental Classic Gold League winner",
                 sub="Ten points, then a semifinal loss to Kazuchika Okada on December 28, 2024."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Ricochet_(wrestler)"),
        dict(k="WWE.com", v="Alumni profile", href="https://www.wwe.com/superstars/ricochet"),
        dict(k="WWE.com", v="NXT TakeOver: Brooklyn IV results",
             href="https://www.wwe.com/shows/wwenxt/takeover-brooklyn-iv/article/nxt-takeover-brooklyn-4-results"),
        dict(k="WWE.com", v="Stomping Grounds 2019: US title win",
             href="https://www.wwe.com/index%2Ephp/shows/wwe-stomping-grounds/2019/samoa-joe-vs-ricochet-results"),
        dict(k="Wikipedia", v="Lucha Underground Championship",
             href="https://en.wikipedia.org/wiki/Lucha_Underground_Championship"),
        dict(k="Sports Illustrated", v="First AEW National Champion, Full Gear 2025",
             href="https://www.si.com/fannation/wrestling/aew/ricochet-wins-the-casino-gauntlet-match-to-become-inaugural-aew-national-champion"),
        dict(k="Fightful", v="WrestleDream 2026 results",
             href="https://fightful.com/wrestling/aew-wrestledream-results-10-17-2026-mercedes-mone-vs-thekla-clockwork-carnage-more"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/ricochet.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Ricochet still in AEW in 2026?",
            a="Yes. As of November 9, 2026 he is an active AEW wrestler and leads The Demand with "
              "Gates of Agony. His most recent verified match was the eight-man Clockwork Carnage "
              "for the AEW World Championship at WrestleDream on <b>October 17, 2026</b>, which "
              "Will Ospreay won.",
            q_ld="Is Ricochet still in AEW in 2026?",
            a_ld="Yes. As of November 9, 2026, Ricochet is an active AEW wrestler who leads The "
                 "Demand with Gates of Agony. His most recent verified match was the Clockwork "
                 "Carnage for the AEW World Championship at WrestleDream on October 17, 2026, "
                 "which Will Ospreay won."),
        dict(
            q="Was Ricochet Prince Puma?",
            a="Yes. He played Prince Puma on Lucha Underground from 2014 to 2017. Puma won the "
              "20-person Aztec Warfare to become the first Lucha Underground Champion, aired "
              "January 7, 2015, and won the title a second time from Johnny Mundo at Ultima Lucha "
              "Tres before losing it the same night to Pentagon Dark.",
            q_ld="Was Ricochet Prince Puma in Lucha Underground?",
            a_ld="Yes. Ricochet wrestled as Prince Puma on Lucha Underground from 2014 to 2017. He "
                 "became the first Lucha Underground Champion by winning Aztec Warfare, which aired "
                 "January 7, 2015, and won the title again at Ultima Lucha Tres before Pentagon "
                 "Dark took it that night."),
        dict(
            q="Did Ricochet win Best of the Super Juniors?",
            a="Yes, in 2014. He beat Ryusuke Taguchi in the semifinal and Kushida in the final on "
              "June 8, 2014, becoming the youngest winner up to then and the tournament's second "
              "American winner. He then lost an IWGP Junior Heavyweight title match to Kota Ibushi on June 21.",
            q_ld="Did Ricochet win NJPW Best of the Super Juniors?",
            a_ld="Yes. Ricochet won Best of the Super Juniors in 2014, beating Ryusuke Taguchi in "
                 "the semifinal and Kushida in the final on June 8, 2014. He was the youngest "
                 "winner up to that point and the second American to win the tournament."),
        dict(
            q="What titles did Ricochet win in WWE?",
            a="Four singles titles: the NXT North American Championship (2018, 161 days), the "
              "United States Championship (2019, 21 days), the Intercontinental Championship "
              "(2022, 98 days) and the first WWE Speed Championship (2024, 42 days). He also won "
              "the 2019 Dusty Rhodes Tag Team Classic with Aleister Black and the 2022 SmackDown "
              "World Cup.",
            q_ld="What championships did Ricochet win in WWE?",
            a_ld="In WWE, Ricochet won the NXT North American Championship in 2018, the United "
                 "States Championship in 2019, the Intercontinental Championship in 2022 and the "
                 "inaugural WWE Speed Championship in 2024. He also won the 2019 Dusty Rhodes Tag "
                 "Team Classic with Aleister Black and the 2022 SmackDown World Cup."),
        dict(
            q="Was Ricochet ever WWE Champion?",
            a="No. His one WWE Championship match was at Super ShowDown on February 27, 2020, and "
              "Brock Lesnar beat him in under two minutes. He has not held a WWE or AEW world title. "
              "This page counts four world titles from Dragon Gate, Lucha Underground and PWG.",
            q_ld="Was Ricochet ever WWE Champion?",
            a_ld="No. Ricochet's only WWE Championship match was against Brock Lesnar at Super "
                 "ShowDown on February 27, 2020, which Lesnar won in under two minutes. He has not "
                 "held a WWE or AEW world championship."),
        dict(
            q="When did Ricochet leave WWE and join AEW?",
            a="His WWE departure was reported on June 8, 2024. He was written off on June 10 after "
              "an attack by Bron Breakker, and his contract ended June 30. He debuted for AEW in "
              "the Casino Gauntlet at All In on <b>August 25, 2024</b>.",
            q_ld="When did Ricochet leave WWE and join AEW?",
            a_ld="Ricochet's WWE contract ended on June 30, 2024, after he was written off on June "
                 "10 with an attack by Bron Breakker. He debuted for AEW in the Casino Gauntlet at "
                 "All In on August 25, 2024."),
        dict(
            q="Was Ricochet the first AEW National Champion?",
            a="Yes. He won the Casino Gauntlet at Full Gear on November 22, 2025. He defended the "
              "title in ROH, CMLL and NJPW and lost it on March 15, 2026 at Revolution in a "
              "21-man battle royal won by Jack Perry. The reign lasted 113 days.",
            q_ld="Was Ricochet the first AEW National Champion?",
            a_ld="Yes. Ricochet became the inaugural AEW National Champion by winning the Casino "
                 "Gauntlet at Full Gear on November 22, 2025. He held the title 113 days and lost "
                 "it at Revolution on March 15, 2026 in a battle royal won by Jack Perry."),
        dict(
            q="What is The Demand?",
            a="Ricochet's AEW stable with Gates of Agony, Bishop Kaun and Toa Liona. The group cost "
              "The Hurt Syndicate the AEW World Tag Team Championship at Forbidden Door 2025, beat "
              "them at All Out, and held the AEW World Trios Championship from July 29 to August "
              "5, 2026.",
            q_ld="What is The Demand in AEW?",
            a_ld="The Demand is Ricochet's AEW stable with Gates of Agony, Bishop Kaun and Toa "
                 "Liona. Ricochet and Gates of Agony held the AEW World Trios Championship from "
                 "July 29 to August 5, 2026."),
        dict(
            q="What is Ricochet's real name?",
            a="Trevor Mann. He was born on October 11, 1988 in Alton, Illinois, and has also "
              "wrestled as Helios, Prince Puma and Cameron Locke. He married WWE ring announcer "
              "Samantha Irvin on March 26, 2025.",
            q_ld="What is Ricochet's real name?",
            a_ld="Ricochet's real name is Trevor Mann. He was born on October 11, 1988 in Alton, "
                 "Illinois, and has also wrestled as Helios and Prince Puma."),
        dict(
            q="What are Ricochet's finishing moves?",
            a="WWE.com lists the 630 splash and the Recoil. His double rotation moonsault won the "
              "Wrestling Observer's Best Wrestling Maneuver award in 2010 and 2011. In 2026 he "
              "beat Chris Jericho with the Lionsault and renamed it the Ricosault.",
            q_ld="What are Ricochet's finishing moves?",
            a_ld="WWE.com lists Ricochet's signature moves as the 630 splash and the Recoil. His "
                 "double rotation moonsault won the Wrestling Observer Best Wrestling Maneuver "
                 "award in 2010 and 2011."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Trevor Mann"),
        dict(label="Born", value="October 11, 1988", sub="Alton, Illinois &middot; age 38"),
        dict(label="Billed from", value="Varies", sub="Las Vegas, Paducah, Boyle Heights"),
        dict(label="Height", value="5&#8242;9&#8243;", sub="175 cm &middot; WWE.com billing"),
        dict(label="Weight", value="188 lb", sub="85 kg &middot; WWE.com billing"),
        dict(label="Trained by", value="Chuck Taylor, Brandon Walker, Matt Bloom"),
        dict(label="Debut", value="October 11, 2003", sub="Chaos Pro Wrestling"),
        dict(label="Last match", value="October 17, 2026",
             sub="Clockwork Carnage, AEW WrestleDream"),
        dict(label="Finishers", value="630 Splash &middot; Recoil", sub="per WWE.com"),
        dict(label="World titles", value="4",
             sub="Dream Gate + 2 Lucha Underground + PWG &middot; no WWE or AEW world title"),
        dict(label="Also known as", value="Helios &middot; Prince Puma &middot; Cameron Locke"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1988-10-11",
    bornplace="Alton, Illinois, USA",
    nationality="United States",
    height_cm=175,
    weight_kg=85,
    ld=dict(
        alternateName=["Trevor Mann", "Helios", "Prince Puma", "Cameron Locke"],
        award=["WWE Intercontinental Championship (1 reign, 2022)",
               "WWE United States Championship (1 reign, 2019)",
               "NXT North American Championship (1 reign, 2018-2019)",
               "WWE Speed Championship (inaugural, 2024)",
               "AEW National Championship (inaugural, 2025-2026)",
               "AEW World Trios Championship (1 reign, with Gates of Agony, 2026)",
               "Lucha Underground Championship (2 reigns, inaugural)",
               "Open the Dream Gate Championship (1 reign, 2014)",
               "PWG World Championship (1 reign, 2017)",
               "IWGP Junior Heavyweight Tag Team Championship (3 reigns)",
               "NEVER Openweight 6-Man Tag Team Championship (3 reigns)",
               "Best of the Super Juniors (2014)",
               "Battle of Los Angeles (2014, 2017)"],
        knowsAbout=["Professional wrestling", "Lucha libre", "WWE", "All Elite Wrestling",
                    "New Japan Pro-Wrestling", "Dragon Gate"],
        description="Ricochet (Trevor Mann) is an American professional wrestler. He won Best of "
                    "the Super Juniors in 2014, was the first Lucha Underground Champion as Prince "
                    "Puma, held the WWE United States, Intercontinental, NXT North American and "
                    "inaugural Speed titles, and became the first AEW National Champion in 2025. "
                    "As of November 2026 he wrestles for AEW.",
        sameAs=["https://en.wikipedia.org/wiki/Ricochet_(wrestler)",
                "https://www.wwe.com/superstars/ricochet"],
    ),
)
