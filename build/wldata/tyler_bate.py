# -*- coding: utf-8 -*-
"""Tyler Bate - dossier data.

Compiled November 30, 2026, FROM data/tyler-bate.md (every claim is sourced
there). New page, nothing to harvest. Status was searched, not recalled: as of
2026-11-30 he is with WWE, masked as Bravo Americano of Los Americanos. His most
recent sourced match is the April 4, 2026 NXT Stand & Deliver tag title loss to
The Vanity Project (headline). A single source (SmackDown Hotel) lists him as
inactive on Raw and appearing on AAA from June 26 to November 29, 2026.

Deliberate omissions:
  * No Signature section: no star ratings opened (the Dunne match is the 2017
    NXT Match of the Year, which the titles and FAQ carry).
  * No walk-out band: no theme verified.
  * No real name: not stated in the source.
  * No world_titles: the UK title is a secondary WWE title.
  * Pete Dunne has no page. He is named in plain text and never linked.
  * No rows for TakeOver: Blackpool 2019, TakeOver: Cardiff, Elimination
    Chamber 2024 or WrestleMania XL (no day in the source).
"""

ROWS = [
    # ---- Independents
    dict(result="W", date="2017-09-03", promo="IND", type="tag", landmark=True,
         event="CHIKARA King of Trios", opponent="Tournament field",
         stip="As House Strong Style with Pete Dunne and Trent Seven", title=""),
    dict(result="L", date="2017-09-10", promo="IND", type="tag",
         event="Progress", opponent="#CCK",
         stip="Ladder match, with Trent Seven", title="Progress Tag Team Championship"),
    # ---- WWE: UK title, NXT, 205 Live
    dict(result="W", date="2017-01-15", promo="WWE", landmark=True,
         event="WWE United Kingdom Championship Tournament, Blackpool", opponent="Pete Dunne",
         stip="Tournament final. Inaugural champion at 19", title="WWE United Kingdom Championship"),
    dict(result="W", date="2017-02-01", promo="WWE",
         event="NXT", opponent="Oney Lorcan",
         stip="NXT debut", title=""),
    dict(result="W", date="2017-02-15", promo="WWE",
         event="NXT", opponent="Trent Seven",
         stip="Title defense against his partner", title="WWE United Kingdom Championship"),
    dict(result="W", date="2017-04-26", promo="WWE",
         event="NXT", opponent="Jack Gallagher",
         stip="Title defense", title="WWE United Kingdom Championship"),
    dict(result="L", date="2017-05-20", promo="WWE", landmark=True,
         event="NXT TakeOver: Chicago", opponent="Pete Dunne",
         stip="Ended a 125-day reign. 2017 NXT Match of the Year", title="WWE United Kingdom Championship"),
    dict(result="L", date="2017-11-07", promo="WWE",
         event="205 Live", opponent="Enzo Amore",
         stip="205 Live debut", title=""),
    dict(result="L", date="2017-12-20", promo="WWE",
         event="WWE", opponent="Pete Dunne",
         stip="Rematch", title="WWE United Kingdom Championship"),
    dict(result="L", date="2018-01-30", promo="WWE",
         event="205 Live", opponent="TJP",
         stip="Cruiserweight tournament, first round", title=""),
    dict(result="W", date="2018-05-15", promo="WWE", type="tag",
         event="205 Live", opponent="Fatal four-way field",
         stip="Fatal four-way", title=""),
    dict(result="W", date="2018-06-18", promo="WWE", type="tag",
         event="UK Championship Tournament", opponent="The Undisputed Era",
         stip="Six-man, as British Strong Style", title=""),
    dict(result="W", date="2018-06-19", promo="WWE", type="tag", landmark=True,
         event="UK Championship Tournament", opponent="Title match (opponents not named in the source)",
         stip="With Trent Seven", title="NXT Tag Team Championship"),
    dict(result="L", date="2018-07-11", promo="WWE", type="tag",
         event="NXT", opponent="Kyle O'Reilly & Roderick Strong",
         stip="With Trent Seven", title="NXT Tag Team Championship"),
    dict(result="W", date="2020-01-12", promo="WWE",
         event="NXT UK TakeOver: Blackpool II", opponent="Jordan Devlin (JD McDonagh)",
         stip="Singles", title=""),
    dict(result="L", date="2020-01-25", promo="WWE", type="tag",
         event="Worlds Collide", opponent="DIY",
         stip="With Trent Seven", title=""),
    dict(result="W", date="2021-05-20", promo="WWE", landmark=True,
         event="NXT UK", opponent="A-Kid",
         stip="Rounds match", title="NXT UK Heritage Cup"),
    dict(result="W", date="2021-07-01", promo="WWE",
         event="NXT UK", opponent="Jack Starz",
         stip="Defense", title="NXT UK Heritage Cup"),
    dict(result="W", date="2021-07-15", promo="WWE",
         event="NXT UK", opponent="Mark Coffey",
         stip="Defense", title="NXT UK Heritage Cup"),
    dict(result="L", date="2021-10-28", promo="WWE",
         event="NXT UK", opponent="Noam Dar",
         stip="Trent Seven threw in the towel", title="NXT UK Heritage Cup"),
    dict(result="W", date="2021-12-09", promo="WWE", type="tag", landmark=True,
         event="NXT UK", opponent="Pretty Deadly",
         stip="With Trent Seven. First team to hold NXT and NXT UK tag titles", title="NXT UK Tag Team Championship"),
    dict(result="L", date="2022-06-02", promo="WWE", type="tag",
         event="NXT UK", opponent="Ashton Smith & Oliver Carter and a third team",
         stip="Triple threat", title="NXT UK Tag Team Championship"),
    dict(result="W", date="2022-07-07", promo="WWE", landmark=True,
         event="NXT UK", opponent="Trent Seven",
         stip="Tournament final for the vacant title, two weeks after Seven turned on him",
         title="NXT UK Championship"),
    dict(result="L", date="2022-09-04", promo="WWE", landmark=True,
         event="NXT Worlds Collide", opponent="Bron Breakker",
         stip="Unification. Bate is recognized as the final NXT UK Champion", title="NXT UK Championship"),
    dict(result="L", date="2022-09-20", promo="WWE",
         event="NXT", opponent="JD McDonagh",
         stip="Singles. McDonagh earned a title shot", title=""),
    dict(result="W", date="2024-01-05", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Pretty Deadly",
         stip="Main roster debut, with Butch (Pete Dunne)", title=""),
    dict(result="L", date="2025-03-31", promo="WWE", type="tag",
         event="Raw, London", opponent="The New Day",
         stip="Return from a torn pectoral, with Pete Dunne", title=""),
    dict(result="L", date="2026-04-04", promo="WWE", type="tag",
         event="NXT Stand & Deliver", opponent="The Vanity Project",
         stip="As Bravo Americano with Rayo Americano. Result from a headline", title="NXT Tag Team Championship"),
]

DATA = dict(
    slug="tyler-bate",
    name="Tyler Bate",
    realname="Real name not confirmed",
    epithet="The Big Strong Boi",
    hook="Record, Titles & Bravo Americano",
    art="tyler-bate",

    meta_desc=("Tyler Bate: the first WWE United Kingdom Champion at 19, the last NXT UK Champion, "
               "the only NXT UK Triple Crown winner, Moustache Mountain, New Catch Republic, and "
               "Bravo Americano. Sourced record and his 2026 status."),
    og_desc=("The Big Strong Boi from Dudley: first and last NXT UK Champion, 2017 Match of the "
             "Year, and now masked in Los Americanos."),
    tw_desc="Tyler Bate: first WWE UK Champion, last NXT UK Champion, Triple Crown. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2012",
    height_imp="5&#8242;7&#8243;",
    weight_lb="175",
    vitals_tagline="Dudley, England",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE", sub="Official site", tag="Visit", href="https://www.wwe.com/"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Tyler_Bate"),
        dict(ic="2K", title="WWE 2K26", sub="Playable, 2026", tag="Play",
             href="https://en.wikipedia.org/wiki/Tyler_Bate"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="First WWE United Kingdom Champion &middot; last NXT UK Champion &middot; only NXT UK Triple Crown winner",
    hero_tag="Dudley, West Midlands, England &middot; <em>British independents, WWE 2017&ndash;present</em>",
    now_label="NOW",
    now_bold="WWE, Bravo Americano",
    now_tail=(" &middot; masked in Los Americanos with Rayo Americano; last sourced match a tag "
              "title loss at Stand &amp; Deliver on April 4, 2026"),
    hstats=[
        dict(value="19",  x=False, label="Age as First UK Champion"),
        dict(value="125", x=False, label="Day First Reign"),
        dict(value="2",   x=True,  label="UK / NXT UK Titles"),
        dict(value="1",   x=False, label="NXT UK Triple Crown"),
    ],
    ghost_link="From the first WWE UK title in Blackpool to the mask of Bravo Americano",
    vlabel="Est. 2012 &middot; Dudley, England",
    mono="TB",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Tyler Bate</b> is a wrestler from Dudley in the West Midlands, born March 7, 1997, "
        "who won WWE's first United Kingdom Championship at 19. He trained under Dave Mastiff and "
        "Trent Seven, and his airplane spins and giant swings earned him the name The Big Strong "
        "Boi. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">19</span>'
        '<span class="pull-cap">his age when he won the inaugural WWE United Kingdom Championship</span></span>'
        "His finisher is the Tyler Driver '97, a sitout double underhook powerbomb.",

        "With Seven he formed Moustache Mountain, and with Seven and Pete Dunne he was part of "
        "British Strong Style. They worked Progress, CHIKARA and the British circuit. Bate and "
        "Seven won CHIKARA's tag titles in August 2016 and Progress's at the end of that year, and "
        "the three won King of Trios in September 2017.",

        "WWE held a United Kingdom Championship tournament in Blackpool on January 14 and 15, "
        "2017. Bate beat Tucker, Jordan Devlin, Wolfgang and Dunne to become the first "
        "champion. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">125</span>'
        '<span class="pull-cap">days as the first WWE United Kingdom Champion</span></span>'
        "He held it 125 days, until Dunne beat him at NXT TakeOver: Chicago on May 20, 2017. That "
        "match won NXT's Match of the Year. In June 2018 he and Seven won the NXT Tag Team "
        "Championship.",

        "Two details here are less certain than the rest. Wikipedia's infobox gives 2012 as his "
        "debut year, but its career section starts in 2014. His real name is not stated in the "
        "source, so this page does not print one. His 2026 activity after April rests on a single "
        "listing.",

        "NXT UK gave him the rest of his set. He won the Heritage Cup from A-Kid on May 20, 2021, "
        "and with Seven won the NXT UK Tag Team Championship from Pretty Deadly that December. "
        "Seven turned on him in June 2022, and Bate beat him for the vacant NXT UK Championship on "
        "July 7. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1</span>'
        '<span class="pull-cap">NXT UK Triple Crown winner, ever: Tyler Bate</span></span>'
        "Bron Breakker unified that title at Worlds Collide on September 4, 2022, which makes Bate "
        "the last NXT UK Champion as well as the first UK Champion.",

        "He reached SmackDown on January 5, 2024 as Butch's partner, and the pair became New Catch "
        "Republic. A torn pectoral that July kept him out until March 31, 2025. That September he "
        "and Dunne were named Bravo Americano and Rayo Americano, masked partners in El Grande "
        "Americano's Los Americanos. As of November 30, 2026 he is still with WWE in that "
        "role. His most recent sourced match was an NXT tag title loss at Stand &amp; Deliver on "
        "April 4, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["WWE", "IND"],
        promo_labels={"WWE": "WWE, NXT &amp; NXT UK", "IND": "Independents"},
        stats=[
            ("2&times;", "UK / NXT UK titles"),
            ("1&times;", "Heritage Cup"),
            ("1&times;", "NXT UK Tag title"),
            ("1&times;", "NXT Tag title"),
            ("125",      "Day first reign"),
            ("2017",     "NXT Match of the Year"),
        ],
        lead=("Every row is sourced in the research file, from the 2017 UK title tournament "
              "final to a Stand &amp; Deliver tag title match on April 4, 2026. It is a "
              "documented subset, not a career count. No career win&ndash;loss total is printed "
              "because none was verified. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",   "UK / NXT UK reigns"),
            ("125", "First reign (days)"),
            ("60",  "Second reign (days)"),
            ("1",   "NXT UK Triple Crown"),
        ],
        lead="The first and last holder of WWE's British singles title, plus every NXT UK belt.",
        rows=[
            dict(ic="UK", name="WWE United Kingdom / NXT UK Championship", count="2",
                 sub="January 15, 2017, beat Pete Dunne in the tournament final, the inaugural "
                     "champion at 19 &middot; <b>125 days</b>, lost to Dunne at TakeOver: Chicago "
                     "&middot; July 7, 2022, beat Trent Seven for the vacant title &middot; 60 days, "
                     "lost to Bron Breakker at Worlds Collide, the final NXT UK Champion"),
            dict(ic="H", name="NXT UK Heritage Cup", count="1",
                 sub="May 20 to October 28, 2021 &middot; won from A-Kid, lost to Noam Dar"),
            dict(ic="T", name="NXT UK Tag Team Championship", count="1",
                 sub="With Trent Seven &middot; December 9, 2021 to June 2, 2022"),
            dict(ic="N", name="NXT Tag Team Championship", count="1",
                 sub="With Trent Seven &middot; June 19 to July 11, 2018"),
            dict(ic="3C", name="NXT UK Triple Crown", count="1",
                 sub="The only wrestler to complete it"),
            dict(ic="P", name="Progress Tag Team Championship", count="2",
                 sub="With Trent Seven &middot; first won at Chapter 41, late December 2016"),
            dict(ic="K", name="CHIKARA", count="2",
                 sub="Campeonatos de Parejas with Seven, August 21, 2016 &middot; King of Trios 2017 "
                     "with Dunne and Seven"),
            dict(ic="A", name="Attack! Pro Wrestling", count="6",
                 sub="24:7 Championship four times &middot; Tag Team Championship twice"),
            dict(ic="&#9733;", name="Recognition", count="2",
                 sub="2017 NXT Match of the Year vs Pete Dunne &middot; ESPN No. 28 of the 30 best "
                     "wrestlers under 30, 2023"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Trent Seven and Pete Dunne run through almost every team he has been in.",
        cards=[
            dict(era="2015&ndash;2022",
                 name="Moustache Mountain",
                 members="Tyler Bate, Trent Seven",
                 desc="Tag champions in CHIKARA, Progress, NXT and NXT UK. Seven ended the team by "
                      "turning on Bate on June 16, 2022."),
            dict(era="2016&ndash;2018",
                 name="British Strong Style",
                 members="Tyler Bate, Trent Seven, Pete Dunne",
                 desc="Won King of Trios in 2017 as House Strong Style and beat The Undisputed Era in "
                      "June 2018."),
            dict(era="WWE &middot; 2024",
                 name="New Catch Republic",
                 members="Tyler Bate, Pete Dunne",
                 desc="Named on February 23, 2024. Won the tag Contender Series, then lost to The "
                      "Judgment Day at Elimination Chamber: Perth."),
            dict(era="WWE &middot; 2025&ndash;present",
                 name="Los Americanos",
                 members="El Grande Americano, Bravo Americano, Rayo Americano",
                 desc="Bate and Dunne first appeared as decoys on August 4, 2025 and were named "
                      "Bravo and Rayo Americano on September 22."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One real name in the ring, several masks and alter egos.",
        cards=[
            dict(mono="IM", era="PCW &middot; 2014", name="The Iron Master",
                 desc="The billing at his Preston City Wrestling debut, Fright Night III."),
            dict(mono="TB", era="2014&ndash;present", name="Tyler Bate",
                 desc="The Big Strong Boi. Airplane spins, giant swings and the Tyler Driver '97."),
            dict(mono="AK", era="Listed alias", name="Arthur Klauser-Saxon",
                 desc="Listed by Wikipedia among his ring names. No dates are given."),
            dict(mono="EM", era="Listed alias", name="Elephant Mask",
                 desc="Listed by Wikipedia among his ring names. No dates are given."),
            dict(mono="BA", era="WWE &middot; 2025&ndash;present", name="Bravo Americano",
                 desc="His masked role in Los Americanos, named September 22, 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="The West Midlands, Progress, NXT, NXT UK and the main roster.",
        rows=[
            dict(year="2014", title="Debut",
                 desc="Debuts at PCW Fright Night III as The Iron Master. Wikipedia's infobox says 2012."),
            dict(year="2016", title="Moustache Mountain",
                 desc="Wins CHIKARA's tag titles in August and Progress's in December."),
            dict(year="2017", title="First UK Champion",
                 desc="Wins the WWE UK tournament on January 15 at 19, loses the title to Pete Dunne "
                      "on May 20, and wins King of Trios."),
            dict(year="2018", title="NXT Tag Champion",
                 desc="Wins the NXT Tag Team title with Trent Seven on June 19 and loses it on July 11."),
            dict(year="2021", title="Heritage Cup and tag gold",
                 desc="Wins the Heritage Cup in May and the NXT UK tag titles in December."),
            dict(year="2022", title="The last NXT UK Champion",
                 desc="Seven turns on him in June. Bate wins the vacant NXT UK title on July 7 and "
                      "loses it to Bron Breakker in the September unification."),
            dict(year="2024", title="New Catch Republic",
                 desc="Debuts on SmackDown on January 5, wrestles at WrestleMania XL, moves to Raw, "
                      "and tears a pectoral in July."),
            dict(year="2025", title="Bravo Americano",
                 desc="Returns on March 31 in London and joins Los Americanos as Bravo Americano."),
            dict(year="2026", title="NXT tag tournament",
                 desc="Enters the NXT tag #1 contender's tournament and loses to The Vanity Project "
                      "at Stand & Deliver on April 4."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents his record keeps returning to.",
        cards=[
            dict(name="Pete Dunne",
                 desc="Bate beat him for the first UK title in January 2017. Dunne won it at "
                      "TakeOver: Chicago in the 2017 Match of the Year and beat him again in "
                      "December. They later teamed as New Catch Republic and Los Americanos."),
            dict(name="Trent Seven",
                 desc="His trainer and partner for seven years. Seven turned on him on June 16, 2022, "
                      "and Bate beat him for the NXT UK title three weeks later."),
            dict(name="Bron Breakker",
                 desc="Unified the NXT UK title into the NXT title at Worlds Collide 2022, ending "
                      "Bate's second reign."),
            dict(name="Pretty Deadly",
                 desc="Bate and Seven took the NXT UK tag titles from them in 2021, and Bate and Dunne "
                      "beat them in his SmackDown debut in 2024."),
            dict(name="Noam Dar",
                 desc="Ended Bate's Heritage Cup reign on October 28, 2021."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Games and year-end honors.",
        rows=[
            dict(when="2017", title="NXT Year-End Award", kind="Award",
                 desc="Match of the Year for his UK title loss to Pete Dunne at TakeOver: Chicago."),
            dict(when="2023", title="ESPN under-30 list", kind="Press",
                 desc="No. 28 of the 30 best wrestlers under 30."),
            dict(when="2026", title="WWE 2K26", kind="Game",
                 desc="Playable in WWE's annual console game."),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Tyler_Bate"),
        dict(k="SmackDown Hotel", v="Roster and card position history",
             href="https://thesmackdownhotel.com/wrestlers/tyler-bate"),
        dict(k="411Mania", v="Stand & Deliver 2026 tag title result",
             href="https://411mania.com/wrestling/the-vanity-project-defeat-los-americanos-retain-nxt-tag-team-title-stand-deliver-2026/"),
        dict(k="WWE", v="Stand & Deliver 2026 results",
             href="https://www.wwe.com/article/full-stand-and-deliver-results-2026"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/tyler-bate.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who was the first WWE United Kingdom Champion?",
            a="Tyler Bate. He beat Pete Dunne in the tournament final in Blackpool on <b>January 15, "
              "2017</b>, at 19, and held the title 125 days.",
            q_ld="Who was the first WWE United Kingdom Champion?",
            a_ld="Tyler Bate became the first WWE United Kingdom Champion on January 15, 2017, beating "
                 "Pete Dunne in the tournament final in Blackpool at age 19."),
        dict(
            q="What is Tyler Bate doing in 2026?",
            a="He is with WWE as <b>Bravo Americano</b> of Los Americanos. He and Rayo Americano lost "
              "to The Vanity Project for the NXT Tag Team Championship at Stand &amp; Deliver on April "
              "4, 2026. One roster listing shows him working AAA dates from late June to November.",
            q_ld="What is Tyler Bate doing in WWE in 2026?",
            a_ld="As of November 30, 2026, Tyler Bate wrestles in WWE as Bravo Americano of Los "
                 "Americanos. His most recent sourced match was an NXT Tag Team Championship loss at "
                 "NXT Stand & Deliver on April 4, 2026."),
        dict(
            q="Is Bravo Americano Tyler Bate?",
            a="Yes. Bate and Pete Dunne were named Bravo Americano and Rayo Americano on September 22, "
              "2025, after appearing as decoys for El Grande Americano on August 4.",
            q_ld="Is Bravo Americano Tyler Bate?",
            a_ld="Yes. Tyler Bate was named Bravo Americano, and Pete Dunne Rayo Americano, on WWE "
                 "television on September 22, 2025."),
        dict(
            q="Who was the last NXT UK Champion?",
            a="Also Tyler Bate. He won the vacant title from Trent Seven on July 7, 2022 and lost it to "
              "Bron Breakker at Worlds Collide on September 4, 2022, when it was unified.",
            q_ld="Who was the last NXT UK Champion?",
            a_ld="Tyler Bate is recognized as the final NXT UK Champion. Bron Breakker beat him at NXT "
                 "Worlds Collide on September 4, 2022 to unify the title."),
        dict(
            q="What is the NXT UK Triple Crown?",
            a="Holding the NXT UK Championship, the NXT UK Tag Team Championship and the Heritage Cup. "
              "Bate is the only wrestler to do it.",
            q_ld="Who won the NXT UK Triple Crown?",
            a_ld="Tyler Bate is the only NXT UK Triple Crown winner, having held the NXT UK "
                 "Championship, NXT UK Tag Team Championship and NXT UK Heritage Cup."),
        dict(
            q="Who is Moustache Mountain?",
            a="Tyler Bate and Trent Seven. They held tag titles in CHIKARA, Progress, NXT and NXT UK. "
              "Seven ended the team on June 16, 2022.",
            q_ld="Who were Moustache Mountain?",
            a_ld="Moustache Mountain was the tag team of Tyler Bate and Trent Seven, former NXT and NXT "
                 "UK Tag Team Champions. Seven ended the team on June 16, 2022."),
        dict(
            q="Why is Tyler Bate called The Big Strong Boi?",
            a="For his strength moves, the <b>airplane spin</b> and the <b>giant swing</b>, which he "
              "works from a billed 5 ft 7 in, 175 lb frame.",
            q_ld="Why is Tyler Bate called The Big Strong Boi?",
            a_ld="Tyler Bate is called The Big Strong Boi because of his airplane spin and giant swing."),
        dict(
            q="Was Tyler Bate injured?",
            a="Yes. He tore a pectoral muscle in July 2024 and returned on Raw in London on March 31, "
              "2025. In 2025 he posted that he was not injured, just waiting, while working mostly on "
              "Main Event.",
            q_ld="When was Tyler Bate injured?",
            a_ld="Tyler Bate tore a pectoral muscle in July 2024 and returned on WWE Raw on March 31, 2025."),
        dict(
            q="What is Tyler Bate's finisher?",
            a="The <b>Tyler Driver '97</b>, a sitout double underhook powerbomb.",
            q_ld="What is Tyler Bate's finishing move?",
            a_ld="Tyler Bate's finisher is the Tyler Driver '97, a sitout double underhook powerbomb."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Born", value="March 7, 1997", sub="Dudley, West Midlands, England &middot; age 29"),
        dict(label="Billed from", value="Dudley, England"),
        dict(label="Height", value="5&#8242;7&#8243;", sub="170 cm, billed"),
        dict(label="Weight", value="175 lb", sub="79 kg, billed"),
        dict(label="Trained by", value="Dave Mastiff &middot; Trent Seven"),
        dict(label="Debut", value="2012", sub="infobox &middot; first listed match 2014, PCW"),
        dict(label="WWE debut", value="January 2017", sub="UK Championship Tournament, Blackpool, January 14&ndash;15"),
        dict(label="Last match", value="April 4, 2026", sub="L, The Vanity Project, Stand &amp; Deliver"),
        dict(label="Finisher", value="Tyler Driver '97", sub="sitout double underhook powerbomb"),
        dict(label="Current role", value="Bravo Americano", sub="Los Americanos, from September 22, 2025"),
        dict(label="Also known as", value="The Big Strong Boi &middot; The Iron Master"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1997-03-07",
    bornplace="Dudley, West Midlands, England",
    nationality="United Kingdom",
    height_cm=170,
    weight_kg=79,
    ld=dict(
        alternateName=["The Big Strong Boi", "Bravo Americano", "Arthur Klauser-Saxon",
                       "Elephant Mask", "The Iron Master"],
        award=["WWE United Kingdom / NXT UK Championship (2 reigns, 2017, 2022)",
               "NXT UK Heritage Cup (1 reign, 2021)",
               "NXT UK Tag Team Championship (1 reign, with Trent Seven)",
               "NXT Tag Team Championship (1 reign, with Trent Seven)",
               "NXT UK Triple Crown",
               "NXT Year-End Award, Match of the Year (2017)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT UK"],
        description="Tyler Bate is an English professional wrestler from Dudley, signed to WWE. He "
                    "was the inaugural WWE United Kingdom Champion in 2017 at age 19, the final NXT "
                    "UK Champion in 2022, and the only NXT UK Triple Crown winner. Since 2025 he has "
                    "wrestled masked as Bravo Americano.",
        sameAs=["https://en.wikipedia.org/wiki/Tyler_Bate"],
    ),
)
