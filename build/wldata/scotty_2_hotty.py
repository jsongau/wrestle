# -*- coding: utf-8 -*-
"""Scotty 2 Hotty - dossier data.

Compiled November 9, 2026, from data/scotty-2-hotty.md (every fact there carries
a URL). New page; no earlier Wrestle Lore page existed to harvest. Status was
searched, not recalled: as of 2026-11-09 he is an active wrestler and an AEW
producer and coach (Fightful, October 6, 2026), and with his son Keagan he won
the CLASH Wrestling Tag Team Championship on March 21, 2026.

Three premises in the research brief were checked and are NOT on this page:
  * He did not win the Light Heavyweight title as Scott Taylor. Taylor lost in
    the late-1997 tournament; the 2000 title win was as Scotty 2 Hotty.
  * He never held tag titles with Albert. The Zoo Crew's best result was a win
    at Vengeance 2001.
  * He never held the Hardcore Championship (absent from the full list).

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No walk-out band. Too Cool's entrance theme title and credits were not
    confirmed in an opened source.
  * No social links. No official account was verified.
  * Signature section carries one verified rating (Backlash 2000, four stars,
    Meltzer). The other cards are unrated and show a dash.
  * Undated bouts (the February 1997 ECW losses to Taz, the May 8, 2026 match
    with his son, whose result was not reported) are in prose, not the table.
"""

ROWS = [
    # ---- New England
    dict(result="W", date="1990-10-13", promo="IND",
         event="New England Wrestling", opponent="Bladerunner",
         stip="First NEWA Heavyweight title, per OWW", title="NEWA Heavyweight"),
    dict(result="W", date="1993-11-04", promo="IND",
         event="New England Wrestling", opponent="Phil Apollo",
         stip="Fourth NEWA Heavyweight title, over the man who brought him to the WWF",
         title="NEWA Heavyweight"),
    # ---- WWF, Too Much
    dict(result="L", date="1998-03-29", promo="WWF", type="tag", landmark=True,
         event="WrestleMania XIV", opponent="Tag team battle royal field",
         stip="Too Much's debut as a team, with Brian Christopher; won by L.O.D. 2000", title=""),
    dict(result="W", date="1998-06-28", promo="WWF", type="tag",
         event="King of the Ring 1998", opponent="Al Snow & Head",
         stip="Too Much, Jerry Lawler as guest referee", title=""),
    dict(result="L", date="1998-09-27", promo="WWF", type="tag",
         event="Breakdown", opponent="Al Snow & Scorpio",
         stip="Too Much", title=""),
    # ---- WWF, Too Cool
    dict(result="W", date="1999-11-14", promo="WWF", type="tag",
         event="Survivor Series 1999", opponent="Edge, Christian & The Hardy Boyz",
         stip="Elimination, with The Hollys", title=""),
    dict(result="L", date="1999-12-12", promo="WWF", type="tag",
         event="Armageddon 1999", opponent="Tag team battle royal field",
         stip="Won by The Acolytes", title=""),
    dict(result="L", date="2000-01-23", promo="WWF", type="tag", landmark=True,
         event="Royal Rumble 2000", opponent="The 2000 Rumble field",
         stip="The three-man dance with Rikishi, who then clotheslined Too Cool out", title=""),
    dict(result="W", date="2000-02-27", promo="WWF", type="tag",
         event="No Way Out 2000", opponent="Perry Saturn, Dean Malenko & Chris Benoit",
         stip="Six-man, Too Cool with Rikishi", title=""),
    dict(result="W", date="2000-04-02", promo="WWF", type="tag", landmark=True,
         event="WrestleMania 2000", opponent="Eddie Guerrero, Perry Saturn & Dean Malenko",
         stip="Six-person, Too Cool with Chyna, over The Radicalz", title=""),
    dict(result="W", date="2000-04-17", promo="WWF", landmark=True,
         event="WWF television", opponent="Dean Malenko",
         stip="Title change", title="WWF Light Heavyweight Championship"),
    dict(result="L", date="2000-04-27", promo="WWF",
         event="WWF television", opponent="Dean Malenko",
         stip="Title change after 10 days", title="WWF Light Heavyweight Championship"),
    dict(result="L", date="2000-04-30", promo="WWF", landmark=True,
         event="Backlash 2000", opponent="Dean Malenko",
         stip="Rematch, MCI Center, Washington; four stars from Meltzer",
         title="WWF Light Heavyweight Championship"),
    dict(result="W", date="2000-05-06", promo="WWF", type="tag",
         event="Insurrextion 2000", opponent="The Radicalz",
         stip="Too Cool", title=""),
    dict(result="W", date="2000-05-21", promo="WWF", type="tag",
         event="Judgment Day 2000", opponent="Edge, Christian & Kurt Angle",
         stip="Six-man, Too Cool with Rikishi", title=""),
    dict(result="W", date="2000-05-29", promo="WWF", type="tag", landmark=True,
         event="Raw", opponent="Edge & Christian",
         stip="Too Cool, with help from Joe C; title change", title="WWF Tag Team Championship"),
    dict(result="L", date="2000-06-25", promo="WWF", type="tag", landmark=True,
         event="King of the Ring 2000", opponent="Edge & Christian, T&A, The Hardy Boyz",
         stip="Four-way elimination; titles go to Edge and Christian", title="WWF Tag Team Championship"),
    dict(result="L", date="2000-08-27", promo="WWF", type="tag",
         event="SummerSlam 2000", opponent="Right to Censor",
         stip="Six-man, Too Cool with Rikishi", title=""),
    dict(result="L", date="2000-10-22", promo="WWF", type="tag",
         event="No Mercy 2000", opponent="The Dudley Boyz",
         stip="Tables gauntlet, also with Lo Down, Raven & Tazz, Right to Censor", title=""),
    dict(result="L", date="2001-01-21", promo="WWF", type="tag",
         event="Royal Rumble 2001", opponent="The 2001 Rumble field",
         stip="Entrant; Steve Austin won", title=""),
    # ---- WWF, Zoo Crew
    dict(result="W", date="2001-12-09", promo="WWF", type="tag", landmark=True,
         event="Vengeance 2001", opponent="Christian & Test",
         stip="With Albert as the Zoo Crew", title=""),
    dict(result="L", date="2002-01-20", promo="WWF", type="tag",
         event="Royal Rumble 2002", opponent="The 2002 Rumble field",
         stip="Entrant; Triple H won", title=""),
    dict(result="L", date="2002-02-17", promo="WWF", type="tag",
         event="No Way Out 2002", opponent="Tag team turmoil field",
         stip="With Albert; won by the APA", title=""),
    # ---- Memphis one-off
    dict(result="W", date="2003-09-28", promo="IND", type="tag",
         event="Memphis Wrestling", opponent="Doug Gilbert & Shock",
         stip="One-night Too Cool reunion with Grand Master Sexay", title=""),
    # ---- WWE, with Rikishi
    dict(result="W", date="2004-02-05", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="The Basham Brothers",
         stip="With Rikishi; title change", title="WWE Tag Team Championship"),
    dict(result="W", date="2004-02-15", promo="WWE", type="tag",
         event="No Way Out 2004", opponent="The Basham Brothers & Shaniqua",
         stip="Handicap, with Rikishi", title=""),
    dict(result="W", date="2004-03-14", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XX", opponent="The APA, The Basham Brothers, The World's Greatest Tag Team",
         stip="Four-way, with Rikishi; titles retained", title="WWE Tag Team Championship"),
    dict(result="L", date="2004-04-22", promo="WWE", type="tag",
         event="SmackDown", opponent="Charlie Haas & Rico",
         stip="With Rikishi; title change", title="WWE Tag Team Championship"),
    dict(result="L", date="2004-05-16", promo="WWE",
         event="Judgment Day 2004", opponent="Mordecai",
         stip="Mordecai's in-ring debut", title=""),
    dict(result="L", date="2004-10-03", promo="WWE",
         event="No Mercy 2004", opponent="Mark Jindrak",
         stip="Shown on Heat", title=""),
    # ---- After the first WWE run
    dict(result="W", date="2007-07-19", promo="IND", type="tag",
         event="UWF", opponent="The Extreme Horsemen",
         stip="Too Cool with Grand Master Sexay", title=""),
    dict(result="L", date="2007-12-10", promo="WWE", type="tag",
         event="Raw 15th Anniversary", opponent="Battle royal field",
         stip="Eliminated by Skinner in the final four", title=""),
    dict(result="W", date="2008-03-22", promo="IND",
         event="CCW", opponent="Dok Rivers",
         stip="Title win", title="CCW Heavyweight"),
    dict(result="W", date="2012-08-15", promo="WWE",
         event="NXT", opponent="Heath Slater",
         stip="Surprise appearance", title=""),
    dict(result="W", date="2014-01-06", promo="WWE", type="tag", landmark=True,
         event="Old School Raw", opponent="3MB",
         stip="Six-man, Too Cool with Rikishi", title=""),
    dict(result="L", date="2014-02-27", promo="WWE", type="tag",
         event="NXT ArRival", opponent="The Ascension",
         stip="Too Cool with Grand Master Sexay", title="NXT Tag Team Championship"),
    dict(result="W", date="2014-12-06", promo="IND", type="tag",
         event="Pro Wrestling Noah", opponent="Six-man opponents incl. Pesadilla",
         stip="Noah debut, with Funaki and Super Crazy; pinned Pesadilla", title=""),
    dict(result="W", date="2015-02-22", promo="IND", type="tag",
         event="Lincoln Fight Factory Wrestling", opponent="S C Supreme & Stixx",
         stip="Too Cool with Grand Master Sexay", title=""),
    dict(result="L", date="2022-01-01", promo="IND",
         event="GCW Die For This", opponent="Joey Janela",
         stip="First indie match after leaving WWE", title=""),
    dict(result="W", date="2023-12-27", promo="AEW", type="tag", landmark=True,
         event="AEW Dynamite (dark match)", opponent="Jake Hager, Matt Menard & The Gunns",
         stip="Eight-man, with Billy Gunn and The Acclaimed; AEW in-ring debut", title=""),
    dict(result="W", date="2026-03-21", promo="IND", type="tag", landmark=True,
         event="CLASH Wrestling, Lakeland", opponent="Cameron Skyy & Tommy Treznik",
         stip="With his son Keagan Garland; title change", title="CLASH Tag Team Championship"),
]

DATA = dict(
    slug="scotty-2-hotty",
    name="Scotty 2 Hotty",
    realname="Scott Ronald Garland",
    epithet="The Worm",
    hook="Record, Titles & the Worm",
    art="scotty-2-hotty",

    meta_desc=("Scotty 2 Hotty (Scott Garland): Scott Taylor in the early WWF, Too Cool with "
               "Grand Master Sexay and Rikishi, the Worm, 2000 Light Heavyweight and WWF Tag "
               "champion, 2004 WWE Tag champion with Rikishi, Performance Center coach, AEW "
               "producer. Full sourced record."),
    og_desc=("Scotty 2 Hotty: from WWF enhancement talent at 18 to Too Cool, the Worm, two tag "
             "title reigns and a four-star Backlash match. Now an AEW coach who teams with his son."),
    tw_desc="Scotty 2 Hotty: Too Cool, the Worm, two tag title reigns, and a career that is still going at 53.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1989",
    height_imp="5&#8242;9&#8243;",
    weight_lb="220",
    vitals_tagline="W-O-R-M",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="$", title="Legends Merch", sub="WWE Shop", tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="WWE", title="Where Are They Now?", sub="WWE.com feature, 2012", tag="Read",
             href="https://wwe.com/classics/wherearetheynow/where-are-they-now-scotty-2-hotty"),
        dict(ic="AEW", title="AEW", sub="Producer and coach", tag="Visit", charity=True,
             href="https://www.allelitewrestling.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="WWF Tag Team champion 2000 &middot; WWE Tag Team champion 2004 &middot; the man behind the Worm",
    hero_tag="Westbrook, Maine &middot; <em>New England &middot; WWF/WWE &middot; NXT coach &middot; "
             "AEW &middot; 1989&ndash;present</em>",
    now_label="NOW",
    now_bold="Active, AEW producer and coach",
    now_tail=(" &middot; still wrestling at 53; won the CLASH Tag Team title with his son Keagan on "
              "March 21, 2026, current as last reported"),
    hstats=[
        dict(value="2",    x=True,  label="WWF/WWE Tag Titles"),
        dict(value="10",   x=False, label="Day Light Heavyweight Reign"),
        dict(value="4",    x=False, label="Meltzer Stars, Backlash 2000"),
        dict(value="1989", x=False, label="First Match"),
    ],
    ghost_link="From Scott Taylor, the kid on the losing end, to the Worm",
    vlabel="Est. 1989 &middot; Westbrook, Maine",
    mono="S2",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Scotty 2 Hotty</b> is Scott Garland, a wrestler from Westbrook, Maine who turned a "
        "breakdancing move into one of the loudest crowd chants of the Attitude Era. The Worm "
        "started in 1999. Jerry Lawler called it on commentary, Garland asked him to keep calling "
        "it, and soon whole arenas spelled it out letter by letter: W-O-R-M. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">W-O-R-M</span>'
        '<span class="pull-cap">the chant that took hold after Jerry Lawler first called the move in 1999</span></span>'
        "With Brian Christopher as Grand Master Sexay, and then with Rikishi, he was one third of "
        "Too Cool, the dancing act that opened the 2000 Royal Rumble with a routine Garland later "
        "called &ldquo;instant magic.&rdquo;",

        "The start was slow. He wrestled his first match on November 23, 1989 in a Portland, Maine "
        "armory and began appearing on WWF television in 1991 as Scott Taylor, while still in high "
        "school. For six years he mostly lost, to The Berzerker, Yokozuna and Steve Austin as the "
        "Ringmaster, among others. After two ECW tryout matches against Taz in February 1997 the "
        "WWF signed him, and he entered the late-1997 Light Heavyweight tournament until Kane "
        "stopped him. With Christopher he became Too Much at WrestleMania XIV, then Too Cool in "
        "June 1999. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">10</span>'
        '<span class="pull-cap">days as WWF Light Heavyweight Champion, April 17 to April 27, 2000</span></span>'
        "In spring 2000 he took the Light Heavyweight title from Dean Malenko on April 17 and lost "
        "it back ten days later. Their Backlash rematch on April 30 drew four stars from Dave "
        "Meltzer. On May 29, 2000, Too Cool beat Edge and Christian for the WWF Tag Team "
        "Championship.",

        "The broken ankle was a cover story. On the March 5, 2001 Raw, Kurt Angle was shown "
        "breaking Scotty's ankle. The real problem was a bulging disc in his neck, between C5 and "
        "C6/C7, and he had cervical fusion surgery on May 7, 2002. Two other claims often attached "
        "to him are also wrong: he never held tag titles with Albert, his Zoo Crew partner, and he "
        "never held the Hardcore Championship.",

        "He came back on SmackDown in October 2003 and teamed with Rikishi again. On February 5, "
        "2004 they took the WWE Tag Team Championship from the Basham Brothers, kept it in a "
        "four-way at WrestleMania XX, and lost it to Charlie Haas and Rico on April 22. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">tag title reigns: WWF with Grand Master Sexay in 2000, WWE with Rikishi in 2004</span></span>'
        "WWE released him in May 2007. He trained as a firefighter in 2013, reunited Too Cool with "
        "Rikishi on Old School Raw in January 2014, and coached at the WWE Performance Center from "
        "September 7, 2016 until he left on November 23, 2021, reportedly at his own request.",

        "Since July 2023 he has worked for AEW behind the scenes as a producer and coach, and he "
        "won an AEW dark match on December 27, 2023. He still wrestles. Since 2024 his partner is "
        "often his son, Keagan Garland, and on March 21, 2026 the two won the CLASH Wrestling Tag "
        "Team Championship in Lakeland, Florida. In October 2026 he said he could see himself as "
        "a nostalgia act in an AEW battle royal. Grand Master Sexay died in July 2018.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "WWF", "WWE", "AEW"],
        promo_labels={"IND": "Indies", "WWF": "WWF", "WWE": "WWE &amp; NXT", "AEW": "AEW"},
        stats=[
            ("1&times;", "WWF Tag title"),
            ("1&times;", "WWE Tag title"),
            ("1&times;", "Light Heavyweight"),
            ("10",       "Day LHW reign"),
            ("1989",     "First match"),
            ("2026",     "Latest title"),
        ],
        lead=("Forty-one documented bouts and title changes from 1990 to 2026, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. Light Heavyweight title changes on April 17 and 27, 2000 are listed "
              "as WWF television because the sources give the date but not the show. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches his reputation rests on. Only Backlash 2000 carries a verified "
                    "Observer rating; the rest show a dash rather than a guessed number."),
    signature=[
        dict(rating="4.0", event="Backlash 2000", opponent="Dean Malenko",
             stip="Light Heavyweight title rematch; the standout match of the show, and one he counts among his best"),
        dict(rating="&mdash;", event="Raw, May 29, 2000", opponent="Edge & Christian",
             stip="Too Cool win the WWF Tag Team Championship, his self-described crowning achievement"),
        dict(rating="&mdash;", event="WrestleMania XX", opponent="The APA, The Basham Brothers, The World's Greatest Tag Team",
             stip="Four-way; he and Rikishi keep the WWE Tag Team Championship"),
    ],

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "Major tag titles"),
            ("1&times;", "Light Heavyweight"),
            ("4&times;", "NEWA Heavyweight"),
            ("2026",     "CLASH Tag, with son"),
        ],
        lead=("Two major tag title reigns with two different partners, one short Light Heavyweight "
              "reign, and a run of independent belts that is still adding entries. He never held "
              "the Hardcore title."),
        rows=[
            dict(ic="T", name="WWF Tag Team Championship", count="1",
                 sub="With Grand Master Sexay as Too Cool &middot; won May 29, 2000 from Edge and "
                     "Christian on Raw, with help from Joe C &middot; lost June 25, 2000 at King of "
                     "the Ring in a four-way elimination won by Edge and Christian"),
            dict(ic="T", name="WWE Tag Team Championship", count="1",
                 sub="With Rikishi &middot; won February 5, 2004 from the Basham Brothers on "
                     "SmackDown &middot; retained at WrestleMania XX, March 14 &middot; lost to "
                     "Charlie Haas and Rico, April 22, 2004"),
            dict(ic="LH", name="WWF Light Heavyweight Championship", count="1",
                 sub="Won April 17, 2000 from Dean Malenko &middot; lost back to Malenko April 27 "
                     "after 10 days &middot; lost the Backlash rematch April 30"),
            dict(ic="CL", name="CLASH Wrestling Tag Team Championship", count="1",
                 sub="With his son Keagan Garland &middot; won March 21, 2026 from Cameron Skyy and "
                     "Tommy Treznik, Lakeland, Florida &middot; current as last reported"),
            dict(ic="CC", name="CCW Heavyweight Championship", count="1",
                 sub="March 22, 2008, over Dok Rivers"),
            dict(ic="PW", name="PWI International Heavyweight Championship", count="1",
                 sub="Listed by Wikipedia; date not given in the source"),
            dict(ic="NE", name="NEWA Heavyweight Championship", count="4",
                 sub="New England Wrestling, per Online World of Wrestling &middot; 1990, 1992, "
                     "1993 and 1993, the last over Phil Apollo"),
            dict(ic="NE", name="NEWA Tag Team Championship", count="2",
                 sub="With Steve Ramsey &middot; 1989 and 1992, per Online World of Wrestling"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Almost every good night he had came with a partner.",
        cards=[
            dict(era="WWF &middot; 1998&ndash;1999",
                 name="Too Much",
                 members="Scott Taylor, Brian Christopher",
                 desc="The first version of the team, introduced in the WrestleMania XIV tag battle "
                      "royal. They beat Al Snow and Head at King of the Ring 1998."),
            dict(era="WWF &middot; 1999&ndash;2001",
                 name="Too Cool",
                 members="Scotty 2 Hotty, Grand Master Sexay, Rikishi",
                 desc="Renamed in June 1999 and joined by Rikishi late that year. The post-match dance "
                      "made them stars, and Scotty and Sexay won the WWF Tag Team Championship on "
                      "May 29, 2000. The group ended when Scotty was hurt in March 2001."),
            dict(era="WWF &middot; 2001&ndash;2002",
                 name="The Zoo Crew",
                 members="Scotty 2 Hotty, Albert",
                 desc="They beat Christian and Test at Vengeance 2001. Albert turned on him in April "
                      "2002. They never held tag titles."),
            dict(era="WWE &middot; 2003&ndash;2004",
                 name="Scotty &amp; Rikishi",
                 members="Scotty 2 Hotty, Rikishi",
                 desc="Reunited on SmackDown in October 2003. WWE Tag Team champions from February 5 "
                      "to April 22, 2004, with a WrestleMania XX defense."),
            dict(era="Indies &middot; 2024&ndash;present",
                 name="Father and son",
                 members="Scott Garland, Keagan Garland",
                 desc="They teamed at a Ring of Honor taping in Glasgow in August 2025 and won the "
                      "CLASH Tag Team Championship on March 21, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Same man, four names, and one move that outlived all of them.",
        cards=[
            dict(mono="ST", era="WWF &middot; 1991&ndash;1998", name="Scott Taylor",
                 desc="Enhancement talent from October 1991, first teamed with Sonny Blaze. Lost to "
                      "The Berzerker, Yokozuna and the Ringmaster before the WWF signed him in 1997."),
            dict(mono="TM", era="WWF &middot; 1998&ndash;1999", name="Too Much",
                 desc="Scott Taylor and Brian Christopher, a team that debuted at WrestleMania XIV."),
            dict(mono="S2", era="WWF/WWE &middot; 1999&ndash;2007", name="Scotty 2 Hotty",
                 desc="First Scotty Too Hotty, then Scotty 2 Hotty. Too Cool, the dance and the Worm. "
                      "Also listed as Skippy Taylor and Too Hot."),
            dict(mono="SG", era="2016&ndash;present", name="Scott Garland",
                 desc="His real name, used as a Performance Center coach from 2016 to 2021, an AEW "
                      "producer and coach since 2023, and on indie cards with his son."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A high school kid losing on WWF TV, then a tag champion twice, then the man teaching the next class.",
        rows=[
            dict(year="1989", title="First match",
                 desc="Faces Steve Ramsey in a Portland, Maine armory on November 23, the night of "
                      "Survivor Series."),
            dict(year="1991", title="Scott Taylor on WWF TV",
                 desc="Phil Apollo introduces him in August; his first WWF appearance comes in "
                      "October, while he is still in high school."),
            dict(year="1997", title="ECW tryout, then a WWF contract",
                 desc="Loses twice to Taz in ECW in February. The WWF signs him and puts him in its "
                      "Light Heavyweight tournament, where Kane ends his run."),
            dict(year="1998", title="Too Much",
                 desc="Debuts as a team with Brian Christopher in the WrestleMania XIV tag battle "
                      "royal on March 29."),
            dict(year="1999", title="Too Cool and the Worm",
                 desc="Renamed in June; Christopher's knee injury delays the new act to October. "
                      "Rikishi joins late in the year and the Worm catches on."),
            dict(year="2000", title="Two titles in six weeks",
                 desc="Light Heavyweight champion April 17 to 27, four-star Backlash rematch with "
                      "Dean Malenko on April 30, WWF Tag Team champion with Sexay from May 29 to "
                      "King of the Ring on June 25."),
            dict(year="2001", title="The ankle that was a neck",
                 desc="Kurt Angle &ldquo;breaks his ankle&rdquo; on the March 5 Raw. The real injury "
                      "is a bulging cervical disc. Sexay is released in May. In December he and "
                      "Albert beat Christian and Test at Vengeance."),
            dict(year="2002", title="Fusion surgery",
                 desc="Albert attacks him in April. Cervical fusion on May 7 keeps him out for more "
                      "than a year."),
            dict(year="2004", title="Tag champion with Rikishi",
                 desc="Wins the WWE Tag Team Championship on February 5, retains at WrestleMania XX, "
                      "loses it April 22. Loses to Mordecai in his debut at Judgment Day."),
            dict(year="2007", title="Released",
                 desc="WWE releases him in May, after a Cruiserweight run and a team with Funaki."),
            dict(year="2013", title="Firefighter",
                 desc="Graduates from Lake Tech Fire Academy in Florida in June, then starts EMT "
                      "training."),
            dict(year="2014", title="Too Cool reunions",
                 desc="Beats 3MB with Sexay and Rikishi on Old School Raw, January 6; challenges The "
                      "Ascension at NXT ArRival, February 27."),
            dict(year="2016", title="Performance Center coach",
                 desc="Joins the WWE Performance Center as a trainer on September 7."),
            dict(year="2021", title="Leaves WWE",
                 desc="Departs on November 23, reportedly at his own request."),
            dict(year="2023", title="AEW",
                 desc="Works as a producer and coach from July; wins a Dynamite dark match on "
                      "December 27."),
            dict(year="2026", title="Champion with his son",
                 desc="Wins the CLASH Tag Team Championship with Keagan Garland on March 21. Wrestles "
                      "Keagan at Limitless Warzone on May 8."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams and the man he traded belts with.",
        cards=[
            dict(name="Edge & Christian",
                 desc="Too Cool beat them for the WWF Tag Team Championship on May 29, 2000 and lost "
                      "the belts back in a four-way at King of the Ring 2000. They also met at "
                      "Survivor Series 1999 and Judgment Day 2000."),
            dict(name="Dean Malenko",
                 desc="Lost the Light Heavyweight title to Scotty on April 17, 2000, took it back ten "
                      "days later, and kept it at Backlash in a match Meltzer rated four stars."),
            dict(name="The Radicalz",
                 desc="Malenko, Perry Saturn and Eddie Guerrero lost to Too Cool and Chyna at "
                      "WrestleMania 2000 and to Too Cool again at Insurrextion."),
            dict(name="The Basham Brothers",
                 desc="Lost the WWE Tag Team Championship to Scotty and Rikishi on February 5, 2004 "
                      "and lost again at No Way Out with Shaniqua."),
            dict(name="Kurt Angle",
                 desc="The storyline ankle break on the March 5, 2001 Raw that covered a real neck "
                      "injury. Angle was also in the Judgment Day 2000 six-man Too Cool won."),
            dict(name="Right to Censor",
                 desc="Beat Too Cool and Rikishi at SummerSlam 2000, while Rikishi was still with "
                      "the group."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Culture",
        lead="A wrestling move that reached a rap song.",
        rows=[
            dict(when="2009", title="Do You Karate", kind="Music video",
                 desc="Appeared with Kid Kash in Fight Like Apes' December 2009 video."),
            dict(when="2010", title="Ultimate Death Match 3", kind="Film",
                 desc="Filmed in 2010."),
            dict(when="2012", title="Where Are They Now?", kind="Feature",
                 desc="WWE.com profile by Bobby Melok on December 24, 2012, covering the Worm's "
                      "origin and his plan to train as a firefighter."),
            dict(when="2017", title="Too Hotty", kind="Song",
                 desc="Migos released a track named for his WWE character."),
            dict(when="2023&ndash;", title="AEW", kind="Backstage",
                 desc="Producer and coach. In 2026 interviews he talked about Too Cool and a "
                      "possible nostalgia spot in an AEW battle royal."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("4", "Meltzer stars, Backlash 2000"),
            ("2", "Major tag titles"),
            ("37", "Years from first match to latest title"),
        ],
        rows=[
            dict(name="Four stars against Dean Malenko",
                 sub="Backlash, April 30, 2000, MCI Center, Washington. Called the standout match of "
                     "the show."),
            dict(name="Tag champion with two different partners",
                 sub="WWF with Grand Master Sexay in 2000; WWE with Rikishi in 2004."),
            dict(name="Light Heavyweight and tag champion within six weeks",
                 sub="Light Heavyweight title April 17, 2000; WWF Tag Team title May 29, 2000."),
            dict(name="A WrestleMania title defense",
                 sub="WrestleMania XX, March 14, 2004, a four-way with Rikishi."),
            dict(name="Coach to a generation of NXT talent",
                 sub="WWE Performance Center trainer from September 7, 2016 to November 23, 2021."),
            dict(name="Worked for at least 31 promotions in 11 countries",
                 sub="Per Wikipedia's account of his independent career."),
            dict(name="A title with his son",
                 sub="CLASH Tag Team Championship with Keagan Garland, March 21, 2026, 37 years after "
                     "his first match."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. He never held "
                  "the Hardcore Championship and never won tag titles with Albert."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Scotty_2_Hotty"),
        dict(k="Wikipedia", v="Too Cool", href="https://en.wikipedia.org/wiki/Too_Cool"),
        dict(k="WWE.com", v="Where Are They Now? (2012)",
             href="https://wwe.com/classics/wherearetheynow/where-are-they-now-scotty-2-hotty"),
        dict(k="OWW", v="Profile, titles and PPV record",
             href="https://onlineworldofwrestling.com/profile/scotty-too-hotty"),
        dict(k="F4W", v="Backlash 2000 star ratings",
             href="https://www.f4wonline.com/event-guides/wwe-backlash-2000-review-dave-meltzer-star-ratings"),
        dict(k="Fightful", v="CLASH tag title win, March 2026",
             href="https://www.fightful.com/wrestling/scotty-2-hotty-his-son-keagan-garland-win-clash-tag-team-titles/"),
        dict(k="Fightful", v="Latest news archive", href="https://www.fightful.com/tag/scotty-2-hotty/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/scotty-2-hotty.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Scotty 2 Hotty's real name?",
            a="Scott Ronald Garland. He was born July 2, 1973 in Westbrook, Maine, and wrestled in "
              "the early WWF as Scott Taylor.",
            q_ld="What is Scotty 2 Hotty's real name?",
            a_ld="Scotty 2 Hotty's real name is Scott Ronald Garland. He was born on July 2, 1973 in "
                 "Westbrook, Maine, and first wrestled on WWF television as Scott Taylor."),
        dict(
            q="Who was in Too Cool?",
            a="Scotty 2 Hotty and Brian Christopher as Grand Master Sexay, joined by Rikishi in late "
              "1999. Scotty and Christopher had teamed as Too Much from WrestleMania XIV in 1998 "
              "before the rename in June 1999.",
            q_ld="Who were the members of Too Cool?",
            a_ld="Too Cool was Scotty 2 Hotty and Grand Master Sexay (Brian Christopher), with "
                 "Rikishi joining in late 1999. Scotty 2 Hotty and Christopher first teamed as Too "
                 "Much in 1998 and became Too Cool in June 1999."),
        dict(
            q="Where did the Worm come from?",
            a="Scotty started doing it in matches in 1999, out of the breakdancing he did as a kid. "
              "Jerry Lawler's call of &ldquo;It's the W-O-R-M!&rdquo; helped it catch on, and fans "
              "began chanting each letter.",
            q_ld="Where did Scotty 2 Hotty's Worm move come from?",
            a_ld="Scotty 2 Hotty began doing the Worm in matches in 1999, based on his childhood "
                 "breakdancing. Jerry Lawler's commentary call spelling out W-O-R-M helped it catch "
                 "on, and crowds began chanting the letters."),
        dict(
            q="What titles did Scotty 2 Hotty win in WWE?",
            a="Three: the WWF Light Heavyweight Championship (April 17, 2000), the WWF Tag Team "
              "Championship with Grand Master Sexay (May 29, 2000) and the WWE Tag Team "
              "Championship with Rikishi (February 5, 2004). He never held the Hardcore title.",
            q_ld="What championships did Scotty 2 Hotty win in WWE?",
            a_ld="Scotty 2 Hotty won the WWF Light Heavyweight Championship on April 17, 2000, the "
                 "WWF Tag Team Championship with Grand Master Sexay on May 29, 2000, and the WWE Tag "
                 "Team Championship with Rikishi on February 5, 2004."),
        dict(
            q="Did Scotty 2 Hotty win tag titles with Albert?",
            a="No. The two teamed as the Zoo Crew from 2001 into 2002 and beat Christian and Test at "
              "Vengeance 2001, but they never held a championship. Albert turned on him in April 2002.",
            q_ld="Did Scotty 2 Hotty and Albert win the tag team titles?",
            a_ld="No. Scotty 2 Hotty and Albert teamed as the Zoo Crew in 2001 and 2002 and beat "
                 "Christian and Test at Vengeance 2001, but they never won a championship together."),
        dict(
            q="Did Kurt Angle really break Scotty 2 Hotty's ankle?",
            a="No. The ankle break on the March 5, 2001 Raw was a storyline. The real injury was a "
              "bulging disc in his neck, and he had cervical fusion surgery on May 7, 2002.",
            q_ld="Did Kurt Angle really break Scotty 2 Hotty's ankle in 2001?",
            a_ld="No. Kurt Angle's ankle break on the March 5, 2001 episode of Raw was a storyline. "
                 "Scotty 2 Hotty actually had a bulging cervical disc and underwent neck fusion "
                 "surgery on May 7, 2002."),
        dict(
            q="Who did Scotty 2 Hotty face at Backlash 2000?",
            a="Dean Malenko, for the WWF Light Heavyweight Championship, on April 30, 2000 in "
              "Washington. Malenko retained. Dave Meltzer rated it four stars.",
            q_ld="Who did Scotty 2 Hotty wrestle at Backlash 2000?",
            a_ld="Scotty 2 Hotty challenged Dean Malenko for the WWF Light Heavyweight Championship "
                 "at Backlash on April 30, 2000. Malenko retained, and Dave Meltzer rated the match "
                 "four stars."),
        dict(
            q="Did Scotty 2 Hotty coach at the Performance Center?",
            a="Yes. He joined the WWE Performance Center as a trainer on September 7, 2016 and left "
              "WWE on November 23, 2021, reportedly at his own request.",
            q_ld="Was Scotty 2 Hotty a coach at the WWE Performance Center?",
            a_ld="Yes. Scott Garland, known as Scotty 2 Hotty, was a trainer at the WWE Performance "
                 "Center from September 7, 2016 until November 23, 2021."),
        dict(
            q="Does Scotty 2 Hotty work for AEW?",
            a="Yes, as a producer and coach. Fightful reported he started behind the scenes in July "
              "2023, and in October 2026 it described him as still working backstage at AEW while "
              "staying active in the ring.",
            q_ld="Does Scotty 2 Hotty work for AEW?",
            a_ld="Yes. As of November 9, 2026, Scott Garland (Scotty 2 Hotty) works for AEW as a "
                 "backstage producer and coach, a role he has held since 2023, and still wrestles."),
        dict(
            q="What is Scotty 2 Hotty doing in 2026?",
            a="Wrestling with his son. He and Keagan Garland won the CLASH Wrestling Tag Team "
              "Championship on March 21, 2026 in Lakeland, Florida, and he wrestled Keagan at "
              "Limitless Warzone on May 8. He also works for AEW as a producer and coach.",
            q_ld="What is Scotty 2 Hotty doing in 2026?",
            a_ld="In 2026 Scotty 2 Hotty is an AEW producer and coach and an active wrestler. He won "
                 "the CLASH Wrestling Tag Team Championship with his son Keagan Garland on March 21, "
                 "2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Scott Ronald Garland"),
        dict(label="Born", value="July 2, 1973",
             sub="Westbrook, Maine &middot; age 53 &middot; one profile lists 1970"),
        dict(label="Billed from", value="Westbrook, Maine"),
        dict(label="Height", value="5&#8242;9&#8243;", sub="175 cm, as billed"),
        dict(label="Weight", value="220 lb", sub="100 kg &middot; as billed; one profile lists 209 lb"),
        dict(label="Debut", value="November 23, 1989", sub="vs Steve Ramsey, Portland, Maine"),
        dict(label="WWF debut", value="October 1991", sub="as Scott Taylor"),
        dict(label="Finisher", value="The Worm"),
        dict(label="Partners", value="Grand Master Sexay &middot; Rikishi &middot; Albert &middot; Keagan Garland"),
        dict(label="Coach", value="WWE Performance Center 2016&ndash;2021 &middot; AEW 2023&ndash;"),
        dict(label="Also known as", value="Scott Taylor &middot; Scotty Too Hotty &middot; Scott Garland"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1973-07-02",
    bornplace="Westbrook, Maine, United States",
    nationality="United States",
    height_cm=175,
    weight_kg=100,
    ld=dict(
        alternateName=["Scott Garland", "Scott Taylor", "Scotty Too Hotty", "Scott Ronald Garland"],
        award=["WWF Light Heavyweight Championship (1 reign, 2000)",
               "WWF Tag Team Championship (1 reign, with Grand Master Sexay, 2000)",
               "WWE Tag Team Championship (1 reign, with Rikishi, 2004)",
               "CLASH Wrestling Tag Team Championship (with Keagan Garland, 2026)",
               "CCW Heavyweight Championship (1 reign, 2008)",
               "PWI International Heavyweight Championship (1 reign)"],
        knowsAbout=["Professional wrestling", "WWE", "Tag team wrestling", "Wrestling coaching",
                    "Wrestling production"],
        description="Scotty 2 Hotty (Scott Garland) is an American professional wrestler from "
                    "Westbrook, Maine. He began on WWF television as Scott Taylor in 1991, became "
                    "one third of Too Cool with Grand Master Sexay and Rikishi, popularized the "
                    "Worm, and won the WWF Light Heavyweight Championship and WWF Tag Team "
                    "Championship in 2000 and the WWE Tag Team Championship with Rikishi in 2004. "
                    "He coached at the WWE Performance Center from 2016 to 2021 and has worked for "
                    "AEW as a producer and coach since 2023.",
        sameAs=["https://en.wikipedia.org/wiki/Scotty_2_Hotty"],
    ),
)
