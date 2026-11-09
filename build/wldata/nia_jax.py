# -*- coding: utf-8 -*-
"""Nia Jax - dossier data.

Compiled November 9, 2026, FROM data/nia-jax.md (every claim is sourced there).
New page: there was no old Wrestle Lore page to harvest.

Status was searched, not recalled: as of 2026-11-09 she is an active SmackDown
wrestler. Her last confirmed result is a loss to WWE Women's Champion Chelsea
Green on the September 11, 2026 SmackDown (WWE.com results). She wrestled Giulia
on WWE Main Event on November 4, 2026; that result was not confirmed in an
opened source, so it is mentioned in prose and has no record row.

Sections and deliberate omissions:
  * No Signature section: no sourced star ratings exist for her matches.
  * No walk-out theme band: no entrance-theme credit was verified this pass.
  * Slot 5 is "factions": the two Women's Tag Team title teams plus the family
    card. Neither team has a /tag-teams/ page, so no tag-team link.
  * Slot 10 is "feats": the Royal Rumble elimination record and related marks.
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total: none verified. record.total is the honest row count.
  * World-title count "2" follows WWE.com, which lists her as "WWE Women's
    Champion (x2)", counting the 2018 Raw Women's reign and the 2024 reign.
  * The shared web-search budget ran out mid-pass. Two dates (the Queen of the
    Ring final, Bad Blood 2024) are flagged in the .md as not read in an opened
    article.
"""

ROWS = [
    # ---- NXT (2015-2016)
    dict(result="L", date="2015-05-07", promo="NXT", type="tag", landmark=True,
         event="NXT (as Zada)", opponent="Bayley & Carmella",
         stip="Tag, with Devin Taylor. First match", title=""),
    dict(result="W", date="2015-10-14", promo="NXT", landmark=True,
         event="NXT", opponent="Evie",
         stip="Singles. NXT TV debut as Nia Jax", title=""),
    dict(result="L", date="2015-12-16", promo="NXT", landmark=True,
         event="NXT TakeOver: London", opponent="Bayley",
         stip="Singles", title="NXT Women's Championship"),
    dict(result="W", date="2016-05-25", promo="NXT", type="tag",
         event="NXT", opponent="Triple threat field",
         stip="Triple threat. Number one contendership", title=""),
    dict(result="L", date="2016-06-08", promo="NXT",
         event="NXT TakeOver: The End", opponent="Asuka",
         stip="Singles", title="NXT Women's Championship"),
    dict(result="L", date="2016-12-28", promo="NXT",
         event="NXT", opponent="Asuka",
         stip="Singles. Last NXT match of her first run", title="NXT Women's Championship"),
    # ---- Raw, first run (2016-2021)
    dict(result="W", date="2017-01-29", promo="WWE",
         event="Royal Rumble (kickoff)", opponent="Sasha Banks",
         stip="Singles", title=""),
    dict(result="L", date="2018-02-25", promo="WWE",
         event="Elimination Chamber", opponent="Asuka",
         stip="Singles", title=""),
    dict(result="W", date="2018-04-08", promo="WWE", landmark=True,
         event="WrestleMania 34", opponent="Alexa Bliss",
         stip="Singles. First championship in WWE", title="Raw Women's Championship"),
    dict(result="W", date="2018-05-06", promo="WWE",
         event="Backlash", opponent="Alexa Bliss",
         stip="Singles. Retained", title="Raw Women's Championship"),
    dict(result="L", date="2018-06-17", promo="WWE", landmark=True,
         event="Money in the Bank", opponent="Alexa Bliss",
         stip="Money in the Bank cash-in. Ended a 70-day reign", title="Raw Women's Championship"),
    dict(result="L", date="2018-07-15", promo="WWE",
         event="Extreme Rules", opponent="Alexa Bliss",
         stip="Singles challenge", title="Raw Women's Championship"),
    dict(result="L", date="2019-01-27", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 2019 men's Rumble field",
         stip="Men's Royal Rumble, entered No. 29 in R-Truth's spot", title=""),
    dict(result="L", date="2019-02-17", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="The tag team Chamber field",
         stip="Tag team Elimination Chamber, with Tamina", title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2020-08-30", promo="WWE", type="tag", landmark=True,
         event="Payback", opponent="Bayley & Sasha Banks",
         stip="Tag, with Shayna Baszler", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2020-12-20", promo="WWE", type="tag",
         event="TLC", opponent="Asuka & Charlotte Flair",
         stip="Tag, with Shayna Baszler. Ended a 112-day reign", title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2021-01-31", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="Asuka & Charlotte Flair",
         stip="Tag, with Shayna Baszler. First two-time champions", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2021-05-14", promo="WWE", type="tag",
         event="SmackDown", opponent="Natalya & Tamina",
         stip="Tag, with Shayna Baszler. Ended a 103-day reign", title="WWE Women's Tag Team Championship"),
    # ---- Return (2023-present)
    dict(result="L", date="2023-11-04", promo="WWE", type="tag",
         event="Crown Jewel", opponent="Rhea Ripley, Zoey Stark, Shayna Baszler & Raquel Rodriguez",
         stip="Fatal five-way. Ripley retained", title="Women's World Championship"),
    dict(result="W", date="2024-01-01", promo="WWE",
         event="Day 1", opponent="Becky Lynch",
         stip="Singles", title=""),
    dict(result="L", date="2024-01-27", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2024 women's Rumble field",
         stip="Entered No. 19. Eight eliminations, matching the record", title=""),
    dict(result="L", date="2024-02-24", promo="WWE", landmark=True,
         event="Elimination Chamber: Perth", opponent="Rhea Ripley",
         stip="Singles challenge", title="Women's World Championship"),
    dict(result="W", date="2024-05-24", promo="WWE",
         event="SmackDown", opponent="Bianca Belair",
         stip="Queen of the Ring semifinal", title=""),
    dict(result="W", date="2024-05-25", promo="WWE", landmark=True,
         event="King and Queen of the Ring, Jeddah", opponent="Lyra Valkyria",
         stip="Tournament final", title="Queen of the Ring"),
    dict(result="W", date="2024-08-03", promo="WWE", landmark=True,
         event="SummerSlam, Cleveland", opponent="Bayley",
         stip="Singles. Tiffany Stratton involved", title="WWE Women's Championship"),
    dict(result="W", date="2024-08-30", promo="WWE",
         event="SmackDown", opponent="Michin",
         stip="Street Fight. Retained", title="WWE Women's Championship"),
    dict(result="W", date="2024-10-05", promo="WWE",
         event="Bad Blood", opponent="Bayley",
         stip="Singles. Retained", title="WWE Women's Championship"),
    dict(result="L", date="2024-11-02", promo="WWE",
         event="Crown Jewel, Riyadh", opponent="Liv Morgan",
         stip="Champion vs. champion", title="Women's Crown Jewel Championship"),
    dict(result="L", date="2025-01-03", promo="WWE", landmark=True,
         event="SmackDown", opponent="Tiffany Stratton",
         stip="Money in the Bank cash-in. Ended a 153-day reign", title="WWE Women's Championship"),
    dict(result="L", date="2025-01-25", promo="WWE",
         event="Saturday Night's Main Event", opponent="Rhea Ripley",
         stip="Singles challenge", title="Women's World Championship"),
    dict(result="L", date="2025-02-01", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 2025 women's Rumble field",
         stip="Entered No. 29. Record nine eliminations; third, eliminated by Charlotte Flair", title=""),
    dict(result="L", date="2025-03-01", promo="WWE", type="tag",
         event="Elimination Chamber, Toronto", opponent="Tiffany Stratton & Trish Stratus",
         stip="Tag, with Candice LeRae", title=""),
    dict(result="L", date="2025-05-16", promo="WWE",
         event="SmackDown", opponent="Tiffany Stratton",
         stip="Singles challenge", title="WWE Women's Championship"),
    dict(result="L", date="2025-06-27", promo="WWE",
         event="SmackDown", opponent="Tiffany Stratton",
         stip="Last Woman Standing", title="WWE Women's Championship"),
    dict(result="L", date="2026-01-31", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2026 women's Rumble field",
         stip="Entered No. 4, eliminated by Charlotte Flair", title=""),
    dict(result="W", date="2026-02-27", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Rhea Ripley & Iyo Sky",
         stip="Tag, with Lash Legend", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-04-18", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 42 Night 1", opponent="Brie Bella & Paige, Alexa Bliss & Charlotte Flair, Bayley & Lyra Valkyria",
         stip="Fatal four-way, with Lash Legend. Ended a 50-day reign", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-05-01", promo="WWE", type="tag",
         event="SmackDown", opponent="Brie Bella & Paige",
         stip="Tag, with Lash Legend", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-05-23", promo="WWE", type="tag",
         event="Saturday Night's Main Event, Fort Wayne", opponent="Brie Bella & Paige",
         stip="Tag, with Lash Legend. Paige pinned Jax", title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2026-08-28", promo="WWE", type="tag",
         event="SmackDown", opponent="Tiffany Stratton & Chelsea Green",
         stip="Tag, with Lash Legend. Jax won with an inside cradle", title=""),
    dict(result="L", date="2026-09-11", promo="WWE", landmark=True,
         event="SmackDown", opponent="Chelsea Green",
         stip="Singles challenge. Most recent confirmed result", title="WWE Women's Championship"),
]

DATA = dict(
    slug="nia-jax",
    name="Nia Jax",
    realname="Savelina Fanene",
    epithet="The Irresistible Force",
    hook="Record, Titles & Rumble Feats",
    art="nia-jax",

    meta_desc=("Nia Jax: Raw Women's Champion at WrestleMania 34, 2024 Queen of the Ring, WWE "
               "Women's Champion, three-time Women's Tag Team Champion and the record holder for "
               "eliminations in a women's Royal Rumble. Full sourced record."),
    og_desc=("The Irresistible Force: WrestleMania 34 champion, Queen of the Ring 2024, WWE "
             "Women's Champion, and nine eliminations in one Rumble."),
    tw_desc="Nia Jax: 2 WWE Women's title reigns, 3 tag reigns, Queen of the Ring 2024. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2015",
    height_imp="6&#8242;0&#8243;",
    weight_lb="272",
    world_titles="2",
    vitals_tagline="The Irresistible Force",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE Superstar Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/nia-jax"),
        dict(ic="SD", title="SmackDown Results", sub="September 11, 2026", tag="Read",
             href="https://www.wwe.com/shows/smackdown/2026-09-11/results"),
        dict(ic="2K", title="WWE 2K", sub="Playable from WWE 2K17 to 2K26", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="WrestleMania 34 champion &middot; Queen of the Ring 2024 &middot; WWE Women's Champion &middot; 9 Rumble eliminations",
    hero_tag="Born in Sydney, Australia &middot; <em>billed from San Diego, California &middot; WWE "
             "2014&ndash;2021, 2023&ndash;present</em>",
    now_label="NOW",
    now_bold="WWE, SmackDown",
    now_tail=(" &middot; with Lash Legend as The Irresistible Forces through 2026; lost a WWE "
              "Women's Championship match to Chelsea Green on September 11 and wrestled Giulia "
              "on Main Event on November 4"),
    hstats=[
        dict(value="2",   x=True,  label="WWE Women's Title Reigns"),
        dict(value="3",   x=True,  label="Women's Tag Title Reigns"),
        dict(value="153", x=False, label="Day Reign, 2024&ndash;25"),
        dict(value="9",   x=False, label="Eliminations in One Rumble"),
    ],
    ghost_link="From a San Diego plus-size model to WrestleMania champion",
    vlabel="Est. 2015 &middot; Sydney, Australia",
    mono="NJ",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Nia Jax</b> is Savelina Fanene, born in Sydney on May 29, 1984 and raised in Honolulu "
        "and San Diego. She played college basketball at Palomar College, graduated from Cal State "
        "San Marcos in 2005, and worked as a plus-size model before WWE signed her in early 2014. "
        "Her family runs through the Maivia line. Wikipedia lists her as a second cousin once "
        'removed of <a href="/wrestlers/the-rock/">The Rock</a>, through her father\'s relation '
        "to Peter Maivia, and WWE.com simply calls her his cousin.",

        "She wrestled her first match on May 7, 2015, as Zada, and became Nia Jax that August. "
        "Her NXT TV debut came on October 14, 2015 against Evie. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">NXT Women&#39;s title matches, 2015&ndash;2016, against Bayley once and Asuka twice</span></span>'
        "Within two months she challenged Bayley for the NXT Women's Championship at TakeOver: "
        "London. She then challenged Asuka twice, at TakeOver: The End and on the December 28, "
        "2016 NXT. The Raw draft of July 19, 2016 had already called her up, and PWI named her "
        "Rookie of the Year for 2016.",

        "One point needs care: her two WWE Women's Championship reigns. The first was the Raw "
        "Women's Championship, won from Alexa Bliss at WrestleMania 34 on April 8, 2018. The "
        "second was the WWE Women's Championship on SmackDown, won from Bayley at SummerSlam on "
        "August 3, 2024. WWE.com counts both as reigns with one title and lists her as a two-time "
        "WWE Women's Champion. That is the count used on this page. Neither reign was the Women's "
        "World Championship, which she challenged Rhea Ripley for and never held.",

        "The 2018 reign lasted about 70 days. Bliss cashed in Money in the Bank on her on June "
        "17. Later that year Jax punched Becky Lynch and broke her nose, the best known entry in "
        "a long run of criticism of her as a stiff worker. She tore both ACLs in 2019 and came "
        "back on April 6, 2020. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">Women&#39;s Tag Team title reigns with Shayna Baszler, 2020&ndash;2021</span></span>'
        "Paired with Shayna Baszler, she won the WWE Women's Tag Team Championship at Payback on "
        "August 30, 2020, lost it at TLC, and won it back at the 2021 Royal Rumble. They were the "
        "first team to hold it twice. Baszler turned on her on September 20, 2021. WWE released "
        "her on November 4, 2021 after she asked for time off for her mental health.",

        "She came back for the 2023 Royal Rumble and returned full time on Raw on September 11, "
        "2023. Moved to SmackDown in the 2024 Draft, she won the 2024 Queen of the Ring tournament, "
        "beating Lyra Valkyria in the final in Jeddah, and took the WWE Women's Championship from "
        "Bayley at SummerSlam in Cleveland. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">153</span>'
        '<span class="pull-cap">days as WWE Women&#39;s Champion, August 3, 2024 to January 3, 2025</span></span>'
        "That reign lasted 153 days. It ended on January 3, 2025, when Tiffany Stratton, her "
        "former ally, cashed in Money in the Bank. Four weeks later Jax set the record for "
        "eliminations in a women's Royal Rumble with nine.",

        "In November 2025 she aligned with Lash Legend. As The Irresistible Forces they beat "
        "Rhea Ripley and Iyo Sky for the Women's Tag Team Championship on February 27, 2026. They "
        "lost it 50 days later in a fatal four-way at WrestleMania 42, won by Brie Bella and "
        "Paige. As of November 9, 2026 she is active on SmackDown. Chelsea Green beat her in a "
        "WWE Women's Championship match on September 11, 2026, and she wrestled Giulia on WWE "
        "Main Event on November 4.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["NXT", "WWE"],
        promo_labels={"NXT": "NXT", "WWE": "WWE main roster"},
        stats=[
            ("2&times;", "WWE Women's titles"),
            ("3&times;", "Women's tag titles"),
            ("153",      "Day reign, 2024&ndash;25"),
            ("2024",     "Queen of the Ring"),
            ("9",        "Rumble eliminations, 2025"),
            ("2026",     "Most recent result"),
        ],
        lead=("Every row here is sourced in the research file, from her first match as Zada in "
              "2015 to the September 11, 2026 SmackDown title match. It is a documented subset, "
              "not a career count, and no career win&ndash;loss total is printed because none was "
              "verified. Royal Rumble and Elimination Chamber appearances are filed as losses "
              "unless she won. The November 4, 2026 Main Event match with Giulia has no row "
              "because its result was not confirmed. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",   "WWE Women's title reigns"),
            ("3",   "Women's tag title reigns"),
            ("153", "Longest singles reign (days)"),
            ("1",   "Queen of the Ring"),
        ],
        lead=("Every title she has held came in WWE. WWE.com lists two WWE Women's Championship "
              "reigns, three Women's Tag Team Championship reigns and the 2024 Queen of the Ring."),
        rows=[
            dict(ic="W", name="WWE Women's Championship (Raw Women's Championship in 2018)", count="2",
                 sub="April 8, 2018, beat Alexa Bliss at WrestleMania 34 for the Raw Women's "
                     "Championship &middot; retained at Backlash &middot; lost to Bliss's Money in "
                     "the Bank cash-in on June 17, 2018, about 70 days &middot; August 3, 2024, beat "
                     "Bayley at SummerSlam in Cleveland &middot; retained against Michin and Bayley "
                     "&middot; <b>153 days</b>, lost to Tiffany Stratton's cash-in on January 3, "
                     "2025. WWE.com counts both as WWE Women's Championship reigns"),
            dict(ic="TT", name="WWE Women's Tag Team Championship", count="3",
                 sub="With Shayna Baszler: August 30, 2020, beat Bayley and Sasha Banks at Payback, "
                     "lost to Asuka and Charlotte Flair at TLC after 112 days &middot; January 31, "
                     "2021, regained at the Royal Rumble, lost to Natalya and Tamina on May 14 after "
                     "103 days &middot; with Lash Legend: February 27, 2026, beat Rhea Ripley and Iyo "
                     "Sky on SmackDown, lost in the WrestleMania 42 fatal four-way on April 18 after "
                     "50 days"),
            dict(ic="&#9733;", name="Queen of the Ring", count="1",
                 sub="2024 &middot; beat Naomi, Jade Cargill by disqualification, Bianca Belair and "
                     "Lyra Valkyria in the final at King and Queen of the Ring in Jeddah"),
            dict(ic="P", name="PWI Rookie of the Year", count="1",
                 sub="2016 &middot; also ranked No. 8 in the PWI Female 100 in 2018 and No. 24 in "
                     "the PWI Female 250 in 2024"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Two championship teams and one famous family.",
        cards=[
            dict(era="WWE &middot; 2020&ndash;2021",
                 name="Nia Jax & Shayna Baszler",
                 members="Nia Jax, Shayna Baszler",
                 desc="Two reigns as WWE Women's Tag Team Champions, 112 and 103 days. They were "
                      "the first team to hold the title twice. Baszler attacked Jax on September "
                      "20, 2021 to end it."),
            dict(era="WWE &middot; 2025&ndash;2026",
                 name="The Irresistible Forces",
                 members="Nia Jax, Lash Legend",
                 desc="Aligned on SmackDown on November 7, 2025. They beat Rhea Ripley and Iyo Sky "
                      "for the tag titles on February 27, 2026, lost them at WrestleMania 42, and "
                      "were still teaming against Tiffany Stratton and Chelsea Green in August 2026."),
            dict(era="Family",
                 name="The Maivia line",
                 members="Peter Maivia, The Rock, Nia Jax",
                 desc="Wikipedia ties her to The Rock as a second cousin once removed, through her "
                      "father's relation to Peter Maivia. WWE.com calls her The Rock's cousin."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name since 2015. The role around it changed four times.",
        cards=[
            dict(mono="ZA", era="NXT &middot; 2015", name="Zada",
                 desc="Her first ring name, used in her first match on May 7, 2015. Wikipedia also "
                      "lists Lina as an early name."),
            dict(mono="IF", era="NXT and Raw &middot; 2015&ndash;2021", name="The Irresistible Force",
                 desc="The power wrestler who beat Alexa Bliss at WrestleMania 34 and then won tag "
                      "gold twice with Shayna Baszler."),
            dict(mono="QR", era="Raw and SmackDown &middot; 2023&ndash;2025", name="The returning champion",
                 desc="Back full time in September 2023 as a heel. Queen of the Ring, WWE Women's "
                      "Champion, and the Royal Rumble elimination record holder."),
            dict(mono="FO", era="SmackDown &middot; 2025&ndash;2026", name="The Irresistible Forces",
                 desc="The nickname turned into a team name with Lash Legend, and a third Women's "
                      "Tag Team title in February 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Basketball, modeling, NXT, Raw, a release, and a second run on SmackDown.",
        rows=[
            dict(year="2005", title="College",
                 desc="Plays basketball at Palomar College and graduates from Cal State San Marcos."),
            dict(year="2014", title="Signs with WWE",
                 desc="Signs early in the year and reports to the Performance Center. On August 2 she "
                      "and Ata Maivia-Johnson are hit by a drunk driver in Clermont, Florida."),
            dict(year="2015", title="NXT debut",
                 desc="First match as Zada on May 7, renamed Nia Jax in August, NXT TV debut on "
                      "October 14, and a title match with Bayley at TakeOver: London on December 16."),
            dict(year="2016", title="Asuka, then the Raw draft",
                 desc="Challenges Asuka at TakeOver: The End on June 8, is drafted to Raw on July 19, "
                      "and loses her last NXT title match to Asuka on December 28."),
            dict(year="2017", title="Raw and Total Divas",
                 desc="Beats Sasha Banks at the Royal Rumble and joins the Total Divas cast in July."),
            dict(year="2018", title="WrestleMania 34 champion",
                 desc="Enters the first women's Royal Rumble, beats Alexa Bliss for the Raw Women's "
                      "title on April 8, and loses it to Bliss's cash-in on June 17."),
            dict(year="2019", title="Men's Rumble, then surgery",
                 desc="Enters the men's Royal Rumble at No. 29 and has surgery on both knees after "
                      "WrestleMania 35."),
            dict(year="2020", title="Tag champion",
                 desc="Returns April 6 and wins the Women's Tag Team title with Shayna Baszler at "
                      "Payback on August 30."),
            dict(year="2021", title="Second tag reign, then released",
                 desc="Regains the tag title at the Royal Rumble, loses it May 14, and is released on "
                      "November 4."),
            dict(year="2023", title="Return",
                 desc="Enters the Royal Rumble as No. 30 and returns full time on Raw on September 11."),
            dict(year="2024", title="Queen of the Ring and champion",
                 desc="Beats Becky Lynch at Day 1, wins Queen of the Ring in Jeddah, and beats Bayley "
                      "for the WWE Women's Championship at SummerSlam on August 3."),
            dict(year="2025", title="Rumble record",
                 desc="Loses the title to Tiffany Stratton's cash-in on January 3, sets the women's "
                      "Rumble record with nine eliminations on February 1, and aligns with Lash "
                      "Legend in November."),
            dict(year="2026", title="Third tag title",
                 desc="Wins the tag title with Legend on February 27, loses it at WrestleMania 42, "
                      "and challenges Chelsea Green for the WWE Women's title on September 11."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents her record keeps returning to.",
        cards=[
            dict(name="Alexa Bliss",
                 desc="Four matches in 2018. Jax won the Raw Women's title from her at WrestleMania "
                      "34 and kept it at Backlash. Bliss cashed in on her at Money in the Bank and "
                      "beat her again at Extreme Rules."),
            dict(name="Tiffany Stratton",
                 desc="Ally turned rival. Stratton was involved in the 2024 SummerSlam title win, "
                      "cashed in on Jax on January 3, 2025, and beat her in May and in a Last Woman "
                      "Standing match on June 27, 2025."),
            dict(name="Bayley",
                 desc="Bayley beat her at TakeOver: London in 2015. Jax took Bayley's WWE Women's "
                      "title at SummerSlam 2024 and beat her again at Bad Blood."),
            dict(name="Asuka",
                 desc="Asuka beat her twice for the NXT title in 2016 and again in 2018. They traded "
                      "the tag titles in 2020 and 2021, with Asuka partnered with Charlotte Flair."),
            dict(name="Rhea Ripley",
                 desc="Ripley beat her at Crown Jewel 2023, Elimination Chamber 2024 and Saturday "
                      "Night's Main Event in 2025. Jax and Lash Legend took the tag titles from "
                      "Ripley and Iyo Sky in 2026."),
            dict(name="Becky Lynch",
                 desc="Jax's punch in November 2018 broke Lynch's nose and concussed her. Jax beat "
                      "her at Day 1 in 2024."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Reality television and ten years of video games.",
        rows=[
            dict(when="2017&ndash;19", title="Total Divas", kind="TV",
                 desc="Cast member from the seventh season, 32 episodes."),
            dict(when="2017", title="Magneto Dayo song", kind="Music",
                 desc="The rapper released a song about her in August 2017."),
            dict(when="2020", title="Fight Like a Girl", kind="TV",
                 desc="One episode."),
            dict(when="2016&ndash;", title="WWE 2K", kind="Game",
                 desc="Playable from WWE 2K17 through WWE 2K26."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The marks, with the counting rules that make them true.",
        stats=[
            ("9", "Eliminations, 2025 Rumble"),
            ("6", "Royal Rumble entries"),
            ("3", "Women's tag reigns"),
        ],
        rows=[
            dict(name="Nine eliminations in the 2025 women's Royal Rumble, the record",
                 sub="February 1, 2025, from entry No. 29. She finished third, eliminated by "
                     "Charlotte Flair. A year earlier she had matched the old record of eight."),
            dict(name="A woman in the men's Royal Rumble",
                 sub="January 27, 2019. She took R-Truth's spot at No. 29 and was eliminated by Rey "
                     "Mysterio, Randy Orton and Dolph Ziggler."),
            dict(name="First two-time WWE Women's Tag Team Champions",
                 sub="With Shayna Baszler, by regaining the title at the Royal Rumble on January 31, "
                     "2021. She added a third reign with Lash Legend in 2026."),
            dict(name="Queen of the Ring, 2024",
                 sub="Four wins in the tournament, ending with Lyra Valkyria in the final in Jeddah."),
            dict(name="Her first championship came at WrestleMania",
                 sub="WrestleMania 34, April 8, 2018, against Alexa Bliss for the Raw Women's title."),
            dict(name="PWI Rookie of the Year, 2016",
                 sub="Awarded for her NXT year, before she reached the main roster."),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Nia_Jax"),
        dict(k="WWE.com", v="Superstar profile", href="https://www.wwe.com/superstars/nia-jax"),
        dict(k="WWE.com", v="SmackDown results, September 11, 2026",
             href="https://www.wwe.com/shows/smackdown/2026-09-11/results"),
        dict(k="Fightful", v="SummerSlam 2024: Jax beats Bayley",
             href="https://www.fightful.com/wrestling/nia-jax-beats-bayley-captures-wwe-women-s-title-wwe-summerslam-2024"),
        dict(k="Fightful", v="Jax and Legend win the tag titles, February 27, 2026",
             href="https://www.fightful.com/wrestling/nia-jax-lash-legend-win-wwe-womens-tag-team-titles-on-2-27-wwe-smackdown/"),
        dict(k="Wrestling Inc", v="Baszler and Jax win the tag titles, Payback 2020",
             href="https://www.wrestlinginc.com/news/2020/08/shayna-baszler-and-nia-jax-win-the-wwe-women-tag-team-674207"),
        dict(k="Wrestling Inc", v="Queen of the Ring 2024, Jeddah",
             href="https://www.wrestlinginc.com/1589411/wwe-crowns-new-queen-of-the-ring-jeddah"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/nia-jax.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Nia Jax still wrestling in 2026?",
            a="Yes. As of November 9, 2026 she is active on SmackDown. Chelsea Green beat her in a "
              "WWE Women's Championship match on <b>September 11, 2026</b>, and she wrestled Giulia "
              "on WWE Main Event on November 4, 2026. Through 2026 she teamed with Lash Legend as "
              "The Irresistible Forces.",
            q_ld="Is Nia Jax still wrestling in 2026?",
            a_ld="Yes. As of November 9, 2026, Nia Jax is an active WWE wrestler on SmackDown. She "
                 "lost a WWE Women's Championship match to Chelsea Green on September 11, 2026 and "
                 "wrestled Giulia on WWE Main Event on November 4, 2026."),
        dict(
            q="Is Nia Jax related to The Rock?",
            a="Yes. Wikipedia lists her as Dwayne Johnson's <b>second cousin once removed</b>, "
              "through her father's relation to Johnson's grandfather Peter Maivia. WWE.com "
              "describes her as The Rock's cousin.",
            q_ld="Is Nia Jax related to The Rock?",
            a_ld="Yes. Nia Jax is a second cousin once removed of Dwayne \"The Rock\" Johnson, "
                 "through her father's relation to Johnson's grandfather Peter Maivia. WWE.com "
                 "describes her as The Rock's cousin."),
        dict(
            q="When did Nia Jax win her first championship?",
            a="At WrestleMania 34 on <b>April 8, 2018</b>, when she beat Alexa Bliss for the Raw "
              "Women's Championship. She held it about 70 days, until Bliss cashed in Money in the "
              "Bank on her on June 17, 2018.",
            q_ld="When did Nia Jax win her first championship?",
            a_ld="Nia Jax won her first championship at WrestleMania 34 on April 8, 2018, beating "
                 "Alexa Bliss for the Raw Women's Championship. Bliss won it back with a Money in "
                 "the Bank cash-in on June 17, 2018."),
        dict(
            q="How many times has Nia Jax been WWE Women's Champion?",
            a="Twice, by WWE.com's count. The first reign was the 2018 Raw Women's Championship. "
              "The second began when she beat Bayley at SummerSlam on August 3, 2024 and lasted "
              "<b>153 days</b>, until Tiffany Stratton cashed in on January 3, 2025.",
            q_ld="How many times has Nia Jax been WWE Women's Champion?",
            a_ld="WWE.com lists Nia Jax as a two-time WWE Women's Champion: the Raw Women's "
                 "Championship reign that began at WrestleMania 34 in 2018, and the reign that "
                 "began at SummerSlam on August 3, 2024 and ended after 153 days on January 3, 2025."),
        dict(
            q="Who did Nia Jax win the tag titles with?",
            a="Shayna Baszler twice and Lash Legend once. Jax and Baszler won at Payback 2020 and "
              "again at the 2021 Royal Rumble, the first team to hold the title twice. Jax and "
              "Legend, as The Irresistible Forces, beat Rhea Ripley and Iyo Sky on <b>February 27, "
              "2026</b> and lost at WrestleMania 42.",
            q_ld="Who did Nia Jax win the WWE Women's Tag Team Championship with?",
            a_ld="Nia Jax has won the WWE Women's Tag Team Championship three times: twice with "
                 "Shayna Baszler, in August 2020 and January 2021, and once with Lash Legend as The "
                 "Irresistible Forces on February 27, 2026."),
        dict(
            q="Why was Nia Jax released in 2021?",
            a="WWE released her on November 4, 2021. Per Wikipedia, she had asked for time off for "
              "her mental health. She came back for the 2023 Royal Rumble and returned full time on "
              "Raw on September 11, 2023.",
            q_ld="Why was Nia Jax released by WWE in 2021?",
            a_ld="WWE released Nia Jax on November 4, 2021, after she requested time off for her "
                 "mental health. She returned at the 2023 Royal Rumble and came back full time on "
                 "Raw on September 11, 2023."),
        dict(
            q="Did Nia Jax win Queen of the Ring?",
            a="Yes, in 2024. She beat Naomi, Jade Cargill by disqualification, Bianca Belair and "
              "Lyra Valkyria in the final at King and Queen of the Ring in Jeddah. She won the WWE "
              "Women's Championship at SummerSlam that August.",
            q_ld="Did Nia Jax win Queen of the Ring?",
            a_ld="Yes. Nia Jax won the 2024 Queen of the Ring tournament, beating Naomi, Jade "
                 "Cargill, Bianca Belair and, in the final in Jeddah, Lyra Valkyria."),
        dict(
            q="How many eliminations did Nia Jax get in the Royal Rumble?",
            a="<b>Nine</b> in the 2025 women's Royal Rumble, the record for that match. She entered "
              "at No. 29 and finished third. In 2024 she matched the previous record of eight.",
            q_ld="How many eliminations did Nia Jax have in the Royal Rumble?",
            a_ld="Nia Jax eliminated nine women in the 2025 Royal Rumble on February 1, 2025, a "
                 "record for the women's Rumble. In 2024 she had matched the earlier record of eight."),
        dict(
            q="Did Nia Jax wrestle in the men's Royal Rumble?",
            a="Yes. On January 27, 2019 she took R-Truth's spot at No. 29 in the men's Royal Rumble. "
              "Rey Mysterio, Randy Orton and Dolph Ziggler eliminated her.",
            q_ld="Did Nia Jax wrestle in the men's Royal Rumble?",
            a_ld="Yes. Nia Jax entered the men's Royal Rumble on January 27, 2019 at No. 29, taking "
                 "R-Truth's spot, and was eliminated by Rey Mysterio, Randy Orton and Dolph Ziggler."),
        dict(
            q="Where is Nia Jax from?",
            a="She was born in Sydney, Australia, on May 29, 1984, raised in Honolulu, and later "
              "lived in San Diego, which is where WWE bills her from.",
            q_ld="Where is Nia Jax from?",
            a_ld="Nia Jax was born in Sydney, Australia on May 29, 1984, raised in Honolulu, Hawaii, "
                 "and later lived in San Diego, California, her billed hometown."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Savelina Fanene"),
        dict(label="Born", value="May 29, 1984", sub="Sydney, Australia &middot; age 42"),
        dict(label="Billed from", value="San Diego, California", sub="WWE.com"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm &middot; WWE.com billing"),
        dict(label="Weight", value="272 lb", sub="123 kg &middot; Wikipedia billing"),
        dict(label="College", value="Cal State San Marcos", sub="Class of 2005 &middot; basketball at Palomar College"),
        dict(label="Family", value="The Rock", sub="second cousin once removed, per Wikipedia"),
        dict(label="Debut", value="May 7, 2015", sub="as Zada, NXT"),
        dict(label="Last result", value="September 11, 2026",
             sub="L to Chelsea Green, WWE Women's title, SmackDown"),
        dict(label="Finisher", value="Annihilator", sub="Banzai drop &middot; also legdrop, Samoan drop"),
        dict(label="Also known as", value="Zada &middot; The Irresistible Force"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1984-05-29",
    bornplace="Sydney, New South Wales, Australia",
    nationality="Australia",
    alumni="California State University San Marcos",
    height_cm=183,
    weight_kg=123,
    ld=dict(
        alternateName=["Savelina Fanene", "Zada", "Lina", "The Irresistible Force"],
        award=["WWE Women's Championship (2 reigns per WWE.com, 2018 as Raw Women's Championship and 2024-2025)",
               "WWE Women's Tag Team Championship (3 reigns: 2 with Shayna Baszler, 1 with Lash Legend)",
               "Queen of the Ring (2024)",
               "PWI Rookie of the Year (2016)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT"],
        description="Nia Jax is an Australian-born professional wrestler signed to WWE. "
                    "She won the Raw Women's Championship at WrestleMania 34 in 2018, the 2024 "
                    "Queen of the Ring tournament and the WWE Women's Championship at SummerSlam "
                    "2024, and has held the WWE Women's Tag Team Championship three times. She "
                    "holds the record of nine eliminations in a women's Royal Rumble.",
        sameAs=["https://en.wikipedia.org/wiki/Nia_Jax",
                "https://www.wwe.com/superstars/nia-jax"],
    ),
)
