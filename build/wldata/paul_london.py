# -*- coding: utf-8 -*-
"""Paul London - dossier data.

Compiled November 30, 2026, FROM data/paul-london.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest. Researched
together with Brian Kendrick (build/wldata/brian_kendrick.py); the shared tag
rows match.

Status was searched, not recalled: Fightful's free agent list (modified
November 17, 2026) includes London. MLW announced him for Battle RIOT VIII on
January 29, 2026; no result was found (flagged in the .md).

Sections and deliberate omissions:
  * No Signature section: no star rating was opened for a London match.
  * No walk-out theme band: no entrance-theme credit was verified.
  * Height and weight are billed figures (flagged in the .md).
  * The 2006-2007 reign length differs by source (331, 333, 334 days). The
    page prints WWE.com's 333 and says so.
  * The Unforgiven 2007 title match and the Lucha Underground Aztec Medallion
    win are text only: no date in an opened source.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total. record.total is the honest row count.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- early WWF/WWE extra work, ROH, TNA
    dict(result="L", date="2002-03-09", promo="WWE",
         event="WWF Jakked", opponent="Perry Saturn", stip="Singles", title=""),
    dict(result="L", date="2002-12-07", promo="WWE",
         event="WWE Velocity", opponent="John Cena", stip="Singles (air date)", title=""),
    dict(result="L", date="2002-12-28", promo="ROH",
         event="ROH", opponent="Xavier", stip="Title match", title="ROH World Championship"),
    dict(result="W", date="2003-02-08", promo="ROH",
         event="ROH", opponent="AJ Styles", stip="Triple threat; London pins Styles for the trophy match", title=""),
    dict(result="L", date="2003-02-08", promo="ROH",
         event="ROH", opponent="Xavier", stip="Contender's trophy title match", title="ROH World Championship"),
    dict(result="L", date="2003-02-12", promo="TNA",
         event="TNA", opponent="Jerry Lynn", stip="Gauntlet; TNA debut", title=""),
    dict(result="L", date="2003-06-18", promo="TNA",
         event="TNA Anniversary show", opponent="Chris Sabin", stip="CM Punk interferes", title=""),
    dict(result="L", date="2003-07-19", promo="ROH", landmark=True,
         event="ROH", opponent="Samoa Joe", stip="Last ROH match of the first run", title="ROH World Championship"),
    # ---- WWE
    dict(result="L", date="2003-10-09", promo="WWE", landmark=True,
         event="SmackDown", opponent="Brock Lesnar", stip="SmackDown TV debut; about one minute", title=""),
    dict(result="W", date="2004-07-08", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="The Dudley Boyz",
         stip="With Billy Kidman; first reign", title="WWE Tag Team Championship"),
    dict(result="L", date="2004-09-09", promo="WWE", type="tag",
         event="SmackDown", opponent="René Duprée & Kenzo Suzuki",
         stip="Kidman leaves London alone", title="WWE Tag Team Championship"),
    dict(result="L", date="2004-10-03", promo="WWE",
         event="No Mercy", opponent="Billy Kidman", stip="Singles; Kidman had turned on him", title=""),
    dict(result="W", date="2005-03-31", promo="WWE", landmark=True,
         event="SmackDown", opponent="Battle royal field",
         stip="Battle royal (air date, flagged in the .md)", title="WWE Cruiserweight Championship"),
    dict(result="W", date="2005-05-22", promo="WWE",
         event="Judgment Day", opponent="Chavo Guerrero", stip="Title defense", title="WWE Cruiserweight Championship"),
    dict(result="L", date="2005-08-06", promo="WWE",
         event="WWE Velocity", opponent="Nunzio", stip="Reign ends", title="WWE Cruiserweight Championship"),
    dict(result="L", date="2006-01-29", promo="WWE", type="tag",
         event="Royal Rumble", opponent="Gregory Helms, Kid Kash, Funaki, Jamie Noble, Nunzio",
         stip="Cruiserweight Open; Helms wins", title="WWE Cruiserweight Championship"),
    # ---- with Brian Kendrick
    dict(result="L", date="2006-02-10", promo="WWE", type="tag",
         event="SmackDown", opponent="MNM", stip="With Kendrick; non-title", title=""),
    dict(result="W", date="2006-04-07", promo="WWE", type="tag",
         event="SmackDown", opponent="MNM", stip="With Kendrick; non-title", title=""),
    dict(result="W", date="2006-05-21", promo="WWE", type="tag", landmark=True,
         event="Judgment Day", opponent="MNM",
         stip="With Kendrick; the long reign begins", title="WWE Tag Team Championship"),
    dict(result="L", date="2006-12-08", promo="WWE", type="tag",
         event="SmackDown", opponent="William Regal & Dave Taylor", stip="Non-title", title=""),
    dict(result="W", date="2006-12-17", promo="WWE", type="tag", landmark=True,
         event="Armageddon", opponent="The Hardy Boyz, MNM, William Regal & Dave Taylor",
         stip="Four-way ladder match", title="WWE Tag Team Championship"),
    dict(result="W", date="2007-01-12", promo="WWE", type="tag",
         event="SmackDown", opponent="William Regal & Dave Taylor",
         stip="Title defense (reference date)", title="WWE Tag Team Championship"),
    dict(result="W", date="2007-02-18", promo="WWE", type="tag",
         event="No Way Out", opponent="Deuce 'n Domino",
         stip="Title defense (reference date)", title="WWE Tag Team Championship"),
    dict(result="L", date="2007-04-20", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Deuce 'n Domino",
         stip="Milan, Italy; reign ends at 333 days per WWE.com", title="WWE Tag Team Championship"),
    dict(result="W", date="2007-06-18", promo="WWE", type="tag",
         event="Raw", opponent="The World's Greatest Tag Team",
         stip="Raw debut; Sliced Bread #2 on Charlie Haas", title=""),
    dict(result="L", date="2007-07-23", promo="WWE", type="tag",
         event="Raw", opponent="The World's Greatest Tag Team", stip="Tag", title=""),
    dict(result="W", date="2007-09-03", promo="WWE", type="tag",
         event="Raw", opponent="The World's Greatest Tag Team",
         stip="No. 1 contenders; Columbus, Ohio", title=""),
    dict(result="W", date="2007-09-05", promo="WWE", type="tag", landmark=True,
         event="WWE house show", opponent="Lance Cade & Trevor Murdoch",
         stip="South Africa", title="World Tag Team Championship"),
    dict(result="L", date="2007-09-08", promo="WWE", type="tag",
         event="WWE house show", opponent="Lance Cade & Trevor Murdoch",
         stip="Three days later", title="World Tag Team Championship"),
    dict(result="L", date="2008-02-04", promo="WWE", type="tag",
         event="Raw", opponent="Carlito & Santino Marella", stip="Return from a foot injury", title=""),
    dict(result="W", date="2008-03-31", promo="WWE", type="tag",
         event="Raw", opponent="Cody Rhodes & Hardcore Holly", stip="Tag", title=""),
    dict(result="L", date="2008-05-26", promo="WWE", type="tag",
         event="Raw", opponent="Hardcore Holly & Cody Rhodes",
         stip="Title match", title="World Tag Team Championship"),
    # ---- independents
    dict(result="W", date="2010-01-30", promo="IND", type="tag",
         event="PWG WrestleReunion 4", opponent="Generation Me",
         stip="With Kendrick; non-title", title=""),
    dict(result="W", date="2010-05-09", promo="IND", type="tag", landmark=True,
         event="PWG DDT4", opponent="The Young Bucks",
         stip="With El Generico; tournament final", title="PWG World Tag Team Championship"),
    dict(result="W", date="2010-12-11", promo="IND", type="tag",
         event="PWG", opponent="Kings of Wrestling",
         stip="With El Generico; title defense", title="PWG World Tag Team Championship"),
    dict(result="W", date="2012-10-06", promo="IND", type="tag",
         event="House of Hardcore", opponent="The Young Bucks",
         stip="With Kendrick; the promotion's first show", title=""),
    dict(result="W", date="2013-03-22", promo="IND",
         event="PWG All-Star Weekend 9", opponent="Kevin Steen", stip="Singles; PWG return", title=""),
    dict(result="L", date="2013-05-04", promo="ROH",
         event="Border Wars", opponent="Davey Richards", stip="ROH return", title=""),
    dict(result="L", date="2013-08-03", promo="ROH",
         event="ROH", opponent="Michael Elgin", stip="Tournament", title=""),
    dict(result="W", date="2014-10-05", promo="IND", type="tag", landmark=True,
         event="ICW Helter Skelter", opponent="The New Age Kliq",
         stip="With Kendrick (date flagged in the .md)", title="ICW Tag Team Championship"),
    dict(result="L", date="2014-11-02", promo="IND", type="tag",
         event="ICW", opponent="Polo Promotions",
         stip="With Kendrick; Glasgow", title="ICW Tag Team Championship"),
    dict(result="L", date="2018-12-02", promo="IND", type="tag",
         event="Alpha-1 Wrestling", opponent="Cheech and two others",
         stip="Four-way; Hamilton, Ontario", title=""),
    dict(result="W", date="2021-04-24", promo="IND", landmark=True,
         event="Jacksonmania 2", opponent="Val Venis", stip="Return; Poway, California", title=""),
    dict(result="L", date="2023-08-19", promo="IND",
         event="Imperial Pro Wrestling", opponent="Axton Ray", stip="Bristol, Tennessee", title=""),
    dict(result="L", date="2023-12-14", promo="IND",
         event="Timebomb Pro", opponent="Connor Hopkins",
         stip="Fargo, North Dakota", title="Timebomb Pro Sanctuary Title"),
]
ROWS.sort(key=lambda r: r["date"])

DATA = dict(
    slug="paul-london",
    name="Paul London",
    realname="Paul Michael London",
    epithet="The Long Reign High Flyer",
    hook="Record, Titles & the Kendrick Team",
    art="paul-london",

    meta_desc=("Paul London: WWE Cruiserweight Champion, two-time WWE Tag Team Champion and the 2006 to "
               "2007 SmackDown tag reign with Brian Kendrick, plus ROH, TNA, PWG and Lucha Underground's "
               "Rabbit Tribe. Sourced record."),
    og_desc=("Paul London and Brian Kendrick held the WWE Tag Team Championship for 333 days, a record "
             "until 2016. London's full sourced record, titles and timeline."),
    tw_desc="Paul London: Cruiserweight Champion and half of the 2006 to 2007 WWE Tag Team Champions.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2000",
    vitals_tagline="High flyer",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="MLW", title="Major League Wrestling", sub="Battle RIOT VIII entrant", tag="Watch",
             href="https://mlw.com/2025/12/17/paul-london-enters-battle-riot-viii-jan-29-in-kissimmee/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Paul_London"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="WWE Cruiserweight Champion &middot; 2&times; WWE Tag Team Champion &middot; World Tag Team Champion",
    hero_tag="Austin, Texas &middot; <em>ROH &middot; TNA &middot; WWE &middot; PWG &middot; Lucha Underground "
             "&middot; MLW &middot; 2000&ndash;present</em>",
    now_label="NOW",
    now_bold="Free agent",
    now_tail=(" &middot; on Fightful's free agent list as of November 17, 2026; MLW Battle RIOT VIII "
              "entrant on January 29, 2026"),
    hstats=[
        dict(value="2",    x=True,  label="WWE Tag Title Reigns"),
        dict(value="333",  x=False, label="Days, Kendrick Reign"),
        dict(value="1",    x=True,  label="Cruiserweight Reign"),
        dict(value="2000", x=False, label="Pro Debut"),
    ],
    ghost_link="Two tag reigns, one cruiserweight title, one long run",
    vlabel="Est. 2000 &middot; Austin, Texas",
    mono="PL",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Paul London</b> was born Paul Michael London on April 16, 1980 in Austin, Texas. He trained "
        "at the Texas Wrestling Academy and debuted in 2000. In Ring of Honor he won the Number One "
        "Contender's Trophy on December 7, 2002 and pinned AJ Styles in a triple threat on February 8, "
        "2003. His last match of that run was a loss to Samoa Joe for the ROH World Championship on "
        "July 19, 2003.",

        "WWE signed him in mid-2003. His SmackDown debut on October 9, 2003 was a loss to Brock Lesnar "
        "in about a minute. With Billy Kidman he took the WWE Tag Team Championship from the Dudley "
        "Boyz on July 8, 2004. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">333</span>'
        '<span class="pull-cap">Days as WWE Tag Team Champions with Brian Kendrick, per WWE.com</span></span>'
        "He won the Cruiserweight Championship in a SmackDown battle royal that aired March 31, 2005 "
        "and held it until August 6. On May 21, 2006 he and Brian Kendrick beat MNM at Judgment Day "
        "for the WWE Tag Team Championship.",

        "That reign passed MNM's 145 days on October 14, 2006 and became the longest in the title's "
        "history. It survived a four-way ladder match at Armageddon and ended on April 20, 2007, "
        "when Deuce 'n Domino won in Milan. The New Day broke the record on July 20, 2016. Drafted "
        "to Raw, London and Kendrick won the World Tag Team Championship at a South Africa house show "
        "on September 5, 2007 and lost it three days later. WWE released London on November 7, 2008.",

        "Some things this page does not claim. The reign length differs by source: WWE.com says 333 "
        "days, Wikipedia says 331, and the calendar gives 334. The page uses WWE.com. The Cruiserweight "
        "win date is the air date; one title history dates it March 9, 2005. No 2026 match result was "
        "found, so none is printed.",

        "After WWE he won the PWG World Tag Team Championship with El Generico on May 9, 2010 and the "
        "ICW tag titles with Kendrick in October 2014. In Lucha Underground, from November 23, 2016, he "
        "led the Rabbit Tribe. As of November 30, 2026 he is on Fightful's free agent list. MLW "
        "announced him for Battle RIOT VIII on January 29, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE", "ROH", "TNA", "IND"],
        promo_labels={"WWE": "WWE", "ROH": "Ring of Honor", "TNA": "TNA",
                      "IND": "PWG, ICW &amp; indies"},
        stats=[
            ("2&times;", "WWE tag titles"),
            ("1&times;", "World tag title"),
            ("1&times;", "Cruiserweight"),
            ("1&times;", "PWG tag title"),
            ("333", "Days, 2006&ndash;07"),
            ("2002", "ROH trophy"),
        ],
        lead=("Documented bouts and title changes from 2002 to 2023, a highlight set and not a career "
              "count. Tag rows with Brian Kendrick match his page. No career win&ndash;loss total is "
              "published because none was verified. Filter by promotion or match type, tap a column "
              "header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "WWE Tag Team"),
            ("1&times;", "World Tag Team"),
            ("1&times;", "WWE Cruiserweight"),
            ("2007",     "PWI Tag Team of the Year"),
        ],
        lead="Counts follow Wikipedia's title lists. Regional belts are listed once at the bottom.",
        rows=[
            dict(ic="T", name="WWE Tag Team Championship", count="2",
                 sub="Jul 8, 2004 with Billy Kidman from the Dudley Boyz, lost Sep 9 &middot; May 21, 2006 "
                     "with Brian Kendrick from MNM, lost Apr 20, 2007, 333 days per WWE.com"),
            dict(ic="WT", name="World Tag Team Championship", count="1",
                 sub="With Kendrick, Sep 5, 2007 in South Africa from Cade and Murdoch &middot; lost Sep 8"),
            dict(ic="CW", name="WWE Cruiserweight Championship", count="1",
                 sub="Battle royal, aired Mar 31, 2005 &middot; lost to Nunzio Aug 6, 2005"),
            dict(ic="PW", name="PWG World Tag Team Championship", count="1",
                 sub="With El Generico, won DDT4 May 9, 2010 &middot; lost Apr 9, 2011 while London was absent"),
            dict(ic="IC", name="ICW Tag Team Championship", count="1",
                 sub="With Kendrick, October 2014 &middot; lost to Polo Promotions Nov 2, 2014"),
            dict(ic="R", name="ROH Number One Contender's Trophy", count="2002",
                 sub="Won Dec 7, 2002"),
            dict(ic="E8", name="ECWA Super 8", count="2003", sub="Tournament winner"),
            dict(ic="RG", name="Regional titles", count="5",
                 sub="NEW (2009), PWX Heavyweight (2010), VCW United States Liberty (2011), FWE Tri-Borough "
                     "(2013), Target High Octane (2016)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Best known as half of a team with '
              '<a class="opp-link" href="/wrestlers/brian-kendrick/">Brian Kendrick</a>. They trained at the '
              'same Texas academy and have teamed on and off since 2003.'),
        cards=[
            dict(era="2003&ndash;2014",
                 name="London and Kendrick",
                 members="Paul London, Brian Kendrick",
                 desc="The Hooligans on the independents. WWE Tag Team Champions from May 21, 2006 to April "
                      "20, 2007; World Tag Team Champions in September 2007; ICW champions in 2014."),
            dict(era="WWE &middot; 2004",
                 name="London and Kidman",
                 members="Paul London, Billy Kidman",
                 desc="Teamed from January 29, 2004. Tag champions July 8, 2004; Kidman walked out on London "
                      "in September."),
            dict(era="PWG &middot; 2010&ndash;2011",
                 name="London and El Generico",
                 members="Paul London, El Generico",
                 desc="Won DDT4 and the PWG World Tag Team Championship on May 9, 2010."),
            dict(era="Lucha Underground &middot; 2016&ndash;2018",
                 name="The Rabbit Tribe",
                 members="Paul London, Mala Suerte, Saltador",
                 desc="An Alice in Wonderland trios act. Karrion Kross joined as The White Rabbit in 2018."),
            dict(era="WWE &middot; 2006",
                 name="Ashley Massaro",
                 members="Valet",
                 desc="With London and Kendrick in the 2006 feud with K.C. James and Idol Stevens."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for most of the run, plus a few masks.",
        cards=[
            dict(mono="PL", era="2000&ndash;present", name="Paul London",
                 desc="ROH, TNA, WWE, PWG, MLW. Masked with Kendrick for the 2005 reunion."),
            dict(mono="SY", era="Lucha Libre USA &middot; 2010&ndash;2012", name="Sydistiko",
                 desc="Masked, on Lucha Libre USA: Masked Warriors for nine episodes."),
            dict(mono="RT", era="Lucha Underground &middot; 2016&ndash;2018", name="Rabbit Tribe leader",
                 desc="Billed from Down the Rabbit Hole. 25 episodes."),
            dict(mono="EG", era="Other names", name="El Gran Luchadore &middot; El Vegas Dragon",
                 desc="Listed among his ring names."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A Texas flyer who found his longest run in a tag team.",
        rows=[
            dict(year="2000", title="Debut", desc="Trained at the Texas Wrestling Academy."),
            dict(year="2002", title="Ring of Honor", desc="Debuts March 30; wins the No. 1 Contender's Trophy December 7."),
            dict(year="2003", title="ROH, TNA, WWE", desc="Pins AJ Styles February 8; TNA debut February 12; loses to Samoa Joe July 19; SmackDown debut October 9."),
            dict(year="2004", title="Tag champion", desc="With Billy Kidman, tag champions July 8; lose the belts September 9."),
            dict(year="2005", title="Cruiserweight Champion", desc="Battle royal win aired March 31; loses to Nunzio August 6; masked reunion with Kendrick in December."),
            dict(year="2006", title="The long reign", desc="Beat MNM at Judgment Day May 21; pass MNM's record October 14; win the Armageddon ladder match."),
            dict(year="2007", title="Raw", desc="Lose the titles April 20 in Milan; drafted to Raw June 17; World Tag Team Champions September 5 to 8."),
            dict(year="2008", title="Released", desc="Kendrick goes to SmackDown in June; WWE releases London November 7."),
            dict(year="2010", title="PWG champion", desc="Wins DDT4 and the PWG tag titles with El Generico May 9."),
            dict(year="2013", title="Back in ROH", desc="Beats Kevin Steen in PWG March 22; loses to Davey Richards at Border Wars May 4."),
            dict(year="2014", title="ICW", desc="Tag champions with Kendrick in October; lose November 2 in Glasgow."),
            dict(year="2016", title="Lucha Underground", desc="Debuts November 23 as leader of the Rabbit Tribe."),
            dict(year="2021", title="Return", desc="Beats Val Venis at Jacksonmania 2 on April 24."),
            dict(year="2023", title="Indies", desc="Loses to Axton Ray August 19 and to Connor Hopkins December 14."),
            dict(year="2026", title="MLW and free agency", desc="Announced for Battle RIOT VIII January 29; on Fightful's free agent list in November."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents that shaped the record.",
        cards=[
            dict(name="MNM",
                 desc="Beat London and Kendrick on February 10, 2006, lost to them April 7, then lost the "
                      "tag titles to them at Judgment Day on May 21."),
            dict(name="William Regal",
                 desc="With Dave Taylor, beat the champions in a non-title match December 8, 2006, then lost "
                      "title matches at Armageddon and on January 12, 2007."),
            dict(name="Deuce 'n Domino",
                 desc="Ended the long reign on April 20, 2007 in Milan, after losing to the champions at No "
                      "Way Out."),
            dict(name="Charlie Haas",
                 desc="With Shelton Benjamin as The World's Greatest Tag Team, faced London and Kendrick three "
                      "times on Raw in 2007."),
            dict(name="Samoa Joe",
                 desc="Beat London for the ROH World Championship on July 19, 2003."),
            dict(name="The Young Bucks",
                 desc="Lost the DDT4 final to London and El Generico in 2010 and the first House of Hardcore "
                      "match to London and Kendrick in 2012."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Outside the Ring",
        lead="Film, television and games the sources support.",
        rows=[
            dict(when="2005&ndash;2008", title="WWE video games", kind="Game",
                 desc="Day of Reckoning 2, SmackDown! vs. Raw 2006 and SmackDown vs. Raw 2009."),
            dict(when="2011&ndash;2012", title="Lucha Libre USA: Masked Warriors", kind="TV",
                 desc="Nine episodes as Sydistiko."),
            dict(when="2016&ndash;2018", title="Lucha Underground", kind="TV",
                 desc="25 episodes as leader of the Rabbit Tribe."),
            dict(when="2019", title="Jet Lag", kind="Music video",
                 desc="Appeared in ASAP Ferg's video, released December 10, 2019."),
            dict(when="2020", title="Tiger Man", kind="Film",
                 desc="Played Elvis Presley and did stunts. Also in Top of the Class and The Year of "
                      "Laughing Dangerously (2020) and Fusion (2021)."),
            dict(when="2007", title="PWI Tag Team of the Year", kind="Award",
                 desc="With Brian Kendrick."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("333", "Days, 2006&ndash;07 reign"),
            ("10", "Years as the record"),
            ("No. 36", "PWI 500, 2005"),
        ],
        rows=[
            dict(name="Longest WWE Tag Team Championship reign of its time",
                 sub="With Kendrick, from October 14, 2006 until The New Day passed it on July 20, 2016."),
            dict(name="Cruiserweight and tag gold in WWE",
                 sub="Cruiserweight Champion in 2005; WWE Tag Team Champion twice and World Tag Team Champion once."),
            dict(name="Survived the Armageddon 2006 ladder match",
                 sub="A four-way with the Hardy Boyz, MNM and Regal and Taylor."),
            dict(name="Wrestling Observer Most Underrated",
                 sub="2004."),
            dict(name="PWG DDT4 winner",
                 sub="With El Generico, beating the Young Bucks in the 2010 final."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Reign length varies "
                  "by source (331 to 334 days); the page uses WWE.com's 333."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Paul London", href="https://en.wikipedia.org/wiki/Paul_London"),
        dict(k="Wikipedia", v="Paul London and Brian Kendrick", href="https://en.wikipedia.org/wiki/Paul_London_and_Brian_Kendrick"),
        dict(k="WWE", v="Longest tag title reigns", href="https://www.wwe.com/article/new-day-wwe-tag-team-championship-longest-reigns-record"),
        dict(k="MLW", v="Battle RIOT VIII entrant", href="https://mlw.com/2025/12/17/paul-london-enters-battle-riot-viii-jan-29-in-kissimmee/"),
        dict(k="Fightful", v="Paul London news", href="https://www.fightful.com/tag/paul-london/"),
        dict(k="Fightful", v="Free agent list", href="https://www.fightful.com/wrestling/pro-wrestling-free-agents/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/paul-london.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(q="When was Paul London born?",
             a="April 16, 1980, in Austin, Texas. His full name is Paul Michael London.",
             q_ld="When and where was Paul London born?",
             a_ld="Paul London, born Paul Michael London, was born on April 16, 1980 in Austin, Texas."),
        dict(q="How long did London and Kendrick hold the WWE Tag Team Championship?",
             a="333 days by WWE.com's count, from May 21, 2006 to April 20, 2007. Wikipedia gives 331.",
             q_ld="How long was Paul London and Brian Kendrick's WWE Tag Team Championship reign?",
             a_ld="Paul London and Brian Kendrick held the WWE Tag Team Championship from May 21, 2006 to "
                  "April 20, 2007, listed as 333 days by WWE.com."),
        dict(q="Who did they win the tag titles from?",
             a="MNM, at Judgment Day on May 21, 2006.",
             q_ld="Who did Paul London and Brian Kendrick beat to win the WWE Tag Team Championship?",
             a_ld="Paul London and Brian Kendrick beat MNM at WWE Judgment Day on May 21, 2006."),
        dict(q="Who ended the reign?",
             a="Deuce 'n Domino, on SmackDown in Milan, Italy, on April 20, 2007.",
             q_ld="Who ended Paul London and Brian Kendrick's tag title reign?",
             a_ld="Deuce 'n Domino beat Paul London and Brian Kendrick for the WWE Tag Team Championship on "
                  "SmackDown on April 20, 2007, in Milan, Italy."),
        dict(q="Was it the longest WWE Tag Team Championship reign?",
             a="It was from October 14, 2006, when it passed MNM's 145 days, until The New Day broke it on "
               "July 20, 2016.",
             q_ld="Did Paul London and Brian Kendrick set a WWE tag title record?",
             a_ld="Yes. Paul London and Brian Kendrick's reign became the longest in WWE Tag Team "
                  "Championship history on October 14, 2006 and held that record until The New Day broke "
                  "it on July 20, 2016."),
        dict(q="Was Paul London Cruiserweight Champion?",
             a="Yes, once. He won a SmackDown battle royal that aired March 31, 2005 and lost to Nunzio on "
               "August 6, 2005.",
             q_ld="When was Paul London WWE Cruiserweight Champion?",
             a_ld="Paul London won the WWE Cruiserweight Championship in a battle royal aired on SmackDown "
                  "on March 31, 2005 and lost it to Nunzio on August 6, 2005."),
        dict(q="Did Paul London win the WWE tag titles with anyone else?",
             a="Yes. He and Billy Kidman beat the Dudley Boyz on July 8, 2004 and lost on September 9.",
             q_ld="Who else did Paul London win the WWE Tag Team Championship with?",
             a_ld="Paul London also won the WWE Tag Team Championship with Billy Kidman, beating the Dudley "
                  "Boyz on July 8, 2004."),
        dict(q="What did Paul London do in Ring of Honor?",
             a="He won the Number One Contender's Trophy in 2002 and lost to Samoa Joe for the ROH World "
               "Championship on July 19, 2003.",
             q_ld="What did Paul London achieve in Ring of Honor?",
             a_ld="Paul London won ROH's Number One Contender's Trophy on December 7, 2002 and challenged "
                  "Samoa Joe for the ROH World Championship on July 19, 2003."),
        dict(q="Who was Paul London in Lucha Underground?",
             a="Leader of the Rabbit Tribe with Mala Suerte and Saltador, an Alice in Wonderland act. He "
               "debuted November 23, 2016.",
             q_ld="What was Paul London's Lucha Underground character?",
             a_ld="In Lucha Underground Paul London led the Rabbit Tribe, a trios team with Mala Suerte and "
                  "Saltador built on Alice's Adventures in Wonderland. He debuted on November 23, 2016."),
        dict(q="Where is Paul London now?",
             a="He is on Fightful's free agent list as of November 17, 2026. MLW announced him for Battle "
               "RIOT VIII in January 2026.",
             q_ld="Is Paul London signed to a wrestling promotion?",
             a_ld="As of November 2026 Paul London is listed as a free agent by Fightful. MLW announced him "
                  "as a Battle RIOT VIII entrant for January 29, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Paul Michael London"),
        dict(label="Born", value="April 16, 1980", sub="Austin, Texas &middot; age 46"),
        dict(label="Billed", value="5 ft 10 in &middot; 180 lb"),
        dict(label="Trained by", value="Texas Wrestling Academy", sub="Also Dory Funk Jr., Christopher Daniels"),
        dict(label="Debut", value="2000"),
        dict(label="Tag partner", value="Brian Kendrick", sub="WWE Tag Team Champions 2006&ndash;07"),
        dict(label="Status", value="Free agent", sub="Fightful, Nov 17, 2026"),
        dict(label="Also known as", value="Sydistiko"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1980-04-16",
    bornplace="Austin, Texas, United States",
    nationality="United States",
    ld=dict(
        alternateName=["Paul Michael London", "Sydistiko", "El Gran Luchadore", "El Vegas Dragon"],
        award=["WWE Tag Team Championship (2 reigns)",
               "World Tag Team Championship (1 reign, with Brian Kendrick)",
               "WWE Cruiserweight Championship (1 reign)",
               "PWG World Tag Team Championship (1 reign, with El Generico)",
               "ICW Tag Team Championship (1 reign, with Brian Kendrick)",
               "Pro Wrestling Illustrated Tag Team of the Year (2007, with Brian Kendrick)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "WWE", "Ring of Honor", "Lucha Underground"],
        description="Paul London is an American professional wrestler. A WWE Cruiserweight Champion, he "
                    "held the WWE Tag Team Championship with Brian Kendrick from May 21, 2006 to April 20, "
                    "2007, the longest reign in the title's history at the time.",
        sameAs=["https://en.wikipedia.org/wiki/Paul_London"],
    ),
)
