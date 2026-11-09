# -*- coding: utf-8 -*-
"""Natalya (Nattie, Natalie Neidhart) - dossier data.

Compiled November 9, 2026 from data/natalya.md. Every fact below traces to a URL
in that file (Wikipedia, WWE.com, Guinness World Records, Fightful, F4W,
Wrestling Inc, SEScoops, Bleacher Report, WrestleTalk). The old ~842-word page
was harvested and audited; nine errors were found and are listed in the .md.

Status: active. Under WWE contract (NXT and Raw in 2026) with WWE-permitted
outside dates for GCW Bloodsport and the NWA. Last verified match: September 26,
2026, NWA Powerrr triple threat win. Nothing later was found as of 2026-11-09.

Deliberate omissions:
  * No career win-loss total. The old page's "68-42, 61%" and finish-method
    percentages were invented and contradict Guinness's 2023 count (663 wins in
    1,514 matches). Removed.
  * No walk-out theme band. Her 2026 theme "Bring It" is reported (released
    April 13, 2026) but no source names the artist and no Spotify track id was
    verified, so the band would carry a guess.
  * Signature ratings are this dossier's editorial grades, labelled as such. No
    Wrestling Observer or Cagematch figures were verified.
  * Before-WWE work (Stampede, SHIMMER, Japan, ECCW) lives in the career timeline
    and overview; slot 5 is "factions" so the Hart Dynasty card can carry the
    Hart Foundation link the Wave 2 addendum asks for.
"""

ROWS = [
    dict(result="W", date="2010-06-20", promo="WWE", type="tag",
         event="Fatal 4-Way", opponent="The Usos & Tamina",
         stip="Six-person mixed tag with Tyson Kidd and David Hart Smith; she pins Tamina", title=""),
    dict(result="W", date="2010-11-21", promo="WWE", landmark=True,
         event="Survivor Series", opponent="Michelle McCool & Layla",
         stip="Two-on-one handicap match; her first WWE title", title="WWE Divas Championship"),
    dict(result="W", date="2010-12-19", promo="WWE", type="tag",
         event="TLC", opponent="LayCool",
         stip="Divas tag team tables match, with Beth Phoenix", title=""),
    dict(result="L", date="2011-01-30", promo="WWE",
         event="Royal Rumble", opponent="Eve Torres, Michelle McCool & Layla",
         stip="Fatal four-way; Eve wins and the 70-day reign ends", title="WWE Divas Championship"),
    dict(result="L", date="2014-05-29", promo="WWE", landmark=True,
         event="NXT TakeOver", opponent="Charlotte Flair",
         stip="Tournament final for the vacant title at the first TakeOver", title="NXT Women's Championship"),
    dict(result="L", date="2017-06-18", promo="WWE",
         event="Money in the Bank", opponent="The first women's ladder match field",
         stip="The first women's Money in the Bank ladder match; Carmella won", title=""),
    dict(result="W", date="2017-08-20", promo="WWE", landmark=True,
         event="SummerSlam", opponent="Naomi",
         stip="Singles in Brooklyn; the 86-day reign begins", title="WWE SmackDown Women's Championship"),
    dict(result="L", date="2017-11-14", promo="WWE",
         event="SmackDown", opponent="Charlotte Flair",
         stip="Singles; loses the title by submission", title="WWE SmackDown Women's Championship"),
    dict(result="W", date="2018-08-27", promo="WWE", landmark=True,
         event="Raw", opponent="Alicia Fox",
         stip="Two weeks after Jim Neidhart died; she dedicates the win to her father", title=""),
    dict(result="W", date="2018-10-28", promo="WWE", type="tag",
         event="Evolution", opponent="The Riott Squad",
         stip="Six-woman tag with Bayley and Sasha Banks at WWE's first all-women PPV", title=""),
    dict(result="L", date="2018-12-24", promo="WWE",
         event="Raw", opponent="Ronda Rousey",
         stip="Singles, against her friend and training partner", title="Raw Women's Championship"),
    dict(result="L", date="2019-08-11", promo="WWE", landmark=True,
         event="SummerSlam", opponent="Becky Lynch",
         stip="Submission match in Toronto", title="Raw Women's Championship"),
    dict(result="W", date="2019-10-31", promo="WWE", landmark=True,
         event="Crown Jewel", opponent="Lacey Evans",
         stip="The first women's match held in Saudi Arabia", title=""),
    dict(result="W", date="2021-05-14", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Shayna Baszler & Nia Jax",
         stip="Tag, with Tamina", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2021-09-20", promo="WWE", type="tag",
         event="Raw", opponent="Nikki A.S.H. & Rhea Ripley",
         stip="Tag, with Tamina; the titles change hands", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2022-07-02", promo="WWE",
         event="Money in the Bank", opponent="Ronda Rousey",
         stip="Singles; she earned the shot in a June 3 six-pack challenge", title="WWE SmackDown Women's Championship"),
    dict(result="L", date="2023-05-27", promo="WWE",
         event="Night of Champions", opponent="Rhea Ripley",
         stip="Singles in Jeddah; over in about 70 seconds", title="Ripley's title, renamed Women's World Championship weeks later"),
    dict(result="L", date="2023-07-03", promo="WWE",
         event="Raw", opponent="Rhea Ripley",
         stip="Singles rematch", title="Women's World Championship"),
    dict(result="L", date="2023-11-27", promo="WWE", type="tag",
         event="Raw", opponent="Chelsea Green & Piper Niven",
         stip="Tag, with Tegan Nox", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2024-04-09", promo="WWE",
         event="NXT", opponent="Roxanne Perez",
         stip="Singles; Lola Vice interferes", title="NXT Women's Championship"),
    dict(result="L", date="2025-02-01", promo="WWE",
         event="Royal Rumble", opponent="The 2025 women's Rumble field",
         stip="Entered No. 18; eliminated by Liv Morgan", title=""),
    dict(result="W", date="2025-04-17", promo="IND", landmark=True,
         event="GCW Bloodsport XIII", opponent="Miyu Yamashita",
         stip="Shoot-style rules, WrestleMania 41 week; wins with the Sharpshooter", title=""),
    dict(result="L", date="2025-05-17", promo="NWA",
         event="Crockett Cup", opponent="Kenzie Paige",
         stip="Singles; Gail Kim referees", title="NWA World Women's Championship"),
    dict(result="L", date="2025-07-09", promo="WWE",
         event="WWE Evolve", opponent="Kali Armstrong",
         stip="Singles", title="Evolve Women's Championship"),
    dict(result="W", date="2025-08-01", promo="IND",
         event="GCW Bloodsport XIV", opponent="Masha Slamovich",
         stip="Shoot-style rules, SummerSlam weekend", title=""),
    dict(result="L", date="2025-08-18", promo="WWE",
         event="Raw", opponent="Becky Lynch",
         stip="Singles", title="WWE Women's Intercontinental Championship"),
    dict(result="L", date="2026-01-31", promo="WWE",
         event="Royal Rumble", opponent="The 2026 women's Rumble field",
         stip="Entered No. 13 as Nattie; eliminated Becky Lynch; eliminated by winner Liv Morgan", title=""),
    dict(result="W", date="2026-06-16", promo="WWE",
         event="NXT", opponent="Jaida Parker",
         stip="Singles; the first of three meetings", title=""),
    dict(result="L", date="2026-07-07", promo="WWE",
         event="NXT", opponent="Kendal Grey",
         stip="Singles", title="NXT Women's Championship"),
    dict(result="L", date="2026-07-21", promo="WWE",
         event="NXT", opponent="Jaida Parker",
         stip="Stopped when Thea Hail threw in the towel during Nattie's Sharpshooter", title=""),
    dict(result="L", date="2026-08-30", promo="WWE", landmark=True,
         event="NXT Heatwave", opponent="Jaida Parker",
         stip="Submission match; Parker taps her with the Sharpshooter", title=""),
    dict(result="W", date="2026-09-26", promo="NWA",
         event="NWA Powerrr", opponent="Kenzie Paige & Kylie Paige",
         stip="Triple threat, her NWA television debut; most recent match found", title=""),
]

DATA = dict(
    slug="natalya",
    name="Natalya",
    realname="Natalie Katherine Neidhart",
    epithet="The Queen of Harts",
    hook="Record & Titles",
    art="natalya",

    meta_desc=("Natalya (Nattie Neidhart): Hart Dungeon trained, Divas, SmackDown Women's and "
               "Women's Tag Team Champion, six Guinness World Records and WWE's longest-tenured "
               "active woman. Full record, titles, factions and 2026 status."),
    og_desc=("Jim Neidhart's daughter, Bret Hart's niece: three WWE titles, six Guinness records, "
             "1,514 WWE matches by 2023, and a 2026 run as Nattie across Raw, NXT and the NWA."),
    tw_desc="Natalya: the last Hart in WWE. Three titles, six Guinness records, still wrestling in 2026.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2003",
    height_imp="5&#8242;5&#8243;",
    weight_lb="135",
    vitals_tagline="The Queen of Harts",
    support_note="Book &middot; Merch &middot; Watch",
    x_url="https://x.com/NatbyNature",
    ig_url="https://www.instagram.com/natbynature/",
    sp_items=[
        dict(ic="LH", title="The Last Hart Beating", sub="Her 2025 memoir · BenBella Books",
             tag="Read", href="https://benbellabooks.com/shop/the-last-hart-beating/"),
        dict(ic="NT", title="Nattie Merch", sub="Official gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="2K", title="WWE 2K", sub="Playable in the WWE 2K series",
             tag="Play", href="https://wwe.2k.com/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/natalya"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Third-generation Hart &middot; Dungeon trained &middot; six Guinness World Records",
    hero_tag="Calgary, Alberta, Canada &middot; <em>Stampede &middot; SHIMMER &middot; WWE since "
             "2007</em>",
    now_label="NOW",
    now_bold="Active as Nattie, WWE contracted",
    now_tail=(" &middot; lost to Jaida Parker at NXT Heatwave on August 30, 2026, then won an NWA "
              "Powerrr triple threat on September 26; no later match found as of November 9, 2026"),
    hstats=[
        dict(value="3",    x=True,  label="WWE Titles"),
        dict(value="6",    x=False, label="Guinness Records"),
        dict(value="1514", x=False, label="WWE Matches by 2023"),
        dict(value="2007", x=False, label="Signed with WWE"),
    ],
    ghost_link="From Stu Hart's basement to the most matches any woman has had in WWE",
    vlabel="Est. 2003 &middot; Calgary, Alberta",
    mono="NN",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Natalya</b>, billed again as <b>Nattie</b> since January 2026, is the third generation "
        "of the Hart family in the ring. Her father is Jim &ldquo;The Anvil&rdquo; Neidhart. Her "
        "mother, Ellie, is a daughter of Stu Hart. Bret Hart and Owen Hart are her uncles, and her "
        "cousin Harry Smith is the son of the British Bulldog. She trained in the Hart family "
        "Dungeon in Calgary under Bruce and Ross Hart, and WWE says Bret taught her the "
        "Sharpshooter himself. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1,514</span>'
        '<span class="pull-cap">WWE matches by June 2023, the most by any woman, per Guinness World Records</span></span>'
        "Her WWE record is three championships and six Guinness World Records. The Guinness count, "
        "presented in London in July 2023, credits her with the most WWE matches by a woman "
        "(1,514), the most wins (663), the most PLE appearances (75) and the most WrestleMania "
        "appearances (8).",

        "She started in 2000 as a host on Calgary's Matrats teen show and made her in-ring debut "
        "for Stampede Wrestling in 2003. In 2005 she won the first Stampede Women's Pacific "
        "Championship and toured Japan for two months as Nadia Hart. In October 2006 she wrestled "
        "Sara Del Rey at SHIMMER, a match Bleacher Report notes drew praise from the PWTorch. WWE "
        "signed her on January 5, 2007. After Deep South, FCW and OVW, she debuted on SmackDown "
        "on April 4, 2008, and a year later became the manager of the Hart Dynasty with Tyson Kidd "
        "and Harry Smith. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2010</span>'
        '<span class="pull-cap">Divas Champion at Survivor Series, beating Michelle McCool and Layla two-on-one</span></span>'
        "Her first title came at Survivor Series on November 21, 2010, when she beat Michelle "
        "McCool and Layla in a handicap match for the Divas Championship.",

        "The old version of this page carried a set of mistakes worth fixing in public. It said "
        "she held the Divas title twice. She held it once, for 70 days (WWE counts 69). It said "
        "she won the SmackDown Women's Championship from Charlotte Flair on SmackDown. She won it "
        "from Naomi at SummerSlam on August 20, 2017, and lost it to Charlotte Flair on November 14. "
        "It said her Women's Tag Team title came in 2019 with Lana. It came on May 14, 2021, with "
        "Tamina. It also printed a 68-42 win-loss record and a finish-method chart. Neither had a "
        "source, and Guinness's 663 wins in 1,514 matches shows the figures were invented. They "
        "are gone.",

        "Jim Neidhart died on August 13, 2018. Six days later at SummerSlam she wore his pink-and-"
        "black Hart Foundation ring jacket at ringside, the one he wore at SummerSlam 1990. On "
        "Raw on August 27 she beat Alicia Fox and pointed upward, dedicating the win to him. In "
        "April 2019 she accepted the Hart Foundation's Hall of Fame induction in his place. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2019</span>'
        '<span class="pull-cap">beat Lacey Evans at Crown Jewel in the first women&rsquo;s match held in Saudi Arabia</span></span>'
        "That October she beat Lacey Evans at Crown Jewel in the first women's match held in "
        "Saudi Arabia. Between 2013 and 2019 she was the only main cast member to appear in all "
        "nine seasons of E!'s Total Divas.",

        "Her recent years have been the busiest of her career outside WWE's main shows. In 2025 "
        "she wrestled shoot-style for GCW Bloodsport as Nattie Neidhart, beating Miyu Yamashita "
        "and Masha Slamovich, challenged Kenzie Paige for the NWA World Women's Championship, and "
        "published a memoir, <i>The Last Hart Beating</i>. On January 19, 2026 she turned on her "
        "tag partner Maxxine Dupri. She came back at the Royal Rumble as Nattie, with a new theme "
        "and gear, and WWE.com now calls her &ldquo;The Lowkey Legend.&rdquo; "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">NXT</span>'
        '<span class="pull-cap">three 2026 matches with Jaida Parker, ending in a Heatwave submission loss</span></span>'
        "In NXT she led a group with Karmen Petrovic, Layla Diggs and Nikkita Lyons and had three "
        "matches with Jaida Parker in 2026, ending in a Heatwave submission loss. She beat both "
        "Paige sisters on NWA Powerrr on September 26, 2026. In June 2026 she said she told "
        "Triple H she wants to be champion again.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE", "NWA", "IND"],
        promo_labels={"WWE": "WWE", "NWA": "NWA", "IND": "Indie"},
        stats=[
            ("1",       "Divas title"),
            ("1",       "SmackDown title"),
            ("1",       "Tag title"),
            ("1,514",   "WWE matches (2023)"),
            ("663",     "WWE wins (2023)"),
            ("2026",    "Still active"),
        ],
        lead=("Thirty-two documented matches from 2010 to 2026: every WWE title win and loss, the "
              "major PLE and TV title challenges, and her 2025&ndash;26 work for GCW Bloodsport and "
              "the NWA. It is a highlight subset, not a career count. Guinness credited her with "
              "1,514 WWE matches and 663 wins as of June 2023, and no full win-loss total is printed "
              "here because none could be verified. Filter by match type, tap any column header to "
              "sort, and turn spoilers on to reveal results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("Four matches that define the record. The ratings are this dossier's editorial "
                    "grades, not Wrestling Observer or Cagematch figures. None of those were "
                    "verified, so none are quoted."),
    signature=[
        dict(rating="3.5", event="SummerSlam 2017", opponent="Naomi",
             stip="Wins the SmackDown Women's Championship in Brooklyn"),
        dict(rating="3.5", event="SummerSlam 2019", opponent="Becky Lynch",
             stip="Submission match for the Raw Women's Championship in Toronto"),
        dict(rating="3.0", event="Survivor Series 2010", opponent="Michelle McCool & Layla",
             stip="Handicap match for the Divas Championship"),
        dict(rating="3.5", event="Bloodsport XIII", opponent="Miyu Yamashita",
             stip="Shoot-style debut at GCW Bloodsport, won with the Sharpshooter"),
    ],
    signature_count_word="four",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",    "WWE titles"),
            ("86",   "Longest WWE reign (days)"),
            ("2",    "Stampede Pacific reigns"),
            ("6",    "Guinness records"),
        ],
        lead=("One reign each with three WWE championships. She was the first woman to hold both "
              "the Divas Championship and the SmackDown Women's Championship. The Hart Dynasty's "
              "2010 tag titles belonged to Tyson Kidd and Harry Smith; she managed them and is "
              "not counted as a champion."),
        rows=[
            dict(ic="S", name="WWE SmackDown Women's Championship", count="1",
                 sub="Won August 20, 2017 at SummerSlam in Brooklyn, beating Naomi &middot; lost "
                     "to Charlotte Flair by submission on SmackDown, November 14, 2017 &middot; "
                     "<b>86 days</b>"),
            dict(ic="D", name="WWE Divas Championship", count="1",
                 sub="Won November 21, 2010 at Survivor Series in Miami, two-on-one against "
                     "Michelle McCool and Layla &middot; lost in a fatal four-way won by Eve "
                     "Torres at the Royal Rumble, January 30, 2011 &middot; 70 days (WWE "
                     "recognizes 69)"),
            dict(ic="T", name="WWE Women's Tag Team Championship", count="1",
                 sub="With Tamina &middot; won May 14, 2021 on SmackDown over Shayna Baszler and "
                     "Nia Jax &middot; lost to Nikki A.S.H. and Rhea Ripley on Raw, September 20, "
                     "2021"),
            dict(ic="P", name="Stampede Women's Pacific Championship", count="2",
                 sub="Stampede Wrestling, Calgary &middot; the inaugural champion, crowned June "
                     "17, 2005"),
            dict(ic="G", name="ECCW SuperGirls Championship", count="1",
                 sub="NWA: Extreme Canadian Championship Wrestling &middot; won October 8, 2006, "
                     "lost to Nikki Matthews October 27, 2006 &middot; 19 days"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="The family team came first. Every partnership since has been a mentorship or a "
             "betrayal.",
        cards=[
            dict(era="WWE &middot; 2009&ndash;2010",
                 name="The Hart Dynasty",
                 members="Tyson Kidd, David Hart Smith; Natalya as manager",
                 desc="The second-generation answer to The Hart Foundation, her father's team "
                      "with Bret Hart. Formed on ECW in May 2009, it stood in Bret's corner at "
                      "WrestleMania XXVI, and Kidd and Smith won the Unified Tag Team titles on "
                      "April 26, 2010. It ended on November 15, 2010 when Kidd attacked Smith."),
            dict(era="WWE &middot; 2011",
                 name="Divas of Doom",
                 members="Natalya, Beth Phoenix",
                 desc="Two power wrestlers who set themselves against the division's lighter "
                      "style. The pair also share credit for the Pin-Up Strong move."),
            dict(era="WWE &middot; 2021",
                 name="Natalya & Tamina",
                 members="Natalya, Tamina",
                 desc="Formed in January 2021 and champions that May. The run gave Natalya her "
                      "third WWE title and lasted until Nikki A.S.H. and Rhea Ripley took the "
                      "belts on September 20, 2021."),
            dict(era="WWE &middot; 2025&ndash;2026",
                 name="The Dungeon Dolls",
                 members="Natalya, Maxxine Dupri",
                 desc="A mentor team that lost the April 2025 gauntlet for a WrestleMania 41 tag "
                      "title shot. On January 19, 2026 Natalya cost Dupri a Women's "
                      "Intercontinental title match and attacked her, her first heel turn since "
                      "2022."),
            dict(era="NXT &middot; 2026",
                 name="Nattie's NXT group",
                 members="Nattie, Karmen Petrovic, Layla Diggs, Nikkita Lyons",
                 desc="The veteran leading younger women in NXT from June 2026. Petrovic and "
                      "Lyons both interfered in the Heatwave submission match against Jaida "
                      "Parker. Sources give the group no settled name, so none is printed."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One family name, four presentations.",
        cards=[
            dict(mono="NN", era="Stampede &middot; 2003&ndash;2007", name="Nattie Neidhart",
                 desc="The Dungeon graduate on the Calgary circuit, Stampede Women's Pacific "
                      "Champion, with stops in England, Japan (as Nadia Hart) and SHIMMER."),
            dict(mono="HD", era="WWE &middot; 2008&ndash;2010", name="The Hart Dynasty's manager",
                 desc="Debuting as Natalya on SmackDown in April 2008, then managing her cousin "
                      "Harry Smith and future husband Tyson Kidd as the family's next team."),
            dict(mono="QH", era="WWE &middot; 2010&ndash;2025", name="The Queen of Harts",
                 desc="The long middle of the career: three WWE titles, the Sharpshooter as a "
                      "family heirloom, Total Divas on E!, and the Guinness-record workload. "
                      "Face and heel turns came and went without changing the core."),
            dict(mono="LL", era="WWE &middot; 2026&ndash;present", name="Nattie, the Lowkey Legend",
                 desc="The heel refresh after the January 19, 2026 attack on Maxxine Dupri: a "
                      "new name, gear and theme at the Royal Rumble, a veteran's group in NXT, "
                      "and a stated goal of being a major heel."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Calgary basement to the most WWE matches any woman has had, and still adding to it.",
        rows=[
            dict(year="2000", title="Matrats host",
                 desc="Hosts and ring-announces Calgary's teen wrestling show while training in "
                      "the Hart family Dungeon."),
            dict(year="2003", title="Stampede debut",
                 desc="Wrestles for Stampede Wrestling as Nattie Neidhart. Tours England in 2004."),
            dict(year="2005", title="First championship",
                 desc="Becomes the first Stampede Women's Pacific Champion on June 17 and tours "
                      "Japan from March as Nadia Hart."),
            dict(year="2006", title="SHIMMER and ECCW",
                 desc="Wins the ECCW SuperGirls title on October 8 and debuts for SHIMMER that "
                      "month, losing to Sara Del Rey and beating Ariel."),
            dict(year="2007", title="Signs with WWE",
                 desc="Signs January 5 and passes through Deep South, FCW and OVW, where the "
                      "Next Generation Hart Foundation forms."),
            dict(year="2008", title="SmackDown debut",
                 desc="First WWE television appearance on April 4, aiding Victoria."),
            dict(year="2009", title="The Hart Dynasty",
                 desc="Joins Tyson Kidd and David Hart Smith on ECW in May as the family's new "
                      "team."),
            dict(year="2010", title="WrestleMania XXVI and the Divas title",
                 desc="In Bret Hart's corner against Mr. McMahon on March 28. Wins the Divas "
                      "Championship at Survivor Series on November 21."),
            dict(year="2013", title="Total Divas",
                 desc="Joins E!'s Total Divas and stays for all nine seasons through 2019. "
                      "Marries Tyson Kidd on June 26."),
            dict(year="2014", title="NXT TakeOver",
                 desc="Loses the NXT Women's Championship tournament final to Charlotte at the "
                      "first TakeOver on May 29."),
            dict(year="2017", title="SmackDown Women's Champion",
                 desc="Wrestles in the first women's Money in the Bank ladder match, then beats "
                      "Naomi at SummerSlam on August 20 for the title."),
            dict(year="2018", title="For her father",
                 desc="Jim Neidhart dies August 13. She wears his ring jacket at SummerSlam, "
                      "dedicates her August 27 Raw win to him, and wins at Evolution."),
            dict(year="2019", title="SummerSlam and Crown Jewel",
                 desc="Accepts the Hart Foundation's Hall of Fame induction for her father, loses "
                      "a submission match to Becky Lynch in Toronto, and beats Lacey Evans in "
                      "Saudi Arabia's first women's match."),
            dict(year="2021", title="Tag team champion",
                 desc="Wins the Women's Tag Team Championship with Tamina on May 14."),
            dict(year="2023", title="Six Guinness World Records",
                 desc="Receives the certificates at Money in the Bank in London. Challenges Rhea "
                      "Ripley twice and teams with Tegan Nox."),
            dict(year="2024", title="NXT title shot",
                 desc="Challenges Roxanne Perez for the NXT Women's Championship on April 9."),
            dict(year="2025", title="Bloodsport, NWA and a memoir",
                 desc="Wins twice at GCW Bloodsport, challenges for the NWA and Evolve women's "
                      "titles and Becky Lynch's Intercontinental title, debuts in AAA, and "
                      "publishes The Last Hart Beating on October 28."),
            dict(year="2026", title="Nattie",
                 desc="Turns heel on Maxxine Dupri, returns to the name Nattie at the Royal "
                      "Rumble, leads a group in NXT, feuds with Jaida Parker, and debuts on NWA "
                      "Powerrr on September 26."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who she went to war with.",
        cards=[
            dict(name="LayCool",
                 desc="Michelle McCool and Layla held the Divas title as a pair. Natalya beat "
                      "both at once at Survivor Series 2010, then with Beth Phoenix beat them "
                      "again in a tables match at TLC a month later."),
            dict(name="Charlotte Flair", slug="charlotte-flair",
                 desc="Charlotte beat her in the 2014 NXT TakeOver tournament final and again "
                      "on November 14, 2017, when Natalya lost the SmackDown Women's "
                      "Championship by submission."),
            dict(name="Ronda Rousey",
                 desc="A friend and storyline training partner in 2018. Natalya stood at "
                      "ringside for Rousey's SummerSlam title win, then challenged her twice: "
                      "on Raw on December 24, 2018 and at Money in the Bank 2022."),
            dict(name="Becky Lynch", slug="becky-lynch",
                 desc="The SummerSlam 2019 submission match in Toronto, an August 2025 "
                      "Intercontinental title shot, and the January 2026 night she helped Lynch "
                      "beat Maxxine Dupri. She then eliminated Lynch from the 2026 Rumble."),
            dict(name="Rhea Ripley", slug="rhea-ripley",
                 desc="Ripley and Nikki A.S.H. took her tag titles in 2021, and Ripley beat her "
                      "twice in 2023. In October 2026 Nattie called Ripley giving and unselfish, "
                      "counting nearly 20 TV matches together."),
            dict(name="Jaida Parker",
                 desc="The 2026 NXT feud: a Nattie win on June 16, a towel-stoppage loss on July "
                      "21, and a submission loss at Heatwave on August 30, where Parker tapped "
                      "her with the Sharpshooter."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Writing",
        lead="Reality TV, a newspaper column and a memoir.",
        rows=[
            dict(when="2000&ndash;01", title="Matrats", kind="TV",
                 desc="Host and ring announcer on the Calgary teen wrestling program."),
            dict(when="2013&ndash;19", title="Total Divas", kind="TV",
                 desc="E! reality series. She is the only main cast member who appeared in all "
                      "nine seasons."),
            dict(when="2017&ndash;", title="Calgary Sun and Edmonton Sun", kind="Column",
                 desc="A weekly newspaper column since October 2017."),
            dict(when="2025", title="The Last Hart Beating: From the Dungeon to WWE", kind="Book",
                 desc="Her memoir, published by BenBella Books on October 28, 2025."),
            dict(when="2026", title="Bring It", kind="Music",
                 desc="Her Nattie-era entrance theme, released to streaming on April 13, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records, with the counting rules that make them true.",
        stats=[
            ("1,514", "WWE matches, 2023"),
            ("663",   "WWE wins, 2023"),
            ("8",     "WrestleMania appearances"),
        ],
        rows=[
            dict(name="Six Guinness World Records",
                 sub="Presented at Money in the Bank in London, July 1, 2023: most WWE matches by "
                     "a woman (1,514), most WWE wins by a woman (663), most PLE appearances by a "
                     "woman (75), most WrestleMania appearances by a woman (8), most Raw matches "
                     "(174) and most SmackDown matches (200). The numbers are frozen at June "
                     "2023 and have grown since."),
            dict(name="First woman to hold the Divas and SmackDown Women's titles",
                 sub="Divas Champion in 2010, SmackDown Women's Champion in 2017."),
            dict(name="In the first women's match in Saudi Arabia",
                 sub="Beat Lacey Evans at Crown Jewel on October 31, 2019."),
            dict(name="In the first women's Money in the Bank ladder match",
                 sub="June 18, 2017. Carmella won."),
            dict(name="Every season of Total Divas",
                 sub="The only main cast member across all nine seasons, 2013 to 2019."),
            dict(name="Longest-tenured active woman in WWE",
                 sub="Signed January 5, 2007, per Wikipedia's accounting. Tenure claims depend "
                     "on whether developmental time counts."),
            dict(name="Canadian Hall of Fame inductee",
                 sub="Canadian Pro-Wrestling Hall of Fame and Canadian Wrestling Hall of Fame, "
                     "both 2023; Women's Wrestling Hall of Fame Susan Tex Green Award, 2025."),
        ],
        footnote=("No career win-loss total appears on this page. The figures earlier versions "
                  "printed had no source. Guinness's 2023 count is the only verified total."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/natalya"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Natalya_(wrestler)"),
        dict(k="Guinness World Records", v="The six records, 2023",
             href="https://www.guinnessworldrecords.com/news/2023/6/natalya-confirmed-as-most-successful-female-wwe-superstar-of-all-time"),
        dict(k="WWE.com", v="SummerSlam 2018: her father's ring jacket",
             href="https://wwe.com/amp/shows/summerslam/summerslam-2018/article/natalya-father-jim-the-anvil-neidhart-ring-jacket"),
        dict(k="WWE.com", v="NXT Heatwave 2026: Parker vs. Nattie",
             href="https://www.wwe.com/nxt-heatwave-2026/nattie-parker"),
        dict(k="Fightful", v="NWA Powerrr results, September 26, 2026",
             href="https://www.fightful.com/wrestling-news/nwa-powerrr-results-9-26"),
        dict(k="BenBella Books", v="The Last Hart Beating",
             href="https://benbellabooks.com/shop/the-last-hart-beating/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/natalya.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Natalya still wrestling in 2026?",
            a="Yes. She works as <b>Nattie</b> under a WWE contract and has wrestled on Raw, NXT "
              "and, with WWE's blessing, for the NWA. Her last WWE match found was a submission "
              "loss to Jaida Parker at NXT Heatwave on August 30, 2026. Her most recent match found "
              "was a triple threat win over Kenzie and Kylie Paige on NWA Powerrr, aired September "
              "26, 2026. No later match was found as of November 9, 2026.",
            q_ld="Is Natalya still wrestling in 2026?",
            a_ld="Yes. As of November 9, 2026, Natalya wrestles as Nattie under a WWE contract. "
                 "Her last WWE match found was a submission loss to Jaida Parker at NXT Heatwave "
                 "on August 30, 2026, and her most recent match found was a triple threat win "
                 "over Kenzie Paige and Kylie Paige on NWA Powerrr on September 26, 2026."),
        dict(
            q="Why did Natalya change her name to Nattie?",
            a="WWE returned her to <b>Nattie</b> for the 2026 Royal Rumble on January 31, with a "
              "new theme and gear, two weeks after she turned heel on Maxxine Dupri. WWE.com now "
              "lists her as Nattie, &ldquo;The Lowkey Legend.&rdquo; Outside WWE she uses Nattie "
              "Neidhart, the name she wrestled under in Stampede.",
            q_ld="Why did Natalya change her name to Nattie?",
            a_ld="Natalya's ring name changed to Nattie for the 2026 Royal Rumble on January 31, "
                 "2026, along with a new theme and gear, shortly after her January 19 heel turn "
                 "on Maxxine Dupri. WWE.com lists her as Nattie, The Lowkey Legend."),
        dict(
            q="How is Natalya related to Bret Hart and the British Bulldog?",
            a="Bret Hart is her uncle. Her mother, Ellie, is Stu Hart's daughter and Bret's "
              "sister, and her father, Jim Neidhart, was Bret's partner in The Hart Foundation. "
              "The British Bulldog married Ellie's sister Diana, so his son, <b>Harry Smith</b> "
              "(David Hart Smith), is Natalya's cousin and was her Hart Dynasty teammate.",
            q_ld="How is Natalya related to Bret Hart and the British Bulldog?",
            a_ld="Natalya is the daughter of Jim Neidhart and Ellie Hart, which makes Bret Hart "
                 "and Owen Hart her uncles and Stu Hart her grandfather. The British Bulldog, "
                 "Davey Boy Smith, married Diana Hart, so his son Harry Smith (David Hart Smith) "
                 "is Natalya's cousin and was her partner in the Hart Dynasty."),
        dict(
            q="What championships has Natalya won in WWE?",
            a="Three, one reign each: the <b>Divas Championship</b> (Survivor Series 2010), the "
              "<b>SmackDown Women's Championship</b> (SummerSlam 2017, from Naomi) and the "
              "<b>Women's Tag Team Championship</b> with Tamina (May 14, 2021). The Hart "
              "Dynasty's 2010 tag titles belonged to Tyson Kidd and Harry Smith, not to her.",
            q_ld="What championships has Natalya won in WWE?",
            a_ld="Natalya has won three WWE championships, one reign each: the WWE Divas "
                 "Championship at Survivor Series on November 21, 2010, the SmackDown Women's "
                 "Championship from Naomi at SummerSlam on August 20, 2017, and the WWE Women's "
                 "Tag Team Championship with Tamina on May 14, 2021."),
        dict(
            q="What Guinness World Records does Natalya hold?",
            a="Six, presented in London in July 2023: most WWE matches by a woman (1,514), most "
              "wins (663), most PLE appearances (75), most WrestleMania appearances (8), most Raw "
              "matches (174) and most SmackDown matches (200). The figures are as of June 2023.",
            q_ld="What Guinness World Records does Natalya hold?",
            a_ld="Natalya holds six Guinness World Records, presented in July 2023: most WWE "
                 "matches by a female wrestler (1,514), most WWE wins by a female wrestler (663), "
                 "most WWE premium live event appearances by a female wrestler (75), most "
                 "WrestleMania appearances by a female wrestler (8), most Raw matches (174) and "
                 "most SmackDown matches (200)."),
        dict(
            q="How did Natalya honor her father, Jim Neidhart?",
            a="He died on August 13, 2018. At SummerSlam on August 19 she wore his pink-and-black "
              "Hart Foundation ring jacket at ringside. On Raw on August 27 she beat Alicia Fox "
              "and dedicated the win to him. In April 2019 she accepted The Hart Foundation's "
              "Hall of Fame induction on his behalf.",
            q_ld="How did Natalya honor her father Jim Neidhart in 2018?",
            a_ld="After Jim Neidhart died on August 13, 2018, Natalya wore his pink-and-black "
                 "Hart Foundation ring jacket at SummerSlam on August 19, 2018, and dedicated "
                 "her August 27, 2018 Raw win over Alicia Fox to him. In April 2019 she accepted "
                 "the Hart Foundation's WWE Hall of Fame induction on his behalf."),
        dict(
            q="Where did Natalya train?",
            a="In the Hart family Dungeon in Calgary, with Bruce and Ross Hart among her "
              "trainers. WWE says Bret Hart taught her the Sharpshooter. She debuted for "
              "Stampede Wrestling in 2003 and wrestled in England, Japan and SHIMMER before WWE "
              "signed her in January 2007.",
            q_ld="Where did Natalya train to wrestle?",
            a_ld="Natalya trained in the Hart family Dungeon in Calgary, with Bruce Hart and Ross "
                 "Hart among her trainers, and learned the Sharpshooter from Bret Hart. She "
                 "debuted for Stampede Wrestling in 2003 and signed with WWE on January 5, 2007."),
        dict(
            q="Was Natalya on Total Divas?",
            a="Yes, for its whole run. She was the only main cast member to appear in all nine "
              "seasons, from 2013 to 2019, alongside her husband TJ Wilson (Tyson Kidd).",
            q_ld="Was Natalya on Total Divas?",
            a_ld="Yes. Natalya was the only main cast member to appear in all nine seasons of E!'s "
                 "Total Divas, which ran from 2013 to 2019."),
        dict(
            q="Did Natalya write a book?",
            a="Yes. <i>The Last Hart Beating: From the Dungeon to WWE</i> was published by "
              "BenBella Books on October 28, 2025. She has also written a weekly column for the "
              "Calgary Sun and Edmonton Sun since October 2017.",
            q_ld="Did Natalya write a book?",
            a_ld="Yes. Natalya's memoir, The Last Hart Beating: From the Dungeon to WWE, was "
                 "published by BenBella Books on October 28, 2025."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Natalie Katherine Neidhart", sub="Neidhart-Wilson after marriage"),
        dict(label="Born", value="May 27, 1982", sub="Calgary, Alberta, Canada &middot; age 44"),
        dict(label="Billed from", value="Calgary, Alberta, Canada"),
        dict(label="Height", value="5&#8242;5&#8243;", sub="165 cm &middot; WWE.com"),
        dict(label="Weight", value="135 lb", sub="61 kg &middot; billed; WWE.com lists none"),
        dict(label="Debut", value="2003", sub="Stampede Wrestling, as Nattie Neidhart"),
        dict(label="Signed", value="January 5, 2007", sub="WWE; SmackDown debut April 4, 2008"),
        dict(label="Trained by", value="The Hart family Dungeon",
             sub="Bruce and Ross Hart; the Sharpshooter from Bret Hart"),
        dict(label="Family", value="Jim Neidhart &amp; Ellie Hart",
             sub="niece of Bret and Owen Hart; cousin of Harry Smith"),
        dict(label="Finisher", value="Sharpshooter", sub="plus the discus clothesline"),
        dict(label="Last match", value="September 26, 2026",
             sub="W, triple threat, NWA Powerrr"),
        dict(label="Also known as", value="Nattie &middot; The Queen of Harts &middot; The Lowkey Legend"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1982-05-27",
    bornplace="Calgary, Alberta, Canada",
    nationality="Canada",
    height_cm=165,
    weight_kg=61,
    ld=dict(
        alternateName=["Nattie", "Nattie Neidhart", "Natalie Katherine Neidhart",
                       "Natalie Neidhart-Wilson", "The Queen of Harts"],
        award=["WWE Divas Championship (1 reign, 2010-2011)",
               "WWE SmackDown Women's Championship (1 reign, 2017)",
               "WWE Women's Tag Team Championship (1 reign, with Tamina, 2021)",
               "Stampede Women's Pacific Championship (2 reigns)",
               "ECCW SuperGirls Championship (1 reign, 2006)",
               "Six Guinness World Records (2023)",
               "Canadian Pro-Wrestling Hall of Fame (2023)"],
        knowsAbout=["Professional wrestling", "WWE", "Submission wrestling",
                    "Women's professional wrestling", "Hart family wrestling"],
        description="Natalya, also known as Nattie Neidhart, is a Canadian professional wrestler "
                    "signed to WWE since 2007. The daughter of Jim Neidhart and niece of Bret "
                    "Hart, she trained in the Hart family Dungeon in Calgary. She has held the "
                    "WWE Divas Championship, the SmackDown Women's Championship and the WWE "
                    "Women's Tag Team Championship, and holds six Guinness World Records "
                    "including the most WWE matches by a female wrestler. As of November 2026 "
                    "she is active as Nattie in WWE and has also wrestled for GCW Bloodsport "
                    "and the NWA.",
        sameAs=["https://www.wwe.com/superstars/natalya",
                "https://en.wikipedia.org/wiki/Natalya_(wrestler)",
                "https://x.com/NatbyNature",
                "https://www.instagram.com/natbynature/"],
    ),
)
