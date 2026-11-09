# -*- coding: utf-8 -*-
"""Jimmy Uso - dossier data.

Built from data/jimmy-uso.md (compiled 2026-11-09). Sources: Wikipedia (Jimmy Uso, The
Usos), WWE.com event and results pages, Bleacher Report, Wrestling Inc, Fightful, TJR
Wrestling, Sacnilk, PWTorch, CBS Sports, SEScoops. New page: no earlier Wrestle Lore page
existed, so nothing was harvested.

Deliberate omissions:
  * No walk-out theme band. Jimmy got a solo theme in September 2023 (TJR headline), but its
    title and credits were not confirmed in an opened source.
  * No career win-loss total. None exists in any opened source; record.total is the row count.
  * FCW rows carry promo "WWE" (FCW was WWE's developmental territory and the stylesheet has
    no FCW chip); the event column names FCW.
  * The January 17, 2025 Carmelo Hayes match is left out of the ledger: Wikipedia says it ended
    in a DQ but the opened text does not say which way. The January 31 rematch win is in.
  * Personal legal matters are kept to one neutral line in the .md and left off the page; they
    are not career-defining.
  * The 2014 Raw title win opponent (The New Age Outlaws) is inferred from headlines; flagged in
    the .md.
"""

ROWS = [
    dict(result="W", date="2010-03-13", promo="WWE", type="tag", landmark=True,
         event="FCW (WWE developmental)", opponent="The Fortunate Sons (Joe Hennig & Brett DiBiase)",
         stip="Tag, with Jey Uso. First championship", title="FCW Florida Tag Team Championship"),
    dict(result="L", date="2010-06-03", promo="WWE", type="tag",
         event="FCW (WWE developmental)", opponent="Los Aviadores (Hunico & Dos Equis)",
         stip="Tag, with Jey Uso", title="FCW Florida Tag Team Championship"),
    dict(result="W", date="2014-03-03", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="The New Age Outlaws",
         stip="Tag, with Jey Uso. First main-roster title, a 202-day reign",
         title="WWE Tag Team Championship"),
    dict(result="L", date="2014-09-21", promo="WWE", type="tag",
         event="Night of Champions", opponent="Goldust & Stardust",
         stip="Tag, with Jey Uso", title="WWE Tag Team Championship"),
    dict(result="W", date="2014-12-29", promo="WWE", type="tag",
         event="Raw", opponent="The Miz & Damien Mizdow",
         stip="Tag, with Jey Uso. Second reign", title="WWE Tag Team Championship"),
    dict(result="L", date="2015-02-22", promo="WWE", type="tag",
         event="Fastlane", opponent="Tyson Kidd & Cesaro",
         stip="Tag, with Jey Uso. The 55-day reign ends", title="WWE Tag Team Championship"),
    dict(result="W", date="2017-03-21", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="American Alpha",
         stip="Tag, with Jey Uso. First SmackDown reign", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2017-07-23", promo="WWE", type="tag",
         event="Battleground", opponent="The New Day",
         stip="Tag, with Jey Uso. The 124-day reign ends", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2017-08-20", promo="WWE", type="tag",
         event="SummerSlam Kickoff", opponent="The New Day",
         stip="Tag, with Jey Uso", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2017-09-12", promo="WWE", type="tag",
         event="SmackDown", opponent="The New Day",
         stip="Sin City Street Fight, with Jey Uso", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2017-10-08", promo="WWE", type="tag",
         event="Hell in a Cell", opponent="The New Day",
         stip="Hell in a Cell, with Jey Uso. Third reign, 182 days",
         title="SmackDown Tag Team Championship"),
    dict(result="L", date="2018-04-08", promo="WWE", type="tag",
         event="WrestleMania 34", opponent="The Bludgeon Brothers & The New Day",
         stip="Triple threat, with Jey Uso. Harper pins Kofi Kingston",
         title="SmackDown Tag Team Championship"),
    dict(result="W", date="2019-02-17", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="Shane McMahon & The Miz",
         stip="Tag, with Jey Uso. Fourth SmackDown reign", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2019-04-09", promo="WWE", type="tag",
         event="SmackDown", opponent="The Hardy Boyz",
         stip="Tag, with Jey Uso. The 51-day reign ends", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2021-07-18", promo="WWE", type="tag", landmark=True,
         event="Money in the Bank Kickoff", opponent="Rey Mysterio & Dominik Mysterio",
         stip="Tag, with Jey Uso. The 622-day reign begins", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2021-08-21", promo="WWE", type="tag",
         event="SummerSlam", opponent="Rey Mysterio & Dominik Mysterio",
         stip="Tag, with Jey Uso. Retained", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2022-05-20", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="RK-Bro (Randy Orton & Riddle)",
         stip="Winners Take All unification, with Jey Uso. Both brands' titles at once",
         title="Undisputed WWE Tag Team Championship"),
    dict(result="L", date="2023-04-01", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 39 Night 1", opponent="Kevin Owens & Sami Zayn",
         stip="Main event, with Jey Uso. The 622-day reign ends. Five stars (Meltzer)",
         title="Undisputed WWE Tag Team Championship"),
    dict(result="W", date="2023-07-01", promo="WWE", type="tag", landmark=True,
         event="Money in the Bank, London", opponent="Roman Reigns & Solo Sikoa",
         stip="Bloodline Civil War, with Jey Uso. Jey pins Reigns", title=""),
    dict(result="L", date="2024-04-06", promo="WWE", landmark=True,
         event="WrestleMania XL Night 1", opponent="Jey Uso",
         stip="Singles. Brother against brother", title=""),
    dict(result="W", date="2024-11-30", promo="WWE", type="tag", landmark=True,
         event="Survivor Series: WarGames", opponent="Solo Sikoa's Bloodline & Bronson Reed",
         stip="WarGames, with Roman Reigns, Jey Uso, Sami Zayn and CM Punk", title=""),
    dict(result="W", date="2025-01-31", promo="WWE",
         event="SmackDown", opponent="Carmelo Hayes",
         stip="Singles rematch after a DQ finish on January 17", title=""),
    dict(result="L", date="2025-02-01", promo="WWE",
         event="Royal Rumble", opponent="The 2025 Royal Rumble field",
         stip="Royal Rumble. Entered No. 10, eliminated by Jacob Fatu", title=""),
    dict(result="L", date="2025-09-20", promo="WWE", type="tag",
         event="Wrestlepalooza", opponent="Bron Breakker & Bronson Reed",
         stip="Tag, with Jey Uso", title=""),
    dict(result="W", date="2025-12-29", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="AJ Styles & Dragon Lee",
         stip="Tag, with Jey Uso. His ninth main-roster tag reign", title="World Tag Team Championship"),
    dict(result="L", date="2026-03-30", promo="WWE", type="tag",
         event="Raw", opponent="The Vision (Logan Paul & Austin Theory)",
         stip="Street Fight, with Jey Uso. IShowSpeed interferes; the 91-day reign ends",
         title="World Tag Team Championship"),
    dict(result="W", date="2026-04-18", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 42 Night 1, Las Vegas", opponent="Logan Paul, Austin Theory & IShowSpeed",
         stip="Six-man tag, with Jey Uso and LA Knight", title=""),
    dict(result="L", date="2026-08-01", promo="WWE", type="tag",
         event="SummerSlam Night 1, Minneapolis", opponent="LA Knight, Solo Sikoa & Royce Keys",
         stip="Six-man tag, with Jey Uso and Jacob Fatu for The Bloodline", title=""),
    dict(result="NC", date="2026-08-24", promo="WWE", type="tag",
         event="Raw", opponent="Solo Sikoa & LA Knight",
         stip="Tag, with Jey Uso. Thrown out when Royce Keys and OTM debut", title=""),
    dict(result="NC", date="2026-10-12", promo="WWE", type="tag",
         event="Raw", opponent="The 946",
         stip="Six-man, with Jey Uso and Solo Sikoa. Carmelo Hayes' crowbar ends it", title=""),
]

DATA = dict(
    slug="jimmy-uso",
    name="Jimmy Uso",
    realname="Jonathan Solofa Fatu",
    epithet="One half of The Usos",
    hook="Record & Titles",
    art="jimmy-uso",

    meta_desc=("Jimmy Uso, son of Rikishi and twin of Jey Uso: nine main-roster tag title reigns, "
               "the record 622-day SmackDown reign, Undisputed tag champion, The Bloodline under "
               "Roman Reigns, and the 2026 war with The 946. Full record, titles and career."),
    og_desc=("Jimmy Uso: half of the most decorated twin act in WWE, the 622-day reign, the "
             "SummerSlam 2023 turn on his own brother, and a made man in Roman Reigns' Bloodline "
             "again in 2026."),
    tw_desc="Jimmy Uso: 9 main-roster tag reigns, the 622-day record, The Bloodline, and the 2026 war with The 946.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2007",
    height_imp="6&#8242;3&#8243;",
    weight_lb="251",
    vitals_tagline="USO",
    support_note="Merch &middot; Watch &middot; Profile",
    sp_items=[
        dict(ic="WWE", title="WWE Shop", sub="Usos gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="RAW", title="Raw", sub="The Bloodline vs. The 946, live on Raw",
             tag="Watch", href="https://www.wwe.com/shows/raw"),
        dict(ic="WG", title="Survivor Series: WarGames", sub="November 28, 2026",
             tag="Event", href="https://www.wwe.com/shows"),
        dict(ic="W", title="Biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Jimmy_Uso"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="One half of The Usos &middot; Son of Rikishi &middot; The Bloodline",
    hero_tag="San Francisco, California &middot; <em>FCW &middot; WWE &middot; "
             "2010&ndash;present on the main roster &middot; Anoa&#699;i family</em>",
    now_label="NOW",
    now_bold="Raw, The Bloodline, no championship",
    now_tail=(" &middot; at Roman Reigns' side with Jey, Jacob Fatu and a returned Solo Sikoa, at war "
              "with The 946 heading into Survivor Series: WarGames on November 28, 2026"),
    hstats=[
        dict(value="622", x=False, label="Day Tag Reign"),
        dict(value="9",   x=True,  label="Tag Title Reigns"),
        dict(value="316", x=False, label="Days Undisputed"),
        dict(value="2010", x=False, label="Main Roster Debut"),
    ],
    ghost_link="From FCW tag champion to a made man in The Bloodline",
    vlabel="Est. 2007 &middot; San Francisco, California",
    mono="JU",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Jimmy Uso</b> is the other half of <a href=\"/tag-teams/the-usos/\">The Usos</a>, the "
        "twin act behind the longest male tag team title reign in WWE history. He is a son of "
        "<a href=\"/wrestlers/rikishi/\">Rikishi</a>, a member of the Anoa&#699;i family, and the "
        "twin of <a href=\"/wrestlers/jey-uso/\">Jey Uso</a>. With Jey he won the FCW Florida Tag "
        "Team Championship in March 2010, debuted on Raw on May 24, 2010, and went on to five "
        "SmackDown tag reigns, three on the Raw lineage and one with the World Tag Team title. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">622</span>'
        '<span class="pull-cap">days as SmackDown Tag Team Champions, July 18, 2021 to April 1, 2023</span></span>'
        "The longest of those reigns ran 622 days and ended in the main event of WrestleMania 39 "
        "Night 1.",

        "Two numbers get blurred in most retellings, so here they are exactly. The 622-day reign is "
        "the longest <b>male</b> tag team title reign in WWE history, which is how the title "
        "histories record it. And Jimmy has <b>nine</b> main-roster tag reigns, not ten. Jey's "
        "tenth came at Fastlane in October 2023 with Cody Rhodes, while the brothers were apart. "
        "The start year is also disputed: his biography gives a June 8, 2007 debut in one place "
        "and a December 12, 2008 debut as John Fatu in another. This page prints 2007 and flags it.",

        "From 2021 to 2023 he stood beside Roman Reigns in "
        "<a href=\"/factions/the-bloodline/\">The Bloodline</a>. He came back from a knee injury "
        "suffered at WrestleMania 36 on the May 7, 2021 SmackDown and joined the Tribal Chief. On "
        "May 20, 2022 the twins beat RK-Bro to hold the Raw and SmackDown titles at once, the first "
        "team ever to do it. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">316</span>'
        '<span class="pull-cap">days as Undisputed WWE Tag Team Champions with Jey</span></span>'
        "In May 2023 he superkicked Reigns at Night of Champions and was thrown out of the group "
        "on June 2. On July 1 the twins beat Reigns and Solo Sikoa in London.",

        "Then he turned on his brother. At SummerSlam on August 5, 2023 he pulled Jey off the "
        "table during Jey's Tribal Combat match with Reigns, and by September he was a heel again. "
        "Jey beat him at WrestleMania XL on April 6, 2024. Six days later Solo Sikoa had Tama Tonga "
        "attack him and threw him out of the new Bloodline. He came back on October 25, 2024, the "
        "twins hugged in the ring, and on November 30 they won WarGames beside Reigns, Sami Zayn "
        "and CM Punk.",

        "The reunion stuck. The Usos announced it on the December 8, 2025 Raw and won the World Tag "
        "Team Championship from AJ Styles and Dragon Lee on December 29. They lost it to The Vision "
        "on March 30, 2026, beat The Vision's side at WrestleMania 42 with LA Knight, and then "
        "rejoined a reformed Bloodline under Reigns. Since August 24, 2026 the group has fought "
        "The 946, who set the twins' car on fire on September 7. As of November 9, 2026, Jimmy "
        "holds no title and stands with Reigns, Jey, Jacob Fatu and a returned Solo Sikoa, with "
        "Survivor Series: WarGames set for November 28.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["WWE"],
        promo_labels={"WWE": "WWE"},
        stats=[
            ("622",      "Day tag reign"),
            ("9&times;", "Main-roster tag reigns"),
            ("316",      "Days undisputed"),
            ("5&times;", "SmackDown reigns"),
            ("2010",     "First title, FCW"),
            ("2010",     "Raw debut"),
        ],
        lead=("Thirty documented bouts: every Usos title change Jimmy was part of, from FCW in "
              "2010 to the World Tag Team reign of 2025&ndash;26, plus the Bloodline nights and "
              "the 2026 war with The 946. This is a ledger, not a career count. No career "
              "win&ndash;loss total is published because no verified one exists. FCW was WWE's "
              "developmental territory, so those rows sit under WWE. Filter by match type, tap a "
              "column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The rated peaks as reported in published Observer round-ups. Only two were "
                    "confirmed this pass, so only two are shown."),
    signature=[
        dict(rating="5.0", event="WrestleMania 39 Night 1", opponent="Kevin Owens & Sami Zayn",
             stip="Undisputed Tag Team Championship, with Jey Uso. The main event; the 622 days end"),
        dict(rating="4.5", event="Money in the Bank 2023, London", opponent="Roman Reigns & Solo Sikoa",
             stip="Bloodline Civil War, with Jey Uso. Jey pins Reigns"),
    ],
    signature_count_word="two",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("622",      "Day tag reign"),
            ("9&times;", "Main-roster tag reigns"),
            ("5&times;", "SmackDown reigns"),
            ("1&times;", "FCW tag reign"),
        ],
        lead=("Every championship here was won with Jey. Reign dates follow the published title "
              "histories; day counts marked as computed were worked out from those dates."),
        rows=[
            dict(ic="S", name="SmackDown Tag Team Championship", count="5",
                 sub="March 21 &ndash; July 23, 2017 (124 days, from American Alpha, lost to The New "
                     "Day at Battleground) &middot; August 20 &ndash; September 12, 2017 &middot; "
                     "October 8, 2017 &ndash; April 8, 2018 (182 days, won inside Hell in a Cell) "
                     "&middot; February 17 &ndash; April 9, 2019 &middot; July 18, 2021 &ndash; "
                     "April 1, 2023, <b>622 days</b>, the longest male tag reign in WWE history"),
            dict(ic="R", name="WWE Tag Team / Raw Tag Team Championship", count="3",
                 sub="March 3 &ndash; September 21, 2014 (202 days) &middot; December 29, 2014 "
                     "&ndash; February 22, 2015 (55 days, computed) &middot; May 20, 2022 &ndash; "
                     "April 1, 2023 (316 days), won from RK-Bro to become Undisputed champions"),
            dict(ic="W", name="World Tag Team Championship", count="1",
                 sub="December 29, 2025 &ndash; March 30, 2026 &middot; won from AJ Styles &amp; "
                     "Dragon Lee on Raw, lost to The Vision in a Street Fight &middot; 91 days"),
            dict(ic="F", name="FCW Florida Tag Team Championship", count="1",
                 sub="March 13 &ndash; June 3, 2010 &middot; won from The Fortunate Sons, lost to "
                     "Los Aviadores, in WWE's developmental territory"),
            dict(ic="P", name="PWI Tag Team of the Year", count="1",
                 sub="2014 &middot; plus No. 1 in the PWI Tag Team 50 (2022) and Faction of the "
                     "Year with The Bloodline (2022)"),
            dict(ic="Y", name="Slammy Award, Tag Team of the Year", count="2",
                 sub="2014 and 2015"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="One tag team for life, and the family group he has joined, left and rejoined.",
        cards=[
            dict(era="WWE &middot; 2010&ndash;present",
                 name="The Usos",
                 members="Jimmy Uso, Jey Uso",
                 desc="The twin act. Nine main-roster tag reigns for Jimmy across three lineages, "
                      "the 622-day SmackDown reign, and the first team to hold both brands' titles "
                      "at once. Split in 2023 when Jimmy cost Jey at SummerSlam, reunited on "
                      "October 25, 2024, and reunited again for good on December 8, 2025."),
            dict(era="WWE &middot; 2021&ndash;2023",
                 name="The Bloodline (original)",
                 members="Roman Reigns, Jimmy Uso, Jey Uso, Solo Sikoa, Paul Heyman, Sami Zayn "
                         "(honorary)",
                 desc="Joined Reigns on returning from injury in May 2021. The 622 days and the "
                      "Undisputed titles came inside it. He superkicked Reigns at Night of "
                      "Champions in May 2023 and was excommunicated on June 2."),
            dict(era="WWE &middot; 2024",
                 name="The OG Bloodline",
                 members="Roman Reigns, Jimmy Uso, Jey Uso, Sami Zayn, with CM Punk",
                 desc="After Solo Sikoa threw him out of his version of the group in April 2024, "
                      "Jimmy sided with Reigns. They beat Sikoa's Bloodline and Bronson Reed in "
                      "WarGames on November 30, 2024."),
            dict(era="WWE &middot; 2026&ndash;present",
                 name="The Bloodline (reformed)",
                 members="Roman Reigns, Jimmy Uso, Jey Uso, Jacob Fatu, Solo Sikoa",
                 desc="Reformed after WrestleMania 42. Reigns gave the twins ula falas as made men "
                      "on August 17, 2026. Since August 24 the group has fought The 946, and "
                      "Solo Sikoa came back to Reigns' side after the October 19 Raw."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One ring name on the main roster since 2010, with the character turning around it.",
        cards=[
            dict(mono="JF", era="Independents &middot; 2007&ndash;2009", name="Jon Fatu",
                 desc="Wrestled as Jon or Jonathan Fatu before WWE. His biography also records a "
                      "December 2008 debut as John Fatu in a team called The Samoan Soldiers."),
            dict(mono="US", era="WWE &middot; 2010&ndash;2020", name="The Uso twin",
                 desc="Heel debut with Tamina in 2010, then the face-painted babyface act with the "
                      "Siva Tau war dance from 2011 to 2016, then the 2016 heel turn that led to "
                      "the 2017 SmackDown reigns."),
            dict(mono="BL", era="WWE &middot; 2021&ndash;2023", name="Bloodline enforcer",
                 desc="Back from a knee injury at Reigns' side, holding the tag titles for 622 days "
                      "while the family story ran around him."),
            dict(mono="JU", era="WWE &middot; 2023&ndash;present", name="Jimmy Uso, on his own terms",
                 desc="The brother who turned on Jey at SummerSlam 2023, got a solo theme that "
                      "September, lost to Jey at WrestleMania XL, then rebuilt the team. In 2026 he "
                      "wears Reigns' ula fala again."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="FCW tag champion to made man, every turn on television.",
        rows=[
            dict(year="2007", title="First matches",
                 desc="Trained by his father Rikishi, Booker T and the Wild Samoan Training Center. "
                      "Debut year disputed: 2007 in one record, December 2008 in another."),
            dict(year="2010", title="FCW gold and Raw",
                 desc="Debuts in FCW in January, wins the FCW Florida Tag titles with Jey on March "
                      "13, and debuts on Raw with Tamina on May 24, attacking The Hart Dynasty."),
            dict(year="2014", title="First WWE title",
                 desc="Wins the WWE Tag Team Championship on the March 3 Raw and holds it 202 days; "
                      "wins it back on December 29."),
            dict(year="2017", title="Three SmackDown reigns",
                 desc="Trades the SmackDown titles with The New Day four times, ending the year as "
                      "champions after a Hell in a Cell win on October 8."),
            dict(year="2019", title="Fourth SmackDown reign",
                 desc="Wins at Elimination Chamber on February 17 and loses to The Hardy Boyz on "
                      "April 9."),
            dict(year="2020", title="Knee injury",
                 desc="Suffers a legitimate knee injury in his WrestleMania 36 match and is out "
                      "indefinitely."),
            dict(year="2021", title="The Bloodline and the 622 days",
                 desc="Returns on the May 7 SmackDown and joins Roman Reigns. Wins the SmackDown "
                      "titles on July 18; the reign lasts 622 days."),
            dict(year="2022", title="Undisputed",
                 desc="Beats RK-Bro on May 20 to hold both brands' tag titles at once."),
            dict(year="2023", title="WrestleMania, exile, the turn",
                 desc="Loses both title sets at WrestleMania 39 on April 1; superkicks Reigns in "
                      "May; is excommunicated June 2; wins the Civil War tag July 1; costs Jey at "
                      "SummerSlam on August 5."),
            dict(year="2024", title="Brother against brother",
                 desc="Royal Rumble entrant No. 2. Loses to Jey at WrestleMania XL on April 6, is "
                      "attacked and expelled by Solo Sikoa's group on April 12, returns on October "
                      "25 to reunite with Jey, and wins WarGames on November 30."),
            dict(year="2025", title="Singles stretch, then the reunion",
                 desc="Beats Carmelo Hayes on January 31; enters the Royal Rumble at No. 10. Loses "
                      "with Jey at Wrestlepalooza on September 20. The Usos reunite on December 8 "
                      "and win the World Tag Team Championship on December 29."),
            dict(year="2026", title="The reformed Bloodline and The 946",
                 desc="Loses the titles March 30; wins the WrestleMania 42 six-man April 18; "
                      "rejoins Reigns. Loses at SummerSlam August 1, becomes a made man August 17, "
                      "and has fought The 946 since August 24."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams and the family members he has gone to war with.",
        cards=[
            dict(name="Jey Uso",
                 desc="His twin and partner in every title reign. Jimmy cost him Tribal Combat at "
                      "SummerSlam on August 5, 2023, and Jey beat him at WrestleMania XL on April "
                      "6, 2024. Reunited October 25, 2024 and again December 8, 2025."),
            dict(name="Roman Reigns",
                 desc="Enforcer from 2021, the superkick at Night of Champions in May 2023, and the "
                      "Civil War win over Reigns and Solo Sikoa on July 1, 2023. Back at his side "
                      "for WarGames 2024 and again in 2026."),
            dict(name="Solo Sikoa",
                 desc="The younger brother who threw him out of the Bloodline in April 2024 and led "
                      "the losing WarGames side that November. Back with the family after the "
                      "October 19, 2026 Raw."),
            dict(name="The New Day",
                 desc="Four SmackDown title changes between the teams in 2017: Battleground, "
                      "SummerSlam, a Sin City Street Fight, and Hell in a Cell."),
            dict(name="Kevin Owens & Sami Zayn",
                 desc="Ended the 622-day reign in the WrestleMania 39 Night 1 main event, a match "
                      "reported at five stars. The Observer's Feud of the Year for 2023."),
            dict(name="The 946",
                 desc="Royce Keys and his group have attacked the Usos since August 24, 2026, "
                      "including setting their car on fire on September 7 and handcuffing Jimmy "
                      "to the ropes on November 2. Active."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Honours",
        lead="Short by design. Only items confirmed in an opened source are listed.",
        rows=[
            dict(when="2011&ndash;2016", title="The Siva Tau", kind="Entrance",
                 desc="The Samoan war dance that opened Usos entrances for five years."),
            dict(when="2023", title="Solo theme", kind="Music",
                 desc="Jimmy debuted his own entrance theme on SmackDown in September 2023. Its "
                      "title and credits were not confirmed, so none are given."),
            dict(when="2014&ndash;2017", title="Tag Team of the Year", kind="Honours",
                 desc="PWI (2014), the Slammy Awards (2014 and 2015) and Rolling Stone (2017)."),
            dict(when="2022&ndash;2023", title="Faction and feud awards", kind="Honours",
                 desc="PWI Faction of the Year with The Bloodline (2022) and the Observer's Feud of "
                      "the Year for The Bloodline against Owens and Zayn (2023)."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records, with the qualifiers left in.",
        stats=[
            ("622", "Day tag reign"),
            ("9",   "Main-roster tag reigns"),
            ("316", "Days undisputed"),
        ],
        rows=[
            dict(name="Longest male tag team title reign in WWE history: 622 days",
                 sub="July 18, 2021 to April 1, 2023, with Jey, on the SmackDown lineage. Ended by "
                     "Kevin Owens and Sami Zayn in the WrestleMania 39 Night 1 main event."),
            dict(name="Broke The New Day's main-roster record in November 2022",
                 sub="The 483-day mark had been the standard. The Usos passed it midway through the "
                     "622."),
            dict(name="First team to hold both brands' tag titles at once",
                 sub="May 20, 2022, beating RK-Bro on SmackDown. They held both for 316 days."),
            dict(name="Nine main-roster tag reigns",
                 sub="Five SmackDown, three WWE/Raw, one World Tag Team. Plus the FCW Florida Tag "
                     "title in 2010."),
            dict(name="Four title changes with one team in one year",
                 sub="Against The New Day in 2017, from Battleground in July to Hell in a Cell in "
                     "October."),
        ],
        footnote=("Deliberately absent: a career win-loss total, because no verified figure exists; "
                  "the entrance theme's title; and any result from the November 9, 2026 Raw, which "
                  "had not aired when this page was compiled."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Jimmy_Uso"),
        dict(k="Wikipedia", v="The Usos, reign history", href="https://en.wikipedia.org/wiki/The_Usos"),
        dict(k="WWE.com", v="Fastlane 2015, the title loss to Kidd and Cesaro",
             href="https://www.wwe.com/shows/wwefastlane/2015/usos-tyson-kidd-cesaro"),
        dict(k="WWE.com", v="Wrestlepalooza 2025, Usos vs. Reed and Breakker",
             href="https://www.wwe.com/shows/wrestlepalooza/wrestlepalooza-2025/the-usos-vs-bronson-reed-bron-breakker"),
        dict(k="Fightful", v="The Usos reunite, October 25, 2024",
             href="https://www.fightful.com/wrestling/usos-reunite-while-roman-reigns-watches-friday-s-wwe-smackdown"),
        dict(k="Wrestling Inc", v="The 946 burn the Usos' car, September 2026",
             href="https://www.wrestlinginc.com/2255478/triple-h-wwe-raw-946-usos-car-fire-aftermath/"),
        dict(k="Bleacher Report", v="Raw, October 12, 2026: Usos and Solo vs. The 946",
             href="https://bleacherreport.com/articles/25509707-wwe-raw-live-updates-results-highlights-usos-vs-946-and-more-after-money-bank-2026"),
        dict(k="TJR Wrestling", v="Five-star review, WrestleMania 39",
             href="https://tjrwrestling.net/feature/match-review-usos-kevin-owens-sami-zayn"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Jimmy Uso doing in WWE right now?",
            a="As of November 9, 2026 he is on Raw with no championship, part of Roman Reigns' "
              "reformed Bloodline with Jey Uso, Jacob Fatu and a returned Solo Sikoa. The group is "
              "feuding with The 946, who set the Usos' car on fire on September 7 and handcuffed "
              "Jimmy to the ropes on the November 2 Raw. Reports say the feud is heading to "
              "Survivor Series: WarGames on November 28, 2026.",
            q_ld="What is Jimmy Uso doing in WWE in November 2026?",
            a_ld="As of November 9, 2026, Jimmy Uso is on WWE Raw with no championship. He is part "
                 "of Roman Reigns' reformed Bloodline with Jey Uso, Jacob Fatu and Solo Sikoa, and "
                 "is feuding with The 946, a group led by Royce Keys that set the Usos' car on fire "
                 "on the September 7, 2026 Raw. Reports indicate the feud is heading to Survivor "
                 "Series: WarGames on November 28, 2026."),
        dict(
            q="Are Jimmy and Jey Uso twins?",
            a="Yes. Jimmy (Jonathan Solofa Fatu) and Jey (Joshua Samuel Fatu) were born minutes apart "
              "on August 22, 1985 in San Francisco. Jimmy is the older twin.",
            q_ld="Are Jimmy Uso and Jey Uso twins?",
            a_ld="Yes. Jimmy Uso, born Jonathan Solofa Fatu, and Jey Uso, born Joshua Samuel Fatu, "
                 "are twin brothers born on August 22, 1985 in San Francisco, California. Jimmy is "
                 "the older of the two by a few minutes."),
        dict(
            q="Who is Jimmy Uso's father?",
            a="WWE Hall of Famer <b>Rikishi</b>, who also trained him. Solo Sikoa is his younger "
              "brother, Roman Reigns is a cousin, and the family is part of the Anoa&#699;i "
              "wrestling dynasty.",
            q_ld="Who is Jimmy Uso's father?",
            a_ld="Jimmy Uso's father is WWE Hall of Famer Rikishi (Solofa Fatu Jr.), who helped "
                 "train him. His twin brother is Jey Uso, his younger brother is Solo Sikoa, and "
                 "Roman Reigns is a cousin. The family belongs to the Anoa'i wrestling dynasty."),
        dict(
            q="How many tag team titles has Jimmy Uso won?",
            a="Nine main-roster reigns, all with Jey: five SmackDown, three WWE/Raw and one World Tag "
              "Team. Jey has ten because he also won the titles with Cody Rhodes at Fastlane in "
              "October 2023, while the twins were split. Jimmy also held the FCW Florida Tag Team "
              "Championship in 2010.",
            q_ld="How many tag team championships has Jimmy Uso won?",
            a_ld="Jimmy Uso has nine main-roster tag team championship reigns, all with his twin "
                 "Jey Uso: five SmackDown Tag Team Championship reigns, three WWE or Raw Tag Team "
                 "Championship reigns and one World Tag Team Championship reign. He also held the "
                 "FCW Florida Tag Team Championship in 2010. Jey Uso has one more reign because of "
                 "his October 2023 Fastlane win with Cody Rhodes."),
        dict(
            q="How long was the Usos' record title reign?",
            a="<b>622 days</b>, as SmackDown Tag Team Champions from July 18, 2021 to April 1, 2023. "
              "It is the longest male tag team title reign in WWE history and ended against Kevin "
              "Owens and Sami Zayn in the WrestleMania 39 Night 1 main event.",
            q_ld="How long was The Usos' record tag team title reign?",
            a_ld="The Usos held the SmackDown Tag Team Championship for 622 days, from July 18, "
                 "2021 to April 1, 2023, the longest male tag team championship reign in WWE "
                 "history. Kevin Owens and Sami Zayn ended it in the main event of WrestleMania 39 "
                 "Night 1."),
        dict(
            q="When did the Usos become Undisputed tag team champions?",
            a="May 20, 2022, beating RK-Bro on SmackDown in a Winners Take All match. They were the "
              "first team to hold the Raw and SmackDown tag titles at once and held both for 316 "
              "days.",
            q_ld="When did The Usos become Undisputed WWE Tag Team Champions?",
            a_ld="The Usos became Undisputed WWE Tag Team Champions on May 20, 2022, when they beat "
                 "RK-Bro (Randy Orton and Riddle) on SmackDown to add the Raw Tag Team Championship "
                 "to their SmackDown titles. They were the first team to hold both at once and kept "
                 "them for 316 days, until WrestleMania 39 on April 1, 2023."),
        dict(
            q="Why did Jimmy Uso turn on Jey at SummerSlam 2023?",
            a="On August 5, 2023 he pulled Jey off the table during Jey's Tribal Combat match with "
              "Roman Reigns, costing him the title shot. He gave his reasons on August 11 and was a "
              "heel again by the September 1 SmackDown. Jey beat him at WrestleMania XL on April 6, "
              "2024.",
            q_ld="What did Jimmy Uso do to Jey Uso at SummerSlam 2023?",
            a_ld="At SummerSlam on August 5, 2023, Jimmy Uso pulled Jey Uso off the table during "
                 "Jey's Tribal Combat match against Roman Reigns, which cost Jey the match. Jimmy "
                 "explained his actions on August 11 and turned heel again by September 2023. Jey "
                 "defeated Jimmy at WrestleMania XL on April 6, 2024."),
        dict(
            q="Has Jimmy Uso held a singles championship?",
            a="No singles title appears in the championship record of his published biography. "
              "Every title he has won came with Jey. His most notable singles win in this ledger is "
              "a January 31, 2025 victory over Carmelo Hayes.",
            q_ld="Has Jimmy Uso ever held a singles championship in WWE?",
            a_ld="No singles championship appears in Jimmy Uso's published championship record. "
                 "All of his titles, including nine main-roster tag team reigns and the FCW "
                 "Florida Tag Team Championship, were won with his twin brother Jey Uso."),
        dict(
            q="When did Jimmy Uso debut in WWE?",
            a="He debuted in FCW, WWE's developmental territory, in January 2010 and on Raw on May "
              "24, 2010, with Jey and Tamina. His first matches before WWE are dated June 2007 in "
              "one record and December 2008 in another.",
            q_ld="When did Jimmy Uso debut in WWE?",
            a_ld="Jimmy Uso debuted in WWE's developmental territory Florida Championship Wrestling "
                 "in January 2010 and made his main-roster debut on the May 24, 2010 episode of "
                 "Raw, alongside Jey Uso and Tamina. Records of his first professional match "
                 "differ, giving June 2007 or December 2008."),
        dict(
            q="Who is The 946?",
            a="The group that has attacked The Bloodline on Raw since August 24, 2026. Members named "
              "in October and November 2026 coverage: Royce Keys, Jaida Parker, Bronco Nima, Lucien "
              "Price, Carmelo Hayes and, from November 2, Cruz Montana.",
            q_ld="Who are The 946 in WWE?",
            a_ld="The 946 is a WWE Raw faction that debuted on August 24, 2026 by attacking The "
                 "Usos, Solo Sikoa and LA Knight. Its members include Royce Keys, Jaida Parker, "
                 "Bronco Nima, Lucien Price, Carmelo Hayes and Cruz Montana, who joined on November "
                 "2, 2026. The group has feuded with Roman Reigns' Bloodline since its debut."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Jonathan Solofa Fatu"),
        dict(label="Born", value="August 22, 1985", sub="San Francisco, California &middot; age 41 "
                                                        "&middot; twin of Jey Uso"),
        dict(label="Billed from", value="San Francisco, California"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="191 cm (billed)"),
        dict(label="Weight", value="251 lb", sub="114 kg (billed)"),
        dict(label="Debut", value="2007", sub="Disputed: June 2007 or December 2008"),
        dict(label="Trained by", value="Rikishi", sub="his father, plus Booker T, the Wild Samoan "
                                                      "Training Center and FCW"),
        dict(label="Family", value="Anoa&#699;i dynasty",
             sub="Son of Rikishi &middot; twin of Jey Uso &middot; brother of Solo Sikoa &middot; "
                 "cousin of Roman Reigns"),
        dict(label="College", value="University of West Alabama", sub="football"),
        dict(label="Brand", value="Raw"),
        dict(label="Also known as", value="Jon Fatu &middot; Jonathan Fatu"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1985-08-22",
    bornplace="San Francisco, California",
    nationality="United States",
    height_cm=191,
    weight_kg=114,
    alumni="University of West Alabama",
    ld=dict(
        alternateName=["Jonathan Solofa Fatu", "Jon Fatu", "Jonathan Fatu"],
        award=["SmackDown Tag Team Championship (5 reigns, with Jey Uso; one of 622 days, the "
               "longest male tag reign in WWE history)",
               "WWE / Raw Tag Team Championship (3 reigns, with Jey Uso)",
               "Undisputed WWE Tag Team Champion (2022-2023)",
               "World Tag Team Championship (1 reign, 2025-26)",
               "FCW Florida Tag Team Championship (1 reign)",
               "PWI Tag Team of the Year (2014)",
               "Slammy Award for Tag Team of the Year (2014, 2015)"],
        knowsAbout=["Professional wrestling", "WWE", "The Bloodline", "The Usos",
                    "Tag team wrestling", "Anoa'i family"],
        description="Jimmy Uso, born Jonathan Solofa Fatu in San Francisco, is an American "
                    "professional wrestler signed to WWE and one half of The Usos with his twin "
                    "brother Jey. A son of Rikishi and a member of the Anoa'i family, he has nine "
                    "main-roster tag team championship reigns, including the record 622-day "
                    "SmackDown reign, and was part of the first team to hold the Raw and SmackDown "
                    "tag titles at once. In 2026 he is part of Roman Reigns' reformed Bloodline.",
        sameAs=["https://en.wikipedia.org/wiki/Jimmy_Uso"],
    ),
)
