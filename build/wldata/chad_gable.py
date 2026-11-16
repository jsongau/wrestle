# -*- coding: utf-8 -*-
"""Chad Gable - dossier data.

Compiled November 16, 2026, FROM data/chad-gable.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: as of 2026-11-16 he is active on Raw. He lost
the Intercontinental Championship to Ethan Page on November 2, 2026, and Rey
Fenix pinned him in a No. 1 contenders triple threat on November 9.

Sections and deliberate omissions:
  * Signature section uses "&mdash;" ratings. The only star rating found is
    Meltzer's 5 3/4 for the May 30, 2026 mask match, reported by Wikipedia
    and not read in the Observer itself, so no card prints a number.
  * No walk-out theme band: no entrance-theme credit was verified.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total. record.total is the honest row count.
  * El Grande Americano: Gable's identity as the Original was revealed on AAA
    TV when he unmasked (POST Wrestling). The second Americano is not named;
    reports name a wrestler but no WWE or AAA confirmation was found.
  * IC reign length: Fightful says 93 days, the calendar gives 92. The page
    prints dates only.
  * Alpha Academy reign: Wikipedia says 55 days, the calendar gives 56. The
    page prints 55 with the source's count.
  * King of the Ring 2019 final and Royal Rumble 2018 are not rows: their
    dates were not in an opened source.
  * Ivy Nile is not listed in American Made: not in the opened text.
"""

ROWS = [
    # ---- Amateur
    dict(result="W", date="2012-08-06", promo="Olympics", landmark=True,
         event="London 2012, Greco-Roman 84 kg", opponent="Keitani Graham",
         stip="Olympic first round, 6-0, 1-0", title=""),
    dict(result="L", date="2012-08-06", promo="Olympics",
         event="London 2012, Greco-Roman 84 kg", opponent="Pablo Shorey",
         stip="Eliminated, 0-1, 0-1; ninth place", title=""),
    # ---- NXT: American Alpha
    dict(result="L", date="2015-01-08", promo="WWE",
         event="NXT", opponent="Tyler Breeze",
         stip="NXT TV debut", title=""),
    dict(result="W", date="2016-03-16", promo="WWE", type="tag",
         event="NXT", opponent="The Vaudevillains",
         stip="No. 1 contenders, with Jason Jordan", title=""),
    dict(result="W", date="2016-04-01", promo="WWE", type="tag", landmark=True,
         event="NXT TakeOver: Dallas", opponent="The Revival",
         stip="With Jason Jordan; American Alpha's first title", title="NXT Tag Team Championship"),
    dict(result="L", date="2016-06-08", promo="WWE", type="tag",
         event="NXT TakeOver: The End", opponent="The Revival",
         stip="With Jordan; reign ends at 68 days", title="NXT Tag Team Championship"),
    dict(result="L", date="2016-07-06", promo="WWE", type="tag",
         event="NXT", opponent="The Revival",
         stip="Two out of three falls, with Jordan", title="NXT Tag Team Championship"),
    # ---- SmackDown
    dict(result="W", date="2016-08-02", promo="WWE", type="tag",
         event="SmackDown Live", opponent="The Vaudevillains",
         stip="Main-roster debut, with Jordan", title=""),
    dict(result="W", date="2016-12-27", promo="WWE", type="tag", landmark=True,
         event="SmackDown Live", opponent="The Wyatt Family, The Usos, Heath Slater & Rhyno",
         stip="Four corners elimination, with Jordan", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2017-01-10", promo="WWE", type="tag",
         event="SmackDown Live", opponent="The Wyatt Family",
         stip="Rematch, with Jordan; retains", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2017-03-21", promo="WWE", type="tag",
         event="SmackDown Live", opponent="The Usos",
         stip="With Jordan; reign ends", title="SmackDown Tag Team Championship"),
    # ---- Raw with Bobby Roode
    dict(result="W", date="2018-12-10", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="AOP & Drake Maverick",
         stip="Two-on-three handicap, with Bobby Roode", title="Raw Tag Team Championship"),
    dict(result="L", date="2019-02-11", promo="WWE", type="tag",
         event="Raw", opponent="The Revival",
         stip="With Roode; reign ends", title="Raw Tag Team Championship"),
    dict(result="L", date="2019-03-10", promo="WWE", type="tag",
         event="Fastlane 2019", opponent="The Revival",
         stip="Triple threat with Ricochet & Aleister Black, with Roode", title="Raw Tag Team Championship"),
    # ---- Shorty G
    dict(result="W", date="2019-08-27", promo="WWE",
         event="SmackDown", opponent="Shelton Benjamin",
         stip="King of the Ring first round; reached the final", title=""),
    dict(result="W", date="2019-10-06", promo="WWE",
         event="Hell in a Cell 2019", opponent="Baron Corbin",
         stip="Announced as Shorty Gable at Corbin's request", title=""),
    dict(result="L", date="2020-10-23", promo="WWE",
         event="SmackDown", opponent="Lars Sullivan",
         stip="The last Shorty G match", title=""),
    # ---- Alpha Academy
    dict(result="W", date="2022-01-10", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="RK-Bro",
         stip="With Otis; Alpha Academy's first title", title="Raw Tag Team Championship"),
    dict(result="L", date="2022-03-07", promo="WWE", type="tag",
         event="Raw", opponent="RK-Bro",
         stip="With Otis; reign ends at 55 days", title="Raw Tag Team Championship"),
    dict(result="L", date="2022-04-03", promo="WWE", type="tag",
         event="WrestleMania 38, Night 2", opponent="RK-Bro",
         stip="Triple threat with The Street Profits, with Otis", title="Raw Tag Team Championship"),
    dict(result="W", date="2023-08-21", promo="WWE",
         event="Raw", opponent="Gunther",
         stip="Wins by countout; the title does not change hands", title="Intercontinental Championship"),
    dict(result="L", date="2023-09-04", promo="WWE",
         event="Raw", opponent="Gunther",
         stip="Title rematch", title="Intercontinental Championship"),
    # ---- 2024 heel turn
    dict(result="L", date="2024-04-15", promo="WWE", landmark=True,
         event="Raw", opponent="Sami Zayn",
         stip="Loses, then attacks Zayn; the heel turn", title="Intercontinental Championship"),
    dict(result="L", date="2024-05-25", promo="WWE",
         event="King and Queen of the Ring 2024", opponent="Sami Zayn",
         stip="Triple threat with Bronson Reed", title="Intercontinental Championship"),
    dict(result="L", date="2024-06-15", promo="WWE",
         event="Clash at the Castle: Scotland", opponent="Sami Zayn",
         stip="Otis and Maxxine Dupri refuse to interfere", title="Intercontinental Championship"),
    dict(result="W", date="2024-06-24", promo="WWE",
         event="Raw", opponent="Braun Strowman & Bronson Reed",
         stip="Money in the Bank qualifier", title=""),
    # ---- El Grande Americano
    dict(result="L", date="2025-01-13", promo="WWE",
         event="Raw", opponent="Penta",
         stip="Penta's debut; the loss that starts the lucha quest", title=""),
    dict(result="W", date="2025-04-19", promo="WWE", landmark=True,
         event="WrestleMania 41, Night 1", opponent="Rey Fenix",
         stip="As El Grande Americano", title=""),
    dict(result="W", date="2025-05-05", promo="WWE",
         event="WWE Speed", opponent="Dragon Lee",
         stip="As El Grande Americano; taped May 5, aired May 7", title="WWE Speed Championship"),
    dict(result="L", date="2025-06-07", promo="AAA",
         event="Worlds Collide 2025", opponent="El Hijo del Vikingo",
         stip="As El Grande Americano", title="AAA Mega Championship"),
    dict(result="L", date="2026-01-31", promo="WWE",
         event="Royal Rumble 2026", opponent="Royal Rumble field",
         stip="Entrant No. 13; eliminated by Trick Williams", title=""),
    dict(result="L", date="2026-05-30", promo="AAA", landmark=True,
         event="AAA Noche de los Grandes, Monterrey", opponent="El Grande Americano",
         stip="Mask vs. Mask; loses as the Original and unmasks", title=""),
    # ---- Intercontinental Champion
    dict(result="W", date="2026-07-13", promo="WWE",
         event="Raw", opponent="Seven-man gauntlet",
         stip="Earns the SummerSlam title match", title=""),
    dict(result="W", date="2026-08-02", promo="WWE", landmark=True,
         event="SummerSlam 2026, Night 2", opponent="Penta",
         stip="Ankle lock in his home state; first main-roster singles title", title="Intercontinental Championship"),
    dict(result="W", date="2026-08-17", promo="WWE",
         event="Raw", opponent="Rey Mysterio",
         stip="First defense, roll-up reversal", title="Intercontinental Championship"),
    dict(result="W", date="2026-09-14", promo="WWE",
         event="Raw, Mexico City", opponent="Dragon Lee",
         stip="Ankle lock; Gable raised Lee's hand after", title="Intercontinental Championship"),
    dict(result="W", date="2026-10-12", promo="WWE",
         event="Raw, Bossier City", opponent="Rey Fenix",
         stip="Main event, ankle lock", title="Intercontinental Championship"),
    dict(result="W", date="2026-10-19", promo="WWE",
         event="Raw", opponent="Rey Mysterio & Dragon Lee",
         stip="Triple threat; pins Mysterio", title="Intercontinental Championship"),
    dict(result="L", date="2026-11-02", promo="WWE", landmark=True,
         event="Raw, Brooklyn", opponent="Ethan Page",
         stip="Exposed turnbuckle, then the Ego Plex; fifth defense", title="Intercontinental Championship"),
    dict(result="L", date="2026-11-09", promo="WWE",
         event="Raw", opponent="Rey Fenix & Big Cass",
         stip="No. 1 contenders triple threat; Fenix pins him", title=""),
]

DATA = dict(
    slug="chad-gable",
    name="Chad Gable",
    realname="Charles Betts",
    epithet="The Olympian",
    hook="Record, Tag Titles & the Mask",
    art="chad-gable",

    meta_desc=("Chad Gable: 2012 Olympic Greco-Roman wrestler, American Alpha with Jason Jordan "
               "(NXT and SmackDown tag titles), Raw tag titles with Bobby Roode and with Otis, the "
               "2024 turn on Sami Zayn, El Grande Americano, and the 2026 Intercontinental title. Sourced."),
    og_desc=("From the London Olympics to four WWE tag title reigns, a mask he lost in Monterrey, "
             "and Intercontinental gold in his home state. All sourced."),
    tw_desc="Chad Gable: Olympian, four-time WWE tag champion and 2026 Intercontinental Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2003",
    height_imp="5&#8242;8&#8243;",
    weight_lb="202",
    vitals_tagline="American Alpha &middot; Alpha Academy &middot; El Grande Americano",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="W", title="WWE Shop", sub="Official merch", tag="Shop",
             href="https://shop.wwe.com/"),
        dict(ic="N", title="Raw on Netflix", sub="Watch weekly", tag="Watch",
             href="https://www.netflix.com/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Chad_Gable"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="2012 Olympian &middot; 4&times; WWE Tag Team Champion &middot; Intercontinental Champion 2026",
    hero_tag="Minneapolis, Minnesota &middot; <em>NXT &middot; SmackDown &middot; Raw &middot; AAA "
             "&middot; 2003&ndash;present</em>",
    now_label="NOW",
    now_bold="Raw, active",
    now_tail=(" &middot; lost the Intercontinental title to Ethan Page on November 2, 2026, and "
              "lost a No. 1 contenders triple threat on November 9"),
    hstats=[
        dict(value="4",    x=True,  label="WWE Tag Reigns"),
        dict(value="3",    x=False, label="Brands With Tag Gold"),
        dict(value="1",    x=True,  label="Intercontinental Title"),
        dict(value="2012", x=False, label="Olympic Games"),
    ],
    ghost_link="From the London mat to tag gold on NXT, SmackDown and Raw",
    vlabel="Est. 2003 &middot; Minneapolis, Minnesota",
    mono="CG",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Chad Gable</b> came to WWE as an Olympian. As Chas Betts he won the 2012 U.S. "
        "Olympic Trials at 84 kg in Greco-Roman and went to London. On August 6, 2012 he beat "
        "Keitani Graham of Micronesia, then lost to Pablo Shorey of Cuba and finished ninth. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4&times;</span>'
        '<span class="pull-cap">WWE tag title reigns: NXT and SmackDown with Jason Jordan, Raw with Bobby Roode and with Otis</span></span>'
        "He was born Charles Betts on March 8, 1986 in Minneapolis. He is a member of the "
        "Comanche Nation and a Northern Michigan University graduate.",

        "His tag history runs through three brands. With Jason Jordan as American Alpha he beat "
        "The Revival for the NXT Tag Team Championship at TakeOver: Dallas on April 1, 2016, and "
        "lost it back to them at TakeOver: The End 68 days later. On SmackDown the pair won a four "
        "corners elimination match on December 27, 2016 over The Wyatt Family, The Usos, and Heath "
        "Slater and Rhyno. The Usos took the belts on March 21, 2017. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">brands where he held tag gold: NXT, SmackDown and Raw</span></span>'
        "On Raw he and Bobby Roode beat AOP and Drake Maverick in a handicap match on December 10, "
        "2018 and held the Raw Tag Team Championship until The Revival beat them on February 11, "
        "2019. With Otis as Alpha Academy he beat RK-Bro for the same titles on January 10, 2022, "
        "and RK-Bro won them back on March 7.",

        "In between came Shorty G, a gimmick built on Baron Corbin's insult. Gable later called it "
        "the low point of his career. Alpha Academy started in November 2020 and added Maxxine "
        "Dupri in 2023. That August he beat Gunther by countout but lost the title rematch on "
        "September 4. In 2024 he trained Sami Zayn for WrestleMania XL. When Zayn gave him a title "
        "shot on April 15, Gable lost and then attacked him. Zayn beat him again at Clash at the "
        "Castle on June 15, and Gable left Alpha Academy two days later.",

        "A few points need setting straight. Gable was the Original El Grande Americano, revealed "
        "when he lost his mask in Monterrey on May 30, 2026. The second El Grande Americano has not "
        "been named by WWE or AAA, so this page does not name him. Sources give his "
        "Intercontinental reign as 92 or 93 days, so the page prints the dates. Wikipedia counts "
        "the Alpha Academy reign as 55 days.",

        "After losing to Penta on January 13, 2025, Gable began a lucha libre quest. In March he "
        "appeared as El Grande Americano, a masked man who denied being Gable. He beat Rey Fenix "
        "at WrestleMania 41 and took the Speed title from Dragon Lee in May 2025. A shoulder "
        "injury in June put him out, and a second Americano carried on. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">13</span>'
        '<span class="pull-cap">his Royal Rumble 2026 entry number, back as the Original El Grande Americano</span></span>'
        "He came back at No. 13 in the 2026 Royal Rumble. At AAA Noche de los Grandes he lost "
        "the Mask vs. Mask match, took the microphone, unmasked and brought his family into the ring.",

        "Back on Raw as himself, he won a seven-man gauntlet on July 13, 2026. At SummerSlam Night "
        "2 in Minneapolis on August 2 he made Penta tap to the ankle lock for the Intercontinental "
        "Championship, his first main-roster singles title. He beat Rey Mysterio, Dragon Lee in "
        "Mexico City, Rey Fenix, and Mysterio and Lee in a triple threat. Ethan Page took the title "
        "on November 2. As of November 16, 2026 he is active on Raw and has promised to win it back.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["Olympics", "WWE", "AAA"],
        promo_labels={"Olympics": "Olympics", "WWE": "WWE", "AAA": "AAA"},
        stats=[
            ("1&times;", "NXT tag title"),
            ("1&times;", "SmackDown tag title"),
            ("2&times;", "Raw tag titles"),
            ("1&times;", "Speed title"),
            ("1&times;", "Intercontinental title"),
            ("9th",      "London 2012"),
        ],
        lead=("Documented bouts and title changes from the 2012 Olympics to November 2026, a "
              "highlight subset and not a career count. No career win&ndash;loss total is "
              "published because none was verified. Filter by promotion or match type, tap a column "
              "header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature=[
        dict(rating="&mdash;", event="NXT TakeOver: Dallas, 2016", opponent="The Revival",
             stip="American Alpha win the NXT Tag Team Championship"),
        dict(rating="&mdash;", event="SmackDown Live, December 27, 2016", opponent="Four teams",
             stip="Four corners elimination for the SmackDown tag titles"),
        dict(rating="&mdash;", event="Raw, December 10, 2018", opponent="AOP & Drake Maverick",
             stip="Handicap match, Raw tag titles with Bobby Roode"),
        dict(rating="&mdash;", event="Raw, January 10, 2022", opponent="RK-Bro",
             stip="Alpha Academy win the Raw tag titles"),
        dict(rating="&mdash;", event="Raw, April 15, 2024", opponent="Sami Zayn",
             stip="The title shot that ended in the heel turn"),
        dict(rating="&mdash;", event="AAA Noche de los Grandes, 2026", opponent="El Grande Americano",
             stip="Mask vs. Mask in Monterrey; the unmasking"),
        dict(rating="&mdash;", event="SummerSlam 2026, Night 2", opponent="Penta",
             stip="Intercontinental title in Minneapolis"),
    ],
    signature_count_word="seven",
    signature_lead="The nights that made the Olympian. No card prints a star rating; none was verified at the source.",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("4",    "WWE tag reigns"),
            ("1",    "Intercontinental reign"),
            ("1",    "Speed reign, masked"),
            ("2012", "Pan American gold"),
        ],
        lead="Most of the gold came with a partner. The Intercontinental title is his alone.",
        rows=[
            dict(ic="IC", name="Intercontinental Championship", count="1",
                 sub="August 2, 2026, SummerSlam Night 2, Minneapolis, from Penta by ankle lock "
                     "&middot; defenses against Rey Mysterio, Dragon Lee, Rey Fenix and a triple "
                     "threat &middot; lost to Ethan Page on Raw in Brooklyn, November 2, 2026"),
            dict(ic="NX", name="NXT Tag Team Championship", count="1",
                 sub="With Jason Jordan as American Alpha &middot; April 1, 2016, TakeOver: Dallas, "
                     "from The Revival &middot; lost to The Revival at TakeOver: The End, June 8, "
                     "2016 &middot; <b>68 days</b>"),
            dict(ic="SD", name="SmackDown Tag Team Championship", count="1",
                 sub="With Jordan &middot; December 27, 2016, four corners elimination &middot; "
                     "lost to The Usos, March 21, 2017"),
            dict(ic="RW", name="Raw Tag Team Championship", count="2",
                 sub="With Bobby Roode, December 10, 2018, from AOP and Drake Maverick, lost to "
                     "The Revival February 11, 2019 &middot; with Otis, January 10, 2022, from "
                     "RK-Bro, lost to RK-Bro March 7, 2022 (55 days per Wikipedia)"),
            dict(ic="SP", name="WWE Speed Championship", count="1",
                 sub="As El Grande Americano &middot; from Dragon Lee, taped May 5, 2025, aired May 7"),
            dict(ic="OL", name="Amateur wrestling", count="6",
                 sub="2012 U.S. Olympic Trials, 84 kg &middot; 2012 Pan American gold &middot; "
                     "2012 Dave Schultz Memorial gold &middot; 2006 World University Games silver "
                     "&middot; 2004 Minnesota state champion &middot; London 2012, ninth"),
            dict(ic="AW", name="Awards", count="5",
                 sub="Wrestling Observer Rookie of the Year 2015 &middot; Most Underrated 2019 "
                     "and 2023 &middot; PWI Most Promising 2017 &middot; Observer Worst Gimmick "
                     "2019, for Shorty G"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Five teams, four tag title reigns, and one group that refused to help him.",
        cards=[
            dict(era="NXT &middot; SmackDown &middot; 2015&ndash;2017",
                 name="American Alpha",
                 members="Chad Gable, Jason Jordan",
                 desc="Debuted as a team July 15, 2015 and named in January 2016. NXT tag "
                      "champions in 2016, SmackDown tag champions from December 27, 2016. The team "
                      "ended when Jordan moved to Raw in July 2017."),
            dict(era="SmackDown &middot; 2017&ndash;2018",
                 name="Gable &amp; Benjamin",
                 members="Chad Gable, Shelton Benjamin",
                 desc="Put together by Daniel Bryan on August 22, 2017. Split in the April 16, "
                      "2018 Superstar Shake-up."),
            dict(era="Raw &middot; 2018&ndash;2019",
                 name="Gable &amp; Roode",
                 members="Chad Gable, Bobby Roode",
                 desc="Formed September 3, 2018. Raw tag champions from December 10, 2018 to "
                      "February 11, 2019."),
            dict(era="SmackDown &middot; Raw &middot; 2020&ndash;2024",
                 name="Alpha Academy",
                 members="Chad Gable, Otis, Maxxine Dupri",
                 desc="Gable recruited Otis on November 13, 2020. Raw tag champions in 2022. "
                      "Dupri joined in 2023. Gable left on June 17, 2024 after Otis and Dupri "
                      "refused to help him beat Sami Zayn."),
            dict(era="Raw &middot; 2024",
                 name="American Made",
                 members="Chad Gable, Brutus Creed, Julius Creed",
                 desc="Debuted August 5, 2024 against the Wyatt Sicks, who ended the feud in a "
                      "Street Fight on September 9."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One real name, five characters, one mask lost.",
        cards=[
            dict(mono="CB", era="Amateur &middot; 2004&ndash;2012", name="Chas Betts",
                 desc="Minnesota state champion and 2012 Olympian in Greco-Roman at 84 kg."),
            dict(mono="AA", era="NXT &middot; SmackDown &middot; 2015&ndash;2017", name="American Alpha",
                 desc="The amateur-wrestling tag team with Jason Jordan. Tag champions on two brands."),
            dict(mono="SG", era="SmackDown &middot; 2019&ndash;2020", name="Shorty G",
                 desc="Named for Baron Corbin's insult at Hell in a Cell 2019. Dropped in October 2020."),
            dict(mono="AC", era="2020&ndash;2024", name="Alpha Academy",
                 desc="The strict coach of Otis and Maxxine Dupri, until the 2024 turn on Sami Zayn."),
            dict(mono="GA", era="WWE &middot; AAA &middot; 2025&ndash;2026", name="El Grande Americano",
                 desc="The masked man who denied being Gable. Speed Champion in 2025; unmasked as the "
                      "Original on May 30, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From a Wisconsin debut and the London Olympics to Intercontinental gold in Minneapolis.",
        rows=[
            dict(year="2003", title="Debut",
                 desc="First independent match, in Wisconsin, on September 8."),
            dict(year="2012", title="Olympian",
                 desc="Wins the U.S. Olympic Trials and Pan American gold; ninth in London on August 6."),
            dict(year="2014", title="WWE",
                 desc="First WWE match at a Cocoa Beach house show on September 5."),
            dict(year="2015", title="Jason Jordan",
                 desc="NXT TV debut in January; first match with Jordan July 15."),
            dict(year="2016", title="Tag gold twice",
                 desc="NXT tag titles at TakeOver: Dallas on April 1; drafted to SmackDown; "
                      "SmackDown tag titles on December 27."),
            dict(year="2017", title="Partners change",
                 desc="Loses the titles to The Usos March 21; Jordan moves to Raw; teams with "
                      "Shelton Benjamin from August."),
            dict(year="2018", title="Raw tag champion",
                 desc="Teams with Bobby Roode from September 3; wins the Raw tag titles December 10."),
            dict(year="2019", title="Shorty G",
                 desc="Loses the titles February 11; reaches the King of the Ring final; beats "
                      "Corbin at Hell in a Cell."),
            dict(year="2020", title="Alpha Academy",
                 desc="Drops Shorty G in October; recruits Otis on November 13."),
            dict(year="2022", title="Raw tag champion again",
                 desc="Beats RK-Bro January 10; loses to them March 7 and at WrestleMania 38."),
            dict(year="2023", title="Gunther",
                 desc="Dupri joins; countout win over Gunther August 21; title loss September 4."),
            dict(year="2024", title="The turn",
                 desc="Attacks Sami Zayn April 15; loses to him June 15; leaves Alpha Academy; "
                      "American Made."),
            dict(year="2025", title="El Grande Americano",
                 desc="Loses to Penta January 13; the mask debuts in March; WrestleMania 41 win; "
                      "Speed title in May; shoulder injury in June."),
            dict(year="2026", title="Intercontinental Champion",
                 desc="Royal Rumble return; unmasked May 30; gauntlet win July 13; IC title August 2; "
                      "four defenses; loses to Ethan Page November 2."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The tag teams that traded belts with him, and the singles names of 2024 to 2026.",
        cards=[
            dict(name="The Revival",
                 desc="American Alpha took the NXT tag titles from them in 2016 and lost them back "
                      "68 days later. They also ended his Raw reign with Bobby Roode in 2019."),
            dict(name="Sami Zayn",
                 desc="Gable trained him for WrestleMania XL, then turned on him after losing a title "
                      "shot on April 15, 2024. Zayn beat him again at Clash at the Castle."),
            dict(name="Penta",
                 desc="Beat Gable in his January 13, 2025 debut, which sent Gable into the mask. "
                      "Gable took his Intercontinental title at SummerSlam 2026."),
            dict(name="Dragon Lee",
                 desc="Lost the Speed title to El Grande Americano in 2025, then lost to Gable for the "
                      "Intercontinental title in Mexico City and in the October 19 triple threat."),
            dict(name="Rey Mysterio",
                 desc="Gable's first title defense on August 17, 2026, and the man he pinned in the "
                      "triple threat on October 19."),
            dict(name="RK-Bro",
                 desc="Traded the Raw tag titles with Alpha Academy in 2022 and beat them again at "
                      "WrestleMania 38."),
            dict(name="Ethan Page",
                 desc="Attacked Gable after the October 19 defense and took the title on November 2, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Awards &amp; Recognition",
        lead="Honors from the mat and from the wrestling press.",
        rows=[
            dict(when="2012", title="U.S. Olympic team", kind="Amateur",
                 desc="Greco-Roman, 84 kg, after winning the Olympic Trials."),
            dict(when="2015", title="Observer Rookie of the Year", kind="Award",
                 desc="Wrestling Observer Newsletter."),
            dict(when="2017", title="PWI Most Promising Wrestler", kind="Award",
                 desc="Pro Wrestling Illustrated."),
            dict(when="2019", title="Observer Most Underrated", kind="Award",
                 desc="Won again in 2023. The same 2019 poll named Shorty G Worst Gimmick."),
            dict(when="2026", title="Intercontinental Champion", kind="Title",
                 desc="Won in front of his home crowd at SummerSlam."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("4", "WWE tag reigns"),
            ("3", "Brands with tag gold"),
            ("4", "IC title defenses"),
        ],
        rows=[
            dict(name="Tag champion on NXT, SmackDown and Raw",
                 sub="With Jason Jordan twice, with Bobby Roode and with Otis."),
            dict(name="An Olympian in the WWE ring",
                 sub="London 2012, Greco-Roman 84 kg, ninth place."),
            dict(name="Won the SmackDown tag titles in a four-team elimination",
                 sub="December 27, 2016, with Jordan."),
            dict(name="Intercontinental title in his home state",
                 sub="SummerSlam Night 2, Minneapolis, August 2, 2026."),
            dict(name="Unmasked on AAA television",
                 sub="Noche de los Grandes, Arena Monterrey, May 30, 2026."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Chad Gable", href="https://en.wikipedia.org/wiki/Chad_Gable"),
        dict(k="TheMat.com", v="London 2012, Day 2 results",
             href="https://www.themat.com/news/2012/august/06/tough-draws--tough-day-for-u-s-25408"),
        dict(k="WWE.com", v="American Alpha win at TakeOver: Dallas",
             href="https://www.wwe.com/shows/wwenxt/nxt-takeover-dallas-2016-04-01/article/american-alpha-revival-results"),
        dict(k="WWE.com", v="SmackDown tag titles, December 27, 2016",
             href="https://wwe.com/shows/smackdown/2016-12-27/article/four-corners-elimination-smackdown-tag-team-championship-match"),
        dict(k="WWE.com", v="Roode and Gable win the Raw tag titles",
             href="https://www.wwe.com/shows/raw/2018-12-10/article/bobby-roode-chad-gable-aop-drake-maverick-results"),
        dict(k="POST Wrestling", v="Unmasked at Noche de los Grandes", href="https://www.postwrestling.com/?p=135781"),
        dict(k="POST Wrestling", v="Intercontinental title at SummerSlam",
             href="https://www.postwrestling.com/2026/08/02/chad-gable-defeats-penta-wins-intercontinental-title-at-wwe-summerslam/"),
        dict(k="Wrestling Inc.", v="Retains against Dragon Lee in Mexico City",
             href="https://www.wrestlinginc.com/2258569/wwe-raw-chad-gable-dragon-lee-mens-intercontinental-title-retains/"),
        dict(k="Fightful", v="Ethan Page wins the title", href="https://www.fightful.com/?p=337117"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/chad-gable.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Chad Gable wrestle in the Olympics?",
            a="Yes. As Chas Betts he wrestled Greco-Roman at 84 kg at the 2012 London Olympics. He "
              "beat Keitani Graham, lost to Pablo Shorey of Cuba, and finished ninth.",
            q_ld="Was Chad Gable an Olympic wrestler?",
            a_ld="Yes. Chad Gable, competing as Chas Betts, represented the United States in "
                 "Greco-Roman wrestling at 84 kg at the 2012 London Olympics and finished ninth."),
        dict(
            q="What titles did American Alpha win?",
            a="Two. Gable and Jason Jordan won the NXT Tag Team Championship from The Revival at "
              "TakeOver: Dallas on April 1, 2016, and the SmackDown Tag Team Championship in a four "
              "corners elimination match on December 27, 2016.",
            q_ld="What championships did American Alpha hold?",
            a_ld="American Alpha, Chad Gable and Jason Jordan, held the NXT Tag Team Championship "
                 "(2016) and the SmackDown Tag Team Championship (2016 to 2017)."),
        dict(
            q="How many times was Chad Gable Raw Tag Team Champion?",
            a="Twice. With Bobby Roode from December 10, 2018 to February 11, 2019, and with Otis "
              "from January 10 to March 7, 2022.",
            q_ld="How many times did Chad Gable win the Raw Tag Team Championship?",
            a_ld="Chad Gable won the Raw Tag Team Championship twice: with Bobby Roode in December "
                 "2018 and with Otis as Alpha Academy in January 2022."),
        dict(
            q="Why did Chad Gable turn on Sami Zayn?",
            a="Gable trained Zayn for his WrestleMania XL win over Gunther. On April 15, 2024 Zayn "
              "gave him an Intercontinental title shot. Gable lost, then attacked Zayn during the "
              "celebration.",
            q_ld="When did Chad Gable turn heel on Sami Zayn?",
            a_ld="Chad Gable attacked Sami Zayn on WWE Raw on April 15, 2024, after losing an "
                 "Intercontinental Championship match to him."),
        dict(
            q="Is Chad Gable El Grande Americano?",
            a="He was the Original El Grande Americano. He lost a Mask vs. Mask match at AAA Noche "
              "de los Grandes in Monterrey on May 30, 2026 and unmasked in the ring. WWE has not "
              "named the man under the other mask.",
            q_ld="Was Chad Gable El Grande Americano?",
            a_ld="Yes. Chad Gable unmasked as the Original El Grande Americano after losing a Mask "
                 "vs. Mask match at AAA Noche de los Grandes on May 30, 2026."),
        dict(
            q="When did Chad Gable win the Intercontinental Championship?",
            a="At SummerSlam Night 2 in Minneapolis on August 2, 2026. He made Penta tap to the "
              "ankle lock. It was his first main-roster singles title.",
            q_ld="When did Chad Gable become Intercontinental Champion?",
            a_ld="Chad Gable won the WWE Intercontinental Championship from Penta at SummerSlam "
                 "Night 2 in Minneapolis on August 2, 2026."),
        dict(
            q="Did Dragon Lee beat Chad Gable for the Intercontinental title?",
            a="No. Gable made him tap to the ankle lock on Raw in Mexico City on September 14, "
              "2026, then raised his hand. He beat Lee again in a triple threat with Rey Mysterio "
              "on October 19.",
            q_ld="Who won Chad Gable vs Dragon Lee on WWE Raw in Mexico City?",
            a_ld="Chad Gable retained the Intercontinental Championship over Dragon Lee by ankle "
                 "lock submission on WWE Raw in Mexico City on September 14, 2026."),
        dict(
            q="Who beat Chad Gable for the Intercontinental title?",
            a="Ethan Page, on Raw at Barclays Center in Brooklyn on November 2, 2026. Page kicked "
              "him into an exposed turnbuckle and hit the Ego Plex.",
            q_ld="When did Chad Gable lose the Intercontinental Championship?",
            a_ld="Chad Gable lost the Intercontinental Championship to Ethan Page on WWE Raw on "
                 "November 2, 2026, in his fifth title defense."),
        dict(
            q="What is Chad Gable's status in November 2026?",
            a="Active on Raw. Rey Fenix pinned him in a No. 1 contenders triple threat with Big Cass "
              "on November 9. Gable has said he will win the title back.",
            q_ld="Is Chad Gable still wrestling in 2026?",
            a_ld="Yes. As of November 16, 2026, Chad Gable was an active WWE Raw wrestler, last "
                 "documented in a triple threat on Raw on November 9, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Charles Edward Betts"),
        dict(label="Born", value="March 8, 1986", sub="Minneapolis, Minnesota &middot; age 40"),
        dict(label="Billed from", value="Minneapolis, Minnesota"),
        dict(label="Height", value="5&#8242;8&#8243;", sub="173 cm, as billed"),
        dict(label="Weight", value="202 lb", sub="92 kg &middot; as billed"),
        dict(label="Amateur", value="2012 Olympian", sub="Greco-Roman, 84 kg"),
        dict(label="Debut", value="September 8, 2003", sub="Wisconsin"),
        dict(label="NXT TV debut", value="January 8, 2015"),
        dict(label="Tag partners", value="Jason Jordan &middot; Bobby Roode &middot; Otis"),
        dict(label="Finisher", value="Ankle lock"),
        dict(label="Last match", value="November 9, 2026", sub="triple threat, Raw"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1986-03-08",
    bornplace="Minneapolis, Minnesota, United States",
    nationality="United States",
    height_cm=173,
    weight_kg=92,
    ld=dict(
        alternateName=["Chas Betts", "Charles Betts", "Shorty G", "El Grande Americano"],
        award=["WWE Intercontinental Championship (1 reign, 2026)",
               "NXT Tag Team Championship (1 reign, with Jason Jordan)",
               "SmackDown Tag Team Championship (1 reign, with Jason Jordan)",
               "Raw Tag Team Championship (2 reigns, with Bobby Roode and Otis)",
               "WWE Speed Championship (1 reign, as El Grande Americano)",
               "Wrestling Observer Rookie of the Year (2015)"],
        knowsAbout=["Professional wrestling", "Greco-Roman wrestling", "Tag team wrestling",
                    "Amateur wrestling", "Lucha libre"],
        description="Chad Gable is an American professional wrestler signed to WWE and a 2012 "
                    "Olympic Greco-Roman wrestler. He won the NXT and SmackDown tag titles with "
                    "Jason Jordan, the Raw tag titles with Bobby Roode and with Otis, and the "
                    "Intercontinental Championship in 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Chad_Gable"],
    ),
)
