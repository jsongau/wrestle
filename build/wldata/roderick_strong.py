# -*- coding: utf-8 -*-
"""Roderick Strong - dossier data.

Compiled November 30, 2026, FROM data/roderick-strong.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: as of 2026-11-30 he is active in AEW with The
Conglomeration. His last documented match is the Anarchy in the Arena loss at
Full Gear on November 14, 2026 in Phoenix (Wrestling Inc). No injury reported.

Sections and deliberate omissions:
  * No Signature section: no star rating and no formal finisher in an opened
    source. The Sick Kick is named once in prose.
  * No walk-out theme band: no entrance-theme credit was verified.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total. record.total is the honest row count.
  * Rows without a verified day are text only: the 2007 and 2008 FIP title
    changes with Erick Stevens, the February 2016 TV title loss to Ishii, DDT4
    2007 and 2008, Final Battle 2014 over Adam Page, Dynasty 2024 over Kyle
    O'Reilly, and the 2025 Continental Classic.
  * The July 5, 2017 NXT title match with Bobby Roode is a row as a loss: Roode
    kept the title (flagged in the .md as implied by context).
  * Full Gear 2026: the article lists the losing six but does not split them
    into Death Riders and Conglomeration. The row names only the winners.
  * The Undisputed Era faction page (/factions/the-undisputed-era/) is being
    built in parallel and is linked from the factions slot as instructed.
"""

ROWS = [
    # ---- Ring of Honor, FIP, PWG
    dict(result="W", date="2005-09-24", promo="ROH", landmark=True,
         event="ROH, Survival of the Fittest 2005", opponent="Tournament field",
         stip="Wins Survival of the Fittest", title=""),
    dict(result="W", date="2005-12-17", promo="ROH", type="tag", landmark=True,
         event="Final Battle 2005", opponent="Sal Rinauro & Tony Mamaluke",
         stip="Tag, with Austin Aries; Generation Next", title="ROH World Tag Team Championship"),
    dict(result="L", date="2006-09-16", promo="ROH", type="tag",
         event="Glory By Honor V, Night 2", opponent="Chris Hero & Claudio Castagnoli",
         stip="Tag, with Aries; reign ends at 273 days", title="ROH World Tag Team Championship"),
    dict(result="W", date="2006-11-10", promo="FIP", landmark=True,
         event="FIP, Inverness, Florida", opponent="Bryan Danielson",
         stip="Title vs. career", title="FIP World Heavyweight Championship"),
    dict(result="W", date="2006-11-17", promo="PWG", type="tag",
         event="PWG", opponent="Super Dragon & B-Boy",
         stip="Tag, with Davey Richards; lost the next day", title="PWG World Tag Team Championship"),
    dict(result="L", date="2008-07-06", promo="PWG", type="tag",
         event="PWG Life During Wartime", opponent="The Age of the Fall",
         stip="Tag, with Jack Evans", title="PWG World Tag Team Championship"),
    dict(result="W", date="2010-09-11", promo="ROH", landmark=True,
         event="Glory By Honor IX", opponent="Tyler Black",
         stip="No Disqualification; wins the world title", title="ROH World Championship"),
    dict(result="L", date="2011-03-19", promo="ROH",
         event="Manhattan Mayhem IV", opponent="Eddie Edwards",
         stip="Reign ends at 189 days", title="ROH World Championship"),
    dict(result="W", date="2012-03-31", promo="ROH", landmark=True,
         event="Showdown in the Sun", opponent="Jay Lethal",
         stip="Completes the ROH Triple Crown", title="ROH World Television Championship"),
    dict(result="L", date="2012-06-29", promo="ROH",
         event="ROH", opponent="Adam Cole",
         stip="Reign ends at 90 days", title="ROH World Television Championship"),
    dict(result="W", date="2012-12-16", promo="ROH",
         event="Final Battle 2012", opponent="Michael Elgin",
         stip="Quits the House of Truth after the win", title=""),
    dict(result="W", date="2014-12-12", promo="PWG", landmark=True,
         event="PWG Black Cole Sun", opponent="Kyle O'Reilly",
         stip="Guerrilla Warfare", title="PWG World Championship"),
    dict(result="W", date="2015-02-20", promo="FIP",
         event="FIP", opponent="",
         stip="Third FIP world title reign begins", title="FIP World Heavyweight Championship"),
    dict(result="W", date="2015-10-23", promo="ROH",
         event="Glory By Honor XIV", opponent="Jay Lethal",
         stip="Second TV title reign", title="ROH World Television Championship"),
    dict(result="W", date="2015-12-18", promo="ROH",
         event="Final Battle 2015", opponent="Bobby Fish",
         stip="Title defense", title="ROH World Television Championship"),
    dict(result="L", date="2016-03-05", promo="PWG",
         event="PWG", opponent="Zack Sabre Jr.",
         stip="Reign ends at 449 days", title="PWG World Championship"),
    dict(result="L", date="2016-07-29", promo="PWG",
         event="PWG Thirteen", opponent="Zack Sabre Jr.",
         stip="Rematch", title="PWG World Championship"),
    # ---- WWE NXT
    dict(result="W", date="2017-05-20", promo="WWE",
         event="NXT TakeOver: Chicago", opponent="Eric Young",
         stip="Singles", title=""),
    dict(result="L", date="2017-07-05", promo="WWE",
         event="NXT", opponent="Bobby Roode",
         stip="Title match; Roode retained", title="NXT Championship"),
    dict(result="L", date="2017-11-18", promo="WWE", type="tag",
         event="NXT TakeOver: WarGames", opponent="The Undisputed Era, SAnitY",
         stip="WarGames, with The Authors of Pain", title=""),
    dict(result="L", date="2018-04-07", promo="WWE", type="tag", landmark=True,
         event="NXT TakeOver: New Orleans", opponent="Adam Cole & Kyle O'Reilly",
         stip="Dusty Classic final; turned on partner Pete Dunne and joined The Undisputed Era",
         title="NXT Tag Team Championship"),
    dict(result="L", date="2018-06-19", promo="WWE", type="tag",
         event="UK Championship Tournament, London", opponent="Moustache Mountain",
         stip="Tag, with Kyle O'Reilly; Freebird reign ends", title="NXT Tag Team Championship"),
    dict(result="W", date="2018-06-21", promo="WWE", type="tag",
         event="NXT", opponent="Moustache Mountain",
         stip="Tag, with O'Reilly; towel thrown in; aired July 11", title="NXT Tag Team Championship"),
    dict(result="W", date="2018-08-18", promo="WWE", type="tag",
         event="NXT TakeOver: Brooklyn 4", opponent="Moustache Mountain",
         stip="Tag, with O'Reilly; title defense", title="NXT Tag Team Championship"),
    dict(result="L", date="2019-01-26", promo="WWE", type="tag",
         event="NXT TakeOver: Phoenix", opponent="The War Raiders",
         stip="Tag, with O'Reilly; reign ends", title="NXT Tag Team Championship"),
    dict(result="L", date="2019-06-01", promo="WWE",
         event="NXT TakeOver: XXV", opponent="Matt Riddle",
         stip="Singles", title=""),
    dict(result="W", date="2019-09-18", promo="WWE", landmark=True,
         event="NXT, first USA Network episode", opponent="Velveteen Dream",
         stip="First WWE singles title", title="NXT North American Championship"),
    dict(result="W", date="2019-12-25", promo="WWE",
         event="NXT", opponent="Austin Theory",
         stip="Title defense; Theory's NXT TV debut", title="NXT North American Championship"),
    dict(result="L", date="2020-01-22", promo="WWE",
         event="NXT", opponent="Keith Lee",
         stip="Reign ends at 126 days", title="NXT North American Championship"),
    dict(result="L", date="2020-07-01", promo="WWE",
         event="NXT The Great American Bash", opponent="Dexter Lumis",
         stip="Strap match", title=""),
    dict(result="W", date="2021-09-21", promo="WWE", landmark=True,
         event="NXT", opponent="Kushida",
         stip="With Diamond Mine", title="NXT Cruiserweight Championship"),
    dict(result="L", date="2022-01-04", promo="WWE",
         event="NXT New Year's Evil", opponent="Carmelo Hayes",
         stip="Unification; the Cruiserweight title is retired", title="NXT Cruiserweight Championship"),
    # ---- AEW
    dict(result="W", date="2023-05-17", promo="AEW",
         event="AEW Dynamite", opponent="Chris Jericho",
         stip="Falls Count Anywhere", title=""),
    dict(result="L", date="2023-07-01", promo="AEW",
         event="AEW Collision", opponent="Samoa Joe",
         stip="Owen Hart Cup quarterfinal", title=""),
    dict(result="W", date="2023-08-13", promo="PWG",
         event="PWG", opponent="Michael Oku",
         stip="PWG return", title=""),
    dict(result="L", date="2023-09-13", promo="AEW",
         event="AEW Dynamite: Grand Slam", opponent="Samoa Joe",
         stip="Grand Slam tournament final", title=""),
    dict(result="W", date="2024-03-03", promo="AEW", landmark=True,
         event="Revolution 2024", opponent="Orange Cassidy",
         stip="First AEW title", title="AEW International Championship"),
    dict(result="L", date="2024-05-26", promo="AEW",
         event="Double or Nothing 2024", opponent="Will Ospreay",
         stip="Reign ends at 84 days", title="AEW International Championship"),
    dict(result="L", date="2024-07-26", promo="ROH",
         event="ROH Death Before Dishonor 2024", opponent="Mark Briscoe",
         stip="Title match", title="ROH World Championship"),
    dict(result="L", date="2024-07-27", promo="ROH", type="tag",
         event="Battle of the Belts XI", opponent="Sons of Texas",
         stip="Trios, Undisputed Kingdom with Matt Taven and Mike Bennett", title="ROH World Six-Man Tag Team Championship"),
    dict(result="L", date="2024-08-25", promo="AEW",
         event="All In 2024", opponent="Casino Gauntlet field",
         stip="Christian Cage won the gauntlet", title=""),
    dict(result="L", date="2024-11-23", promo="AEW",
         event="Full Gear 2024", opponent="MJF",
         stip="Singles, after three straight wins", title=""),
    dict(result="L", date="2025-02-19", promo="AEW",
         event="AEW Dynamite", opponent="Orange Cassidy",
         stip="Winner earned a title shot", title=""),
    dict(result="L", date="2025-05-25", promo="AEW", type="tag",
         event="Double or Nothing 2025", opponent="Don Callis Family",
         stip="The Paragon, with Adam Cole and Kyle O'Reilly", title=""),
    dict(result="L", date="2025-07-12", promo="AEW",
         event="All In 2025", opponent="Casino Gauntlet field",
         stip="MJF won the gauntlet", title=""),
    dict(result="W", date="2025-11-12", promo="AEW", type="tag", landmark=True,
         event="Blood & Guts 2025", opponent="Death Riders",
         stip="With O'Reilly, Darby Allin, Mark Briscoe and Orange Cassidy", title=""),
    dict(result="W", date="2025-12-27", promo="AEW", type="tag",
         event="Worlds End 2025", opponent="Death Riders",
         stip="Mixed Nuts Mayhem, with The Conglomeration and Toni Storm", title=""),
    dict(result="L", date="2026-02-07", promo="AEW",
         event="AEW Collision", opponent="Tommaso Ciampa, Claudio Castagnoli",
         stip="Three-way; Ciampa retained", title="AEW TNT Championship"),
    dict(result="W", date="2026-03-15", promo="AEW", type="tag",
         event="Revolution 2026", opponent="The Dogs",
         stip="Tornado trios, with Orange Cassidy and Darby Allin", title=""),
    dict(result="W", date="2026-04-12", promo="AEW", type="tag", landmark=True,
         event="Dynasty 2026", opponent="The Dogs",
         stip="With Cassidy and O'Reilly, the returning mystery partner", title="AEW World Trios Championship"),
    dict(result="L", date="2026-07-29", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="The Demand",
         stip="With Cassidy and O'Reilly; reign ends at 108 days", title="AEW World Trios Championship"),
    dict(result="L", date="2026-08-15", promo="AEW",
         event="AEW Collision", opponent="Kyle O'Reilly",
         stip="Continental Challenge Cup, first round", title=""),
    dict(result="L", date="2026-09-09", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="Swerve Strickland, Kofi & Austin Creed",
         stip="With Cassidy and O'Reilly; title match", title="AEW World Trios Championship"),
    dict(result="L", date="2026-11-14", promo="AEW", type="tag",
         event="Full Gear 2026, Phoenix", opponent="The Cut",
         stip="Anarchy in the Arena; White pinned Moxley", title=""),
]

DATA = dict(
    slug="roderick-strong",
    name="Roderick Strong",
    realname="Christopher Lindsey",
    epithet="Mr. Ring of Honor",
    hook="Record, Titles & the Triple Crown",
    art="roderick-strong",

    meta_desc=("Roderick Strong: 2010 ROH World Champion, second ROH Triple Crown winner, PWG World "
               "Champion, The Undisputed Era in NXT (tag, North American and Cruiserweight titles), "
               "AEW International and Trios Champion, and status as of November 2026. Sourced."),
    og_desc=("Mr. Ring of Honor: an ROH World title, the Triple Crown, gold in PWG, FIP, NXT and AEW, "
             "and four stables with Adam Cole and Kyle O'Reilly. All sourced."),
    tw_desc="Roderick Strong: ROH World Champion, NXT North American Champion, AEW Trios Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2000",
    height_imp="5&#8242;10&#8243;",
    weight_lb="200",
    world_titles="1",
    vitals_tagline="Generation Next &middot; Undisputed Era &middot; Conglomeration",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW Shop", sub="Official merch", tag="Shop",
             href="https://www.shopaew.com/"),
        dict(ic="ROH", title="Ring of Honor", sub="Watch on Honor Club", tag="Watch",
             href="https://www.honorclub.com/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Roderick_Strong"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="ROH World Champion 2010 &middot; ROH Triple Crown &middot; NXT North American Champion &middot; AEW Trios Champion 2026",
    hero_tag="Eau Claire, Wisconsin &middot; raised in Florida &middot; <em>ROH &middot; FIP &middot; PWG "
             "&middot; NXT &middot; AEW &middot; 2000&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, active",
    now_tail=(" &middot; with The Conglomeration; last wrestled in Anarchy in the Arena at Full Gear "
              "on November 14, 2026"),
    hstats=[
        dict(value="1",    x=True,  label="ROH World Title"),
        dict(value="2",    x=True,  label="ROH TV Reigns"),
        dict(value="3",    x=True,  label="NXT Titles Held"),
        dict(value="2026", x=False, label="AEW Trios Champion"),
    ],
    ghost_link="From a Florida debut as The Jester to Mr. Ring of Honor and gold in four more promotions",
    vlabel="Est. 2000 &middot; Eau Claire, Wisconsin",
    mono="RS",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Roderick Strong</b> is the wrestler Ring of Honor called Mr. Ring of Honor. He held the "
        "ROH World Championship, the ROH World Television Championship twice and the ROH World Tag "
        "Team Championship, and in 2012 he became the second man to win the ROH Triple Crown. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2nd</span>'
        '<span class="pull-cap">ROH Triple Crown winner, completed March 31, 2012</span></span>'
        "He was born Christopher Lindsey on July 26, 1983 in Eau Claire, Wisconsin, and grew up in "
        "Florida. Jim Neidhart was among his trainers. He debuted on March 24, 2000 as The Jester.",

        "He won Survival of the Fittest in 2005, and that December he and Austin Aries took the ROH "
        "tag titles at Final Battle as Generation Next. On September 11, 2010 he beat Tyler Black for "
        "the ROH World Championship in a No Disqualification match at Glory By Honor IX. Eddie "
        "Edwards took it from him on March 19, 2011. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">189</span>'
        '<span class="pull-cap">days as ROH World Champion, 2010 to 2011</span></span>'
        "He beat Jay Lethal for the TV title in 2012 and again in 2015. In Florida he won the FIP "
        "World Heavyweight Championship three times, the first from Bryan Danielson in 2006. In PWG "
        "he won three tag titles and, in 2014, the PWG World Championship from Kyle O'Reilly.",

        "NXT signed him in 2016. At TakeOver: New Orleans on April 7, 2018 he turned on his partner "
        "Pete Dunne in the Dusty Classic final and joined The Undisputed Era with Adam Cole, Kyle "
        "O'Reilly and Bobby Fish. With O'Reilly he held the NXT Tag Team Championship until "
        "TakeOver: Phoenix in January 2019. On September 18, 2019 he beat Velveteen Dream for the "
        "NXT North American Championship on the first NXT episode on USA Network. In 2021 he formed "
        "Diamond Mine and won the NXT Cruiserweight Championship from Kushida.",

        "His NXT tag history is easy to misread. He held the title twice: first as a Freebird Rule "
        "co-champion from April 2018, on a reign Fish and O'Reilly began, and then with O'Reilly "
        "from the June 21, 2018 taping, which aired July 11. Wikipedia's article prints these dates "
        "out of order. This page follows the NXT title list.",

        "His WWE contract expired in November 2022. He debuted in AEW on April 26, 2023, saving Adam "
        "Cole from the Jericho Appreciation Society, and beat Chris Jericho in a Falls Count Anywhere "
        "match on May 17. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">84</span>'
        '<span class="pull-cap">days as AEW International Champion in 2024</span></span>'
        "He joined Cole in Undisputed Kingdom, and on March 3, 2024 he beat Orange Cassidy for the AEW "
        "International Championship at Revolution. Will Ospreay took it at Double or Nothing on May 26.",

        "In 2025 he formed The Paragon with Cole and O'Reilly and won Blood and Guts against the Death "
        "Riders. He joined The Conglomeration on March 22, 2026. Three weeks later he, Cassidy and "
        "O'Reilly won the AEW World Trios Championship at Dynasty. They held it 108 days. As of "
        "November 30, 2026 he is active. His last documented match was Anarchy in the Arena at Full "
        "Gear in Phoenix on November 14, where his wife, Marina Shafir, saved him from a branding.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["ROH", "FIP", "PWG", "WWE", "AEW"],
        promo_labels={"ROH": "Ring of Honor", "FIP": "Full Impact Pro", "PWG": "PWG",
                      "WWE": "WWE NXT", "AEW": "AEW"},
        stats=[
            ("1&times;", "ROH World title"),
            ("2&times;", "ROH TV titles"),
            ("3&times;", "FIP World titles"),
            ("1&times;", "PWG World title"),
            ("3&times;", "NXT singles &amp; tag belts"),
            ("2&times;", "AEW titles"),
        ],
        lead=("Documented bouts and title changes from 2005 to 2026, a highlight subset and not a "
              "career count. No career win&ndash;loss total is published because none was verified. "
              "Filter by promotion or match type, tap a column header to sort, and turn spoilers on "
              "to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",    "World title reign"),
            ("2",    "ROH TV reigns"),
            ("2012", "Triple Crown"),
            ("2026", "AEW Trios"),
        ],
        lead="Gold in ROH, FIP, PWG, NXT and AEW, singles and tag.",
        rows=[
            dict(ic="W", name="ROH World Championship", count="1",
                 sub="September 11, 2010, Glory By Honor IX, from Tyler Black, No Disqualification "
                     "&middot; lost to Eddie Edwards at Manhattan Mayhem IV, March 19, 2011 &middot; <b>189 days</b>"),
            dict(ic="TV", name="ROH World Television Championship", count="2",
                 sub="March 31, 2012, Showdown in the Sun, from Jay Lethal (Triple Crown), lost to Adam "
                     "Cole June 29, 2012 &middot; October 23, 2015, Glory By Honor XIV, from Lethal, lost "
                     "to Tomohiro Ishii at Honor Rising: Japan, February 2016"),
            dict(ic="T", name="ROH World Tag Team Championship", count="1",
                 sub="With Austin Aries &middot; December 17, 2005, Final Battle, from Sal Rinauro and "
                     "Tony Mamaluke &middot; lost to the Kings of Wrestling September 16, 2006 &middot; 273 days"),
            dict(ic="FP", name="FIP World Heavyweight Championship", count="3",
                 sub="November 10, 2006, from Bryan Danielson, title vs. career &middot; regained at "
                     "FIP Redefined &middot; February 20 to April 18, 2015, lost to Rich Swann"),
            dict(ic="PW", name="PWG World Championship", count="1",
                 sub="December 12, 2014, from Kyle O'Reilly, Guerrilla Warfare &middot; lost to Zack "
                     "Sabre Jr. March 5, 2016 &middot; 449 days"),
            dict(ic="PT", name="PWG World Tag Team Championship", count="3",
                 sub="With Davey Richards (2006), Pac (DDT4 2007) and Jack Evans (DDT4 2008). The only "
                     "wrestler to win DDT4 with two different partners"),
            dict(ic="NX", name="NXT Tag Team Championship", count="2",
                 sub="The Undisputed Era &middot; Freebird Rule co-champion from April 2018, lost June "
                     "19, 2018 &middot; with Kyle O'Reilly from the June 21, 2018 taping (aired July 11), "
                     "lost at TakeOver: Phoenix, January 26, 2019"),
            dict(ic="NA", name="NXT North American Championship", count="1",
                 sub="September 18, 2019, from Velveteen Dream &middot; lost to Keith Lee January 22, "
                     "2020 &middot; 126 days"),
            dict(ic="CW", name="NXT Cruiserweight Championship", count="1",
                 sub="September 21, 2021, from Kushida &middot; lost to Carmelo Hayes at New Year's "
                     "Evil, January 4, 2022, in the unification match"),
            dict(ic="IN", name="AEW International Championship", count="1",
                 sub="March 3, 2024, Revolution, from Orange Cassidy &middot; lost to Will Ospreay at "
                     "Double or Nothing, May 26, 2024 &middot; 84 days"),
            dict(ic="T3", name="AEW World Trios Championship", count="1",
                 sub="With Orange Cassidy and Kyle O'Reilly &middot; April 12, 2026, Dynasty, from The "
                     "Dogs &middot; lost to The Demand July 29, 2026 &middot; 108 days"),
            dict(ic="TR", name="Tournaments", count="5",
                 sub="ROH Survival of the Fittest 2005 &middot; PWG DDT4 2007 (with Pac) and 2008 (with "
                     "Jack Evans) &middot; ROH Honor Gauntlet and Toronto Gauntlet 2010"),
            dict(ic="AW", name="Awards", count="5",
                 sub="Wrestling Observer Most Improved 2005 &middot; NXT Tag Team of the Year 2018 and "
                     "2020 &middot; SoCal Uncensored Match of the Year 2006 and 2013"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=("Ten groups in 25 years. Four of them include Adam Cole or Kyle O'Reilly. The NXT "
              "years are covered on the <a class=\"opp-link\" href=\"/factions/the-undisputed-era/\">"
              "Undisputed Era</a> page."),
        cards=[
            dict(era="ROH &middot; 2004",
                 name="Generation Next",
                 members="Roderick Strong, Austin Aries, Alex Shelley, Jack Evans",
                 desc="Formed May 22, 2004. Strong and Aries held the ROH tag titles for 273 days."),
            dict(era="ROH &middot; 2007",
                 name="No Remorse Corps",
                 members="Roderick Strong, Davey Richards, Rocky Romero",
                 desc="Formed February 2007 with Richards. Romero joined later."),
            dict(era="ROH &middot; 2013&ndash;2014",
                 name="The Decade",
                 members="Roderick Strong, B.J. Whitmer, Jimmy Jacobs",
                 desc="Formed at Final Battle 2013. Strong was ousted in 2014."),
            dict(era="NXT &middot; 2018&ndash;2021",
                 name="The Undisputed Era",
                 members="Adam Cole, Kyle O'Reilly, Bobby Fish, Roderick Strong",
                 desc="Joined April 7, 2018 by turning on Pete Dunne. Two NXT tag reigns and the North "
                      "American title. It ended in early 2021."),
            dict(era="NXT &middot; 2021&ndash;2022",
                 name="Diamond Mine",
                 members="Roderick Strong, Tyler Rust, Hachiman, Malcolm Bivens",
                 desc="Formed June 22, 2021. Strong won the Cruiserweight title that September."),
            dict(era="AEW &middot; 2023&ndash;2024",
                 name="Undisputed Kingdom",
                 members="Adam Cole, Roderick Strong, Matt Taven, Mike Bennett",
                 desc="Formed at Worlds End 2023 and named January 3, 2024."),
            dict(era="AEW &middot; 2025",
                 name="The Paragon",
                 members="Adam Cole, Kyle O'Reilly, Roderick Strong",
                 desc="Formed April 9, 2025. Lost to the Don Callis Family at Double or Nothing."),
            dict(era="AEW &middot; 2026&ndash;present",
                 name="The Conglomeration",
                 members="Roderick Strong, Orange Cassidy, Kyle O'Reilly",
                 desc="Joined March 22, 2026. AEW World Trios Champions for 108 days."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name since the start. The stables and the alignment changed around it.",
        cards=[
            dict(mono="JS", era="Florida &middot; 2000", name="The Jester",
                 desc="His debut name on the Florida independent circuit, March 24, 2000."),
            dict(mono="GN", era="ROH &middot; 2004&ndash;2016", name="Mr. Ring of Honor",
                 desc="Generation Next, a world title, two TV titles and the Triple Crown. He said he "
                      "would always be Mr. ROH."),
            dict(mono="UE", era="NXT &middot; 2018&ndash;2021", name="Undisputed Era heel",
                 desc="Turned on Pete Dunne to join. Tag and North American gold followed."),
            dict(mono="DM", era="NXT &middot; 2021&ndash;2022", name="Diamond Mine leader",
                 desc="New group, Cruiserweight Champion in 2021."),
            dict(mono="CG", era="AEW &middot; 2023&ndash;present", name="Cole's ally, then Conglomeration",
                 desc="Undisputed Kingdom and The Paragon with Cole, then trios gold with Cassidy and "
                      "O'Reilly."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Twenty-six years, from Florida independents to ROH, NXT and AEW.",
        rows=[
            dict(year="2000", title="Debut", desc="Wrestles as The Jester on March 24."),
            dict(year="2003", title="ROH", desc="Joins Ring of Honor in September."),
            dict(year="2004", title="Generation Next", desc="Forms May 22 with Aries, Shelley and Evans."),
            dict(year="2005", title="First ROH gold",
                 desc="Survival of the Fittest in September; tag titles with Aries at Final Battle."),
            dict(year="2006", title="FIP World Champion",
                 desc="Beats Bryan Danielson on November 10; loses the ROH tag titles in September."),
            dict(year="2007", title="No Remorse Corps",
                 desc="Forms with Davey Richards; DDT4 and PWG tag titles with Pac."),
            dict(year="2008", title="DDT4 again", desc="Wins it with Jack Evans."),
            dict(year="2010", title="ROH World Champion", desc="Beats Tyler Black on September 11."),
            dict(year="2012", title="Triple Crown",
                 desc="TV title from Jay Lethal March 31; loses it to Adam Cole June 29."),
            dict(year="2014", title="PWG World Champion", desc="Beats Kyle O'Reilly on December 12."),
            dict(year="2015", title="Second TV title",
                 desc="From Lethal October 23; retains against Bobby Fish at Final Battle."),
            dict(year="2016", title="To NXT",
                 desc="Leaves ROH after the June tapings; NXT debut October 19."),
            dict(year="2018", title="The Undisputed Era",
                 desc="Turns on Pete Dunne April 7; tag champion with O'Reilly."),
            dict(year="2019", title="North American Champion",
                 desc="Loses the tag titles in January; beats Velveteen Dream September 18."),
            dict(year="2021", title="Diamond Mine",
                 desc="The Undisputed Era ends; Diamond Mine forms June 22; Cruiserweight title September 21."),
            dict(year="2022", title="Leaves WWE",
                 desc="Loses the Cruiserweight title January 4; contract expires in November."),
            dict(year="2023", title="AEW debut",
                 desc="April 26; beats Jericho May 17; Grand Slam tournament final September 13."),
            dict(year="2024", title="International Champion",
                 desc="Beats Orange Cassidy March 3; loses to Will Ospreay May 26."),
            dict(year="2025", title="The Paragon",
                 desc="Forms with Cole and O'Reilly; wins Blood and Guts November 12."),
            dict(year="2026", title="Trios champion",
                 desc="Joins The Conglomeration; Trios titles April 12 to July 29; Full Gear November 14."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Most of his opponents became partners at some point. The record shows both sides.",
        cards=[
            dict(name="Kyle O'Reilly",
                 desc="Took his PWG title in 2014. Partner in NXT and AEW. Beat him at Dynasty 2024, "
                      "lost to him in the 2026 Cup first round."),
            dict(name="Adam Cole",
                 desc="Took Strong's TV title in 2012. Partner in three groups. Cole turned on him in 2021."),
            dict(name="Bobby Fish",
                 desc="Beat him for the ROH TV title at Final Battle 2015. Later an Undisputed Era partner."),
            dict(name="Jay Lethal",
                 desc="Strong beat him for the ROH TV title in 2012 and 2015."),
            dict(name="Orange Cassidy",
                 desc="Strong took his International title in 2024. Trios champions together in 2026."),
            dict(name="Samoa Joe",
                 desc="Beat him in the 2023 Owen Hart Cup quarterfinal and the Grand Slam tournament final."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Awards &amp; Recognition",
        lead="Honors from the Observer, NXT and the California independents.",
        rows=[
            dict(when="2005", title="Most Improved Wrestler", kind="Award",
                 desc="Wrestling Observer Newsletter."),
            dict(when="2006", title="SoCal Uncensored Match of the Year", kind="Award",
                 desc="With Jack Evans against Super Dragon and Davey Richards in PWG."),
            dict(when="2010", title="Nippon TV Cup award", kind="Award",
                 desc="Outstanding Performance, with Eddie Edwards."),
            dict(when="2013", title="SoCal Uncensored Match of the Year", kind="Award",
                 desc="With Eddie Edwards against the Inner City Machine Guns and The Young Bucks."),
            dict(when="2018", title="NXT Tag Team of the Year", kind="Award",
                 desc="With Kyle O'Reilly."),
            dict(when="2020", title="NXT Tag Team of the Year", kind="Award",
                 desc="With The Undisputed Era."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("2nd", "ROH Triple Crown winner"),
            ("5", "Promotions with his gold"),
            ("2", "DDT4 wins, two partners"),
        ],
        rows=[
            dict(name="Second ROH Triple Crown winner",
                 sub="World, TV and tag titles, completed March 31, 2012."),
            dict(name="Only wrestler to win DDT4 with two different partners",
                 sub="Pac in 2007, Jack Evans in 2008."),
            dict(name="North American Champion on NXT's USA Network debut",
                 sub="Beat Velveteen Dream on September 18, 2019."),
            dict(name="Held the last NXT Cruiserweight title before unification",
                 sub="Lost it to Carmelo Hayes on January 4, 2022; the title was retired."),
            dict(name="Title vs. career win over Bryan Danielson",
                 sub="FIP, November 10, 2006."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Roderick Strong", href="https://en.wikipedia.org/wiki/Roderick_Strong"),
        dict(k="Wikipedia", v="The Undisputed Era", href="https://en.wikipedia.org/wiki/The_Undisputed_Era"),
        dict(k="WWE.com", v="North American title defense vs Austin Theory",
             href="https://wwe.com/shows/wwenxt/2019-12-25/article/nxt-north-american-championship-roderick-strong-austin-theory"),
        dict(k="Fightful", v="Joins The Conglomeration",
             href="https://www.fightful.com/wrestling/roderick-strong-officially-joins-the-conglomeration-on-aew-collision-slam-dunk-sunday"),
        dict(k="Fightful", v="Trios titles at Dynasty", href="https://www.fightful.com/?p=299054"),
        dict(k="Wrestling Inc.", v="Anarchy in the Arena, Full Gear 2026",
             href="https://www.wrestlinginc.com/2317070/aew-full-gear-2026-the-cut-anarchy-in-the-arena-death-riders-conglomeration/"),
        dict(k="POST Wrestling", v="Roderick Strong archive", href="https://www.postwrestling.com/tag/roderick-strong/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/roderick-strong.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Was Roderick Strong ROH World Champion?",
            a="Yes, once. He beat Tyler Black at Glory By Honor IX on September 11, 2010 and lost to "
              "Eddie Edwards at Manhattan Mayhem IV on March 19, 2011.",
            q_ld="Did Roderick Strong win the ROH World Championship?",
            a_ld="Yes. Roderick Strong won the ROH World Championship from Tyler Black on September 11, "
                 "2010 and held it 189 days, losing to Eddie Edwards on March 19, 2011."),
        dict(
            q="Why is he called Mr. Ring of Honor?",
            a="The nickname dates to late 2013. He had wrestled for ROH since 2003 and won its world, "
              "TV and tag titles. In 2016 he said he would always be known as Mr. ROH.",
            q_ld="Why is Roderick Strong called Mr. Ring of Honor?",
            a_ld="Roderick Strong wrestled for Ring of Honor from 2003 to 2016 and won its world, "
                 "television and tag team titles. The nickname Mr. Ring of Honor was coined in late 2013."),
        dict(
            q="Is Roderick Strong an ROH Triple Crown winner?",
            a="Yes. Beating Jay Lethal for the TV title on March 31, 2012 made him the second ROH "
              "Triple Crown winner.",
            q_ld="Is Roderick Strong an ROH Triple Crown Champion?",
            a_ld="Yes. Roderick Strong became the second ROH Triple Crown Champion on March 31, 2012 "
                 "when he won the ROH World Television Championship from Jay Lethal."),
        dict(
            q="How did Roderick Strong join The Undisputed Era?",
            a="He turned on his partner Pete Dunne in the Dusty Classic final at TakeOver: New Orleans "
              "on April 7, 2018, letting Kyle O'Reilly pin Dunne.",
            q_ld="When did Roderick Strong join The Undisputed Era?",
            a_ld="Roderick Strong joined The Undisputed Era on April 7, 2018 at NXT TakeOver: New "
                 "Orleans by turning on his tag partner Pete Dunne."),
        dict(
            q="What titles did Roderick Strong win in NXT?",
            a="The NXT Tag Team Championship twice, the North American Championship in 2019 and the "
              "Cruiserweight Championship in 2021.",
            q_ld="What championships did Roderick Strong win in WWE NXT?",
            a_ld="In NXT, Roderick Strong won the NXT Tag Team Championship twice, the NXT North "
                 "American Championship from Velveteen Dream in 2019, and the NXT Cruiserweight "
                 "Championship from Kushida in 2021."),
        dict(
            q="When did Roderick Strong debut in AEW?",
            a="April 26, 2023, when he saved Adam Cole from the Jericho Appreciation Society. His WWE "
              "contract had expired in November 2022.",
            q_ld="When did Roderick Strong join AEW?",
            a_ld="Roderick Strong debuted in AEW on April 26, 2023, after his WWE contract expired in "
                 "November 2022."),
        dict(
            q="Has Roderick Strong won a title in AEW?",
            a="Two. The International Championship from Orange Cassidy on March 3, 2024, and the World "
              "Trios Championship with Cassidy and Kyle O'Reilly on April 12, 2026.",
            q_ld="What AEW championships has Roderick Strong held?",
            a_ld="Roderick Strong has held the AEW International Championship (2024, 84 days) and the "
                 "AEW World Trios Championship with Orange Cassidy and Kyle O'Reilly (2026, 108 days)."),
        dict(
            q="Who is Roderick Strong married to?",
            a="Marina Shafir, a wrestler and mixed martial artist. They married on November 7, 2018. At "
              "Full Gear 2026 she pulled Jay White off him with a sleeper.",
            q_ld="Who is Roderick Strong's wife?",
            a_ld="Roderick Strong is married to wrestler and mixed martial artist Marina Shafir. They "
                 "married on November 7, 2018."),
        dict(
            q="What is Roderick Strong's real name?",
            a="Christopher Lindsey. He was born July 26, 1983 in Eau Claire, Wisconsin, and raised in Florida.",
            q_ld="What is Roderick Strong's real name?",
            a_ld="Roderick Strong's real name is Christopher Lindsey. He was born on July 26, 1983 in "
                 "Eau Claire, Wisconsin."),
        dict(
            q="What is Roderick Strong's status in November 2026?",
            a="Active in AEW with The Conglomeration. His last documented match was Anarchy in the "
              "Arena at Full Gear on November 14, 2026, a loss to The Cut.",
            q_ld="Is Roderick Strong still wrestling in 2026?",
            a_ld="Yes. As of November 30, 2026, Roderick Strong was an active AEW wrestler with The "
                 "Conglomeration, last documented at AEW Full Gear on November 14, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Christopher Lindsey"),
        dict(label="Born", value="July 26, 1983", sub="Eau Claire, Wisconsin &middot; age 43"),
        dict(label="Billed from", value="New Orleans, Louisiana", sub="also Tampa, Florida"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm, as billed"),
        dict(label="Weight", value="200 lb", sub="91 kg &middot; also billed at 205 lb"),
        dict(label="Trained by", value="Jim Neidhart &middot; The Warlord &middot; Prince Iaukea &middot; Tim Mahoney &middot; his father"),
        dict(label="Debut", value="March 24, 2000", sub="as The Jester, Florida"),
        dict(label="AEW debut", value="April 26, 2023"),
        dict(label="Spouse", value="Marina Shafir", sub="married November 7, 2018"),
        dict(label="Last match", value="November 14, 2026", sub="Full Gear, Phoenix"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1983-07-26",
    bornplace="Eau Claire, Wisconsin, United States",
    nationality="United States",
    height_cm=178,
    weight_kg=91,
    ld=dict(
        alternateName=["Christopher Lindsey", "The Jester", "Mr. Ring of Honor", "Mr. ROH"],
        award=["ROH World Championship (1 reign, 2010-2011)",
               "ROH World Television Championship (2 reigns)",
               "ROH World Tag Team Championship (1 reign, with Austin Aries)",
               "ROH Triple Crown (2012)",
               "FIP World Heavyweight Championship (3 reigns)",
               "PWG World Championship (1 reign)",
               "PWG World Tag Team Championship (3 reigns)",
               "NXT Tag Team Championship (2 reigns)",
               "NXT North American Championship (1 reign)",
               "NXT Cruiserweight Championship (1 reign)",
               "AEW International Championship (1 reign, 2024)",
               "AEW World Trios Championship (1 reign, 2026)"],
        knowsAbout=["Professional wrestling", "Ring of Honor", "WWE NXT", "All Elite Wrestling",
                    "Pro Wrestling Guerrilla"],
        description="Roderick Strong is an American professional wrestler signed to All Elite "
                    "Wrestling. Known as Mr. Ring of Honor, he was ROH World Champion in 2010 and the "
                    "second ROH Triple Crown winner. In NXT he was a member of The Undisputed Era and "
                    "held the NXT Tag Team, North American and Cruiserweight titles. In AEW he has held "
                    "the International and World Trios championships.",
        sameAs=["https://en.wikipedia.org/wiki/Roderick_Strong"],
    ),
)
