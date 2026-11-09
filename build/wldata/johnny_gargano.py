# -*- coding: utf-8 -*-
"""Johnny Gargano - dossier data.

Compiled November 9, 2026, FROM data/johnny-gargano.md (every claim is sourced
there). New page: there was no /wrestlers/johnny-gargano/ to harvest. Status was
searched, not recalled: as of 2026-11-09 he is an active WWE SmackDown wrestler
aligned with Undisputed WWE Champion Sami Zayn. His most recent documented
appearance is the October 30, 2026 SmackDown (WWE.com results); the November 6
results page did not load.

Research conditions: Wikipedia was readable only through summarized fetches and
the shared web-search budget ran out mid-session, so the ledger keeps to rows
whose date, opponent and result were all stated in an opened source. Bouts with
a missing piece (TakeOver: Brooklyn III, the February 21, 2018 career match, the
first AIW and CAPW title wins, the 2021 WarGames match) are in the prose, not the
table.

Sections and deliberate omissions:
  * Signature: six cards, every rating printed as a dash. No star rating was
    confirmed in an opened source. The site's own match pages carry Meltzer
    figures, and two of them contain factual errors (see the .md "Corrections"),
    so they were not used as sources.
  * Slot 5 is "factions" (DIY, The Way, and his indie tag partners).
  * Media carries an "On Screen" heading: no film, TV or video-game credit was
    verified this pass, so the rows are his documented early WWE screen
    appearances and the Cruiserweight Classic. Nothing invented to fill it.
  * Slot 10 is "feats".
  * No walk-out theme band: entrance theme not verified.
  * No x_url / ig_url: handles not verified.
  * world_titles omitted from the identity bar: he has no main-roster world
    title. His top singles titles are the NXT Championship and DGUSA's Open the
    Freedom Gate Championship. The metrics panel's world-title digit falls back
    to 0, which is accurate in WWE's main-roster sense.
  * No career win-loss total: none verified. record.total is the honest row count.
"""

ROWS = [
    # ---- Independents (2008-2016). DGUSA and EVOLVE filed under IND.
    dict(result="W", date="2008-08-15", promo="ROH",
         event="ROH dark match", opponent="Sami Callihan",
         stip="Singles", title=""),
    dict(result="W", date="2008-09-13", promo="IND",
         event="IWC", opponent="Jerry Lynn",
         stip="Title change", title="IWC Super Indy Championship"),
    dict(result="L", date="2009-06-24", promo="TNA",
         event="TNA dark match", opponent="Jay Lethal",
         stip="Singles tryout", title=""),
    dict(result="L", date="2009-06-25", promo="TNA",
         event="TNA dark match", opponent="Eric Young",
         stip="Singles tryout", title=""),
    dict(result="L", date="2011-06-26", promo="IND",
         event="AIW", opponent="Shiima Xion",
         stip="Ends a one-year reign", title="AIW Absolute Championship"),
    dict(result="W", date="2011-11-13", promo="IND", landmark=True,
         event="DGUSA Freedom Fight", opponent="Yamato",
         stip="Singles. Starts a record reign of about 873 days",
         title="Open the Freedom Gate Championship"),
    dict(result="L", date="2012-03-24", promo="IND", type="tag",
         event="Chikara", opponent="3.0",
         stip="Tag, with Chuck Taylor", title="Chikara Campeonatos de Parejas"),
    dict(result="L", date="2012-06-02", promo="IND", type="tag",
         event="Chikara", opponent="The Young Bucks",
         stip="Tag, with Chuck Taylor. Second reign ends", title="Chikara Campeonatos de Parejas"),
    dict(result="L", date="2013-12-21", promo="IND",
         event="PWG", opponent="Adam Cole",
         stip="Singles challenge", title="PWG World Championship"),
    dict(result="L", date="2014-04-04", promo="IND", landmark=True,
         event="DGUSA", opponent="Ricochet",
         stip="Singles. The record reign ends", title="Open the Freedom Gate Championship"),
    dict(result="W", date="2014-11-16", promo="IND",
         event="DGUSA, China", opponent="Ricochet",
         stip="Singles. Second reign", title="Open the Freedom Gate Championship"),
    dict(result="L", date="2015-03-28", promo="IND",
         event="DGUSA", opponent="Drew Galloway",
         stip="Singles", title="Open the Freedom Gate Championship"),
    dict(result="W", date="2015-04-18", promo="IND", type="tag",
         event="DGUSA", opponent="Anthony Nese & Caleb Konley",
         stip="Tag, with Rich Swann", title="Open the United Gate Championship"),
    dict(result="L", date="2016-04-02", promo="IND", type="tag",
         event="EVOLVE", opponent="Drew Gulak & Tracy Williams",
         stip="Tag, with Drew Galloway. Inaugural reign ends", title="EVOLVE Tag Team Championship"),
    dict(result="L", date="2016-09-10", promo="IND",
         event="EVOLVE 68", opponent="Zack Sabre Jr.",
         stip="Singles. His last EVOLVE singles match", title=""),
    # ---- WWE: NXT (2016-2021)
    dict(result="L", date="2016-07-14", promo="WWE",
         event="Cruiserweight Classic", opponent="T.J. Perkins",
         stip="Tournament match", title=""),
    dict(result="W", date="2016-11-19", promo="WWE", type="tag", landmark=True,
         event="NXT TakeOver: Toronto", opponent="The Revival",
         stip="Two out of three falls, as DIY with Tommaso Ciampa. NXT Match of the Year",
         title="NXT Tag Team Championship"),
    dict(result="L", date="2017-01-28", promo="WWE", type="tag",
         event="NXT TakeOver: San Antonio", opponent="The Authors of Pain",
         stip="Tag, with Ciampa. Ends a 70-day reign", title="NXT Tag Team Championship"),
    dict(result="L", date="2017-04-01", promo="WWE", type="tag",
         event="NXT TakeOver: Orlando", opponent="The Authors of Pain and a third team",
         stip="Triple threat tag, with Ciampa", title="NXT Tag Team Championship"),
    dict(result="L", date="2017-05-20", promo="WWE", type="tag", landmark=True,
         event="NXT TakeOver: Chicago", opponent="The Authors of Pain",
         stip="Ladder match, with Ciampa. Ciampa turned on him afterward",
         title="NXT Tag Team Championship"),
    dict(result="W", date="2017-12-06", promo="WWE", type="tag",
         event="NXT", opponent="The fatal four-way field",
         stip="Number one contender's fatal four-way", title=""),
    dict(result="L", date="2018-01-27", promo="WWE", landmark=True,
         event="NXT TakeOver: Philadelphia", opponent="Andrade \"Cien\" Almas",
         stip="Singles. CBS Sports NXT Match of the Year", title="NXT Championship"),
    dict(result="W", date="2018-04-07", promo="WWE", landmark=True,
         event="NXT TakeOver: New Orleans", opponent="Tommaso Ciampa",
         stip="Unsanctioned match. The win reinstated him in NXT", title=""),
    dict(result="L", date="2018-06-16", promo="WWE", landmark=True,
         event="NXT TakeOver: Chicago II", opponent="Tommaso Ciampa",
         stip="Chicago Street Fight", title=""),
    dict(result="L", date="2018-08-18", promo="WWE",
         event="NXT TakeOver: Brooklyn IV", opponent="Tommaso Ciampa",
         stip="Last Man Standing", title=""),
    dict(result="L", date="2018-11-17", promo="WWE",
         event="NXT TakeOver: WarGames II", opponent="Aleister Black",
         stip="Singles", title=""),
    dict(result="W", date="2018-12-19", promo="WWE",
         event="NXT", opponent="Aleister Black",
         stip="Steel cage", title=""),
    dict(result="W", date="2019-01-26", promo="WWE", landmark=True,
         event="NXT TakeOver: Phoenix", opponent="Ricochet",
         stip="Singles. First North American reign", title="NXT North American Championship"),
    dict(result="L", date="2019-01-27", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2019 Rumble field",
         stip="Entrant No. 6; eliminated Jinder Mahal, eliminated by Dean Ambrose", title=""),
    dict(result="W", date="2019-02-18", promo="WWE", type="tag",
         event="Raw", opponent="The Revival",
         stip="Tag, with Ciampa. Raw debut", title=""),
    dict(result="L", date="2019-02-20", promo="WWE",
         event="NXT", opponent="Velveteen Dream",
         stip="Singles", title="NXT North American Championship"),
    dict(result="W", date="2019-04-05", promo="WWE", landmark=True,
         event="NXT TakeOver: New York", opponent="Adam Cole",
         stip="Two out of three falls. First NXT Triple Crown. CBS Sports Match of the Year",
         title="NXT Championship"),
    dict(result="L", date="2019-06-01", promo="WWE", landmark=True,
         event="NXT TakeOver: XXV", opponent="Adam Cole",
         stip="Singles. Ends a 57-day reign", title="NXT Championship"),
    dict(result="L", date="2019-08-10", promo="WWE",
         event="NXT TakeOver: Toronto", opponent="Adam Cole",
         stip="Rematch", title="NXT Championship"),
    dict(result="W", date="2020-10-28", promo="WWE", landmark=True,
         event="NXT Halloween Havoc", opponent="Damian Priest",
         stip="Devil's Playground. First two-time North American Champion",
         title="NXT North American Championship"),
    dict(result="L", date="2020-11-11", promo="WWE",
         event="NXT", opponent="Leon Ruff",
         stip="Singles. Ends a 14-day reign", title="NXT North American Championship"),
    dict(result="W", date="2020-12-06", promo="WWE", type="tag", landmark=True,
         event="NXT TakeOver: WarGames", opponent="Leon Ruff & Damian Priest",
         stip="Triple threat. First three-time North American Champion",
         title="NXT North American Championship"),
    dict(result="L", date="2021-05-18", promo="WWE",
         event="NXT", opponent="Bronson Reed",
         stip="Steel cage. Ends a 163-day reign", title="NXT North American Championship"),
    # ---- WWE main roster (2022-2026)
    dict(result="W", date="2022-09-12", promo="WWE",
         event="Raw", opponent="Chad Gable",
         stip="Singles. Weeks after the August 22 return", title=""),
    dict(result="L", date="2022-10-03", promo="WWE",
         event="Raw", opponent="Otis",
         stip="Singles", title=""),
    dict(result="W", date="2022-10-10", promo="WWE",
         event="Raw", opponent="Austin Theory",
         stip="Singles. The Raw after the Otis loss", title=""),
    dict(result="L", date="2023-01-28", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2023 Rumble field",
         stip="Eliminated by Dominik Mysterio and Finn Balor", title=""),
    dict(result="W", date="2023-01-30", promo="WWE",
         event="Raw", opponent="Baron Corbin",
         stip="Elimination Chamber qualifier", title=""),
    dict(result="L", date="2023-02-18", promo="WWE", type="tag",
         event="Elimination Chamber, Montreal",
         opponent="Austin Theory, Seth Rollins, Bronson Reed, Damian Priest & Montez Ford",
         stip="Elimination Chamber. Theory retained", title="WWE United States Championship"),
    dict(result="L", date="2024-01-29", promo="WWE", type="tag",
         event="Raw", opponent="The Judgment Day",
         stip="Tag, with Ciampa", title=""),
    dict(result="L", date="2024-04-06", promo="WWE", type="tag",
         event="WrestleMania XL Night 1",
         opponent="A-Town Down Under, The Judgment Day, The New Day, New Catch Republic, The Miz & R-Truth",
         stip="Six-pack ladder match, with Ciampa. A-Town Down Under won", title=""),
    dict(result="L", date="2024-04-22", promo="WWE", type="tag",
         event="Raw", opponent="Awesome Truth",
         stip="Tag, with Ciampa", title="World Tag Team Championship"),
    dict(result="W", date="2024-07-05", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="A-Town Down Under",
         stip="Tag, with Ciampa. First WWE Tag Team title", title="WWE Tag Team Championship"),
    dict(result="L", date="2024-08-02", promo="WWE", type="tag",
         event="SmackDown", opponent="Jacob Fatu & Tama Tonga",
         stip="Tag, with Ciampa. Ends a 28-day reign", title="WWE Tag Team Championship"),
    dict(result="W", date="2024-12-06", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Motor City Machine Guns",
         stip="Tag, with Ciampa. Won with a low blow on Sabin; heel turn",
         title="WWE Tag Team Championship"),
    dict(result="W", date="2025-02-01", promo="WWE", type="tag",
         event="Royal Rumble", opponent="Motor City Machine Guns",
         stip="Two out of three falls, with Ciampa", title="WWE Tag Team Championship"),
    dict(result="L", date="2025-02-21", promo="WWE", type="tag",
         event="SmackDown", opponent="Pretty Deadly",
         stip="Tag, with Ciampa. Lost by disqualification", title=""),
    dict(result="L", date="2025-03-14", promo="WWE", type="tag",
         event="SmackDown", opponent="The Street Profits",
         stip="Tag, with Ciampa. Ends a 98-day reign", title="WWE Tag Team Championship"),
    dict(result="L", date="2025-04-25", promo="WWE", type="tag",
         event="SmackDown", opponent="The Street Profits & Motor City Machine Guns",
         stip="Tables, ladders and chairs three-way, with Ciampa", title="WWE Tag Team Championship"),
    dict(result="W", date="2026-03-24", promo="WWE", type="tag",
         event="NXT", opponent="The Gauntlet Eliminator field",
         stip="Gauntlet Eliminator. Return to NXT", title=""),
    dict(result="L", date="2026-04-04", promo="WWE",
         event="NXT Stand & Deliver", opponent="Myles Borne",
         stip="Singles challenge", title="NXT North American Championship"),
    dict(result="L", date="2026-09-04", promo="WWE", landmark=True,
         event="SmackDown", opponent="CM Punk",
         stip="Singles. Punk offered the match; air date (possibly taped earlier)",
         title="Undisputed WWE Championship"),
    dict(result="L", date="2026-10-16", promo="WWE",
         event="SmackDown", opponent="Trick Williams",
         stip="Non-title. Trick Shot, then Book End", title=""),
    dict(result="L", date="2026-10-23", promo="WWE", type="tag",
         event="SmackDown", opponent="Trick Williams & Rey Fenix",
         stip="Tag, with Sami Zayn. Lost by disqualification after Ricky Saints attacked", title=""),
    dict(result="L", date="2026-10-23", promo="WWE", type="tag",
         event="SmackDown", opponent="Trick Williams, Rey Fenix & Penta",
         stip="Six-man, with Sami Zayn and Ricky Saints. Williams pinned Saints", title=""),
]

DATA = dict(
    slug="johnny-gargano",
    name="Johnny Gargano",
    realname="John Anthony Nicholas Gargano",
    epithet="Johnny Wrestling",
    hook="Record, Titles & TakeOver",
    art="johnny-gargano",

    meta_desc=("Johnny Gargano: the first NXT Triple Crown Champion, NXT Champion, three-time North "
               "American Champion, DIY with Tommaso Ciampa, a record 873-day DGUSA reign. Full sourced "
               "record, TakeOver matches and 2026 status."),
    og_desc=("Johnny Wrestling: DGUSA's longest Freedom Gate reign, NXT's first Triple Crown, the Ciampa "
             "and Andrade wars, two WWE Tag Team titles with DIY, and SmackDown in 2026."),
    tw_desc="Johnny Gargano: first NXT Triple Crown, 3 North American titles, DIY. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2005",
    height_imp="5&#8242;10&#8243;",
    weight_lb="199",
    vitals_tagline="Johnny Wrestling",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE Superstar Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/johnny-gargano"),
        dict(ic="SD", title="SmackDown Results", sub="WWE.com, October 30, 2026", tag="Read",
             href="https://www.wwe.com/shows/smackdown/2026-10-30/results"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Johnny_Gargano"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="First NXT Triple Crown Champion &middot; NXT Champion &middot; 3&times; North American "
              "Champion &middot; DIY with Tommaso Ciampa",
    hero_tag="Lakewood, Ohio &middot; <em>billed from Cleveland &middot; indies and DGUSA "
             "2005&ndash;2016, NXT 2016&ndash;2021, WWE 2022&ndash;present</em>",
    now_label="NOW",
    now_bold="WWE SmackDown",
    now_tail=(" &middot; in Sami Zayn's corner with Candice LeRae; most recently involved in Zayn's "
              "Undisputed title defense against Trick Williams on the October 30, 2026 SmackDown"),
    hstats=[
        dict(value="1st", x=False, label="NXT Triple Crown"),
        dict(value="3",   x=True,  label="North American Titles"),
        dict(value="873", x=False, label="Day Freedom Gate Reign"),
        dict(value="2",   x=True,  label="WWE Tag Titles (DIY)"),
    ],
    ghost_link="From Cleveland indie shows to the first NXT Triple Crown",
    vlabel="Est. 2005 &middot; Lakewood, Ohio",
    mono="JG",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Johnny Gargano</b> started training at 16 at the Cleveland All Pro Training Center under "
        "Josh Prohibition and J.T. Lightning. His first match was the AIW Gauntlet for the Gold battle "
        "royal on December 11, 2005. He spent the next decade on the independent circuit, winning "
        "titles in CAPW, AIW and IWC, two Chikara tag title reigns with Chuck Taylor, and a PWG "
        "World Championship shot against Adam Cole in 2013.",

        "Dragon Gate USA made his name. He beat Yamato for the Open the Freedom Gate Championship on "
        "November 13, 2011 and held it for about 873 days, the longest reign in the title's history, "
        "until Ricochet beat him on April 4, 2014. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">873</span>'
        '<span class="pull-cap">days as Open the Freedom Gate Champion, 2011&ndash;2014, a record</span></span>'
        "He won it back from Ricochet in China that November, held the Open the United Gate titles "
        "with Rich Swann in 2015, and became an inaugural EVOLVE Tag Team Champion with Drew Galloway "
        "in January 2016.",

        "WWE took a while. He appeared on SmackDown as Cedrick Von Haussen in 2007, as a security "
        "guard on NXT in 2010 and as Joey Gray on a 2011 tryout. WWE.com's own bio says he was "
        "rejected after a 2015 tryout. The signing was confirmed on April 2, 2016. That summer he "
        "formed DIY with Tommaso Ciampa, and on November 19, 2016 they beat The Revival two falls to "
        "one at TakeOver: Toronto for the NXT Tag Team Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">May 20, 2017</span>'
        '<span class="pull-cap">Ciampa turns on Gargano after the TakeOver: Chicago ladder match</span></span>'
        "After they lost a ladder match at TakeOver: Chicago on May 20, 2017, Ciampa turned on him.",

        "One result gets misreported, including on older Wrestle Lore pages. Gargano won the "
        "unsanctioned match against Ciampa at TakeOver: New Orleans on April 7, 2018. He had been "
        "forced out of NXT on February 21, 2018 after Ciampa interfered in his match, and the New "
        "Orleans win reinstated him. Ciampa won their next two TakeOver matches, the Chicago Street "
        "Fight and the Last Man Standing match. The same care applies to Adam Cole. The "
        "two-out-of-three-falls match was TakeOver: New York on April 5, 2019, and Gargano won it for "
        "the NXT Championship. Cole took the title from him at TakeOver: XXV on June 1, 2019.",

        "That New York win made him the first NXT Triple Crown Champion. He had already lost an "
        "NXT Championship match to Andrade \"Cien\" Almas at TakeOver: Philadelphia "
        "in January 2018, and he had won the North American title from Ricochet at TakeOver: Phoenix "
        "in January 2019. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">NXT Triple Crown Champion, April 5, 2019</span></span>'
        "He later became the first two-time and first three-time North American Champion, both in "
        "late 2020, and led The Way with Candice LeRae, Indi Hartwell and Austin Theory. The "
        "Wrestling Observer named Gargano and Ciampa the Feud of the Year for 2018, and Gargano and "
        "Cole for 2019. His contract ran out in December 2021.",

        "He returned on Raw on August 22, 2022. DIY reunited on October 2, 2023, moved to SmackDown "
        "in the 2024 draft and won the WWE Tag Team Championship twice: from A-Town Down Under on "
        "July 5, 2024, and from the Motor City Machine Guns on December 6, 2024, with a low blow that "
        "turned them heel. The Street Profits ended the second reign on March 14, 2025. Ciampa "
        "announced his exit on January 21, 2026, which ended the team.",

        "Gargano went back to NXT in March 2026 and lost a North American title shot to Myles Borne "
        "at Stand &amp; Deliver. CM Punk gave him an Undisputed WWE Championship match on the "
        "September 4, 2026 SmackDown, and Punk won. As of November 9, 2026 he is on SmackDown in "
        "Sami Zayn's corner. He lost a non-title match to Trick Williams on October 16 and was part of "
        "the ringside chaos in Zayn's title defense against Williams on October 30.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["IND", "ROH", "TNA", "WWE"],
        promo_labels={"IND": "Indies &amp; DGUSA", "ROH": "ROH", "TNA": "TNA", "WWE": "WWE &amp; NXT"},
        stats=[
            ("1&times;", "NXT Championship"),
            ("3&times;", "North American titles"),
            ("1&times;", "NXT tag title"),
            ("2&times;", "WWE tag titles"),
            ("873",      "Day DGUSA reign"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row is sourced in the research file, from a 2008 Ring of Honor dark match to two "
              "SmackDown tag losses on October 23, 2026. It is a documented subset, not a career count, "
              "and no career win&ndash;loss total is printed because none was verified. NXT bouts sit "
              "under WWE. Dragon Gate USA, EVOLVE, Chikara and PWG sit under Indies. Turn spoilers on "
              "to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature=[
        dict(rating="&mdash;", event="NXT TakeOver: Philadelphia 2018", opponent="Andrade \"Cien\" Almas",
             stip="NXT Championship. CBS Sports NXT Match of the Year",
             url="/matches/almas-vs-gargano-takeover-philadelphia-2018/"),
        dict(rating="&mdash;", event="NXT TakeOver: New Orleans 2018", opponent="Tommaso Ciampa",
             stip="Unsanctioned match. The win reinstated him",
             url="/matches/gargano-vs-ciampa-takeover-new-orleans-2018/"),
        dict(rating="&mdash;", event="NXT TakeOver: New York 2019", opponent="Adam Cole",
             stip="Two out of three falls. NXT Championship and the first Triple Crown"),
        dict(rating="&mdash;", event="NXT TakeOver: XXV 2019", opponent="Adam Cole",
             stip="NXT Championship. Cole takes the title",
             url="/matches/adam-cole-vs-gargano-takeover-xxv-2019/"),
        dict(rating="&mdash;", event="NXT TakeOver: Toronto 2016", opponent="The Revival",
             stip="Two out of three falls, as DIY. NXT Tag Team Championship"),
        dict(rating="&mdash;", event="NXT TakeOver: Chicago II 2018", opponent="Tommaso Ciampa",
             stip="Chicago Street Fight"),
    ],
    signature_lead=("The TakeOver nights that defined Johnny Wrestling. No star rating was confirmed in a "
                    "source opened for this page, so each card shows a dash rather than a guess. Cards "
                    "with a breakdown page link to it."),
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1st", "NXT Triple Crown"),
            ("3",   "North American reigns"),
            ("873", "Longest reign (days, DGUSA)"),
            ("5",   "NXT Year-End Awards"),
        ],
        lead=("Every NXT men's championship, two WWE Tag Team titles, and a record reign in Dragon Gate "
              "USA. He has not held a main-roster world title."),
        rows=[
            dict(ic="N", name="NXT Championship", count="1",
                 sub="April 5, 2019, beat Adam Cole two falls to one at TakeOver: New York &middot; "
                     "<b>57 days</b>, lost to Cole at TakeOver: XXV on June 1, 2019 &middot; lost the "
                     "rematch at TakeOver: Toronto on August 10, 2019. See the "
                     '<a href="/titles/nxt-championship/">NXT Championship</a> lineage'),
            dict(ic="NA", name="NXT North American Championship", count="3",
                 sub="January 26, 2019, beat Ricochet at TakeOver: Phoenix, lost to Velveteen Dream "
                     "February 20 &middot; October 28, 2020, beat Damian Priest in a Devil's Playground "
                     "match at Halloween Havoc, the first two-time champion, lost to Leon Ruff after 14 "
                     "days &middot; December 6, 2020, won a triple threat at TakeOver: WarGames, the first "
                     "three-time champion, lost to Bronson Reed in a steel cage on May 18, 2021 after "
                     "<b>163 days</b>"),
            dict(ic="TT", name="NXT Tag Team Championship", count="1",
                 sub="With Tommaso Ciampa as DIY &middot; November 19, 2016, beat The Revival two falls "
                     "to one at TakeOver: Toronto &middot; lost to The Authors of Pain at TakeOver: San "
                     "Antonio on January 28, 2017 after 70 days"),
            dict(ic="&#9819;", name="NXT Triple Crown", count="1st",
                 sub="Completed April 5, 2019 with the NXT Championship. The first man to hold the NXT, "
                     "North American and NXT Tag Team titles"),
            dict(ic="WT", name="WWE Tag Team Championship", count="2",
                 sub="With Ciampa &middot; July 5, 2024, beat A-Town Down Under, lost to Jacob Fatu and "
                     "Tama Tonga on August 2 after 28 days &middot; December 6, 2024, beat the Motor City "
                     "Machine Guns, retained at the 2025 Royal Rumble, lost to The Street Profits on "
                     "March 14, 2025 after <b>98 days</b>"),
            dict(ic="FG", name="DGUSA Open the Freedom Gate Championship", count="2",
                 sub="November 13, 2011, beat Yamato at Freedom Fight &middot; <b>about 873 days</b>, a "
                     "record, lost to Ricochet April 4, 2014 &middot; regained from Ricochet in China "
                     "November 16, 2014, lost to Drew Galloway March 28, 2015 &middot; also won the 2014 "
                     "CITIC Cup"),
            dict(ic="UG", name="DGUSA Open the United Gate Championship", count="1",
                 sub="With Rich Swann &middot; April 18, 2015, beat Anthony Nese and Caleb Konley "
                     "&middot; the title was retired May 30, 2015"),
            dict(ic="EV", name="EVOLVE Tag Team Championship", count="1",
                 sub="Inaugural champions with Drew Galloway, January 24, 2016 at Evolve 55 &middot; "
                     "lost to Drew Gulak and Tracy Williams April 2, 2016"),
            dict(ic="C", name="Chikara Campeonatos de Parejas", count="2",
                 sub="With Chuck Taylor &middot; September 18, 2011, lost to 3.0 March 24, 2012 "
                     "&middot; regained April 29, 2012, lost to The Young Bucks June 2, 2012"),
            dict(ic="A", name="AIW Absolute and Intense Division Championships", count="3",
                 sub="Absolute: June 27, 2010 to June 26, 2011, lost to Shiima Xion &middot; Intense "
                     "Division twice: May 25, 2008 (stripped November 28) and February 28 to May 15, 2009"),
            dict(ic="I", name="IWC Super Indy and CAPW Junior Heavyweight Championships", count="2",
                 sub="IWC Super Indy from Jerry Lynn, September 13, 2008 &middot; CAPW Junior "
                     "Heavyweight, October 8, 2006"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="One partner defined him. The rest were stops on the way.",
        cards=[
            dict(era="NXT &middot; 2016&ndash;2017 &middot; WWE &middot; 2023&ndash;2026",
                 name="DIY",
                 members="Johnny Gargano, Tommaso Ciampa",
                 desc="Named at TakeOver: Brooklyn II in August 2016. NXT Tag Team Champions in "
                      "November 2016, broken up by Ciampa's attack in May 2017, reunited on Raw in "
                      "October 2023, and two-time WWE Tag Team Champions in 2024. Ciampa's January 2026 "
                      "exit ended it."),
            dict(era="NXT &middot; 2020&ndash;2021",
                 name="The Way",
                 members="Johnny Gargano, Candice LeRae, Indi Hartwell, Austin Theory",
                 desc="Formed December 9, 2020, three days after his third North American title. A heel "
                      "family act built around Gargano and his wife."),
            dict(era="Chikara &middot; 2011&ndash;2012",
                 name="With Chuck Taylor",
                 members="Johnny Gargano, Chuck Taylor",
                 desc="Two reigns with Chikara's Campeonatos de Parejas, ended by 3.0 and then The "
                      "Young Bucks."),
            dict(era="DGUSA and EVOLVE &middot; 2015&ndash;2016",
                 name="Gate and EVOLVE partners",
                 members="With Rich Swann; with Drew Galloway",
                 desc="Open the United Gate Champions with Swann in 2015, and the first EVOLVE Tag Team "
                      "Champions with Galloway in 2016."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for nearly all of it, two one-night aliases, and three heel turns.",
        cards=[
            dict(mono="IN", era="2005&ndash;2016", name="The indie Gargano",
                 desc="Cleveland shows, Chikara, PWG and a record Freedom Gate reign in Dragon Gate USA."),
            dict(mono="VH", era="WWE &middot; 2007 and 2011", name="Cedrick Von Haussen and Joey Gray",
                 desc="One SmackDown appearance as Von Haussen in March 2007, and Joey Gray on a "
                      "Superstars tryout in September 2011."),
            dict(mono="JW", era="NXT &middot; 2016&ndash;2019", name="Johnny Wrestling",
                 desc="WWE.com's nickname for him. The underdog babyface of DIY, the Ciampa feud and the "
                      "Triple Crown."),
            dict(mono="TW", era="NXT and WWE &middot; 2018&ndash;2025", name="The heel turns",
                 desc="October 2018 against Aleister Black, February 2020 against Ciampa, The Way in "
                      "December 2020, and DIY's low blow on the Motor City Machine Guns in December 2024."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Cleveland, Chikara, Dragon Gate USA, NXT, and SmackDown.",
        rows=[
            dict(year="2005", title="Debut",
                 desc="Wikipedia's infobox gives July 8. His first listed match is the AIW Gauntlet for "
                      "the Gold battle royal on December 11."),
            dict(year="2006&ndash;08", title="First titles",
                 desc="CAPW Junior Heavyweight in 2006, AIW Intense Division in 2008, and the IWC Super "
                      "Indy title from Jerry Lynn on September 13, 2008."),
            dict(year="2010&ndash;11", title="AIW and Chikara gold",
                 desc="Holds the AIW Absolute title for a year and wins Chikara's tag titles with Chuck "
                      "Taylor on September 18, 2011."),
            dict(year="2011", title="Open the Freedom Gate Champion",
                 desc="Beats Yamato on November 13 and starts the longest reign in the title's history."),
            dict(year="2013", title="PWG",
                 desc="Debuts in March and loses to Adam Cole for the PWG World Championship on December 21."),
            dict(year="2014", title="Ricochet",
                 desc="Loses the Freedom Gate title to Ricochet on April 4 after about 873 days, then wins "
                      "it back from him in China on November 16."),
            dict(year="2015", title="United Gate, then a WWE tryout",
                 desc="Wins the United Gate titles with Rich Swann in April and attends a WWE tryout camp "
                      "in June. WWE.com says he was turned down."),
            dict(year="2016", title="WWE signing and DIY",
                 desc="Signing confirmed April 2. Cruiserweight Classic in the summer, married Candice "
                      "LeRae September 16, and NXT Tag Team Champion with Ciampa on November 19."),
            dict(year="2017", title="The betrayal",
                 desc="Loses the tag titles in January. Ciampa attacks him after the TakeOver: Chicago "
                      "ladder match on May 20."),
            dict(year="2018", title="Ciampa and Andrade",
                 desc="Loses to Almas at TakeOver: Philadelphia, is forced out of NXT in February, beats "
                      "Ciampa at TakeOver: New Orleans to return, then loses to him twice."),
            dict(year="2019", title="Triple Crown",
                 desc="North American title in January, NXT Championship from Adam Cole on April 5, and "
                      "the title lost back to Cole at TakeOver: XXV on June 1."),
            dict(year="2020", title="Record North American reigns",
                 desc="Becomes the first two-time and three-time North American Champion and forms The "
                      "Way on December 9."),
            dict(year="2021", title="Leaves WWE",
                 desc="Loses the North American title to Bronson Reed in May. His contract expires in "
                      "December after WarGames."),
            dict(year="2022", title="Return to Raw",
                 desc="His son is born February 17. He returns on Raw on August 22 and beats Chad Gable "
                      "and Austin Theory that fall."),
            dict(year="2023", title="Chamber and DIY again",
                 desc="Competes in the US title Elimination Chamber on February 18 and reunites with "
                      "Ciampa on October 2."),
            dict(year="2024", title="WWE Tag Team Champions",
                 desc="Wins the SmackDown tag titles on July 5 and again on December 6, with a heel turn."),
            dict(year="2025", title="End of the second reign",
                 desc="Retains at the Royal Rumble, loses the titles to The Street Profits on March 14, "
                      "and loses the TLC rematch on April 25."),
            dict(year="2026", title="DIY ends, singles again",
                 desc="Ciampa leaves in January. Gargano returns to NXT in March, challenges CM Punk on "
                      "SmackDown in September, and joins Sami Zayn's side in October."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names his record keeps returning to.",
        cards=[
            dict(name="Tommaso Ciampa",
                 desc="Partner, then enemy, then partner. Ciampa turned on him in May 2017. Gargano won "
                      "the unsanctioned match at TakeOver: New Orleans, and Ciampa won the street fight "
                      "and Last Man Standing rematches. Observer and PWI Feud of the Year 2018."),
            dict(name="Adam Cole",
                 desc="Beat Gargano in a PWG World Championship match in December 2013. Gargano won the NXT Championship from "
                      "him two falls to one at TakeOver: New York, and Cole won it back at TakeOver: XXV "
                      "and again at TakeOver: Toronto. Feud of the Year 2019."),
            dict(name="Andrade \"Cien\" Almas",
                 desc="Beat Gargano at TakeOver: Brooklyn III in 2017 and retained the NXT Championship "
                      "against him at TakeOver: Philadelphia on January 27, 2018."),
            dict(name="Ricochet",
                 desc="Ended the 873-day Freedom Gate reign in 2014 and lost it back in China. Gargano "
                      "beat him for the North American title at TakeOver: Phoenix in 2019."),
            dict(name="Aleister Black",
                 desc="Gargano's first heel feud. Black won at TakeOver: WarGames II, and Gargano won "
                      "the steel cage rematch on December 19, 2018."),
            dict(name="Damian Priest",
                 desc="Lost the North American title to Gargano in a Devil's Playground match at "
                      "Halloween Havoc 2020 and again in a triple threat that December."),
            dict(name="Trick Williams",
                 desc="The October 2026 SmackDown program. Williams beat Gargano on October 16, and "
                      "Gargano's side was at ringside when Williams lost to Sami Zayn on October 30."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="On Screen",
        lead=("His documented early WWE screen appearances, before the 2016 signing. No film, TV or "
              "video-game credit was verified for this page, so none is listed."),
        rows=[
            dict(when="2007", title="SmackDown, as Cedrick Von Haussen", kind="TV",
                 desc="A one-night appearance on March 23, 2007."),
            dict(when="2010", title="NXT, as a security guard", kind="TV",
                 desc="An appearance on May 25, 2010."),
            dict(when="2011", title="Superstars, as Joey Gray", kind="TV",
                 desc="A tryout match on September 20, 2011."),
            dict(when="2016", title="Cruiserweight Classic", kind="WWE Network",
                 desc="Entered June 23, 2016 and eliminated by T.J. Perkins on July 14."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("1st", "NXT Triple Crown"),
            ("873", "Day Freedom Gate reign"),
            ("2",   "Observer Feuds of the Year"),
        ],
        rows=[
            dict(name="First NXT Triple Crown Champion",
                 sub="Completed April 5, 2019 at TakeOver: New York."),
            dict(name="First two-time and three-time NXT North American Champion",
                 sub="October 28, 2020 and December 6, 2020."),
            dict(name="Longest Open the Freedom Gate reign",
                 sub="About 873 days, November 13, 2011 to April 4, 2014, per Wikipedia."),
            dict(name="Two Wrestling Observer Feuds of the Year",
                 sub="2018 with Tommaso Ciampa and 2019 with Adam Cole. PWI named the same two feuds."),
            dict(name="Five NXT Year-End Awards",
                 sub="Match of the Year 2016, 2018 and 2019; Rivalry of the Year 2018 and 2019."),
            dict(name="CBS Sports WWE Male Wrestler of the Year, 2018",
                 sub="CBS Sports also gave his TakeOver: New York match with Cole its 2019 Match of the Year."),
            dict(name="No. 6 in the PWI 500, 2019",
                 sub="Sports Illustrated ranked him No. 9 among men's wrestlers for 2018, tied with Ciampa."),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Superstar profile", href="https://www.wwe.com/superstars/johnny-gargano"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Johnny_Gargano"),
        dict(k="WWE.com", v="SmackDown, October 16, 2026: Williams def. Gargano",
             href="https://www.wwe.com/shows/smackdown/2026-10-16/results"),
        dict(k="WWE.com", v="SmackDown, October 23, 2026",
             href="https://www.wwe.com/shows/smackdown/2026-10-23/results"),
        dict(k="WWE.com", v="SmackDown, October 30, 2026",
             href="https://www.wwe.com/shows/smackdown/2026-10-30/results"),
        dict(k="Wrestle Lore", v="Gargano vs. Ciampa rivalry", href="/rivalries/gargano-vs-ciampa/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/johnny-gargano.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Johnny Gargano still in WWE in 2026?",
            a="Yes. As of November 9, 2026 he wrestles on SmackDown and is aligned with Undisputed WWE "
              "Champion Sami Zayn, with Candice LeRae in his corner. He lost a non-title match to Trick "
              "Williams on October 16 and was at ringside for Zayn's title defense against Williams on "
              "<b>October 30, 2026</b>.",
            q_ld="Is Johnny Gargano still in WWE in 2026?",
            a_ld="Yes. As of November 9, 2026, Johnny Gargano is an active WWE wrestler on SmackDown, "
                 "aligned with Undisputed WWE Champion Sami Zayn. He lost a non-title match to Trick "
                 "Williams on October 16, 2026 and was involved at ringside in Zayn's title defense "
                 "against Williams on October 30, 2026."),
        dict(
            q="Who won Gargano vs. Ciampa at TakeOver: New Orleans?",
            a="<b>Gargano.</b> He beat Tommaso Ciampa in an unsanctioned match on April 7, 2018, and the "
              "win reinstated him in NXT after he had been forced out on February 21. Ciampa won their "
              "next two TakeOver matches, the Chicago Street Fight in June and Last Man Standing in August.",
            q_ld="Who won Johnny Gargano vs. Tommaso Ciampa at NXT TakeOver: New Orleans?",
            a_ld="Johnny Gargano beat Tommaso Ciampa in an unsanctioned match at NXT TakeOver: New "
                 "Orleans on April 7, 2018, which reinstated Gargano in NXT. Ciampa won their next two "
                 "TakeOver matches, a Chicago Street Fight on June 16, 2018 and a Last Man Standing match "
                 "on August 18, 2018."),
        dict(
            q="How did Johnny Gargano win the NXT Championship?",
            a="He beat Adam Cole two falls to one at TakeOver: New York on April 5, 2019. Cole won the "
              "title back at TakeOver: XXV on June 1, 2019, after <b>57 days</b>, and beat him again at "
              "TakeOver: Toronto that August.",
            q_ld="How did Johnny Gargano win the NXT Championship?",
            a_ld="Johnny Gargano won the NXT Championship by beating Adam Cole in a two-out-of-three-falls "
                 "match at NXT TakeOver: New York on April 5, 2019. Cole regained the title at NXT TakeOver: "
                 "XXV on June 1, 2019, and won the rematch at TakeOver: Toronto on August 10, 2019."),
        dict(
            q="Was Johnny Gargano the first NXT Triple Crown Champion?",
            a="Yes. The NXT Championship win on April 5, 2019 completed the set: the NXT Tag Team "
              "Championship with Ciampa in 2016 and the North American Championship in January 2019.",
            q_ld="Was Johnny Gargano the first NXT Triple Crown Champion?",
            a_ld="Yes. Johnny Gargano became the first NXT Triple Crown Champion on April 5, 2019 by "
                 "winning the NXT Championship, having already held the NXT Tag Team Championship with "
                 "Tommaso Ciampa in 2016 and the NXT North American Championship in 2019."),
        dict(
            q="How many times was Johnny Gargano North American Champion?",
            a="Three. He beat Ricochet at TakeOver: Phoenix in January 2019, beat Damian Priest in a "
              "Devil's Playground match on October 28, 2020, and won a triple threat at TakeOver: "
              "WarGames on December 6, 2020. He was the first two-time and first three-time champion.",
            q_ld="How many times was Johnny Gargano NXT North American Champion?",
            a_ld="Johnny Gargano held the NXT North American Championship three times: from January 26, "
                 "2019 (beat Ricochet), from October 28, 2020 (beat Damian Priest) and from December 6, "
                 "2020 until May 18, 2021. He was the first two-time and first three-time champion."),
        dict(
            q="What was DIY?",
            a="Gargano and Tommaso Ciampa's tag team, named at TakeOver: Brooklyn II in August 2016. They "
              "won the NXT Tag Team Championship from The Revival on November 19, 2016. Ciampa broke "
              "the team up in May 2017. They reunited in October 2023 and won the WWE Tag Team "
              "Championship twice in 2024. Ciampa's exit in January 2026 ended it.",
            q_ld="What was DIY in WWE?",
            a_ld="DIY was the tag team of Johnny Gargano and Tommaso Ciampa. Formed in NXT in 2016, they "
                 "won the NXT Tag Team Championship on November 19, 2016, split when Ciampa attacked "
                 "Gargano in May 2017, reunited in October 2023, and won the WWE Tag Team Championship "
                 "twice in 2024. The team ended when Ciampa left WWE in January 2026."),
        dict(
            q="Did Johnny Gargano ever leave WWE?",
            a="Yes. His contract expired in December 2021, after the WarGames match on December 5 and a "
              "farewell promo. His son was born in February 2022, and he returned on Raw on August 22, 2022.",
            q_ld="Did Johnny Gargano ever leave WWE?",
            a_ld="Yes. Johnny Gargano's WWE contract expired in December 2021. He returned on Raw on "
                 "August 22, 2022."),
        dict(
            q="Who is Johnny Gargano married to?",
            a="Candice LeRae. They married on September 16, 2016, and their son Quill was born on "
              "February 17, 2022. LeRae was part of The Way with him in NXT and is in his corner on "
              "SmackDown in 2026.",
            q_ld="Who is Johnny Gargano married to?",
            a_ld="Johnny Gargano is married to fellow wrestler Candice LeRae. They married on September "
                 "16, 2016, and their son Quill Lewis Gargano was born on February 17, 2022."),
        dict(
            q="What did Johnny Gargano do before WWE?",
            a="He wrestled on the independent circuit from 2005. His biggest run was in Dragon Gate USA, "
              "where he held the Open the Freedom Gate Championship for about <b>873 days</b> from "
              "November 2011, the record for that title. He also won tag titles in Chikara, DGUSA and "
              "EVOLVE and challenged Adam Cole for the PWG World Championship.",
            q_ld="What did Johnny Gargano do before WWE?",
            a_ld="Before signing with WWE in 2016, Johnny Gargano wrestled on the independent circuit. In "
                 "Dragon Gate USA he held the Open the Freedom Gate Championship twice, the first reign "
                 "lasting about 873 days from November 13, 2011, a record. He also won tag titles in "
                 "Chikara, Dragon Gate USA and EVOLVE."),
        dict(
            q="Why is Johnny Gargano called Johnny Wrestling?",
            a="It is the nickname WWE.com lists for him, and it stuck through his NXT run as the "
              "underdog babyface. His finishers, per WWE.com, are the Gargano Escape and One Final Beat.",
            q_ld="Why is Johnny Gargano called Johnny Wrestling?",
            a_ld="Johnny Wrestling is the nickname WWE.com lists for Johnny Gargano, associated with his "
                 "NXT run. WWE.com lists his signature moves as the Gargano Escape and One Final Beat."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="John Anthony Nicholas Gargano"),
        dict(label="Born", value="August 14, 1987", sub="Lakewood, Ohio &middot; age 39"),
        dict(label="Billed from", value="Cleveland, Ohio"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm &middot; WWE.com billing"),
        dict(label="Weight", value="199 lb", sub="90 kg &middot; WWE.com billing"),
        dict(label="Trained by", value="Josh Prohibition &middot; J.T. Lightning",
             sub="Cleveland All Pro Training Center, from age 16"),
        dict(label="Debut", value="2005",
             sub="Infobox: July 8 &middot; first listed match: December 11, AIW"),
        dict(label="WWE signing", value="April 2, 2016", sub="Confirmed; NXT full-time that July"),
        dict(label="Finishers", value="One Final Beat &middot; Gargano Escape", sub="WWE.com"),
        dict(label="Most recent", value="October 30, 2026",
             sub="SmackDown, at ringside for Sami Zayn vs. Trick Williams"),
        dict(label="Spouse", value="Candice LeRae", sub="Married September 16, 2016"),
        dict(label="Also known as", value="Johnny Wrestling",
             sub="Cedrick Von Haussen (2007) &middot; Joey Gray (2011)"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1987-08-14",
    bornplace="Lakewood, Ohio, USA",
    nationality="United States",
    height_cm=178,
    weight_kg=90,
    ld=dict(
        alternateName=["John Anthony Nicholas Gargano", "Johnny Wrestling", "Cedrick Von Haussen",
                       "Joey Gray"],
        award=["NXT Championship (1 reign, 2019)",
               "NXT North American Championship (3 reigns, 2019-2021)",
               "NXT Tag Team Championship (1 reign, with Tommaso Ciampa, 2016-2017)",
               "First NXT Triple Crown Champion (2019)",
               "WWE Tag Team Championship (2 reigns, with Tommaso Ciampa, 2024-2025)",
               "Dragon Gate USA Open the Freedom Gate Championship (2 reigns, 2011-2015)",
               "Dragon Gate USA Open the United Gate Championship (1 reign, with Rich Swann, 2015)",
               "EVOLVE Tag Team Championship (1 reign, with Drew Galloway, 2016)",
               "Chikara Campeonatos de Parejas (2 reigns, with Chuck Taylor)",
               "Wrestling Observer Newsletter Feud of the Year (2018, 2019)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT", "Dragon Gate USA", "EVOLVE"],
        description="Johnny Gargano is an American professional wrestler from Ohio. He held Dragon "
                    "Gate USA's Open the Freedom Gate Championship for a record reign of about 873 "
                    "days, then became NXT Champion, a three-time NXT North American Champion and the "
                    "first NXT Triple Crown Champion. With Tommaso Ciampa as DIY he won the NXT Tag "
                    "Team Championship and two WWE Tag Team Championships. As of November 2026 he "
                    "wrestles on WWE SmackDown.",
        sameAs=["https://en.wikipedia.org/wiki/Johnny_Gargano",
                "https://www.wwe.com/superstars/johnny-gargano"],
    ),
)
