# -*- coding: utf-8 -*-
"""Carlito - dossier data.

Compiled November 9, 2026, from data/carlito.md (every fact there carries a URL).
New page: no earlier Wrestle Lore page existed. Status as of 2026-11-09: not under
WWE contract since June 2025, working independent dates. He was announced for a
Guerra de Titanes show in Chile on June 14, 2026; that appearance was not confirmed
in an opened source, so the page says "announced."

Deliberate omissions:
  * No career win-loss total. Cagematch was not reachable and none was verified.
  * No Signature section. No star rating for any Carlito match was verified.
  * No walk-out band. WWE.com lists no theme and no opened source confirmed one.
  * No social links. No official X or Instagram account was verified.
  * No WWC Universal reign count is printed as fact. Wikipedia says 13 in one
    place and 17 in another; the page shows the range and flags it.
  * Rows without a verified exact date stay in prose: the September 2008 WWE Tag
    Team title win with Primo, the 2007 Royal Rumble, the 2025 Andre the Giant
    Memorial Battle Royal, the 2016 Universal cash-in, the 2012 FWE title win.
  * The exact catchphrase wording is not quoted. WWE.com's paraphrase is used.
"""

ROWS = [
    # ---- WWC (Puerto Rico)
    dict(result="W", date="2000-01-29", promo="WWC", landmark=True,
         event="WWC, Puerto Rico", opponent="Ray González",
         stip="First Universal title, at 20", title="WWC Universal Heavyweight"),
    dict(result="W", date="2000-07-16", promo="WWC",
         event="WWC Aniversario", opponent="Ray González",
         stip="Regains the title", title="WWC Universal Heavyweight"),
    dict(result="W", date="2001-12-01", promo="WWC",
         event="WWC, last show of 2001", opponent="Ray González",
         stip="Wins the title back", title="WWC Universal Heavyweight"),
    # ---- WWE, first run
    dict(result="W", date="2004-10-07", promo="WWE", landmark=True,
         event="SmackDown", opponent="John Cena",
         stip="His first main-roster match", title="WWE United States Championship"),
    dict(result="L", date="2004-11-18", promo="WWE",
         event="SmackDown", opponent="John Cena",
         stip="Ends a 42-day reign", title="WWE United States Championship"),
    dict(result="W", date="2005-05-22", promo="WWE",
         event="Judgment Day 2005", opponent="Big Show",
         stip="Singles", title=""),
    dict(result="W", date="2005-06-20", promo="WWE", landmark=True,
         event="Raw", opponent="Shelton Benjamin",
         stip="Title change", title="Intercontinental Championship"),
    dict(result="L", date="2005-09-18", promo="WWE", landmark=True,
         event="Unforgiven", opponent="Ric Flair",
         stip="Title change", title="Intercontinental Championship"),
    dict(result="L", date="2006-01-08", promo="WWE", type="tag", landmark=True,
         event="New Year's Revolution", opponent="Elimination Chamber field",
         stip="Elimination Chamber; final two, eliminated by John Cena", title="WWE Championship"),
    dict(result="L", date="2006-04-02", promo="WWE", type="tag",
         event="WrestleMania 22", opponent="Big Show & Kane",
         stip="Tag, with Chris Masters", title="World Tag Team Championship"),
    dict(result="L", date="2008-03-30", promo="WWE", type="tag",
         event="WrestleMania XXIV", opponent="Money in the Bank field",
         stip="Money in the Bank ladder match", title=""),
    dict(result="W", date="2009-04-05", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 25", opponent="The Miz & John Morrison",
         stip="Tag, with Primo; unifies both titles", title="WWE and World Tag Team Championships"),
    dict(result="L", date="2009-06-28", promo="WWE", type="tag",
         event="The Bash", opponent="Edge & Chris Jericho; Ted DiBiase Jr. & Cody Rhodes",
         stip="Triple threat tag, with Primo", title="Unified WWE Tag Team Championship"),
    # ---- WWC and independents, 2010-2014
    dict(result="W", date="2010-11-27", promo="WWC", landmark=True,
         event="WWC, Puerto Rico", opponent="Shelton Benjamin",
         stip="Title change, six months after his WWE release", title="WWC Universal Heavyweight"),
    dict(result="L", date="2012-10-26", promo="IND",
         event="Wrestling New Classic, Japan", opponent="Tajiri",
         stip="Singles", title=""),
    dict(result="L", date="2013-06-21", promo="IND",
         event="Family Wrestling Entertainment", opponent="John Hennigan (John Morrison)",
         stip="Title change", title="FWE Heavyweight"),
    dict(result="W", date="2014-07-19", promo="WWC",
         event="WWC, Puerto Rico", opponent="TNT",
         stip="First Puerto Rico title reign", title="WWC Puerto Rico Heavyweight"),
    dict(result="L", date="2014-10-10", promo="WWC",
         event="WWC, Puerto Rico", opponent="Gilbert",
         stip="Title change", title="WWC Puerto Rico Heavyweight"),
    # ---- WWE return
    dict(result="L", date="2021-01-31", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble 2021", opponent="The 2021 Rumble field",
         stip="Entrant No. 8, eliminated by Elias", title=""),
    dict(result="W", date="2021-02-01", promo="WWE", type="tag",
         event="Raw", opponent="Elias & Jaxson Ryker",
         stip="Tag, with Jeff Hardy; first Raw match since 2010", title=""),
    # ---- after WWE
    dict(result="W", date="2025-05-31", promo="WWC", landmark=True,
         event="WWC Summer Madness", opponent="Ray González",
         stip="First non-WWE match in close to two years", title="WWC Puerto Rico Heavyweight"),
    dict(result="L", date="2025-08-30", promo="WWC", type="tag",
         event="WWC Aniversario 52, Bayamón", opponent="Xavant, Chicano & Matt Hardy",
         stip="Four-way main event; Xavant pins Hardy after Carlito's Backstabber",
         title="WWC Universal Heavyweight"),
]

DATA = dict(
    slug="carlito",
    name="Carlito",
    realname="Carlos Edwin Colón Coates Jr.",
    epithet="Caribbean Cool",
    hook="Record, Titles & the Apple",
    art="carlito",

    meta_desc=("Carlito, born Carlos Colón Jr.: son of WWC founder Carlos Colón, WWC Universal "
               "champion at 20, beat John Cena for the US title in his WWE debut, Intercontinental "
               "champion, unified the tag titles with Primo at WrestleMania 25, Judgment Day member. "
               "Full sourced record and career."),
    og_desc=("Carlito: the WWC family business, the 2004 debut win over John Cena, the apple, the "
             "Intercontinental title, the Colóns' WrestleMania 25 unification, the 2021 Royal Rumble "
             "and the LWO and Judgment Day run, all sourced."),
    tw_desc="Carlito: won the US title from John Cena in his first WWE match and spat apples at anyone who wasn't cool.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1999",
    height_imp="5&#8242;10&#8243;",
    weight_lb="240",
    vitals_tagline="Caribbean Cool",
    support_note="Profile &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/Carlito"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Carlito_(wrestler)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="WWC Universal champion at 20 &middot; US champion in his first WWE match &middot; the apple",
    hero_tag="Santurce, San Juan, Puerto Rico &middot; billed from San Juan &middot; <em>WWC &middot; OVW &middot; "
             "WWE &middot; independents &middot; 1999&ndash;present</em>",
    now_label="NOW",
    now_bold="Free agent, independent",
    now_tail=(" &middot; out of WWE since his contract expired in June 2025; won and later vacated the WWC "
              "Puerto Rico title in 2025; announced for a June 14, 2026 show in Chile"),
    hstats=[
        dict(value="42",   x=False, label="Day US Title Reign"),
        dict(value="2",    x=True,  label="Tag Belts Held at Once"),
        dict(value="1",    x=True,  label="Intercontinental Title"),
        dict(value="2004", x=False, label="Beat Cena on Debut"),
    ],
    ghost_link="From the founder's son in Bayamón to the man with the apple",
    vlabel="Est. 1999 &middot; San Juan, Puerto Rico",
    mono="C",

    # ---------------------------------------------------------------- 01 overview
    overview=[
        "<b>Carlito</b> won a championship in his first WWE match. On October 7, 2004, on "
        "SmackDown, the debuting Puerto Rican beat John Cena for the United States Championship "
        "and held it for 42 days. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">42</span>'
        '<span class="pull-cap">days as United States Champion, won from John Cena in his first main-roster match</span></span>'
        "WWE.com describes the act in one line: a cool, opinionated southpaw who carried an apple "
        "and spat a mouthful of it at anyone he decided was not cool. He was billed as Carlito "
        "Caribbean Cool.",

        "He grew up inside the business. His father, Carlos Colón, founded the World Wrestling "
        "Council in Puerto Rico, and his brother Eddie (Primo), sister Stacy and cousin Orlando "
        "(Epico) all wrestled. Born Carlos Edwin Colón Coates Jr. in Santurce on February 21, 1979, "
        "he worked as a WWC cameraman in 1999 before his father and Isaac Rosario trained him for "
        "the ring. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">20</span>'
        '<span class="pull-cap">his age when he first won the WWC Universal Heavyweight Championship, January 29, 2000</span></span>'
        "As Carly Colón he beat Ray González for the WWC Universal Heavyweight Championship on "
        "January 29, 2000. Sources disagree on how many times he has held it since: Wikipedia "
        "gives 13 in one place and 17 in another.",

        "WWE signed him to a developmental deal on June 2, 2003 and sent him to Ohio Valley "
        "Wrestling. After the Cena win he hosted Carlito's Cabana, beat Big Show at Judgment Day "
        "2005, and took the Intercontinental Championship from Shelton Benjamin on Raw on June 20, "
        "2005. Ric Flair beat him for it at Unforgiven that September. He was one of the last two "
        "men in the January 2006 Elimination Chamber, and in 2006 he had an on-screen relationship "
        "with Trish Stratus. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2</span>'
        '<span class="pull-cap">tag titles held at once by the Colóns after WrestleMania 25, the first team to do it</span></span>'
        "With Primo he won the WWE Tag Team Championship in September 2008, then beat The Miz and "
        "John Morrison at WrestleMania 25 on April 5, 2009 to hold both WWE tag titles at once. "
        "Edge and Chris Jericho took the unified belts at The Bash on June 28, 2009.",

        "WWE released him on May 21, 2010 after a wellness policy violation, when he refused to "
        "attend rehabilitation for a reported painkiller addiction. He went home to WWC, where he "
        "took the Universal title from Shelton Benjamin that November, and spent the next decade "
        "on independent cards in Mexico, Japan, Europe and the Middle East. He returned to WWE as "
        "No. 8 in the 2021 Royal Rumble, then came back again at Backlash 2023 in San Juan to help "
        "Bad Bunny beat Damian Priest. He re-signed, worked with Rey Mysterio's LWO, turned on the "
        "group after WrestleMania XL, and joined The Judgment Day on August 5, 2024.",

        "His WWE contract ran out in June 2025 and he left The Judgment Day without an angle. "
        "On May 31, 2025 he had already won the WWC Puerto Rico Heavyweight Championship from Ray "
        "González at Summer Madness, and at Aniversario 52 on August 30 he hit Matt Hardy with the "
        "Backstabber in a four-way that Xavant won. The same night his brother Primo lost a "
        "retirement match. As of November 9, 2026, Carlito is a free agent working independent "
        "dates, with a Guerra de Titanes booking in Chile announced for June 14, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWC", "WWE", "IND"],
        promo_labels={"WWC": "WWC", "WWE": "WWE", "IND": "Indies"},
        stats=[
            ("1&times;", "US title"),
            ("1&times;", "Intercontinental"),
            ("2&times;", "WWE tag titles"),
            ("2&times;", "WWC Puerto Rico"),
            ("2000",     "First Universal title"),
            ("2021",     "Royal Rumble return"),
        ],
        lead=("Twenty-two documented bouts and title changes from 2000 to 2025, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none was "
              "verified. Title wins without a verified exact date, such as the September 2008 tag "
              "title win with Primo, are in the prose and the Championships section instead. Filter "
              "by promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("13&ndash;17", "WWC Universal reigns"),
            ("1&times;",    "United States"),
            ("1&times;",    "Intercontinental"),
            ("2&times;",    "WWE tag titles"),
        ],
        lead=("His world titles are WWC's, and the count is disputed. In WWE he held the United "
              "States, Intercontinental and both tag championships, all between 2004 and 2009."),
        rows=[
            dict(ic="U", name="WWC Universal Heavyweight Championship", count="13&ndash;17",
                 sub="Count disputed: Wikipedia says 13 in the body and 17 in the lead &middot; first "
                     "reign January 29, 2000 from Ray González &middot; July 16, 2000 at Aniversario "
                     "&middot; December 1, 2001 &middot; November 27, 2010 from Shelton Benjamin "
                     "&middot; a 2016 cash-in &middot; also traded with Vampiro, Chicky Starr, Sabu "
                     "and others"),
            dict(ic="US", name="WWE United States Championship", count="1",
                 sub="October 7, 2004, SmackDown, from John Cena in his first main-roster match "
                     "&middot; <b>42 days</b> &middot; lost back to Cena November 18, 2004"),
            dict(ic="IC", name="WWE Intercontinental Championship", count="1",
                 sub="June 20, 2005, Raw, from Shelton Benjamin &middot; lost to Ric Flair at "
                     "Unforgiven, September 18, 2005"),
            dict(ic="T", name="WWE Tag Team Championship", count="1",
                 sub="With Primo &middot; September 2008, from Curt Hawkins and Zack Ryder"),
            dict(ic="T", name="World Tag Team Championship", count="1",
                 sub="With Primo &middot; April 5, 2009, WrestleMania 25, from The Miz and John "
                     "Morrison, unifying both belts &middot; lost to Edge and Chris Jericho at The "
                     "Bash, June 28, 2009"),
            dict(ic="PR", name="WWC Puerto Rico Heavyweight Championship", count="2",
                 sub="July 19, 2014, from TNT; lost to Gilbert October 10, 2014 &middot; May 31, "
                     "2025, Summer Madness, from Ray González; vacated later that June, per one source"),
            dict(ic="WT", name="WWC World Tag Team Championship", count="1+",
                 sub="With Primo &middot; won March 16, 2002 &middot; opponents and later reigns "
                     "not verified"),
            dict(ic="FW", name="FWE Heavyweight Championship", count="1",
                 sub="October 6, 2012 &middot; lost to John Hennigan June 21, 2013"),
            dict(ic="FC", name="FC Television Championship", count="1",
                 sub="Funking Conservatory &middot; his first title outside Puerto Rico"),
            dict(ic="Q", name="QPW Tag Team Championship", count="1",
                 sub="Qatar Pro Wrestling, with Chris Masters"),
            dict(ic="+", name="Other independent titles", count="10",
                 sub="One reign each, per Wikipedia: ASWA Heavyweight, BTW Heavyweight, 1WS World "
                     "Heavyweight, GWF Berlin, IWA Florida Heavyweight, IWS Intercontinental, Magnum "
                     "Heavyweight, PWE United States, PWA Elite, WAR World Heavyweight"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Family first, then whoever needed a cool partner.",
        cards=[
            dict(era="WWC &middot; 2002 &middot; WWE &middot; 2008&ndash;2009",
                 name="The Colóns",
                 members="Carlito, Primo (Eddie Colón)",
                 desc="The brothers won the WWC World Tag Team title on March 16, 2002. In WWE they "
                      "won the WWE Tag Team Championship in September 2008 and unified it with the "
                      "World Tag Team Championship at WrestleMania 25."),
            dict(era="WWE &middot; 2006",
                 name="Carlito & Chris Masters",
                 members="Carlito, Chris Masters",
                 desc="Challenged Big Show and Kane for the World Tag Team Championship at "
                      "WrestleMania 22 and lost. Years later they held the QPW tag titles in Qatar."),
            dict(era="WWE &middot; 2023&ndash;2024",
                 name="LWO (Latino World Order)",
                 members="Rey Mysterio's group; Santos Escobar and others",
                 desc="He came back at Backlash 2023 to help Bad Bunny and the LWO, and was their "
                      "mystery partner at Fastlane that October. He turned on them after "
                      "WrestleMania XL."),
            dict(era="WWE &middot; Aug 2024&ndash;Jun 2025",
                 name="The Judgment Day",
                 members="Carlito, Dominik Mysterio, Liv Morgan, Raquel Rodriguez, JD McDonagh",
                 desc="Made an official member on Raw on August 5, 2024, the night Rhea Ripley and "
                      "Damian Priest were removed. He helped Dominik keep the Intercontinental title "
                      "the night after WrestleMania 41 and left when his contract expired in June "
                      "2025."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Six names on the record. The apple is the one people remember.",
        cards=[
            dict(mono="CC", era="WWC &middot; 1999&ndash;2003", name="Carly Colón",
                 desc="The founder's son, a cameraman in 1999 and Universal champion by January 2000."),
            dict(mono="OV", era="OVW &middot; 2003&ndash;2004", name="Carly, then Carlos Colón Jr.",
                 desc="Developmental names in Ohio Valley Wrestling. He turned heel in February 2004 by joining "
                      "Bolin Services."),
            dict(mono="AP", era="WWE &middot; 2004&ndash;2010", name="Carlito Caribbean Cool",
                 desc="The apple-spitting southpaw who beat John Cena on debut."),
            dict(mono="CB", era="WWE &middot; 2005", name="Host of Carlito's Cabana",
                 desc="His interview segment from after WrestleMania 21 until late 2005."),
            dict(mono="PR", era="WWC &amp; indies &middot; 2010&ndash;2023", name="Carlito Colón",
                 desc="Home-promotion champion and touring headliner in Mexico, Japan, Europe and "
                      "Qatar."),
            dict(mono="JD", era="WWE &middot; 2023&ndash;2025", name="LWO ally, then Judgment Day",
                 desc="Backlash 2023 hero in San Juan, then the turn on the LWO and ten months in "
                      "The Judgment Day."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Cameraman in his father's promotion to Cena's first conqueror on SmackDown.",
        rows=[
            dict(year="1999", title="Starts in WWC",
                 desc="Works as a WWC cameraman from July. His in-ring debut is dated November 27, "
                      "1999 or January 2000, depending on the source."),
            dict(year="2000", title="Universal champion at 20",
                 desc="Beats Ray González for the WWC Universal Heavyweight Championship on January "
                      "29 and wins it back from him at Aniversario on July 16."),
            dict(year="2001", title="XWF and another title",
                 desc="Appears for the X Wrestling Federation on November 13 and takes the Universal "
                      "title from González on December 1."),
            dict(year="2002", title="Tag champion with Primo",
                 desc="Wins the WWC World Tag Team Championship with his brother on March 16."),
            dict(year="2003", title="Signs with WWE",
                 desc="Loses tryout matches to Tommy Dreamer and Jamie Noble in May, signs a "
                      "developmental deal on June 2, and reports to Ohio Valley Wrestling."),
            dict(year="2004", title="Beats Cena on debut",
                 desc="Turns heel in OVW in February. Debuts on SmackDown on October 7 and wins the "
                      "United States title from John Cena, then loses it back on November 18."),
            dict(year="2005", title="Cabana and the IC title",
                 desc="Launches Carlito's Cabana after WrestleMania 21, beats Big Show at Judgment "
                      "Day, wins the Intercontinental title from Shelton Benjamin on June 20 and "
                      "loses it to Ric Flair at Unforgiven on September 18."),
            dict(year="2006", title="Final two in the Chamber",
                 desc="Is the last man eliminated by John Cena at New Year's Revolution on January 8, "
                      "loses a WrestleMania 22 tag title shot with Chris Masters, and pairs on screen "
                      "with Trish Stratus."),
            dict(year="2008", title="The Colóns",
                 desc="Competes in the WrestleMania XXIV Money in the Bank match on March 30, then "
                      "wins the WWE Tag Team Championship with Primo in September."),
            dict(year="2009", title="Both tag belts at once",
                 desc="Beats The Miz and John Morrison at WrestleMania 25 on April 5 to unify the "
                      "titles, and loses them at The Bash on June 28."),
            dict(year="2010", title="Released, then home",
                 desc="Released on May 21 after a wellness policy violation. Takes the WWC Universal "
                      "title from Shelton Benjamin on November 27."),
            dict(year="2011", title="AAA",
                 desc="Works AAA's Rey de Reyes in Mexico."),
            dict(year="2012", title="Japan and FWE",
                 desc="Wins the FWE Heavyweight title on October 6 and loses to Tajiri in Japan on "
                      "October 26. He drops the FWE belt to John Hennigan in June 2013."),
            dict(year="2014", title="Puerto Rico champion",
                 desc="Wins the WWC Puerto Rico Heavyweight title from TNT on July 19 and loses it to "
                      "Gilbert on October 10."),
            dict(year="2017", title="On screen",
                 desc="Plays Big Kurt Jackson on Netflix's GLOW through 2019, then appears on The "
                      "Edge & Christian Show in 2018 and The Goldbergs in 2019."),
            dict(year="2021", title="Royal Rumble return",
                 desc="Enters the Royal Rumble at No. 8 on January 31 and is eliminated by Elias. The "
                      "next night he and Jeff Hardy beat Elias and Jaxson Ryker on Raw."),
            dict(year="2023", title="Backlash in San Juan",
                 desc="Helps Bad Bunny beat Damian Priest at Backlash in May, re-signs, and is the "
                      "LWO's mystery partner at Fastlane in October."),
            dict(year="2024", title="Turns, then joins The Judgment Day",
                 desc="Feuds with Santos Escobar, is drafted to Raw, turns on the LWO after "
                      "WrestleMania XL, and becomes an official Judgment Day member on August 5."),
            dict(year="2025", title="Out of WWE, back in WWC",
                 desc="Wins the WWC Puerto Rico title on May 31. His WWE contract expires in June. "
                      "He loses a four-way for the Universal title at Aniversario 52 on August 30, "
                      "the night Primo retires."),
            dict(year="2026", title="Free agent",
                 desc="Announced in April for Guerra de Titanes' Supervivencia show in Chile on June "
                      "14. As of November 9 he holds no verified title and no major-promotion "
                      "contract."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men on the other side of the apple.",
        cards=[
            dict(name="John Cena", slug="john-cena",
                 desc="Lost the United States title to Carlito in Carlito's first SmackDown match on "
                      "October 7, 2004 and won it back 42 days later. Cena was also the man who "
                      "eliminated him last from the January 2006 Elimination Chamber."),
            dict(name="Shelton Benjamin",
                 desc="Lost the Intercontinental title to him on Raw in June 2005. Five years later "
                      "Carlito took the WWC Universal title from Benjamin in Puerto Rico."),
            dict(name="Ric Flair",
                 desc="Ended his Intercontinental reign at Unforgiven on September 18, 2005."),
            dict(name="Ray González",
                 desc="His WWC measuring stick. Carlito took the Universal title from him in January "
                      "2000, July 2000 and December 2001, and the Puerto Rico title in May 2025."),
            dict(name="Damian Priest",
                 desc="Lost to Bad Bunny at Backlash 2023 after Carlito's help, kept Carlito at arm's "
                      "length in 2024, and was removed from The Judgment Day the night Carlito "
                      "joined."),
            dict(name="Rey Mysterio", slug="rey-mysterio",
                 desc="Brought Carlito into the LWO. Mysterio said he pulled strings to keep Carlito "
                      "with the group in the 2024 draft, and Carlito turned on the LWO that spring."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Screen",
        lead="A few acting credits and one talk show of his own.",
        rows=[
            dict(when="2005", title="Carlito's Cabana", kind="TV segment",
                 desc="His WWE interview segment, launched after WrestleMania 21 and dropped late "
                      "that year."),
            dict(when="2017&ndash;19", title="GLOW", kind="Series",
                 desc="Netflix. Played Big Kurt Jackson in five episodes, credited as Carlos Edwin."),
            dict(when="2018", title="The Edge & Christian Show That Totally Reeks of Awesomeness",
                 kind="Series", desc="WWE Network. Appeared as himself in one episode."),
            dict(when="2019", title="The Goldbergs", kind="Series",
                 desc="ABC. Played Spur Wielding in one episode."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("42", "Day US reign on debut"),
            ("2",  "Tag belts at once"),
            ("20", "Age at first Universal title"),
        ],
        rows=[
            dict(name="Won the US title in his first WWE match",
                 sub="Beat John Cena on SmackDown, October 7, 2004."),
            dict(name="Part of the first team to hold both WWE tag titles at once",
                 sub="With Primo, WrestleMania 25, April 5, 2009."),
            dict(name="Universal champion at 20",
                 sub="Beat Ray González on January 29, 2000. Wikipedia calls him the youngest "
                     "winner; the title's own page gives conflicting ages, so the page does not "
                     "claim the record."),
            dict(name="Second Puerto Rican Intercontinental Champion",
                 sub="After Pedro Morales, per Wikipedia. Not cross-checked."),
            dict(name="Final two in the 2006 Elimination Chamber",
                 sub="New Year's Revolution, January 8, 2006; John Cena eliminated him last."),
            dict(name="Titles on four continents",
                 sub="North America, Asia (Qatar), Europe (Germany, Italy) and Australia, per "
                     "Wikipedia's championship list."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. His WWC "
                  "Universal reign count is disputed between 13 and 17."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/Carlito"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Carlito_(wrestler)"),
        dict(k="Wikipedia", v="The Judgment Day", href="https://en.wikipedia.org/wiki/The_Judgment_Day_(professional_wrestling)"),
        dict(k="Wikipedia", v="WWC Universal Heavyweight Championship",
             href="https://en.wikipedia.org/wiki/WWC_Universal_Heavyweight_Championship"),
        dict(k="F4W", v="Free agent after WWE contract expires, June 2025",
             href="https://www.f4wonline.com/news/wwe/carlito-free-agent-wwe-contract-expires"),
        dict(k="Fightful", v="Wins the WWC Puerto Rico title at Summer Madness",
             href="https://www.fightful.com/wrestling/carlito-wins-wwc-puerto-rico-championship-wwc-summer-madness"),
        dict(k="PWMania", v="WWC Aniversario 52 results",
             href="https://www.pwmania.com/?p=504580"),
        dict(k="24 Horas", v="Guerra de Titanes booking, June 14, 2026",
             href="https://www.24horas.cl/deportes/mas-deportes/the-masterpiece-y-el-boricua-cool-dos-ex-wwe-seran-parte-del-nuevo-show"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/carlito.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Carlito beat John Cena in his WWE debut?",
            a="Yes. In his first main-roster match, on SmackDown on October 7, 2004, he beat John "
              "Cena for the United States Championship. He held it for 42 days and lost it back to "
              "Cena on November 18, 2004.",
            q_ld="Did Carlito beat John Cena in his WWE debut?",
            a_ld="Yes. Carlito beat John Cena for the WWE United States Championship in his first "
                 "main-roster match, on SmackDown on October 7, 2004. He held the title for 42 days "
                 "before losing it back to Cena on November 18, 2004."),
        dict(
            q="Why did Carlito spit apples?",
            a="It was the core of the Carlito Caribbean Cool act. WWE.com describes him carrying an "
              "apple and spitting a mouthful of it at anyone he considered uncool.",
            q_ld="Why did Carlito spit apples at people?",
            a_ld="Spitting apple was the signature of Carlito's Caribbean Cool character in WWE from "
                 "2004. According to WWE.com, he carried an apple and spat a mouthful of it at "
                 "anyone he considered uncool."),
        dict(
            q="Who is Carlito's father?",
            a="Carlos Colón, the founder of the World Wrestling Council in Puerto Rico. Carlito's "
              "brother Eddie wrestled as Primo, his sister Stacy wrestled in WWC, and his cousin "
              "Orlando wrestled as Epico.",
            q_ld="Who is Carlito's father?",
            a_ld="Carlito's father is Carlos Colón, founder of the World Wrestling Council (WWC) in "
                 "Puerto Rico. Carlito's brother Eddie Colón wrestled as Primo, and his cousin "
                 "Orlando Colón wrestled as Epico."),
        dict(
            q="When did Carlito win the Intercontinental Championship?",
            a="On Raw on June 20, 2005, from Shelton Benjamin. Ric Flair beat him for it at "
              "Unforgiven on September 18, 2005.",
            q_ld="When did Carlito win the Intercontinental Championship?",
            a_ld="Carlito won the WWE Intercontinental Championship from Shelton Benjamin on Raw on "
                 "June 20, 2005, and lost it to Ric Flair at Unforgiven on September 18, 2005."),
        dict(
            q="What did Carlito and Primo win at WrestleMania 25?",
            a="They beat The Miz and John Morrison on April 5, 2009 to unify the WWE Tag Team and "
              "World Tag Team Championships, the first team to hold both at once. Edge and Chris "
              "Jericho beat them for the unified titles at The Bash on June 28, 2009.",
            q_ld="What did Carlito and Primo win at WrestleMania 25?",
            a_ld="At WrestleMania 25 on April 5, 2009, Carlito and Primo beat The Miz and John "
                 "Morrison to unify the WWE Tag Team Championship and the World Tag Team "
                 "Championship. They lost the unified titles to Edge and Chris Jericho at The Bash "
                 "on June 28, 2009."),
        dict(
            q="Why was Carlito released by WWE in 2010?",
            a="WWE released him on May 21, 2010 after a wellness policy violation, when he refused "
              "to go to rehabilitation for a reported painkiller addiction.",
            q_ld="Why was Carlito released by WWE in 2010?",
            a_ld="Carlito was released by WWE on May 21, 2010 following a violation of the WWE "
                 "Wellness Policy and his refusal to attend rehabilitation for a reported "
                 "painkiller addiction."),
        dict(
            q="How many times has Carlito held the WWC Universal Championship?",
            a="Sources disagree. Wikipedia's biography says 13 in one section and 17 in another, and "
              "the title's own page has no combined count. His first reign began January 29, 2000, "
              "when he beat Ray González at age 20.",
            q_ld="How many times has Carlito been WWC Universal Heavyweight Champion?",
            a_ld="The count is disputed: Wikipedia gives both 13 and 17 reigns for Carlito as WWC "
                 "Universal Heavyweight Champion. His first reign began on January 29, 2000, when "
                 "he beat Ray González."),
        dict(
            q="Was Carlito in the 2021 Royal Rumble?",
            a="Yes. He entered at No. 8 on January 31, 2021 and was eliminated by Elias. The next "
              "night he and Jeff Hardy beat Elias and Jaxson Ryker on Raw, his first Raw match since "
              "2010.",
            q_ld="Was Carlito in the 2021 Royal Rumble?",
            a_ld="Yes. Carlito returned to WWE in the 2021 Royal Rumble on January 31, 2021, "
                 "entering at number 8. Elias eliminated him. The next night he teamed with Jeff "
                 "Hardy to beat Elias and Jaxson Ryker on Raw."),
        dict(
            q="When did Carlito join The Judgment Day?",
            a="He became an official member on Raw on August 5, 2024, after SummerSlam. He had "
              "turned on the LWO after WrestleMania XL. He left the group in June 2025 when his WWE "
              "contract expired.",
            q_ld="When did Carlito join The Judgment Day?",
            a_ld="Carlito officially joined The Judgment Day on Raw on August 5, 2024, after turning "
                 "on the LWO earlier in 2024. He left the group when his WWE contract expired in "
                 "June 2025."),
        dict(
            q="Is Carlito still in WWE?",
            a="No. His contract expired in June 2025 and F4W reported him a free agent on June 14, "
              "2025. As of November 9, 2026 he works independent dates, including WWC in Puerto "
              "Rico, and was announced for a Guerra de Titanes show in Chile on June 14, 2026.",
            q_ld="Is Carlito still in WWE in 2026?",
            a_ld="No. As of November 9, 2026, Carlito is not under WWE contract. His contract expired "
                 "in June 2025. He has since wrestled for World Wrestling Council in Puerto Rico and "
                 "was announced for a Guerra de Titanes event in Chile on June 14, 2026."),
        dict(
            q="What is Carlito's finishing move?",
            a="The Backstabber. WWE.com lists it as his signature move, and he hit it on Matt Hardy "
              "at WWC Aniversario 52 in 2025.",
            q_ld="What is Carlito's finishing move?",
            a_ld="Carlito's signature finishing move is the Backstabber."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Carlos Edwin Colón Coates Jr."),
        dict(label="Born", value="February 21, 1979",
             sub="Santurce, San Juan, Puerto Rico &middot; age 47"),
        dict(label="Billed from", value="San Juan, Puerto Rico", sub="per WWE.com; also &ldquo;The Caribbean&rdquo;"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm, as billed"),
        dict(label="Weight", value="240 lb", sub="109 kg &middot; as billed"),
        dict(label="Trained by", value="Carlos Colón &middot; Isaac Rosario"),
        dict(label="Debut", value="1999", sub="November 27, 1999 or January 2000; sources differ"),
        dict(label="WWE debut", value="October 7, 2004", sub="SmackDown, W over John Cena for the US title"),
        dict(label="Finisher", value="Backstabber"),
        dict(label="Family", value="Carlos Colón (father) &middot; Primo (brother) &middot; Epico (cousin)"),
        dict(label="Also known as", value="Carly Colón &middot; Carlito Caribbean Cool &middot; Carlito Colón"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1979-02-21",
    bornplace="Santurce, San Juan, Puerto Rico",
    nationality="Puerto Rico",
    height_cm=178,
    weight_kg=109,
    ld=dict(
        alternateName=["Carly Colón", "Carlito Caribbean Cool", "Carlito Colón", "Carlitos",
                       "Carlos Colón Jr.", "Carlos Edwin Colón Coates Jr."],
        award=["WWE United States Championship (1 reign, 2004)",
               "WWE Intercontinental Championship (1 reign, 2005)",
               "WWE Tag Team Championship (1 reign, with Primo, 2008)",
               "World Tag Team Championship (1 reign, with Primo, 2009)",
               "WWC Universal Heavyweight Championship (multiple reigns, count disputed)",
               "WWC Puerto Rico Heavyweight Championship (2 reigns)",
               "WWC World Tag Team Championship (with Primo, 2002)",
               "FWE Heavyweight Championship (1 reign)",
               "QPW Tag Team Championship (1 reign, with Chris Masters)"],
        knowsAbout=["Professional wrestling", "WWE", "World Wrestling Council"],
        description="Carlito (Carlos Edwin Colón Coates Jr.) is a Puerto Rican professional "
                    "wrestler, the son of World Wrestling Council founder Carlos Colón. A "
                    "multiple-time WWC Universal Heavyweight Champion from 2000, he debuted in WWE "
                    "on October 7, 2004 by beating John Cena for the United States Championship, "
                    "later won the Intercontinental Championship, and with his brother Primo "
                    "unified the WWE and World Tag Team Championships at WrestleMania 25. He "
                    "returned to WWE in 2021 and from 2023 to 2025, joining The Judgment Day in "
                    "2024, and has been a free agent since June 2025.",
        sameAs=["https://en.wikipedia.org/wiki/Carlito_(wrestler)",
                "https://www.wwe.com/superstars/Carlito"],
    ),
)
