# -*- coding: utf-8 -*-
"""Dakota Kai - dossier data.

Compiled November 16, 2026, from data/dakota-kai.md (every fact there carries a
URL). New page, nothing harvested. WWE released her on May 2, 2025. She returned
to the ring on the independents as Charlie in March 2026 (Pro Wrestling EVE) and
wrestled again in April 2026 (House of Glory). Searches on November 16, 2026 found
no signing and no later match. The "now" fields say exactly that.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No star rating for any of her matches was verified.
  * No walk-out band. Her entrance theme was not verified in any opened source.
  * No social links. Handles were not verified in an opened source.
  * world_titles="0". All of her major gold is tag gold.
  * TakeOver: WarGames 2019 (the Tegan Nox turn) is in prose, not the record: the
    fetched text does not make clear which team she was credited to.
  * The March 2021 WWE Women's Tag challenge to Nia Jax and Shayna Baszler, her
    last WWE match (March 2025) and the 2020 Royal Rumble are left out of the
    record: dates or results were not cross-checked. Flagged in the .md.
  * Shimmer singles bouts other than the debut lack dates in the source, so they
    are prose only.
  * Weight conflicts between sources (121 lb vs 132 lb). Wikipedia's 121 is
    printed and noted as billed.
"""

ROWS = [
    # ---- New Zealand, Australia, US and Japan (as Evie)
    dict(result="W", date="2012-08-25", promo="PWA", landmark=True,
         event="PWWA tournament", opponent="Jessie McKay",
         stip="Tournament final, as Evie", title="PWWA Women's Championship"),
    dict(result="L", date="2013-04-19", promo="SHINE",
         event="Shine 9", opponent="Mercedes Martinez",
         stip="Shine debut, as Evie", title=""),
    dict(result="L", date="2014-04-20", promo="SHINE", type="tag",
         event="Shine 18", opponent="The Lucha Sisters",
         stip="With Kellie Skater, title match", title="Shine Tag Team Championship"),
    dict(result="L", date="2015-10-14", promo="WWE",
         event="NXT", opponent="Nia Jax",
         stip="First NXT appearance, as Evie", title=""),
    dict(result="L", date="2016-02-28", promo="STARDOM", type="tag",
         event="Stardom", opponent="Io Shirai, Kairi Hojo & Mayu Iwatani",
         stip="With Hiroyo Matsumoto and Kellie Skater, third defense, title lost",
         title="Artist of Stardom Championship"),
    dict(result="W", date="2016-06-26", promo="SHIMMER", landmark=True, type="tag",
         event="Shimmer", opponent="Four-way elimination field",
         stip="With Heidi Lovelace as Team Slap Happy", title="Shimmer Tag Team Championship"),
    # ---- WWE and NXT, first run
    dict(result="W", date="2017-07-13", promo="WWE",
         event="Mae Young Classic, first round", opponent="Kavita Devi",
         stip="Taped at Full Sail, first match as Dakota Kai", title=""),
    dict(result="W", date="2017-07-14", promo="WWE",
         event="Mae Young Classic, second round", opponent="Rhea Ripley",
         stip="Taped at Full Sail", title=""),
    dict(result="L", date="2017-07-14", promo="WWE",
         event="Mae Young Classic, quarterfinal", opponent="Kairi Sane",
         stip="Taped at Full Sail; Sane went on to win the tournament", title=""),
    dict(result="L", date="2018-01-10", promo="WWE",
         event="NXT", opponent="Shayna Baszler",
         stip="Referee stoppage", title=""),
    dict(result="W", date="2018-03-14", promo="WWE",
         event="NXT", opponent="Lacey Evans",
         stip="First televised win", title=""),
    dict(result="L", date="2018-04-08", promo="WWE", landmark=True, type="tag",
         event="WrestleMania 34", opponent="Women's battle royal field",
         stip="First New Zealand woman to wrestle at WrestleMania", title=""),
    dict(result="W", date="2019-09-25", promo="WWE",
         event="NXT", opponent="Taynara Conti",
         stip="Return from the December 2018 ACL tear", title=""),
    dict(result="L", date="2019-10-30", promo="WWE", landmark=True, type="tag",
         event="NXT", opponent="Asuka & Kairi Sane",
         stip="With Tegan Nox as Team Kick, title match", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2020-01-29", promo="WWE",
         event="NXT", opponent="Tegan Nox",
         stip="Singles, after the WarGames turn", title=""),
    dict(result="W", date="2020-02-16", promo="WWE", landmark=True,
         event="NXT TakeOver: Portland", opponent="Tegan Nox",
         stip="Street fight; Raquel Gonz&aacute;lez debuts to help her", title=""),
    dict(result="W", date="2021-02-14", promo="WWE", landmark=True, type="tag",
         event="NXT TakeOver: Vengeance Day", opponent="Ember Moon & Shotzi Blackheart",
         stip="With Raquel Gonz&aacute;lez, first Women's Dusty Rhodes Tag Team Classic final",
         title=""),
    dict(result="L", date="2021-03-10", promo="WWE", landmark=True, type="tag",
         event="NXT", opponent="Ember Moon & Shotzi Blackheart",
         stip="With Raquel Gonz&aacute;lez; crowned the first champions that night, lost the titles the same night",
         title="NXT Women's Tag Team Championship"),
    dict(result="W", date="2022-04-02", promo="WWE", landmark=True, type="tag",
         event="NXT Stand &amp; Deliver Kickoff", opponent="Gigi Dolin & Jacy Jayne",
         stip="With Raquel Gonz&aacute;lez, second reign", title="NXT Women's Tag Team Championship"),
    dict(result="L", date="2022-04-05", promo="WWE", type="tag",
         event="NXT", opponent="Gigi Dolin & Jacy Jayne",
         stip="With Raquel Gonz&aacute;lez, the 3-day reign ends after Mandy Rose interferes",
         title="NXT Women's Tag Team Championship"),
    # ---- WWE, second run (Damage CTRL)
    dict(result="W", date="2022-09-12", promo="WWE", landmark=True, type="tag",
         event="Raw", opponent="Aliyah & Raquel Rodriguez",
         stip="With Iyo Sky, Damage CTRL's first gold", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2022-10-31", promo="WWE", type="tag",
         event="Raw", opponent="Alexa Bliss & Asuka",
         stip="With Iyo Sky, first reign ends", title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2022-11-05", promo="WWE", landmark=True, type="tag",
         event="Crown Jewel 2022", opponent="Alexa Bliss & Asuka",
         stip="With Iyo Sky, rematch, second reign", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2022-11-26", promo="WWE", type="tag",
         event="Survivor Series WarGames", opponent="Bianca Belair, Alexa Bliss, Asuka, Mia Yim & Becky Lynch",
         stip="WarGames, with Bayley, Iyo Sky, Nikki Cross and Rhea Ripley", title=""),
    dict(result="L", date="2023-01-28", promo="WWE", type="tag",
         event="Royal Rumble 2023", opponent="Women's Royal Rumble field",
         stip="Eliminated by Becky Lynch", title=""),
    dict(result="L", date="2023-02-27", promo="WWE", landmark=True, type="tag",
         event="Raw", opponent="Becky Lynch & Lita",
         stip="With Iyo Sky, the 114-day reign ends after Trish Stratus returns",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2023-04-01", promo="WWE", landmark=True, type="tag",
         event="WrestleMania 39 Night 1", opponent="Becky Lynch, Lita & Trish Stratus",
         stip="Six-woman, with Bayley and Iyo Sky", title=""),
    dict(result="L", date="2024-04-06", promo="WWE", type="tag",
         event="WrestleMania XL Night 1", opponent="Bianca Belair, Jade Cargill & Naomi",
         stip="Six-woman, with Asuka and Kairi Sane", title=""),
    dict(result="L", date="2024-05-06", promo="WWE",
         event="Raw", opponent="Lyra Valkyria",
         stip="Queen of the Ring first round, replacing Asuka", title=""),
    dict(result="W", date="2024-11-11", promo="WWE", type="tag",
         event="Raw", opponent="Pure Fusion Collective",
         stip="Six-woman with Damage CTRL, return from meniscus surgery", title=""),
    dict(result="L", date="2025-01-13", promo="WWE", landmark=True,
         event="Raw", opponent="Lyra Valkyria",
         stip="Tournament final for the inaugural title", title="WWE Women's Intercontinental Championship"),
    # ---- Independents (as Charlie)
    dict(result="L", date="2026-03-08", promo="EVE", landmark=True,
         event="Pro Wrestling EVE Wrestle Queendom 8", opponent="Kris Statlander",
         stip="First match as Charlie, first since March 2025", title="EVE International Championship"),
    dict(result="L", date="2026-04-16", promo="HOG", landmark=True,
         event="House of Glory Culture Clash, Las Vegas", opponent="Shotzi Blackheart",
         stip="As Charlie, WrestleMania 42 week", title="HOG Women's Championship"),
]

DATA = dict(
    slug="dakota-kai",
    name="Dakota Kai",
    realname="Cheree Crowley",
    epithet="The First NXT Women's Tag Champion",
    hook="Record & Titles",
    art="dakota-kai",

    meta_desc=("Dakota Kai, from Evie on the New Zealand indies to Damage CTRL: first NXT Women's Tag "
               "Team Champion and Dusty Classic winner with Raquel Gonz&aacute;lez, two-time WWE Women's "
               "Tag Team Champion with Iyo Sky, now Charlie on the indies. Sourced record and career."),
    og_desc=("Evie, Team Kick, Damage CTRL, Charlie. Four tag title reigns in WWE and NXT, three knee "
             "surgeries, two releases. Sourced record, titles and career."),
    tw_desc="Dakota Kai: first NXT Women's Tag champ, 2x WWE Women's Tag champ with Iyo Sky, now Charlie.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2007",
    height_imp="5&#8242;6&#8243;",
    weight_lb="121",
    world_titles="0",
    vitals_tagline="Auckland, New Zealand",
    support_note="Games &middot; Watch &middot; Read",
    sp_items=[
        dict(ic="2K", title="WWE 2K", sub="Playable from WWE 2K19 to WWE 2K25",
             tag="Play", href="https://wwe.2k.com/"),
        dict(ic="TK", title="Team Kick vs. The Kabuki Warriors", sub="The October 30, 2019 title match",
             tag="Read", href="https://www.wwe.com/shows/wwenxt/2019-10-30/article/wwe-womens-tag-team-champions-the-kabuki-warriors-def-team-kick"),
        dict(ic="NX", title="NXT Women's Tag title history", sub="The first champions, March 10, 2021",
             tag="Read", href="https://www.wwe.com/titlehistory/nxt-womens-tag-team-championship"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Dakota_Kai"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Evie &middot; Team Kick &middot; Damage CTRL &middot; Charlie",
    hero_tag="Auckland, New Zealand &middot; <em>IPW NZ &middot; Shimmer &middot; Stardom &middot; NXT &middot; WWE &middot; 2007&ndash;present</em>",
    now_label="NOW",
    now_bold="Independent, as Charlie",
    now_tail=(" &middot; released by WWE on May 2, 2025; two indie title matches in 2026, the last on "
              "April 16; no signing found as of November 16, 2026"),
    hstats=[
        dict(value="1st", x=False, label="NXT Women's Tag champions"),
        dict(value="2",   x=True,  label="NXT Women's Tag reigns"),
        dict(value="2",   x=True,  label="WWE Women's Tag reigns"),
        dict(value="114", x=False, label="Day reign with Iyo Sky"),
    ],
    ghost_link="From Evie in Auckland to Damage CTRL gold, and back to the indies",
    vlabel="Est. 2007 &middot; Auckland, NZ",
    mono="DK",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Dakota Kai</b> is a tag team wrestler first. With Raquel Gonz&aacute;lez she won the first "
        "Women's Dusty Rhodes Tag Team Classic in February 2021 and was crowned the first NXT Women's "
        "Tag Team Champion on March 10, 2021. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">NXT Women&rsquo;s Tag Team Champions, March 10, 2021, with Raquel Gonz&aacute;lez</span></span>'
        "With Iyo Sky she won the WWE Women's Tag Team Championship twice in 2022 as part of Damage "
        "CTRL. Before WWE she was Evie, the first IPW NZ Women's Champion and a Shimmer tag champion.",

        "Two corrections to the common retelling. First, Kai never held a tag title with "
        "<b>Kairi Sane</b>. Both of her WWE Women's Tag reigns were with Iyo Sky. Sane beat her in the "
        "2017 Mae Young Classic quarterfinal and later joined Damage CTRL. Second, her last WWE release "
        "was <b>May 2, 2025</b>, not March. Her last WWE match came in March 2025.",

        "She was born Cheree Crowley on May 6, 1988, in Auckland, of Irish and Samoan heritage. Her "
        "grandfather Pat Crowley played for the All Blacks. She debuted as Evie for Impact Pro "
        "Wrestling on December 15, 2007, then worked Australia, Shimmer, Shine and Stardom. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">knee surgeries in WWE: ACL tears in 2018 and 2023, a torn meniscus in 2024</span></span>'
        "WWE signed her in December 2016. She reached the Mae Young Classic quarterfinal, became the "
        "first New Zealand woman to wrestle at WrestleMania, and formed Team Kick with Tegan Nox. At "
        "TakeOver: WarGames in November 2019 she turned on Nox.",

        "WWE released her on April 29, 2022. She returned three months later at SummerSlam with Bayley "
        "and Iyo Sky, and the group became Damage CTRL. A torn ACL in May 2023 and a torn meniscus in "
        "August 2024 cost her most of two years. She lost the inaugural Women's Intercontinental "
        "Championship final to Lyra Valkyria in January 2025 and was released again that May. As "
        "Charlie, she returned on the independents in March 2026 against Kris Statlander. As of "
        "November 16, 2026 no signing has been reported.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["PWA", "SHINE", "STARDOM", "SHIMMER", "WWE", "EVE", "HOG"],
        promo_labels={"PWA": "PWA Australia", "SHINE": "Shine", "STARDOM": "Stardom",
                      "SHIMMER": "Shimmer", "WWE": "WWE", "EVE": "Pro Wrestling EVE",
                      "HOG": "House of Glory"},
        stats=[
            ("2&times;", "NXT Women's Tag"),
            ("2&times;", "WWE Women's Tag"),
            ("2021",     "Dusty Classic"),
            ("1&times;", "Shimmer Tag"),
            ("1&times;", "Artist of Stardom"),
            ("2&times;", "IPW NZ Women's"),
        ],
        lead=("Thirty-three documented bouts. This is a highlight set, not a career count: title changes, "
              "tournament runs, WrestleMania and TakeOver matches, and her return as Charlie. Only bouts "
              "with a sourced date and opponent are listed. No career win-loss total is published because "
              "none was verified. Filter by promotion or match type, tap a column header to sort, and "
              "turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1st", "NXT Women's Tag champions"),
            ("1st", "Women's Dusty Classic"),
            ("4&times;", "WWE and NXT tag reigns"),
            ("163", "Days with Iyo Sky"),
        ],
        lead=("All of her major gold is tag gold. Reign lengths are computed from the dates in the "
              "sources."),
        rows=[
            dict(ic="T", name="WWE Women's Tag Team Championship", count="2",
                 sub="Both with Iyo Sky &middot; September 12 &ndash; October 31, 2022 (49 days by date "
                     "math; Wikipedia lists 48) &middot; November 5, 2022 &ndash; February 27, 2023 "
                     "(<b>114 days</b>)"),
            dict(ic="N", name="NXT Women's Tag Team Championship", count="2",
                 sub="Both with Raquel Gonz&aacute;lez &middot; March 10, 2021, the first champions, lost "
                     "the same night &middot; April 2 &ndash; 5, 2022, from and to Toxic Attraction"),
            dict(ic="D", name="Women's Dusty Rhodes Tag Team Classic", count="2021",
                 sub="Inaugural winners with Raquel Gonz&aacute;lez &middot; final over Ember Moon and "
                     "Shotzi Blackheart at TakeOver: Vengeance Day, February 14, 2021"),
            dict(ic="S", name="Shimmer Tag Team Championship", count="1",
                 sub="With Heidi Lovelace as Team Slap Happy &middot; June 26 &ndash; November 13, 2016"),
            dict(ic="A", name="Artist of Stardom Championship", count="1",
                 sub="With Hiroyo Matsumoto and Kellie Skater &middot; December 6, 2015 &ndash; February "
                     "28, 2016 &middot; lost to Io Shirai, Kairi Hojo and Mayu Iwatani"),
            dict(ic="I", name="IPW NZ Women's Championship", count="2",
                 sub="First champion in August 2012 &middot; won it again in December 2013 after the "
                     "promotion's titles were vacated"),
            dict(ic="P", name="PWWA Women's Championship", count="1",
                 sub="Tournament final over Jessie McKay, August 25, 2012"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="A tag team, a partnership that won the first titles, and the stable that brought her back.",
        cards=[
            dict(era="NXT &middot; 2019",
                 name="Team Kick",
                 members="Dakota Kai, Tegan Nox",
                 desc="Challenged The Kabuki Warriors for the WWE Women's Tag Team Championship on NXT on "
                      "October 30, 2019 and lost. Kai ended the team by attacking Nox at TakeOver: "
                      "WarGames on November 23, 2019."),
            dict(era="NXT &middot; 2020&ndash;2022",
                 name="Kai and Gonz&aacute;lez",
                 members="Dakota Kai, Raquel Gonz&aacute;lez",
                 desc="Gonz&aacute;lez debuted helping Kai at TakeOver: Portland. Together they won the "
                      "first Women's Dusty Classic and held the NXT Women's Tag Team Championship twice, "
                      "including the first reign."),
            dict(era="WWE &middot; 2022&ndash;2025",
                 name="Damage CTRL",
                 members="Bayley, Iyo Sky, Dakota Kai; later Asuka, Kairi Sane",
                 desc="Formed at SummerSlam on July 30, 2022 and named at Clash at the Castle. Kai and Sky "
                      "won the Women's Tag titles twice. Kai was briefly thrown out in February 2024 for "
                      "helping Bayley. The group ended after her May 2025 release."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names, one wrestler: <b>Evie</b> on the independents, <b>Dakota Kai</b> in WWE, "
             "<b>Charlie</b> after it.",
        cards=[
            dict(mono="EV", era="Independents &middot; 2007&ndash;2016", name="Evie",
                 desc="The first IPW NZ Women's Champion, a PWWA champion in Australia, a Shimmer tag "
                      "champion with Heidi Lovelace and an Artist of Stardom champion in Japan. She also "
                      "used the name on an October 2015 NXT taping against Nia Jax."),
            dict(mono="DK", era="WWE &middot; 2017&ndash;2022, 2022&ndash;2025", name="Dakota Kai",
                 desc="Introduced for the 2017 Mae Young Classic. A babyface kicker in Team Kick, a heel "
                      "from November 2019, and a Damage CTRL member from 2022. The group turned face in "
                      "July 2024."),
            dict(mono="C", era="Independents &middot; 2026&ndash;present", name="Charlie",
                 desc="Her real-life nickname. First used at Pro Wrestling EVE in March 2026. In May 2026 "
                      "she said a fuller ring name was still in the works."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Auckland to Florida, two WWE releases, and a return under her own nickname.",
        rows=[
            dict(year="2007", title="Debut as Evie",
                 desc="Debuts for Impact Pro Wrestling in New Zealand on December 15."),
            dict(year="2012", title="First titles",
                 desc="Becomes the first IPW NZ Women's Champion in August and wins the PWWA Women's "
                      "Championship tournament in Australia on August 25."),
            dict(year="2013", title="Shimmer and Shine",
                 desc="Debuts for Shimmer on April 6 and for Shine on April 19. Wins the IPW title again "
                      "in December after the promotion restarts."),
            dict(year="2014", title="Zero1 contract",
                 desc="Takes a three-month contract with Pro Wrestling Zero1 in Japan."),
            dict(year="2015", title="NXT tryout and Stardom",
                 desc="Loses to Nia Jax on NXT as Evie on October 14. Debuts for Stardom on December 6 and "
                      "wins the Artist of Stardom Championship."),
            dict(year="2016", title="Shimmer gold, WWE contract",
                 desc="Wins the Shimmer Tag Team Championship with Heidi Lovelace on June 26. Signs with "
                      "WWE on December 15."),
            dict(year="2017", title="Mae Young Classic",
                 desc="Beats Kavita Devi and Rhea Ripley, then loses to Kairi Sane in the quarterfinal."),
            dict(year="2018", title="WrestleMania, then the first ACL tear",
                 desc="Scores her first televised win on March 14 and wrestles the WrestleMania 34 battle "
                      "royal on April 8. Tears her ACL at a live event in December."),
            dict(year="2019", title="Team Kick and the turn",
                 desc="Returns September 25, challenges for the WWE Women's Tag titles with Tegan Nox on "
                      "October 30, and turns on Nox at TakeOver: WarGames on November 23."),
            dict(year="2020", title="Portland",
                 desc="Beats Nox in a street fight at TakeOver: Portland on February 16. Raquel "
                      "Gonz&aacute;lez debuts to help her."),
            dict(year="2021", title="The first women's tag champions",
                 desc="Wins the first Women's Dusty Classic on February 14. Crowned the first NXT Women's "
                      "Tag Team Champions on March 10 and loses the titles that night."),
            dict(year="2022", title="Release and return",
                 desc="Wins the NXT tag titles again on April 2 and loses them April 5. Released April 29. "
                      "Returns at SummerSlam on July 30 and wins the WWE Women's Tag titles with Iyo Sky "
                      "on September 12 and again at Crown Jewel on November 5."),
            dict(year="2023", title="Second ACL tear",
                 desc="Loses the tag titles to Becky Lynch and Lita on February 27 and loses at "
                      "WrestleMania 39. Tears her ACL on SmackDown on May 12."),
            dict(year="2024", title="Meniscus",
                 desc="Rejoins Damage CTRL in March after a brief exile. Drafted to Raw. Tears her meniscus "
                      "in August and returns November 11."),
            dict(year="2025", title="Second release",
                 desc="Loses the Women's Intercontinental final to Lyra Valkyria on January 13. Enters "
                      "concussion protocol later that month. Released May 2."),
            dict(year="2026", title="Charlie",
                 desc="Returns as Charlie against Kris Statlander at Wrestle Queendom 8 on March 8 and "
                      "challenges Shotzi Blackheart at House of Glory on April 16. Announces her engagement "
                      "in July."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Partners and opponents who shaped her record.",
        cards=[
            dict(name="Tegan Nox",
                 desc="Her Team Kick partner. Kai turned on her at TakeOver: WarGames 2019, lost to her on "
                      "NXT in January 2020, and beat her in the TakeOver: Portland street fight."),
            dict(name="Iyo Sky",
                 desc="Her partner for both WWE Women's Tag Team reigns, 163 days in all, and a fellow "
                      "Damage CTRL founder at SummerSlam 2022."),
            dict(name="Bayley",
                 desc="Damage CTRL's founder. Kai saved her from the group in February 2024 and was briefly "
                      "thrown out for it. Bayley posted a farewell to her after the 2025 release."),
            dict(name="Kairi Sane",
                 desc="Beat Kai in the 2017 Mae Young Classic quarterfinal and with Asuka beat Team Kick in "
                      "2019. Later a Damage CTRL stablemate. They never held a title together."),
            dict(name="Lyra Valkyria",
                 desc="Beat Kai in Valkyria's main-roster debut in May 2024 and again in the January 2025 "
                      "final for the first Women's Intercontinental Championship."),
            dict(name="Becky Lynch",
                 desc="With Lita took the tag titles from Kai and Sky in February 2023, eliminated Kai from "
                      "that year's Royal Rumble, and beat Damage CTRL at WrestleMania 39."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="A short list. Only what was verified is here.",
        rows=[
            dict(when="2018&ndash;2025", title="WWE 2K series", kind="Game",
                 desc="WWE 2K19 (Rising Stars DLC), WWE 2K20, WWE 2K22, WWE 2K23, WWE 2K24 and WWE 2K25."),
            dict(when="2023&ndash;present", title="ZELVXandCharlieGirl", kind="Podcast",
                 desc="Co-hosted with Zelina Vega from August 2023. Still running in October 2026."),
            dict(when="2017", title="Mae Young Classic", kind="TV",
                 desc="The WWE Network tournament where she first wrestled as Dakota Kai."),
            dict(when="2013", title="Code, M&#257;ori Television", kind="TV",
                 desc="Profiled as Evie."),
            dict(when="Ongoing", title="Twitch", kind="Stream",
                 desc="Streams as Charliegirl."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Firsts, stated the way the sources state them.",
        stats=[
            ("1st", "NXT Women's Tag champions"),
            ("1st", "NZ woman at WrestleMania"),
            ("4", "WWE and NXT tag reigns"),
        ],
        rows=[
            dict(name="First NXT Women's Tag Team Champions",
                 sub="With Raquel Gonz&aacute;lez, March 10, 2021, the night the titles debuted."),
            dict(name="First Women's Dusty Rhodes Tag Team Classic winners",
                 sub="With Gonz&aacute;lez, February 14, 2021, over Ember Moon and Shotzi Blackheart."),
            dict(name="First New Zealand woman to wrestle at WrestleMania",
                 sub="The women's battle royal at WrestleMania 34, April 8, 2018."),
            dict(name="Two WWE Women's Tag Team reigns with Iyo Sky",
                 sub="49 and 114 days by date math, 163 in all. Damage CTRL's first championship."),
            dict(name="First IPW NZ Women's Champion",
                 sub="August 2012, in a triple threat over Britenay and Megan Fox."),
            dict(name="Women's Intercontinental finalist",
                 sub="Lost the inaugural final to Lyra Valkyria on January 13, 2025."),
        ],
        footnote=("No career win-loss total is published. None was verified. Height and weight are "
                  "billed figures; sources disagree on weight (121 or 132 lb). Reign lengths are computed "
                  "from sourced start and end dates."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Dakota_Kai"),
        dict(k="WWE.com", v="NXT Women's Tag Team Championship history",
             href="https://www.wwe.com/titlehistory/nxt-womens-tag-team-championship"),
        dict(k="WWE.com", v="The Kabuki Warriors def. Team Kick, October 30, 2019",
             href="https://www.wwe.com/shows/wwenxt/2019-10-30/article/wwe-womens-tag-team-champions-the-kabuki-warriors-def-team-kick"),
        dict(k="Fightful", v="Damage CTRL win the Women's Tag titles, September 2022",
             href="https://www.fightful.com/?p=109737"),
        dict(k="F4W", v="Torn ACL and surgery, May 2023",
             href="https://www.f4wonline.com/news/wwe/wwes-dakota-kai-to-undergo-surgery-for-torn-acl"),
        dict(k="CBS Sports", v="The May 2025 release",
             href="https://www.cbssports.com/wwe/news/wwe-roster-cuts-braun-strowman-shayna-baszler-dakota-kai-and-more-among-latest-releases"),
        dict(k="Fightful", v="Return as Charlie at Wrestle Queendom 8, March 2026",
             href="https://www.fightful.com/?p=292514"),
        dict(k="Wrestling Inc", v="Her answer to the injury-prone label, July 2026",
             href="https://www.wrestlinginc.com/2214437/wwe-dakota-kai-charlie-pushes-back-injury-prone-labeled/"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times was Dakota Kai NXT Women's Tag Team Champion?",
            a="Twice, both with Raquel Gonz&aacute;lez. They were crowned the first champions on March 10, "
              "2021 and lost the titles that night to Ember Moon and Shotzi Blackheart. They won them again "
              "from Toxic Attraction at Stand &amp; Deliver on April 2, 2022 and lost them back three days later.",
            q_ld="How many times was Dakota Kai NXT Women's Tag Team Champion?",
            a_ld="Dakota Kai was NXT Women's Tag Team Champion twice, both times with Raquel Gonzalez. They "
                 "were the first champions on March 10, 2021, losing the titles the same night, and won them "
                 "again on April 2, 2022 at Stand & Deliver before losing them on April 5, 2022."),
        dict(
            q="Did Dakota Kai win the WWE Women's Tag Team titles?",
            a="Yes, twice, both with Iyo Sky as Damage CTRL. They beat Aliyah and Raquel Rodriguez on Raw on "
              "September 12, 2022, lost to Alexa Bliss and Asuka on October 31, won the titles back at Crown "
              "Jewel on November 5, and lost them to Becky Lynch and Lita on February 27, 2023.",
            q_ld="Did Dakota Kai win the WWE Women's Tag Team Championship?",
            a_ld="Yes. Dakota Kai won the WWE Women's Tag Team Championship twice with Iyo Sky: on September "
                 "12, 2022 on Raw, and on November 5, 2022 at Crown Jewel. The second reign ended on February "
                 "27, 2023 against Becky Lynch and Lita after 114 days."),
        dict(
            q="Did Dakota Kai hold the tag titles with Kairi Sane?",
            a="No. Her WWE Women's Tag reigns were with Iyo Sky. Kairi Sane beat her in the 2017 Mae Young "
              "Classic and later joined Damage CTRL, but Sane's tag reigns were with Asuka.",
            q_ld="Did Dakota Kai win a tag team title with Kairi Sane?",
            a_ld="No. Dakota Kai's WWE Women's Tag Team Championship reigns were with Iyo Sky. Kairi Sane was "
                 "a Damage CTRL stablemate, and her own tag title reigns were with Asuka."),
        dict(
            q="What was Team Kick?",
            a="Dakota Kai and Tegan Nox in NXT. They challenged The Kabuki Warriors for the WWE Women's Tag "
              "Team Championship on October 30, 2019 and lost. Kai ended the team by turning on Nox at "
              "TakeOver: WarGames on November 23, 2019.",
            q_ld="What was Team Kick in WWE NXT?",
            a_ld="Team Kick was the NXT tag team of Dakota Kai and Tegan Nox. They lost a WWE Women's Tag Team "
                 "Championship match to The Kabuki Warriors on October 30, 2019, and the team ended when Kai "
                 "attacked Nox at NXT TakeOver: WarGames on November 23, 2019."),
        dict(
            q="How did Dakota Kai do in the Mae Young Classic?",
            a="She reached the quarterfinal in 2017. She beat Kavita Devi and Rhea Ripley, then lost to Kairi "
              "Sane, who won the tournament.",
            q_ld="How far did Dakota Kai go in the 2017 Mae Young Classic?",
            a_ld="Dakota Kai reached the quarterfinal of the 2017 Mae Young Classic, beating Kavita Devi and "
                 "Rhea Ripley before losing to the eventual winner, Kairi Sane."),
        dict(
            q="What injuries has Dakota Kai had?",
            a="An ACL tear at an NXT live event in December 2018, a second ACL tear on SmackDown on May 12, "
              "2023, a torn meniscus announced in August 2024, and a concussion in January 2025. In July 2026 "
              "she pushed back on being called injury-prone.",
            q_ld="What injuries has Dakota Kai suffered?",
            a_ld="Dakota Kai tore her ACL in December 2018 and again on May 12, 2023, tore her meniscus in "
                 "August 2024, and was placed in concussion protocol in January 2025. Each knee injury "
                 "required surgery."),
        dict(
            q="Why did Dakota Kai leave WWE twice?",
            a="WWE released her on April 29, 2022, and she was back at SummerSlam on July 30 of that year. "
              "WWE released her again on May 2, 2025, in the cuts that followed WrestleMania 41.",
            q_ld="When was Dakota Kai released by WWE?",
            a_ld="WWE released Dakota Kai on April 29, 2022. She returned at SummerSlam on July 30, 2022 with "
                 "Bayley and Iyo Sky. WWE released her a second time on May 2, 2025."),
        dict(
            q="What is Dakota Kai doing now?",
            a="She wrestles on the independents as Charlie. She lost to Kris Statlander for the EVE "
              "International Championship on March 8, 2026 and to Shotzi Blackheart for the House of Glory "
              "Women's Championship on April 16, 2026. As of November 16, 2026 no signing has been reported. "
              "She co-hosts a podcast with Zelina Vega.",
            q_ld="What is Dakota Kai doing now?",
            a_ld="As of November 2026, Dakota Kai wrestles on the independent circuit as Charlie. Her matches "
                 "in 2026 were against Kris Statlander at Pro Wrestling EVE on March 8 and Shotzi Blackheart "
                 "at House of Glory on April 16. No contract signing had been reported."),
        dict(
            q="What is Dakota Kai's real name?",
            a="Cheree Crowley. She was born May 6, 1988, in Auckland, New Zealand. Charlie is her real-life "
              "nickname. Evie and Dakota Kai are ring names.",
            q_ld="What is Dakota Kai's real name?",
            a_ld="Dakota Kai's real name is Cheree Georgina Crowley. She was born on May 6, 1988 in Auckland, "
                 "New Zealand, and has wrestled as Evie, Dakota Kai and Charlie."),
        dict(
            q="Was Dakota Kai the first New Zealand woman at WrestleMania?",
            a="Yes. She wrestled in the women's battle royal at WrestleMania 34 on April 8, 2018.",
            q_ld="Was Dakota Kai the first New Zealand woman to wrestle at WrestleMania?",
            a_ld="Yes. Dakota Kai became the first female New Zealander to compete at WrestleMania when she "
                 "wrestled in the women's battle royal at WrestleMania 34 on April 8, 2018."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Cheree Crowley"),
        dict(label="Born", value="May 6, 1988", sub="Auckland, New Zealand &middot; age 38"),
        dict(label="Height", value="5&#8242;6&#8243;", sub="168 cm (billed)"),
        dict(label="Weight", value="121 lb", sub="55 kg (billed; one source says 132 lb)"),
        dict(label="Debut", value="December 15, 2007", sub="Impact Pro Wrestling, as Evie"),
        dict(label="WWE signing", value="December 15, 2016"),
        dict(label="Finisher", value="Kiwi Destroyer"),
        dict(label="Heritage", value="Irish and Samoan"),
        dict(label="Status", value="Independent", sub="as Charlie; released by WWE May 2, 2025"),
        dict(label="Also known as", value="Evie &middot; Charlie"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1988-05-06",
    bornplace="Auckland, New Zealand",
    nationality="New Zealand",
    height_cm=168,
    weight_kg=55,
    ld=dict(
        alternateName=["Cheree Crowley", "Evie", "Charlie"],
        award=["NXT Women's Tag Team Championship (2 reigns, inaugural champions, with Raquel Gonzalez)",
               "WWE Women's Tag Team Championship (2 reigns, with Iyo Sky)",
               "Women's Dusty Rhodes Tag Team Classic winner (2021, inaugural)",
               "Shimmer Tag Team Championship (1 reign, with Heidi Lovelace)",
               "Artist of Stardom Championship (1 reign)",
               "IPW NZ Women's Championship (2 reigns, inaugural champion)",
               "PWWA Women's Championship (1 reign)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT", "Damage CTRL", "Team Kick",
                    "Women's tag team wrestling"],
        description="Dakota Kai, born Cheree Crowley and known as Evie and Charlie, is a New Zealand "
                    "professional wrestler. With Raquel Gonzalez she was the first NXT Women's Tag Team "
                    "Champion, and with Iyo Sky she won the WWE Women's Tag Team Championship twice as "
                    "part of Damage CTRL. WWE released her in May 2025.",
        sameAs=["https://en.wikipedia.org/wiki/Dakota_Kai"],
    ),
)
