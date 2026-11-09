# -*- coding: utf-8 -*-
"""Dragon Lee - dossier data.

Compiled November 9, 2026, FROM data/dragon-lee.md (every claim is sourced
there). New page: nothing to harvest. Status was searched, not recalled: as of
2026-11-09 he is an active Raw wrestler; a new multi-year contract was reported
October 21, 2026 (PWInsider via Sacnilk, length unconfirmed); his most recent
documented match is the November 2, 2026 Raw six-man loss to The Vision in
Brooklyn. No Crown Jewel 2026 appearance was found.

Identity: this is the SECOND Dragon Lee. The first was his brother Carlos, now
Dralistico, who per Wikipedia took the Mistico character in 2012. The research
brief named him "Ruben Munoz"; Wikipedia gives Emmanuel Munoz Gonzalez and no
opened source supports "Ruben". The page uses Wikipedia's form and flags it.

Sections and deliberate omissions:
  * No Signature section: no Observer star rating for any of his matches was
    verified in this pass.
  * No walk-out theme band: entrance theme not verified.
  * No AEW, ROH tag-title or AAA tag-title record rows: the opened sources give
    the dates but not the opponents, so those reigns live in Titles only.
  * The February 9, 2020 Takahashi match is recorded as a failed title
    challenge. Wikipedia's wording reads like a title loss, which is impossible
    (Ospreay held the belt from June 2019 and Takahashi won it at WK14).
  * No career win-loss total. record.total is the honest row count.
  * Promo keys CMLL and AAA have no pchip colour class in dossier.css (same
    precedent as Penta's LU/Impact chips).
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- CMLL (Mexico)
    dict(result="W", date="2015-03-20", promo="CMLL", landmark=True,
         event="Homenaje a Dos Leyendas", opponent="Kamaitachi",
         stip="Mask vs. mask, Kamaitachi unmasked", title=""),
    dict(result="W", date="2015-04-05", promo="CMLL", landmark=True,
         event="CMLL", opponent="Virus",
         stip="Title change, first reign", title="CMLL World Lightweight Championship"),
    dict(result="W", date="2016-03-04", promo="CMLL",
         event="CMLL", opponent="Kamaitachi",
         stip="Title change, second reign", title="CMLL World Lightweight Championship"),
    dict(result="W", date="2016-09-02", promo="CMLL", landmark=True,
         event="CMLL 83rd Anniversary Show", opponent="La Máscara",
         stip="Mask vs. mask, his second mask won", title=""),
    dict(result="W", date="2019-03-19", promo="CMLL",
         event="CMLL", opponent="Mephisto",
         stip="Title change", title="CMLL World Welterweight Championship"),
    # ---- NJPW
    dict(result="W", date="2019-04-06", promo="NJPW", landmark=True,
         event="G1 Supercard", opponent="Taiji Ishimori & Bandido",
         stip="Triple threat, title change", title="IWGP Junior Heavyweight Championship"),
    dict(result="L", date="2019-06-09", promo="NJPW",
         event="Dominion", opponent="Will Ospreay",
         stip="Singles, the reign ends", title="IWGP Junior Heavyweight Championship"),
    dict(result="W", date="2020-01-05", promo="NJPW", type="tag", landmark=True,
         event="Wrestle Kingdom 14", opponent="Jushin Liger's team",
         stip="Tag, with Hiromu Takahashi, Liger's retirement match", title=""),
    dict(result="L", date="2020-02-09", promo="NJPW",
         event="NJPW", opponent="Hiromu Takahashi",
         stip="Title challenge as Ryu Lee, his final NJPW match",
         title="IWGP Junior Heavyweight Championship"),
    # ---- ROH
    dict(result="W", date="2019-12-13", promo="ROH", landmark=True,
         event="Final Battle", opponent="Shane Taylor",
         stip="Title change, first reign", title="ROH World Television Championship"),
    dict(result="W", date="2021-07-11", promo="ROH",
         event="ROH", opponent="Tony Deppen",
         stip="Title change, second reign", title="ROH World Television Championship"),
    dict(result="L", date="2021-11-19", promo="ROH",
         event="ROH", opponent="Dalton Castle",
         stip="The second reign ends", title="ROH World Television Championship"),
    # ---- WWE / NXT
    dict(result="L", date="2023-04-01", promo="WWE",
         event="NXT", opponent="Five-way field",
         stip="Five-way, his first NXT title shot", title="NXT North American Championship"),
    dict(result="L", date="2023-05-28", promo="WWE",
         event="NXT", opponent="Noam Dar",
         stip="Heritage Cup rules", title="NXT Heritage Cup"),
    dict(result="L", date="2023-11-25", promo="WWE",
         event="Survivor Series: WarGames", opponent="Santos Escobar",
         stip="Singles", title=""),
    dict(result="W", date="2023-12-09", promo="WWE", landmark=True,
         event="NXT Deadline", opponent="Dominik Mysterio",
         stip="Title change, first WWE championship", title="NXT North American Championship"),
    dict(result="L", date="2024-01-09", promo="WWE",
         event="NXT", opponent="Oba Femi",
         stip="The 31-day reign ends", title="NXT North American Championship"),
    dict(result="L", date="2024-02-04", promo="WWE",
         event="NXT Vengeance Day", opponent="Oba Femi",
         stip="Rematch", title="NXT North American Championship"),
    dict(result="W", date="2024-11-15", promo="WWE", landmark=True,
         event="WWE Speed (taped, aired Nov 20)", opponent="Andrade",
         stip="Title change", title="WWE Speed Championship"),
    # ---- 2025: Speed loss and the AAA return
    dict(result="L", date="2025-05-05", promo="WWE",
         event="WWE Speed", opponent="El Grande Americano",
         stip="The Speed reign ends", title="WWE Speed Championship"),
    dict(result="L", date="2025-08-16", promo="AAA",
         event="Triplemanía XXXIII", opponent="Four-way field",
         stip="Four-way", title="AAA Mega Championship"),
    dict(result="W", date="2025-09-27", promo="AAA",
         event="AAA", opponent="El Hijo del Vikingo & El Grande Americano",
         stip="Triple threat, earns a title shot", title=""),
    dict(result="W", date="2025-10-20", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="The Judgment Day",
         stip="Tag, with AJ Styles, title change", title="World Tag Team Championship"),
    dict(result="L", date="2025-10-25", promo="AAA",
         event="Héroes Inmortales XVII", opponent="Dominik Mysterio",
         stip="Singles title challenge", title="AAA Mega Championship"),
    dict(result="W", date="2025-12-13", promo="WWE", type="tag",
         event="Saturday Night's Main Event", opponent="Je'Von Evans & Leon Slater",
         stip="Tag, with AJ Styles", title=""),
    dict(result="L", date="2025-12-29", promo="WWE", type="tag",
         event="Raw", opponent="The Usos",
         stip="Tag, with AJ Styles, the 70-day reign ends", title="World Tag Team Championship"),
    dict(result="L", date="2026-01-31", promo="WWE",
         event="Royal Rumble", opponent="The 2026 Royal Rumble field",
         stip="Entered No. 19, eliminated by Bronson Reed", title=""),
    dict(result="L", date="2026-03-02", promo="WWE", landmark=True,
         event="Raw, Indianapolis", opponent="Gunther",
         stip="Singles, Gunther pulls his mask off and wins by sleeper", title=""),
    dict(result="L", date="2026-03-16", promo="WWE",
         event="Raw", opponent="Penta",
         stip="Singles title challenge", title="Intercontinental Championship"),
    dict(result="L", date="2026-04-19", promo="WWE", landmark=True,
         event="WrestleMania 42 Night 2",
         opponent="Penta, Je'Von Evans, Rey Mysterio, Rusev & JD McDonagh",
         stip="Six-man ladder match, Penta retains", title="Intercontinental Championship"),
    dict(result="W", date="2026-08-17", promo="WWE",
         event="Raw", opponent="El Hijo de Dr. Wagner Jr.",
         stip="World title No. 1 Contender's Tournament quarterfinal", title=""),
    dict(result="L", date="2026-08-24", promo="WWE",
         event="Raw", opponent="Rey Fenix",
         stip="Tournament semifinal", title=""),
    dict(result="W", date="2026-08-31", promo="WWE",
         event="Raw", opponent="Ethan Page",
         stip="Singles, earns an Intercontinental title match", title=""),
    dict(result="L", date="2026-09-14", promo="WWE", landmark=True,
         event="Raw, Mexico City", opponent="Chad Gable",
         stip="Submits to the ankle lock; Gable raises his hand after",
         title="Intercontinental Championship"),
    dict(result="L", date="2026-10-19", promo="WWE",
         event="Raw, San Diego", opponent="Chad Gable & Rey Mysterio",
         stip="Triple threat main event, Gable pins Mysterio",
         title="Intercontinental Championship"),
    dict(result="L", date="2026-11-02", promo="WWE", type="tag",
         event="Raw, Brooklyn", opponent="The Vision",
         stip="Six-man, with Penta & Je'Von Evans", title=""),
]

DATA = dict(
    slug="dragon-lee",
    name="Dragon Lee",
    realname="Emmanuel Mu&ntilde;oz Gonz&aacute;lez",
    epithet="El Ni&ntilde;o Maravilla",
    hook="Record, Titles & the Masks",
    art="dragon-lee",

    meta_desc=("Dragon Lee, the luchador from Tala, Jalisco: CMLL lightweight champion, IWGP "
               "Junior Heavyweight champion, two-time ROH TV champion, and in WWE the NXT North "
               "American, Speed and World Tag Team champion. Full sourced record and career."),
    og_desc=("Two masks won in CMLL, the IWGP Junior title at Madison Square Garden weekend, ROH "
             "TV gold, and three WWE titles, including tag gold with AJ Styles. All sourced."),
    tw_desc="Dragon Lee: three WWE titles, two masks won, four Intercontinental shots in 2026.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2014",
    height_imp="5&#8242;7&#8243;",
    weight_lb="165",
    vitals_tagline="El Ni&ntilde;o Maravilla",
    support_note="Merch &middot; Profile &middot; Social",
    sp_items=[
        dict(ic="DL", title="WWE Shop", sub="Official gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="X", title="@dragonlee95", sub="His X account, linked by WWE.com",
             tag="Follow", href="https://x.com/dragonlee95"),
        dict(ic="IG", title="@dragonlee95oficial", sub="Instagram, linked by WWE.com",
             tag="Follow", href="https://www.instagram.com/dragonlee95oficial/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/dragon-lee"),
    ],
    x_url="https://x.com/dragonlee95",
    ig_url="https://www.instagram.com/dragonlee95oficial/",

    # ---------------------------------------------------------------- hero
    hero_kick="Ryu Lee in Japan &middot; the second Dragon Lee &middot; son of La Bestia del Ring",
    hero_tag="Tala, Jalisco &middot; <em>CMLL &middot; NJPW &middot; ROH &middot; AAA &middot; "
             "WWE &middot; 2014&ndash;present</em>",
    now_label="NOW",
    now_bold="Raw, re-signed",
    now_tail=(" &middot; a new multi-year WWE deal reported October 21, 2026, length "
              "unconfirmed; four Intercontinental title shots this year, none won; last seen in "
              "a November 2 six-man loss to The Vision in Brooklyn"),
    hstats=[
        dict(value="3", x=True,  label="WWE Titles"),
        dict(value="2", x=False, label="Masks Won"),
        dict(value="4", x=False, label="IC Shots in 2026"),
        dict(value="2014", x=False, label="Debut Year"),
    ],
    ghost_link="From Tala, Jalisco to three WWE championships",
    vlabel="Est. 2014 &middot; Tala, Jalisco",
    mono="DL",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Dragon Lee</b> is a second-generation luchador from Tala, Jalisco, the son of La "
        "Bestia del Ring and the younger brother of Rush and Dralístico. He debuted in CMLL on "
        "January 1, 2014 and was the Wrestling Observer&rsquo;s Rookie of the Year that same "
        "year. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">WWE championships: NXT North American, WWE Speed, and World Tag Team with AJ Styles</span></span>'
        "In CMLL he won two masks and two lightweight title reigns. In New Japan he won the IWGP "
        "Junior Heavyweight Championship. In Ring of Honor he held the Television title twice. "
        "WWE announced his signing on December 28, 2022, and since then he has won the NXT "
        "North American Championship, the WWE Speed Championship and the World Tag Team "
        "Championship.",

        "His 2026 has been a long chase for the Intercontinental Championship. He lost to "
        "Penta on Raw on March 16, lost the six-man ladder match at WrestleMania 42, then lost "
        "to Chad Gable in Mexico City on September 14 and in a triple threat with Rey Mysterio "
        "in San Diego on October 19. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">0</span>'
        '<span class="pull-cap">wins in four Intercontinental title matches in 2026</span></span>'
        "In Mexico City he went through the announce desk with a tope con hilo and submitted "
        "to the ankle lock. Gable raised his hand afterward. Two days after the San Diego match, "
        "PWInsider reported a new multi-year WWE contract.",

        "A few things on this page need a note. He is the second Dragon Lee. The first was his "
        "brother Carlos, who debuted in 2011 and, per Wikipedia, took the Místico character in "
        "2012 before becoming Dralístico. Our research brief gave his real name as Rubén "
        "Muñoz. Wikipedia gives Emmanuel Muñoz González, no source we opened says Rubén, and "
        "this page uses Wikipedia&rsquo;s form. The contract length is a report, not a "
        "confirmed figure: the belief is five years. And Wikipedia describes his last New "
        "Japan match, on February 9, 2020, in words that read like a title loss to Hiromu "
        "Takahashi. Will Ospreay held that belt from June 2019 and Takahashi won it at Wrestle "
        "Kingdom 14, so it was a failed challenge, and the record says so.",

        "The road ran through Arena México first. He beat Kamaitachi in a mask match on March "
        "20, 2015 and took the CMLL World Lightweight Championship from Virus on April 5. He "
        "won La Máscara&rsquo;s mask at the 83rd Anniversary Show on September 2, 2016. In "
        "Japan the Kamaitachi rivalry became a rivalry with Hiromu Takahashi. As Dragon Lee he "
        "won the IWGP Junior title in a triple threat over Taiji Ishimori and Bandido on April "
        "6, 2019, and lost it to Will Ospreay at Dominion that June. CMLL fired him and Rush in "
        "September 2019. He won the ROH Television title from Shane Taylor at Final Battle that "
        "December, and on January 5, 2020 he and Takahashi beat Jushin Liger in Liger&rsquo;s "
        "retirement match.",

        "WWE came next. He debuted in NXT at Roadblock on March 7, 2023, beat Dominik Mysterio "
        "for the North American title at Deadline on December 9, and lost it to Oba Femi 31 "
        "days later. He joined the Latino World Order alongside Rey Mysterio in March 2024 and "
        "was attacked backstage before WrestleMania XL. Carlito was later revealed as the "
        "attacker. He won the Speed title from Andrade that November. In October 2025 he and "
        "AJ Styles beat The Judgment Day for the World Tag Team Championship and held it 70 "
        "days. When Gunther retired Styles at the 2026 Royal Rumble, Dragon Lee stood up for "
        "him. Gunther answered on March 2 by tearing off his mask in Indianapolis. He wrestles "
        "now with the Styles Clash, which he says Styles gave him permission to use.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["WWE", "AAA", "ROH", "NJPW", "CMLL"],
        promo_labels={"WWE": "WWE", "AAA": "AAA", "ROH": "ROH", "NJPW": "NJPW",
                      "CMLL": "CMLL"},
        stats=[
            ("3",    "WWE titles"),
            ("2",    "Masks won"),
            ("2",    "ROH TV reigns"),
            ("70",   "Day World Tag reign"),
            ("31",   "Day NXT NA reign"),
            ("2014", "Debut year"),
        ],
        lead=("Thirty-six documented matches across five promotions: the mask matches, the "
              "title changes, and the full 2026 Intercontinental chase through November 2. "
              "This is a selected ledger, not a career count. No verified win&ndash;loss total "
              "exists, and none is invented. His ROH tag reigns, his AAA tag reign and his AEW "
              "debut are in Titles and Career instead, because no opened source names the "
              "opponents. The Speed title row uses the taping date. Filter by promotion, tap a "
              "column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",        "WWE titles"),
            ("2&times;", "CMLL lightweight"),
            ("2&times;", "ROH Television"),
            ("1",        "IWGP Junior reign"),
        ],
        lead=("Gold in five promotions across eleven years. End dates are given where an "
              "opened source gives them, and marked where it does not."),
        rows=[
            dict(ic="T", name="World Tag Team Championship", count="1",
                 sub="October 20 &ndash; December 29, 2025, with AJ Styles &middot; won from "
                     "The Judgment Day on Raw, lost to The Usos on Raw &middot; <b>70 days</b>"),
            dict(ic="S", name="WWE Speed Championship", count="1",
                 sub="Won from Andrade on an episode taped November 15, 2024 and streamed "
                     "November 20 &middot; lost to El Grande Americano, dated May 5, 2025 by "
                     "Wikipedia"),
            dict(ic="N", name="NXT North American Championship", count="1",
                 sub="December 9, 2023 &ndash; January 9, 2024 &middot; won from Dominik "
                     "Mysterio at NXT Deadline, lost to Oba Femi &middot; <b>31 days</b> "
                     "&middot; his first WWE title"),
            dict(ic="J", name="IWGP Junior Heavyweight Championship", count="1",
                 sub="April 6 &ndash; June 9, 2019 &middot; won in a triple threat over Taiji "
                     "Ishimori and Bandido at G1 Supercard, lost to Will Ospreay at Dominion "
                     "&middot; the third Mexican to hold it"),
            dict(ic="R", name="ROH World Television Championship", count="2",
                 sub="December 13, 2019, from Shane Taylor at Final Battle, lost March 26, "
                     "2021 to Tracy Williams after a broken eardrum &middot; regained July 11, "
                     "2021 from Tony Deppen, lost November 19, 2021 to Dalton Castle"),
            dict(ic="K", name="ROH World Tag Team Championship", count="2",
                 sub="With Kenny King of La Facción Ingobernable &middot; won February 26, "
                     "2021 and again September 10, 2021, lost November 14, 2021"),
            dict(ic="L", name="CMLL World Lightweight Championship", count="2",
                 sub="Won from Virus April 5, 2015 &middot; regained from Kamaitachi March 4, "
                     "2016 &middot; end dates not given in the opened source"),
            dict(ic="W", name="CMLL World Welterweight Championship", count="1",
                 sub="Won from Mephisto March 19, 2019, months before CMLL fired him"),
            dict(ic="A", name="AAA World Tag Team Championship", count="1",
                 sub="December 28, 2022, with his brother Dralístico &middot; vacated in "
                     "January 2023 when he left for WWE"),
            dict(ic="+", name="Independent titles and honors", count="&mdash;",
                 sub="The Crash and Kaoz tag titles with Dralístico, MLA Heavyweight "
                     "(dates not given) &middot; King of Indies 2018 and 2022 &middot; Mas "
                     "Lucha Supremo 2022 &middot; Wrestling Observer Rookie of the Year 2014"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="Three units, each tied to a title.",
        cards=[
            dict(era="WWE &middot; 2025",
                 name="AJ Styles &amp; Dragon Lee",
                 members="AJ Styles, Dragon Lee",
                 desc="World Tag Team Champions for 70 days, October 20 to December 29, 2025. "
                      "They beat Je'Von Evans and Leon Slater at Saturday Night's Main Event "
                      "on December 13 and lost the titles to The Usos on Raw. After Gunther "
                      "retired Styles at the 2026 Royal Rumble, Lee kept the Styles Clash in "
                      "his set with Styles' permission."),
            dict(era="WWE &middot; 2024&ndash;",
                 name="Latino World Order",
                 members="Rey Mysterio, Dragon Lee and others",
                 desc="He joined in March 2024. A backstage attack kept him off WrestleMania "
                      "XL, and Andrade took his place. He returned beside Rey Mysterio on "
                      "SmackDown on April 26, Carlito was revealed as the attacker, and the "
                      "LWO went to Raw in the 2024 draft."),
            dict(era="ROH &middot; 2019&ndash;21",
                 name="La Facción Ingobernable",
                 members="Dragon Lee, Kenny King and others",
                 desc="His Ring of Honor stable. He and Kenny King won the ROH World Tag Team "
                      "Championship twice in 2021 while Lee also carried the Television "
                      "title."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="The same mask under three names, plus one name that belonged to his brother first.",
        cards=[
            dict(mono="D1", era="CMLL &middot; 2011&ndash;12", name="The first Dragon Lee",
                 desc="Not him. His older brother Carlos debuted as Dragon Lee in 2011 and, "
                      "per Wikipedia, took the Místico character in 2012. He wrestles today as "
                      "Dralístico. Any pre-2014 Dragon Lee result belongs to Carlos."),
            dict(mono="DL", era="CMLL, ROH, AAA &middot; 2014&ndash;", name="Dragon Lee",
                 desc="The second holder of the name, debuting January 1, 2014. Two masks "
                      "won, CMLL lightweight and welterweight gold, ROH Television and tag "
                      "titles, and AAA tag gold with Dralístico."),
            dict(mono="RL", era="NJPW &middot; 2019&ndash;20", name="Ryu Lee",
                 desc="His New Japan name from December 2019. As Ryu Lee he teamed with Hiromu "
                      "Takahashi in Jushin Liger's retirement match on January 5, 2020, then "
                      "challenged Takahashi in his final NJPW match."),
            dict(mono="WW", era="WWE &middot; 2023&ndash;present", name="Dragon Lee in WWE",
                 desc="NXT from March 2023, then SmackDown and Raw. WWE.com bills him at 5 ft "
                      "7 in and 165 lb from Tala, Jalisco, with the Dragon Driver as his "
                      "signature. Gunther pulled the mask off on March 2, 2026; it was back on "
                      "for every match after."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Arena México to Raw in eleven years.",
        rows=[
            dict(year="2014", title="Debut and Rookie of the Year",
                 desc="Debuts January 1 in La Copa Junior, teams with Rush in the Gran "
                      "Alternativa, and wins the Wrestling Observer Rookie of the Year award."),
            dict(year="2015", title="Kamaitachi's mask, first title",
                 desc="Unmasks Kamaitachi on March 20 and wins the CMLL World Lightweight "
                      "Championship from Virus on April 5."),
            dict(year="2016", title="A second mask, a first ROH date",
                 desc="Regains the lightweight title from Kamaitachi on March 4, wins La "
                      "Máscara's mask on September 2, and debuts in ROH on September 30."),
            dict(year="2017&ndash;18", title="Super Juniors",
                 desc="Returns to NJPW on January 5, 2017. Goes 4&ndash;3 and 3&ndash;4 in "
                      "two Best of the Super Juniors tournaments. Appears on Exatlon in 2018."),
            dict(year="2019", title="IWGP Junior Champion, then fired",
                 desc="Wins the CMLL welterweight title March 19 and the IWGP Junior title "
                      "April 6, loses it to Will Ospreay June 9, is fired by CMLL with Rush, "
                      "and wins the ROH TV title December 13."),
            dict(year="2020&ndash;21", title="Liger's last match and ROH gold",
                 desc="Teams with Hiromu Takahashi to retire Jushin Liger on January 5, "
                      "2020. In 2021 wins ROH tag gold twice with Kenny King and a second TV "
                      "reign. Last ROH appearance December 11, 2021."),
            dict(year="2022", title="AEW, AAA, then WWE",
                 desc="Debuts in AEW on August 17. Wins the AAA World Tag Team title with "
                      "Dralístico on December 28, the same day WWE announces his signing."),
            dict(year="2023", title="NXT North American Champion",
                 desc="NXT debut at Roadblock on March 7. Feud with Dominik Mysterio from "
                      "August. Beats him for the North American title at Deadline on December "
                      "9."),
            dict(year="2024", title="LWO and the Speed title",
                 desc="Loses the NA title to Oba Femi, joins the LWO, misses WrestleMania XL "
                      "after a backstage attack later pinned on Carlito, moves to Raw, and wins "
                      "the Speed title from Andrade in November."),
            dict(year="2025", title="Tag champion with AJ Styles",
                 desc="Loses the Speed title to El Grande Americano. Returns to AAA in July "
                      "and challenges Dominik Mysterio for the Mega title in October. Wins the "
                      "World Tag Team title with Styles on October 20 and loses it to The "
                      "Usos on December 29."),
            dict(year="2026", title="The Intercontinental chase",
                 desc="Unmasked by Gunther on March 2. Four IC title matches, against Penta "
                      "twice and Chad Gable twice, none won. Tournament semifinalist in "
                      "August. New multi-year deal reported October 21."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who he went to war with.",
        cards=[
            dict(name="Kamaitachi",
                 desc="The rivalry that made him in CMLL. He unmasked Kamaitachi on March 20, "
                      "2015, lost the lightweight title to him, and took it back on March 4, "
                      "2016. Kamaitachi went home to New Japan as Hiromu Takahashi, and the "
                      "feud followed, including a 2018 Phoenix-Plex that injured Takahashi's "
                      "neck."),
            dict(name="Dominik Mysterio",
                 desc="His first WWE title came from Dominik at NXT Deadline on December 9, "
                      "2023, after a feud that started that August. Dominik evened it in AAA, "
                      "beating him for the Mega Championship at Héroes Inmortales XVII on "
                      "October 25, 2025."),
            dict(name="Gunther",
                 desc="Gunther retired AJ Styles at the 2026 Royal Rumble. Lee took Styles' "
                      "side, and on March 2 in Indianapolis Gunther ripped off his mask "
                      "mid-match and choked him out with a sleeper. For a luchador, the "
                      "unmasking is the insult."),
            dict(name="Penta",
                 desc="Rival and partner in the same year. Penta beat him for the "
                      "Intercontinental title on March 16, 2026 and again in the WrestleMania "
                      "42 ladder match. By August they were AAA trios partners with Rey Fenix, "
                      "and on November 2 they lost a six-man together on Raw."),
            dict(name="Chad Gable",
                 desc="Under the El Grande Americano mask, Gable took his Speed title in 2025. "
                      "As himself, Gable beat him for the Intercontinental title in Mexico City "
                      "on September 14, 2026 and again in the San Diego triple threat on "
                      "October 19, then raised his hand."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; TV",
        lead="Off the wrestling cards, on the record.",
        rows=[
            dict(when="2018", title="Exatlon", kind="TV",
                 desc="Competed on the Mexican sports reality show and was eliminated on "
                      "November 20 because of an ear infection. He lost 19 kg (42 lb) during "
                      "the run, per Wikipedia."),
            dict(when="2023", title="ESPN under-30 list", kind="Press",
                 desc="Ranked No. 17 on ESPN's list of the 30 best wrestlers under 30."),
            dict(when="2026", title="The Styles Clash interview", kind="Press",
                 desc="In an April 17 interview he said AJ Styles gave him permission to use "
                      "the Styles Clash."),
            dict(when="2026", title="On X after San Diego", kind="Social",
                 desc="After the October 19 triple threat he wrote that sharing the ring with "
                      "Rey Mysterio was a dream come true and \"really means the world to me.\""),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("3",  "WWE titles"),
            ("2",  "Masks won"),
            ("5",  "Promotions with gold"),
        ],
        rows=[
            dict(name="Wrestling Observer Rookie of the Year, 2014",
                 sub="In his debut year in CMLL."),
            dict(name="Two masks won in CMLL",
                 sub="Kamaitachi on March 20, 2015 and La Máscara on September 2, 2016."),
            dict(name="The third Mexican IWGP Junior Heavyweight Champion",
                 sub="Won April 6, 2019 at G1 Supercard over Taiji Ishimori and Bandido."),
            dict(name="Part of Jushin Liger's final match",
                 sub="With Hiromu Takahashi, Wrestle Kingdom 14, January 5, 2020."),
            dict(name="Champion in five promotions",
                 sub="CMLL, NJPW, ROH, AAA and WWE."),
            dict(name="Three WWE titles in two years",
                 sub="NXT North American (December 2023), WWE Speed (November 2024) and "
                     "World Tag Team with AJ Styles (October 2025)."),
            dict(name="King of Indies, twice",
                 sub="2018 and 2022, plus the 2022 Mas Lucha Supremo tournament."),
        ],
        footnote=("Deliberately absent: a career win-loss total, never verified; star ratings, "
                  "none verified; and an entrance theme credit, not confirmed."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/dragon-lee"),
        dict(k="Wikipedia", v="Full biography",
             href="https://en.wikipedia.org/wiki/Dragon_Lee_(wrestler)"),
        dict(k="Wikipedia", v="Dralístico, the first Dragon Lee",
             href="https://en.wikipedia.org/wiki/Dral%C3%ADstico"),
        dict(k="Wrestling Inc.", v="Gable vs. Dragon Lee, Mexico City",
             href="https://www.wrestlinginc.com/2258569/wwe-raw-chad-gable-dragon-lee-mens-intercontinental-title-retains/"),
        dict(k="Wrestling Inc.", v="The San Diego triple threat",
             href="https://www.wrestlinginc.com/2291844/wwe-raw-dragon-lee-chad-gable-rey-mysterio-triple-threat-reacts-special-means-world/"),
        dict(k="Ringside News", v="Gunther unmasks Dragon Lee",
             href="https://www.ringsidenews.com/gunther-unmasks-dragon-lee-during-ruthless-match-32-wwe-raw"),
        dict(k="Sacnilk", v="New contract report, October 21, 2026",
             href="https://www.sacnilk.com/news/dragon-lee-reportedly-signs-new-multi-year-wwe-contract"),
        dict(k="Fightful", v="Raw results, November 2, 2026",
             href="https://www.fightful.com/wrestling/wwe-raw-results-11-2-2026-solo-sikoa-vs-royce-keys-john-cena-roman-reigns-more/"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is this the same Dragon Lee who wrestled in CMLL in 2011?",
            a="No. That was his older brother Carlos, the first Dragon Lee. Per Wikipedia, "
              "Carlos took the Místico character in 2012 and now wrestles as Dralístico. The "
              "WWE Dragon Lee debuted on January 1, 2014 as the second man under the name.",
            q_ld="Is WWE's Dragon Lee the same Dragon Lee who wrestled in CMLL in 2011?",
            a_ld="No. The first Dragon Lee was his older brother Carlos, who debuted in 2011, "
                 "took the Mistico character in 2012 according to Wikipedia, and now wrestles "
                 "as Dralistico. WWE's Dragon Lee debuted on January 1, 2014 as the second "
                 "wrestler to use the name."),
        dict(
            q="What is Dragon Lee&rsquo;s real name?",
            a="Wikipedia gives <b>Emmanuel Muñoz González</b>. Some briefs call him Rubén "
              "Muñoz, but no source we opened supports that, so this page uses Wikipedia. He "
              "was born May 15, 1995 in Tala, Jalisco, the son of Arturo Muñoz, known as La "
              "Bestia del Ring.",
            q_ld="What is Dragon Lee's real name?",
            a_ld="According to Wikipedia, Dragon Lee's real name is Emmanuel Munoz Gonzalez. "
                 "He was born on May 15, 1995 in Tala, Jalisco, Mexico, and is the son of "
                 "Arturo Munoz, who wrestled as La Bestia del Ring."),
        dict(
            q="What titles has Dragon Lee won in WWE?",
            a="Three. The <b>NXT North American Championship</b> (December 9, 2023 to January "
              "9, 2024), the <b>WWE Speed Championship</b> (won from Andrade in November "
              "2024, lost to El Grande Americano in 2025), and the <b>World Tag Team "
              "Championship</b> with AJ Styles (October 20 to December 29, 2025).",
            q_ld="What titles has Dragon Lee won in WWE?",
            a_ld="Dragon Lee has won three WWE titles: the NXT North American Championship "
                 "from December 9, 2023 to January 9, 2024, the WWE Speed Championship from "
                 "November 2024 to May 2025, and the World Tag Team Championship with AJ "
                 "Styles from October 20 to December 29, 2025."),
        dict(
            q="Has Dragon Lee won the Intercontinental Championship?",
            a="Not yet. He had four Intercontinental title matches in 2026 and lost all four: "
              "to Penta on March 16, in the WrestleMania 42 ladder match, to Chad Gable in "
              "Mexico City on September 14, and in a triple threat with Gable and Rey "
              "Mysterio in San Diego on October 19.",
            q_ld="Has Dragon Lee won the WWE Intercontinental Championship?",
            a_ld="No. As of November 9, 2026, Dragon Lee had challenged for the "
                 "Intercontinental Championship four times in 2026 without winning it: "
                 "against Penta on March 16, in the WrestleMania 42 ladder match, against "
                 "Chad Gable on September 14 in Mexico City, and in a triple threat with "
                 "Gable and Rey Mysterio on October 19."),
        dict(
            q="Did Gunther really unmask Dragon Lee?",
            a="Yes, on the <b>March 2, 2026</b> Raw in Indianapolis. Gunther pulled the mask "
              "off mid-match and won with a sleeper hold. The broadcast did not fully show "
              "his face. It came after Gunther retired AJ Styles at the Royal Rumble and Lee "
              "took Styles&rsquo; side.",
            q_ld="Did Gunther unmask Dragon Lee?",
            a_ld="Yes. On the March 2, 2026 episode of WWE Raw in Indianapolis, Gunther "
                 "pulled off Dragon Lee's mask during their match and won by sleeper hold. "
                 "Dragon Lee's face was not fully shown on television."),
        dict(
            q="Why does Dragon Lee use the Styles Clash?",
            a="He was AJ Styles&rsquo; tag partner and World Tag Team co-champion in 2025. "
              "After Gunther retired Styles at the 2026 Royal Rumble, Lee kept the move. In "
              "an April 2026 interview he said Styles gave him permission. He hit it on "
              "Chad Gable in Mexico City and on Rey Mysterio in San Diego.",
            q_ld="Why does Dragon Lee use the Styles Clash?",
            a_ld="Dragon Lee teamed with AJ Styles and held the World Tag Team Championship "
                 "with him in 2025. After Styles retired at the 2026 Royal Rumble, Lee began "
                 "using the Styles Clash, and in an April 2026 interview he said Styles had "
                 "given him permission."),
        dict(
            q="Who are Dragon Lee&rsquo;s brothers?",
            a="<b>Rush</b>, who debuted in 2008, and <b>Dralístico</b>, who debuted in 2011 "
              "and was the first Dragon Lee. Both were signed to AEW as of 2023. Their father "
              "is La Bestia del Ring, and three uncles, Franco Columbo and Pit Bull I and II, "
              "helped train him.",
            q_ld="Who are Dragon Lee's brothers?",
            a_ld="Dragon Lee's brothers are the wrestlers Rush and Dralistico. Dralistico was "
                 "the first wrestler to use the Dragon Lee name. Their father is Arturo "
                 "Munoz, known as La Bestia del Ring."),
        dict(
            q="Did Dragon Lee re-sign with WWE?",
            a="Reportedly, yes. On October 21, 2026, PWInsider reported that he had agreed "
              "to a new multi-year deal. The belief is five years, but the length is not "
              "confirmed. His original deal was signed in December 2022 and extended by a "
              "year in 2023.",
            q_ld="Did Dragon Lee sign a new WWE contract?",
            a_ld="According to a PWInsider report published October 21, 2026, Dragon Lee "
                 "agreed to a new multi-year WWE contract. The belief is that it runs five "
                 "years, but the length has not been confirmed."),
        dict(
            q="What was Dragon Lee called in New Japan?",
            a="He wrestled as Dragon Lee in NJPW from 2016 and won the IWGP Junior "
              "Heavyweight Championship under that name in April 2019. From December 2019 "
              "he worked as <b>Ryu Lee</b>, the name he used in Jushin Liger&rsquo;s "
              "retirement match and his last NJPW match in February 2020.",
            q_ld="What name did Dragon Lee use in New Japan Pro-Wrestling?",
            a_ld="Dragon Lee competed in NJPW under his own name from 2016, winning the IWGP "
                 "Junior Heavyweight Championship in April 2019, and as Ryu Lee from "
                 "December 2019 until his final NJPW match in February 2020."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Emmanuel Mu&ntilde;oz Gonz&aacute;lez",
             sub="per Wikipedia &middot; &ldquo;Rub&eacute;n&rdquo; unsupported"),
        dict(label="Born", value="May 15, 1995", sub="Tala, Jalisco &middot; age 31"),
        dict(label="Billed from", value="Tala, Jalisco, Mexico"),
        dict(label="Height", value="5&#8242;7&#8243;", sub="per WWE.com &middot; 1.71 m per Wikipedia"),
        dict(label="Weight", value="165 lb", sub="75 kg"),
        dict(label="Debut", value="January 1, 2014", sub="CMLL, La Copa Junior"),
        dict(label="Family", value="Son of La Bestia del Ring",
             sub="brother of Rush and Dral&iacute;stico"),
        dict(label="Signature", value="Dragon Driver &middot; Operation Dragon &middot; Styles Clash"),
        dict(label="Ring names", value="Dragon Lee &middot; Ryu Lee &middot; Drago",
             sub="Ryu Lee in NJPW from December 2019"),
        dict(label="Brand", value="Raw"),
        dict(label="Also known as", value="El Ni&ntilde;o Maravilla"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1995-05-15",
    bornplace="Tala, Jalisco, Mexico",
    nationality="Mexico",
    height_cm=171,
    weight_kg=75,
    ld=dict(
        alternateName=["Ryu Lee", "Drago", "El Nino Maravilla", "Dragon Lee II"],
        award=["World Tag Team Championship (1 reign, with AJ Styles)",
               "WWE Speed Championship (1 reign)",
               "NXT North American Championship (1 reign)",
               "IWGP Junior Heavyweight Championship (1 reign)",
               "ROH World Television Championship (2 reigns)",
               "ROH World Tag Team Championship (2 reigns, with Kenny King)",
               "CMLL World Lightweight Championship (2 reigns)",
               "CMLL World Welterweight Championship (1 reign)",
               "AAA World Tag Team Championship (1 reign, with Dralistico)",
               "Wrestling Observer Newsletter Rookie of the Year (2014)"],
        knowsAbout=["Professional wrestling", "Lucha libre", "WWE", "CMLL",
                    "New Japan Pro-Wrestling", "Ring of Honor", "AAA"],
        description="Dragon Lee is a Mexican luchador signed to WWE's Raw brand, the second "
                    "wrestler to use the name after his brother Dralistico. A former CMLL "
                    "World Lightweight, IWGP Junior Heavyweight and ROH World Television "
                    "Champion, he has won the NXT North American Championship, the WWE Speed "
                    "Championship and the World Tag Team Championship with AJ Styles in WWE.",
        sameAs=["https://en.wikipedia.org/wiki/Dragon_Lee_(wrestler)",
                "https://www.wwe.com/superstars/dragon-lee"],
    ),
)
