# -*- coding: utf-8 -*-
"""Ilja Dragunov - dossier data.

Compiled November 9, 2026, FROM data/ilja-dragunov.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: his WWE contract expired (reported August
20, 2026), AEW revealed him at WrestleDream on October 17, 2026, he beat Mike
Bailey on the October 21 Dynamite and The Beast Mortos on the October 31
Collision. Wikipedia, as fetched on 2026-11-09, still stops at the WWE exit.

Sections and deliberate omissions:
  * Signature: four cards. Only TakeOver 36 carries a sourced Observer grade
    (5.25, Meltzer). The other three show a dash rather than an invented number.
  * Slot 5 is "before" (wXw and PROGRESS), since he was never in a stable.
  * Slot 10 is "feats": firsts that are sourced (NXT + NXT UK double, wXw
    Triple Crown, ended an 870-day reign).
  * No world_titles in the identity bar: NXT and NXT UK are not world titles,
    and counting wXw's Unified World title alone would mislead.
  * Walk-out band: "Soviet March" (James Hannigan, Red Alert 3) is sourced as
    his indie and AEW theme. His WWE-era theme was not verified, so it is not
    in the lineage. No Spotify id was verified, so links only.
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total: none verified. record.total is the honest row count.
  * Great American Bash 2023, NXT Deadline 2023 and Vengeance Day 2024 have no
    record rows because no opened source gave their exact dates.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- Germany and the UK independents (2012-2022)
    dict(result="W", date="2013-08-18", promo="IND", landmark=True,
         event="wXw Shotgun title tournament", opponent="Tony Blunt",
         stip="Tournament final. Inaugural wXw Shotgun Champion", title="wXw Shotgun Championship"),
    dict(result="W", date="2017-03-11", promo="IND",
         event="wXw 16 Carat Gold 2017", opponent="Timothy Thatcher",
         stip="Tournament, first round", title=""),
    dict(result="W", date="2017-03-12", promo="IND", landmark=True,
         event="wXw 16 Carat Gold 2017", opponent="WALTER",
         stip="Tournament final. Won 16 Carat Gold", title="16 Carat Gold"),
    dict(result="W", date="2018-03-10", promo="IND", type="tag", landmark=True,
         event="wXw", opponent="John Klinger & WALTER",
         stip="Three-way. First wXw Triple Crown winner", title="wXw Unified World Wrestling Championship"),
    dict(result="L", date="2018-08-04", promo="IND",
         event="wXw Shortcut to the Top 2018", opponent="Absolute Andy",
         stip="Singles. Ended his Unified title reign", title="wXw Unified World Wrestling Championship"),
    dict(result="L", date="2018-10-01", promo="IND",
         event="PROGRESS", opponent="Pete Dunne",
         stip="Singles, by submission. PROGRESS debut", title=""),
    dict(result="L", date="2020-03-08", promo="IND", type="tag",
         event="wXw 16 Carat Gold 2020", opponent="Alexander Wolfe and one other entrant",
         stip="Three-way. Wolfe won; his last wXw match", title="wXw Shotgun Championship"),
    dict(result="W", date="2022-03-25", promo="IND",
         event="PROGRESS Chapter 131", opponent="Cara Noir",
         stip="Singles. One-night return", title=""),
    # ---- NXT UK (2019-2022)
    dict(result="W", date="2019-05-15", promo="WWE", landmark=True,
         event="NXT UK", opponent="Jack Starz",
         stip="Singles. NXT UK debut, taped April 19", title=""),
    dict(result="L", date="2019-08-31", promo="WWE",
         event="NXT UK TakeOver: Cardiff", opponent="Cesaro",
         stip="Singles", title=""),
    dict(result="W", date="2020-04-02", promo="WWE", type="tag",
         event="NXT UK", opponent="The battle royal field",
         stip="20-man battle royal. Number one contender", title=""),
    dict(result="L", date="2020-10-29", promo="WWE", landmark=True,
         event="NXT UK", opponent="WALTER",
         stip="Referee stoppage; passed out in a rear naked choke", title="NXT United Kingdom Championship"),
    dict(result="W", date="2021-03-25", promo="WWE",
         event="NXT UK", opponent="Sam Gradwell",
         stip="No Disqualification", title=""),
    dict(result="W", date="2021-06-24", promo="WWE", type="tag",
         event="NXT UK", opponent="Triple threat field",
         stip="Triple threat. Number one contender", title=""),
    dict(result="W", date="2021-08-22", promo="WWE", landmark=True,
         event="NXT TakeOver 36", opponent="WALTER",
         stip="Singles. Ended an 870-day reign; 5.25 stars from Dave Meltzer",
         title="NXT United Kingdom Championship"),
    dict(result="W", date="2021-10-14", promo="WWE",
         event="NXT UK", opponent="A-Kid",
         stip="Singles. Title defense", title="NXT United Kingdom Championship"),
    # ---- NXT (2022-2024)
    dict(result="L", date="2022-10-22", promo="WWE", type="tag",
         event="NXT Halloween Havoc", opponent="Bron Breakker & JD McDonagh",
         stip="Triple threat", title="NXT Championship"),
    dict(result="L", date="2023-04-01", promo="WWE", type="tag",
         event="NXT Stand & Deliver", opponent="Wes Lee and the five-way field",
         stip="Fatal five-way; pinned by Wes Lee", title="NXT North American Championship"),
    dict(result="W", date="2023-05-28", promo="WWE",
         event="NXT Battleground", opponent="Dijak",
         stip="Last Man Standing", title=""),
    dict(result="W", date="2023-09-12", promo="WWE",
         event="NXT", opponent="Wes Lee",
         stip="Singles. Earned a title shot", title=""),
    dict(result="W", date="2023-09-30", promo="WWE", landmark=True,
         event="NXT No Mercy", opponent="Carmelo Hayes",
         stip="Singles. First man to hold both the NXT and NXT UK titles", title="NXT Championship"),
    dict(result="W", date="2023-10-31", promo="WWE",
         event="NXT Halloween Havoc Night 2", opponent="Carmelo Hayes",
         stip="Rematch. Baron Corbin attacked him afterward", title="NXT Championship"),
    dict(result="W", date="2024-04-06", promo="WWE",
         event="NXT Stand & Deliver", opponent="Tony D'Angelo",
         stip="Singles. Title defense", title="NXT Championship"),
    dict(result="W", date="2024-04-08", promo="WWE", landmark=True,
         event="Raw", opponent="Shinsuke Nakamura",
         stip="Singles. Main roster debut, the night after WrestleMania XL", title=""),
    dict(result="L", date="2024-04-23", promo="WWE", landmark=True,
         event="NXT Spring Breakin' Week 1", opponent="Trick Williams",
         stip="Singles. Ended a 206-day reign; his last NXT match", title="NXT Championship"),
    # ---- WWE main roster (2024-2026)
    dict(result="L", date="2024-05-13", promo="WWE",
         event="Raw", opponent="Jey Uso",
         stip="King of the Ring quarterfinal", title="King of the Ring"),
    dict(result="L", date="2024-07-15", promo="WWE",
         event="Raw", opponent="Sami Zayn",
         stip="Singles", title="WWE Intercontinental Championship"),
    dict(result="W", date="2025-10-17", promo="WWE", landmark=True,
         event="SmackDown", opponent="Sami Zayn",
         stip="Singles. First match back after a year out with a torn ACL",
         title="WWE United States Championship"),
    dict(result="L", date="2025-12-26", promo="WWE", landmark=True,
         event="SmackDown (taped December 19)", opponent="Carmelo Hayes",
         stip="Open challenge. Ended a 63-day reign (70 as WWE counts it)",
         title="WWE United States Championship"),
    dict(result="L", date="2026-01-23", promo="WWE",
         event="SmackDown", opponent="Carmelo Hayes",
         stip="Open challenge. The Miz pushed him off the top rope", title="WWE United States Championship"),
    dict(result="W", date="2026-01-30", promo="WWE",
         event="SmackDown", opponent="The Miz",
         stip="Singles", title=""),
    dict(result="L", date="2026-01-31", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2026 Rumble field",
         stip="Royal Rumble match", title=""),
    dict(result="L", date="2026-03-20", promo="WWE",
         event="SmackDown", opponent="Carmelo Hayes",
         stip="Singles. Hayes reversed a powerbomb into a sunset flip; last WWE singles match",
         title="WWE United States Championship"),
    dict(result="L", date="2026-04-17", promo="WWE", type="tag",
         event="SmackDown (WrestleMania 42 week)", opponent="The battle royal field",
         stip="Andre the Giant Memorial Battle Royal, won by Royce Keys. Last WWE match",
         title="Andre the Giant Memorial Trophy"),
    # ---- AEW (2026-present)
    dict(result="W", date="2026-10-21", promo="AEW", landmark=True,
         event="Dynamite", opponent="Mike Bailey",
         stip="Main event. AEW in-ring debut; two D-Bombs", title=""),
    dict(result="W", date="2026-10-31", promo="AEW",
         event="Collision: Fright Night, St. Louis", opponent="The Beast Mortos",
         stip="Singles. Flying headbutt, then the D-Bomb; most recent documented match", title=""),
]

DATA = dict(
    slug="ilja-dragunov",
    name="Ilja Dragunov",
    realname="Ilja Rukober",
    epithet="Russian born, German raised",
    hook="Record, Titles & the Gunther Wars",
    art="ilja-dragunov",

    meta_desc=("Ilja Dragunov: Moscow-born, Dresden-raised. wXw Triple Crown, NXT UK Champion "
               "who ended WALTER's 870-day reign, NXT Champion, WWE US Champion, and AEW's newest "
               "signing in 2026. Sourced record, titles and injuries."),
    og_desc=("Russian born, German raised: the man who beat WALTER at TakeOver 36, held both NXT "
             "titles, won the US title, and joined AEW in October 2026."),
    tw_desc="Ilja Dragunov: NXT UK, NXT and US Champion, now in AEW. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2012",
    height_imp="5&#8242;10&#8243;",
    weight_lb="210",
    vitals_tagline="Russian born, German raised",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="WWE", title="WWE Alumni Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/ilja-dragunov"),
        dict(ic="2K", title="WWE 2K", sub="Playable from 2K22 to 2K26", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="wXw Triple Crown &middot; NXT UK, NXT and US Champion &middot; ended WALTER's 870-day reign",
    hero_tag="Moscow, Russia &middot; <em>raised in Dresden, Germany &middot; wXw 2013&ndash;2020, "
             "NXT UK 2019&ndash;2022, NXT 2022&ndash;2024, WWE 2024&ndash;2026, AEW 2026&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, signed October 2026",
    now_tail=(" &middot; revealed at WrestleDream on October 17, beat Mike Bailey in his Dynamite debut "
              "and The Beast Mortos on the October 31 Collision"),
    hstats=[
        dict(value="870", x=False, label="Day Reign He Ended"),
        dict(value="206", x=False, label="Day NXT Title Reign"),
        dict(value="3",   x=False, label="WWE Singles Titles"),
        dict(value="5.25", x=False, label="Meltzer Stars, TakeOver 36"),
    ],
    ghost_link="From a Dresden gas station to beating WALTER",
    vlabel="Est. 2012 &middot; Moscow, Russia",
    mono="ID",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Ilja Dragunov</b> was born Ilja Rukober in Moscow on October 10, 1993. At five he moved "
        "to Dresden, Germany with his mother, and neither of them spoke German. He worked in a "
        "pizza parlor and at a gas station to help the family, trained at the German Wrestling "
        "Federation school under Axel Tischer and Rick Baxxter, and debuted in April 2012. He is "
        "now a naturalized German citizen.",

        "Germany's wXw made him. He won its first Shotgun title in August 2013, then won the 2017 "
        "16 Carat Gold tournament by beating Walter in the final. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">wXw Triple Crown winner: Shotgun, tag team and Unified World titles</span></span>'
        "On March 10, 2018 he won the wXw Unified World Wrestling Championship in a three-way with "
        "John Klinger and Walter, which made him the first wXw Triple Crown winner. WWE announced "
        "his signing in February 2019, after a 2013 tryout that ended with a skull injury.",

        "NXT UK built its best feud on him and WALTER. WALTER choked him unconscious for a referee "
        "stoppage in October 2020. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">870</span>'
        '<span class="pull-cap">days of WALTER\'s NXT UK reign, ended at TakeOver 36</span></span>'
        "At NXT TakeOver 36 on August 22, 2021, Dragunov beat him for the NXT United Kingdom "
        "Championship and ended an 870-day reign. Dave Meltzer rated the match 5.25 stars. A leg "
        "injury forced him to vacate the title on July 7, 2022.",

        "One count needs care. Wikipedia gives his NXT UK reign as 319 days in real time and 346 as "
        "WWE recognizes it, because NXT UK aired on a delay. His US title reign has the same split: "
        "63 real days, 70 by WWE's count. This page prints the real-time figures in prose and notes "
        "WWE's figure beside them.",

        "In NXT he beat Carmelo Hayes for the NXT Championship at No Mercy on September 30, 2023, "
        "the first man to hold both the NXT and NXT UK titles. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">206</span>'
        '<span class="pull-cap">days as NXT Champion, September 30, 2023 to April 23, 2024</span></span>'
        "He survived a December 2023 neck injury, when Ridge Holland dropped him on his head, and "
        "held the belt 206 days before Trick Williams took it on April 23, 2024. He had already "
        "debuted on Raw on April 8, beating Shinsuke Nakamura.",

        "Gunther hurt him again. Dragunov tore his ACL in a live-event match against Gunther in "
        "Columbus, Georgia in late September 2024 and missed about a year. He came back on "
        "SmackDown on October 17, 2025 and beat Sami Zayn for the WWE United States Championship. "
        "Carmelo Hayes took it in an open challenge that aired December 26, then beat him twice "
        "more in 2026. His last WWE match was the Andre the Giant Memorial Battle Royal on April 17, "
        "2026.",

        "His contract ran out in August 2026 and he did not re-sign. AEW revealed him at WrestleDream "
        "in Orlando on October 17, 2026, walking out to Soviet March, the theme from his German "
        "years. As of November 9, 2026 he is 2&ndash;0 in AEW, with wins over Mike Bailey on "
        "Dynamite and The Beast Mortos on Collision.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["IND", "WWE", "AEW"],
        promo_labels={"IND": "wXw / PROGRESS", "WWE": "WWE / NXT UK / NXT", "AEW": "AEW"},
        stats=[
            ("1&times;", "NXT UK title"),
            ("1&times;", "NXT title"),
            ("1&times;", "US title"),
            ("1&times;", "wXw Unified title"),
            ("5.25",     "Meltzer, TakeOver 36"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row here is sourced in the research file, from his first wXw title in 2013 to "
              "a Collision win aired October 31, 2026. It is a documented subset, not a career "
              "count, and no career win&ndash;loss total is printed because none was verified. "
              "NXT UK and NXT matches are filed under WWE. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("Four nights that define him. Only TakeOver 36 has a sourced Observer grade; the "
                    "others show a dash instead of an invented number."),
    signature=[
        dict(rating="5.25", event="NXT TakeOver 36, August 22, 2021", opponent="WALTER",
             stip="Won the NXT UK title and ended an 870-day reign"),
        dict(rating="&mdash;", event="NXT UK, October 29, 2020", opponent="WALTER",
             stip="Lost by referee stoppage after passing out in a rear naked choke"),
        dict(rating="&mdash;", event="NXT No Mercy, September 30, 2023", opponent="Carmelo Hayes",
             stip="Won the NXT Championship"),
        dict(rating="&mdash;", event="SmackDown, October 17, 2025", opponent="Sami Zayn",
             stip="Won the US title in his first match back from a torn ACL"),
    ],

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",   "WWE-brand singles titles"),
            ("206", "Longest WWE-brand reign (days)"),
            ("6",   "wXw title reigns"),
            ("1st", "NXT and NXT UK double"),
        ],
        lead=("Gold in wXw, NXT UK, NXT and on SmackDown. Reign lengths are real days; WWE's "
              "delayed-broadcast counts are noted where they differ."),
        rows=[
            dict(ic="US", name="WWE United States Championship", count="1",
                 sub="October 17, 2025, beat Sami Zayn on SmackDown &middot; defenses against Aleister "
                     "Black, Nathan Frazer, Johnny Gargano, Axiom, JD McDonagh, Carmelo Hayes and Tommaso "
                     "Ciampa &middot; lost to Carmelo Hayes in an open challenge taped December 19, aired "
                     "December 26, 2025 &middot; <b>63 days</b> (70 as WWE counts it)"),
            dict(ic="N", name="NXT Championship", count="1",
                 sub="September 30, 2023, beat Carmelo Hayes at No Mercy &middot; retained against Hayes, "
                     "Baron Corbin, Trick Williams and Tony D'Angelo &middot; lost to Trick Williams on "
                     "April 23, 2024 &middot; <b>206 days</b>"),
            dict(ic="UK", name="NXT United Kingdom Championship", count="1",
                 sub="August 22, 2021, beat WALTER at NXT TakeOver 36 &middot; defenses against A-Kid, "
                     "Jordan Devlin and Roderick Strong &middot; vacated July 7, 2022 with a leg injury "
                     "&middot; <b>319 days</b> (346 as WWE counts it)"),
            dict(ic="W", name="wXw Unified World Wrestling Championship", count="1",
                 sub="March 10, 2018, three-way over John Klinger and Walter &middot; lost to Absolute "
                     "Andy at Shortcut to the Top on August 4, 2018 &middot; completed the first wXw "
                     "Triple Crown"),
            dict(ic="TT", name="wXw World Tag Team Championship", count="3",
                 sub="With Robert Dreissker; with Dirty Dragan and Julian Nero; and with Walter"),
            dict(ic="S", name="wXw Shotgun Championship", count="2",
                 sub="The inaugural champion, beating Tony Blunt in the tournament final on August 18, 2013"),
            dict(ic="E", name="Next Step European Championship", count="2",
                 sub="German independent title"),
            dict(ic="&#9733;", name="16 Carat Gold Tournament", count="1",
                 sub="2017, beat Timothy Thatcher, John Klinger and Walter in the final on March 12. Also "
                     "the 2013 EW-COM Ringmaster Tournament, 2013 Mitteldeutschland Cup and 2018 wXw "
                     "International Tag Team Tournament with Avalanche"),
            dict(ic="A", name="NXT Year-End Awards and press honors", count="2",
                 sub="Two NXT Year-End Awards &middot; ESPN's No. 26 wrestler under 30 (2023) &middot; "
                     "Sports Illustrated Comeback Performer of the Year (2025)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 before
    slot5=dict(
        id="before",
        lead="Eight years on the European independents before WWE, most of them in wXw.",
        cards=[
            dict(era="Germany &middot; 2012",
                 name="GWF training",
                 members="Trained by Axel Tischer and Rick Baxxter",
                 desc="He learned at the German Wrestling Federation school and debuted on April 21, 2012."),
            dict(era="wXw &middot; 2013&ndash;2020",
                 name="Westside Xtreme Wrestling",
                 members="Shotgun, tag team and Unified World champion",
                 desc="He won the first Shotgun title in 2013, 16 Carat Gold in 2017 and the Unified "
                      "World title in 2018. His last wXw match was at 16 Carat Gold on March 8, 2020."),
            dict(era="PROGRESS &middot; 2018&ndash;2022",
                 name="PROGRESS Wrestling",
                 members="Feuds with Pete Dunne, WALTER and Cara Noir",
                 desc="He lost his debut to Pete Dunne in October 2018, lost a two-out-of-three-falls "
                      "match to Cara Noir in 2019, and beat Noir in a one-night return in March 2022."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name the whole way. The setting changed four times.",
        cards=[
            dict(mono="DE", era="Germany &middot; 2012&ndash;2020", name="The wXw ace",
                 desc="The Moscow-born kid from Dresden who walked out to Soviet March and won every "
                      "major wXw title."),
            dict(mono="UK", era="NXT UK &middot; 2019&ndash;2022", name="The challenger",
                 desc="Lost to WALTER by stoppage, kept coming, and ended his 870-day reign at "
                      "TakeOver 36."),
            dict(mono="NX", era="NXT and WWE &middot; 2022&ndash;2026", name="The double champion",
                 desc="NXT Champion, then a Raw debut over Shinsuke Nakamura, then the US title on "
                      "SmackDown after a year out."),
            dict(mono="AE", era="AEW &middot; 2026&ndash;present", name="Russian born, German raised",
                 desc="Excalibur's line at his WrestleDream reveal. He returned to Soviet March and "
                      "conducted the crowd from the ramp."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Dresden, wXw, NXT UK, NXT, two WWE brands, and AEW.",
        rows=[
            dict(year="2012", title="Debut",
                 desc="Debuts on April 21 after training at the GWF school."),
            dict(year="2013", title="First wXw title",
                 desc="Wins the inaugural Shotgun title on August 18. A skull injury at a November WWE "
                      "tryout keeps him out nearly a year."),
            dict(year="2017", title="16 Carat Gold",
                 desc="Beats Walter in the tournament final on March 12."),
            dict(year="2018", title="wXw world champion",
                 desc="Wins the Unified title on March 10 and loses it to Absolute Andy on August 4. "
                      "Debuts in PROGRESS in October."),
            dict(year="2019", title="WWE signing",
                 desc="WWE announces the deal on February 27. He debuts on NXT UK on May 15 and loses "
                      "to Cesaro at TakeOver: Cardiff on August 31."),
            dict(year="2020", title="WALTER, part one",
                 desc="Wrestles his last wXw match in March, wins a battle royal in April, and loses to "
                      "WALTER by referee stoppage on October 29."),
            dict(year="2021", title="NXT UK Champion",
                 desc="Beats WALTER at TakeOver 36 on August 22, ending an 870-day reign."),
            dict(year="2022", title="Vacated, then NXT",
                 desc="Vacates the title with a leg injury on July 7 and returns on NXT on September 20."),
            dict(year="2023", title="NXT Champion",
                 desc="Beats Dijak in a Last Man Standing match in May and Carmelo Hayes for the title on "
                      "September 30. Hurts his neck on December 19."),
            dict(year="2024", title="Raw, then a torn ACL",
                 desc="Debuts on Raw on April 8, loses the NXT title to Trick Williams on April 23, and "
                      "tears his ACL against Gunther in late September."),
            dict(year="2025", title="US Champion",
                 desc="Returns on SmackDown on October 17 and beats Sami Zayn for the title. Hayes takes "
                      "it in a match that airs December 26."),
            dict(year="2026", title="WWE exit, AEW debut",
                 desc="Last WWE match April 17. The contract expires in August, AEW reveals him on "
                      "October 17, and he wins his first two AEW matches."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents his record keeps returning to.",
        cards=[
            dict(name="Gunther", slug="gunther",
                 desc="As WALTER: Dragunov beat him in the 2017 16 Carat Gold final and the 2018 wXw "
                      "three-way, lost to him in 2019 and by stoppage on NXT UK in 2020, then took his "
                      "NXT UK title at TakeOver 36 in a 5.25-star match. As Gunther: Dragunov tore his "
                      "ACL in their live-event match in September 2024."),
            dict(name="Carmelo Hayes",
                 desc="Hayes won at The Great American Bash in 2023. Dragunov took the NXT title from "
                      "him at No Mercy and retained at Halloween Havoc. Hayes took the US title from him "
                      "in December 2025 and kept it in January and March 2026."),
            dict(name="Trick Williams",
                 desc="Their NXT title match was postponed in January 2024 when Dragunov was not "
                      "cleared. Dragunov retained at Vengeance Day; Williams won the belt on April 23."),
            dict(name="Sami Zayn",
                 desc="Zayn beat him for the Intercontinental title on Raw in July 2024. Dragunov beat "
                      "Zayn for the US title on SmackDown in October 2025."),
            dict(name="Jordan Devlin",
                 desc="An NXT UK title challenger who lost to Dragunov in a Loser Leaves Town match on "
                      "the show's 200th episode."),
            dict(name="Cara Noir",
                 desc="Their PROGRESS feud ended in a two-out-of-three-falls loss for Dragunov in 2019. "
                      "He beat Noir in 2022."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Video games, plus his entrance music.",
        rows=[
            dict(when="2022", title="WWE 2K22", kind="Game",
                 desc="Added in the Most Wanted Pack DLC."),
            dict(when="2023&ndash;26", title="WWE 2K23 to 2K26", kind="Game",
                 desc="Playable in every edition since."),
            dict(when="2008&ndash;", title="Soviet March", kind="Music",
                 desc="James Hannigan's theme from Command &amp; Conquer: Red Alert 3, his entrance "
                      "music in Germany and again in AEW."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Firsts and numbers, each sourced in the research file.",
        stats=[
            ("870", "Day reign ended"),
            ("5.25", "Meltzer stars"),
            ("1st", "NXT + NXT UK"),
            ("1st", "wXw Triple Crown"),
        ],
        rows=[
            dict(name="First to hold both the NXT and NXT UK Championships",
                 sub="NXT UK in 2021, NXT on September 30, 2023"),
            dict(name="First wXw Triple Crown winner",
                 sub="Completed by the Unified World title on March 10, 2018"),
            dict(name="Ended WALTER's 870-day NXT UK reign",
                 sub="NXT TakeOver 36, August 22, 2021, rated 5.25 stars by Dave Meltzer"),
            dict(name="Won a title in his first match back from a torn ACL",
                 sub="WWE United States Championship, SmackDown, October 17, 2025"),
            dict(name="Sports Illustrated Comeback Performer of the Year",
                 sub="2025"),
        ],
        footnote="No career win-loss total is printed. None was verified.",
    ),

    # ---------------------------------------------------------------- walk-out theme
    theme=dict(
        kicker="Entrance theme",
        since="wXw and AEW",
        track="Soviet March",
        artist="James Hannigan",
        meta="Command &amp; Conquer: Red Alert 3 &middot; 2008",
        note=("Soviet March was written for the 2008 game Command &amp; Conquer: Red Alert 3. "
              "Dragunov used it when he started on the German independent scene and came back to it "
              "for his AEW debut. He said walking out to it made him feel like a child again in the "
              "business."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="Wrestling Inc.", sub="Dragunov on returning to the song",
                 href="https://www.wrestlinginc.com/2293281/ilja-dragunov-aew-wrestledream-debut-original-entrance-music/"),
            dict(svc="James Hannigan", sub="The composer on Soviet March",
                 href="https://jameshannigan.com/news/from-the-archive-soviet-march"),
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=Soviet+March+Red+Alert+3"),
        ],
        lineage=[
            dict(date="2012&ndash;", title="Soviet March", who="German independents &middot; wXw"),
            dict(date="2026", title="Soviet March", who="AEW &middot; WrestleDream", now=True),
        ],
        foot=("Source: Wrestling Inc., October 2026. His WWE-era theme was not verified, so it is "
              "left out of the lineage. No Spotify id was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Ilja_Dragunov"),
        dict(k="WWE.com", v="Alumni profile", href="https://www.wwe.com/superstars/ilja-dragunov"),
        dict(k="WWE.com", v="TakeOver 36: Dragunov def. WALTER",
             href="https://wwe.com/shows/nxttakeover/08-22-2021/article/walter-vs-ilja-dragunov-results"),
        dict(k="Fightful", v="Returns and wins the US title, October 2025",
             href="https://www.fightful.com/wrestling/ilja-dragunov-returns-on-wwe-smackdown-wins-wwe-us-title/"),
        dict(k="Wrestling Inc.", v="WWE departure, August 2026",
             href="https://wrestlinginc.com/2240986/ilja-dragunov-leaving-wwe-contract-expires"),
        dict(k="Wrestling Inc.", v="AEW debut at WrestleDream 2026",
             href="https://wrestlinginc.com/2289672/aew-wrestledream-2026-wwe-ilja-dragunov-all-elite-debut/"),
        dict(k="Fightful", v="Wins AEW in-ring debut, October 21, 2026",
             href="https://www.fightful.com/?p=335090"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/ilja-dragunov.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Where is Ilja Dragunov now?",
            a="AEW. His WWE contract expired in August 2026, and AEW revealed him at WrestleDream in "
              "Orlando on October 17, 2026. He beat Mike Bailey in his in-ring debut on the October 21 "
              "Dynamite and The Beast Mortos on the <b>October 31, 2026</b> Collision.",
            q_ld="Where is Ilja Dragunov now?",
            a_ld="As of November 9, 2026, Ilja Dragunov wrestles for AEW. His WWE contract expired in "
                 "August 2026. AEW revealed him at WrestleDream on October 17, 2026, and he beat Mike "
                 "Bailey on Dynamite on October 21 and The Beast Mortos on Collision on October 31, 2026."),
        dict(
            q="Why did Ilja Dragunov leave WWE?",
            a="His contract expired and he chose not to renew it. PWInsider reported the exit on "
              "August 20, 2026 and Fightful confirmed it. Dragunov later said WWE's offer to keep him "
              "was not satisfying. His last WWE match was the Andre the Giant Memorial Battle Royal on "
              "April 17, 2026.",
            q_ld="Why did Ilja Dragunov leave WWE?",
            a_ld="Ilja Dragunov's WWE contract expired in August 2026 and he did not renew it. "
                 "PWInsider reported the departure on August 20, 2026, Fightful confirmed it, and "
                 "Dragunov later said WWE's offer to retain him was not satisfying."),
        dict(
            q="How did Ilja Dragunov beat WALTER?",
            a="At NXT TakeOver 36 on August 22, 2021, he beat WALTER (now Gunther) for the NXT United "
              "Kingdom Championship and ended WALTER's <b>870-day</b> reign. Dave Meltzer rated it 5.25 "
              "stars. WALTER had beaten him by referee stoppage in October 2020.",
            q_ld="When did Ilja Dragunov beat WALTER for the NXT UK Championship?",
            a_ld="Ilja Dragunov beat WALTER, now known as Gunther, at NXT TakeOver 36 on August 22, "
                 "2021 to win the NXT United Kingdom Championship, ending WALTER's 870-day reign. Dave "
                 "Meltzer rated the match 5.25 stars."),
        dict(
            q="Why did Ilja Dragunov vacate the NXT UK title?",
            a="A leg injury. He vacated it on July 7, 2022 after 319 days, or 346 as WWE counts it "
              "because NXT UK aired on a delay.",
            q_ld="Why did Ilja Dragunov vacate the NXT UK Championship?",
            a_ld="Ilja Dragunov vacated the NXT United Kingdom Championship on July 7, 2022 because of "
                 "a leg injury, after a reign of 319 real days (346 days as WWE recognizes it)."),
        dict(
            q="When did Ilja Dragunov win the NXT Championship?",
            a="September 30, 2023, at NXT No Mercy, by beating Carmelo Hayes. That made him the first "
              "man to hold both the NXT and NXT UK titles. He held it <b>206 days</b> and lost it to "
              "Trick Williams on April 23, 2024.",
            q_ld="When did Ilja Dragunov win the NXT Championship?",
            a_ld="Ilja Dragunov won the NXT Championship from Carmelo Hayes at NXT No Mercy on "
                 "September 30, 2023, becoming the first person to hold both the NXT and NXT UK "
                 "Championships. He lost it to Trick Williams on April 23, 2024 after 206 days."),
        dict(
            q="Was Ilja Dragunov United States Champion?",
            a="Yes, once. He beat Sami Zayn on SmackDown on October 17, 2025 in his first match back "
              "from a torn ACL. Carmelo Hayes won it from him in an open challenge taped December 19 "
              "and aired December 26, 2025: 63 days, or 70 as WWE counts it.",
            q_ld="Was Ilja Dragunov WWE United States Champion?",
            a_ld="Yes. Ilja Dragunov won the WWE United States Championship from Sami Zayn on SmackDown "
                 "on October 17, 2025 and lost it to Carmelo Hayes on the SmackDown that aired December "
                 "26, 2025, a reign of 63 real days (70 as WWE recognizes it)."),
        dict(
            q="What injuries has Ilja Dragunov had?",
            a="A skull injury at a 2013 WWE tryout, a 2022 leg injury that cost him the NXT UK title, "
              "a December 2023 neck injury when Ridge Holland dropped him on his head, and a torn ACL "
              "against Gunther in September 2024 that kept him out about a year.",
            q_ld="What injuries has Ilja Dragunov had?",
            a_ld="Ilja Dragunov suffered a skull injury at a 2013 WWE tryout, a leg injury in 2022 that "
                 "forced him to vacate the NXT UK Championship, a neck injury in December 2023, and a "
                 "torn ACL in a September 2024 live-event match against Gunther."),
        dict(
            q="Where is Ilja Dragunov from?",
            a="He was born Ilja Rukober in Moscow on October 10, 1993 and moved to Dresden, Germany at "
              "five. He holds Russian and German citizenship. AEW introduced him as Russian born, "
              "German raised.",
            q_ld="Where is Ilja Dragunov from?",
            a_ld="Ilja Dragunov was born Ilja Rukober in Moscow, Russia on October 10, 1993 and moved "
                 "to Dresden, Germany at age five. He is a naturalized German citizen."),
        dict(
            q="What is Ilja Dragunov's entrance music?",
            a="Soviet March, from the 2008 game Command &amp; Conquer: Red Alert 3. He used it in "
              "Germany and returned to it for his AEW debut at WrestleDream 2026.",
            q_ld="What is Ilja Dragunov's entrance music?",
            a_ld="Ilja Dragunov enters to Soviet March, composed by James Hannigan for the 2008 video "
                 "game Command & Conquer: Red Alert 3. He used it on the German independent scene and "
                 "returned to it in AEW in 2026."),
        dict(
            q="What did Ilja Dragunov win in wXw?",
            a="The wXw Unified World Wrestling Championship once, the World Tag Team Championship "
              "three times and the Shotgun Championship twice, which made him the first wXw Triple "
              "Crown winner. He also won the 16 Carat Gold tournament in 2017.",
            q_ld="What titles did Ilja Dragunov win in wXw?",
            a_ld="In Westside Xtreme Wrestling, Ilja Dragunov won the Unified World Wrestling "
                 "Championship once, the World Tag Team Championship three times and the Shotgun "
                 "Championship twice, becoming the first wXw Triple Crown winner, and won the 2017 "
                 "16 Carat Gold tournament."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Ilja Rukober"),
        dict(label="Born", value="October 10, 1993", sub="Moscow, Russia &middot; age 33"),
        dict(label="Raised", value="Dresden, Germany", sub="moved at age five"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm &middot; billed"),
        dict(label="Weight", value="210 lb", sub="95 kg &middot; billed"),
        dict(label="Trained by", value="Axel Tischer &middot; Rick Baxxter", sub="GWF school"),
        dict(label="Debut", value="April 21, 2012"),
        dict(label="Last match", value="October 31, 2026",
             sub="W vs The Beast Mortos, AEW Collision"),
        dict(label="Finisher", value="D-Bomb", sub="also the Torpedo Moscow"),
        dict(label="Theme", value="Soviet March", sub="James Hannigan &middot; Red Alert 3"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1993-10-10",
    bornplace="Moscow, Russia",
    nationality="Germany",
    height_cm=178,
    weight_kg=95,
    ld=dict(
        alternateName=["Ilja Rukober"],
        award=["WWE United States Championship (1 reign, 2025)",
               "NXT Championship (1 reign, 2023-2024)",
               "NXT United Kingdom Championship (1 reign, 2021-2022)",
               "wXw Unified World Wrestling Championship (1 reign, 2018)",
               "wXw World Tag Team Championship (3 reigns)",
               "wXw Shotgun Championship (2 reigns)",
               "16 Carat Gold Tournament (2017)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT UK", "All Elite Wrestling", "wXw"],
        description="Ilja Dragunov is a Russian-born German professional wrestler. He is a former NXT "
                    "United Kingdom Champion, NXT Champion and WWE United States Champion, and the "
                    "first wXw Triple Crown winner. As of November 2026 he wrestles for AEW.",
        sameAs=["https://en.wikipedia.org/wiki/Ilja_Dragunov",
                "https://www.wwe.com/superstars/ilja-dragunov"],
    ),
)
