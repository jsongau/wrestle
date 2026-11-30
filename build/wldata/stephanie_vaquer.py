# -*- coding: utf-8 -*-
"""Stephanie Vaquer - dossier data.

Compiled November 30, 2026, from data/stephanie-vaquer.md (every fact there carries a URL).
New page, nothing harvested. She holds no title on November 30, 2026. She lost her second
Women's World Championship reign to Liv Morgan at Money in the Bank on October 10, 2026,
and won women's WarGames for Team Flair at Survivor Series on November 28, 2026 per WWE.com
(her Wikipedia article says the other team won; flagged in the .md, page follows WWE.com).

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No star rating for any of her matches was verified.
  * No walk-out band. Her entrance theme was not verified.
  * No social links. Not verified.
  * Her March 2023 criminal complaint against a former partner (on Wikipedia) is left off
    the page. It is a personal matter in which she was the complainant.
  * Record rows left out (prose only): the 2012 RLL title loss, the 2019 mixed tag win and
    the 2023 inaugural tag title wins (opponents not named), the April 2025 no contest with Iyo Sky (no day), the RevPro defense
    against Rhio (no date).
  * CMLL reign lengths are computed, not official; printed only in the .md.
  * The undated Slammy Award on Wikipedia is not printed.
"""

ROWS = [
    # ---- Mexico and CMLL
    dict(result="L", date="2013-12-22", promo="IND", landmark=True,
         event="Chilanga Mask card, Mexico", opponent="Baby Judas",
         stip="Mexican in-ring debut", title=""),
    dict(result="L", date="2014-10-26", promo="IND",
         event="LLF, M&eacute;rida", opponent="Sadika",
         stip="A triple nose fracture on this tour costs her nearly two years", title="LLF Junior Championship"),
    dict(result="L", date="2021-07-02", promo="CMLL",
         event="CMLL", opponent="Princesa Sugehit",
         stip="Title match", title="CMLL World Women's Championship"),
    dict(result="L", date="2023-05-21", promo="NJPW",
         event="NJPW Resurgence", opponent="Mercedes Moné",
         stip="STRONG Women's title tournament semifinal", title=""),
    dict(result="W", date="2023-09-29", promo="CMLL", landmark=True,
         event="CMLL Noche de Campeones", opponent="La Catalina",
         stip="For the vacant title; she now holds the singles and tag belts",
         title="CMLL World Women's Championship"),
    dict(result="L", date="2023-11-10", promo="NJPW",
         event="NJPW Lonestar Shootout", opponent="Mayu Iwatani",
         stip="Title match", title="IWGP Women's Championship"),
    dict(result="W", date="2023-11-14", promo="CMLL",
         event="CMLL", opponent="Lluvia",
         stip="First singles defense", title="CMLL World Women's Championship"),
    dict(result="W", date="2023-12-01", promo="CMLL",
         event="CMLL", opponent="Tessa Blanchard",
         stip="Title defense; Blanchard attacks her after", title="CMLL World Women's Championship"),
    dict(result="L", date="2024-01-01", promo="CMLL", type="tag",
         event="CMLL Sin Salida", opponent="Tessa Blanchard, Isis & Andr&oacute;meda",
         stip="With Zeuxis and Marcela", title=""),
    dict(result="W", date="2024-02-16", promo="CMLL", type="tag",
         event="CMLL", opponent="Tessa Blanchard & Lady Frost",
         stip="With Zeuxis; tag title defense", title="CMLL World Women's Tag Team Championship"),
    dict(result="W", date="2024-03-10", promo="NJPW", landmark=True,
         event="Stardom Cinderella Tournament Night 2", opponent="Giulia",
         stip="Makes her a triple champion", title="NJPW STRONG Women's Championship"),
    dict(result="L", date="2024-03-29", promo="CMLL", type="tag",
         event="CMLL Homenaje a Dos Leyendas", opponent="Tessa Blanchard, La Catalina & Willow Nightingale",
         stip="With Lluvia", title=""),
    dict(result="W", date="2024-04-12", promo="NJPW",
         event="NJPW Windy City Riot", opponent="AZM",
         stip="Title defense", title="NJPW STRONG Women's Championship"),
    dict(result="W", date="2024-05-11", promo="NJPW",
         event="NJPW Resurgence", opponent="Alex Windsor",
         stip="Title defense", title="NJPW STRONG Women's Championship"),
    dict(result="W", date="2024-05-19", promo="IND",
         event="RevPro Fantastica Mania UK", opponent="Kanji",
         stip="RevPro debut", title=""),
    dict(result="W", date="2024-06-29", promo="AEW",
         event="AEW Collision", opponent="Lady Frost",
         stip="AEW in-ring debut", title=""),
    dict(result="L", date="2024-06-30", promo="AEW", landmark=True,
         event="AEW x NJPW Forbidden Door", opponent="Mercedes Moné",
         stip="Winner takes all, TBS title also on the line; 112-day reign ends",
         title="NJPW STRONG Women's Championship"),
    dict(result="W", date="2024-07-09", promo="CMLL",
         event="CMLL", opponent="Tessa Blanchard",
         stip="Last CMLL match; they hug after", title=""),
    # ---- WWE: NXT
    dict(result="W", date="2024-07-13", promo="WWE", landmark=True,
         event="WWE live event, Mexico City", opponent="Isla Dawn",
         stip="WWE debut", title=""),
    dict(result="W", date="2024-10-15", promo="WWE",
         event="NXT", opponent="Wren Sinclair",
         stip="Televised NXT debut", title=""),
    dict(result="W", date="2024-10-27", promo="WWE", type="tag",
         event="NXT Halloween Havoc", opponent="Roxanne Perez & Cora Jade",
         stip="With Giulia; she pins Perez", title=""),
    dict(result="L", date="2025-02-01", promo="WWE", type="tag",
         event="Royal Rumble 2025", opponent="Women's Royal Rumble field",
         stip="Entrant No. 24; eliminated by Nia Jax", title=""),
    dict(result="W", date="2025-02-15", promo="WWE", landmark=True,
         event="NXT Vengeance Day, Washington, D.C.", opponent="Fallon Henley",
         stip="Her first WWE title", title="NXT Women's North American Championship"),
    dict(result="W", date="2025-02-25", promo="WWE",
         event="NXT", opponent="Karmen Petrovic",
         stip="First defense", title="NXT Women's North American Championship"),
    dict(result="W", date="2025-03-11", promo="WWE", landmark=True,
         event="NXT Roadblock", opponent="Giulia",
         stip="Winner takes all; NXT's first women's double champion", title="NXT Women's Championship"),
    dict(result="W", date="2025-03-25", promo="WWE",
         event="NXT", opponent="Jaida Parker",
         stip="First NXT title defense", title="NXT Women's Championship"),
    dict(result="W", date="2025-03-25", promo="WWE",
         event="NXT", opponent="Fallon Henley",
         stip="Rematch, same night", title="NXT Women's North American Championship"),
    dict(result="W", date="2025-04-19", promo="WWE", type="tag",
         event="NXT Stand &amp; Deliver", opponent="Giulia, Jaida Parker & Jordynne Grace",
         stip="Four-way; she pins Parker", title="NXT Women's Championship"),
    dict(result="W", date="2025-04-22", promo="WWE",
         event="NXT", opponent="Roxanne Perez",
         stip="Title defense", title="NXT Women's Championship"),
    dict(result="W", date="2025-05-25", promo="WWE",
         event="NXT Battleground", opponent="Jordynne Grace",
         stip="Title defense; Spiral Tap", title="NXT Women's Championship"),
    dict(result="L", date="2025-05-27", promo="WWE", landmark=True,
         event="NXT", opponent="Jacy Jayne",
         stip="Fatal Influence interferes; the 77-day reign ends", title="NXT Women's Championship"),
    # ---- WWE: Raw
    dict(result="W", date="2025-06-02", promo="WWE", type="tag",
         event="Raw", opponent="Ivy Nile & Liv Morgan",
         stip="Money in the Bank qualifier", title=""),
    dict(result="W", date="2025-06-07", promo="WWE", type="tag",
         event="WWE x AAA Worlds Collide", opponent="Chik Tormenta & Dalys",
         stip="With Lola Vice", title=""),
    dict(result="L", date="2025-06-07", promo="WWE", type="tag",
         event="Money in the Bank 2025", opponent="Women's ladder match field",
         stip="Same day as Worlds Collide", title=""),
    dict(result="W", date="2025-07-13", promo="WWE", landmark=True, type="tag",
         event="Evolution 2025", opponent="20-woman battle royal field",
         stip="Wins a world title shot", title=""),
    dict(result="W", date="2025-09-16", promo="WWE", type="tag",
         event="NXT Homecoming", opponent="Fatal Influence",
         stip="With Rhea Ripley and Lyra Valkyria", title=""),
    dict(result="W", date="2025-09-20", promo="WWE", landmark=True,
         event="Wrestlepalooza", opponent="Iyo Sky",
         stip="For the vacant title; first South American woman to win a WWE world title",
         title="Women's World Championship"),
    dict(result="W", date="2025-10-11", promo="WWE", landmark=True,
         event="Crown Jewel, Perth", opponent="Tiffany Stratton",
         stip="Champion vs. champion", title="WWE Women's Crown Jewel Championship"),
    dict(result="W", date="2025-11-29", promo="WWE",
         event="Survivor Series: WarGames 2025", opponent="Nikki Bella",
         stip="Title defense", title="Women's World Championship"),
    dict(result="W", date="2025-12-29", promo="WWE", type="tag",
         event="Raw", opponent="Raquel Rodriguez & Nikki Bella",
         stip="Triple threat", title="Women's World Championship"),
    dict(result="W", date="2026-02-02", promo="WWE",
         event="Raw, Philadelphia", opponent="Raquel Rodriguez",
         stip="Philly Street Fight", title="Women's World Championship"),
    dict(result="L", date="2026-04-18", promo="WWE", landmark=True,
         event="WrestleMania 42 Night 1", opponent="Liv Morgan",
         stip="Judgment Day interferes; the 210-day reign ends", title="Women's World Championship"),
    dict(result="W", date="2026-08-24", promo="WWE",
         event="Raw", opponent="Roxanne Perez",
         stip="First match since WrestleMania 42; face breaker", title=""),
    dict(result="L", date="2026-09-07", promo="WWE",
         event="Raw", opponent="Liv Morgan",
         stip="Morgan hits her with the belt", title="Women's World Championship"),
    dict(result="W", date="2026-09-12", promo="WWE", landmark=True,
         event="WWE live event, Santiago, Chile", opponent="Liv Morgan",
         stip="Becky Lynch referees; first WWE world title change in South America",
         title="Women's World Championship"),
    dict(result="L", date="2026-10-10", promo="WWE", landmark=True, type="tag",
         event="Money in the Bank 2026", opponent="Liv Morgan & Becky Lynch",
         stip="Triple threat; Morgan pins her; the 28-day reign ends", title="Women's World Championship"),
    dict(result="W", date="2026-11-28", promo="WWE", landmark=True, type="tag",
         event="Survivor Series: WarGames, Houston", opponent="Team Cargill",
         stip="Women's WarGames; her Vaquer Inferno on Jade Cargill wins it", title=""),
]

DATA = dict(
    slug="stephanie-vaquer",
    name="Stephanie Vaquer",
    realname="Ana Stephanie Vaquer González",
    epithet="Two-Time Women's World Champion",
    hook="Record & Titles",
    art="stephanie-vaquer",

    meta_desc=("Stephanie Vaquer of San Fernando, Chile: CMLL World Women's and tag champion, NJPW "
               "STRONG Women's Champion, NXT's first women's double champion, and a two-time WWE "
               "Women's World Champion who won the title in Santiago in 2026. Sourced record."),
    og_desc=("CMLL double champion, STRONG Women's Champion, NXT double champion, two Women's World "
             "title reigns. Sourced record, titles and timeline."),
    tw_desc="Stephanie Vaquer: 2x Women's World Champion, NXT double champion, ex-CMLL and STRONG champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2009",
    height_imp="5&#8242;4&#8243;",
    weight_lb="110",
    world_titles="2",
    vitals_tagline="San Fernando, Chile",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="CL", title="Vaquer wins the title in Chile", sub="Santiago live event, September 12, 2026",
             tag="Read", href="https://www.postwrestling.com/2026/09/12/stephanie-vaquer-wins-wwe-womens-world-championship-at-live-event-in-chile/"),
        dict(ic="WG", title="Survivor Series: WarGames 2026", sub="She scores the win, November 28, 2026",
             tag="Read", href="https://www.wwe.com/shows/survivor-series-wargames/2026/results"),
        dict(ic="NA", title="NXT Women's North American title history", sub="Her 45-day reign",
             tag="Read", href="https://en.wikipedia.org/wiki/NXT_Women%27s_North_American_Championship"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Stephanie_Vaquer"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Dark Angel &middot; Stephanie Vaquer",
    hero_tag="San Fernando, Chile &middot; <em>Chile &middot; Mexico &middot; CMLL &middot; NJPW &middot; NXT &middot; Raw &middot; 2009&ndash;present</em>",
    now_label="NOW",
    now_bold="Raw, two-time Women's World Champion",
    now_tail=(" &middot; lost the title to Liv Morgan on October 10, 2026, then won women's "
              "WarGames for Team Flair on November 28"),
    hstats=[
        dict(value="2",   x=True,  label="Women's World reigns"),
        dict(value="210", x=False, label="Day first world reign"),
        dict(value="1st", x=False, label="NXT women's double champ"),
        dict(value="1",   x=False, label="PWI Women's 250, 2026"),
    ],
    ghost_link="From San Fernando to Mexico, Japan and two world titles in WWE",
    vlabel="Est. 2009 &middot; San Fernando, Chile",
    mono="SV",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Stephanie Vaquer</b> is the first South American woman to win a world title in WWE. She "
        "beat Iyo Sky for the vacant Women's World Championship at Wrestlepalooza on September 20, "
        "2025 and held it 210 days. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">210</span>'
        '<span class="pull-cap">days, her first Women&rsquo;s World title reign, September 2025 to April 2026</span></span>'
        "On September 12, 2026 she won it a second time from Liv Morgan at a live event in Santiago, "
        "Chile. It was the first WWE world title change in South America. Morgan took it back at "
        "Money in the Bank on October 10.",

        "She was born Ana Stephanie Vaquer González on March 29, 1993, in San Fernando, Chile, "
        "and debuted in 2009. She moved to Mexico at 19 and broke her nose in three places on a 2014 "
        "tour. In CMLL she became the first luchadora to hold the World Women's and World Women's Tag "
        "titles at once, in 2023. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">women&rsquo;s double champion in NXT history, March 11, 2025</span></span>'
        "She signed with WWE in July 2024. In NXT she held the North American and NXT Women's titles "
        "at once from March 11, 2025, the first woman to do it.",

        "Two corrections to the common retelling. First, she never wrestled Iyo Sky at Clash in Paris. "
        "She won the Evolution battle royal for that match, but the title was vacated and the bout was "
        "cancelled. She beat Sky for the vacant belt at Wrestlepalooza instead. Second, her second "
        "reign did not start on television. She won it at a non-televised live event in Chile.",

        "Before WWE she won the NJPW STRONG Women's Championship from Giulia in March 2024 and lost "
        "it to Mercedes Moné at Forbidden Door that June. A backstage attack in April 2026 left "
        "her with a shoulder sprain. She returned on August 3. On November 28, 2026 she entered "
        "women's WarGames last for Team Flair and won it with the Vaquer Inferno on Jade Cargill.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "CMLL", "NJPW", "AEW", "WWE"],
        promo_labels={"IND": "Mexico &amp; indies", "CMLL": "CMLL", "NJPW": "NJPW &amp; Stardom",
                      "AEW": "AEW", "WWE": "WWE &amp; NXT"},
        stats=[
            ("2&times;", "Women's World"),
            ("1&times;", "NXT Women's"),
            ("1&times;", "NXT Women's N.A."),
            ("1&times;", "STRONG Women's"),
            ("1&times;", "CMLL World Women's"),
            ("2025", "Crown Jewel"),
        ],
        lead=("Forty-seven documented bouts across five promotions. This is a highlight set, not a "
              "career count: every title change she was part of, title defenses, debuts and the "
              "2026 run. Only bouts with a sourced date and opponent are listed. No career win-loss "
              "total is published because none was verified. Filter by match type, tap a column "
              "header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "Women's World reigns"),
            ("238", "Days as world champ"),
            ("1st", "NXT women's double champ"),
            ("3", "Belts at once, March 2024"),
        ],
        lead=("Titles in WWE, Japan and Mexico. WWE and NJPW reign lengths match Wikipedia. CMLL "
              "reigns ended in a vacancy when she left in July 2024."),
        rows=[
            dict(ic="WW", name="Women's World Championship", count="2",
                 sub="September 20, 2025 &ndash; April 18, 2026 (<b>210 days</b>), won the vacant title "
                     "from Iyo Sky at Wrestlepalooza, lost to Liv Morgan at WrestleMania 42 &middot; "
                     "September 12 &ndash; October 10, 2026 (<b>28 days</b>), from Morgan in Santiago, "
                     "lost to Morgan at Money in the Bank"),
            dict(ic="CJ", name="WWE Women's Crown Jewel Championship", count="2025",
                 sub="Beat Tiffany Stratton at Crown Jewel in Perth, October 11, 2025"),
            dict(ic="N", name="NXT Women's Championship", count="1",
                 sub="March 11 &ndash; May 27, 2025 (<b>77 days</b>) &middot; won from Giulia at "
                     "Roadblock &middot; four defenses &middot; lost to Jacy Jayne"),
            dict(ic="NA", name="NXT Women's North American Championship", count="1",
                 sub="February 15 &ndash; April 1, 2025 (<b>45 days</b>) &middot; won from Fallon Henley "
                     "at Vengeance Day &middot; relinquished on the general manager's order"),
            dict(ic="S", name="NJPW STRONG Women's Championship", count="1",
                 sub="March 10 &ndash; June 30, 2024 (<b>112 days</b>) &middot; won from Giulia &middot; "
                     "lost to Mercedes Moné at Forbidden Door"),
            dict(ic="C", name="CMLL World Women's Championship", count="1",
                 sub="Won the vacant title from La Catalina, September 29, 2023 &middot; vacated when she "
                     "left CMLL, July 2024"),
            dict(ic="CT", name="CMLL World Women's Tag Team Championship", count="1",
                 sub="Inaugural champions with Zeuxis, September 16, 2023 &middot; vacated July 2024"),
            dict(ic="E", name="Evolution Battle Royal", count="2025",
                 sub="Won the 20-woman battle royal, July 13, 2025"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Partners &amp; Teams",
        lead="Her tag partners in Mexico and the WarGames team she closed out.",
        cards=[
            dict(era="Mexico &middot; 2019",
                 name="Vaquer and Ricky Marvin",
                 members="Stephanie Vaquer, Ricky Marvin",
                 desc="Her trainer and partner. They won the Arena Cuautitl&aacute;n Izcalli Mixed Tag "
                      "titles in February 2019 and vacated them when she signed with CMLL."),
            dict(era="CMLL &middot; 2023&ndash;2024",
                 name="Vaquer and Zeuxis",
                 members="Stephanie Vaquer, Zeuxis",
                 desc="First Occidente Women's Tag champions in March 2023 and first CMLL World Women's "
                      "Tag champions that September. The titles were vacated when she left."),
            dict(era="NXT &middot; 2024",
                 name="With Giulia",
                 members="Stephanie Vaquer, Giulia",
                 desc="Partners at Halloween Havoc 2024, where Vaquer pinned Roxanne Perez. Vaquer took "
                      "Giulia's NXT title the next March."),
            dict(era="WWE &middot; 2026",
                 name="Team Flair",
                 members="Charlotte Flair, Alexa Bliss, Tatum Paxley, Bayley, Stephanie Vaquer",
                 desc="Women's WarGames at Survivor Series 2026. She entered last, a woman short after "
                      "Bliss was hurt, and won it on Jade Cargill."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Two ring names: <b>Dark Angel</b> at the start and <b>Stephanie Vaquer</b> since.",
        cards=[
            dict(mono="DA", era="Chile &middot; early career", name="Dark Angel",
                 desc="Her first name in the ring. She dropped it out of respect for Sarah Stock, who "
                      "wrestled as Dark Angel."),
            dict(mono="SV", era="Mexico &middot; Japan &middot; 2012&ndash;2024", name="Stephanie Vaquer",
                 desc="A double champion in CMLL and STRONG Women's Champion in Japan. Her kintsugi "
                      "makeup marks the eye she fractured in Mexico."),
            dict(mono="SV", era="NXT &middot; 2024&ndash;2025", name="NXT double champion",
                 desc="Held the North American and NXT Women's titles at once, the first woman to do it."),
            dict(mono="SV", era="Raw &middot; 2025&ndash;present", name="Women's World Champion",
                 desc="Two world title reigns and a long feud with Liv Morgan and The Judgment Day."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From San Fernando, Chile, to two world titles in WWE.",
        rows=[
            dict(year="2009", title="Debut",
                 desc="Debuts in Chile. Her earliest documented matches are August 2010 shows for "
                      "M&aacute;ximo Combate de Lucha."),
            dict(year="2013", title="Mexico",
                 desc="Debuts in Mexico on December 22 against Baby Judas."),
            dict(year="2014", title="Injury",
                 desc="Loses to Sadika in M&eacute;rida on October 26. A triple nose fracture on that tour "
                      "keeps her out nearly two years."),
            dict(year="2018", title="Japan and a tryout",
                 desc="Tours Japan with Stardom in July and August. Attends a WWE tryout in Chile in December."),
            dict(year="2019", title="CMLL",
                 desc="Wins mixed tag gold with Ricky Marvin in February. Debuts in CMLL on August 9, its "
                      "first female South American wrestler."),
            dict(year="2023", title="CMLL double champion",
                 desc="Wins the first Occidente and CMLL World Women's Tag titles with Zeuxis. Wins the "
                      "CMLL World Women's title from La Catalina on September 29."),
            dict(year="2024", title="STRONG title, AEW and WWE",
                 desc="Wins the STRONG Women's title from Giulia on March 10. Loses it to Mercedes Moné "
                      "at Forbidden Door on June 30. Leaves CMLL and signs with WWE in July. Debuts on NXT "
                      "TV October 15."),
            dict(year="2025", title="NXT double champion and world champion",
                 desc="Wins the North American title on February 15 and the NXT Women's title on March 11. "
                      "Loses the NXT title to Jacy Jayne May 27. Wins the Evolution battle royal July 13, "
                      "the vacant Women's World title September 20, and the Crown Jewel title October 11."),
            dict(year="2026", title="Second reign and WarGames",
                 desc="Loses the title to Liv Morgan at WrestleMania 42 on April 18. Hurt in a backstage "
                      "attack April 27. Returns August 3. Wins the title back in Santiago September 12 and "
                      "loses it at Money in the Bank October 10. Wins women's WarGames November 28."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Opponents who shaped her record.",
        cards=[
            dict(name="Liv Morgan",
                 desc="Took the Women's World title from Vaquer at WrestleMania 42 and again at Money in "
                      "the Bank 2026. Vaquer beat her for it in Santiago in between."),
            dict(name="Raquel Rodriguez",
                 desc="Vaquer retained against her twice, including a Philly Street Fight in February "
                      "2026. Rodriguez interfered in the WrestleMania loss."),
            dict(name="Giulia",
                 desc="Vaquer took two titles from her: the STRONG Women's title in 2024 and the NXT "
                      "Women's title in 2025."),
            dict(name="Mercedes Moné",
                 desc="Beat Vaquer in the 2023 STRONG tournament and took the STRONG title from her at "
                      "Forbidden Door 2024."),
            dict(name="Jacy Jayne",
                 desc="Ended Vaquer's NXT title reign on May 27, 2025 with Fatal Influence's help. Vaquer "
                      "won women's WarGames over Jayne's team in 2026."),
            dict(name="Tessa Blanchard",
                 desc="Her CMLL feud from December 2023. Vaquer won their last match on July 9, 2024, and "
                      "they hugged."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="A short list. Only what was verified is here.",
        rows=[
            dict(when="2025", title="WWE 2K25", kind="Game",
                 desc="Playable as downloadable content."),
            dict(when="2026", title="WWE 2K26", kind="Game", desc="Appears again."),
            dict(when="2026", title="WWE Unreal, season 3", kind="TV",
                 desc="Talks about her time away after the April 2026 shoulder injury."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Firsts and records, stated the way the sources state them.",
        stats=[
            ("1st", "South American woman, WWE world title"),
            ("1st", "WWE world title change in South America"),
            ("No. 1", "PWI Women's 250, 2026"),
        ],
        rows=[
            dict(name="First Chilean and South American woman to win a WWE world title",
                 sub="Women's World Championship, Wrestlepalooza, September 20, 2025."),
            dict(name="First WWE world title change in South America",
                 sub="Santiago, Chile, September 12, 2026."),
            dict(name="NXT's first women's double champion",
                 sub="North American and NXT Women's titles at once, from March 11, 2025."),
            dict(name="First luchadora to hold both CMLL women's titles at once",
                 sub="World Women's and World Women's Tag, from September 29, 2023."),
            dict(name="First Chilean and South American woman to win a WWE title",
                 sub="NXT Women's North American Championship, February 15, 2025."),
            dict(name="PWI Women's 250",
                 sub="No. 1 in 2026. No. 84 in the 2023 PWI Tag Team 100 with Zeuxis."),
        ],
        footnote=("No career win-loss total is published. None was verified. Height and weight are "
                  "billed figures from Wikipedia. The WarGames 2026 result follows WWE.com; her "
                  "Wikipedia article gives the other team the win."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Stephanie_Vaquer"),
        dict(k="WWE.com", v="Survivor Series: WarGames 2026 results",
             href="https://www.wwe.com/shows/survivor-series-wargames/2026/results"),
        dict(k="POST Wrestling", v="Wins the title in Chile, September 12, 2026",
             href="https://www.postwrestling.com/2026/09/12/stephanie-vaquer-wins-wwe-womens-world-championship-at-live-event-in-chile/"),
        dict(k="Wrestling Inc", v="Money in the Bank 2026 results",
             href="https://www.wrestlinginc.com/2281848/wwe-money-in-the-bank-2026-results/"),
        dict(k="Bleacher Report", v="Morgan wins the title at Money in the Bank",
             href="https://bleacherreport.com/articles/25507253-liv-morgan-beats-stephanie-vaquer-becky-lynch-win-wwe-womens-world-title-money-bank"),
        dict(k="WWE.com", v="Raw, September 7, 2026", href="https://www.wwe.com/shows/raw/2026-09-07"),
        dict(k="Slam Wrestling", v="Raw results, August 24, 2026",
             href="https://slamwrestling.net/news/wwe-raw-results-august-24-2026/"),
        dict(k="Wrestling Inc", v="Philly Street Fight, February 2026",
             href="https://www.wrestlinginc.com/2091704/wwe-raw-stephanie-vaquer-survives-philly-street-fight-retains-womens-world-title-raquel-rodriguez"),
        dict(k="Wikipedia", v="NXT Women's North American Championship history",
             href="https://en.wikipedia.org/wiki/NXT_Women%27s_North_American_Championship"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Stephanie Vaquer the Women's World Champion?",
            a="Not as of November 30, 2026. Liv Morgan beat her for it in a triple threat with Becky Lynch "
              "at Money in the Bank on October 10, 2026, ending her second reign at 28 days.",
            q_ld="Is Stephanie Vaquer still Women's World Champion?",
            a_ld="No. Stephanie Vaquer lost the Women's World Championship to Liv Morgan at Money in the "
                 "Bank on October 10, 2026, after a 28-day second reign."),
        dict(
            q="How many times has Stephanie Vaquer been Women's World Champion?",
            a="Twice. She beat Iyo Sky for the vacant title on September 20, 2025 and held it 210 days. "
              "She won it again from Liv Morgan in Santiago, Chile on September 12, 2026.",
            q_ld="How many times has Stephanie Vaquer won the Women's World Championship?",
            a_ld="Stephanie Vaquer has won the WWE Women's World Championship twice, in September 2025 and "
                 "September 2026."),
        dict(
            q="Did Stephanie Vaquer win the title in Chile?",
            a="Yes. She beat Liv Morgan at a WWE live event in Santiago on September 12, 2026, with Becky "
              "Lynch as guest referee. It was the first WWE world title change in South America.",
            q_ld="Did Stephanie Vaquer win the Women's World Championship in Chile?",
            a_ld="Yes. Stephanie Vaquer beat Liv Morgan for the Women's World Championship at a WWE live "
                 "event in Santiago, Chile on September 12, 2026."),
        dict(
            q="Who did Stephanie Vaquer beat to win her first world title?",
            a="Iyo Sky, at Wrestlepalooza on September 20, 2025. The title was vacant. Vaquer had earned "
              "a shot by winning the Evolution battle royal, but the planned Clash in Paris match never "
              "happened.",
            q_ld="Who did Stephanie Vaquer beat for the Women's World Championship?",
            a_ld="Stephanie Vaquer beat Iyo Sky for the vacant Women's World Championship at WWE "
                 "Wrestlepalooza on September 20, 2025."),
        dict(
            q="Was Stephanie Vaquer a double champion in NXT?",
            a="Yes. She won the North American title on February 15, 2025 and the NXT Women's title from "
              "Giulia on March 11, 2025, the first woman in NXT to hold both. She gave up the North "
              "American title on April 1.",
            q_ld="Was Stephanie Vaquer the first women's double champion in NXT?",
            a_ld="Yes. Stephanie Vaquer held the NXT Women's North American and NXT Women's "
                 "Championships at the same time from March 11 to April 1, 2025, a first in NXT."),
        dict(
            q="Where is Stephanie Vaquer from?",
            a="San Fernando, Chile. She was born there on March 29, 1993, moved to Mexico at 19, and wrestled "
              "in Mexico for about eleven years.",
            q_ld="Where is Stephanie Vaquer from?",
            a_ld="Stephanie Vaquer is from San Fernando, Chile, where she was born on March 29, 1993."),
        dict(
            q="Did Stephanie Vaquer wrestle in CMLL and NJPW?",
            a="Yes. She was CMLL World Women's Champion and, with Zeuxis, the first CMLL World Women's Tag "
              "Team Champion. In 2024 she won the NJPW STRONG Women's title from Giulia and lost it to "
              "Mercedes Moné at Forbidden Door.",
            q_ld="What titles did Stephanie Vaquer hold before WWE?",
            a_ld="Before WWE, Stephanie Vaquer held the CMLL World Women's Championship, the CMLL World "
                 "Women's Tag Team Championship with Zeuxis and the NJPW STRONG Women's Championship."),
        dict(
            q="Who won women's WarGames at Survivor Series 2026?",
            a="Team Flair, according to WWE.com. Vaquer entered last and beat Jade Cargill with the "
              "Vaquer Inferno while Charlotte Flair held Cargill in the Figure-Four. Her Wikipedia "
              "article says the other team won; this page follows WWE.com.",
            q_ld="Did Stephanie Vaquer win WarGames at Survivor Series 2026?",
            a_ld="According to WWE.com, Stephanie Vaquer won the women's WarGames match for Team Flair at "
                 "Survivor Series on November 28, 2026 with the Vaquer Inferno on Jade Cargill."),
        dict(
            q="What are Stephanie Vaquer's finishers?",
            a="WWE results name the SVB, the Spiral Tap, the Devil's Kiss and the Vaquer Inferno.",
            q_ld="What are Stephanie Vaquer's finishing moves?",
            a_ld="Stephanie Vaquer's moves include the SVB, the Spiral Tap, the Devil's Kiss and the "
                 "Vaquer Inferno."),
        dict(
            q="What happened to Stephanie Vaquer in April 2026?",
            a="Liv Morgan, Raquel Rodriguez and Roxanne Perez attacked her backstage on April 27, 2026. She "
              "reportedly suffered a second-degree AC joint sprain in her shoulder and returned on Raw on "
              "August 3.",
            q_ld="Was Stephanie Vaquer injured in 2026?",
            a_ld="Stephanie Vaquer reportedly suffered a second-degree AC joint sprain after a backstage "
                 "attack on April 27, 2026 and returned to Raw on August 3, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Ana Stephanie Vaquer González"),
        dict(label="Born", value="March 29, 1993", sub="San Fernando, Chile &middot; age 33"),
        dict(label="Height", value="5&#8242;4&#8243;", sub="163 cm (billed)"),
        dict(label="Weight", value="110 lb", sub="50 kg (billed)"),
        dict(label="Debut", value="2009", sub="Chile"),
        dict(label="Trained", value="Ricky Marvin", sub="also &Uacute;ltimo Guerrero, Gran Apache, Villano IV"),
        dict(label="WWE signing", value="July 10, 2024"),
        dict(label="Finishers", value="SVB &middot; Devil's Kiss", sub="also Spiral Tap, Vaquer Inferno"),
        dict(label="Status", value="Raw", sub="two-time Women's World Champion"),
        dict(label="Also known as", value="Dark Angel"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1993-03-29",
    bornplace="San Fernando, Chile",
    nationality="Chile",
    height_cm=163,
    weight_kg=50,
    ld=dict(
        alternateName=["Ana Stephanie Vaquer Gonzalez", "Dark Angel"],
        award=["Women's World Championship (2 reigns)",
               "WWE Women's Crown Jewel Championship (2025)",
               "NXT Women's Championship (1 reign)",
               "NXT Women's North American Championship (1 reign)",
               "NJPW STRONG Women's Championship (1 reign)",
               "CMLL World Women's Championship (1 reign)",
               "CMLL World Women's Tag Team Championship (1 reign, inaugural, with Zeuxis)",
               "PWI Women's 250 No. 1 (2026)"],
        knowsAbout=["Professional wrestling", "Lucha libre", "WWE", "CMLL", "NJPW", "NXT"],
        description="Stephanie Vaquer is a Chilean professional wrestler signed to WWE. She is a "
                    "two-time Women's World Champion, a former NXT Women's and NXT Women's North "
                    "American Champion, and a former CMLL World Women's and NJPW STRONG Women's Champion.",
        sameAs=["https://en.wikipedia.org/wiki/Stephanie_Vaquer"],
    ),
)
