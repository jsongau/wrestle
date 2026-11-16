# -*- coding: utf-8 -*-
"""Aleister Black - dossier data.

Compiled November 16, 2026, FROM data/aleister-black.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: as of 2026-11-16 he is a free agent working
the independents as Tommy End. PROGRESS and OTT pulled him and Xelina from their
October 24 and 25, 2026 shows. PROGRESS cited "a personal issue" and said they
will return in 2027 (Fightful, October 15, 2026). No later match was found.

Sections and deliberate omissions:
  * No Signature section: no star ratings or match pages to back the cards.
  * No walk-out theme band: no WWE or AEW entrance-theme credit was verified.
    Indie themes are in the .md only.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total. record.total is the honest row count.
  * No Fastlane 2019 row: the event date was not confirmed in an opened source.
  * No wXw title rows: the reigns are sourced, the dates are not.
  * The WWE 2021 release reason is not printed; no opened source gives one.
  * Reported AEW friction (unnamed sources) and the reported Randy Orton
    WrestleMania 42 plan are in the .md, flagged, and kept off the page.
  * AEW dates were checked against event-dated sources; the Wikipedia summary
    pass ran one day off for several events.
"""

ROWS = [
    # ---- Tommy End: wXw, PROGRESS, EVOLVE
    dict(result="W", date="2013-03-03", promo="wXw", landmark=True,
         event="16 Carat Gold 2013, Oberhausen", opponent="Zack Sabre Jr.",
         stip="Tournament final", title=""),
    dict(result="W", date="2015-03-08", promo="wXw",
         event="16 Carat Gold 2015, Oberhausen", opponent="Axel Dieter Jr.",
         stip="Tournament final; second win", title=""),
    dict(result="W", date="2015-05-25", promo="PROGRESS", type="tag", landmark=True,
         event="PROGRESS, Camden", opponent="Title change",
         stip="With Michael Dante as the Sumerian Death Squad", title="PROGRESS Tag Team Championship"),
    dict(result="L", date="2015-11-29", promo="PROGRESS", type="tag",
         event="PROGRESS, Camden", opponent="Origin",
         stip="Three-way with the London Riots, with Dante; reign ends", title="PROGRESS Tag Team Championship"),
    dict(result="W", date="2016-01-22", promo="EVOLVE", type="tag",
         event="EVOLVE 53", opponent="Zack Sabre Jr. & Sami Callihan",
         stip="Tag title tournament first round, with Chris Hero; date derived", title=""),
    dict(result="W", date="2016-05-30", promo="PROGRESS", landmark=True,
         event="Super Strong Style 16, Electric Ballroom", opponent="Mark Andrews",
         stip="Tournament final", title=""),
    # ---- NXT
    dict(result="W", date="2016-11-11", promo="WWE",
         event="NXT house show, St. Augustine", opponent="Lince Dorado",
         stip="In-ring NXT debut", title=""),
    dict(result="W", date="2017-04-01", promo="WWE", landmark=True,
         event="NXT TakeOver: Orlando", opponent="Andrade",
         stip="TakeOver debut, as Aleister Black", title=""),
    dict(result="W", date="2017-08-19", promo="WWE",
         event="NXT TakeOver: Brooklyn III", opponent="Hideo Itami",
         stip="Singles", title=""),
    dict(result="W", date="2017-11-18", promo="WWE",
         event="NXT TakeOver: WarGames", opponent="Velveteen Dream",
         stip="NXT Rivalry of the Year 2017", title=""),
    dict(result="W", date="2018-01-27", promo="WWE",
         event="NXT TakeOver: Philadelphia", opponent="Adam Cole",
         stip="Extreme Rules match", title=""),
    dict(result="W", date="2018-04-07", promo="WWE", landmark=True,
         event="NXT TakeOver: New Orleans", opponent="Andrade",
         stip="Wins the title", title="NXT Championship"),
    dict(result="W", date="2018-06-16", promo="WWE",
         event="NXT TakeOver: Chicago II", opponent="Lars Sullivan",
         stip="Title defense", title="NXT Championship"),
    dict(result="L", date="2018-07-25", promo="WWE", landmark=True,
         event="NXT", opponent="Tommaso Ciampa",
         stip="Reign ends at 108 days; taped July 18", title="NXT Championship"),
    dict(result="W", date="2018-11-17", promo="WWE",
         event="NXT TakeOver: WarGames II", opponent="Johnny Gargano",
         stip="Singles", title=""),
    dict(result="L", date="2018-12-19", promo="WWE",
         event="NXT", opponent="Johnny Gargano",
         stip="Steel cage", title=""),
    dict(result="L", date="2019-01-26", promo="WWE",
         event="NXT TakeOver: Phoenix", opponent="Tommaso Ciampa",
         stip="Title match", title="NXT Championship"),
    dict(result="L", date="2019-04-05", promo="WWE", type="tag",
         event="NXT TakeOver: New York", opponent="The War Raiders",
         stip="With Ricochet; final NXT appearance", title="NXT Tag Team Championship"),
    # ---- WWE main roster
    dict(result="W", date="2019-02-18", promo="WWE", landmark=True,
         event="Raw", opponent="Elias",
         stip="Main roster debut", title=""),
    dict(result="L", date="2019-04-07", promo="WWE", type="tag",
         event="WrestleMania 35", opponent="Fatal four-way field",
         stip="Fatal four-way, with Ricochet", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2019-07-14", promo="WWE",
         event="Extreme Rules 2019", opponent="Cesaro",
         stip="Singles", title=""),
    dict(result="W", date="2019-12-15", promo="WWE",
         event="TLC 2019", opponent="Buddy Murphy",
         stip="Singles", title=""),
    dict(result="W", date="2020-03-08", promo="WWE", landmark=True,
         event="Elimination Chamber 2020", opponent="AJ Styles",
         stip="No disqualification; The Undertaker interfered", title=""),
    dict(result="W", date="2020-04-05", promo="WWE", landmark=True,
         event="WrestleMania 36, Night 2", opponent="Bobby Lashley",
         stip="Singles", title=""),
    dict(result="L", date="2020-10-12", promo="WWE",
         event="Raw", opponent="Kevin Owens",
         stip="No disqualification; ends the feud", title=""),
    # ---- AEW: Malakai Black
    dict(result="W", date="2021-08-04", promo="AEW", landmark=True,
         event="AEW Dynamite: Homecoming", opponent="Cody Rhodes",
         stip="AEW in-ring debut", title=""),
    dict(result="W", date="2021-09-22", promo="AEW",
         event="AEW Dynamite: Grand Slam", opponent="Cody Rhodes",
         stip="Rematch", title=""),
    dict(result="L", date="2021-10-23", promo="AEW",
         event="AEW Dynamite", opponent="Cody Rhodes",
         stip="No disqualification", title=""),
    dict(result="L", date="2021-11-13", promo="AEW", type="tag",
         event="Full Gear 2021", opponent="Cody Rhodes & PAC",
         stip="With Andrade El Idolo", title=""),
    dict(result="W", date="2022-03-06", promo="AEW", type="tag",
         event="Revolution 2022", opponent="Death Triangle & Erick Redbeard",
         stip="Trios, House of Black", title=""),
    dict(result="L", date="2022-09-04", promo="AEW", type="tag",
         event="All Out 2022", opponent="Darby Allin, Sting & Miro",
         stip="Trios, House of Black; leave of absence followed", title=""),
    dict(result="W", date="2023-03-05", promo="AEW", type="tag", landmark=True,
         event="Revolution 2023", opponent="The Elite",
         stip="With Brody King and Buddy Matthews", title="AEW World Trios Championship"),
    dict(result="L", date="2023-08-27", promo="AEW", type="tag", landmark=True,
         event="All In 2023, London", opponent="The Acclaimed & Billy Gunn",
         stip="House Rules No Holds Barred; reign ends at 175 days", title="AEW World Trios Championship"),
    dict(result="L", date="2023-11-18", promo="AEW", type="tag",
         event="Full Gear 2023", opponent="Four-way ladder field",
         stip="With Brody King", title="AEW World Tag Team Championship"),
    dict(result="L", date="2024-05-26", promo="AEW",
         event="Double or Nothing 2024", opponent="Adam Copeland",
         stip="Barbed wire steel cage; only AEW PPV singles match", title="AEW TNT Championship"),
    dict(result="L", date="2024-08-25", promo="AEW", type="tag",
         event="All In 2024", opponent="Trios ladder field",
         stip="Ladder match, House of Black", title="AEW World Trios Championship"),
    dict(result="L", date="2024-11-23", promo="AEW", type="tag",
         event="Full Gear 2024", opponent="Four-way tag field",
         stip="With Brody King; final AEW match", title=""),
    # ---- WWE return
    dict(result="W", date="2025-05-02", promo="WWE",
         event="SmackDown", opponent="The Miz",
         stip="First WWE match since 2020", title=""),
    dict(result="W", date="2025-10-10", promo="WWE", landmark=True,
         event="SmackDown, Perth", opponent="Damian Priest",
         stip="Last Man Standing; Zelina Vega helps and turns heel", title=""),
    dict(result="L", date="2026-01-02", promo="WWE",
         event="SmackDown", opponent="Damian Priest",
         stip="Ambulance match; ends the feud", title=""),
    dict(result="L", date="2026-04-17", promo="WWE",
         event="SmackDown", opponent="Battle royal field",
         stip="Andre the Giant Memorial Battle Royal; final WWE appearance", title=""),
    # ---- 2026 independents
    dict(result="W", date="2026-09-04", promo="PROGRESS",
         event="Odyssey Tour, Edinburgh Corn Exchange", opponent="Donovan Dijak",
         stip="Odyssey Tour opener; first European meeting", title=""),
    dict(result="W", date="2026-09-06", promo="PROGRESS", landmark=True,
         event="Odyssey Tour, Manchester", opponent="Cara Noir",
         stip="Main event; ends Noir's 126-day reign", title="PROGRESS Men's World Championship"),
    dict(result="L", date="2026-09-27", promo="PROGRESS",
         event="PROGRESS Chapter 198", opponent="Cara Noir",
         stip="Reign ends at 21 days; returns to the Tommy End name", title="PROGRESS Men's World Championship"),
]

DATA = dict(
    slug="aleister-black",
    name="Aleister Black",
    realname="Tom B&uuml;dgen",
    epithet="Tommy End &middot; Malakai Black",
    hook="Record, Titles & Three Names",
    art="aleister-black",

    meta_desc=("Aleister Black, also Tommy End and Malakai Black: two 16 Carat Gold wins, PROGRESS "
               "tag gold with Michael Dante, NXT Champion in 2018, House of Black and the AEW Trios "
               "title, the 2025 WWE return, the 2026 release and the PROGRESS World title. Sourced."),
    og_desc=("From Tommy End in wXw and PROGRESS to NXT Champion, House of Black in AEW, and back to "
             "PROGRESS as world champion in 2026. All sourced."),
    tw_desc="Aleister Black: NXT Champion, AEW Trios Champion and PROGRESS World Champion under three names.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2002",
    height_imp="6&#8242;0&#8243;",
    weight_lb="215",
    vitals_tagline="Tommy End &middot; Aleister Black &middot; Malakai Black",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="PR", title="PROGRESS Wrestling", sub="Where he wrestles now", tag="Watch",
             href="https://progresswrestling.com/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Aleister_Black"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="NXT Champion 2018 &middot; AEW World Trios Champion 2023 &middot; PROGRESS World Champion 2026",
    hero_tag="Amsterdam, Netherlands &middot; <em>wXw &middot; PROGRESS &middot; EVOLVE &middot; NXT "
             "&middot; WWE &middot; AEW &middot; 2002&ndash;present</em>",
    now_label="NOW",
    now_bold="Free agent, as Tommy End",
    now_tail=(" &middot; off his October 2026 PROGRESS and OTT dates for a personal issue, per "
              "PROGRESS, which says he returns in 2027"),
    hstats=[
        dict(value="1",    x=True,  label="NXT Title Reign"),
        dict(value="2",    x=True,  label="16 Carat Gold Wins"),
        dict(value="175",  x=False, label="Days as AEW Trios Champ"),
        dict(value="2026", x=False, label="PROGRESS World Champion"),
    ],
    ghost_link="From Tommy End in Oberhausen to the NXT title and back to PROGRESS",
    vlabel="Est. 2002 &middot; Amsterdam, Netherlands",
    mono="AB",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Aleister Black</b> has wrestled under three names. He was Tommy End on the European "
        "independents from 2002, Aleister Black in WWE, and Malakai Black in AEW. He won the NXT "
        "Championship in 2018 and the AEW World Trios Championship in 2023. In 2026 he won the "
        "PROGRESS Men's World Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">Ring names: Tommy End, Aleister Black, Malakai Black</span></span>'
        "He was born Tom B&uuml;dgen on May 19, 1985 in Amsterdam. His background is in "
        "kickboxing, pencak silat and Muay Thai. He debuted on June 18, 2002.",

        "As Tommy End he won the wXw 16 Carat Gold Tournament twice, beating Zack Sabre Jr. in "
        "the 2013 final and Axel Dieter Jr. in 2015. With Michael Dante he held tag titles in "
        "wXw, ICW and PROGRESS. The Sumerian Death Squad won the PROGRESS Tag Team Championship "
        "on May 25, 2015 and held it until November 29. He won Super Strong Style 16 on May 30, "
        "2016, beating Mark Andrews. In EVOLVE he teamed with Chris Hero as Heroes Eventually Die "
        "in the January 2016 tag title tournament.",

        "WWE signed him in 2016. He beat Andrade in his TakeOver debut on April 1, 2017, then "
        "beat Hideo Itami, Velveteen Dream and Adam Cole on later TakeOvers. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">108</span>'
        '<span class="pull-cap">days as NXT Champion, April 7 to July 25, 2018</span></span>'
        "On April 7, 2018 he beat Andrade again for the NXT Championship at TakeOver: New "
        "Orleans. Tommaso Ciampa took it on July 25 after Johnny Gargano hit Black with the belt "
        "by accident. NXT named him its 2017 Male Competitor of the Year. With Ricochet he won "
        "the 2019 Dusty Rhodes Tag Team Classic.",

        "He debuted on Raw on February 18, 2019. On the main roster he beat Cesaro, Buddy "
        "Murphy, AJ Styles at Elimination Chamber 2020 and Bobby Lashley at WrestleMania 36. He "
        "turned heel on Kevin Owens in August 2020. WWE released him on June 2, 2021. In AEW he "
        "beat Cody Rhodes in his first match on August 4, 2021 and again at Grand Slam. Rhodes "
        "won the no disqualification rematch.",

        "A few dates need setting straight. The Wikipedia summary used for this page put Full "
        "Gear 2021 on November 14 and All Out 2022 on September 5. Event reports date them "
        "November 13 and September 4, and this page uses those. One Fightful report called the "
        "PROGRESS title win his &quot;first non-Dark Arts match&quot; since his release, but "
        "Fightful also reported his win over Donovan Dijak two days earlier.",

        "With Brody King, Buddy Matthews and Julia Hart he led House of Black. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">175</span>'
        '<span class="pull-cap">days as AEW World Trios Champions, March 5 to August 27, 2023</span></span>'
        "They took the Trios titles from The Elite at Revolution on March 5, 2023 and lost them "
        "to The Acclaimed and Billy Gunn at All In in London. His last AEW match was at Full Gear "
        "on November 23, 2024. His contract was reported as expired in February 2025.",

        "He returned to WWE on April 25, 2025 and hit The Miz with Black Mass. He later "
        "challenged Ilja Dragunov for the WWE United States Championship. His wife, Zelina "
        "Vega, joined him as a heel when he beat Damian Priest in a Last Man Standing match on "
        "October 10, 2025. Priest won the Ambulance match that ended the feud on January 2, "
        "2026. WWE released Black and Vega on April 24, 2026, in the cuts after WrestleMania 42.",

        "Back on the independents he beat Donovan Dijak in Edinburgh on September 4, 2026. Two "
        "days later he beat Cara Noir in Manchester for the PROGRESS Men's World Championship. "
        "Noir won it back on September 27, and Black told the crowd he was Tommy End again. On "
        "October 15, PROGRESS and OTT pulled Tommy End and Xelina from their October 24 and 25 "
        "shows. PROGRESS said the couple were dealing with a personal issue and would return in "
        "2027. No later match was found as of November 16, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["wXw", "PROGRESS", "EVOLVE", "WWE", "AEW"],
        promo_labels={"wXw": "wXw", "PROGRESS": "PROGRESS", "EVOLVE": "EVOLVE",
                      "WWE": "WWE &amp; NXT", "AEW": "AEW"},
        stats=[
            ("2&times;", "16 Carat Gold wins"),
            ("1&times;", "PROGRESS tag title"),
            ("1&times;", "NXT title"),
            ("1&times;", "AEW Trios title"),
            ("1&times;", "PROGRESS World title"),
            ("2016",     "Super Strong Style 16"),
        ],
        lead=("Documented bouts and title changes from 2013 to 2026, a highlight subset and not a "
              "career count. No career win&ndash;loss total is published because none was verified. "
              "The EVOLVE 53 date is derived from the next night's show. Filter by promotion or "
              "match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",    "NXT title reign"),
            ("1",    "AEW Trios reign"),
            ("1",    "PROGRESS World reign"),
            ("2",    "16 Carat Gold wins"),
        ],
        lead="Most of the indie gold came with Michael Dante. The three biggest belts came under three different names.",
        rows=[
            dict(ic="NX", name="NXT Championship", count="1",
                 sub="April 7, 2018, TakeOver: New Orleans, from Andrade &middot; defended against Lars "
                     "Sullivan at TakeOver: Chicago II &middot; lost to Tommaso Ciampa, aired July 25, "
                     "2018 &middot; <b>108 days</b>"),
            dict(ic="T3", name="AEW World Trios Championship", count="1",
                 sub="House of Black, with Brody King and Buddy Matthews &middot; March 5, 2023, "
                     "Revolution, from The Elite &middot; lost to The Acclaimed and Billy Gunn at All In, "
                     "London, August 27, 2023 &middot; <b>175 days</b>"),
            dict(ic="PW", name="PROGRESS Men's World Championship", count="1",
                 sub="As Malakai Black &middot; September 6, 2026, Manchester, from Cara Noir &middot; "
                     "lost back to Noir September 27, 2026 &middot; <b>21 days</b>"),
            dict(ic="PT", name="PROGRESS Tag Team Championship", count="1",
                 sub="With Michael Dante as the Sumerian Death Squad &middot; May 25, 2015, Camden "
                     "&middot; lost to Origin in a three-way, November 29, 2015"),
            dict(ic="WX", name="wXw titles", count="5",
                 sub="Unified World Wrestling Championship &times;1 &middot; World Lightweight "
                     "Championship &times;2 &middot; World Tag Team Championship &times;2 with Michael "
                     "Dante"),
            dict(ic="T", name="Other tag titles", count="3",
                 sub="ICW Tag Team Championship and PWH Tag Team Championship with Dante &middot; PWG "
                     "World Tag Team Championship with Brody King as Kings of the Black Throne"),
            dict(ic="TR", name="Tournaments", count="7",
                 sub="wXw 16 Carat Gold 2013 and 2015 &middot; Super Strong Style 16 (2016) &middot; "
                     "Dusty Rhodes Tag Team Classic 2019 (with Ricochet) &middot; Super 8 Cup II (2013) "
                     "&middot; Chase The Mahamla (2011) &middot; wXw World Lightweight Tournament (2006)"),
            dict(ic="AW", name="Awards", count="4",
                 sub="NXT Year-End 2017: Male Competitor, Breakout Star, Rivalry of the Year (vs. "
                     "Velveteen Dream) &middot; ICW Bammy, Match of the Year 2015"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Six partnerships. Michael Dante carried the indie years. House of Black carried AEW.",
        cards=[
            dict(era="wXw &middot; PROGRESS &middot; ICW",
                 name="Sumerian Death Squad",
                 members="Tommy End, Michael Dante",
                 desc="PROGRESS Tag Team Champions from May 25 to November 29, 2015. Also two wXw tag "
                      "reigns and the ICW and PWH tag titles."),
            dict(era="EVOLVE &middot; 2016",
                 name="Heroes Eventually Die",
                 members="Tommy End, Chris Hero",
                 desc="Beat Zack Sabre Jr. and Sami Callihan in the first round of the EVOLVE tag title "
                      "tournament, then met RPG Vice in the semifinal."),
            dict(era="NXT &middot; WWE &middot; 2019",
                 name="Black and Ricochet",
                 members="Aleister Black, Ricochet",
                 desc="Won the 2019 Dusty Rhodes Tag Team Classic. Lost tag title matches in NXT, at "
                      "Fastlane and at WrestleMania 35 before the April 2019 split."),
            dict(era="AEW &middot; PWG &middot; 2022",
                 name="Kings of the Black Throne",
                 members="Malakai Black, Brody King",
                 desc="Formed when King debuted on January 12, 2022. Won the PWG World Tag Team "
                      "Championship at Threemendous VI."),
            dict(era="AEW &middot; 2022&ndash;2024",
                 name="House of Black",
                 members="Malakai Black, Brody King, Buddy Matthews, Julia Hart",
                 desc="Matthews joined February 23, 2022 and Hart in May 2022. AEW World Trios "
                      "Champions for 175 days in 2023."),
            dict(era="WWE &middot; 2025&ndash;2026",
                 name="With Zelina Vega",
                 members="Aleister Black, Zelina Vega",
                 desc="His wife since November 23, 2018. She sided with him on October 10, 2025. WWE "
                      "released them together on April 24, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names for one wrestler. He went back to the first one in 2026.",
        cards=[
            dict(mono="TE", era="Independents &middot; 2002&ndash;2016", name="Tommy End",
                 desc="The Dutch kickboxer of wXw, PROGRESS, ICW and EVOLVE. Two 16 Carat Gold wins "
                      "and Super Strong Style 16."),
            dict(mono="AB", era="WWE &middot; 2017&ndash;2021", name="Aleister Black",
                 desc="Renamed January 7, 2017. NXT Champion in 2018, then a main roster run until "
                      "the June 2021 release."),
            dict(mono="MB", era="AEW &middot; 2021&ndash;2024", name="Malakai Black",
                 desc="Debuted July 7, 2021. Leader of House of Black and an AEW World Trios Champion."),
            dict(mono="AB", era="WWE &middot; 2025&ndash;2026", name="Aleister Black, returned",
                 desc="Back on April 25, 2025. A heel with Zelina Vega from October 2025."),
            dict(mono="TE", era="Independents &middot; 2026&ndash;present", name="Tommy End again",
                 desc="Won the PROGRESS title as Malakai Black, then took back the Tommy End name "
                      "after losing it on September 27, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Twenty-four years, from Dutch independents to NXT, AEW, WWE and back to PROGRESS.",
        rows=[
            dict(year="2002", title="Debut",
                 desc="Debuts as Tommy End on June 18."),
            dict(year="2013", title="16 Carat Gold",
                 desc="Beats Zack Sabre Jr. in the final on March 3."),
            dict(year="2015", title="Tag champion",
                 desc="Second 16 Carat Gold win on March 8; PROGRESS tag titles with Michael Dante "
                      "from May 25 to November 29."),
            dict(year="2016", title="Super Strong Style 16",
                 desc="EVOLVE tag tournament with Chris Hero in January; wins SSS16 May 30; WWE "
                      "signing reported in June; NXT in-ring debut November 11."),
            dict(year="2017", title="Aleister Black",
                 desc="Renamed January 7; beats Andrade at TakeOver: Orlando April 1; NXT Male "
                      "Competitor of the Year."),
            dict(year="2018", title="NXT Champion",
                 desc="Wins the title April 7; loses it to Ciampa July 25; beats Gargano at WarGames "
                      "II; marries Zelina Vega November 23."),
            dict(year="2019", title="Main roster",
                 desc="Dusty Classic with Ricochet; Raw debut February 18; wins at Extreme Rules and "
                      "TLC."),
            dict(year="2020", title="WrestleMania 36",
                 desc="Beats AJ Styles at Elimination Chamber and Bobby Lashley at WrestleMania 36; "
                      "heel turn on Kevin Owens in August."),
            dict(year="2021", title="Release and AEW",
                 desc="Returns to SmackDown May 21; released June 2; AEW debut July 7; beats Cody "
                      "Rhodes August 4 and September 22."),
            dict(year="2022", title="House of Black",
                 desc="Brody King, Buddy Matthews and Julia Hart join; leave of absence after All Out; "
                      "back November 23."),
            dict(year="2023", title="Trios champion",
                 desc="Wins the AEW World Trios titles March 5; loses them at All In August 27."),
            dict(year="2024", title="Last AEW year",
                 desc="Cage match with Adam Copeland May 26; final AEW match at Full Gear November 23."),
            dict(year="2025", title="WWE return",
                 desc="AEW deal reported expired in February; back on SmackDown April 25; beats Damian "
                      "Priest with Zelina Vega's help October 10."),
            dict(year="2026", title="PROGRESS champion",
                 desc="Loses the Ambulance match January 2; released April 24; wins the PROGRESS title "
                      "September 6, loses it September 27; off October shows."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he beat for gold, and the ones who took it back.",
        cards=[
            dict(name="Andrade",
                 desc="Beat him in his TakeOver debut on April 1, 2017, and for the NXT Championship "
                      "at TakeOver: New Orleans on April 7, 2018."),
            dict(name="Tommaso Ciampa",
                 desc="Took the NXT title from him on July 25, 2018 and beat him again at TakeOver: "
                      "Phoenix on January 26, 2019."),
            dict(name="Johnny Gargano",
                 desc="Black won at TakeOver: WarGames II on November 17, 2018. Gargano won the steel "
                      "cage rematch on December 19."),
            dict(name="Cody Rhodes",
                 desc="Black beat him at Homecoming and Grand Slam in 2021. Rhodes won the no "
                      "disqualification match and, with PAC, the Full Gear tag."),
            dict(name="Damian Priest",
                 desc="Black won the Last Man Standing match on October 10, 2025. Priest won the "
                      "Ambulance match on January 2, 2026."),
            dict(name="Cara Noir",
                 desc="Black took the PROGRESS World title from him on September 6, 2026. Noir won it "
                      "back 21 days later."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Awards &amp; Games",
        lead="NXT's 2017 awards, and a playable character across two companies' games.",
        rows=[
            dict(when="2015", title="ICW Bammy, Match of the Year", kind="Award",
                 desc="Legion vs. New Age Kliq at Fear &amp; Loathing VIII."),
            dict(when="2017", title="NXT Male Competitor of the Year", kind="Award",
                 desc="Plus Breakout Star of the Year."),
            dict(when="2017", title="NXT Rivalry of the Year", kind="Award",
                 desc="With Velveteen Dream."),
            dict(when="2017&ndash;2019", title="WWE 2K18, 2K19, 2K20", kind="Game",
                 desc="Playable as Aleister Black; 2K18 as DLC."),
            dict(when="2023", title="AEW Fight Forever", kind="Game",
                 desc="Playable as Malakai Black."),
            dict(when="2025&ndash;2026", title="WWE 2K25, 2K26", kind="Game",
                 desc="Back as Aleister Black; 2K25 as DLC."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("3", "Ring names"),
            ("3", "Top titles: NXT, AEW Trios, PROGRESS"),
            ("2", "16 Carat Gold wins"),
        ],
        rows=[
            dict(name="Won the 16 Carat Gold Tournament twice",
                 sub="2013 over Zack Sabre Jr. and 2015 over Axel Dieter Jr."),
            dict(name="Won Super Strong Style 16",
                 sub="May 30, 2016, over Mark Andrews, a month before his WWE signing was reported."),
            dict(name="Beat Andrade in his TakeOver debut and for the NXT title",
                 sub="April 1, 2017 and April 7, 2018."),
            dict(name="Beat Cody Rhodes in his first AEW match",
                 sub="Homecoming, August 4, 2021."),
            dict(name="Champion in PROGRESS eleven years apart",
                 sub="Tag champion in 2015, world champion in 2026."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Aleister Black", href="https://en.wikipedia.org/wiki/Aleister_Black"),
        dict(k="Wikipedia", v="16 Carat Gold Tournament",
             href="https://en.wikipedia.org/wiki/16_Carat_Gold_Tournament"),
        dict(k="Wikipedia", v="Super Strong Style 16",
             href="https://en.wikipedia.org/wiki/Super_Strong_Style_16"),
        dict(k="Wrestling-Titles", v="PROGRESS Tag Team title history",
             href="https://www.wrestling-titles.com/europe/uk/progress/progress-t.html"),
        dict(k="WWE.com", v="NXT title win, TakeOver: New Orleans",
             href="https://www.wwe.com/shows/wwenxt/takeover-new-orleans/article/andrade-cien-almas-vs-aleister-black-nxt-title-results"),
        dict(k="PWTorch", v="House of Black win the Trios titles",
             href="https://pwtorch.com/site/2023/03/05/new-champions-crowned-at-aew-revolution-2023"),
        dict(k="Fightful", v="WWE return on SmackDown", href="https://www.fightful.com/?p=226230"),
        dict(k="Sports Illustrated", v="April 2026 WWE releases",
             href="https://www.si.com/fannation/wrestling/wwe/nikki-cross-alba-fyre-and-zoey-stark-among-new-round-of-wwe-departures"),
        dict(k="Fightful", v="Wins the PROGRESS World title", href="https://www.fightful.com/?p=326882"),
        dict(k="Wrestling Inc.", v="Title loss and the Tommy End name",
             href="https://wrestlinginc.com/2271038/progress-malakai-black-aleister-tommy-end-presentation-change-losing-title"),
        dict(k="Fightful", v="Off the October PROGRESS and OTT shows", href="https://www.fightful.com/?p=334025"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/aleister-black.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Aleister Black's real name?",
            a="Tom B&uuml;dgen. He was born on May 19, 1985 in Amsterdam and has also wrestled as "
              "Tommy End and Malakai Black.",
            q_ld="What is Aleister Black's real name?",
            a_ld="Aleister Black's real name is Tom Budgen. He was born on May 19, 1985 in Amsterdam, "
                 "Netherlands, and has also wrestled as Tommy End and Malakai Black."),
        dict(
            q="Are Tommy End, Aleister Black and Malakai Black the same wrestler?",
            a="Yes. Tommy End was his name on the independents from 2002, Aleister Black in WWE, and "
              "Malakai Black in AEW. He went back to Tommy End in September 2026.",
            q_ld="Is Malakai Black the same person as Aleister Black and Tommy End?",
            a_ld="Yes. Tom Budgen wrestled as Tommy End on the independents, Aleister Black in WWE and "
                 "Malakai Black in AEW, and returned to the Tommy End name in September 2026."),
        dict(
            q="Was Aleister Black NXT Champion?",
            a="Yes, once. He beat Andrade at TakeOver: New Orleans on April 7, 2018 and lost the title "
              "to Tommaso Ciampa on July 25, 2018, after 108 days.",
            q_ld="When did Aleister Black win the NXT Championship?",
            a_ld="Aleister Black won the NXT Championship from Andrade at NXT TakeOver: New Orleans on "
                 "April 7, 2018 and lost it to Tommaso Ciampa on July 25, 2018, a 108-day reign."),
        dict(
            q="What titles did Tommy End win in PROGRESS?",
            a="The PROGRESS Tag Team Championship with Michael Dante in 2015, Super Strong Style 16 in "
              "2016, and the PROGRESS Men's World Championship in 2026, which he won as Malakai Black.",
            q_ld="What did Tommy End win in PROGRESS Wrestling?",
            a_ld="Tommy End won the PROGRESS Tag Team Championship with Michael Dante on May 25, 2015, "
                 "the Super Strong Style 16 tournament on May 30, 2016, and the PROGRESS Men's World "
                 "Championship on September 6, 2026."),
        dict(
            q="Who was in House of Black?",
            a="Malakai Black, Brody King, Buddy Matthews and Julia Hart. Black, King and Matthews won "
              "the AEW World Trios Championship from The Elite on March 5, 2023 and held it 175 days.",
            q_ld="Who were the members of House of Black in AEW?",
            a_ld="House of Black was Malakai Black, Brody King, Buddy Matthews and Julia Hart. Black, "
                 "King and Matthews held the AEW World Trios Championship from March 5 to August 27, 2023."),
        dict(
            q="Did Malakai Black beat Cody Rhodes?",
            a="Twice. He beat Rhodes in his first AEW match on August 4, 2021 and again at Grand Slam on "
              "September 22. Rhodes won a no disqualification match on October 23 and, with PAC, the "
              "Full Gear tag match.",
            q_ld="What was the result of the Malakai Black vs Cody Rhodes feud?",
            a_ld="Malakai Black beat Cody Rhodes on AEW Dynamite on August 4, 2021 and at Grand Slam on "
                 "September 22, 2021. Rhodes won their no disqualification match on October 23, 2021."),
        dict(
            q="When did Aleister Black return to WWE?",
            a="On SmackDown on April 25, 2025, when he hit The Miz with Black Mass. He beat The Miz the "
              "next week in his first WWE match since 2020.",
            q_ld="When did Aleister Black come back to WWE?",
            a_ld="Aleister Black returned to WWE on SmackDown on April 25, 2025, nearly four years after "
                 "his June 2, 2021 release, and beat The Miz the following week."),
        dict(
            q="When was Aleister Black released by WWE?",
            a="Twice. WWE first released him on June 2, 2021. It released him again on April 24, 2026, "
              "along with his wife Zelina Vega, in the cuts after WrestleMania 42.",
            q_ld="When did WWE release Aleister Black?",
            a_ld="WWE released Aleister Black on June 2, 2021, and again on April 24, 2026, when Zelina "
                 "Vega was also released after WrestleMania 42."),
        dict(
            q="Who is Aleister Black married to?",
            a="Zelina Vega (Thea Trinidad). They married on November 23, 2018. On the independents in "
              "2026 she wrestles as Xelina.",
            q_ld="Who is Aleister Black's wife?",
            a_ld="Aleister Black is married to Zelina Vega, real name Thea Trinidad. They married on "
                 "November 23, 2018."),
        dict(
            q="Why was Tommy End pulled from PROGRESS in October 2026?",
            a="PROGRESS co-owner Big Damo said he and Xelina were dealing with a personal issue and "
              "would return in 2027. OTT cited circumstances beyond their control. Neither gave more "
              "detail.",
            q_ld="Why did Tommy End miss PROGRESS Chapter 199: Bonestorm?",
            a_ld="On October 15, 2026, PROGRESS said Tommy End and Xelina would miss Chapter 199: "
                 "Bonestorm on October 25 because they were dealing with a personal issue, and that they "
                 "would return in 2027."),
        dict(
            q="What is Aleister Black doing in November 2026?",
            a="He is a free agent working the independents as Tommy End. He missed his October 24 and "
              "25 bookings, and PROGRESS says he returns in 2027. No later match was found as of "
              "November 16.",
            q_ld="Is Aleister Black still wrestling in 2026?",
            a_ld="As of November 16, 2026, Aleister Black was a free agent wrestling as Tommy End. He "
                 "held the PROGRESS Men's World Championship in September 2026 and missed his October "
                 "bookings for a personal issue."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Tom B&uuml;dgen"),
        dict(label="Born", value="May 19, 1985", sub="Amsterdam, Netherlands &middot; age 41"),
        dict(label="Billed from", value="The Lodge in Amsterdam"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm, as billed"),
        dict(label="Weight", value="215 lb", sub="98 kg &middot; as billed"),
        dict(label="Trained by", value="Bob Schrijber &middot; Chris Hero &middot; Johnny Kidd &middot; "
                                       "Mike Quackenbush &middot; Nigel McGuinness"),
        dict(label="Debut", value="June 18, 2002", sub="as Tommy End"),
        dict(label="Finisher", value="Black Mass", sub="spinning kick"),
        dict(label="Spouse", value="Zelina Vega", sub="married November 23, 2018"),
        dict(label="Last match", value="September 27, 2026", sub="PROGRESS, as last documented"),
        dict(label="Martial arts", value="Kickboxing &middot; pencak silat &middot; Muay Thai"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1985-05-19",
    bornplace="Amsterdam, Netherlands",
    nationality="Netherlands",
    height_cm=183,
    weight_kg=98,
    ld=dict(
        alternateName=["Tom Budgen", "Tommy End", "Malakai Black"],
        award=["NXT Championship (1 reign, 2018)",
               "AEW World Trios Championship (1 reign, 2023, with Brody King and Buddy Matthews)",
               "PROGRESS Men's World Championship (1 reign, 2026)",
               "PROGRESS Tag Team Championship (1 reign, 2015, with Michael Dante)",
               "wXw 16 Carat Gold Tournament (2013, 2015)",
               "Super Strong Style 16 (2016)",
               "Dusty Rhodes Tag Team Classic (2019, with Ricochet)",
               "NXT Year-End Award, Male Competitor of the Year (2017)"],
        knowsAbout=["Professional wrestling", "Kickboxing", "Muay Thai", "Pencak silat",
                    "WWE NXT", "All Elite Wrestling", "PROGRESS Wrestling", "Westside Xtreme Wrestling"],
        description="Aleister Black is a Dutch professional wrestler who has also worked as Tommy End "
                    "and Malakai Black. He was NXT Champion in 2018, AEW World Trios Champion in "
                    "2023 with House of Black, and PROGRESS Men's World Champion in 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Aleister_Black"],
    ),
)
