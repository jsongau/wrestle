# -*- coding: utf-8 -*-
"""Jay White - dossier data.

Compiled November 9, 2026, FROM data/jay-white.md (every claim is sourced
there). New page: no old page existed to harvest. Status was searched, not
recalled: as of 2026-11-09 he is active in AEW as leader of The Cut, the group
formed when the Bang Bang Gang turned heel with David Finlay and Clark Connors on
the October 21, 2026 Dynamite. His most recent documented singles match is a
win over Kyle O'Reilly on the October 24, 2026 Collision (Wrestling Inc).

Sections and deliberate omissions:
  * Slot 10 is "feats": the Grand Slam, Triple Crown and reign-length facts.
  * No Signature section: no sourced star ratings were verified.
  * No walk-out theme band: no entrance-theme credit was verified.
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total: none verified. record.total is the honest row count.
  * No NJPW debut-match row: Wikipedia's dates for his Dojo arrival and first
    match conflict (flagged in the .md).
  * G1 Climax 2021: he was not in the G1 Climax 31 field. His only G1 final is
    2019. Stated in the FAQ so the common mix-up is answered, not repeated.
  * Swerve Strickland and Will Ospreay: no direct match or feud was verified,
    so neither is a rivalry card.
  * World-title count "2": the 2019 IWGP Heavyweight Championship and the 2022
    IWGP World Heavyweight Championship, treated as different titles (the old
    belt was retired in 2021). Wikipedia's list folds them together; flagged.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- NJPW Young Lion and excursion (2016-2017)
    dict(result="L", date="2016-03-27", promo="NJPW",
         event="NJPW", opponent="Kenny Omega",
         stip="Singles, non-title. Young Lion against the Intercontinental Champion", title=""),
    dict(result="W", date="2016-06-25", promo="ROH", landmark=True,
         event="ROH TV taping", opponent="Kamaitachi",
         stip="Singles. ROH debut on his overseas excursion", title=""),
    dict(result="L", date="2017-06-06", promo="ROH", type="tag",
         event="Ring of Honor", opponent="Christopher Daniels",
         stip="Triple threat after winning a battle royal for the spot",
         title="ROH World Championship"),
    # ---- NJPW, Switchblade (2018-2023)
    dict(result="L", date="2018-01-04", promo="NJPW",
         event="Wrestle Kingdom 12", opponent="Hiroshi Tanahashi",
         stip="Singles at the Tokyo Dome, two months after the Switchblade return", title=""),
    dict(result="W", date="2018-01-28", promo="NJPW", landmark=True,
         event="The New Beginning in Sapporo", opponent="Kenny Omega",
         stip="Singles. First championship in NJPW",
         title="IWGP United States Heavyweight Championship"),
    dict(result="L", date="2018-07-07", promo="NJPW",
         event="G1 Special in San Francisco", opponent="Juice Robinson",
         stip="Singles. Ended a 160-day reign with three defenses",
         title="IWGP United States Heavyweight Championship"),
    dict(result="W", date="2019-02-11", promo="NJPW", landmark=True,
         event="The New Beginning in Osaka", opponent="Hiroshi Tanahashi",
         stip="Singles. First world title, as Bullet Club leader",
         title="IWGP Heavyweight Championship"),
    dict(result="L", date="2019-04-06", promo="NJPW",
         event="G1 Supercard, Madison Square Garden", opponent="Kazuchika Okada",
         stip="Singles. Ended a 54-day reign", title="IWGP Heavyweight Championship"),
    dict(result="L", date="2019-08-12", promo="NJPW", landmark=True,
         event="G1 Climax 29 final, Nippon Budokan", opponent="Kota Ibushi",
         stip="Tournament final, after winning the B Block from an 0-3 start", title=""),
    dict(result="W", date="2019-09-22", promo="NJPW", landmark=True,
         event="Destruction in Kobe", opponent="Tetsuya Naito",
         stip="Singles", title="IWGP Intercontinental Championship"),
    dict(result="W", date="2019-11-03", promo="NJPW",
         event="Power Struggle", opponent="Hirooki Goto",
         stip="Singles. Successful defense", title="IWGP Intercontinental Championship"),
    dict(result="L", date="2020-01-04", promo="NJPW",
         event="Wrestle Kingdom 14", opponent="Tetsuya Naito",
         stip="Singles. Ended a 104-day reign", title="IWGP Intercontinental Championship"),
    dict(result="L", date="2021-01-05", promo="NJPW",
         event="Wrestle Kingdom 15", opponent="Kota Ibushi",
         stip="Singles. White had won the Tokyo Dome challenge rights from Ibushi in 2020",
         title=""),
    dict(result="W", date="2021-05-03", promo="NJPW", landmark=True,
         event="Wrestling Dontaku 2021, night one", opponent="Hiroshi Tanahashi",
         stip="Singles. Made him NJPW's first Grand Slam champion",
         title="NEVER Openweight Championship"),
    dict(result="L", date="2021-11-13", promo="NJPW",
         event="Battle in the Valley", opponent="Tomohiro Ishii",
         stip="Singles. Ended a 194-day reign", title="NEVER Openweight Championship"),
    dict(result="W", date="2022-06-12", promo="NJPW", landmark=True,
         event="Dominion 6.12 in Osaka-jo Hall", opponent="Kazuchika Okada",
         stip="Singles. Second world title", title="IWGP World Heavyweight Championship"),
    dict(result="W", date="2022-06-26", promo="NJPW", type="tag", landmark=True,
         event="AEW x NJPW Forbidden Door", opponent="Kazuchika Okada, Adam Cole & Adam Page",
         stip="Fatal four-way. Retained", title="IWGP World Heavyweight Championship"),
    dict(result="W", date="2022-10-10", promo="NJPW",
         event="Declaration of Power", opponent="Tama Tonga",
         stip="Singles. Retained", title="IWGP World Heavyweight Championship"),
    dict(result="L", date="2023-01-04", promo="NJPW",
         event="Wrestle Kingdom 17", opponent="Kazuchika Okada",
         stip="Singles. Ended a 206-day reign", title="IWGP World Heavyweight Championship"),
    dict(result="L", date="2023-02-11", promo="NJPW", landmark=True,
         event="The New Beginning in Osaka", opponent="Hikuleo",
         stip="Loser Leaves Japan", title=""),
    dict(result="L", date="2023-02-18", promo="NJPW", landmark=True,
         event="Battle in the Valley", opponent="Eddie Kingston",
         stip="Loser Leaves NJPW. Last NJPW match; David Finlay attacked him afterward", title=""),
    # ---- AEW (2023-present)
    dict(result="L", date="2023-07-15", promo="AEW", type="tag",
         event="Collision", opponent="FTR",
         stip="Two out of three falls, with Juice Robinson", title="AEW World Tag Team Championship"),
    dict(result="L", date="2023-11-18", promo="AEW", landmark=True,
         event="Full Gear", opponent="MJF",
         stip="Singles. First AEW World title shot", title="AEW World Championship"),
    dict(result="W", date="2024-01-17", promo="AEW", type="tag", landmark=True,
         event="Dynamite", opponent="Mogul Embassy",
         stip="Trios, with Austin Gunn & Colten Gunn", title="ROH World Six-Man Tag Team Championship"),
    dict(result="W", date="2024-04-21", promo="AEW", type="tag", landmark=True,
         event="Dynasty", opponent="The Acclaimed & Billy Gunn",
         stip="Trios, with the Gunns. White pinned Billy Gunn with the Blade Runner; unified the belts",
         title="AEW World Trios Championship"),
    dict(result="W", date="2024-10-12", promo="AEW",
         event="WrestleDream", opponent="Adam Page",
         stip="Singles. Ten days after his return from injury", title=""),
    dict(result="W", date="2024-11-23", promo="AEW",
         event="Full Gear", opponent="Adam Page",
         stip="Singles. Second straight pay-per-view win over Page", title=""),
    dict(result="L", date="2024-12-28", promo="AEW", type="tag",
         event="Worlds End", opponent="Jon Moxley, Orange Cassidy & Adam Page",
         stip="Fatal four-way. Moxley retained", title="AEW World Championship"),
    dict(result="L", date="2025-02-15", promo="AEW", type="tag",
         event="Grand Slam Australia, Brisbane", opponent="Jon Moxley & Claudio Castagnoli",
         stip="Tag, with Cope", title=""),
    dict(result="L", date="2026-07-26", promo="AEW", type="tag",
         event="Redemption", opponent="The Dogs",
         stip="Double Chain match, with Juice Robinson. Death Riders interfered", title=""),
    dict(result="W", date="2026-09-26", promo="AEW", type="tag",
         event="All Out Tailgate Brawl", opponent="David Finlay, Clark Connors, Daniel Garcia & Wheeler Yuta",
         stip="Tornado eight-man, with the Bang Bang Gang. White was injured in the match", title=""),
    dict(result="L", date="2026-10-17", promo="AEW", type="tag",
         event="WrestleDream Tailgate Brawl", opponent="The Dogs & the Death Riders",
         stip="12-man tag, with the Gunns and The Conglomeration. Early return from injury", title=""),
    dict(result="W", date="2026-10-24", promo="AEW", landmark=True,
         event="Collision, Winston-Salem", opponent="Kyle O'Reilly",
         stip="Singles main event, won with the Blade Runner. Most recent documented match", title=""),
]

DATA = dict(
    slug="jay-white",
    name="Jay White",
    realname="Jamie White",
    epithet="Switchblade",
    hook="Record, Titles & Bullet Club",
    art="jay-white",

    meta_desc=("Jay White: NJPW's first Grand Slam champion, IWGP Heavyweight and IWGP World "
               "Heavyweight champion, Bullet Club leader, and leader of The Cut in AEW. Full "
               "sourced record, titles and timeline."),
    og_desc=("Switchblade: from the NJPW Dojo to IWGP world champion twice, Bullet Club leader, "
             "Loser Leaves NJPW in 2023, then AEW trios gold and The Cut."),
    tw_desc="Jay White: 2 IWGP world titles, NJPW's first Grand Slam, Bullet Club leader. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2013",
    height_imp="6&#8242;1&#8243;",
    weight_lb="223",
    world_titles="2",
    vitals_tagline="Switchblade",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="NJ", title="NJPW", sub="Official site", tag="Visit",
             href="https://www.njpw1972.com/"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Jay_White_(wrestler)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="NJPW Dojo &middot; two IWGP world titles &middot; first Grand Slam champion &middot; Bullet Club leader",
    hero_tag="Auckland, New Zealand &middot; <em>trained in the UK and the NJPW Dojo &middot; "
             "NJPW 2015&ndash;2023, AEW 2023&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, leader of The Cut",
    now_tail=(" &middot; the Bang Bang Gang turned heel with David Finlay and Clark Connors in "
              "October 2026; he beat Kyle O'Reilly on the October 24 Collision"),
    hstats=[
        dict(value="2",   x=True,  label="IWGP World Titles"),
        dict(value="4",   x=False, label="NJPW Singles Titles"),
        dict(value="206", x=False, label="Day IWGP World Reign"),
        dict(value="1",   x=False, label="AEW Trios Title"),
    ],
    ghost_link="From a radio-contest WrestleMania trip to Bullet Club leader",
    vlabel="Est. 2013 &middot; Auckland, New Zealand",
    mono="JW",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Jay White</b> was born Jamie White in Auckland on October 9, 1992. In 2011 he won a "
        "New Zealand radio contest for a trip to WrestleMania XXVII. His Dutch passport let him "
        "train in the United Kingdom under The UK Kid, and he debuted for Varsity Pro Wrestling "
        "on February 19, 2013. Bad Luck Fale, Prince Devitt and Shinsuke Nakamura recruited him "
        "in London, and he entered the NJPW Dojo as a Young Lion.",

        "In June 2016 NJPW sent him abroad. He debuted for Ring of Honor on June 25 by beating "
        "Kamaitachi, ran with Search and Destroy, and challenged Christopher Daniels for the ROH "
        "World Championship in June 2017. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">WK 12</span>'
        '<span class="pull-cap">Two months after the Switchblade return, White met Tanahashi at the Tokyo Dome</span></span>'
        "He came home at Power Struggle on November 5, 2017 as \"Switchblade,\" attacking "
        "Hiroshi Tanahashi. On January 28, 2018 he beat Kenny Omega for the IWGP United States "
        "Heavyweight Championship. That October he left Chaos for Bullet Club by attacking "
        "Kazuchika Okada and Tanahashi, and he became the group's leader.",

        "One point trips up a lot of profiles. White never reached the G1 Climax final in 2021. "
        "He was not in the G1 Climax 31 field at all, and that final was Okada against Kota "
        "Ibushi. His only G1 final came in 2019, when he won the B Block from an 0&ndash;3 start "
        "and lost to Ibushi at Nippon Budokan on August 12. A second count needs care too. His "
        "2019 IWGP Heavyweight title and his 2022 IWGP World Heavyweight title are different "
        "belts, because NJPW retired the old one in 2021. This page counts two world titles, "
        "one reign of each.",

        "The NJPW peak ran four years. He beat Tanahashi for the IWGP Heavyweight Championship "
        "on February 11, 2019 and lost it to Okada at Madison Square Garden 54 days later. He "
        "took the Intercontinental title from Tetsuya Naito that September. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">NJPW Grand Slam champion: IWGP Heavyweight, Intercontinental, US and NEVER</span></span>'
        "When he beat Tanahashi for the NEVER Openweight title on May 3, 2021, he became NJPW's "
        "first Grand Slam champion. On June 12, 2022 he beat Okada for the IWGP World "
        "Heavyweight Championship, then kept it in a four-way at Forbidden Door. Okada took it "
        "back at Wrestle Kingdom 17 after 206 days.",

        "February 2023 closed the NJPW chapter. Hikuleo beat him in a Loser Leaves Japan match "
        "on February 11, and Eddie Kingston beat him in a Loser Leaves NJPW match at Battle in "
        "the Valley a week later. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">7 days</span>'
        '<span class="pull-cap">between Loser Leaves Japan and Loser Leaves NJPW, February 2023</span></span>'
        "He debuted in AEW on April 5, 2023 and formed Bullet Club Gold with Juice Robinson. "
        "Austin and Colten Gunn joined, and the group became the Bang Bang Gang. He lost to MJF "
        "for the AEW World Championship at Full Gear 2023. With the Gunns he won the ROH World "
        "Six-Man Tag Team Championship and unified it with the AEW World Trios Championship at "
        "Dynasty 2024.",

        "Injuries shaped the next two years. A hand injury that needed surgery took him off TV "
        "in April 2025, and he came back at Forbidden Door on June 28, 2026. He was hurt again "
        "at All Out in September but returned early at WrestleDream. On the October 21, 2026 "
        "Dynamite the Bang Bang Gang turned heel alongside David Finlay and Clark Connors. The "
        "group is now called The Cut, and its stated target is Jon Moxley and the Death Riders. "
        "As of November 9, 2026 White leads it on AEW television.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["NJPW", "ROH", "AEW"],
        promo_labels={"NJPW": "NJPW", "ROH": "ROH", "AEW": "AEW"},
        stats=[
            ("2&times;", "IWGP world titles"),
            ("4",        "NJPW singles belts"),
            ("1",        "G1 final"),
            ("2",        "Trios titles, unified"),
            ("206",      "Day IWGP World reign"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row is sourced in the research file, from a 2016 Young Lion loss to Kenny "
              "Omega to a Collision main event win on October 24, 2026. It is a documented "
              "subset, not a career count, and no career win&ndash;loss total is printed "
              "because none was verified. The Forbidden Door 2022 defense is filed under NJPW "
              "because the belt was NJPW's. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",   "World titles"),
            ("206", "Longest world reign (days)"),
            ("1st", "NJPW Grand Slam champion"),
            ("2",   "Promotions with gold"),
        ],
        lead=("Four NJPW singles belts and one world title on each side of NJPW's 2021 title "
              "change, then trios gold in AEW."),
        rows=[
            dict(ic="W", name="IWGP World Heavyweight Championship", count="1",
                 sub="June 12, 2022, beat Kazuchika Okada at Dominion &middot; retained in a "
                     "four-way at Forbidden Door on June 26 and against Tama Tonga on October 10 "
                     "&middot; <b>206 days</b>, lost to Okada at Wrestle Kingdom 17 on January 4, 2023"),
            dict(ic="H", name="IWGP Heavyweight Championship", count="1",
                 sub="February 11, 2019, beat Hiroshi Tanahashi at The New Beginning in Osaka "
                     "&middot; <b>54 days</b>, no successful defenses &middot; lost to Okada at "
                     "G1 Supercard, Madison Square Garden, April 6, 2019. Wikipedia lists his 2022 "
                     "reign under this title too; this page treats the 2022 belt as its own title"),
            dict(ic="IC", name="IWGP Intercontinental Championship", count="1",
                 sub="September 22, 2019, beat Tetsuya Naito at Destruction in Kobe &middot; "
                     "beat Hirooki Goto at Power Struggle &middot; <b>104 days</b>, lost to Naito "
                     "at Wrestle Kingdom 14"),
            dict(ic="US", name="IWGP United States Heavyweight Championship", count="1",
                 sub="January 28, 2018, beat Kenny Omega at The New Beginning in Sapporo, the "
                     "title's second champion &middot; <b>160 days</b>, three defenses &middot; "
                     "lost to Juice Robinson at G1 Special in San Francisco"),
            dict(ic="N", name="NEVER Openweight Championship", count="1",
                 sub="May 3, 2021, beat Tanahashi at Wrestling Dontaku &middot; <b>194 days</b>, "
                     "one defense &middot; lost to Tomohiro Ishii at Battle in the Valley on "
                     "November 13, 2021. This win completed NJPW's first Grand Slam and his "
                     "Triple Crown, the sixth in company history"),
            dict(ic="6", name="ROH World Six-Man Tag Team Championship", count="1",
                 sub="With Austin Gunn and Colten Gunn &middot; January 17, 2024, beat Mogul "
                     "Embassy on AEW Dynamite"),
            dict(ic="T", name="AEW World Trios Championship", count="1",
                 sub="With the Gunns &middot; April 21, 2024, beat The Acclaimed and Billy Gunn "
                     "at Dynasty, unifying the AEW and ROH trios belts &middot; stripped July 13, "
                     "2024 after a Freebird Rule dispute"),
            dict(ic="&#9733;", name="G1 Climax runner-up", count="1",
                 sub="2019, lost the final to Kota Ibushi on August 12 at Nippon Budokan. Also "
                     "the 2016 ROH Trios Tournament runner-up with Kushida and ACH"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Five groups in ten years. He led the last three.",
        cards=[
            dict(era="ROH &middot; 2016&ndash;2017",
                 name="Search and Destroy",
                 members="Jay White, The Motor City Machine Guns, Jonathan Gresham, Lio Rush",
                 desc="His excursion group in Ring of Honor."),
            dict(era="NJPW &middot; 2018",
                 name="Chaos",
                 members="Joined January 2018 after attacking Kenny Omega",
                 desc="Okada's group. White won the US title as a member, then left it in "
                      "October 2018 by attacking Okada and Tanahashi."),
            dict(era="NJPW and Impact &middot; 2018&ndash;2023",
                 name="Bullet Club",
                 members="White as leader from October 2018",
                 desc="He led the group through both NJPW world titles and into Impact in 2021, "
                      "where he recruited Chris Bey."),
            dict(era="AEW &middot; 2023&ndash;2026",
                 name="Bullet Club Gold / Bang Bang Gang",
                 members="Jay White, Juice Robinson, Austin Gunn, Colten Gunn; Ace Austin from 2025",
                 desc="Declared on April 12, 2023. The Gunns joined on June 24, 2023 and named it "
                      "the Bang Bang Gang. They held the ROH six-man and unified trios titles in "
                      "2024 and stood alone after Bullet Club dissolved in January 2026."),
            dict(era="AEW &middot; October 2026&ndash;",
                 name="The Cut",
                 members="White, Robinson, Ace Austin, David Finlay, Clark Connors (per reports)",
                 desc="Formed by the October 21, 2026 heel turn. Called The Last Outfit for one "
                      "night, then renamed The Cut. Its stated aim is to run off Jon Moxley and "
                      "the Death Riders."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One ring name. Four versions of the character.",
        cards=[
            dict(mono="YL", era="NJPW Dojo &middot; 2015&ndash;2016", name="The Young Lion",
                 desc="Trained in the Dojo with Yuji Nagata and Hiroyoshi Tenzan among his "
                      "coaches. He lost to Kenny Omega in March 2016."),
            dict(mono="EX", era="ROH and RPW &middot; 2016&ndash;2017", name="The excursion",
                 desc="Jay White in Ring of Honor and Revolution Pro Wrestling, part of Search and Destroy. "
                      "He reached an ROH World title match in June 2017."),
            dict(mono="SB", era="NJPW &middot; 2017&ndash;2023", name="Switchblade",
                 desc="The name he took on returning at Power Struggle 2017. He led Bullet Club "
                      "and won every major NJPW singles title."),
            dict(mono="BG", era="AEW &middot; 2023&ndash;present", name="Bullet Club Gold",
                 desc="A gold-themed entrance at his AEW debut, then the Bang Bang Gang. He was a "
                      "babyface from October 2024 and turned heel again in October 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Auckland, the UK, the Dojo, Ring of Honor, the top of NJPW, and AEW.",
        rows=[
            dict(year="2011", title="WrestleMania trip",
                 desc="Wins a New Zealand radio contest for a trip to WrestleMania XXVII."),
            dict(year="2013", title="Pro debut in the UK",
                 desc="Debuts for Varsity Pro Wrestling on February 19 after training with The UK Kid."),
            dict(year="2015", title="NJPW Dojo",
                 desc="Enters the Dojo as a Young Lion after Fale, Devitt and Nakamura recruit him in London."),
            dict(year="2016", title="Excursion",
                 desc="Leaves after Dominion in June. Debuts in ROH on June 25 and in RPW on August 12."),
            dict(year="2017", title="Switchblade",
                 desc="Challenges for the ROH World title in June. Returns to NJPW at Power "
                      "Struggle on November 5."),
            dict(year="2018", title="US Champion, then Bullet Club",
                 desc="Beats Kenny Omega for the US title on January 28. Leaves Chaos for Bullet "
                      "Club in October."),
            dict(year="2019", title="IWGP Heavyweight Champion",
                 desc="Beats Tanahashi on February 11, loses to Okada on April 6, reaches the G1 "
                      "final, and wins the Intercontinental title on September 22."),
            dict(year="2020", title="Tokyo Dome rights",
                 desc="Loses the Intercontinental title to Naito on January 4. Beats Ibushi at "
                      "Power Struggle for the Tokyo Dome challenge rights."),
            dict(year="2021", title="Grand Slam",
                 desc="Loses to Ibushi at Wrestle Kingdom 15. Wins the NEVER title on May 3 and "
                      "debuts in Impact at Slammiversary on July 17."),
            dict(year="2022", title="IWGP World Heavyweight Champion",
                 desc="First AEW appearance on February 9. Beats Okada on June 12 and retains at "
                      "Forbidden Door on June 26."),
            dict(year="2023", title="Out of NJPW, into AEW",
                 desc="Loses the title to Okada, then Loser Leaves Japan and Loser Leaves NJPW in "
                      "February. Debuts in AEW on April 5 and faces MJF at Full Gear."),
            dict(year="2024", title="Trios gold",
                 desc="Wins the ROH six-man titles on January 17 and the unified trios titles on "
                      "April 21. Beats Adam Page twice in the fall."),
            dict(year="2025", title="Hand surgery",
                 desc="Teams with Cope in Brisbane in February. A Death Riders angle writes him off "
                      "TV on April 2 for a hand injury."),
            dict(year="2026", title="Return and The Cut",
                 desc="Back at Forbidden Door on June 28. Injured at All Out, back at WrestleDream, "
                      "then leads the October heel turn that becomes The Cut."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents his record keeps returning to.",
        cards=[
            dict(name="Kazuchika Okada",
                 desc="White beat him in the 2018 G1 and turned on him to join Bullet Club. Okada "
                      "took the IWGP Heavyweight title from him in 2019. White took the IWGP World "
                      "title from Okada in 2022, and Okada won it back at Wrestle Kingdom 17."),
            dict(name="Hiroshi Tanahashi",
                 desc="The first target of the Switchblade return. Tanahashi won at Wrestle Kingdom "
                      "12. White beat him for the IWGP Heavyweight title in 2019 and the NEVER "
                      "title in 2021, and stood in his retirement ceremony in January 2026."),
            dict(name="Kota Ibushi",
                 desc="Ibushi beat him in the 2019 G1 final. White beat Ibushi for the Tokyo Dome "
                      "rights in 2020, and Ibushi won the Dome match in January 2021."),
            dict(name="Tetsuya Naito",
                 desc="White took the Intercontinental title from him in Kobe in 2019. Naito took "
                      "it back at Wrestle Kingdom 14."),
            dict(name="Kenny Omega",
                 desc="White's first NJPW title came from Omega in Sapporo in 2018. His Impact "
                      "debut in 2021 was an attack on Omega."),
            dict(name="Adam Page",
                 desc="Page beat him in the 2024 Owen Hart Cup semifinal. White answered with wins "
                      "at WrestleDream and Full Gear 2024."),
            dict(name="Jon Moxley",
                 desc="Moxley retained against him at Worlds End 2024 and beat him in Brisbane in "
                      "2025. The Death Riders wrote him off TV that April, and The Cut was formed "
                      "to remove them."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Presentation",
        lead="Short by design. Only verified items are listed.",
        rows=[
            dict(when="2011", title="The radio-contest trip", kind="Origin",
                 desc="Won a New Zealand radio contest for a trip to WrestleMania XXVII, which "
                      "sparked his interest in wrestling."),
            dict(when="2017&ndash;", title="Switchblade", kind="Presentation",
                 desc="The name and the Blade Runner finisher arrived with the November 2017 "
                      "return and followed him to AEW."),
            dict(when="2023&ndash;", title="AEW television", kind="TV",
                 desc="A weekly character on Dynamite and Collision. No film roles, books or "
                      "documentary series could be verified, so none are listed."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records, stated the way the sources state them.",
        stats=[
            ("1st", "Grand Slam champion"),
            ("6th", "Triple Crown champion"),
            ("206", "Day world reign"),
        ],
        rows=[
            dict(name="NJPW's first Grand Slam champion",
                 sub="The May 3, 2021 NEVER win gave him the IWGP Heavyweight, Intercontinental, "
                     "United States and NEVER Openweight titles across his career. No one had "
                     "held all four before."),
            dict(name="Sixth NJPW Triple Crown champion",
                 sub="The same NEVER win completed the Triple Crown, per Wikipedia."),
            dict(name="World champion on both sides of the 2021 title change",
                 sub="IWGP Heavyweight Champion in 2019 for 54 days, IWGP World Heavyweight "
                     "Champion in 2022 and 2023 for 206 days."),
            dict(name="G1 Climax final from an 0-3 start",
                 sub="In 2019 he lost his first three B Block matches, won five straight, and "
                     "reached the final against Kota Ibushi."),
            dict(name="Unified trios champion",
                 sub="Held the ROH six-man and AEW trios titles at once from April 21, 2024 until "
                     "the July 13 stripping."),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Jay_White_(wrestler)"),
        dict(k="Wikipedia", v="Bang Bang Gang", href="https://en.wikipedia.org/wiki/Bang_Bang_Gang"),
        dict(k="Fightful", v="Dynasty 2024: unified trios titles",
             href="https://www.fightful.com/wrestling/bang-bang-gang-become-unified-aew-trios-champions-aew-dynasty"),
        dict(k="F4W", v="Loser Leaves NJPW, Battle in the Valley 2023",
             href="https://www.f4wonline.com/news/new-japan/jay-white-defeated-in-loser-leaves-njpw-match-at-battle-in-the-valley"),
        dict(k="Wrestling Inc", v="AEW confirms injury, October 2026",
             href="https://www.wrestlinginc.com/2276834/aew-confirms-jay-white-injury/"),
        dict(k="Wrestling Inc", v="The Last Outfit becomes The Cut",
             href="https://www.wrestlinginc.com/2296901/aew-jay-white-cut-last-outfit-faction-changes-name-hours-after-unveiling-initial-term/"),
        dict(k="Wrestling Inc", v="Collision results, October 24, 2026",
             href="https://www.wrestlinginc.com/2296264/aew-collision-october-24-2026-results/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/jay-white.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Jay White still in AEW in 2026?",
            a="Yes. As of November 9, 2026 he leads The Cut, the group formed when the Bang Bang "
              "Gang turned heel with David Finlay and Clark Connors on the October 21 Dynamite. "
              "He beat Kyle O'Reilly in the main event of the <b>October 24, 2026</b> Collision.",
            q_ld="Is Jay White still in AEW in 2026?",
            a_ld="Yes. As of November 9, 2026, Jay White is active in AEW as the leader of The Cut, "
                 "formed when the Bang Bang Gang turned heel with David Finlay and Clark Connors on "
                 "the October 21, 2026 Dynamite. He beat Kyle O'Reilly on Collision on October 24, 2026."),
        dict(
            q="Did Jay White reach the G1 Climax final in 2021?",
            a="No. He was not in the G1 Climax 31 field. That final, on October 21, 2021, was "
              "Kazuchika Okada against Kota Ibushi. White's only G1 final was in <b>2019</b>, "
              "when Ibushi beat him at Nippon Budokan on August 12.",
            q_ld="Did Jay White reach the G1 Climax final in 2021?",
            a_ld="No. Jay White was not in the G1 Climax 31 tournament in 2021, whose final was "
                 "Kazuchika Okada against Kota Ibushi. White's only G1 Climax final was in 2019, "
                 "which he lost to Kota Ibushi on August 12, 2019."),
        dict(
            q="How many world titles has Jay White won?",
            a="Two. He won the IWGP Heavyweight Championship from Hiroshi Tanahashi on February "
              "11, 2019 and held it 54 days. He won the IWGP World Heavyweight Championship from "
              "Kazuchika Okada on June 12, 2022 and held it <b>206 days</b>. Some lists count both "
              "as IWGP Heavyweight reigns, but NJPW retired the old belt in 2021.",
            q_ld="How many world titles has Jay White won?",
            a_ld="Jay White has won two world titles: the IWGP Heavyweight Championship in 2019, "
                 "held 54 days, and the IWGP World Heavyweight Championship in 2022, held 206 days."),
        dict(
            q="What is a Grand Slam champion in NJPW?",
            a="A wrestler who has held the IWGP Heavyweight, Intercontinental, United States and "
              "NEVER Openweight titles. White became the <b>first</b> when he beat Tanahashi for "
              "the NEVER title on May 3, 2021. The same win made him the sixth Triple Crown champion.",
            q_ld="Was Jay White NJPW's first Grand Slam champion?",
            a_ld="Yes. Jay White became NJPW's first Grand Slam champion on May 3, 2021, when he won "
                 "the NEVER Openweight Championship after already holding the IWGP Heavyweight, "
                 "Intercontinental and United States titles."),
        dict(
            q="When did Jay White lead Bullet Club?",
            a="From October 2018, when he left Chaos by attacking Kazuchika Okada and Hiroshi "
              "Tanahashi, until he left NJPW in February 2023. In AEW he founded Bullet Club Gold "
              "with Juice Robinson in April 2023.",
            q_ld="When did Jay White lead Bullet Club?",
            a_ld="Jay White led Bullet Club from October 2018 until he left NJPW in February 2023. "
                 "In AEW he co-founded Bullet Club Gold with Juice Robinson in April 2023."),
        dict(
            q="Why did Jay White leave NJPW?",
            a="By stipulation. Hikuleo beat him in a Loser Leaves Japan match on February 11, "
              "2023. Eddie Kingston then beat him in a Loser Leaves NJPW match at Battle in the "
              "Valley on <b>February 18, 2023</b>. He debuted in AEW on April 5.",
            q_ld="Why did Jay White leave NJPW?",
            a_ld="Jay White lost a Loser Leaves Japan match to Hikuleo on February 11, 2023 and a "
                 "Loser Leaves NJPW match to Eddie Kingston at Battle in the Valley on February 18, "
                 "2023. He debuted in AEW on April 5, 2023."),
        dict(
            q="What titles has Jay White won in AEW?",
            a="With Austin and Colten Gunn he won the ROH World Six-Man Tag Team Championship on "
              "January 17, 2024 and the AEW World Trios Championship at Dynasty on April 21, "
              "2024, which unified the two. The group was stripped on July 13, 2024. He has "
              "challenged for the AEW World Championship twice, at Full Gear 2023 and Worlds End 2024.",
            q_ld="What titles has Jay White won in AEW?",
            a_ld="Jay White won the ROH World Six-Man Tag Team Championship on January 17, 2024 and "
                 "the AEW World Trios Championship on April 21, 2024, both with Austin and Colten "
                 "Gunn. He has not won the AEW World Championship."),
        dict(
            q="What is the Bang Bang Gang?",
            a="The AEW group that grew out of Bullet Club Gold: White, Juice Robinson, Austin and "
              "Colten Gunn, later Ace Austin. The Gunns gave it the name when they joined on June "
              "24, 2023. In October 2026 it turned heel and became <b>The Cut</b>.",
            q_ld="What is the Bang Bang Gang?",
            a_ld="The Bang Bang Gang is an AEW faction led by Jay White with Juice Robinson, Austin "
                 "Gunn, Colten Gunn and Ace Austin. It began as Bullet Club Gold in 2023 and in "
                 "October 2026 turned heel and was renamed The Cut."),
        dict(
            q="Where is Jay White from?",
            a="Auckland, New Zealand, where he was born on October 9, 1992. He also holds Dutch "
              "citizenship through his grandfather, which let him train in the UK.",
            q_ld="Where is Jay White from?",
            a_ld="Jay White was born in Auckland, New Zealand on October 9, 1992. He holds New "
                 "Zealand and Dutch citizenship."),
        dict(
            q="What is Jay White's finisher?",
            a="The <b>Blade Runner</b>. He pinned Billy Gunn with it to win the unified trios "
              "titles at Dynasty 2024 and beat Kyle O'Reilly with it in October 2026.",
            q_ld="What is Jay White's finishing move?",
            a_ld="Jay White's finishing move is the Blade Runner."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Jamie White"),
        dict(label="Born", value="October 9, 1992", sub="Auckland, New Zealand &middot; age 34"),
        dict(label="Citizenship", value="New Zealand &middot; Netherlands"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="186 cm &middot; billed"),
        dict(label="Weight", value="223 lb", sub="101 kg &middot; billed"),
        dict(label="Trained by", value="The UK Kid &middot; NJPW Dojo",
             sub="Yuji Nagata, Hiroyoshi Tenzan"),
        dict(label="Debut", value="February 19, 2013", sub="Varsity Pro Wrestling, UK"),
        dict(label="Last match", value="October 24, 2026",
             sub="W vs Kyle O'Reilly, AEW Collision"),
        dict(label="Finisher", value="Blade Runner"),
        dict(label="World titles", value="2",
             sub="IWGP Heavyweight 2019 &middot; IWGP World Heavyweight 2022"),
        dict(label="Also known as", value="Switchblade"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1992-10-09",
    bornplace="Auckland, New Zealand",
    nationality="New Zealand",
    alumni="Orewa College",
    height_cm=186,
    weight_kg=101,
    ld=dict(
        alternateName=["Jamie White", "Switchblade", "Switchblade Jay White"],
        award=["IWGP Heavyweight Championship (1 reign, 2019)",
               "IWGP World Heavyweight Championship (1 reign, 2022-2023)",
               "IWGP Intercontinental Championship (1 reign, 2019-2020)",
               "IWGP United States Heavyweight Championship (1 reign, 2018)",
               "NEVER Openweight Championship (1 reign, 2021)",
               "NJPW Grand Slam Champion (first)",
               "NJPW Triple Crown Champion (sixth)",
               "ROH World Six-Man Tag Team Championship (1 reign, 2024)",
               "AEW World Trios Championship (1 reign, 2024)"],
        knowsAbout=["Professional wrestling", "New Japan Pro-Wrestling",
                    "All Elite Wrestling", "Ring of Honor"],
        description="Jay White is a New Zealand professional wrestler known as Switchblade. A "
                    "graduate of the NJPW Dojo, he became NJPW's first Grand Slam champion and "
                    "held the IWGP Heavyweight and IWGP World Heavyweight Championships while "
                    "leading Bullet Club. Since 2023 he has wrestled for AEW, where he won the "
                    "unified trios titles and as of November 2026 leads The Cut.",
        sameAs=["https://en.wikipedia.org/wiki/Jay_White_(wrestler)"],
    ),
)
