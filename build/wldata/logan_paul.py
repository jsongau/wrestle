# -*- coding: utf-8 -*-
"""Logan Paul - dossier data.

Compiled November 9, 2026, FROM data/logan-paul.md (every claim is sourced
there). New page: there was no old page to harvest.

Sourcing pass November 16, 2026: nine full pages opened (Wikipedia via the
Wikiwand mirror, ESPN profile, WWE.com WrestleMania 42 and Raw 3/30/26 and
Crown Jewel 2026 results, Sportsnaut 9/17/26, Wrestling Inc 9/18/26 and Raw
11/2/26, Yahoo Raw 11/9/26). Birth date and birthplace now filled. Claims still
resting on a headline only are tagged [headline] and flagged in the .md.
Status was searched, not recalled: as of 2026-11-16 he is with The Vision on
Raw, has not wrestled since tearing his triceps on May 23, 2026, and was quoted
in September as not cleared until at least November.

Sections and deliberate omissions:
  * Slot 5 is "factions": The Vision, plus the 2022 Miz pairing and the 2026
    tag team with Austin Theory. No /factions/ page exists for The Vision.
  * Slot 10 is "feats": short, sourced career marks. No MMA.
  * No Signature section: no sourced star ratings.
  * No walk-out theme band: entrance theme not verified.
  * Birth date, birthplace, billed height and weight verified (Wikipedia, ESPN).
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total. record.total is the honest row count.
  * Business controversies omitted: none was career-relevant on the evidence
    gathered, and no article body could be opened to state one neutrally.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    dict(result="W", date="2022-04-02", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 38 Night 1", opponent="Rey Mysterio & Dominik Mysterio",
         stip="Tag, with The Miz. In-ring debut; Miz turned on him afterward", title=""),
    dict(result="W", date="2022-07-30", promo="WWE", landmark=True,
         event="SummerSlam", opponent="The Miz",
         stip="Singles. Frog splash through the announce table", title=""),
    dict(result="L", date="2022-11-05", promo="WWE", landmark=True,
         event="Crown Jewel, Riyadh", opponent="Roman Reigns",
         stip="Singles. Knee injury, later described as a sprained meniscus and MCL",
         title="Undisputed WWE Universal Championship"),
    dict(result="L", date="2023-01-28", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2023 Rumble field",
         stip="Springboard collision with Ricochet; eliminated by winner Cody Rhodes", title=""),
    dict(result="L", date="2023-04-01", promo="WWE", landmark=True,
         event="WrestleMania 39 Night 1", opponent="Seth Rollins",
         stip="Singles. KSI appeared dressed as a Prime bottle", title=""),
    dict(result="W", date="2023-08-05", promo="WWE",
         event="SummerSlam", opponent="Ricochet",
         stip="Singles", title=""),
    dict(result="W", date="2023-11-04", promo="WWE", landmark=True,
         event="Crown Jewel", opponent="Rey Mysterio",
         stip="Singles. Brass-knuckle punch; first WWE title",
         title="WWE United States Championship"),
    dict(result="W", date="2024-01-27", promo="WWE",
         event="Royal Rumble", opponent="Kevin Owens",
         stip="Singles. Retained by disqualification", title="WWE United States Championship"),
    dict(result="W", date="2024-04-07", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XL Night 2", opponent="Kevin Owens & Randy Orton",
         stip="Triple threat. Retained",
         title="WWE United States Championship"),
    dict(result="L", date="2024-05-25", promo="WWE", landmark=True,
         event="King and Queen of the Ring", opponent="Cody Rhodes",
         stip="Singles",
         title="Undisputed WWE Championship"),
    dict(result="L", date="2024-08-03", promo="WWE", landmark=True,
         event="SummerSlam, Cleveland", opponent="LA Knight",
         stip="Singles. Ended his 273-day reign", title="WWE United States Championship"),
    dict(result="L", date="2025-02-01", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2025 Rumble field",
         stip="30-man Rumble; Jey Uso won", title=""),
    dict(result="L", date="2025-03-01", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="John Cena, CM Punk, Seth Rollins, Drew McIntyre & Damian Priest",
         stip="Elimination Chamber. Cena won the WrestleMania title shot", title=""),
    dict(result="W", date="2025-04-19", promo="WWE", landmark=True,
         event="WrestleMania 41 Night 1", opponent="AJ Styles",
         stip="Singles. First WrestleMania singles win", title=""),
    dict(result="L", date="2025-05-24", promo="WWE", landmark=True,
         event="Saturday Night's Main Event", opponent="Jey Uso",
         stip="Singles. Cena and Rhodes interfered",
         title="World Heavyweight Championship"),
    dict(result="L", date="2025-06-07", promo="WWE", type="tag",
         event="Money in the Bank", opponent="Cody Rhodes & Jey Uso",
         stip="Tag, with John Cena. R-Truth cost them", title=""),
    dict(result="L", date="2025-08-08", promo="WWE", type="tag",
         event="SmackDown", opponent="Cody Rhodes & John Cena",
         stip="Tag, with Drew McIntyre", title=""),
    dict(result="L", date="2025-08-31", promo="WWE",
         event="Clash in Paris", opponent="John Cena",
         stip="Singles", title=""),
    dict(result="W", date="2025-11-29", promo="WWE", type="tag", landmark=True,
         event="Survivor Series: WarGames", opponent="Roman Reigns' team",
         stip="Men's WarGames for Team Vision, with Bron Breakker, Bronson Reed, Brock Lesnar & Drew McIntyre",
         title=""),
    dict(result="L", date="2026-01-31", promo="WWE", type="tag",
         event="Royal Rumble 2026", opponent="The 2026 Rumble field",
         stip="Men's Rumble; Roman Reigns won", title=""),
    dict(result="L", date="2026-02-28", promo="WWE", type="tag",
         event="Elimination Chamber 2026", opponent="Randy Orton, LA Knight, Cody Rhodes, Je'Von Evans & Trick Williams",
         stip="Elimination Chamber. Eliminated Trick Williams; Seth Rollins returned and attacked him; Orton won",
         title=""),
    dict(result="W", date="2026-03-30", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="The Usos",
         stip="Street Fight, with Austin Theory. Paul hit Jimmy Uso with brass knuckles; Theory pinned Jimmy",
         title="World Tag Team Championship"),
    dict(result="L", date="2026-04-18", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 42 Night 1", opponent="LA Knight, Jey Uso & Jimmy Uso",
         stip="Six-man, with Austin Theory & IShowSpeed. Knight pinned Theory after the BFT", title=""),
    dict(result="W", date="2026-05-23", promo="WWE", type="tag", landmark=True,
         event="Saturday Night's Main Event XLIV", opponent="The Street Profits",
         stip="Tag, with Austin Theory. Retained; Paul tore his triceps. Most recent match",
         title="World Tag Team Championship"),
]

DATA = dict(
    slug="logan-paul",
    name="Logan Paul",
    realname="Logan Paul",
    epithet="Of The Vision",
    hook="Record, Titles & WrestleMania",
    art="logan-paul",

    meta_desc=("Logan Paul in WWE: in-ring debut at WrestleMania 38, Crown Jewel 2022 against "
               "Roman Reigns, a 273-day United States Championship reign, the 2026 World Tag "
               "titles with Austin Theory and his status in November 2026. Every row sourced."),
    og_desc=("From a WrestleMania 38 tag win to United States Champion and a World Tag Team "
             "Champion with The Vision. The sourced WWE record of Logan Paul."),
    tw_desc="Logan Paul: WrestleMania 38 debut, 273-day US title reign, 2026 World Tag champion. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="DEBUT",
    debut_year="2022",
    vitals_tagline="WrestleMania 38 to The Vision",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE", sub="Official site", tag="Visit",
             href="https://www.wwe.com/"),
        dict(ic="NF", title="WWE Raw", sub="Streams on Netflix", tag="Watch",
             href="https://www.netflix.com/"),
        dict(ic="2K", title="WWE 2K", sub="The WWE video game series", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="WrestleMania 38 debut &middot; United States Champion &middot; World Tag Team Champion &middot; The Vision",
    hero_tag="WWE 2022&ndash;present &middot; <em>Raw roster, recovering from a May 2026 triceps tear</em>",
    now_label="NOW",
    now_bold="WWE Raw, The Vision",
    now_tail=(" &middot; has not wrestled since tearing his triceps on May 23, 2026; at ringside "
              "for The Vision on Raw, November 2"),
    hstats=[
        dict(value="273", x=False, label="Day US Title Reign"),
        dict(value="1",   x=True,  label="US Champion"),
        dict(value="1",   x=True,  label="World Tag Champion"),
        dict(value="3",   x=False, label="WrestleMania Wins"),
    ],
    ghost_link="From a WrestleMania tag match to The Vision",
    vlabel="Debut 2022 &middot; WrestleMania 38",
    mono="LP",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Logan Paul</b> came to WWE already famous. He was a YouTube star, the host of the "
        "Impaulsive podcast and, with KSI, a co-founder of the Prime drink brand. His in-ring "
        "debut came at WrestleMania 38 on April 2, 2022, in a tag match with The Miz against Rey "
        "and Dominik Mysterio. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">WM 38</span>'
        '<span class="pull-cap">his first match, a tag win with The Miz on April 2, 2022</span></span>'
        "They won. Then Miz turned on him in the ring. WWE signed Paul to a contract on June 30, "
        "and he beat Miz at SummerSlam on July 30, 2022, with a frog "
        "splash through the announce table.",

        "Three months later he was in a world title match. At Crown Jewel in Riyadh on November 5, "
        "2022 he lost to Roman Reigns for the Undisputed WWE Universal Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">273</span>'
        '<span class="pull-cap">days as United States Champion, November 4, 2023 to August 3, 2024</span></span>'
        "The knee injury from that match was first reported as torn ligaments and later described "
        "as a sprained meniscus and MCL. He came back for the 2023 Royal Rumble and lost to Seth "
        "Rollins at WrestleMania 39, where KSI, his Prime partner, showed up dressed as a Prime bottle. On November 4, 2023, at "
        "Crown Jewel, he knocked out Rey Mysterio with brass knuckles and won the United States "
        "Championship. He kept it through Kevin Owens at the Royal Rumble and a triple threat with "
        "Owens and Randy Orton at WrestleMania XL, then lost it to LA Knight at SummerSlam on "
        "August 3, 2024.",

        "One number on this page needs care. The 84-day World Tag Team Championship reign in 2026 "
        "belongs to the title run he started with Austin Theory. Paul was hurt for the last month "
        "of it, and Bron Breakker stood in for him when the titles were lost on June 22, 2026.",

        "Prime and WWE grew together. In March 2024 Prime became WWE's first ring-mat sponsor. "
        "Paul beat AJ Styles at WrestleMania "
        "41 for his first WrestleMania singles win, then lost a World Heavyweight Championship "
        "match to Jey Uso on May 24, 2025. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&ndash;2</span>'
        '<span class="pull-cap">at WrestleMania, 38 through 42</span></span>'
        "After Survivor Series: WarGames in November 2025 he joined Paul Heyman's group, The "
        "Vision, on Raw.",

        "With Austin Theory he won the World Tag Team Championship from The Usos in a Street Fight "
        "on Raw on March 30, 2026. Paul hit Jimmy Uso with brass knuckles and Theory got the pin. They lost a six-man match at WrestleMania 42 "
        "with IShowSpeed, then retained the titles against The Street Profits at Saturday Night's "
        "Main Event on May 23, 2026. Paul tore his triceps off the bone in that match. In "
        "September a doctor's estimate put his recovery at about five and a half months, and "
        "Michael Hayes was quoted saying he was not cleared until at least November. As of "
        "November 16, 2026 he has not wrestled since May 23. He was at ringside for The Vision "
        "on Raw on November 2. Outside WWE he has boxed two exhibitions, against Floyd "
        "Mayweather in 2021 and Dillon Danis in 2023.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["WWE"],
        promo_labels={"WWE": "WWE"},
        stats=[
            ("1&times;", "US Championship"),
            ("1&times;", "World Tag title"),
            ("273",      "Day US reign"),
            ("3&ndash;2", "At WrestleMania"),
            ("2022",     "Debut"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row is sourced in the research file. A few rest on a news headline alone and are flagged there,  The ledger runs from the WrestleMania 38 debut to the "
              "May 23, 2026 tag title defense where he tore his triceps. It is a documented "
              "subset, not a career count. No career win&ndash;loss "
              "total is printed because none was verified. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",   "Championships held"),
            ("273", "Longest reign (days)"),
            ("2",   "PLE defenses listed"),
            ("84",  "Day tag reign"),
        ],
        lead="Two championships in four years, one singles and one tag.",
        rows=[
            dict(ic="US", name="WWE United States Championship", count="1",
                 sub="November 4, 2023, beat Rey Mysterio at Crown Jewel &middot; "
                     "retained against Kevin Owens at the 2024 Royal Rumble (disqualification) and "
                     "in a triple threat with Owens and Randy Orton at WrestleMania XL &middot; lost "
                     "to LA Knight at SummerSlam on August 3, 2024 &middot; <b>273 days</b>. "
                     "See the "
                     '<a href="/titles/united-states-championship/">United States Championship</a> '
                     "page for the lineage"),
            dict(ic="WT", name="World Tag Team Championship", count="1",
                 sub="With Austin Theory &middot; March 30, 2026, beat The Usos in a Street Fight on "
                     "Raw &middot; retained against The Street Profits on May 23, 2026 &middot; "
                     "lost on June 22, 2026 with Bron Breakker standing in for the injured Paul "
                     "&middot; <b>84 days</b> for the reign as a whole"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Three alliances, one of them a betrayal.",
        cards=[
            dict(era="WWE &middot; 2022",
                 name="With The Miz",
                 members="Logan Paul, The Miz",
                 desc="His first WWE partner. They beat the Mysterios at WrestleMania 38, and Miz "
                      "turned on him afterward. Paul beat him at SummerSlam that July."),
            dict(era="Raw &middot; 2025&ndash;present",
                 name="The Vision",
                 members="Paul Heyman, Bron Breakker, Bronson Reed, Austin Theory, Logan Paul",
                 desc="Seth Rollins founded the group with Heyman in 2025 and was thrown out that "
                      "October. Paul joined after Survivor Series: WarGames, where he fought on "
                      "Team Vision and won."),
            dict(era="Raw &middot; 2026",
                 name="Paul and Theory",
                 members="Logan Paul, Austin Theory",
                 desc="The Vision's tag team. They won the World Tag Team Championship from The "
                      "Usos on March 30, 2026. After Paul's triceps tear, Bron Breakker stood in "
                      "for him."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name the whole way. The role changed three times.",
        cards=[
            dict(mono="CE", era="2022", name="The celebrity",
                 desc="A famous outsider in a tag match at WrestleMania 38. The crowd story was "
                      "whether he could wrestle at all, and the SummerSlam frog splash answered it."),
            dict(mono="CH", era="2023&ndash;2024", name="The heel champion",
                 desc="Brass knuckles and Prime on the ring mat. He held the US title for 273 days."),
            dict(mono="VI", era="2025&ndash;present", name="The Vision",
                 desc="Paul Heyman's group on Raw. A tag champion with Austin Theory until a "
                      "triceps tear in May 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Four and a half years, most of them on the biggest shows WWE runs.",
        rows=[
            dict(year="2022", title="WrestleMania debut and a contract",
                 desc="Wins with The Miz at WrestleMania 38 on April 2, signs in June, beats Miz at "
                      "SummerSlam on July 30, and loses to Roman Reigns at Crown Jewel on November 5."),
            dict(year="2023", title="United States Champion",
                 desc="Returns at the Royal Rumble, loses to Seth Rollins at WrestleMania 39, beats "
                      "Ricochet at SummerSlam, and beats Rey Mysterio for the US title on November 4."),
            dict(year="2024", title="Prime on the mat, title lost",
                 desc="Prime becomes WWE's ring-mat sponsor in March, he retains at "
                      "WrestleMania XL, loses to Cody Rhodes on May 25 and to LA Knight on August 3."),
            dict(year="2025", title="World title shot, then The Vision",
                 desc="Beats AJ Styles at WrestleMania 41, loses to Jey Uso for the World "
                      "Heavyweight title on May 24, then joins The Vision after Survivor Series."),
            dict(year="2026", title="Tag champion, then injured",
                 desc="Wins the World Tag Team title with Austin Theory on March 30, loses at "
                      "WrestleMania 42, and tears his triceps on May 23. Still out of the ring in mid-November."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names his record keeps returning to.",
        cards=[
            dict(name="The Miz",
                 desc="His first partner and first singles opponent. Miz turned on him after "
                      "WrestleMania 38, and Paul beat him at SummerSlam 2022."),
            dict(name="Rey Mysterio",
                 desc="Across the ring in Paul's debut. Paul took the United States title from "
                      "him at Crown Jewel 2023 with brass knuckles."),
            dict(name="Roman Reigns",
                 desc="Paul's first title match, at Crown Jewel 2022, cost him a knee injury. "
                      "Reigns also won the 2026 Rumble that Paul was in."),
            dict(name="Seth Rollins",
                 desc="Paul cost him the US title Chamber in 2023 and lost to him at WrestleMania "
                      "39. Rollins returned at Elimination Chamber 2026 to attack Paul."),
            dict(name="Kevin Owens",
                 desc="Two US title defenses in 2024: a disqualification at the Royal Rumble and "
                      "the WrestleMania XL triple threat with Randy Orton."),
            dict(name="LA Knight",
                 desc="Ended the 273-day US reign at SummerSlam 2024 and led the six-man team that "
                      "beat Paul at WrestleMania 42."),
            dict(name="John Cena",
                 desc="A partner at Money in the Bank 2025, then an opponent on SmackDown that "
                      "August and at Clash in Paris."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="The business and the fights around the wrestling.",
        rows=[
            dict(when="2022", title="Impaulsive", kind="Podcast",
                 desc="His podcast. Triple H was announced as a guest when Paul detailed his WWE deal."),
            dict(when="2024", title="Prime x WWE", kind="Sponsor",
                 desc="WWE's first ring-mat sponsorship, from March 2024."),
            dict(when="2021", title="vs. Floyd Mayweather", kind="Boxing",
                 desc="Exhibition on June 6, 2021. It went the distance with no official winner."),
            dict(when="2023", title="vs. Dillon Danis", kind="Boxing",
                 desc="October 14, 2023 in Manchester. Paul won by disqualification."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Marks from the record, each one sourced in the research file.",
        stats=[
            ("5",   "WrestleMania matches"),
            ("273", "Day US reign"),
            ("2",   "Titles in WWE"),
            ("1st", "Ring-mat sponsor"),
        ],
        rows=[
            dict(name="Debuted at WrestleMania",
                 sub="His first match was WrestleMania 38 on April 2, 2022, a tag win with The Miz."),
            dict(name="Five straight WrestleManias",
                 sub="WrestleMania 38 through 42, three wins and two losses."),
            dict(name="273 days as United States Champion",
                 sub="November 4, 2023 to August 3, 2024."),
            dict(name="WWE's first ring-mat sponsor",
                 sub="Prime, the drink he co-founded with KSI, from March 2024."),
        ],
        footnote="Reign length per Wikipedia. Prime's ring-mat deal is confirmed only by a WWE.com headline, flagged in the research file.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="WrestleMania 38: Mysterios vs. Miz and Paul",
             href="https://www.wwe.com/shows/wrestlemania/wrestlemania-38/rey-dominik-mysterio-vs-the-miz-logan-paul-results"),
        dict(k="WWE.com", v="Crown Jewel 2022: Reigns def. Paul",
             href="https://www.wwe.com/index%2Ephp/shows/wwe-crown-jewel/2022/roman-reigns-vs-logan-paul-results"),
        dict(k="Fightful", v="Crown Jewel 2023: Paul wins the US title",
             href="https://www.fightful.com/wrestling/logan-paul-uses-brass-knuckles-ko-rey-mysterio-wins-wwe-united-states-title-wwe-crown-jewel"),
        dict(k="Wrestling Inc", v="SummerSlam 2024: Knight ends the reign",
             href="https://www.wrestlinginc.com/1635885/la-knight-claims-wwe-united-states-title-ending-logan-paul-reign-summerslam"),
        dict(k="WWE.com", v="WWE and Prime ring-mat partnership",
             href="https://www.wwe.com/article/wwe-prime-hydration-strike-record-setting-global-partnership-featuring-first-ever-ring-mat"),
        dict(k="WWE.com", v="Raw, March 30, 2026: World Tag titles",
             href="https://www.wwe.com/shows/raw/2026-03-30/results"),
        dict(k="ESPN", v="WWE profile: Logan Paul",
             href="https://www.espn.com/wwe/story/_/id/34935710/wwe-profile-page-logan-paul"),
        dict(k="WWE.com", v="WrestleMania 42 Saturday results",
             href="https://www.wwe.com/shows/wrestlemania/saturday-2026/results"),
        dict(k="Wrestling Inc", v="Sept. 2026: triceps and clearance update",
             href="https://wrestlinginc.com/2262828/wwe-logan-paul-offers-latest-update-in-ring-return"),
        dict(k="Wrestling Inc", v="Raw, November 2, 2026 results",
             href="https://www.wrestlinginc.com/2303334/wwe-raw-november-2-2026-results/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/logan-paul.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Logan Paul still in WWE in 2026?",
            a="Yes. As of November 16, 2026 he is with The Vision on Raw. He tore his triceps on "
              "<b>May 23, 2026</b> at Saturday Night's Main Event and has not wrestled since. In "
              "September he was quoted as not cleared until at least November. He was at ringside "
              "for The Vision on Raw on November 2.",
            q_ld="Is Logan Paul still in WWE in 2026?",
            a_ld="Yes. As of November 16, 2026, Logan Paul is with The Vision on WWE Raw. He tore "
                 "his triceps at Saturday Night's Main Event on May 23, 2026 and has not wrestled "
                 "since, though he has appeared on Raw."),
        dict(
            q="When was Logan Paul's first WWE match?",
            a="WrestleMania 38 Night 1, <b>April 2, 2022</b>. He and The Miz beat Rey and Dominik "
              "Mysterio, and Miz turned on him afterward. WWE signed him on June 30, 2022. His "
              "first WWE appearance came a year earlier, on SmackDown on April 2, 2021, as Sami "
              "Zayn's guest.",
            q_ld="When was Logan Paul's first WWE match?",
            a_ld="Logan Paul's first WWE match was at WrestleMania 38 Night 1 on April 2, 2022, "
                 "where he and The Miz beat Rey Mysterio and Dominik Mysterio. Miz turned on him "
                 "afterward. Paul signed a WWE contract on June 30, 2022."),
        dict(
            q="Did Logan Paul beat Roman Reigns at Crown Jewel?",
            a="No. Reigns beat him at Crown Jewel on November 5, 2022 to keep the Undisputed WWE "
              "Universal Championship. Paul hurt his knee in the match, later described as a "
              "sprained meniscus and MCL.",
            q_ld="Did Logan Paul beat Roman Reigns at Crown Jewel?",
            a_ld="No. Roman Reigns beat Logan Paul at Crown Jewel on November 5, 2022 to retain "
                 "the Undisputed WWE Universal Championship. Paul injured his knee in the match."),
        dict(
            q="How long was Logan Paul United States Champion?",
            a="<b>273 days</b>. He beat Rey Mysterio at Crown Jewel on November 4, "
              "2023 and lost to LA Knight at SummerSlam on August 3, 2024. He retained at the 2024 "
              "Royal Rumble and at WrestleMania XL in between.",
            q_ld="How long was Logan Paul United States Champion?",
            a_ld="Logan Paul held the WWE United States Championship for 273 days, from his win "
                 "over Rey Mysterio at Crown Jewel on November 4, 2023 to his loss to LA Knight at "
                 "SummerSlam on August 3, 2024."),
        dict(
            q="What is Logan Paul's WrestleMania record?",
            a="<b>3&ndash;2</b> from WrestleMania 38 through 42. Wins: the WrestleMania 38 tag "
              "match with The Miz, the WrestleMania XL triple threat for the US title, and AJ "
              "Styles at WrestleMania 41. Losses: Seth Rollins at WrestleMania 39 and the "
              "WrestleMania 42 six-man.",
            q_ld="What is Logan Paul's WrestleMania record?",
            a_ld="Logan Paul is 3-2 at WrestleMania from WrestleMania 38 through WrestleMania 42. "
                 "He won with The Miz at WrestleMania 38, retained the US title at WrestleMania XL "
                 "and beat AJ Styles at WrestleMania 41. He lost to Seth Rollins at WrestleMania 39 "
                 "and in a six-man tag at WrestleMania 42."),
        dict(
            q="Who did Logan Paul face at WrestleMania 42?",
            a="He teamed with Austin Theory and IShowSpeed against LA Knight, Jey Uso and Jimmy Uso "
              "on Saturday, April 18, 2026, in Las Vegas. Knight pinned Theory after the BFT.",
            q_ld="Who did Logan Paul face at WrestleMania 42?",
            a_ld="At WrestleMania 42 Night 1 on April 18, 2026, Logan Paul teamed with Austin "
                 "Theory and IShowSpeed and lost to LA Knight, Jey Uso and Jimmy Uso."),
        dict(
            q="Has Logan Paul held tag team gold in WWE?",
            a="Yes. He and Austin Theory won the World Tag Team Championship from The Usos in a "
              "Street Fight on Raw on March 30, 2026. After his injury, Bron Breakker stood in "
              "for him, and the titles were lost to The Street Profits on June 22, "
              "2026, 84 days into the reign.",
            q_ld="Has Logan Paul held tag team gold in WWE?",
            a_ld="Yes. Logan Paul and Austin Theory won the World Tag Team Championship from The "
                 "Usos on Raw on March 30, 2026. Bron Breakker stood in after Paul's injury, and the titles were lost to The Street Profits on June 22, "
                 "2026."),
        dict(
            q="What does Prime have to do with WWE?",
            a="Prime is the drink brand Paul co-founded with KSI. In March 2024 WWE made Prime its "
              "first ring-mat sponsor. KSI wore a Prime bottle costume at WrestleMania 39.",
            q_ld="What does Prime have to do with WWE?",
            a_ld="Prime is the sports drink Logan Paul co-founded with KSI. WWE signed Prime as its "
                 "first-ever ring-mat sponsor in March 2024."),
        dict(
            q="Is Logan Paul a boxer?",
            a="He has boxed exhibitions. He went the distance with Floyd Mayweather on June 6, "
              "2021, with no official winner, and beat Dillon Danis by disqualification on October "
              "14, 2023.",
            q_ld="Is Logan Paul a boxer?",
            a_ld="Logan Paul has boxed exhibitions, including a bout with Floyd "
                 "Mayweather on June 6, 2021 that had no official winner and a disqualification "
                 "win over Dillon Danis on October 14, 2023."),
        dict(
            q="Is Logan Paul in The Vision?",
            a="Yes. He joined Paul Heyman's Raw group after Survivor Series: WarGames in November "
              "2025, where he fought on Team Vision and won. The Vision also includes Bron Breakker, "
              "Bronson Reed and Austin Theory.",
            q_ld="Is Logan Paul in The Vision?",
            a_ld="Yes. Logan Paul joined The Vision, Paul Heyman's group on WWE Raw, after Survivor "
                 "Series: WarGames in November 2025. The group also includes Bron Breakker, "
                 "Bronson Reed and Austin Theory."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Name", value="Logan Paul", sub="&ldquo;The Maverick&rdquo;"),
        dict(label="Born", value="April 1, 1995", sub="Westlake, Ohio"),
        dict(label="Billed", value="6 ft 2 in &middot; 205 lb"),
        dict(label="First seen", value="April 2, 2021", sub="SmackDown, Sami Zayn&rsquo;s guest"),
        dict(label="Brand", value="Raw", sub="The Vision &middot; as of November 2026"),
        dict(label="Debut", value="April 2, 2022", sub="WrestleMania 38, W with The Miz"),
        dict(label="Signed", value="June 30, 2022", sub="after the WrestleMania 38 debut"),
        dict(label="Last match", value="May 23, 2026",
             sub="W with Austin Theory, Saturday Night's Main Event XLIV"),
        dict(label="Injury", value="Torn triceps", sub="May 23, 2026 &middot; not cleared before November"),
        dict(label="Signature", value="Frog splash", sub="ESPN lists it as a signature move"),
        dict(label="Titles", value="US &middot; World Tag",
             sub="273 days (2023&ndash;24) &middot; 84-day reign (2026)"),
        dict(label="Boxing", value="2 exhibitions", sub="Mayweather 2021 &middot; Danis 2023"),
        dict(label="Business", value="Prime", sub="co-founded with KSI &middot; WWE ring-mat sponsor 2024"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1995-04-01",
    bornplace="Westlake, Ohio, United States",
    nationality="United States",
    ld=dict(
        alternateName=["The Maverick"],
        award=["WWE United States Championship (1 reign, 2023-2024)",
               "WWE World Tag Team Championship (1 reign, with Austin Theory, 2026)"],
        knowsAbout=["Professional wrestling", "WWE", "Boxing", "Podcasting"],
        description="Logan Paul is an American professional wrestler, boxer and podcaster. He "
                    "debuted at WrestleMania 38 in 2022, held the WWE United States Championship "
                    "for 273 days in 2023 and 2024, and won the World Tag Team Championship with "
                    "Austin Theory in 2026. Born April 1, 1995 in Westlake, Ohio. As of November "
                    "2026 he is with The Vision on WWE Raw and has not wrestled since a May 2026 "
                    "triceps tear.",
        sameAs=[],
    ),
)
