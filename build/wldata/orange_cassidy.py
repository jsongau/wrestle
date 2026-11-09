# -*- coding: utf-8 -*-
"""Orange Cassidy - dossier data.

Compiled November 9, 2026, FROM data/orange-cassidy.md (every claim is sourced
there). New page, nothing to harvest. Status was searched, not recalled: as of
2026-11-09 he is an active AEW wrestler with The Conglomeration. His most
recent documented match is the October 3, 2026 Collision trios win (Fightful),
and on October 27, 2026 he said he wanted a spot in the 2026 Continental Classic.

Deliberate omissions:
  * No Signature section: no sourced star ratings were gathered for his matches.
  * No slot10: no feats/MMA-style table this subject can honestly fill beyond
    what the titles section already carries.
  * No world_titles: he has never held a world title. The identity bar skips it.
  * No x_url / ig_url: handles not verified this pass.
  * No finisher names. "Orange Punch" and "Beach Break" were not confirmed in an
    opened source, so the tape lists only the Slow Motion Kicks.
  * No "Jimmy Jacobs Jr." persona. The brief asked to verify it; no source ties
    Cipperly to that name. His CHIKARA names were JC Ryder, Fire Ant and Orange
    Cassidy. Flagged in the .md.
  * No row for the October 30, 2019 first AEW match: the source does not name
    the opponents. It is in the career timeline instead.
  * The walk-out band ships links only. No Spotify track id was verified, and
    his theme after 2024 is unconfirmed (flagged).
  * Continental Championship: never held. Covered in the FAQ, not the titles.
"""

ROWS = [
    # ---- Independents
    dict(result="W", date="2004-03-13", promo="IND", type="tag", landmark=True,
         event="Ground Breaking Wrestling, Hanover, PA", opponent="Debut tag match",
         stip="Debut as JC Ryder, teaming with Danny Rage as the New Jersey Independent All-Stars",
         title=""),
    dict(result="W", date="2009-05-24", promo="IND", type="tag",
         event="CHIKARA Aniversario Yang", opponent="Mask vs. mask opponents",
         stip="As Fire Ant, with Soldier Ant. Won the masks", title=""),
    # ---- AEW
    dict(result="L", date="2019-05-25", promo="AEW", type="tag", landmark=True,
         event="Double or Nothing", opponent="The Casino Battle Royale field",
         stip="AEW debut", title=""),
    dict(result="L", date="2020-02-29", promo="AEW",
         event="Revolution", opponent='<a class="opp-link" href="/wrestlers/pac/">PAC</a>', opponent_html=True,
         stip="Singles. First pay-per-view singles match of the feud", title=""),
    dict(result="L", date="2020-05-23", promo="AEW", type="tag",
         event="Double or Nothing", opponent="The Casino Ladder Match field",
         stip="Casino Ladder Match; Brian Cage won", title=""),
    dict(result="L", date="2020-07-08", promo="AEW",
         event="Fyter Fest, Night 2", opponent="Chris Jericho",
         stip="Singles", title=""),
    dict(result="W", date="2020-08-12", promo="AEW", landmark=True,
         event="Dynamite", opponent="Chris Jericho",
         stip="Singles rematch", title=""),
    dict(result="W", date="2020-09-05", promo="AEW", landmark=True,
         event="All Out", opponent="Chris Jericho",
         stip="Mimosa Mayhem, the first ever", title=""),
    dict(result="W", date="2020-11-07", promo="AEW",
         event="Full Gear", opponent="John Silver",
         stip="Singles", title=""),
    dict(result="W", date="2021-03-31", promo="AEW", type="tag",
         event="Dynamite", opponent="Kip Sabian & Miro",
         stip="Arcade Anarchy, with Chuck Taylor", title=""),
    dict(result="L", date="2021-05-30", promo="AEW", type="tag", landmark=True,
         event="Double or Nothing", opponent='<a class="opp-link" href="/wrestlers/kenny-omega/">Kenny Omega</a> &amp; <a class="opp-link" href="/wrestlers/pac/">PAC</a>', opponent_html=True,
         stip="Three-way. First AEW World title match; Omega retained",
         title="AEW World Championship"),
    dict(result="L", date="2021-10-06", promo="AEW", type="tag",
         event="Dynamite", opponent="The Casino Ladder Match field",
         stip="Casino Ladder Match; Adam Page won", title=""),
    dict(result="W", date="2022-01-26", promo="AEW", landmark=True,
         event="Dynamite", opponent="Adam Cole",
         stip="Unsanctioned Lights Out. First win after three losses in the feud", title=""),
    dict(result="L", date="2022-03-06", promo="AEW", type="tag",
         event="Revolution", opponent="The Face of the Revolution ladder field",
         stip="Ladder match. Shoulder injury kept him out until June 15", title=""),
    dict(result="L", date="2022-06-26", promo="AEW", landmark=True,
         event="Forbidden Door", opponent="Will Ospreay",
         stip="Singles", title="IWGP United States Heavyweight Championship"),
    dict(result="L", date="2022-09-07", promo="AEW", type="tag",
         event="Dynamite", opponent="Death Triangle",
         stip="Trios, with Best Friends, for the vacant title", title="AEW World Trios Championship"),
    dict(result="L", date="2022-09-21", promo="AEW",
         event="Dynamite: Grand Slam", opponent='<a class="opp-link" href="/wrestlers/pac/">PAC</a>', opponent_html=True,
         stip="Singles. PAC used a hammer", title="AEW All-Atlantic Championship"),
    dict(result="W", date="2022-10-12", promo="AEW", landmark=True,
         event="Dynamite", opponent='<a class="opp-link" href="/wrestlers/pac/">PAC</a>', opponent_html=True,
         stip="Singles. First AEW title, in his ninth AEW title match. The reign ran 326 days",
         title="AEW All-Atlantic Championship"),
    dict(result="W", date="2023-06-25", promo="AEW", type="tag",
         event="Forbidden Door", opponent="Zack Sabre Jr., Katsuyori Shibata & Daniel Garcia",
         stip="Four-way title defense", title="AEW International Championship"),
    dict(result="W", date="2023-08-27", promo="AEW", type="tag", landmark=True,
         event="All In, Wembley Stadium", opponent="Blackpool Combat Club & Santana & Ortiz",
         stip="Stadium Stampede, with Best Friends, Eddie Kingston and Penta. Cassidy scored the pin",
         title=""),
    dict(result="L", date="2023-09-03", promo="AEW", landmark=True,
         event="All Out", opponent="Jon Moxley",
         stip="Singles. Ended the record first reign after 32 successful defenses",
         title="AEW International Championship"),
    dict(result="W", date="2023-10-10", promo="AEW", landmark=True,
         event="Dynamite: Title Tuesday", opponent="Rey Fenix",
         stip="Singles. First two-time champion", title="AEW International Championship"),
    dict(result="W", date="2023-11-18", promo="AEW",
         event="Full Gear", opponent="Jon Moxley",
         stip="Singles. Retained", title="AEW International Championship"),
    dict(result="L", date="2024-03-03", promo="AEW", landmark=True,
         event="Revolution", opponent="Roderick Strong",
         stip="Singles. Ended a 145-day second reign", title="AEW International Championship"),
    dict(result="L", date="2024-04-03", promo="AEW", type="tag",
         event="Dynamite", opponent="The Young Bucks",
         stip="Tag tournament, with Trent Beretta, who kneed him afterward", title=""),
    dict(result="W", date="2024-05-08", promo="AEW",
         event="Dynamite", opponent="Trent Beretta",
         stip="Singles", title=""),
    dict(result="W", date="2024-05-26", promo="AEW",
         event="Double or Nothing", opponent="Trent Beretta",
         stip="Singles rematch", title=""),
    dict(result="L", date="2024-09-07", promo="AEW", type="tag",
         event="All Out", opponent="Kazuchika Okada and two others",
         stip="Four-way; Okada retained", title="AEW Continental Championship"),
    dict(result="L", date="2024-11-23", promo="AEW", landmark=True,
         event="Full Gear", opponent="Jon Moxley",
         stip="Singles", title="AEW World Championship"),
    dict(result="L", date="2024-12-28", promo="AEW", type="tag",
         event="Worlds End", opponent="Jon Moxley, Adam Page & Jay White",
         stip="Four-way", title="AEW World Championship"),
    dict(result="W", date="2025-02-19", promo="AEW",
         event="Dynamite", opponent="Roderick Strong",
         stip="Singles. Earned a title shot at Konosuke Takeshita", title=""),
    dict(result="W", date="2025-09-24", promo="AEW", type="tag",
         event="Dynamite", opponent="The Don Callis Family",
         stip="With Mark Briscoe and Hologram. Return from a pectoral injury", title=""),
    dict(result="W", date="2025-11-12", promo="AEW", type="tag",
         event="Blood & Guts", opponent="The Death Riders",
         stip="With Darby Allin, Mark Briscoe, Kyle O'Reilly and Roderick Strong", title=""),
    dict(result="W", date="2026-02-14", promo="AEW", type="tag",
         event="Grand Slam Australia, Sydney", opponent="Wheeler Yuta & Marina Shafir",
         stip="Hair vs. hair, with Toni Storm", title=""),
    dict(result="W", date="2026-03-15", promo="AEW", type="tag",
         event="Revolution", opponent="The Dogs",
         stip="Tornado trios, with Darby Allin and Roderick Strong", title=""),
    dict(result="W", date="2026-04-12", promo="AEW", type="tag", landmark=True,
         event="Dynasty, Vancouver", opponent="The Dogs",
         stip="Trios, with Roderick Strong and the returning Kyle O'Reilly. Won by submission",
         title="AEW World Trios Championship"),
    dict(result="L", date="2026-07-29", promo="AEW", type="tag",
         event="Dynamite", opponent="The Demand",
         stip="Trios. Ended a 108-day reign", title="AEW World Trios Championship"),
    dict(result="W", date="2026-08-08", promo="AEW",
         event="Collision", opponent="Matt Sydal",
         stip="Continental Challenge Cup, first round", title=""),
    dict(result="L", date="2026-08-22", promo="AEW",
         event="Collision", opponent="Kyle O'Reilly",
         stip="Continental Challenge Cup quarterfinal, against his own partner", title=""),
    dict(result="L", date="2026-08-30", promo="AEW", type="tag",
         event="All In, Wembley Stadium", opponent="Swerve Strickland & New Level",
         stip="Trios Royale Roulette, as The Conglomeration", title="AEW World Trios Championship"),
    dict(result="W", date="2026-10-03", promo="AEW", type="tag",
         event="Collision", opponent="Aaron Solo, Griff Garrison & Nick Comoroto",
         stip="Trios, as The Conglomeration. Most recent documented match", title=""),
]

DATA = dict(
    slug="orange-cassidy",
    name="Orange Cassidy",
    realname="James Cipperly",
    epithet="Freshly Squeezed",
    hook="Record, Titles & Sloth Style",
    art="orange-cassidy",

    meta_desc=("Orange Cassidy: CHIKARA's JC Ryder and Fire Ant, Best Friends, the 2020 Chris "
               "Jericho feud, and the record 326-day AEW International title reign. Full "
               "sourced record and his 2026 status."),
    og_desc=("Freshly Squeezed: the hands-in-pockets AEW original who held the International "
             "title for 326 days and won the World Trios title in 2026."),
    tw_desc="Orange Cassidy: 2 International title reigns, a 326-day record, 2026 Trios gold. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2004",
    height_imp="5&#8242;10&#8243;",
    weight_lb="161",
    vitals_tagline="Freshly Squeezed",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Orange_Cassidy"),
        dict(ic="FF", title="AEW Fight Forever", sub="Playable, 2023", tag="Play",
             href="https://en.wikipedia.org/wiki/AEW_Fight_Forever"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="CHIKARA original &middot; Best Friends &middot; two-time International Champion &middot; 2026 Trios Champion",
    hero_tag="Stewartsville, New Jersey &middot; <em>billed from Wherever &middot; independents "
             "2004&ndash;2019, AEW 2019&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, The Conglomeration",
    now_tail=(" &middot; with Kyle O'Reilly and Roderick Strong; most recently a trios win on "
              "the October 3, 2026 Collision"),
    hstats=[
        dict(value="326", x=False, label="Day International Reign"),
        dict(value="32",  x=False, label="Defenses in Reign One"),
        dict(value="2",   x=True,  label="International Titles"),
        dict(value="108", x=False, label="Day Trios Reign"),
    ],
    ghost_link="From a CHIKARA ant costume to AEW's longest International reign",
    vlabel="Est. 2004 &middot; Stewartsville, New Jersey",
    mono="OC",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Orange Cassidy</b> is the wrestler who made doing as little as possible into a "
        "championship style. James Cipperly debuted on March 13, 2004 for Ground Breaking "
        "Wrestling in Hanover, Pennsylvania, as JC Ryder, and reached CHIKARA in February 2005. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2004</span>'
        '<span class="pull-cap">debut as JC Ryder, Ground Breaking Wrestling, Hanover, Pennsylvania</span></span>'
        "From 2006 he wrestled there masked as Fire Ant, leader of The Colony, and he is the "
        "only wrestler on both Colony teams that won King of Trios. He holds an architecture "
        "degree from the New Jersey Institute of Technology.",

        "Unmasked, he became Orange Cassidy, a slacker in sunglasses and a denim jacket who "
        "rarely takes his hands out of his pockets. The look reportedly comes from Paul Rudd's "
        "character in Wet Hot American Summer. Chuck Taylor brought him into the Gentlemen's "
        "Club in 2012, and Taylor and Trent Beretta became Best Friends in AEW. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Sloth Style</span>'
        '<span class="pull-cap">his own label for the slow-motion kicks and the shrug</span></span>'
        "His signature offense is a set of slow-motion taps to the shins.",

        "One point needs care. Some fan lists tie him to a CHIKARA-era name like Jimmy Jacobs "
        "Jr. No source checked for this page supports that. His documented names are JC Ryder, "
        "Fire Ant and Orange Cassidy. The start dates also conflict. Wikipedia says he used the "
        "Cassidy name from about 2007, ESPN dated the gimmick to 2010, and he worked unmasked "
        "as Cassidy from 2012. Fire Ant is never confirmed on air, and he rarely discusses it.",

        "AEW put him in the Casino Battle Royale at the first Double or Nothing on May 25, 2019. "
        "At All Out that August he saved Best Friends from The Dark Order, and he wrestled his "
        "first AEW match with them on October 30. In 2020 he lost to <a href='/wrestlers/pac/'>PAC</a> at Revolution, then ran "
        "a three-match series with Chris Jericho that he finished by winning the first Mimosa "
        "Mayhem at All Out. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2020</span>'
        '<span class="pull-cap">PWI Most Popular Wrestler and Observer Best Gimmick</span></span>'
        "That year PWI named him Most Popular Wrestler and the Wrestling Observer gave him Best "
        "Gimmick.",

        "The title run came in October 2022. He beat PAC for the All-Atlantic Championship on "
        "October 12, three weeks after PAC beat him with a hammer at Grand Slam. AEW renamed it "
        "the International Championship in March 2023. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">326</span>'
        '<span class="pull-cap">days as champion, October 12, 2022 to September 3, 2023, the longest reign in the title&rsquo;s history</span></span>'
        "He defended it against wrestlers from AEW, NJPW and the independents, 32 times by "
        "Wrestling Inc's count, before Jon Moxley beat him at All Out on September 3, 2023. He "
        "won it back from Rey Fenix on October 10, beat Moxley at Full Gear, and lost it to "
        "Roderick Strong at Revolution 2024.",

        "Trent Beretta turned on him in April 2024, and Cassidy beat him twice, the second time "
        "at Double or Nothing. He formed The Conglomeration that June and challenged Moxley for "
        "the AEW World Championship at Full Gear 2024. A pectoral injury in April 2025 kept him "
        "out until that September. On April 12, 2026 he, Strong and a returning Kyle O'Reilly "
        "beat The Dogs for the AEW World Trios Championship, which they held 108 days. As of "
        "November 9, 2026 he is active in AEW, most recently winning a trios match on the "
        "October 3 Collision.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["AEW", "IND"],
        promo_labels={"AEW": "AEW", "IND": "Independents"},
        stats=[
            ("2&times;", "International titles"),
            ("326",      "Day first reign"),
            ("32",       "Defenses, reign one"),
            ("1&times;", "Trios title"),
            ("0",        "Continental titles"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row is sourced in the research file, from the 2004 debut as JC Ryder to a "
              "Collision trios win on October 3, 2026. It is a documented subset, not a career "
              "count. No career win&ndash;loss total is printed because none was verified. "
              "Most of his International title defenses are not listed one by one; the 32 "
              "figure is Wrestling Inc's total. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("326", "Longest International reign (days)"),
            ("32",  "Defenses in that reign"),
            ("108", "Trios reign (days)"),
            ("2",   "King of Trios wins"),
        ],
        lead=("AEW singles and trios gold, plus a long CHIKARA list. He has never held a world "
              "title or the AEW Continental Championship."),
        rows=[
            dict(ic="I", name="AEW All-Atlantic / International Championship", count="2",
                 sub="October 12, 2022, beat PAC on Dynamite &middot; renamed International in "
                     "March 2023 &middot; <b>326 days</b> and 32 successful defenses, lost to Jon "
                     "Moxley at All Out on September 3, 2023 &middot; October 10, 2023, beat Rey "
                     "Fenix at Title Tuesday, the first two-time champion &middot; lost to Roderick "
                     "Strong at Revolution on March 3, 2024, after 145 days. Wrestling Inc counts "
                     "the first reign as 327 days"),
            dict(ic="T3", name="AEW World Trios Championship", count="1",
                 sub="With Roderick Strong and Kyle O'Reilly as The Conglomeration &middot; April "
                     "12, 2026, beat The Dogs at Dynasty in Vancouver &middot; <b>108 days</b>, "
                     "lost to The Demand on Dynamite on July 29, 2026"),
            dict(ic="C", name="AEW Casino Tag Team Royale", count="1",
                 sub="2023, with Danhausen"),
            dict(ic="K", name="CHIKARA King of Trios", count="2",
                 sub="2011 and 2018 with The Colony. Fire Ant is the only wrestler on both winning teams"),
            dict(ic="CP", name="CHIKARA Campeonatos de Parejas", count="1",
                 sub="With Soldier Ant. Also the 2008 Tag World Grand Prix with Soldier Ant"),
            dict(ic="YL", name="CHIKARA Young Lions Cup", count="1",
                 sub="Young Lions Cup VI"),
            dict(ic="G", name="GBW Tag Team Championship", count="2",
                 sub="With Danny Rage &middot; January to May 2005 and April to December 2006"),
            dict(ic="&#9733;", name="Awards", count="4",
                 sub="PWI Most Popular Wrestler 2020 &middot; Wrestling Observer Best Gimmick "
                     "2020 &middot; ESPN male breakout star of 2020 &middot; No. 8 in the 2023 PWI 500"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Four groups across two decades. Chuck Taylor is in two of them.",
        cards=[
            dict(era="CHIKARA &middot; 2006&ndash;",
                 name="The Colony",
                 members="Fire Ant, Soldier Ant (Drew Gulak) and others",
                 desc="The insect trios team. Fire Ant led it and won King of Trios in 2011 and "
                      "2018, plus the Campeonatos de Parejas with Soldier Ant."),
            dict(era="CHIKARA &middot; 2012&ndash;",
                 name="The Gentlemen's Club",
                 members="Chuck Taylor, Orange Cassidy, Drew Gulak, The Swamp Monster",
                 desc="Chuck Taylor's group, and the first home of the unmasked Orange Cassidy."),
            dict(era="AEW &middot; 2019&ndash;2024",
                 name="Best Friends",
                 members="Chuck Taylor, Trent Beretta, Orange Cassidy",
                 desc="Cassidy joined after saving them from The Dark Order at All Out 2019. They "
                      "won the All In 2023 Stadium Stampede, with Cassidy scoring the pin. Beretta "
                      "turned on him on April 3, 2024."),
            dict(era="AEW &middot; 2024&ndash;present",
                 name="The Conglomeration",
                 members="Orange Cassidy, Kyle O'Reilly, Roderick Strong; Mark Briscoe earlier",
                 desc="Formed in June 2024 with Mark Briscoe and Kyle O'Reilly. Cassidy, Strong and "
                      "O'Reilly won the AEW World Trios Championship at Dynasty 2026 and held it "
                      "108 days."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three documented names. A fourth often repeated online is not supported.",
        cards=[
            dict(mono="JR", era="2004&ndash;2005", name="JC Ryder",
                 desc="The debut name, in Ground Breaking Wrestling with Danny Rage and in his "
                      "first CHIKARA matches in 2005."),
            dict(mono="FA", era="CHIKARA &middot; 2006&ndash;about 2019", name="Fire Ant",
                 desc="The masked leader of The Colony for about thirteen years. Never confirmed on "
                      "air, and he rarely discusses it, citing kayfabe."),
            dict(mono="OC", era="Independents &middot; about 2007&ndash;2019", name="Orange Cassidy",
                 desc="Unmasked from 2012 in the Gentlemen's Club. Sources date the name from "
                      "2007, 2010 or 2012."),
            dict(mono="FS", era="AEW &middot; 2019&ndash;present", name="Freshly Squeezed",
                 desc="The King of Sloth Style. Hands in pockets, slow-motion kicks, and then a "
                      "sudden burst of real offense."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Hanover, CHIKARA, the independents, and AEW from its first show.",
        rows=[
            dict(year="2004", title="Debut as JC Ryder",
                 desc="Wrestles his first match on March 13 for Ground Breaking Wrestling with Danny "
                      "Rage. They win the GBW tag titles in 2005 and 2006."),
            dict(year="2005&ndash;06", title="CHIKARA and Fire Ant",
                 desc="Debuts in CHIKARA at Tag World Grand Prix in February 2005 and becomes the "
                      "masked Fire Ant of The Colony in 2006."),
            dict(year="2007", title="Architecture degree",
                 desc="Graduates from the New Jersey Institute of Technology with a B.S. in "
                      "Architecture."),
            dict(year="2011", title="King of Trios",
                 desc="Wins CHIKARA's King of Trios with The Colony. He wins it again in 2018."),
            dict(year="2012", title="Orange Cassidy, unmasked",
                 desc="Joins Chuck Taylor's Gentlemen's Club as Orange Cassidy."),
            dict(year="2019", title="AEW",
                 desc="Debuts in the Casino Battle Royale on May 25, signs in August, joins Best "
                      "Friends at All Out, and wrestles his first AEW match on October 30."),
            dict(year="2020", title="PAC and Jericho",
                 desc="Loses to PAC at Revolution, then beats Chris Jericho twice, the second time "
                      "in the first Mimosa Mayhem. PWI names him Most Popular Wrestler."),
            dict(year="2021", title="First world title match",
                 desc="Loses a three-way to Kenny Omega, with PAC, at Double or Nothing on May 30."),
            dict(year="2022", title="All-Atlantic Champion",
                 desc="Beats Adam Cole in January, loses to Will Ospreay at Forbidden Door, and "
                      "takes the All-Atlantic title from PAC on October 12."),
            dict(year="2023", title="The record reign",
                 desc="The belt becomes the International title in March. Moxley ends the 326-day "
                      "reign on September 3, and Cassidy wins it back on October 10."),
            dict(year="2024", title="Best Friends end",
                 desc="Loses the title to Roderick Strong in March, beats Trent Beretta twice after "
                      "Beretta's betrayal, forms The Conglomeration, and challenges Moxley for the "
                      "world title at Full Gear."),
            dict(year="2025", title="Injury and return",
                 desc="A pectoral injury in April keeps him out until September 24. He wins at "
                      "Blood &amp; Guts in November."),
            dict(year="2026", title="Trios Champion",
                 desc="Wins the AEW World Trios Championship at Dynasty on April 12, loses it July "
                      "29, reaches the Continental Challenge Cup quarterfinal, and is active on "
                      "AEW TV as of November."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents his record keeps returning to.",
        cards=[
            dict(name="PAC", slug="pac",
                 desc="His first AEW feud. PAC beat him at Revolution 2020 and at Grand Slam 2022 "
                      "with a hammer. Cassidy took the All-Atlantic title from him on October 12, "
                      "2022, the start of the record reign."),
            dict(name="Chris Jericho",
                 desc="The 2020 series that made him. Jericho won at Fyter Fest, Cassidy won the "
                      "Dynamite rematch on August 12, and he won the first Mimosa Mayhem at All Out. "
                      "They also staged a mock presidential debate on Dynamite."),
            dict(name="Jon Moxley",
                 desc="Moxley ended the first International reign at All Out 2023. Cassidy beat him "
                      "at Full Gear 2023, and Moxley beat him for the AEW World title at Full Gear "
                      "2024. Cassidy has said wrestling Moxley hurts every time."),
            dict(name="Trent Beretta",
                 desc="His Best Friends partner turned on him in April 2024. Cassidy won on Dynamite "
                      "on May 8 and again at Double or Nothing."),
            dict(name="Adam Cole",
                 desc="Three losses in a row, then the Unsanctioned Lights Out win on January 26, 2022."),
            dict(name="Kenny Omega",
                 desc="Omega retained the AEW World title over Cassidy and PAC at Double or Nothing "
                      "2021, Cassidy's first world title match."),
            dict(name="Roderick Strong",
                 desc="Strong ended the second International reign at Revolution 2024. Two years "
                      "later they were Trios Champions together."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Web series, a Netflix game show and one video game.",
        rows=[
            dict(when="2020&ndash;22", title="Being The Elite", kind="Web",
                 desc="Recurring appearances on the Elite's YouTube series."),
            dict(when="2022", title="Floor Is Lava", kind="TV",
                 desc="Season 3 on Netflix."),
            dict(when="2023", title="AEW Fight Forever", kind="Game",
                 desc="Playable in AEW's console game."),
            dict(when="2024", title="AEW x Adult Swim", kind="TV",
                 desc="Co-held the inaugural Booty Championship with Willow Nightingale on July 25."),
        ],
    ),

    # ---------------------------------------------------------------- walk-out
    theme=dict(
        kicker="Entrance theme",
        since="AEW &middot; from 2021",
        track="Where Is My Mind?",
        artist="Pixies",
        meta="Licensed by AEW &middot; first used in 2021",
        note=("<b>&ldquo;Where Is My Mind?&rdquo;</b> by the Pixies has played him out in AEW "
              "since 2021. On the independents he used &ldquo;Jane&rdquo; by Jefferson Starship, "
              "the song from the Wet Hot American Summer opening credits. AEW switched him to "
              "&ldquo;Jane&rdquo; in June 2022, and Fightful reported he went back to the Pixies "
              "at Double or Nothing 2024."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=Orange+Cassidy+Where+Is+My+Mind+Pixies"),
            dict(svc="Spotify", sub="Search the track",
                 href="https://open.spotify.com/search/Where%20Is%20My%20Mind%20Pixies"),
        ],
        lineage=[
            dict(date="Indies", title="Jane", who="Jefferson Starship &middot; independents", now=False),
            dict(date="2021", title="Where Is My Mind?", who="Pixies &middot; AEW", now=False),
            dict(date="2022", title="Jane", who="Jefferson Starship &middot; AEW", now=False),
            dict(date="2024", title="Where Is My Mind?", who="Pixies &middot; AEW", now=True),
        ],
        foot=("Sources: Wikipedia, Wrestling Inc and a Fightful headline for the 2024 switch. An "
              "October 2026 interview mentioned his theme situation without detail, so the "
              "current track is not confirmed past 2024."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Orange_Cassidy"),
        dict(k="Wikipedia", v="List of AEW International Champions",
             href="https://en.wikipedia.org/wiki/List_of_AEW_International_Champions"),
        dict(k="Wrestling Inc", v="Moxley ends the record reign, 32 defenses",
             href="https://www.wrestlinginc.com/1384534/jon-moxley-ends-orange-cassidy-historic-aew-international-title-run/"),
        dict(k="Wrestling Inc", v="Facts only hardcore fans know",
             href="https://www.wrestlinginc.com/1137465/orange-cassidy-facts-that-only-hardcore-fans-know/"),
        dict(k="Wikipedia", v="AEW Dynasty 2026: Trios title win",
             href="https://en.wikipedia.org/wiki/AEW_Dynasty_(2026)"),
        dict(k="Fightful", v="Collision results, October 3, 2026",
             href="https://www.fightful.com/?p=331901"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/orange-cassidy.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Orange Cassidy still in AEW in 2026?",
            a="Yes. As of November 9, 2026 he is an active AEW wrestler with The Conglomeration, "
              "alongside Kyle O'Reilly and Roderick Strong. His most recent documented match was a "
              "trios win over Aaron Solo, Griff Garrison and Nick Comoroto on Collision on "
              "<b>October 3, 2026</b>. On October 27 he said he would like a spot in the 2026 "
              "Continental Classic.",
            q_ld="Is Orange Cassidy still in AEW in 2026?",
            a_ld="Yes. As of November 9, 2026, Orange Cassidy is an active AEW wrestler in The "
                 "Conglomeration with Kyle O'Reilly and Roderick Strong. His most recent documented "
                 "match was a trios win on AEW Collision on October 3, 2026."),
        dict(
            q="How long was Orange Cassidy's International title reign?",
            a="His first reign ran from October 12, 2022 to September 3, 2023, which Wikipedia "
              "counts as <b>326 days</b> and Wrestling Inc as 327. It is the longest reign in the "
              "title's history. His second reign lasted 145 days.",
            q_ld="How long was Orange Cassidy's AEW International Championship reign?",
            a_ld="Orange Cassidy's first AEW All-Atlantic and International Championship reign ran "
                 "from October 12, 2022 to September 3, 2023, about 326 days, the longest in the "
                 "title's history. His second reign, from October 10, 2023 to March 3, 2024, lasted "
                 "145 days."),
        dict(
            q="How many times did Orange Cassidy defend the International title?",
            a="Wrestling Inc counts <b>32 successful defenses</b> in the first reign, against "
              "opponents including Lance Archer, Zack Sabre Jr., Buddy Matthews, Jeff Jarrett, Rey "
              "Fenix and Jay Lethal. Fightful reported at one point that he was averaging a defense "
              "every 11 days.",
            q_ld="How many times did Orange Cassidy defend the AEW International Championship?",
            a_ld="Orange Cassidy made 32 successful defenses of the AEW All-Atlantic and "
                 "International Championship in his first reign, according to Wrestling Inc, before "
                 "losing the title to Jon Moxley at All Out on September 3, 2023."),
        dict(
            q="Has Orange Cassidy held the AEW Continental Championship?",
            a="No. He lost a four-way for it at All Out on September 7, 2024, which Kazuchika Okada "
              "won. In 2026 he beat Matt Sydal in the Continental Challenge Cup and lost the "
              "quarterfinal to Kyle O'Reilly on August 22.",
            q_ld="Has Orange Cassidy held the AEW Continental Championship?",
            a_ld="No. Orange Cassidy has never held the AEW Continental Championship. He lost a "
                 "four-way title match won by Kazuchika Okada at All Out on September 7, 2024, and "
                 "lost to Kyle O'Reilly in the 2026 Continental Challenge Cup quarterfinal."),
        dict(
            q="What was Orange Cassidy's name in CHIKARA?",
            a="He started there as JC Ryder in 2005, wrestled masked as <b>Fire Ant</b> of The "
              "Colony from 2006, and worked unmasked as Orange Cassidy from 2012. No source checked "
              "for this page supports the claim that he wrestled as Jimmy Jacobs Jr.",
            q_ld="What was Orange Cassidy's name in CHIKARA?",
            a_ld="In CHIKARA, James Cipperly wrestled as JC Ryder from 2005, as the masked Fire Ant "
                 "of The Colony from 2006, and unmasked as Orange Cassidy from 2012."),
        dict(
            q="Who are Best Friends?",
            a="Chuck Taylor and Trent Beretta. Cassidy joined them after saving them from The Dark "
              "Order at All Out on August 31, 2019. Taylor had already brought him into CHIKARA's "
              "Gentlemen's Club in 2012. Beretta turned on Cassidy on April 3, 2024.",
            q_ld="Who are Best Friends in AEW?",
            a_ld="Best Friends are Chuck Taylor and Trent Beretta. Orange Cassidy aligned with them "
                 "at AEW All Out on August 31, 2019. Beretta turned on Cassidy on April 3, 2024, and "
                 "Cassidy beat him on Dynamite and at Double or Nothing 2024."),
        dict(
            q="When did Orange Cassidy debut in AEW?",
            a="At the first Double or Nothing on <b>May 25, 2019</b>, in the Casino Battle Royale. "
              "His signing was announced on August 12, 2019, and his first AEW match was a six-man "
              "win with Best Friends on Dynamite on October 30, 2019.",
            q_ld="When did Orange Cassidy debut in AEW?",
            a_ld="Orange Cassidy debuted in AEW at Double or Nothing on May 25, 2019, in the Casino "
                 "Battle Royale. AEW announced his signing on August 12, 2019, and he wrestled his "
                 "first AEW match on Dynamite on October 30, 2019."),
        dict(
            q="What happened between Orange Cassidy and Chris Jericho?",
            a="Jericho beat him at Fyter Fest on July 8, 2020. Cassidy won the Dynamite rematch on "
              "August 12, then beat Jericho in the first Mimosa Mayhem match at All Out on September "
              "5, 2020.",
            q_ld="What happened between Orange Cassidy and Chris Jericho?",
            a_ld="Chris Jericho beat Orange Cassidy at AEW Fyter Fest on July 8, 2020. Cassidy won "
                 "their rematch on Dynamite on August 12, 2020 and beat Jericho in the first Mimosa "
                 "Mayhem match at All Out on September 5, 2020."),
        dict(
            q="Where does the Orange Cassidy gimmick come from?",
            a="It is reportedly based on Paul Rudd's character Andy in the 2001 film <b>Wet Hot "
              "American Summer</b>. His old theme, Jefferson Starship's &ldquo;Jane,&rdquo; plays in "
              "the film's opening credits.",
            q_ld="Where does the Orange Cassidy gimmick come from?",
            a_ld="The Orange Cassidy character is reportedly based on Paul Rudd's character Andy in "
                 "the 2001 film Wet Hot American Summer, and his independent theme, Jane by "
                 "Jefferson Starship, plays in the film's opening credits."),
        dict(
            q="Has Orange Cassidy won tag or trios gold in AEW?",
            a="Yes. With Roderick Strong and Kyle O'Reilly he won the <b>AEW World Trios "
              "Championship</b> from The Dogs at Dynasty on April 12, 2026 and held it 108 days "
              "until The Demand won it on July 29. He also won the 2023 Casino Tag Team Royale "
              "with Danhausen.",
            q_ld="Has Orange Cassidy won the AEW World Trios Championship?",
            a_ld="Yes. Orange Cassidy, Roderick Strong and Kyle O'Reilly won the AEW World Trios "
                 "Championship from The Dogs at AEW Dynasty on April 12, 2026 and held it for 108 "
                 "days, losing it to The Demand on July 29, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="James Cipperly"),
        dict(label="Born", value="May 4, 1984", sub="Stewartsville, New Jersey &middot; age 42"),
        dict(label="Billed from", value="Wherever"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm &middot; also billed as &ldquo;Whatever&rdquo;"),
        dict(label="Weight", value="161 lb", sub="73 kg &middot; also billed as &ldquo;Whatever&rdquo;"),
        dict(label="College", value="New Jersey Institute of Technology", sub="B.S. Architecture, 2007"),
        dict(label="Trained by", value="Chris Hero &middot; Mike Quackenbush",
             sub="also Bryan Wenzel and Skayde"),
        dict(label="Debut", value="March 13, 2004", sub="GBW, as JC Ryder &middot; Cagematch lists 2007"),
        dict(label="AEW debut", value="May 25, 2019", sub="Double or Nothing, Casino Battle Royale"),
        dict(label="Last match", value="October 3, 2026", sub="W, trios, AEW Collision"),
        dict(label="Signature", value="Slow Motion Kicks", sub="the King of Sloth Style"),
        dict(label="Also known as", value="JC Ryder &middot; Fire Ant &middot; Freshly Squeezed"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1984-05-04",
    bornplace="Stewartsville, New Jersey, USA",
    nationality="United States",
    alumni="New Jersey Institute of Technology",
    height_cm=178,
    weight_kg=73,
    ld=dict(
        alternateName=["James Cipperly", "JC Ryder", "Fire Ant", "Freshly Squeezed",
                       "The King of Sloth Style"],
        award=["AEW All-Atlantic / International Championship (2 reigns, 2022-2024)",
               "AEW World Trios Championship (1 reign, with Roderick Strong and Kyle O'Reilly, 2026)",
               "AEW Casino Tag Team Royale (2023, with Danhausen)",
               "CHIKARA King of Trios (2011, 2018)",
               "CHIKARA Campeonatos de Parejas (1 reign, with Soldier Ant)",
               "CHIKARA Young Lions Cup VI",
               "PWI Most Popular Wrestler of the Year (2020)",
               "Wrestling Observer Newsletter Best Gimmick (2020)"],
        knowsAbout=["Professional wrestling", "All Elite Wrestling", "CHIKARA"],
        description="Orange Cassidy is an American professional wrestler signed to All Elite "
                    "Wrestling. Known as Freshly Squeezed and the King of Sloth Style, he is a "
                    "two-time AEW All-Atlantic and International Champion whose first reign, from "
                    "October 2022 to September 2023, is the longest in the title's history, and a "
                    "former AEW World Trios Champion. He previously wrestled in CHIKARA as JC Ryder "
                    "and Fire Ant.",
        sameAs=["https://en.wikipedia.org/wiki/Orange_Cassidy"],
    ),
)
