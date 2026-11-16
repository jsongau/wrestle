# -*- coding: utf-8 -*-
"""Kyle O'Reilly - dossier data.

Compiled November 16, 2026, FROM data/kyle-o-reilly.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: as of 2026-11-16 he is active in AEW with The
Conglomeration. His last documented match is the October 31, 2026 Collision
trios loss to The Cut (Wrestling Inc). He was cleared after the August 26 eye
scare. No Full Gear 2026 match was found.

Sections and deliberate omissions:
  * No Signature section: no finisher list or star ratings in an opened source.
    The ankle lock appears in the Cup prose only.
  * No walk-out theme band: no entrance-theme credit was verified.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total. record.total is the honest row count.
  * NXT tag reign dates: the title list gives taping dates; WWE counts from the
    air dates. Rows use WWE's December 20, 2017 start for reign one and taping
    dates (June 21, 2018; August 15, 2019) for reigns two and three, with the
    air dates in the stip. TakeOver: Phoenix (2019-01-26) is computed from the
    219-day reign and matches the Bleacher Report headline.
  * Eddie Kingston: the brief asked to link him from The Conglomeration. No
    opened source places Kingston in the group, so he is not named.
  * The Oct 31, 2026 trios loss and the All In 2026 Trios Roulette Royale are
    not rows: partners and result were not confirmed in an opened source.
  * Dates flagged in the .md: Vengeance Day (2021-02-14) and In Your House
    (2021-06-13) come from data/adam-cole.md, not a fresh fetch.
"""

ROWS = [
    # ---- Ring of Honor: reDRagon
    dict(result="W", date="2013-03-02", promo="ROH", type="tag", landmark=True,
         event="ROH 11th Anniversary Show", opponent="The Briscoe Brothers",
         stip="Tag, with Bobby Fish; reDRagon's first title", title="ROH World Tag Team Championship"),
    dict(result="L", date="2013-07-27", promo="ROH", type="tag",
         event="ROH, Providence", opponent="Forever Hooligans",
         stip="Tag, with Fish; first reign ends", title="ROH World Tag Team Championship"),
    dict(result="W", date="2013-08-17", promo="ROH", type="tag",
         event="ROH, New York", opponent="The American Wolves",
         stip="Tag, with Fish; second reign", title="ROH World Tag Team Championship"),
    dict(result="W", date="2013-08-31", promo="PWG", landmark=True,
         event="Battle of Los Angeles 2013", opponent="Tournament final",
         stip="Wins the BOLA tournament", title=""),
    dict(result="L", date="2014-03-08", promo="ROH", type="tag",
         event="ROH, Chicago Ridge", opponent="The Young Bucks",
         stip="Tag, with Fish; second reign ends", title="ROH World Tag Team Championship"),
    dict(result="W", date="2014-05-17", promo="ROH", type="tag",
         event="War of the Worlds 2014", opponent="The Young Bucks",
         stip="Tag, with Fish; third reign", title="ROH World Tag Team Championship"),
    dict(result="W", date="2014-05-23", promo="PWG", landmark=True,
         event="PWG", opponent="Adam Cole",
         stip="Ends Cole's record reign", title="PWG World Championship"),
    dict(result="W", date="2014-06-22", promo="ROH", type="tag",
         event="Best in the World 2014", opponent="The Addiction",
         stip="Tag, with Fish; title defense", title="ROH World Tag Team Championship"),
    # ---- New Japan juniors
    dict(result="W", date="2014-11-03", promo="NJPW", type="tag",
         event="Super Jr. Tag Tournament 2014", opponent="The Young Bucks",
         stip="Tournament final, with Fish", title=""),
    dict(result="W", date="2014-11-08", promo="NJPW", type="tag", landmark=True,
         event="Power Struggle", opponent="Time Splitters",
         stip="Tag, with Fish", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="W", date="2014-11-23", promo="ROH", type="tag",
         event="Tag Wars 2014", opponent="ACH & Matt Sydal, The Addiction, The Briscoe Brothers",
         stip="Tournament, with Fish; retains", title="ROH World Tag Team Championship"),
    dict(result="L", date="2014-12-12", promo="PWG",
         event="PWG", opponent="Roderick Strong",
         stip="Guerrilla Warfare", title="PWG World Championship"),
    dict(result="L", date="2015-02-11", promo="NJPW", type="tag",
         event="The New Beginning in Osaka", opponent="The Young Bucks",
         stip="Three-way with the Time Splitters, with Fish", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="W", date="2015-03-27", promo="ROH", type="tag",
         event="Supercard of Honor IX", opponent="The Kingdom",
         stip="Tag, with Fish; title defense", title="ROH World Tag Team Championship"),
    dict(result="L", date="2015-04-04", promo="ROH", type="tag",
         event="ROH TV, San Antonio", opponent="The Addiction",
         stip="Tag, with Fish; third reign ends", title="ROH World Tag Team Championship"),
    dict(result="L", date="2015-06-07", promo="NJPW",
         event="Best of the Super Juniors XXII final", opponent="Kushida",
         stip="Tournament final", title=""),
    dict(result="W", date="2015-08-16", promo="NJPW", type="tag",
         event="G1 Climax 25 finals", opponent="The Young Bucks",
         stip="Tag, with Fish; second reign", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2016-01-04", promo="NJPW", type="tag",
         event="Wrestle Kingdom 10", opponent="The Young Bucks",
         stip="Four-way, with Fish", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2016-10-10", promo="NJPW",
         event="King of Pro-Wrestling", opponent="Katsuyori Shibata",
         stip="His first NJPW singles title match", title="NEVER Openweight Championship"),
    dict(result="W", date="2016-12-02", promo="ROH", landmark=True,
         event="Final Battle 2016", opponent="Adam Cole",
         stip="Wins the world title", title="ROH World Championship"),
    dict(result="L", date="2017-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom 11", opponent="Adam Cole",
         stip="Tokyo Dome; reign ends at 33 days", title="ROH World Championship"),
    # ---- WWE NXT: The Undisputed Era
    dict(result="W", date="2017-11-18", promo="WWE", type="tag", landmark=True,
         event="NXT TakeOver: WarGames", opponent="SAnitY, The Authors of Pain & Roderick Strong",
         stip="WarGames, with Adam Cole and Bobby Fish", title=""),
    dict(result="W", date="2017-12-20", promo="WWE", type="tag", landmark=True,
         event="NXT", opponent="SAnitY",
         stip="Tag, with Fish; taped November 29, aired December 20", title="NXT Tag Team Championship"),
    dict(result="W", date="2018-04-07", promo="WWE", type="tag", landmark=True,
         event="NXT TakeOver: New Orleans", opponent="Pete Dunne & Roderick Strong",
         stip="Dusty Classic final, with Adam Cole; Strong turned on Dunne", title="NXT Tag Team Championship"),
    dict(result="L", date="2018-06-19", promo="WWE", type="tag",
         event="UK Championship Tournament, London", opponent="Moustache Mountain",
         stip="Tag, with Roderick Strong; reign ends at 180 days", title="NXT Tag Team Championship"),
    dict(result="W", date="2018-06-21", promo="WWE", type="tag",
         event="NXT", opponent="Moustache Mountain",
         stip="Tag, with Strong; Bate's corner threw in the towel; aired July 11", title="NXT Tag Team Championship"),
    dict(result="L", date="2019-01-26", promo="WWE", type="tag",
         event="NXT TakeOver: Phoenix", opponent="The War Raiders",
         stip="Tag, with Strong; second reign ends", title="NXT Tag Team Championship"),
    dict(result="W", date="2019-08-15", promo="WWE", type="tag",
         event="NXT", opponent="The Street Profits",
         stip="Tag, with Fish; aired August 28", title="NXT Tag Team Championship"),
    dict(result="L", date="2020-02-16", promo="WWE", type="tag",
         event="NXT TakeOver: Portland", opponent="BroserWeights",
         stip="Tag, with Fish; third reign ends", title="NXT Tag Team Championship"),
    dict(result="L", date="2020-10-04", promo="WWE", landmark=True,
         event="NXT TakeOver 31", opponent="Finn Balor",
         stip="NXT Year-End Match of the Year", title="NXT Championship"),
    dict(result="L", date="2021-01-06", promo="WWE",
         event="NXT New Year's Evil", opponent="Finn Balor",
         stip="Title match", title="NXT Championship"),
    dict(result="W", date="2021-04-08", promo="WWE", landmark=True,
         event="NXT TakeOver: Stand & Deliver", opponent="Adam Cole",
         stip="Unsanctioned match, Night 2", title=""),
    dict(result="L", date="2021-06-13", promo="WWE",
         event="NXT TakeOver: In Your House", opponent="Karrion Kross",
         stip="Five-way", title="NXT Championship"),
    dict(result="L", date="2021-07-06", promo="WWE",
         event="NXT The Great American Bash", opponent="Adam Cole",
         stip="Singles", title=""),
    dict(result="W", date="2021-08-22", promo="WWE", landmark=True,
         event="NXT TakeOver 36", opponent="Adam Cole",
         stip="The Undisputed Finale, two out of three falls", title=""),
    # ---- AEW
    dict(result="L", date="2022-03-06", promo="AEW", type="tag",
         event="Revolution 2022", opponent="Jurassic Express",
         stip="Three-way with The Young Bucks, with Fish", title="AEW World Tag Team Championship"),
    dict(result="W", date="2022-06-08", promo="AEW",
         event="AEW Dynamite", opponent="Casino Battle Royale field",
         stip="Wins the Casino Battle Royale", title=""),
    dict(result="L", date="2022-06-08", promo="AEW", landmark=True,
         event="AEW Dynamite", opponent="Jon Moxley",
         stip="Interim title eliminator; neck injury led to fusion surgery", title=""),
    dict(result="L", date="2024-08-25", promo="AEW",
         event="All In 2024", opponent="Casino Gauntlet field",
         stip="Christian pinned him to win the gauntlet", title=""),
    dict(result="L", date="2024-12-11", promo="AEW",
         event="Winter Is Coming", opponent="Adam Cole",
         stip="Singles", title=""),
    dict(result="L", date="2025-05-25", promo="AEW", type="tag",
         event="Double or Nothing 2025", opponent="Don Callis Family",
         stip="The Paragon, with Cole and Strong", title=""),
    dict(result="W", date="2025-11-12", promo="AEW", type="tag", landmark=True,
         event="Blood & Guts 2025", opponent="Death Riders",
         stip="With Allin, Briscoe, Cassidy and Strong; made Moxley submit", title=""),
    dict(result="W", date="2025-11-22", promo="AEW", landmark=True,
         event="Full Gear 2025", opponent="Jon Moxley",
         stip="No Holds Barred, by submission", title=""),
    dict(result="W", date="2026-04-12", promo="AEW", type="tag", landmark=True,
         event="Dynasty 2026", opponent="The Dogs",
         stip="Returns as mystery partner, with Cassidy and Strong; first AEW title",
         title="AEW World Trios Championship"),
    dict(result="D", date="2026-05-20", promo="AEW",
         event="AEW Dynamite", opponent="Jon Moxley",
         stip="Time-limit draw, title eliminator", title=""),
    dict(result="L", date="2026-05-24", promo="AEW",
         event="Double or Nothing 2026", opponent="Jon Moxley",
         stip="By submission; handshake after", title="AEW Continental Championship"),
    dict(result="L", date="2026-07-29", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="The Demand",
         stip="With Cassidy and Strong; reign ends at 108 days", title="AEW World Trios Championship"),
    dict(result="W", date="2026-08-15", promo="AEW",
         event="AEW Collision", opponent="Roderick Strong",
         stip="Continental Challenge Cup, first round", title=""),
    dict(result="W", date="2026-08-22", promo="AEW",
         event="AEW Collision, Reading", opponent="Orange Cassidy",
         stip="Cup quarterfinal, ankle lock", title=""),
    dict(result="L", date="2026-08-26", promo="AEW",
         event="AEW Dynamite, Glasgow", opponent="Nigel McGuinness",
         stip="Cup semifinal; tapped to the London Dungeon", title=""),
    dict(result="L", date="2026-10-24", promo="AEW",
         event="AEW Collision, Winston-Salem", opponent="Jay White",
         stip="Main event; Blade Runner", title=""),
]

DATA = dict(
    slug="kyle-o-reilly",
    name="Kyle O'Reilly",
    realname="Kyle Greenwood",
    epithet="The Undisputed Striker",
    hook="Record, Titles & the Tag Team",
    art="kyle-o-reilly",

    meta_desc=("Kyle O'Reilly: reDRagon with Bobby Fish (3 ROH and 2 IWGP Junior tag titles), "
               "ROH World Champion in 2016, three NXT Tag Team reigns with The Undisputed Era, the "
               "2021 Adam Cole trilogy, neck fusion surgery, and the 2026 AEW Trios title. Sourced."),
    og_desc=("reDRagon, The Undisputed Era, the unsanctioned match with Adam Cole, and the comeback "
             "from neck fusion surgery to AEW Trios gold. All sourced."),
    tw_desc="Kyle O'Reilly: tag champion in ROH, New Japan, NXT and AEW, and an ROH World Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2005",
    height_imp="6&#8242;0&#8243;",
    weight_lb="206",
    vitals_tagline="reDRagon &middot; Undisputed Era &middot; Conglomeration",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW Shop", sub="Official merch", tag="Shop",
             href="https://www.shopaew.com/"),
        dict(ic="ROH", title="Ring of Honor", sub="Watch on Honor Club", tag="Watch",
             href="https://www.honorclub.com/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Kyle_O%27Reilly"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="ROH World Champion 2016 &middot; 3&times; NXT Tag Team Champion &middot; AEW World Trios Champion 2026",
    hero_tag="Delta, British Columbia &middot; billed from Vancouver &middot; <em>ECCW &middot; ROH "
             "&middot; PWG &middot; NJPW &middot; NXT &middot; AEW &middot; 2005&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, active",
    now_tail=(" &middot; with The Conglomeration; reached the 2026 Continental Challenge Cup "
              "semifinal and last wrestled on Collision on October 31, 2026"),
    hstats=[
        dict(value="8",    x=True,  label="Tag Title Reigns"),
        dict(value="3",    x=True,  label="NXT Tag Reigns"),
        dict(value="1",    x=True,  label="ROH World Title"),
        dict(value="2026", x=False, label="AEW Trios Champion"),
    ],
    ghost_link="From the House of Pain school in British Columbia to tag gold on four stages",
    vlabel="Est. 2005 &middot; Delta, British Columbia",
    mono="KO",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Kyle O'Reilly</b> is a tag wrestler first. With Bobby Fish as reDRagon he won the ROH "
        "World Tag Team Championship three times and the IWGP Junior Heavyweight Tag Team "
        "Championship twice. With The Undisputed Era he won the NXT Tag Team Championship three "
        "times. In 2026 he added the AEW World Trios Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">8&times;</span>'
        '<span class="pull-cap">Tag title reigns across ROH, New Japan and NXT, plus AEW Trios gold in 2026</span></span>'
        "He was born Kyle Greenwood on March 1, 1987 in Delta, British Columbia. He graduated from "
        "the ECCW House of Pain school in 2006 and holds a purple belt in Brazilian jiu-jitsu.",

        "reDRagon took the ROH tag titles from the Briscoe Brothers at the 11th Anniversary Show on "
        "March 2, 2013. They traded the belts with the Forever Hooligans, the American Wolves and "
        "The Young Bucks, and won Tag Wars in 2014. In New Japan they won the 2014 Super Jr. Tag "
        "Tournament and beat the Time Splitters for the junior tag titles at Power Struggle on "
        "November 8, 2014. The Young Bucks took them back twice, the last time at Wrestle Kingdom 10. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">33</span>'
        '<span class="pull-cap">days as ROH World Champion, December 2, 2016 to January 4, 2017</span></span>'
        "On December 2, 2016 he beat Adam Cole for the ROH World Championship at Final Battle. Cole "
        "won it back in the Tokyo Dome at Wrestle Kingdom 11.",

        "In NXT he, Fish and Cole formed The Undisputed Era at TakeOver: Brooklyn III on August 19, "
        "2017. They won the first WarGames match in over 17 years that November, and NXT tag gold "
        "aired December 20. With Cole he won the 2018 Dusty Classic. Roderick Strong joined, and the "
        "group held the tag titles under the Freebird Rule. NXT named them Tag Team of the Year "
        "three years running, from 2018 to 2020. On October 4, 2020 he lost to Finn Balor for the "
        "NXT Championship at TakeOver 31, which NXT named its Match of the Year.",

        "A few dates need setting straight. The NXT title list dates two of his tag title wins "
        "to the TV tapings of June 21, 2018 and August 15, 2019, while WWE counts from the air "
        "dates of July 11 and August 28. This page uses the tapings and notes the air dates. "
        "His TakeOver 31 match with Finn Balor was on October 4, 2020. His billed height of 6 "
        "feet is tagged as dubious even by Wikipedia.",

        "Cole broke up the group with a superkick and a brainbuster on the steel steps at "
        "Vengeance Day in February 2021. O'Reilly won the unsanctioned match at TakeOver: Stand "
        "&amp; Deliver on April 8, lost at The Great American Bash on July 6, and won the two out "
        "of three falls Undisputed Finale at TakeOver 36 on August 22, 2021. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2022</span>'
        '<span class="pull-cap">Neck fusion surgery, after a June 2022 match with Jon Moxley</span></span>'
        "He debuted in AEW on December 22, 2021 and reunited reDRagon. He won the Casino Battle "
        "Royale on June 8, 2022, then hurt his neck in a match with Jon Moxley. Neck fusion surgery "
        "and complications kept him out until Revolution on March 3, 2024.",

        "Back in AEW he joined The Conglomeration with Mark Briscoe and Orange Cassidy. He made "
        "Moxley submit at Blood and Guts on November 12, 2025, then beat him in a No Holds Barred "
        "match at Full Gear ten days later. Another injury followed. He returned as the mystery "
        "partner at Dynasty on April 12, 2026, and he, Cassidy and Strong won the Trios titles. "
        "They held them 108 days.",

        "In the 2026 Continental Challenge Cup he beat Roderick Strong on August 15 and Orange "
        "Cassidy with an ankle lock on August 22. Nigel McGuinness made him tap in the semifinal "
        "in Glasgow on August 26. His right eye swelled and AEW feared a broken orbital bone, "
        "but doctors cleared him before All In. As of November 16, 2026 he is active. His last "
        "documented match was on Collision on October 31.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["ROH", "PWG", "NJPW", "WWE", "AEW"],
        promo_labels={"ROH": "Ring of Honor", "PWG": "PWG", "NJPW": "New Japan",
                      "WWE": "WWE NXT", "AEW": "AEW"},
        stats=[
            ("3&times;", "ROH tag titles"),
            ("2&times;", "IWGP Jr. tag titles"),
            ("3&times;", "NXT tag titles"),
            ("1&times;", "ROH World title"),
            ("1&times;", "AEW Trios title"),
            ("2026",     "Cup semifinal"),
        ],
        lead=("Documented bouts and title changes from 2013 to 2026, a highlight subset and not a "
              "career count. No career win&ndash;loss total is published because none was verified. "
              "Three NXT tag rows use taping dates; the air dates are in the notes. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",        "World title reign"),
            ("8",        "Tag reigns, ROH NJPW NXT"),
            ("1",        "AEW Trios reign"),
            ("2013",     "Battle of Los Angeles"),
        ],
        lead="Most of the gold came in pairs or trios. The ROH World and PWG World titles are his alone.",
        rows=[
            dict(ic="W", name="ROH World Championship", count="1",
                 sub="December 2, 2016, Final Battle, from Adam Cole &middot; lost back to Cole at "
                     "Wrestle Kingdom 11, Tokyo Dome, January 4, 2017 &middot; <b>33 days</b>"),
            dict(ic="T", name="ROH World Tag Team Championship", count="3",
                 sub="With Bobby Fish as reDRagon &middot; March 2, 2013, from the Briscoes, lost "
                     "July 27, 2013 to the Forever Hooligans &middot; August 17, 2013, from the "
                     "American Wolves, lost March 8, 2014 to The Young Bucks &middot; May 17, 2014, War "
                     "of the Worlds, from The Young Bucks, lost April 4, 2015 to The Addiction"),
            dict(ic="IW", name="IWGP Junior Heavyweight Tag Team Championship", count="2",
                 sub="With Fish &middot; November 8, 2014, Power Struggle, from the Time Splitters, "
                     "lost February 11, 2015 &middot; August 16, 2015, from The Young Bucks, lost at "
                     "Wrestle Kingdom 10, January 4, 2016"),
            dict(ic="NX", name="NXT Tag Team Championship", count="3",
                 sub="The Undisputed Era &middot; with Fish, aired December 20, 2017, from SAnitY "
                     "(Cole and Strong added under the Freebird Rule), 180 days &middot; with Strong, "
                     "June 21, 2018 taping, from Moustache Mountain, to TakeOver: Phoenix &middot; with "
                     "Fish, August 15, 2019 taping, from The Street Profits, to TakeOver: Portland"),
            dict(ic="T3", name="AEW World Trios Championship", count="1",
                 sub="With Orange Cassidy and Roderick Strong &middot; April 12, 2026, Dynasty, from "
                     "The Dogs &middot; lost to The Demand July 29, 2026 &middot; 108 days"),
            dict(ic="PW", name="PWG World Championship", count="1",
                 sub="May 23, 2014, from Adam Cole &middot; lost to Roderick Strong in Guerrilla "
                     "Warfare, December 12, 2014"),
            dict(ic="TR", name="Tournaments", count="6",
                 sub="PWG Battle of Los Angeles 2013 &middot; Super Jr. Tag Tournament 2014 (with Fish) "
                     "&middot; ROH Tag Wars 2014 (with Fish) &middot; Dusty Rhodes Tag Team Classic 2018 "
                     "(with Cole) &middot; AEW Casino Battle Royale 2022 &middot; ECCW Pacific Cup 2007"),
            dict(ic="CA", name="Canadian titles", count="4",
                 sub="NWA Canadian Junior Heavyweight Championship &times;3 (2007) &middot; ECCW "
                     "Championship (January 14, 2017, over El Phantasmo)"),
            dict(ic="AW", name="Awards", count="6",
                 sub="NXT Year-End Tag Team of the Year 2018, 2019, 2020 and Match of the Year 2020 "
                     "&middot; PWI Tag Team of the Year 2019 &middot; PWI 500 No. 32 (2016)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=("Six teams. Adam Cole is in three of them. reDRagon and The "
              "Undisputed Era are covered on <a class=\"opp-link\" href=\"/wrestlers/adam-cole/\">Adam "
              "Cole's</a> page too."),
        cards=[
            dict(era="ROH &middot; PWG &middot; 2011",
                 name="Future Shock",
                 members="Kyle O'Reilly, Adam Cole",
                 desc="The first team with Cole, named in August 2011. They debuted in PWG on "
                      "October 22, 2011."),
            dict(era="ROH &middot; 2012",
                 name="Team Ambition",
                 members="Kyle O'Reilly, Davey Richards",
                 desc="Formed January 7, 2012 with Richards, one of his trainers."),
            dict(era="2012&ndash;2022",
                 name="reDRagon",
                 members="Kyle O'Reilly, Bobby Fish",
                 desc="Debuted November 3, 2012. Three ROH World Tag Team reigns, two IWGP Junior "
                      "Heavyweight Tag Team reigns, the 2014 Super Jr. Tag Tournament and Tag Wars. "
                      "Reunited in AEW in 2022."),
            dict(era="NXT &middot; 2017&ndash;2021",
                 name="The Undisputed Era",
                 members="Adam Cole, Kyle O'Reilly, Bobby Fish, Roderick Strong",
                 desc="Formed August 19, 2017 at TakeOver: Brooklyn III. WarGames winners in 2017, "
                      "three NXT tag reigns for O'Reilly, NXT Tag Team of the Year 2018 to 2020. It "
                      "ended in March 2021 when Cole turned on O'Reilly."),
            dict(era="AEW &middot; 2025",
                 name="The Paragon",
                 members="Adam Cole, Kyle O'Reilly, Roderick Strong",
                 desc="Formed April 9, 2025 and named the next day. Lost to the Don Callis Family "
                      "at Double or Nothing on May 25, 2025."),
            dict(era="AEW &middot; 2024&ndash;present",
                 name="The Conglomeration",
                 members="Kyle O'Reilly, Orange Cassidy, Mark Briscoe, Roderick Strong",
                 desc="Formed June 2024. O'Reilly rejoined at All In Zero Hour on July 12, 2025. "
                      "He, Cassidy and Strong held the AEW World Trios titles for 108 days in 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name his whole career. The partners changed, and so did the side of the line.",
        cards=[
            dict(mono="KO", era="ECCW &middot; 2005&ndash;2009", name="The Canadian junior",
                 desc="House of Pain graduate and three-time NWA Canadian Junior Heavyweight "
                      "Champion in 2007."),
            dict(mono="RD", era="ROH &middot; NJPW &middot; 2012&ndash;2017", name="reDRagon striker",
                 desc="Five tag reigns with Bobby Fish across ROH and New Japan, then ROH "
                      "World Champion in 2016."),
            dict(mono="UE", era="NXT &middot; 2017&ndash;2021", name="Undisputed Era",
                 desc="Three NXT tag reigns, WarGames in 2017 and the Dusty Classic in 2018. "
                      "The group ended when Cole turned on him in 2021."),
            dict(mono="CG", era="AEW &middot; 2024&ndash;present", name="Conglomeration face",
                 desc="Back from neck fusion surgery as a face at Revolution 2024."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Twenty years, from Canadian juniors to tag gold in ROH, New Japan, NXT and AEW.",
        rows=[
            dict(year="2005", title="Debut",
                 desc="First ECCW TV appearance on December 23."),
            dict(year="2006", title="House of Pain graduate",
                 desc="Finishes the ECCW school on May 29."),
            dict(year="2007", title="Canadian junior champion",
                 desc="Three NWA Canadian Junior Heavyweight title reigns and the ECCW Pacific Cup."),
            dict(year="2010", title="ROH contract",
                 desc="Signs with ROH in September after debuting in 2009."),
            dict(year="2012", title="reDRagon",
                 desc="Team Ambition with Davey Richards in January; reDRagon with Bobby Fish debuts "
                      "November 3."),
            dict(year="2013", title="First tag title and BOLA",
                 desc="ROH tag titles from the Briscoes on March 2; wins the Battle of Los Angeles "
                      "on August 31."),
            dict(year="2014", title="Gold everywhere",
                 desc="PWG World title from Cole; third ROH tag reign; Super Jr. Tag Tournament; "
                      "IWGP Junior tag titles; Tag Wars."),
            dict(year="2015", title="Juniors",
                 desc="Best of the Super Juniors final on June 7; second IWGP Junior tag reign "
                      "August 16."),
            dict(year="2016", title="ROH World Champion",
                 desc="Beats Adam Cole at Final Battle on December 2."),
            dict(year="2017", title="The Undisputed Era",
                 desc="Loses the ROH title at Wrestle Kingdom 11; NXT debut; the group forms August "
                      "19; WarGames; first NXT tag reign."),
            dict(year="2018", title="Dusty Classic",
                 desc="Wins it with Cole on April 7; loses and regains the tag titles in June."),
            dict(year="2019", title="Third NXT tag reign",
                 desc="Loses the titles at TakeOver: Phoenix; wins them back from The Street "
                      "Profits; PWI Tag Team of the Year."),
            dict(year="2020", title="TakeOver 31",
                 desc="Loses to Finn Balor for the NXT title on October 4 in NXT's Match of the Year."),
            dict(year="2021", title="Cole",
                 desc="Undisputed Era ends; unsanctioned win April 8; TakeOver 36 win August 22; "
                      "leaves WWE December 10; AEW debut December 22."),
            dict(year="2022", title="Neck surgery",
                 desc="Casino Battle Royale win June 8, then a neck injury against Moxley and "
                      "fusion surgery."),
            dict(year="2024", title="Return",
                 desc="Back at Revolution on March 3; The Conglomeration forms in June."),
            dict(year="2025", title="Blood and Guts",
                 desc="The Paragon with Cole and Strong; rejoins The Conglomeration; beats Moxley "
                      "at Blood and Guts and Full Gear."),
            dict(year="2026", title="Trios champion",
                 desc="Trios titles at Dynasty April 12; Continental title match May 24; Cup "
                      "semifinal August 26; active as of November 16."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The partners who became opponents, and the teams that kept taking his belts.",
        cards=[
            dict(name="Adam Cole",
                 desc="Partner in Future Shock, The Undisputed Era and The Paragon. O'Reilly took "
                      "his PWG title in 2014 and his ROH World title in 2016. In 2021 he won the "
                      "unsanctioned match and the TakeOver 36 two out of three falls finale."),
            dict(name="The Young Bucks",
                 desc="Traded the ROH tag titles in 2014 and the IWGP Junior tag titles in 2015 and "
                      "2016, ending with a four-way at Wrestle Kingdom 10."),
            dict(name="Jon Moxley",
                 desc="The June 2022 match that led to neck surgery. O'Reilly made him submit at "
                      "Blood and Guts and Full Gear in 2025, then lost to him for the Continental "
                      "title at Double or Nothing 2026."),
            dict(name="Finn Balor",
                 desc="Beat him for the NXT Championship at TakeOver 31 and again at New Year's Evil."),
            dict(name="Roderick Strong",
                 desc="Took his PWG title in 2014. Later his partner in NXT and AEW, and his first "
                      "Cup opponent in 2026."),
            dict(name="Nigel McGuinness",
                 desc="Made him tap to the London Dungeon in the 2026 Cup semifinal in Glasgow."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Awards &amp; Recognition",
        lead="Most of the honors were shared with a partner.",
        rows=[
            dict(when="2016", title="PWI 500, No. 32", kind="Ranking",
                 desc="His ROH World title year."),
            dict(when="2018", title="NXT Tag Team of the Year", kind="Award",
                 desc="The first of three straight for The Undisputed Era."),
            dict(when="2019", title="PWI Tag Team of the Year", kind="Award",
                 desc="With Bobby Fish."),
            dict(when="2020", title="NXT Match of the Year", kind="Award",
                 desc="For the TakeOver 31 title match with Finn Balor."),
            dict(when="2021", title="Bumpy Award, Rivalry of the Half-Year", kind="Award",
                 desc="For the Adam Cole feud."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("8", "Tag reigns, ROH NJPW NXT"),
            ("3", "NXT Tag Team of the Year"),
            ("4", "Promotions with tag gold"),
        ],
        rows=[
            dict(name="Tag champion in ROH, New Japan, NXT and AEW",
                 sub="Three ROH, two IWGP Junior, three NXT tag reigns and one AEW Trios reign."),
            dict(name="Won the first WarGames in over 17 years",
                 sub="The Undisputed Era, TakeOver: WarGames, November 18, 2017."),
            dict(name="Ended Adam Cole's PWG reign",
                 sub="May 23, 2014."),
            dict(name="Back from neck fusion surgery",
                 sub="Out from June 2022 to March 3, 2024, then an AEW title in 2026."),
            dict(name="Super Jr. Tag Tournament and Tag Wars in one month",
                 sub="November 3 and November 23, 2014, both with Fish."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Kyle O'Reilly", href="https://en.wikipedia.org/wiki/Kyle_O%27Reilly"),
        dict(k="Wikipedia", v="reDRagon", href="https://en.wikipedia.org/wiki/ReDRagon"),
        dict(k="Wikipedia", v="List of NXT Tag Team Champions",
             href="https://en.wikipedia.org/wiki/List_of_NXT_Tag_Team_Champions"),
        dict(k="WWE.com", v="The Undisputed Finale, TakeOver 36",
             href="https://www.wwe.com/shows/nxttakeover/08-22-2021/article/kyle-oreilly-vs-adam-cole-results"),
        dict(k="Fightful", v="Returns at Dynasty, wins Trios titles", href="https://www.fightful.com/?p=299054"),
        dict(k="Wrestling Inc.", v="Cup quarterfinal over Orange Cassidy",
             href="https://www.wrestlinginc.com/2242208/aew-collision-august-22-2026-results/"),
        dict(k="Wrestling Inc.", v="Cleared after orbital scare",
             href="https://www.wrestlinginc.com/2245663/aew-all-in-london-2026-kyle-oreilly-injury-update-cleared-orbital-bone/"),
        dict(k="Wrestling Inc.", v="Collision, October 31, 2026",
             href="https://www.wrestlinginc.com/2303207/aew-collision-october-31-2026-results/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/kyle-o-reilly.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times did reDRagon win the ROH World Tag Team Championship?",
            a="Three. Kyle O'Reilly and Bobby Fish beat the Briscoes on March 2, 2013, the American "
              "Wolves on August 17, 2013, and The Young Bucks on May 17, 2014.",
            q_ld="How many times did reDRagon hold the ROH World Tag Team Championship?",
            a_ld="reDRagon, Kyle O'Reilly and Bobby Fish, held the ROH World Tag Team Championship "
                 "three times between March 2, 2013 and April 4, 2015."),
        dict(
            q="Did reDRagon win tag titles in New Japan?",
            a="Yes. They held the IWGP Junior Heavyweight Tag Team Championship twice, from November "
              "8, 2014 and from August 16, 2015, and won the 2014 Super Jr. Tag Tournament.",
            q_ld="Did Kyle O'Reilly and Bobby Fish win the IWGP Junior Heavyweight Tag Team Championship?",
            a_ld="Yes. reDRagon won the IWGP Junior Heavyweight Tag Team Championship twice, beating "
                 "the Time Splitters at Power Struggle on November 8, 2014 and The Young Bucks on "
                 "August 16, 2015."),
        dict(
            q="Was Kyle O'Reilly ROH World Champion?",
            a="Yes, once. He beat Adam Cole at Final Battle on December 2, 2016, and Cole won it back "
              "at Wrestle Kingdom 11 on January 4, 2017.",
            q_ld="Did Kyle O'Reilly win the ROH World Championship?",
            a_ld="Yes. Kyle O'Reilly won the ROH World Championship from Adam Cole at Final Battle on "
                 "December 2, 2016 and lost it back to Cole at NJPW Wrestle Kingdom 11 on January 4, 2017."),
        dict(
            q="How many NXT Tag Team titles did Kyle O'Reilly win?",
            a="Three, all with The Undisputed Era: with Bobby Fish in 2017, with Roderick Strong in "
              "2018, and with Fish again in 2019.",
            q_ld="How many times was Kyle O'Reilly NXT Tag Team Champion?",
            a_ld="Kyle O'Reilly was NXT Tag Team Champion three times as part of The Undisputed Era, "
                 "with Bobby Fish (2017), Roderick Strong (2018) and Fish (2019)."),
        dict(
            q="Did Kyle O'Reilly ever win the NXT Championship?",
            a="No. He lost to Finn Balor at TakeOver 31 on October 4, 2020 and at New Year's Evil on "
              "January 6, 2021, and lost a five-way won by Karrion Kross in 2021.",
            q_ld="Was Kyle O'Reilly ever NXT Champion?",
            a_ld="No. Kyle O'Reilly challenged for the NXT Championship several times, including a "
                 "loss to Finn Balor at NXT TakeOver 31 on October 4, 2020, but never won it."),
        dict(
            q="Who won the unsanctioned match between Kyle O'Reilly and Adam Cole?",
            a="O'Reilly, at TakeOver: Stand &amp; Deliver on April 8, 2021. Cole won their rematch "
              "at The Great American Bash on July 6, and O'Reilly won the two out of three falls "
              "finale at TakeOver 36 on August 22.",
            q_ld="Who won Kyle O'Reilly vs Adam Cole at NXT TakeOver: Stand & Deliver?",
            a_ld="Kyle O'Reilly beat Adam Cole in an unsanctioned match at NXT TakeOver: Stand & "
                 "Deliver on April 8, 2021, and beat him again two falls to one at TakeOver 36 on "
                 "August 22, 2021."),
        dict(
            q="Why was Kyle O'Reilly out of AEW for so long?",
            a="He hurt his neck in a June 2022 match with Jon Moxley and had neck fusion surgery. "
              "Complications after the surgery kept him out until Revolution on March 3, 2024.",
            q_ld="What injury kept Kyle O'Reilly out of AEW?",
            a_ld="Kyle O'Reilly suffered a neck injury in June 2022 and had neck fusion surgery. "
                 "Post-surgical complications delayed his AEW return until March 3, 2024."),
        dict(
            q="Did Kyle O'Reilly beat Orange Cassidy in the Continental Challenge Cup?",
            a="Yes. He made Cassidy, his Conglomeration partner, tap to an ankle lock in the "
              "quarterfinal on Collision on August 22, 2026. Nigel McGuinness beat him in the "
              "semifinal on August 26.",
            q_ld="How far did Kyle O'Reilly go in the 2026 AEW Continental Challenge Cup?",
            a_ld="Kyle O'Reilly beat Roderick Strong and Orange Cassidy, then lost to Nigel "
                 "McGuinness in the semifinal on AEW Dynamite in Glasgow on August 26, 2026."),
        dict(
            q="Has Kyle O'Reilly won a title in AEW?",
            a="Yes. He, Orange Cassidy and Roderick Strong won the AEW World Trios Championship at "
              "Dynasty on April 12, 2026 and held it 108 days.",
            q_ld="Has Kyle O'Reilly held an AEW championship?",
            a_ld="Yes. Kyle O'Reilly won the AEW World Trios Championship with Orange Cassidy and "
                 "Roderick Strong at AEW Dynasty on April 12, 2026, his first AEW title."),
        dict(
            q="What is Kyle O'Reilly's status in November 2026?",
            a="Active in AEW with The Conglomeration. He was cleared after an eye injury scare in "
              "August, lost to Jay White on October 24, and wrestled on Collision on October 31.",
            q_ld="Is Kyle O'Reilly still wrestling in 2026?",
            a_ld="Yes. As of November 16, 2026, Kyle O'Reilly was an active AEW wrestler with The "
                 "Conglomeration, last documented in a match on AEW Collision on October 31, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Kyle Greenwood"),
        dict(label="Born", value="March 1, 1987", sub="Delta, British Columbia &middot; age 39"),
        dict(label="Billed from", value="Vancouver, British Columbia"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm, as billed, disputed"),
        dict(label="Weight", value="206 lb", sub="93 kg &middot; as billed"),
        dict(label="Trained by", value="Aaron Idol &middot; Scotty Mac &middot; Davey Richards &middot; Tony Kozina"),
        dict(label="Debut", value="2005", sub="first ECCW TV December 23, 2005"),
        dict(label="AEW debut", value="December 22, 2021", sub="Holiday Bash, Dynamite"),
        dict(label="Tag partner", value="Bobby Fish", sub="reDRagon, from 2012"),
        dict(label="Last match", value="October 31, 2026", sub="trios, AEW Collision"),
        dict(label="Grappling", value="Purple belt, Brazilian jiu-jitsu"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1987-03-01",
    bornplace="Delta, British Columbia, Canada",
    nationality="Canada",
    height_cm=183,
    weight_kg=93,
    ld=dict(
        alternateName=["Kyle Greenwood", "reDRagon", "The Undisputed Era"],
        award=["ROH World Championship (1 reign, 2016-2017)",
               "ROH World Tag Team Championship (3 reigns, with Bobby Fish)",
               "IWGP Junior Heavyweight Tag Team Championship (2 reigns, with Bobby Fish)",
               "NXT Tag Team Championship (3 reigns)",
               "AEW World Trios Championship (1 reign, 2026)",
               "PWG World Championship (1 reign, 2014)",
               "PWG Battle of Los Angeles (2013)",
               "Dusty Rhodes Tag Team Classic (2018, with Adam Cole)",
               "PWI Tag Team of the Year (2019, with Bobby Fish)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "Brazilian jiu-jitsu",
                    "Ring of Honor", "All Elite Wrestling", "New Japan Pro-Wrestling", "WWE NXT"],
        description="Kyle O'Reilly is a Canadian professional wrestler signed to All Elite "
                    "Wrestling. As reDRagon with Bobby Fish he held the ROH World Tag Team and IWGP "
                    "Junior Heavyweight Tag Team championships, and with The Undisputed Era he was a "
                    "three-time NXT Tag Team Champion. He was ROH World Champion in 2016 and AEW "
                    "World Trios Champion in 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Kyle_O%27Reilly"],
    ),
)
