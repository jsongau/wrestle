# -*- coding: utf-8 -*-
"""Eddie Kingston - dossier data.

Compiled November 16, 2026, FROM data/eddie-kingston.md (every claim is sourced
there). New page, nothing to harvest. Status was searched, not recalled: as of
2026-11-16 he is signed to AEW. His last documented AEW match is the August 2026
Continental Challenge Cup first round; he was pulled from the quarter-final on
August 21 for a medical issue, lost to Hechicero in CMLL on August 28, and
wrestled for PROGRESS in London on October 25. No later AEW appearance was found.

Deliberate omissions:
  * No Signature section: no sourced star ratings.
  * No walk-out theme band: entrance theme not verified (the part of Wikipedia
    holding it could not be opened before the fetch budget ran out).
  * No finisher named: the moves list was in the unread part of Wikipedia.
  * No memoir in Media: searches found no published memoir. The Players' Tribune
    essay and two DVD documentaries are listed instead, flagged in the .md.
  * No TNA 2019 run: none found. His Impact runs were 2016-2017 and 2018.
  * No Ricochet rivalry: no match or feud between them was found.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total. record.total is the honest row count.
"""

ROWS = [
    # ---- Independents: CZW, CHIKARA, ROH (pre-AEW), CMLL
    dict(result="W", date="2006-02-11", promo="IND", type="tag",
         event="CZW", opponent="Chris Hero & Claudio Castagnoli",
         stip="With Joker, over the Kings of Wrestling pair", title="CZW World Tag Team"),
    dict(result="W", date="2006-09-09", promo="IND", landmark=True,
         event="CZW", opponent="Chris Hero",
         stip="Title change, his first heavyweight title in a major indie", title="CZW World Heavyweight"),
    dict(result="W", date="2007-04-07", promo="IND",
         event="CZW", opponent="Chris Hero", stip="Loser Leaves Town"),
    dict(result="W", date="2009-12-19", promo="ROH",
         event="Final Battle 2009", opponent="Chris Hero", stip="Fight Without Honor"),
    dict(result="L", date="2011-03-13", promo="IND",
         event="Brooklyn", opponent="Claudio Castagnoli", stip="Grudge match"),
    dict(result="W", date="2011-11-13", promo="IND", landmark=True,
         event="CHIKARA High Noon", opponent="Mike Quackenbush",
         stip="Becomes the first CHIKARA Grand Champion", title="CHIKARA Grand Championship"),
    dict(result="L", date="2012-08-11", promo="ROH",
         event="Boiling Point", opponent="Kevin Steen", stip="Title match", title="ROH World"),
    dict(result="L", date="2014-05-25", promo="IND",
         event="CHIKARA You Only Live Twice", opponent="Icarus",
         stip="Ends a reign of about two and a half years", title="CHIKARA Grand Championship"),
    # ---- AEW
    dict(result="L", date="2020-07-22", promo="AEW", landmark=True,
         event="Dynamite", opponent="Cody Rhodes", stip="AEW debut, No DQ", title="TNT"),
    dict(result="L", date="2020-09-23", promo="AEW",
         event="Dynamite", opponent="Jon Moxley", stip="Passes out in the chokehold", title="AEW World"),
    dict(result="L", date="2020-11-07", promo="AEW", landmark=True,
         event="Full Gear 2020", opponent="Jon Moxley",
         stip="I Quit match, barbed wire; Feud of the Year", title="AEW World"),
    dict(result="L", date="2021-11-13", promo="AEW",
         event="Full Gear 2021", opponent="CM Punk", stip="Singles"),
    dict(result="W", date="2022-03-06", promo="AEW", landmark=True,
         event="Revolution 2022", opponent="Chris Jericho",
         stip="Submission; his first AEW pay-per-view win"),
    dict(result="L", date="2022-07-20", promo="AEW",
         event="Fyter Fest", opponent="Chris Jericho", stip="Barbed Wire Everywhere Deathmatch"),
    dict(result="W", date="2022-11-19", promo="AEW",
         event="Full Gear 2022", opponent="Jun Akiyama", stip="Singles"),
    # ---- NJPW
    dict(result="W", date="2023-02-18", promo="NJPW", landmark=True,
         event="Battle in the Valley 2023", opponent="Jay White", stip="Loser Leaves NJPW"),
    dict(result="W", date="2023-07-05", promo="NJPW", landmark=True,
         event="Independence Day, night two", opponent="KENTA",
         stip="Title change", title="NJPW Strong Openweight"),
    dict(result="W", date="2023-09-20", promo="AEW", landmark=True,
         event="Dynamite: Grand Slam", opponent="Claudio Castagnoli",
         stip="Title change; handshake ends a 15-year rivalry", title="ROH World"),
    dict(result="W", date="2023-10-28", promo="NJPW",
         event="Fighting Spirit Unleashed", opponent="Henare", stip="Singles"),
    # ---- 2023 Continental Classic (Blue League)
    dict(result="L", date="2023-11-25", promo="AEW",
         event="Collision, Continental Classic", opponent="Brody King", stip="Blue League"),
    dict(result="L", date="2023-12-02", promo="AEW",
         event="Collision, Continental Classic", opponent="Bryan Danielson", stip="Blue League"),
    dict(result="W", date="2023-12-05", promo="AEW",
         event="Collision, Continental Classic", opponent="Claudio Castagnoli", stip="Blue League"),
    dict(result="W", date="2023-12-16", promo="AEW",
         event="Collision: Winter Is Coming", opponent="Daniel Garcia", stip="Blue League"),
    dict(result="W", date="2023-12-23", promo="AEW",
         event="Collision: Holiday Bash", opponent="Andrade El Idolo", stip="Blue League"),
    dict(result="W", date="2023-12-27", promo="AEW",
         event="Dynamite: New Year's Smash", opponent="Bryan Danielson", stip="Blue League final"),
    dict(result="W", date="2023-12-30", promo="AEW", landmark=True,
         event="Worlds End 2023", opponent="Jon Moxley",
         stip="Continental Classic final; first Continental Crown champion",
         title="Continental + ROH World + Strong Openweight"),
    # ---- 2024
    dict(result="W", date="2024-03-03", promo="AEW",
         event="Revolution 2024", opponent="Bryan Danielson", stip="Title defense", title="ROH World"),
    dict(result="L", date="2024-03-20", promo="AEW", landmark=True,
         event="Dynamite, Toronto", opponent="Kazuchika Okada",
         stip="Title change after 81 days", title="AEW Continental"),
    dict(result="L", date="2024-04-05", promo="ROH",
         event="Supercard of Honor 2024", opponent="Mark Briscoe",
         stip="Title change, Jay Driller", title="ROH World"),
    dict(result="L", date="2024-05-11", promo="NJPW", landmark=True,
         event="Resurgence", opponent="Gabe Kidd",
         stip="No Ropes Last Man Standing; broken leg, torn ACL and meniscus", title="NJPW Strong Openweight"),
    # ---- Return
    dict(result="W", date="2025-09-20", promo="AEW", landmark=True,
         event="All Out 2025", opponent="Big Bill", stip="Return after about 16 months out"),
    dict(result="L", date="2025-12-10", promo="AEW",
         event="Dynamite: Winter Is Coming", opponent="Samoa Joe", stip="Title match", title="AEW World"),
    dict(result="W", date="2025-12-27", promo="AEW",
         event="Worlds End Zero Hour", opponent="Zack Gibson", stip="Singles"),
    dict(result="W", date="2026-02-07", promo="AEW", type="multi",
         event="Collision", opponent="Big Bill, Bryan Keith & Grizzled Young Veterans",
         stip="Eight-man Parking Lot Brawl, with Ortiz and The Rascalz"),
    dict(result="L", date="2026-08-28", promo="IND",
         event="CMLL, Arena México", opponent="Hechicero",
         stip="CMLL debut, title match", title="CMLL World Heavyweight"),
]

DATA = dict(
    slug="eddie-kingston",
    name="Eddie Kingston",
    realname="Edward Moore",
    epithet="The King of the Bums",
    hook="Record, Titles & the Crown",
    art="eddie-kingston",

    meta_desc=("Eddie Kingston: CHIKARA's first Grand Champion, CZW heavyweight champion, the 15-year "
               "Claudio Castagnoli rivalry, the Jon Moxley I Quit match, and the first AEW Continental "
               "Crown with the ROH World and NJPW Strong titles. Full sourced record and career."),
    og_desc=("From the Wild Cards in 2002 to three belts at once in 2023: Eddie Kingston's CZW and "
             "CHIKARA years, the Moxley and Danielson feuds, the 2024 leg injury and his status now, "
             "all sourced."),
    tw_desc="Eddie Kingston: 18 years on the indies, then the first man to hold the Continental Crown.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2002",
    height_imp="6&#8242;1&#8243;",
    weight_lb="240",
    vitals_tagline="Yonkers, New York",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="All Elite Wrestling", sub="Official site", tag="Visit", charity=True,
             href="https://www.allelitewrestling.com/"),
        dict(ic="PT", title="The Players' Tribune", sub="His first-person essay",
             tag="Read", href="https://theplayerstribune.com/contributors/eddie-kingston"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="First Continental Crown champion &middot; first CHIKARA Grand Champion &middot; 2020 Feud of the Year",
    hero_tag="Yonkers, New York &middot; <em>CHIKARA &middot; CZW &middot; IWA Mid-South &middot; ROH &middot; "
             "Impact &middot; AEW &middot; NJPW &middot; 2002&ndash;present</em>",
    now_label="NOW",
    now_bold="Signed to AEW",
    now_tail=(" &middot; pulled from the Continental Challenge Cup on August 21, 2026 for a medical "
              "issue; lost to Hechicero in CMLL on August 28; wrestled for PROGRESS in London on "
              "October 25; said he would end his indie bookings by November 2026"),
    hstats=[
        dict(value="3",    x=False, label="Belts Held at Once"),
        dict(value="311",  x=False, label="Day Strong Openweight Reign"),
        dict(value="2",    x=True,  label="Observer Best on Interviews"),
        dict(value="2002", x=False, label="Debut, CHIKARA"),
    ],
    ghost_link="From the Wild Cards in 2002 to three belts on Long Island",
    vlabel="Est. 2002 &middot; Yonkers, New York",
    mono="EK",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Eddie Kingston</b> spent 18 years on the independents before AEW signed him, and then "
        "became the first wrestler to hold the Continental Crown. On December 30, 2023, at Worlds "
        "End on Long Island, he beat Jon Moxley in the final of the first Continental Classic. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">belts at once: AEW Continental, ROH World and NJPW Strong Openweight, December 30, 2023</span></span>'
        "That win made him the first AEW Continental Champion. He also kept the ROH World "
        "Championship and the NJPW Strong Openweight Championship that night, so he left with "
        "three belts. He had won the ROH title in September from Claudio Castagnoli, the man he had "
        "been fighting since 2005.",

        "He was born Edward Moore in Yonkers on December 12, 1981, and worked as a union ironworker "
        "while he learned the trade. He debuted at CHIKARA on October 12, 2002 as one of the Wild "
        "Cards with BlackJack Marciano. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">CHIKARA Grand Champion, crowned November 13, 2011, held about two and a half years</span></span>'
        "In CZW he was an enforcer for BLKOUT, took the tag titles from Chris Hero and Claudio "
        "Castagnoli in 2006, and beat Hero for the CZW World Heavyweight Championship that "
        "September. He won the IWA Mid-South heavyweight title in 2007. In 2011 he beat Mike "
        "Quackenbush to become CHIKARA's first Grand Champion.",

        "AEW brought him in on July 22, 2020 as a No DQ challenger for Cody Rhodes' TNT title, and "
        "signed him nine days later. His feud with Jon Moxley that year produced two AEW World title "
        "matches and an I Quit match at Full Gear, and it won the Wrestling Observer's Feud of the "
        "Year. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2020</span>'
        '<span class="pull-cap">Wrestling Observer Feud of the Year, Kingston vs. Jon Moxley</span></span>'
        "In 2021 he saved Moxley at Revolution and became his partner. He beat Chris Jericho at "
        "Revolution 2022 for his first AEW pay-per-view win. In 2023 he beat Jay White in a Loser "
        "Leaves NJPW match and won the Strong Openweight title from KENTA.",

        "Some things often said about him need care. He was never a member of the Kings of "
        "Wrestling; he fought them, and took the CZW tag titles from two of them. No published "
        "memoir was found; his own account appears in an essay for The Players' Tribune and in two "
        "documentary DVDs. He had no TNA run in 2019. His Impact Wrestling stints were 2016 to 2017 "
        "with the Death Crew Council and 2018 as King in LAX. In January 2019 he said that year would "
        "be his last, and he kept going.",

        "The run ended in the spring of 2024. He lost the Continental title to Kazuchika Okada on "
        "March 20 and the ROH title to Mark Briscoe in April. On May 11, at NJPW Resurgence, he lost "
        "the Strong title to Gabe Kidd in a No Ropes Last Man Standing match and came out of it with "
        "a broken leg, a torn ACL and a torn meniscus. He was out about 16 months and returned at "
        "All Out on September 20, 2025 by beating Big Bill. He challenged Samoa Joe for the AEW "
        "World title that December. In 2026 he missed months with severe migraines, came back for "
        "the Continental Challenge Cup in August, and was pulled from it for a medical issue on "
        "August 21. He made his CMLL debut on August 28 and said he would finish with the "
        "independents by November 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "ROH", "AEW", "NJPW"],
        promo_labels={"IND": "Indies &amp; CMLL", "ROH": "ROH", "AEW": "AEW", "NJPW": "NJPW"},
        stats=[
            ("3",    "Belts at once"),
            ("311",  "Day Strong reign"),
            ("81",   "Day Continental reign"),
            ("2011", "First Grand Champion"),
            ("2020", "AEW debut"),
            ("2023", "Continental Classic"),
        ],
        lead=("Thirty-five documented matches from 2006 to 2026, a highlight subset and not a career "
              "count. No career win&ndash;loss total is published because none was verified. Matches "
              "with an unconfirmed date or opponent, such as the 2023 Stadium Stampede and the 2026 "
              "Continental Challenge Cup win over Jake Doyle, are in the career timeline instead. "
              "Filter by promotion or match type, tap a column header to sort, and turn spoilers on "
              "to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",        "Belts at once"),
            ("1&times;", "ROH World"),
            ("1&times;", "AEW Continental"),
            ("1&times;", "NJPW Strong Openweight"),
        ],
        lead=("He held three titles from three companies on the same night. Before that he was a "
              "champion in nearly every Northeast indie that mattered."),
        rows=[
            dict(ic="AC", name="AEW Continental Championship", count="1",
                 sub="Inaugural champion &middot; won December 30, 2023 at Worlds End, beating Jon Moxley "
                     "in the Continental Classic final &middot; lost to Kazuchika Okada March 20, 2024 "
                     "in Toronto &middot; <b>81 days</b>"),
            dict(ic="ROH", name="ROH World Championship", count="1",
                 sub="Won September 20, 2023 from Claudio Castagnoli at Dynamite: Grand Slam &middot; "
                     "lost to Mark Briscoe at Supercard of Honor, April 5, 2024"),
            dict(ic="NJ", name="NJPW Strong Openweight Championship", count="1",
                 sub="Won July 5, 2023 from KENTA &middot; lost to Gabe Kidd May 11, 2024 at "
                     "Resurgence &middot; <b>311 days</b>"),
            dict(ic="CC", name="Continental Classic", count="1",
                 sub="2023 &middot; Blue League 3&ndash;2, then beat Bryan Danielson December 27 and "
                     "Jon Moxley December 30"),
            dict(ic="CG", name="CHIKARA Grand Championship", count="1",
                 sub="The first champion &middot; won November 13, 2011 from Mike Quackenbush &middot; "
                     "lost May 25, 2014 to Icarus"),
            dict(ic="CZ", name="CZW World Heavyweight Championship", count="1",
                 sub="Won September 9, 2006 from Chris Hero &middot; lost to Justice Pain in a "
                     "three-way after a legitimate broken ankle"),
            dict(ic="CZ", name="CZW World Tag Team Championship", count="2",
                 sub="February 11, 2006 with Joker, from Chris Hero and Claudio Castagnoli &middot; "
                     "April 10, 2010 with Drake Younger, stripped July 10, 2010"),
            dict(ic="IW", name="IWA Mid-South Heavyweight Championship", count="1",
                 sub="Won December 7, 2007 &middot; stripped April 11, 2008 after a no-show"),
            dict(ic="IW", name="IWA Mid-South Tag Team Championship", count="2",
                 sub="2004 with BlackJack Marciano &middot; later with Homicide"),
            dict(ic="JA", name="JAPW Tag Team Championship", count="1",
                 sub="With Homicide &middot; April 14, 2012, for the vacant title"),
            dict(ic="EV", name="Evolve Tag Team Championship", count="1", sub="With Joe Gacy"),
            dict(ic="AW", name="AAW Heavyweight Championship", count="2", sub="AAW"),
            dict(ic="WO", name="Wrestling Observer awards", count="3",
                 sub="Best on Interviews 2020 and 2023 &middot; Feud of the Year 2020, with Jon Moxley"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Partners, crews, and the stable he spent years trying to beat.",
        cards=[
            dict(era="CHIKARA &middot; 2002&ndash;2004",
                 name="The Wild Cards",
                 members="Eddie Kingston, BlackJack Marciano",
                 desc="His first team, from his debut on October 12, 2002. They lost an Ultimate "
                      "Jeopardy match to Gran Akuma on May 22, 2004 and both had their heads shaved."),
            dict(era="CZW &middot; CHIKARA &middot; 2004&ndash;2008",
                 name="BLKOUT",
                 members="Eddie Kingston and the BLKOUT crew",
                 desc="He came into CZW in 2004 as their enforcer. A BLKOUT trio reached the 2008 "
                      "CHIKARA King of Trios final."),
            dict(era="Indies &middot; 2005&ndash;2011",
                 name="Kings of Wrestling (opponents)",
                 members="Chris Hero, Claudio Castagnoli, Gran Akuma, Arik Cannon",
                 desc="Never his stable. He fought them from 2005, took the CZW tag titles from Hero "
                      "and Castagnoli in 2006, and kept fighting both men for years."),
            dict(era="ROH &middot; NWA &middot; 2013&ndash;2020",
                 name="Outlaw Inc.",
                 members="Eddie Kingston, Homicide",
                 desc="His team with Homicide in ROH in 2013 and 2014, revived on NWA Powerrr. He also "
                      "won IWA Mid-South and JAPW tag titles with Homicide."),
            dict(era="Impact &middot; 2016&ndash;2018",
                 name="Death Crew Council, then LAX",
                 members="DCC under James Storm, teamed with Bram; the OGz with Homicide and Hernandez",
                 desc="Revealed as a DCC member on November 10, 2016 and thrown out by James Storm on "
                      "April 6, 2017. Returned May 24, 2018 as King in LAX and left after Bound for Glory."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One voice the whole way. The names around it changed.",
        cards=[
            dict(mono="WC", era="CHIKARA &middot; 2002&ndash;2004", name="The Wild Card",
                 desc="The rookie half of a tag team, trained by Mike Quackenbush, Chris Hero and "
                      "Reckless Youth at the Wrestle Factory."),
            dict(mono="BK", era="CZW &middot; 2004&ndash;2007", name="The BLKOUT enforcer",
                 desc="The muscle for BLKOUT who became CZW World Heavyweight Champion in 2006, then "
                      "got fired on camera after beating Hero in 2007."),
            dict(mono="GC", era="CHIKARA &middot; 2011&ndash;2014", name="The Grand Champion",
                 desc="CHIKARA's first Grand Champion, defending against Brodie Lee, Kevin Steen and "
                      "Sara Del Rey."),
            dict(mono="K", era="Impact &middot; 2018", name="King",
                 desc="His name in LAX. Other names on his record: Dragon, Eddie Moore and King "
                      "Kingston."),
            dict(mono="EK", era="AEW &middot; 2020&ndash;present", name="The promo",
                 desc="Two Observer Best on Interviews awards, a Feud of the Year, and three belts at "
                      "once."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Wild Card to Continental Crown, by way of every indie in the Northeast.",
        rows=[
            dict(year="2002", title="Debut",
                 desc="October 12 at CHIKARA's seventh event, teaming with BlackJack Marciano as the "
                      "Wild Cards."),
            dict(year="2004", title="CZW and IWA Mid-South",
                 desc="Debuts in CZW as BLKOUT's enforcer and wins the IWA Mid-South tag titles with "
                      "Marciano."),
            dict(year="2006", title="CZW champion, ROH debut",
                 desc="Takes the CZW tag titles from Hero and Castagnoli on February 11, debuts in ROH "
                      "on July 15, and beats Hero for the CZW World title on September 9."),
            dict(year="2007", title="Loser Leaves Town",
                 desc="Beats Hero on April 7 and is fired on camera. Wins the IWA Mid-South "
                      "heavyweight title on December 7."),
            dict(year="2009", title="The Claudio feud starts",
                 desc="A Young Lions Cup loss to Castagnoli starts a rivalry that runs to 2023. On "
                      "December 19 he beats Hero in a Fight Without Honor at ROH Final Battle."),
            dict(year="2011", title="First Grand Champion",
                 desc="Beats Mike Quackenbush at High Noon on November 13 for the new CHIKARA Grand "
                      "Championship."),
            dict(year="2012", title="ROH World title shot",
                 desc="Loses to Kevin Steen at Boiling Point on August 11."),
            dict(year="2014", title="Grand title lost",
                 desc="Icarus ends the reign on May 25 after about two and a half years."),
            dict(year="2016", title="Impact, Death Crew Council",
                 desc="Revealed as a DCC member on November 10; wins Race for the Case in January 2017."),
            dict(year="2018", title="King in LAX",
                 desc="Returns to Impact May 24, forms the OGz with Homicide and Hernandez, and leaves "
                      "after Bound for Glory."),
            dict(year="2020", title="AEW",
                 desc="Debuts July 22 against Cody Rhodes, signs July 31, and loses two AEW World title "
                      "matches to Jon Moxley, the second an I Quit match at Full Gear on November 7."),
            dict(year="2021", title="Moxley's partner",
                 desc="Saves Moxley at Revolution on March 7, loses to CM Punk at Full Gear on November "
                      "13, and debuts for NJPW on Strong on November 27."),
            dict(year="2022", title="Jericho",
                 desc="Beats Chris Jericho by submission at Revolution on March 6, loses their barbed "
                      "wire rematch on July 20, and beats Jun Akiyama at Full Gear."),
            dict(year="2023", title="Three belts",
                 desc="Beats Jay White in a Loser Leaves NJPW match, wins the Strong title from KENTA "
                      "July 5, wins the All In Stadium Stampede with Orange Cassidy on August 27, beats Claudio for "
                      "the ROH title September 20, and wins the Continental "
                      "Classic over Moxley on December 30."),
            dict(year="2024", title="Belts lost, leg broken",
                 desc="Loses the Continental title to Okada March 20 and the ROH title to Mark "
                      "Briscoe in April. On May 11 he loses the Strong title to Gabe Kidd and suffers "
                      "a broken leg with torn ACL and meniscus."),
            dict(year="2025", title="Return",
                 desc="Beats Big Bill at All Out on September 20 and challenges Samoa Joe for the AEW "
                      "World title on December 10."),
            dict(year="2026", title="Health and the last indie run",
                 desc="Off TV from February with severe migraines. Back for the Continental Challenge "
                      "Cup in August, then pulled for a medical issue on August 21. CMLL debut August "
                      "28; PROGRESS in London October 25."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="He talks about these men like family. Some of them were.",
        cards=[
            dict(name="Claudio Castagnoli", slug="cesaro",
                 desc="More than 15 years. Kingston took the CZW tag titles from him and Chris Hero in "
                      "2006, lost to him in the 2009 Young Lions Cup and in a 2011 Brooklyn grudge "
                      "match, then beat him for the ROH World title on September 20, 2023. They shook "
                      "hands after."),
            dict(name="Jon Moxley", slug="jon-moxley",
                 desc="Two AEW World title losses in 2020, the second an I Quit match ended with barbed "
                      "wire. Feud of the Year. Then partners from March 2021, and opponents again in "
                      "the 2023 Continental Classic final, which Kingston won."),
            dict(name="Bryan Danielson", slug="daniel-bryan",
                 desc="Eliminated Kingston from the 2021 title eliminator and beat him in the 2023 "
                      "Continental Classic league stage. Kingston won their league final on December "
                      "27, 2023 and beat him again at Revolution 2024."),
            dict(name="Chris Hero",
                 desc="One of his trainers and his main CZW opponent: the CZW World title in 2006, the "
                      "Loser Leaves Town match in 2007, and a Fight Without Honor at ROH Final Battle "
                      "2009."),
            dict(name="Chris Jericho", slug="chris-jericho",
                 desc="Kingston made him submit at Revolution 2022 for his first AEW pay-per-view win. "
                      "Jericho won the Barbed Wire Everywhere Deathmatch at Fyter Fest that July."),
            dict(name="Gabe Kidd",
                 desc="A double count-out at Battle in the Valley 2024, then the No Ropes Last Man "
                      "Standing match on May 11, 2024 that took the Strong title and broke "
                      "Kingston's leg."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Story",
        lead="He has told his own story more than once. Not yet in a book.",
        rows=[
            dict(when="2008", title="Last of Dying Breed: The Eddie Kingston Story", kind="DVD",
                 desc="Documentary on his indie years, cited by Wikipedia."),
            dict(when="2014", title="WAR KING: The Eddie Kingston Story, Volume 2", kind="DVD",
                 desc="The follow-up documentary."),
            dict(when="Essay", title="The Players' Tribune", kind="Essay",
                 desc="A first-person piece about how he got into wrestling and why he stayed."),
            dict(when="Interviews", title="Mental health", kind="Interviews",
                 desc="He has spoken openly about depression and past alcohol abuse."),
            dict(when="Memoir", title="No published memoir found", kind="Note",
                 desc="Searches in November 2026 found no Eddie Kingston memoir. This row will change "
                      "when one is confirmed."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("3",   "Belts at once"),
            ("311", "Day Strong reign"),
            ("15+", "Years vs. Claudio"),
        ],
        rows=[
            dict(name="First Continental Crown champion",
                 sub="Worlds End, December 30, 2023: the inaugural AEW Continental title, plus the ROH "
                     "World and NJPW Strong Openweight titles he already held."),
            dict(name="First AEW Continental Champion",
                 sub="Won the 2023 Continental Classic; held the title 81 days."),
            dict(name="First CHIKARA Grand Champion",
                 sub="November 13, 2011 to May 25, 2014, about two and a half years."),
            dict(name="A 311-day NJPW Strong Openweight reign",
                 sub="July 5, 2023 to May 11, 2024."),
            dict(name="Ran Jay White out of NJPW",
                 sub="Loser Leaves NJPW, Battle in the Valley, February 18, 2023."),
            dict(name="2020 Feud of the Year",
                 sub="Wrestling Observer Newsletter, against Jon Moxley."),
            dict(name="Two Observer Best on Interviews awards",
                 sub="2020 and 2023."),
            dict(name="Sports Illustrated top 10 of 2020",
                 sub="Ranked No. 10."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Eddie_Kingston"),
        dict(k="Wikipedia", v="2023 Continental Classic", href="https://en.wikipedia.org/wiki/2023_Continental_Classic"),
        dict(k="Wikipedia", v="AEW Continental Championship", href="https://en.wikipedia.org/wiki/AEW_Continental_Championship"),
        dict(k="Sports Illustrated", v="Status update, February 25, 2026",
             href="https://www.si.com/fannation/wrestling/aew/unfortunate-update-on-eddie-kingston-aew-status"),
        dict(k="POST Wrestling", v="Out of the Continental Challenge Cup, August 21, 2026",
             href="https://www.postwrestling.com/2026/08/21/eddie-kingston-out-of-the-continental-cup-challenge-due-to-medical-issue/"),
        dict(k="Fightful", v="Final indie run, November 2025",
             href="https://www.fightful.com/wrestling/eddie-kingston-says-hell-finish-working-the-indies-in-november-2026-taking-one-booking-a-month/"),
        dict(k="WrestleZone", v="PROGRESS speech, October 25, 2026",
             href="https://www.wrestlezone.com/news/1668354-eddie-kingston-quit-wrestling-pac-andy-williams-deaths"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/eddie-kingston.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is Eddie Kingston's real name?",
            a="Edward Moore. He was born December 12, 1981 in Yonkers, New York.",
            q_ld="What is Eddie Kingston's real name?",
            a_ld="Eddie Kingston's real name is Edward Moore. He was born on December 12, 1981 in "
                 "Yonkers, New York."),
        dict(
            q="What is the Continental Crown?",
            a="The name for holding the AEW Continental, ROH World and NJPW Strong Openweight titles "
              "together. Kingston was the first, after he beat Jon Moxley in the 2023 Continental "
              "Classic final at Worlds End on December 30, 2023 with all three on the line.",
            q_ld="Who was the first Continental Crown champion?",
            a_ld="Eddie Kingston was the first Continental Crown champion. He beat Jon Moxley in the "
                 "Continental Classic final at AEW Worlds End on December 30, 2023, winning the new "
                 "AEW Continental Championship while keeping the ROH World and NJPW Strong Openweight "
                 "Championships."),
        dict(
            q="Did Eddie Kingston ever win the AEW World Championship?",
            a="No. He lost to Jon Moxley on Dynamite on September 23, 2020 and in an I Quit match at "
              "Full Gear on November 7, 2020, and lost to Samoa Joe on December 10, 2025.",
            q_ld="Has Eddie Kingston won the AEW World Championship?",
            a_ld="No. Eddie Kingston challenged Jon Moxley for the AEW World Championship twice in 2020 "
                 "and Samoa Joe in December 2025, and lost each time."),
        dict(
            q="How did Eddie Kingston get hurt in 2024?",
            a="In his No Ropes Last Man Standing match with Gabe Kidd at NJPW Resurgence on May 11, "
              "2024. He broke his leg and tore his ACL and meniscus. He was out about 16 months and "
              "returned at All Out on September 20, 2025.",
            q_ld="What injury did Eddie Kingston suffer in 2024?",
            a_ld="Eddie Kingston suffered a broken leg, a torn ACL and a torn meniscus in his match "
                 "with Gabe Kidd at NJPW Resurgence on May 11, 2024. He returned at AEW All Out on "
                 "September 20, 2025."),
        dict(
            q="Is Eddie Kingston still in AEW?",
            a="Yes, he is signed to AEW. He was pulled from the Continental Challenge Cup on August "
              "21, 2026 for a medical issue. Since then he has wrestled for CMLL on August 28 and "
              "PROGRESS on October 25. No later AEW appearance was found as of November 16, 2026.",
            q_ld="Is Eddie Kingston still with AEW in 2026?",
            a_ld="As of November 16, 2026, Eddie Kingston is signed to AEW. He was pulled from the "
                 "Continental Challenge Cup in August 2026 for a medical issue, then wrestled for CMLL "
                 "and PROGRESS. He said he would stop taking independent bookings by November 2026."),
        dict(
            q="Was Eddie Kingston in the Kings of Wrestling?",
            a="No. He fought the Kings of Wrestling. With Joker he took the CZW World Tag Team titles "
              "from two of its members, Chris Hero and Claudio Castagnoli, on February 11, 2006.",
            q_ld="Was Eddie Kingston a member of the Kings of Wrestling?",
            a_ld="No. Eddie Kingston was an opponent of the Kings of Wrestling. He and Joker won the "
                 "CZW World Tag Team Championship from Chris Hero and Claudio Castagnoli on February "
                 "11, 2006."),
        dict(
            q="How long did the Kingston and Claudio rivalry last?",
            a="More than 15 years. It began in the mid-2000s indies and ended when Kingston beat "
              "Claudio for the ROH World title at Grand Slam on September 20, 2023. They shook hands "
              "after the match.",
            q_ld="When did Eddie Kingston beat Claudio Castagnoli for the ROH World Championship?",
            a_ld="Eddie Kingston beat Claudio Castagnoli for the ROH World Championship at AEW "
                 "Dynamite: Grand Slam on September 20, 2023, ending a rivalry of more than 15 years."),
        dict(
            q="When did Eddie Kingston debut in AEW?",
            a="July 22, 2020 on Dynamite, in a No DQ match for Cody Rhodes' TNT title, which he lost. "
              "He signed with AEW on July 31, 2020.",
            q_ld="When did Eddie Kingston debut in AEW?",
            a_ld="Eddie Kingston debuted in AEW on July 22, 2020, losing a No DQ TNT Championship "
                 "match to Cody Rhodes on Dynamite. He signed with the company on July 31, 2020."),
        dict(
            q="Has Eddie Kingston written a memoir?",
            a="None was found. Searches in November 2026 turned up no published memoir. His story is "
              "told in a Players' Tribune essay and in two documentary DVDs from 2008 and 2014.",
            q_ld="Does Eddie Kingston have an autobiography?",
            a_ld="No published Eddie Kingston memoir was found as of November 2026. He has told his "
                 "story in a first-person essay for The Players' Tribune and in documentary DVDs."),
        dict(
            q="Did Eddie Kingston wrestle in TNA?",
            a="Yes, as Impact Wrestling. He was in the Death Crew Council from late 2016 until April "
              "2017, left that October, and returned on May 24, 2018 as King in LAX before leaving "
              "after Bound for Glory. No 2019 run was found.",
            q_ld="When was Eddie Kingston in Impact Wrestling?",
            a_ld="Eddie Kingston worked for Impact Wrestling from late 2016 to October 2017 with the "
                 "Death Crew Council, and again from May to October 2018 as King in LAX."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Edward Moore"),
        dict(label="Born", value="December 12, 1981", sub="Yonkers, New York &middot; age 44"),
        dict(label="Billed from", value="Yonkers, New York"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed"),
        dict(label="Weight", value="240 lb", sub="109 kg &middot; as billed"),
        dict(label="Trained by", value="Mike Quackenbush &middot; Chris Hero &middot; Reckless Youth",
             sub="Chikara Wrestle Factory; first under Kevin Knight"),
        dict(label="Debut", value="October 12, 2002", sub="CHIKARA, with BlackJack Marciano"),
        dict(label="AEW debut", value="July 22, 2020", sub="Dynamite, vs. Cody Rhodes"),
        dict(label="Last documented match", value="October 25, 2026",
             sub="PROGRESS Chapter 199, London, vs. Luke Jacobs"),
        dict(label="Status", value="Signed to AEW", sub="as of November 16, 2026"),
        dict(label="Also known as", value="Dragon &middot; Eddie Moore &middot; King Kingston &middot; King"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1981-12-12",
    bornplace="Yonkers, New York, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=109,
    ld=dict(
        alternateName=["Edward Moore", "Eddie Moore", "King Kingston", "Dragon"],
        award=["AEW Continental Championship (1 reign, inaugural, 2023-2024)",
               "ROH World Championship (1 reign, 2023-2024)",
               "NJPW Strong Openweight Championship (1 reign, 2023-2024)",
               "Continental Classic (2023)",
               "CHIKARA Grand Championship (1 reign, inaugural, 2011-2014)",
               "CZW World Heavyweight Championship (1 reign, 2006)",
               "CZW World Tag Team Championship (2 reigns)",
               "IWA Mid-South Heavyweight Championship (1 reign, 2007-2008)",
               "Wrestling Observer Newsletter Feud of the Year (2020, vs. Jon Moxley)",
               "Wrestling Observer Newsletter Best on Interviews (2020, 2023)"],
        knowsAbout=["Professional wrestling", "All Elite Wrestling", "Ring of Honor",
                    "New Japan Pro-Wrestling", "CHIKARA", "Combat Zone Wrestling"],
        description="Eddie Kingston is an American professional wrestler from Yonkers, New York, "
                    "signed to AEW. He debuted at CHIKARA in 2002, held the CZW World Heavyweight "
                    "Championship and became CHIKARA's first Grand Champion. Since joining AEW in "
                    "2020 he has won the ROH World and NJPW Strong Openweight Championships and the "
                    "2023 Continental Classic, becoming the first AEW Continental Champion and the "
                    "first Continental Crown champion.",
        sameAs=["https://en.wikipedia.org/wiki/Eddie_Kingston"],
    ),
)
