# -*- coding: utf-8 -*-
"""Lyra Valkyria - dossier data.

Compiled November 9, 2026, FROM data/lyra-valkyria.md (every claim is sourced
there). New page: no earlier Wrestle Lore page existed, so nothing was harvested.
Status was searched, not recalled: as of 2026-11-09 she is an active heel on Raw
with no title. Her latest match found is the October 26, 2026 No Disqualification
loss to Bayley in Fresno; she is not in the November 2, 2026 Raw results.

Sections and deliberate omissions:
  * No Signature section: no sourced star ratings exist for her matches.
  * No walk-out theme band: the only source for her themes ("Sanctified" by def
    rebel since July 18, 2026; "Triumph" before it) is a fan database (The
    SmackDown Hotel). Mentioned in the tape with that flag, not given a band.
  * No pulse section: no posts were verified this pass.
  * Slot 5 is "before": the Irish and European independent years carry four
    championships and the WWE run has no named faction. The Bayley partnership is
    covered under rivalries and personas.
  * No career win-loss total: none verified. record.total is the honest row count.
  * The 2024 Money in the Bank qualifier win (June 24, 2024) rests on a Fightful
    headline only, so it is in the timeline but not in the rows.
  * The web budget ran out mid-pass. Nothing was checked for her between October
    27 and November 9, 2026 beyond the November 2 Raw results.
"""

# ----------------------------------------------------------------- record rows
RC = "Ra\u00adven Creed"

ROWS = [
    # ---- Independents (Ireland, Northern Ireland, England)
    dict(result="W", date="2018-08-10", promo="IND", landmark=True,
         event="Fight Factory Pro Wrestling, Dublin", opponent="Jordan Devlin",
         stip="Singles. Her first championship, won from a man",
         title="Irish Junior Heavyweight Championship"),
    dict(result="W", date="2018-09-02", promo="IND",
         event="Pro Wrestling Ulster", opponent="La Roux",
         stip="Singles, as Lady Valkyrie. Held until PWU closed in February 2019",
         title="PWU Women's Championship"),
    dict(result="W", date="2019-05-26", promo="IND", landmark=True,
         event="OTT, Dublin", opponent=RC, opponent_html=True,
         stip="Singles", title="OTT Women's Championship"),
    # RC carries a soft hyphen (U+00AD, invisible) inside "Raven" so the
    # generator's first-mention linker does not turn "Raven Creed" into a link to
    # /wrestlers/raven/, a different wrestler. Proper fix: a PAGE_NOLINK entry in
    # build_dossier.py ({"lyra-valkyria": {"/wrestlers/raven/"}}), owned by Mike.
    dict(result="L", date="2019-10-26", promo="IND",
         event="OTT, Dublin", opponent="Katey Harvey",
         stip="Singles. Lost to one of her own trainers", title="OTT Women's Championship"),
    dict(result="L", date="2019-11-03", promo="IND",
         event="Fight Factory Pro Wrestling, Dublin", opponent="LJ Cleary",
         stip="Singles", title="Irish Junior Heavyweight Championship"),
    dict(result="L", date="2019-12-14", promo="IND", type="tag",
         event="Pro-Wrestling: EVE", opponent="Gisele Shaw & Sammii Jayne",
         stip="Tag, with Debbie Keitel as The Woke Queens", title="EVE Tag Team Championship"),

    # ---- WWE: NXT UK, NXT, Raw
    dict(result="W", date="2020-02-13", promo="WWE", landmark=True,
         event="NXT UK", opponent="Amale",
         stip="Singles. Debut as Aoife Valkyrie, the start of a 14-month unbeaten run", title=""),
    dict(result="W", date="2020-09-17", promo="WWE",
         event="NXT UK", opponent="Isla Dawn",
         stip="Singles. Return to TV after the pandemic break", title=""),
    dict(result="L", date="2021-04-29", promo="WWE", landmark=True,
         event="NXT UK", opponent="Meiko Satomura",
         stip="Singles. The unbeaten run ends", title=""),
    dict(result="W", date="2022-12-13", promo="WWE",
         event="NXT", opponent="Amari Miller",
         stip="Singles. NXT debut as Lyra Valkyria, a year after a torn ACL", title=""),
    dict(result="L", date="2023-04-01", promo="WWE", type="tag",
         event="NXT Stand & Deliver", opponent="Indi Hartwell and the ladder field",
         stip="Ladder match. Hartwell won", title="NXT Women's Championship"),
    dict(result="L", date="2023-05-28", promo="WWE",
         event="NXT Battleground", opponent="Tiffany Stratton",
         stip="Tournament final for the vacant title", title="NXT Women's Championship"),
    dict(result="W", date="2023-10-24", promo="WWE", landmark=True,
         event="NXT Halloween Havoc, Night 1", opponent="Becky Lynch",
         stip="Singles. Ends Lynch's 42-day NXT reign", title="NXT Women's Championship"),
    dict(result="W", date="2023-11-21", promo="WWE",
         event="NXT", opponent="Xia Li",
         stip="Singles. First title defense", title="NXT Women's Championship"),
    dict(result="W", date="2024-01-02", promo="WWE",
         event="NXT New Year's Evil", opponent="Blair Davenport",
         stip="Singles. Tatum Paxley stopped Lola Vice's cash-in", title="NXT Women's Championship"),
    dict(result="W", date="2024-02-04", promo="WWE", type="tag",
         event="NXT Vengeance Day", opponent="Roxanne Perez & Lola Vice",
         stip="Triple threat after Vice cashed in mid-match", title="NXT Women's Championship"),
    dict(result="L", date="2024-03-05", promo="WWE", type="tag",
         event="NXT Roadblock", opponent="The Kabuki Warriors",
         stip="Tag, with Tatum Paxley", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2024-04-06", promo="WWE", landmark=True,
         event="NXT Stand & Deliver", opponent="Roxanne Perez",
         stip="Singles, by submission. The 165-day reign ends", title="NXT Women's Championship"),
    dict(result="W", date="2024-05-06", promo="WWE", landmark=True,
         event="Raw", opponent="Dakota Kai",
         stip="Queen of the Ring first round. Main-roster in-ring debut", title="Queen of the Ring"),
    dict(result="L", date="2024-05-25", promo="WWE", landmark=True,
         event="King and Queen of the Ring, Jeddah", opponent="Nia Jax",
         stip="Tournament final. Her first main-roster loss", title="Queen of the Ring"),
    dict(result="L", date="2024-07-06", promo="WWE", type="tag",
         event="Money in the Bank, Toronto", opponent="The women's ladder field",
         stip="Ladder match. Tiffany Stratton won", title="Money in the Bank contract"),
    dict(result="W", date="2024-12-09", promo="WWE", type="tag",
         event="Raw", opponent="Zelina Vega & Ivy Nile",
         stip="Tournament first round, triple threat", title="Women's Intercontinental Championship"),
    dict(result="W", date="2024-12-30", promo="WWE",
         event="Raw", opponent="Iyo Sky",
         stip="Tournament semifinal", title="Women's Intercontinental Championship"),
    dict(result="W", date="2025-01-13", promo="WWE", landmark=True,
         event="Raw, San Jose", opponent="Dakota Kai",
         stip="Tournament final. The first Women's Intercontinental Champion",
         title="Women's Intercontinental Championship"),
    dict(result="L", date="2025-02-01", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2025 women's Rumble field",
         stip="Entered No. 4, eliminated by Ivy Nile", title=""),
    dict(result="W", date="2025-04-11", promo="WWE", type="tag",
         event="SmackDown", opponent="The gauntlet field",
         stip="Gauntlet, with Bayley, for a WrestleMania tag title match", title=""),
    dict(result="W", date="2025-04-20", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 41 Night 2, Paradise", opponent="Liv Morgan & Raquel Rodriguez",
         stip="Tag, with Becky Lynch as the replacement partner for Bayley. Double champion",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2025-04-21", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Liv Morgan & Raquel Rodriguez",
         stip="Tag, with Lynch. Shortest reign in the title's history; Lynch turns on her",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2025-05-10", promo="WWE",
         event="Backlash", opponent="Becky Lynch",
         stip="Singles. Retained, then attacked", title="Women's Intercontinental Championship"),
    dict(result="L", date="2025-06-07", promo="WWE", landmark=True,
         event="Money in the Bank, Inglewood", opponent="Becky Lynch",
         stip="Last Chance match. The 145-day reign ends", title="Women's Intercontinental Championship"),
    dict(result="L", date="2025-07-13", promo="WWE", type="tag",
         event="Evolution", opponent="Becky Lynch & Bayley",
         stip="Triple threat. Lynch retained", title="Women's Intercontinental Championship"),
    dict(result="W", date="2025-07-14", promo="WWE",
         event="Raw", opponent="Bayley",
         stip="Two out of three falls, for a SummerSlam rematch", title=""),
    dict(result="L", date="2025-08-03", promo="WWE",
         event="SummerSlam Night 2", opponent="Becky Lynch",
         stip="No Disqualification Last Chance match. Ends the feud",
         title="Women's Intercontinental Championship"),
    dict(result="L", date="2026-01-31", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2026 women's Rumble field",
         stip="Entered No. 26, eliminated Giulia, eliminated by Brie Bella", title=""),
    dict(result="L", date="2026-04-18", promo="WWE", type="tag",
         event="WrestleMania 42 Night 1, Paradise", opponent="Three other teams",
         stip="Fatal four-way, with Bayley. Brie Bella & Paige won",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-06-22", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Paige & Brie Bella",
         stip="Tag, with Bayley. She attacks Bayley after: her first WWE heel turn",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2026-07-18", promo="WWE", landmark=True,
         event="Saturday Night's Main Event, Madison Square Garden", opponent="Bayley",
         stip="Referee stoppage, modified sleeper. Night Wing onto the exposed steel steps after",
         title=""),
    dict(result="L", date="2026-09-07", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Sol Ruca & Maxxine Dupri",
         stip="Triple threat qualifier. Bayley returns and pulls the referee; Ruca qualifies",
         title="Money in the Bank contract"),
    dict(result="W", date="2026-09-21", promo="WWE",
         event="Raw", opponent="Bayley",
         stip="Singles. Roll-up with a handful of tights", title=""),
    dict(result="L", date="2026-10-26", promo="WWE", landmark=True,
         event="Raw, Fresno", opponent="Bayley",
         stip="No Disqualification. Tapped to a kendo stick-assisted crossface", title=""),
]

DATA = dict(
    slug="lyra-valkyria",
    name="Lyra Valkyria",
    realname="Aoife Marie Cusack",
    epithet="The First Women's IC Champion",
    hook="Record, Titles & the Turn",
    art="lyra-valkyria",

    meta_desc=("Lyra Valkyria: Dublin's Aoife Cusack, NXT UK's Aoife Valkyrie, the NXT Women's "
               "Champion who beat Becky Lynch, and the first WWE Women's Intercontinental Champion "
               "(2025). Full sourced record, titles, the Lynch and Bayley feuds, and her status in "
               "November 2026."),
    og_desc=("From Fight Factory Pro in Dublin to the first Women's Intercontinental Championship: "
             "the NXT title win over Becky Lynch, a one-day tag reign, and the 2026 turn on Bayley."),
    tw_desc="Lyra Valkyria: beat Becky Lynch for the NXT title, became the first Women's IC Champion, then turned on Bayley.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2015",
    height_imp="5&#8242;3&#8243;",
    weight_lb="130",
    vitals_tagline="Dublin, Ireland",
    support_note="Merch &middot; Games &middot; Watch",
    x_url="https://x.com/Real_Valkyria",
    ig_url="https://www.instagram.com/real_valkyria/",
    sp_items=[
        dict(ic="LV", title="Lyra Valkyria Merch", sub="Official gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="2K", title="WWE 2K", sub="Playable in 2K24, 2K25 and 2K26",
             tag="Play", href="https://wwe.2k.com/"),
        dict(ic="RAW", title="Monday Night Raw", sub="Her current brand",
             tag="Watch", href="https://www.wwe.com/shows/raw"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/lyra-valkyria"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Aoife Valkyrie &middot; NXT Women's Champion &middot; Raw's newest heel",
    hero_tag="Dublin, Ireland &middot; <em>Irish independents &middot; NXT UK &middot; NXT &middot; "
             "WWE &middot; 2015&ndash;present</em>",
    now_label="NOW",
    now_bold="Active on Raw as a heel, no championship",
    now_tail=(" &middot; lost a No Disqualification match to Bayley on the October 26, 2026 Raw in "
              "Fresno. Bayley also cost her a 2026 Money in the Bank spot"),
    hstats=[
        dict(value="1st", x=False, label="Women's IC Champion"),
        dict(value="3",   x=True,  label="WWE Title Reigns"),
        dict(value="165", x=False, label="Day NXT Reign"),
        dict(value="2015", x=False, label="Pro Debut, Dublin"),
    ],
    ghost_link="From Dublin to the turn",
    vlabel="Est. 2015 &middot; Dublin, Ireland",
    mono="LV",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Lyra Valkyria</b> is the first WWE Women's Intercontinental Champion. She won the "
        "inaugural tournament final over Dakota Kai on the <b>January 13, 2025</b> Raw in San "
        "Jose and held the title for 145 days. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">Women&rsquo;s Intercontinental Champion, January 13, 2025, San Jose</span></span>'
        "Before that she took the NXT Women's Championship from Becky Lynch at Halloween Havoc on "
        "October 24, 2023 and held it 165 days. For one night in April 2025 she held two WWE titles "
        "at once. She was born Aoife Marie Cusack in Dublin on October 23, 1996, studied journalism "
        "at Dublin City University, and worked in a video game store. She is now playable in the "
        "games she used to sell.",

        "Her WWE story runs through two women. Becky Lynch was the champion she beat for the NXT "
        "title, then her surprise partner at WrestleMania 41, where they won the Women's Tag Team "
        "Championship on April 20, 2025. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">1 day</span>'
        '<span class="pull-cap">the tag reign with Becky Lynch, the shortest in the title&rsquo;s history</span></span>'
        "The next night they lost the titles to Liv Morgan and Raquel Rodriguez, and Lynch turned on "
        "her. Lynch then took the Intercontinental title from her in a Last Chance match at Money in "
        "the Bank on June 7, 2025. Bayley was the partner Lynch had replaced. Valkyria teamed with "
        "her again from late 2025 into the WrestleMania 42 tag title four-way, then attacked her on "
        "the June 22, 2026 Raw. It was her first heel turn in WWE.",

        "One detail gets lost in the Bayley retellings. Valkyria did not win a spot in the 2026 "
        "Money in the Bank ladder match. She lost the Raw qualifier on September 7, 2026, a triple "
        "threat with Sol Ruca and Maxxine Dupri, when a returning Bayley pulled the referee out of "
        "the ring and Ruca won. She was not in the October 10 ladder match in New Orleans. Her last "
        "Money in the Bank ladder match was in 2024.",

        "The feud with Bayley is where she stands as of November 9, 2026. She beat Bayley by "
        "referee stoppage at Saturday Night's Main Event at Madison Square Garden on July 18, 2026, "
        "then drove her into the ring post and hit Night Wing onto exposed steel steps. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&ndash;1</span>'
        '<span class="pull-cap">her singles record against Bayley in the matches on this page, 2025&ndash;26</span></span>'
        "She won again on the September 21 Raw with a roll-up and a handful of tights. Bayley won "
        "the No Disqualification match in Fresno on October 26 by making her tap to a kendo "
        "stick-assisted crossface. She did not appear on the November 2 Raw. She holds no title.",

        "The road to WWE was Irish. She debuted for Celtic Cross Wrestling on May 2, 2015 as "
        "Valkyrie, a name taken from Derek Landy's Skulduggery Pleasant novels, and trained at "
        "Fight Factory Pro Wrestling in Dublin. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4</span>'
        '<span class="pull-cap">independent championships before WWE, in Dublin, Ulster and England</span></span>'
        "She won four independent championships, including FFPW's Irish Junior Heavyweight title "
        "from Jordan Devlin and the OTT Women's Championship. WWE signed her in January 2020. As "
        "Aoife Valkyrie she went unbeaten in NXT UK for 14 months, tore an ACL in late 2021, and "
        "came back in NXT as Lyra Valkyria on December 13, 2022.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE", "IND"],
        promo_labels={"WWE": "WWE &amp; NXT", "IND": "Independents"},
        stats=[
            ("1&times;", "Women's IC reign"),
            ("1&times;", "NXT Women's reign"),
            ("1&times;", "Women's tag reign"),
            ("145",      "Day IC reign"),
            ("4",        "Indie titles"),
            ("3&ndash;1", "Singles vs. Bayley"),
        ],
        lead=("Forty documented bouts, a highlight set and not a career count. No career "
              "win&ndash;loss total is published because none was verified. The rows run from her "
              "first title win in Dublin in 2018 to the October 26, 2026 No Disqualification loss to "
              "Bayley. WWE rows include NXT UK and NXT. Her June 24, 2024 Money in the Bank "
              "qualifier win rests on a headline only and is left out. Filter by promotion or match "
              "type, tap any column header to sort, and turn spoilers on to reveal results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",   "WWE title reigns"),
            ("1st", "Women's IC Champion"),
            ("165", "Longest reign (days)"),
            ("4",   "Independent titles"),
        ],
        lead=("Three WWE championships, one reign each, plus four on the independents. She has "
              "held nothing since June 7, 2025."),
        rows=[
            dict(ic="IC", name="WWE Women's Intercontinental Championship", count="1",
                 sub="The inaugural champion &middot; first round December 9, 2024 (triple threat "
                     "with Zelina Vega and Ivy Nile), semifinal over Iyo Sky December 30, final over "
                     "Dakota Kai on the <b>January 13, 2025</b> Raw in San Jose &middot; retained over "
                     "Becky Lynch at Backlash on May 10 &middot; lost to Lynch in a Last Chance match "
                     "at Money in the Bank, Inglewood, June 7, 2025 &middot; <b>145 days</b> (WWE "
                     "recognizes 144)"),
            dict(ic="N", name="NXT Women's Championship", count="1",
                 sub="Won from Becky Lynch at Halloween Havoc Night 1, October 24, 2023 &middot; "
                     "defenses against Xia Li, Blair Davenport, and Roxanne Perez and Lola Vice "
                     "&middot; lost to Perez by submission at Stand &amp; Deliver, April 6, 2024 "
                     "&middot; <b>165 days</b>"),
            dict(ic="T", name="WWE Women's Tag Team Championship", count="1",
                 sub="With Becky Lynch &middot; won from Liv Morgan and Raquel Rodriguez at "
                     "WrestleMania 41 Night 2, April 20, 2025 &middot; lost back to them on Raw the "
                     "next night &middot; the shortest reign in the title's history, logged by WWE "
                     "as less than a day"),
            dict(ic="IJ", name="FFPW Irish Junior Heavyweight Championship", count="1",
                 sub="Fight Factory Pro Wrestling, Dublin &middot; won from Jordan Devlin August 10, "
                     "2018, lost to LJ Cleary November 3, 2019"),
            dict(ic="O", name="OTT Women's Championship", count="1",
                 sub="Won from " + RC + " May 26, 2019, lost to Katey Harvey October 26, 2019"),
            dict(ic="E", name="Pro-Wrestling: EVE Tag Team Championship", count="1",
                 sub="With Debbie Keitel as The Woke Queens &middot; won a tournament final for the "
                     "vacant titles October 12, 2019, lost to Gisele Shaw and Sammii Jayne December "
                     "14, 2019"),
            dict(ic="U", name="PWU Women's Championship", count="1",
                 sub="Pro Wrestling Ulster, as Lady Valkyrie &middot; won from La Roux September 2, "
                     "2018, held until the promotion closed in February 2019"),
        ],
    ),

    # ---------------------------------------------------------------- 05 before
    slot5=dict(
        id="before",
        lead="Five years in Ireland, England and Germany before WWE signed her in January 2020.",
        cards=[
            dict(era="Ireland &middot; 2014&ndash;2015",
                 name="Training and debut",
                 members="Bray, schools in England, then Fight Factory Pro Wrestling, Dublin",
                 desc="Started training in Bray in 2014 and settled at the FFPW gym in Dublin, "
                      "trained by FFPW and Katey Harvey. Debuted for Celtic Cross Wrestling on May "
                      "2, 2015 as Valkyrie."),
            dict(era="FFPW &middot; 2018&ndash;2019",
                 name="Irish Junior Heavyweight Champion",
                 members="Fight Factory Pro Wrestling",
                 desc="Won the Irish Junior Heavyweight Championship from Jordan Devlin on August "
                      "10, 2018 and held it until November 3, 2019, when she lost it to LJ Cleary, "
                      "her partner since 2014."),
            dict(era="OTT &middot; 2017&ndash;2019",
                 name="OTT Women's Champion",
                 members="Over the Top Wrestling, Dublin",
                 desc="Debuted at WrestleRama on August 6, 2017. Won the OTT Women's Championship "
                      "from " + RC + " on May 26, 2019 and lost it to Katey Harvey on October 26, "
                      "2019."),
            dict(era="UK and Germany &middot; 2018&ndash;2020",
                 name="Lady Valkyrie and The Woke Queens",
                 members="Pro Wrestling Ulster, Pro-Wrestling: EVE, wXw",
                 desc="PWU Women's Champion as Lady Valkyrie from September 2, 2018. EVE Tag Team "
                      "Champion with Debbie Keitel from October 12, 2019. wXw debut in Bielefeld on "
                      "May 3, 2019. Her last independent match was for wXw on March 8, 2020."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four names, one wrestler. The last change came with a turn.",
        cards=[
            dict(mono="VK", era="Independents &middot; 2015&ndash;2020", name="Valkyrie",
                 desc="The original ring name, from the hero of Derek Landy's Skulduggery Pleasant "
                      "books. Used across Ireland, England and Germany; she worked as Lady Valkyrie "
                      "in 2017 and 2018, including her PWU title run."),
            dict(mono="AV", era="NXT UK &middot; 2020&ndash;2022", name="Aoife Valkyrie",
                 desc="Her first WWE name, built on her real first name. Debuted February 13, 2020 "
                      "and went 14 months unbeaten until Meiko Satomura beat her on April 29, 2021. "
                      "A torn ACL in late 2021 cost her about a year."),
            dict(mono="LV", era="NXT and Raw &middot; 2022&ndash;2026", name="Lyra Valkyria",
                 desc="The name since November 29, 2022. The babyface who beat Becky Lynch for the "
                      "NXT title and became the first Women's Intercontinental Champion. WWE's bio "
                      "ties the character to the Morrigan, the Celtic goddess of war and destiny."),
            dict(mono="HL", era="Raw &middot; 2026&ndash;present", name="The heel turn",
                 desc="Turned on Bayley on June 22, 2026 after a tag title loss, then beat her with a "
                      "modified sleeper at Saturday Night's Main Event. A fan database lists a new "
                      "entrance theme, Sanctified, from that night; WWE has not been checked for it."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Dublin to Madison Square Garden.",
        rows=[
            dict(year="2015", title="Debuts as Valkyrie",
                 desc="Debuts for Celtic Cross Wrestling on May 2 after training in Bray, England and "
                      "at Fight Factory Pro Wrestling in Dublin."),
            dict(year="2018", title="First championships",
                 desc="Wins FFPW's Irish Junior Heavyweight Championship from Jordan Devlin on August "
                      "10 and the PWU Women's Championship from La Roux on September 2."),
            dict(year="2019", title="OTT champion and a WWE tryout",
                 desc="Wins the OTT Women's Championship from " + RC + " on May 26, debuts for wXw in "
                      "Germany, attends a WWE tryout in London in June, and wins the EVE tag titles "
                      "with Debbie Keitel on October 12."),
            dict(year="2020", title="Signs with WWE",
                 desc="Signing reported January 20. Debuts on NXT UK as Aoife Valkyrie on February "
                      "13 with a win over Amale."),
            dict(year="2021", title="The streak ends, the knee goes",
                 desc="Meiko Satomura ends her 14-month unbeaten run on April 29. A torn ACL late in "
                      "the year keeps her out for about a year."),
            dict(year="2022", title="NXT debut as Lyra Valkyria",
                 desc="NXT UK closes. She debuts in NXT on December 13 with a win over Amari Miller."),
            dict(year="2023", title="NXT Women's Champion",
                 desc="Loses the Stand and Deliver ladder match on April 1 and the vacant title final "
                      "to Tiffany Stratton at Battleground on May 28. Beats Becky Lynch for the NXT "
                      "Women's Championship at Halloween Havoc on October 24."),
            dict(year="2024", title="Raw and Queen of the Ring",
                 desc="Loses the NXT title to Roxanne Perez at Stand and Deliver on April 6 after 165 "
                      "days. Drafted to Raw, debuts May 6 with a win over Dakota Kai, and reaches the "
                      "Queen of the Ring final, lost to Nia Jax in Jeddah on May 25. Competes in the "
                      "Money in the Bank ladder match on July 6."),
            dict(year="2025", title="First Women's IC Champion, then Becky Lynch",
                 desc="Beats Dakota Kai on January 13 to become the first Women's Intercontinental "
                      "Champion. Wins the tag titles with Lynch at WrestleMania 41 on April 20 and "
                      "loses them the next night when Lynch turns on her. Beats Lynch at Backlash, "
                      "loses the title to her at Money in the Bank on June 7, and loses the SummerSlam "
                      "No DQ rematch on August 3. Reunites with Bayley late in the year."),
            dict(year="2026", title="The turn on Bayley",
                 desc="Loses the WrestleMania 42 tag title four-way with Bayley on April 18. Turns on "
                      "her on June 22 and beats her at Saturday Night's Main Event on July 18. Bayley "
                      "costs her a Money in the Bank spot on September 7. Beats Bayley on September "
                      "21, loses the No DQ match in Fresno on October 26."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The two women who shaped her WWE run, and the others in the way.",
        cards=[
            dict(name="Becky Lynch", slug="becky-lynch",
                 desc="Valkyria beat her for the NXT Women's Championship at Halloween Havoc in "
                      "2023. Lynch came back as her WrestleMania 41 partner, won the tag titles with "
                      "her, and turned on her the next night. Valkyria won at Backlash 2025, then lost "
                      "the Intercontinental title to Lynch at Money in the Bank, the Evolution triple "
                      "threat and the SummerSlam No DQ match."),
            dict(name="Bayley", slug="bayley",
                 desc="Partner in 2025 and again from late 2025, then the target. Valkyria turned on "
                      "her June 22, 2026, beat her at Saturday Night's Main Event and on the "
                      "September 21 Raw, and lost the October 26 No DQ match. Bayley also cost her the "
                      "2026 Money in the Bank spot. Their 2025 two out of three falls match went to "
                      "Valkyria too."),
            dict(name="Roxanne Perez",
                 desc="Valkyria beat her and Lola Vice at Vengeance Day 2024. Perez attacked her "
                      "after Roadblock and took the NXT title from her by submission at Stand and "
                      "Deliver on April 6, 2024."),
            dict(name="Dakota Kai",
                 desc="Her first main-roster opponent, beaten on May 6, 2024, and the woman she beat "
                      "for the inaugural Women's Intercontinental Championship on January 13, 2025. "
                      "Kai also got a rematch during the reign."),
            dict(name="Tiffany Stratton",
                 desc="Beat Valkyria in the vacant NXT Women's Championship final at Battleground "
                      "on May 28, 2023, and won the 2024 Money in the Bank ladder match Valkyria was "
                      "in."),
            dict(name="Nia Jax",
                 desc="Ended her Queen of the Ring run in the 2024 final in Jeddah, her first "
                      "main-roster loss."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="Short and verified. She sold the games before she was in them.",
        rows=[
            dict(when="2024", title="WWE 2K24", kind="Game",
                 desc="Debuted in the series as Lyra Valkyria, as downloadable content."),
            dict(when="2025&ndash;26", title="WWE 2K25 and WWE 2K26", kind="Game",
                 desc="On the roster of both games."),
            dict(when="Mobile", title="WWE Champions and WWE SuperCard", kind="Game",
                 desc="Listed in both mobile games by The SmackDown Hotel."),
            dict(when="Interview", title="Video Games Chronicle", kind="Press",
                 desc="A feature interview on going from selling WWE games in a Dublin video game "
                      "store to appearing in them. No film or scripted TV role was found."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The firsts and the odd records that are hers.",
        stats=[
            ("1st", "Women's IC Champion"),
            ("1 day", "Shortest tag reign"),
            ("14", "Months unbeaten, NXT UK"),
        ],
        rows=[
            dict(name="First WWE Women's Intercontinental Champion",
                 sub="Won the tournament final over Dakota Kai on the January 13, 2025 Raw in San "
                     "Jose. WWE.com lists it first among her career highlights."),
            dict(name="Double champion for one night",
                 sub="Held the Women's Intercontinental and Women's Tag Team Championships at once "
                     "from WrestleMania 41 Night 2 on April 20, 2025 until the next night's Raw."),
            dict(name="Shortest Women's Tag Team Championship reign",
                 sub="With Becky Lynch, April 20 to 21, 2025, logged by WWE as less than a day."),
            dict(name="Beat Becky Lynch for the NXT Women's Championship",
                 sub="NXT Halloween Havoc Night 1, October 24, 2023. She held it 165 days."),
            dict(name="14 months unbeaten in NXT UK",
                 sub="From her February 13, 2020 debut until Meiko Satomura beat her on April 29, 2021."),
            dict(name="No. 15 in the PWI Women's 250",
                 sub="Pro Wrestling Illustrated's 2025 ranking."),
        ],
        footnote=("No career win-loss total, match count or aggregate rating appears on this page; "
                  "none was verified. The 3-1 figure against Bayley counts only the singles matches "
                  "in the record table."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="X / Twitter", v="@Real_Valkyria", href="https://x.com/Real_Valkyria"),
        dict(k="Instagram", v="@real_valkyria", href="https://www.instagram.com/real_valkyria/"),
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/lyra-valkyria"),
        dict(k="Wikipedia", v="Lyra Valkyria", href="https://en.wikipedia.org/wiki/Lyra_Valkyria"),
        dict(k="Wikipedia", v="Women's Intercontinental Championship lineage",
             href="https://en.wikipedia.org/wiki/WWE_Women%27s_Intercontinental_Championship"),
        dict(k="POST Wrestling", v="Saturday Night's Main Event, July 18, 2026",
             href="https://www.postwrestling.com/2026/07/18/lyra-valkyria-attacks-bayley-after-referee-stoppage-at-wwe-saturday-nights-main-event/"),
        dict(k="Sacnilk", v="2026 Money in the Bank qualifiers",
             href="https://www.sacnilk.com/news/womens-money-in-the-bank-2026-full-participants-list-and-qualifying-results"),
        dict(k="Fightful", v="Bayley beats Valkyria, October 26, 2026",
             href="https://www.fightful.com/?p=335984"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/lyra-valkyria.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who was the first WWE Women's Intercontinental Champion?",
            a="Lyra Valkyria. She beat Dakota Kai in the tournament final on the <b>January 13, "
              "2025</b> Raw in San Jose and held the title 145 days, until Becky Lynch beat her in a "
              "Last Chance match at Money in the Bank on June 7, 2025.",
            q_ld="Who was the first WWE Women's Intercontinental Champion?",
            a_ld="Lyra Valkyria was the first WWE Women's Intercontinental Champion. She defeated "
                 "Dakota Kai in the inaugural tournament final on Raw on January 13, 2025 in San Jose, "
                 "California, and held the title for 145 days until Becky Lynch won it at Money in "
                 "the Bank on June 7, 2025."),
        dict(
            q="Where is Lyra Valkyria from, and what is her real name?",
            a="She is from Dublin, Ireland. Her real name is Aoife Marie Cusack, and she was born on "
              "October 23, 1996. She grew up in Clarehall and studied journalism at Dublin City "
              "University.",
            q_ld="Where is Lyra Valkyria from, and what is her real name?",
            a_ld="Lyra Valkyria is from Dublin, Ireland. Her real name is Aoife Marie Cusack and she "
                 "was born on October 23, 1996. She grew up in Clarehall, Dublin and studied "
                 "journalism at Dublin City University."),
        dict(
            q="Did Lyra Valkyria beat Becky Lynch?",
            a="Yes, twice in singles title matches on this page. She won the NXT Women's "
              "Championship from Lynch at Halloween Havoc on October 24, 2023, and retained the "
              "Intercontinental title against her at Backlash on May 10, 2025. Lynch won the rest "
              "of the 2025 series: Money in the Bank, the Evolution triple threat and SummerSlam.",
            q_ld="Did Lyra Valkyria beat Becky Lynch?",
            a_ld="Yes. Lyra Valkyria won the NXT Women's Championship from Becky Lynch at NXT "
                 "Halloween Havoc on October 24, 2023, and retained the Women's Intercontinental "
                 "Championship against her at Backlash on May 10, 2025. Becky Lynch won the title "
                 "from Valkyria at Money in the Bank on June 7, 2025 and beat her again at Evolution "
                 "and SummerSlam 2025."),
        dict(
            q="Why did Becky Lynch turn on Lyra Valkyria?",
            a="Lynch replaced an injured Bayley as Valkyria's partner at WrestleMania 41 and they "
              "won the Women's Tag Team Championship on April 20, 2025. On the next night's Raw they "
              "lost the titles to Liv Morgan and Raquel Rodriguez, and Lynch attacked Valkyria. On "
              "April 28 Lynch was revealed as the person who had attacked Bayley before WrestleMania. "
              "The angle set up Lynch's run at Valkyria's Intercontinental title.",
            q_ld="Why did Becky Lynch turn on Lyra Valkyria?",
            a_ld="Becky Lynch replaced an injured Bayley as Lyra Valkyria's partner at WrestleMania "
                 "41, and they won the WWE Women's Tag Team Championship on April 20, 2025. After "
                 "they lost the titles to Liv Morgan and Raquel Rodriguez on Raw the next night, "
                 "Lynch attacked Valkyria. Lynch was revealed as Bayley's backstage attacker on April "
                 "28, 2025, and went on to win Valkyria's Women's Intercontinental Championship."),
        dict(
            q="Why did Lyra Valkyria turn on Bayley?",
            a="After a year of teaming, including the WrestleMania 42 tag title four-way, she and "
              "Bayley lost a tag title match to Paige and Brie Bella on the <b>June 22, 2026</b> Raw, "
              "and Valkyria attacked her. It was her first heel turn in WWE. She beat Bayley by "
              "referee stoppage at Saturday Night's Main Event on July 18, 2026.",
            q_ld="Why did Lyra Valkyria turn on Bayley?",
            a_ld="Lyra Valkyria and Bayley teamed for about a year, including a WWE Women's Tag Team "
                 "Championship fatal four-way at WrestleMania 42. After they lost a tag title match "
                 "to Paige and Brie Bella on Raw on June 22, 2026, Valkyria attacked Bayley, her "
                 "first heel turn in WWE. She defeated Bayley by referee stoppage at Saturday Night's "
                 "Main Event on July 18, 2026."),
        dict(
            q="Is Lyra Valkyria in Money in the Bank 2026?",
            a="No. She lost the Raw qualifier on <b>September 7, 2026</b>, a triple threat with Sol "
              "Ruca and Maxxine Dupri, after Bayley returned and pulled the referee out of the ring. "
              "Ruca took the spot. Money in the Bank 2026 was held on October 10 in New Orleans "
              "without her. She did compete in the 2024 ladder match.",
            q_ld="Was Lyra Valkyria in Money in the Bank 2026?",
            a_ld="No. Lyra Valkyria lost a women's Money in the Bank qualifying match on Raw on "
                 "September 7, 2026, a triple threat with Sol Ruca and Maxxine Dupri, after Bayley "
                 "returned and pulled the referee from the ring. Sol Ruca qualified. Money in the "
                 "Bank 2026 took place on October 10, 2026 in New Orleans. Valkyria competed in the "
                 "2024 women's ladder match."),
        dict(
            q="What is Lyra Valkyria doing now?",
            a="As of November 9, 2026 she is an active heel on Raw with no title. Her latest match "
              "found is a No Disqualification loss to Bayley on the <b>October 26, 2026</b> Raw in "
              "Fresno, where Bayley made her tap to a kendo stick-assisted crossface. She was not on "
              "the November 2 Raw.",
            q_ld="What is Lyra Valkyria doing now?",
            a_ld="As of November 9, 2026, Lyra Valkyria is an active wrestler on WWE Raw, working as "
                 "a heel and holding no championship. Her most recent match found was a No "
                 "Disqualification loss to Bayley on Raw on October 26, 2026 in Fresno, California."),
        dict(
            q="What was Lyra Valkyria's name in NXT UK?",
            a="Aoife Valkyrie. She debuted under that name on February 13, 2020 and kept it until "
              "November 2022. On the independents she was Valkyrie, and Lady Valkyrie in 2017 and "
              "2018. The name comes from the hero of Derek Landy's Skulduggery Pleasant novels.",
            q_ld="What was Lyra Valkyria's name in NXT UK?",
            a_ld="In NXT UK, Lyra Valkyria wrestled as Aoife Valkyrie from her debut on February 13, "
                 "2020 until November 2022. On the independent circuit she wrestled as Valkyrie and, "
                 "in 2017 and 2018, Lady Valkyrie. The name comes from the protagonist of Derek "
                 "Landy's Skulduggery Pleasant novels."),
        dict(
            q="What is Lyra Valkyria's finisher?",
            a="Night Wing, a Samoan driver. She hit it on Bayley onto exposed steel steps after "
              "Saturday Night's Main Event in July 2026. In the heel run she has also won with a "
              "modified sleeper.",
            q_ld="What is Lyra Valkyria's finisher?",
            a_ld="Lyra Valkyria's finisher is Night Wing, a Samoan driver. Since her 2026 heel turn "
                 "she has also won with a modified sleeper hold, which she used to beat Bayley by "
                 "referee stoppage at Saturday Night's Main Event on July 18, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Aoife Marie Cusack"),
        dict(label="Born", value="October 23, 1996", sub="Dublin, Ireland &middot; age 30"),
        dict(label="Billed from", value="Dublin, Ireland"),
        dict(label="Height", value="5&#8242;3&#8243;", sub="160 cm &middot; billed; WWE.com lists none"),
        dict(label="Weight", value="130 lb", sub="59 kg &middot; billed; WWE.com lists none"),
        dict(label="Debut", value="May 2, 2015", sub="Celtic Cross Wrestling, as Valkyrie"),
        dict(label="Trained by", value="Fight Factory Pro Wrestling &middot; Katey Harvey"),
        dict(label="WWE signing", value="January 2020", sub="NXT UK, then NXT from December 2022"),
        dict(label="Finisher", value="Night Wing", sub="a Samoan driver; modified sleeper in the heel run"),
        dict(label="Entrance theme", value="Sanctified &middot; def rebel",
             sub="since July 18, 2026, per one fan database only"),
        dict(label="Latest result", value="October 26, 2026",
             sub="L to Bayley, No DQ, Raw in Fresno"),
        dict(label="Brand", value="Raw", sub="heel since June 22, 2026"),
        dict(label="Also known as", value="Aoife Valkyrie &middot; Valkyrie &middot; Lady Valkyrie"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1996-10-23",
    bornplace="Dublin, Ireland",
    nationality="Ireland",
    alumni="Dublin City University",
    height_cm=160,
    weight_kg=59,
    ld=dict(
        alternateName=["Aoife Marie Cusack", "Aoife Valkyrie", "Valkyrie", "Lady Valkyrie"],
        award=["WWE Women's Intercontinental Championship (1 reign, inaugural champion, 2025)",
               "NXT Women's Championship (1 reign, 165 days, 2023-24)",
               "WWE Women's Tag Team Championship (1 reign with Becky Lynch, 2025)",
               "FFPW Irish Junior Heavyweight Championship (1 reign)",
               "OTT Women's Championship (1 reign)",
               "Pro-Wrestling: EVE Tag Team Championship (1 reign with Debbie Keitel)",
               "PWU Women's Championship (1 reign)",
               "PWI Women's 250: No. 15 (2025)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT", "NXT UK",
                    "Women's professional wrestling", "Irish professional wrestling"],
        description="Lyra Valkyria is an Irish professional wrestler from Dublin, born Aoife Marie "
                    "Cusack. She was NXT Women's Champion after defeating Becky Lynch in October "
                    "2023, became the first WWE Women's Intercontinental Champion on January 13, "
                    "2025, and held the WWE Women's Tag Team Championship with Becky Lynch in April "
                    "2025. She turned on her partner Bayley on Raw on June 22, 2026 and is an active "
                    "wrestler on WWE Raw as of November 2026.",
        sameAs=["https://x.com/Real_Valkyria",
                "https://www.instagram.com/real_valkyria/",
                "https://en.wikipedia.org/wiki/Lyra_Valkyria",
                "https://www.wwe.com/superstars/lyra-valkyria"],
    ),
)
