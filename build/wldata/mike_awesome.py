# -*- coding: utf-8 -*-
"""Mike Awesome - dossier data.

Compiled November 9, 2026, from data/mike-awesome.md (every fact there carries a
URL). New page; there was no old Wrestle Lore page to harvest. Michael Alfonso
died on February 17, 2007, at 42. This is a memorial page: the "now" fields
describe his death and legacy and invent no activity. The cause is stated once,
briefly, as contemporary reports gave it; no medical examiner ruling was found.

Deliberate omissions:
  * No Signature section. No star rating for any Awesome match was found in an
    opened source.
  * No walk-out band. His entrance theme was not verified.
  * No social links and no pulse section: he died before either existed.
  * No career win-loss total. Cagematch is JS-gated; record.total is the row count.
  * No WCW Hardcore Championship. The assignment listed one, but no source shows
    a reign; his Hardcore title was the WWF's, in 2001. The overview's correction
    paragraph explains this.
  * Undated or result-less bouts (1994 ECW debut, January 1997 House Party,
    Fall Spectacular 1997 title loss, Spring Stampede 2000, the Hogan pin, the
    TNA debut, the MLW title) are in the prose, not the record table.
  * WRR's report that WCW paid ECW $500,000 to use him is single-source and is
    left off the page.
"""

ROWS = [
    # ---- FMW (as The Gladiator)
    dict(result="W", date="1995-09-26", promo="FMW", landmark=True,
         event="FMW Grand Slam Tournament final", opponent="Hayabusa",
         stip="Wins the tournament and his first Brass Knuckles title", title="FMW Brass Knuckles Heavyweight"),
    dict(result="W", date="1996-05-27", promo="FMW", landmark=True,
         event="FMW", opponent="Super Leather",
         stip="Second reign begins; 489 days, the title record", title="FMW Brass Knuckles Heavyweight"),
    dict(result="W", date="1996-12-11", promo="FMW",
         event="FMW", opponent="Wing Kanemura",
         stip="Adds the Independent title; Double Champion", title="FMW Independent Heavyweight"),
    dict(result="W", date="1997-02-18", promo="FMW",
         event="FMW", opponent="Masato Tanaka",
         stip="Double Championship defense", title="FMW Double Championship"),
    dict(result="L", date="1997-04-29", promo="FMW", type="tag",
         event="FMW 8th Anniversary Show", opponent="Atsushi Onita, Masato Tanaka & Kanemura",
         stip="Six-man, with Terry Funk and Cactus Jack", title=""),
    # ---- ECW
    dict(result="L", date="1998-08-02", promo="ECW",
         event="Heat Wave 1998, Dayton", opponent="Masato Tanaka",
         stip="Singles, 11:49", title=""),
    dict(result="W", date="1999-09-19", promo="ECW", landmark=True,
         event="Anarchy Rulz 1999, Villa Park", opponent="Taz & Masato Tanaka",
         stip="Three-way dance; title change, ends Taz's 252-day reign",
         title="ECW World Heavyweight Championship"),
    dict(result="W", date="1999-11-07", promo="ECW",
         event="November to Remember 1999, Buffalo", opponent="Masato Tanaka",
         stip="Title defense, 12:26; top-rope Awesome Bomb", title="ECW World Heavyweight Championship"),
    dict(result="W", date="1999-11-13", promo="ECW",
         event="Hardcore TV", opponent="Taz",
         stip="Title rematch", title="ECW World Heavyweight Championship"),
    dict(result="L", date="1999-12-17", promo="ECW", landmark=True,
         event="ECW on TNN taping, Nashville", opponent="Masato Tanaka",
         stip="Title change after 89 days; aired December 24", title="ECW World Heavyweight Championship"),
    dict(result="W", date="1999-12-23", promo="ECW", landmark=True,
         event="ECW on TNN taping, White Plains", opponent="Masato Tanaka",
         stip="Regains the title after six days; aired December 31", title="ECW World Heavyweight Championship"),
    dict(result="W", date="2000-01-09", promo="ECW",
         event="Guilty as Charged 2000, Birmingham", opponent="Spike Dudley",
         stip="Main event; Awesome Bomb off the top rope through a table, 14:10",
         title="ECW World Heavyweight Championship"),
    dict(result="W", date="2000-03-04", promo="ECW", type="tag",
         event="ECW Arena, Philadelphia", opponent="Tommy Dreamer & Masato Tanaka",
         stip="Tag, with Raven; title change", title="ECW World Tag Team Championship"),
    dict(result="L", date="2000-03-12", promo="ECW", type="tag",
         event="Living Dangerously 2000, Danbury",
         opponent="Lance Storm & Justin Credible; Tommy Dreamer & Masato Tanaka",
         stip="Three-way dance, with Raven; the Impact Players win", title="ECW World Tag Team Championship"),
    dict(result="L", date="2000-04-13", promo="ECW", landmark=True,
         event="ECW on TNN taping, Indianapolis", opponent="Taz",
         stip="Loses the title after 112 days, three days after his WCW debut; aired April 14",
         title="ECW World Heavyweight Championship"),
    # ---- WCW
    dict(result="L", date="2000-05-15", promo="WCW",
         event="Nitro", opponent="Kevin Nash",
         stip="Stretcher match", title=""),
    dict(result="W", date="2000-06-11", promo="WCW",
         event="The Great American Bash 2000", opponent="Diamond Dallas Page",
         stip="Ambulance match", title=""),
    dict(result="L", date="2000-06-26", promo="WCW",
         event="Nitro", opponent="Kevin Nash",
         stip="Singles", title=""),
    dict(result="L", date="2000-07-10", promo="WCW",
         event="Nitro", opponent="Booker T",
         stip="First challenger of Booker's reign", title="WCW World Heavyweight Championship"),
    dict(result="L", date="2000-07-18", promo="WCW", landmark=True,
         event="Nitro, Auburn Hills", opponent="Lance Storm",
         stip="Tournament final for the vacant title", title="WCW United States Championship"),
    dict(result="L", date="2000-08-13", promo="WCW",
         event="New Blood Rising, Vancouver", opponent="Lance Storm",
         stip="Canadian Rules match, Jacques Rougeau as enforcer, 11:28", title="WCW United States Championship"),
    dict(result="W", date="2000-09-17", promo="WCW",
         event="Fall Brawl 2000, Buffalo", opponent="Jeff Jarrett",
         stip="Bunkhouse Brawl, 9:04", title=""),
    dict(result="W", date="2000-12-17", promo="WCW", landmark=True,
         event="Starrcade 2000", opponent="Bam Bam Bigelow",
         stip="Ambulance match", title=""),
    dict(result="L", date="2000-12-18", promo="WCW",
         event="Nitro", opponent="Jeff Jarrett",
         stip="Tournament match for a WCW World title shot", title=""),
    dict(result="L", date="2001-01-15", promo="WCW",
         event="Nitro", opponent="Konnan",
         stip="Hair vs. hair; Konnan replaced Billy Kidman; Awesome's mullet is cut", title=""),
    dict(result="W", date="2001-03-18", promo="WCW", type="tag",
         event="Greed 2001, the last WCW pay-per-view", opponent="Konnan & Hugh Morrus",
         stip="Tag, with Lance Storm", title=""),
    dict(result="L", date="2001-03-26", promo="WCW", type="tag", landmark=True,
         event="Nitro, the final episode", opponent="Chuck Palumbo & Sean O'Haire",
         stip="Tag, with Lance Storm", title="WCW World Tag Team Championship"),
    # ---- WWF / WWE
    dict(result="W", date="2001-06-25", promo="WWE", landmark=True,
         event="Raw", opponent="Rhyno",
         stip="Main-roster debut; wins the title under the 24/7 rule", title="WWF Hardcore Championship"),
    dict(result="L", date="2001-07-12", promo="WWE",
         event="SmackDown", opponent="Jeff Hardy",
         stip="Title change after Edge interferes", title="WWF Hardcore Championship"),
    dict(result="W", date="2001-07-16", promo="WWE",
         event="Raw", opponent="Edge",
         stip="Singles", title=""),
    dict(result="L", date="2001-07-22", promo="WWE", type="tag",
         event="Invasion 2001", opponent="Edge & Christian",
         stip="Tag, with Lance Storm; his WWF pay-per-view debut", title=""),
    # ---- TNA
    dict(result="L", date="2003-05-14", promo="TNA",
         event="TNA weekly pay-per-view", opponent="Mike Sanders",
         stip="Tables match; his last TNA match", title=""),
    # ---- WWE's ECW reunion
    dict(result="W", date="2005-06-12", promo="WWE", landmark=True,
         event="ECW One Night Stand 2005", opponent="Masato Tanaka",
         stip="Awesome Bomb through a table, then the Awesome Splash", title=""),
]

DATA = dict(
    slug="mike-awesome",
    name="Mike Awesome",
    realname="Michael Lee Alfonso",
    epithet="The Gladiator",
    hook="Record, Titles & the Tanaka Wars",
    art="mike-awesome",

    meta_desc=("Mike Awesome (1965&ndash;2007): FMW's Gladiator, two-time ECW World Heavyweight "
               "Champion, the champion who jumped to WCW in April 2000, WWF Hardcore Champion, and "
               "Masato Tanaka's great rival. Full sourced record and career."),
    og_desc=("The Gladiator in FMW, two ECW World title reigns, the Taz switch in Indianapolis, the "
             "WCW gimmicks, the WWF Hardcore title and One Night Stand 2005, all sourced."),
    tw_desc="Mike Awesome: FMW's Gladiator, two-time ECW World Champion, and Masato Tanaka's great rival.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1989",
    height_imp="6&#8242;6&#8243;",
    weight_lb="292",
    vitals_tagline="The Gladiator",
    support_note="Official &middot; Reference",
    sp_items=[
        dict(ic="WWE", title="Mike Awesome passes away", sub="WWE.com", tag="Read",
             href="https://wwe.com/inside/news/archive/mikeawesomepasses"),
        dict(ic="WP", title="Career reference", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Mike_Awesome"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Two-time ECW World Heavyweight Champion &middot; FMW Double Champion &middot; WWF Hardcore Champion",
    hero_tag="Tampa, Florida &middot; <em>FMW &middot; ECW &middot; WCW &middot; WWF &middot; 1989&ndash;2006</em>",
    now_label="1965&ndash;2007",
    now_bold="Died February 17, 2007, at 42",
    now_tail=(" &middot; at his home in Tampa, Florida &middot; not in the Hardcore Hall of Fame, and no "
              "Hall of Fame induction found as of November 9, 2026"),
    hstats=[
        dict(value="2",   x=True,  label="ECW World Reigns"),
        dict(value="201", x=False, label="Days as ECW Champion"),
        dict(value="489", x=False, label="Day FMW Title Reign"),
        dict(value="17",  x=False, label="Years in the Ring"),
    ],
    ghost_link="From FMW's Gladiator to the champion who left ECW",
    vlabel="Est. 1989 &middot; Tampa, Florida",
    mono="MA",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Mike Awesome</b> was a 6-foot-6, 292-pound man who moved like a much smaller one. "
        "Michael Alfonso trained under Steve Keirn in Tampa, debuted in 1989, and became a star in "
        "Japan first. In FMW he wrestled as The Gladiator, won the Brass Knuckles Heavyweight "
        "title twice, and held it for 489 days in his second reign, the longest run in the title's "
        "history. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">489</span>'
        '<span class="pull-cap">days as FMW Brass Knuckles Heavyweight Champion, 1996&ndash;1997, the title record</span></span>'
        "That reign ran into his series with Masato Tanaka. Awesome kept the Double Championship "
        "against him in February 1997, and Tanaka took it from him at Fall Spectacular that "
        "September. The two men carried the feud to ECW, and WWE.com later called their matches "
        "among the most memorable in that company's history.",

        "In ECW he won the ECW World Heavyweight Championship twice. The first came at Anarchy "
        "Rulz on September 19, 1999, in a three-way dance that ended Taz's 252-day reign. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">ECW World Heavyweight Championship reigns, 89 and 112 days</span></span>'
        "He beat Tanaka at November to Remember, lost the belt to him at a TV taping in Nashville "
        "on December 17, and took it back six days later in White Plains. With Judge Jeff Jones "
        "in his corner he beat Spike Dudley in the main event of Guilty as Charged 2000, and he "
        "held the ECW tag titles with Raven for eight days that March.",

        "Two points about his story get told wrong. First, he did not leave ECW with its title. "
        "He appeared on WCW Nitro on April 10, 2000 while still champion. Paul Heyman and Vince "
        "McMahon then arranged for Taz, by then under WWF contract, to beat him for the belt at an "
        "ECW on TNN taping in Indianapolis on April 13. Second, he never held the WCW Hardcore "
        "Championship. His Hardcore title was the WWF's, won from Rhyno on Raw on June 25, 2001.",

        "WCW never settled on what to do with him. He started as the Career Killer after throwing "
        "Kanyon off a triple cage, lost the United States title tournament final to Lance Storm "
        "on July 18, 2000, then became the Fat Chick Thriller and, from September, That '70s Guy, "
        "with a Partridge Family-style bus. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4</span>'
        '<span class="pull-cap">WCW characters in one year: Career Killer, Fat Chick Thriller, That &rsquo;70s Guy, Canadian Career Killer</span></span>'
        "He still won the big gimmick matches, beating Jeff Jarrett in a Bunkhouse Brawl at Fall "
        "Brawl and Bam Bam Bigelow in an ambulance match at Starrcade. In January 2001 he joined "
        "Team Canada beside Storm, and the two lost a tag title match on the final Nitro. The "
        "Wrestling Observer gave him its Worst Gimmick award for 2000.",

        "In the WWF he won the Hardcore title in his first Raw match and lost it to Jeff Hardy on "
        "July 12, 2001. WWE released him in September 2002. He worked TNA briefly in 2003, then "
        "Japan again, and on June 12, 2005 he beat Tanaka one last time at WWE's ECW One Night "
        "Stand with an Awesome Bomb through a table. He retired in February 2006 and sold real "
        "estate in Tampa. He died at his home there on February 17, 2007, at 42. Contemporary "
        "reports described his death as a suicide.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["FMW", "ECW", "WCW", "WWE", "TNA"],
        promo_labels={"FMW": "FMW", "ECW": "ECW", "WCW": "WCW", "WWE": "WWF &amp; WWE", "TNA": "TNA"},
        stats=[
            ("2&times;", "ECW World titles"),
            ("1&times;", "ECW Tag title"),
            ("1&times;", "WWF Hardcore title"),
            ("2&times;", "FMW Brass Knuckles"),
            ("489",      "Day FMW reign"),
            ("1989",     "Debut"),
        ],
        lead=("Thirty-three documented bouts and title changes from 1995 to 2005, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none was "
              "verified. Matches without an exact date or a stated result, including his 1994 ECW "
              "debut and the 1997 loss of the FMW Double Championship, are in the prose. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "ECW World"),
            ("1&times;", "ECW Tag"),
            ("1&times;", "WWF Hardcore"),
            ("3&times;", "FMW singles"),
        ],
        lead=("A world champion in ECW twice and a record holder in FMW. The WCW Hardcore title "
              "sometimes credited to him is not his; his Hardcore title was the WWF's."),
        rows=[
            dict(ic="E", name="ECW World Heavyweight Championship", count="2",
                 sub="September 19, 1999, Anarchy Rulz, Villa Park, three-way over Taz and Masato "
                     "Tanaka &middot; <b>89 days</b> &middot; December 23, 1999, ECW on TNN taping, "
                     "White Plains, from Tanaka &middot; <b>112 days</b>, lost to Taz April 13, 2000 "
                     "in Indianapolis"),
            dict(ic="ET", name="ECW World Tag Team Championship", count="1",
                 sub="With Raven &middot; March 4, 2000, ECW Arena, from Tommy Dreamer and Masato "
                     "Tanaka &middot; lost March 12, 2000 at Living Dangerously to the Impact Players"),
            dict(ic="HC", name="WWF Hardcore Championship", count="1",
                 sub="June 25, 2001, Raw, from Rhyno under the 24/7 rule &middot; lost to Jeff Hardy "
                     "July 12, 2001 on SmackDown"),
            dict(ic="BK", name="FMW Brass Knuckles Heavyweight Championship", count="2",
                 sub="September 26, 1995, Grand Slam Tournament final over Hayabusa, vacated January "
                     "5, 1996 with a knee injury &middot; May 27, 1996 over Super Leather, <b>489 "
                     "days</b>, the title record, lost to Masato Tanaka at Fall Spectacular 1997"),
            dict(ic="IN", name="FMW Independent Heavyweight Championship", count="1",
                 sub="Won December 11, 1996 from Wing Kanemura and unified with the Brass Knuckles "
                     "title &middot; 291 days"),
            dict(ic="BT", name="FMW Brass Knuckles Tag Team Championship", count="2",
                 sub="With Big Titan, January 1994 to April 21, 1994 &middot; with Mr. Pogo, October "
                     "28, 1994 to February 24, 1995"),
            dict(ic="6M", name="FMW World Street Fight 6-Man Tag Team Championship", count="1",
                 sub="With Mr. Gannosuke and Hisakatsu Oya &middot; August 5 to August 31, 1997"),
            dict(ic="ML", name="MLW World Heavyweight Championship", count="1",
                 sub="Beat Satoshi Kojima and lost to Steve Corino about ten minutes later"),
            dict(ic="T", name="FMW tournaments", count="4",
                 sub="Tag Team Tournament 1991 with Mr. Pogo &middot; Brass Knuckles Tag tournament "
                     "1994 with Big Titan &middot; Grand Slam 1995 &middot; Street Fight 6-Man "
                     "tournament 1997"),
            dict(ic="WO", name="Wrestling Observer Worst Gimmick", count="1",
                 sub="2000, the year of the Fat Chick Thriller and That &rsquo;70s Guy"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Partners, managers and the WCW groups that tried to place him.",
        cards=[
            dict(era="FMW &middot; 1991&ndash;1995",
                 name="With Mr. Pogo and Big Titan",
                 members="The Gladiator, Mr. Pogo, Big Titan",
                 desc="He won FMW's 1991 tag tournament with Mr. Pogo and held the Brass Knuckles "
                      "Tag Team title with Big Titan in 1994 and with Pogo from October 1994."),
            dict(era="Japan &middot; 1990s",
                 name="With Horace Hogan",
                 members="Mike Awesome, Horace Hogan",
                 desc="His cousin. The Observer reported that the two broke in together and teamed in "
                      "Japan for years. WWE released both on September 27, 2002."),
            dict(era="ECW &middot; 1999&ndash;2000",
                 name="Judge Jeff Jones",
                 members="Mike Awesome, managed by Judge Jeff Jones",
                 desc="Jones was in his corner for both ECW World title reigns, including the "
                      "November to Remember 1999 defense against Masato Tanaka."),
            dict(era="ECW &middot; March 2000",
                 name="With Raven",
                 members="Mike Awesome, Raven",
                 desc="They took the ECW World Tag Team Championship from Tommy Dreamer and Masato "
                      "Tanaka on March 4, 2000 and lost it eight days later at Living Dangerously."),
            dict(era="WCW &middot; 2000",
                 name="The New Blood",
                 members="Mike Awesome, Billy Kidman, Shane Douglas, Chuck Palumbo, Sean O'Haire",
                 desc="His WCW debut on April 10, 2000 was an attack on Kevin Nash on the New "
                      "Blood's behalf."),
            dict(era="WCW &middot; 2001",
                 name="Team Canada",
                 members="Lance Storm, Mike Awesome, Elix Skipper, Major Gunns",
                 desc="He joined on January 3, 2001 as the Canadian Career Killer, though he was "
                      "from Tampa. He and Storm won at Greed and lost a tag title match on the final "
                      "Nitro."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One man, seven names, most of them in a single year in WCW.",
        cards=[
            dict(mono="PR", era="1989", name="The Pro",
                 desc="A masked enhancement wrestler billed from San Juan, Puerto Rico, in his first "
                      "year."),
            dict(mono="GL", era="FMW &middot; All Japan &middot; 1990&ndash;1998, 2000s", name="The Gladiator",
                 desc="He replaced Al Green in the role in September 1990 and became FMW's Double "
                      "Champion. He used the name again in All Japan after 2002."),
            dict(mono="MA", era="ECW &middot; 1994&ndash;2000, 2005", name="Mike Awesome",
                 desc="A heavyweight who dove over the top rope. He was a two-time ECW World "
                      "Champion, and his Awesome Bomb usually went through a table."),
            dict(mono="CK", era="WCW &middot; May 2000", name="The Career Killer",
                 desc="Named after he threw Kanyon off a triple cage."),
            dict(mono="FC", era="WCW &middot; July 2000", name="The Fat Chick Thriller",
                 desc="A comedy turn after Bash at the Beach, with larger women at ringside, during "
                      "his US title feuds with Scott Steiner and Lance Storm."),
            dict(mono="70", era="WCW &middot; from September 6, 2000", name="That &rsquo;70s Guy",
                 desc="A Partridge Family-style bus and a talk segment called The Lavalamp Lounge. "
                      "He powerbombed Shaggy of Insane Clown Posse onto the bus roof."),
            dict(mono="CC", era="WCW &middot; from January 3, 2001", name="The Canadian Career Killer",
                 desc="The Team Canada version, with Lance Storm, Elix Skipper and Major Gunns."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Orlando in 1989 to the Hammerstein Ballroom in 2005.",
        rows=[
            dict(year="1989", title="Debut",
                 desc="Trained by Steve Keirn, he debuts on February 26 at the Eddie Graham Sports "
                      "Complex in Orlando."),
            dict(year="1990", title="The Gladiator",
                 desc="Joins FMW in September, replacing Al Green in the Gladiator role."),
            dict(year="1991", title="First FMW tournament",
                 desc="Wins the FMW Tag Team Tournament with Mr. Pogo on January 15."),
            dict(year="1994", title="ECW, briefly",
                 desc="Debuts for ECW at The Night the Line Was Crossed on February 5. Holds FMW's "
                      "Brass Knuckles Tag title with Big Titan, then Mr. Pogo."),
            dict(year="1995", title="Grand Slam winner",
                 desc="Beats Hayabusa on September 26 to win the Grand Slam Tournament and the Brass "
                      "Knuckles Heavyweight title."),
            dict(year="1996", title="The 489-day reign",
                 desc="Vacates the title with a knee injury in January, wins it back from Super "
                      "Leather on May 27, and adds the Independent title in December."),
            dict(year="1997", title="Tanaka takes the belts",
                 desc="Beats Masato Tanaka on February 18. Wins a six-man title on August 5. Loses "
                      "the Double Championship to Tanaka at Fall Spectacular."),
            dict(year="1998", title="ECW and a torn ACL",
                 desc="Returns to ECW in July, loses to Tanaka at Heat Wave on August 2, and tears "
                      "his ACL at UltraClash in September."),
            dict(year="1999", title="ECW World Champion twice",
                 desc="Wins the title at Anarchy Rulz on September 19, loses it to Tanaka on December "
                      "17, and regains it on December 23."),
            dict(year="2000", title="The jump",
                 desc="Wins the ECW tag titles with Raven on March 4. Appears on Nitro April 10 and "
                      "loses the ECW title to Taz on April 13. Goes through three WCW characters."),
            dict(year="2001", title="Team Canada, then the WWF",
                 desc="Joins Team Canada in January and works the final Nitro on March 26. Wins the "
                      "WWF Hardcore title in his Raw debut on June 25."),
            dict(year="2002", title="Released",
                 desc="Returns on Velocity July 27 after an injury and is released on September 27."),
            dict(year="2003", title="TNA",
                 desc="Debuts for TNA in April and loses his last match there to Mike Sanders on "
                      "May 14."),
            dict(year="2005", title="One Night Stand",
                 desc="Beats Masato Tanaka at the Hammerstein Ballroom on June 12. Works for Pro "
                      "Wrestling NOAH in 2004 and 2005."),
            dict(year="2006", title="Retirement",
                 desc="Announces his retirement in February, citing family time and pay, and starts "
                      "selling real estate in Tampa."),
            dict(year="2007", title="Death",
                 desc="Dies at his home in Tampa on February 17, at 42."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he kept running into.",
        cards=[
            dict(name="Masato Tanaka",
                 desc="About ten years across FMW and ECW. Awesome kept the Double Championship "
                      "against him in February 1997 and lost it to him that September. In ECW they "
                      "traded the world title in December 1999, and Awesome won their last match at "
                      "One Night Stand 2005."),
            dict(name="Taz",
                 desc="Awesome ended Taz's 252-day reign at Anarchy Rulz 1999 and beat him again in "
                      "the November rematch. Taz took the belt back in Indianapolis on April 13, 2000, "
                      "after Awesome had signed with WCW."),
            dict(name="Lance Storm",
                 desc="Storm beat him in the US title tournament final on July 18, 2000 and again at "
                      "New Blood Rising. Months later they were Team Canada partners through Greed, "
                      "the final Nitro and Invasion."),
            dict(name="Kevin Nash",
                 desc="Awesome's WCW debut was an attack on Nash on April 10, 2000. Nash beat him in "
                      "a stretcher match on May 15 and again on Nitro on June 26."),
            dict(name="Jeff Jarrett",
                 desc="Awesome beat him in a Bunkhouse Brawl at Fall Brawl 2000. Jarrett won a "
                      "tournament match between them the night after Starrcade."),
            dict(name="Spike Dudley",
                 desc="Awesome beat him in the main event of Guilty as Charged 2000 with an Awesome "
                      "Bomb off the top rope through a table."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="TV &amp; PPV",
        lead="Where American audiences saw his biggest nights.",
        rows=[
            dict(when="1999", title="ECW on TNN", kind="TV",
                 desc="His title loss to Tanaka aired December 24, 1999 and the title win back aired "
                      "December 31."),
            dict(when="2000", title="ECW on TNN", kind="TV",
                 desc="The Indianapolis title change to Taz aired April 14, 2000."),
            dict(when="2000", title="WCW Monday Nitro", kind="TV",
                 desc="His surprise debut on April 10, 2000, while still ECW World Champion."),
            dict(when="2000", title="WCW Thunder", kind="TV",
                 desc="That &rsquo;70s Guy began on September 6, 2000, with the bus and The Lavalamp "
                      "Lounge."),
            dict(when="2000", title="Starrcade 2000", kind="PPV",
                 desc="Beat Bam Bam Bigelow in an ambulance match on December 17."),
            dict(when="2001", title="WWF Invasion", kind="PPV",
                 desc="His WWF pay-per-view debut, July 22, 2001, a tag loss with Lance Storm to Edge "
                      "and Christian."),
            dict(when="2005", title="ECW One Night Stand", kind="PPV",
                 desc="WWE's ECW reunion at the Hammerstein Ballroom, June 12, 2005. He beat Masato "
                      "Tanaka."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("489", "Day FMW title reign"),
            ("2",   "ECW World reigns"),
            ("201", "Days as ECW champion"),
        ],
        rows=[
            dict(name="Longest FMW Brass Knuckles Heavyweight reign",
                 sub="489 days, from May 27, 1996 to Fall Spectacular 1997."),
            dict(name="Two ECW World Heavyweight Championship reigns",
                 sub="89 days and 112 days, 201 combined, between September 1999 and April 2000."),
            dict(name="Ended Taz's 252-day ECW reign",
                 sub="At Anarchy Rulz on September 19, 1999, in a three-way with Masato Tanaka."),
            dict(name="Hardcore Champion in his first Raw match",
                 sub="Beat Rhyno on June 25, 2001, his main-roster debut."),
            dict(name="Four FMW tournament wins",
                 sub="1991, 1994, 1995 and 1997."),
            dict(name="Won on WCW's last pay-per-view",
                 sub="With Lance Storm over Konnan and Hugh Morrus at Greed, March 18, 2001."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. No star rating "
                  "for any of his matches was found, so the page has no Signature section."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Mike_Awesome"),
        dict(k="Wikipedia", v="ECW World Heavyweight Champions",
             href="https://en.wikipedia.org/wiki/List_of_ECW_World_Heavyweight_Champions"),
        dict(k="WWE.com", v="Mike Awesome passes away",
             href="https://wwe.com/inside/news/archive/mikeawesomepasses"),
        dict(k="WWE.com", v="One Night Stand all-time results",
             href="https://www.wwe.com/shows/onenightstand/history/alltimeresults"),
        dict(k="Slam Wrestling", v="Obituary and career, February 19, 2007",
             href="https://slamwrestling.net/legend/mike-awesome/"),
        dict(k="Wrestling Observer", v="February 26, 2007 newsletter",
             href="https://www.f4wonline.com/news/other-wrestling/february-26-2007-observer-newsletter-mike-awesome-passes-away-wwe-pay-per-view-changes"),
        dict(k="Wrestling Recaps", v="The rise and fall of Mike Awesome",
             href="https://wrestlingrecaps.com/2018/05/02/the-rise-fall-of-mike-awesome/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/mike-awesome.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times was Mike Awesome ECW World Heavyweight Champion?",
            a="Twice. He won the title at Anarchy Rulz on September 19, 1999 and held it 89 days. "
              "He won it back from Masato Tanaka on December 23, 1999 and held it 112 days.",
            q_ld="How many times was Mike Awesome ECW World Heavyweight Champion?",
            a_ld="Mike Awesome was ECW World Heavyweight Champion twice: from September 19, 1999 "
                 "(89 days) and from December 23, 1999 (112 days), for 201 days in all."),
        dict(
            q="Did Mike Awesome take the ECW title to WCW?",
            a="No. He appeared on WCW Nitro on April 10, 2000 while still ECW champion. Paul Heyman "
              "and Vince McMahon then arranged for Taz, under WWF contract, to beat him for the belt "
              "at an ECW on TNN taping in Indianapolis on April 13, 2000. It aired the next night.",
            q_ld="How did Mike Awesome lose the ECW World Heavyweight Championship?",
            a_ld="After Mike Awesome signed with WCW while ECW World Heavyweight Champion, Paul "
                 "Heyman and Vince McMahon arranged for Taz to beat him for the title on April 13, "
                 "2000 at an ECW on TNN taping in Indianapolis. The match aired April 14, 2000."),
        dict(
            q="How did Mike Awesome win the ECW title at Anarchy Rulz 1999?",
            a="In a three-way dance with champion Taz and Masato Tanaka on September 19, 1999 in "
              "Villa Park, Illinois. It ended Taz's 252-day reign.",
            q_ld="How did Mike Awesome win the ECW World Heavyweight Championship?",
            a_ld="Mike Awesome won the ECW World Heavyweight Championship at Anarchy Rulz on "
                 "September 19, 1999 in Villa Park, Illinois, in a three-way dance with champion Taz "
                 "and Masato Tanaka."),
        dict(
            q="Why was Mike Awesome called The Gladiator?",
            a="It was his ring name in FMW in Japan. He took over the role from Al Green in "
              "September 1990, won the Brass Knuckles Heavyweight title twice under it, and used "
              "it again later in All Japan.",
            q_ld="Who was The Gladiator in FMW?",
            a_ld="The Gladiator in FMW from September 1990 was Mike Awesome (Michael Alfonso), who "
                 "replaced Al Green in the role and became a two-time FMW Brass Knuckles "
                 "Heavyweight Champion."),
        dict(
            q="What were Mike Awesome's WCW gimmicks?",
            a="The Career Killer from May 2000, the Fat Chick Thriller after Bash at the Beach, That "
              "'70s Guy from September 6, 2000, and the Canadian Career Killer in Team Canada from "
              "January 3, 2001.",
            q_ld="What gimmicks did Mike Awesome have in WCW?",
            a_ld="In WCW Mike Awesome was the Career Killer, the Fat Chick Thriller, That '70s Guy "
                 "and, with Team Canada, the Canadian Career Killer, all between 2000 and 2001."),
        dict(
            q="Was Mike Awesome ever WCW Hardcore Champion?",
            a="No source shows a WCW Hardcore title reign. He was WWF Hardcore Champion, winning it "
              "from Rhyno on Raw on June 25, 2001 and losing it to Jeff Hardy on July 12.",
            q_ld="Was Mike Awesome a Hardcore Champion?",
            a_ld="Mike Awesome held the WWF Hardcore Championship once, from June 25, 2001, when he "
                 "beat Rhyno on Raw, to July 12, 2001, when he lost to Jeff Hardy on SmackDown."),
        dict(
            q="Who won Mike Awesome vs. Masato Tanaka at One Night Stand 2005?",
            a="Awesome won on June 12, 2005 at the Hammerstein Ballroom, with an Awesome Bomb "
              "through a table and then the Awesome Splash.",
            q_ld="Who won Mike Awesome vs. Masato Tanaka at ECW One Night Stand 2005?",
            a_ld="Mike Awesome beat Masato Tanaka at ECW One Night Stand on June 12, 2005 at the "
                 "Hammerstein Ballroom in New York."),
        dict(
            q="What was Mike Awesome's finishing move?",
            a="The Awesome Bomb, a running powerbomb he often did through a table or from the top "
              "rope. He also used a top-rope splash.",
            q_ld="What was Mike Awesome's finishing move?",
            a_ld="Mike Awesome's finishing move was the Awesome Bomb, a powerbomb often delivered "
                 "through a table or from the top rope."),
        dict(
            q="Was Mike Awesome related to Hulk Hogan?",
            a="By marriage. His cousin was Horace Hogan (Michael Bollea), Hulk Hogan's nephew. The "
              "two cousins broke in together and teamed in Japan.",
            q_ld="Was Mike Awesome related to Hulk Hogan?",
            a_ld="Mike Awesome was a cousin of Horace Hogan, Hulk Hogan's nephew, and was related "
                 "to Hulk Hogan by marriage."),
        dict(
            q="When did Mike Awesome die?",
            a="On February 17, 2007, at his home in Tampa, Florida. He was 42. Contemporary reports "
              "described his death as a suicide. He had retired in February 2006.",
            q_ld="When did Mike Awesome die?",
            a_ld="Mike Awesome (Michael Alfonso) died on February 17, 2007 at his home in Tampa, "
                 "Florida, at age 42."),
        dict(
            q="Is Mike Awesome in the Hall of Fame?",
            a="Not the Hardcore Hall of Fame, whose list runs through 2026 without him. No WWE Hall "
              "of Fame induction was found as of November 9, 2026.",
            q_ld="Is Mike Awesome in the WWE Hall of Fame?",
            a_ld="As of November 9, 2026, no WWE Hall of Fame induction for Mike Awesome was found, "
                 "and he is not on the Hardcore Hall of Fame list."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Michael Lee Alfonso"),
        dict(label="Born", value="January 24, 1965", sub="Tampa, Florida"),
        dict(label="Died", value="February 17, 2007", sub="age 42 &middot; Tampa, Florida"),
        dict(label="Height", value="6&#8242;6&#8243;", sub="198 cm, billed"),
        dict(label="Weight", value="292 lb", sub="132 kg, billed"),
        dict(label="Trained by", value="Steve Keirn"),
        dict(label="Debut", value="February 26, 1989", sub="Eddie Graham Sports Complex, Orlando"),
        dict(label="Finisher", value="Awesome Bomb", sub="running powerbomb"),
        dict(label="Retired", value="February 2006"),
        dict(label="Also known as", value="The Gladiator &middot; The Career Killer &middot; That &rsquo;70s Guy"),
        dict(label="Hall of Fame", value="None found", sub="as of November 9, 2026"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1965-01-24",
    bornplace="Tampa, Florida, United States",
    nationality="United States",
    height_cm=198,
    weight_kg=132,
    ld=dict(
        alternateName=["Michael Lee Alfonso", "Michael Alfonso", "The Gladiator", "G The Gladiator",
                       "The Career Killer", "The Fat Chick Thriller", "That '70s Guy",
                       "The Canadian Career Killer", "The Pro"],
        award=["ECW World Heavyweight Championship (2 reigns, 1999-2000)",
               "ECW World Tag Team Championship (1 reign, with Raven, 2000)",
               "WWF Hardcore Championship (1 reign, 2001)",
               "FMW Brass Knuckles Heavyweight Championship (2 reigns)",
               "FMW Independent Heavyweight Championship (1 reign)",
               "FMW Brass Knuckles Tag Team Championship (2 reigns)",
               "FMW World Street Fight 6-Man Tag Team Championship (1 reign)",
               "MLW World Heavyweight Championship (1 reign)"],
        knowsAbout=["Professional wrestling", "Hardcore wrestling", "FMW",
                    "Extreme Championship Wrestling", "World Championship Wrestling", "WWF"],
        description="Mike Awesome, born Michael Lee Alfonso (1965-2007), was an American "
                    "professional wrestler. As The Gladiator in Japan's FMW he set the record "
                    "Brass Knuckles Heavyweight reign of 489 days. In ECW he was a two-time World "
                    "Heavyweight Champion and the long-running rival of Masato Tanaka, and he later "
                    "worked for WCW and the WWF, where he held the Hardcore Championship. He died on "
                    "February 17, 2007, in Tampa, Florida, at age 42.",
        sameAs=["https://en.wikipedia.org/wiki/Mike_Awesome"],
    ),
)
