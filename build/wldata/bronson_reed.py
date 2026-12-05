# -*- coding: utf-8 -*-
"""Bronson Reed - dossier data.

Compiled November 16, 2026, FROM data/bronson-reed.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Updated 2026-12-05: WWE announced his death on November 27, 2026 (medical
complications, no further cause). Earlier status note: as of 2026-11-16 he was on Raw with The
Vision and injured. At Crown Jewel (November 7, 2026, Riyadh) Oba Femi sent him
off the stage through a table. Wrestling Inc, relaying F4W, reports broken ribs
and a lacerated kidney; WWE has not confirmed it. His last documented match is
the October 10, 2026 Money in the Bank loss to Femi.

Sections and deliberate omissions:
  * No Signature section: no star ratings in an opened source.
  * No walk-out theme band: no entrance-theme credit was verified.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total. record.total is the honest row count.
  * Slot 5 is factions (The Mighty Don't Kneel, The Bloodline, The Vision).
  * Australian title reigns carry no dates in any source, so they appear in the
    titles list only, never as record rows.
  * Not rows (date not confirmed in an opened source): the 2019 Breakout
    quarterfinal loss, TakeOver XXX (August 2020), the 2023 Andre battle royal,
    King and Queen of the Ring 2024, Impact Rebellion 2022, the Monster's Ball.
  * Crown Jewel 2026 and the 2024 and 2026 returns are angles, not matches; they
    live in prose and the timeline.
  * Stand & Deliver Night 1 date (April 7, 2021) is derived; In Your House
    (2021-06-13) comes from data/kyle-o-reilly.md. Both flagged in the .md.
  * No championship in 2025-26. The Vision held the World Tag Team titles in
    2026 but Reed was never named a champion.
"""

ROWS = [
    # ---- WWE NXT
    dict(result="L", date="2019-03-09", promo="WWE",
         event="NXT live event", opponent="Riddick Moss",
         stip="First WWE match, as Jermaine Haley", title=""),
    dict(result="W", date="2019-07-17", promo="WWE", landmark=True,
         event="NXT", opponent="Dexter Lumis",
         stip="Televised debut, Breakout Tournament first round", title=""),
    dict(result="W", date="2020-09-08", promo="WWE",
         event="NXT", opponent="Austin Theory",
         stip="Singles", title=""),
    dict(result="W", date="2021-04-07", promo="WWE",
         event="NXT TakeOver: Stand & Deliver, Night 1", opponent="Gauntlet field",
         stip="Six-man gauntlet for a title shot", title=""),
    dict(result="L", date="2021-04-08", promo="WWE",
         event="NXT TakeOver: Stand & Deliver, Night 2", opponent="Johnny Gargano",
         stip="Title match", title="NXT North American Championship"),
    dict(result="W", date="2021-05-18", promo="WWE", landmark=True,
         event="NXT", opponent="Johnny Gargano",
         stip="Steel cage; first Australian champion", title="NXT North American Championship"),
    dict(result="W", date="2021-06-13", promo="WWE", type="tag",
         event="NXT TakeOver: In Your House", opponent="Legado del Fantasma",
         stip="Winner take all, with MSK; MSK keep the tag titles", title="NXT North American Championship"),
    dict(result="L", date="2021-06-29", promo="WWE", landmark=True,
         event="NXT", opponent="Isaiah \"Swerve\" Scott",
         stip="Hit Row interfered; reign ends at 42 days", title="NXT North American Championship"),
    dict(result="L", date="2021-07-27", promo="WWE",
         event="NXT", opponent="Adam Cole",
         stip="Last match before his August 6 release", title=""),
    # ---- Jonah: Impact and New Japan
    dict(result="L", date="2022-01-08", promo="Impact",
         event="Hard To Kill", opponent="Josh Alexander",
         stip="Singles, as Jonah", title=""),
    dict(result="L", date="2022-01-15", promo="NJPW", type="tag",
         event="NJPW", opponent="FinJuice",
         stip="With Bad Dude Tito; first NJPW loss", title=""),
    dict(result="W", date="2022-03-06", promo="NJPW", type="tag",
         event="NJPW", opponent="FinJuice",
         stip="With Tito; Shane Haste helps, The Mighty Don't Kneel reform", title=""),
    dict(result="W", date="2022-08-07", promo="NJPW", landmark=True,
         event="G1 Climax 32, Night 13, Osaka", opponent="Kazuchika Okada",
         stip="A Block upset; he finishes with 8 points", title=""),
    # ---- WWE main roster
    dict(result="W", date="2023-01-30", promo="WWE",
         event="Raw", opponent="Dolph Ziggler",
         stip="Elimination Chamber qualifier", title=""),
    dict(result="L", date="2023-02-18", promo="WWE",
         event="Elimination Chamber, Montreal", opponent="Austin Theory",
         stip="Chamber match, first eliminated", title="United States Championship"),
    dict(result="L", date="2023-05-06", promo="WWE",
         event="Backlash", opponent="Austin Theory",
         stip="Triple threat with Bobby Lashley; Theory pins Reed", title="United States Championship"),
    dict(result="W", date="2023-10-09", promo="WWE",
         event="Raw", opponent="Triple threat field",
         stip="Becomes No. 1 contender to Gunther", title=""),
    dict(result="W", date="2024-04-05", promo="WWE", landmark=True,
         event="SmackDown, WrestleMania XL week", opponent="Battle royal field",
         stip="Wins the Andre the Giant Memorial Battle Royal", title=""),
    dict(result="L", date="2024-09-30", promo="WWE",
         event="Raw", opponent="Braun Strowman",
         stip="Last Monster Standing; Seth Rollins interfered", title=""),
    dict(result="L", date="2024-11-02", promo="WWE",
         event="Crown Jewel", opponent="Seth Rollins",
         stip="Singles", title=""),
    dict(result="W", date="2024-11-18", promo="WWE",
         event="Raw", opponent="Seth Rollins",
         stip="Main event; Bloodline interference", title=""),
    dict(result="L", date="2024-11-30", promo="WWE", type="tag", landmark=True,
         event="Survivor Series: WarGames", opponent="Roman Reigns, The Usos, Sami Zayn & CM Punk",
         stip="WarGames, for The Bloodline; foot injury", title=""),
    dict(result="L", date="2025-08-02", promo="WWE", type="tag",
         event="SummerSlam, Night 1", opponent="Roman Reigns & Jey Uso",
         stip="Tag, with Bron Breakker", title=""),
    dict(result="L", date="2025-08-31", promo="WWE",
         event="Clash in Paris", opponent="Roman Reigns",
         stip="Singles", title=""),
    dict(result="W", date="2025-09-20", promo="WWE", type="tag",
         event="Wrestlepalooza", opponent="The Usos",
         stip="Tag, with Bron Breakker", title=""),
    dict(result="W", date="2025-10-11", promo="WWE", landmark=True,
         event="Crown Jewel, Perth", opponent="Roman Reigns",
         stip="Australian Street Fight, in his home country", title=""),
    dict(result="W", date="2025-11-29", promo="WWE", type="tag", landmark=True,
         event="Survivor Series: WarGames", opponent="CM Punk's team",
         stip="WarGames, with Breakker, Logan Paul, Drew McIntyre and Brock Lesnar", title=""),
    dict(result="L", date="2026-01-31", promo="WWE",
         event="Royal Rumble", opponent="Rumble field",
         stip="Entered No. 16; eliminated by LA Knight", title=""),
    dict(result="L", date="2026-02-23", promo="WWE",
         event="Raw", opponent="Jey Uso",
         stip="Triple threat Chamber qualifier; distal biceps tear", title=""),
    dict(result="L", date="2026-10-10", promo="WWE", landmark=True,
         event="Money in the Bank", opponent="Oba Femi",
         stip="Femi kicked out of the Tsunami, won with Fall From Grace", title=""),
]

DATA = dict(
    slug="bronson-reed",
    name="Bronson Reed",
    realname="Jermaine Haley",
    epithet="The Tsunami from Adelaide",
    hook="Record, Titles & The Vision",
    art="bronson-reed",

    meta_desc=("Bronson Reed: Jonah Rock in Australia, the first Australian NXT North American "
               "Champion, Jonah in New Japan and Impact, the Tsunami on Seth Rollins, The Vision "
               "with Paul Heyman, and the 2025 Perth win over Roman Reigns. Sourced."),
    og_desc=("From Adelaide independents to NXT gold, a release, a G1 upset of Okada, and The "
             "Vision. Every fact sourced."),
    tw_desc="Bronson Reed: NXT North American Champion, Andre Battle Royal winner, and the man who beat Roman Reigns in Perth.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2007",
    height_imp="6&#8242;0&#8243;",
    weight_lb="330",
    vitals_tagline="Jonah Rock &middot; Jonah &middot; The Vision",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE Shop", sub="Official merch", tag="Shop",
             href="https://shop.wwe.com/"),
        dict(ic="N", title="WWE on Netflix", sub="Watch Raw", tag="Watch",
             href="https://www.netflix.com/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Bronson_Reed"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="NXT North American Champion 2021 &middot; Andre the Giant Battle Royal 2024 &middot; The Vision",
    hero_tag="Adelaide, South Australia &middot; billed from Black Forest &middot; <em>Australia &middot; NXT "
             "&middot; NJPW &middot; Impact &middot; WWE &middot; 2007&ndash;2026</em>",
    now_label="1988&ndash;2026",
    now_bold="Died November 27, 2026, at 38",
    now_tail=(" &middot; WWE announced that Jermaine Haley died that day of medical "
              "complications. No further cause was given"),
    hstats=[
        dict(value="1",    x=True,  label="NXT N.A. Title"),
        dict(value="42",   x=False, label="Days as Champion"),
        dict(value="2024", x=False, label="Andre Battle Royal"),
        dict(value="2025", x=False, label="Beat Reigns in Perth"),
    ],
    ghost_link="From the Adelaide independents to the Tsunami on Raw",
    vlabel="Est. 2007 &middot; Adelaide, South Australia",
    mono="BR",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Bronson Reed</b> was born Jermaine Haley on August 25, 1988 in Adelaide, South "
        "Australia. He is of Samoan descent. Damian Slater and Hartley Jackson trained him, and "
        "he debuted in 2007 as Jonah Rock. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">MCW titles for the Triple Crown: World Heavyweight, Tag Team and Intercommonwealth</span></span>'
        "On the Australian scene he won Melbourne City Wrestling's world, tag and "
        "Intercommonwealth titles and became its third Triple Crown Champion. He won "
        "Ballroom Brawl in 2017. Abroad he worked for Pro Wrestling NOAH with The Mighty "
        "Don't Kneel, and for PROGRESS, Rev Pro, wXw and PWG.",

        "WWE announced his signing in January 2019. He wrestled his first live event under his "
        "real name on March 9, became Bronson Reed in June, and beat Dexter Lumis on his TV debut "
        "on July 17. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">42</span>'
        '<span class="pull-cap">days as NXT North American Champion, May 18 to June 29, 2021</span></span>'
        "On May 18, 2021 he beat Johnny Gargano in a steel cage for the NXT North American "
        "Championship. He was the first Australian, and the first wrestler from outside "
        "America, to hold it. Isaiah \"Swerve\" Scott took it on June 29 after Hit Row "
        "interfered. WWE released him on August 6, 2021.",

        "As Jonah he signed with New Japan and Impact the same month. He attacked FinJuice at "
        "Battle in the Valley on November 13, 2021 and Josh Alexander at Turning Point a week "
        "later. Alexander beat him at Hard To Kill, and Tomohiro Ishii ended his Impact streak "
        "at Rebellion. In New Japan he reformed The Mighty Don't Kneel with Bad Dude Tito and "
        "Shane Haste. His best night came at the G1 Climax in Osaka on August 7, 2022, when he "
        "beat Kazuchika Okada.",

        "Some figures need care. Wikipedia lists his birthday as August 25, 1988 and his debut "
        "as May 19, 2007. An older version of the same article gave August 24 and August 20 for "
        "the birthday and March 2007 for the debut. His Australian title reigns carry no dates "
        "in any source, and the count of Wrestle Rampage national titles differs between "
        "versions. His 6 foot, 330 pound size is billed, not measured.",

        "He came back to WWE on Raw on December 19, 2022, helping The Miz beat Dexter Lumis. "
        "He won the Andre the Giant Memorial Battle Royal on April 5, 2024. On August 5, 2024 "
        "he hit Seth Rollins with six Tsunamis, his top-rope splash. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">6</span>'
        '<span class="pull-cap">Tsunamis on Seth Rollins on Raw, August 5, 2024</span></span>'
        "Rollins beat him at Crown Jewel. Reed pinned Rollins on Raw with Bloodline help, then "
        "joined The Bloodline for WarGames on November 30, 2024, where he hurt his foot.",

        "He returned at Saturday Night's Main Event on May 24, 2025 to side with Rollins, Bron "
        "Breakker and Paul Heyman. The group was named The Vision that August. He lost to Roman "
        "Reigns at Clash in Paris, then beat him in an Australian Street Fight at Crown Jewel in "
        "Perth on October 11, 2025. Two days later he and Breakker turned on Rollins. The Vision "
        "won the men's WarGames match on November 29.",

        "He tore his distal biceps on Raw on February 23, 2026 and missed WrestleMania 42. He "
        "came back on September 6 and hit Oba Femi with four Tsunamis. Femi kicked out of the "
        "Tsunami and pinned him at Money in the Bank on October 10. At Crown Jewel on November "
        "7, Femi threw him off the stage through a table. On November 27, 2026, WWE announced "
        "that Jermaine Haley had died that day at 38 of medical complications. WWE gave no "
        "further cause.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE", "Impact", "NJPW"],
        promo_labels={"WWE": "WWE", "Impact": "Impact", "NJPW": "New Japan"},
        stats=[
            ("1&times;", "NXT N.A. title"),
            ("42",       "Days as champion"),
            ("2024",     "Andre Battle Royal"),
            ("2022",     "G1 win over Okada"),
            ("2&times;", "WarGames matches"),
            ("2025",     "Win over Reigns"),
        ],
        lead=("Documented bouts from 2019 to 2026, a highlight subset and not a career count. No "
              "career win&ndash;loss total is published because none was verified. Australian "
              "independent matches are left out because no dated results were found. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",    "WWE title reign"),
            ("42",   "Days as N.A. champion"),
            ("3",    "MCW Triple Crown belts"),
            ("2024", "Andre Battle Royal"),
        ],
        lead="One WWE title so far, and a long list of Australian belts with no dates attached.",
        rows=[
            dict(ic="NA", name="NXT North American Championship", count="1",
                 sub="May 18, 2021, NXT, from Johnny Gargano in a steel cage &middot; first "
                     "Australian champion &middot; lost to Isaiah \"Swerve\" Scott June 29, 2021 "
                     "&middot; <b>42 days</b>"),
            dict(ic="AG", name="Andre the Giant Memorial Battle Royal", count="1",
                 sub="April 5, 2024, SmackDown, WrestleMania XL week"),
            dict(ic="MC", name="Melbourne City Wrestling", count="3",
                 sub="MCW World Heavyweight Championship &middot; MCW Tag Team Championship with "
                     "Hartley Jackson &middot; MCW Intercommonwealth Championship &middot; third "
                     "MCW Triple Crown Champion &middot; Ballroom Brawl 2017"),
            dict(ic="WR", name="Wrestle Rampage", count="2",
                 sub="Australian National Championship (three reigns per Wikipedia, one in an "
                     "older version) &middot; Meltdown World Tag Team Championship with Hartley "
                     "Jackson"),
            dict(ic="AU", name="Other Australian titles", count="3",
                 sub="EPW Tag Team Championship (one reign with Marcius Pitt) &middot; PPW "
                     "Heavyweight Championship &middot; PWA Heavyweight Championship"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Three groups, one on each continent he worked. The Vision is the one that stuck.",
        cards=[
            dict(era="NOAH &middot; NJPW &middot; 2022",
                 name="The Mighty Don't Kneel",
                 members="Jonah, Bad Dude Tito, Shane Haste",
                 desc="His NOAH group as Jonah Rock. Reformed in New Japan on March 6, 2022 when "
                      "Haste helped Jonah and Tito beat FinJuice."),
            dict(era="WWE &middot; 2024",
                 name="The Bloodline",
                 members="Solo Sikoa's Bloodline, with Bronson Reed",
                 desc="Added as the fifth member for WarGames on November 15, 2024. They lost on "
                      "November 30, and Reed hurt his foot."),
            dict(era="WWE &middot; 2025&ndash;present",
                 name="The Vision",
                 members="Paul Heyman, Bron Breakker, Bronson Reed, Austin Theory, Logan Paul; Seth Rollins until October 2025",
                 desc="Formed May 24, 2025 and named August 4. Reed and Breakker pushed Rollins "
                      "out on October 13, 2025. Won the men's WarGames match on November 29, "
                      "2025. Reed holds none of the group's tag titles."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four names across three countries.",
        cards=[
            dict(mono="JR", era="Australia &middot; 2007&ndash;2019", name="Jonah Rock",
                 desc="Also J-Rock and \"The Monster.\" MCW Triple Crown Champion and Ballroom "
                      "Brawl winner."),
            dict(mono="BR", era="NXT &middot; 2019&ndash;2021", name="Bronson Reed",
                 desc="Renamed in June 2019. First Australian NXT North American Champion."),
            dict(mono="J", era="NJPW &middot; Impact &middot; 2021&ndash;2022", name="Jonah",
                 desc="A heel monster. Beat Kazuchika Okada in the 2022 G1 Climax."),
            dict(mono="BB", era="WWE &middot; 2023&ndash;2025", name="\"Big\" Bronson Reed",
                 desc="The billed name from July 2023 to March 2025, through the Andre Battle "
                      "Royal and the Rollins feud."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Nineteen years, from Adelaide to Raw, with a release in the middle.",
        rows=[
            dict(year="2007", title="Debut",
                 desc="Debuts as Jonah Rock on the Adelaide independents."),
            dict(year="2017", title="Ballroom Brawl",
                 desc="Wins MCW's Ballroom Brawl."),
            dict(year="2019", title="WWE signing",
                 desc="Signs in January, first live event March 9, renamed in June, TV debut July 17."),
            dict(year="2020", title="NXT midcard",
                 desc="Feuds with Karrion Kross, beats LA Knight and Austin Theory, misses at TakeOver XXX."),
            dict(year="2021", title="Champion, then released",
                 desc="North American title May 18, loses it June 29, released August 6, Jonah "
                      "debuts in NJPW and Impact in November."),
            dict(year="2022", title="G1 and the return",
                 desc="Beats Okada in the G1 on August 7. Leaves Impact in May. Returns to WWE "
                      "on Raw December 19."),
            dict(year="2023", title="Main roster",
                 desc="Elimination Chamber in February, Backlash in May, No. 1 contender to "
                      "Gunther in October."),
            dict(year="2024", title="Andre and the Tsunamis",
                 desc="Andre Battle Royal April 5, six Tsunamis on Rollins August 5, WarGames "
                      "for The Bloodline November 30."),
            dict(year="2025", title="The Vision",
                 desc="Returns May 24, beats Reigns in Perth October 11, turns on Rollins "
                      "October 13, wins WarGames November 29."),
            dict(year="2026", title="Biceps, Femi, his death",
                 desc="Biceps tear February 23, return September 6, Money in the Bank loss "
                      "October 10, Crown Jewel angle November 7. He died on November 27."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he splashed, the men who beat him, and one leader he turned on.",
        cards=[
            dict(name="Seth Rollins",
                 desc="Six Tsunamis on August 5, 2024. Lost to him at Crown Jewel 2024, pinned "
                      "him on Raw two weeks later. Stablemates in The Vision until Reed and "
                      "Breakker turned on him in October 2025."),
            dict(name="Roman Reigns",
                 desc="Lost to him at WarGames 2024, SummerSlam 2025 and Clash in Paris. Beat him "
                      "in an Australian Street Fight in Perth on October 11, 2025."),
            dict(name="Oba Femi",
                 desc="Four Tsunamis on September 6, 2026. Femi kicked out of one and won at "
                      "Money in the Bank, then threw Reed off the Crown Jewel stage."),
            dict(name="Johnny Gargano",
                 desc="Beat Reed at Stand &amp; Deliver 2021, then lost the North American title "
                      "to him in a steel cage on May 18, 2021."),
            dict(name="CM Punk",
                 desc="On the other side at both WarGames matches: a loss in 2024 and a win in 2025."),
            dict(name="Sami Zayn",
                 desc="The 2024 Intercontinental title feud, ending in a triple threat Zayn won."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Milestones &amp; Recognition",
        lead="The firsts and the wins that stand out on paper.",
        rows=[
            dict(when="2017", title="Ballroom Brawl winner", kind="Tournament",
                 desc="Melbourne City Wrestling."),
            dict(when="2021", title="First Australian N.A. champion", kind="Milestone",
                 desc="The first wrestler from outside America to hold the NXT North American title."),
            dict(when="2022", title="G1 Climax win over Okada", kind="Milestone",
                 desc="Osaka, August 7, 2022, as Jonah."),
            dict(when="2024", title="Andre the Giant Memorial Battle Royal", kind="Trophy",
                 desc="SmackDown, April 5, 2024."),
            dict(when="2025", title="Beat Roman Reigns in Australia", kind="Milestone",
                 desc="Crown Jewel, Perth, October 11, 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1", "WWE title reign"),
            ("6", "Tsunamis on Rollins"),
            ("4", "Tsunamis on Femi"),
        ],
        rows=[
            dict(name="First Australian NXT North American Champion",
                 sub="May 18, 2021, in a steel cage against Johnny Gargano."),
            dict(name="Released, then rehired 16 months later",
                 sub="Released August 6, 2021; back on Raw December 19, 2022."),
            dict(name="Pinned Kazuchika Okada in the G1",
                 sub="G1 Climax 32, Osaka, August 7, 2022."),
            dict(name="Beat Roman Reigns at home",
                 sub="Australian Street Fight, Crown Jewel, Perth, October 11, 2025."),
            dict(name="Won WarGames a year after losing it",
                 sub="Lost for The Bloodline in 2024, won for The Vision in 2025."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Bronson Reed", href="https://en.wikipedia.org/wiki/Bronson_Reed"),
        dict(k="WWE.com", v="NXT, May 18, 2021: title win",
             href="https://www.wwe.com/shows/wwenxt/2021-05-18/article/wwe-nxt-results-may-18-2021"),
        dict(k="Fightful", v="Released by WWE, 2021", href="https://www.fightful.com/wrestling/bronson-reed-released-wwe"),
        dict(k="Wrestling Inc.", v="G1 Climax 32 Night 13",
             href="https://www.wrestlinginc.com/news/2022/08/njpw-g1-climax-32-night-13-live-coverage-8-7"),
        dict(k="Fightful", v="Beats Reigns in Perth",
             href="https://www.fightful.com/wrestling/bronson-reed-defeats-roman-reigns-in-australian-street-fight-at-wwe-crown-jewel-perth/"),
        dict(k="Wrestling Inc.", v="Money in the Bank 2026 vs Oba Femi",
             href="https://wrestlinginc.com/2283145/wwe-money-in-the-bank-2026-oba-femi-bronson-reed-pins-kick-out-tsunami/"),
        dict(k="WWE.com", v="His death, November 27, 2026",
             href="https://www.wwe.com/article/jermaine-haley-also-known-as-bronson-reed-passes-away"),
        dict(k="Wrestling Inc.", v="Crown Jewel 2026 injuries",
             href="https://www.wrestlinginc.com/2314205/bronson-reed-injuries-wwe-crown-jewel-2026-lacerated-kidney/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/bronson-reed.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Bronson Reed's real name?",
            a="Jermaine Haley. He was born on August 25, 1988 in Adelaide, South Australia, and "
              "wrestled in Australia as Jonah Rock.",
            q_ld="What is Bronson Reed's real name?",
            a_ld="Bronson Reed's real name is Jermaine Haley. He was born on August 25, 1988 in "
                 "Adelaide, South Australia."),
        dict(
            q="Was Bronson Reed NXT North American Champion?",
            a="Yes. He beat Johnny Gargano in a steel cage on NXT on May 18, 2021 and held the "
              "title 42 days, until Isaiah \"Swerve\" Scott beat him on June 29.",
            q_ld="When did Bronson Reed win the NXT North American Championship?",
            a_ld="Bronson Reed won the NXT North American Championship from Johnny Gargano in a "
                 "steel cage match on May 18, 2021. He was the first Australian to hold it."),
        dict(
            q="Why did WWE release Bronson Reed in 2021?",
            a="WWE released him on August 6, 2021, along with Bobby Fish, Mercedes Martinez and other "
              "NXT talent. It came five weeks after he lost the North American title.",
            q_ld="When was Bronson Reed released by WWE?",
            a_ld="WWE released Bronson Reed on August 6, 2021. He returned to WWE on Raw on "
                 "December 19, 2022."),
        dict(
            q="Who is Jonah in New Japan and Impact?",
            a="Bronson Reed. After his release he wrestled as Jonah, debuting in NJPW on November "
              "13, 2021 and in Impact on November 20, 2021. As Jonah he beat Kazuchika Okada in "
              "the 2022 G1 Climax.",
            q_ld="Is Jonah from NJPW the same wrestler as Bronson Reed?",
            a_ld="Yes. Bronson Reed wrestled as Jonah in New Japan Pro-Wrestling and Impact "
                 "Wrestling from November 2021 to 2022, before returning to WWE."),
        dict(
            q="What is the Tsunami?",
            a="Reed's finisher, a splash from the top rope. He hit Seth Rollins with six of them on "
              "Raw on August 5, 2024 and Oba Femi with four on September 6, 2026.",
            q_ld="What is Bronson Reed's finishing move?",
            a_ld="Bronson Reed's finishing move is the Tsunami, a top-rope splash."),
        dict(
            q="Did Bronson Reed beat Roman Reigns?",
            a="Yes. He beat Reigns in an Australian Street Fight at Crown Jewel in Perth on October "
              "11, 2025. Reigns had beaten him at Clash in Paris six weeks earlier.",
            q_ld="Did Bronson Reed defeat Roman Reigns at Crown Jewel 2025?",
            a_ld="Yes. Bronson Reed defeated Roman Reigns in an Australian Street Fight at WWE "
                 "Crown Jewel in Perth, Australia, on October 11, 2025."),
        dict(
            q="Is Bronson Reed in The Vision?",
            a="Yes. He joined Seth Rollins, Bron Breakker and Paul Heyman on May 24, 2025, and the "
              "group was named The Vision that August. He and Breakker turned on Rollins on "
              "October 13, 2025.",
            q_ld="When did Bronson Reed join The Vision?",
            a_ld="Bronson Reed aligned with Seth Rollins, Bron Breakker and Paul Heyman at "
                 "Saturday Night's Main Event on May 24, 2025. The group was named The Vision on "
                 "August 4, 2025."),
        dict(
            q="Has Bronson Reed won a title since 2025?",
            a="No. The Vision held the World Tag Team titles in 2026 through Logan Paul, Austin "
              "Theory and Bron Breakker, but Reed was never named a champion.",
            q_ld="Has Bronson Reed held a WWE championship in 2025 or 2026?",
            a_ld="No. Bronson Reed's only WWE title is the NXT North American Championship, held "
                 "for 42 days in 2021."),
        dict(
            q="Did Bronson Reed win the Andre the Giant Memorial Battle Royal?",
            a="Yes, on SmackDown on April 5, 2024, the WrestleMania XL week show. A year earlier "
              "Bobby Lashley eliminated him last.",
            q_ld="When did Bronson Reed win the Andre the Giant Memorial Battle Royal?",
            a_ld="Bronson Reed won the Andre the Giant Memorial Battle Royal on WWE SmackDown on "
                 "April 5, 2024."),
        dict(
            q="Did Bronson Reed die?",
            a="Yes. WWE announced on November 27, 2026 that Jermaine Haley, known as Bronson Reed, "
              "had died that day at 38 due to medical complications. WWE gave no further cause.",
            q_ld="When did Bronson Reed die?",
            a_ld="Jermaine Haley, known as Bronson Reed, died on November 27, 2026 at age 38. WWE "
                 "said the cause was medical complications. His last match was a loss to Oba Femi "
                 "at Money in the Bank on October 10, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Jermaine Haley"),
        dict(label="Born", value="August 25, 1988", sub="Adelaide, South Australia &middot; age 38"),
        dict(label="Billed from", value="Black Forest, South Australia"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm, as billed"),
        dict(label="Weight", value="330 lb", sub="150 kg &middot; as billed"),
        dict(label="Trained by", value="Damian Slater &middot; Hartley Jackson"),
        dict(label="Debut", value="2007", sub="as Jonah Rock"),
        dict(label="Finisher", value="Tsunami", sub="top-rope splash"),
        dict(label="Faction", value="The Vision", sub="with Paul Heyman, from 2025"),
        dict(label="Last match", value="October 10, 2026", sub="Money in the Bank, vs Oba Femi"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1988-08-25",
    bornplace="Adelaide, South Australia, Australia",
    nationality="Australia",
    height_cm=183,
    weight_kg=150,
    ld=dict(
        alternateName=["Jermaine Haley", "Jonah Rock", "Jonah", "Big Bronson Reed"],
        award=["NXT North American Championship (1 reign, 2021)",
               "Andre the Giant Memorial Battle Royal (2024)",
               "MCW World Heavyweight Championship",
               "MCW Triple Crown Champion",
               "MCW Ballroom Brawl (2017)"],
        knowsAbout=["Professional wrestling", "WWE", "WWE NXT", "New Japan Pro-Wrestling",
                    "Impact Wrestling", "Melbourne City Wrestling"],
        description="Bronson Reed is an Australian professional wrestler signed to WWE. A former "
                    "NXT North American Champion, he wrestled as Jonah in New Japan and Impact "
                    "after his 2021 release, returned to WWE in 2022, and is a member of The "
                    "Vision with Paul Heyman.",
        sameAs=["https://en.wikipedia.org/wiki/Bronson_Reed"],
    ),
)
