# -*- coding: utf-8 -*-
"""Darby Allin - dossier data.

Compiled November 9, 2026, from data/darby-allin.md (every fact there carries a
URL). New page: there was no old Wrestle Lore page to harvest. Status was
searched, not recalled: as of 2026-11-09 he is the reigning AEW TNT Champion
(third reign, won at All In on August 30, 2026). He lost the Clockwork Carnage
world title match at WrestleDream on October 17, lost to Hechicero in Arena
Mexico on October 30, ran the New York City Marathon untrained on November 1,
and was on Team Ospreay, which lost the men's Blood & Guts match to the Don
Callis Family on November 4, 2026. No Full Gear 2026 match was found.

Sections and deliberate omissions:
  * Slot 5 is "factions": the Sting partnership, Team AEW 2024, Team Allin 2025,
    the 2026 trios with Orange Cassidy and Roderick Strong, the Steven Borden
    mentorship and Team Ospreay 2026.
  * Slot 10 is "feats".
  * No Signature section: no star rating was confirmed in an opened source.
  * No walk-out theme band: entrance theme title and credits not verified.
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total: none verified. record.total is the honest row count.
  * Undated bouts (Fyter Fest 2019 debut draw with Cody, the 2021 coffin match
    with Ethan Page, the August 2020 and Grand Slam 2024 title shots against Jon
    Moxley, the 2024 WrestleDream win over Brody King, the Jay White match that
    broke his foot) are in the prose, not the record table.
  * Two Wikipedia-listed accolades with garbled names (a Wrestling Observer
    "Non-Heavyweight MVP" and a 2017 "Style Battle 7") are kept off the page.
  * The web budget ran out mid-research; see the .md research note.
"""

ROWS = [
    # ---- Independents
    dict(result="L", date="2017-02-24", promo="IND",
         event="Evolve 78", opponent="Austin Theory",
         stip="Singles, Theory's Evolve debut", title=""),
    # ---- AEW
    dict(result="L", date="2019-10-16", promo="AEW", landmark=True,
         event="Dynamite", opponent="Chris Jericho",
         stip="Singles, his first world title shot", title="AEW World Championship"),
    dict(result="L", date="2020-05-23", promo="AEW", type="tag",
         event="Double or Nothing", opponent="The Casino Ladder field",
         stip="Casino Ladder match, won by Brian Cage", title=""),
    dict(result="W", date="2020-11-07", promo="AEW", landmark=True,
         event="Full Gear", opponent="Cody Rhodes",
         stip="Singles, first TNT title", title="AEW TNT Championship"),
    dict(result="W", date="2021-03-07", promo="AEW", type="tag", landmark=True,
         event="Revolution", opponent="Brian Cage & Ricky Starks",
         stip="Cinematic street fight with Sting, Sting's first match in over five years", title=""),
    dict(result="L", date="2021-05-12", promo="AEW",
         event="Dynamite", opponent="Miro",
         stip="Singles, ends the 186-day reign", title="AEW TNT Championship"),
    dict(result="L", date="2021-09-05", promo="AEW",
         event="All Out", opponent="CM Punk",
         stip="Singles", title=""),
    dict(result="W", date="2022-11-19", promo="AEW", type="tag",
         event="Full Gear", opponent="Jeff Jarrett & Jay Lethal",
         stip="No DQ, with Sting", title=""),
    dict(result="W", date="2023-01-04", promo="AEW", landmark=True,
         event="Dynamite, Seattle", opponent="Samoa Joe",
         stip="Singles, second TNT title, in his billed hometown", title="AEW TNT Championship"),
    dict(result="L", date="2023-02-01", promo="AEW",
         event="Dynamite", opponent="Samoa Joe",
         stip="No holds barred, 28 days later", title="AEW TNT Championship"),
    dict(result="L", date="2023-05-28", promo="AEW",
         event="Double or Nothing", opponent="MJF",
         stip="Four-way", title="AEW World Championship"),
    dict(result="W", date="2023-08-27", promo="AEW", type="tag", landmark=True,
         event="All In, Wembley", opponent="Christian Cage & Swerve Strickland",
         stip="Coffin match, with Sting", title=""),
    dict(result="L", date="2023-09-23", promo="AEW",
         event="Collision, Grand Rapids", opponent="Christian Cage & Luchasaurus",
         stip="Three-way, Christian pins Luchasaurus", title="AEW TNT Championship"),
    dict(result="L", date="2023-10-01", promo="AEW",
         event="WrestleDream", opponent="Christian Cage",
         stip="Two out of three falls", title="AEW TNT Championship"),
    dict(result="W", date="2024-02-07", promo="AEW", type="tag", landmark=True,
         event="Dynamite", opponent="Ricky Starks & Big Bill",
         stip="Tag, with Sting, who was 64", title="AEW World Tag Team Championship"),
    dict(result="W", date="2024-03-03", promo="AEW", type="tag", landmark=True,
         event="Revolution, Greensboro", opponent="The Young Bucks",
         stip="Tornado tag, Sting's retirement match; Ric Flair in the corner",
         title="AEW World Tag Team Championship"),
    dict(result="W", date="2024-07-24", promo="AEW", type="tag",
         event="Blood & Guts", opponent="The Elite",
         stip="Blood & Guts, for Team AEW", title=""),
    dict(result="W", date="2024-07-26", promo="AEW", type="tag",
         event="Rampage", opponent="The Royal Rampage field",
         stip="Royal Rampage, his second win, earns a world title shot", title=""),
    dict(result="W", date="2025-11-12", promo="AEW", type="tag",
         event="Blood & Guts", opponent="The Death Riders",
         stip="Blood & Guts, Team Allin with Roderick Strong and The Conglomeration", title=""),
    dict(result="L", date="2025-11-22", promo="AEW",
         event="Full Gear", opponent="PAC",
         stip="Singles, after Wheeler Yuta interferes", title=""),
    dict(result="W", date="2025-12-27", promo="AEW",
         event="Worlds End", opponent="Gabe Kidd",
         stip="Singles, a bloody one", title=""),
    dict(result="W", date="2026-01-03", promo="AEW",
         event="Collision", opponent="Wheeler Yuta",
         stip="Submission, through Death Riders interference", title=""),
    dict(result="W", date="2026-01-14", promo="AEW",
         event="Dynamite: Maximum Carnage", opponent="PAC",
         stip="Full Gear rematch", title=""),
    dict(result="W", date="2026-03-15", promo="AEW", type="tag",
         event="Revolution", opponent="The Dogs",
         stip="Tornado trios, with Orange Cassidy and Roderick Strong", title=""),
    dict(result="W", date="2026-04-12", promo="AEW",
         event="Dynasty", opponent="Andrade El Idolo",
         stip="Singles, earns a world title shot", title=""),
    dict(result="W", date="2026-04-15", promo="AEW", landmark=True,
         event="Dynamite: Spring BreakThru, Everett", opponent="MJF",
         stip="Singles, 2:15, the quickest AEW World title win", title="AEW World Championship"),
    dict(result="W", date="2026-05-09", promo="AEW",
         event="Collision: Fairway to Hell", opponent="PAC",
         stip="Title defense", title="AEW World Championship"),
    dict(result="W", date="2026-05-13", promo="AEW",
         event="Dynamite", opponent="Konosuke Takeshita",
         stip="Title defense", title="AEW World Championship"),
    dict(result="W", date="2026-05-16", promo="AEW",
         event="Collision", opponent="Sammy Guevara",
         stip="No count out, title defense", title="AEW World Championship"),
    dict(result="L", date="2026-05-24", promo="AEW", landmark=True,
         event="Double or Nothing", opponent="MJF",
         stip="Title vs hair, ends a 39-day reign", title="AEW World Championship"),
    dict(result="W", date="2026-08-30", promo="AEW", landmark=True,
         event="All In, Wembley", opponent="Kevin Knight",
         stip="Falls count anywhere; Steven Borden and Sting make the save", title="AEW TNT Championship"),
    dict(result="W", date="2026-10-14", promo="AEW",
         event="Collision", opponent="Hechicero",
         stip="Title defense", title="AEW TNT Championship"),
    dict(result="L", date="2026-10-17", promo="AEW", type="tag",
         event="WrestleDream, Orlando", opponent="Clockwork Carnage field",
         stip="Eight-man Clockwork Carnage; scored 2, Will Ospreay won with 3",
         title="AEW World Championship"),
    dict(result="L", date="2026-10-30", promo="CMLL",
         event="CMLL Dia de Muertos, Arena Mexico", opponent="Hechicero",
         stip="Singles, his first standalone CMLL show", title=""),
    dict(result="L", date="2026-11-04", promo="AEW", type="tag",
         event="Blood & Guts, Jacksonville", opponent="The Don Callis Family",
         stip="Blood & Guts, for Team Ospreay", title=""),
]

DATA = dict(
    slug="darby-allin",
    name="Darby Allin",
    realname="Samuel Ratsch",
    epithet="The Daredevil of AEW",
    hook="Record, Titles & the Climb",
    art="darby-allin",

    meta_desc=("Darby Allin: three-time AEW TNT Champion, 2026 AEW World Champion, AEW World Tag "
               "Team Champion with Sting in Sting's retirement match, and the wrestler who "
               "summited Mount Everest in 2025. Full sourced record and career."),
    og_desc=("Darby Allin from Darby Graves to AEW World Champion: three TNT reigns, the Sting "
             "partnership, the Everest summit and every world title shot, all sourced."),
    tw_desc="Darby Allin: Sting's last partner, three-time TNT Champion, AEW World Champion in 2:15, and he climbed Everest.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2014",
    height_imp="5&#8242;8&#8243;",
    weight_lb="180",
    world_titles="1",
    vitals_tagline="Coffin Drop, no look",
    support_note="Watch &middot; Titles &middot; Read",
    sp_items=[
        dict(ic="TNT", title="TNT Title History", sub="All Elite Wrestling",
             tag="Visit", href="https://www.allelitewrestling.com/aew-tnt-championship-history"),
        dict(ic="TV", title="Fights & Videos", sub="TrillerTV",
             tag="Watch", href="https://www.trillertv.com/fighter/darby-allin/4237/"),
        dict(ic="W", title="Biography", sub="Wikipedia",
             tag="Read", href="https://en.wikipedia.org/wiki/Darby_Allin"),
        dict(ic="PW", title="Latest News", sub="POST Wrestling", tag="Read", charity=True,
             href="https://www.postwrestling.com/tag/darby-allin/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="3&times; TNT Champion &middot; AEW World Champion 2026 &middot; Sting&rsquo;s last partner",
    hero_tag="Born in Arizona &middot; billed from Seattle, Washington &middot; <em>Indies &middot; "
             "Evolve &middot; AEW &middot; 2014&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW TNT Champion",
    now_tail=(" &middot; third reign since All In, August 30, 2026; lost the Clockwork Carnage "
              "world title match on October 17 and the November 4 Blood &amp; Guts match with "
              "Team Ospreay"),
    hstats=[
        dict(value="3",      x=True,  label="TNT Championships"),
        dict(value="1",      x=True,  label="AEW World Title"),
        dict(value="186",    x=False, label="Day First TNT Reign"),
        dict(value="20,958", x=False, label="Ft Kickflip on Everest"),
    ],
    ghost_link="From Darby Graves in Portland to the summit of Everest",
    vlabel="Est. 2014 &middot; billed from Seattle",
    mono="DA",

    # ---------------------------------------------------------------- 01 overview
    overview=[
        "<b>Darby Allin</b> is the wrestler AEW built its fearlessness around. He signed in April "
        "2019, the company's founding spring, and debuted at Fyter Fest that June in a time-limit "
        "draw with Cody. He is 5 feet 8 and 180 pounds, billed from Seattle, and his finisher is "
        "the Coffin Drop, a backward dive he takes without looking. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">AEW TNT Championship reigns, tied with Cody Rhodes, Sammy Guevara and Wardlow for the most</span></span>'
        "He took the TNT Championship from Cody at Full Gear on November 7, 2020 and held it 186 "
        "days, the longest reign in the title's history by Wikipedia's count. He won it again from "
        "Samoa Joe in Seattle on January 4, 2023, and a third time from Kevin Knight at All In at "
        "Wembley on August 30, 2026. He holds it as of November 9, 2026.",

        "The Sting years made him a headliner. Sting arrived at Winter Is Coming on December 2, "
        "2020 and sided with Allin against Team Taz. On March 7, 2021 they beat Brian Cage and "
        "Ricky Starks in a cinematic street fight, Sting's first match in more than five years. "
        "Allin adopted the Scorpion Deathdrop and the Scorpion Deathlock from his mentor. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">25</span>'
        '<span class="pull-cap">days as AEW World Tag Team Champions with Sting, who retired as champion on March 3, 2024</span></span>'
        "They never lost as a team. They won the AEW World Tag Team Championship from Starks and "
        "Big Bill on February 7, 2024, then beat the Young Bucks at Revolution on March 3, 2024 in "
        "Greensboro in Sting's retirement match. Allin later trained Sting's son, Steven Borden. "
        "At All In 2026 both Bordens ran in to help him win back the TNT title.",

        "He came from skateboarding and punk. He was born Samuel Ratsch in Arizona on January 7, "
        "1993, left film school, and took his ring name from Darby Crash and GG Allin. He is "
        "straight edge because of a childhood car crash that killed his uncle, who was driving "
        "drunk, and the half-skull face paint reflects how he felt after it. AR Fox and Buddy "
        "Wayne trained him. He debuted in 2014 as Darby Graves for Blue Collar Wrestling in "
        "Portland, then worked Evolve, MLW, GCW, PWG, Progress and a one-off for AAA.",

        "The world title came late and fast. After losses to Chris Jericho in 2019, Jon Moxley in "
        "2020 and 2024, and MJF in a 2023 four-way, he won the Dynasty match over Andrade El Idolo "
        "on April 12, 2026, then beat MJF on April 15 in Everett, Washington in 2:15, the quickest "
        "AEW World title win. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2:15</span>'
        '<span class="pull-cap">to beat MJF for the AEW World Championship, April 15, 2026, the fastest world title win in AEW</span></span>'
        "He defended it against PAC, Konosuke Takeshita and Sammy Guevara, and lost it back to MJF "
        "in a title vs hair match at Double or Nothing on May 24, after 39 days. In the eight-man "
        "Clockwork Carnage at WrestleDream on October 17, 2026 he scored two falls; Will Ospreay "
        "kept the title with three.",

        "Away from the ring he climbs. A broken foot against Jay White in March 2024 postponed his "
        "Everest attempt by a year. He started up on April 8, 2025, landed a kickflip at 20,958 "
        "feet on May 5 for a world record, and reached the summit on May 18, where he proposed to "
        "Sara. They married in June 2026, the day before a Forbidden Door cage match. On November "
        "1, 2026 he ran the New York City Marathon in 5:34:34 without training, two days after a "
        "match in Arena Mexico.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "AEW", "CMLL"],
        promo_labels={"IND": "Independent", "AEW": "AEW", "CMLL": "CMLL"},
        stats=[
            ("3&times;", "TNT titles"),
            ("1&times;", "AEW World title"),
            ("1&times;", "Tag title w/ Sting"),
            ("2:15",     "Fastest world title win"),
            ("7",        "World title shots"),
            ("2019",     "AEW debut"),
        ],
        lead=("Thirty-five documented bouts from 2017 to November 4, 2026, a highlight subset and "
              "not a career count. No career win&ndash;loss total is published because none was "
              "verified. Matches whose exact date was not confirmed, including his June 2019 AEW "
              "debut draw with Cody, are in the prose instead. Filter by promotion or match type, "
              "tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "AEW World"),
            ("3&times;", "AEW TNT"),
            ("1&times;", "AEW World Tag Team"),
            ("2&times;", "Royal Rampage"),
        ],
        lead=("Every belt he has held is an AEW belt. The world title count counts only the AEW "
              "World Championship."),
        rows=[
            dict(ic="W", name="AEW World Championship", count="1",
                 sub="Won from MJF on Dynamite: Spring BreakThru, April 15, 2026, Everett, Washington, "
                     "in 2:15 &middot; retained against PAC (May 9), Konosuke Takeshita (May 13) and "
                     "Sammy Guevara (May 16) &middot; lost to MJF, title vs hair, Double or Nothing, "
                     "May 24, 2026 &middot; <b>39 days</b>"),
            dict(ic="TNT", name="AEW TNT Championship", count="3",
                 sub="November 7, 2020, Full Gear, from Cody; lost to Miro May 12, 2021, <b>186 days</b> "
                     "&middot; January 4, 2023, Dynamite in Seattle, from Samoa Joe; lost back to Joe "
                     "February 1, 2023, 28 days &middot; August 30, 2026, All In, from Kevin Knight, "
                     "falls count anywhere; current, retained against Hechicero October 14, 2026"),
            dict(ic="T", name="AEW World Tag Team Championship", count="1",
                 sub="With Sting &middot; won from Ricky Starks and Big Bill, Dynamite, February 7, "
                     "2024 &middot; retained against the Young Bucks in Sting&rsquo;s retirement match, "
                     "Revolution, March 3, 2024 &middot; vacated on Sting&rsquo;s retirement, 25 days"),
            dict(ic="R", name="Royal Rampage", count="2",
                 sub="2023 and July 26, 2024 &middot; the 2024 win earned his Grand Slam title shot "
                     "against Jon Moxley"),
            dict(ic="DA", name="Dynamite Award, Breakout Star (Male)", count="1",
                 sub="2021"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He has never led a stable. He has had a partner, a student and a lot of cage teams.",
        cards=[
            dict(era="AEW &middot; 2020&ndash;2024",
                 name="Sting &amp; Darby Allin",
                 members="Sting, Darby Allin",
                 desc="Formed when Sting debuted at Winter Is Coming on December 2, 2020. Unbeaten "
                      "as a team. AEW World Tag Team Champions from February 7, 2024, and still "
                      "champions when Sting retired on March 3, 2024."),
            dict(era="AEW &middot; July 2024",
                 name="Team AEW",
                 members="Darby Allin and allies, including Bryan Danielson and FTR in 2024",
                 desc="Beat The Elite in Blood &amp; Guts on July 24, 2024."),
            dict(era="AEW &middot; November 2025",
                 name="Team Allin",
                 members="Darby Allin, Roderick Strong, The Conglomeration",
                 desc="Beat the Death Riders in Blood &amp; Guts on November 12, 2025."),
            dict(era="AEW &middot; 2026",
                 name="With Orange Cassidy &amp; Roderick Strong",
                 members="Darby Allin, Orange Cassidy, Roderick Strong",
                 desc="Beat The Dogs in a tornado trios match at Revolution on March 15, 2026."),
            dict(era="AEW &middot; 2024&ndash;present",
                 name="Mentor to Steven Borden",
                 members="Darby Allin, Steven Borden",
                 desc="He began training Sting's son in 2024; Borden debuted in 2025 and helped "
                      "him win the TNT title at All In 2026."),
            dict(era="AEW &middot; November 2026",
                 name="Team Ospreay",
                 members="Will Ospreay, Darby Allin, Adam Copeland, The Young Bucks, Steven Borden",
                 desc="Lost the men's Blood &amp; Guts match to the Don Callis Family in "
                      "Jacksonville on November 4, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One face, painted half skull, since the start. The billing grew around it.",
        cards=[
            dict(mono="DG", era="Portland &middot; 2014", name="Darby Graves",
                 desc="His first ring name, for Blue Collar Wrestling in Portland, Oregon."),
            dict(mono="SK", era="Indies &middot; 2015&ndash;2019", name="The skater from Evolve",
                 desc="Evolve from April 2016, MLW from 2017 to April 2018, and GCW, PWG, Progress "
                      "and AAA dates. The skateboard and the falls came with him."),
            dict(mono="DA", era="AEW &middot; 2019&ndash;2020", name="The founding-era daredevil",
                 desc="Signed in April 2019, a draw with Cody on debut, a world title shot against "
                      "Chris Jericho within four months."),
            dict(mono="ST", era="AEW &middot; 2020&ndash;2024", name="Sting's partner",
                 desc="The Scorpion Deathdrop and Deathlock joined the Coffin Drop. Tag champion "
                      "with the Icon and the man beside him on his last night."),
            dict(mono="WC", era="AEW &middot; 2026", name="World Champion",
                 desc="Beat MJF in 2:15 on April 15, 2026 and held the title 39 days."),
            dict(mono="EV", era="2025&ndash;present", name="The climber",
                 desc="Summited Mount Everest on May 18, 2025, and ran the 2026 New York City "
                      "Marathon untrained."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Portland skate kid to AEW World Champion, with a mountain in between.",
        rows=[
            dict(year="2014", title="Darby Graves",
                 desc="Debuts for Blue Collar Wrestling in Portland, Oregon, trained by AR Fox and "
                      "Buddy Wayne."),
            dict(year="2016", title="Evolve",
                 desc="Debuts at Evolve 59 in April 2016. Loses to Austin Theory in Theory's Evolve "
                      "debut on February 24, 2017."),
            dict(year="2017", title="MLW and the indies",
                 desc="Works Major League Wrestling from MLW One-Shot until April 2018, plus GCW, "
                      "PWG and Progress, and a 2018 six-way for AAA."),
            dict(year="2019", title="Signs with AEW",
                 desc="Signs in April. Debuts at Fyter Fest in June with a time-limit draw against "
                      "Cody. Loses to Chris Jericho for the AEW World Championship on October 16."),
            dict(year="2020", title="First TNT title, then Sting",
                 desc="Beats Cody for the TNT Championship at Full Gear on November 7. Sting debuts "
                      "on December 2 and sides with him against Team Taz."),
            dict(year="2021", title="The street fight",
                 desc="Beats Cage and Starks with Sting at Revolution on March 7. Loses the TNT title "
                      "to Miro on May 12 after 186 days. Wins AEW's first coffin match, against Ethan "
                      "Page, and loses to CM Punk at All Out on September 5."),
            dict(year="2022", title="Jarrett",
                 desc="Jeff Jarrett debuts by attacking him on November 2; Allin and Sting beat "
                      "Jarrett and Jay Lethal at Full Gear on November 19."),
            dict(year="2023", title="Second TNT title, Wembley",
                 desc="Takes the TNT title from Samoa Joe in Seattle on January 4 and loses it back "
                      "February 1. Wins the Royal Rampage. Beats Christian Cage and Swerve Strickland "
                      "with Sting in a coffin match at All In, then loses two TNT title matches to "
                      "Christian."),
            dict(year="2024", title="Sting's last night",
                 desc="Wins the tag titles with Sting on February 7 and retains them in Sting's "
                      "retirement match on March 3. Breaks his foot against Jay White on March 13. "
                      "Wins Blood &amp; Guts and the Royal Rampage in July, then loses to Jon Moxley "
                      "at Grand Slam."),
            dict(year="2025", title="Everest",
                 desc="Begins the climb April 8, sets the highest kickflip at 20,958 feet on May 5, "
                      "and summits May 18. Wins Blood &amp; Guts against the Death Riders on November "
                      "12, loses to PAC at Full Gear, and is pulled from the Continental Classic."),
            dict(year="2026", title="World Champion, then TNT again",
                 desc="Beats MJF for the AEW World Championship on April 15 and loses it back May 24. "
                      "Marries Sara in June. Beats Kevin Knight for the TNT title at All In on August "
                      "30. Loses the Clockwork Carnage on October 17 and Blood &amp; Guts on November 4."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The people who kept putting him through tables.",
        cards=[
            dict(name="Cody Rhodes", slug="cody-rhodes",
                 desc="A time-limit draw in his AEW debut at Fyter Fest 2019. He took the TNT "
                      "Championship from Cody at Full Gear on November 7, 2020."),
            dict(name="Samoa Joe", slug="samoa-joe",
                 desc="Allin took the TNT title from him in Seattle on January 4, 2023. Joe took it "
                      "back in a no holds barred match on February 1. Allin pinned him in the "
                      "Clockwork Carnage in 2026."),
            dict(name="MJF", slug="mjf",
                 desc="Beat him in a 2023 four-way. Allin took the world title from him in 2:15 on "
                      "April 15, 2026, and MJF took it back in a title vs hair match on May 24."),
            dict(name="Christian Cage", slug="christian",
                 desc="Lost a coffin match to Allin and Sting at All In 2023, then beat Allin twice "
                      "for the TNT title that fall, the second time in two out of three falls."),
            dict(name="Jon Moxley", slug="jon-moxley",
                 desc="Beat him for the AEW World Championship in 2020 and again at Grand Slam in "
                      "2024. Allin spent 2025 and 2026 fighting his Death Riders: PAC, Wheeler Yuta "
                      "and Gabe Kidd."),
            dict(name="Kevin Knight",
                 desc="Turned on him after Double or Nothing 2026. Allin beat him for the TNT title in "
                      "a falls count anywhere match at All In on August 30, 2026, then dove onto his "
                      "stretcher."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Stunts",
        lead="He films what he does, and some of it is not wrestling.",
        rows=[
            dict(when="Skate", title="Ridiculousness", kind="TV",
                 desc="His skateboarding clips aired on MTV's show; one was reportedly rejected as "
                      "too extreme."),
            dict(when="2021", title="Rhodes to the Top", kind="TV",
                 desc="Appeared as himself in the TNT reality series."),
            dict(when="2023", title="AEW Fight Forever", kind="Game",
                 desc="His video game debut."),
            dict(when="2025", title="Mount Everest", kind="Expedition",
                 desc="A world-record kickflip at 20,958 feet on May 5 and the summit on May 18, "
                      "where he proposed."),
            dict(when="2026", title="New York City Marathon", kind="Race",
                 desc="Finished November 1 in 5:34:34 by official results, with no training."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("2:15",   "Fastest AEW World title win"),
            ("186",    "Day TNT reign"),
            ("20,958", "Ft kickflip record"),
        ],
        rows=[
            dict(name="The quickest AEW World Championship win",
                 sub="2:15 over MJF, Dynamite: Spring BreakThru, April 15, 2026."),
            dict(name="The longest TNT Championship reign",
                 sub="186 days, November 7, 2020 to May 12, 2021, per Wikipedia's count as last "
                     "fetched."),
            dict(name="Three TNT reigns",
                 sub="Tied with Cody Rhodes, Sammy Guevara and Wardlow for the most."),
            dict(name="Sting's only AEW tag title partner",
                 sub="Won February 7, 2024; Sting retired as champion beside him on March 3, 2024."),
            dict(name="Summited Mount Everest",
                 sub="May 18, 2025, after a kickflip at 20,958 feet on May 5 set a world record."),
            dict(name="Two Royal Rampage wins",
                 sub="2023 and 2024."),
            dict(name="An untrained marathon",
                 sub="New York City, November 1, 2026, 5:34:34, two days after wrestling in Mexico City."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Darby_Allin"),
        dict(k="Wikipedia", v="AEW TNT Championship", href="https://en.wikipedia.org/wiki/AEW_TNT_Championship"),
        dict(k="AEW", v="TNT Championship history", href="https://www.allelitewrestling.com/aew-tnt-championship-history"),
        dict(k="POST Wrestling", v="TNT title win at All In 2026", href="https://www.postwrestling.com/?p=140245"),
        dict(k="POST Wrestling", v="Clockwork Carnage at WrestleDream 2026",
             href="https://www.postwrestling.com/2026/10/18/will-ospreay-survives-clockwork-carnage-to-retain-aew-world-championship-at-wrestledream/"),
        dict(k="POST Wrestling", v="New York City Marathon, November 2026",
             href="https://www.postwrestling.com/2026/11/01/darby-allin-completes-new-york-city-marathon/"),
        dict(k="POST Wrestling", v="All Darby Allin coverage", href="https://www.postwrestling.com/tag/darby-allin/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/darby-allin.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Darby Allin the TNT Champion?",
            a="Yes, as of November 9, 2026. He won his third TNT Championship from Kevin Knight in a "
              "falls count anywhere match at All In at Wembley on August 30, 2026, and retained it "
              "against Hechicero on October 14.",
            q_ld="Is Darby Allin the AEW TNT Champion?",
            a_ld="Yes. As of November 9, 2026, Darby Allin is the AEW TNT Champion. He won his third "
                 "reign by beating Kevin Knight in a falls count anywhere match at AEW All In at "
                 "Wembley Stadium on August 30, 2026."),
        dict(
            q="How many times has Darby Allin won the TNT Championship?",
            a="Three: from Cody at Full Gear on November 7, 2020 (186 days), from Samoa Joe on "
              "January 4, 2023 (28 days), and from Kevin Knight at All In on August 30, 2026. Three "
              "reigns ties the record shared with Cody Rhodes, Sammy Guevara and Wardlow.",
            q_ld="How many times has Darby Allin been TNT Champion?",
            a_ld="Darby Allin has won the AEW TNT Championship three times: on November 7, 2020 from "
                 "Cody Rhodes, on January 4, 2023 from Samoa Joe, and on August 30, 2026 from Kevin "
                 "Knight."),
        dict(
            q="Has Darby Allin been AEW World Champion?",
            a="Yes, once. He beat MJF on Dynamite: Spring BreakThru on April 15, 2026 in Everett, "
              "Washington in 2:15, the quickest AEW World title win. He lost it back to MJF in a "
              "title vs hair match at Double or Nothing on May 24, 2026, after 39 days.",
            q_ld="Has Darby Allin won the AEW World Championship?",
            a_ld="Yes. Darby Allin won the AEW World Championship from MJF on April 15, 2026 in 2 "
                 "minutes 15 seconds, the fastest AEW World title win. MJF regained it in a title vs "
                 "hair match at Double or Nothing on May 24, 2026, ending a 39-day reign."),
        dict(
            q="Did Darby Allin and Sting win tag titles?",
            a="Yes. They won the AEW World Tag Team Championship from Ricky Starks and Big Bill on "
              "Dynamite on February 7, 2024, and retained them against the Young Bucks in "
              "Sting's retirement match at Revolution on March 3, 2024. The titles were vacated when "
              "Sting retired.",
            q_ld="Did Darby Allin and Sting win the AEW World Tag Team Championship?",
            a_ld="Yes. Darby Allin and Sting won the AEW World Tag Team Championship from Ricky Starks "
                 "and Big Bill on February 7, 2024, and retained the titles against the Young Bucks in "
                 "Sting's retirement match at AEW Revolution on March 3, 2024."),
        dict(
            q="Who did Sting face in his retirement match?",
            a="The Young Bucks, in a tornado tag match for the AEW World Tag Team Championship at "
              "Revolution in Greensboro, North Carolina on March 3, 2024. Sting and Darby Allin won, "
              "with Ric Flair in their corner, and Sting retired undefeated in AEW.",
            q_ld="Who did Sting wrestle in his retirement match?",
            a_ld="Sting's retirement match was a tornado tag team match at AEW Revolution on March 3, "
                 "2024, in which Sting and Darby Allin beat the Young Bucks to retain the AEW World Tag "
                 "Team Championship."),
        dict(
            q="Did Darby Allin climb Mount Everest?",
            a="Yes. He began the climb on April 8, 2025, landed a kickflip at 20,958 feet on May 5 "
              "for a world record, and reached the summit on May 18, 2025. A broken foot in March "
              "2024 had pushed the attempt back a year. He proposed to Sara at the top.",
            q_ld="Did Darby Allin climb Mount Everest?",
            a_ld="Yes. AEW wrestler Darby Allin reached the summit of Mount Everest on May 18, 2025. "
                 "During the expedition he set a world record for the highest-elevation skateboard "
                 "kickflip, at 20,958 feet, on May 5, 2025."),
        dict(
            q="What is Darby Allin's real name?",
            a="Samuel Ratsch. He was born on January 7, 1993 in Arizona and is billed from Seattle. "
              "The ring name comes from Darby Crash and GG Allin.",
            q_ld="What is Darby Allin's real name?",
            a_ld="Darby Allin's real name is Samuel Ratsch. He was born on January 7, 1993, in "
                 "Arizona, and is billed from Seattle, Washington."),
        dict(
            q="When did Darby Allin debut in AEW?",
            a="He signed in April 2019 and debuted at Fyter Fest that June in a time-limit draw with "
              "Cody. His first world title shot, against Chris Jericho, came on October 16, 2019.",
            q_ld="When did Darby Allin debut in AEW?",
            a_ld="Darby Allin signed with AEW in April 2019 and debuted at Fyter Fest in June 2019, "
                 "wrestling Cody Rhodes to a time-limit draw."),
        dict(
            q="Why does Darby Allin wear face paint?",
            a="The half-skull paint reflects how he felt after a childhood car crash that killed his "
              "uncle, who was driving drunk. The same crash is why he is straight edge.",
            q_ld="Why does Darby Allin paint his face?",
            a_ld="Darby Allin's half-skull face paint reflects feeling half-dead after a childhood car "
                 "crash that killed his uncle, a drunk driver. The crash is also why he is straight "
                 "edge."),
        dict(
            q="What is Darby Allin's finishing move?",
            a="The Coffin Drop, a backward dive he takes without looking. Since partnering with Sting "
              "he also uses the Scorpion Deathdrop and the Scorpion Deathlock.",
            q_ld="What is Darby Allin's finisher?",
            a_ld="Darby Allin's finishing move is the Coffin Drop. He also uses the Scorpion Deathdrop "
                 "and Scorpion Deathlock, adopted from his mentor Sting."),
        dict(
            q="What is Darby Allin doing in November 2026?",
            a="He is the TNT Champion. He lost the Clockwork Carnage world title match on October 17, "
              "lost to Hechicero in Arena Mexico on October 30, ran the New York City Marathon on "
              "November 1, and was on Team Ospreay when the Don Callis Family won Blood &amp; Guts on "
              "November 4. No Full Gear match for him had been reported as of November 9.",
            q_ld="What is Darby Allin doing in November 2026?",
            a_ld="As of November 9, 2026, Darby Allin is the AEW TNT Champion. He ran the New York City "
                 "Marathon on November 1, 2026 and competed for Team Ospreay in the men's Blood and "
                 "Guts match on November 4, 2026, which the Don Callis Family won."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Samuel Ratsch"),
        dict(label="Born", value="January 7, 1993", sub="Arizona &middot; age 33"),
        dict(label="Billed from", value="Seattle, Washington"),
        dict(label="Height", value="5&#8242;8&#8243;", sub="173 cm, as billed"),
        dict(label="Weight", value="180 lb", sub="82 kg &middot; as billed"),
        dict(label="Trained by", value="AR Fox &middot; Buddy Wayne"),
        dict(label="Debut", value="2014", sub="as Darby Graves, Blue Collar Wrestling, Portland"),
        dict(label="AEW debut", value="June 2019", sub="Fyter Fest, draw with Cody"),
        dict(label="Finisher", value="Coffin Drop", sub="plus the Scorpion Deathdrop"),
        dict(label="Lifestyle", value="Straight edge"),
        dict(label="Also known as", value="Darby Graves"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1993-01-07",
    bornplace="Arizona, United States",
    nationality="United States",
    height_cm=173,
    weight_kg=82,
    ld=dict(
        alternateName=["Samuel Ratsch", "Darby Graves"],
        award=["AEW World Championship (1 reign, 2026)",
               "AEW TNT Championship (3 reigns: 2020-2021, 2023, 2026-present)",
               "AEW World Tag Team Championship (1 reign, with Sting, 2024)",
               "Royal Rampage (2023, 2024)",
               "Dynamite Award, Breakout Star Male (2021)"],
        knowsAbout=["Professional wrestling", "All Elite Wrestling", "Skateboarding", "Mountaineering"],
        description="Darby Allin is an American professional wrestler signed to All Elite Wrestling "
                    "since April 2019. He is a three-time AEW TNT Champion, won the AEW World "
                    "Championship from MJF in April 2026, and won the AEW World Tag Team "
                    "Championship with Sting, retaining it in Sting's retirement match on March 3, "
                    "2024. He reached the summit of Mount Everest on May 18, 2025.",
        sameAs=["https://en.wikipedia.org/wiki/Darby_Allin"],
    ),
)
