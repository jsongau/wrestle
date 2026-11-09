# -*- coding: utf-8 -*-
"""Jeff Jarrett - dossier data.

Compiled November 9, 2026 from data/jeff-jarrett.md (every fact there carries a URL).
Sources: Wikipedia (biography; the WCW World, WCW United States and WWE Intercontinental
title lists; event pages for Spring Stampede 2000, Bash at the Beach 2000 and Bound for
Glory 2005), Brad Garoon's NWA title history (TNA weekly PPVs, 2002-2004), WWE.com (Hall of
Fame 2018), POST Wrestling, Fightful, F4W, ITR Wrestling and Wrestling Inc. Rows shared with
other dossiers were checked against those modules' sourced .md files.

He is an active, part-time wrestler. Status lines describe what was verified as of
November 9, 2026: a talent-only AEW contract reported in January 2026, AEW pre-show co-host,
a winning dark tag at AEW Grand Slam Mexico on August 5, 2026, and a CMLL debut loss to Blue
Panther on September 18, 2026. Nothing else is implied.

Deliberate omissions:
  * No Signature section. No star rating for any of his matches was verified.
  * No walk-out theme band. No official streaming link for any entrance theme was verified.
  * No career win-loss total. Cagematch is JS-gated and no total is published elsewhere.
  * slot5 is "factions": the Kings of Wrestling, the Four Horsemen link, nWo 2000, Planet
    Jarrett, Immortal, Bullet Club and the AEW group with Jay Lethal. Owen Hart's partnership is
    there too.
  * No row for the August 5, 2026 Grand Slam Mexico dark match (partners and opponents are not
    named in the source) or the 2019 Royal Rumble (date and entry number not fetched).
  * The Ray Gonzalez IWA title change (April 3, 2005) is in the timeline, not the record: TNA
    never recognized it.
  * World title count 10 = 6 NWA + 4 WCW. AAA Mega and WWA reigns are listed but not counted.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    dict(result="D", date="1986-04-06", promo="IND", landmark=True,
         event="CWA, Memphis", opponent="Tony Falk",
         stip="Debut. Ten-minute time-limit draw", title=""),
    dict(result="W", date="1992-08-09", promo="WWF",
         event="WWF at the Memphis Pyramid", opponent="Kamala",
         stip="Won by disqualification. His first WWF appearance", title=""),
    dict(result="W", date="1994-08-29", promo="WWF",
         event="SummerSlam, Chicago", opponent="Mabel",
         stip="Singles", title=""),
    dict(result="W", date="1995-01-22", promo="WWF", landmark=True,
         event="Royal Rumble, Tampa", opponent="Razor Ramon",
         stip="Restarted after a countout. The Roadie helped. First IC reign",
         title="WWF Intercontinental Championship"),
    dict(result="L", date="1995-04-02", promo="WWF",
         event="WrestleMania XI, Hartford", opponent="Razor Ramon",
         stip="Lost by disqualification, so the title stayed with Jarrett",
         title="WWF Intercontinental Championship"),
    dict(result="W", date="1995-04-26", promo="WWF",
         event="Action Zone, Moline", opponent="Bob Holly",
         stip="Rematch for the title held up after their disputed match. Second reign",
         title="WWF Intercontinental Championship"),
    dict(result="L", date="1995-05-19", promo="WWF",
         event="House show, Montreal", opponent="Razor Ramon",
         stip="Ladder match", title="WWF Intercontinental Championship"),
    dict(result="W", date="1995-05-21", promo="WWF",
         event="House show, Trois-Rivieres", opponent="Razor Ramon",
         stip="Third reign. WWE dates it May 22", title="WWF Intercontinental Championship"),
    dict(result="L", date="1995-07-23", promo="WWF", landmark=True,
         event="In Your House 2, Nashville", opponent="Shawn Michaels",
         stip="Same night as the lip-synced With My Baby Tonight",
         title="WWF Intercontinental Championship"),
    dict(result="W", date="1996-04-20", promo="IND",
         event="USWA, Memphis", opponent="Jerry Lawler",
         stip="His third USWA Unified World title", title="USWA Unified World Heavyweight Championship"),
    dict(result="W", date="1997-06-09", promo="WCW",
         event="Nitro, Boston", opponent="Dean Malenko",
         stip="Singles. First WCW title", title="WCW United States Heavyweight Championship"),
    dict(result="L", date="1997-08-21", promo="WCW",
         event="WCW", opponent="Steve McMichael",
         stip="Ends a 73-day reign", title="WCW United States Heavyweight Championship"),
    dict(result="L", date="1998-08-30", promo="WWF",
         event="SummerSlam", opponent="X-Pac",
         stip="Hair vs hair", title=""),
    dict(result="W", date="1999-01-25", promo="WWF", type="tag", landmark=True,
         event="Raw Is War, Phoenix", opponent="Ken Shamrock & the Big Boss Man",
         stip="With Owen Hart", title="WWF Tag Team Championship"),
    dict(result="W", date="1999-03-28", promo="WWF", type="tag",
         event="WrestleMania XV, Philadelphia", opponent="Test & D'Lo Brown",
         stip="With Owen Hart. Title retained", title="WWF Tag Team Championship"),
    dict(result="L", date="1999-03-30", promo="WWF", type="tag",
         event="Raw taping", opponent="Kane & X-Pac",
         stip="With Owen Hart. Aired April 5, 1999", title="WWF Tag Team Championship"),
    dict(result="W", date="1999-05-25", promo="WWF", landmark=True,
         event="Raw taping, Moline", opponent="The Godfather",
         stip="Aired May 31, eight days after Owen Hart's death. Fourth reign",
         title="WWF Intercontinental Championship"),
    dict(result="L", date="1999-07-24", promo="WWF",
         event="House show, Toronto", opponent="Edge",
         stip="House show", title="WWF Intercontinental Championship"),
    dict(result="W", date="1999-07-25", promo="WWF",
         event="Fully Loaded, Buffalo", opponent="Edge",
         stip="Fifth reign, the first man to hold it five times",
         title="WWF Intercontinental Championship"),
    dict(result="L", date="1999-07-27", promo="WWF",
         event="Raw, Columbus", opponent="D'Lo Brown",
         stip="Winner take all with D'Lo's European title", title="WWF Intercontinental Championship"),
    dict(result="W", date="1999-08-22", promo="WWF", landmark=True,
         event="SummerSlam, Minneapolis", opponent="D'Lo Brown",
         stip="Sixth reign, and the European title with it",
         title="WWF Intercontinental and European Championships"),
    dict(result="W", date="1999-09-26", promo="WWF",
         event="Unforgiven", opponent="Chyna",
         stip="Her pin was reversed to a disqualification win for Jarrett",
         title="WWF Intercontinental Championship"),
    dict(result="L", date="1999-10-17", promo="WWF", landmark=True,
         event="No Mercy, Cleveland", opponent="Chyna",
         stip="Good Housekeeping match, 9:57. His WWF contract had expired the day before",
         title="WWF Intercontinental Championship"),
    dict(result="W", date="1999-12-19", promo="WCW",
         event="Starrcade", opponent="Dustin Rhodes",
         stip="Bunkhouse Brawl", title=""),
    dict(result="W", date="1999-12-20", promo="WCW",
         event="Nitro, Baltimore", opponent="Chris Benoit",
         stip="Ladder match. Second reign", title="WCW United States Heavyweight Championship"),
    dict(result="L", date="2000-02-20", promo="WCW",
         event="SuperBrawl 2000, Daly City", opponent="Sid Vicious & Scott Hall",
         stip="Three-way, Sid retained, 7:40", title="WCW World Heavyweight Championship"),
    dict(result="L", date="2000-03-19", promo="WCW",
         event="Uncensored, Miami", opponent="Sid Vicious",
         stip="Hulk Hogan stopped the count after Jarrett's guitar shot, 7:37",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="2000-04-16", promo="WCW", landmark=True,
         event="Spring Stampede, Chicago", opponent="Diamond Dallas Page",
         stip="Tournament final for the vacant title. Kimberly Page turned on her husband, 15:02",
         title="WCW World Heavyweight Championship"),
    dict(result="L", date="2000-04-24", promo="WCW",
         event="Nitro, Rochester", opponent="Diamond Dallas Page",
         stip="Steel cage. First reign ends at 8 days", title="WCW World Heavyweight Championship"),
    dict(result="L", date="2000-04-26", promo="WCW", type="tag",
         event="Thunder, Syracuse", opponent="Diamond Dallas Page & David Arquette",
         stip="With Eric Bischoff. Arquette pinned Bischoff and took the title",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="2000-05-07", promo="WCW", landmark=True,
         event="Slamboree, Kansas City", opponent="Diamond Dallas Page & David Arquette",
         stip="Triple Cage. Arquette turned on Page with a guitar, 15:29. Second reign",
         title="WCW World Heavyweight Championship"),
    dict(result="L", date="2000-05-15", promo="WCW",
         event="Nitro, Biloxi", opponent="Ric Flair",
         stip="Second reign ends at 8 days", title="WCW World Heavyweight Championship"),
    dict(result="W", date="2000-05-22", promo="WCW",
         event="Nitro, Grand Rapids", opponent="Kevin Nash",
         stip="No holds barred, after Vince Russo awarded him the vacant belt. Third reign",
         title="WCW World Heavyweight Championship"),
    dict(result="L", date="2000-05-24", promo="WCW",
         event="Thunder, Saginaw", opponent="Kevin Nash & Scott Steiner",
         stip="Triangle match", title="WCW World Heavyweight Championship"),
    dict(result="W", date="2000-05-29", promo="WCW",
         event="Nitro, Salt Lake City", opponent="Ric Flair",
         stip="David Flair refereed. Fourth reign, 41 days", title="WCW World Heavyweight Championship"),
    dict(result="L", date="2000-07-09", promo="WCW", landmark=True,
         event="Bash at the Beach, Daytona Beach", opponent="Hulk Hogan",
         stip="Russo had Jarrett lie down without telling him it was a work, 1:19. Hogan left WCW after Russo's promo",
         title="WCW World Heavyweight Championship"),
    dict(result="L", date="2000-07-09", promo="WCW", landmark=True,
         event="Bash at the Beach, Daytona Beach", opponent="Booker T",
         stip="The planned title change, later that night, 13:41",
         title="WCW World Heavyweight Championship"),
    dict(result="L", date="2000-07-19", promo="WCW", type="tag",
         event="Thunder", opponent="Harlem Heat",
         stip="With Rick Steiner. The brothers' last WCW match together", title=""),
    dict(result="L", date="2000-10-02", promo="WCW",
         event="Nitro, Daly City", opponent="Booker T",
         stip="San Francisco 49ers match for the vacant title", title="WCW World Heavyweight Championship"),
    dict(result="L", date="2001-01-14", promo="WCW",
         event="Sin, Indianapolis", opponent="Scott Steiner, Sid Vicious & Road Warrior Animal",
         stip="Four corners. Steiner retained", title="WCW World Heavyweight Championship"),
    dict(result="L", date="2001-03-18", promo="WCW", type="tag",
         event="Greed, Jacksonville", opponent="Dustin Rhodes & Dusty Rhodes",
         stip="With Ric Flair, 9:58. WCW's last pay-per-view", title=""),
    dict(result="W", date="2002-11-20", promo="TNA", landmark=True,
         event="NWA-TNA PPV #22, Nashville", opponent="Ron Killings",
         stip="A masked man's guitar shot, 17:37. First NWA world title",
         title="NWA World Heavyweight Championship"),
    dict(result="L", date="2003-06-11", promo="TNA",
         event="NWA-TNA PPV #49, Nashville", opponent="AJ Styles & Raven",
         stip="Three-way. Russo's guitar shot, then the Styles Clash, 14:00",
         title="NWA World Heavyweight Championship"),
    dict(result="W", date="2003-10-22", promo="TNA",
         event="NWA-TNA PPV #67, Nashville", opponent="AJ Styles",
         stip="A chair, then a belt shot, 12:12. Second reign", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2004-04-21", promo="TNA",
         event="NWA-TNA PPV #91, Nashville", opponent="AJ Styles",
         stip="Steel cage. Crucifix pin, 13:34", title="NWA World Heavyweight Championship"),
    dict(result="W", date="2004-06-02", promo="TNA", landmark=True,
         event="NWA-TNA PPV #97, Nashville", opponent="AJ Styles, Chris Harris, Raven & Ron Killings",
         stip="The first King of the Mountain match. Hung the belt, 20:19. Third reign",
         title="NWA World Heavyweight Championship"),
    dict(result="L", date="2004-12-05", promo="TNA", type="tag",
         event="Turning Point, Orlando", opponent="AJ Styles, Jeff Hardy & Randy Savage",
         stip="With Kevin Nash and Scott Hall as the Kings of Wrestling. Savage's last match", title=""),
    dict(result="W", date="2005-03-13", promo="TNA",
         event="Destination X, Orlando", opponent="Diamond Dallas Page",
         stip="Monty Brown's Pounce, 21:40", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2005-05-15", promo="TNA",
         event="Hard Justice", opponent="AJ Styles",
         stip="Third reign ends", title="NWA World Heavyweight Championship"),
    dict(result="W", date="2005-09-15", promo="IND",
         event="Border City Wrestling", opponent="Raven",
         stip="Fourth reign, won on an outside show", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2005-10-23", promo="TNA", landmark=True,
         event="Bound for Glory, Orlando", opponent="Rhino",
         stip="Rhino replaced the hospitalized Kevin Nash. Gore, 5:30. Tito Ortiz refereed",
         title="NWA World Heavyweight Championship"),
    dict(result="W", date="2005-11-03", promo="TNA",
         event="Impact!", opponent="Rhino",
         stip="Fifth reign", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2006-02-12", promo="TNA",
         event="Against All Odds, Orlando", opponent="Christian",
         stip="The Unprettier", title="NWA World Heavyweight Championship"),
    dict(result="W", date="2006-06-18", promo="TNA",
         event="Slammiversary", opponent="Christian, Abyss, Ron Killings & Sting",
         stip="King of the Mountain. Sixth reign", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2006-10-22", promo="TNA", landmark=True,
         event="Bound for Glory, Plymouth Township", opponent="Sting",
         stip="Title vs career. Lost by submission", title="NWA World Heavyweight Championship"),
    dict(result="W", date="2011-04-17", promo="TNA",
         event="Lockdown", opponent="Kurt Angle",
         stip="Steel cage", title=""),
    dict(result="L", date="2011-05-15", promo="TNA", type="tag",
         event="Sacrifice", opponent="Kurt Angle & Chyna",
         stip="With Karen Jarrett. Lost by submission, 10:19. Chyna's last match", title=""),
    dict(result="L", date="2011-12-11", promo="TNA",
         event="Final Resolution", opponent="Jeff Hardy",
         stip="Steel cage. Storyline firing; in reality he moved to run Ring Ka King in India", title=""),
    dict(result="L", date="2022-07-31", promo="IND", type="tag", landmark=True,
         event="Ric Flair's Last Match, Nashville", opponent="Ric Flair & Andrade El Idolo",
         stip="With Jay Lethal. Flair's farewell, at 73", title=""),
    dict(result="L", date="2022-11-19", promo="AEW", type="tag",
         event="Full Gear", opponent="Sting & Darby Allin",
         stip="No disqualification, with Jay Lethal. Weeks after his AEW debut", title=""),
    dict(result="L", date="2024-08-07", promo="AEW",
         event="Dynamite, Winston-Salem", opponent="Bryan Danielson",
         stip="Anything Goes. Busaiku Knee with a chair, 15:27. Ricky Steamboat raised both arms", title=""),
    dict(result="L", date="2024-09-28", promo="AEW",
         event="Collision: Grand Slam, New York", opponent="Hangman Adam Page",
         stip="Lumberjack strap match. Dead Eye. Air date", title=""),
    dict(result="L", date="2025-01-29", promo="AEW", landmark=True,
         event="Dynamite, Huntsville", opponent="Claudio Castagnoli",
         stip="A win meant a shot at Jon Moxley's AEW World title. Moxley interfered, 10:06", title=""),
    dict(result="L", date="2026-09-18", promo="IND", landmark=True,
         event="CMLL 93rd Aniversario, Arena Mexico", opponent="Blue Panther",
         stip="His CMLL debut, under nine minutes", title=""),
]

DATA = dict(
    slug="jeff-jarrett",
    name="Jeff Jarrett",
    realname="Jeffrey Leonard Jarrett",
    epithet="Double J",
    hook="Record & Legacy",
    art="jeff-jarrett",

    meta_desc=("Jeff Jarrett: Memphis second-generation star, six-time Intercontinental Champion, "
               "four-time WCW World Champion, six-time NWA World Champion, co-founder of TNA and "
               "WWE Hall of Famer. Every title change sourced, status as of November 2026."),
    og_desc=("Double J and the guitar. Six IC reigns, four WCW World titles, Bash at the Beach 2000, "
             "TNA's founder and six-time NWA champion, Hall of Fame 2018. Every row sourced."),
    tw_desc="Jeff Jarrett: 6x IC, 4x WCW World, 6x NWA World, TNA co-founder, WWE Hall of Fame 2018.",

    # ---------------------------------------------------------------- identity bar
    debut_label="DEBUT",
    debut_year="1986",
    height_imp="6&#8242;0&#8243;",
    weight_lb="230",
    world_titles="10",
    vitals_tagline="TNA co-founder",
    support_note="Watch &middot; Shop &middot; Profile",
    sp_items=[
        dict(ic="AEW", title="AEW roster", sub="All Elite Wrestling", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="WS", title="WWE Shop", sub="Legends merchandise · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="WWE", title="Hall of Fame", sub="WWE.com induction recap, 2018", tag="Visit",
             charity=True,
             href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2018/article/jeff-jarrett"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2018 &middot; 6&times; NWA &middot; 4&times; WCW World &middot; TNA co-founder",
    hero_tag="Nashville, Tennessee (billed) &middot; <em>CWA &middot; USWA &middot; WWF &middot; WCW &middot; TNA &middot; AEW &middot; 1986&ndash;</em>",
    now_label="NOW",
    now_bold="Part-time, AEW",
    now_tail=(" &middot; talent-only contract (reported January 2026), pre-show co-host; lost to "
              "Blue Panther in his CMLL debut, September 18, 2026"),
    hstats=[
        dict(value="6", x=True,  label="NWA World Titles"),
        dict(value="4", x=True,  label="WCW World Titles"),
        dict(value="6", x=True,  label="Intercontinental Reigns"),
        dict(value="2002", x=False, label="Co-Founded TNA"),
    ],
    ghost_link="From his father's Memphis territory to founding a national promotion",
    vlabel="Debut 1986 &middot; Hendersonville, Tennessee",
    mono="JJ",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Jeff Jarrett</b> grew up inside the business. His father, Jerry Jarrett, ran the Memphis "
        "territory, and Jeff refereed there before he wrestled. He debuted on April 6, 1986, in a "
        "ten-minute draw with Tony Falk. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">6</span>'
        '<span class="pull-cap">Intercontinental reigns, the first man to hold it five times</span></span>'
        "In the WWF he became \"Double J,\" a heel country singer with The Roadie and a guitar he broke "
        "over people's heads. He won the Intercontinental Championship six times between 1995 and "
        "1999 and was the first man to hold it five times.",

        "He went to WCW twice. The second time, in 2000, he won the WCW World Heavyweight Championship "
        "four times between April 16 and May 29. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1:19</span>'
        '<span class="pull-cap">his match with Hulk Hogan at Bash at the Beach, July 9, 2000</span></span>'
        "At Bash at the Beach on July 9, 2000, Vince Russo had him lie down for Hulk Hogan, who pinned "
        "him in 1:19 and walked out of WCW for good. Later that night Jarrett lost the title to Booker T "
        "in 13:41. In June 2002 he and his father launched NWA-TNA, and he held the NWA World "
        "Heavyweight Championship six times there.",

        "Two points get garbled. First, Chyna beat him for the Intercontinental title once, at No Mercy "
        "on October 17, 1999, a day after his WWF contract expired. Her second reign, at SummerSlam 2000, "
        "had nothing to do with him; an old version of this site's Chyna page dated it to a No Mercy "
        "2000 match with Jarrett, a year after he had left. Second, Wikipedia's biography gives his IC "
        "count as three in one passage, but its own title list shows six reigns, and six is used here.",

        "He was born Jeffrey Leonard Jarrett on July 14, 1967, in Hendersonville, Tennessee, and trained "
        "under Tojo Yamamoto and his father. In Memphis he won the USWA Unified World title three times. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">1999</span>'
        '<span class="pull-cap">WWF tag champion with Owen Hart, January 25</span></span>'
        "In 1999 he held the WWF tag titles with Owen Hart. Eight days after Hart died, Jarrett won the "
        "IC title from The Godfather. He thanked Hart in his Hall of Fame speech in 2018.",

        "After TNA he started Global Force Wrestling in 2014, held the AAA Mega Championship twice, and "
        "worked for WWE as a producer in 2019 and as Senior Vice President of Live Events in 2022. Road "
        "Dogg inducted him into the WWE Hall of Fame on April 6, 2018. He joined AEW in November 2022 as "
        "Director of Business Development. In 2026 he is on a talent-only deal, co-hosts AEW pre-shows, "
        "and made his CMLL debut on September 18, losing to Blue Panther.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "WWF", "WCW", "TNA", "AEW"],
        promo_labels={"IND": "Memphis and other", "WWF": "WWF", "WCW": "WCW", "TNA": "TNA", "AEW": "AEW"},
        stats=[
            ("6&times;", "NWA World reigns"),
            ("4&times;", "WCW World reigns"),
            ("6&times;", "IC reigns"),
            ("3&times;", "WCW US reigns"),
            ("1986",     "Debut"),
            ("2026",     "Latest match"),
        ],
        lead=("A highlight set of dated bouts, from his 1986 debut in Memphis to his CMLL debut in "
              "September 2026. This is not a career count, and no win&ndash;loss total is shown "
              "because none could be verified. Every WCW World, NWA World and Intercontinental title "
              "change he was part of is here. Dates come from title histories and event pages. Where a "
              "taping date and an air date differ, the row says so. Filter by promotion or match type, "
              "sort any column, and turn spoilers on to reveal results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("6&times;", "NWA World Heavyweight"),
            ("4&times;", "WCW World Heavyweight"),
            ("6&times;", "WWF Intercontinental"),
            ("2018",     "WWE Hall of Fame"),
        ],
        lead=("Counts and day totals follow the Wikipedia title lists. Where WWE recognizes a different "
              "length or date, the row says so. Over 80 reigns in all, per Wikipedia; that total is not "
              "counted independently here."),
        rows=[
            dict(ic="NWA", name="NWA World Heavyweight Championship", count="6",
                 sub="November 20, 2002, from Ron Killings &middot; October 22, 2003, from AJ Styles "
                     "&middot; June 2, 2004, first King of the Mountain &middot; September 15, 2005, from "
                     "Raven at a Border City Wrestling show &middot; November 3, 2005, from Rhino on Impact! "
                     "&middot; June 18, 2006, King of the Mountain at Slammiversary. Lost to Sting at Bound "
                     "for Glory 2006. A 2005 loss to Ray Gonzalez in Puerto Rico was never recognized"),
            dict(ic="WCW", name="WCW World Heavyweight Championship", count="4",
                 sub="April 16, 2000, Spring Stampede, over Diamond Dallas Page (8 days) &middot; May 7, "
                     "2000, Slamboree triple cage (8) &middot; May 22, 2000, Nitro, over Kevin Nash (1; WWE "
                     "says 2) &middot; May 29, 2000, Nitro, over Ric Flair (41). Lost to Booker T at Bash at "
                     "the Beach"),
            dict(ic="IC", name="WWF Intercontinental Championship", count="6",
                 sub="January 22, 1995, Royal Rumble, from Razor Ramon &middot; April 26, 1995, from Bob "
                     "Holly &middot; May 21, 1995, Trois-Rivieres (WWE says May 22) &middot; May 25, 1999, "
                     "from The Godfather (aired May 31) &middot; July 25, 1999, Fully Loaded, from Edge "
                     "&middot; August 22, 1999, SummerSlam, from D'Lo Brown. Lost to Chyna at No Mercy 1999"),
            dict(ic="US", name="WCW United States Heavyweight Championship", count="3",
                 sub="June 9, 1997, from Dean Malenko (73 days) &middot; December 20, 1999, ladder match "
                     "over Chris Benoit (27) &middot; January 17, 2000, awarded by Kevin Nash (84). The last "
                     "reign ended when every WCW title was vacated on April 10, 2000"),
            dict(ic="TAG", name="WWF Tag Team Championship", count="1",
                 sub="With Owen Hart, January 25, 1999, from Ken Shamrock and the Big Boss Man &middot; kept "
                     "at WrestleMania XV &middot; lost to Kane and X-Pac (aired April 5, 1999)"),
            dict(ic="EU", name="WWF European Championship", count="1",
                 sub="Won with the IC title from D'Lo Brown at SummerSlam, August 22, 1999"),
            dict(ic="AAA", name="AAA Mega Championship", count="2",
                 sub="June 18, 2011, Triplemania XIX, from El Zorro (274 days) &middot; June 3, 2018, Verano "
                     "de Escandalo three-way, lost to Fenix at Triplemania XXVI"),
            dict(ic="NA", name="NWA North American Heavyweight Championship", count="1",
                 sub="Won the vacant title from Barry Windham in the WWF, 1998; stripped in March 1998"),
            dict(ic="USW", name="USWA Unified World Heavyweight Championship", count="3",
                 sub="Third reign from Jerry Lawler on April 20, 1996. He also held the USWA Southern title "
                     "nine or ten times and the USWA tag titles 14 or 15 times; Wikipedia gives both counts"),
            dict(ic="HOF", name="Halls of Fame", count="3",
                 sub="TNA (2015) &middot; WWE (2018, inducted by Road Dogg) &middot; George Tragos/Lou Thesz, "
                     "Frank Gotch Award (2026)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="The partners and groups around him, from Memphis to AEW.",
        cards=[
            dict(era="WCW &middot; 1997", name="The Four Horsemen",
                 members="An associate, not a full member",
                 desc="Aligned with the group after cheating to beat Benoit at Starrcade and McMichael at "
                      "SuperBrawl VII."),
            dict(era="WWF &middot; 1998&ndash;99", name="Jarrett and Owen Hart",
                 members="Owen Hart, with Debra",
                 desc="WWF Tag Team Champions from January 25, 1999, keeping the titles at WrestleMania XV."),
            dict(era="WCW &middot; 1999&ndash;2000", name="nWo 2000",
                 members="Bret Hart, Kevin Nash, Scott Hall",
                 desc="The reformed nWo of December 1999, in Vince Russo's first WCW run."),
            dict(era="TNA &middot; 2004", name="The Kings of Wrestling",
                 members="Kevin Nash, Scott Hall",
                 desc="Lost to AJ Styles, Jeff Hardy and Randy Savage at Turning Point on December 5, 2004, "
                      "Savage's last match."),
            dict(era="TNA &middot; 2010&ndash;11", name="Immortal",
                 members="Hulk Hogan, Eric Bischoff, Bully Ray, Jeff Hardy and others",
                 desc="Joined in October 2010."),
            dict(era="NJPW &middot; 2014", name="Bullet Club",
                 members="Joined in August 2014",
                 desc="Part of the Global Force Wrestling and New Japan working agreement."),
            dict(era="AEW &middot; 2022&ndash;24", name="Jarrett's AEW group",
                 members="Jay Lethal, Sonjay Dutt, Satnam Singh, Karen Jarrett",
                 desc="Formed when he attacked Darby Allin on his AEW debut, November 2, 2022."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="A promoter's son, a singing heel, a world champion and a promoter himself.",
        cards=[
            dict(mono="JJ", era="Memphis &middot; 1986&ndash;93", name="Jeff Jarrett",
                 desc="Jerry Jarrett's son, first a referee, then a babyface and a prolific tag champion "
                      "in the CWA and USWA."),
            dict(mono="DJ", era="WWF &middot; 1993&ndash;95", name="Double J",
                 desc="The heel country singer with The Roadie. With My Baby Tonight, at In Your House 2, "
                      "turned out to be lip-synced; The Roadie had sung it."),
            dict(mono="NW", era="WWF &middot; 1997&ndash;98", name="The worked shoot",
                 desc="Returned on Raw on October 20, 1997 with a speech aimed at Eric Bischoff and Vince "
                      "McMahon, then carried the NWA North American title."),
            dict(mono="CO", era="WCW &middot; 1999&ndash;2000", name="The Chosen One",
                 desc="His WCW name from 1999, in the nWo 2000 era. Four-time WCW World Champion in 2000."),
            dict(mono="KM", era="TNA &middot; 2002&ndash;06", name="King of the Mountain",
                 desc="The founder and top heel, winning the title-hanging match he would become known for."),
            dict(mono="LO", era="AEW &middot; 2022&ndash;", name="The Last Outlaw",
                 desc="A veteran heel with Jay Lethal and Karen Jarrett, later a pre-show host."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From refereeing his father's shows to running his own.",
        rows=[
            dict(year="1986", title="Debut", desc="Draws with Tony Falk in the CWA on April 6. Named AWA Rookie of the Year."),
            dict(year="1992", title="First WWF match", desc="Beats Kamala by DQ at the Memphis Pyramid on August 9. Shares PWI Feud of the Year with Jerry Lawler against The Moondogs."),
            dict(year="1993", title="Double J", desc="Debuts on WWF TV on October 23 as a heel country singer."),
            dict(year="1995", title="Intercontinental Champion", desc="Beats Razor Ramon at the Royal Rumble, wins the held-up title from Bob Holly, trades it with Ramon in May and loses to Shawn Michaels at In Your House 2."),
            dict(year="1996", title="Back to Memphis", desc="Leaves the WWF in February. Wins the USWA Unified World title from Jerry Lawler on April 20. Signs with WCW in October."),
            dict(year="1997", title="WCW and back", desc="Wins the WCW US title from Dean Malenko on June 9, loses it to Steve McMichael on August 21, and returns to Raw on October 20."),
            dict(year="1998", title="Singer again", desc="Revives the country gimmick in March and loses his hair to X-Pac at SummerSlam."),
            dict(year="1999", title="Owen, the IC title, Chyna", desc="Wins the tag titles with Owen Hart on January 25. Wins the IC title three times after Hart's death, loses it to Chyna at No Mercy on October 17, and returns to WCW the next night."),
            dict(year="2000", title="Four world titles", desc="Wins the WCW title four times between April 16 and May 29. Lies down for Hulk Hogan and loses to Booker T at Bash at the Beach on July 9."),
            dict(year="2001", title="End of WCW", desc="Loses with Ric Flair at Greed on March 18, WCW's last PPV. Wins the WWA world title on its overseas tours."),
            dict(year="2002", title="TNA", desc="Launches NWA-TNA with his father in June. Wins the NWA World title from Ron Killings on November 20."),
            dict(year="2004", title="King of the Mountain", desc="Loses the title to AJ Styles in a cage on April 21 and wins it back in the first King of the Mountain match on June 2."),
            dict(year="2005", title="Three reigns", desc="Beats DDP at Destination X, loses to Styles at Hard Justice, wins the title back from Raven in September, loses it to Rhino at Bound for Glory and regains it on November 3."),
            dict(year="2006", title="Sting", desc="Loses to Christian at Against All Odds, wins King of the Mountain at Slammiversary, and loses to Sting at Bound for Glory on October 22."),
            dict(year="2007", title="Loss", desc="His wife Jill dies of breast cancer on May 23. He returns in April and later wins PWI's Most Inspirational award."),
            dict(year="2010", title="Karen and Immortal", desc="Marries Karen Jarrett on August 21. Joins Immortal in October."),
            dict(year="2011", title="Angle and AAA", desc="Beats Kurt Angle in a cage at Lockdown, wins the AAA Mega title at Triplemania XIX, and loses a cage match to Jeff Hardy in December."),
            dict(year="2014", title="Global Force Wrestling", desc="Announces GFW on April 7 and joins Bullet Club in August."),
            dict(year="2015", title="TNA Hall of Fame", desc="Wins the King of the Mountain title at Slammiversary XIII and enters the TNA Hall of Fame."),
            dict(year="2017", title="Impact and GFW", desc="Returns to Impact in January. The relationship ends in October."),
            dict(year="2018", title="WWE Hall of Fame", desc="Inducted by Road Dogg on April 6. Holds the AAA Mega title again from June 3 to August 25."),
            dict(year="2019", title="WWE producer", desc="Joins WWE backstage in January and the creative team in March."),
            dict(year="2022", title="Flair, WWE, AEW", desc="Loses Ric Flair's Last Match on July 31. Serves as WWE's SVP of Live Events from May to August. Debuts in AEW on November 2."),
            dict(year="2024", title="Final contract", desc="Loses to Bryan Danielson on August 7 and Hangman Adam Page in a strap match. Signs a storyline final one-year deal."),
            dict(year="2025", title="Title shot denied", desc="Loses to Claudio Castagnoli on January 29 with an AEW World title shot at stake. The MJF storyline ends."),
            dict(year="2026", title="Talent role, CMLL", desc="Moves to a talent-only AEW deal, co-hosts pre-shows, wins a Grand Slam Mexico dark tag on August 5, and loses to Blue Panther in his CMLL debut on September 18."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men and women across the ring for his biggest nights.",
        cards=[
            dict(name="Razor Ramon", slug="razor-ramon",
                 desc="Took his IC title at the 1995 Royal Rumble, kept it at WrestleMania XI by DQ, and "
                      "traded it with him in May 1995."),
            dict(name="Shawn Michaels", slug="shawn-michaels",
                 desc="Took the IC title from him at In Your House 2 in Nashville on July 23, 1995."),
            dict(name="Chyna", slug="chyna",
                 desc="Beat her by reversed decision at Unforgiven 1999 and lost the IC title to her at No "
                      "Mercy. They met again in TNA in 2011."),
            dict(name="Diamond Dallas Page", slug="diamond-dallas-page",
                 desc="Beat him for the vacant WCW title in 2000, lost it to him in a cage, won it back at "
                      "Slamboree, and beat him for the NWA title in 2005."),
            dict(name="Booker T", slug="booker-t",
                 desc="Lost the WCW title to him at Bash at the Beach 2000 and again in a 49ers match on "
                      "October 2, 2000."),
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="The 1:19 match at Bash at the Beach 2000 that ended Hogan's WCW career."),
            dict(name="AJ Styles", slug="aj-styles",
                 desc="Traded the NWA title with him four times between 2003 and 2005."),
            dict(name="Sting", slug="sting",
                 desc="Lost the NWA title to him at Bound for Glory 2006 and faced him again at AEW Full "
                      "Gear 2022."),
            dict(name="Kurt Angle", slug="kurt-angle",
                 desc="A 2008 to 2011 TNA feud that drew in Karen Jarrett. Jarrett won their Lockdown 2011 "
                      "cage match."),
            dict(name="Ric Flair", slug="ric-flair",
                 desc="Traded the WCW title with him in May 2000, partnered him at Greed, and lost Flair's "
                      "Last Match in 2022."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Business",
        lead="A song, a podcast and the companies he started or bought into.",
        rows=[
            dict(when="1995", title="With My Baby Tonight", kind="Song",
                 desc="Performed at In Your House 2. The Roadie later revealed it was lip-synced."),
            dict(when="2002", title="NWA-TNA", kind="Company",
                 desc="Co-founded with his father, Jerry Jarrett, in June 2002."),
            dict(when="2014", title="Global Force Wrestling", kind="Company",
                 desc="Announced April 7, 2014. Its lawsuit against Impact's parent Anthem settled in January 2021."),
            dict(when="2023", title="AEW House Rules", kind="Live events",
                 desc="Helped launch AEW's house show brand. The first event was in Troy, Ohio, on March 18, 2023."),
            dict(when="2025", title="Acclaim Entertainment", kind="Investor",
                 desc="An investor in the revived video game publisher, announced March 4, 2025."),
            dict(when="2026", title="Nashville Kats", kind="Ownership",
                 desc="Joined the arena football team's ownership and management group in March 2026."),
            dict(when="Current", title="My World with Jeff Jarrett", kind="Podcast",
                 desc="His podcast, where he discusses AEW, WWE and his own career."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What he did that holds up, with the counting rules.",
        stats=[
            ("10", "World titles (NWA + WCW)"),
            ("5",  "First to five IC reigns"),
            ("80+", "Reigns, per Wikipedia"),
        ],
        rows=[
            dict(name="First five-time WWF Intercontinental Champion",
                 sub="Fifth reign at Fully Loaded, July 25, 1999. He added a sixth at SummerSlam."),
            dict(name="Four WCW World Heavyweight reigns in 2000",
                 sub="All four began between April 16 and May 29, 2000."),
            dict(name="Six NWA World Heavyweight reigns",
                 sub="All in TNA, 2002 to 2006. An unrecognized 2005 change in Puerto Rico is not counted."),
            dict(name="Co-founded NWA-TNA in 2002 and Global Force Wrestling in 2014",
                 sub="GFW was announced April 7, 2014."),
            dict(name="Won the first King of the Mountain match",
                 sub="June 2, 2004, NWA-TNA PPV #97."),
            dict(name="WWE Hall of Fame 2018, TNA Hall of Fame 2015",
                 sub="Plus the George Tragos/Lou Thesz Hall of Fame's Frank Gotch Award in 2026."),
            dict(name="PWI Most Inspirational Wrestler, 2007",
                 sub="The year his wife Jill died. PWI Feud of the Year 1992 and AWA Rookie of the Year 1986."),
        ],
        footnote=("No career win-loss total appears on this page; none could be verified. The Wrestling "
                  "Observer named him Most Overrated in 2005."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Jeff_Jarrett"),
        dict(k="WWE.com", v="Hall of Fame 2018 induction",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2018/article/jeff-jarrett"),
        dict(k="Wikipedia", v="WCW World title history",
             href="https://en.wikipedia.org/wiki/List_of_WCW_World_Heavyweight_Champions"),
        dict(k="Wikipedia", v="Intercontinental title history",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Intercontinental_Champions"),
        dict(k="Brad Garoon", v="NWA title history in TNA",
             href="https://bradgaroon.com/2016/09/21/history-of-the-nwa-championship-part-4-total-nonstop-action/"),
        dict(k="Wrestling Inc", v="CMLL debut and current role, October 2026",
             href="https://www.wrestlinginc.com/2296377/aew-jeff-jarrett-defends-cmll-appearance/"),
        dict(k="ITR Wrestling", v="Talent-only AEW status, 2026",
             href="https://itrwrestling.com/news/jeff-jarretts-aew-status-seems-to-have-changed-drastically/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/jeff-jarrett.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Jeff Jarrett found TNA?",
            a="Yes. He and his father, Jerry Jarrett, launched NWA-TNA in June 2002. The NWA gave the new "
              "company control of its world heavyweight and world tag team titles.",
            q_ld="Did Jeff Jarrett found TNA?",
            a_ld="Yes. Jeff Jarrett and his father, Jerry Jarrett, launched NWA: Total Nonstop Action (TNA) "
                 "in June 2002, with creative control of the NWA World Heavyweight and World Tag Team "
                 "championships."),
        dict(
            q="How many times was Jeff Jarrett NWA World Heavyweight Champion?",
            a="Six recognized reigns, all in TNA between November 20, 2002 and October 22, 2006, when he "
              "lost to Sting at Bound for Glory. A 2005 loss to Ray Gonzalez in Puerto Rico was never "
              "recognized by TNA.",
            q_ld="How many times was Jeff Jarrett NWA World Heavyweight Champion?",
            a_ld="Jeff Jarrett held the NWA World Heavyweight Championship six times in TNA, from his first "
                 "win over Ron Killings on November 20, 2002 to his loss to Sting at Bound for Glory on "
                 "October 22, 2006."),
        dict(
            q="How many times was Jeff Jarrett WCW World Heavyweight Champion?",
            a="Four, all in 2000: Spring Stampede on April 16, Slamboree on May 7, and Nitro on May 22 and "
              "May 29. The last reign lasted 41 days and ended at Bash at the Beach.",
            q_ld="How many times was Jeff Jarrett WCW World Heavyweight Champion?",
            a_ld="Jeff Jarrett was WCW World Heavyweight Champion four times in 2000, beginning April 16 "
                 "(Spring Stampede), May 7 (Slamboree), May 22 (Nitro) and May 29 (Nitro). Booker T ended "
                 "the fourth reign at Bash at the Beach on July 9, 2000."),
        dict(
            q="What happened at Bash at the Beach 2000?",
            a="Vince Russo told Hulk Hogan that Jarrett would lie down for him, and Jarrett was not told it "
              "was a work. Hogan pinned him in 1:19. Russo then cut a promo saying Hogan would never be "
              "back, Hogan left WCW and sued, and Jarrett lost the official title to Booker T later that "
              "night.",
            q_ld="What happened between Jeff Jarrett and Hulk Hogan at Bash at the Beach 2000?",
            a_ld="At Bash at the Beach on July 9, 2000, Vince Russo had Jeff Jarrett lie down so Hulk Hogan "
                 "could pin him for the WCW title in 1:19. Russo's angry promo afterward led Hogan to leave "
                 "WCW and file a defamation lawsuit. Jarrett then lost the title to Booker T in 13:41."),
        dict(
            q="How many times was Jeff Jarrett Intercontinental Champion?",
            a="Six: three times in 1995 and three times in 1999. He was the first man to hold it five times. "
              "Chyna ended the sixth reign at No Mercy on October 17, 1999.",
            q_ld="How many times was Jeff Jarrett Intercontinental Champion?",
            a_ld="Jeff Jarrett held the WWF Intercontinental Championship six times, three in 1995 and three "
                 "in 1999, and was the first five-time champion. Chyna beat him for it at No Mercy on "
                 "October 17, 1999."),
        dict(
            q="Why did Jeff Jarrett lose to Chyna at No Mercy 1999?",
            a="He was leaving the WWF. His contract expired the day before No Mercy, and he wrestled anyway, "
              "dropping the IC title to Chyna in a Good Housekeeping match. She became the first woman to "
              "hold it. He was on WCW Nitro the next night.",
            q_ld="Why did Jeff Jarrett lose the Intercontinental title to Chyna?",
            a_ld="Jeff Jarrett's WWF contract expired one day before No Mercy on October 17, 1999. He "
                 "wrestled the scheduled match anyway and lost the Intercontinental Championship to Chyna, "
                 "the first woman to win it, then returned to WCW on October 18."),
        dict(
            q="Who was The Roadie?",
            a="Jarrett's roadie and sidekick in the 1995 WWF, later known as Road Dogg. The Roadie revealed "
              "that he, not Jarrett, had sung With My Baby Tonight. Road Dogg inducted Jarrett into the WWE "
              "Hall of Fame in 2018.",
            q_ld="Who was Jeff Jarrett's Roadie?",
            a_ld="The Roadie was Jeff Jarrett's sidekick in the WWF in 1995, the wrestler later known as Road "
                 "Dogg. He revealed that Jarrett had lip-synced With My Baby Tonight, and he inducted "
                 "Jarrett into the WWE Hall of Fame on April 6, 2018."),
        dict(
            q="When was Jeff Jarrett inducted into the WWE Hall of Fame?",
            a="April 6, 2018, during WrestleMania 34 weekend. Road Dogg inducted him, and he thanked Owen "
              "Hart in his speech.",
            q_ld="When was Jeff Jarrett inducted into the WWE Hall of Fame?",
            a_ld="Jeff Jarrett was inducted into the WWE Hall of Fame on April 6, 2018, during WrestleMania "
                 "34 weekend, by Road Dogg."),
        dict(
            q="What is Jeff Jarrett's role in AEW?",
            a="He joined in November 2022 as Director of Business Development and helped launch AEW's House "
              "Rules events. In January 2026 Fightful reported he is now under contract only as a talent. "
              "He co-hosts pay-per-view pre-shows and wrestles occasionally.",
            q_ld="What is Jeff Jarrett's role in AEW?",
            a_ld="Jeff Jarrett joined AEW in November 2022 as Director of Business Development. As of 2026 "
                 "he is reported to be under a talent-only contract, wrestles occasionally and co-hosts AEW "
                 "pay-per-view pre-shows."),
        dict(
            q="What is Jeff Jarrett doing in 2026?",
            a="He is 59 and still wrestles now and then. He won a dark tag match at AEW Grand Slam Mexico "
              "on August 5 and lost to Blue Panther in his CMLL debut at the 93rd Aniversario on September "
              "18. He also joined the Nashville Kats' ownership group in March.",
            q_ld="What is Jeff Jarrett doing in 2026?",
            a_ld="As of November 9, 2026, Jeff Jarrett is on a talent-only AEW contract and co-hosts AEW "
                 "pre-shows. He made his CMLL debut on September 18, 2026, losing to Blue Panther, and "
                 "joined the Nashville Kats arena football ownership group in March 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Jeffrey Leonard Jarrett"),
        dict(label="Born", value="July 14, 1967", sub="Hendersonville, Tennessee &middot; age 59"),
        dict(label="Billed from", value="Nashville, Tennessee"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm (billed)"),
        dict(label="Weight", value="230 lb", sub="104 kg (billed)"),
        dict(label="Debut", value="April 6, 1986", sub="CWA, draw with Tony Falk"),
        dict(label="Trained by", value="Tojo Yamamoto &middot; Jerry Jarrett"),
        dict(label="Finisher", value="The Stroke", sub="plus the guitar shot"),
        dict(label="Father", value="Jerry Jarrett", sub="Memphis promoter, TNA co-founder"),
        dict(label="Latest match", value="September 18, 2026", sub="CMLL, lost to Blue Panther"),
        dict(label="Hall of Fame", value="WWE Class of 2018", sub="inducted by Road Dogg"),
        dict(label="Also known as", value="Double J &middot; The Chosen One &middot; The Last Outlaw"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1967-07-14",
    bornplace="Hendersonville, Tennessee",
    nationality="United States",
    height_cm=183,
    weight_kg=104,
    ld=dict(
        alternateName=["Double J", "Jeffrey Leonard Jarrett", "The Chosen One", "The Last Outlaw"],
        award=["WWE Hall of Fame (Class of 2018)",
               "TNA Hall of Fame (2015)",
               "NWA World Heavyweight Champion (6 times)",
               "WCW World Heavyweight Champion (4 times)",
               "WWF Intercontinental Championship (6 reigns)",
               "WCW United States Heavyweight Championship (3 reigns)",
               "WWF Tag Team Championship (1 reign, with Owen Hart)",
               "WWF European Championship (1 reign)",
               "AAA Mega Championship (2 reigns)"],
        knowsAbout=["Professional wrestling", "TNA", "WCW", "WWF", "AEW", "Wrestling promotion"],
        description="Jeff Jarrett, born Jeffrey Leonard Jarrett, is an American professional wrestler and "
                    "promoter. A second-generation Memphis star, he held the WWF Intercontinental title six "
                    "times, the WCW World Heavyweight title four times and the NWA World Heavyweight title "
                    "six times, co-founded TNA in 2002 and Global Force Wrestling in 2014, and was inducted "
                    "into the WWE Hall of Fame in 2018.",
        sameAs=["https://en.wikipedia.org/wiki/Jeff_Jarrett"],
    ),
)
