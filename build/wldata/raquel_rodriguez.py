# -*- coding: utf-8 -*-
"""Raquel Rodriguez - dossier data.

Note: "&#86;ictoria" (an entity for V) keeps the auto-linker from tying her real name
to /wrestlers/victoria/ (a different wrestler). Mike may prefer a _PROTECT entry.

Compiled November 16, 2026, from data/raquel-rodriguez.md (every fact there carries
a URL). New page, nothing harvested. She is the reigning WWE Women's Intercontinental
Champion (won July 27, 2026) and was booked to defend against Iyo Sky on the
November 16, 2026 Raw, which had not aired at compile time. The "now" fields say so.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No star rating for any of her matches was verified.
  * No walk-out band. Her entrance theme was not verified in any opened source.
  * No social links, no video-game list. Neither was verified in an opened source.
  * Record rows left out (prose only): TakeOver: Portland 2020 (she was not in the
    match), New Year's Evil 2022 (third participant not named), Survivor Series
    WarGames 2024 (teams not named), December 15, 2025 DQ win over Stephanie Vaquer
    (year inferred), the 2018 Mae Young Classic (no date), the August 10, 2026 tag
    loss to Iyo Sky and Sol Ruca (URL not traced).
  * Reign count: six WWE Women's Tag reigns per Wikipedia. The Perez stretch could be
    read as a continuation of reign five; flagged in the .md and the titles row.
  * world_titles="0". She has challenged for world titles, never held one.
"""

ROWS = [
    # ---- NXT (as Victoria, Reina and Raquel González)
    dict(result="L", date="2017-01-20", promo="WWE", landmark=True, type="tag",
         event="NXT live event", opponent="12-woman battle royal field",
         stip="In-ring debut", title=""),
    dict(result="L", date="2017-08-28", promo="WWE",
         event="Mae Young Classic, first round", opponent="Nicole Savoy",
         stip="Aired date", title=""),
    dict(result="L", date="2020-10-28", promo="WWE",
         event="NXT Halloween Havoc", opponent="Rhea Ripley",
         stip="Singles", title=""),
    dict(result="W", date="2021-01-06", promo="WWE", landmark=True,
         event="NXT New Year's Evil", opponent="Rhea Ripley",
         stip="Last Woman Standing", title=""),
    dict(result="W", date="2021-02-14", promo="WWE", landmark=True, type="tag",
         event="NXT TakeOver: Vengeance Day", opponent="Ember Moon & Shotzi Blackheart",
         stip="With Dakota Kai, first Women's Dusty Rhodes Tag Team Classic final", title=""),
    dict(result="L", date="2021-03-10", promo="WWE", landmark=True, type="tag",
         event="NXT", opponent="Ember Moon & Shotzi Blackheart",
         stip="With Dakota Kai; crowned the first champions that night, lost the titles the same night",
         title="NXT Women's Tag Team Championship"),
    dict(result="W", date="2021-04-07", promo="WWE", landmark=True,
         event="NXT TakeOver: Stand &amp; Deliver Night 1", opponent="Io Shirai",
         stip="Singles, ends Shirai's 304-day reign", title="NXT Women's Championship"),
    dict(result="W", date="2021-05-11", promo="WWE",
         event="NXT", opponent="Mercedes Martinez",
         stip="Title defense", title="NXT Women's Championship"),
    dict(result="W", date="2021-06-13", promo="WWE",
         event="NXT", opponent="Ember Moon",
         stip="Title defense", title="NXT Women's Championship"),
    dict(result="W", date="2021-08-22", promo="WWE",
         event="NXT", opponent="Dakota Kai",
         stip="Title defense against her tag partner", title="NXT Women's Championship"),
    dict(result="W", date="2021-09-28", promo="WWE",
         event="NXT", opponent="Franky Monet",
         stip="Title defense", title="NXT Women's Championship"),
    dict(result="L", date="2021-10-26", promo="WWE", landmark=True,
         event="NXT Halloween Havoc", opponent="Mandy Rose",
         stip="Trick or Street Fight; the 202-day reign ends", title="NXT Women's Championship"),
    dict(result="W", date="2022-04-02", promo="WWE", landmark=True, type="tag",
         event="NXT Stand &amp; Deliver Kickoff", opponent="Gigi Dolin & Jacy Jayne",
         stip="With Dakota Kai, second reign", title="NXT Women's Tag Team Championship"),
    dict(result="L", date="2022-04-05", promo="WWE", type="tag",
         event="NXT", opponent="Gigi Dolin & Jacy Jayne",
         stip="With Dakota Kai, Mandy Rose interferes; her last NXT appearance",
         title="NXT Women's Tag Team Championship"),
    # ---- Main roster, SmackDown then Raw
    dict(result="L", date="2022-05-13", promo="WWE",
         event="SmackDown", opponent="Ronda Rousey",
         stip="Open challenge", title="SmackDown Women's Championship"),
    dict(result="L", date="2022-07-02", promo="WWE", type="tag",
         event="Money in the Bank 2022", opponent="Ladder match field",
         stip="Women's Money in the Bank ladder match", title=""),
    dict(result="W", date="2022-08-29", promo="WWE", landmark=True, type="tag",
         event="Raw", opponent="Dakota Kai & Iyo Sky",
         stip="With Aliyah, tournament final for the vacant titles", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2022-09-12", promo="WWE", type="tag",
         event="Raw", opponent="Dakota Kai & Iyo Sky",
         stip="With Aliyah, the 14-day reign ends", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2022-12-30", promo="WWE",
         event="SmackDown", opponent="Ronda Rousey",
         stip="Singles", title="SmackDown Women's Championship"),
    dict(result="L", date="2023-02-18", promo="WWE", type="tag",
         event="Elimination Chamber 2023", opponent="Elimination Chamber field",
         stip="For a Raw Women's title match at WrestleMania 39", title=""),
    dict(result="L", date="2023-04-02", promo="WWE", landmark=True, type="tag",
         event="WrestleMania 39 Night 2", opponent="Ronda Rousey & Shayna Baszler",
         stip="With Liv Morgan, Women's WrestleMania Showcase fatal four-way tag", title=""),
    dict(result="W", date="2023-04-10", promo="WWE", landmark=True, type="tag",
         event="Raw", opponent="Becky Lynch & Trish Stratus",
         stip="With Liv Morgan, first reign together", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2023-05-29", promo="WWE", type="tag",
         event="Raw", opponent="Ronda Rousey & Shayna Baszler",
         stip="With Shotzi, four-way for the titles vacated by Morgan's injury",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2023-07-01", promo="WWE", landmark=True, type="tag",
         event="Money in the Bank 2023, London", opponent="Ronda Rousey & Shayna Baszler",
         stip="With Liv Morgan; Baszler turns on Rousey", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2023-07-17", promo="WWE", type="tag",
         event="Raw", opponent="Sonya Deville & Chelsea Green",
         stip="With Liv Morgan, the 16-day reign ends", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2023-09-02", promo="WWE", landmark=True,
         event="Payback 2023", opponent="Rhea Ripley",
         stip="Singles", title="Women's World Championship"),
    dict(result="L", date="2023-09-11", promo="WWE",
         event="Raw", opponent="Rhea Ripley",
         stip="Rematch", title="Women's World Championship"),
    dict(result="L", date="2023-11-04", promo="WWE", type="tag",
         event="Crown Jewel 2023", opponent="Rhea Ripley, Nia Jax, Zoey Stark & Shayna Baszler",
         stip="Fatal five-way, Ripley retains", title="Women's World Championship"),
    dict(result="W", date="2024-02-19", promo="WWE", type="tag",
         event="Raw", opponent="Last Chance battle royal field",
         stip="Return after MCAS diagnosis, wins a Chamber spot", title=""),
    dict(result="L", date="2024-02-24", promo="WWE", type="tag",
         event="Elimination Chamber: Perth", opponent="Elimination Chamber field",
         stip="Eliminated by Bianca Belair", title=""),
    dict(result="L", date="2025-02-01", promo="WWE", type="tag",
         event="Royal Rumble 2025", opponent="Women's Royal Rumble field",
         stip="Eliminated by Nia Jax", title=""),
    dict(result="L", date="2025-02-17", promo="WWE",
         event="Raw", opponent="Roxanne Perez",
         stip="Elimination Chamber qualifier", title=""),
    dict(result="W", date="2025-02-24", promo="WWE", landmark=True, type="tag",
         event="Raw", opponent="Bianca Belair & Naomi",
         stip="With Liv Morgan, third reign together", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2025-03-24", promo="WWE",
         event="Raw", opponent="Lyra Valkyria",
         stip="Singles", title="WWE Women's Intercontinental Championship"),
    dict(result="L", date="2025-04-20", promo="WWE", landmark=True, type="tag",
         event="WrestleMania 41 Night 2", opponent="Becky Lynch & Lyra Valkyria",
         stip="With Liv Morgan, the 55-day reign ends", title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2025-04-21", promo="WWE", landmark=True, type="tag",
         event="Raw", opponent="Becky Lynch & Lyra Valkyria",
         stip="With Liv Morgan, regained the next night; Lynch turns on Valkyria",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2025-06-28", promo="WWE",
         event="Night of Champions 2025", opponent="Rhea Ripley",
         stip="Street fight", title=""),
    dict(result="W", date="2025-07-13", promo="WWE", type="tag",
         event="Evolution 2025", opponent="Four-way field incl. Charlotte Flair & Alexa Bliss",
         stip="With Roxanne Perez, title defense", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2025-08-02", promo="WWE", landmark=True, type="tag",
         event="SummerSlam 2025 Night 1", opponent="Charlotte Flair & Alexa Bliss",
         stip="With Roxanne Perez, the 33-day reign ends", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-02-02", promo="WWE", landmark=True,
         event="Raw, Philadelphia", opponent="Stephanie Vaquer",
         stip="Philly Street Fight", title="Women's World Championship"),
    dict(result="L", date="2026-02-28", promo="WWE", landmark=True, type="tag",
         event="Elimination Chamber 2026, Chicago", opponent="Elimination Chamber field",
         stip="Entered last, pinned Asuka and Kiana James at once; eliminated by Tiffany Stratton",
         title=""),
    dict(result="W", date="2026-06-05", promo="WWE", type="tag",
         event="SmackDown", opponent="Queen of the Ring four-way field",
         stip="Queen of the Ring, advances", title=""),
    dict(result="L", date="2026-06-15", promo="WWE",
         event="Raw", opponent="Iyo Sky",
         stip="Queen of the Ring semifinal", title=""),
    dict(result="L", date="2026-07-06", promo="WWE",
         event="Raw", opponent="Sol Ruca",
         stip="Singles; Iyo Sky neutralizes The Judgment Day", title="WWE Women's Intercontinental Championship"),
    dict(result="W", date="2026-07-27", promo="WWE", landmark=True,
         event="Raw", opponent="Sol Ruca",
         stip="Second-rope Tejana Bomb after Roxanne Perez interferes",
         title="WWE Women's Intercontinental Championship"),
    dict(result="W", date="2026-08-31", promo="WWE",
         event="Raw, Cleveland", opponent="Sol Ruca",
         stip="Title defense; Lyra Valkyria intercepts Ruca",
         title="WWE Women's Intercontinental Championship"),
    dict(result="L", date="2026-11-09", promo="WWE", type="tag",
         event="Raw", opponent="Iyo Sky & Becky Lynch",
         stip="With Roxanne Perez; Sky pins her and earns a title shot", title=""),
    dict(result="L", date="2026-11-16", promo="WWE", landmark=True,
         event="Raw", opponent="Iyo Sky",
         stip="Title loss after 112 days; Liv Morgan and Roxanne Perez interfere",
         title="WWE Women's Intercontinental Championship"),
]

DATA = dict(
    slug="raquel-rodriguez",
    name="Raquel Rodriguez",
    realname="&#86;ictoria Gonz&aacute;lez",
    epithet="Six-Time Women's Tag Champion",
    hook="Record & Titles",
    art="raquel-rodriguez",

    meta_desc=("Raquel Rodriguez, Raquel Gonz&aacute;lez in NXT: first NXT Women's Tag Team Champion "
               "with Dakota Kai, NXT Women's Champion, six WWE Women's Tag reigns with Aliyah, Liv "
               "Morgan and Roxanne Perez, and a 112-day Women's Intercontinental Champion in 2026."),
    og_desc=("Dusty Classic winner, first NXT Women's Tag champion, 202-day NXT Women's Champion, "
             "six WWE Women's Tag reigns, 2026 Women's IC Champion. Sourced record and titles."),
    tw_desc="Raquel Rodriguez: 6x WWE Women's Tag champ, first NXT Women's Tag champ, former Women's IC champ.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2013",
    height_imp="6&#8242;0&#8243;",
    weight_lb="177",
    world_titles="0",
    vitals_tagline="Rio Grande Valley, Texas",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="IC", title="Raquel Rodriguez wins the Women's IC title", sub="Raw, July 27, 2026",
             tag="Read", href="https://www.fightful.com/?p=318713"),
        dict(ic="NX", title="NXT Women's Tag title history", sub="The first champions, March 10, 2021",
             tag="Read", href="https://www.wwe.com/titlehistory/nxt-womens-tag-team-championship"),
        dict(ic="WW", title="WWE.com profile", sub="Superstar page",
             tag="Read", href="https://www.wwe.com/superstars/raquel-rodriguez"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Raquel_Rodriguez_(wrestler)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Reina Gonz&aacute;lez &middot; Raquel Gonz&aacute;lez &middot; Raquel Rodriguez",
    hero_tag="La Feria, Texas &middot; <em>NXT &middot; SmackDown &middot; Raw &middot; The Judgment Day &middot; 2013&ndash;present</em>",
    now_label="NOW",
    now_bold="Raw, The Judgment Day",
    now_tail=(" &middot; lost the Women's Intercontinental title to Iyo Sky on the November 16, "
              "2026 Raw after 112 days"),
    hstats=[
        dict(value="6",   x=True,  label="WWE Women's Tag reigns"),
        dict(value="1st", x=False, label="NXT Women's Tag champions"),
        dict(value="202", x=False, label="Day NXT Women's reign"),
        dict(value="4",   x=True,  label="Tag reigns with Liv Morgan"),
    ],
    ghost_link="From the Rio Grande Valley to six tag reigns and the Intercontinental title",
    vlabel="Est. 2013 &middot; Rio Grande Valley, TX",
    mono="RR",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Raquel Rodriguez</b> is a tag team champion before anything else. "
        "As Raquel Gonz&aacute;lez she won the first Women's Dusty Rhodes Tag Team Classic with Dakota "
        "Kai and, on March 10, 2021, became one of the first NXT Women's Tag Team Champions. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">6&times;</span>'
        '<span class="pull-cap">WWE Women&rsquo;s Tag Team Champion: once with Aliyah, four times with Liv Morgan, once with Roxanne Perez</span></span>'
        "On the main roster she won the WWE Women's Tag Team Championship six times. Four of those "
        "reigns came with Liv Morgan, the most for any one team. On July 27, 2026 she won her first "
        "singles title on the main roster, the Women's Intercontinental Championship.",

        "Two corrections to the common retelling. First, her name change in 2022 was not her first. "
        "She debuted in NXT under her real name, became Reina Gonz&aacute;lez that year and "
        "Raquel Gonz&aacute;lez in 2020. A WWE.com address that still reads &ldquo;reina-gonzalez&rdquo; "
        "is that 2017 name, not a new one. Second, her tag count depends on how you score 2025. "
        "When Morgan was hurt, Roxanne Perez took her place. Wikipedia counts that as a sixth reign; "
        "this page does too, and says so.",

        "She was born &#86;ictoria Gonz&aacute;lez on January 12, 1991, in La Feria, Texas. Her father, "
        "Rick Gonz&aacute;lez, wrestled as Desperado. She played college basketball, trained under "
        "George de la Isla in Austin in 2013, and signed with WWE on October 25, 2016. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">202</span>'
        '<span class="pull-cap">days as NXT Women&rsquo;s Champion, April 7 to October 26, 2021</span></span>'
        "She beat Rhea Ripley in a Last Woman Standing match in January 2021 and took the NXT "
        "Women's Championship from Io Shirai at TakeOver: Stand &amp; Deliver that April.",

        "She was called up to SmackDown in April 2022 under the Rodriguez name. A diagnosis of mast "
        "cell activation syndrome cost her early 2024. She came back at Bad Blood in October 2024 by "
        "attacking Ripley and joining The Judgment Day. In 2026 she lost a street fight to Stephanie "
        "Vaquer, pinned two women at once in the Elimination Chamber, and beat Sol Ruca for the "
        "Intercontinental title, which she held for 112 days until Iyo Sky beat her on Raw on November 16, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE"],
        promo_labels={"WWE": "WWE"},
        stats=[
            ("6&times;", "WWE Women's Tag"),
            ("2&times;", "NXT Women's Tag"),
            ("1&times;", "NXT Women's"),
            ("1&times;", "Women's IC"),
            ("2021",     "Dusty Classic"),
            ("2022",     "Tag tournament"),
        ],
        lead=("Forty-seven documented bouts. This is a highlight set, not a career count: every tag "
              "title change she was part of, her NXT title reign and defenses, world title "
              "challenges, and the 2026 Intercontinental run. Only bouts with a sourced date and "
              "opponent are listed. No career win-loss total is published because none was "
              "verified. Filter by match type, tap a column header to sort, and turn spoilers on to "
              "see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("6&times;", "WWE Women's Tag reigns"),
            ("227", "Days as WWE Women's Tag champ"),
            ("1st", "NXT Women's Tag champions"),
            ("112", "Days as IC champ, Nov. 16"),
        ],
        lead=("Every tag reign, partner by partner. Reign lengths are computed from sourced dates and "
              "match Wikipedia's table."),
        rows=[
            dict(ic="IC", name="WWE Women's Intercontinental Championship", count="1",
                 sub="Won from Sol Ruca on Raw, July 27, 2026 &middot; retained against Ruca on August "
                     "31 &middot; lost to Iyo Sky on Raw, November 16, 2026, "
                     "after 112 days"),
            dict(ic="T", name="WWE Women's Tag Team Championship", count="6",
                 sub="<b>With Aliyah</b>: August 29 &ndash; September 12, 2022, tournament final over "
                     "Dakota Kai and Iyo Sky, lost to them, 14 days &middot; <b>with Liv Morgan</b>: "
                     "April 10 &ndash; May 19, 2023, from Becky Lynch and Trish Stratus, vacated after "
                     "Morgan's injury, 39 days &middot; July 1 &ndash; 17, 2023, from Ronda Rousey and "
                     "Shayna Baszler, lost to Sonya Deville and Chelsea Green, 16 days &middot; "
                     "February 24 &ndash; April 20, 2025, from Bianca Belair and Naomi, lost to Becky "
                     "Lynch and Lyra Valkyria at WrestleMania 41, 55 days &middot; April 21 &ndash; "
                     "June 30, 2025, won back the next night, ended by Morgan's injury, 70 days "
                     "&middot; <b>with Roxanne Perez</b>: June 30 &ndash; August 2, 2025, lost to "
                     "Charlotte Flair and Alexa Bliss at SummerSlam, 33 days"),
            dict(ic="N", name="NXT Women's Championship", count="1",
                 sub="April 7 &ndash; October 26, 2021 (<b>202 days</b>) &middot; won from Io Shirai "
                     "at TakeOver: Stand &amp; Deliver &middot; four defenses &middot; lost to Mandy Rose "
                     "at Halloween Havoc"),
            dict(ic="NT", name="NXT Women's Tag Team Championship", count="2",
                 sub="Both with Dakota Kai &middot; March 10, 2021, the first champions, lost the same "
                     "night to Ember Moon and Shotzi Blackheart &middot; April 2 &ndash; 5, 2022, from "
                     "and to Gigi Dolin and Jacy Jayne"),
            dict(ic="D", name="Women's Dusty Rhodes Tag Team Classic", count="2021",
                 sub="Inaugural winners with Dakota Kai &middot; final over Ember Moon and Shotzi "
                     "Blackheart at TakeOver: Vengeance Day, February 14, 2021"),
            dict(ic="TT", name="WWE Women's Tag Team Championship Tournament", count="2022",
                 sub="With Aliyah &middot; final over Dakota Kai and Iyo Sky, Raw, August 29, 2022"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions &amp; Partners",
        lead="Four tag partners and the stable she has fought for since 2024.",
        cards=[
            dict(era="NXT &middot; 2020&ndash;2022",
                 name="Gonz&aacute;lez and Kai",
                 members="Raquel Gonz&aacute;lez, Dakota Kai",
                 desc="She debuted at TakeOver: Portland in February 2020 to help Kai. Together they "
                      "won the first Women's Dusty Classic and held the NXT Women's Tag Team "
                      "Championship twice, including the first reign."),
            dict(era="Raw &middot; 2022",
                 name="Rodriguez and Aliyah",
                 members="Raquel Rodriguez, Aliyah",
                 desc="Won the 2022 tournament for the vacant WWE Women's Tag titles on August 29, "
                      "2022 and lost them to Damage CTRL's Kai and Iyo Sky 14 days later."),
            dict(era="WWE &middot; 2023&ndash;2025",
                 name="Rodriguez and Liv Morgan",
                 members="Raquel Rodriguez, Liv Morgan",
                 desc="Four WWE Women's Tag Team reigns, 180 days in all, the most reigns for one "
                      "team. Two ended because Morgan was injured, not because they lost a fall."),
            dict(era="WWE &middot; 2024&ndash;present",
                 name="The Judgment Day",
                 members="Liv Morgan, Raquel Rodriguez, Roxanne Perez, Dominik Mysterio, JD McDonagh",
                 desc="She joined at Bad Blood on October 5, 2024 by attacking Rhea Ripley. Perez "
                      "replaced Morgan as her tag partner in June 2025. Judgment Day help decided "
                      "both her Women's IC title wins in 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four names in WWE, one wrestler: <b>&#86;ictoria</b>, <b>Reina</b> and <b>Raquel "
             "Gonz&aacute;lez</b> in NXT, <b>Raquel Rodriguez</b> since 2022.",
        cards=[
            dict(mono="VG", era="NXT &middot; 2017", name="&#86;ictoria Gonz&aacute;lez",
                 desc="Her real name, used for her NXT debut. Her first match was a live-event battle "
                      "royal on January 20, 2017."),
            dict(mono="RG", era="NXT &middot; 2017&ndash;2020", name="Reina Gonz&aacute;lez",
                 desc="The name for her first TV and Mae Young Classic appearances. She lost in the "
                      "first round of the tournament in 2017 and 2018."),
            dict(mono="RG", era="NXT &middot; 2020&ndash;2022", name="Raquel Gonz&aacute;lez",
                 desc="Introduced at TakeOver: Portland as Dakota Kai's enforcer. NXT Women's Champion "
                      "and a two-time NXT Women's Tag Team Champion under this name. ESPN lists her "
                      "nickname as La Reina de NXT."),
            dict(mono="RR", era="WWE &middot; 2022&ndash;present", name="Raquel Rodriguez",
                 desc="Given at the April 2022 call-up. She said she was fine with the change. A face "
                      "through 2024, then a Judgment Day heel. In 2026 promos she calls herself Big "
                      "Sexy."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From college basketball to six tag reigns and a singles title on Raw.",
        rows=[
            dict(year="2013", title="Training",
                 desc="Trains under George de la Isla at the Americas Academy of Pro Wrestling in Austin."),
            dict(year="2016", title="WWE contract",
                 desc="Wrestles her last independent match on June 3. Signs with WWE on October 25."),
            dict(year="2017", title="NXT debut",
                 desc="Debuts in a live-event battle royal on January 20 and on TV on May 3. Loses to "
                      "Nicole Savoy in the Mae Young Classic."),
            dict(year="2018", title="Second Mae Young Classic",
                 desc="Loses in the first round to Kacy Catanzaro."),
            dict(year="2020", title="Portland",
                 desc="Debuts as Raquel Gonz&aacute;lez at TakeOver: Portland on February 16 to help "
                      "Dakota Kai. Loses to Rhea Ripley at Halloween Havoc on October 28."),
            dict(year="2021", title="The first women's tag champions, then the title",
                 desc="Beats Ripley in a Last Woman Standing match on January 6. Wins the first "
                      "Women's Dusty Classic on February 14 and is crowned a first NXT Women's Tag "
                      "Team Champion on March 10. Takes the NXT Women's Championship from Io Shirai "
                      "on April 7 and loses it to Mandy Rose on October 26."),
            dict(year="2022", title="Call-up and first WWE tag reign",
                 desc="Wins the NXT tag titles with Kai again on April 2 and loses them April 5. "
                      "Debuts on SmackDown on April 8 as Raquel Rodriguez. Wins the Women's Tag "
                      "titles with Aliyah on August 29 and loses them September 12."),
            dict(year="2023", title="Liv Morgan",
                 desc="Wins the tag titles with Morgan on April 10; they are vacated May 19. Wins them "
                      "back at Money in the Bank on July 1 and loses them July 17. Drafted to Raw. "
                      "Loses three world title matches to Rhea Ripley."),
            dict(year="2024", title="MCAS and The Judgment Day",
                 desc="Reveals her mast cell activation syndrome diagnosis on January 1. Wins the Last "
                      "Chance battle royal on February 19. Leaves the active roster in March. Returns "
                      "at Bad Blood on October 5 and joins The Judgment Day."),
            dict(year="2025", title="Two more reigns with Morgan, one with Perez",
                 desc="Wins the tag titles with Morgan on February 24, loses them at WrestleMania 41 "
                      "on April 20 and wins them back April 21. Perez replaces the injured Morgan on "
                      "June 30. They lose to Charlotte Flair and Alexa Bliss at SummerSlam on August 2."),
            dict(year="2026", title="Intercontinental Champion",
                 desc="Loses a Philly Street Fight to Stephanie Vaquer on February 2. Pins Asuka and "
                      "Kiana James at once in the Elimination Chamber on February 28. Loses to Iyo Sky "
                      "in the Queen of the Ring semifinal on June 15. Beats Sol Ruca for the Women's "
                      "Intercontinental Championship on July 27."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Partners and opponents who shaped her record.",
        cards=[
            dict(name="Rhea Ripley",
                 desc="Split their NXT feud: a loss at Halloween Havoc 2020, a Last Woman Standing win "
                      "in January 2021. Lost three Women's World title matches to her in 2023 and a "
                      "street fight in 2025. Attacked her to join The Judgment Day in 2024."),
            dict(name="Iyo Sky",
                 desc="Rodriguez took the NXT title from her in 2021. Sky and Dakota Kai took the "
                      "tag titles from Rodriguez and Aliyah in 2022. Sky beat her in the 2026 Queen of "
                      "the Ring semifinal and challenges for the IC title on November 16, 2026."),
            dict(name="Dakota Kai",
                 desc="Her partner for both NXT Women's Tag reigns and the first Dusty Classic. "
                      "Rodriguez beat her in an NXT title defense in August 2021, and Kai's team ended "
                      "her first WWE tag reign in 2022."),
            dict(name="Liv Morgan",
                 desc="Her partner for four WWE Women's Tag reigns and her Judgment Day leader. Morgan "
                      "handed her the belt in the 2026 street fight with Stephanie Vaquer."),
            dict(name="Sol Ruca",
                 desc="Beat her for the Women's IC title on July 6, 2026. Rodriguez beat Ruca for it "
                      "on July 27 and again on August 31, both times with outside help."),
            dict(name="Mandy Rose",
                 desc="Ended her NXT Women's title reign at Halloween Havoc 2021 and cost her the NXT "
                      "tag titles in April 2022."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media",
        lead="A short list. Only what was verified is here.",
        rows=[
            dict(when="2017", title="Mae Young Classic", kind="TV",
                 desc="WWE Network tournament. Lost in the first round to Nicole Savoy."),
            dict(when="2018", title="Mae Young Classic", kind="TV",
                 desc="Lost in the first round to Kacy Catanzaro."),
            dict(when="2026", title="Wrestling Inc interview", kind="Interview",
                 desc="On why the Women's Intercontinental title means so much to her."),
            dict(when="2026", title="Fightful", kind="Interview",
                 desc="Called the photo of her bleeding after the title win symbolic of what it took "
                      "to get there."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Firsts and records, stated the way the sources state them.",
        stats=[
            ("6", "WWE Women's Tag reigns"),
            ("1st", "NXT Women's Tag champions"),
            ("2", "Pinned at once in a Chamber"),
        ],
        rows=[
            dict(name="First NXT Women's Tag Team Champions",
                 sub="With Dakota Kai, March 10, 2021, the night the titles were introduced."),
            dict(name="First Women's Dusty Rhodes Tag Team Classic winners",
                 sub="With Kai, February 14, 2021, over Ember Moon and Shotzi Blackheart."),
            dict(name="Most WWE Women's Tag Team reigns as one team",
                 sub="Four with Liv Morgan, 2023 to 2025, 180 days in all."),
            dict(name="Six WWE Women's Tag Team reigns",
                 sub="With Aliyah, Liv Morgan and Roxanne Perez, 227 days in all by date math."),
            dict(name="First double pin in a women's Elimination Chamber",
                 sub="Asuka and Kiana James at once, February 28, 2026."),
            dict(name="PWI Women's 150",
                 sub="No. 10 in 2021. No. 24 in the 2023 PWI Tag Team 100 with Morgan."),
        ],
        footnote=("No career win-loss total is published. None was verified. Height and weight are "
                  "billed figures from one 2023 profile. Reign lengths are computed from sourced start "
                  "and end dates. The sixth tag reign follows Wikipedia's count."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Raquel_Rodriguez_(wrestler)"),
        dict(k="ESPN", v="WWE profile, April 2023",
             href="https://africa.espn.com/wwe/story/_/id/36169554/wwe-profile-raquel-rodriguez"),
        dict(k="WWE.com", v="NXT Women's Tag Team Championship history",
             href="https://www.wwe.com/titlehistory/nxt-womens-tag-team-championship"),
        dict(k="Fightful", v="Wins the Women's IC title from Sol Ruca, July 27, 2026",
             href="https://www.fightful.com/?p=318713"),
        dict(k="Wrestling Inc", v="Retains against Sol Ruca, August 31, 2026",
             href="https://www.wrestlinginc.com/2248253/wwe-raw-raquel-rodriguez-sol-ruca-womens-intercontinental-title-ic-lyra-valkyria/"),
        dict(k="Wrestling Inc", v="Philly Street Fight with Stephanie Vaquer, February 2026",
             href="https://www.wrestlinginc.com/2091704/wwe-raw-stephanie-vaquer-survives-philly-street-fight-retains-womens-world-title-raquel-rodriguez"),
        dict(k="Fightful", v="Raw results, November 9, 2026",
             href="https://fightful.com/wrestling/wwe-raw-results-11-9-2026-cody-rhodes-bayley-vs-michin-judgment-day-more"),
        dict(k="F4W", v="Recognized as Women's Tag champions with Roxanne Perez, 2025",
             href="https://www.f4wonline.com/news/wwe/raquel-rodriguez-roxanne-perez-recognized-as-wwe-womens-tag-team-champions"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times has Raquel Rodriguez been WWE Women's Tag Team Champion?",
            a="Six, by Wikipedia's count. Once with Aliyah in 2022, four times with Liv Morgan from 2023 "
              "to 2025, and once with Roxanne Perez in 2025. Perez replaced the injured Morgan on June 30, "
              "2025, and that stretch is counted as its own reign.",
            q_ld="How many times has Raquel Rodriguez been WWE Women's Tag Team Champion?",
            a_ld="Raquel Rodriguez has been WWE Women's Tag Team Champion six times: once with Aliyah "
                 "(2022), four times with Liv Morgan (2023 to 2025) and once with Roxanne Perez (2025)."),
        dict(
            q="Who were Raquel Rodriguez's tag team partners?",
            a="Dakota Kai in NXT, then Aliyah, Liv Morgan and Roxanne Perez in WWE. She also teamed with "
              "Shotzi in a May 2023 four-way for the vacant titles and with Cora Jade in the 2022 Dusty "
              "Classic.",
            q_ld="Who has Raquel Rodriguez held tag team titles with?",
            a_ld="Raquel Rodriguez held the NXT Women's Tag Team Championship with Dakota Kai and the WWE "
                 "Women's Tag Team Championship with Aliyah, Liv Morgan and Roxanne Perez."),
        dict(
            q="Was Raquel Rodriguez the first NXT Women's Tag Team Champion?",
            a="Yes, with Dakota Kai. As the first Women's Dusty Classic winners they were named the first "
              "champions on March 10, 2021, and lost the titles that night to Ember Moon and Shotzi "
              "Blackheart. They won them again on April 2, 2022 and lost them April 5.",
            q_ld="Was Raquel Gonzalez the first NXT Women's Tag Team Champion?",
            a_ld="Yes. Raquel Gonzalez and Dakota Kai were the inaugural NXT Women's Tag Team Champions "
                 "on March 10, 2021, after winning the first Women's Dusty Rhodes Tag Team Classic."),
        dict(
            q="Is Raquel Rodriguez the same person as Raquel Gonz&aacute;lez?",
            a="Yes. She wrestled as Raquel Gonz&aacute;lez in NXT from 2020 and became Raquel Rodriguez "
              "at her April 2022 SmackDown call-up. Earlier she was &#86;ictoria and then Reina "
              "Gonz&aacute;lez. Her real name is &#86;ictoria Gonz&aacute;lez.",
            q_ld="Is Raquel Rodriguez the same wrestler as Raquel Gonzalez?",
            a_ld="Yes. Raquel Rodriguez wrestled in NXT as Raquel Gonzalez and, earlier, as Victoria and "
                 "Reina Gonzalez. WWE changed her name to Raquel Rodriguez in April 2022."),
        dict(
            q="Was Raquel Rodriguez NXT Women's Champion?",
            a="Yes, once. She beat Io Shirai at TakeOver: Stand &amp; Deliver on April 7, 2021 and held "
              "the title 202 days, until Mandy Rose beat her at Halloween Havoc on October 26, 2021.",
            q_ld="Was Raquel Gonzalez NXT Women's Champion?",
            a_ld="Yes. Raquel Gonzalez won the NXT Women's Championship from Io Shirai on April 7, 2021 and "
                 "held it for 202 days before losing to Mandy Rose on October 26, 2021."),
        dict(
            q="Is Raquel Rodriguez still the Women's Intercontinental Champion?",
            a="No. She beat Sol Ruca for it on Raw on July 27, 2026, retained against Ruca on August 31, "
              "and lost it to Iyo Sky on the November 16, 2026 Raw after 112 days.",
            q_ld="Is Raquel Rodriguez still the WWE Women's Intercontinental Champion?",
            a_ld="No. Raquel Rodriguez held the WWE Women's Intercontinental Championship from July 27, "
                 "2026 until Iyo Sky beat her on Raw on November 16, 2026, a reign of 112 days."),
        dict(
            q="When did Raquel Rodriguez join The Judgment Day?",
            a="At Bad Blood on October 5, 2024, when she returned and attacked Rhea Ripley. Liv Morgan "
              "and Roxanne Perez have been her partners in the group.",
            q_ld="When did Raquel Rodriguez join The Judgment Day?",
            a_ld="Raquel Rodriguez joined The Judgment Day at WWE Bad Blood on October 5, 2024, returning "
                 "from a medical absence to attack Rhea Ripley."),
        dict(
            q="What illness does Raquel Rodriguez have?",
            a="Mast cell activation syndrome, or MCAS. She disclosed it on January 1, 2024 and missed "
              "about two months. WWE took her off the active roster again that March before her October "
              "return.",
            q_ld="What health condition does Raquel Rodriguez have?",
            a_ld="Raquel Rodriguez disclosed in January 2024 that she has mast cell activation syndrome "
                 "(MCAS), which kept her out of action for parts of that year."),
        dict(
            q="What is Raquel Rodriguez's finisher?",
            a="The Tejana Bomb, a powerbomb. She won the Women's IC title with one from the second rope.",
            q_ld="What is Raquel Rodriguez's finishing move?",
            a_ld="Raquel Rodriguez's finishing move is the Tejana Bomb, a powerbomb."),
        dict(
            q="How tall is Raquel Rodriguez?",
            a="She is billed at 6 feet and 177 pounds. She was born January 12, 1991, in La Feria, Texas.",
            q_ld="How tall is Raquel Rodriguez?",
            a_ld="Raquel Rodriguez is billed at 6 ft 0 in (183 cm) and 177 lb. She was born on January 12, "
                 "1991 in La Feria, Texas."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="&#86;ictoria Gonz&aacute;lez"),
        dict(label="Born", value="January 12, 1991", sub="La Feria, Texas &middot; age 35"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm (billed)"),
        dict(label="Weight", value="177 lb", sub="80 kg (billed)"),
        dict(label="Trained", value="2013", sub="George de la Isla, Austin"),
        dict(label="WWE signing", value="October 25, 2016"),
        dict(label="Finisher", value="Tejana Bomb"),
        dict(label="Father", value="Rick Gonz&aacute;lez", sub="wrestled as Desperado"),
        dict(label="Status", value="Women's IC Champion", sub="Raw &middot; The Judgment Day"),
        dict(label="Also known as", value="Raquel Gonz&aacute;lez &middot; Reina Gonz&aacute;lez"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1991-01-12",
    bornplace="La Feria, Texas, United States",
    nationality="United States",
    height_cm=183,
    weight_kg=80,
    ld=dict(
        alternateName=["Victoria Gonzalez", "Reina Gonzalez", "Raquel Gonzalez"],
        award=["WWE Women's Intercontinental Championship (1 reign, current as of November 2026)",
               "WWE Women's Tag Team Championship (6 reigns: Aliyah, Liv Morgan x4, Roxanne Perez)",
               "NXT Women's Championship (1 reign)",
               "NXT Women's Tag Team Championship (2 reigns, inaugural champions, with Dakota Kai)",
               "Women's Dusty Rhodes Tag Team Classic winner (2021, inaugural)",
               "WWE Women's Tag Team Championship Tournament winner (2022, with Aliyah)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT", "The Judgment Day",
                    "Women's tag team wrestling"],
        description="Raquel Rodriguez, born Victoria Gonzalez and known in NXT as Raquel Gonzalez, is "
                    "an American professional wrestler. She was an inaugural NXT Women's Tag Team "
                    "Champion with Dakota Kai, NXT Women's Champion, a six-time WWE Women's Tag Team "
                    "Champion and, from July 2026, the WWE Women's Intercontinental Champion.",
        sameAs=["https://en.wikipedia.org/wiki/Raquel_Rodriguez_(wrestler)"],
    ),
)
