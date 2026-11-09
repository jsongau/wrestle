# -*- coding: utf-8 -*-
"""Konosuke Takeshita - dossier data.

Compiled November 9, 2026, FROM data/konosuke-takeshita.md (every claim is sourced
there). New page: no old Wrestle Lore page existed. Status was searched, not
recalled: as of 2026-11-09 he holds no title, is under a non-exclusive triple
contract (AEW, NJPW, DDT), is in NJPW's Hontai unit, and his most recent
documented match is the WrestleDream Clockwork Carnage main event on October 18,
2026 (PostWrestling). He lost the NJPW World Television Championship to Shun
Skywalker at Destruction in Kobe on September 27, 2026 (flagged in the .md).

Sections and deliberate omissions:
  * No Signature section: no Meltzer star rating was opened in a source this pass.
  * No walk-out theme band: entrance theme not verified.
  * No x_url / ig_url: handles not verified, omitted rather than guessed.
  * No career win-loss total: none verified. record.total is the honest row count.
  * Slot 10 is "feats" (awards, youngest KO-D champion, G1 35 history).
  * All Out 2023 and WrestleDream 2023 wins over Kenny Omega appear in prose only:
    their day dates were not verified, so they get no record rows.
  * Promotion key "IND" carries DDT and one CMLL show; dossier.css has no DDT chip.
  * world_titles counts the IWGP World Heavyweight reign only. KO-D Openweight is
    DDT's top title but is not counted as a world title here.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    dict(result="L", date="2012-08-18", promo="IND", landmark=True,
         event="Budokan Peter Pan (DDT)", opponent="El Generico",
         stip="Singles, official debut at 17", title=""),
    dict(result="W", date="2014-09-28", promo="IND", type="tag", landmark=True,
         event="DDT", opponent="Kenny Omega & Kota Ibushi",
         stip="Tag, with Tetsuya Endo, Omega calls him the Future of DDT",
         title="KO-D Tag Team Championship"),
    dict(result="W", date="2016-05-29", promo="IND", landmark=True,
         event="DDT", opponent="Daisuke Sasaki",
         stip="Singles, won on his 21st birthday, youngest champion ever",
         title="KO-D Openweight Championship"),
    dict(result="L", date="2016-08-28", promo="IND",
         event="DDT", opponent="Shuji Ishikawa",
         stip="Singles, first reign ends", title="KO-D Openweight Championship"),
    dict(result="W", date="2017-03-20", promo="IND",
         event="Judgement 2017", opponent="Harashima",
         stip="Singles, second reign begins", title="KO-D Openweight Championship"),
    dict(result="L", date="2018-04-29", promo="IND",
         event="Max Bump 2018", opponent="Shigehiro Irie",
         stip="Singles, ends a reign of nine-plus defenses, a title record",
         title="KO-D Openweight Championship"),
    dict(result="W", date="2019-02-17", promo="IND",
         event="Judgement 2019", opponent="Daisuke Sasaki",
         stip="Singles, third reign begins", title="KO-D Openweight Championship"),
    dict(result="L", date="2019-04-04", promo="IND",
         event="DDT", opponent="Daisuke Sasaki",
         stip="Singles, third reign ends", title="KO-D Openweight Championship"),
    dict(result="W", date="2019-05-19", promo="IND",
         event="King of DDT 2019 final", opponent="Soma Takao",
         stip="Tournament final", title=""),
    dict(result="W", date="2019-07-15", promo="IND",
         event="Wrestle Peter Pan 2019", opponent="Tetsuya Endo",
         stip="Singles, fourth reign begins", title="KO-D Openweight Championship"),
    dict(result="W", date="2019-12-30", promo="IND",
         event="D-Oh Grand Prix 2019 final", opponent="Go Shiozaki",
         stip="Tournament final", title=""),
    dict(result="L", date="2020-02-23", promo="IND",
         event="Into The Fight 2020", opponent="Chris Brookes",
         stip="Singles, decides the inaugural champion", title="DDT Universal Championship"),
    dict(result="W", date="2021-07-04", promo="IND",
         event="King of DDT 2021 final", opponent="Yuji Hino",
         stip="Tournament final, second King of DDT", title=""),
    dict(result="W", date="2021-08-21", promo="IND", landmark=True,
         event="Wrestle Peter Pan 2021", opponent="Jun Akiyama",
         stip="Singles, fifth reign begins", title="KO-D Openweight Championship"),
    dict(result="L", date="2022-07-13", promo="AEW",
         event="Fyter Fest", opponent="Jon Moxley",
         stip="Interim world title eliminator", title=""),
    dict(result="L", date="2023-01-11", promo="AEW",
         event="AEW Dynamite, Los Angeles", opponent="Bryan Danielson",
         stip="Singles, Regal Stretch", title=""),
    dict(result="W", date="2023-08-27", promo="AEW", type="tag",
         event="All In, Wembley", opponent="Kenny Omega's team",
         stip="Six-man tag, first of three PPV wins over Omega in about two months", title=""),
    dict(result="W", date="2024-02-07", promo="AEW",
         event="AEW Dynamite", opponent="Chris Jericho",
         stip="Singles, ends their feud", title=""),
    dict(result="L", date="2024-08-15", promo="NJPW",
         event="G1 Climax 34", opponent="Yota Tsuji",
         stip="B Block playoff", title=""),
    dict(result="W", date="2024-10-12", promo="AEW", landmark=True,
         event="WrestleDream", opponent="Will Ospreay & Ricochet",
         stip="Three-way, first reign begins", title="AEW International Championship"),
    dict(result="W", date="2024-11-23", promo="AEW",
         event="Full Gear", opponent="Ricochet",
         stip="Singles, defense", title="AEW International Championship"),
    dict(result="W", date="2024-12-28", promo="AEW",
         event="Worlds End", opponent="Powerhouse Hobbs",
         stip="Singles, defense", title="AEW International Championship"),
    dict(result="W", date="2025-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom 19, Tokyo Dome", opponent="Shingo Takagi",
         stip="Winner-takes-all, his International title also at stake",
         title="NEVER Openweight Championship"),
    dict(result="W", date="2025-01-05", promo="NJPW",
         event="Wrestle Dynasty, Tokyo Dome", opponent="Tomohiro Ishii",
         stip="Singles, defense", title="NEVER Openweight Championship"),
    dict(result="W", date="2025-02-28", promo="IND",
         event="CMLL, Arena México", opponent="Ángel de Oro",
         stip="Singles, CMLL debut, defense", title="NEVER Openweight Championship"),
    dict(result="L", date="2025-03-09", promo="AEW", landmark=True,
         event="Revolution", opponent="Kenny Omega",
         stip="Singles, the 148-day reign ends", title="AEW International Championship"),
    dict(result="W", date="2025-04-05", promo="NJPW",
         event="Sakura Genesis", opponent="Ryohei Oiwa",
         stip="Singles, defense", title="NEVER Openweight Championship"),
    dict(result="W", date="2025-04-11", promo="NJPW",
         event="Windy City Riot", opponent="Hiroshi Tanahashi",
         stip="Singles, Tanahashi's final US match", title="NEVER Openweight Championship"),
    dict(result="L", date="2025-06-15", promo="NJPW",
         event="Dominion 6.15, Osaka-jo Hall", opponent="Boltin Oleg",
         stip="Singles, the 162-day reign ends", title="NEVER Openweight Championship"),
    dict(result="W", date="2025-08-17", promo="NJPW", landmark=True,
         event="G1 Climax 35 final", opponent="EVIL",
         stip="Tournament final, first AEW- and DDT-contracted G1 winner", title=""),
    dict(result="W", date="2025-10-13", promo="NJPW", landmark=True,
         event="King of Pro-Wrestling", opponent="Zack Sabre Jr.",
         stip="Singles, G1 title-shot cash-in", title="IWGP World Heavyweight Championship"),
    dict(result="W", date="2025-11-02", promo="NJPW",
         event="Final Homecoming", opponent="Hirooki Goto",
         stip="Singles, defense", title="IWGP World Heavyweight Championship"),
    dict(result="L", date="2025-12-27", promo="AEW",
         event="Worlds End", opponent="Kazuchika Okada",
         stip="Continental Classic semifinal", title=""),
    dict(result="L", date="2026-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom 20, Tokyo Dome", opponent="Yota Tsuji",
         stip="Winner-takes-all, taps to a Boston crab; 83-day reign ends",
         title="IWGP World Heavyweight Championship"),
    dict(result="D", date="2026-02-14", promo="AEW",
         event="Grand Slam: Australia", opponent="Jon Moxley",
         stip="Time-limit draw", title="AEW Continental Championship"),
    dict(result="W", date="2026-02-27", promo="NJPW", landmark=True,
         event="The New Beginning USA, Trenton", opponent="El Phantasmo",
         stip="Singles, first reign begins", title="NJPW World Television Championship"),
    dict(result="L", date="2026-03-15", promo="AEW",
         event="Revolution", opponent="Jon Moxley",
         stip="No time limit", title="AEW Continental Championship"),
    dict(result="D", date="2026-04-04", promo="NJPW",
         event="Sakura Genesis", opponent="Shota Umino",
         stip="Time-limit draw, retains", title="NJPW World Television Championship"),
    dict(result="L", date="2026-04-12", promo="AEW", type="tag",
         event="Dynasty", opponent="The Young Bucks",
         stip="Tag, with Kazuchika Okada, he lets the Meltzer Driver land on Okada", title=""),
    dict(result="W", date="2026-05-04", promo="NJPW",
         event="Wrestling Dontaku, Night 2", opponent="Chase Owens",
         stip="Singles, defense", title="NJPW World Television Championship"),
    dict(result="L", date="2026-05-13", promo="AEW",
         event="AEW Dynamite", opponent="Darby Allin",
         stip="Singles, refuses Don Callis's help", title="AEW World Championship"),
    dict(result="W", date="2026-05-24", promo="AEW", landmark=True,
         event="Double or Nothing", opponent="Kazuchika Okada",
         stip="Singles, second reign begins; out of the Don Callis Family that night",
         title="AEW International Championship"),
    dict(result="W", date="2026-06-14", promo="NJPW",
         event="Dominion 6.14, Osaka-jo Hall", opponent="Sanada",
         stip="Singles, defense", title="NJPW World Television Championship"),
    dict(result="L", date="2026-07-08", promo="AEW",
         event="Dynamite: Beach Break", opponent="Kyle Fletcher",
         stip="Singles, the 45-day reign ends", title="AEW International Championship"),
    dict(result="L", date="2026-07-11", promo="NJPW",
         event="G1 Climax 36, Night 1", opponent="Yota Tsuji",
         stip="A Block opener", title=""),
    dict(result="W", date="2026-08-11", promo="IND",
         event="Peter Pan (DDT)", opponent="Kaisei Takechi",
         stip="Singles", title=""),
    dict(result="L", date="2026-08-30", promo="AEW",
         event="All In: London, Wembley", opponent="Kazuchika Okada & Kyle Fletcher",
         stip="Three-way, Okada pins Fletcher", title="AEW International Championship"),
    dict(result="L", date="2026-09-27", promo="NJPW",
         event="Destruction in Kobe", opponent="Shun Skywalker",
         stip="Singles, the 212-day reign ends", title="NJPW World Television Championship"),
    dict(result="L", date="2026-10-18", promo="AEW",
         event="WrestleDream, Orlando", opponent="Will Ospreay (c) and six others",
         stip="Clockwork Carnage, eliminates Mike Bailey, then falls to Okada's Rainmaker",
         title="AEW World Championship"),
]

DATA = dict(
    slug="konosuke-takeshita",
    name="Konosuke Takeshita",
    realname="Konosuke Takeshita",
    epithet="The Alpha",
    hook="Record & Titles",
    art="konosuke-takeshita",

    meta_desc=("Konosuke Takeshita: five-time KO-D Openweight Champion, two-time AEW International "
               "Champion, G1 Climax 35 winner and former IWGP World Heavyweight Champion. Full "
               "record, titles and status as of November 2026."),
    og_desc=("The Alpha: DDT's youngest KO-D Openweight Champion, the 2025 G1 Climax winner and a "
             "wrestler under contract to AEW, NJPW and DDT at the same time."),
    tw_desc="Konosuke Takeshita: KO-D, AEW International, NEVER, IWGP World and G1 Climax 35.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2012",
    height_imp="6&#8242;2&#8243;",
    weight_lb="251",
    world_titles="1",
    vitals_tagline="The Alpha",
    support_note="Merch &middot; Watch &middot; Read",
    sp_items=[
        dict(ic="AEW", title="AEW Shop", sub="Official tees · Shop AEW",
             tag="Shop", href="https://shop.aew.com/"),
        dict(ic="NJ", title="NJPW", sub="Hontai · NJPW1972.com",
             tag="Visit", href="https://www.njpw1972.com/"),
        dict(ic="DDT", title="DDT Pro-Wrestling", sub="Wrestle Universe",
             tag="Watch", href="https://www.wrestle-universe.com/wrestlers/t7JH6orba4y89KQ8Yv1mRw"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Konosuke_Takeshita"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="The Alpha &middot; The Future of DDT",
    hero_tag="Osaka, Japan &middot; <em>DDT &middot; AEW &middot; NJPW &middot; 2012&ndash;present</em>",
    now_label="NOW",
    now_bold="Triple-contracted: AEW, NJPW and DDT",
    now_tail=(" &middot; NJPW Hontai &middot; last seen in the WrestleDream Clockwork Carnage "
              "main event, October 18, 2026"),
    hstats=[
        dict(value="5", x=True,  label="KO-D Openweight Reigns"),
        dict(value="2", x=True,  label="AEW International Reigns"),
        dict(value="1", x=False, label="G1 Climax Win (2025)"),
        dict(value="3", x=False, label="Promotions Under Contract"),
    ],
    ghost_link="From a 17-year-old DDT debut to a G1 Climax win and the IWGP World title",
    vlabel="Est. 2012 &middot; Osaka, Japan",
    mono="KT",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Konosuke Takeshita</b> works for three companies at once. He is under contract to AEW, "
        "New Japan Pro-Wrestling and DDT Pro-Wrestling, the Tokyo promotion that trained him and "
        "debuted him in 2012. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5&times;</span>'
        '<span class="pull-cap">KO-D Openweight Champion, the first reign won on his 21st birthday</span></span>'
        "He won DDT's top prize, the KO-D Openweight Championship, five times. The first came on "
        "May 29, 2016, his 21st birthday, which made him the youngest champion in the title's "
        "history. His second reign ran from March 2017 to April 2018 and set the title record with "
        "nine-plus defenses.",

        "AEW confirmed his signing on November 19, 2022. Six months later he attacked Kenny Omega "
        "at Double or Nothing and joined the Don Callis Family, and Callis gave him a new name: "
        "The Alpha. He beat Omega on three pay-per-views in about two months in 2023. He won the "
        "AEW International Championship in a three-way over Will Ospreay and Ricochet at "
        "WrestleDream on October 12, 2024, then took it to the Tokyo Dome and won the NEVER "
        "Openweight Championship from Shingo Takagi at Wrestle Kingdom 19. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">G1 35</span>'
        '<span class="pull-cap">winner, August 17, 2025, the first AEW- and DDT-contracted wrestler to win it</span></span>'
        "On August 17, 2025 he beat EVIL in the G1 Climax 35 final, the first contracted AEW and "
        "DDT wrestler to win the tournament. He cashed in the title shot on October 13, 2025, "
        "beating Zack Sabre Jr. for the IWGP World Heavyweight Championship.",

        "One point most summaries get wrong is that New Japan signed him away from AEW. It did "
        "not. His NJPW contract was announced after Wrestle Dynasty on January 5, 2025, and he "
        "kept his AEW and DDT deals. He described the arrangement himself in October 2025: "
        "&ldquo;I&rsquo;m triple contracted, but not exclusive.&rdquo; He added that he can be on "
        "any tour he is called for. In August 2026 he was still described as holding all three "
        "contracts.",

        "His 2026 has been a year of short reigns. Yota Tsuji made him tap to a Boston crab at "
        "Wrestle Kingdom 20 on January 4, ending the IWGP World reign at 83 days. He won the NJPW "
        "World Television Championship from El Phantasmo in Trenton on February 27 and held it "
        "until Shun Skywalker beat him at Destruction in Kobe on September 27. In AEW he beat "
        "Kazuchika Okada for a second International title at Double or Nothing on May 24, the same "
        "night Kyle Fletcher threw him out of the Don Callis Family. Fletcher took the belt on July "
        "8, and Okada won it back in the Wembley three-way on August 30. His most recent "
        "documented match was the WrestleDream main event on October 18, a Clockwork Carnage "
        "match for Ospreay's AEW World Championship. He scored the first elimination and was "
        "the second man out, pinned by Okada's Rainmaker.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["AEW", "NJPW", "IND"],
        promo_labels={"AEW": "AEW", "NJPW": "NJPW", "IND": "DDT &amp; CMLL"},
        stats=[
            ("5&times;", "KO-D Openweight"),
            ("2&times;", "AEW International"),
            ("83",  "Day IWGP World reign"),
            ("212", "Day NJPW TV reign"),
            ("162", "Day NEVER reign"),
            ("1",   "G1 Climax win"),
        ],
        lead=("Fourteen years in %d dated bouts: DDT title changes, AEW pay-per-views and the "
              "New Japan tournament nights. This is a selected ledger, not a career count, and no "
              "win&ndash;loss total is published because none could be verified. Two 2023 wins "
              "over Kenny Omega (All Out and WrestleDream) are left out because their exact dates "
              "were not confirmed. Filter by match type, tap any column header to sort, and turn "
              "spoilers on to reveal results." % len(ROWS)),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("5",  "KO-D Openweight reigns"),
            ("2",  "AEW International reigns"),
            ("1",  "IWGP World reign"),
            ("4",  "KO-D Tag reigns"),
        ],
        lead=("Singles gold in all three of his companies. The world-title count on this page "
              "covers the IWGP World Heavyweight reign only. KO-D Openweight is DDT's top title, "
              "but it is listed on its own line, not counted as a world title. Reign end dates "
              "that were not verified are left blank."),
        rows=[
            dict(ic="W", name="IWGP World Heavyweight Championship", count="1",
                 sub="October 13, 2025 &ndash; January 4, 2026 &middot; def. Zack Sabre Jr. at King "
                     "of Pro-Wrestling with his G1 title shot &middot; defended against Hirooki Goto "
                     "&middot; lost to Yota Tsuji in a winner-takes-all match at Wrestle Kingdom 20 "
                     "after <b>83 days</b>. NJPW revived the IWGP Heavyweight name for this lineage "
                     "days later."),
            dict(ic="K", name="KO-D Openweight Championship", count="5",
                 sub="2016 (def. Daisuke Sasaki on his 21st birthday, youngest ever) &middot; "
                     "2017&ndash;2018 (def. Harashima, nine-plus defenses, a title record) &middot; "
                     "February&ndash;April 2019 &middot; from July 15, 2019 (def. Tetsuya Endo) "
                     "&middot; from August 21, 2021 (def. Jun Akiyama)"),
            dict(ic="I", name="AEW International Championship", count="2",
                 sub="October 12, 2024 &ndash; March 9, 2025 (three-way over Will Ospreay and "
                     "Ricochet at WrestleDream, lost to Kenny Omega at Revolution, 148 days) "
                     "&middot; May 24 &ndash; July 8, 2026 (def. Kazuchika Okada at Double or "
                     "Nothing, lost to Kyle Fletcher at Beach Break, 45 days)"),
            dict(ic="T", name="NJPW World Television Championship", count="1",
                 sub="February 27 &ndash; September 27, 2026 &middot; def. El Phantasmo at The New "
                     "Beginning USA &middot; defenses vs. Shota Umino (draw), Chase Owens and Sanada "
                     "&middot; lost to Shun Skywalker at Destruction in Kobe after 212 days"),
            dict(ic="N", name="NEVER Openweight Championship", count="1",
                 sub="January 4 &ndash; June 15, 2025 &middot; def. Shingo Takagi at Wrestle "
                     "Kingdom 19 &middot; defenses vs. Tomohiro Ishii, Ángel de Oro, Ryohei Oiwa and "
                     "Hiroshi Tanahashi &middot; lost to Boltin Oleg after 162 days"),
            dict(ic="G", name="G1 Climax 35", count="1",
                 sub="August 17, 2025 &middot; def. EVIL in the final after beating David Finlay "
                     "and Zack Sabre Jr. in the playoffs"),
            dict(ic="T", name="KO-D Tag Team Championship", count="4",
                 sub="Three times with Tetsuya Endo or Mike Bailey (2014&ndash;2017), the first "
                     "over Kenny Omega and Kota Ibushi &middot; once with Shunma Katsumata (2021)"),
            dict(ic="6", name="KO-D 6-Man Tag Team Championship", count="5",
                 sub="2014&ndash;2020, with Happy Motel and All Out partners"),
            dict(ic="D", name="King of DDT", count="2",
                 sub="2019 (def. Soma Takao) and 2021 (def. Yuji Hino) &middot; plus the 2019 D-Oh "
                     "Grand Prix (def. Go Shiozaki)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="Three DDT units, one AEW family, and a place in New Japan's main unit.",
        cards=[
            dict(era="AEW &middot; 2023&ndash;2026",
                 name="Don Callis Family",
                 members="Don Callis, Konosuke Takeshita, Kyle Fletcher, Kazuchika Okada and others "
                         "across eras",
                 desc="He joined on May 28, 2023 by attacking Kenny Omega at Double or Nothing, and "
                      "Callis named him The Alpha after All Out that year. PWI named the group its "
                      "2025 Faction of the Year. Kyle Fletcher kicked him out on May 24, 2026."),
            dict(era="AEW &middot; from June 2025",
                 name="Protoshita",
                 members="Konosuke Takeshita, Kyle Fletcher",
                 desc="The tag pairing inside the Callis Family. It ended in a feud when Fletcher "
                      "removed him from the group and then took his International title on July 8, "
                      "2026."),
            dict(era="NJPW &middot; from May 2026",
                 name="Hontai",
                 members="New Japan's main unit",
                 desc="He announced on May 4, 2026, at Wrestling Dontaku, that he would join Hontai, "
                      "while holding the NJPW World Television Championship."),
            dict(era="DDT &middot; 2017&ndash;2021",
                 name="All Out",
                 members="Konosuke Takeshita, Akito, Diego, Shunma Katsumata, Yuki Iino",
                 desc="His main DDT unit through four KO-D Openweight reigns and three six-man tag "
                      "title wins. It disbanded after a farewell match on March 12, 2021."),
            dict(era="DDT &middot; 2021&ndash;2023",
                 name="The37Kamiina",
                 members="Konosuke Takeshita, Shunma Katsumata and others",
                 desc="Won the 2021 Ultimate Tag League and the KO-D Tag titles. He left after "
                      "turning heel in AEW in 2023."),
            dict(era="DDT &middot; 2014",
                 name="Happy Motel",
                 members="Konosuke Takeshita, Antonio Honda, Tetsuya Endo",
                 desc="Formed May 6, 2014. It won the KO-D 6-Man titles that July, and Takeshita "
                      "and Endo won the KO-D Tag titles from Kenny Omega and Kota Ibushi in "
                      "September."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead=("One name for nearly the whole career. The changes have been in role: <b>DDT "
              "prodigy</b> (2012&ndash;2022), <b>The Alpha</b> (AEW heel, 2023&ndash;2026), and "
              "the babyface triple-contract champion of 2026."),
        cards=[
            dict(mono="FD", era="DDT &middot; 2012&ndash;2022", name="The Future of DDT",
                 desc="Kenny Omega's description after Takeshita and Tetsuya Endo took his KO-D Tag "
                      "titles in 2014. A high-school Tokyo Sports Newcomer of the Year in 2013 and the "
                      "youngest KO-D Openweight Champion in 2016."),
            dict(mono="AL", era="AEW &middot; 2023&ndash;2026", name="The Alpha",
                 desc="The Don Callis Family heel, named by Callis after All Out 2023. Two AEW "
                      "International Championship reigns, the NEVER and IWGP World titles, and the "
                      "2025 G1 Climax all came under this name."),
            dict(mono="KT", era="AEW &amp; NJPW &middot; 2026&ndash;present", name="Konosuke Takeshita",
                 desc="The babyface since May 24, 2026, when Kyle Fletcher threw him out of the Callis "
                      "Family. He refused Callis's help in a world title match on May 13 and joined "
                      "NJPW's Hontai on May 4."),
            dict(mono="NP", era="DDT &middot; alternate names", name="The Nishinaritaker / Takeshita=Pehlwan",
                 desc="Two alternate ring names Wikipedia lists for him. How and when he used them was "
                      "not verified for this page, so no story is attached."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From a high-school debut in Tokyo to a G1 win and a three-company schedule.",
        rows=[
            dict(year="2012", title="Debut at 17",
                 desc="Wins and loses DDT's Ironman Heavymetalweight title in an August 4 exhibition, "
                      "then makes his official debut on August 18 at Budokan Peter Pan, losing to El "
                      "Generico."),
            dict(year="2013", title="Newcomer of the Year",
                 desc="First wrestler still in high school to win the Tokyo Sports Newcomer Award. "
                      "Second in the Wrestling Observer's Rookie of the Year voting, 906 to 902."),
            dict(year="2014", title="The Omega and Ibushi upset",
                 desc="With Tetsuya Endo, beats Kenny Omega and Kota Ibushi for the KO-D Tag titles on "
                      "September 28. Omega calls him the Future of DDT."),
            dict(year="2016", title="Youngest KO-D Openweight Champion",
                 desc="Beats Daisuke Sasaki on his 21st birthday, May 29."),
            dict(year="2017", title="The record reign",
                 desc="Beats Harashima at Judgement on March 20 and holds the title until April 29, "
                      "2018, with nine-plus defenses."),
            dict(year="2019", title="Two more KO-D reigns, two tournaments",
                 desc="Wins King of DDT on May 19, the KO-D title twice, and the D-Oh Grand Prix on "
                      "December 30."),
            dict(year="2021", title="Fifth KO-D reign",
                 desc="All Out disbands in March. He wins the Ultimate Tag League, King of DDT on July "
                      "4, and his fifth KO-D Openweight title from Jun Akiyama on August 21."),
            dict(year="2022", title="AEW",
                 desc="Debuts with The Elite at a non-televised AEW event, loses to Jon Moxley at Fyter "
                      "Fest on July 13, and signs on November 19 while keeping his DDT contract."),
            dict(year="2023", title="The Alpha",
                 desc="Loses to Bryan Danielson on Dynamite in January. Joins the Don Callis Family by "
                      "attacking Kenny Omega on May 28, then beats Omega at All In, All Out and "
                      "WrestleDream."),
            dict(year="2024", title="International Champion",
                 desc="Beats Chris Jericho in February, reaches the G1 Climax playoffs, and wins the "
                      "AEW International title in a three-way with Will Ospreay and Ricochet on "
                      "October 12."),
            dict(year="2025", title="NEVER, the G1 and the IWGP World title",
                 desc="Wins the NEVER title at Wrestle Kingdom 19, signs with NJPW, loses the "
                      "International title to Omega on March 9, wins the G1 Climax on August 17, and "
                      "beats Zack Sabre Jr. for the IWGP World Heavyweight title on October 13."),
            dict(year="2026", title="Short reigns and a face turn",
                 desc="Loses the IWGP World title to Yota Tsuji on January 4. Holds the NJPW World TV "
                      "title from February 27 to September 27. Wins a second International title on "
                      "May 24, the night he leaves the Callis Family, and loses it on July 8. Main-events "
                      "WrestleDream on October 18."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he keeps meeting.",
        cards=[
            dict(name="Kenny Omega",
                 desc="Lost the KO-D Tag titles to him and Endo in 2014 and called him the Future of "
                      "DDT. Takeshita attacked him to join the Callis Family on May 28, 2023, and beat "
                      "him on three pay-per-views that year. Omega took his International title at "
                      "Revolution on March 9, 2025."),
            dict(name="Kazuchika Okada",
                 desc="Callis Family stablemate turned enemy. Okada beat him in the 2025 Continental "
                      "Classic semifinal, lost the International title to him on May 24, 2026, won it "
                      "back at Wembley on August 30, and eliminated him at WrestleDream on October 18."),
            dict(name="Yota Tsuji",
                 desc="Beat him in the 2024 G1 playoff, made him tap at Wrestle Kingdom 20 to end the "
                      "IWGP World reign, and beat him again on the first night of G1 Climax 36."),
            dict(name="Kyle Fletcher",
                 desc="His Protoshita partner from June 2025. Fletcher kicked him out of the Callis "
                      "Family on May 24, 2026 and took the International title from him on July 8."),
            dict(name="Jon Moxley",
                 desc="Beat him in a 2022 Fyter Fest eliminator. In 2026 they went to a time-limit draw "
                      "for the Continental title in Australia, and Moxley won the no-time-limit rematch "
                      "at Revolution on March 15."),
            dict(name="Will Ospreay",
                 desc="Takeshita took the International title from him and Ricochet at WrestleDream "
                      "2024. Ospreay beat him in a 2025 tournament semifinal at Spring BreakThru, and they opened the "
                      "WrestleDream 2026 main event together."),
            dict(name="Bryan Danielson",
                 desc="One Dynamite singles match, on January 11, 2023 in Los Angeles. Danielson won "
                      "with the Regal Stretch during his run toward MJF's title."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Profile",
        lead="Short, because only verified items are listed. No video game, film or TV credits were confirmed.",
        rows=[
            dict(when="2014&ndash;", title="Nippon Sport Science University", kind="Education",
                 desc="Admitted in February 2014. His thesis covered the mechanics of the German "
                      "suplex. He ran track and field and once aimed at the decathlon for the 2020 "
                      "Tokyo Olympics."),
            dict(when="2022", title="His mother's title win", kind="Family",
                 desc="Keiko Takeshita won DDT's Ironman Heavymetalweight Championship at the event "
                      "marking his 10th anniversary in wrestling."),
            dict(when="2023", title="ESPN's 30 under 30", kind="Ranking",
                 desc="No. 8 on ESPN's list of the 30 best pro wrestlers under 30."),
            dict(when="2025", title="Married to Yuka Sakazaki", kind="Personal",
                 desc="The marriage to fellow wrestler Yuka Sakazaki was revealed in May 2025. They "
                      "have a goldendoodle named Kenshiro."),
            dict(when="2025", title="&ldquo;Triple contracted, but not exclusive&rdquo;", kind="Interview",
                 desc="His own description of his AEW, NJPW and DDT deals, in an NJPW interview quoted "
                      "by Sports Illustrated on October 14, 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records and awards, stated the way the sources state them.",
        stats=[
            ("21", "Age at first KO-D title"),
            ("9+", "Defenses in one KO-D reign"),
            ("17", "PWI 500 rank, 2025"),
        ],
        rows=[
            dict(name="Youngest KO-D Openweight Champion",
                 sub="Won on May 29, 2016, his 21st birthday, over Daisuke Sasaki."),
            dict(name="Nine-plus defenses in one KO-D Openweight reign",
                 sub="March 20, 2017 to April 29, 2018. Wikipedia calls it a record for the title."),
            dict(name="First AEW- and DDT-contracted G1 Climax winner",
                 sub="G1 Climax 35, beating EVIL in the final on August 17, 2025."),
            dict(name="Wrestling Observer Most Outstanding Wrestler, 2025",
                 sub="He was also voted the Observer's Most Underrated in 2022 and 2024."),
            dict(name="Tokyo Sports awards",
                 sub="Newcomer Award 2013 (the first winner still in high school), Fighting Spirit "
                     "Award 2021, Outstanding Performance Award 2025."),
            dict(name="Two AEW International Championship reigns",
                 sub="Wikipedia describes the second as a record-tying reign count."),
            dict(name="Titles in three companies",
                 sub="KO-D Openweight (DDT), AEW International (AEW), and NEVER Openweight, IWGP World "
                     "Heavyweight and NJPW World Television (NJPW)."),
            dict(name="PWI 500 No. 17 (2025) and PWI Faction of the Year (2025)",
                 sub="The faction award went to the Don Callis Family."),
        ],
        footnote=("Deliberately absent: a career win-loss total (none verified), star ratings (none "
                  "opened in a source), the entrance theme and social handles (not verified)."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography",
             href="https://en.wikipedia.org/wiki/Konosuke_Takeshita"),
        dict(k="POST Wrestling", v="WrestleDream 2026: Clockwork Carnage",
             href="https://www.postwrestling.com/2026/10/18/will-ospreay-survives-clockwork-carnage-to-retain-aew-world-championship-at-wrestledream/"),
        dict(k="POST Wrestling", v="Takeshita returns to DDT, September 2026",
             href="https://www.postwrestling.com/2026/08/27/konosuke-takeshita-set-to-return-to-ddt-pro-wrestling-in-september/"),
        dict(k="Sports Illustrated", v="His AEW, NJPW and DDT contract status",
             href="https://www.si.com/fannation/wrestling/aew/konosuke-takeshita-reveals-his-long-term-aew-and-njpw-status"),
        dict(k="Sports Illustrated", v="G1 Climax 35 final",
             href="https://www.si.com/fannation/wrestling/njpw/konosuke-takeshita-wins-g1-climax-35-defeats-evil-in-tournament-final"),
        dict(k="Wikipedia", v="NJPW World Television Championship history",
             href="https://en.wikipedia.org/wiki/NJPW_World_Television_Championship"),
        dict(k="Wrestling Inc", v="Wrestle Kingdom 20: Tsuji submits Takeshita",
             href="https://www.wrestlinginc.com/2067048/njpw-yota-tsuji-submits-aew-konosuke-takeshita-win-world-title-wrestle-kingdom-20"),
        dict(k="Smackdown Hotel", v="Destruction in Kobe 2026 results",
             href="https://www.thesmackdownhotel.com/events-results/ppv-special/njpw-destruction-in-kobe-2026"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Konosuke Takeshita a champion right now?",
            a="No. As of November 9, 2026 he holds no title. Shun Skywalker beat him for the NJPW "
              "World Television Championship at Destruction in Kobe on September 27, 2026, ending a "
              "212-day reign. His last AEW title, the International Championship, went to Kyle "
              "Fletcher on July 8, 2026.",
            q_ld="Is Konosuke Takeshita currently a champion?",
            a_ld="No. As of November 9, 2026 Konosuke Takeshita holds no championship. He lost the "
                 "NJPW World Television Championship to Shun Skywalker at Destruction in Kobe on "
                 "September 27, 2026, and lost the AEW International Championship to Kyle Fletcher "
                 "on July 8, 2026."),
        dict(
            q="Is Takeshita signed to AEW, NJPW or DDT?",
            a="All three. AEW confirmed his signing on November 19, 2022 and he kept his DDT "
              "contract. His NJPW contract was announced after Wrestle Dynasty on January 5, 2025. "
              "In his words: &ldquo;I&rsquo;m triple contracted, but not exclusive.&rdquo;",
            q_ld="Which promotions is Konosuke Takeshita signed to?",
            a_ld="Konosuke Takeshita is under contract to AEW, New Japan Pro-Wrestling and DDT "
                 "Pro-Wrestling at the same time. AEW signed him on November 19, 2022, he kept his "
                 "DDT deal, and his NJPW contract was announced on January 5, 2025. He has called "
                 "himself triple contracted but not exclusive."),
        dict(
            q="Did Takeshita win the G1 Climax?",
            a="Yes, in 2025. He won the B Block at 6&ndash;3, beat David Finlay and Zack Sabre Jr. "
              "in the playoffs, and beat EVIL in the final on August 17, 2025. He was the first "
              "contracted AEW and DDT wrestler to win it. He lost a playoff in 2024 and missed "
              "the 2026 playoffs on tiebreakers.",
            q_ld="Has Konosuke Takeshita won the G1 Climax?",
            a_ld="Yes. Konosuke Takeshita won G1 Climax 35, beating EVIL in the final on August 17, "
                 "2025. He was the first wrestler under contract to AEW and DDT to win the "
                 "tournament."),
        dict(
            q="Was Takeshita IWGP World Heavyweight Champion?",
            a="Yes, once. He cashed in his G1 title shot to beat Zack Sabre Jr. at King of "
              "Pro-Wrestling on October 13, 2025, defended against Hirooki Goto, and lost to Yota "
              "Tsuji in a winner-takes-all match at Wrestle Kingdom 20 on January 4, 2026, after 83 "
              "days. NJPW then revived the IWGP Heavyweight name for that lineage.",
            q_ld="Was Konosuke Takeshita IWGP World Heavyweight Champion?",
            a_ld="Yes. Konosuke Takeshita won the IWGP World Heavyweight Championship from Zack Sabre "
                 "Jr. at King of Pro-Wrestling on October 13, 2025 and lost it to Yota Tsuji at "
                 "Wrestle Kingdom 20 on January 4, 2026, an 83-day reign."),
        dict(
            q="Is Takeshita still in the Don Callis Family?",
            a="No. Kyle Fletcher kicked him out on May 24, 2026, the night he beat Kazuchika Okada "
              "for the AEW International Championship at Double or Nothing. He had joined on May 28, "
              "2023 by attacking Kenny Omega. He has worked as a babyface since.",
            q_ld="Is Konosuke Takeshita still a member of the Don Callis Family?",
            a_ld="No. Kyle Fletcher removed Konosuke Takeshita from the Don Callis Family on May 24, "
                 "2026 at AEW Double or Nothing, the same night Takeshita won the AEW International "
                 "Championship from Kazuchika Okada. He had joined the group on May 28, 2023."),
        dict(
            q="How many times did Takeshita hold the KO-D Openweight Championship?",
            a="Five. The first came on May 29, 2016, his 21st birthday, making him the youngest "
              "champion in the title's history. His second reign, from March 2017 to April 2018, "
              "had nine-plus defenses.",
            q_ld="How many times has Konosuke Takeshita been KO-D Openweight Champion?",
            a_ld="Konosuke Takeshita has held DDT's KO-D Openweight Championship five times. He first "
                 "won it on May 29, 2016, his 21st birthday, becoming the youngest champion in the "
                 "title's history."),
        dict(
            q="Has Takeshita beaten Kenny Omega?",
            a="Yes. With Tetsuya Endo he beat Omega and Kota Ibushi for the KO-D Tag titles in 2014. "
              "In 2023 he beat Omega on three pay-per-views in about two months: a six-man at All In, "
              "a singles match at All Out, and a six-man at WrestleDream. Omega won their "
              "International Championship match at Revolution on March 9, 2025.",
            q_ld="Has Konosuke Takeshita ever beaten Kenny Omega?",
            a_ld="Yes. Konosuke Takeshita and Tetsuya Endo beat Kenny Omega and Kota Ibushi for the "
                 "KO-D Tag Team Championship on September 28, 2014, and Takeshita beat Omega in a "
                 "singles match at AEW All Out 2023. Omega beat Takeshita for the AEW International "
                 "Championship on March 9, 2025."),
        dict(
            q="Who is Konosuke Takeshita married to?",
            a="Wrestler Yuka Sakazaki. The marriage was revealed in May 2025.",
            q_ld="Who is Konosuke Takeshita's wife?",
            a_ld="Konosuke Takeshita is married to professional wrestler Yuka Sakazaki. The marriage "
                 "was made public in May 2025."),
        dict(
            q="What are Takeshita's finishing moves?",
            a="Sportskeeda lists the Power Drive Knee, the Spinning Falcon Arrow and running knee "
              "strikes as finishers, with the Blue Thunder Bomb and the Takeshita-Line lariat among "
              "his signatures. At WrestleDream 2026 he pinned Mike Bailey with a Blue Thunder Bomb "
              "followed by Raging Fire.",
            q_ld="What are Konosuke Takeshita's finishing moves?",
            a_ld="Konosuke Takeshita's finishers include the Power Drive Knee, the Spinning Falcon "
                 "Arrow and Raging Fire. His signature moves include the Blue Thunder Bomb and a "
                 "lariat called the Takeshita-Line."),
        dict(
            q="Has Takeshita wrestled Bryan Danielson?",
            a="Yes, once in singles. Danielson beat him with the Regal Stretch on AEW Dynamite in "
              "Los Angeles on January 11, 2023, while Danielson had to win every week to earn a "
              "title shot at MJF.",
            q_ld="Has Konosuke Takeshita wrestled Bryan Danielson?",
            a_ld="Yes. Bryan Danielson defeated Konosuke Takeshita by submission with the Regal "
                 "Stretch on AEW Dynamite in Los Angeles on January 11, 2023."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Konosuke Takeshita", sub="竹下 幸之介"),
        dict(label="Born", value="May 29, 1995", sub="Osaka, Japan &middot; age 31"),
        dict(label="Billed from", value="Osaka, Japan"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="187 cm (billed)"),
        dict(label="Weight", value="251 lb", sub="114 kg (billed)"),
        dict(label="Debut", value="August 18, 2012", sub="Budokan Peter Pan, DDT, vs. El Generico"),
        dict(label="Trained by", value="Atsushi Maruyama &middot; Yasu Urano &middot; DDT"),
        dict(label="Signature", value="Power Drive Knee &middot; Blue Thunder Bomb &middot; Raging Fire",
             sub="Plus the Takeshita-Line lariat and the Spinning Falcon Arrow"),
        dict(label="Contracts", value="AEW &middot; NJPW &middot; DDT",
             sub="&ldquo;Triple contracted, but not exclusive&rdquo; (October 2025)"),
        dict(label="Unit", value="Hontai (NJPW)", sub="Since May 4, 2026"),
        dict(label="Family", value="Married to Yuka Sakazaki", sub="Revealed May 2025"),
        dict(label="Also known as", value="The Alpha &middot; The Future of DDT"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1995-05-29",
    bornplace="Osaka, Japan",
    nationality="Japan",
    height_cm=187,
    weight_kg=114,
    ld=dict(
        alternateName=["竹下 幸之介", "The Alpha", "The Nishinaritaker", "Takeshita=Pehlwan"],
        award=["IWGP World Heavyweight Championship (1 reign, 2025-2026)",
               "KO-D Openweight Championship (5 reigns)",
               "AEW International Championship (2 reigns)",
               "NEVER Openweight Championship (1 reign)",
               "NJPW World Television Championship (1 reign, 2026)",
               "G1 Climax 35 winner (2025)",
               "King of DDT (2019, 2021)",
               "Wrestling Observer Most Outstanding Wrestler (2025)",
               "Tokyo Sports Newcomer Award (2013)"],
        knowsAbout=["Professional wrestling", "DDT Pro-Wrestling", "All Elite Wrestling",
                    "New Japan Pro-Wrestling", "Don Callis Family"],
        description="Konosuke Takeshita is a Japanese professional wrestler under contract to AEW, "
                    "New Japan Pro-Wrestling and DDT Pro-Wrestling. He is a five-time KO-D Openweight "
                    "Champion, a two-time AEW International Champion, the winner of G1 Climax 35 in "
                    "2025 and a former IWGP World Heavyweight Champion.",
        sameAs=["https://en.wikipedia.org/wiki/Konosuke_Takeshita"],
    ),
)
