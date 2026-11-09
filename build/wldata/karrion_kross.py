# -*- coding: utf-8 -*-
"""Karrion Kross - dossier data.

Compiled November 9, 2026, FROM data/karrion-kross.md (every claim is sourced
there). New page: no old page existed to harvest.

Status was searched, not recalled: as of 2026-11-09 he works as Killer Kross
outside WWE. He lost the MLW World Heavyweight Championship to Josh Bishop in a
Last Man Standing match at MLW Saturday Night SuperFight on November 7, 2026,
ending a 283-day reign (Fightful) with seven successful defenses. No next
booking was found.

Sections and deliberate omissions:
  * Slot 5 is "factions": Rabbit Tribe, MAD, La Faccion Ingobernable and The
    Final Testament. No tag-team page exists for any of them.
  * Slot 10 is "feats": shortest NXT title reign, unbeaten NXT run, Battle Riot
    VIII, seven MLW defenses, DEFY Super Heavyweight Cup.
  * No Signature section: no sourced star ratings were found.
  * No walk-out theme band: no entrance-theme credit was verified this pass.
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total: none verified. record.total is the honest row count.
  * World-title count "1" counts only the MLW World Heavyweight Championship. The
    NXT Championship is WWE's developmental title and is listed separately.
  * Bouts with unverified finishes (MLW Riddle II, June 13, 2026; Kings of
    Colosseum vs. Josh Bishop, September 2026; the July 2021 Gargano defense
    whose date conflicts) are in the .md with flags, not in ROWS.
  * The faction name "The Final Testament" is a proper noun and is kept as is.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- Lucha Underground
    dict(result="W", date="2015-12-14", promo="LU",
         event="Lucha Underground (dark match)", opponent="Vinny Massaro",
         stip="Singles. First Lucha Underground appearance, as Kevin Kross", title=""),
    # ---- Impact / TNA (2018-2019)
    dict(result="W", date="2018-07-05", promo="TNA", landmark=True,
         event="Impact Wrestling", opponent="Fallah Bahh",
         stip="Singles. In-ring debut as Killer Kross", title=""),
    dict(result="L", date="2018-10-14", promo="TNA", type="tag",
         event="Bound for Glory", opponent="Eddie Edwards & Tommy Dreamer",
         stip="No DQ tag, with Moose. Edwards rolled up Moose", title=""),
    dict(result="D", date="2019-01-25", promo="TNA",
         event="Impact Wrestling", opponent="Johnny Impact",
         stip="Double disqualification", title="Impact World Championship"),
    dict(result="W", date="2019-06-14", promo="TNA",
         event="Impact Wrestling", opponent="The Sandman",
         stip="Singles, inside the Kross and Eddie Edwards storyline", title=""),
    dict(result="NC", date="2019-07-05", promo="IND", landmark=True,
         event="FSW Natural Born Killers", opponent="Jon Moxley",
         stip="No contest. Moxley then put him in touch with WWE", title=""),
    dict(result="L", date="2019-07-07", promo="TNA",
         event="Slammiversary XVII", opponent="Eddie Edwards",
         stip="First Blood match", title=""),
    # ---- MLW, first stint
    dict(result="W", date="2020-02-01", promo="MLW", landmark=True,
         event="MLW Fightland", opponent="Tom Lawlor",
         stip="Singles. MLW debut", title=""),
    # ---- NXT (2020-2021)
    dict(result="W", date="2020-05-06", promo="NXT",
         event="NXT", opponent="Leon Ruff",
         stip="Singles. First match as Karrion Kross", title=""),
    dict(result="W", date="2020-06-07", promo="NXT", landmark=True,
         event="TakeOver: In Your House", opponent="Tommaso Ciampa",
         stip="Singles. Technical submission", title=""),
    dict(result="W", date="2020-08-22", promo="NXT", landmark=True,
         event="TakeOver XXX", opponent="Keith Lee",
         stip="Singles. Separated his shoulder in the match; relinquished the title four days later",
         title="NXT Championship"),
    dict(result="W", date="2021-01-06", promo="NXT",
         event="NXT New Year's Evil", opponent="Damian Priest",
         stip="Singles. First match back from the shoulder injury", title=""),
    dict(result="W", date="2021-04-08", promo="NXT", landmark=True,
         event="TakeOver: Stand & Deliver, Night 2", opponent="Finn Balor",
         stip="Singles. Second reign", title="NXT Championship"),
    dict(result="W", date="2021-05-25", promo="NXT",
         event="NXT", opponent="Finn Balor",
         stip="Singles. Title retained", title="NXT Championship"),
    dict(result="W", date="2021-06-13", promo="NXT",
         event="TakeOver: In Your House", opponent="Kyle O'Reilly, Adam Cole, Johnny Gargano & Pete Dunne",
         stip="Fatal five-way. Title retained", title="NXT Championship"),
    dict(result="L", date="2021-07-19", promo="WWE", landmark=True,
         event="Raw", opponent="Jeff Hardy",
         stip="Singles. Raw debut while NXT Champion; first pinfall loss in WWE", title=""),
    dict(result="L", date="2021-08-22", promo="NXT", landmark=True,
         event="TakeOver 36", opponent="Samoa Joe",
         stip="Singles. First NXT loss and last NXT match; ended a 136-day reign",
         title="NXT Championship"),
    # ---- Between WWE runs (2022)
    dict(result="W", date="2022-02-26", promo="MLW",
         event="MLW SuperFight", opponent="Budd Heavy",
         stip="Singles. Referee stoppage; MLW return", title=""),
    dict(result="W", date="2022-07-31", promo="IND",
         event="Ric Flair's Last Match", opponent="Davey&nbsp;Boy Smith Jr.", opponent_html=True,
         stip="Singles", title=""),
    # ---- WWE, second run (2022-2025)
    dict(result="W", date="2022-10-08", promo="WWE", landmark=True,
         event="Extreme Rules", opponent="Drew McIntyre",
         stip="Strap match", title=""),
    dict(result="L", date="2022-11-05", promo="WWE",
         event="Crown Jewel", opponent="Drew McIntyre",
         stip="Steel Cage match", title=""),
    dict(result="L", date="2023-12-08", promo="WWE",
         event="SmackDown", opponent="Bobby Lashley",
         stip="US title No. 1 contender tournament, first round", title=""),
    dict(result="L", date="2024-01-27", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2024 Rumble field",
         stip="Eliminated by Lashley, then came back to eliminate Lashley", title=""),
    dict(result="L", date="2024-04-07", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XL, Night 2", opponent="Bobby Lashley & The Street Profits",
         stip="Philadelphia Street Fight. The Final Testament vs. The Pride", title=""),
    dict(result="L", date="2024-08-19", promo="WWE", type="tag",
         event="Raw", opponent="The New Day & Odyssey Jones",
         stip="Six-man tag, with Authors of Pain", title=""),
    dict(result="L", date="2025-06-28", promo="WWE",
         event="Night of Champions", opponent="Sami Zayn",
         stip="Singles. Riyadh", title=""),
    dict(result="L", date="2025-08-02", promo="WWE", landmark=True,
         event="SummerSlam, Night 1", opponent="Sami Zayn",
         stip="Singles. Last WWE match before his contract expired", title=""),
    # ---- Post-WWE (2025-2026)
    dict(result="W", date="2025-09-19", promo="IND",
         event="DEFY Aeon", opponent="Calvin Tankman",
         stip="Final. Inaugural cup winner", title="DEFY Super Heavyweight Cup"),
    dict(result="W", date="2025-11-20", promo="MLW", landmark=True,
         event="MLW x Don Gato Tequila, Charleston", opponent="Matt Riddle",
         stip="Singles. MLW return with Scarlett", title=""),
    dict(result="W", date="2026-01-29", promo="MLW", type="tag", landmark=True,
         event="Battle Riot VIII, Kissimmee", opponent="The Battle Riot field",
         stip="40-man Battle Riot. Seven eliminations; Riddle and Hammerstone last. Taped January 29, aired February 5",
         title="MLW World Heavyweight Championship"),
    dict(result="W", date="2026-08-08", promo="MLW",
         event="MLW Blood & Thunder", opponent="Satoshi Kojima",
         stip="Singles. Title retained", title="MLW World Heavyweight Championship"),
    dict(result="L", date="2026-11-07", promo="MLW", landmark=True,
         event="MLW Saturday Night SuperFight", opponent="Josh Bishop",
         stip="Last Man Standing. Ended a 283-day reign after seven defenses; most recent documented match",
         title="MLW World Heavyweight Championship"),
]

DATA = dict(
    slug="karrion-kross",
    name="Karrion Kross",
    realname="Kevin Robert Kesar",
    epithet="Killer Kross",
    hook="Record, Titles & The Final Testament",
    art="karrion-kross",

    meta_desc=("Karrion Kross: two-time NXT Champion, Killer Kross in Impact and MLW, The Final "
               "Testament, his 2025 WWE exit, and a 283-day MLW World title reign that ended "
               "November 7, 2026. Full sourced record."),
    og_desc=("Killer Kross: two NXT titles, a four-day reign ended by a separated shoulder, the "
             "2021 release, the 2022 return, and MLW World Champion in 2026."),
    tw_desc="Karrion Kross: 2 NXT titles, 1 MLW World title, 283 days as MLW champion. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2014",
    height_imp="6&#8242;4&#8243;",
    weight_lb="265",
    world_titles="1",
    vitals_tagline="Killer Kross",
    support_note="Book &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="MLW", title="Major League Wrestling", sub="Official site", tag="Visit",
             href="https://mlw.com/"),
        dict(ic="WWE", title="WWE Alumni Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/karrion-kross"),
        dict(ic="BK", title="Life Is Fighting", sub="Memoir, ECW Press, 2025", tag="Read",
             href="https://ecwpress.com/collections/all/products/life-is-fighting"),
        dict(ic="2K", title="WWE 2K", sub="Playable in 2K22 through 2K25", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Two-time NXT Champion &middot; Impact, AAA, Lucha Underground &middot; MLW World Champion 2026",
    hero_tag="New York City &middot; <em>billed from Las Vegas &middot; Impact 2018&ndash;2019, "
             "NXT 2020&ndash;2021, WWE 2021 and 2022&ndash;2025, MLW 2025&ndash;present</em>",
    now_label="NOW",
    now_bold="Killer Kross, independent",
    now_tail=(" &middot; lost the MLW World Heavyweight Championship to Josh Bishop in a Last Man "
              "Standing match on November 7, 2026, after 283 days and seven defenses"),
    hstats=[
        dict(value="2",   x=True,  label="NXT Championships"),
        dict(value="1",   x=True,  label="MLW World Title"),
        dict(value="283", x=False, label="Day MLW Reign"),
        dict(value="136", x=False, label="Day NXT Reign"),
    ],
    ghost_link="From a Las Vegas indie debut to MLW World Champion",
    vlabel="Est. 2014 &middot; New York City",
    mono="KK",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Karrion Kross</b> is Kevin Robert Kesar, born in New York City on July 19, 1985, and "
        "trained by Glenn Gilbertti and Michael Modest. He debuted as Kevin Kross for Future Stars "
        "of Wrestling in Las Vegas on September 6, 2014. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2014</span>'
        '<span class="pull-cap">debut as Kevin Kross, Future Stars of Wrestling, Las Vegas</span></span>'
        "The early years ran through Lucha Underground, where he worked dark matches from 2015 and "
        "returned in 2018 as The White Rabbit in Paul London's Rabbit Tribe, and AAA, where he "
        "formed MAD with Juventud Guerrera and Teddy Hart and later joined La Facci&oacute;n "
        "Ingobernable.",

        "Impact Wrestling made him Killer Kross in June 2018. He debuted disguised as a police "
        "officer, attacked Petey Williams, and became Austin Aries' &ldquo;insurance policy.&rdquo; "
        "He feuded with Eddie Edwards, lost a No DQ tag at Bound for Glory 2018 and a First Blood "
        "match at Slammiversary XVII, and asked for his release in May 2019. Impact let him go that "
        "December. A no contest with Jon Moxley in July 2019 mattered more than any of it. Kross "
        "later said Moxley put him in contact with Triple H.",

        "He beat Tom Lawlor in his MLW debut on February 1, 2020, and WWE confirmed his signing "
        "three days later. In NXT he became Karrion Kross, with Scarlett at his side. He beat "
        "Tommaso Ciampa at TakeOver: In Your House and won the NXT Championship from Keith Lee at "
        "TakeOver XXX on August 22, 2020. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4</span>'
        '<span class="pull-cap">days in his first NXT title reign, ended by a separated shoulder</span></span>'
        "He separated his shoulder in that match and gave the title up on August 26, the shortest "
        "reign in its history. He won it back from Finn Balor at Stand &amp; Deliver on April 8, "
        "2021 and held it 136 days, until Samoa Joe beat him at TakeOver 36. That was his first NXT "
        "loss and his last NXT match.",

        "The first main-roster run lasted four months. He lost to Jeff Hardy in his Raw debut on "
        "July 19, 2021, while still NXT Champion. WWE then dropped Scarlett and put him in a "
        "gladiator helmet, a change Mick Foley and Booker T criticized. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Aug. 5, 2022</span>'
        '<span class="pull-cap">returned on SmackDown with Scarlett and attacked Drew McIntyre</span></span>'
        "WWE released him and Scarlett on November 4, 2021. The two married on a glacier in Alaska "
        "in April 2022, and WWE brought both back on SmackDown on August 5, 2022, when Kross "
        "attacked Drew McIntyre. He beat McIntyre in a strap match at Extreme Rules and lost the "
        "Crown Jewel cage match. In January 2024 he formed The Final Testament with the Authors of "
        "Pain and Paul Ellering. The group lost the WrestleMania XL street fight to The Pride and "
        "ended in February 2025 when AOP and Ellering were released.",

        "One point needs care. WWE did not fire Kross in 2025. His contract expired on August 10, "
        "2025, a week after he lost to Sami Zayn at SummerSlam, and it was not renewed. WWE moved "
        "him and Scarlett to its alumni page. Kross says WWE gave him 24 hours to accept a new deal "
        "that did not include Scarlett, then pulled the offer. That account is his, not WWE's.",

        "He went back to the independents as Killer Kross. He won the first DEFY Super Heavyweight "
        "Cup in September 2025 and beat Matt Riddle on his MLW return on November 20. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">283</span>'
        '<span class="pull-cap">days as MLW World Heavyweight Champion, per Fightful</span></span>'
        "He won the 40-man Battle Riot VIII on January 29, 2026, for the MLW World Heavyweight "
        "Championship, the first world title of his career. He defended it seven times, including "
        "against Satoshi Kojima in August. Josh Bishop took it from him in a Last Man Standing "
        "match on November 7, 2026, after 283 days. As of November 9, 2026 no next booking has "
        "been announced.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["LU", "TNA", "NXT", "WWE", "MLW", "IND"],
        promo_labels={"LU": "Lucha Underground", "TNA": "Impact/TNA", "NXT": "NXT",
                      "WWE": "WWE", "MLW": "MLW", "IND": "Independents"},
        stats=[
            ("2&times;", "NXT Championships"),
            ("1&times;", "MLW World title"),
            ("7",        "MLW title defenses"),
            ("136",      "Day NXT reign"),
            ("40",       "Man Battle Riot won"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row here is sourced in the research file, from a 2015 Lucha Underground dark "
              "match to the November 7, 2026 MLW title loss. It is a documented subset, not a "
              "career count, and no career win&ndash;loss total is printed because none was "
              "verified. Bouts whose finish could not be confirmed are kept out. Turn spoilers on "
              "to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",   "NXT Championships"),
            ("1",   "World title (MLW)"),
            ("283", "Longest reign (days)"),
            ("7",   "MLW defenses"),
        ],
        lead=("Two NXT titles in WWE, one world title in MLW, and a cup win on the independents. "
              "The world-title count is one: the MLW belt. The NXT Championship is listed on its own."),
        rows=[
            dict(ic="N", name="NXT Championship", count="2",
                 sub="August 22, 2020, beat Keith Lee at TakeOver XXX &middot; relinquished August "
                     "26 with a separated shoulder, <b>4 days</b> by the calendar and 3 by WWE's "
                     "count, the shortest reign in the title's history &middot; April 8, 2021, beat "
                     "Finn Balor at Stand &amp; Deliver &middot; <b>136 days</b>, lost to Samoa Joe "
                     "at TakeOver 36 on August 22, 2021. Full lineage on the "
                     '<a href="/titles/nxt-championship/">NXT Championship</a> page'),
            dict(ic="M", name="MLW World Heavyweight Championship", count="1",
                 sub="January 29, 2026, won the 40-man Battle Riot VIII in Kissimmee, Florida, "
                     "eliminating Matt Riddle and Alex Hammerstone last &middot; seven defenses, "
                     "including Satoshi Kojima on August 8 &middot; <b>283 days</b> per Fightful, lost "
                     "to Josh Bishop in a Last Man Standing match on November 7, 2026"),
            dict(ic="D", name="DEFY Super Heavyweight Cup", count="1",
                 sub="September 19, 2025, beat Calvin Tankman at DEFY Aeon to win the first one"),
            dict(ic="&#9733;", name="Cauliflower Alley Club Rising Star Award", count="1",
                 sub="2018. He also has one Impact Year End Award"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Four groups in three promotions. Scarlett was there for most of it.",
        cards=[
            dict(era="Lucha Underground &middot; 2018",
                 name="Rabbit Tribe",
                 members="Paul London and his tribe; Kross as The White Rabbit",
                 desc="Kross returned to Lucha Underground on July 11, 2018 as The White Rabbit and "
                      "ordered London to attack Mascarita Sagrada."),
            dict(era="AAA &middot; 2018",
                 name="MAD",
                 members="Kevin Kross, Juventud Guerrera, Teddy Hart",
                 desc="Formed on April 20, 2018, a year after Kross debuted in AAA at Rey de Reyes "
                      "by helping Johnny Mundo win three titles."),
            dict(era="AAA &middot; 2019",
                 name="La Facci&oacute;n Ingobernable",
                 members="Joined by Killer Kross",
                 desc="He joined the group at Guerra de Titanes on December 14, 2019, the same month "
                      "Impact released him."),
            dict(era="WWE &middot; 2024&ndash;2025",
                 name="The Final Testament",
                 members="Karrion Kross, Scarlett, Akam, Rezar, Paul Ellering",
                 desc="The Authors of Pain and Ellering came back at SmackDown New Year's Revolution "
                      "in January 2024, and the group was named on January 12. It lost to The Pride "
                      "at WrestleMania XL and ended on February 7, 2025, when AOP and Ellering were "
                      "released."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four names. The man underneath stayed the same.",
        cards=[
            dict(mono="KK", era="2014&ndash;2018", name="Kevin Kross",
                 desc="The independent name, used from his 2014 FSW debut through Lucha Underground "
                      "dark matches and AAA."),
            dict(mono="WR", era="Lucha Underground &middot; 2018", name="The White Rabbit",
                 desc="A masked role in Paul London's Rabbit Tribe."),
            dict(mono="KX", era="Impact, MLW, indies &middot; 2018&ndash;2020, 2022, 2025&ndash;",
                 name="Killer Kross",
                 desc="The name he used everywhere outside WWE. MLW billed him as the Blood King "
                      "during his 2026 title reign."),
            dict(mono="KR", era="WWE &middot; 2020&ndash;2025", name="Karrion Kross",
                 desc="The NXT Champion with Scarlett and the hourglass. The name survived the 2021 "
                      "helmet look, The Final Testament and the 2025 Devil's Advocate role with "
                      "Sami Zayn."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Las Vegas, Lucha Underground, AAA, Impact, NXT, WWE twice, and MLW.",
        rows=[
            dict(year="2014", title="Debut",
                 desc="Debuts as Kevin Kross for Future Stars of Wrestling on September 6, after "
                      "training with Glenn Gilbertti and Michael Modest."),
            dict(year="2015&ndash;17", title="Lucha Underground and AAA",
                 desc="Works Lucha Underground dark matches from December 2015 and debuts in AAA at "
                      "Rey de Reyes on March 19, 2017."),
            dict(year="2018", title="Killer Kross in Impact",
                 desc="Returns to Lucha Underground as The White Rabbit in July, debuts in Impact in "
                      "June, and wins the Cauliflower Alley Club Rising Star Award."),
            dict(year="2019", title="Impact exit, the Moxley match",
                 desc="Loses a First Blood match to Eddie Edwards at Slammiversary XVII, wrestles Jon "
                      "Moxley to a no contest on July 5, and is released by Impact in December."),
            dict(year="2020", title="MLW, NXT, first NXT title",
                 desc="Beats Tom Lawlor at MLW Fightland, signs with WWE, wins the NXT title from "
                      "Keith Lee on August 22, and relinquishes it four days later."),
            dict(year="2021", title="Second NXT title, Raw, release",
                 desc="Beats Finn Balor for the title in April, loses it to Samoa Joe in August, loses "
                      "his Raw debut to Jeff Hardy, and is released on November 4."),
            dict(year="2022", title="Married, then back in WWE",
                 desc="Marries Scarlett in April, returns to MLW and the independents, and comes back "
                      "to SmackDown on August 5 to start a feud with Drew McIntyre."),
            dict(year="2023", title="SmackDown",
                 desc="Feuds with Rey Mysterio and AJ Styles and loses to Bobby Lashley in the US "
                      "title tournament in December."),
            dict(year="2024", title="The Final Testament",
                 desc="Forms the group in January, loses the WrestleMania XL street fight to The "
                      "Pride on April 7, and moves to Raw in the April draft."),
            dict(year="2025", title="Devil's Advocate, then gone",
                 desc="Loses to Sami Zayn at Night of Champions and SummerSlam. His contract expires "
                      "on August 10. He wins the DEFY Super Heavyweight Cup in September and returns "
                      "to MLW on November 20."),
            dict(year="2026", title="MLW World Champion",
                 desc="Wins Battle Riot VIII on January 29, defends the title seven times, and loses "
                      "it to Josh Bishop on November 7."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents his record keeps returning to.",
        cards=[
            dict(name="Drew McIntyre",
                 desc="Kross attacked him on his return on August 5, 2022. Kross won the Extreme "
                      "Rules strap match that October, and McIntyre won the Crown Jewel cage match "
                      "in November."),
            dict(name="Samoa Joe",
                 desc="Joe refereed a Kross title defense against Johnny Gargano in July 2021, then "
                      "took the NXT Championship from him at TakeOver 36."),
            dict(name="Finn Balor",
                 desc="Kross beat him for the NXT title at Stand &amp; Deliver in April 2021 and "
                      "beat him again in the May rematch."),
            dict(name="Bobby Lashley",
                 desc="Lashley beat him in the December 2023 tournament. The two eliminated each "
                      "other at the 2024 Rumble, and Lashley's Pride beat The Final Testament at "
                      "WrestleMania XL."),
            dict(name="Sami Zayn",
                 desc="The 2025 Devil's Advocate story. Zayn beat him at Night of Champions and "
                      "again, cleanly, at SummerSlam in his last WWE match."),
            dict(name="Eddie Edwards",
                 desc="His main Impact feud. Edwards won the Bound for Glory 2018 tag and the First "
                      "Blood match at Slammiversary XVII."),
            dict(name="Matt Riddle",
                 desc="Kross beat him on his MLW return in November 2025, eliminated him last at "
                      "Battle Riot VIII, and defended the title against him in June 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="A memoir, a short film and four years of WWE games.",
        rows=[
            dict(when="2025", title="Life Is Fighting", kind="Book",
                 desc="His memoir, published by ECW Press in 2025."),
            dict(when="2025", title="Blue Evening", kind="Film",
                 desc="A short action film he appears in and executive produced. Teaser released "
                      "February 26, 2025."),
            dict(when="2025", title="The Karrion Kross Untold Story", kind="Book",
                 desc="A biography by Gustavo Williams."),
            dict(when="2022&ndash;25", title="WWE 2K series", kind="Game",
                 desc="Playable in WWE 2K22, 2K23, 2K24 and 2K25, and in WWE SuperCard."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The numbers that define the record.",
        stats=[
            ("4",   "Day first NXT reign"),
            ("40",  "Man Battle Riot won"),
            ("7",   "MLW title defenses"),
            ("1st", "DEFY Super Heavyweight Cup"),
        ],
        rows=[
            dict(name="Shortest NXT Championship reign",
                 sub="Four days by the calendar, three by WWE's count, after a separated shoulder at "
                     "TakeOver XXX in August 2020."),
            dict(name="Unbeaten in NXT until his last NXT match",
                 sub="His first NXT loss was the title change to Samoa Joe at TakeOver 36."),
            dict(name="Battle Riot VIII winner",
                 sub="Outlasted 39 others with seven eliminations on January 29, 2026, for his first "
                     "world title."),
            dict(name="Seven MLW World title defenses",
                 sub="Across a 283-day reign that ended November 7, 2026, per Fightful."),
            dict(name="First DEFY Super Heavyweight Cup",
                 sub="Beat Calvin Tankman in the final at DEFY Aeon on September 19, 2025."),
        ],
        footnote="Reign length: Fightful reports 283 days; counting from the January 29 taping gives 282.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Karrion_Kross"),
        dict(k="WWE.com", v="Alumni profile", href="https://www.wwe.com/superstars/karrion-kross"),
        dict(k="WWE.com", v="TakeOver XXX: Kross def. Keith Lee",
             href="https://www.wwe.com/shows/wwenxt/nxt-takeover-xxx/article/keith-lee-karrion-kross-results"),
        dict(k="WWE.com", v="Stand &amp; Deliver: Kross def. Finn Balor",
             href="https://wwe.com/shows/nxttakeover/nxt-takeover-stand-deliver-night-2/article/karrion-kross-def-finn-balor-nxt-title"),
        dict(k="MLW.com", v="Battle Riot VIII: new champion",
             href="https://mlw.com/2026/02/06/new-champion-crowned-at-battle-riot-viii/"),
        dict(k="Fightful", v="Josh Bishop wins MLW title, November 7, 2026",
             href="https://www.fightful.com/wrestling/josh-bishop-wins-mlw-championship-from-killer-kross-at-mlw-saturday-night-superfight/"),
        dict(k="ECW Press", v="Life Is Fighting",
             href="https://ecwpress.com/collections/all/products/life-is-fighting"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/karrion-kross.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Karrion Kross still MLW World Champion?",
            a="No. Josh Bishop beat him in a Last Man Standing match at MLW Saturday Night "
              "SuperFight on <b>November 7, 2026</b>. Kross had won the title at Battle Riot VIII on "
              "January 29, 2026 and held it 283 days, per Fightful, with seven successful defenses. "
              "As of November 9, 2026 no next booking has been announced.",
            q_ld="Is Karrion Kross still MLW World Champion?",
            a_ld="No. Karrion Kross, wrestling as Killer Kross, lost the MLW World Heavyweight "
                 "Championship to Josh Bishop in a Last Man Standing match at MLW Saturday Night "
                 "SuperFight on November 7, 2026. He won the title at Battle Riot VIII on January 29, "
                 "2026 and held it 283 days, according to Fightful, with seven successful defenses."),
        dict(
            q="How many times was Karrion Kross NXT Champion?",
            a="Twice. He beat Keith Lee at TakeOver XXX on August 22, 2020, and beat Finn Balor at "
              "TakeOver: Stand &amp; Deliver on April 8, 2021. The second reign lasted <b>136 "
              "days</b> and ended when Samoa Joe beat him at TakeOver 36 on August 22, 2021.",
            q_ld="How many times was Karrion Kross NXT Champion?",
            a_ld="Karrion Kross was NXT Champion twice. He beat Keith Lee at NXT TakeOver XXX on "
                 "August 22, 2020, and beat Finn Balor at TakeOver: Stand & Deliver on April 8, 2021. "
                 "Samoa Joe ended the second reign after 136 days at TakeOver 36 on August 22, 2021."),
        dict(
            q="Why did Karrion Kross give up the NXT title in 2020?",
            a="He separated his shoulder in the TakeOver XXX match he won against Keith Lee. He "
              "relinquished the title on NXT on August 26, 2020, four days after winning it. It is "
              "the shortest reign in the title's history. WWE's count is three days.",
            q_ld="Why did Karrion Kross give up the NXT Championship in 2020?",
            a_ld="Karrion Kross separated his shoulder in the NXT TakeOver XXX match where he won "
                 "the title from Keith Lee on August 22, 2020. He relinquished the championship on "
                 "NXT on August 26, 2020, making it the shortest reign in the title's history."),
        dict(
            q="Why did Karrion Kross leave WWE in 2025?",
            a="His contract expired on August 10, 2025 and was not renewed. His last WWE match was "
              "a loss to Sami Zayn at SummerSlam on August 2. Kross says WWE gave him 24 hours to "
              "accept a new deal that did not include Scarlett, then pulled it. That is his account, "
              "not WWE's.",
            q_ld="Why did Karrion Kross leave WWE in 2025?",
            a_ld="Karrion Kross's WWE contract expired on August 10, 2025 and was not renewed. His "
                 "last WWE match was a loss to Sami Zayn at SummerSlam on August 2, 2025. Kross has "
                 "said WWE gave him 24 hours to accept a new deal that did not include his wife "
                 "Scarlett and then withdrew it."),
        dict(
            q="Why was Karrion Kross released in 2021?",
            a="WWE did not give a public reason. The release came on November 4, 2021, with "
              "Scarlett's, after a short main-roster run. He lost his Raw debut to Jeff Hardy on "
              "July 19 while still NXT Champion and was then repackaged without Scarlett in a "
              "gladiator helmet, a change Mick Foley and Booker T criticized.",
            q_ld="When was Karrion Kross released by WWE the first time?",
            a_ld="WWE released Karrion Kross and Scarlett on November 4, 2021. His main-roster run "
                 "began with a loss to Jeff Hardy on Raw on July 19, 2021, followed by a repackaging "
                 "with a gladiator helmet and without Scarlett."),
        dict(
            q="Who is Scarlett to Karrion Kross?",
            a="His wife and longtime on-screen partner, Scarlett Bordeaux. They got engaged on "
              "September 23, 2021 and married in April 2022 in a private ceremony on a glacier in "
              "Alaska. She was with him in NXT, on SmackDown, in The Final Testament and on his "
              "return to MLW.",
            q_ld="Who is Karrion Kross married to?",
            a_ld="Karrion Kross is married to Scarlett Bordeaux, his longtime on-screen partner. They "
                 "became engaged on September 23, 2021 and married in April 2022 on a glacier in "
                 "Alaska."),
        dict(
            q="What was The Final Testament?",
            a="Kross's WWE faction with Scarlett, the Authors of Pain (Akam and Rezar) and Paul "
              "Ellering. It formed on SmackDown in January 2024, lost a Philadelphia Street Fight "
              "to The Pride at WrestleMania XL on April 7, 2024, moved to Raw in the April draft, and "
              "ended on February 7, 2025, when AOP and Ellering were released.",
            q_ld="What was The Final Testament in WWE?",
            a_ld="The Final Testament was a WWE faction of Karrion Kross, Scarlett, the Authors of "
                 "Pain and Paul Ellering, formed on SmackDown in January 2024. It lost to Bobby "
                 "Lashley and The Street Profits at WrestleMania XL and ended in February 2025 when "
                 "the Authors of Pain and Ellering were released."),
        dict(
            q="Are Killer Kross and Karrion Kross the same wrestler?",
            a="Yes. Killer Kross is the name he used in Impact Wrestling from 2018, in MLW, and on "
              "the independents after both WWE runs. Karrion Kross was his WWE name from April 2020 "
              "to August 2025. Before either, he was Kevin Kross, and in Lucha Underground he was "
              "also The White Rabbit.",
            q_ld="Are Killer Kross and Karrion Kross the same wrestler?",
            a_ld="Yes. Kevin Robert Kesar wrestles as Killer Kross outside WWE, including in Impact "
                 "Wrestling and MLW, and wrestled as Karrion Kross in WWE from 2020 to 2025. He also "
                 "worked as Kevin Kross and, in Lucha Underground, The White Rabbit."),
        dict(
            q="Did Killer Kross wrestle in TNA?",
            a="Yes. He debuted in Impact Wrestling, as TNA was then called, in June 2018 and beat "
              "Fallah Bahh in his first match on July 5. He worked with Austin Aries, feuded with "
              "Eddie Edwards, and was released in December 2019 after asking out that May.",
            q_ld="Did Killer Kross wrestle in TNA Impact Wrestling?",
            a_ld="Yes. Killer Kross debuted in Impact Wrestling, now TNA, in June 2018 and wrestled "
                 "his first match on July 5, 2018 against Fallah Bahh. He feuded with Eddie Edwards "
                 "and was released in December 2019."),
        dict(
            q="What is Karrion Kross's real name?",
            a="Kevin Robert Kesar. He was born in New York City on July 19, 1985, and spent part of "
              "his childhood in Toronto. WWE billed him at 6 ft 4 in and 265 lb.",
            q_ld="What is Karrion Kross's real name?",
            a_ld="Karrion Kross's real name is Kevin Robert Kesar. He was born in New York City on "
                 "July 19, 1985."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Kevin Robert Kesar"),
        dict(label="Born", value="July 19, 1985", sub="New York City &middot; age 41"),
        dict(label="Billed from", value="Las Vegas, Nevada"),
        dict(label="Height", value="6&#8242;4&#8243;", sub="193 cm &middot; WWE.com billing"),
        dict(label="Weight", value="265 lb", sub="120 kg &middot; WWE.com billing"),
        dict(label="Trained by", value="Glenn Gilbertti &middot; Michael Modest"),
        dict(label="Debut", value="September 6, 2014", sub="FSW, Las Vegas, as Kevin Kross"),
        dict(label="Spouse", value="Scarlett Bordeaux", sub="married April 2022"),
        dict(label="Finishers", value="Kross Jacket &middot; Doomsday Saito", sub="per WWE.com"),
        dict(label="Last match", value="November 7, 2026",
             sub="L to Josh Bishop, Last Man Standing, MLW title"),
        dict(label="World titles", value="1", sub="MLW &middot; NXT title listed separately"),
        dict(label="Also known as", value="Killer Kross &middot; Kevin Kross &middot; The White Rabbit"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1985-07-19",
    bornplace="New York City, New York, USA",
    nationality="United States",
    alumni="",
    height_cm=193,
    weight_kg=120,
    ld=dict(
        alternateName=["Kevin Robert Kesar", "Killer Kross", "Kevin Kross", "The White Rabbit"],
        award=["NXT Championship (2 reigns, 2020-2021)",
               "MLW World Heavyweight Championship (1 reign, 2026)",
               "MLW Battle Riot VIII winner (2026)",
               "DEFY Super Heavyweight Cup (2025)",
               "Cauliflower Alley Club Rising Star Award (2018)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT", "Major League Wrestling",
                    "Impact Wrestling", "Lucha Underground"],
        description="Karrion Kross, also known as Killer Kross, is an American professional "
                    "wrestler. He is a two-time NXT Champion and a former MLW World Heavyweight "
                    "Champion, and he wrestled for Impact Wrestling, Lucha Underground, AAA and "
                    "WWE. He lost the MLW title to Josh Bishop on November 7, 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Karrion_Kross",
                "https://www.wwe.com/superstars/karrion-kross"],
    ),
)
