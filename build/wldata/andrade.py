# -*- coding: utf-8 -*-
"""Andrade El Idolo - dossier data.

Compiled November 9, 2026, FROM data/andrade.md (every claim is sourced there).
New page: no old Wrestle Lore page existed to harvest. Status was searched, not
recalled: he lost the AEW National Championship to Tommaso Ciampa on Collision,
aired live from the Norwegian Jewel in Miami on November 7, 2026 (POST
Wrestling), after a 104-day reign. He still holds the AEW World title shot he
won in the All In Casino Gauntlet on August 30, 2026; no report found says it
has been used.

Sections and deliberate omissions:
  * Slot 5 is "before": CMLL, the masks and NJPW, the decade before WWE.
  * Slot 10 is "feats".
  * No Signature section. The only sourced star rating is Dave Meltzer's five
    stars for TakeOver: Philadelphia, and one card would be a thin grid. It is
    stated in the feats and the FAQ instead.
  * No walk-out theme band: no entrance-theme credit was verified this pass.
  * No x_url / ig_url: handles not verified this pass.
  * No world_titles in the identity bar. He has never held a WWE, AEW or NJPW
    top heavyweight title; counting the NXT or CMLL Universal title as a
    "world title" would be a judgment call the sources do not make.
  * Media is retitled "Interviews & Coverage": no film, TV or video-game credit
    was verified, so the rows are sourced interviews and features.
  * No career win-loss total. record.total is the honest row count.
  * The child revealed in February 2025 is not named (private family detail).
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- CMLL / NJPW (2007-2015)
    dict(result="W", date="2007-11-27", promo="CMLL", landmark=True,
         event="CMLL", opponent="Hajime Ohara",
         stip="Singles. Youngest champion in the title's history, at 18",
         title="NWA World Welterweight Championship"),
    dict(result="W", date="2011-03-13", promo="CMLL",
         event="CMLL", opponent="Mephisto",
         stip="Singles", title="NWA World Historic Welterweight Championship"),
    dict(result="W", date="2011-09-16", promo="CMLL", landmark=True,
         event="CMLL", opponent="Averno",
         stip="Tournament final", title="CMLL Universal Championship"),
    dict(result="W", date="2012-12-14", promo="CMLL",
         event="CMLL", opponent="Tama Tonga",
         stip="La Copa Junior final", title="La Copa Junior"),
    dict(result="W", date="2013-05-31", promo="NJPW", landmark=True,
         event="Mexico City", opponent="Shinsuke Nakamura",
         stip="Singles. Title won in Mexico", title="IWGP Intercontinental Championship"),
    dict(result="L", date="2013-07-20", promo="NJPW",
         event="NJPW, Japan", opponent="Shinsuke Nakamura",
         stip="Rematch. Ended a 50-day reign", title="IWGP Intercontinental Championship"),
    dict(result="W", date="2013-09-13", promo="CMLL", landmark=True,
         event="CMLL", opponent="Volador Jr.",
         stip="Mask vs. mask. Volador Jr. unmasked", title=""),
    dict(result="W", date="2014-06-06", promo="CMLL",
         event="CMLL", opponent="Volador Jr.",
         stip="Singles. Second reign", title="NWA World Historic Welterweight Championship"),
    dict(result="L", date="2014-08-01", promo="CMLL",
         event="Juicio Final", opponent="Volador Jr.",
         stip="Rematch", title="NWA World Historic Welterweight Championship"),
    dict(result="L", date="2014-08-31", promo="CMLL",
         event="CMLL", opponent="Ultimo Guerrero",
         stip="Singles", title="NWA World Historic Middleweight Championship"),
    dict(result="L", date="2015-09-18", promo="CMLL", landmark=True,
         event="CMLL 82nd Anniversary Show", opponent="Atlantis",
         stip="Mask vs. mask at Arena Mexico. Lost the La Sombra mask; last CMLL match",
         title=""),
    # ---- WWE / NXT (2016-2021)
    dict(result="W", date="2017-08-19", promo="WWE",
         event="NXT TakeOver: Brooklyn III", opponent="Johnny Gargano",
         stip="Singles", title=""),
    dict(result="W", date="2017-11-18", promo="WWE", landmark=True,
         event="NXT TakeOver: WarGames", opponent="Drew McIntyre",
         stip="Singles. First WWE title", title="NXT Championship"),
    dict(result="W", date="2018-01-27", promo="WWE", landmark=True,
         event="NXT TakeOver: Philadelphia", opponent="Johnny Gargano",
         stip="Singles. Five stars from Dave Meltzer; NXT Match of the Year 2018",
         title="NXT Championship"),
    dict(result="L", date="2018-04-07", promo="WWE", landmark=True,
         event="NXT TakeOver: New Orleans", opponent="Aleister Black",
         stip="Singles. Ended a 140-day reign", title="NXT Championship"),
    dict(result="W", date="2019-12-26", promo="WWE", landmark=True,
         event="House show, Madison Square Garden", opponent="Rey Mysterio",
         stip="Singles", title="WWE United States Championship"),
    dict(result="L", date="2020-05-25", promo="WWE",
         event="Raw", opponent="Apollo Crews",
         stip="Singles. Ended a 151-day reign; date derived from the reign length",
         title="WWE United States Championship"),
    dict(result="L", date="2020-08-23", promo="WWE", type="tag",
         event="SummerSlam", opponent="The Street Profits",
         stip="Tag, with Angel Garza", title="Raw Tag Team Championship"),
    dict(result="L", date="2020-09-27", promo="WWE", type="tag",
         event="Clash of Champions", opponent="The Street Profits",
         stip="Tag, with Angel Garza", title="Raw Tag Team Championship"),
    # ---- AEW, first run (2021-2023)
    dict(result="W", date="2021-07-07", promo="AEW", landmark=True,
         event="Dynamite: Road Rager", opponent="Matt Sydal",
         stip="Singles. AEW in-ring debut", title=""),
    dict(result="L", date="2021-08-14", promo="AAA",
         event="Triplemania XXIX", opponent="Kenny Omega",
         stip="Singles", title="AAA Mega Championship"),
    dict(result="W", date="2021-09-10", promo="AEW",
         event="AEW", opponent="PAC",
         stip="Singles. Attacked Chavo Guerrero afterward", title=""),
    dict(result="W", date="2022-07-31", promo="JCP", type="tag", landmark=True,
         event="Ric Flair's Last Match, Nashville", opponent="Jeff Jarrett & Jay Lethal",
         stip="Tag, with Ric Flair, his father-in-law at the time", title=""),
    dict(result="W", date="2023-06-17", promo="AEW",
         event="Collision", opponent="Buddy Matthews",
         stip="Singles. Return from a torn pectoral, as a fan favorite", title=""),
    dict(result="L", date="2023-12-30", promo="AEW",
         event="Worlds End", opponent="Miro",
         stip="Singles. Last match of the first AEW run", title=""),
    # ---- WWE return (2024-2025)
    dict(result="L", date="2024-01-27", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 2024 Rumble field",
         stip="Surprise return. Eliminated by Bronson Reed", title=""),
    dict(result="W", date="2024-04-06", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XL Night 1", opponent="Dominik Mysterio & Santos Escobar",
         stip="Tag, with Rey Mysterio. Jason Kelce and Lane Johnson helped", title=""),
    dict(result="W", date="2024-06-07", promo="WWE",
         event="WWE Speed (taped; aired June 14)", opponent="Ricochet",
         stip="Singles", title="WWE Speed Championship"),
    dict(result="L", date="2024-07-06", promo="WWE", type="tag",
         event="Money in the Bank", opponent="The ladder match field",
         stip="Money in the Bank ladder match", title=""),
    dict(result="NC", date="2024-10-25", promo="WWE",
         event="SmackDown", opponent="Carmelo Hayes",
         stip="Game 7 of a best-of-seven. LA Knight refereed and attacked both; series 3-3-1",
         title=""),
    dict(result="L", date="2024-11-02", promo="WWE", type="tag",
         event="Crown Jewel", opponent="LA Knight & Carmelo Hayes",
         stip="Triple threat. Knight won", title="WWE United States Championship"),
    dict(result="L", date="2024-11-15", promo="WWE",
         event="WWE Speed (taped; aired November 20)", opponent="Dragon Lee",
         stip="Singles. Ended a 161-day reign", title="WWE Speed Championship"),
    dict(result="L", date="2025-04-18", promo="WWE", type="tag",
         event="SmackDown", opponent="Carmelo Hayes",
         stip="Andre the Giant Memorial Battle Royal. Final two; eliminated last",
         title="Andre the Giant Memorial Trophy"),
    dict(result="L", date="2025-08-03", promo="WWE", type="tag",
         event="SummerSlam Night 2", opponent="The six-team field",
         stip="Six-pack TLC tag, with Rey Fenix. Last WWE match",
         title="WWE Tag Team Championship"),
    # ---- AEW and NJPW (2026)
    dict(result="W", date="2026-01-28", promo="AEW",
         event="Dynamite", opponent="Swerve Strickland",
         stip="Singles. Three weeks into the AEW return", title=""),
    dict(result="L", date="2026-02-14", promo="AEW",
         event="Grand Slam Australia", opponent="Hangman Page",
         stip="Number one contender's match", title="AEW World Championship"),
    dict(result="L", date="2026-02-27", promo="NJPW",
         event="The New Beginning USA, Trenton", opponent="Yota Tsuji",
         stip="Singles. Lost by submission", title="IWGP Global Heavyweight Championship"),
    dict(result="L", date="2026-04-12", promo="AEW",
         event="Dynasty", opponent="Darby Allin",
         stip="Winner earned an AEW World title shot", title=""),
    dict(result="W", date="2026-05-03", promo="NJPW", landmark=True,
         event="Wrestling Dontaku Night 1, Fukuoka", opponent="Yota Tsuji",
         stip="Rematch, won with The Message. Ended Tsuji's 202-day reign",
         title="IWGP Global Heavyweight Championship"),
    dict(result="L", date="2026-06-14", promo="NJPW",
         event="Dominion 6.14, Osaka-jo Hall", opponent="Shota Umino",
         stip="Singles. Ended a 42-day reign", title="IWGP Global Heavyweight Championship"),
    dict(result="W", date="2026-07-26", promo="AEW", landmark=True,
         event="Redemption, Montreal", opponent="Mark Davis",
         stip="Singles. Spinning elbow, then a DDT; fourth champion in the title's history",
         title="AEW National Championship"),
    dict(result="W", date="2026-08-05", promo="AEW", type="tag",
         event="Grand Slam Mexico", opponent="Komander & Tommaso Ciampa",
         stip="Three-way", title=""),
    dict(result="W", date="2026-08-30", promo="AEW", type="tag", landmark=True,
         event="All In: London, Wembley Stadium", opponent="The Casino Gauntlet field",
         stip="Entered first; pinned Nick Wayne. Earned a future AEW World title match",
         title="Casino Gauntlet"),
    dict(result="W", date="2026-09-05", promo="AEW",
         event="Collision", opponent="Gabe Kidd",
         stip="Singles. Won with The DM", title="AEW National Championship"),
    dict(result="W", date="2026-09-26", promo="AEW",
         event="All Out, Hoffman Estates", opponent="PAC",
         stip="Opening match. PAC's last match", title="AEW National Championship"),
    dict(result="W", date="2026-10-17", promo="AEW", landmark=True,
         event="WrestleDream", opponent="Tommaso Ciampa",
         stip="Singles, 21:00. Widow's Bell on the belt, then Dia de los Muertos",
         title="AEW National Championship"),
    dict(result="L", date="2026-11-07", promo="AEW", landmark=True,
         event="Collision, Norwegian Jewel, Miami", opponent="Tommaso Ciampa",
         stip="Rematch in an outdoor ring at sea. Ended a 104-day reign; most recent documented match",
         title="AEW National Championship"),
]

DATA = dict(
    slug="andrade",
    name="Andrade El Idolo",
    realname="Manuel Alfonso Andrade Oropeza",
    epithet="El Idolo",
    hook="La Sombra, NXT Champion & AEW Gold",
    art="andrade",

    meta_desc=("Andrade El Idolo: La Sombra in CMLL, IWGP Intercontinental Champion, NXT "
               "Champion, WWE US Champion and AEW National Champion. The sourced record, the "
               "mask loss to Atlantis and TakeOver: Philadelphia."),
    og_desc=("La Sombra lost his mask in 2015 and won the NXT title two years later. Then WWE, "
             "AEW, WWE again, and AEW National Champion in 2026."),
    tw_desc="Andrade: CMLL, NJPW, NXT, WWE and AEW champion. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2003",
    height_imp="5&#8242;9&#8243;",
    weight_lb="230",
    vitals_tagline="El Idolo",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="WWE", title="WWE Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/andrade"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Andrade_El_Idolo"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="La Sombra in CMLL &middot; IWGP Intercontinental Champion &middot; NXT Champion "
              "&middot; WWE US Champion &middot; AEW National Champion",
    hero_tag="Gomez Palacio, Durango, Mexico &middot; <em>CMLL 2007&ndash;2015, WWE "
             "2015&ndash;2021, AEW 2021&ndash;2023, WWE 2024&ndash;2025, AEW and NJPW 2026</em>",
    now_label="NOW",
    now_bold="AEW, with a World title shot in hand",
    now_tail=(" &middot; lost the AEW National Championship to Tommaso Ciampa on the November 7, "
              "2026 Collision after 104 days; still holds the Casino Gauntlet contract"),
    hstats=[
        dict(value="140", x=False, label="Day NXT Title Reign"),
        dict(value="104", x=False, label="Day AEW National Reign"),
        dict(value="5",   x=True,  label="Promotions With Singles Gold"),
        dict(value="13",  x=False, label="Age At Debut"),
    ],
    ghost_link="From La Sombra's mask to NXT Champion",
    vlabel="Est. 2003 &middot; Gomez Palacio, Durango",
    mono="AN",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Andrade El Idolo</b> started young. He debuted on October 3, 2003 for his family's "
        "promotion in Durango as Brillante Jr., a month before his 14th birthday. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">18</span>'
        '<span class="pull-cap">his age when he won the NWA World Welterweight title in 2007, the youngest champion</span></span>'
        "CMLL brought him in as Brillante in February 2007 and renamed him La Sombra that June. "
        "That November he beat Hajime Ohara for the NWA World Welterweight Championship and became "
        "its youngest champion, at 18.",

        "As La Sombra he won almost everything CMLL offered: the CMLL Universal Championship in "
        "2011, both NWA World Historic titles, the World Tag Team title with Volador Jr. and the "
        "World Trios title. On May 31, 2013 he beat Shinsuke Nakamura in Mexico City for NJPW's "
        "IWGP Intercontinental Championship and held it 50 days. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2015</span>'
        '<span class="pull-cap">Atlantis took the La Sombra mask at the CMLL 82nd Anniversary Show</span></span>'
        "He took the masks of El Felino, Olimpico and Volador Jr. On September 18, 2015 he lost "
        "his own to Atlantis at the CMLL 82nd Anniversary Show. It was his last CMLL match.",

        "WWE signed him that November. As Andrade \"Cien\" Almas, with Zelina Vega at his side, he "
        "beat Drew McIntyre for the NXT Championship at TakeOver: WarGames on November 18, 2017. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">&#9733;5</span>'
        '<span class="pull-cap">Dave Meltzer\'s rating for Almas vs. Gargano at TakeOver: Philadelphia</span></span>'
        "His defense against Johnny Gargano at TakeOver: Philadelphia on January 27, 2018 got five "
        "stars from Dave Meltzer and won NXT Match of the Year. Aleister Black ended the reign at "
        "140 days. On the main roster he took the United States title from Rey Mysterio at a "
        "Madison Square Garden house show on December 26, 2019 and held it 151 days. WWE granted "
        "his requested release in March 2021.",

        "The moves between companies need a careful read. AEW signed him in June 2021 and his "
        "contract ran out at the end of 2023. He returned to WWE in the 2024 Royal Rumble and left "
        "on September 13, 2025, reportedly over wellness policy violations, which WWE did not "
        "confirm. AEW put him on TV on October 1, 2025, but a WWE cease-and-desist over his "
        "non-compete took him off until WWE waived it on December 22. His official AEW return "
        "was January 7, 2026.",

        "The first AEW run gave him Vickie Guerrero, Chavo Guerrero and a storyline 51% stake in "
        "the Hardy Family Office, plus a torn pectoral in late 2022. In July 2022 he teamed with "
        "Ric Flair, then his father-in-law, in Ric Flair's Last Match. Back in WWE he won at "
        "WrestleMania XL with Rey Mysterio and held the WWE Speed Championship for 161 days in "
        "2024.",

        "2026 has been his best year in AEW. He won NJPW's IWGP Global Heavyweight Championship "
        "from Yota Tsuji on May 3 as part of United Empire. He beat Mark Davis for the AEW National "
        "Championship at Redemption in Montreal on July 26, his first AEW title. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">104</span>'
        '<span class="pull-cap">days as AEW National Champion, July 26 to November 7, 2026</span></span>'
        "He won the Casino Gauntlet at All In: London on August 30 for a future AEW World title "
        "match. He beat PAC in the All Out opener on September 26, which was PAC's last match "
        "before his death the next day, and beat Tommaso Ciampa at WrestleDream. Ciampa took the "
        "title from him on the November 7 Collision, aired from a cruise ship in Miami.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["CMLL", "NJPW", "WWE", "AAA", "JCP", "AEW"],
        promo_labels={"CMLL": "CMLL", "NJPW": "NJPW", "WWE": "WWE", "AAA": "AAA",
                      "JCP": "JCP", "AEW": "AEW"},
        stats=[
            ("1&times;", "NXT Championship"),
            ("1&times;", "US Championship"),
            ("1&times;", "AEW National"),
            ("2",        "IWGP singles titles"),
            ("2015",     "Mask lost"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row is sourced in the research file, from his 2007 CMLL title win to the "
              "November 7, 2026 Collision. It is a documented subset, not a career count, and no "
              "career win&ndash;loss total is printed because none was verified. NXT matches are "
              "filed under WWE. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("5",   "Promotions with singles gold"),
            ("140", "NXT title reign (days)"),
            ("161", "Speed title reign (days)"),
            ("104", "AEW National reign (days)"),
        ],
        lead=("Singles gold in CMLL, NJPW, NXT, WWE and AEW. Independent titles he has won "
              "since 2025 are listed in the research file."),
        rows=[
            dict(ic="N", name="AEW National Championship", count="1",
                 sub="July 26, 2026, beat Mark Davis at Redemption in Montreal &middot; defenses "
                     "against Gabe Kidd, PAC, Michael Oku and Tommaso Ciampa &middot; lost to "
                     "Ciampa on Collision, November 7, 2026 &middot; <b>104 days</b>"),
            dict(ic="NXT", name="NXT Championship", count="1",
                 sub="November 18, 2017, beat Drew McIntyre at TakeOver: WarGames &middot; "
                     "retained against Johnny Gargano at TakeOver: Philadelphia &middot; lost to "
                     "Aleister Black at TakeOver: New Orleans, April 7, 2018 &middot; <b>140 days</b>"),
            dict(ic="US", name="WWE United States Championship", count="1",
                 sub="December 26, 2019, beat Rey Mysterio at Madison Square Garden &middot; lost "
                     "to Apollo Crews on Raw in May 2020 &middot; <b>151 days</b>"),
            dict(ic="S", name="WWE Speed Championship", count="1",
                 sub="Beat Ricochet at a June 7, 2024 taping &middot; lost to Dragon Lee at a "
                     "November 15, 2024 taping &middot; <b>161 days</b>"),
            dict(ic="IC", name="IWGP Intercontinental Championship", count="1",
                 sub="May 31, 2013, beat Shinsuke Nakamura in Mexico City &middot; lost back to "
                     "Nakamura in Japan, July 20, 2013"),
            dict(ic="G", name="IWGP Global Heavyweight Championship", count="1",
                 sub="May 3, 2026, beat Yota Tsuji at Wrestling Dontaku &middot; lost to Shota "
                     "Umino at Dominion, June 14, 2026"),
            dict(ic="U", name="CMLL Universal Championship", count="1",
                 sub="September 16, 2011, beat Averno &middot; lost to Negro Casas, February 13, 2012"),
            dict(ic="W", name="NWA World Welterweight Championship", count="1",
                 sub="November 27, 2007, beat Hajime Ohara, the youngest champion at 18 &middot; "
                     "lost to Mephisto, May 27, 2009"),
            dict(ic="HW", name="NWA World Historic Welterweight Championship", count="2",
                 sub="March 13, 2011, beat Mephisto &middot; June 6, 2014, beat Volador Jr., lost "
                     "to him at Juicio Final on August 1, 2014"),
            dict(ic="HM", name="NWA World Historic Middleweight Championship", count="1",
                 sub="January 2013, beat Dragon Rojo Jr. &middot; lost to Ultimo Guerrero, "
                     "August 31, 2014"),
            dict(ic="TT", name="CMLL World Tag Team and Trios titles", count="2",
                 sub="Tag with Volador Jr., January 16, 2009 &middot; trios with Mascara Dorada "
                     "and La Mascara, May 21, 2010 &middot; also the Mexican National Trios title, "
                     "August 13, 2007"),
            dict(ic="&#9733;", name="Tournaments", count="5",
                 sub="Torneo Gran Alternativa 2007 with Mistico &middot; La Copa Junior 2012 "
                     "&middot; Reyes del Aire 2013 and 2015 &middot; AEW Men's Casino Gauntlet, "
                     "All In: London 2026"),
        ],
    ),

    # ---------------------------------------------------------------- 05 before
    slot5=dict(
        id="before",
        lead="Twelve years in Mexico and Japan before WWE called.",
        cards=[
            dict(era="2003&ndash;2007",
                 name="Brillante Jr.",
                 members="Family promotion, Durango &middot; trained by Brillante Sr. and others",
                 desc="Debuted on October 3, 2003, a month before turning 14. CMLL signed him "
                      "as Brillante in February 2007."),
            dict(era="CMLL &middot; 2007&ndash;2015",
                 name="La Sombra",
                 members="Head trainer El Satanico &middot; Super Sky Team with Volador Jr.",
                 desc="Youngest NWA World Welterweight Champion at 18, then the CMLL Universal "
                      "title and both NWA World Historic belts. He took three masks and lost "
                      "his own to Atlantis on September 18, 2015."),
            dict(era="CMLL &middot; c. 2014",
                 name="Los Ingobernables",
                 members="La Sombra, Rush, La Mascara",
                 desc="The trio that grew into the Ingobernables name. Wikipedia says the group "
                      "was eventually named that."),
            dict(era="NJPW &middot; 2013",
                 name="IWGP Intercontinental Champion",
                 members="Beat Shinsuke Nakamura",
                 desc="Won the title in Mexico City on May 31, 2013 and lost it back to Nakamura "
                      "in Japan on July 20."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four names, each tied to one company.",
        cards=[
            dict(mono="LS", era="CMLL &middot; 2007&ndash;2015", name="La Sombra",
                 desc="The masked high flyer. His Hammerlock DDT carried the name. The mask came "
                      "off in 2015."),
            dict(mono="AC", era="NXT &middot; 2016&ndash;2018", name="Andrade \"Cien\" Almas",
                 desc="First billed as Manny Andrade at a Tampa house show in January 2016. "
                      "Zelina Vega's arrival turned the act into an NXT Champion."),
            dict(mono="AN", era="WWE &middot; 2019&ndash;2021, 2024&ndash;2025", name="Andrade",
                 desc="One name on the main roster from January 2019. US Champion, Raw tag "
                      "challenger with Angel Garza, then Speed Champion on his return."),
            dict(mono="EI", era="AEW &middot; 2021&ndash;present", name="Andrade El Idolo",
                 desc="White suit, black stripes and a skeleton mask. The DM, his butterfly "
                      "neckbreaker, is the finish."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Durango, Arena Mexico, Japan, NXT, and back and forth between WWE and AEW.",
        rows=[
            dict(year="2003", title="Debut at 13",
                 desc="Wrestles as Brillante Jr. for his family's promotion in Durango."),
            dict(year="2007", title="CMLL and La Sombra",
                 desc="Debuts in CMLL in February, becomes La Sombra in June, and wins the NWA "
                      "World Welterweight title in November."),
            dict(year="2011", title="CMLL Universal Champion",
                 desc="Wins the NWA World Historic Welterweight title in March and the CMLL "
                      "Universal Championship from Averno in September."),
            dict(year="2013", title="IWGP Intercontinental Champion",
                 desc="Beats Shinsuke Nakamura on May 31 and takes Volador Jr.'s mask on "
                      "September 13."),
            dict(year="2015", title="Unmasked, then signed",
                 desc="Loses his mask to Atlantis on September 18 and signs with WWE on "
                      "November 19."),
            dict(year="2017", title="NXT Champion",
                 desc="Beats Johnny Gargano at TakeOver: Brooklyn III and Drew McIntyre for the "
                      "title at TakeOver: WarGames."),
            dict(year="2018", title="TakeOver: Philadelphia",
                 desc="Retains against Gargano in a five-star match, loses to Aleister Black in "
                      "April, and joins SmackDown."),
            dict(year="2019", title="US Champion",
                 desc="Starts dating Charlotte Flair in February and beats Rey Mysterio for the "
                      "US title at Madison Square Garden on December 26."),
            dict(year="2020", title="Tag runs with Angel Garza",
                 desc="Loses the US title in May and the Raw tag title matches at SummerSlam and "
                      "Clash of Champions."),
            dict(year="2021", title="Released, then AEW",
                 desc="WWE grants his release on March 21. He debuts on Dynamite on June 4 and "
                      "wins his first AEW match on July 7."),
            dict(year="2022", title="Married; the Flair farewell",
                 desc="Marries Charlotte Flair on May 27 and teams with Ric Flair in his last "
                      "match on July 31. A torn pectoral follows."),
            dict(year="2023", title="Return and exit",
                 desc="Comes back on Collision in June and loses to Miro at Worlds End on "
                      "December 30 as his contract runs out."),
            dict(year="2024", title="WWE again",
                 desc="Returns in the Royal Rumble, wins at WrestleMania XL with Rey Mysterio, "
                      "and holds the Speed title for 161 days. The marriage ends in divorce."),
            dict(year="2025", title="Out of WWE",
                 desc="Wrestles his last WWE match at SummerSlam, departs on September 13, and "
                      "joins United Empire in NJPW in December."),
            dict(year="2026", title="AEW National Champion",
                 desc="Wins the IWGP Global title in May, the AEW National title in July and the "
                      "Casino Gauntlet in August, then loses the National title to Tommaso Ciampa "
                      "on November 7."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names his record keeps returning to.",
        cards=[
            dict(name="Johnny Gargano",
                 desc="Almas beat him at TakeOver: Brooklyn III in August 2017 and again in the "
                      "NXT title match at TakeOver: Philadelphia. That one drew five stars and "
                      "won NXT Match of the Year."),
            dict(name="Tommaso Ciampa",
                 desc="A three-way at Grand Slam Mexico, an Andrade win at WrestleDream on "
                      "October 17, 2026, and a Ciampa title win in the rematch on November 7."),
            dict(name="Drew McIntyre",
                 desc="Andrade took the NXT Championship from him at TakeOver: WarGames on "
                      "November 18, 2017."),
            dict(name="Rey Mysterio",
                 desc="Andrade took the US title from him at Madison Square Garden in 2019. In "
                      "2024 they teamed to win at WrestleMania XL."),
            dict(name="Yota Tsuji",
                 desc="Tsuji made him submit at The New Beginning USA in February 2026. Andrade "
                      "won the IWGP Global title from him in Fukuoka on May 3."),
            dict(name="Carmelo Hayes",
                 desc="A best-of-seven series on SmackDown in 2024 that finished 3&ndash;3&ndash;1, "
                      "then the final two of the 2025 Andre the Giant Memorial Battle Royal."),
            dict(name="Shinsuke Nakamura",
                 desc="They traded the IWGP Intercontinental title in 2013, Andrade winning in "
                      "Mexico City and Nakamura taking it back in Japan."),
            dict(name="Atlantis",
                 desc="The veteran who took the La Sombra mask at the CMLL 82nd Anniversary Show "
                      "in 2015."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Interviews &amp; Coverage",
        lead="No film, TV or game credit was verified. These are his own words and the best long reads.",
        rows=[
            dict(when="2026", title="\"I want to retire in AEW\"", kind="Interview",
                 desc="Andrade on where he wants to finish his career, per Solowrestling."),
            dict(when="2026", title="All In among his biggest cards", kind="Interview",
                 desc="He ranked All In: London with WrestleMania XL and Triplemania, per "
                      "Wrestling Inc."),
            dict(when="2026", title="Felt stuck in WWE", kind="Interview",
                 desc="On why he left WWE before the AEW return, per Ringside News."),
            dict(when="2026", title="Moving between AEW and WWE", kind="Interview",
                 desc="On his moves and his relationship with Tony Khan, per Wrestling Inc."),
            dict(when="2026", title="Tribute to PAC", kind="Statement",
                 desc="Written after PAC's death the day after their All Out match."),
            dict(when="2025&ndash;26", title="Bleacher Report timeline", kind="Feature",
                 desc="A full timeline of his moves between AEW and WWE."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("18", "Youngest NWA Welterweight Champion"),
            ("&#9733;5", "TakeOver: Philadelphia"),
            ("5", "Promotions with singles gold"),
        ],
        rows=[
            dict(name="Youngest NWA World Welterweight Champion",
                 sub="Beat Hajime Ohara on November 27, 2007, at 18."),
            dict(name="A five-star NXT title match",
                 sub="Dave Meltzer gave the TakeOver: Philadelphia match with Johnny Gargano five "
                     "stars, reported as the first WWE match to get the rating since 2011. It won "
                     "NXT Match of the Year for 2018."),
            dict(name="Two different IWGP singles titles",
                 sub="The Intercontinental title in 2013 and the Global Heavyweight title in "
                     "2026, thirteen years apart."),
            dict(name="Singles champion in five companies",
                 sub="CMLL, NJPW, NXT, WWE and AEW."),
            dict(name="Three masks won",
                 sub="El Felino in 2010, Olimpico in 2010 and Volador Jr. in 2013."),
            dict(name="Casino Gauntlet won from the first spot",
                 sub="Entered first at All In: London on August 30, 2026 and pinned Nick Wayne "
                     "to win."),
            dict(name="Debuted at 13",
                 sub="October 3, 2003, a month before his 14th birthday."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Andrade_El_Idolo"),
        dict(k="WWE.com", v="Profile", href="https://www.wwe.com/superstars/andrade"),
        dict(k="POST Wrestling", v="Ciampa wins the National title, November 7, 2026",
             href="https://www.postwrestling.com/2026/11/07/tommaso-ciampa-wins-national-championship-from-andrade-el-idolo-on-aew-collision/"),
        dict(k="Fightful", v="Casino Gauntlet win, All In 2026",
             href="https://www.fightful.com/wrestling-news/andrade-el-idolo-wins-mens-casino-gauntlet-match-at-aew-all-in-earns-aew-world-title-shot/"),
        dict(k="Fightful", v="National title win at Redemption",
             href="https://www.fightful.com/wrestling-news/andrade-el-idolo-becomes-aew-national-champion-at-redemption-ppv/"),
        dict(k="WWE.com", v="NXT title win at TakeOver: WarGames",
             href="https://www.wwe.com/shows/wwenxt/nxt-takeover-wargames-2017-11-18/article/nxt-champion-drew-mcintyre-vs-andrade-cien"),
        dict(k="Wikipedia", v="CMLL 82nd Anniversary Show",
             href="https://en.wikipedia.org/wiki/CMLL_82nd_Anniversary_Show"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/andrade.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Andrade still AEW National Champion?",
            a="No. Tommaso Ciampa beat him for the title on <b>AEW Collision on November 7, "
              "2026</b>, aired live from the Norwegian Jewel in Miami. Andrade had won it from Mark "
              "Davis at Redemption on July 26, 2026, so the reign lasted 104 days. He still holds "
              "the future AEW World title match he won in the Casino Gauntlet.",
            q_ld="Is Andrade still AEW National Champion?",
            a_ld="No. Tommaso Ciampa won the AEW National Championship from Andrade El Idolo on AEW "
                 "Collision on November 7, 2026, ending a 104-day reign that began when Andrade "
                 "beat Mark Davis at Redemption on July 26, 2026."),
        dict(
            q="Was Andrade La Sombra?",
            a="Yes. He wrestled as La Sombra in CMLL from June 2007 to 2015. He lost the mask to "
              "Atlantis at the CMLL 82nd Anniversary Show on September 18, 2015, his last CMLL "
              "match, and signed with WWE that November.",
            q_ld="Was Andrade La Sombra in CMLL?",
            a_ld="Yes. Andrade wrestled as La Sombra in CMLL from 2007 to 2015 and lost the mask to "
                 "Atlantis at the CMLL 82nd Anniversary Show on September 18, 2015."),
        dict(
            q="Who did Andrade beat for the NXT Championship?",
            a="Drew McIntyre, at NXT TakeOver: WarGames on November 18, 2017. He held the title "
              "140 days and lost it to Aleister Black at TakeOver: New Orleans on April 7, 2018.",
            q_ld="Who did Andrade beat for the NXT Championship?",
            a_ld="Andrade \"Cien\" Almas beat Drew McIntyre for the NXT Championship at NXT "
                 "TakeOver: WarGames on November 18, 2017 and held it 140 days, losing to Aleister "
                 "Black at TakeOver: New Orleans on April 7, 2018."),
        dict(
            q="How good was Andrade vs. Johnny Gargano at TakeOver: Philadelphia?",
            a="Andrade retained the NXT Championship on January 27, 2018. Dave Meltzer rated it "
              "<b>five stars</b>, and it won NXT Match of the Year for 2018. Andrade had also "
              "beaten Gargano at TakeOver: Brooklyn III in August 2017.",
            q_ld="How was Andrade vs. Johnny Gargano at TakeOver: Philadelphia rated?",
            a_ld="Andrade retained the NXT Championship against Johnny Gargano at NXT TakeOver: "
                 "Philadelphia on January 27, 2018. Dave Meltzer rated the match five stars and it "
                 "won NXT Match of the Year for 2018."),
        dict(
            q="Did Andrade win the IWGP Intercontinental Championship?",
            a="Yes. As La Sombra he beat Shinsuke Nakamura for it in Mexico City on May 31, 2013. "
              "Nakamura won it back in Japan on July 20, 2013. In 2026 he added NJPW's IWGP Global "
              "Heavyweight Championship, beating Yota Tsuji on May 3.",
            q_ld="Did Andrade win the IWGP Intercontinental Championship?",
            a_ld="Yes. As La Sombra, Andrade beat Shinsuke Nakamura for the IWGP Intercontinental "
                 "Championship in Mexico City on May 31, 2013 and lost it back to Nakamura on July "
                 "20, 2013."),
        dict(
            q="How did Andrade win the WWE United States Championship?",
            a="He beat Rey Mysterio at a Madison Square Garden house show on December 26, 2019. He "
              "held it 151 days and lost it to Apollo Crews on Raw in May 2020.",
            q_ld="How did Andrade win the WWE United States Championship?",
            a_ld="Andrade beat Rey Mysterio for the WWE United States Championship at a Madison "
                 "Square Garden house show on December 26, 2019 and held it 151 days before losing "
                 "to Apollo Crews on Raw in May 2020."),
        dict(
            q="Why did Andrade leave WWE in 2025?",
            a="He departed on September 13, 2025. Reports said it followed numerous wellness "
              "policy violations. WWE did not confirm that. His last WWE match was the six-pack "
              "TLC tag title match at SummerSlam on August 3, 2025.",
            q_ld="Why did Andrade leave WWE in 2025?",
            a_ld="Andrade left WWE on September 13, 2025. Reports said the departure followed "
                 "numerous WWE wellness policy violations, which WWE did not confirm."),
        dict(
            q="When did Andrade return to AEW?",
            a="Twice. He first appeared on October 1, 2025, but a WWE cease-and-desist over his "
              "non-compete took him off TV until WWE waived it on December 22. His official "
              "return was on Dynamite on <b>January 7, 2026</b>, rejoining the Don Callis Family.",
            q_ld="When did Andrade return to AEW?",
            a_ld="Andrade appeared in AEW on October 1, 2025 but was taken off TV over a WWE "
                 "non-compete, which WWE waived on December 22, 2025. His official AEW return was "
                 "on Dynamite on January 7, 2026."),
        dict(
            q="Was Andrade married to Charlotte Flair?",
            a="Yes. They began dating in February 2019, were engaged on January 1, 2020 and "
              "married on May 27, 2022 in Torreon, Mexico. Flair filed for divorce in June 2024, "
              "and it was finalized that October.",
            q_ld="Was Andrade married to Charlotte Flair?",
            a_ld="Yes. Andrade and Charlotte Flair married on May 27, 2022 in Torreon, Mexico. "
                 "Flair filed for divorce in June 2024 and the divorce was finalized in October "
                 "2024."),
        dict(
            q="What is Andrade's finisher?",
            a="In AEW it is <b>The DM</b>, a butterfly neckbreaker he called The Message in WWE. "
              "As La Sombra he used a Hammerlock DDT named after the character and the Sombra "
              "Driver. Reports of his 2026 title wins also name the Dia de los Muertos.",
            q_ld="What is Andrade's finisher?",
            a_ld="Andrade's finisher in AEW is The DM, a butterfly neckbreaker known as The Message "
                 "in WWE. Earlier he used a Hammerlock DDT called La Sombra and the Sombra Driver."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Manuel Alfonso Andrade Oropeza"),
        dict(label="Born", value="November 3, 1989", sub="Gomez Palacio, Durango &middot; age 37"),
        dict(label="Height", value="5&#8242;9&#8243;", sub="175 cm &middot; billed, per Wikipedia"),
        dict(label="Weight", value="230 lb", sub="104 kg &middot; billed, per Wikipedia"),
        dict(label="Debut", value="October 3, 2003", sub="as Brillante Jr., family promotion, Durango"),
        dict(label="Trained by", value="El Satanico &middot; Brillante Sr.",
             sub="also Franco Columbo, Moro III, Stuka"),
        dict(label="Mask", value="Lost September 18, 2015", sub="to Atlantis, CMLL 82nd Anniversary"),
        dict(label="Last match", value="November 7, 2026",
             sub="L to Tommaso Ciampa, AEW National title, Collision"),
        dict(label="Finishers", value="The DM &middot; Hammerlock DDT",
             sub="The DM was The Message in WWE"),
        dict(label="Also known as", value="La Sombra &middot; Andrade \"Cien\" Almas &middot; Brillante Jr."),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1989-11-03",
    bornplace="Gomez Palacio, Durango, Mexico",
    nationality="Mexico",
    height_cm=175,
    weight_kg=104,
    ld=dict(
        alternateName=["Manuel Alfonso Andrade Oropeza", "Andrade", "La Sombra",
                       "Andrade \"Cien\" Almas", "Manny Andrade", "Brillante Jr."],
        award=["AEW National Championship (1 reign, 2026)",
               "NXT Championship (1 reign, 2017-2018)",
               "WWE United States Championship (1 reign, 2019-2020)",
               "WWE Speed Championship (1 reign, 2024)",
               "IWGP Intercontinental Championship (1 reign, 2013)",
               "IWGP Global Heavyweight Championship (1 reign, 2026)",
               "CMLL Universal Championship (2011)",
               "NWA World Welterweight Championship (1 reign, 2007-2009)",
               "NWA World Historic Welterweight Championship (2 reigns)",
               "NWA World Historic Middleweight Championship (1 reign)",
               "AEW Men's Casino Gauntlet (2026)"],
        knowsAbout=["Professional wrestling", "Lucha libre", "CMLL", "NJPW", "WWE",
                    "All Elite Wrestling"],
        description="Andrade El Idolo is a Mexican professional wrestler. As La Sombra in CMLL "
                    "he won the CMLL Universal and IWGP Intercontinental titles before losing "
                    "his mask to Atlantis in 2015. In WWE he was NXT Champion, United States "
                    "Champion and Speed Champion. In AEW he won the 2026 Casino Gauntlet and "
                    "held the AEW National Championship from July to November 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Andrade_El_Idolo",
                "https://www.wwe.com/superstars/andrade"],
    ),
)
