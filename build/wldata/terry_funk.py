# -*- coding: utf-8 -*-
"""Terry Funk - dossier data.

Compiled November 9, 2026, from data/terry-funk.md (every fact there carries a
URL). New page; no earlier Wrestle Lore profile existed. Memorial page: Terry
Funk died August 23, 2023, at 79, in a hospital in the Phoenix area. WWE
confirmed the death. The page prints no cause: Wikipedia gives complications
from dementia, but ESPN's report and WWE's statement as quoted there give none,
so under the legends rule it stays in the .md with a flag.

Deliberate omissions:
  * No walk-out band. No entrance theme was confirmed in an opened source.
    Wikipedia names only the Morricone track he used at Halloween Havoc 1989.
  * No career win-loss total. None was verified.
  * Undated bouts stay in prose, not the table: the December 9, 1965 debut
    against Sputnik Monroe (result unknown), the January 1993 ECW debut over
    Eddie Gilbert, the October 1993 ECW TV title win, the April 2000 Hardcore
    title win, and the October 2015 retirement match with Jerry Lawler.
  * No social links and no Right Now pulse: he died in 2023.
  * Signature ratings: only the Clash IX I Quit match carries a sourced
    Meltzer grade (five stars). The others show a dash.
  * The linked match page /matches/terry-funk-vs-sabu-born-to-be-wired-1997/
    says Funk won and places the show in Hammonton, NJ. Both are wrong per
    Wikipedia's event page and the ECW title list (Sabu won; ECW Arena,
    Philadelphia). Reported to the caller; that file is not Ross's to edit.
"""

ROWS = [
    # ---- NWA (Amarillo era and the world title)
    dict(result="W", date="1975-12-10", promo="NWA", landmark=True,
         event="NWA house show, Miami Beach", opponent="Jack Brisco",
         stip="Gets the shot when Dory Jr. fails to appear; wins the world title",
         title="NWA World Heavyweight Championship"),
    dict(result="L", date="1977-02-06", promo="NWA", landmark=True,
         event="NWA house show, Toronto", opponent="Harley Race",
         stip="Stopped in a leglock when he does not answer the referee; ends a 424-day reign",
         title="NWA World Heavyweight Championship"),
    # ---- All Japan
    dict(result="W", date="1977-12-15", promo="AJPW", type="tag", landmark=True,
         event="All Japan, Open Tag League", opponent="Abdullah the Butcher & The Sheik",
         stip="With Dory Jr., 14:40; the Funks win the first league (date is the league's close, flagged in the .md)",
         title="Open Tag League"),
    dict(result="W", date="1983-08-31", promo="AJPW", type="tag", landmark=True,
         event="All Japan, Kuramae Kokugikan", opponent="Stan Hansen & Terry Gordy",
         stip="With Dory Jr.; his first retirement match", title=""),
    # ---- WWF, first run
    dict(result="W", date="1986-04-07", promo="WWF", type="tag",
         event="WrestleMania 2, Los Angeles", opponent="Junkyard Dog & Tito Santana",
         stip="With Hoss Funk, Jimmy Hart's megaphone as the weapon", title=""),
    # ---- WCW / NWA 1989
    dict(result="L", date="1989-11-15", promo="NWA", landmark=True,
         event="Clash of the Champions IX, Troy", opponent="Ric Flair",
         stip="I Quit match; says it in the figure four; Meltzer five stars", title=""),
    # ---- ECW and the indies
    dict(result="L", date="1993-10-30", promo="IND",
         event="NWA Bensalem Bash", opponent="Ted DiBiase",
         stip="Countout; DiBiase's last singles match, against his old trainer", title=""),
    dict(result="W", date="1993-12-26", promo="ECW", landmark=True,
         event="Holiday Hell, Philadelphia", opponent="Sabu",
         stip="Shane Douglas attacks Sabu; first ECW title reign", title="ECW Heavyweight Championship"),
    dict(result="L", date="1994-03-26", promo="ECW",
         event="Ultimate Jeopardy, Devon, PA", opponent="Shane Douglas",
         stip="Plastic bag and piledriver; ends a 90-day reign", title="ECW Heavyweight Championship"),
    dict(result="L", date="1997-01-19", promo="WWF", type="tag",
         event="Royal Rumble, San Antonio", opponent="The 1997 Royal Rumble field",
         stip="Entrant No. 24, lasts 15:18", title=""),
    dict(result="W", date="1997-04-13", promo="ECW",
         event="Barely Legal, Philadelphia", opponent="The Sandman & Stevie Richards",
         stip="Three-way dance for the title shot, 19:10", title=""),
    dict(result="W", date="1997-04-13", promo="ECW", landmark=True,
         event="Barely Legal, Philadelphia", opponent="Raven",
         stip="Main event of ECW's first pay-per-view, 7:20, after Tommy Dreamer's DDT",
         title="ECW World Heavyweight Championship"),
    dict(result="L", date="1997-08-09", promo="ECW", landmark=True,
         event="Born to Be Wired, Philadelphia", opponent="Sabu",
         stip="Barbed wire in place of the ropes, 20:38; Sabu takes the title",
         title="ECW World Heavyweight Championship"),
    dict(result="L", date="1997-08-17", promo="ECW",
         event="Hardcore Heaven, Fort Lauderdale", opponent="Shane Douglas",
         stip="Three-way elimination won by Douglas, who leaves champion; Funk's last ECW match",
         title="ECW World Heavyweight Championship"),
    # ---- WWF, Chainsaw Charlie
    dict(result="W", date="1998-03-29", promo="WWF", type="tag", landmark=True,
         event="WrestleMania XIV, Boston", opponent="New Age Outlaws",
         stip="Dumpster match with Cactus Jack, 10:01; forklift finish",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1998-03-30", promo="WWF", type="tag",
         event="Raw", opponent="New Age Outlaws",
         stip="Cage match for the vacated titles after the wrong-dumpster ruling; DX Army helps",
         title="WWF Tag Team Championship (vacant)"),
    # ---- WCW 2000-01
    dict(result="L", date="2000-01-16", promo="WCW",
         event="Souled Out", opponent="Kevin Nash",
         stip="Hardcore match; Nash takes the commissioner's job", title=""),
    dict(result="W", date="2000-12-17", promo="WCW", landmark=True,
         event="Starrcade, Washington, D.C.", opponent="Crowbar",
         stip="Wins the title for a record third reign", title="WCW Hardcore Championship"),
    dict(result="L", date="2001-01-14", promo="WCW",
         event="Sin, Indianapolis", opponent="Meng",
         stip="His final WCW appearance", title="WCW Hardcore Championship"),
    # ---- WWE 2006
    dict(result="L", date="2006-06-11", promo="WWE", type="tag",
         event="ECW One Night Stand, New York", opponent="Edge, Mick Foley & Lita",
         stip="With Tommy Dreamer and Beulah McGillicutty", title=""),
    # ---- Last years
    dict(result="D", date="2013-10-27", promo="AJPW", type="tag",
         event="All Japan", opponent="Masanobu Fuchi & Osamu Nishimura",
         stip="With Dory Jr., 20-minute draw; his last All Japan match", title=""),
    dict(result="W", date="2017-09-22", promo="IND", type="tag", landmark=True,
         event="Big Time Wrestling, Raleigh", opponent="Doug Gilbert, Jerry Lawler & Brian Christopher",
         stip="With the Rock 'n' Roll Express, by DQ; his last match", title=""),
]

DATA = dict(
    slug="terry-funk",
    name="Terry Funk",
    realname="Terrance Dee Funk",
    epithet="Terrible Terry",
    hook="Record, Titles & the Long Goodbye",
    art="terry-funk",

    meta_desc=("Terry Funk: NWA World Heavyweight Champion 1975-1977, the Funks of Amarillo, All "
               "Japan tag league winner, the 1989 I Quit match with Ric Flair, two-time ECW World "
               "champion, Chainsaw Charlie, WWE Hall of Fame 2009. Full sourced record and career."),
    og_desc=("From Amarillo to the NWA world title, the Abdullah and Sheik wars in Japan, the Flair "
             "I Quit match, Barely Legal, the barbed wire with Sabu and the WrestleMania XIV "
             "dumpster, all sourced."),
    tw_desc="Terry Funk: world champion in 1975, ECW champion at 52, and 52 years between his debut and his last match.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1965",
    height_imp="6&#8242;1&#8243;",
    weight_lb="247",
    world_titles="3",
    vitals_tagline="Japan number one, forever and ever",
    support_note="Legends &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="Hall of Fame Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/terry-funk"),
        dict(ic="ECW", title="ECW on Wrestle Lore", sub="The promotion he put on the map",
             tag="Read", href="/promotions/ecw/"),
        dict(ic="NWA", title="NWA on Wrestle Lore", sub="Where the world title lived",
             tag="Read", href="/promotions/nwa/"),
        dict(ic="BW", title="Born to Be Wired", sub="Match page", tag="Watch",
             href="/matches/terry-funk-vs-sabu-born-to-be-wired-1997/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="NWA World Champion 1975 &middot; ECW World Champion &times;2 &middot; Hall of Fame 2009",
    hero_tag="Hammond, Indiana &middot; billed from Amarillo, Texas &middot; <em>NWA &middot; All Japan "
             "&middot; WWF &middot; WCW &middot; ECW &middot; 1965&ndash;2017 in the ring</em>",
    now_label="1944&ndash;2023",
    now_bold="Died August 23, 2023, at 79",
    now_tail=(" &middot; in a hospital in the Phoenix area &middot; WWE Hall of Fame, 2009, with his "
              "brother Dory Funk Jr. &middot; 52 years from his first match to his last"),
    hstats=[
        dict(value="1",    x=True,  label="NWA World Title"),
        dict(value="424",  x=False, label="Day NWA Reign"),
        dict(value="2",    x=True,  label="ECW World Titles"),
        dict(value="2009", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From the Amarillo territory to barbed wire at 53",
    vlabel="Est. 1965 &middot; Amarillo, Texas",
    mono="TF",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Terry Funk</b> was the NWA World Heavyweight Champion in the 1970s and the ECW World "
        "Heavyweight Champion in the 1990s, and he was the main event in both places. He won the "
        "NWA title from Jack Brisco in Miami Beach on December 10, 1975, after his brother Dory "
        "Funk Jr. failed to show for the title shot. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">424</span>'
        '<span class="pull-cap">days as NWA World Heavyweight Champion, December 10, 1975 to February 6, 1977</span></span>'
        "He defended it in North America, Australia, Japan and Singapore for 424 days and lost it "
        "to Harley Race in Toronto on February 6, 1977. PWI named him Wrestler of the Year for "
        "1976. Twenty years later, at 52, he pinned Raven at Barely Legal for the ECW title.",

        "He was born Terrance Dee Funk in Hammond, Indiana, on June 30, 1944, and grew up in the "
        "wrestling business. His father, Dory Funk, wrestled and ran Western States Sports in "
        "Amarillo, and trained him. Terry debuted there on December 9, 1965, against Sputnik "
        "Monroe. Dory Jr. held the NWA title from 1969 to 1973. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">All Japan tag league wins with Dory Funk Jr.: 1977, 1979 and 1982</span></span>'
        "In Japan the brothers were stars. They won All Japan's first Open Tag League in December "
        "1977, then again in 1979 and 1982, and fought a long war with Abdullah the Butcher and The "
        "Sheik. Terry retired in Tokyo on August 31, 1983, beside Dory, and shouted &ldquo;Japan "
        "number one! Forever and ever!&rdquo; It was the first of many retirements.",

        "He kept coming back. In the WWF in 1985 he was &ldquo;Terrible&rdquo; Terry Funk, managed "
        "by Jimmy Hart, chasing Hulk Hogan with a branding iron, and he said 1985 was the best-paid "
        "year of his life. In 1989 he piledrove Ric Flair through a ringside table after "
        "WrestleWar, and their feud ended in the I Quit match at Clash of the Champions IX on "
        "November 15. Funk lost it in the figure four, and Dave Meltzer gave it five stars. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">&#9733;5</span>'
        '<span class="pull-cap">Meltzer&rsquo;s grade for the I Quit match with Ric Flair, Clash of the Champions IX</span></span>'
        "In ECW he won the title twice, mentored the locker room, and headlined November to "
        "Remember three times. Then he put on a mask as Chainsaw Charlie and won the WWF Tag Team "
        "Championship with Cactus Jack at WrestleMania XIV by dropping the New Age Outlaws into a "
        "dumpster with a forklift.",

        "One result gets told backward, including on some pages of this site. Funk did not win the "
        "barbed-wire match at Born to Be Wired. Sabu did. On August 9, 1997, at the ECW Arena in "
        "Philadelphia, the ropes were replaced with barbed wire. Sabu tore his bicep open, taped it "
        "and kept going, and pinned Funk after a leg drop with wire wrapped around his leg, at "
        "20:38. The win made Sabu ECW World Heavyweight Champion and ended Funk's second reign "
        "after 118 days. Both men were so tangled that the crew cut them out with wire cutters, "
        "and Paul Heyman never booked another barbed-wire match in ECW.",

        "He wrestled for WCW as commissioner and three-time Hardcore champion in 2000, for ROH and "
        "MLW in the early 2000s, and against Mick Foley at ECW One Night Stand in 2006. He "
        "acted in Road House, Over the Top and Paradise Alley, where he also coordinated stunts. "
        "WWE inducted him and Dory Jr. into its Hall of Fame in 2009, presented by their friend "
        "Dusty Rhodes. His last match was a six-man tag in Raleigh on September 22, 2017. He died "
        "on August 23, 2023, at 79. Flair said he never met a man who worked harder. Foley called "
        "him the greatest wrestler he ever saw.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NWA", "AJPW", "WWF", "ECW", "WCW", "IND", "WWE"],
        promo_labels={"NWA": "NWA", "AJPW": "All Japan", "WWF": "WWF", "ECW": "ECW",
                      "WCW": "WCW", "IND": "Indies", "WWE": "WWE"},
        stats=[
            ("424",      "Day NWA reign"),
            ("2&times;", "ECW World titles"),
            ("3&times;", "Tag league wins"),
            ("&#9733;5", "I Quit match"),
            ("1965",     "Debut"),
            ("2017",     "Last match"),
        ],
        lead=("Twenty-two documented bouts from 1975 to 2017, a highlight set and not a career "
              "count. No career win&ndash;loss total is published because none was verified. "
              "Undated matches, like the 1965 debut and the 2015 retirement match with Jerry "
              "Lawler, are in the prose instead. Filter by promotion or match type, tap a column "
              "header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature=[
        dict(rating="&mdash;", event="Miami Beach 1975", opponent="Jack Brisco",
             stip="NWA World title. The win that made him champion"),
        dict(rating="&mdash;", event="Open Tag League 1977", opponent="Abdullah the Butcher & The Sheik",
             stip="With Dory Jr. The feud that made the Funks in Japan"),
        dict(rating="5.0", event="Clash of the Champions IX", opponent="Ric Flair",
             stip="I Quit match. Meltzer five stars"),
        dict(rating="&mdash;", event="Barely Legal 1997", opponent="Raven",
             stip="ECW World title, at 52, on ECW's first pay-per-view"),
        dict(rating="&mdash;", event="Born to Be Wired 1997", opponent="Sabu",
             stip="Barbed-wire ropes. Sabu took the title",
             url="/matches/terry-funk-vs-sabu-born-to-be-wired-1997/"),
        dict(rating="&mdash;", event="WrestleMania XIV", opponent="New Age Outlaws",
             stip="Dumpster match with Cactus Jack. WWF tag titles"),
    ],
    signature_lead=("The nights the legend rests on. Only the I Quit match carries a sourced "
                    "Meltzer grade; the rest show a dash rather than an invented number."),
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "NWA World"),
            ("2&times;", "ECW World"),
            ("3&times;", "WCW Hardcore"),
            ("2009",     "Hall of Fame"),
        ],
        lead=("A world champion in two different decades and two very different promotions. "
              "Wikipedia also credits him with twelve Western States titles and a long list of "
              "regional belts with Dory Jr., summarized at the bottom."),
        rows=[
            dict(ic="NWA", name="NWA World Heavyweight Championship", count="1",
                 sub="Won December 10, 1975, Miami Beach, from Jack Brisco &middot; <b>424 days</b> "
                     "&middot; lost February 6, 1977, Toronto, to Harley Race"),
            dict(ic="ECW", name="ECW World Heavyweight Championship", count="2",
                 sub="December 26, 1993, Holiday Hell, from Sabu; lost March 26, 1994 to Shane Douglas "
                     "(90 days) &middot; April 13, 1997, Barely Legal, from Raven; lost August 9, 1997 "
                     "to Sabu at Born to Be Wired (118 days) &middot; named Lifetime ECW champion in "
                     "September 1997, an honor and not a reign"),
            dict(ic="TV", name="ECW Television Championship", count="1",
                 sub="October 1993, NWA Bloodfest, cage match over Jimmy Snuka &middot; lost November "
                     "1993 at November to Remember"),
            dict(ic="T", name="WWF Tag Team Championship", count="1",
                 sub="With Cactus Jack &middot; March 29, 1998, WrestleMania XIV, dumpster match over the "
                     "New Age Outlaws &middot; held up and vacated; the Outlaws won the cage rematch on "
                     "Raw the next night"),
            dict(ic="HC", name="WCW Hardcore Championship", count="3",
                 sub="April 2000, Spring Stampede, vacant title over Norman Smiley &middot; lost to "
                     "Shane Douglas and regained days later; lost to Eric Bischoff June 2000 &middot; "
                     "December 17, 2000, Starrcade, over Crowbar; lost to Meng at Sin, January 14, 2001"),
            dict(ic="US", name="WCW United States Heavyweight Championship", count="1",
                 sub="September 2000, from Lance Storm at an Amarillo house show; lost back the next day"),
            dict(ic="IT", name="NWA International Tag Team Championship", count="3",
                 sub="With Dory Funk Jr. in Japan &middot; first won December 1971"),
            dict(ic="WS", name="NWA Western States Heavyweight Championship", count="12",
                 sub="The home-territory title in Amarillo"),
            dict(ic="TL", name="All Japan tag league", count="3",
                 sub="With Dory Funk Jr. &middot; 1977 Open Tag League (14 points), 1979 (11), 1982 (9)"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2009, with Dory Funk Jr., inducted by Dusty Rhodes &middot; also NWA "
                     "(2009), Hardcore (2005), Wrestling Observer (1996) and International Professional "
                     "Wrestling (2021) halls of fame"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="The family first, and later anyone crazy enough to stand next to him.",
        cards=[
            dict(era="Amarillo &middot; Japan &middot; 1965&ndash;1990",
                 name="The Funk Brothers",
                 members="Terry Funk, Dory Funk Jr.; Dory Funk Sr. as promoter",
                 desc="Three NWA International tag title reigns in Japan, three All Japan tag league "
                      "wins, and the long war with Abdullah the Butcher and The Sheik. The family "
                      "sold the Amarillo territory in 1980 for $20,000."),
            dict(era="WWF &middot; 1985&ndash;1986",
                 name="The Funks with Jimmy Hart",
                 members="Terry Funk, Hoss Funk (Dory Jr.), Jimmy Jack Funk; managed by Jimmy Hart",
                 desc="Beat Junkyard Dog and Tito Santana at WrestleMania 2 with Hart's megaphone. "
                      "Terry left in May 1986, citing the schedule."),
            dict(era="WWF &middot; 1998",
                 name="Cactus Jack & Chainsaw Charlie",
                 members="Mick Foley as Cactus Jack, Terry Funk as Chainsaw Charlie",
                 desc="Won the WWF Tag Team Championship from the New Age Outlaws in the WrestleMania "
                      "XIV dumpster match. The result was held up and the Outlaws won the vacant titles "
                      "back in a cage the next night."),
            dict(era="WCW &middot; 2000",
                 name="The Old Age Outlaws",
                 members="Terry Funk, Arn Anderson, Larry Zbyszko, Paul Orndorff",
                 desc="A veterans' unit from his WCW commissioner year, the same year he held the "
                      "Hardcore title three times."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Same man, many masks. The retirements are a persona of their own.",
        cards=[
            dict(mono="TF", era="NWA &middot; 1965&ndash;1977", name="The Amarillo champion",
                 desc="Dory Funk's son, trained at home, NWA World champion at 31. PWI Wrestler of "
                      "the Year for 1976."),
            dict(mono="JP", era="All Japan &middot; 1972&ndash;1983", name="Japan's Funk",
                 desc="Dory Jr.'s partner, the Abdullah and Sheik wars, and a Tokyo Sports "
                      "Popularity Award in 1979. Retired in tears in 1983, then came back."),
            dict(mono="TT", era="WWF &middot; 1985&ndash;1986", name="\"Terrible\" Terry Funk",
                 desc="The branding-iron heel managed by Jimmy Hart, chasing Hulk Hogan."),
            dict(mono="IQ", era="WCW &middot; 1989", name="Flair's tormentor",
                 desc="Observer Feud of the Year, Best Brawler, Best Heel, Best on Interviews and "
                      "Hardest Worker, all in 1989."),
            dict(mono="EX", era="ECW &middot; 1993&ndash;1997", name="The hardcore elder",
                 desc="Two ECW world titles, three November to Remember headliners, and the "
                      "veteran Heyman thanked for putting ECW on the map."),
            dict(mono="CC", era="WWF &middot; 1997&ndash;1998", name="Chainsaw Charlie",
                 desc="Debuted masked on Raw on December 29, 1997. Tag champion with Cactus Jack at "
                      "WrestleMania XIV."),
            dict(mono="WC", era="WCW &middot; 2000&ndash;2001", name="The commissioner",
                 desc="WCW Commissioner from January 2000 and a three-time Hardcore champion. Other "
                      "names on his record: Black Baron and Dr Knows-it-All."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Fifty-two years, five retirements, one last match.",
        rows=[
            dict(year="1965", title="Debut in Amarillo",
                 desc="Faces Sputnik Monroe on December 9 for his father's Western States Sports."),
            dict(year="1971", title="Tag champions in Japan",
                 desc="Wins the NWA International Tag Team Championship with Dory Jr. in December, "
                      "the first of three reigns."),
            dict(year="1975", title="NWA World champion",
                 desc="Beats Jack Brisco in Miami Beach on December 10."),
            dict(year="1977", title="Loses to Race, wins in Japan",
                 desc="Harley Race takes the title in Toronto on February 6. In December the Funks "
                      "win All Japan's first Open Tag League."),
            dict(year="1980", title="The territory is sold",
                 desc="The brothers sell Western States Sports to Blackjack Mulligan and Dick Murdoch "
                      "for $20,000."),
            dict(year="1983", title="The first retirement",
                 desc="Beats Stan Hansen and Terry Gordy with Dory Jr. in Tokyo on August 31 and says "
                      "goodbye. He is back within two years."),
            dict(year="1985", title="\"Terrible\" Terry in the WWF",
                 desc="Debuts in June with Jimmy Hart and challenges Hulk Hogan. He leaves in May 1986, "
                      "after WrestleMania 2."),
            dict(year="1989", title="The Flair feud",
                 desc="Piledrives Ric Flair after WrestleWar on May 7 and loses the I Quit match at "
                      "Clash IX on November 15."),
            dict(year="1993", title="ECW",
                 desc="Debuts in January over Eddie Gilbert, wins the TV title in October and the "
                      "heavyweight title from Sabu on December 26. Starts working FMW death matches "
                      "in Japan."),
            dict(year="1997", title="Barely Legal and the barbed wire",
                 desc="Royal Rumble entrant 24 in January. ECW World champion at Barely Legal on April "
                      "13; loses the title to Sabu in the barbed-wire match on August 9. Chainsaw "
                      "Charlie debuts on Raw on December 29."),
            dict(year="1998", title="WrestleMania XIV",
                 desc="Tag champion with Cactus Jack on March 29. Leaves the WWF in August."),
            dict(year="2000", title="WCW commissioner",
                 desc="Loses the job to Kevin Nash at Souled Out, wins the Hardcore title three times, "
                      "and holds the US title for a day in September."),
            dict(year="2006", title="One Night Stand",
                 desc="Feuds with Mick Foley and loses a six-person match to Edge, Foley and Lita on "
                      "June 11."),
            dict(year="2009", title="Hall of Fame",
                 desc="Inducted with Dory Jr. by Dusty Rhodes."),
            dict(year="2013", title="Foley, then the last All Japan match",
                 desc="Inducts Mick Foley into the Hall of Fame in April and draws with Dory Jr. against "
                      "Fuchi and Nishimura on October 27."),
            dict(year="2015", title="Another retirement match",
                 desc="Loses to Jerry Lawler by disqualification in October. He announces retirement "
                      "again in September 2016."),
            dict(year="2017", title="The last match",
                 desc="Teams with the Rock 'n' Roll Express in Raleigh on September 22 and wins by DQ."),
            dict(year="2023", title="Dies at 79",
                 desc="Dies on August 23 in a hospital in the Phoenix area. WWE confirms the news."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="He made his opponents look like the most dangerous men alive.",
        cards=[
            dict(name="Ric Flair", slug="ric-flair",
                 desc="Funk piledrove him through a ringside table after WrestleWar 1989, and the feud "
                      "ended in the I Quit match at Clash IX on November 15, 1989. Funk said the words "
                      "in the figure four. Both the Observer and PWI named it Feud of the Year."),
            dict(name="Abdullah the Butcher & The Sheik",
                 desc="The Funks' great enemies in All Japan's tag leagues. The Funks beat them in 1977 "
                      "and 1979 and lost to them once, in 1978, at 12:29."),
            dict(name="Sabu",
                 desc="Funk took the ECW title from him at Holiday Hell 1993. Sabu took it back from "
                      "Funk in the barbed-wire match at Born to Be Wired on August 9, 1997."),
            dict(name="Mick Foley", slug="mick-foley",
                 desc="Partner as Cactus Jack and Chainsaw Charlie in 1998, opponent at ECW One Night "
                      "Stand in 2006, and the man Funk inducted into the Hall of Fame in 2013. Foley "
                      "called him the greatest wrestler he ever saw."),
            dict(name="Harley Race",
                 desc="Took the NWA title from Funk in Toronto on February 6, 1977, after Funk stopped "
                      "answering the referee in a leglock. Race had also ended Dory Jr.'s reign in 1973."),
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="The champion Terrible Terry chased in 1985. Hogan won their televised bout on "
                      "Saturday Night's Main Event IV."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Film, Books &amp; Music",
        lead="Hollywood stunt work, a cult documentary and three country albums.",
        rows=[
            dict(when="1978", title="Paradise Alley", kind="Film",
                 desc="Played Frankie \"The Thumper\" and coordinated the stunts."),
            dict(when="1983&ndash;84", title="Texas Bronco and Great Texan", kind="Album",
                 desc="Two albums. A third, Tougher Than Shoe Leather, followed in 2018."),
            dict(when="1985", title="Wildside", kind="TV",
                 desc="Recurring role as Prometheus Jones across six episodes."),
            dict(when="1987", title="Over the Top", kind="Film",
                 desc="Played Ruker. He also did stunt work on Rocky III and choreographed the closing "
                      "street fight in Rocky V."),
            dict(when="1989", title="Road House", kind="Film",
                 desc="Played Morgan opposite Patrick Swayze."),
            dict(when="1999", title="Beyond the Mat", kind="Film",
                 desc="The documentary that filmed Heyman's Barely Legal speech thanking him."),
            dict(when="2005", title="Terry Funk: More Than Just Hardcore", kind="Book",
                 desc="His autobiography. Sources give 2005 and 2012 for the date."),
            dict(when="2021&ndash;22", title="Dark Side of the Ring and a comic", kind="TV &middot; Comic",
                 desc="Appeared on Dark Side of the Ring in 2021; a self-titled comic book came out in "
                      "2022."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("52",  "Years, debut to last match"),
            ("424", "Day NWA reign"),
            ("5",   "Observer awards in 1989"),
        ],
        rows=[
            dict(name="World champion 22 years apart",
                 sub="NWA World Heavyweight Champion from December 10, 1975, and ECW World Heavyweight "
                     "Champion on April 13, 1997, at 52."),
            dict(name="A 424-day NWA reign",
                 sub="December 10, 1975 to February 6, 1977, with defenses in North America, Australia, "
                     "Japan and Singapore."),
            dict(name="Five-star I Quit match",
                 sub="Dave Meltzer's grade for the Clash of the Champions IX match with Ric Flair, "
                     "November 15, 1989."),
            dict(name="Five Wrestling Observer awards in one year",
                 sub="1989: Feud of the Year, Best Brawler, Best Heel, Best on Interviews and Hardest "
                     "Worker."),
            dict(name="Three All Japan tag league wins",
                 sub="With Dory Funk Jr.: the first Open Tag League in 1977, then 1979 and 1982."),
            dict(name="Record third WCW Hardcore reign",
                 sub="Won at Starrcade on December 17, 2000, over Crowbar."),
            dict(name="Main event of ECW's first pay-per-view",
                 sub="Barely Legal, April 13, 1997: won a three-way, then pinned Raven for the title "
                     "the same night."),
            dict(name="PWI Wrestler of the Year, 1976",
                 sub="Plus PWI Most Inspirational in 1997 and the Stanley Weston Award in 2021."),
            dict(name="Ten halls of fame",
                 sub="Among them WWE (2009), NWA (2009), Hardcore (2005), Wrestling Observer (1996) and "
                     "International Professional Wrestling (2021)."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Wikipedia's "
                  "championship list includes many regional titles that are summarized, not "
                  "counted, here."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Hall of Fame profile", href="https://www.wwe.com/superstars/terry-funk"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Terry_Funk"),
        dict(k="ESPN", v="Obituary, August 23, 2023", href="https://www.espn.com/wwe/story/_/id/38246746"),
        dict(k="Wikipedia", v="NWA World Heavyweight Champions",
             href="https://en.wikipedia.org/wiki/List_of_NWA_World_Heavyweight_Champions"),
        dict(k="Wikipedia", v="ECW Barely Legal", href="https://en.wikipedia.org/wiki/ECW_Barely_Legal"),
        dict(k="Wikipedia", v="Born to Be Wired", href="https://en.wikipedia.org/wiki/Born_to_Be_Wired"),
        dict(k="Wikipedia", v="Clash of the Champions IX",
             href="https://en.wikipedia.org/wiki/Clash_of_the_Champions_IX:_New_York_Knockout"),
        dict(k="Wrestle Lore", v="Born to Be Wired match page",
             href="/matches/terry-funk-vs-sabu-born-to-be-wired-1997/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/terry-funk.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="When did Terry Funk die?",
            a="He died on August 23, 2023, at 79, in a hospital in the Phoenix area. WWE confirmed "
              "his death that day.",
            q_ld="When did Terry Funk die?",
            a_ld="Terry Funk died on August 23, 2023, at the age of 79, in a hospital in the Phoenix "
                 "area of Arizona. WWE confirmed his death the same day."),
        dict(
            q="Did Terry Funk win the barbed-wire match against Sabu?",
            a="No. Sabu won it at Born to Be Wired on August 9, 1997, at the ECW Arena in "
              "Philadelphia, pinning Funk at 20:38 and taking his ECW World Heavyweight Championship. "
              "Sabu tore his bicep on the wire and taped it to keep going.",
            q_ld="Did Terry Funk beat Sabu in their barbed wire match?",
            a_ld="No. Sabu defeated Terry Funk in a barbed wire match at ECW Born to Be Wired on "
                 "August 9, 1997, in Philadelphia, winning the ECW World Heavyweight Championship. "
                 "The match lasted 20:38."),
        dict(
            q="When was Terry Funk NWA World Heavyweight Champion?",
            a="From December 10, 1975, when he beat Jack Brisco in Miami Beach, to February 6, 1977, "
              "when he lost to Harley Race in Toronto. That is 424 days.",
            q_ld="When was Terry Funk NWA World Heavyweight Champion?",
            a_ld="Terry Funk held the NWA World Heavyweight Championship for 424 days, from December "
                 "10, 1975, when he defeated Jack Brisco in Miami Beach, Florida, to February 6, 1977, "
                 "when he lost to Harley Race in Toronto."),
        dict(
            q="How many times was Terry Funk ECW World Champion?",
            a="Twice. He beat Sabu at Holiday Hell on December 26, 1993, and Raven at Barely Legal on "
              "April 13, 1997. He was also named Lifetime ECW champion in September 1997, an honor "
              "rather than a reign.",
            q_ld="How many times was Terry Funk ECW World Heavyweight Champion?",
            a_ld="Terry Funk was ECW World Heavyweight Champion twice: from December 26, 1993 to March "
                 "26, 1994, and from April 13, 1997, when he beat Raven at Barely Legal, to August 9, "
                 "1997, when he lost to Sabu."),
        dict(
            q="What happened in the I Quit match with Ric Flair?",
            a="At Clash of the Champions IX in Troy, New York, on November 15, 1989, Flair trapped "
              "Funk in the figure four until he said &ldquo;Yes, I quit!&rdquo; Dave Meltzer gave it "
              "five stars. Gary Hart and The Great Muta attacked afterward.",
            q_ld="Who won the Terry Funk vs Ric Flair I Quit match?",
            a_ld="Ric Flair won the I Quit match against Terry Funk at Clash of the Champions IX on "
                 "November 15, 1989, in Troy, New York, making Funk quit in the figure four leglock. "
                 "Dave Meltzer rated it five stars."),
        dict(
            q="Who was Chainsaw Charlie?",
            a="Terry Funk under a mask in the WWF, debuting on Raw on December 29, 1997. With Cactus "
              "Jack he won the WWF Tag Team Championship from the New Age Outlaws in a dumpster match "
              "at WrestleMania XIV on March 29, 1998.",
            q_ld="Who was Chainsaw Charlie in the WWF?",
            a_ld="Chainsaw Charlie was Terry Funk's masked WWF character, introduced on Raw on December "
                 "29, 1997. He and Cactus Jack won the WWF Tag Team Championship at WrestleMania XIV on "
                 "March 29, 1998."),
        dict(
            q="Why did the WrestleMania XIV tag title win not stand?",
            a="The result was held up because the wrong dumpster was used. The titles were vacated and "
              "the New Age Outlaws won them back in a cage match on Raw the next night, with help "
              "from the DX Army.",
            q_ld="Why were Cactus Jack and Chainsaw Charlie stripped of the WWF tag titles?",
            a_ld="After Cactus Jack and Chainsaw Charlie beat the New Age Outlaws at WrestleMania XIV, "
                 "the result was held up because the wrong dumpster had been used. The titles were "
                 "vacated, and the New Age Outlaws won them back in a steel cage match the next night."),
        dict(
            q="How many times did Terry Funk retire?",
            a="The first was in All Japan on August 31, 1983. He said he was retiring again in January "
              "2013, had a retirement match with Jerry Lawler in October 2015, and announced it once "
              "more in September 2016. His actual last match was on September 22, 2017, in Raleigh.",
            q_ld="When was Terry Funk's last match?",
            a_ld="Terry Funk's last match was on September 22, 2017, for Big Time Wrestling in Raleigh, "
                 "North Carolina, where he teamed with the Rock 'n' Roll Express to beat Doug Gilbert, "
                 "Jerry Lawler and Brian Christopher by disqualification. He first retired in 1983."),
        dict(
            q="When was Terry Funk inducted into the WWE Hall of Fame?",
            a="In 2009, together with his brother Dory Funk Jr. Their friend Dusty Rhodes inducted "
              "them.",
            q_ld="When was Terry Funk inducted into the WWE Hall of Fame?",
            a_ld="Terry Funk was inducted into the WWE Hall of Fame in 2009 alongside his brother Dory "
                 "Funk Jr. They were inducted by Dusty Rhodes."),
        dict(
            q="Was Terry Funk in Road House?",
            a="Yes. He played Morgan in Road House (1989). He also appeared in Paradise Alley (1978), "
              "where he coordinated stunts, and Over the Top (1987).",
            q_ld="What movies was Terry Funk in?",
            a_ld="Terry Funk appeared in Paradise Alley (1978), Over the Top (1987), Road House (1989), "
                 "the documentary Beyond the Mat (1999) and The Ringer (2005), among others."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Terrance Dee Funk"),
        dict(label="Born", value="June 30, 1944", sub="Hammond, Indiana"),
        dict(label="Died", value="August 23, 2023",
             sub="Phoenix area, Arizona &middot; age 79 &middot; confirmed by WWE"),
        dict(label="Billed from", value="Amarillo, Texas"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed per Wikipedia"),
        dict(label="Weight", value="247 lb", sub="112 kg, as billed per Wikipedia"),
        dict(label="Trained by", value="Dory Funk", sub="his father"),
        dict(label="Debut", value="December 9, 1965", sub="vs Sputnik Monroe, Amarillo"),
        dict(label="Last match", value="September 22, 2017",
             sub="W by DQ with the Rock 'n' Roll Express, Raleigh"),
        dict(label="Family", value="Dory Funk Jr. (brother)", sub="father Dory Funk, promoter in Amarillo"),
        dict(label="Hall of Fame", value="WWE, 2009", sub="with Dory Jr., inducted by Dusty Rhodes"),
        dict(label="Also known as", value="Chainsaw Charlie &middot; Terrible Terry Funk"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1944-06-30",
    bornplace="Hammond, Indiana, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=112,
    ld=dict(
        alternateName=["Terrance Dee Funk", "Chainsaw Charlie", "Terrible Terry Funk"],
        award=["NWA World Heavyweight Championship (1 reign, 1975-1977)",
               "ECW World Heavyweight Championship (2 reigns)",
               "ECW Television Championship (1 reign)",
               "WWF Tag Team Championship (1 reign, with Cactus Jack)",
               "WCW Hardcore Championship (3 reigns)",
               "WCW United States Heavyweight Championship (1 reign)",
               "NWA International Tag Team Championship (3 reigns, with Dory Funk Jr.)",
               "NWA Western States Heavyweight Championship (12 reigns)",
               "PWI Wrestler of the Year (1976)",
               "WWE Hall of Fame (Class of 2009)",
               "Wrestling Observer Newsletter Hall of Fame (1996)"],
        knowsAbout=["Professional wrestling", "NWA", "All Japan Pro Wrestling", "ECW", "WWE", "WCW",
                    "Hardcore wrestling", "Acting"],
        description="Terry Funk was an American professional wrestler from Amarillo, Texas. He was "
                    "NWA World Heavyweight Champion from 1975 to 1977, a star tag team with his "
                    "brother Dory Funk Jr. in All Japan, Ric Flair's opponent in the 1989 I Quit "
                    "match, a two-time ECW World Heavyweight Champion, and WWF Tag Team Champion "
                    "with Cactus Jack as Chainsaw Charlie in 1998. He was inducted into the WWE Hall "
                    "of Fame in 2009 and died on August 23, 2023, at 79.",
        sameAs=["https://en.wikipedia.org/wiki/Terry_Funk",
                "https://www.wwe.com/superstars/terry-funk"],
    ),
)
