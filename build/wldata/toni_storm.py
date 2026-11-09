# -*- coding: utf-8 -*-
"""Toni Storm - dossier data.

Compiled November 9, 2026, FROM data/toni-storm.md (every claim is sourced
there). New page: no previous Wrestle Lore page existed, so nothing was
harvested. Status was searched, not recalled: as of 2026-11-09 she has not
wrestled since beating Marina Shafir at AEW Revolution on March 15, 2026. AEW
wrote her off with a backstage "attack" storyline. Reports say the absence is
not an injury, and on October 29, 2026 Fightful Select called an in-ring
return "not imminent" despite cassette-tape teases at WrestleDream.

Sections and deliberate omissions:
  * No Signature section: no sourced star ratings.
  * No walk-out theme band: no track title and composer pair was verified.
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total. record.total is the honest row count.
  * Undated bouts (Owen Hart tournament 2022, Road Rager 2022, Survivor Series
    2019, Rumble entries, Forbidden Door 2024, the women's tag tournament
    final) stay in prose rather than the record table.
  * No combined AEW title-days figure: per-reign figures sum to 640 but a
    summary of the title page said 512 (flagged in the .md).
  * Slot 10 is "feats".
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- Europe and Japan (2015-2018)
    dict(result="L", date="2015-04-14", promo="Progress",
         event="Progress", opponent="Elizabeth",
         stip="Singles. Progress debut", title=""),
    dict(result="W", date="2016-07-24", promo="Stardom", landmark=True,
         event="Stardom", opponent="Io Shirai",
         stip="Singles. Began a record 612-day reign", title="SWA World Championship"),
    dict(result="W", date="2017-04-30", promo="Stardom", type="tag",
         event="Cinderella Tournament 2017", opponent="The tournament field",
         stip="Tournament win", title="Cinderella Tournament"),
    dict(result="W", date="2017-05-28", promo="Progress", type="tag", landmark=True,
         event="Chapter 49: Super Strong Style 16, Camden", opponent="Jinny & Laura Di Matteo",
         stip="Three-way. Natural Progression Series IV final; inaugural champion",
         title="Progress Women's Championship"),
    dict(result="L", date="2017-07-14", promo="WWE",
         event="Mae Young Classic 2017", opponent="Kairi Sane",
         stip="Semifinal, after wins over Ayesha Raymond, Lacey Evans and Piper Niven",
         title="Mae Young Classic"),
    dict(result="W", date="2017-09-18", promo="Stardom", type="tag",
         event="5STAR Grand Prix 2017", opponent="The tournament field",
         stip="Tournament win. First to take the Cinderella and 5STAR GP in one year",
         title="5STAR Grand Prix"),
    dict(result="W", date="2017-09-24", promo="Stardom", landmark=True,
         event="Stardom", opponent="Mayu Iwatani",
         stip="Singles. Iwatani was legitimately injured during the defense",
         title="World of Stardom Championship"),
    dict(result="L", date="2018-05-20", promo="Progress",
         event="Chapter 69: Be Here Now, Manchester", opponent="Jinny",
         stip="Singles. Ended a 357-day reign with 14 defenses",
         title="Progress Women's Championship"),
    dict(result="L", date="2018-06-09", promo="Stardom",
         event="Stardom", opponent="Kagetsu",
         stip="Singles. Ended a 258-day reign", title="World of Stardom Championship"),
    # ---- WWE (2018-2021)
    dict(result="W", date="2018-06-18", promo="WWE", type="tag",
         event="UK Championship Tournament", opponent="Killer Kelly & Isla Dawn",
         stip="Triple threat. Earned a title shot", title=""),
    dict(result="L", date="2018-06-19", promo="WWE",
         event="UK Championship Tournament", opponent="Shayna Baszler",
         stip="Singles", title="NXT Women's Championship"),
    dict(result="L", date="2018-08-26", promo="WWE",
         event="NXT UK taping, Birmingham", opponent="Rhea Ripley",
         stip="Tournament final for the inaugural title. Taped August 26, aired November 2018",
         title="NXT UK Women's Championship"),
    dict(result="W", date="2018-10-28", promo="WWE", landmark=True,
         event="WWE Evolution", opponent="Io Shirai",
         stip="Mae Young Classic final, after Jinny, Hiroyo Matsumoto, Mia Yim and Meiko Satomura",
         title="Mae Young Classic"),
    dict(result="W", date="2019-01-12", promo="WWE", landmark=True,
         event="NXT UK TakeOver: Blackpool", opponent="Rhea Ripley",
         stip="Singles", title="NXT UK Women's Championship"),
    dict(result="L", date="2019-08-31", promo="WWE",
         event="NXT UK TakeOver: Cardiff", opponent="Kay Lee Ray",
         stip="Singles. Ended a 230-day reign", title="NXT UK Women's Championship"),
    dict(result="L", date="2020-01-12", promo="WWE", type="tag",
         event="NXT UK TakeOver: Blackpool II", opponent="Kay Lee Ray & Piper Niven",
         stip="Triple threat", title="NXT UK Women's Championship"),
    dict(result="L", date="2020-02-27", promo="WWE",
         event="NXT UK", opponent="Kay Lee Ray",
         stip="I Quit match. Last NXT UK match", title="NXT UK Women's Championship"),
    dict(result="W", date="2021-07-23", promo="WWE",
         event="SmackDown", opponent="Zelina Vega",
         stip="Singles. SmackDown debut", title=""),
    dict(result="L", date="2021-12-24", promo="WWE", landmark=True,
         event="SmackDown", opponent="Charlotte Flair",
         stip="Singles. Last WWE title match; she asked for her release five days later",
         title="SmackDown Women's Championship"),
    # ---- AEW and guest dates (2022-2026)
    dict(result="W", date="2022-03-30", promo="AEW", landmark=True,
         event="Dynamite", opponent="The Bunny",
         stip="Owen Hart tournament qualifier. AEW debut; signed the same day", title=""),
    dict(result="L", date="2022-06-26", promo="AEW",
         event="AEW x NJPW Forbidden Door", opponent="Thunder Rosa",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="W", date="2022-09-04", promo="AEW", type="tag", landmark=True,
         event="All Out", opponent="Britt Baker, Jamie Hayter & Hikaru Shida",
         stip="Four-way for the interim title, later recognized as a full reign",
         title="AEW Women's World Championship"),
    dict(result="L", date="2022-11-19", promo="AEW",
         event="Full Gear", opponent="Jamie Hayter",
         stip="Singles. Ended a 76-day reign", title="AEW Women's World Championship"),
    dict(result="W", date="2023-05-28", promo="AEW", landmark=True,
         event="Double or Nothing", opponent="Jamie Hayter",
         stip="Singles. Second reign", title="AEW Women's World Championship"),
    dict(result="L", date="2023-08-02", promo="AEW",
         event="Dynamite 200", opponent="Hikaru Shida",
         stip="Singles. Ended a 66-day reign", title="AEW Women's World Championship"),
    dict(result="L", date="2023-08-27", promo="AEW", type="tag",
         event="All In, Wembley Stadium", opponent="Saraya, Hikaru Shida & Britt Baker",
         stip="Four-way. Saraya pinned Storm", title="AEW Women's World Championship"),
    dict(result="L", date="2023-09-20", promo="AEW",
         event="Grand Slam", opponent="Saraya",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="W", date="2023-11-18", promo="AEW", landmark=True,
         event="Full Gear", opponent="Hikaru Shida",
         stip="Singles. Record-tying third reign, the first as Timeless",
         title="AEW Women's World Championship"),
    dict(result="W", date="2023-12-30", promo="AEW",
         event="Worlds End", opponent="Riho",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="W", date="2024-03-03", promo="AEW",
         event="Revolution", opponent="Deonna Purrazzo",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="W", date="2024-04-21", promo="AEW",
         event="Dynasty", opponent="Thunder Rosa",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="W", date="2024-05-26", promo="AEW",
         event="Double or Nothing", opponent="Serena Deeb",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="L", date="2024-08-25", promo="AEW", landmark=True,
         event="All In, Wembley Stadium", opponent="Mariah May",
         stip="Singles. Her protege took the title; ended a 281-day reign",
         title="AEW Women's World Championship"),
    dict(result="L", date="2024-10-05", promo="Stardom",
         event="Nagoya Golden Fight", opponent="Mayu Iwatani",
         stip="Singles challenge", title="IWGP Women's Championship"),
    dict(result="L", date="2024-10-18", promo="CMLL",
         event="Viernes Espectacular, Mexico City", opponent="La Catalina",
         stip="Singles. CMLL and Mexico debut, moved back a week by severe weather", title=""),
    dict(result="W", date="2025-02-15", promo="AEW", landmark=True,
         event="Grand Slam Australia, Brisbane", opponent="Mariah May",
         stip="Singles. Record fourth reign", title="AEW Women's World Championship"),
    dict(result="W", date="2025-03-09", promo="AEW", landmark=True,
         event="Revolution", opponent="Mariah May",
         stip="Hollywood Ending match. Storm Zero through the sign; end of the trilogy",
         title="AEW Women's World Championship"),
    dict(result="W", date="2025-04-06", promo="AEW",
         event="Dynasty", opponent="Megan Bayne",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="W", date="2025-05-25", promo="AEW",
         event="Double or Nothing", opponent="Mina Shirakawa",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="W", date="2025-07-12", promo="AEW", landmark=True,
         event="All In: Texas", opponent="Mercedes Mone",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="W", date="2025-08-24", promo="AEW",
         event="Forbidden Door", opponent="Athena",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="L", date="2025-09-20", promo="AEW", type="tag", landmark=True,
         event="All Out, Toronto", opponent="Kris Statlander and two others",
         stip="Four-way. Statlander pinned Storm; ended a 217-day reign",
         title="AEW Women's World Championship"),
    dict(result="L", date="2025-10-18", promo="AEW",
         event="WrestleDream", opponent="Kris Statlander",
         stip="Singles. Bid for a fifth reign", title="AEW Women's World Championship"),
    dict(result="L", date="2025-11-12", promo="AEW", type="tag",
         event="Dynamite", opponent="The opposing Blood and Guts team",
         stip="First women's Blood and Guts. Storm surrendered to save Mina Shirakawa",
         title=""),
    dict(result="W", date="2026-02-14", promo="AEW", type="tag",
         event="Grand Slam Australia", opponent="Marina Shafir & Wheeler Yuta",
         stip="Mixed tag, with Orange Cassidy. Yuta's head was shaved", title=""),
    dict(result="W", date="2026-03-15", promo="AEW", landmark=True,
         event="Revolution", opponent="Marina Shafir",
         stip="Singles. Ronda Rousey confronted her after; most recent match", title=""),
]

DATA = dict(
    slug="toni-storm",
    name="Toni Storm",
    realname="Toni Rossall",
    epithet="Timeless",
    hook="Record, Titles & the Timeless Era",
    art="toni-storm",

    meta_desc=("Toni Storm: record four-time AEW Women's World Champion, 2018 Mae Young Classic "
               "winner, NXT UK, Stardom and Progress champion. Sourced record, titles, the "
               "Timeless character and the Mariah May feud."),
    og_desc=("Timeless Toni Storm: four AEW Women's World titles, the 2018 Mae Young Classic, "
             "NXT UK gold and a record SWA reign. Every row sourced."),
    tw_desc="Toni Storm: 4 AEW Women's World titles, a Mae Young Classic, Stardom and Progress gold. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2009",
    height_imp="5&#8242;6&#8243;",
    weight_lb="143",
    world_titles="4",
    vitals_tagline="Timeless",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="WWE", title="Mae Young Classic final", sub="WWE.com, Evolution 2018", tag="Read",
             href="https://www.wwe.com/shows/wweevolution/2018/toni-storm-io-shirai-results"),
        dict(ic="PG", title="Progress Wrestling", sub="Inaugural women's champion", tag="Visit",
             href="https://progresswrestling.com/fighter/toni-storm/"),
        dict(ic="2K", title="WWE 2K", sub="Playable in 2K20 and 2K22", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Four AEW Women's World titles &middot; 2018 Mae Young Classic &middot; NXT UK, Stardom and Progress gold",
    hero_tag="Auckland, New Zealand &middot; <em>raised on the Gold Coast &middot; Progress and Stardom "
             "2015&ndash;2018, WWE 2018&ndash;2021, AEW 2022&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, off TV since March 2026",
    now_tail=(" &middot; written out by a backstage attack angle after Revolution; reports call the "
              "absence non-injury, and an in-ring return was not imminent as of late October 2026"),
    hstats=[
        dict(value="4",   x=True,  label="AEW Women's World Titles"),
        dict(value="612", x=False, label="Day SWA Reign, a Record"),
        dict(value="281", x=False, label="Day Longest AEW Reign"),
        dict(value="3",   x=True,  label="Observer Best Gimmick"),
    ],
    ghost_link="From a Gold Coast debut at 13 to the first four-time AEW women's champion",
    vlabel="Est. 2009 &middot; Auckland, New Zealand",
    mono="TS",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Toni Storm</b> was born Toni Rossall in Auckland, New Zealand, on October 19, 1995, and "
        "grew up on Australia's Gold Coast. She had her first match there on October 9, 2009, at 13. "
        "At 18 she moved to England to train with Dean Allmark in Liverpool, and she spent the next "
        "years working in Finland, France, Germany and Spain. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">13</span>'
        '<span class="pull-cap">her age at her first match, Gold Coast, October 9, 2009</span></span>'
        "She debuted for Progress in London in April 2015 and became its first women's champion on "
        "May 28, 2017, beating Jinny and Laura Di Matteo. She held it 357 days.",

        "Japan made her. She took Stardom's SWA World Championship from Io Shirai on July 24, 2016 "
        "and held it 612 days, the longest reign in the belt's history. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">612</span>'
        '<span class="pull-cap">days as SWA World Champion, a record for the title</span></span>'
        "In 2017 she won the Cinderella Tournament in April and the 5STAR Grand Prix in September, "
        "the first wrestler to win both in one year. Six days later she won the World of Stardom "
        "Championship when Mayu Iwatani was hurt during the defense. Kagetsu ended that reign on "
        "June 9, 2018, after 258 days.",

        "She had lost the 2017 Mae Young Classic semifinal to Kairi Sane. WWE signed her in May 2018, "
        "and she won the 2018 tournament, beating Io Shirai in the final at WWE Evolution on October 28, "
        "2018. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">MYC</span>'
        '<span class="pull-cap">2018 Mae Young Classic winner, over Io Shirai at Evolution</span></span>'
        "Rhea Ripley beat her in the final for the first NXT UK Women's Championship, and Storm took "
        "that title from Ripley at TakeOver: Blackpool on January 12, 2019. Kay Lee Ray ended the "
        "reign at Cardiff after 230 days.",

        "Her WWE run ended fast. She reached SmackDown in July 2021, lost a title match to Charlotte "
        "Flair on Christmas Eve, and asked for her release on December 29, 2021. WWE granted it the "
        "same day. The exit was her request, not a WWE cut. She later said she had felt "
        "disrespected and that the company had worn down her love of wrestling.",

        "AEW signed her on March 30, 2022, the night she debuted on Dynamite. She won the interim "
        "AEW Women's World Championship at All Out that September, which AEW later counted as a full "
        "reign, and won the title again from Jamie Hayter at Double or Nothing 2023. In 2023 she "
        "turned heel with Saraya and Ruby Soho as The Outcasts, then walked out on them at All Out. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4</span>'
        '<span class="pull-cap">AEW Women\'s World Championship reigns, the most of anyone</span></span>'
        "In October 2023 she became Timeless Toni Storm, a Golden Age Hollywood starlet with "
        "black-and-white vignettes, a bobbed haircut and Luther as her butler. She won the title a "
        "third time from Hikaru Shida at Full Gear and held it 281 days.",

        "The Mariah May story is the one fans remember. May arrived in November 2023 as Storm's "
        "biggest fan, became her protege, won the 2024 Owen Hart Cup and turned on her. May took the "
        "title from Storm at Wembley on August 25, 2024. Storm won it back in Brisbane on February "
        "15, 2025, a record fourth reign, and closed the trilogy at Revolution with the bloody "
        "Hollywood Ending match. She beat Mercedes Mone at All In: Texas before Kris Statlander "
        "pinned her in a four-way at All Out on September 20, 2025.",

        "Her last match was a win over Marina Shafir at Revolution on March 15, 2026, where Ronda "
        "Rousey confronted her. AEW wrote her off with a backstage attack on the next Dynamite. "
        "Reports say the absence is not an injury and that AEW did not expect her back in 2026. "
        "Cassette tapes left on seats at WrestleDream in October teased a return, and as of "
        "November 9, 2026 Fightful reported that an in-ring return was not imminent.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["Progress", "Stardom", "WWE", "AEW", "CMLL"],
        promo_labels={"Progress": "Progress", "Stardom": "Stardom", "WWE": "WWE",
                      "AEW": "AEW", "CMLL": "CMLL"},
        stats=[
            ("4&times;", "AEW women's world titles"),
            ("1&times;", "NXT UK Women's title"),
            ("2",        "Stardom singles titles"),
            ("357",      "Day Progress reign"),
            ("230",      "Day NXT UK reign"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row is sourced in the research file, from a Progress loss in April 2015 to the "
              "win over Marina Shafir on March 15, 2026. It is a documented subset, not a career count, "
              "and no win&ndash;loss total is printed because none was verified. Tournament wins "
              "with no named final opponent are filed against the field. The 2018 NXT UK final is "
              "dated by its taping. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("4",   "AEW Women's World reigns"),
            ("612", "Day SWA reign (record)"),
            ("7",   "Promotions with singles gold"),
            ("4",   "Tournament wins"),
        ],
        lead=("Singles gold in AEW, WWE's NXT UK, Stardom, Progress, wXw, AAW and BEW, plus four "
              "tournament wins in two years."),
        rows=[
            dict(ic="A", name="AEW Women's World Championship", count="4",
                 sub="September 4, 2022, interim title in an All Out four-way, 76 days, later "
                     "counted as a full reign &middot; May 28, 2023, from Jamie Hayter, 66 days "
                     "&middot; November 18, 2023, from Hikaru Shida, <b>281 days</b>, lost to "
                     "Mariah May at All In &middot; February 15, 2025, from May in Brisbane, 217 "
                     "days, lost to Kris Statlander at All Out. Four reigns is the title record"),
            dict(ic="UK", name="NXT UK Women's Championship", count="1",
                 sub="January 12, 2019, beat Rhea Ripley at TakeOver: Blackpool &middot; lost to Kay "
                     "Lee Ray at TakeOver: Cardiff on August 31, 2019 &middot; 230 days"),
            dict(ic="S", name="World of Stardom Championship", count="1",
                 sub="September 24, 2017, after Mayu Iwatani was hurt in the defense &middot; lost to "
                     "Kagetsu on June 9, 2018 &middot; 258 days"),
            dict(ic="SW", name="SWA World Championship", count="1",
                 sub="July 24, 2016, from Io Shirai &middot; <b>612 days</b>, the longest reign in "
                     "the title's history"),
            dict(ic="P", name="Progress Women's Championship", count="1",
                 sub="Inaugural champion. May 28, 2017, beat Jinny and Laura Di Matteo in Camden "
                     "&middot; 14 defenses &middot; lost to Jinny in Manchester on May 20, 2018 "
                     "after 357 days"),
            dict(ic="w", name="wXw Women's Championship", count="2",
                 sub="Two reigns in the German promotion. Also held the AAW and BEW women's titles once each"),
            dict(ic="&#9733;", name="Mae Young Classic 2018", count="1",
                 sub="Beat Jinny, Hiroyo Matsumoto, Mia Yim and Meiko Satomura, then Io Shirai in "
                     "the final at WWE Evolution, October 28, 2018"),
            dict(ic="&#9733;", name="Cinderella Tournament and 5STAR Grand Prix", count="2",
                 sub="Both in 2017, April 30 and September 18. She was the first to win both in "
                     "the same year. She also won Progress's Natural Progression Series IV in May 2017"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="One stable, one protege, one tag team and a butler.",
        cards=[
            dict(era="NXT &middot; 2020",
                 name="Team LeRae at WarGames",
                 members="Candice LeRae, Toni Storm, Dakota Kai, Raquel Gonzalez",
                 desc="Her heel return to NXT, on Candice LeRae's side at TakeOver: WarGames 2020."),
            dict(era="AEW &middot; 2023",
                 name="The Outcasts",
                 members="Saraya, Toni Storm, Ruby Soho",
                 desc="Storm turned on January 18, 2023 by attacking Willow Nightingale with Saraya. "
                      "Ruby Soho joined at Revolution, and the group was named on March 10. Storm "
                      "turned on them at All Out to stop Soho spray-painting Kris Statlander."),
            dict(era="AEW &middot; 2023&ndash;2024",
                 name="Storm, Mariah May and Luther",
                 members="Toni Storm, Mariah May, Luther",
                 desc="Luther became her butler on October 25, 2023. May debuted on November 8 as "
                      "Storm's fan and became her protege, until she turned on Storm in July 2024."),
            dict(era="AEW &middot; 2025",
                 name="Timeless Love Bombs",
                 members="Toni Storm, Mina Shirakawa",
                 desc="Reached the final of the first AEW Women's World Tag Team Championship "
                      "tournament and lost to the Babes of Wrath, Willow Nightingale and Harley Cameron."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name, with a costume change that won three Best Gimmick awards.",
        cards=[
            dict(mono="RS", era="2009&ndash;2023", name="Rockstar Toni Storm",
                 desc="The punk-rock babyface of Progress, Stardom and NXT UK, where she worked as "
                      "Storm. She carried the look into her first AEW title reigns."),
            dict(mono="OC", era="AEW &middot; 2023", name="The Outcast",
                 desc="A heel run with Saraya and Ruby Soho, built on the idea of outsiders taking "
                      "over the AEW women's division."),
            dict(mono="TL", era="AEW &middot; 2023&ndash;present", name="Timeless Toni Storm",
                 desc="A Golden Age Hollywood starlet, named on October 4, 2023. Black-and-white "
                      "vignettes, a bob, Luther as butler, and story beats drawn from All About Eve "
                      "and What Ever Happened to Baby Jane? The Wrestling Observer named it Best "
                      "Gimmick in 2023, 2024 and 2025."),
            dict(mono="RR", era="AEW &middot; Dec 2024&ndash;Jan 2025", name="The Rockstar ruse",
                 desc="She came back on December 11, 2024 in the old Rockstar look, won a Casino "
                      "Gauntlet for a title shot, and revealed on January 25, 2025 that it was an act."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Gold Coast, England, Japan, NXT UK, SmackDown and AEW.",
        rows=[
            dict(year="2009", title="Debut at 13",
                 desc="First match on October 9 for a small Gold Coast promotion."),
            dict(year="2015", title="Progress debut",
                 desc="Loses to Elizabeth on April 14 after moving to England to train under Dean Allmark."),
            dict(year="2016", title="SWA World Champion",
                 desc="Beats Io Shirai in Stardom on July 24 and signs with the company in October."),
            dict(year="2017", title="Three tournaments and two titles",
                 desc="Wins the Cinderella Tournament, the first Progress Women's title, the 5STAR GP "
                      "and the World of Stardom title. Reaches the Mae Young Classic semifinal."),
            dict(year="2018", title="WWE and the Mae Young Classic",
                 desc="Loses the Progress and Stardom belts, signs with WWE on May 24, and wins the "
                      "Mae Young Classic at Evolution on October 28."),
            dict(year="2019", title="NXT UK Women's Champion",
                 desc="Beats Rhea Ripley at Blackpool on January 12 and holds the title until Cardiff on August 31."),
            dict(year="2020", title="Out of NXT UK",
                 desc="Loses an I Quit match to Kay Lee Ray in February, then returns as a heel in "
                      "NXT at TakeOver 31 and WarGames."),
            dict(year="2021", title="SmackDown, then gone",
                 desc="Debuts on SmackDown on July 23, loses to Charlotte Flair on December 24, and "
                      "asks for and gets her release on December 29."),
            dict(year="2022", title="AEW and the interim title",
                 desc="Debuts and signs on March 30, loses to Thunder Rosa at Forbidden Door, and "
                      "wins the interim title at All Out."),
            dict(year="2023", title="The Outcasts, then Timeless",
                 desc="Regains the title at Double or Nothing, loses it to Shida, forms and leaves "
                      "The Outcasts, becomes Timeless, and wins a third reign at Full Gear."),
            dict(year="2024", title="Wembley loss",
                 desc="Defends through spring, returns to Stardom in April, loses the title to "
                      "Mariah May at All In, and makes her CMLL debut in October."),
            dict(year="2025", title="Fourth reign",
                 desc="Beats May in Brisbane and at Revolution, beats Mercedes Mone at All In: Texas, "
                      "and loses the title at All Out in September."),
            dict(year="2026", title="Revolution, then silence",
                 desc="Beats Marina Shafir on March 15 and is written off TV. As of November she has "
                      "not wrestled again."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names her title history keeps returning to.",
        cards=[
            dict(name="Mariah May",
                 desc="Fan, protege, then the woman who took her title at Wembley in 2024. Storm won "
                      "it back in Brisbane and ended the trilogy at Revolution 2025."),
            dict(name="Jamie Hayter",
                 desc="Took the interim title from her at Full Gear 2022. Storm won it back at Double "
                      "or Nothing 2023."),
            dict(name="Hikaru Shida",
                 desc="Took the title from her on Dynamite 200. Storm regained it at Full Gear 2023 "
                      "in the first Timeless title win."),
            dict(name="Rhea Ripley",
                 desc="Beat her in the 2018 final for the first NXT UK Women's title. Storm took that "
                      "title from her at Blackpool in 2019."),
            dict(name="Io Shirai",
                 desc="Storm took the SWA title from her in 2016 and beat her in the 2018 Mae Young "
                      "Classic final."),
            dict(name="Kay Lee Ray",
                 desc="Ended her NXT UK reign at Cardiff in 2019 and beat her in an I Quit match in "
                      "Storm's last NXT UK match."),
            dict(name="Saraya",
                 desc="Her Outcasts partner, who pinned her at All In 2023 and beat her again at "
                      "Grand Slam."),
            dict(name="Kris Statlander",
                 desc="Ended the fourth reign at All Out 2025 and retained against her at WrestleDream."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Video games, a magazine cover and a film premiere brawl.",
        rows=[
            dict(when="2019", title="WWE 2K20", kind="Game",
                 desc="Playable as Toni Storm."),
            dict(when="2022", title="WWE 2K22", kind="Game",
                 desc="Playable as Toni Storm."),
            dict(when="2022", title="Fitness Gurls", kind="Print",
                 desc="Cover subject, August 2022."),
            dict(when="2023&ndash;", title="AEW Fight Forever", kind="Game",
                 desc="Added as downloadable content."),
            dict(when="2024&ndash;25", title="Queen of the Ring premiere", kind="TV",
                 desc="Storm and Mariah May staged a brawl at the film's premiere during their feud."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("4",    "AEW women's world reigns, a record"),
            ("612",  "Day SWA reign, a record"),
            ("2017", "Cinderella and 5STAR GP double"),
        ],
        rows=[
            dict(name="Most AEW Women's World Championship reigns",
                 sub="Four, from 2022 to 2025."),
            dict(name="Longest SWA World Championship reign",
                 sub="612 days, starting July 24, 2016."),
            dict(name="First to win the Cinderella Tournament and 5STAR GP in one year",
                 sub="Stardom, 2017."),
            dict(name="Inaugural Progress Women's Champion",
                 sub="May 28, 2017, Camden, London."),
            dict(name="Wrestling Observer Best Gimmick, three years running",
                 sub="2023, 2024 and 2025, for Timeless Toni Storm."),
            dict(name="PWI Women's 250 No. 1 and Woman of the Year",
                 sub="Both in 2024. PWI also named her Most Popular Wrestler for 2025."),
            dict(name="ESPN Women's Wrestler of the Year",
                 sub="2024, tied with Roxanne Perez. ESPN also named the Mariah May feud a best storyline of 2025."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Toni_Storm"),
        dict(k="Wikipedia", v="AEW Women's World Championship",
             href="https://en.wikipedia.org/wiki/AEW_Women%27s_World_Championship"),
        dict(k="WWE.com", v="Mae Young Classic final, Evolution 2018",
             href="https://www.wwe.com/shows/wweevolution/2018/toni-storm-io-shirai-results"),
        dict(k="Wikipedia", v="Progress Women's Championship history",
             href="https://en.wikipedia.org/wiki/Progress_Wrestling_World_Women%27s_Championship"),
        dict(k="Sports Illustrated", v="Fourth AEW title, Grand Slam Australia",
             href="https://www.si.com/fannation/wrestling/aew/timeless-toni-storm-becomes-four-time-aew-women-s-champion-at-grand-slam-australia"),
        dict(k="WrestleZone", v="The Hollywood Ending match, Revolution 2025",
             href="https://wrestlezone.com/news/1547420-toni-storm-and-mariah-mays-hollywood-ending-is-a-bloody-horror-movie"),
        dict(k="Wrestling Inc", v="Status report, October 29, 2026",
             href="https://www.wrestlinginc.com/2300633/toni-storm-teased-aew-return-former-womens-champion-tapes/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/toni-storm.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Toni Storm still wrestling in 2026?",
            a="Not since March. Her most recent match was a win over Marina Shafir at AEW Revolution "
              "on <b>March 15, 2026</b>. AEW wrote her off with a backstage attack angle on the next "
              "Dynamite. Reports say the absence is not an injury. Tapes at WrestleDream in October "
              "teased a return, but as of November 9, 2026 Fightful reported an in-ring return was "
              "not imminent.",
            q_ld="Is Toni Storm still wrestling in 2026?",
            a_ld="Toni Storm has not wrestled since beating Marina Shafir at AEW Revolution on March "
                 "15, 2026. AEW wrote her off television with a backstage attack storyline, and "
                 "reports say the absence is not injury-related. As of late October 2026, Fightful "
                 "Select reported that her in-ring return was not imminent."),
        dict(
            q="How many times has Toni Storm been AEW Women's World Champion?",
            a="<b>Four</b>, the most of anyone. The interim title at All Out 2022 (later counted as a "
              "full reign), Double or Nothing 2023, Full Gear 2023, and Grand Slam Australia in "
              "February 2025. Her longest reign was 281 days.",
            q_ld="How many times has Toni Storm been AEW Women's World Champion?",
            a_ld="Toni Storm has held the AEW Women's World Championship four times, a record. She "
                 "won it at All Out 2022 (an interim reign later recognized as official), Double or "
                 "Nothing 2023, Full Gear 2023 and Grand Slam Australia on February 15, 2025."),
        dict(
            q="Did Toni Storm win the Mae Young Classic?",
            a="Yes, in 2018. She beat Jinny, Hiroyo Matsumoto, Mia Yim and Meiko Satomura, then Io "
              "Shirai in the final at WWE Evolution on <b>October 28, 2018</b>. In 2017 she had lost "
              "in the semifinals to Kairi Sane.",
            q_ld="Did Toni Storm win the Mae Young Classic?",
            a_ld="Yes. Toni Storm won the 2018 Mae Young Classic, beating Io Shirai in the final at "
                 "WWE Evolution on October 28, 2018. She had reached the semifinals of the 2017 "
                 "tournament, losing to Kairi Sane."),
        dict(
            q="Why did Toni Storm leave WWE?",
            a="She asked to leave. Storm requested her release on <b>December 29, 2021</b>, five days "
              "after losing to Charlotte Flair on SmackDown, and WWE granted it immediately. In a "
              "2022 interview she said she felt disrespected and that WWE had worn down her love of "
              "wrestling. She debuted in AEW on March 30, 2022.",
            q_ld="Why did Toni Storm leave WWE?",
            a_ld="Toni Storm requested her release from WWE on December 29, 2021, and WWE granted it "
                 "immediately. She later said she felt disrespected and that WWE had worn down her "
                 "love of wrestling. She joined AEW on March 30, 2022."),
        dict(
            q="What is Timeless Toni Storm?",
            a="Her AEW character since October 2023: a Golden Age Hollywood starlet with "
              "black-and-white vignettes, a bobbed haircut and a butler named Luther. The Wrestling "
              "Observer named it Best Gimmick in <b>2023, 2024 and 2025</b>.",
            q_ld="What is the Timeless Toni Storm character?",
            a_ld="Timeless Toni Storm is the Golden Age Hollywood starlet character Toni Storm has "
                 "played in AEW since October 2023, with black-and-white vignettes, a bobbed haircut "
                 "and her butler Luther. It won the Wrestling Observer Best Gimmick award in 2023, "
                 "2024 and 2025."),
        dict(
            q="What happened between Toni Storm and Mariah May?",
            a="May debuted in November 2023 as Storm's fan and became her protege. She won the Owen "
              "Hart Cup in July 2024, turned on Storm, and beat her for the title at All In at "
              "Wembley on August 25, 2024. Storm regained it in Brisbane on February 15, 2025 and "
              "won the Hollywood Ending match at Revolution on March 9, 2025.",
            q_ld="What happened between Toni Storm and Mariah May?",
            a_ld="Mariah May began as Toni Storm's fan and protege in AEW, turned on her in July "
                 "2024, and won the AEW Women's World Championship from her at All In on August 25, "
                 "2024. Storm won the title back at Grand Slam Australia on February 15, 2025 and "
                 "beat May again in a Hollywood Ending match at Revolution on March 9, 2025."),
        dict(
            q="Was Toni Storm NXT UK Women's Champion?",
            a="Yes, once. She lost the 2018 tournament final for the first champion to Rhea Ripley, "
              "then beat Ripley for the title at TakeOver: Blackpool on <b>January 12, 2019</b>. Kay "
              "Lee Ray beat her at TakeOver: Cardiff on August 31, 2019.",
            q_ld="Was Toni Storm NXT UK Women's Champion?",
            a_ld="Yes. Toni Storm won the NXT UK Women's Championship from Rhea Ripley at NXT UK "
                 "TakeOver: Blackpool on January 12, 2019 and lost it to Kay Lee Ray at TakeOver: "
                 "Cardiff on August 31, 2019."),
        dict(
            q="What titles did Toni Storm win in Stardom?",
            a="The SWA World Championship, won from Io Shirai on July 24, 2016 and held a record "
              "<b>612 days</b>, and the World of Stardom Championship, won September 24, 2017 and lost "
              "to Kagetsu on June 9, 2018. She also won the 2017 Cinderella Tournament and 5STAR GP.",
            q_ld="What titles did Toni Storm win in Stardom?",
            a_ld="In Stardom, Toni Storm held the SWA World Championship for a record 612 days from "
                 "July 24, 2016 and the World of Stardom Championship from September 24, 2017 to June "
                 "9, 2018. She also won the 2017 Cinderella Tournament and the 2017 5STAR Grand Prix."),
        dict(
            q="Where is Toni Storm from?",
            a="She was born in <b>Auckland, New Zealand</b>, on October 19, 1995, and moved to the "
              "Gold Coast in Australia at four. She is billed from the Gold Coast.",
            q_ld="Where is Toni Storm from?",
            a_ld="Toni Storm was born in Auckland, New Zealand, on October 19, 1995, and grew up on "
                 "the Gold Coast in Australia, where she is billed from."),
        dict(
            q="Who is Toni Storm married to?",
            a="Wrestler <b>Juice Robinson</b>. They married in 2022. She made her NJPW debut at "
              "Resurgence on May 21, 2023, helping him against Fred Rosser.",
            q_ld="Who is Toni Storm married to?",
            a_ld="Toni Storm married professional wrestler Juice Robinson in 2022."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Toni Rossall"),
        dict(label="Born", value="October 19, 1995", sub="Auckland, New Zealand &middot; age 31"),
        dict(label="Billed from", value="Gold Coast, Australia"),
        dict(label="Height", value="5&#8242;6&#8243;", sub="168 cm &middot; billed"),
        dict(label="Weight", value="143 lb", sub="65 kg &middot; billed"),
        dict(label="Trained by", value="Dean Allmark", sub="Liverpool, England"),
        dict(label="Debut", value="October 9, 2009", sub="Gold Coast, aged 13"),
        dict(label="Last match", value="March 15, 2026",
             sub="W vs. Marina Shafir, AEW Revolution"),
        dict(label="Finisher", value="Storm Zero",
             sub="snap piledriver &middot; earlier a sit-out double underhook powerbomb"),
        dict(label="World titles", value="4", sub="AEW Women's World Championship"),
        dict(label="Also known as", value="Timeless &middot; Storm"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1995-10-19",
    bornplace="Auckland, New Zealand",
    nationality="New Zealand",
    height_cm=168,
    weight_kg=65,
    ld=dict(
        alternateName=["Toni Rossall", "Timeless Toni Storm", "Storm"],
        award=["AEW Women's World Championship (4 reigns, 2022-2025)",
               "NXT UK Women's Championship (1 reign, 2019)",
               "World of Stardom Championship (1 reign, 2017-2018)",
               "SWA World Championship (1 reign, 612 days)",
               "Progress Women's Championship (inaugural, 2017-2018)",
               "Mae Young Classic (2018)",
               "Cinderella Tournament (2017)",
               "5STAR Grand Prix (2017)",
               "Wrestling Observer Best Gimmick (2023, 2024, 2025)",
               "PWI Woman of the Year (2024)"],
        knowsAbout=["Professional wrestling", "All Elite Wrestling", "WWE", "World Wonder Ring Stardom"],
        description="Toni Storm is a New Zealand-born professional wrestler raised in Australia. "
                    "She is a record four-time AEW Women's World Champion, the 2018 Mae Young "
                    "Classic winner, a former NXT UK Women's Champion, and a former World of "
                    "Stardom, SWA World and Progress Women's Champion. She has wrestled as "
                    "Timeless Toni Storm in AEW since 2023.",
        sameAs=["https://en.wikipedia.org/wiki/Toni_Storm",
                "https://progresswrestling.com/fighter/toni-storm/"],
    ),
)
