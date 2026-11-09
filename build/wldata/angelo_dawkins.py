# -*- coding: utf-8 -*-
"""Angelo Dawkins - dossier data.

Compiled November 9, 2026, FROM data/angelo-dawkins.md (every claim is sourced
there). New page: no earlier Wrestle Lore page existed to harvest.

Status was searched, not recalled: as of 2026-11-09 he is under WWE contract on
Raw but has been off television since the July 6, 2026 Raw, where he and Montez
Ford lost the World Tag Team Championship back to The Vision. Last Word on Pro
Wrestling (November 4, 2026) reports the team was granted time off for family
reasons and that no return date is known (single source, flagged in the .md).

Sections and deliberate omissions:
  * Slot 5 is "factions": The Street Profits and The Pride. No tag-team page
    exists for The Street Profits on disk, so none is linked.
  * Signature cards carry a dash, not a rating: no star rating was verified for
    any of his matches (Kofi Kingston pattern).
  * Slot 10 is "feats": the Tag Team Triple Crown, the 2019 Breakthrough award,
    the PWI ranking and the tag-reign tally.
  * No walk-out theme band: no entrance-theme credit was verified.
  * No finisher row in the tape: no opened source listed his moves.
  * No x_url / ig_url: WWE.com lists @ANGELODAWKINS and adawks_cog, but no
    direct check of the accounts was made this pass, so the bar stays empty.
  * His school is not named. Sources say he was a college football, wrestling
    and track athlete but none opened names the college or his high school.
  * The brief named him "Gary Dawkins"; every opened source says Gary Gordon.
  * Montez Ford is a plain name: /wrestlers/montez-ford/ did not exist on disk
    when this module was written. The generator auto-links him once it does.
  * No career win-loss total: none verified. record.total is the honest row count.
"""

# ----------------------------------------------------------------- record rows
# NXT and WWE main-roster matches are filed under WWE (NXT is WWE's brand; the
# stylesheet has no NXT chip). Evolve matches are filed under IND.
ROWS = [
    # ---- NXT, singles and early teams (2012-2017)
    dict(result="L", date="2012-12-20", promo="WWE", landmark=True,
         event="NXT house show", opponent="Sawyer Fulton",
         stip="Singles. In-ring debut, two months after signing", title=""),
    dict(result="L", date="2013-06-19", promo="WWE", landmark=True,
         event="NXT", opponent="Sami Zayn",
         stip="Singles. NXT television debut", title=""),
    dict(result="L", date="2015-08-28", promo="WWE", type="tag",
         event="NXT", opponent="Enzo Amore & Colin Cassady",
         stip="Dusty Rhodes Tag Team Classic, with Sawyer Fulton", title=""),
    dict(result="L", date="2016-03-16", promo="WWE", type="tag", landmark=True,
         event="NXT", opponent="The Hype Bros",
         stip="Tag, with Kenneth Crawford, later Montez Ford. First match as a team", title=""),
    dict(result="W", date="2017-08-09", promo="WWE", type="tag",
         event="NXT", opponent="The Metro Brothers",
         stip="Tag. First match billed as The Street Profits", title=""),
    dict(result="L", date="2018-01-17", promo="WWE", type="tag",
         event="NXT", opponent="The Authors of Pain",
         stip="Tag. First loss as The Street Profits; cost them a title shot", title=""),
    # ---- Evolve (2018-2019)
    dict(result="W", date="2018-10-28", promo="IND", type="tag", landmark=True,
         event="Evolve 114", opponent="The Doom Patrol",
         stip="Tag, with Montez Ford", title="Evolve Tag Team Championship"),
    dict(result="L", date="2019-03-15", promo="IND", type="tag",
         event="Evolve 123", opponent="The Unwanted",
         stip="Tag. Lost the Evolve titles", title="Evolve Tag Team Championship"),
    dict(result="W", date="2019-03-16", promo="IND", type="tag",
         event="Evolve 124", opponent="The Unwanted",
         stip="Six-man, with Ford and Velveteen Dream. Last Evolve appearance", title=""),
    # ---- NXT tag champions (2019)
    dict(result="W", date="2019-06-01", promo="WWE", type="tag", landmark=True,
         event="NXT TakeOver: XXV", opponent="Oney Lorcan & Danny Burch, The Forgotten Sons & The Undisputed Era",
         stip="Four-way ladder match", title="NXT Tag Team Championship"),
    dict(result="W", date="2019-07-10", promo="WWE", type="tag",
         event="NXT", opponent="Oney Lorcan & Danny Burch",
         stip="Tag. Title defense", title="NXT Tag Team Championship"),
    dict(result="W", date="2019-08-10", promo="WWE", type="tag",
         event="NXT TakeOver: Toronto", opponent="The Undisputed Era",
         stip="Tag. Title defense", title="NXT Tag Team Championship"),
    dict(result="L", date="2019-08-28", promo="WWE", type="tag",
         event="NXT", opponent="The Undisputed Era",
         stip="Tag. Aired August 28, taped earlier; ended an 88-day reign",
         title="NXT Tag Team Championship"),
    # ---- Raw (2019-2020)
    dict(result="W", date="2019-10-21", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Luke Gallows & Karl Anderson",
         stip="Tag. Main-roster debut", title=""),
    dict(result="W", date="2019-12-01", promo="WWE", type="tag",
         event="Starrcade", opponent="Luke Gallows & Karl Anderson",
         stip="Tag. Ric Flair in their corner", title=""),
    dict(result="L", date="2020-02-27", promo="WWE", type="tag",
         event="Super ShowDown", opponent="Seth Rollins & Murphy",
         stip="Tag. Title challenge", title="Raw Tag Team Championship"),
    dict(result="W", date="2020-03-02", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Seth Rollins & Murphy",
         stip="Last Chance match. Kevin Owens helped", title="Raw Tag Team Championship"),
    dict(result="W", date="2020-03-08", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="Seth Rollins & Murphy",
         stip="Tag. Title defense", title="Raw Tag Team Championship"),
    dict(result="W", date="2020-04-05", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 36 Night 2", opponent="Angel Garza & Austin Theory",
         stip="Tag. First WrestleMania match", title="Raw Tag Team Championship"),
    dict(result="W", date="2020-06-22", promo="WWE", type="tag",
         event="Raw", opponent="The Viking Raiders",
         stip="Tag. Title defense", title="Raw Tag Team Championship"),
    dict(result="W", date="2020-08-23", promo="WWE", type="tag",
         event="SummerSlam", opponent="Andrade & Angel Garza",
         stip="Tag. Title defense", title="Raw Tag Team Championship"),
    dict(result="W", date="2020-09-27", promo="WWE", type="tag",
         event="Clash of Champions", opponent="Andrade & Angel Garza",
         stip="Tag. Title defense", title="Raw Tag Team Championship"),
    # ---- SmackDown (2020-2021)
    dict(result="W", date="2020-12-18", promo="WWE", type="tag",
         event="SmackDown", opponent="Dolph Ziggler & Robert Roode",
         stip="Tag. Title defense", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2021-01-08", promo="WWE", type="tag",
         event="SmackDown", opponent="Dolph Ziggler & Robert Roode",
         stip="Tag. Ended an 88-day reign", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2021-09-26", promo="WWE", type="tag",
         event="Extreme Rules", opponent="The Usos",
         stip="Tag. Title challenge", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2021-10-15", promo="WWE", type="tag",
         event="SmackDown", opponent="The Usos",
         stip="Street Fight", title="SmackDown Tag Team Championship"),
    # ---- Raw again (2022-2023)
    dict(result="L", date="2022-01-01", promo="WWE", type="tag",
         event="Day 1", opponent="RK-Bro",
         stip="Tag. Title challenge", title="Raw Tag Team Championship"),
    dict(result="L", date="2022-01-29", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2022 Rumble field",
         stip="Entered at No. 10", title=""),
    dict(result="L", date="2022-04-03", promo="WWE", type="tag",
         event="WrestleMania 38 Night 2", opponent="Alpha Academy & the champions",
         stip="Triple threat tag", title="Raw Tag Team Championship"),
    dict(result="W", date="2022-06-20", promo="WWE", landmark=True,
         event="Raw", opponent="Jey Uso",
         stip="Singles. Beat one half of the tag champions", title=""),
    dict(result="L", date="2022-07-02", promo="WWE", type="tag",
         event="Money in the Bank", opponent="The Usos",
         stip="Tag. Title challenge", title="Undisputed WWE Tag Team Championship"),
    dict(result="W", date="2022-07-15", promo="WWE",
         event="SmackDown", opponent="Jey Uso",
         stip="Singles rematch", title=""),
    dict(result="L", date="2022-07-30", promo="WWE", type="tag", landmark=True,
         event="SummerSlam", opponent="The Usos",
         stip="Tag. Jeff Jarrett special guest referee", title="Undisputed WWE Tag Team Championship"),
    dict(result="W", date="2022-09-03", promo="WWE", type="tag",
         event="Clash at the Castle (pre-show)", opponent="Alpha Academy & Austin Theory",
         stip="Six-man, with Ford and Madcap Moss", title=""),
    dict(result="W", date="2023-04-01", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 39", opponent="Braun Strowman & Ricochet, The Viking Raiders and a fourth team",
         stip="Men's WrestleMania Showcase fatal four-way. Night disputed in sources",
         title=""),
    # ---- The Pride (2023-2024)
    dict(result="L", date="2023-10-07", promo="WWE", type="tag",
         event="Fastlane", opponent="Latino World Order",
         stip="Six-man, with Ford and Bobby Lashley", title=""),
    dict(result="L", date="2023-11-24", promo="WWE", type="tag",
         event="SmackDown", opponent="The Judgment Day",
         stip="Tag. Rhea Ripley interfered", title="Undisputed WWE Tag Team Championship"),
    dict(result="W", date="2024-04-07", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XL Night 2", opponent="The Final Testament",
         stip="Philadelphia Street Fight, with Ford and Bobby Lashley", title=""),
    dict(result="W", date="2024-04-19", promo="WWE", type="tag",
         event="SmackDown", opponent="Fatal four-way field",
         stip="Fatal four-way tag. Earned a title shot", title=""),
    dict(result="L", date="2024-05-03", promo="WWE", type="tag",
         event="SmackDown", opponent="A-Town Down Under",
         stip="Tag. Title challenge", title="WWE Tag Team Championship"),
    dict(result="L", date="2024-05-10", promo="WWE",
         event="SmackDown", opponent="Tama Tonga",
         stip="Singles. King of the Ring, replacing Bobby Lashley", title="King of the Ring"),
    dict(result="NC", date="2024-11-15", promo="WWE", type="tag",
         event="SmackDown", opponent="Motor City Machine Guns",
         stip="Tag. Tommaso Ciampa attacked both teams", title=""),
    # ---- WWE tag champions again (2025)
    dict(result="W", date="2025-03-14", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="#DIY",
         stip="Tag. Second WWE Tag Team title reign", title="WWE Tag Team Championship"),
    dict(result="W", date="2025-04-25", promo="WWE", type="tag",
         event="SmackDown", opponent="#DIY & Motor City Machine Guns",
         stip="Tables, ladders and chairs, three teams", title="WWE Tag Team Championship"),
    dict(result="L", date="2025-07-11", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="The Wyatt Sicks",
         stip="Tag, vs Dexter Lumis & Joe Gacy. Ended a 119-day reign", title="WWE Tag Team Championship"),
    dict(result="L", date="2025-08-31", promo="WWE", type="tag",
         event="Clash in Paris", opponent="The Wyatt Sicks",
         stip="Tag. Rematch", title="WWE Tag Team Championship"),
    dict(result="L", date="2025-10-10", promo="WWE", type="tag",
         event="SmackDown", opponent="The Wyatt Sicks",
         stip="Tag. Last televised match before a six-month break", title="WWE Tag Team Championship"),
    dict(result="W", date="2025-10-24", promo="WWE", type="tag",
         event="Main Event", opponent="Los Garza",
         stip="Tag. Last match before the hiatus", title=""),
    # ---- Raw, 2026
    dict(result="L", date="2026-05-23", promo="WWE", type="tag",
         event="Saturday Night's Main Event XLIV", opponent="Austin Theory & Logan Paul",
         stip="Tag. Bron Breakker and Paul Heyman interfered", title="World Tag Team Championship"),
    dict(result="W", date="2026-06-22", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Bron Breakker & Austin Theory",
         stip="Tag. Joe Hendry and Seth Rollins interfered", title="World Tag Team Championship"),
    dict(result="L", date="2026-07-06", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Bron Breakker & Austin Theory",
         stip="Tag. Maxxine Dupri interfered; ended a 14-day reign. Last match found",
         title="World Tag Team Championship"),
]

_FAQ = [
    ("Is Angelo Dawkins still in WWE in 2026?",
     "Yes. As of November 9, 2026 he is under WWE contract on Raw, but he has not been on "
     "television since <b>July 6, 2026</b>, when he and Montez Ford lost the World Tag Team "
     "Championship back to The Vision. A November 4 report says WWE gave the team time off for "
     "family reasons. No return date has been reported.",
     "Yes. As of November 9, 2026, Angelo Dawkins is under WWE contract on the Raw brand. He has "
     "been off television since the July 6, 2026 Raw, where he and Montez Ford lost the World Tag "
     "Team Championship to The Vision. A November 4, 2026 report said WWE granted the team time "
     "off for family reasons, and no return date had been reported."),
    ("What is Angelo Dawkins' real name?",
     "<b>Gary Gordon</b>. He was born on July 24, 1990 in Fairfield, Ohio, north of Cincinnati, "
     "and WWE lists Cincinnati as his hometown. You may see Gary Dawkins online. No source we "
     "checked supports it.",
     "Angelo Dawkins' real name is Gary Gordon. He was born on July 24, 1990 in Fairfield, Ohio, "
     "and WWE lists his hometown as Cincinnati, Ohio."),
    ("Did Angelo Dawkins wrestle before WWE?",
     "Yes, as an amateur. He was a college athlete in football, wrestling and track, and came to "
     "WWE through collegiate wrestling. Gerald Brisco recruited him. Dawkins said he first thought "
     "people were joking when they told him Brisco wanted to talk. He signed a developmental deal "
     "in October 2012 and learned pro wrestling at the Performance Center.",
     "Yes. Angelo Dawkins was a college athlete in football, wrestling and track. WWE scout Gerald "
     "Brisco recruited him, and he signed a WWE developmental contract in October 2012 before "
     "training at the WWE Performance Center."),
    ("When did Angelo Dawkins debut in NXT?",
     "His first match was at an NXT house show on <b>December 20, 2012</b>, a loss to Sawyer "
     "Fulton. His NXT television debut came on June 19, 2013, a loss to Sami Zayn.",
     "Angelo Dawkins wrestled his first match at an NXT house show on December 20, 2012, losing "
     "to Sawyer Fulton. His NXT television debut was on June 19, 2013, against Sami Zayn."),
    ("How many tag team titles have The Street Profits won?",
     "Five reigns in WWE: the NXT Tag Team Championship once (2019), the Raw title, now called "
     "the World Tag Team Championship, twice (2020 and 2026), and the SmackDown title, now the WWE "
     "Tag Team Championship, twice (2020&ndash;21 and 2025). They also held the Evolve Tag Team "
     "Championship from October 2018 to March 2019.",
     "The Street Profits, Angelo Dawkins and Montez Ford, have five tag team title reigns in WWE: "
     "one NXT Tag Team Championship (2019), two World Tag Team Championships, formerly the Raw "
     "Tag Team Championship (2020 and 2026), and two WWE Tag Team Championships, formerly the "
     "SmackDown Tag Team Championship (2020-2021 and 2025). They also held the Evolve Tag Team "
     "Championship in 2018 and 2019."),
    ("How did The Street Profits win the WWE Tag Team Championship in 2025?",
     "They beat #DIY on SmackDown on <b>March 14, 2025</b>, after a heel turn that started with "
     "attacks on the Motor City Machine Guns. They kept the belts in a three-team tables, ladders "
     "and chairs match on April 25 and lost them to The Wyatt Sicks on July 11, after 119 days.",
     "The Street Profits won the WWE Tag Team Championship by beating #DIY on SmackDown on March "
     "14, 2025. They retained in a tables, ladders and chairs match on April 25, 2025 and lost the "
     "titles to The Wyatt Sicks on July 11, 2025, after 119 days."),
    ("What happened with The Street Profits and The Vision in 2026?",
     "They returned on April 20, 2026 after six months away to help Seth Rollins against The "
     "Vision. They lost a title match to Austin Theory and Logan Paul at Saturday Night's Main "
     "Event on May 23, beat Bron Breakker and Theory for the World Tag Team Championship on June "
     "22, and lost it back to them on July 6 after Maxxine Dupri interfered.",
     "Angelo Dawkins and Montez Ford returned to WWE Raw on April 20, 2026 and feuded with The "
     "Vision. They lost to Austin Theory and Logan Paul at Saturday Night's Main Event on May 23, "
     "2026, won the World Tag Team Championship from Bron Breakker and Austin Theory on June 22, "
     "2026, and lost it back on July 6, 2026 after Maxxine Dupri interfered."),
    ("Are The Street Profits Tag Team Triple Crown champions?",
     "Yes. When they traded the Raw titles to The New Day for the SmackDown titles in the October "
     "2020 draft, they became the <b>second</b> team to complete WWE's Tag Team Triple Crown: "
     "NXT, Raw and SmackDown.",
     "Yes. Angelo Dawkins and Montez Ford became the second WWE Tag Team Triple Crown champions in "
     "October 2020, when they traded the Raw Tag Team Championship to The New Day for the "
     "SmackDown Tag Team Championship, adding to their 2019 NXT Tag Team Championship."),
    ("Has Angelo Dawkins won any singles matches of note?",
     "Yes. He beat Jey Uso in singles twice in 2022, on Raw on June 20 and on SmackDown on July "
     "15, while The Usos held the tag titles. In May 2024 he replaced Bobby Lashley in the King of "
     "the Ring tournament and lost to Tama Tonga. He has never held a singles title.",
     "Angelo Dawkins beat Jey Uso in singles matches on Raw on June 20, 2022 and on SmackDown on "
     "July 15, 2022. He replaced Bobby Lashley in the 2024 King of the Ring tournament and lost to "
     "Tama Tonga on May 10, 2024. He has not held a singles championship."),
    ("What was The Pride?",
     "Bobby Lashley's group with The Street Profits and B-Fab. It formed as a heel act in August "
     "2023, turned face after a loss to The Judgment Day in November, and won the Philadelphia "
     "Street Fight against The Final Testament at WrestleMania XL. It ended when Lashley left WWE "
     "in August 2024.",
     "The Pride was a WWE group of Bobby Lashley, The Street Profits and B-Fab, formed in August "
     "2023. It won a Philadelphia Street Fight against The Final Testament at WrestleMania XL on "
     "April 7, 2024 and quietly ended when Lashley left WWE on August 16, 2024."),
]

DATA = dict(
    slug="angelo-dawkins",
    name="Angelo Dawkins",
    realname="Gary Gordon",
    epithet="The Street Profits",
    hook="Record, Titles & The Street Profits",
    art="angelo-dawkins",

    meta_desc=("Angelo Dawkins: Cincinnati-area college athlete, NXT since 2012, and one half of The "
               "Street Profits with Montez Ford. Five WWE tag reigns, the 2025 and 2026 runs, and "
               "his status as of November 2026."),
    og_desc=("The Street Profits' Angelo Dawkins: NXT, Raw, SmackDown and World tag gold with Montez "
             "Ford, the second Tag Team Triple Crown team, and the 2026 Vision feud."),
    tw_desc="Angelo Dawkins: five WWE tag reigns with Montez Ford. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2012",
    height_imp="6&#8242;5&#8243;",
    weight_lb="260",
    world_titles="0",
    vitals_tagline="Street Profits",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE Superstar Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/angelo-dawkins"),
        dict(ic="2K", title="WWE 2K", sub="Playable since WWE 2K19", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="College football, wrestling and track &middot; NXT since 2012 &middot; five WWE tag reigns with Montez Ford",
    hero_tag="Fairfield, Ohio &middot; <em>billed from Cincinnati &middot; NXT 2012&ndash;2019, "
             "Raw and SmackDown 2019&ndash;present</em>",
    now_label="NOW",
    now_bold="WWE Raw, off TV since July 2026",
    now_tail=(" &middot; lost the World Tag Team Championship back to The Vision on July 6, 2026; "
              "a November report says WWE gave the team time off for family reasons"),
    hstats=[
        dict(value="5",   x=True,  label="WWE Tag Reigns"),
        dict(value="119", x=False, label="Day 2025 Tag Reign"),
        dict(value="2nd", x=False, label="Tag Triple Crown Team"),
        dict(value="2012", x=False, label="Signed With WWE"),
    ],
    ghost_link="From a Cincinnati college wrestling room to five WWE tag titles",
    vlabel="Est. 2012 &middot; Fairfield, Ohio",
    mono="AD",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Angelo Dawkins</b> is one half of The Street Profits. He was born Gary Gordon on "
        "July 24, 1990 in Fairfield, Ohio, just north of Cincinnati, and WWE bills him from "
        "Cincinnati at 6 feet 5 and 260 pounds. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5</span>'
        '<span class="pull-cap">WWE tag team title reigns with Montez Ford, 2019&ndash;2026</span></span>'
        "He played football, wrestled and ran track in college, and he came to the business through "
        "the wrestling room. Gerald Brisco recruited him. Dawkins said he thought people were "
        "joking when they told him Brisco wanted a word. He signed a developmental deal in October "
        "2012.",

        "Two details about his background get garbled online. His real name is Gary Gordon, not "
        "Gary Dawkins. And no source we could check names his college or high school, so this page "
        "does not either. What is documented is the sport: collegiate wrestling, about three years "
        "of it before Montez Ford had started.",

        "The NXT years were slow. He debuted at a house show on December 20, 2012 with a loss to "
        "Sawyer Fulton and reached NXT television on June 19, 2013 against Sami Zayn. He teamed with "
        "Fulton in the 2015 Dusty Rhodes Tag Team Classic. On March 16, 2016 he first teamed with "
        "Kenneth Crawford, who became Montez Ford. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2017</span>'
        '<span class="pull-cap">the year the name The Street Profits first aired, in July vignettes</span></span>'
        "Vignettes for The Street Profits began in July 2017, and they won the Evolve Tag Team "
        "Championship in October 2018 before taking the NXT titles in a four-way ladder match at "
        "TakeOver: XXV on June 1, 2019.",

        "The main roster moved fast. Drafted to Raw in October 2019, they won the Raw Tag Team "
        "Championship from Seth Rollins and Murphy on March 2, 2020 and defended it at WrestleMania "
        "36, SummerSlam and Clash of Champions. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2nd</span>'
        '<span class="pull-cap">team to complete the WWE Tag Team Triple Crown, October 2020</span></span>'
        "In the October 2020 draft they traded those belts to The New Day for the SmackDown titles, "
        "which made them the second Tag Team Triple Crown team. They also won the 2019 Year-End "
        "Award for Breakthrough Superstars.",

        "Dawkins has a few singles marks. He beat Jey Uso twice in 2022 while The Usos held the "
        "tag titles, then lost Money in the Bank and SummerSlam title matches to them that summer. "
        "In 2023 Bobby Lashley pulled the team into The Pride, and the group won the Philadelphia "
        "Street Fight at WrestleMania XL. Dawkins filled Lashley's spot in the 2024 King of the Ring "
        "and lost to Tama Tonga.",

        "The latest run started with a heel turn. They beat #DIY for the WWE Tag Team Championship "
        "on March 14, 2025 and held it 119 days until The Wyatt Sicks took it on July 11. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">14</span>'
        '<span class="pull-cap">days as World Tag Team Champions, June 22 to July 6, 2026</span></span>'
        "After six months off TV they returned on April 20, 2026 to fight The Vision, won the World "
        "Tag Team Championship from Bron Breakker and Austin Theory on June 22, and lost it back on "
        "July 6. As of November 9, 2026 Dawkins is under WWE contract but off television, and a "
        "November 4 report says the team was given time off for family reasons.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["WWE", "IND"],
        promo_labels={"WWE": "WWE &amp; NXT", "IND": "Evolve"},
        stats=[
            ("5&times;", "WWE tag reigns"),
            ("1&times;", "NXT tag title"),
            ("119",      "Day 2025 reign"),
            ("2&times;", "Singles wins over Jey Uso"),
            ("1&times;", "Evolve tag title"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row here is sourced in the research file, from the December 2012 house-show "
              "debut to the July 6, 2026 title loss on Raw. It is a documented subset, not a career "
              "count, and no career win&ndash;loss total is printed because none was verified. NXT "
              "matches are filed under WWE. Most rows are tag matches with Montez Ford. Turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("Six nights the team turns on. No Wrestling Observer rating was verified for any "
                    "of them, so none is quoted."),
    signature=[
        dict(rating="&mdash;", event="NXT TakeOver: XXV", opponent="Lorcan & Burch, The Forgotten Sons & The Undisputed Era",
             stip="Four-way ladder match for the NXT tag titles"),
        dict(rating="&mdash;", event="Raw, March 2, 2020", opponent="Seth Rollins & Murphy",
             stip="Last Chance match for the Raw tag titles"),
        dict(rating="&mdash;", event="SummerSlam 2022", opponent="The Usos",
             stip="Undisputed tag titles, Jeff Jarrett refereeing"),
        dict(rating="&mdash;", event="WrestleMania XL", opponent="The Final Testament",
             stip="Philadelphia Street Fight with Bobby Lashley"),
        dict(rating="&mdash;", event="SmackDown, April 25, 2025", opponent="#DIY & Motor City Machine Guns",
             stip="Tables, ladders and chairs for the WWE tag titles"),
        dict(rating="&mdash;", event="Raw, June 22, 2026", opponent="Bron Breakker & Austin Theory",
             stip="The World Tag Team Championship win"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("5",   "WWE tag reigns"),
            ("119", "Longest verified reign (days)"),
            ("3",   "Brands with tag gold"),
            ("0",   "Singles titles"),
        ],
        lead=("Every championship came with Montez Ford. Raw's tag belt is now called the World Tag "
              "Team Championship and SmackDown's is the WWE Tag Team Championship; the rows use the "
              "current names and say what each was called at the time."),
        rows=[
            dict(ic="NXT", name="NXT Tag Team Championship", count="1",
                 sub="June 1, 2019, four-way ladder match at NXT TakeOver: XXV &middot; defended at "
                     "TakeOver: Toronto &middot; lost to The Undisputed Era on NXT, aired August 28, "
                     "2019, after <b>88 days</b>"),
            dict(ic="W", name="World Tag Team Championship", count="2",
                 sub="As the Raw Tag Team Championship: March 2, 2020, Last Chance match over Seth "
                     "Rollins and Murphy, defended at WrestleMania 36, SummerSlam and Clash of "
                     "Champions, traded to The New Day in the October 2020 draft &middot; June 22, "
                     "2026, beat Bron Breakker and Austin Theory, lost back to them on July 6 after "
                     "<b>14 days</b>"),
            dict(ic="TT", name="WWE Tag Team Championship", count="2",
                 sub="As the SmackDown Tag Team Championship: October 2020 via the draft trade, lost "
                     "to Dolph Ziggler and Robert Roode on January 8, 2021 after 88 days &middot; "
                     "March 14, 2025, beat #DIY, lost to The Wyatt Sicks on July 11, 2025 after "
                     "<b>119 days</b>. See the "
                     '<a href="/titles/wwe-tag-team-championship/">WWE Tag Team Championship</a> page'),
            dict(ic="EV", name="Evolve Tag Team Championship", count="1",
                 sub="October 28, 2018, beat The Doom Patrol at Evolve 114 &middot; lost to The "
                     "Unwanted at Evolve 123 on March 15, 2019"),
            dict(ic="&#9733;", name="Tag Team Triple Crown", count="1",
                 sub="Second team to hold the NXT, Raw and SmackDown tag titles, completed October 2020"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="One partner since 2016, and one larger group around him.",
        cards=[
            dict(era="NXT and WWE &middot; 2016&ndash;present",
                 name="The Street Profits",
                 members="Angelo Dawkins, Montez Ford; B-Fab from 2023",
                 desc="First teamed on March 16, 2016 and named in July 2017 vignettes. Five WWE tag "
                      "reigns across NXT, Raw and SmackDown, plus the Evolve title."),
            dict(era="WWE &middot; 2023&ndash;2024",
                 name="The Pride",
                 members="Bobby Lashley, Angelo Dawkins, Montez Ford, B-Fab",
                 desc="Lashley recruited the team in July 2023 and they turned heel on August 4. They "
                      "turned face after a November loss to The Judgment Day and won the "
                      "WrestleMania XL street fight. The group ended when Lashley left on August 16, "
                      "2024."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One ring name since 2012. The act around it changed four times.",
        cards=[
            dict(mono="AM", era="before 2012", name="The college athlete",
                 desc="Football, wrestling and track in college. Gerald Brisco recruited him out of "
                      "the wrestling side."),
            dict(mono="NX", era="NXT &middot; 2012&ndash;2017", name="The prospect",
                 desc="House-show debut in December 2012, a TV debut against Sami Zayn, and tag "
                      "work with Sawyer Fulton before Montez Ford."),
            dict(mono="SP", era="NXT, Raw, SmackDown &middot; 2017&ndash;2023", name="The Street Profits",
                 desc="The team act. NXT champions in 2019, Raw champions in 2020 and the second Tag "
                      "Team Triple Crown team."),
            dict(mono="HT", era="WWE &middot; 2023&ndash;present", name="The turns",
                 desc="Heel with The Pride in 2023, face again by WrestleMania XL, heel again for "
                      "the 2025 title run, then Seth Rollins' allies against The Vision in 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="College, NXT, Evolve, Raw, SmackDown, and back to Raw.",
        rows=[
            dict(year="1990", title="Born in Fairfield, Ohio",
                 desc="Born Gary Gordon on July 24, north of Cincinnati."),
            dict(year="2012", title="WWE signing and debut",
                 desc="Signs a developmental contract in October and debuts at an NXT house show on "
                      "December 20 against Sawyer Fulton."),
            dict(year="2013", title="NXT television",
                 desc="Debuts on NXT TV on June 19 against Sami Zayn."),
            dict(year="2016", title="Meets his partner",
                 desc="First match with Kenneth Crawford, later Montez Ford, on March 16."),
            dict(year="2017", title="The Street Profits",
                 desc="Vignettes start July 12, and the team returns on August 9 with a win over The "
                      "Metro Brothers."),
            dict(year="2018", title="Evolve champions",
                 desc="Lose to The Authors of Pain in January and in the Dusty Classic semifinals, "
                      "then win the Evolve tag title on October 28."),
            dict(year="2019", title="NXT champions, then Raw",
                 desc="Win the NXT titles at TakeOver: XXV on June 1, lose them in August, and debut "
                      "on Raw on October 21."),
            dict(year="2020", title="Raw champions and the Triple Crown",
                 desc="Win the Raw titles on March 2, defend at WrestleMania 36, and trade for the "
                      "SmackDown titles in October."),
            dict(year="2021", title="The Usos",
                 desc="Lose the SmackDown titles on January 8. Ford's rib injury in June costs them "
                      "months, and The Usos beat them twice in the fall."),
            dict(year="2022", title="Singles wins over Jey Uso",
                 desc="Dawkins beats Jey Uso on June 20 and July 15. The team loses to The Usos at "
                      "Money in the Bank and SummerSlam."),
            dict(year="2023", title="Showcase win and The Pride",
                 desc="Win the WrestleMania 39 Showcase four-way, then join Bobby Lashley as heels "
                      "in August."),
            dict(year="2024", title="WrestleMania XL",
                 desc="Win the Philadelphia Street Fight on April 7. Dawkins enters King of the Ring "
                      "in May. Lashley leaves in August."),
            dict(year="2025", title="WWE Tag Team Champions",
                 desc="Beat #DIY on March 14 and hold the titles 119 days. Off TV after October."),
            dict(year="2026", title="World Tag Team Champions",
                 desc="Return April 20, win the titles June 22, lose them July 6, and leave TV for "
                      "family time."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams his record keeps returning to.",
        cards=[
            dict(name="The Usos",
                 desc="Four tag losses from 2021 to 2022, including Money in the Bank and the "
                      "SummerSlam match refereed by Jeff Jarrett. Dawkins beat Jey Uso in singles "
                      "twice that summer."),
            dict(name="The Vision",
                 desc="The 2026 feud. Austin Theory and Logan Paul beat them at Saturday Night's Main "
                      "Event, they took the titles from Bron Breakker and Theory on June 22, and "
                      "Maxxine Dupri's interference cost them the belts on July 6."),
            dict(name="Seth Rollins",
                 desc="Rollins and Murphy beat them at Super ShowDown in 2020, then lost the Raw "
                      "titles to them four days later. In 2026 the Profits fought on Rollins' side."),
            dict(name="The Wyatt Sicks",
                 desc="Dexter Lumis and Joe Gacy ended the 119-day reign on July 11, 2025 and beat "
                      "them again at Clash in Paris and on October 10."),
            dict(name="The Undisputed Era",
                 desc="Part of the TakeOver: XXV ladder match, beaten at TakeOver: Toronto, and the "
                      "team that took the NXT titles in August 2019."),
            dict(name="Motor City Machine Guns",
                 desc="The feud behind the 2025 heel turn, ending in the three-team TLC match on "
                      "April 25, 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Mostly video games so far.",
        rows=[
            dict(when="2018", title="WWE 2K19", kind="Game",
                 desc="His playable debut in the series."),
            dict(when="2019&ndash;", title="WWE 2K20 through WWE 2K26", kind="Game",
                 desc="Also in WWE 2K Battlegrounds, 2K22, 2K23, 2K24, 2K25 and 2K26."),
            dict(when="2019", title="WWE Year-End Awards", kind="TV",
                 desc="Breakthrough Superstars of the Year with Montez Ford."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Records and honors, each with the source rule that makes it true.",
        stats=[
            ("2nd", "Tag Triple Crown team"),
            ("5",   "WWE tag reigns"),
            ("No. 5", "PWI Tag Team 50, 2020"),
        ],
        rows=[
            dict(name="Second WWE Tag Team Triple Crown team",
                 sub="NXT title in 2019, Raw title in March 2020, SmackDown title by trade in "
                     "October 2020, per Wikipedia."),
            dict(name="Breakthrough Superstars of the Year, 2019",
                 sub="WWE Year-End Award, shared with Montez Ford."),
            dict(name="No. 5 in the PWI Tag Team 50, 2020",
                 sub="Pro Wrestling Illustrated's annual tag ranking, per Wikipedia."),
            dict(name="RK-Bro-nament winners, 2021",
                 sub="Listed among their accomplishments by Wikipedia."),
            dict(name="Two Slammy Awards",
                 sub="Wikipedia lists two; the categories were not confirmed this pass."),
            dict(name="Beat a reigning tag champion twice",
                 sub="Beat Jey Uso in singles on June 20 and July 15, 2022."),
        ],
        footnote=("No win-loss total appears here because none is verified. The five-reign count "
                  "covers NXT, Raw (now World) and SmackDown (now WWE) tag titles and leaves out "
                  "Evolve."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Angelo_Dawkins"),
        dict(k="Wikipedia", v="The Street Profits, team history",
             href="https://en.wikipedia.org/wiki/The_Street_Profits"),
        dict(k="WWE.com", v="Superstar profile", href="https://www.wwe.com/superstars/angelo-dawkins"),
        dict(k="Ringside Intel", v="How Brisco recruited him",
             href="https://ringsideintel.com/2020/09/wwe-street-profits-unique-journeys-to-professional-wrestling/"),
        dict(k="Sports Illustrated", v="The 2025-26 TV absence, January 16, 2026",
             href="https://www.si.com/fannation/wrestling/wwe/street-profits-update-amid-lengthy-absence-from-wwe-programming"),
        dict(k="Fightful", v="World Tag Team title win, June 22, 2026",
             href="https://www.fightful.com/?p=312333"),
        dict(k="Wrestling Inc.", v="Title loss to The Vision, July 6, 2026",
             href="https://www.wrestlinginc.com/2209257/wwe-raw-vision-tag-titles-maxxine-dupri-street-profits/"),
        dict(k="Last Word on Pro Wrestling", v="Status report, November 4, 2026",
             href="https://lastwordonsports.com/prowrestling/2026/11/04/missing-wwe-stars/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/angelo-dawkins.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[dict(q=q, a=a, q_ld=q, a_ld=ald) for (q, a, ald) in _FAQ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Gary Gordon"),
        dict(label="Born", value="July 24, 1990", sub="Fairfield, Ohio &middot; age 36"),
        dict(label="Billed from", value="Cincinnati, Ohio"),
        dict(label="Height", value="6&#8242;5&#8243;", sub="196 cm &middot; WWE.com billing"),
        dict(label="Weight", value="260 lb", sub="118 kg &middot; WWE.com billing"),
        dict(label="Amateur", value="College wrestler",
             sub="Also football and track &middot; school not named in sources checked"),
        dict(label="Signed", value="October 2012", sub="Recruited by Gerald Brisco"),
        dict(label="Debut", value="December 20, 2012", sub="NXT house show, lost to Sawyer Fulton"),
        dict(label="Partner", value="Montez Ford", sub="The Street Profits, since 2016"),
        dict(label="Last match", value="July 6, 2026",
             sub="L, Raw, World Tag Team Championship"),
        dict(label="Tag reigns", value="5 in WWE", sub="NXT 1 &middot; Raw/World 2 &middot; SmackDown/WWE 2 &middot; plus Evolve"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1990-07-24",
    bornplace="Fairfield, Ohio, USA",
    nationality="United States",
    alumni="",
    height_cm=196,
    weight_kg=118,
    ld=dict(
        alternateName=["Gary Gordon", "The Street Profits"],
        award=["NXT Tag Team Championship (1 reign, with Montez Ford, 2019)",
               "World Tag Team Championship, formerly Raw Tag Team Championship (2 reigns, with Montez Ford, 2020 and 2026)",
               "WWE Tag Team Championship, formerly SmackDown Tag Team Championship (2 reigns, with Montez Ford, 2020-2021 and 2025)",
               "Evolve Tag Team Championship (1 reign, with Montez Ford, 2018-2019)",
               "Second WWE Tag Team Triple Crown team (2020)",
               "WWE Year-End Award, Breakthrough Superstars of the Year (2019)"],
        knowsAbout=["Professional wrestling", "Amateur wrestling", "Tag team wrestling", "WWE", "WWE NXT"],
        description="Angelo Dawkins, born Gary Gordon in Fairfield, Ohio, is an American professional "
                    "wrestler signed to WWE since 2012. A former college wrestler, he forms The Street "
                    "Profits with Montez Ford, with whom he has won the NXT, World (Raw) and WWE "
                    "(SmackDown) Tag Team Championships. As of November 2026 he is on the Raw roster "
                    "and away from television.",
        sameAs=["https://en.wikipedia.org/wiki/Angelo_Dawkins",
                "https://www.wwe.com/superstars/angelo-dawkins"],
    ),
)
