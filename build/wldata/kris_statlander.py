# -*- coding: utf-8 -*-
"""Kris Statlander - dossier data.

Compiled November 16, 2026, FROM data/kris-statlander.md (every claim is
sourced there). New page: no previous Wrestle Lore page existed. Status was
searched, not recalled: AEW's official title history lists her and Harley
Cameron ("Wrathlander") as AEW Women's World Tag Team Champions from Full Gear,
November 14, 2026 (single official source, flagged in the .md). She is also the
Pro-Wrestling: EVE Champion (since August 28, 2026).

Sections and deliberate omissions:
  * No Signature section: no sourced star ratings.
  * No walk-out theme band: "More Than a Woman" was her early theme per
    Wikipedia, but no current track and listen link was verified.
  * No height or weight: not verified in an opened source.
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total. record.total is the honest row count.
  * Undated bouts (Beyond 2018 wins, the 2019 Treasure Hunt, Owen Hart Cup
    rounds, undated TBS defenses, the June 2026 EVE International loss to Miyu
    Yamashita) stay in prose.
  * The All Out 2021 row is dated by the event; the opened source gave only
    "September 2021" (flagged in the .md).
  * Slot 10 is "feats".
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- Indies and a WWE extra date (2019)
    dict(result="L", date="2019-04-09", promo="WWE", type="tag",
         event="SmackDown Live", opponent="Billie Kay & Peyton Royce",
         stip="With Karissa as The Brooklyn Belles", title=""),
    dict(result="W", date="2019-05-26", promo="IWTV", landmark=True,
         event="Midwest Mixtape, Chicago", opponent="Orange Cassidy",
         stip="Singles. First woman to hold the title",
         title="Independent Wrestling Championship"),
    # ---- AEW, first run (2019-2022)
    dict(result="L", date="2019-11-19", promo="AEW", type="tag", landmark=True,
         event="AEW Dark", opponent="Riho & Britt Baker",
         stip="With Big Swole. AEW debut", title=""),
    dict(result="L", date="2019-11-27", promo="AEW", type="tag",
         event="Dynamite", opponent="Emi Sakura & Bea Priestley",
         stip="With Hikaru Shida", title=""),
    dict(result="W", date="2019-12-18", promo="AEW",
         event="Dynamite", opponent="Britt Baker",
         stip="Singles. Earned a title shot", title=""),
    dict(result="L", date="2020-01-08", promo="AEW",
         event="Dynamite", opponent="Riho",
         stip="Singles. Lost after interference", title="AEW Women's World Championship"),
    dict(result="L", date="2020-02-29", promo="AEW",
         event="Revolution", opponent="Nyla Rose",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="L", date="2021-09-05", promo="AEW",
         event="All Out", opponent="Britt Baker",
         stip="Singles", title="AEW Women's World Championship"),
    # ---- TBS Champion (2023)
    dict(result="W", date="2023-05-28", promo="AEW", landmark=True,
         event="Double or Nothing", opponent="Jade Cargill",
         stip="Open challenge, return from a torn ACL. Ended a 60-0 streak",
         title="TBS Championship"),
    dict(result="W", date="2023-09-03", promo="AEW",
         event="All Out", opponent="Ruby Soho",
         stip="Singles", title="TBS Championship"),
    dict(result="W", date="2023-09-13", promo="AEW",
         event="Rampage", opponent="Jade Cargill",
         stip="Singles. Rematch", title="TBS Championship"),
    dict(result="L", date="2023-11-18", promo="AEW", type="tag", landmark=True,
         event="Full Gear", opponent="Julia Hart & Skye Blue",
         stip="Three-way. Hart won; ended a 174-day reign", title="TBS Championship"),
    dict(result="L", date="2023-12-30", promo="AEW",
         event="Worlds End Zero Hour", opponent="Willow Nightingale",
         stip="Singles", title=""),
    # ---- Willow Nightingale and Stokely Hathaway (2024)
    dict(result="W", date="2024-03-03", promo="AEW", type="tag",
         event="Revolution", opponent="Julia Hart & Skye Blue",
         stip="With Willow Nightingale", title=""),
    dict(result="L", date="2024-08-25", promo="AEW", type="tag",
         event="All In Zero Hour, Wembley", opponent="Willow Nightingale & Tomohiro Ishii",
         stip="Mixed tag, with Stokely Hathaway", title=""),
    dict(result="W", date="2024-09-07", promo="AEW", landmark=True,
         event="All Out", opponent="Willow Nightingale",
         stip="Chicago street fight", title=""),
    dict(result="W", date="2024-10-30", promo="AEW",
         event="Fright Night Dynamite", opponent="Kamille",
         stip="Singles", title=""),
    dict(result="L", date="2024-11-23", promo="AEW",
         event="Full Gear", opponent="Mercedes Mone",
         stip="Singles", title="TBS Championship"),
    dict(result="L", date="2024-12-28", promo="AEW",
         event="Worlds End", opponent="Mercedes Mone",
         stip="Singles. Rematch", title="TBS Championship"),
    # ---- Road to the world title (2025)
    dict(result="L", date="2025-04-23", promo="AEW",
         event="Dynamite", opponent="Jamie Hayter",
         stip="Owen Hart Cup semifinal", title=""),
    dict(result="W", date="2025-06-25", promo="AEW", type="tag",
         event="Dynamite", opponent="Athena, Willow Nightingale & Thunder Rosa",
         stip="Four-way. Earned the top Casino Gauntlet spot at All In", title=""),
    dict(result="W", date="2025-07-04", promo="EVE", landmark=True,
         event="EVE 136: Mean Grrrls", opponent="Anita Vaughan",
         stip="Singles. Began a 336-day reign", title="EVE International Championship"),
    dict(result="W", date="2025-09-20", promo="AEW", type="tag", landmark=True,
         event="All Out, Toronto", opponent="Toni Storm, Jamie Hayter & Thekla",
         stip="Four-way. Pinned Storm", title="AEW Women's World Championship"),
    dict(result="W", date="2025-09-24", promo="AEW",
         event="Dynamite", opponent="Mina Shirakawa",
         stip="Singles. First defense", title="AEW Women's World Championship"),
    dict(result="W", date="2025-10-18", promo="AEW",
         event="WrestleDream", opponent="Toni Storm",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="L", date="2025-11-12", promo="AEW", type="tag",
         event="Dynamite", opponent="The opposing Blood and Guts team",
         stip="First women's Blood and Guts", title=""),
    dict(result="W", date="2025-11-22", promo="AEW", landmark=True,
         event="Full Gear", opponent="Mercedes Mone",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="W", date="2025-12-27", promo="AEW",
         event="Worlds End", opponent="Jamie Hayter",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="W", date="2026-01-28", promo="AEW",
         event="Dynamite", opponent="Thekla",
         stip="Singles", title="AEW Women's World Championship"),
    dict(result="L", date="2026-02-11", promo="AEW", landmark=True,
         event="Dynamite", opponent="Thekla",
         stip="Strap match. Ended a 144-day reign", title="AEW Women's World Championship"),
    # ---- 2026
    dict(result="W", date="2026-03-08", promo="EVE", landmark=True,
         event="Wrestle Queendom 8", opponent="Charlie (Dakota Kai)",
         stip="Singles. Three straight Saturday Night Fever piledrivers",
         title="EVE International Championship"),
    dict(result="L", date="2026-03-15", promo="AEW",
         event="Revolution", opponent="Thekla",
         stip="Two out of three falls, 1-2", title="AEW Women's World Championship"),
    dict(result="L", date="2026-04-29", promo="AEW", type="tag",
         event="Dynamite", opponent="Divine Dominion",
         stip="With Hikaru Shida", title="AEW Women's World Tag Team Championship"),
    dict(result="L", date="2026-05-24", promo="AEW", type="tag",
         event="Double or Nothing", opponent="Thekla, Hikaru Shida & Jamie Hayter",
         stip="Four-way. Shida turned on her", title="AEW Women's World Championship"),
    dict(result="W", date="2026-05-27", promo="AEW",
         event="Collision", opponent="Hikaru Shida",
         stip="Lights Out Philly Street Fight", title=""),
    dict(result="W", date="2026-08-28", promo="EVE", landmark=True,
         event="EVE 153", opponent="Session Moth Martina",
         stip="Open challenge. Her second EVE title", title="EVE Championship"),
    dict(result="W", date="2026-08-30", promo="AEW", type="tag",
         event="All In Buy In, London", opponent="Sisters of Sin",
         stip="With Harley Cameron", title=""),
    dict(result="W", date="2026-10-10", promo="AEW", type="tag",
         event="Collision: Grand Slam France", opponent="Divine Dominion & Sisters of Sin",
         stip="Three-way, with Harley Cameron. Pinned Julia Hart for a title shot", title=""),
    dict(result="W", date="2026-11-04", promo="AEW", type="tag", landmark=True,
         event="Dynamite", opponent="Thekla's Blood and Guts team",
         stip="Women's Blood and Guts, Team Willow. Julia Hart tapped", title=""),
    dict(result="W", date="2026-11-14", promo="AEW", type="tag", landmark=True,
         event="Full Gear", opponent="The Brawling Birds",
         stip="With Harley Cameron as Wrathlander", title="AEW Women's World Tag Team Championship"),
]

DATA = dict(
    slug="kris-statlander",
    name="Kris Statlander",
    realname="Kristen Stadtlander",
    epithet="The Galaxy's Greatest Alien",
    hook="Record, Titles & the Road From Andromeda",
    art="kris-statlander",

    meta_desc=("Kris Statlander: former AEW Women's World and TBS Champion, current AEW Women's "
               "World Tag Team Champion with Harley Cameron. Sourced record, two ACL comebacks, "
               "the alien years and the Jade Cargill upset."),
    og_desc=("Kris Statlander: the alien from Andromeda who ended Jade Cargill's 60-0 streak, "
             "won both AEW women's singles titles and now holds tag gold. Every row sourced."),
    tw_desc="Kris Statlander: TBS and AEW Women's World titles, two ACL comebacks, and Wrathlander tag gold. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2016",
    world_titles="1",
    vitals_tagline="Night Fever",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="TT", title="Women's tag title history", sub="AEW.com", tag="Read",
             href="https://www.allelitewrestling.com/aew-womens-world-tag-team-championship-history"),
        dict(ic="IW", title="IWTV title feature", sub="Alien Ascendant, 2019", tag="Read",
             href="https://independentwrestling.tv/news/2019-05-31/alien-ascendant-the-rise-of-the-new-iwtv-champion-kris-statlander"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="AEW Women's World Champion 2025&ndash;26 &middot; TBS Champion 2023 &middot; AEW Women's World Tag Team Champion",
    hero_tag="West Islip, New York &middot; <em>billed from the Andromeda Galaxy &middot; indies "
             "2016&ndash;2019, AEW 2019&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW Women's World Tag Team Champion",
    now_tail=(" &middot; with Harley Cameron as Wrathlander, from Full Gear on November 14, 2026 "
              "&middot; also Pro-Wrestling: EVE Champion"),
    hstats=[
        dict(value="60",  x=False, label="Win Streak She Ended"),
        dict(value="174", x=False, label="Day TBS Reign"),
        dict(value="144", x=False, label="Day World Title Reign"),
        dict(value="2",   x=True,  label="ACL Tears, Two Comebacks"),
    ],
    ghost_link="From Create A Pro's first female graduate to both AEW women's singles titles",
    vlabel="Est. 2016 &middot; West Islip, New York",
    mono="KS",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Kris Statlander</b> was born Kristen Stadtlander in West Islip, New York, on August 7, "
        "1995. She spent a year in college in New Jersey, then trained as a stunt double in "
        "Brooklyn. In 2016 she learned to wrestle under Pat Buck and Brian Myers at the Create A "
        "Pro Wrestling Academy in Hicksville, and she was its first female graduate. She debuted "
        "that November as Liza Viero.",

        "The indies knew her as the alien. She was billed from the Andromeda Galaxy and called "
        "herself the Galaxy's Greatest Alien, a character she said came from being a science nerd. "
        "She debuted for Beyond Wrestling in September 2018 by beating John Silver, and pinned MJF, "
        "Matt Cross and Kylie Rae before the year was out. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">woman to hold the IWTV Independent Wrestling Championship, May 26, 2019</span></span>'
        "In February 2019 she won Beyond's Treasure Hunt over Jordynne Grace, David Starr and Chris "
        "Dickinson. On May 26, 2019 she beat Orange Cassidy in Chicago for the IWTV title.",

        "AEW brought her in on Dark on November 19, 2019, and signed her that December. She beat "
        "Britt Baker for a title shot and lost to Riho in January 2020 and to Nyla Rose at "
        "Revolution. On June 10, 2020 she tore her ACL on a dive to the floor during Dynamite. She "
        "came back in March 2021 alongside Trent Beretta, Chuck Taylor and Orange Cassidy, and "
        "joined their Chaos group that November.",

        "Then it happened again. In August 2022 she tore the ACL and lateral meniscus in her other "
        "knee on AEW Dark and had surgery that September. She also dropped the alien act that "
        "year, saying it made her feel she was never fully taken seriously.",

        "She returned at Double or Nothing on May 28, 2023, nine months later, to answer Jade "
        "Cargill's open challenge. A tombstone piledriver won her the TBS Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">60&ndash;0</span>'
        '<span class="pull-cap">Jade Cargill\'s unbeaten streak, ended by Statlander at Double or Nothing 2023</span></span>'
        "It ended Cargill's 60-match winning streak and her 509-day reign. Statlander beat Cargill "
        "again in September and held the title 174 days, until Julia Hart won a three-way at Full "
        "Gear on November 18, 2023.",

        "In 2024 she teamed with Willow Nightingale, then turned on her at Double or Nothing and "
        "sided with Stokely Hathaway. She beat Nightingale in a Chicago street fight at All Out "
        "and later drifted back to the fans' side. Mercedes Mone beat her twice for the TBS title "
        "that winter.",

        "At All Out in Toronto on September 20, 2025 she pinned Toni Storm in a four-way with "
        "Jamie Hayter and Thekla to win the AEW Women's World Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">TBS+WW</span>'
        '<span class="pull-cap">first woman to hold both AEW women\'s singles titles</span></span>'
        "That made her the first woman to hold both AEW women's singles titles. She beat Storm, "
        "Mercedes Mone and Hayter in defenses before Thekla took the belt in a strap match on "
        "February 11, 2026, after 144 days.",

        "Her 2026 has been about tag teams. A run with Hikaru Shida ended when Shida turned on her "
        "at Double or Nothing. She then paired with Harley Cameron as Wrathlander, won a title "
        "shot in France and the women's Blood and Guts match on November 4. AEW lists the pair as "
        "AEW Women's World Tag Team Champions from Full Gear on November 14, 2026. She also holds "
        "the Pro-Wrestling: EVE Championship.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["AEW", "EVE", "IWTV", "WWE"],
        promo_labels={"AEW": "AEW", "EVE": "Pro-Wrestling: EVE", "IWTV": "IWTV", "WWE": "WWE"},
        stats=[
            ("1&times;", "AEW Women's World title"),
            ("1&times;", "TBS title"),
            ("1&times;", "AEW women's tag title"),
            ("2",        "EVE titles"),
            ("174",      "Day TBS reign"),
            ("2026",     "Most recent title win"),
        ],
        lead=("Every row is sourced in the research file, from a SmackDown extra date in April 2019 "
              "to the Full Gear tag title win on November 14, 2026. It is a documented subset, not "
              "a career count, and no win&ndash;loss total is printed because none was verified. "
              "Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3", "AEW titles held"),
            ("2", "Pro-Wrestling: EVE titles"),
            ("1", "IWTV title, the first woman"),
            ("6", "Other indie title reigns"),
        ],
        lead=("All three AEW women's titles: the world title, the TBS title and the tag titles. "
              "Plus EVE and IWTV gold."),
        rows=[
            dict(ic="A", name="AEW Women's World Championship", count="1",
                 sub="September 20, 2025, four-way at All Out in Toronto, pinned Toni Storm "
                     "&middot; defended against Mina Shirakawa, Storm, Mercedes Mone, Jamie Hayter "
                     "and Thekla &middot; lost to Thekla in a strap match on February 11, 2026 "
                     "&middot; <b>144 days</b>"),
            dict(ic="T", name="TBS Championship", count="1",
                 sub="May 28, 2023, from Jade Cargill at Double or Nothing, ending a 60-0 streak "
                     "&middot; lost to Julia Hart in a three-way at Full Gear on November 18, 2023 "
                     "&middot; <b>174 days</b>"),
            dict(ic="TT", name="AEW Women's World Tag Team Championship", count="1",
                 sub="With Harley Cameron as Wrathlander. November 14, 2026, at Full Gear, the "
                     "fourth reign in the title's history &middot; current"),
            dict(ic="E", name="Pro-Wrestling: EVE International Championship", count="1",
                 sub="July 4, 2025, from Anita Vaughan &middot; retained against Charlie (Dakota "
                     "Kai) on March 8, 2026 &middot; 336 days"),
            dict(ic="E", name="Pro-Wrestling: EVE Championship", count="1",
                 sub="August 28, 2026, from Session Moth Martina in an open challenge &middot; current"),
            dict(ic="IW", name="IWTV Independent Wrestling Championship", count="1",
                 sub="May 26, 2019, from Orange Cassidy at Midwest Mixtape in Chicago. The first "
                     "woman to hold it"),
            dict(ic="&#9733;", name="Beyond Wrestling Treasure Hunt 2019", count="1",
                 sub="Beat Jordynne Grace, David Starr and Chris Dickinson in February 2019"),
            dict(ic="i", name="Other indie titles", count="6",
                 sub="VPW Women's (twice), WSU World, interim WSU World, WSU Spirit, NYWC Starlet. "
                     "She also won the inaugural CAP Television Championship tournament in 2019"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Every team she has been part of, in order.",
        cards=[
            dict(era="WWE &middot; 2019",
                 name="The Brooklyn Belles",
                 members="Kris Statlander, Karissa",
                 desc="One extra-talent date on SmackDown Live, April 9, 2019. They lost to Billie "
                      "Kay and Peyton Royce."),
            dict(era="AEW &middot; 2021&ndash;2022",
                 name="Chaos",
                 members="Kris Statlander, Trent Beretta, Chuck Taylor, Orange Cassidy, Wheeler Yuta",
                 desc="She returned from her first ACL tear on March 31, 2021 at Trent's side and "
                      "joined the group that November."),
            dict(era="AEW &middot; 2023&ndash;2024",
                 name="Statlander and Willow Nightingale",
                 members="Kris Statlander, Willow Nightingale",
                 desc="No official team name was found. They beat Julia Hart and Skye Blue at "
                      "Revolution 2024. Statlander turned on Nightingale at Double or Nothing that May."),
            dict(era="AEW &middot; 2024",
                 name="With Stokely Hathaway",
                 members="Kris Statlander, Stokely Hathaway",
                 desc="Hathaway courted both women for months. Statlander sided with him in May 2024 "
                      "and lost a mixed tag with him at All In before they quietly split."),
            dict(era="AEW &middot; 2026",
                 name="Statlander and Hikaru Shida",
                 members="Kris Statlander, Hikaru Shida",
                 desc="Lost a women's tag title match to Divine Dominion on April 29, 2026. Shida "
                      "turned on her at Double or Nothing in May."),
            dict(era="AEW &middot; 2026&ndash;present",
                 name="Wrathlander",
                 members="Kris Statlander, Harley Cameron",
                 desc="Won at the All In Buy In, earned a title shot at Grand Slam France, won Blood "
                      "and Guts, and took the AEW Women's World Tag Team titles at Full Gear on "
                      "November 14, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names, and one character she outgrew.",
        cards=[
            dict(mono="LV", era="2016", name="Liza Viero",
                 desc="Her ring name at her November 2016 debut."),
            dict(mono="AL", era="2018&ndash;2022", name="The Galaxy's Greatest Alien",
                 desc="Billed from the Andromeda Galaxy. The character carried her through Beyond, "
                      "IWTV and her first AEW years. She said it came from being a big science nerd."),
            dict(mono="KS", era="2022&ndash;present", name="Kris Statlander",
                 desc="She dropped the alien in 2022, saying it kept people from taking her "
                      "seriously. The tombstone piledriver became Night Fever, after the Bee Gees "
                      "song she once walked out to."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Long Island, Beyond, two knee surgeries and three AEW titles.",
        rows=[
            dict(year="2016", title="Trained and debuted",
                 desc="First female graduate of the Create A Pro academy; debuts in November as Liza Viero."),
            dict(year="2018", title="Beyond Wrestling",
                 desc="Debuts in September with a win over John Silver and pins MJF before year's end."),
            dict(year="2019", title="Treasure Hunt, IWTV, AEW",
                 desc="Wins the Treasure Hunt, beats Orange Cassidy for the IWTV title on May 26, "
                      "and debuts in AEW on November 19."),
            dict(year="2020", title="Title shots, then the first ACL",
                 desc="Loses to Riho and Nyla Rose for the women's title, then tears her ACL on June 10."),
            dict(year="2021", title="Back with Chaos",
                 desc="Returns March 31, loses to Britt Baker at All Out, joins Chaos in November."),
            dict(year="2022", title="The second ACL",
                 desc="Tears her ACL and meniscus on AEW Dark in August and drops the alien character."),
            dict(year="2023", title="TBS Champion",
                 desc="Ends Jade Cargill's 60-0 streak at Double or Nothing and holds the belt 174 days."),
            dict(year="2024", title="Willow, then Stokely",
                 desc="Teams with and turns on Willow Nightingale, wins their All Out street fight, "
                      "and loses twice to Mercedes Mone."),
            dict(year="2025", title="Women's World Champion",
                 desc="Wins EVE International gold in July and the AEW Women's World title at All Out on September 20."),
            dict(year="2026", title="Tag gold",
                 desc="Loses the title to Thekla in February, retains EVE gold against Charlie, wins "
                      "the EVE title, and takes the women's tag titles with Harley Cameron on November 14."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names her title history keeps returning to.",
        cards=[
            dict(name="Jade Cargill",
                 desc="Statlander ended her 60-0 streak and 509-day reign for the TBS title in 2023, "
                      "then beat her again in the rematch."),
            dict(name="Thekla",
                 desc="Took the world title from her in a strap match on February 11, 2026 and beat "
                      "her again two falls to one at Revolution."),
            dict(name="Willow Nightingale",
                 desc="Partner, then target. Statlander turned on her in 2024 and won their Chicago "
                      "street fight at All Out."),
            dict(name="Mercedes Mone",
                 desc="Beat Statlander twice for the TBS title in late 2024. Statlander beat her at "
                      "Full Gear 2025 to keep the world title."),
            dict(name="Toni Storm",
                 desc="Pinned by Statlander for the world title at All Out 2025, then beaten again at WrestleDream."),
            dict(name="Julia Hart",
                 desc="Took the TBS title from her at Full Gear 2023. Statlander pinned her in France "
                      "and made her tap in Blood and Guts in 2026."),
            dict(name="Hikaru Shida",
                 desc="A 2026 partner who turned on her at Double or Nothing. Statlander won their "
                      "Philly street fight three days later."),
            dict(name="Jamie Hayter",
                 desc="Beat her in the 2025 Owen Hart Cup semifinal. Statlander retained against her "
                      "at Worlds End and later took the tag titles from Hayter's Brawling Birds."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Stunt work, a game she helped build and a Netflix game show.",
        rows=[
            dict(when="2016", title="Ladylike (MTV)", kind="TV",
                 desc="Uncredited stuntwoman in the series finale."),
            dict(when="2019", title="WWE 2K20", kind="Game",
                 desc="Motion capture work."),
            dict(when="2020&ndash;22", title="Being The Elite", kind="Web",
                 desc="Series regular."),
            dict(when="2021", title="Rhodes to the Top", kind="TV",
                 desc="Appeared on the reality series."),
            dict(when="2022", title="Floor Is Lava (Netflix)", kind="TV",
                 desc="Season 3, with Orange Cassidy and Chuck Taylor."),
            dict(when="2023", title="AEW Fight Forever", kind="Game",
                 desc="Playable as herself."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("60",  "Match streak she ended"),
            ("1st", "Woman with both AEW singles titles"),
            ("2",   "ACL tears, two returns"),
        ],
        rows=[
            dict(name="First woman to hold both AEW women's singles titles",
                 sub="TBS in 2023, Women's World in 2025."),
            dict(name="Ended Jade Cargill's 60-match winning streak",
                 sub="Double or Nothing, May 28, 2023, in her return match."),
            dict(name="First woman to hold the IWTV Independent Wrestling Championship",
                 sub="May 26, 2019, over Orange Cassidy."),
            dict(name="First female graduate of the Create A Pro Wrestling Academy",
                 sub="Hicksville, New York, 2016."),
            dict(name="Came back from two ACL tears",
                 sub="June 2020 and August 2022."),
            dict(name="Sports Illustrated No. 6 women's wrestler of 2019",
                 sub="PWI ranked her No. 26 in its Women's 150 in 2021."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Kris_Statlander"),
        dict(k="AEW.com", v="Women's World Tag Team title history",
             href="https://www.allelitewrestling.com/aew-womens-world-tag-team-championship-history"),
        dict(k="IWTV", v="Alien Ascendant, May 31, 2019",
             href="https://independentwrestling.tv/news/2019-05-31/alien-ascendant-the-rise-of-the-new-iwtv-champion-kris-statlander"),
        dict(k="F4W", v="TBS title win, Double or Nothing 2023",
             href="https://www.f4wonline.com/news/aew/kris-statlander-returns-wins-tbs-title-at-aew-double-or-nothing"),
        dict(k="POST Wrestling", v="AEW Women's World title win, All Out 2025",
             href="https://www.postwrestling.com/?p=122782"),
        dict(k="Fightful", v="Thekla wins the title, February 11, 2026",
             href="https://www.fightful.com/?p=288149"),
        dict(k="Fightful", v="Retains against Charlie at EVE, March 8, 2026",
             href="https://www.fightful.com/?p=292514"),
        dict(k="Fightful", v="Women's Blood and Guts, November 4, 2026",
             href="https://www.fightful.com/?p=337467"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/kris-statlander.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Kris Statlander a champion right now?",
            a="Yes. AEW lists her and Harley Cameron, as Wrathlander, as <b>AEW Women's World Tag "
              "Team Champions</b> from Full Gear on November 14, 2026. She also holds the "
              "Pro-Wrestling: EVE Championship, won August 28, 2026.",
            q_ld="Is Kris Statlander a champion right now?",
            a_ld="Yes. As of November 16, 2026, AEW lists Kris Statlander and Harley Cameron as AEW "
                 "Women's World Tag Team Champions from Full Gear on November 14, 2026. She also "
                 "holds the Pro-Wrestling: EVE Championship."),
        dict(
            q="Has Kris Statlander been AEW Women's World Champion?",
            a="Yes, once. She won a four-way at All Out in Toronto on <b>September 20, 2025</b>, "
              "pinning Toni Storm, and lost the title to Thekla in a strap match on February 11, "
              "2026 after 144 days.",
            q_ld="Has Kris Statlander been AEW Women's World Champion?",
            a_ld="Yes. Kris Statlander won the AEW Women's World Championship at All Out on September "
                 "20, 2025 and held it 144 days, losing it to Thekla on February 11, 2026."),
        dict(
            q="How did Kris Statlander win the TBS Championship?",
            a="She returned from a torn ACL at Double or Nothing on <b>May 28, 2023</b> to answer "
              "Jade Cargill's open challenge and won with a tombstone piledriver. It ended Cargill's "
              "60-match winning streak. Statlander held the title 174 days.",
            q_ld="How did Kris Statlander win the TBS Championship?",
            a_ld="Kris Statlander answered Jade Cargill's open challenge at AEW Double or Nothing on "
                 "May 28, 2023, in her return from a torn ACL, and won the TBS Championship, ending "
                 "Cargill's 60-match winning streak."),
        dict(
            q="Why was Kris Statlander billed as an alien?",
            a="Her early character was an alien from the <b>Andromeda Galaxy</b>, the Galaxy's "
              "Greatest Alien. She said it came from being a science nerd. She dropped it in 2022 "
              "because she felt it kept people from taking her seriously.",
            q_ld="Why was Kris Statlander billed as an alien?",
            a_ld="Kris Statlander wrestled as an alien billed from the Andromeda Galaxy, a character "
                 "she said came from being a science nerd. She dropped it in 2022, saying it kept "
                 "her from being taken seriously."),
        dict(
            q="How many times has Kris Statlander torn her ACL?",
            a="<b>Twice.</b> She tore her ACL on Dynamite on June 10, 2020 and returned in March "
              "2021. In August 2022 she tore the ACL and lateral meniscus in her other knee on AEW "
              "Dark, and returned to win the TBS title in May 2023.",
            q_ld="How many times has Kris Statlander torn her ACL?",
            a_ld="Twice. Kris Statlander tore her ACL on AEW Dynamite on June 10, 2020, and tore the "
                 "ACL and lateral meniscus in her other knee on AEW Dark in August 2022."),
        dict(
            q="When did Kris Statlander debut in AEW?",
            a="On AEW Dark on <b>November 19, 2019</b>, teaming with Big Swole against Riho and Britt "
              "Baker. She signed with AEW that December.",
            q_ld="When did Kris Statlander debut in AEW?",
            a_ld="Kris Statlander debuted in AEW on AEW Dark on November 19, 2019 and signed with the "
                 "company in December 2019."),
        dict(
            q="Who are Kris Statlander's tag team partners?",
            a="Willow Nightingale in 2023&ndash;2024, Hikaru Shida in spring 2026, and Harley "
              "Cameron as <b>Wrathlander</b>, her current team and tag champions. Earlier she ran "
              "with Chaos and teamed with Karissa on one SmackDown date in 2019.",
            q_ld="Who are Kris Statlander's tag team partners?",
            a_ld="Kris Statlander has teamed with Willow Nightingale, Hikaru Shida and Harley "
                 "Cameron, with whom she won the AEW Women's World Tag Team Championship in "
                 "November 2026 as Wrathlander."),
        dict(
            q="Did Kris Statlander beat Dakota Kai?",
            a="Yes. Kai, wrestling as Charlie, challenged her for the EVE International "
              "Championship at Wrestle Queendom 8 on <b>March 8, 2026</b>. Statlander retained with "
              "three straight Saturday Night Fever piledrivers.",
            q_ld="Did Kris Statlander beat Dakota Kai?",
            a_ld="Yes. Kris Statlander beat Charlie, formerly Dakota Kai, to retain the Pro-Wrestling: "
                 "EVE International Championship at Wrestle Queendom 8 on March 8, 2026."),
        dict(
            q="Where is Kris Statlander from?",
            a="She was born in <b>West Islip, New York</b>, on August 7, 1995. She was billed from "
              "the Andromeda Galaxy during her alien years and from Long Island since.",
            q_ld="Where is Kris Statlander from?",
            a_ld="Kris Statlander was born in West Islip, New York, on August 7, 1995."),
        dict(
            q="Who trained Kris Statlander?",
            a="<b>Pat Buck and Brian Myers</b>, at the Create A Pro Wrestling Academy in Hicksville, "
              "New York, in 2016. She was the academy's first female graduate.",
            q_ld="Who trained Kris Statlander?",
            a_ld="Kris Statlander trained under Pat Buck and Brian Myers at the Create A Pro Wrestling "
                 "Academy in Hicksville, New York, and was its first female graduate."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Kristen Stadtlander"),
        dict(label="Born", value="August 7, 1995", sub="West Islip, New York &middot; age 31"),
        dict(label="Billed from", value="The Andromeda Galaxy", sub="later Long Island, New York"),
        dict(label="Trained by", value="Pat Buck &amp; Brian Myers", sub="Create A Pro, Hicksville"),
        dict(label="Debut", value="November 2016", sub="as Liza Viero"),
        dict(label="AEW debut", value="November 19, 2019", sub="AEW Dark"),
        dict(label="Finisher", value="Saturday Night Fever",
             sub="tombstone piledriver &middot; also Area 451, a 450 splash"),
        dict(label="World titles", value="1", sub="AEW Women's World Championship"),
        dict(label="Current gold", value="AEW women's tag titles", sub="with Harley Cameron &middot; EVE Championship"),
        dict(label="Also known as", value="Liza Viero &middot; Kristen &middot; Kris Stadtlander"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1995-08-07",
    bornplace="West Islip, New York, U.S.",
    nationality="American",
    ld=dict(
        alternateName=["Kristen Stadtlander", "Liza Viero", "Kris Stadtlander", "Kristen"],
        award=["AEW Women's World Championship (1 reign, 2025-2026)",
               "AEW TBS Championship (1 reign, 2023)",
               "AEW Women's World Tag Team Championship (with Harley Cameron, 2026)",
               "Pro-Wrestling: EVE International Championship (1 reign)",
               "Pro-Wrestling: EVE Championship (2026)",
               "IWTV Independent Wrestling Championship (2019)",
               "Beyond Wrestling Treasure Hunt (2019)"],
        knowsAbout=["Professional wrestling", "All Elite Wrestling", "Beyond Wrestling"],
        description="Kris Statlander is an American professional wrestler signed to All Elite "
                    "Wrestling. She is a former AEW Women's World Champion and TBS Champion, the "
                    "first woman to hold both, and an AEW Women's World Tag Team Champion with "
                    "Harley Cameron. She first wrestled as an alien billed from the Andromeda Galaxy.",
        sameAs=["https://en.wikipedia.org/wiki/Kris_Statlander"],
    ),
)
