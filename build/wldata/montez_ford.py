# -*- coding: utf-8 -*-
"""Montez Ford - dossier data.

Compiled November 9, 2026, FROM data/montez-ford.md (every claim is sourced
there). New page: there was no old Wrestle Lore page to harvest.

Status was searched, not recalled: as of 2026-11-09 he is a WWE Raw wrestler
with The Street Profits. His last documented match was the July 6, 2026 Raw in
Rosemont, Illinois, where the team lost the World Tag Team Championship to The
Vision. No later match was found. WrestleVotes (via WhatCulture, October 20,
2026) reported the time away is mostly family time after his son's August 4
birth. A civil suit filed in October 2026 over the July 6 entrance is stated
plainly as allegations, with no detail beyond the court record summary.

Sections and deliberate omissions:
  * Slot 5 is "factions": The Street Profits and The Pride. There is no
    /tag-teams/the-street-profits/ page on disk, so the factions slot cannot
    link one (Wave 2 addendum). Angelo Dawkins has no wrestler page either.
  * Slot 10 is "feats": the Tag Team Triple Crown, the five-title-name claim
    (single source, flagged in the .md), the 300 PFT score, year-end honors.
  * No Signature section: no sourced star ratings were found for his matches.
  * No walk-out theme band: the team has changed entrance music at least twice
    since 2023 and the current track and composer were not verified.
  * No x_url / ig_url: handles not verified this pass, omitted rather than guessed.
  * No career win-loss total: none verified. record.total is the honest row count.
  * Military rank, unit and deployments: not in any source opened. Not printed.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- NXT (filed under WWE)
    dict(result="L", date="2016-03-16", promo="WWE", type="tag", landmark=True,
         event="NXT", opponent="The Hype Bros",
         stip="Tag, with Angelo Dawkins. NXT TV debut, taped January 21", title=""),
    dict(result="W", date="2017-08-09", promo="WWE", type="tag", landmark=True,
         event="NXT", opponent="The Metro Brothers",
         stip="Tag. First match as The Street Profits", title=""),
    dict(result="L", date="2018-01-17", promo="WWE", type="tag",
         event="NXT", opponent="The Authors of Pain",
         stip="Tag. First Street Profits loss; cost them a TakeOver title shot", title=""),
    # ---- Evolve
    dict(result="W", date="2018-10-28", promo="IND", type="tag", landmark=True,
         event="Evolve 114", opponent="The Doom Patrol",
         stip="Tag. First championship together", title="Evolve Tag Team Championship"),
    dict(result="L", date="2019-03-15", promo="IND", type="tag",
         event="Evolve 123", opponent="The Unwanted",
         stip="Tag. Ended a reign of nearly five months", title="Evolve Tag Team Championship"),
    dict(result="W", date="2019-03-16", promo="IND", type="tag",
         event="Evolve 124", opponent="The Unwanted",
         stip="Six-man, with Velveteen Dream. Last Evolve appearance", title=""),
    # ---- NXT titles
    dict(result="W", date="2019-06-01", promo="WWE", type="tag", landmark=True,
         event="NXT TakeOver: XXV", opponent="The Undisputed Era, The Forgotten Sons, Burch & Lorcan",
         stip="Fatal four-way ladder match for the vacant title", title="NXT Tag Team Championship"),
    dict(result="W", date="2019-08-10", promo="WWE", type="tag",
         event="NXT TakeOver: Toronto", opponent="The Undisputed Era",
         stip="Tag. Retained", title="NXT Tag Team Championship"),
    dict(result="L", date="2019-08-28", promo="WWE", type="tag",
         event="NXT", opponent="The Undisputed Era",
         stip="Tag. Aired August 28; ended an 88-day reign", title="NXT Tag Team Championship"),
    # ---- Raw, 2019-2020
    dict(result="W", date="2019-10-21", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="The O.C.",
         stip="Tag. Main-roster in-ring debut", title=""),
    dict(result="L", date="2019-11-24", promo="WWE", type="tag",
         event="Survivor Series", opponent="The battle royal field",
         stip="10-team battle royal. Last team eliminated", title=""),
    dict(result="L", date="2020-02-27", promo="WWE", type="tag",
         event="Super ShowDown", opponent="Seth Rollins & Murphy",
         stip="Tag", title="Raw Tag Team Championship"),
    dict(result="W", date="2020-03-02", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Seth Rollins & Murphy",
         stip="Last Chance match. Kevin Owens helped", title="Raw Tag Team Championship"),
    dict(result="W", date="2020-03-08", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="Seth Rollins & Murphy",
         stip="Tag. Retained", title="Raw Tag Team Championship"),
    dict(result="W", date="2020-04-05", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 36 Night 2", opponent="Angel Garza & Austin Theory",
         stip="Tag. Retained at his first WrestleMania", title="Raw Tag Team Championship"),
    dict(result="W", date="2020-08-23", promo="WWE", type="tag",
         event="SummerSlam", opponent="Andrade & Angel Garza",
         stip="Tag. Retained", title="Raw Tag Team Championship"),
    dict(result="W", date="2020-09-27", promo="WWE", type="tag",
         event="Clash of Champions", opponent="Andrade & Angel Garza",
         stip="Tag. Retained", title="Raw Tag Team Championship"),
    # ---- SmackDown, 2020-2021
    dict(result="W", date="2020-12-18", promo="WWE", type="tag",
         event="SmackDown", opponent="Dolph Ziggler & Robert Roode",
         stip="Tag. Retained", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2021-01-08", promo="WWE", type="tag",
         event="SmackDown", opponent="Dolph Ziggler & Robert Roode",
         stip="Tag. Ended an 88-day reign", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2021-09-26", promo="WWE", type="tag",
         event="Extreme Rules", opponent="The Usos",
         stip="Tag", title=""),
    dict(result="L", date="2021-10-15", promo="WWE", type="tag",
         event="SmackDown", opponent="The Usos",
         stip="Street Fight", title=""),
    # ---- Raw, 2022-2023
    dict(result="L", date="2022-01-01", promo="WWE", type="tag",
         event="Day 1", opponent="RK-Bro",
         stip="Tag", title="Raw Tag Team Championship"),
    dict(result="L", date="2022-01-29", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2022 Rumble field",
         stip="Royal Rumble match. Entrant No. 6", title=""),
    dict(result="L", date="2022-04-03", promo="WWE", type="tag",
         event="WrestleMania 38 Night 2", opponent="RK-Bro & Alpha Academy",
         stip="Triple threat tag", title="Raw Tag Team Championship"),
    dict(result="L", date="2022-07-02", promo="WWE", type="tag", landmark=True,
         event="Money in the Bank", opponent="The Usos",
         stip="Tag", title="Undisputed WWE Tag Team Championship"),
    dict(result="L", date="2022-07-30", promo="WWE", type="tag", landmark=True,
         event="SummerSlam", opponent="The Usos",
         stip="Tag. Jeff Jarrett was guest referee", title="Undisputed WWE Tag Team Championship"),
    dict(result="W", date="2022-09-03", promo="WWE", type="tag",
         event="Clash at the Castle (pre-show)", opponent="Alpha Academy & Austin Theory",
         stip="Six-man, with Madcap Moss", title=""),
    dict(result="L", date="2023-01-28", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2023 Rumble field",
         stip="Royal Rumble match. Entrant No. 23; eliminated by Damian Priest", title=""),
    dict(result="W", date="2023-02-06", promo="WWE",
         event="Raw", opponent="Elias",
         stip="Singles. Elimination Chamber qualifier", title=""),
    dict(result="L", date="2023-02-18", promo="WWE", type="tag", landmark=True,
         event="Elimination Chamber, Montreal", opponent="Austin Theory, Seth Rollins, Bronson Reed, Damian Priest & one other",
         stip="Elimination Chamber. Eliminated Reed and Priest; champion Theory eliminated him and retained",
         title="WWE United States Championship"),
    dict(result="W", date="2023-04-01", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 39 Night 1", opponent="The Showcase field",
         stip="Men's WrestleMania Showcase fatal four-way tag", title=""),
    dict(result="L", date="2023-06-02", promo="WWE",
         event="SmackDown", opponent="LA Knight",
         stip="Singles. Money in the Bank qualifier", title=""),
    # ---- With Lashley, 2023-2024
    dict(result="L", date="2023-10-07", promo="WWE", type="tag",
         event="Fastlane", opponent="Rey Mysterio, Santos Escobar & Carlito",
         stip="Six-man, with Bobby Lashley", title=""),
    dict(result="L", date="2023-11-24", promo="WWE", type="tag",
         event="SmackDown", opponent="The Judgment Day",
         stip="Tag. Rhea Ripley interfered", title="Undisputed WWE Tag Team Championship"),
    dict(result="W", date="2024-04-07", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XL Night 2", opponent="The Final Testament",
         stip="Philadelphia Street Fight, with Bobby Lashley", title=""),
    dict(result="W", date="2024-04-19", promo="WWE", type="tag",
         event="SmackDown", opponent="Three other teams",
         stip="Fatal four-way for a title shot", title=""),
    dict(result="L", date="2024-05-03", promo="WWE", type="tag",
         event="SmackDown", opponent="A-Town Down Under",
         stip="Tag", title="WWE Tag Team Championship"),
    dict(result="NC", date="2024-11-15", promo="WWE", type="tag",
         event="SmackDown", opponent="Motor City Machine Guns",
         stip="Tag. Tommaso Ciampa attacked both teams", title="WWE Tag Team Championship"),
    # ---- 2025
    dict(result="W", date="2025-03-14", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="#DIY",
         stip="Tag. Second SmackDown-lineage reign", title="WWE Tag Team Championship"),
    dict(result="W", date="2025-04-25", promo="WWE", type="tag",
         event="SmackDown", opponent="#DIY & Motor City Machine Guns",
         stip="Tables, Ladders and Chairs, three teams. Retained", title="WWE Tag Team Championship"),
    dict(result="L", date="2025-07-11", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="The Wyatt Sick6 (Dexter Lumis & Joe Gacy)",
         stip="Tag. Ended a 119-day reign", title="WWE Tag Team Championship"),
    dict(result="L", date="2025-08-31", promo="WWE", type="tag",
         event="Clash in Paris", opponent="The Wyatt Sick6",
         stip="Tag. Rematch", title="WWE Tag Team Championship"),
    dict(result="L", date="2025-10-10", promo="WWE", type="tag",
         event="SmackDown", opponent="The Wyatt Sicks",
         stip="Tag. Last TV match before a six-month absence", title="WWE Tag Team Championship"),
    # ---- 2026
    dict(result="L", date="2026-05-23", promo="WWE", type="tag",
         event="Saturday Night's Main Event XLIV", opponent="Austin Theory & Logan Paul",
         stip="Tag. Bron Breakker and Paul Heyman interfered", title="World Tag Team Championship"),
    dict(result="W", date="2026-06-22", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Bron Breakker & Austin Theory",
         stip="Tag. Joe Hendry and Seth Rollins interfered", title="World Tag Team Championship"),
    dict(result="L", date="2026-07-06", promo="WWE", type="tag", landmark=True,
         event="Raw, Rosemont", opponent="The Vision (Bron Breakker & Austin Theory)",
         stip="Tag. Maxxine Dupri interfered; 14-day reign ended. Last documented match",
         title="World Tag Team Championship"),
]

DATA = dict(
    slug="montez-ford",
    name="Montez Ford",
    realname="Kenneth Crawford",
    epithet="Street Profit",
    hook="Record, Titles & The Street Profits",
    art="montez-ford",

    meta_desc=("Montez Ford: U.S. Marine with a perfect 300 fitness score, one half of The Street "
               "Profits, NXT, Raw, SmackDown, WWE and World tag team champion. Full sourced record, "
               "titles, Bianca Belair and his 2026 status."),
    og_desc=("Montez Ford: Marine Corps veteran, Tag Team Triple Crown winner with Angelo Dawkins, "
             "and married to Bianca Belair."),
    tw_desc="Montez Ford: Marine, Street Profit, five WWE tag title reigns. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2015",
    height_imp="6&#8242;1&#8243;",
    weight_lb="232",
    vitals_tagline="Street Profit",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/montez-ford"),
        dict(ic="TV", title="Love & WWE: Bianca & Montez", sub="Hulu reality series", tag="Watch",
             href="https://fightful.com/wrestling/bianca-belair-and-montez-ford-reality-show-premiere-hulu-february-2-2024"),
        dict(ic="2K", title="WWE 2K", sub="Playable since WWE 2K19", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="U.S. Marine Corps &middot; The Street Profits &middot; Tag Team Triple Crown &middot; five WWE tag title reigns",
    hero_tag="Chicago, Illinois &middot; <em>raised in Anson County, North Carolina &middot; NXT "
             "2015&ndash;2019, Raw and SmackDown 2019&ndash;present</em>",
    now_label="NOW",
    now_bold="WWE Raw, The Street Profits",
    now_tail=(" &middot; off TV since losing the World Tag Team Championship on July 6, 2026; "
              "his son was born August 4, 2026"),
    hstats=[
        dict(value="5",   x=True,  label="WWE Tag Title Reigns"),
        dict(value="300", x=False, label="Perfect Marine PFT"),
        dict(value="224", x=False, label="Day Raw Tag Reign"),
        dict(value="499", x=False, label="Days to Triple Crown"),
    ],
    ghost_link="From the Marine Corps fitness test to five WWE tag title reigns",
    vlabel="Est. 2015 &middot; Chicago, Illinois",
    mono="MF",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Montez Ford</b> was born Kenneth Crawford in Chicago on May 31, 1990, and grew up on "
        "the South Side and later in Anson County, North Carolina. He set high school records in "
        "the 200 and 400 meters. He joined the U.S. Marine Corps in September 2008 and served "
        "until 2012, then worked as a contractor for the Navy. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">300</span>'
        '<span class="pull-cap">a perfect score on the Marine Corps physical fitness test</span></span>'
        "WWE.com says he scored a perfect 300 on the Marine Corps physical fitness test. WWE "
        "announced his developmental signing on April 13, 2015.",

        "He started in NXT under his own name and teamed with Angelo Dawkins from his television "
        "debut on March 16, 2016. He became Montez Ford that December, and the pair came back as "
        "The Street Profits on August 9, 2017. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">88</span>'
        '<span class="pull-cap">days as NXT Tag Team Champions, June 1 to August 28, 2019</span></span>'
        "They won the Evolve tag titles in October 2018 and the vacant NXT Tag Team Championship "
        "in a ladder match at TakeOver: XXV on June 1, 2019. That reign lasted 88 days. Ford "
        "married Bianca Belair on June 23, 2018.",

        "One point gets blurred. The Street Profits hold four main-roster tag title reigns, not "
        "four different belts. WWE runs two lineages. The Raw title was renamed the World Tag Team "
        "Championship, and the SmackDown title was renamed the WWE Tag Team Championship in 2024. "
        "Ford and Dawkins have held each lineage twice: Raw in 2020 and as World champions in "
        "2026, SmackDown in 2020 and as WWE champions in 2025. Add the 2019 NXT title and that is "
        "five WWE reigns, or six tag titles counting Evolve.",

        "Called up to Raw in October 2019, they beat Seth Rollins and Murphy for the Raw Tag Team "
        "Championship on March 2, 2020 and defended it at WrestleMania 36 and SummerSlam. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2nd</span>'
        '<span class="pull-cap">team to complete the WWE Tag Team Triple Crown, and the fastest, in 499 days</span></span>'
        "On October 12, 2020 they traded those belts to The New Day for the SmackDown titles. That "
        "made them the second team to complete the WWE Tag Team Triple Crown, and the fastest, in 499 "
        "days. "
        "Ford's frog splash, From the Heavens, closed their double-team finish in those years.",

        "The middle years were near misses. They lost to The Usos at Money in the Bank and "
        "SummerSlam in 2022. Ford eliminated Bronson Reed and Damian Priest in the 2023 United States "
        "title Elimination Chamber, and the team won the WrestleMania 39 Showcase. Bobby Lashley recruited them in July 2023. "
        "As The Pride with Lashley and B-Fab, they won a Philadelphia Street Fight at WrestleMania "
        "XL. A heel turn in February 2025 brought the WWE Tag Team Championship on March 14. They "
        "held it 119 days before The Wyatt Sick6 took it on July 11.",

        "WWE kept them off TV from October 2025 to April 20, 2026, when they returned on Raw to "
        "back Seth Rollins. They beat Bron Breakker and Austin Theory for the World Tag Team "
        "Championship on June 22, 2026 and lost it back to The Vision 14 days later. Belair "
        "announced her pregnancy at WrestleMania 42, and their son was born on August 4, 2026. In "
        "October 2026 a sheriff's officer working security at the July 6 Raw filed a civil suit "
        "against Ford and WWE over the team's entrance that night. Those are allegations, and no "
        "court has ruled. As of November 9, 2026 he has not wrestled since July 6.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["WWE", "IND"],
        promo_labels={"WWE": "WWE &amp; NXT", "IND": "Evolve"},
        stats=[
            ("5&times;", "WWE tag title reigns"),
            ("1&times;", "NXT tag title"),
            ("2&times;", "Raw / World lineage"),
            ("2&times;", "SmackDown / WWE lineage"),
            ("224",      "Longest reign (days)"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row here is sourced in the research file, from the 2016 NXT debut to the "
              "July 6, 2026 Raw where the World tag titles changed hands. It is a documented subset, "
              "not a career count, and no career win&ndash;loss total is printed because none was "
              "verified. NXT matches are filed under WWE. Nearly every row is a tag match with "
              "Angelo Dawkins. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("6",   "Tag titles, Evolve included"),
            ("224", "Longest reign (days)"),
            ("499", "Days to the Triple Crown"),
            ("1",   "Tag partner, ever"),
        ],
        lead=("Every title below was won with Angelo Dawkins. WWE's two main-roster tag lineages "
              "were renamed in 2024, so each row names the belt as it was called on the night."),
        rows=[
            dict(ic="R", name="Raw Tag Team Championship / World Tag Team Championship", count="2",
                 sub="March 2, 2020, beat Seth Rollins and Murphy in a Last Chance match on Raw "
                     "&middot; <b>224 days</b>, traded to The New Day on October 12, 2020 &middot; "
                     "June 22, 2026, beat Bron Breakker and Austin Theory on Raw as the World Tag "
                     "Team Championship &middot; lost to The Vision on July 6, 2026 after 14 days"),
            dict(ic="SD", name="SmackDown Tag Team Championship / WWE Tag Team Championship", count="2",
                 sub="October 12, 2020, from The New Day in the title trade &middot; lost to Dolph "
                     "Ziggler and Robert Roode on January 8, 2021 after 88 days &middot; March 14, "
                     "2025, beat #DIY as the renamed WWE Tag Team Championship &middot; lost to The "
                     "Wyatt Sick6 on July 11, 2025 after <b>119 days</b>. See the "
                     '<a href="/titles/wwe-tag-team-championship/">WWE Tag Team Championship</a> '
                     "lineage"),
            dict(ic="N", name="NXT Tag Team Championship", count="1",
                 sub="June 1, 2019, fatal four-way ladder match at NXT TakeOver: XXV &middot; lost "
                     "to The Undisputed Era on the August 28, 2019 NXT after 88 days"),
            dict(ic="E", name="Evolve Tag Team Championship", count="1",
                 sub="October 28, 2018, beat The Doom Patrol at Evolve 114 &middot; lost to The "
                     "Unwanted at Evolve 123 on March 15, 2019"),
            dict(ic="3", name="WWE Tag Team Triple Crown", count="1",
                 sub="Completed October 12, 2020. WWE.com calls them the second team to do it and "
                     "the fastest; 499 days from the NXT title win"),
            dict(ic="&#9733;", name="Honors", count="&mdash;",
                 sub="WWE Year-End Award, Breakthrough Superstars of the Year, 2019 &middot; No. 5 "
                     "in the PWI Tag Team 50, 2020 &middot; two Slammy Awards &middot; "
                     "RK-Bro-nament winners, 2021"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="One partner for a decade, and one alliance with a former WWE Champion.",
        cards=[
            dict(era="NXT, Raw, SmackDown &middot; 2016&ndash;present",
                 name="The Street Profits",
                 members="Montez Ford, Angelo Dawkins; B-Fab 2024",
                 desc="Teamed from Ford's first TV match in March 2016 and named The Street Profits "
                      "in July 2017. Ford brings the aerial offense and Dawkins the power, in "
                      "WWE.com's words. Evolve, NXT, Raw, SmackDown, WWE and World tag champions."),
            dict(era="SmackDown &middot; 2023&ndash;2024",
                 name="The Pride",
                 members="Bobby Lashley, Montez Ford, Angelo Dawkins, B-Fab",
                 desc="Lashley recruited the team in July 2023. After a short heel run the group "
                      "became The Pride, beat The Final Testament in a Philadelphia Street Fight at "
                      "WrestleMania XL, and ended when Lashley left WWE on August 16, 2024."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names, one of them on records instead of rings.",
        cards=[
            dict(mono="KC", era="NXT &middot; 2015&ndash;2016", name="Kenneth Crawford",
                 desc="His real name, used from his first house-show battle royal on September 26, "
                      "2015 through his first year on NXT television."),
            dict(mono="MF", era="WWE &middot; 2016&ndash;present", name="Montez Ford",
                 desc="Named in December 2016. The fan-favorite Street Profit with the frog splash, "
                      "with heel turns in August 2023 and February 2025."),
            dict(mono="KT", era="Music &middot; 2022&ndash;", name="King Tez",
                 desc="His rap name. Mixtape LMTYO in 2022, then the albums God is Good and Happy "
                      "Birthday Tez in 2024."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Marines, the Performance Center, and ten years beside Angelo Dawkins.",
        rows=[
            dict(year="2008&ndash;12", title="U.S. Marine Corps",
                 desc="Enlists in September 2008 and scores a perfect 300 on the physical fitness "
                      "test, then works as a Navy contractor."),
            dict(year="2015", title="WWE signing",
                 desc="WWE announces his developmental deal on April 13. First match is an NXT "
                      "house-show battle royal on September 26."),
            dict(year="2016", title="TV debut beside Dawkins",
                 desc="Loses to The Hype Bros on the March 16 NXT, misses time with a May injury, "
                      "and becomes Montez Ford in December."),
            dict(year="2017", title="The Street Profits",
                 desc="Vignettes start July 12. They return as fan favorites and beat The Metro "
                      "Brothers on August 9."),
            dict(year="2018", title="Married; Evolve champions",
                 desc="Marries Bianca Belair on June 23 and wins the Evolve tag titles from The Doom "
                      "Patrol on October 28."),
            dict(year="2019", title="NXT champions, then Raw",
                 desc="Win the vacant NXT tag titles at TakeOver: XXV, hold them 88 days, and debut "
                      "on Raw on October 21."),
            dict(year="2020", title="Raw champions and the Triple Crown",
                 desc="Beat Rollins and Murphy on March 2, defend at WrestleMania 36, and trade for "
                      "the SmackDown titles on October 12."),
            dict(year="2021", title="Rib injury",
                 desc="Lose the SmackDown titles January 8. A partial rib fracture in June writes "
                      "Ford off TV for surgery."),
            dict(year="2022", title="The Usos series",
                 desc="Lose Undisputed title matches to The Usos at Money in the Bank and at "
                      "SummerSlam."),
            dict(year="2023", title="Chamber, Showcase, Lashley",
                 desc="Eliminates two men in the US title Chamber, wins the WrestleMania 39 "
                      "Showcase, and joins Bobby Lashley in July."),
            dict(year="2024", title="The Pride and Love & WWE",
                 desc="Love & WWE: Bianca & Montez premieres on Hulu February 2. The Pride wins at "
                      "WrestleMania XL on April 7."),
            dict(year="2025", title="WWE Tag Team Champions",
                 desc="Turn heel at the Royal Rumble, beat #DIY on March 14, lose to The Wyatt Sick6 "
                      "on July 11, then go off TV after October."),
            dict(year="2026", title="World champions; son born",
                 desc="Return April 20, win the World tag titles June 22, lose them July 6, and "
                      "welcome a son on August 4."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams his record keeps running into.",
        cards=[
            dict(name="The Usos",
                 desc="Four losses in ten months: Extreme Rules and a Street Fight in 2021, then "
                      "Undisputed title matches at Money in the Bank and SummerSlam in 2022, the "
                      "second with Jeff Jarrett refereeing."),
            dict(name="Seth Rollins",
                 desc="Rollins and Murphy were the 2020 opponents for the Raw titles, from Super "
                      "ShowDown to Elimination Chamber. In 2026 the Profits came back to stand with "
                      "Rollins against The Vision."),
            dict(name="Austin Theory",
                 desc="Lost to the Profits at WrestleMania 36, eliminated Ford from the 2023 "
                      "Chamber, beat them with A-Town Down Under in 2024, and traded the World tag "
                      "titles with them in 2026."),
            dict(name="Bron Breakker",
                 desc="Interfered at Saturday Night's Main Event in May 2026, lost the World tag "
                      "titles to the Profits on June 22, and won them back with Theory on July 6."),
            dict(name="#DIY",
                 desc="The 2025 SmackDown feud. The Profits took the WWE Tag Team Championship from "
                      "#DIY on March 14 and beat them again in April's three-team TLC match."),
            dict(name="The Wyatt Sicks",
                 desc="Dexter Lumis and Joe Gacy ended the 2025 reign on July 11 and won the "
                      "rematches at Clash in Paris and on the October 10 SmackDown."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="A reality series with his wife, three rap releases and eight WWE games.",
        rows=[
            dict(when="2024", title="Love & WWE: Bianca & Montez", kind="TV",
                 desc="Hulu reality series with Bianca Belair, announced November 1, 2023 and "
                      "premiered February 2, 2024."),
            dict(when="2022", title="LMTYO", kind="Music",
                 desc="Mixtape released as King Tez in February 2022."),
            dict(when="2024", title="God is Good", kind="Music",
                 desc="Album released February 3, 2024, with A. J. Francis on some tracks."),
            dict(when="2024", title="Happy Birthday Tez", kind="Music",
                 desc="Album released on his birthday, May 31, 2024."),
            dict(when="2018&ndash;", title="WWE games", kind="Game",
                 desc="Playable from WWE 2K19 onward, including 2K Battlegrounds and WWE 2K26."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("300", "Marine PFT score"),
            ("499", "Days to the Triple Crown"),
            ("5",   "WWE tag title names held"),
        ],
        rows=[
            dict(name="Perfect score on the Marine Corps fitness test",
                 sub="WWE.com: he accumulated a perfect 300 on the physical fitness test during his "
                     "2008 to 2012 enlistment."),
            dict(name="Second Tag Team Triple Crown, and the fastest",
                 sub="NXT, Raw and SmackDown tag titles completed on October 12, 2020, 499 days "
                     "after the NXT win."),
            dict(name="All five WWE tag title names",
                 sub="NXT, Raw, SmackDown, WWE and World Tag Team Championships, completed June 22, "
                     "2026. Reported by SEScoops as a first; not confirmed by a second source."),
            dict(name="Breakthrough Superstars of 2019",
                 sub="WWE Year-End Award with Angelo Dawkins, the year they won NXT gold and reached Raw."),
            dict(name="No. 5 in the PWI Tag Team 50",
                 sub="Pro Wrestling Illustrated's 2020 ranking, the year of the Raw title reign."),
        ],
        footnote="The five-names claim counts title names, not separate lineages. Raw and World share "
                 "one lineage, SmackDown and WWE share another.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Montez Ford biography", href="https://en.wikipedia.org/wiki/Montez_Ford"),
        dict(k="Wikipedia", v="The Street Profits", href="https://en.wikipedia.org/wiki/The_Street_Profits"),
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/montez-ford"),
        dict(k="Ringside News", v="The October 12, 2020 title trade",
             href="https://www.ringsidenews.com/2020/10/12/wwe-trades-tag-team-titles-on-raw-due-to-wwe-draft/"),
        dict(k="Fox News", v="World Tag Team title win, June 22, 2026",
             href="https://www.foxnews.com/sports/street-profits-win-world-tag-team-championship-help-seth-rollins-monday-night-raw"),
        dict(k="WWE.com", v="Birth of their son, August 2026",
             href="https://www.wwe.com/article/bianca-belair-and-montez-ford-announce-the-birth-of-their-son"),
        dict(k="Chicago Sun-Times", v="October 2026 civil suit",
             href="https://chicago.suntimes.com/news/2026/10/15/cook-county-sheriffs-officer-sues-wwe-wrestler-for-unwanted-lap-dance-during-live-show"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/montez-ford.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Montez Ford still wrestling in 2026?",
            a="He is still with WWE on Raw, but he has not wrestled since <b>July 6, 2026</b>, when "
              "The Street Profits lost the World Tag Team Championship to The Vision. His son was born "
              "on August 4, 2026. WrestleVotes reported in October that the time away is mostly "
              "family time. No return date has been announced as of November 9, 2026.",
            q_ld="Is Montez Ford still wrestling in 2026?",
            a_ld="Montez Ford is still with WWE on the Raw brand as of November 9, 2026, but his last "
                 "documented match was on July 6, 2026, when The Street Profits lost the World Tag "
                 "Team Championship to The Vision. His son with Bianca Belair was born on August 4, "
                 "2026, and no return date has been announced."),
        dict(
            q="Was Montez Ford in the military?",
            a="Yes. He served in the <b>U.S. Marine Corps</b> from September 2008 to 2012 and then "
              "worked as a contractor for the U.S. Navy. WWE.com says he scored a perfect 300 on the "
              "Marine physical fitness test.",
            q_ld="Was Montez Ford in the military?",
            a_ld="Yes. Montez Ford served in the U.S. Marine Corps from September 2008 to 2012, where "
                 "he scored a perfect 300 on the physical fitness test, and later worked as a U.S. "
                 "Navy contractor before signing with WWE in 2015."),
        dict(
            q="Who is Montez Ford married to?",
            a='<a href="/wrestlers/bianca-belair/">Bianca Belair</a>. They announced their '
              "engagement on June 9, 2017 and married on June 23, 2018. Their son was born on August "
              "4, 2026.",
            q_ld="Who is Montez Ford married to?",
            a_ld="Montez Ford is married to WWE wrestler Bianca Belair. They married on June 23, "
                 "2018, and their son was born on August 4, 2026."),
        dict(
            q="What is Montez Ford's real name?",
            a="<b>Kenneth Crawford</b>. He was billed under that name in NXT until December 2016, "
              "when he became Montez Ford. He records music as King Tez.",
            q_ld="What is Montez Ford's real name?",
            a_ld="Montez Ford's real name is Kenneth Crawford. He wrestled under that name in NXT "
                 "until December 2016 and records music as King Tez."),
        dict(
            q="How many tag team titles have The Street Profits won?",
            a="Six with Evolve, five in WWE. That is one NXT Tag Team Championship, two reigns in "
              "the Raw / World lineage (2020 and 2026) and two in the SmackDown / WWE lineage (2020 "
              "and 2025). The four main-roster reigns are what WWE means by four-time tag champions.",
            q_ld="How many tag team titles have The Street Profits won?",
            a_ld="Montez Ford and Angelo Dawkins have won five WWE tag team title reigns: the NXT Tag "
                 "Team Championship in 2019, the Raw Tag Team Championship in 2020, the SmackDown Tag "
                 "Team Championship in 2020, the WWE Tag Team Championship in 2025 and the World Tag "
                 "Team Championship in 2026. They also held the Evolve Tag Team Championship."),
        dict(
            q="Are The Street Profits Triple Crown tag team champions?",
            a="Yes. The October 12, 2020 title trade with The New Day gave them the SmackDown "
              "titles after the NXT and Raw belts. WWE.com calls them the second team to earn Triple "
              "Crown status and the fastest. It took 499 days from the NXT title win.",
            q_ld="Are The Street Profits Triple Crown tag team champions?",
            a_ld="Yes. The Street Profits completed the WWE Tag Team Triple Crown on October 12, "
                 "2020 by adding the SmackDown Tag Team Championship to the NXT and Raw titles. They "
                 "were the second team to do it and the fastest, in 499 days."),
        dict(
            q="What is Montez Ford's finishing move?",
            a="His signature is a <b>frog splash</b> called From the Heavens, which closed the "
              "team's double-team finish before 2023. Since September 2023 the team has used "
              "Revelation, which combines Dawkins' Sky High with a neckbreaker.",
            q_ld="What is Montez Ford's finishing move?",
            a_ld="Montez Ford's signature move is a frog splash called From the Heavens. Since "
                 "September 2023 The Street Profits have finished matches with Revelation, a "
                 "combination of Angelo Dawkins' Sky High and a neckbreaker."),
        dict(
            q="Did Montez Ford wrestle at WrestleMania?",
            a="Four times through 2024. He retained the Raw tag titles at WrestleMania 36, lost a "
              "triple threat to RK-Bro at WrestleMania 38, won the Showcase tag match at WrestleMania "
              "39, and won a Philadelphia Street Fight with Bobby Lashley at WrestleMania XL.",
            q_ld="Did Montez Ford wrestle at WrestleMania?",
            a_ld="Yes. Montez Ford retained the Raw Tag Team Championship at WrestleMania 36, lost a "
                 "triple threat tag match at WrestleMania 38, won the men's Showcase tag match at "
                 "WrestleMania 39, and won a Philadelphia Street Fight with Bobby Lashley at "
                 "WrestleMania XL."),
        dict(
            q="What was Love &amp; WWE: Bianca &amp; Montez?",
            a="A Hulu reality series following Ford and Belair, announced November 1, 2023 and "
              "premiered February 2, 2024.",
            q_ld="What was Love & WWE: Bianca & Montez?",
            a_ld="Love & WWE: Bianca & Montez is a Hulu reality series about Montez Ford and Bianca "
                 "Belair that premiered on February 2, 2024."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Kenneth Crawford"),
        dict(label="Born", value="May 31, 1990", sub="Chicago, Illinois &middot; age 36"),
        dict(label="Raised", value="Chicago and Anson County, North Carolina"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm &middot; WWE.com billing"),
        dict(label="Weight", value="232 lb", sub="105 kg &middot; WWE.com billing"),
        dict(label="Military", value="U.S. Marine Corps, 2008&ndash;2012",
             sub="Perfect 300 PFT score"),
        dict(label="Debut", value="September 26, 2015", sub="NXT house show battle royal"),
        dict(label="Partner", value="Angelo Dawkins", sub="The Street Profits, since 2016"),
        dict(label="Spouse", value="Bianca Belair", sub="Married June 23, 2018"),
        dict(label="Last match", value="July 6, 2026",
             sub="L, World Tag Team title, Raw, Rosemont"),
        dict(label="Signature", value="Frog splash", sub="From the Heavens"),
        dict(label="Also known as", value="King Tez"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1990-05-31",
    bornplace="Chicago, Illinois, USA",
    nationality="United States",
    height_cm=185,
    weight_kg=105,
    ld=dict(
        alternateName=["Kenneth Crawford", "King Tez"],
        award=["NXT Tag Team Championship (1 reign, 2019, with Angelo Dawkins)",
               "Raw / World Tag Team Championship (2 reigns, 2020 and 2026, with Angelo Dawkins)",
               "SmackDown / WWE Tag Team Championship (2 reigns, 2020-2021 and 2025, with Angelo Dawkins)",
               "Evolve Tag Team Championship (1 reign, 2018-2019)",
               "WWE Tag Team Triple Crown (2020)",
               "WWE Year-End Award, Breakthrough Superstars of the Year (2019)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "WWE", "Hip hop music"],
        description="Montez Ford is an American professional wrestler and U.S. Marine Corps "
                    "veteran signed to WWE. With Angelo Dawkins as The Street Profits he has won "
                    "the NXT, Raw, SmackDown, WWE and World Tag Team Championships and the WWE Tag "
                    "Team Triple Crown. He is married to Bianca Belair.",
        sameAs=["https://en.wikipedia.org/wiki/Montez_Ford",
                "https://www.wwe.com/superstars/montez-ford"],
    ),
)
