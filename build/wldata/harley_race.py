# -*- coding: utf-8 -*-
"""Harley Race - dossier data.

Compiled November 9, 2026, from data/harley-race.md (every fact there carries a
URL). New page; no earlier Wrestle Lore profile existed. Memorial page: Harley
Race died August 1, 2019, at 76, in St. Charles, Missouri. WWE's statement gave
the cause as complications from lung cancer, so the page prints it.

Title count: Wikipedia's champions list numbers seven Race reigns (1,799 days).
The March 20, 1984 New Zealand switch is unnumbered there; WWE.com, CBS, SI and
the Washington Post all say eight. The page says "eight, seven on the numbered
list" everywhere it gives the count.

Deliberate omissions:
  * No Signature section. No star rating for any Race match was verified.
  * No career win-loss total. None was verified.
  * No social links and no Right Now pulse: he died in 2019.
  * Undated or result-less bouts stay in prose: the 1979 Andre the Giant draw in
    Houston, the January 20, 1978 Tsuruta match (result not stated), the
    August 1990 AWA double countout with Larry Zbyszko, Survivor Series 1988.
  * The walk-out band ships links only: the Washington Post names "The Great
    Gate of Kiev" as his WWF theme, but no Spotify track id was verified.
  * Benoit: Race ring-announced a 1999 match involving him; not mentioned on
    the page (not career-defining).
"""

ROWS = [
    # ---- AWA
    dict(result="W", date="1965-01-30", promo="AWA", type="tag", landmark=True,
         event="AWA, Minneapolis", opponent="Dick the Bruiser & The Crusher",
         stip="With Larry Hennig; first reign, then the youngest tag champions ever",
         title="AWA World Tag Team Championship"),
    dict(result="W", date="1965-08-07", promo="AWA", type="tag",
         event="AWA", opponent="Verne Gagne & The Crusher",
         stip="With Larry Hennig; second reign", title="AWA World Tag Team Championship"),
    dict(result="W", date="1967-01-06", promo="AWA", type="tag",
         event="AWA, Chicago", opponent="Dick the Bruiser & The Crusher",
         stip="With Larry Hennig; third and final reign together", title="AWA World Tag Team Championship"),
    # ---- NWA world title
    dict(result="W", date="1973-05-24", promo="NWA", landmark=True,
         event="NWA house show, Kansas City", opponent="Dory Funk Jr.",
         stip="Ends Funk's 1,563-day reign; first world title; PWI Match of the Year",
         title="NWA World Heavyweight Championship"),
    dict(result="L", date="1973-07-20", promo="NWA",
         event="NWA house show, Houston", opponent="Jack Brisco",
         stip="First reign ends after 57 days", title="NWA World Heavyweight Championship"),
    dict(result="L", date="1976-04-23", promo="NWA",
         event="St. Louis", opponent="Bob Backlund",
         stip="Title change", title="NWA Missouri Heavyweight Championship"),
    dict(result="W", date="1977-02-06", promo="NWA", landmark=True,
         event="NWA house show, Toronto", opponent="Terry Funk",
         stip="Indian deathlock; starts his longest reign, 926 days",
         title="NWA World Heavyweight Championship"),
    dict(result="L", date="1979-08-21", promo="NWA",
         event="NWA house show, Tampa", opponent="Dusty Rhodes",
         stip="Ends the 926-day reign; PWI Match of the Year", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1979-08-26", promo="NWA",
         event="NWA house show, Orlando", opponent="Dusty Rhodes",
         stip="Regains the title five days later; third reign", title="NWA World Heavyweight Championship"),
    dict(result="L", date="1979-10-31", promo="AJPW",
         event="All Japan tour, Nagoya", opponent="Giant Baba",
         stip="Title change in Japan", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1979-11-07", promo="AJPW",
         event="All Japan tour, Amagasaki", opponent="Giant Baba",
         stip="Regains it a week later; fourth reign, 302 days", title="NWA World Heavyweight Championship"),
    dict(result="L", date="1980-09-04", promo="AJPW",
         event="All Japan tour, Saga", opponent="Giant Baba",
         stip="Title change in Japan", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1980-09-09", promo="AJPW",
         event="All Japan tour, Otsu", opponent="Giant Baba",
         stip="Regains it five days later; fifth reign, 230 days", title="NWA World Heavyweight Championship"),
    dict(result="L", date="1981-04-27", promo="NWA",
         event="NWA house show, Augusta, Georgia", opponent="Tommy Rich",
         stip="Rich's only reign, four days", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1981-05-01", promo="NWA",
         event="NWA house show, Gainesville, Georgia", opponent="Tommy Rich",
         stip="Sixth reign, 51 days", title="NWA World Heavyweight Championship"),
    dict(result="L", date="1981-06-21", promo="NWA",
         event="NWA house show, Atlanta", opponent="Dusty Rhodes",
         stip="Title change", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1983-06-10", promo="NWA", landmark=True,
         event="NWA house show, St. Louis", opponent="Ric Flair",
         stip="Seventh numbered reign; billed as breaking Lou Thesz's record",
         title="NWA World Heavyweight Championship"),
    dict(result="L", date="1983-11-24", promo="NWA", landmark=True,
         event="Starrcade 1983", opponent="Ric Flair",
         stip="Steel cage, Gene Kiniski special referee, Greensboro Coliseum",
         title="NWA World Heavyweight Championship"),
    dict(result="W", date="1984-03-20", promo="NWA",
         event="House show, Wellington, New Zealand", opponent="Ric Flair",
         stip="Unnumbered three-day reign, his eighth by WWE's count",
         title="NWA World Heavyweight Championship"),
    dict(result="L", date="1984-03-23", promo="NWA",
         event="House show, Kallang, Singapore", opponent="Ric Flair",
         stip="Flair takes the title back", title="NWA World Heavyweight Championship"),
    # ---- WWF
    dict(result="W", date="1986-05-31", promo="WWF",
         event="Superstars taping, Toronto", opponent="SD Jones",
         stip="WWF debut", title=""),
    dict(result="W", date="1986-07-14", promo="WWF", landmark=True,
         event="King of the Ring 1986, Boston", opponent="Pedro Morales",
         stip="Tournament final; crowned by Bobby Heenan", title="King of the Ring"),
    dict(result="W", date="1987-03-29", promo="WWF", landmark=True,
         event="WrestleMania III", opponent="Junkyard Dog",
         stip="Belly-to-belly suplex, Pontiac Silverdome", title=""),
    dict(result="L", date="1988-03-27", promo="WWF",
         event="WrestleMania IV", opponent="The battle royal field",
         stip="Battle royal; did not win", title=""),
    dict(result="W", date="1988-10-15", promo="WWF",
         event="House show, Milan, Italy", opponent="B. Brian Blair",
         stip="Return after six months out with the table injury", title=""),
    dict(result="W", date="1988-12-03", promo="WWF",
         event="WWF Superstars", opponent="Jim Gorman", stip="Singles", title=""),
    dict(result="W", date="1988-12-17", promo="WWF",
         event="House show, Philadelphia", opponent="Danny Davis", stip="Singles", title=""),
    dict(result="L", date="1989-01-15", promo="WWF",
         event="Royal Rumble 1989", opponent="Haku",
         stip="Fails to win back the crown; leaves the WWF afterward", title=""),
    # ---- Puerto Rico
    dict(result="W", date="1990-01-06", promo="IND",
         event="WWC, Puerto Rico", opponent="Miguel Perez Jr.",
         stip="Title change", title="WWC Caribbean Heavyweight Championship"),
    dict(result="L", date="1990-03-04", promo="IND",
         event="WWC, Puerto Rico", opponent="Jose Gonzalez",
         stip="Title change", title="WWC Caribbean Heavyweight Championship"),
    # ---- WCW
    dict(result="W", date="1990-07-07", promo="WCW",
         event="The Great American Bash 1990", opponent="Tommy Rich",
         stip="WCW return", title=""),
    dict(result="L", date="1993-11-26", promo="WCW",
         event="WCW house show, Florida", opponent="Ric Flair",
         stip="First of three nights substituting for Vader", title=""),
    dict(result="L", date="1993-11-28", promo="WCW", landmark=True,
         event="WCW house show, Florida", opponent="Ric Flair",
         stip="Third straight loss to Flair; his last match", title=""),
]

DATA = dict(
    slug="harley-race",
    name="Harley Race",
    realname="Harley Leland Race",
    epithet="Handsome Harley Race",
    hook="Record, Titles &amp; the Crown",
    art="harley-race",

    meta_desc=("Harley Race: eight NWA World Heavyweight title reigns (seven on the numbered list), "
               "three AWA tag titles with Larry Hennig, Starrcade 1983 against Ric Flair, the 1986 "
               "WWF King of the Ring, WCW manager of Lex Luger and Vader, World League Wrestling, "
               "WWE Hall of Fame 2004. Full sourced record."),
    og_desc=("Handsome Harley Race: the NWA's champion of the 1970s, the Starrcade cage, King Harley "
             "Race, the manager of Luger and Vader, and the academy in Missouri, all sourced."),
    tw_desc="Harley Race held the NWA World title eight times, wore the first WWF crown, and trained the next generation in Missouri.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1960",
    height_imp="6&#8242;1&#8243;",
    weight_lb="253",
    vitals_tagline="The greatest wrestler on God's green earth",
    support_note="Hall of Fame &middot; Book &middot; Academy",
    sp_items=[
        dict(ic="HOF", title="Hall of Fame Tribute", sub="WWE.com, August 1, 2019",
             tag="Read", href="https://www.wwe.com/article/wwe-hall-of-famer-harley-race-passes-away"),
        dict(ic="K", title="King of the Ring", sub="The Harley Race Story, 2004",
             tag="Book", href="https://en.wikipedia.org/wiki/Harley_Race"),
        dict(ic="WP", title="Washington Post Obituary", sub="August 1, 2019",
             tag="Read", charity=True,
             href="https://www.washingtonpost.com/local/obituaries/harley-race-pro-wrestlings-king-of-the-ring-dies-at-76/2019/08/01/2c620132-b499-11e9-8949-5f36ff92706e_story.html"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2004 &middot; eight-time NWA World champion &middot; King of the Ring 1986",
    hero_tag="Quitman, Missouri &middot; billed from Kansas City &middot; <em>AWA &middot; NWA &middot; "
             "All Japan &middot; WWF &middot; WCW &middot; 1960&ndash;1993 in the ring</em>",
    now_label="1943&ndash;2019",
    now_bold="Died August 1, 2019, at 76",
    now_tail=(" &middot; in St. Charles, Missouri, of complications from lung cancer &middot; WWE "
              "Hall of Fame, 2004, inducted by Ric Flair"),
    hstats=[
        dict(value="8",     x=True,  label="NWA World Titles"),
        dict(value="926",   x=False, label="Day Longest Reign"),
        dict(value="3",     x=True,  label="AWA Tag Titles"),
        dict(value="2004",  x=False, label="WWE Hall of Fame"),
    ],
    ghost_link="From the carnival tent to the Ten Pounds of Gold and the crown",
    vlabel="Est. 1960 &middot; Quitman, Missouri",
    mono="HR",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Harley Race</b> was the champion the <a href=\"/promotions/nwa/\">NWA</a> trusted to "
        "travel. Between 1973 and 1984 he won the NWA World Heavyweight Championship eight times, "
        "seven of them on the official numbered list, and held it for 1,799 recognized days. He "
        "took it from Dory Funk Jr. in Kansas City on May 24, 1973, and from Terry Funk in Toronto "
        "on February 6, 1977, with an Indian deathlock. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">926</span>'
        '<span class="pull-cap">days in his second reign, February 1977 to August 1979, his longest</span></span>'
        "That second reign ran 926 days. He defended the title in the territories, in Canada and "
        "on All Japan tours, and traded it back and forth with Dusty Rhodes, Giant Baba and Tommy "
        "Rich inside a week each time. The Wrestling Observer named him Wrestler of the Year in "
        "1980 and 1981.",

        "He got there the hard way. He grew up in a Missouri sharecropping family, "
        "beat polio as a child, wrestled in carnivals as a teenager and drove for the 800-pound "
        "Happy Humphrey. Stanislaus and Wladek Zbyszko trained him. In 1960 a car crash killed "
        "his pregnant wife, Vivian, and nearly cost him a leg; promoter Gust Karras stopped the "
        "amputation, and he was out about 18 months. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">AWA World Tag Team Championship reigns with Larry Hennig, 1965&ndash;1967</span></span>'
        "In the AWA he and Larry Hennig won the World Tag Team Championship on January 30, 1965, "
        "then the youngest tag champions ever. They won it three times before Hennig's knee "
        "injury in November 1967 ended the team.",

        "The night people remember is a loss. Race took the title from Ric Flair in St. Louis on "
        "June 10, 1983, then put a $25,000 bounty on him. At the first Starrcade, on November 24, "
        "1983, in Greensboro, Flair beat him in a steel cage with Gene Kiniski as referee. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1986</span>'
        '<span class="pull-cap">King of the Ring winner, the first WWF king to wear the robe and crown</span></span>'
        "In the WWF he won the 1986 King of the Ring over Pedro Morales and became &ldquo;King&rdquo; "
        "Harley Race, crowned by Bobby Heenan. He pinned Junkyard Dog at WrestleMania III. In 1988 "
        "he missed a headbutt onto Hulk Hogan, hit the edge of a table and suffered a hernia, and he left after the 1989 Royal "
        "Rumble. In WCW he managed Lex Luger to the world title in 1991 and Vader to three reigns, "
        "until a January 1995 car accident and a hip replacement ended that run.",

        "Harley Race died on August 1, 2019, at 76, in St. Charles, Missouri. WWE said the cause "
        "was complications from lung cancer, which Ric Flair had disclosed that March. He had "
        "broken both legs in a fall at home in 2017. Flair had inducted him into the WWE Hall of "
        "Fame in 2004; he is one of six men in the WWE, NWA, Professional Wrestling and Wrestling "
        "Observer halls of fame. One record point is disputed: the 1984 New Zealand reign is "
        "unnumbered on the NWA list, which is why this page says eight and seven in the same "
        "breath.",

        "His last 20 years went to teaching. He founded World League Wrestling in 1999 and opened "
        "Harley Race's Wrestling Academy in 2000, moving to a new arena in Troy, Missouri, in 2014. "
        "A working agreement with Pro Wrestling NOAH sent trainees such as Tommaso Ciampa and "
        "Trevor Murdoch to Japan. Barry Windham and Goldust list him among their trainers. He told "
        "BostonWrestling.com in 2015: &ldquo;I done what I love to do my whole life. I've had no "
        "other job.&rdquo;",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["AWA", "NWA", "AJPW", "WWF", "IND", "WCW"],
        promo_labels={"AWA": "AWA", "NWA": "NWA", "AJPW": "All Japan", "WWF": "WWF",
                      "IND": "Puerto Rico", "WCW": "WCW"},
        stats=[
            ("8&times;",  "NWA World titles"),
            ("1,799",     "Numbered-reign days"),
            ("3&times;",  "AWA Tag titles"),
            ("1986",      "King of the Ring"),
            ("1983",      "Starrcade cage"),
            ("1993",      "Last match"),
        ],
        lead=("Thirty-three documented bouts and title changes from 1965 to 1993, a highlight subset "
              "and not a career count. Every NWA World title change he was part of is here, with "
              "the unnumbered 1984 New Zealand switch included and labeled. No career win&ndash;loss "
              "total is published because none was verified. Filter by promotion or match type, "
              "tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("8&times;", "NWA World Heavyweight"),
            ("3&times;", "AWA World Tag Team"),
            ("7&times;", "NWA Missouri"),
            ("2004",     "WWE Hall of Fame"),
        ],
        lead=("WWE counts eight NWA World title reigns. The NWA's numbered list counts seven and "
              "carries the March 1984 New Zealand switch unnumbered. The regional belts below are "
              "only the ones with a sourced count."),
        rows=[
            dict(ic="NWA", name="NWA World Heavyweight Championship", count="8",
                 sub="May 24, 1973, Kansas City, from Dory Funk Jr. (57 days) &middot; February 6, 1977, "
                     "Toronto, from Terry Funk (<b>926 days</b>) &middot; August 26, 1979, Orlando, from "
                     "Dusty Rhodes (66) &middot; November 7, 1979, Amagasaki, from Giant Baba (302) "
                     "&middot; September 9, 1980, Otsu, from Baba (230) &middot; May 1, 1981, "
                     "Gainesville, Georgia, from Tommy Rich (51) &middot; June 10, 1983, St. Louis, "
                     "from Ric Flair (167) &middot; unnumbered: March 20, 1984, Wellington, New Zealand, "
                     "from Flair (3)"),
            dict(ic="AWA", name="AWA World Tag Team Championship", count="3",
                 sub="With Larry Hennig &middot; January 30, 1965, over Dick the Bruiser and The Crusher "
                     "&middot; August 7, 1965 &middot; January 6, 1967, Chicago, over Bruiser and The "
                     "Crusher &middot; Professional Wrestling Hall of Fame as a team, 2017"),
            dict(ic="US", name="Mid-Atlantic United States Heavyweight Championship", count="1",
                 sub="The first holder of the title that is now the WWE United States Championship"),
            dict(ic="MO", name="NWA Missouri Heavyweight Championship", count="7",
                 sub="Lost to Bob Backlund in St. Louis on April 23, 1976"),
            dict(ic="BK", name="NWA Central States Brass Knuckles Championship", count="4",
                 sub="Kansas City territory"),
            dict(ic="NA", name="NWA North American Tag Team Championship (Central States)", count="3",
                 sub="Twice with Baron von Raschke, once with Roger Kirby"),
            dict(ic="AU", name="World Championship Wrestling (Australia) Tag Team Championship", count="1",
                 sub="With Larry Hennig, the first champions, June 1966"),
            dict(ic="PR", name="WWC Caribbean Heavyweight Championship", count="1",
                 sub="January 6, 1990, from Miguel Perez Jr.; lost to Jose Gonzalez March 4, 1990"),
            dict(ic="K", name="King of the Ring", count="1",
                 sub="July 14, 1986, Boston &middot; beat Pedro Morales in the final"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2004, inducted by Ric Flair &middot; also WCW (1994), Wrestling "
                     "Observer (1996), Professional Wrestling (2004)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="A tag champion first, then the man in the corner.",
        cards=[
            dict(era="AWA &middot; 1965&ndash;1967",
                 name="Race &amp; Hennig",
                 members="Harley Race, Larry &ldquo;The Axe&rdquo; Hennig",
                 desc="Three AWA World Tag Team title reigns and the first Australian World "
                      "Championship Wrestling tag title in June 1966. Inducted together into the "
                      "Professional Wrestling Hall of Fame in 2017."),
            dict(era="WWF &middot; 1986&ndash;1989",
                 name="The Heenan Family",
                 members="Harley Race; managed by Bobby Heenan",
                 desc="Heenan crowned him after the 1986 King of the Ring and handed the crown to "
                      "Haku while Race was out injured in 1988."),
            dict(era="WCW &middot; 1991&ndash;1992",
                 name="Lex Luger and Mr. Hughes",
                 members="Manager of Lex Luger; Mr. Hughes as bodyguard",
                 desc="Race was in Luger's corner when he won the vacant WCW World title at The "
                      "Great American Bash on July 14, 1991, and through the whole reign."),
            dict(era="WCW &middot; 1992&ndash;1995",
                 name="Race's WCW stable",
                 members="Big Van Vader, Super Invader, Vinnie Vegas; the Colossal Kongs in 1993",
                 desc="Vader won the WCW World title three times under Race, starting July 12, 1992 "
                      "against Sting. The run ended with Race's January 1995 car accident."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Every name he used, from Nashville to the WWF crown.",
        cards=[
            dict(mono="JL", era="Nashville &middot; early 1960s", name="Jack Long",
                 desc="His early ring name in Nashville. A title list also records him as John "
                      "Long, teaming with Billy Strong."),
            dict(mono="GM", era="Boston &middot; 1963", name="The Great Mortimer",
                 desc="A one-territory name from his Boston run."),
            dict(mono="HR", era="AWA &middot; NWA &middot; 1965&ndash;1985", name="Handsome Harley Race",
                 desc="The name on the AWA tag titles and on all eight NWA World reigns. He also "
                      "worked as &ldquo;Mad Dog&rdquo; in 1973."),
            dict(mono="K", era="WWF &middot; 1986&ndash;1989", name="King Harley Race",
                 desc="Robe, crown and &ldquo;The Great Gate of Kiev&rdquo; after the 1986 King of the "
                      "Ring. The first winner to carry the crown onto television."),
            dict(mono="M", era="WCW &middot; 1991&ndash;1995", name="The manager",
                 desc="Lex Luger, Vader, Mr. Hughes, Super Invader and Vinnie Vegas."),
            dict(mono="WLW", era="1999&ndash;2019", name="The promoter and teacher",
                 desc="World League Wrestling and Harley Race's Wrestling Academy in Missouri."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Carnival tents to the Hall of Fame, in Missouri the whole way.",
        rows=[
            dict(year="1960", title="Crash and comeback",
                 desc="Starts wrestling after carnival work and Zbyszko training. A car crash kills "
                      "his pregnant wife, Vivian, and keeps him out about 18 months."),
            dict(year="1965", title="AWA tag champion",
                 desc="Wins the AWA World Tag Team Championship with Larry Hennig on January 30 and "
                      "again on August 7."),
            dict(year="1967", title="Third reign with Hennig",
                 desc="Wins it again January 6 in Chicago. Hennig's knee injury in November ends the "
                      "team."),
            dict(year="1973", title="World champion",
                 desc="Beats Dory Funk Jr. in Kansas City on May 24; loses to Jack Brisco in Houston "
                      "July 20. Begins All Japan tours that run to 1989."),
            dict(year="1977", title="The 926-day reign",
                 desc="Takes the title from Terry Funk in Toronto on February 6."),
            dict(year="1979", title="Rhodes and Baba",
                 desc="Loses to Dusty Rhodes August 21 and wins it back August 26. Trades it with "
                      "Giant Baba in Japan. PWI Wrestler of the Year."),
            dict(year="1981", title="Rich, then Rhodes",
                 desc="Loses to Tommy Rich April 27 and regains it May 1; loses to Rhodes in Atlanta "
                      "June 21. Observer Wrestler of the Year for the second straight year."),
            dict(year="1983", title="Starrcade",
                 desc="Beats Ric Flair in St. Louis June 10; loses to him in the Starrcade cage on "
                      "November 24. PWI Wrestler of the Year."),
            dict(year="1984", title="The New Zealand reign",
                 desc="Wins the title from Flair in Wellington March 20 and loses it in Singapore "
                      "March 23. The NWA list leaves it unnumbered."),
            dict(year="1986", title="King Harley Race",
                 desc="WWF debut May 31 in Toronto; wins the King of the Ring over Pedro Morales on "
                      "July 14."),
            dict(year="1987", title="WrestleMania III",
                 desc="Pins Junkyard Dog with a belly-to-belly suplex on March 29 at the Pontiac "
                      "Silverdome. Wins two Slammys."),
            dict(year="1988", title="The table",
                 desc="A missed swan dive headbutt onto Hulk Hogan drives a table edge into his "
                      "abdomen. Out six months; returns October 15 in Milan."),
            dict(year="1989", title="Leaves the WWF",
                 desc="Loses to King Haku at the Royal Rumble on January 15, then departs."),
            dict(year="1990", title="WCW, then retirement",
                 desc="Beats Tommy Rich at The Great American Bash July 7. A shoulder injury on "
                      "December 7 ends his full-time career."),
            dict(year="1991", title="Luger's manager",
                 desc="Guides Lex Luger to the vacant WCW World title on July 14."),
            dict(year="1992", title="Vader",
                 desc="Vader beats Sting for the WCW World title on July 12 with Race in his corner."),
            dict(year="1993", title="Last matches",
                 desc="Substitutes for Vader against Ric Flair at three Florida house shows, November "
                      "26 to 28, and loses all three."),
            dict(year="1995", title="Second car accident",
                 desc="A January crash and a hip replacement end his managing career."),
            dict(year="1999", title="World League Wrestling",
                 desc="Founds the promotion near Eldon, Missouri. The academy opens in 2000 and "
                      "works with Pro Wrestling NOAH."),
            dict(year="2004", title="WWE Hall of Fame",
                 desc="Inducted by Ric Flair. His autobiography, King of the Ring, follows on "
                      "November 19."),
            dict(year="2014", title="Troy, Missouri",
                 desc="The Race Wrestling Arena opens in Troy."),
            dict(year="2017", title="The fall",
                 desc="Breaks both legs in a fall at home in May. Enters the Professional Wrestling "
                      "Hall of Fame again, with Hennig."),
            dict(year="2019", title="Death",
                 desc="Flair discloses his lung cancer on March 1. Race dies August 1 in St. "
                      "Charles, Missouri, at 76."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he traded the world title with.",
        cards=[
            dict(name="Ric Flair", slug="ric-flair",
                 desc="Race beat him for the title on June 10, 1983, offered $25,000 to anyone who "
                      "would end his career, and lost to him in the Starrcade cage that November. "
                      "They swapped it again in New Zealand and Singapore in March 1984. Flair "
                      "inducted him into the WWE Hall of Fame."),
            dict(name="Dusty Rhodes", slug="dusty-rhodes",
                 desc="Both of Rhodes' first two world titles came from Race: August 21, 1979, in "
                      "Tampa, won back five days later, and June 21, 1981, in Atlanta."),
            dict(name="Terry Funk", slug="terry-funk",
                 desc="Race ended Funk's 424-day reign in Toronto on February 6, 1977, with an "
                      "Indian deathlock. He had beaten Dory Funk Jr. for his first title four years "
                      "earlier."),
            dict(name="Giant Baba",
                 desc="Four NWA title changes on All Japan tours: Nagoya and Amagasaki in 1979, "
                      "Saga and Otsu in 1980. Baba held it seven days, then five."),
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="The 1988 WWF feud. The missed headbutt onto Hogan through a table cost Race "
                      "six months and the crown."),
            dict(name="Junkyard Dog",
                 desc="Race pinned him at WrestleMania III. JYD bowed, then attacked him and left "
                      "with the king's cape."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="The book, the screen, and the school.",
        rows=[
            dict(when="1998", title="Exposed! Pro Wrestling's Greatest Secrets", kind="TV",
                 desc="NBC special; he appeared with his face obscured."),
            dict(when="1999&ndash;", title="World League Wrestling", kind="Promotion",
                 desc="Founded as World Legion Wrestling and renamed a year later. It had a show "
                      "booked in Troy, Missouri, two days after his death."),
            dict(when="2000&ndash;", title="Harley Race's Wrestling Academy", kind="School",
                 desc="Trainees include Tommaso Ciampa and Trevor Murdoch."),
            dict(when="2004", title="King of the Ring: The Harley Race Story", kind="Book",
                 desc="His autobiography, released November 19, 2004."),
            dict(when="2007", title="Mil Mascaras vs. the Aztec Mummy", kind="Film",
                 desc="Plays himself as a ring announcer."),
            dict(when="2023", title="The Iron Claw", kind="Film",
                 desc="Portrayed by Kevin Anton. Dark Side of the Ring also gave him an episode in "
                      "Season 5."),
        ],
    ),

    # ---------------------------------------------------------------- walk-out theme
    theme=dict(
        kicker="Entrance theme",
        since="WWF &middot; 1986&ndash;1989",
        track="The Great Gate of Kiev",
        artist="Modest Mussorgsky",
        meta="From Pictures at an Exhibition, named by the Washington Post",
        note=("The Washington Post&rsquo;s obituary names Mussorgsky&rsquo;s &ldquo;The Great Gate of "
              "Kiev&rdquo; as his theme music, the coronation march for King Harley Race."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="Washington Post", sub="Obituary naming the theme",
                 href="https://www.washingtonpost.com/local/obituaries/harley-race-pro-wrestlings-king-of-the-ring-dies-at-76/2019/08/01/2c620132-b499-11e9-8949-5f36ff92706e_story.html"),
            dict(svc="YouTube", sub="Search the piece",
                 href="https://www.youtube.com/results?search_query=Mussorgsky+The+Great+Gate+of+Kiev"),
            dict(svc="Spotify", sub="Search the piece",
                 href="https://open.spotify.com/search/The%20Great%20Gate%20of%20Kiev"),
        ],
        foot=("Source: Washington Post, August 1, 2019. No Spotify track id was verified, so the band "
              "ships links only."),
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("8",     "NWA World reigns"),
            ("1,799", "Numbered-reign days"),
            ("4",     "Major halls of fame"),
        ],
        rows=[
            dict(name="Eight NWA World Heavyweight title reigns",
                 sub="Seven numbered on the champions list, 1,799 combined days, plus the unnumbered "
                     "March 1984 New Zealand reign. WWE counts eight."),
            dict(name="A 926-day reign",
                 sub="February 6, 1977 to August 21, 1979."),
            dict(name="Three PWI Matches of the Year",
                 sub="1973 against Dory Funk Jr., 1979 against Dusty Rhodes, 1983 against Ric Flair."),
            dict(name="Wrestler of the Year four times",
                 sub="Wrestling Observer 1980 and 1981; PWI 1979 and 1983."),
            dict(name="First Mid-Atlantic United States Heavyweight Champion",
                 sub="The title that became the WWE United States Championship."),
            dict(name="First WWF king with a crown",
                 sub="Won the 1986 King of the Ring and carried the robe and crown onto television."),
            dict(name="One of six men in four halls of fame",
                 sub="WWE (2004), NWA, Professional Wrestling (2004) and Wrestling Observer (1996). "
                     "Also WCW (1994) and the Missouri Sports Hall of Fame (2013)."),
            dict(name="No. 8 of PWI's 500 best singles wrestlers",
                 sub="PWI's 2003 ranking. Stanley Weston Award, 2006."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 1984 reign "
                  "count is disputed, and the page says so wherever the number appears."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Hall of Famer Harley Race passes away",
             href="https://www.wwe.com/article/wwe-hall-of-famer-harley-race-passes-away"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Harley_Race"),
        dict(k="Wikipedia", v="List of NWA World Heavyweight Champions",
             href="https://en.wikipedia.org/wiki/List_of_NWA_World_Heavyweight_Champions"),
        dict(k="Washington Post", v="Obituary, August 1, 2019",
             href="https://www.washingtonpost.com/local/obituaries/harley-race-pro-wrestlings-king-of-the-ring-dies-at-76/2019/08/01/2c620132-b499-11e9-8949-5f36ff92706e_story.html"),
        dict(k="Associated Press", v="Obituary via Star Tribune",
             href="https://www.startribune.com/legendary-pro-wrestler-handsome-harley-race-dies-at-76/513506922"),
        dict(k="CBS Sports", v="Eight-time NWA champion dies at 76",
             href="https://www.cbssports.com/wwe/news/hall-of-fame-wrestling-legend-harley-race-an-eight-time-nwa-champion-dies-at-76"),
        dict(k="Sports Illustrated", v="Death report, August 1, 2019",
             href="https://www.si.com/wrestling/2019/08/01/wwf-nwa-harley-race-death-cancer"),
        dict(k="Wikipedia", v="Larry Hennig", href="https://en.wikipedia.org/wiki/Larry_Hennig"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/harley-race.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times was Harley Race NWA World Heavyweight Champion?",
            a="Eight by WWE's count. The NWA champions list numbers seven reigns, 1,799 days in "
              "all, from May 24, 1973 to November 24, 1983. The eighth, a three-day reign that began "
              "in Wellington, New Zealand, on March 20, 1984, was not authorized at the time and is "
              "unnumbered; WCW recognized it from 1993 to 2001, and the NWA has at times since 2015.",
            q_ld="How many times was Harley Race NWA World Heavyweight Champion?",
            a_ld="Harley Race is usually credited with eight NWA World Heavyweight Championship "
                 "reigns, the count WWE uses. The NWA's numbered champions list counts seven reigns "
                 "between 1973 and 1983, totaling 1,799 days, and lists a March 1984 reign in New "
                 "Zealand as unnumbered."),
        dict(
            q="When and how did Harley Race die?",
            a="He died on August 1, 2019, at 76, in St. Charles, Missouri. WWE said the cause was "
              "complications from lung cancer. Ric Flair had announced his diagnosis on March 1, "
              "2019. He is buried in Quitman, Missouri.",
            q_ld="When did Harley Race die and what was the cause?",
            a_ld="Harley Race died on August 1, 2019, at age 76, in St. Charles, Missouri. WWE "
                 "reported the cause as complications from lung cancer."),
        dict(
            q="Who beat Harley Race at Starrcade 1983?",
            a="Ric Flair, in a steel cage for the NWA World Heavyweight Championship on November 24, "
              "1983, at the Greensboro Coliseum, with Gene Kiniski as special referee. Race had taken "
              "the title from Flair on June 10 in St. Louis.",
            q_ld="Who beat Harley Race at Starrcade 1983?",
            a_ld="Ric Flair beat Harley Race in a steel cage match for the NWA World Heavyweight "
                 "Championship at the first Starrcade on November 24, 1983, in Greensboro, North "
                 "Carolina. Gene Kiniski was the special referee."),
        dict(
            q="Why was he called King Harley Race?",
            a="He won the WWF's 1986 King of the Ring, a house-show tournament, beating Pedro "
              "Morales in the final on July 14. Bobby Heenan crowned him, and he became the first "
              "winner to wear the robe and crown on television.",
            q_ld="Why was Harley Race called King Harley Race?",
            a_ld="Harley Race won the WWF King of the Ring tournament on July 14, 1986, beating Pedro "
                 "Morales in the final. He then wrestled as King Harley Race, wearing a robe and crown, "
                 "with Bobby Heenan as his manager."),
        dict(
            q="Who did Harley Race team with in the AWA?",
            a="Larry &ldquo;The Axe&rdquo; Hennig, Curt Hennig's father. They won the AWA World Tag "
              "Team Championship three times: January 30, 1965, August 7, 1965, and January 6, 1967. "
              "They entered the Professional Wrestling Hall of Fame as a team in 2017.",
            q_ld="Who was Harley Race's AWA tag team partner?",
            a_ld="Harley Race teamed with Larry Hennig in the AWA. They won the AWA World Tag Team "
                 "Championship three times, in January 1965, August 1965 and January 1967."),
        dict(
            q="Who did Harley Race manage in WCW?",
            a="Lex Luger, whom he guided to the vacant WCW World title on July 14, 1991, then Big "
              "Van Vader, who won the WCW World title three times under him starting July 12, 1992. "
              "He also managed Mr. Hughes, Super Invader, Vinnie Vegas and the Colossal Kongs.",
            q_ld="Who did Harley Race manage in WCW?",
            a_ld="In WCW Harley Race managed Lex Luger during his 1991 to 1992 WCW World Championship "
                 "reign and Vader during his WCW World Championship reigns from 1992, along with Mr. "
                 "Hughes, Super Invader and Vinnie Vegas."),
        dict(
            q="What ended Harley Race's career?",
            a="Injuries, twice. A shoulder injury on December 7, 1990, ended his full-time wrestling, "
              "though he wrestled three last matches against Ric Flair in November 1993. A car "
              "accident in January 1995 led to a hip replacement and ended his managing.",
            q_ld="What ended Harley Race's wrestling career?",
            a_ld="Harley Race retired from full-time competition after a shoulder injury in December "
                 "1990. A car accident in January 1995, which required hip replacement surgery, "
                 "ended his work as a WCW manager."),
        dict(
            q="Who did Harley Race wrestle at WrestleMania?",
            a="Junkyard Dog at WrestleMania III on March 29, 1987, at the Pontiac Silverdome. Race "
              "won with a belly-to-belly suplex. He was also in the WrestleMania IV battle royal.",
            q_ld="Who did Harley Race face at WrestleMania III?",
            a_ld="Harley Race beat Junkyard Dog at WrestleMania III on March 29, 1987, at the Pontiac "
                 "Silverdome, pinning him after a belly-to-belly suplex."),
        dict(
            q="What is World League Wrestling?",
            a="The Missouri promotion Race founded in 1999 as World Legion Wrestling and renamed a "
              "year later. His academy opened in 2000, worked with Pro Wrestling NOAH, and moved into "
              "the Race Wrestling Arena in Troy, Missouri, in 2014.",
            q_ld="What is World League Wrestling?",
            a_ld="World League Wrestling is a Missouri wrestling promotion Harley Race founded in "
                 "1999. His wrestling academy opened in 2000 and later had a working agreement with "
                 "Pro Wrestling NOAH in Japan."),
        dict(
            q="When was Harley Race inducted into the WWE Hall of Fame?",
            a="In the Class of 2004, inducted by Ric Flair. He was already in the WCW Hall of Fame "
              "(1994) and the Wrestling Observer Hall of Fame (1996).",
            q_ld="When was Harley Race inducted into the WWE Hall of Fame?",
            a_ld="Harley Race was inducted into the WWE Hall of Fame in 2004 by Ric Flair."),
        dict(
            q="What was Harley Race's entrance music?",
            a="As King Harley Race in the WWF he used Mussorgsky's &ldquo;The Great Gate of "
              "Kiev,&rdquo; per the Washington Post.",
            q_ld="What was Harley Race's entrance theme?",
            a_ld="In the WWF Harley Race entered to The Great Gate of Kiev by Modest Mussorgsky."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Harley Leland Race"),
        dict(label="Born", value="April 11, 1943",
             sub="Quitman, Missouri, per Wikipedia &middot; the Washington Post says Maryville"),
        dict(label="Died", value="August 1, 2019",
             sub="St. Charles, Missouri &middot; age 76 &middot; lung cancer complications"),
        dict(label="Billed from", value="Kansas City, Missouri"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed"),
        dict(label="Weight", value="253 lb", sub="115 kg as billed &middot; the Washington Post gives 245"),
        dict(label="Trained by", value="Stanislaus &amp; Wladek Zbyszko",
             sub="also Buddy Austin and Ray Hrstich"),
        dict(label="Debut", value="1960", sub="Wikipedia&rsquo;s infobox says 1959"),
        dict(label="Last match", value="November 28, 1993",
             sub="L to Ric Flair, Florida house show, substituting for Vader"),
        dict(label="Signature", value="Indian deathlock &middot; belly-to-belly suplex",
             sub="and the swan dive headbutt"),
        dict(label="Hall of Fame", value="WWE, Class of 2004", sub="inducted by Ric Flair"),
        dict(label="Also known as", value="King Harley Race &middot; Mad Dog &middot; Jack Long &middot; The Great Mortimer"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1943-04-11",
    bornplace="Quitman, Missouri, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=115,
    ld=dict(
        alternateName=["Handsome Harley Race", "King Harley Race", "Harley Leland Race",
                       "Mad Dog", "Jack Long", "The Great Mortimer"],
        award=["NWA World Heavyweight Championship (8 reigns, 7 numbered, 1973-1984)",
               "AWA World Tag Team Championship (3 reigns, with Larry Hennig, 1965-1967)",
               "Mid-Atlantic United States Heavyweight Championship (first champion)",
               "NWA Missouri Heavyweight Championship (7 reigns)",
               "WWC Caribbean Heavyweight Championship (1 reign, 1990)",
               "King of the Ring (1986)",
               "WWE Hall of Fame (Class of 2004)",
               "WCW Hall of Fame (1994)",
               "Wrestling Observer Newsletter Hall of Fame (1996)",
               "Professional Wrestling Hall of Fame (2004; 2017 with Larry Hennig)",
               "Wrestling Observer Wrestler of the Year (1980, 1981)",
               "PWI Wrestler of the Year (1979, 1983)"],
        knowsAbout=["Professional wrestling", "National Wrestling Alliance", "American Wrestling Association",
                    "WWE", "World Championship Wrestling", "Wrestling management", "Wrestling training"],
        description="Harley Race (April 11, 1943 to August 1, 2019) was an American professional "
                    "wrestler, manager and trainer. He held the NWA World Heavyweight Championship "
                    "eight times between 1973 and 1984, seven on the NWA's numbered list, won three "
                    "AWA World Tag Team Championships with Larry Hennig, lost the title to Ric Flair "
                    "at the first Starrcade in 1983, won the WWF King of the Ring in 1986, and "
                    "managed Lex Luger and Vader in WCW. He founded World League Wrestling in 1999 "
                    "and was inducted into the WWE Hall of Fame in 2004. He died of complications "
                    "from lung cancer in St. Charles, Missouri.",
        sameAs=["https://en.wikipedia.org/wiki/Harley_Race"],
    ),
)
