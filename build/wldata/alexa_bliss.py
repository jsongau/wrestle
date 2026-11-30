# -*- coding: utf-8 -*-
"""Alexa Bliss - dossier data.

Compiled November 9, 2026, from data/alexa-bliss.md (every fact there carries a
URL). She is active: the "now" fields describe her standing on the November 6,
2026 SmackDown and her November 9 post about two months of illness, with no time
off announced.

Deliberate omissions:
  * No career win-loss total. None was verified.
  * No Signature section. No star rating for any Bliss match was verified in an
    opened source, and the site does not invent ratings.
  * No walk-out band. Wikipedia names her themes ("The Fury" since October
    2020) but no opened source credits the artist, and the band needs one.
  * No social links. No official X or Instagram handle was verified.
  * NXT Women's Championship is NOT listed as a title. She challenged for it
    twice in 2015 and lost both times; she never held it.
  * Not linked to the Wyatt Sicks as a member. Wikipedia's Wyatt Sicks article
    does not list her.
  * Undated or result-less appearances (her last NXT match, the May 10, 2025
    SmackDown return, the July 18, 2022 24/7 win, WrestleMania 37 where she did
    not wrestle) are in the prose, not the record table.
"""

ROWS = [
    # ---- NXT
    dict(result="L", date="2014-05-08", promo="WWE", landmark=True,
         event="NXT", opponent="Charlotte Flair",
         stip="Tournament semifinal for the vacant title; her first match on NXT TV",
         title="NXT Women's Championship"),
    dict(result="L", date="2015-03-25", promo="WWE",
         event="NXT", opponent="Sasha Banks",
         stip="Title challenge", title="NXT Women's Championship"),
    dict(result="L", date="2015-11-18", promo="WWE",
         event="NXT", opponent="Bayley",
         stip="Title challenge", title="NXT Women's Championship"),
    # ---- SmackDown
    dict(result="W", date="2016-12-04", promo="WWE", landmark=True,
         event="TLC", opponent="Becky Lynch",
         stip="First main-roster title, four months after her SmackDown debut",
         title="SmackDown Women's Championship"),
    dict(result="L", date="2017-02-12", promo="WWE",
         event="Elimination Chamber", opponent="Naomi",
         stip="First reign ends", title="SmackDown Women's Championship"),
    dict(result="W", date="2017-02-21", promo="WWE",
         event="SmackDown", opponent="Becky Lynch",
         stip="For the title Naomi vacated; second reign",
         title="SmackDown Women's Championship"),
    dict(result="L", date="2017-04-02", promo="WWE", type="tag",
         event="WrestleMania 33", opponent="Naomi and four others",
         stip="Six-pack challenge; Naomi wins the title",
         title="SmackDown Women's Championship"),
    # ---- Raw
    dict(result="W", date="2017-04-30", promo="WWE", landmark=True,
         event="Payback", opponent="Bayley",
         stip="The first woman to hold both the Raw and SmackDown women's titles",
         title="Raw Women's Championship"),
    dict(result="L", date="2017-08-20", promo="WWE",
         event="SummerSlam", opponent="Sasha Banks",
         stip="112-day reign ends", title="Raw Women's Championship"),
    dict(result="W", date="2017-08-28", promo="WWE",
         event="Raw", opponent="Sasha Banks",
         stip="Regains the belt eight days later; second Raw reign",
         title="Raw Women's Championship"),
    dict(result="W", date="2018-02-25", promo="WWE", type="tag", landmark=True,
         event="Elimination Chamber", opponent="The first women's Elimination Chamber field",
         stip="Retains in the first women's Chamber match", title="Raw Women's Championship"),
    dict(result="L", date="2018-04-08", promo="WWE", landmark=True,
         event="WrestleMania 34", opponent="Nia Jax",
         stip="223-day reign ends, the longest of her three", title="Raw Women's Championship"),
    dict(result="L", date="2018-05-06", promo="WWE",
         event="Backlash", opponent="Nia Jax",
         stip="Rematch, Jax retains", title="Raw Women's Championship"),
    dict(result="W", date="2018-06-17", promo="WWE", type="tag", landmark=True,
         event="Money in the Bank", opponent="Becky Lynch, Charlotte Flair, Ember Moon, Lana, Naomi, Natalya & Sasha Banks",
         stip="Ladder match, 18:30; tipped Lynch off the ladder and pulled the briefcase", title=""),
    dict(result="W", date="2018-06-17", promo="WWE", landmark=True,
         event="Money in the Bank", opponent="Nia Jax",
         stip="Cash-in, 0:35, after she wrecked Jax and Ronda Rousey with the briefcase",
         title="Raw Women's Championship"),
    dict(result="W", date="2018-07-15", promo="WWE",
         event="Extreme Rules", opponent="Nia Jax",
         stip="Retains", title="Raw Women's Championship"),
    dict(result="L", date="2018-08-19", promo="WWE", landmark=True,
         event="SummerSlam", opponent="Ronda Rousey",
         stip="Rousey's first WWE title; 63-day reign ends", title="Raw Women's Championship"),
    dict(result="L", date="2018-09-16", promo="WWE",
         event="Hell in a Cell", opponent="Ronda Rousey",
         stip="Submission; a concussion from this match kept her out of Evolution",
         title="Raw Women's Championship"),
    # ---- Bliss & Cross
    dict(result="W", date="2019-08-05", promo="WWE", type="tag",
         event="Raw", opponent="The reigning champions",
         stip="Tag, with Nikki Cross; first tag title reign", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2019-10-06", promo="WWE", type="tag",
         event="Hell in a Cell", opponent="The Kabuki Warriors (Asuka & Kairi Sane)",
         stip="With Nikki Cross; Sane distracted Bliss and Asuka misted Cross",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2020-04-04", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 36 Night 1", opponent="The Kabuki Warriors (Asuka & Kairi Sane)",
         stip="With Nikki Cross, 15:05, Twisted Bliss for the win; the first two-time champions",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2020-06-05", promo="WWE", type="tag",
         event="SmackDown", opponent="Bayley & Sasha Banks",
         stip="With Nikki Cross; second reign ends", title="WWE Women's Tag Team Championship"),
    # ---- 2022-2023
    dict(result="W", date="2022-10-31", promo="WWE", type="tag",
         event="Raw", opponent="Damage CTRL",
         stip="Tag, with Asuka; the reign ended at Crown Jewel 2022",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2022-11-26", promo="WWE", type="tag",
         event="Survivor Series WarGames", opponent="Bayley, Dakota Kai, Iyo Sky, Nikki Cross & Rhea Ripley",
         stip="WarGames, with Bianca Belair, Asuka, Mia Yim and Becky Lynch", title=""),
    dict(result="L", date="2023-01-28", promo="WWE", landmark=True,
         event="Royal Rumble", opponent="Bianca Belair",
         stip="Title challenge during the Uncle Howdy segments",
         title="Raw Women's Championship"),
    # ---- 2025 return
    dict(result="L", date="2025-02-01", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 2025 Rumble field",
         stip="Entered No. 21 after two years on maternity leave; eliminated by Liv Morgan after 11:01",
         title=""),
    dict(result="L", date="2025-03-01", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="The 2025 women's Chamber field",
         stip="Eliminated by Liv Morgan", title=""),
    dict(result="L", date="2025-07-13", promo="WWE", type="tag",
         event="Evolution", opponent="Raquel Rodriguez & Roxanne Perez",
         stip="Title challenge with Charlotte Flair; the champions retain",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2025-08-02", promo="WWE", type="tag", landmark=True,
         event="SummerSlam Night 1", opponent="Raquel Rodriguez & Roxanne Perez",
         stip="With Charlotte Flair; the Allies of Convenience win gold",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2025-11-10", promo="WWE", type="tag",
         event="Raw", opponent="The Kabuki Warriors (Asuka & Kairi Sane)",
         stip="With Charlotte Flair; the 100-day reign ends after Nia Jax and Lash Legend interfere",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2025-11-30", promo="WWE", type="tag",
         event="Survivor Series WarGames", opponent="The opposing WarGames team",
         stip="WarGames, with AJ Lee, Rhea Ripley, Iyo Sky and Charlotte Flair", title=""),
    # ---- 2026
    dict(result="L", date="2026-01-31", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2026 Rumble field",
         stip="Entered No. 2, right behind Charlotte Flair, who eliminated her", title=""),
    dict(result="L", date="2026-02-28", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="Rhea Ripley, Tiffany Stratton, Asuka, Kiana James & Raquel Rodriguez",
         stip="First eliminated, by Kiana James; Ripley won", title=""),
    dict(result="L", date="2026-04-18", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 42 Night 1", opponent="Brie Bella & Paige, Bayley & Lyra Valkyria, Nia Jax & Lash Legend",
         stip="Fatal four-way with Charlotte Flair; Paige pinned Bliss",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-09-18", promo="WWE", type="tag",
         event="SmackDown", opponent="Jacy Jayne & Jade Cargill",
         stip="Money in the Bank qualifying triple threat; Jayne pinned her", title=""),
    dict(result="W", date="2026-10-09", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Fatal Influence (Fallon Henley & Lainey Reid)",
         stip="With Tatum Paxley, standing in for an injured Flair; her fifth tag title reign",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-10-23", promo="WWE", type="tag",
         event="SmackDown", opponent="Michin & B-Fab",
         stip="With Tatum Paxley; Cargill struck Paxley from ringside; 14-day reign",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2026-11-27", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Michin & B-Fab",
         stip="With Tatum Paxley; Sister Abigail on Michin; her sixth tag title reign",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2026-11-28", promo="WWE", type="tag",
         event="Survivor Series: WarGames", opponent="Team Cargill",
         stip="Women's WarGames for Team Flair; left the cage hurt, and her team won", title=""),
]

DATA = dict(
    slug="alexa-bliss",
    name="Alexa Bliss",
    realname="Alexis Kaufman Cabrera",
    epithet="Five-Time Women's Champion",
    hook="Record, Titles & the Twisted Bliss",
    art="alexa-bliss",

    meta_desc=("Alexa Bliss: the first woman to hold both the Raw and SmackDown women's titles, "
               "three Raw and two SmackDown reigns, Money in the Bank 2018, six Women's Tag Team "
               "reigns, The Fiend era and Lilly, the 2025 return. Full sourced record and career."),
    og_desc=("Five women's title reigns, the 2018 Money in the Bank cash-in, two tag reigns with "
             "Nikki Cross, The Fiend and Lilly, the Allies of Convenience with Charlotte Flair, and "
             "where she stands in November 2026, all sourced."),
    tw_desc="Alexa Bliss: 5'1\", no wrestling training when she signed, and the first woman to hold both brand titles.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2013",
    height_imp="5&#8242;1&#8243;",
    weight_lb="102",
    world_titles="5",
    vitals_tagline="Twisted Bliss",
    support_note="Merch &middot; Podcast &middot; Watch",
    sp_items=[
        dict(ic="AB", title="Alexa Bliss Merch", sub="Official gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="UC", title="Uncool with Alexa Bliss", sub="Her podcast, from 2020",
             tag="Listen", href="https://en.wikipedia.org/wiki/Alexa_Bliss"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/alexa-bliss"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="3&times; Raw &middot; 2&times; SmackDown &middot; Money in the Bank 2018 &middot; six tag title reigns",
    hero_tag="Columbus, Ohio &middot; <em>NXT &middot; SmackDown &middot; Raw &middot; 2013&ndash;present</em>",
    now_label="NOW",
    now_bold="SmackDown, WWE Women's Tag Team Champion with Tatum Paxley",
    now_tail=(" &middot; won the titles back from Michin and B-Fab on the November 27 SmackDown, "
              "then left the cage hurt in the women's WarGames win the next night"),
    hstats=[
        dict(value="3",    x=True,  label="Raw Women's Titles"),
        dict(value="2",    x=True,  label="SmackDown Women's Titles"),
        dict(value="6",    x=True,  label="Women's Tag Title Reigns"),
        dict(value="2018", x=False, label="Money in the Bank"),
    ],
    ghost_link="From an Ohio cheerleader with no training to the first woman with both brand belts",
    vlabel="Est. 2013 &middot; Columbus, Ohio",
    mono="AB",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Alexa Bliss</b> signed with WWE in May 2013 without a single day of wrestling "
        "training. Four years later she was the first woman to hold both the Raw and SmackDown "
        "women's championships. She won the SmackDown title from Becky Lynch at TLC on December "
        "4, 2016, lost it to Naomi, won it back in February, then was drafted to Raw and beat "
        "Bayley for that title at Payback on April 30, 2017. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5&times;</span>'
        '<span class="pull-cap">women&rsquo;s title reigns: three Raw and two SmackDown, 2016&ndash;2018</span></span>'
        "She traded the Raw belt with Sasha Banks in August 2017, kept it through the first women's "
        "Elimination Chamber in February 2018, and lost it to Nia Jax at WrestleMania 34 after 223 "
        "days. She is billed at 5 feet 1 inch and 102 pounds, from Columbus, Ohio.",

        "The 2018 Money in the Bank is the night most fans remember. On June 17 in Rosemont, "
        "Illinois, she tipped Becky Lynch off a ladder to win the briefcase. Later that night she "
        "attacked Ronda Rousey with it during Rousey's title match against Jax, causing a "
        "disqualification. Then she cashed in on Jax and won the Raw title in 35 seconds. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">0:35</span>'
        '<span class="pull-cap">the length of her Money in the Bank cash-in on Nia Jax, June 17, 2018</span></span>'
        "Rousey took the belt at SummerSlam two months later. A concussion from their Hell in a Cell "
        "rematch kept Bliss out of Evolution, WWE's first all-women's show. She hosted WrestleMania "
        "35 instead of wrestling on it.",

        "One correction travels with her name: she never held the NXT Women's Championship. Her NXT "
        "run from 2013 to 2016 produced the Twisted Bliss, a heel turn beside Wesley Blake and Buddy "
        "Murphy, and two title losses in 2015, to Sasha Banks in March and Bayley in November. Her "
        "first main-roster title came after the July 2016 draft sent her to SmackDown.",

        "Her tag career is longer than her singles one. With Nikki Cross she won the Women's Tag "
        "Team Championship on August 5, 2019, lost it to the Kabuki Warriors, and took it back at "
        "WrestleMania 36 to make them the first two-time champions. She won it again with Asuka in "
        "October 2022, with Charlotte Flair at SummerSlam 2025, and with Tatum Paxley on October 9, "
        "2026, then again with Paxley on November 27, 2026. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">100</span>'
        '<span class="pull-cap">days as Women&rsquo;s Tag Team Champion with Charlotte Flair, August 2 to November 10, 2025</span></span>'
        "In late 2020 she joined The Fiend, Bray Wyatt's horror character, against Randy Orton. "
        "She turned on The Fiend at WrestleMania 37 and introduced a doll called Lilly on the next "
        "night's Raw. The Wrestling Observer named the Orton storyline its Worst Feud of 2021.",

        "She married singer Ryan Cabrera on April 9, 2022, and their daughter was born on November "
        "27, 2023. After two years on maternity leave she came back at the 2025 Royal Rumble at No. "
        "21. In June 2025 she formed the Allies of Convenience with Flair. They won the tag titles "
        "at SummerSlam and lost them on November 10, 2025. In 2026 she lost the WrestleMania 42 tag "
        "four-way when Paige pinned her. She returned on August 7 beside Flair and the debuting "
        "Paxley. The first Paxley reign lasted 14 days, ending on October 23. On November 9 she wrote "
        "on X that she had been sick for two months. On November 27 she and Paxley won the titles "
        "back from Michin and B-Fab.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE"],
        promo_labels={"WWE": "WWE &amp; NXT"},
        stats=[
            ("3&times;", "Raw Women's"),
            ("2&times;", "SmackDown Women's"),
            ("5&times;", "Tag title reigns"),
            ("223",      "Longest reign (days)"),
            ("2018",     "Money in the Bank"),
            ("0",        "NXT titles"),
        ],
        lead=("Thirty-seven documented bouts and title changes from 2014 to October 2026, a "
              "highlight set and not a career count. No career win&ndash;loss total is published "
              "because none was verified. WrestleMania 37 is not a row because Bliss did not "
              "wrestle that night; The Fiend did. Filter by promotion or match type, tap a column "
              "header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("5",        "Women's title reigns"),
            ("5&times;", "Women's Tag Team"),
            ("2018",     "Money in the Bank"),
            ("No. 2",    "PWI Women's 100, 2018"),
        ],
        lead=("Every belt here is a main-roster belt. She challenged for the NXT Women's "
              "Championship twice in 2015 and lost both times."),
        rows=[
            dict(ic="R", name="Raw Women's Championship", count="3",
                 sub="April 30, 2017, Payback, from Bayley &middot; lost to Sasha Banks at SummerSlam, "
                     "August 20 (112 days) &middot; August 28, 2017, Raw, from Banks &middot; lost to "
                     "Nia Jax at WrestleMania 34, April 8, 2018 (<b>223 days</b>) &middot; June 17, "
                     "2018, Money in the Bank cash-in on Jax &middot; lost to Ronda Rousey at "
                     "SummerSlam, August 19, 2018 (63 days)"),
            dict(ic="S", name="SmackDown Women's Championship", count="2",
                 sub="December 4, 2016, TLC, from Becky Lynch &middot; lost to Naomi at Elimination "
                     "Chamber, February 12, 2017 &middot; February 21, 2017, SmackDown, from Lynch for "
                     "the title Naomi vacated &middot; lost to Naomi at WrestleMania 33, April 2, 2017"),
            dict(ic="T", name="WWE Women's Tag Team Championship", count="6",
                 sub="With Nikki Cross, August 5, 2019 to October 6, 2019 &middot; with Cross again, "
                     "WrestleMania 36, April 4, 2020 to June 5, 2020 &middot; with Asuka, October 31, "
                     "2022 to Crown Jewel 2022 &middot; with Charlotte Flair, SummerSlam, August 2, 2025 "
                     "to November 10, 2025 (100 days) &middot; with Tatum Paxley, October 9, 2026 to "
                     "October 23, 2026 &middot; with Paxley again, November 27, 2026 to present"),
            dict(ic="MB", name="Women's Money in the Bank", count="1",
                 sub="2018 &middot; won the eight-woman ladder match on June 17 and cashed in the same "
                     "night"),
            dict(ic="24", name="WWE 24/7 Championship", count="1",
                 sub="July 18, 2022 &middot; lost to Doudrop moments later"),
            dict(ic="TC", name="Women's Triple Crown", count="1",
                 sub="The second woman to complete it, per Wikipedia; WWE marked it with a Triple "
                     "Crown post on August 17, 2019"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="She has been the brains, the bait and the partner. Rarely the muscle.",
        cards=[
            dict(era="NXT &middot; 2015&ndash;2016",
                 name="Blake and Murphy",
                 members="Wesley Blake, Buddy Murphy; Alexa Bliss as valet",
                 desc="Her heel turn came at TakeOver: Unstoppable on May 20, 2015, at their side. "
                      "She walked out on Murphy on May 18, 2016, which ended the trio."),
            dict(era="Raw &middot; SmackDown &middot; 2019&ndash;2020",
                 name="Bliss and Nikki Cross",
                 members="Alexa Bliss, Nikki Cross",
                 desc="Two Women's Tag Team Championship reigns and the first team to win those belts "
                      "twice, at WrestleMania 36. PWI ranked them No. 22 in its 2020 Tag Team 50. "
                      "Cross later joined the Wyatt Sicks; Bliss did not."),
            dict(era="Raw &middot; 2020&ndash;2021",
                 name="The Fiend's ally",
                 members="Alexa Bliss, The Fiend",
                 desc="She sided with Bray Wyatt's horror character against Randy Orton and borrowed "
                      "his Sister Abigail. At WrestleMania 37 her distraction let Orton win, and the "
                      "next night she introduced Lilly."),
            dict(era="WWE &middot; 2025&ndash;present",
                 name="Allies of Convenience",
                 members="Charlotte Flair, Alexa Bliss; Tatum Paxley from August 2026",
                 desc="Formed in June 2025. Women's Tag Team Champions for 100 days from SummerSlam "
                      "2025. Paxley joined on August 7, 2026, and won the belts with Bliss on October "
                      "9 while Flair was injured."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name since August 2013. The character around it changed every few years.",
        cards=[
            dict(mono="SP", era="NXT &middot; 2013&ndash;2015", name="The sparkle babyface",
                 desc="Blissful as her theme from September 2014, a finisher called the Sparkle "
                      "Splash, and a title-tournament semifinal against Charlotte in May 2014."),
            dict(mono="BM", era="NXT &middot; 2015&ndash;2016", name="Blake and Murphy's valet",
                 desc="The heel turn of May 2015. Opposite Ends Of The World, then Spiteful, as her "
                      "themes. The Sparkle Splash became the Twisted Bliss."),
            dict(mono="AB", era="SmackDown &middot; Raw &middot; 2016&ndash;2018", name="The heel champion",
                 desc="Five women's title reigns from December 2016 to June 2018, the first women's Elimination Chamber, "
                      "and the 2018 Money in the Bank cash-in."),
            dict(mono="LC", era="Raw &middot; SmackDown &middot; 2019&ndash;2020", name="Nikki Cross's partner",
                 desc="WrestleMania 35 host, then two tag title reigns. She also started the podcast "
                      "Uncool with Alexa Bliss in September 2020."),
            dict(mono="LI", era="Raw &middot; 2020&ndash;2023", name="The Fiend's apprentice",
                 desc="The Fury as her theme from October 2020, Sister Abigail, the betrayal at "
                      "WrestleMania 37, and Lilly the doll. Uncle Howdy appeared in her storyline in "
                      "January 2023."),
            dict(mono="AC", era="WWE &middot; 2025&ndash;present", name="Flair's ally",
                 desc="Back from maternity leave at the 2025 Royal Rumble, then tag gold with "
                      "Charlotte Flair and later Tatum Paxley."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Signed untrained in 2013. A champion on both brands by 2017.",
        rows=[
            dict(year="2013", title="Signs with WWE",
                 desc="Signs in May with no wrestling training and is named Alexa Bliss in August. "
                      "Mike Quackenbush is among her trainers."),
            dict(year="2014", title="First NXT matches",
                 desc="Appears in Triple H's WrestleMania XXX entrance on April 6 and loses to "
                      "Charlotte in the NXT title tournament semifinal on May 8."),
            dict(year="2015", title="Turns heel, loses two title shots",
                 desc="Loses to Sasha Banks for the NXT title on March 25, joins Blake and Murphy on "
                      "May 20, and loses to Bayley for the title on November 18."),
            dict(year="2016", title="SmackDown champion",
                 desc="Leaves Murphy on May 18, debuts on SmackDown on July 26, and beats Becky Lynch "
                      "for the SmackDown Women's title at TLC on December 4."),
            dict(year="2017", title="Both brand titles",
                 desc="Loses and regains the SmackDown title in February, loses it at WrestleMania 33, "
                      "and beats Bayley for the Raw title on April 30. Trades it with Sasha Banks in "
                      "August."),
            dict(year="2018", title="Chamber, briefcase, Rousey",
                 desc="Wins the first women's Elimination Chamber on February 25, loses to Nia Jax at "
                      "WrestleMania 34, wins Money in the Bank and the title on June 17, and loses to "
                      "Ronda Rousey at SummerSlam. A concussion keeps her out of Evolution."),
            dict(year="2019", title="Host, then tag champion",
                 desc="Hosts WrestleMania 35 in April and wins the tag titles with Nikki Cross on August "
                      "5. The Kabuki Warriors take them on October 6."),
            dict(year="2020", title="First two-time tag champions",
                 desc="Bliss and Cross win the belts back at WrestleMania 36 on April 4 and lose them "
                      "to Bayley and Sasha Banks on June 5. She joins The Fiend after the October draft."),
            dict(year="2021", title="WrestleMania 37 and Lilly",
                 desc="Turns on The Fiend on April 11, letting Randy Orton win, and introduces Lilly "
                      "on Raw the next night."),
            dict(year="2022", title="Marriage and a third tag partner",
                 desc="Marries Ryan Cabrera on April 9, wins the 24/7 title on July 18, and wins the "
                      "tag titles with Asuka on October 31."),
            dict(year="2023", title="Belair, then leave",
                 desc="Loses to Bianca Belair for the Raw title at the Royal Rumble on January 28. Her "
                      "daughter is born on November 27."),
            dict(year="2025", title="The return",
                 desc="Comes back at the Royal Rumble on February 1 after two years away. Forms the "
                      "Allies of Convenience with Charlotte Flair in June, wins the tag titles at "
                      "SummerSlam on August 2, and loses them on November 10."),
            dict(year="2026", title="WrestleMania 42 and two tag reigns with Paxley",
                 desc="Loses the WrestleMania 42 tag four-way on April 18. Returns on August 7, wins "
                      "the tag titles with Tatum Paxley on October 9, loses them on October 23, and wins "
                      "them back on November 27."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Most of the women she fought for a title, she fought more than once.",
        cards=[
            dict(name="Becky Lynch",
                 desc="Bliss took the SmackDown title from the inaugural champion at TLC 2016, then "
                      "beat her again for the vacant belt on February 21, 2017."),
            dict(name="Bayley",
                 desc="Beat Bliss in an NXT title match in November 2015. Bliss took Bayley's Raw "
                      "title at Payback 2017. Bayley and Sasha Banks later ended the second Bliss and "
                      "Cross tag reign."),
            dict(name="Sasha Banks",
                 desc="Beat Bliss for the NXT title in March 2015. They traded the Raw title eight "
                      "days apart in August 2017."),
            dict(name="Nia Jax",
                 desc="Took the Raw title from Bliss at WrestleMania 34 and kept it at Backlash. Bliss "
                      "cashed in on her at Money in the Bank and beat her again at Extreme Rules."),
            dict(name="Ronda Rousey",
                 desc="Bliss cost her the title at Money in the Bank 2018. Rousey won it from Bliss at "
                      "SummerSlam and kept it at Hell in a Cell by submission."),
            dict(name="Randy Orton",
                 desc="The Fiend-era storyline of 2020 and 2021. It ended at WrestleMania 37 when Bliss "
                      "turned on The Fiend."),
            dict(name="Bianca Belair",
                 desc="Beat Bliss for the Raw title at the 2023 Royal Rumble, during the Uncle Howdy "
                      "segments."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="Reality TV, a podcast, a costume show and two anime dubs.",
        rows=[
            dict(when="Season 7", title="Total Divas", kind="TV",
                 desc="Main cast in season 7, 15 episodes, with guest spots in other seasons."),
            dict(when="2020", title="Alexa Bliss", kind="Music video",
                 desc="Bowling for Soup's song named after her; she appears in the video."),
            dict(when="2020&ndash;", title="Uncool with Alexa Bliss", kind="Podcast",
                 desc="Debuted September 22, 2020."),
            dict(when="2021", title="Punky Brewster", kind="TV",
                 desc="Guest appearance."),
            dict(when="2023", title="The Masked Singer", kind="TV",
                 desc="Season 9, as Axolotl."),
            dict(when="2024&ndash;25", title="Voice work", kind="Anime",
                 desc="Maki Ueda in the English dub of The Queen of Villains, and Obiguro in Sakamoto "
                      "Days, credited as Lexi Cabrera."),
            dict(when="Games", title="WWE 2K series", kind="Game",
                 desc="Playable from WWE 2K16, per Wikipedia."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1st", "With both brand titles"),
            ("1st", "Two-time tag champions"),
            ("No. 2", "PWI Women's 100, 2018"),
        ],
        rows=[
            dict(name="First woman to hold the Raw and SmackDown women's titles",
                 sub="Payback, April 30, 2017, over Bayley, four months after her first SmackDown win."),
            dict(name="Won the first women's Elimination Chamber",
                 sub="February 25, 2018, retaining the Raw Women's Championship."),
            dict(name="2018 Money in the Bank, cashed in the same night",
                 sub="June 17, 2018, Rosemont: an 18:30 ladder match, then a 35-second cash-in on Nia Jax."),
            dict(name="First two-time Women's Tag Team Champions",
                 sub="With Nikki Cross, WrestleMania 36 Night 1, April 4, 2020, 15:05."),
            dict(name="Six tag title reigns with four partners",
                 sub="Nikki Cross twice, Asuka, Charlotte Flair and Tatum Paxley twice, 2019 to 2026."),
            dict(name="Second Women's Triple Crown Champion",
                 sub="Per Wikipedia, completed with the August 2019 tag title win."),
            dict(name="Ranked No. 2 in the 2018 PWI Women's 100",
                 sub="Sports Illustrated ranked her No. 6 among women wrestlers that year."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The Wrestling "
                  "Observer's 2021 Worst Feud and Worst Gimmick awards are noted in the overview, "
                  "not counted as feats."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/alexa-bliss"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Alexa_Bliss"),
        dict(k="Wikipedia", v="Money in the Bank 2018", href="https://en.wikipedia.org/wiki/Money_in_the_Bank_(2018)"),
        dict(k="Wikipedia", v="WrestleMania 36", href="https://en.wikipedia.org/wiki/WrestleMania_36"),
        dict(k="Wikipedia", v="Royal Rumble 2025", href="https://en.wikipedia.org/wiki/Royal_Rumble_(2025)"),
        dict(k="ESPN", v="Payback 2017: Bliss wins the Raw title",
             href="https://africa.espn.com/wwe/story/_/id/19283234/wwe-payback-alexa-bliss-defeats-bayley-win-raw-women-championship"),
        dict(k="WWE.com", v="SmackDown results, October 23, 2026",
             href="https://www.wwe.com/shows/smackdown/2026-10-23/results"),
        dict(k="Ringside News", v="Status report, November 9, 2026",
             href="https://www.ringsidenews.com/alexa-bliss-reveals-shes-sick-two-months-cant-shake-it"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/alexa-bliss.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who was the first woman to hold both the Raw and SmackDown women's titles?",
            a="Alexa Bliss. She won the SmackDown Women's Championship at TLC on December 4, 2016, "
              "then beat Bayley for the Raw Women's Championship at Payback on April 30, 2017.",
            q_ld="Was Alexa Bliss the first woman to win both the Raw and SmackDown Women's Championships?",
            a_ld="Yes. Alexa Bliss won the SmackDown Women's Championship from Becky Lynch at TLC on "
                 "December 4, 2016, and became the first woman to hold both brand titles when she beat "
                 "Bayley for the Raw Women's Championship at Payback on April 30, 2017."),
        dict(
            q="How many championships has Alexa Bliss won?",
            a="Three Raw Women's titles, two SmackDown Women's titles, six Women's Tag Team title "
              "reigns and one 24/7 title, plus the 2018 Women's Money in the Bank contract.",
            q_ld="How many championships has Alexa Bliss won in WWE?",
            a_ld="As of November 30, 2026, Alexa Bliss has held the Raw Women's Championship three "
                 "times, the SmackDown Women's Championship twice, the WWE Women's Tag Team "
                 "Championship six times and the WWE 24/7 Championship once. She also won the 2018 "
                 "Women's Money in the Bank ladder match."),
        dict(
            q="Did Alexa Bliss ever win the NXT Women's Championship?",
            a="No. She lost NXT title matches to Sasha Banks on March 25, 2015 and Bayley on November "
              "18, 2015. All of her championships came on the main roster.",
            q_ld="Did Alexa Bliss win the NXT Women's Championship?",
            a_ld="No. Alexa Bliss challenged for the NXT Women's Championship twice in 2015, losing to "
                 "Sasha Banks on March 25 and Bayley on November 18, and never held the title."),
        dict(
            q="What happened at Money in the Bank 2018?",
            a="Bliss won the eight-woman ladder match by tipping Becky Lynch off the ladder. Later she "
              "attacked Ronda Rousey with the briefcase during Rousey's Raw title match with Nia Jax, "
              "then cashed in on Jax and won the title in 35 seconds.",
            q_ld="How did Alexa Bliss win Money in the Bank in 2018?",
            a_ld="At Money in the Bank on June 17, 2018, Alexa Bliss won the women's ladder match, "
                 "then attacked Ronda Rousey during Rousey's Raw Women's Championship match against "
                 "Nia Jax and cashed in her contract on Jax, winning the title in 35 seconds."),
        dict(
            q="Who were Alexa Bliss's tag team partners?",
            a="Nikki Cross for two reigns in 2019 and 2020, Asuka in October 2022, Charlotte Flair "
              "from August to November 2025, and Tatum Paxley twice in 2026.",
            q_ld="Who has Alexa Bliss won the WWE Women's Tag Team Championship with?",
            a_ld="Alexa Bliss has won the WWE Women's Tag Team Championship six times: twice with "
                 "Nikki Cross (2019 and 2020), once with Asuka (2022), once with Charlotte Flair "
                 "(2025) and twice with Tatum Paxley (2026)."),
        dict(
            q="What was Alexa Bliss's role with The Fiend?",
            a="She joined Bray Wyatt's Fiend character on Raw in late 2020 against Randy Orton and "
              "used his Sister Abigail. At WrestleMania 37 on April 11, 2021 her distraction let Orton "
              "win, and on the next night's Raw she introduced the doll Lilly.",
            q_ld="What was Alexa Bliss's storyline with The Fiend?",
            a_ld="Alexa Bliss aligned with Bray Wyatt's character The Fiend on Raw from late 2020 in a "
                 "feud with Randy Orton. At WrestleMania 37 on April 11, 2021, she turned on The Fiend "
                 "and Orton won. She introduced a doll named Lilly on Raw the following night."),
        dict(
            q="Is Alexa Bliss in the Wyatt Sicks?",
            a="No. Wikipedia's Wyatt Sicks article does not list her as a member. It mentions her for "
              "her earlier Bray Wyatt storyline and for Uncle Howdy's January 2023 segments. Her "
              "former partner Nikki Cross was a member.",
            q_ld="Is Alexa Bliss a member of the Wyatt Sicks?",
            a_ld="No. Alexa Bliss is not listed as a member of the Wyatt Sicks. She worked with Bray "
                 "Wyatt's character The Fiend in 2020 and 2021, and Uncle Howdy appeared in her "
                 "storyline in January 2023. Her former tag partner Nikki Cross was a Wyatt Sicks "
                 "member."),
        dict(
            q="When did Alexa Bliss come back from maternity leave?",
            a="At the Royal Rumble on February 1, 2025 in Indianapolis. She entered at No. 21 after "
              "two years away and lasted 11 minutes before Liv Morgan eliminated her.",
            q_ld="When did Alexa Bliss return to WWE after maternity leave?",
            a_ld="Alexa Bliss returned at the Royal Rumble on February 1, 2025, entering the women's "
                 "Royal Rumble match at No. 21 after two years on maternity leave. Liv Morgan "
                 "eliminated her after 11:01."),
        dict(
            q="What happened to Alexa Bliss at WrestleMania 42?",
            a="She and Charlotte Flair lost a Women's Tag Team Championship fatal four-way on Night 1, "
              "April 18, 2026. Paige pinned Bliss, and Brie Bella and Paige won the titles.",
            q_ld="Did Alexa Bliss wrestle at WrestleMania 42?",
            a_ld="Yes. On Night 1 of WrestleMania 42, April 18, 2026, Alexa Bliss and Charlotte Flair "
                 "lost a WWE Women's Tag Team Championship fatal four-way won by Brie Bella and Paige; "
                 "Paige pinned Bliss."),
        dict(
            q="What is Alexa Bliss doing in November 2026?",
            a="She is a WWE Women's Tag Team Champion again. She and Tatum Paxley lost the titles to "
              "Michin and B-Fab on October 23 and won them back on the November 27 SmackDown. The "
              "next night she left the women's WarGames match hurt before Team Flair won.",
            q_ld="What is Alexa Bliss doing in 2026?",
            a_ld="As of November 30, 2026, Alexa Bliss holds the WWE Women's Tag Team Championship "
                 "with Tatum Paxley. They first held it from October 9 to October 23, 2026, and won "
                 "it back from Michin and B-Fab on SmackDown on November 27, 2026."),
        dict(
            q="Who is Alexa Bliss married to?",
            a="Singer Ryan Cabrera. They married on April 9, 2022 in Palm Desert, California, and "
              "their daughter was born on November 27, 2023.",
            q_ld="Who is Alexa Bliss's husband?",
            a_ld="Alexa Bliss married singer Ryan Cabrera on April 9, 2022, in Palm Desert, "
                 "California. Their daughter was born on November 27, 2023."),
        dict(
            q="What is Alexa Bliss's finishing move?",
            a="The Twisted Bliss, a diving barani from the top rope that she first called the Sparkle "
              "Splash. Her alternate finisher is a twisted DDT.",
            q_ld="What is Alexa Bliss's finisher?",
            a_ld="Alexa Bliss's finishing move is the Twisted Bliss, a diving barani from the top "
                 "rope, originally called the Sparkle Splash. She also uses a twisted DDT."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Alexis Kaufman Cabrera", sub="born Alexis Kaufman"),
        dict(label="Born", value="August 9, 1991", sub="Columbus, Ohio &middot; age 35"),
        dict(label="Billed from", value="Columbus, Ohio"),
        dict(label="Height", value="5&#8242;1&#8243;", sub="155 cm &middot; as billed"),
        dict(label="Weight", value="102 lb", sub="46 kg &middot; as billed"),
        dict(label="Trained by", value="Mike Quackenbush &middot; WWE Performance Center"),
        dict(label="Signed", value="May 2013", sub="with no prior wrestling training"),
        dict(label="Main roster", value="July 26, 2016", sub="SmackDown debut after the draft"),
        dict(label="Finisher", value="Twisted Bliss", sub="diving barani &middot; also a twisted DDT"),
        dict(label="Theme", value="The Fury", sub="since October 2020"),
        dict(label="Brand", value="SmackDown", sub="as of November 2026"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1991-08-09",
    bornplace="Columbus, Ohio, United States",
    nationality="United States",
    height_cm=155,
    weight_kg=46,
    ld=dict(
        alternateName=["Alexis Kaufman", "Alexis Cabrera", "Lexi Cabrera"],
        award=["Raw Women's Championship (3 reigns, 2017-2018)",
               "SmackDown Women's Championship (2 reigns, 2016-2017)",
               "WWE Women's Tag Team Championship (6 reigns: Nikki Cross x2, Asuka, Charlotte Flair, Tatum Paxley x2)",
               "WWE 24/7 Championship (1 reign, 2022)",
               "Women's Money in the Bank (2018)",
               "WWE Women's Triple Crown Champion",
               "Pro Wrestling Illustrated Women's 100 No. 2 (2018)"],
        knowsAbout=["Professional wrestling", "WWE", "Tag team wrestling", "Podcasting"],
        description="Alexa Bliss is an American professional wrestler signed to WWE since 2013. She "
                    "was the first woman to hold both the Raw and SmackDown Women's Championships, "
                    "holding the Raw title three times and the SmackDown title twice, won the 2018 "
                    "Women's Money in the Bank, and has won the WWE Women's Tag Team Championship "
                    "six times with Nikki Cross, Asuka, Charlotte Flair and Tatum Paxley. She "
                    "worked alongside The Fiend in 2020 and 2021 and returned from maternity leave "
                    "at the 2025 Royal Rumble.",
        sameAs=["https://en.wikipedia.org/wiki/Alexa_Bliss",
                "https://www.wwe.com/superstars/alexa-bliss"],
    ),
)
