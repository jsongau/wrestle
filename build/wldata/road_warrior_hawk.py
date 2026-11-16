# -*- coding: utf-8 -*-
"""Road Warrior Hawk - dossier data.

Compiled November 16, 2026, from data/road-warrior-hawk.md (every fact there
carries a URL). New page: no old Wrestle Lore page existed to harvest. Michael
Hegstrand died on October 19, 2003; the "now" fields describe legacy only.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. Only one rated match (the July 4, 1987 WarGames, Meltzer
    five stars, via data/arn-anderson.md) was verified. One card is not a section.
  * No walk-out band. Theme titles are known ("We are Iron Men" in the AWA,
    Ozzy Osbourne's "Hellraiser" in Japan) but no listen link was opened.
  * No social links (deceased).
  * Undated or opponent-less events (WWF TV debut July 15, 1990, Capital Combat,
    the 1989 Iron Team tournament, the 1999 Owen Hart/Jeff Jarrett challenge, and
    his last match in Oshawa about two weeks before his death) stay in prose.
  * /tag-teams/legion-of-doom/ is linked from the factions slot by the prose
    auto-linker. To keep that first mention there, the overview, record and titles
    write "the Road Warriors" in lower case or "LOD", never "Legion of Doom" or a
    capitalized "The Road Warriors".
  * No /wrestlers/road-warrior-animal/ page existed at build time, so Animal is
    plain text.
"""

ROWS = [
    # ---- Georgia / AWA
    dict(result="W", date="1983-06-11", promo="NWA", type="tag", landmark=True,
         event="Georgia Championship Wrestling", opponent="Tournament field",
         stip="With Animal and Paul Ellering; wins the title tournament in their first year",
         title="NWA National Tag Team"),
    dict(result="W", date="1984-08-25", promo="AWA", type="tag", landmark=True,
         event="AWA", opponent="The Crusher & Baron von Raschke",
         stip="With Animal; title change", title="AWA World Tag Team"),
    dict(result="L", date="1985-09-29", promo="AWA", type="tag",
         event="AWA", opponent="Jimmy Garvin & Steve Regal",
         stip="Freebirds interference; reign of about 400 days ends", title="AWA World Tag Team"),
    dict(result="W", date="1986-04-19", promo="NWA", type="tag", landmark=True,
         event="Jim Crockett Sr. Memorial Cup", opponent="Tournament field",
         stip="With Animal; win the inaugural tournament", title=""),
    dict(result="W", date="1986-04-20", promo="AWA", type="tag",
         event="AWA WrestleRock", opponent="Jimmy Garvin & Michael Hayes",
         stip="Steel cage; last AWA appearance", title=""),
    # ---- Jim Crockett Promotions / NWA and All Japan
    dict(result="W", date="1986-11-27", promo="NWA", type="tag", landmark=True,
         event="Starrcade '86", opponent="The Midnight Express (Bobby Eaton & Dennis Condrey)",
         stip="Scaffold match, 20 feet above the ring; Jim Cornette fell and hurt his knee", title=""),
    dict(result="W", date="1987-03-12", promo="AJPW", type="tag", landmark=True,
         event="All Japan", opponent="Jumbo Tsuruta & Genichiro Tenryu",
         stip="With Animal; held about 15 months", title="NWA International Tag Team"),
    dict(result="W", date="1987-07-04", promo="NWA", type="tag", landmark=True,
         event="The Great American Bash, Atlanta", opponent="The Four Horsemen",
         stip="First WarGames, with Animal, Dusty Rhodes, Nikita Koloff and Paul Ellering; Meltzer five stars",
         title=""),
    dict(result="L", date="1987-11-26", promo="NWA", type="tag",
         event="Starrcade '87", opponent="Arn Anderson & Tully Blanchard",
         stip="Disqualification for throwing Anderson over the top rope; reversed decision",
         title="NWA World Tag Team"),
    dict(result="W", date="1988-10-29", promo="NWA", type="tag", landmark=True,
         event="House show, New Orleans", opponent="The Midnight Express (Bobby Eaton & Stan Lane)",
         stip="With Animal; title change after the 1988 heel turn", title="NWA World Tag Team"),
    dict(result="L", date="1989-04-02", promo="NWA", type="tag",
         event="NWA", opponent="The Varsity Club (Mike Rotunda & Steve Williams)",
         stip="Teddy Long's fast count costs them the belts", title="NWA World Tag Team"),
    dict(result="W", date="1989-07-23", promo="NWA", type="tag",
         event="The Great American Bash, Baltimore", opponent="The Fabulous Freebirds & the Samoan SWAT Team",
         stip="WarGames, with Animal, the Midnight Express and Steve Williams, 22:18", title=""),
    # ---- WWF, 1990-1992
    dict(result="W", date="1990-10-13", promo="WWF", type="tag",
         event="Saturday Night's Main Event", opponent="Ax, Smash & Crush",
         stip="Six-man, with Animal and Ultimate Warrior, against all three Demolition members", title=""),
    dict(result="W", date="1990-11-22", promo="WWF", type="tag",
         event="Survivor Series", opponent="Demolition & Mr. Perfect",
         stip="With Animal, Ultimate Warrior and Kerry Von Erich", title=""),
    dict(result="W", date="1991-03-24", promo="WWF", type="tag", landmark=True,
         event="WrestleMania VII", opponent="Power and Glory",
         stip="With Animal, in 59 seconds", title=""),
    dict(result="W", date="1991-08-26", promo="WWF", type="tag", landmark=True,
         event="SummerSlam", opponent="The Nasty Boys",
         stip="No-DQ street fight, Madison Square Garden; 165-day reign begins",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1991-11-27", promo="WWF", type="tag",
         event="Survivor Series", opponent="IRS & the Natural Disasters",
         stip="With Animal and Big Boss Man", title=""),
    dict(result="L", date="1992-01-19", promo="WWF", type="tag",
         event="Royal Rumble", opponent="The Natural Disasters",
         stip="Countout", title=""),
    dict(result="L", date="1992-02-07", promo="WWF", type="tag", landmark=True,
         event="House show, Denver", opponent="Money Inc. (Ted DiBiase & IRS)",
         stip="Title change", title="WWF Tag Team Championship"),
    dict(result="W", date="1992-08-29", promo="WWF", type="tag", landmark=True,
         event="SummerSlam, Wembley Stadium", opponent="Money Inc. (Ted DiBiase & IRS)",
         stip="With Ellering, motorbike entrance before 80,000; Animal pins DiBiase; Hawk leaves the WWF after",
         title=""),
    # ---- Europe / New Japan
    dict(result="W", date="1992-12-14", promo="NJPW", type="tag", landmark=True,
         event="New Japan, Osaka", opponent="Scott Norton & Tony Halme",
         stip="The Hell Raisers, with Power Warrior (Kensuke Sasaki)", title="IWGP Tag Team"),
    dict(result="W", date="1992-12-19", promo="IND", landmark=True,
         event="CWA, Bremen, Germany", opponent="Rambo",
         stip="His one singles heavyweight title", title="CWA World Heavyweight"),
    dict(result="L", date="1993-08-05", promo="NJPW", type="tag",
         event="New Japan, Tokyo", opponent="The Jurassic Powers (Scott Norton & Hercules Hernandez)",
         stip="The Hell Raisers' first reign ends", title="IWGP Tag Team"),
    dict(result="W", date="1994-01-04", promo="NJPW", type="tag", landmark=True,
         event="New Japan, Tokyo", opponent="The Jurassic Powers (Scott Norton & Hercules Hernandez)",
         stip="Second reign as the Hell Raisers, with Power Warrior", title="IWGP Tag Team"),
    # ---- WCW
    dict(result="W", date="1995-09-24", promo="WCW",
         event="WCW television", opponent="Terry Richards",
         stip="Singles; the opponent later wrestled as Rhyno", title=""),
    dict(result="W", date="1996-03-11", promo="WCW", type="tag",
         event="Nitro", opponent="The Steiner Brothers",
         stip="With Animal, the night of Rick Steiner's WCW return", title=""),
    # ---- WWF, 1997-1999
    dict(result="W", date="1997-02-24", promo="WWF", type="tag", landmark=True,
         event="Raw", opponent="The Headbangers",
         stip="With Animal; WWF return", title=""),
    dict(result="W", date="1997-03-23", promo="WWF", type="tag", landmark=True,
         event="WrestleMania 13", opponent="The Nation (Faarooq, Crush & Savio Vega)",
         stip="Chicago Street Fight, with Animal and Ahmed Johnson, 10:46", title=""),
    dict(result="L", date="1997-07-06", promo="WWF", type="tag",
         event="Canadian Stampede, Calgary", opponent="The Hart Foundation",
         stip="Ten-man, with Steve Austin, Ken Shamrock, Goldust and Animal", title=""),
    dict(result="L", date="1997-10-05", promo="WWF", type="tag",
         event="Badd Blood", opponent="The Nation",
         stip="Tag", title=""),
    dict(result="W", date="1997-10-07", promo="WWF", type="tag", landmark=True,
         event="Raw taping, aired October 13", opponent="The Godwinns",
         stip="With Animal; second WWF tag reign", title="WWF Tag Team Championship"),
    dict(result="W", date="1997-11-09", promo="WWF", type="tag",
         event="Survivor Series", opponent="The Nation of Domination",
         stip="With Animal, Ahmed Johnson and Ken Shamrock", title=""),
    dict(result="L", date="1997-11-24", promo="WWF", type="tag", landmark=True,
         event="Raw Is War, Fayetteville", opponent="New Age Outlaws",
         stip="Title change after 48 days", title="WWF Tag Team Championship"),
    dict(result="W", date="1998-01-18", promo="WWF", type="tag",
         event="Royal Rumble", opponent="New Age Outlaws",
         stip="Disqualification; no title change", title=""),
    dict(result="W", date="1998-03-29", promo="WWF", type="tag", landmark=True,
         event="WrestleMania XIV", opponent="Tag team battle royal field",
         stip="Debut as LOD 2000, with Sunny", title=""),
    dict(result="L", date="1998-04-26", promo="WWF", type="tag",
         event="Unforgiven", opponent="New Age Outlaws",
         stip="LOD 2000 with Sunny; titles retained", title="WWF Tag Team Championship"),
    dict(result="L", date="1998-07-26", promo="WWF", type="tag",
         event="Fully Loaded", opponent="Disciples of Apocalypse",
         stip="Paul Ellering in the DOA corner", title=""),
    dict(result="W", date="1998-10-18", promo="WWF", type="tag",
         event="Judgment Day", opponent="Disciples of Apocalypse & Paul Ellering",
         stip="With Animal and Droz", title=""),
    # ---- last years
    dict(result="W", date="2002-06-22", promo="IND", type="tag",
         event="IWS, Atlantic City", opponent="The Headshrinkers",
         stip="With Animal; helps Team USA win the international tournament", title="IWS World Tag Team"),
    dict(result="L", date="2003-05-12", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Kane & Rob Van Dam",
         stip="With Animal; their last U.S. TV appearance as a team", title="World Tag Team Championship"),
]

DATA = dict(
    slug="road-warrior-hawk",
    name="Road Warrior Hawk",
    realname="Michael James Hegstrand",
    epithet="The Road Warrior",
    hook="Tag Record, Titles & the Rush",
    art="road-warrior-hawk",

    meta_desc=("Road Warrior Hawk (Michael Hegstrand): AWA, NWA and WWF tag champion with Animal "
               "and Paul Ellering, the Starrcade '86 scaffold match, two IWGP tag reigns with "
               "Kensuke Sasaki, LOD 2000, his death in 2003 and the 2011 Hall of Fame. Full "
               "sourced record."),
    og_desc=("Hawk of the Road Warriors: Georgia 1983, the AWA and NWA tag titles, the scaffold, "
             "SummerSlam 1991, the Hell Raisers in Japan, LOD 2000 and the 2011 Hall of Fame, all sourced."),
    tw_desc="Road Warrior Hawk: half of the only team to hold AWA, NWA and WWF tag gold, and the man who yelled \"What a rush!\"",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1983",
    height_imp="6&#8242;3&#8243;",
    weight_lb="245",
    vitals_tagline="Oooh, what a rush",
    support_note="Legends &middot; Watch &middot; Read",
    sp_items=[
        dict(ic="LOD", title="Legion of Doom", sub="The team page", tag="Read",
             href="/tag-teams/legion-of-doom/"),
        dict(ic="$", title="Road Warriors Merch", sub="Legends gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="WWE", title="Hall of Fame Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/roadwarriors"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2011 &middot; AWA, NWA &amp; WWF tag champion &middot; the Doomsday Device",
    hero_tag="Saint Paul, Minnesota &middot; billed from Chicago &middot; <em>Georgia &middot; AWA &middot; "
             "NWA &middot; All Japan &middot; WWF &middot; New Japan &middot; WCW &middot; 1983&ndash;2003</em>",
    now_label="1957&ndash;2003",
    now_bold="Died October 19, 2003, at 46",
    now_tail=(" &middot; heart attack at his home in Indian Rocks Beach, Florida &middot; inducted into "
              "the WWE Hall of Fame with Animal and Paul Ellering on April 2, 2011"),
    hstats=[
        dict(value="2",    x=True,  label="WWF Tag Titles"),
        dict(value="2",    x=True,  label="IWGP Tag Titles"),
        dict(value="3",    x=False, label="Promotions' Top Tag Belts"),
        dict(value="2011", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From a Twin Cities door to the top rope of the Doomsday Device",
    vlabel="Est. 1983 &middot; Saint Paul, Minnesota",
    mono="H",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Road Warrior Hawk</b> was the half of the most feared tag team of the 1980s who came "
        "off the top rope. Michael Hegstrand and Joe Laurinaitis, Hawk and Animal, were paired by "
        "Ole Anderson in Georgia in 1983, managed by Paul Ellering, and dressed in face paint and "
        "spiked shoulder pads. They won the NWA National tag titles in a tournament that June. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">promotions whose top tag titles they held: the AWA, the NWA and the WWF</span></span>'
        "In the next eight years they took the AWA World Tag Team Championship from The Crusher "
        "and Baron von Raschke on August 25, 1984, the NWA World Tag Team Championship from the "
        "Midnight Express on October 29, 1988, and the WWF title from the Nasty Boys at SummerSlam "
        "on August 26, 1991. No other team held all three in that era.",

        "The finish was the Doomsday Device: Animal held the opponent on his shoulders and Hawk "
        "flew off the top with a clothesline. The noise was Hawk's too. He opened promos with a "
        "long &ldquo;Wellllll!&rdquo; and closed them with &ldquo;Oooooh, what a rush!&rdquo; "
        "Before wrestling he was a bouncer at Gramma B's in the Twin Cities, where Eddie Sharkey "
        "spotted him. He wrestled his first three matches in Vancouver as Crusher Von Haig and "
        "threw up after each one, he said in 2001. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">20 ft</span>'
        '<span class="pull-cap">the scaffold at Starrcade &rsquo;86, November 27, 1986, where they beat the Midnight Express</span></span>'
        "For Jim Crockett Promotions they won the first Crockett Cup on April 19, 1986, beat Bobby "
        "Eaton and Dennis Condrey on the Starrcade scaffold, and were in the first WarGames on "
        "July 4, 1987. In All Japan they took the NWA International tag title from Jumbo Tsuruta "
        "and Genichiro Tenryu and kept it about 15 months.",

        "The WWF billed them as LOD from July 1990. They went after Demolition, beat Power and "
        "Glory in 59 seconds at WrestleMania VII, and lost the belts to Money Inc. on February 7, "
        "1992. Hawk quit after SummerSlam 1992 at Wembley, unhappy with pay, schedule and "
        "treatment. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">IWGP Tag Team Championship reigns as the Hell Raisers with Kensuke Sasaki, 1992 and 1994</span></span>'
        "In New Japan he became Hawk Warrior and teamed with Kensuke Sasaki, the Power Warrior, "
        "as the Hell Raisers. They won the IWGP Tag Team Championship in Osaka on December 14, "
        "1992 and again in Tokyo on January 4, 1994. Five days after the first win he beat Rambo "
        "in Bremen for the CWA World Heavyweight Championship. Hawk and Animal reunited in WCW in "
        "1996 and returned to the WWF on February 24, 1997. They won the tag titles from the "
        "Godwinns that October and lost them to the New Age Outlaws on November 24. A year later "
        "they were LOD 2000, with Sunny and then Droz.",

        "Some figures on Hawk differ by source, and this page picks one and says so. Wikipedia "
        "gives his birth as January 26, 1957; Online World of Wrestling says 1958, and Slam "
        "Wrestling's 2003 obituary gave his age as 45. The page uses 1957. Most sources date his "
        "death October 19, 2003; one lists October 18. The count of NWA National tag reigns in "
        "Georgia is three in one Wikipedia article and four in another. The second WWF title win "
        "was taped October 7, 1997 and aired October 13. The 1998 WWF storyline about his "
        "drinking was built on real drug and alcohol problems; it ended with a staged fall from "
        "the TitanTron on November 16, 1998, and was dropped after both men objected.",

        "He was diagnosed with cardiomyopathy in 2000 and kept working. He and Animal became "
        "born-again Christians around 2001 and worked faith-based shows run by Ted DiBiase and "
        "Nikita Koloff. They had one last WWE night on May 12, 2003, losing a World Tag Team "
        "Championship match on Raw to Kane and Rob Van Dam. Hawk wrestled his final match beside "
        "Animal in Oshawa, Ontario, about two weeks before he died. On October 19, 2003 his wife "
        "Dale found him at their home in Indian Rocks Beach, Florida. He had died of a heart "
        "attack at 46. WWE inducted the Road Warriors and Ellering into its Hall of Fame on April "
        "2, 2011, with Dusty Rhodes giving the speech.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NWA", "AWA", "AJPW", "WWF", "NJPW", "WCW", "IND", "WWE"],
        promo_labels={"NWA": "Georgia &amp; NWA", "AWA": "AWA", "AJPW": "All Japan", "WWF": "WWF",
                      "NJPW": "New Japan", "WCW": "WCW", "IND": "Indies &amp; Europe", "WWE": "WWE"},
        stats=[
            ("2&times;", "WWF Tag titles"),
            ("2&times;", "IWGP Tag titles"),
            ("1&times;", "AWA World Tag"),
            ("1&times;", "NWA World Tag"),
            ("1986",     "Crockett Cup"),
            ("2003",     "Last WWE match"),
        ],
        lead=("Forty documented bouts and title changes from 1983 to 2003, nearly all of them tag "
              "matches with Animal. This is a highlight subset, not a career count, and no career "
              "win&ndash;loss total is published because none was verified. Events with no "
              "opponent or no exact date in an opened source (the 1990 WWF debut, the 1989 Iron "
              "Team tournament, his last match in Oshawa) are in the career timeline instead. "
              "Filter by promotion or match type, tap a column header to sort, and turn spoilers "
              "on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "Singles world reigns"),
            ("2&times;", "WWF Tag Team"),
            ("2&times;", "IWGP Tag Team"),
            ("2011",     "Hall of Fame"),
        ],
        lead=("A tag champion on three continents. Every title below but one was won with a "
              "partner, and most with Animal."),
        rows=[
            dict(ic="T", name="WWF Tag Team Championship", count="2",
                 sub="With Animal &middot; August 26, 1991, SummerSlam street fight over the Nasty Boys, "
                     "165 days, lost to Money Inc. February 7, 1992 &middot; October 7, 1997 (aired October "
                     "13) over the Godwinns, lost to the New Age Outlaws November 24, 1997"),
            dict(ic="NW", name="NWA World Tag Team Championship", count="1",
                 sub="With Animal &middot; October 29, 1988, New Orleans, over the Midnight Express "
                     "&middot; lost April 2, 1989 to the Varsity Club"),
            dict(ic="AW", name="AWA World Tag Team Championship", count="1",
                 sub="With Animal &middot; August 25, 1984 over The Crusher and Baron von Raschke "
                     "&middot; lost September 29, 1985 to Jimmy Garvin and Steve Regal"),
            dict(ic="IW", name="IWGP Tag Team Championship", count="2",
                 sub="With Power Warrior (Kensuke Sasaki) as the Hell Raisers &middot; December 14, "
                     "1992, Osaka, lost to the Jurassic Powers August 5, 1993 &middot; January 4, 1994, "
                     "Tokyo; the end of the second reign is not recorded in the title list used"),
            dict(ic="IN", name="NWA International Tag Team Championship (All Japan)", count="1",
                 sub="With Animal &middot; March 12, 1987 over Jumbo Tsuruta and Genichiro Tenryu "
                     "&middot; about 15 months; lost to Tsuruta and Yoshiaki Yatsu"),
            dict(ic="NT", name="NWA National Tag Team Championship (Georgia)", count="3&ndash;4",
                 sub="With Animal &middot; tournament win June 11, 1983, further reigns January 28 "
                     "and May 20, 1984 &middot; sources split on three or four reigns"),
            dict(ic="6M", name="NWA World Six-Man Tag Team Championship", count="3",
                 sub="With Animal and Dusty Rhodes twice (from May 17, 1986 and July 9, 1988) "
                     "&middot; with Animal and Genichiro Tenryu once, from December 7, 1988"),
            dict(ic="CW", name="CWA World Heavyweight Championship", count="1",
                 sub="December 19, 1992, Bremen, Germany, over Rambo &middot; his singles title"),
            dict(ic="IS", name="IWS World Tag Team Championship", count="1",
                 sub="With Animal &middot; June 22, 2002, Atlantic City, over the Headshrinkers"),
            dict(ic="CC", name="Jim Crockett Sr. Memorial Cup", count="1",
                 sub="April 19, 1986, the first edition, with Animal"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2011 &middot; April 2, 2011, with Animal and Paul Ellering, inducted "
                     "by Dusty Rhodes"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=("Hawk's career is the story of one team: the Legion of Doom. The full team history "
              "lives on its own page; these are the units he worked in."),
        cards=[
            dict(era="Georgia &middot; 1983&ndash;1984",
                 name="Paul Ellering's Legion of Doom",
                 members="Hawk, Animal, The Spoiler, Jake Roberts; managed by Paul Ellering",
                 desc="Ellering's stable in Georgia Championship Wrestling. The name stuck to Hawk "
                      "and Animal. Ellering booked their matches, flights and hotels."),
            dict(era="Georgia, AWA, NWA, All Japan, WWF &middot; 1983&ndash;2003",
                 name="The Road Warriors",
                 members="Hawk and Animal; managed by Paul Ellering, later Sunny",
                 desc="AWA, NWA and WWF tag champions, NWA International champions in All Japan, "
                      "1986 Crockett Cup winners, PWI Tag Team of the Year four times, and No. 1 "
                      "tag team in the 2003 PWI Years."),
            dict(era="New Japan &middot; 1992&ndash;1995",
                 name="The Hell Raisers",
                 members="Hawk Warrior and Power Warrior (Kensuke Sasaki)",
                 desc="Two IWGP Tag Team Championship reigns, beginning December 14, 1992 and "
                      "January 4, 1994. Their entrance theme was Ozzy Osbourne's \"Hellraiser.\""),
            dict(era="WWF &middot; 1998&ndash;1999",
                 name="LOD 2000",
                 members="Hawk, Animal; Sunny, then Droz",
                 desc="New gear and a new manager. They won the WrestleMania XIV tag battle royal "
                      "on March 29, 1998, then added Droz, first called Puke."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Same face paint, five settings.",
        cards=[
            dict(mono="CV", era="Vancouver &middot; 1983", name="Crusher Von Haig",
                 desc="Three matches with the Traveling All-Stars. He went home homesick, then "
                      "filled in as Laurinaitis's partner."),
            dict(mono="RW", era="Georgia, AWA, NWA &middot; 1983&ndash;1990", name="Road Warrior Hawk",
                 desc="The mohawk, the spikes and the rush. Paired with Animal by Ole Anderson and "
                      "managed by Paul Ellering."),
            dict(mono="LOD", era="WWF &middot; 1990&ndash;1992", name="Hawk of LOD",
                 desc="The WWF name for the same team. Demolition feud, SummerSlam 1991 titles, "
                      "Wembley, and a walkout."),
            dict(mono="HW", era="New Japan &middot; 1992&ndash;1995", name="Hawk Warrior",
                 desc="The Hell Raisers with Kensuke Sasaki, two IWGP tag reigns, and singles work "
                      "in Europe and Australia."),
            dict(mono="2K", era="WWF &middot; 1998&ndash;1999", name="LOD 2000",
                 desc="New gear, Sunny, then Droz. The storyline about his drinking was built on "
                      "real problems and dropped."),
            dict(mono="BA", era="2001&ndash;2003", name="The sober veteran",
                 desc="Born-again Christian, clean and sober, still teaming with Animal until weeks "
                      "before his death."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From a Twin Cities door job to the Hall of Fame.",
        rows=[
            dict(year="1976", title="Patrick Henry High School",
                 desc="Graduates in Minneapolis, works odd jobs including butcher, then bounces at "
                      "Gramma B's, where Eddie Sharkey notices him."),
            dict(year="1983", title="Crusher Von Haig, then a Road Warrior",
                 desc="Three matches in Vancouver, then Georgia: Ole Anderson pairs him with "
                      "Animal, and they win the NWA National tag tournament on June 11."),
            dict(year="1984", title="AWA champions",
                 desc="Join Ellering's stable early in the year and take the AWA World tag titles "
                      "from The Crusher and Baron von Raschke on August 25."),
            dict(year="1985", title="Freebirds cost them the AWA belts",
                 desc="Lose to Jimmy Garvin and Steve Regal on September 29. Tokyo Sports names "
                      "them Best Foreigners."),
            dict(year="1986", title="Crockett Cup and the scaffold",
                 desc="Win the first Crockett Cup on April 19, leave the AWA after WrestleRock, and "
                      "beat the Midnight Express in the Starrcade scaffold match on November 27."),
            dict(year="1987", title="All Japan and WarGames",
                 desc="NWA International tag champions on March 12; the first WarGames on July 4; "
                      "a reversed decision against Arn Anderson and Tully Blanchard at Starrcade."),
            dict(year="1988", title="NWA World tag champions",
                 desc="Turn heel, take the titles from Eaton and Lane on October 29, and spike "
                      "Dusty Rhodes's eye on TV on November 26."),
            dict(year="1989", title="Varsity Club and Iron Team",
                 desc="Lose the belts April 2, win the July 23 WarGames in Baltimore, and win the "
                      "Iron Team tournament at Starrcade."),
            dict(year="1990", title="To the WWF",
                 desc="Last WCW pay-per-view May 19; WWF TV debut July 15; Demolition feud and a "
                      "Survivor Series win on November 22."),
            dict(year="1991", title="SummerSlam street fight",
                 desc="Beat Power and Glory in 59 seconds at WrestleMania VII and take the tag "
                      "titles from the Nasty Boys on August 26."),
            dict(year="1992", title="Wembley, then gone",
                 desc="Lose the belts to Money Inc. February 7, beat them at SummerSlam on August "
                      "29, and Hawk quits. In December he wins IWGP tag gold with Sasaki and the "
                      "CWA title in Bremen."),
            dict(year="1993", title="Japan, ECW and WCW",
                 desc="Loses the IWGP belts August 5; works NWA Eastern Championship Wrestling and "
                      "WCW as Dustin Rhodes's mystery partner through Starrcade."),
            dict(year="1994", title="Second IWGP reign",
                 desc="The Hell Raisers win the titles again in Tokyo on January 4."),
            dict(year="1996", title="Road Warriors in WCW",
                 desc="Back with Animal; beat the Steiner Brothers on Nitro March 11; leave after "
                      "about six months over a dispute with Eric Bischoff."),
            dict(year="1997", title="WWF return",
                 desc="Beat the Headbangers on Raw February 24; WrestleMania 13 street fight win; "
                      "tag champions again October 7; lose to the New Age Outlaws November 24."),
            dict(year="1998", title="LOD 2000",
                 desc="Win the WrestleMania XIV battle royal with Sunny; Droz joins; the TitanTron "
                      "angle airs November 16 and is dropped."),
            dict(year="1999", title="Out of the WWF",
                 desc="Last WWF appearance on Raw March 29, challenging Owen Hart and Jeff Jarrett."),
            dict(year="2000", title="Cardiomyopathy",
                 desc="Diagnosed on an Australian tour; he recovers and keeps working."),
            dict(year="2002", title="IWS and TNA",
                 desc="IWS tag champions June 22; a surprise appearance on an NWA-TNA pay-per-view "
                      "December 18."),
            dict(year="2003", title="Last run",
                 desc="Lose to Kane and Rob Van Dam on Raw May 12; last match in Oshawa; dies at "
                      "home on October 19, at 46."),
            dict(year="2011", title="Hall of Fame",
                 desc="Inducted April 2 with Animal and Ellering, the night before WrestleMania "
                      "XXVII, by Dusty Rhodes."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams that had to stand across from them.",
        cards=[
            dict(name="Midnight Express",
                 desc="Beat Eaton and Condrey on the Starrcade '86 scaffold, took the NWA World tag "
                      "titles from Eaton and Lane on October 29, 1988, then teamed with them in the "
                      "1989 WarGames."),
            dict(name="Four Horsemen",
                 desc="The first WarGames, July 4, 1987, with Dusty Rhodes and Nikita Koloff, and a "
                      "reversed decision against Arn Anderson and Tully Blanchard at Starrcade '87. "
                      "PWI Feud of the Year, 1987."),
            dict(name="Demolition",
                 desc="The face-painted champions they hunted in the 1990 WWF. Their SummerSlam "
                      "interference helped the Hart Foundation take the belts, and Demolition never "
                      "won them back."),
            dict(name="Ted DiBiase", slug="ted-dibiase",
                 desc="Money Inc. took the tag titles from them on February 7, 1992. Hawk and Animal "
                      "beat DiBiase and IRS at Wembley that August, and Animal pinned DiBiase."),
            dict(name="The Jurassic Powers",
                 desc="Scott Norton and Hercules Hernandez took the IWGP tag titles from the Hell "
                      "Raisers on August 5, 1993 and lost them back on January 4, 1994."),
            dict(name="New Age Outlaws",
                 desc="Took the WWF tag titles on November 24, 1997, shaved part of Hawk's mohawk on "
                      "Raw, and beat LOD 2000 again at Unforgiven 1998."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Business, Books &amp; Tributes",
        lead="What he built outside the ring, and what was built for him.",
        rows=[
            dict(when="Late 1980s", title="Minneapolis gyms", kind="Business",
                 desc="Co-owned two gyms with Laurinaitis."),
            dict(when="&ndash;1996", title="Zubaz", kind="Business",
                 desc="Helped conceive the workout pants with Laurinaitis, Bob Truax and Dan Stock; "
                      "owned 25% until the company closed in 1996."),
            dict(when="2001&ndash;03", title="Christian wrestling events", kind="Ministry",
                 desc="Appeared with Animal at shows run by Ted DiBiase and Nikita Koloff."),
            dict(when="Nov 2003", title="Road Warrior Hawk Memorial Show", kind="Tribute",
                 desc="Held November 1, 2003. Greg Valentine and Brutus Beefcake beat the Powers of "
                      "Pain in the first Dream Team match in 16 years."),
            dict(when="2005", title="A title win dedicated to him", kind="Tribute",
                 desc="Animal and Heidenreich won the WWE Tag Team titles from MNM in a match "
                      "dedicated to Hawk."),
            dict(when="2014", title="The Road Warriors: Danger, Death and the Rush of Wrestling", kind="Book",
                 desc="By Animal with Andrew Wright. Hawk and Animal were working on it when he died."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("3", "Top tag belts: AWA, NWA, WWF"),
            ("4", "PWI Tag Teams of the Year"),
            ("7", "Halls of fame"),
        ],
        rows=[
            dict(name="AWA, NWA and WWF tag champions",
                 sub="The only team to hold all three in the 1980s and early 1990s, per Wikipedia."),
            dict(name="Won the first Crockett Cup",
                 sub="April 19, 1986, with Animal."),
            dict(name="Starrcade '86 scaffold match",
                 sub="Beat the Midnight Express 20 feet above the ring, November 27, 1986."),
            dict(name="Part of the first WarGames",
                 sub="July 4, 1987, the Omni, Atlanta; rated five stars by Dave Meltzer."),
            dict(name="59 seconds at WrestleMania VII",
                 sub="With Animal over Power and Glory, March 24, 1991."),
            dict(name="Two IWGP tag reigns without Animal",
                 sub="With Kensuke Sasaki as the Hell Raisers, 1992 and 1994."),
            dict(name="PWI and Observer honors",
                 sub="PWI Tag Team of the Year 1983, 1984, 1985, 1988; Observer Rookies of the Year "
                     "1983 and Tag Team of the Year 1984; No. 1 tag team in the 2003 PWI Years; "
                     "No. 25 in the 1995 PWI 500 as a singles wrestler."),
            dict(name="Seven halls of fame",
                 sub="Wrestling Observer (1996), WWE (2011), Professional Wrestling (2011), NWA "
                     "(2012), Quebec (2015), NWA Legends Hall of Heroes (2016), Memphis (2022)."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="The Road Warriors, Hall of Fame profile", href="https://www.wwe.com/superstars/roadwarriors"),
        dict(k="Wikipedia", v="Road Warrior Hawk", href="https://en.wikipedia.org/wiki/Road_Warrior_Hawk"),
        dict(k="Wikipedia", v="The Road Warriors", href="https://en.wikipedia.org/wiki/The_Road_Warriors"),
        dict(k="Slam Wrestling", v="Obituary, October 19, 2003", href="https://slamwrestling.net/legend/hawk/"),
        dict(k="WWE.com", v="History of scaffold matches", href="https://wwe.com/classics/classic-lists/history-scaffold-matches"),
        dict(k="Last Word on Sports", v="What a rush: 15 years later",
             href="https://lastwordonsports.com/prowrestling/2018/10/19/what-a-rush-15-years-ago-road-warrior-hawk-passed-away/"),
        dict(k="wrestling-titles.com", v="IWGP Tag Team title history",
             href="https://mail.wrestling-titles.com/japan/newjapan/iwgp-t.html"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/road-warrior-hawk.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How did Road Warrior Hawk die?",
            a="He died of a heart attack on October 19, 2003, at his home in Indian Rocks Beach, "
              "Florida. He was 46. His wife Dale found him after he lay down to rest. He had been "
              "diagnosed with cardiomyopathy a few years earlier.",
            q_ld="How did Road Warrior Hawk die?",
            a_ld="Road Warrior Hawk, Michael Hegstrand, died of a heart attack on October 19, 2003, "
                 "at his home in Indian Rocks Beach, Florida, at age 46."),
        dict(
            q="What was Road Warrior Hawk's real name?",
            a="Michael James Hegstrand. He was born January 26, 1957, and also wrestled as Crusher "
              "Von Haig and Hawk Warrior.",
            q_ld="What was Road Warrior Hawk's real name?",
            a_ld="Road Warrior Hawk's real name was Michael James Hegstrand. He also wrestled as "
                 "Crusher Von Haig and Hawk Warrior."),
        dict(
            q="Which tag titles did Hawk win with Animal?",
            a="The AWA World Tag Team Championship (1984), the NWA International Tag Team "
              "Championship in All Japan (1987), the NWA World Tag Team Championship (1988), the WWF "
              "Tag Team Championship twice (1991 and 1997), NWA National tag titles in Georgia and "
              "NWA World Six-Man titles.",
            q_ld="Which tag team championships did Road Warrior Hawk win with Animal?",
            a_ld="With Animal, Road Warrior Hawk won the AWA World Tag Team Championship in 1984, "
                 "the NWA International Tag Team Championship in 1987, the NWA World Tag Team "
                 "Championship in 1988, and the WWF Tag Team Championship in 1991 and 1997."),
        dict(
            q="Who were the Hell Raisers?",
            a="Hawk, as Hawk Warrior, and Kensuke Sasaki, as Power Warrior, in New Japan. They won "
              "the IWGP Tag Team Championship on December 14, 1992 in Osaka and again on January 4, "
              "1994 in Tokyo.",
            q_ld="Who were the Hell Raisers in New Japan Pro-Wrestling?",
            a_ld="The Hell Raisers were Road Warrior Hawk, as Hawk Warrior, and Kensuke Sasaki, as "
                 "Power Warrior. They won the IWGP Tag Team Championship twice, on December 14, 1992 "
                 "and January 4, 1994."),
        dict(
            q="What happened in the Starrcade '86 scaffold match?",
            a="On November 27, 1986, Hawk and Animal beat the Midnight Express, Bobby Eaton and "
              "Dennis Condrey, on a scaffold 20 feet above the ring. Afterward Jim Cornette fell to "
              "the ring and suffered a serious knee injury.",
            q_ld="Who won the scaffold match at Starrcade 1986?",
            a_ld="The Road Warriors, Hawk and Animal, beat the Midnight Express, Bobby Eaton and "
                 "Dennis Condrey, in a scaffold match at Starrcade on November 27, 1986."),
        dict(
            q="Why did Hawk leave the WWF in 1992?",
            a="He walked out after SummerSlam 1992 at Wembley Stadium, unhappy with his pay, the road "
              "schedule and his treatment, according to Slam Wrestling. He then worked Japan, Europe "
              "and Australia.",
            q_ld="Why did Road Warrior Hawk leave the WWF in 1992?",
            a_ld="Road Warrior Hawk left the WWF after SummerSlam on August 29, 1992, unhappy with "
                 "his pay, schedule and treatment. He went on to team with Kensuke Sasaki in New "
                 "Japan."),
        dict(
            q="What was LOD 2000?",
            a="The 1998 WWF version of the team, with new gear and Sunny as manager. They won the "
              "WrestleMania XIV tag battle royal on March 29, 1998, and Droz later joined.",
            q_ld="What was LOD 2000?",
            a_ld="LOD 2000 was the 1998 WWF repackage of Road Warrior Hawk and Animal, managed first "
                 "by Sunny. They won the tag team battle royal at WrestleMania XIV on March 29, 1998."),
        dict(
            q="What was the Doomsday Device?",
            a="The team's finisher. Animal lifted the opponent onto his shoulders and Hawk came off "
              "the top rope with a flying clothesline.",
            q_ld="What was the Doomsday Device?",
            a_ld="The Doomsday Device was the Road Warriors' finisher: Animal held the opponent on "
                 "his shoulders while Hawk hit a flying clothesline from the top rope."),
        dict(
            q="When was Road Warrior Hawk inducted into the WWE Hall of Fame?",
            a="On April 2, 2011, with Animal and Paul Ellering, the night before WrestleMania XXVII. "
              "Dusty Rhodes inducted them. Hawk had died in 2003.",
            q_ld="When was Road Warrior Hawk inducted into the WWE Hall of Fame?",
            a_ld="Road Warrior Hawk was inducted into the WWE Hall of Fame posthumously on April 2, "
                 "2011, with Animal and manager Paul Ellering. Dusty Rhodes inducted them."),
        dict(
            q="What was Road Warrior Hawk's catchphrase?",
            a="&ldquo;Oooooh, what a rush!&rdquo; He opened promos with a long &ldquo;Wellllll!&rdquo;",
            q_ld="What was Road Warrior Hawk's catchphrase?",
            a_ld="Road Warrior Hawk's catchphrase was \"Oooooh, what a rush!\""),
        dict(
            q="What was Hawk's last match?",
            a="His last WWE match was May 12, 2003 on Raw, a World Tag Team Championship loss with "
              "Animal to Kane and Rob Van Dam. His final match anywhere was with Animal in Oshawa, "
              "Ontario, about two weeks before his death, a win over Greg Valentine and Buff Bagwell.",
            q_ld="What was Road Warrior Hawk's last match?",
            a_ld="Road Warrior Hawk's last WWE match was on Raw on May 12, 2003, a loss with Animal "
                 "to Kane and Rob Van Dam. His final match was with Animal in Oshawa, Ontario, about "
                 "two weeks before his death in October 2003."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Michael James Hegstrand"),
        dict(label="Born", value="January 26, 1957",
             sub="Saint Paul, Minnesota &middot; one listing says 1958"),
        dict(label="Died", value="October 19, 2003",
             sub="Indian Rocks Beach, Florida &middot; heart attack &middot; age 46"),
        dict(label="Billed from", value="Chicago, Illinois", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="191 cm &middot; as billed"),
        dict(label="Weight", value="245 lb", sub="111 kg &middot; early-career billing"),
        dict(label="Trained by", value="Eddie Sharkey"),
        dict(label="Debut", value="1983", sub="Vancouver, as Crusher Von Haig"),
        dict(label="Partners", value="Animal &middot; Kensuke Sasaki"),
        dict(label="Manager", value="Paul Ellering", sub="later Sunny"),
        dict(label="Finisher", value="Doomsday Device", sub="with Animal"),
        dict(label="Last WWE match", value="May 12, 2003", sub="L with Animal to Kane &amp; Rob Van Dam"),
        dict(label="Hall of Fame", value="Class of 2011", sub="inducted by Dusty Rhodes"),
        dict(label="Also known as", value="Hawk &middot; Hawk Warrior &middot; Crusher Von Haig"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1957-01-26",
    bornplace="Saint Paul, Minnesota, United States",
    nationality="United States",
    height_cm=191,
    weight_kg=111,
    ld=dict(
        alternateName=["Hawk", "Hawk Warrior", "Crusher Von Haig", "Michael Hegstrand",
                       "Mike Hegstrand"],
        award=["WWF Tag Team Championship (2 reigns, with Animal, 1991 and 1997)",
               "NWA World Tag Team Championship (1 reign, with Animal, 1988)",
               "AWA World Tag Team Championship (1 reign, with Animal, 1984)",
               "NWA International Tag Team Championship (1 reign, with Animal, 1987)",
               "IWGP Tag Team Championship (2 reigns, with Kensuke Sasaki, 1992 and 1994)",
               "CWA World Heavyweight Championship (1 reign, 1992)",
               "NWA World Six-Man Tag Team Championship (3 reigns)",
               "Jim Crockett Sr. Memorial Cup (1986, with Animal)",
               "WWE Hall of Fame (Class of 2011)",
               "Wrestling Observer Newsletter Hall of Fame (1996)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "WWE", "National Wrestling Alliance",
                    "American Wrestling Association", "New Japan Pro-Wrestling"],
        description="Road Warrior Hawk (Michael Hegstrand, 1957-2003) was an American professional "
                    "wrestler and, with Animal, half of the Road Warriors, known in the WWF as the "
                    "Legion of Doom. Managed by Paul Ellering, they held the AWA, NWA and WWF tag "
                    "team titles. Hawk also won the IWGP Tag Team Championship twice with Kensuke "
                    "Sasaki as the Hell Raisers. He died of a heart attack on October 19, 2003, and "
                    "was inducted into the WWE Hall of Fame in 2011.",
        sameAs=["https://en.wikipedia.org/wiki/Road_Warrior_Hawk",
                "https://www.wwe.com/superstars/roadwarriors"],
    ),
)
