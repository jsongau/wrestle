# -*- coding: utf-8 -*-
"""Kairi Sane - dossier data.

Compiled November 9, 2026, from data/kairi-sane.md (every fact there carries a
URL). New page, nothing harvested. She is a free agent: WWE released her on April
24, 2026, her non-compete ended in July, and as of October 20, 2026 she had not
signed with AEW or wrestled anywhere. She was booked for Chris Jericho's cruise
(November 7-11, 2026) as a meet-and-greet guest, billed KAIRI. The "now" fields
say exactly that and nothing more.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No star rating for any of her matches was verified.
  * No walk-out band. "The Next Voyage" by CFO$ comes from one source and no
    streaming link was verified, so the listen row would have no honest href.
  * No social links. Handles were not verified in an opened source.
  * world_titles="1" counts the World of Stardom Championship only. The IWGP
    Women's and NXT Women's titles are listed in Titles, not counted as world
    titles.
  * Crown Jewel 2025 and Survivor Series 2025 losses are in prose only: their
    opponents were not captured in the fetched text.
  * The brief's premise of a Women's Tag reign with Dakota Kai is false. All
    three reigns were with Asuka. Flagged in the .md.
"""

ROWS = [
    # ---- Stardom, first run (as Kairi Hojo)
    dict(result="L", date="2012-01-07", promo="STARDOM",
         event="Stardom", opponent="Yuzuki Aikawa",
         stip="Pro debut", title=""),
    dict(result="W", date="2015-03-29", promo="STARDOM", landmark=True, type="tag",
         event="Stardom", opponent="Kyoko Kimura & Io Shirai",
         stip="Three-way, wins Stardom's top title", title="World of Stardom Championship"),
    dict(result="L", date="2015-07-26", promo="STARDOM",
         event="Stardom", opponent="Meiko Satomura",
         stip="Singles, the 119-day reign ends", title="World of Stardom Championship"),
    dict(result="W", date="2015-09-23", promo="STARDOM", landmark=True,
         event="5STAR Grand Prix 2015", opponent="Hudson Envy",
         stip="Tournament final", title=""),
    dict(result="W", date="2016-05-15", promo="STARDOM", landmark=True,
         event="Stardom", opponent="Santana Garrett",
         stip="Singles, wins it on her fourth attempt", title="Wonder of Stardom Championship"),
    dict(result="W", date="2016-11-11", promo="STARDOM", type="tag",
         event="Goddesses of Stardom Tag League 2016", opponent="Io Shirai & Mayu Iwatani",
         stip="With Yoko Bito, league winners", title=""),
    dict(result="L", date="2017-05-14", promo="STARDOM",
         event="Stardom", opponent="Mayu Iwatani",
         stip="Singles, ends a 364-day reign with nine defenses",
         title="Wonder of Stardom Championship"),
    # ---- WWE, first run
    dict(result="W", date="2017-07-13", promo="WWE",
         event="Mae Young Classic, first round", opponent="Tessa Blanchard",
         stip="WWE debut, taped at Full Sail, aired August 28", title=""),
    dict(result="W", date="2017-07-14", promo="WWE",
         event="Mae Young Classic, second round", opponent="Bianca Belair",
         stip="Taped at Full Sail", title=""),
    dict(result="W", date="2017-07-14", promo="WWE",
         event="Mae Young Classic, quarterfinal", opponent="Dakota Kai",
         stip="Taped at Full Sail", title=""),
    dict(result="W", date="2017-07-14", promo="WWE",
         event="Mae Young Classic, semifinal", opponent="Toni Storm",
         stip="Taped at Full Sail, aired September 4", title=""),
    dict(result="W", date="2017-09-12", promo="WWE", landmark=True,
         event="Mae Young Classic final, Las Vegas", opponent="Shayna Baszler",
         stip="Wins the inaugural tournament", title=""),
    dict(result="L", date="2018-01-28", promo="WWE", type="tag",
         event="Royal Rumble 2018", opponent="Women's Royal Rumble field",
         stip="Entered No. 6, eliminated by Dana Brooke", title=""),
    dict(result="W", date="2018-08-18", promo="WWE", landmark=True,
         event="NXT TakeOver: Brooklyn 4", opponent="Shayna Baszler",
         stip="Singles, title change", title="NXT Women's Championship"),
    dict(result="L", date="2018-10-28", promo="WWE", landmark=True,
         event="WWE Evolution", opponent="Shayna Baszler",
         stip="Singles, the 71-day reign ends after interference", title="NXT Women's Championship"),
    dict(result="W", date="2019-10-06", promo="WWE", landmark=True, type="tag",
         event="Hell in a Cell 2019", opponent="Alexa Bliss & Nikki Cross",
         stip="With Asuka as The Kabuki Warriors", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2020-04-04", promo="WWE", type="tag",
         event="WrestleMania 36 Night 1", opponent="Alexa Bliss & Nikki Cross",
         stip="With Asuka, the 181-day reign ends", title="WWE Women's Tag Team Championship"),
    # ---- Stardom and NJPW (as KAIRI)
    dict(result="W", date="2022-11-20", promo="NJPW", landmark=True,
         event="NJPW x Stardom Historic X-Over", opponent="Mayu Iwatani",
         stip="Singles, crowned the first IWGP Women's Champion",
         title="IWGP Women's Championship"),
    dict(result="W", date="2023-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom 17, Tokyo Dome", opponent="Tam Nakano",
         stip="Singles, title defense", title="IWGP Women's Championship"),
    dict(result="L", date="2023-02-18", promo="NJPW", landmark=True,
         event="Battle in the Valley", opponent="Mercedes Moné",
         stip="Singles, the 90-day reign ends", title="IWGP Women's Championship"),
    # ---- WWE, second run
    dict(result="W", date="2024-01-26", promo="WWE", landmark=True, type="tag",
         event="SmackDown", opponent="Katana Chance & Kayden Carter",
         stip="With Asuka, for Damage CTRL", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2024-05-04", promo="WWE", type="tag",
         event="Backlash: France", opponent="Bianca Belair & Jade Cargill",
         stip="With Asuka, the 99-day reign ends", title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2025-05-26", promo="WWE",
         event="Raw", opponent="Liv Morgan",
         stip="First televised singles win since July 2020", title=""),
    dict(result="W", date="2025-11-10", promo="WWE", landmark=True, type="tag",
         event="Raw", opponent="Alexa Bliss & Charlotte Flair",
         stip="With Asuka, third Kabuki Warriors reign", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-01-05", promo="WWE", type="tag",
         event="Raw", opponent="Rhea Ripley & Iyo Sky",
         stip="With Asuka, the 56-day reign ends", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-01-31", promo="WWE", type="tag",
         event="Royal Rumble 2026", opponent="Women's Royal Rumble field",
         stip="Entered No. 28, eliminated Asuka, eliminated by Iyo Sky", title=""),
    dict(result="L", date="2026-04-20", promo="WWE", landmark=True, type="tag",
         event="Raw, after WrestleMania 42", opponent="Rhea Ripley & Iyo Sky",
         stip="With Asuka, her last WWE match before the April 24 release", title=""),
]

DATA = dict(
    slug="kairi-sane",
    name="Kairi Sane",
    realname="Kaori Housako",
    epithet="The Pirate Princess",
    hook="Record & Titles",
    art="kairi-sane",

    meta_desc=("Kairi Sane, the Pirate Princess: World of Stardom Champion as Kairi Hojo, first Mae "
               "Young Classic winner, NXT Women's Champion, first IWGP Women's Champion, and three-time "
               "WWE Women's Tag Team Champion with Asuka. Full sourced record and career."),
    og_desc=("The Pirate Princess: Stardom's top title, the first Mae Young Classic, the first IWGP "
             "Women's title, and three tag reigns with Asuka. Sourced record, titles and career."),
    tw_desc="Kairi Sane: first Mae Young Classic winner, first IWGP Women's Champion, 3 tag reigns with Asuka.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2012",
    height_imp="5&#8242;1&#8243;",
    weight_lb="115",
    world_titles="1",
    vitals_tagline="The Pirate Princess",
    support_note="Games &middot; Watch &middot; Read",
    sp_items=[
        dict(ic="2K", title="WWE 2K", sub="Playable from WWE 2K19 to WWE 2K26",
             tag="Play", href="https://wwe.2k.com/"),
        dict(ic="SD", title="Stardom", sub="Where she debuted in 2012 as Kairi Hojo",
             tag="Visit", href="https://en.wikipedia.org/wiki/World_Wonder_Ring_Stardom"),
        dict(ic="MYC", title="Mae Young Classic final", sub="The 2017 win over Shayna Baszler",
             tag="Read", href="https://www.wwe.com/shows/maeyoungclassic/2017-09-12-mae-young-classic-finals/article/kairi-sane-def-shayna-baszler"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Kairi_Sane"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Kairi Hojo &middot; KAIRI &middot; The Kabuki Warriors &middot; Damage CTRL",
    hero_tag="Hikari, Yamaguchi, Japan &middot; <em>Stardom &middot; NXT &middot; WWE &middot; NJPW &middot; 2012&ndash;present</em>",
    now_label="NOW",
    now_bold="Free agent",
    now_tail=(" &middot; released by WWE on April 24, 2026; unsigned and yet to wrestle again as of "
              "October 20, 2026, with AEW interest reported"),
    hstats=[
        dict(value="1st",  x=False, label="Mae Young Classic winner"),
        dict(value="1st",  x=False, label="IWGP Women's Champion"),
        dict(value="3",    x=True,  label="WWE Women's Tag reigns"),
        dict(value="71",   x=False, label="Day NXT Women's reign"),
    ],
    ghost_link="From competitive sailor to the first winner of two new titles",
    vlabel="Est. 2012 &middot; Hikari, Japan",
    mono="KS",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Kairi Sane</b> has a habit of being first. She won the first Mae Young Classic in 2017, "
        "beating Shayna Baszler in the final in Las Vegas. Five years later she became the first IWGP "
        "Women's Champion, beating Mayu Iwatani at the NJPW and Stardom Historic X-Over show on "
        "November 20, 2022. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">winner of the Mae Young Classic, September 12, 2017, over Shayna Baszler</span></span>'
        "In between she held the NXT Women's Championship and won the WWE Women's Tag Team "
        "Championship with Asuka as The Kabuki Warriors. Before any of it she was Kairi Hojo, the "
        "World of Stardom Champion and 2015 Stardom MVP.",

        "Two corrections to the common retelling. First, her Mae Young Classic final opponent was "
        "<b>Shayna Baszler</b>, not Toni Storm. Storm was the semifinal. Second, every one of her three "
        "WWE Women's Tag Team reigns was with <b>Asuka</b>. Dakota Kai was a Damage CTRL stablemate, "
        "but Kai's tag title reigns came with Iyo Sky, not with Sane.",

        "She was born Kaori Housako on September 23, 1988, in Hikari, Yamaguchi Prefecture. She "
        "sailed competitively at the national and world level, earned a literature degree from Hosei "
        "University, and acted on stage before Stardom accepted her. She debuted on January 7, 2012. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">336</span>'
        '<span class="pull-cap">combined days as WWE Women&rsquo;s Tag Team Champion with Asuka across three reigns</span></span>'
        "The sailing gave her the Pirate Princess name and the diving elbow gave her the finish. WWE "
        "signed her in March 2017. The NXT title came at TakeOver: Brooklyn 4 on August 18, 2018, and "
        "left 71 days later at Evolution. The first tag reign ran 181 days from Hell in a Cell 2019 to "
        "WrestleMania 36.",

        "She left WWE television in July 2020 to return to Japan, worked for WWE there as an "
        "ambassador and coach, and went back to Stardom as KAIRI in 2022. The IWGP Women's reign lasted "
        "90 days and ended against Mercedes Mon&eacute; at Battle in the Valley. WWE brought her back at "
        "Crown Jewel on November 4, 2023, into Damage CTRL, and she won two more tag reigns with Asuka. "
        "WWE released her on April 24, 2026, four days after her last match. As of November 9, 2026 she "
        "is a free agent who has not wrestled since. She was booked for Chris Jericho's November cruise "
        "as a meet-and-greet guest.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["STARDOM", "WWE", "NJPW"],
        promo_labels={"STARDOM": "Stardom", "WWE": "WWE", "NJPW": "NJPW"},
        stats=[
            ("1&times;", "World of Stardom"),
            ("1&times;", "Wonder of Stardom"),
            ("1&times;", "NXT Women's"),
            ("1&times;", "IWGP Women's"),
            ("3&times;", "WWE Women's Tag"),
            ("2017",     "Mae Young Classic"),
        ],
        lead=("Twenty-seven documented bouts. This is a highlight set, not a career count: title changes, "
              "tournament runs, Royal Rumbles and her first and last matches. Only bouts with a sourced "
              "date and opponent are listed. No career win-loss total is published because none was "
              "verified. Filter by promotion or match type, tap a column header to sort, and turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1st", "Mae Young Classic"),
            ("1st", "IWGP Women's Champion"),
            ("3&times;", "Kabuki Warriors reigns"),
            ("2015", "Stardom MVP"),
        ],
        lead=("Gold in Stardom, NXT, WWE and NJPW. Reign lengths are computed from the dates in the "
              "sources. Stardom reign counts are Wikipedia's."),
        rows=[
            dict(ic="T", name="WWE Women's Tag Team Championship", count="3",
                 sub="All with Asuka as The Kabuki Warriors &middot; October 6, 2019 &ndash; April 4, "
                     "2020 (181 days) &middot; January 26 &ndash; May 4, 2024 (99 days) &middot; "
                     "November 10, 2025 &ndash; January 5, 2026 (56 days)"),
            dict(ic="N", name="NXT Women's Championship", count="1",
                 sub="August 18 &ndash; October 28, 2018 &middot; won from Shayna Baszler at "
                     "TakeOver: Brooklyn 4, lost to her at Evolution &middot; <b>71 days</b>"),
            dict(ic="I", name="IWGP Women's Championship", count="1",
                 sub="Inaugural champion &middot; November 20, 2022 &ndash; February 18, 2023 &middot; "
                     "beat Mayu Iwatani, defended against Tam Nakano at Wrestle Kingdom 17, lost to "
                     "Mercedes Mon&eacute; &middot; <b>90 days</b>"),
            dict(ic="S", name="World of Stardom Championship", count="1",
                 sub="March 29 &ndash; July 26, 2015, as Kairi Hojo &middot; won in a three-way over "
                     "Kyoko Kimura and Io Shirai, lost to Meiko Satomura &middot; 119 days"),
            dict(ic="D", name="Wonder of Stardom Championship", count="1",
                 sub="May 15, 2016 &ndash; May 14, 2017 &middot; won from Santana Garrett, lost to "
                     "Mayu Iwatani &middot; <b>nine defenses</b>"),
            dict(ic="G", name="Goddesses of Stardom Championship", count="3",
                 sub="With Natsumi Showzuki (2013), Nanae Takahashi (2014&ndash;15) and Yoko Bito "
                     "(December 22, 2016 &ndash; March 5, 2017)"),
            dict(ic="A", name="Artist of Stardom Championship", count="4",
                 sub="Trios title &middot; including Threedom with Io Shirai and Mayu Iwatani (2016) "
                     "and REStart with Natsupoi and Saori Anou (2023, 34 days)"),
            dict(ic="M", name="Mae Young Classic", count="2017",
                 sub="Beat Tessa Blanchard, Bianca Belair, Dakota Kai, Toni Storm and, in the "
                     "September 12 final, Shayna Baszler"),
            dict(ic="5", name="5STAR Grand Prix and Tag League", count="2",
                 sub="5STAR Grand Prix 2015 (final over Hudson Envy) &middot; Goddesses of Stardom Tag "
                     "League 2016 with Yoko Bito"),
            dict(ic="Y", name="Year-end honors", count="4",
                 sub="Stardom MVP 2015 &middot; NXT Female and Overall Competitor of the Year 2018 "
                     "&middot; WWE Women's Tag Team of the Year 2019, with Asuka"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="One tag team across seven years, and the stable that brought her back.",
        cards=[
            dict(era="Stardom &middot; 2016",
                 name="Threedom",
                 members="Kairi Hojo, Io Shirai, Mayu Iwatani",
                 desc="The trio that held the Artist of Stardom Championship from February 28 to October "
                      "2, 2016. It put her in the same corner as the two wrestlers who defined her Stardom "
                      "years."),
            dict(era="WWE &middot; 2019&ndash;2020, 2023&ndash;2026",
                 name="The Kabuki Warriors",
                 members="Kairi Sane, Asuka; Paige as manager in 2019",
                 desc="Announced April 16, 2019 on SmackDown Live. Three Women's Tag Team Championship "
                      "reigns, 336 days in all, and the 2019 WWE Women's Tag Team of the Year award. The "
                      "team ended with her release in April 2026."),
            dict(era="WWE &middot; 2023&ndash;2025",
                 name="Damage CTRL",
                 members="Bayley, Iyo Sky, Dakota Kai, Kairi Sane, Asuka",
                 desc="She joined on the November 10, 2023 SmackDown. With Asuka she won the tag titles "
                      "for the group on January 26, 2024, and the two expelled Bayley on February 2. "
                      "The stable faded after Dakota Kai's release in May 2025 and Asuka declared it over "
                      "on June 23, 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names, one wrestler: <b>Kairi Hojo</b> in Stardom, <b>Kairi Sane</b> in WWE, "
             "<b>KAIRI</b> on the return to Japan.",
        cards=[
            dict(mono="KH", era="Stardom &middot; 2012&ndash;2017", name="Kairi Hojo",
                 desc="The Pirate Princess, named for her sailing past. World of Stardom Champion, Wonder "
                      "of Stardom Champion for nearly a year, 2015 5STAR Grand Prix winner and 2015 "
                      "Stardom MVP."),
            dict(mono="KS", era="WWE &middot; 2017&ndash;2020, 2023&ndash;2026", name="Kairi Sane",
                 desc="Introduced at a Tokyo house show on June 30, 2017. The Mae Young Classic winner, "
                      "NXT Women's Champion and half of The Kabuki Warriors. A babyface for most of it, "
                      "with heel turns inside Damage CTRL and again on September 22, 2025."),
            dict(mono="K", era="Stardom &amp; NJPW &middot; 2022&ndash;2023, 2026", name="KAIRI",
                 desc="The all-caps name she took back to Stardom in February 2022. Under it she became "
                      "the first IWGP Women's Champion. Promoters billed her as KAIRI again in October "
                      "2026 for the Jericho cruise."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Sailor, actor, Stardom champion, then a career split between Florida and Tokyo.",
        rows=[
            dict(year="2011", title="Stardom pro test",
                 desc="Passes the test on November 14, 2011 in Stardom's third trainee class, trained by "
                      "Fuka Kakimoto."),
            dict(year="2012", title="Debut as Kairi Hojo",
                 desc="Loses her first match to Yuzuki Aikawa on January 7, 2012."),
            dict(year="2015", title="Top of Stardom",
                 desc="Wins the World of Stardom Championship on March 29 and holds it until Meiko "
                      "Satomura takes it on July 26. Wins the 5STAR Grand Prix on September 23. Named "
                      "Stardom MVP."),
            dict(year="2016", title="Wonder of Stardom",
                 desc="Wins the Wonder of Stardom Championship from Santana Garrett on May 15 and the "
                      "Goddesses tag league with Yoko Bito on November 11."),
            dict(year="2017", title="WWE and the Mae Young Classic",
                 desc="Signs with WWE in March, loses the Wonder title to Mayu Iwatani on May 14, and wins "
                      "the first Mae Young Classic on September 12 over Shayna Baszler."),
            dict(year="2018", title="NXT Women's Champion",
                 desc="Wins the title from Baszler at TakeOver: Brooklyn 4 on August 18 and loses it back "
                      "at Evolution on October 28. Named NXT Female and Overall Competitor of the Year."),
            dict(year="2019", title="The Kabuki Warriors",
                 desc="Teams with Asuka from April 16 and wins the Women's Tag Team Championship at Hell "
                      "in a Cell on October 6."),
            dict(year="2020", title="Back to Japan",
                 desc="Loses the tag titles at WrestleMania 36 on April 4. Wrestles her last Raw of the "
                      "first run on July 20 and moves home, then joins WWE's Japan operation as an "
                      "ambassador and coach in October."),
            dict(year="2022", title="KAIRI and the IWGP title",
                 desc="Returns to Stardom as KAIRI in March and becomes the first IWGP Women's Champion "
                      "on November 20."),
            dict(year="2023", title="Two promotions, two returns",
                 desc="Defends against Tam Nakano at Wrestle Kingdom 17, loses the title to Mercedes "
                      "Mon&eacute; on February 18, leaves Stardom in October, and returns to WWE at Crown "
                      "Jewel on November 4."),
            dict(year="2024", title="Damage CTRL gold",
                 desc="Wins the tag titles with Asuka on January 26, expels Bayley from the group, and "
                      "loses the titles at Backlash: France on May 4."),
            dict(year="2025", title="Injury, then a third reign",
                 desc="Has surgery on a torn thumb ligament, returns May 19, beats Liv Morgan on May 26, "
                      "turns heel in September, and wins a third tag reign with Asuka on November 10."),
            dict(year="2026", title="Release",
                 desc="Loses the tag titles to Rhea Ripley and Iyo Sky on January 5. Wrestles her last "
                      "WWE match on April 20 and is released on April 24. A free agent from July."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The women who shaped her record.",
        cards=[
            dict(name="Shayna Baszler",
                 desc="The first rival of the WWE run. Sane beat her in the 2017 Mae Young Classic final "
                      "and again for the NXT Women's Championship at TakeOver: Brooklyn 4. Baszler took "
                      "the title back at Evolution after Jessamyn Duke and Marina Shafir interfered."),
            dict(name="Asuka",
                 desc="Her partner for three tag reigns across seven years. In 2026 the storyline turned "
                      "sour, with Asuka mistreating her. Sane eliminated Asuka from the 2026 Royal Rumble."),
            dict(name="Iyo Sky",
                 desc="A Threedom trios partner in Stardom and a Damage CTRL stablemate in WWE. In 2026 "
                      "Sky took the tag titles from her with Rhea Ripley, eliminated her from the Royal "
                      "Rumble, and beat her in her last WWE match."),
            dict(name="Bayley",
                 desc="Bayley attacked her on Raw in July 2020 as she was leaving WWE. In February 2024 "
                      "Sane and Asuka threw Bayley out of Damage CTRL."),
            dict(name="Alexa Bliss",
                 desc="She and Nikki Cross lost the tag titles to The Kabuki Warriors in 2019 and won "
                      "them back at WrestleMania 36. With Charlotte Flair she lost them to Sane and Asuka "
                      "in November 2025."),
            dict(name="Mercedes Mon&eacute;",
                 desc="Attacked her after Wrestle Kingdom 17 and took the IWGP Women's Championship at "
                      "Battle in the Valley on February 18, 2023."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="A short list. Only what was verified is here.",
        rows=[
            dict(when="2018&ndash;2026", title="WWE 2K series", kind="Game",
                 desc="Video game debut in WWE 2K19, then WWE 2K20, WWE 2K24 (Global Superstars Pack DLC), "
                      "WWE 2K25 and WWE 2K26."),
            dict(when="2017", title="Mae Young Classic", kind="TV",
                 desc="The WWE Network tournament that introduced her to American viewers. She won it."),
            dict(when="2012", title="Stage work", kind="Theater",
                 desc="She acted in theater after university, including a 2012 production, before "
                      "Stardom."),
            dict(when="2022", title="PARA-FIT24", kind="Business",
                 desc="A 24-hour gym she opened in January 2022 inside Sh&#333;nan-Enoshima Station in "
                      "Kanagawa."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Firsts, stated the way the sources state them.",
        stats=[
            ("1st", "Mae Young Classic winner"),
            ("1st", "IWGP Women's Champion"),
            ("336", "Days as tag champion"),
        ],
        rows=[
            dict(name="First Mae Young Classic winner",
                 sub="September 12, 2017, Thomas &amp; Mack Center, Las Vegas, over Shayna Baszler."),
            dict(name="First IWGP Women's Champion",
                 sub="November 20, 2022, NJPW x Stardom Historic X-Over, over Mayu Iwatani. Defended at "
                     "Wrestle Kingdom 17 in the Tokyo Dome."),
            dict(name="Three WWE Women's Tag Team reigns, all with Asuka",
                 sub="181, 99 and 56 days, 336 in all. The 2019 WWE Women's Tag Team of the Year."),
            dict(name="Champion in four promotions",
                 sub="Stardom, NXT, WWE and NJPW."),
            dict(name="Wonder of Stardom, nine defenses",
                 sub="May 15, 2016 to May 14, 2017."),
        ],
        footnote=("No career win-loss total is published. None was verified. Height and weight are "
                  "billed figures. Reign lengths are computed from sourced start and end dates."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Kairi_Sane"),
        dict(k="WWE.com", v="Mae Young Classic final vs. Shayna Baszler",
             href="https://www.wwe.com/shows/maeyoungclassic/2017-09-12-mae-young-classic-finals/article/kairi-sane-def-shayna-baszler"),
        dict(k="Wikipedia", v="Damage CTRL", href="https://en.wikipedia.org/wiki/Damage_CTRL"),
        dict(k="Wrestling Inc", v="Kabuki Warriors win the tag titles for Damage CTRL, January 2024",
             href="https://www.wrestlinginc.com/1503190/asuka-kairi-sane-claim-wwe-womens-tag-titles-damage-ctrl-smackdown"),
        dict(k="Fightful", v="Free agent after the non-compete, July 2026",
             href="https://www.fightful.com/?p=317791"),
        dict(k="Wrestling Inc", v="Visa status and AEW talks, October 2026",
             href="https://www.wrestlinginc.com/2291351/wwe-kairi-sane-visa-status-aew-expired-japan/"),
        dict(k="Sports Illustrated", v="Her comments before the Jericho cruise",
             href="https://www.si.com/fannation/wrestling/kairi-sane-teases-future-ahead-of-first-wrestling-appearance-since-wwe-release"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who did Kairi Sane beat to win the Mae Young Classic?",
            a="Shayna Baszler, in the final on September 12, 2017 at the Thomas &amp; Mack Center in Las "
              "Vegas. On the way she beat Tessa Blanchard, Bianca Belair, Dakota Kai and Toni Storm. Storm "
              "was the semifinal opponent, not the final one.",
            q_ld="Who did Kairi Sane beat to win the Mae Young Classic?",
            a_ld="Kairi Sane beat Shayna Baszler in the 2017 Mae Young Classic final on September 12, 2017 "
                 "in Las Vegas. Earlier rounds were wins over Tessa Blanchard, Bianca Belair, Dakota Kai "
                 "and, in the semifinal, Toni Storm. She was the tournament's first winner."),
        dict(
            q="Was Kairi Sane NXT Women's Champion?",
            a="Yes, once. She beat Shayna Baszler at TakeOver: Brooklyn 4 on August 18, 2018 and lost the "
              "title back to Baszler at WWE Evolution on October 28, 2018, after 71 days.",
            q_ld="Was Kairi Sane NXT Women's Champion?",
            a_ld="Yes. Kairi Sane held the NXT Women's Championship once, from August 18, 2018, when she "
                 "beat Shayna Baszler at TakeOver: Brooklyn 4, to October 28, 2018, when Baszler won it "
                 "back at WWE Evolution. The reign lasted 71 days."),
        dict(
            q="How many times did The Kabuki Warriors win the Women's Tag Team titles?",
            a="Three. Hell in a Cell on October 6, 2019 (181 days), SmackDown on January 26, 2024 (99 "
              "days), and Raw on November 10, 2025 (56 days). All three were Kairi Sane and Asuka.",
            q_ld="How many times did The Kabuki Warriors win the WWE Women's Tag Team Championship?",
            a_ld="Kairi Sane and Asuka won the WWE Women's Tag Team Championship three times as The "
                 "Kabuki Warriors: on October 6, 2019 at Hell in a Cell for 181 days, on January 26, 2024 "
                 "on SmackDown for 99 days, and on November 10, 2025 on Raw for 56 days."),
        dict(
            q="Did Kairi Sane hold the tag titles with Dakota Kai?",
            a="No. All three of her Women's Tag Team reigns were with Asuka. Kai was in Damage CTRL with "
              "her, but Kai's reigns came with Iyo Sky.",
            q_ld="Did Kairi Sane win the WWE Women's Tag Team Championship with Dakota Kai?",
            a_ld="No. Kairi Sane's three WWE Women's Tag Team Championship reigns were all with Asuka. "
                 "Dakota Kai was her Damage CTRL stablemate, but Kai won the tag titles with Iyo Sky."),
        dict(
            q="Why did Kairi Sane leave WWE in 2020?",
            a="She went home to Japan to be with her husband. She had married in February 2020. Her last "
              "Raw match of that run was July 20, 2020. She stayed under WWE contract as an ambassador and "
              "coach in Japan until it ended in December 2021.",
            q_ld="Why did Kairi Sane leave WWE in 2020?",
            a_ld="Kairi Sane left WWE television in July 2020 to return to Japan to be with her husband. "
                 "Her last Raw match of that run was July 20, 2020. She worked for WWE in Japan as an "
                 "ambassador and trainer until her contract ended in December 2021."),
        dict(
            q="What did Kairi Sane win in Japan?",
            a="As Kairi Hojo: the World of Stardom Championship, the Wonder of Stardom Championship, three "
              "Goddesses of Stardom tag reigns, Artist of Stardom trios titles, the 2015 5STAR Grand Prix "
              "and the 2015 Stardom MVP. As KAIRI: the first IWGP Women's Championship, in 2022.",
            q_ld="What did Kairi Sane win in Japan?",
            a_ld="As Kairi Hojo in Stardom she won the World of Stardom Championship, the Wonder of Stardom "
                 "Championship, three Goddesses of Stardom tag titles, Artist of Stardom trios titles, the "
                 "2015 5STAR Grand Prix and the 2015 Stardom MVP award. As KAIRI she became the first IWGP "
                 "Women's Champion on November 20, 2022."),
        dict(
            q="Who did Kairi Sane lose the IWGP Women's title to?",
            a="Mercedes Mon&eacute;, at Battle in the Valley on February 18, 2023. Mon&eacute; had attacked "
              "her after her Wrestle Kingdom 17 defense against Tam Nakano. The reign lasted 90 days.",
            q_ld="Who did Kairi Sane lose the IWGP Women's Championship to?",
            a_ld="Kairi Sane lost the IWGP Women's Championship to Mercedes Mone at Battle in the Valley "
                 "on February 18, 2023, ending a 90-day reign that began when she won the inaugural title "
                 "on November 20, 2022."),
        dict(
            q="Is Kairi Sane still in WWE?",
            a="No. WWE released her on April 24, 2026, four days after her last match, a tag loss with "
              "Asuka to Rhea Ripley and Iyo Sky on Raw. Her non-compete ended in July. As of October 20, "
              "2026 she had not signed anywhere or wrestled, though AEW talks were reported. She was booked "
              "for Chris Jericho's November 2026 cruise as a meet-and-greet guest.",
            q_ld="Is Kairi Sane still in WWE?",
            a_ld="No. WWE released Kairi Sane on April 24, 2026. Her last WWE match was on April 20, 2026 "
                 "on Raw, teaming with Asuka against Rhea Ripley and Iyo Sky. As of October 20, 2026 she "
                 "was a free agent who had not wrestled since, with reported talks with AEW."),
        dict(
            q="What is Kairi Sane's real name?",
            a="Kaori Housako. She was born September 23, 1988, in Hikari, Yamaguchi Prefecture, Japan. "
              "Kairi Hojo, Kairi Sane and KAIRI are all ring names.",
            q_ld="What is Kairi Sane's real name?",
            a_ld="Kairi Sane's real name is Kaori Housako. She was born on September 23, 1988 in Hikari, "
                 "Yamaguchi Prefecture, Japan. She has wrestled as Kairi Hojo, Kairi Sane and KAIRI."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Kaori Housako"),
        dict(label="Born", value="September 23, 1988", sub="Hikari, Yamaguchi, Japan &middot; age 38"),
        dict(label="Height", value="5&#8242;1&#8243;", sub="155 cm (billed)"),
        dict(label="Weight", value="115 lb", sub="52 kg (billed)"),
        dict(label="Debut", value="January 7, 2012", sub="Stardom, as Kairi Hojo"),
        dict(label="Trained by", value="Fuka Kakimoto", sub="Stardom third trainee class"),
        dict(label="WWE debut", value="July 13, 2017", sub="Mae Young Classic, first round"),
        dict(label="Finishers", value="InSane Elbow &middot; The Anchor",
             sub="diving elbow drop &middot; bridging Boston crab"),
        dict(label="Education", value="Hosei University", sub="Japanese literature"),
        dict(label="Status", value="Free agent", sub="released by WWE April 24, 2026"),
        dict(label="Also known as",
             value="Kairi Hojo &middot; KAIRI &middot; The Pirate Princess"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1988-09-23",
    bornplace="Hikari, Yamaguchi, Japan",
    nationality="Japan",
    alumni="Hosei University",
    height_cm=155,
    weight_kg=52,
    ld=dict(
        alternateName=["Kaori Housako", "Kairi Hojo", "KAIRI", "The Pirate Princess"],
        award=["Mae Young Classic winner (2017, inaugural)",
               "IWGP Women's Championship (1 reign, inaugural champion)",
               "NXT Women's Championship (1 reign, 71 days)",
               "WWE Women's Tag Team Championship (3 reigns, with Asuka)",
               "World of Stardom Championship (1 reign)",
               "Wonder of Stardom Championship (1 reign)",
               "Goddesses of Stardom Championship (3 reigns)",
               "Artist of Stardom Championship (4 reigns)",
               "5STAR Grand Prix winner (2015)",
               "Goddesses of Stardom Tag League winner (2016)",
               "Stardom MVP (2015)",
               "NXT Year-End Award Female Competitor of the Year (2018)",
               "WWE Year-End Award Women's Tag Team of the Year (2019)"],
        knowsAbout=["Professional wrestling", "Joshi puroresu", "Stardom", "WWE", "NJPW",
                    "The Kabuki Warriors", "Damage CTRL", "Sailing"],
        description="Kairi Sane, born Kaori Housako and known in Stardom as Kairi Hojo, is a Japanese "
                    "professional wrestler. She won the first Mae Young Classic in 2017, held the NXT "
                    "Women's Championship, won the WWE Women's Tag Team Championship three times with "
                    "Asuka as The Kabuki Warriors, and became the first IWGP Women's Champion in 2022. "
                    "WWE released her in April 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Kairi_Sane"],
    ),
)
