# -*- coding: utf-8 -*-
"""2 Cold Scorpio - dossier data.

Compiled November 9, 2026, from data/2-cold-scorpio.md (every fact there carries
a URL). New page, nothing harvested. The filename starts with a digit on
purpose: build/wl_watch.py looks for slug.replace("-", "_") + ".py", and the
loader (importlib spec_from_file_location) accepts it.

Status: he pleaded guilty in August 2026 to second-degree assault and armed
criminal action over a June 2024 stabbing in Kansas City, and was sentenced on
October 9, 2026 to six years with the chance to earn probation after a 120-day
program. Stated plainly, sourced, no detail beyond the reports. No later update
was found as of November 9, 2026.

Deliberate omissions:
  * No career win-loss total. None was verified.
  * No Signature section. No star rating for any of his matches was verified.
  * No walk-out band. Flash Funk's theme title and credits were not confirmed.
  * No social links. No account was verified.
  * The Survivor Series 1996 opponents are given as "Faarooq's team (with
    Vader)". The other two were billed as Diesel and Razor Ramon; the page does
    not name them so the auto-linker cannot send readers to Kevin Nash's or
    Scott Hall's pages for men who were not there (see the .md flag).
  * The quarterfinal of the 1994 NWA tournament is not a row (site rule on
    Chris Benoit). The final is.
  * Bouts with no result in an opened source (Mike Awesome 1999, Effy 2025,
    Minoru Suzuki 2022, the 2010 Hardcore Justice reunion) are prose only.
  * CyberSlam 2000 is dated "2000": the exact day was not confirmed before the
    shared fetch budget ran out.
"""

ROWS = [
    # ---- WCW
    dict(result="W", date="1992-11-18", promo="WCW", type="tag", landmark=True,
         event="Clash of the Champions XXI", opponent="Tony Atlas, Cactus Jack & The Barbarian",
         stip="WCW debut as Ron Simmons' mystery partner; 3-on-2 handicap, pinned Atlas", title=""),
    dict(result="L", date="1993-06-16", promo="WCW", landmark=True,
         event="Clash of the Champions XXIII", opponent="Barry Windham",
         stip="Title shot", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1993-10-04", promo="WCW", type="tag", landmark=True,
         event="WCW Saturday Night taping", opponent="The Nasty Boys",
         stip="With Marcus Bagwell; aired October 23", title="WCW World Tag Team Championship"),
    dict(result="L", date="1993-10-24", promo="WCW", type="tag",
         event="Halloween Havoc", opponent="The Nasty Boys",
         stip="With Marcus Bagwell; titles lost after 20 days", title="WCW World Tag Team Championship"),
    # ---- ECW
    dict(result="L", date="1994-08-27", promo="ECW", landmark=True,
         event="NWA World Title Tournament, ECW Arena", opponent="Shane Douglas",
         stip="Tournament final, pinfall, 12:52; Douglas threw down the NWA belt",
         title="NWA World Heavyweight Championship"),
    dict(result="W", date="1994-11-03", promo="ECW", landmark=True,
         event="Hardcore TV, Hamburg PA", opponent="Jason",
         stip="First reign; Jason was the reigning champion", title="ECW World Television Championship"),
    dict(result="L", date="1994-11-04", promo="ECW",
         event="Hardcore TV", opponent="Dean Malenko",
         stip="Reign lasts about one day", title="ECW World Television Championship"),
    dict(result="W", date="1995-03-18", promo="ECW",
         event="Extreme Warfare", opponent="Dean Malenko",
         stip="Second reign", title="ECW World Television Championship"),
    dict(result="L", date="1995-04-08", promo="ECW",
         event="Three Way Dance", opponent="Eddie Guerrero",
         stip="Ends a 21-day reign", title="ECW World Television Championship"),
    dict(result="W", date="1995-08-25", promo="ECW",
         event="Live event, Jim Thorpe PA", opponent="Eddie Guerrero",
         stip="Third reign, 126 days", title="ECW World Television Championship"),
    dict(result="W", date="1995-10-28", promo="ECW", landmark=True,
         event="Hardcore TV, Philadelphia", opponent="Rocco Rock",
         stip="Title for title; wins the tag titles, keeps TV, picks The Sandman as partner",
         title="ECW World Tag Team Championship"),
    dict(result="L", date="1995-12-29", promo="ECW",
         event="Holiday Hell", opponent="Mikey Whipwreck",
         stip="TV and tag titles both on the line; loses both", title="ECW World Television Championship"),
    dict(result="W", date="1996-01-05", promo="ECW",
         event="House Party", opponent="Mikey Whipwreck",
         stip="Fourth reign, a record, 127 days", title="ECW World Television Championship"),
    dict(result="L", date="1996-05-11", promo="ECW",
         event="A Matter of Respect", opponent="Shane Douglas",
         stip="Ends the fourth reign", title="ECW World Television Championship"),
    # ---- WWF
    dict(result="NC", date="1996-11-17", promo="WWF", type="tag", landmark=True,
         event="Survivor Series, Madison Square Garden", opponent="Faarooq's team (with Vader)",
         stip="WWF debut as Flash Funk; 4-on-4 with Jimmy Snuka, Savio Vega & Yokozuna; no contest, 9:48",
         title=""),
    dict(result="L", date="1998", promo="WWF",
         event="Brawl for All", opponent="The Godfather",
         stip="Quarterfinal, judges' decision", title=""),
    dict(result="L", date="1999-02-06", promo="WWF", type="tag", landmark=True,
         event="Shotgun Saturday Night", opponent="Owen Hart & Jeff Jarrett",
         stip="With Hardcore Holly; his last WWF match", title=""),
    # ---- ECW return
    dict(result="L", date="2000", promo="ECW", landmark=True,
         event="CyberSlam", opponent="Masato Tanaka",
         stip="His last ECW match", title=""),
    # ---- NOAH
    dict(result="W", date="2001-10-19", promo="NOAH", type="tag", landmark=True,
         event="Navigation, Tug of War final day, Yokohama", opponent="Jun Akiyama & Akitoshi Saito",
         stip="With Vader; tournament final, first GHC tag champions", title="GHC Tag Team Championship"),
    dict(result="L", date="2001-11-30", promo="NOAH", type="tag",
         event="Navigation in Raging Ocean, Sapporo", opponent="Mitsuharu Misawa & Yoshinari Ogawa",
         stip="With Vader; titles lost after 42 days", title="GHC Tag Team Championship"),
    dict(result="W", date="2005-01-23", promo="NOAH", type="tag", landmark=True,
         event="The First Navigation '05, Kobe", opponent="Mitsuharu Misawa & Yoshinari Ogawa",
         stip="With Doug Williams; ends a 379-day reign", title="GHC Tag Team Championship"),
    dict(result="W", date="2005-06-10", promo="IND",
         event="Hardcore Homecoming", opponent="Kid Kash",
         stip="ECW reunion show", title=""),
    dict(result="L", date="2005-06-18", promo="NOAH", type="tag",
         event="NOAH Limits, Morecambe, England", opponent="Naomichi Marufuji & Minoru Suzuki",
         stip="With Doug Williams; titles lost after 146 days", title="GHC Tag Team Championship"),
    dict(result="W", date="2005-11-05", promo="NOAH",
         event="Pro Wrestling NOAH", opponent="Yoshinobu Kanemaru",
         stip="Title win", title="GHC Openweight Hardcore Championship"),
    # ---- WWE and the indies
    dict(result="L", date="2007-12-10", promo="WWE",
         event="Raw 15th Anniversary", opponent="Legends battle royal",
         stip="As Flash Funk", title=""),
    dict(result="L", date="2012-04-28", promo="IND",
         event="Extreme Reunion, Philadelphia", opponent="Shane Douglas",
         stip="Main event", title=""),
    dict(result="W", date="2013-02-02", promo="IND",
         event="Chikara", opponent="A.C.H.",
         stip="Tournament win", title="Rey de Voladores"),
    dict(result="W", date="2018-02-18", promo="IND",
         event="WPW, Cheltenham Town Hall", opponent="Kendo Kashin",
         stip="Title win in England", title="WPW Championship"),
    dict(result="L", date="2020-09-10", promo="IND",
         event="Game Changer Wrestling", opponent="AR Fox",
         stip="GCW debut", title=""),
    dict(result="L", date="2021-10-22", promo="IND",
         event="PCW Ultra", opponent="The Blood Hunter",
         stip="PCW Ultra debut; Kevin Sullivan with his opponent", title=""),
    dict(result="W", date="2025-08", promo="IND", type="tag", landmark=True,
         event="GCW/JCW The 2 Day War", opponent="Alice Crowley, JP Grayson & Matt Cross",
         stip="With Masha Slamovich & The Great Sasuke; his last match found", title=""),
]

DATA = dict(
    slug="2-cold-scorpio",
    name="2 Cold Scorpio",
    realname="Charles Bernard Scaggs",
    epithet="Flash Funk",
    hook="Record, Titles & the Flight Path",
    art="2-cold-scorpio",

    meta_desc=("2 Cold Scorpio (Charles Scaggs), Flash Funk in the WWF: 1993 WCW tag champion "
               "with Marcus Bagwell, record four-time ECW TV champion, ECW tag champion with The "
               "Sandman, first GHC tag champion with Vader in NOAH. Sourced record, titles and "
               "2026 status."),
    og_desc=("The high-flyer who lost the 1994 NWA tournament final the night ECW was born, held "
             "the ECW TV title four times, danced out as Flash Funk and won gold in NOAH, all "
             "sourced."),
    tw_desc="2 Cold Scorpio: four ECW TV titles, Flash Funk and the Funkettes, and the first GHC tag title with Vader.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1985",
    height_imp="5&#8242;11&#8243;",
    weight_lb="243",
    vitals_tagline="Four-time ECW TV champion",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="ECW", title="ECW on Wrestle Lore", sub="The promotion page", tag="Read",
             href="/promotions/ecw/"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/2_Cold_Scorpio"),
        dict(ic="BR", title="Career retrospective", sub="Bleacher Report, 2015", tag="Read",
             href="https://bleacherreport.com/articles/2528368-full-career-retrospective-and-greatest-moments-for-2-cold-scorpio"),
        dict(ic="WN", title="WWE Network", sub="ECW and WWF archives", tag="Watch", charity=True,
             href="https://www.wwe.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="4&times; ECW Television Champion &middot; first GHC tag champion &middot; Hardcore Hall of Fame 2014",
    hero_tag="Denver, Colorado &middot; NJPW Dojo &middot; <em>WCW &middot; ECW &middot; WWF &middot; "
             "All Japan &middot; NOAH &middot; 1985&ndash;2025 in the ring</em>",
    now_label="NOW",
    now_bold="Sentenced to six years, October 2026",
    now_tail=(" &middot; pleaded guilty in August 2026 to second-degree assault and armed criminal "
              "action over a 2024 incident in Kansas City; eligible to earn probation after a "
              "120-day program, as last reported; last match August 2025"),
    hstats=[
        dict(value="4",    x=True,  label="ECW TV Titles"),
        dict(value="2",    x=True,  label="GHC Tag Titles"),
        dict(value="1993", x=False, label="WCW Tag Champion"),
        dict(value="62",   x=False, label="Days as Double ECW Champ"),
    ],
    ghost_link="From the NJPW Dojo to Flash Funk and the first GHC tag belts",
    vlabel="Est. 1985 &middot; Denver, Colorado",
    mono="2C",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>2 Cold Scorpio</b> was a heavyweight who flew like a junior, and three companies "
        "built cards around that in the 1990s. He held the ECW World Television Championship four "
        "times, more than anyone else in the title's history. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4&times;</span>'
        '<span class="pull-cap">ECW World Television Championship reigns, 1994&ndash;1996, the most of any champion</span></span>'
        "He traded it with Dean Malenko, Eddie Guerrero and Mikey Whipwreck, and lost the last "
        "reign to Shane Douglas on May 11, 1996. On October 28, 1995 he beat Rocco Rock in a "
        "title-for-title match, took the ECW tag titles, kept the TV belt, and picked The Sandman "
        "as his partner. For 62 days he held both.",

        "Charles Bernard Scaggs was born in Denver on October 25, 1965, and debuted in 1985. Big "
        "Van Vader recommended him to New Japan, where he trained in the dojo, and he worked "
        "Europe and Mexico before WCW. He debuted there on November 18, 1992 as Ron Simmons' "
        "mystery partner at Clash of the Champions XXI. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">20</span>'
        '<span class="pull-cap">days as WCW World Tag Team champion with Marcus Bagwell, October 1993</span></span>'
        "He challenged Barry Windham for the NWA World title on June 16, 1993. With Marcus "
        "Bagwell he beat The Nasty Boys for the WCW World Tag Team Championship at a taping on "
        "October 4, 1993, and lost the belts back to them at Halloween Havoc. WCW released him in "
        "April 1994.",

        "Four months later he was in the final of the NWA World Title Tournament at the ECW Arena "
        "on August 27, 1994. Shane Douglas beat him with a belly-to-belly suplex, then threw the "
        "NWA belt to the mat, and two days later ECW announced it had left the NWA. In the WWF he "
        "debuted as <b>Flash Funk</b> at Survivor Series on November 17, 1996, a flashy dancer "
        "with the Funkettes at his side. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">GHC Tag Team Championship reigns in Pro Wrestling NOAH, with Vader and with Doug Williams</span></span>'
        "He later went back to Scorpio, teamed with Ron Simmons and Terry Funk, lost to The "
        "Godfather in the Brawl for All, and joined Al Snow's J.O.B. Squad. His last WWF match was "
        "February 6, 1999. In Pro Wrestling NOAH he and Vader won a tournament on October 19, 2001 "
        "to become the first GHC tag champions. He won the belts again with Doug Williams in "
        "January 2005, and the GHC Hardcore title that November.",

        "He kept working for two more decades. He beat Kid Kash at Hardcore Homecoming in 2005, "
        "spent 2006 and 2007 in WWE's Deep South Wrestling as Flash Funk without reaching TV, and "
        "lost to Shane Douglas in the Extreme Reunion main event in 2012. Chikara gave him the Rey "
        "de Voladores in 2013, and he won the WPW title in England in 2018. From July 2019 he was "
        "head trainer at the Rocky Mountain Pro Wrestling Academy in Colorado. He entered the "
        "Hardcore Hall of Fame in 2014. He challenged Effy for the GCW World Championship in June "
        "2025, and his last match found was a GCW/JCW six-man win in August 2025.",

        "In June 2024 he was arrested in Kansas City after a man was stabbed at the travel center "
        "where Scaggs worked as a security guard. He said he acted in self-defense. In August "
        "2026, under a plea agreement that avoided trial, he pleaded guilty to second-degree "
        "assault and armed criminal action. His bond was revoked in September after he admitted "
        "violating it by brandishing a firearm. On October 9, 2026 he was sentenced to six years in "
        "prison, with the chance to earn probation after a 120-day program, according to "
        "PWInsider as reported by Wrestling Inc. No later update had been reported as of November "
        "9, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WCW", "ECW", "WWF", "NOAH", "WWE", "IND"],
        promo_labels={"WCW": "WCW", "ECW": "ECW", "WWF": "WWF", "NOAH": "NOAH",
                      "WWE": "WWE", "IND": "Indies &amp; reunions"},
        stats=[
            ("4&times;", "ECW TV titles"),
            ("1&times;", "ECW Tag title"),
            ("1&times;", "WCW Tag title"),
            ("2&times;", "GHC Tag titles"),
            ("1996",     "Flash Funk debut"),
            ("2025",     "Last match"),
        ],
        lead=("Thirty-one documented bouts and title changes from 1992 to 2025, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. Where a title list names only the previous champion, that champion "
              "is listed as the opponent. Filter by promotion or match type, tap a column header "
              "to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "World title reigns"),
            ("4&times;", "ECW Television"),
            ("2&times;", "GHC Tag Team"),
            ("2014",     "Hardcore Hall of Fame"),
        ],
        lead=("No world title. Tag gold in WCW, ECW and NOAH, and more ECW Television "
              "Championship reigns than anyone else."),
        rows=[
            dict(ic="TV", name="ECW World Television Championship", count="4",
                 sub="November 3, 1994, lost to Dean Malenko the next day &middot; March 18, 1995, "
                     "21 days, lost to Eddie Guerrero &middot; August 25, 1995, 126 days, lost to "
                     "Mikey Whipwreck &middot; January 5, 1996, <b>127 days</b>, lost to Shane "
                     "Douglas May 11, 1996"),
            dict(ic="T", name="ECW World Tag Team Championship", count="1",
                 sub="With The Sandman &middot; won October 28, 1995 when Scorpio beat Rocco Rock "
                     "title for title &middot; 62 days &middot; lost to Cactus Jack and Mikey "
                     "Whipwreck December 29, 1995"),
            dict(ic="T", name="WCW World Tag Team Championship", count="1",
                 sub="With Marcus Bagwell &middot; beat The Nasty Boys October 4, 1993 at a Saturday "
                     "Night taping (aired October 23) &middot; lost to them at Halloween Havoc, "
                     "October 24, 1993"),
            dict(ic="GHC", name="GHC Tag Team Championship", count="2",
                 sub="With Vader, the first champions: October 19, 2001, Yokohama, 42 days &middot; "
                     "with Doug Williams: January 23, 2005, Kobe, 146 days"),
            dict(ic="HC", name="GHC Openweight Hardcore Championship", count="1",
                 sub="November 5, 2005, over Yoshinobu Kanemaru"),
            dict(ic="RV", name="Chikara Rey de Voladores", count="1",
                 sub="2013 &middot; beat A.C.H. on February 2"),
            dict(ic="WPW", name="WPW Championship", count="1",
                 sub="February 18, 2018, over Kendo Kashin, Cheltenham Town Hall, England"),
            dict(ic="RMP", name="Rocky Mountain Pro Tag Team Championship", count="1",
                 sub="With Airborne Alex Anthony &middot; June 30, 2019, Milestone 9"),
            dict(ic="PWU", name="PWU World Heavyweight Championship", count="3",
                 sub="Independent title; reign dates not in the sources"),
            dict(ic="IND", name="Other independent titles", count="5",
                 sub="ASWA, BTW, PCW, SPO and PSW Cordele City heavyweight titles, one reign each"),
            dict(ic="HOF", name="Hardcore Hall of Fame", count="1", sub="Class of 2014"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He was usually the partner who did the flying.",
        cards=[
            dict(era="WCW &middot; 1993",
                 name="With Marcus Bagwell",
                 members="2 Cold Scorpio, Marcus Alexander Bagwell",
                 desc="Beat The Nasty Boys for the WCW World Tag Team Championship at an October 4, "
                      "1993 taping and lost it back at Halloween Havoc, 20 days later."),
            dict(era="ECW &middot; 1995",
                 name="With The Sandman",
                 members="2 Cold Scorpio, The Sandman",
                 desc="Scorpio won the tag titles alone, beating Rocco Rock title for title, and "
                      "chose The Sandman as his partner. They held them 62 days."),
            dict(era="WWF &middot; 1996&ndash;1997",
                 name="Flash Funk and the Funkettes",
                 members="Flash Funk; the Funkettes, also called the Fly Girls",
                 desc="His WWF debut act: a flamboyant dancer who came to the ring with two "
                      "valets."),
            dict(era="WWF &middot; 1998",
                 name="Simmons, Funk, then the J.O.B. Squad",
                 members="Ron Simmons, Terry Funk; Al Snow, Bob Holly",
                 desc="Teamed with Simmons and Terry Funk for most of 1998, then joined Al Snow's "
                      "J.O.B. Squad late that year."),
            dict(era="NOAH &middot; 2000&ndash;2005",
                 name="With Vader, then Doug Williams",
                 members="Scorpio, Vader; Scorpio, Doug Williams",
                 desc="With Vader he won the first GHC tag titles in 2001. Doug Williams replaced "
                      "Vader in spring 2003, and they won the belts in January 2005."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Same moves, several names.",
        cards=[
            dict(mono="2C", era="1985&ndash;1996 &middot; NJPW, WCW, ECW", name="2 Cold Scorpio",
                 desc="Also written Too Cold Scorpio. The name he debuted with and the one ECW fans "
                      "know."),
            dict(mono="2G", era="ECW &middot; 1995", name="2 Gold Scorpio",
                 desc="A variant listed among his ring names. A fan wiki ties it to his run holding "
                      "two ECW titles at once."),
            dict(mono="BW", era="Tokyo Pro &middot; 1996", name="Black Wazuma",
                 desc="A masked character for Tokyo Pro Wrestling."),
            dict(mono="FF", era="WWF &middot; 1996&ndash;1998; WWE developmental 2006&ndash;2007", name="Flash Funk",
                 desc="Debuted at Survivor Series 1996 with the Funkettes. He used the name again in "
                      "Deep South Wrestling and at the Raw 15th Anniversary battle royal in 2007."),
            dict(mono="S", era="WWF 1998&ndash;1999 &middot; All Japan &middot; NOAH", name="Scorpio",
                 desc="The shortened name from his late WWF run, used in Japan as a GHC champion."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Denver to Tokyo to Philadelphia and back to Japan.",
        rows=[
            dict(year="1985", title="Debut",
                 desc="Starts on U.S. independents, then goes to New Japan on Vader's "
                      "recommendation and trains in the dojo. He also works Europe and Mexico."),
            dict(year="1992", title="WCW debut",
                 desc="Ron Simmons' mystery partner at Clash of the Champions XXI on November 18. "
                      "Scorpio pins Tony Atlas in a handicap win."),
            dict(year="1993", title="WCW tag champion",
                 desc="Challenges Barry Windham for the NWA World title on June 16. Wins the WCW "
                      "tag titles with Marcus Bagwell on October 4 and loses them at Halloween "
                      "Havoc on October 24."),
            dict(year="1994", title="Released, then the ECW tournament",
                 desc="WCW lets him go in April. On August 27 he loses the NWA World Title "
                      "Tournament final to Shane Douglas in Philadelphia. First ECW TV title on "
                      "November 3."),
            dict(year="1995", title="Two titles at once",
                 desc="Second and third TV reigns. On October 28 he wins the tag titles from The "
                      "Public Enemy and names The Sandman his partner. Loses both belts at Holiday "
                      "Hell on December 29."),
            dict(year="1996", title="Fourth TV title, then Flash Funk",
                 desc="Wins a record fourth TV title on January 5 and loses it to Shane Douglas on "
                      "May 11. Wrestles masked as Black Wazuma in Tokyo, then debuts in the WWF at "
                      "Survivor Series on November 17."),
            dict(year="1998", title="Brawl for All and the J.O.B. Squad",
                 desc="Teams with Ron Simmons and Terry Funk, loses a Brawl for All quarterfinal to "
                      "The Godfather, and joins Al Snow's J.O.B. Squad."),
            dict(year="1999", title="Out of the WWF, back to ECW",
                 desc="Last WWF match on February 6. Back in ECW, he challenges Mike Awesome for the "
                      "world title on December 10 and does not win it."),
            dict(year="2000", title="All Japan to NOAH",
                 desc="Last ECW match, a loss to Masato Tanaka at CyberSlam. He follows the native "
                      "All Japan roster to Pro Wrestling NOAH from October."),
            dict(year="2001", title="First GHC tag champions",
                 desc="Wins the tournament final with Vader on October 19 in Yokohama."),
            dict(year="2005", title="GHC tag and Hardcore titles",
                 desc="Wins the tag titles with Doug Williams on January 23, beats Kid Kash at "
                      "Hardcore Homecoming in June, and wins the GHC Hardcore title on November 5."),
            dict(year="2006", title="Flash Funk again",
                 desc="Signs with WWE and works Deep South Wrestling. Released May 11, 2007 without "
                      "a TV appearance."),
            dict(year="2012", title="Extreme Reunion",
                 desc="Loses to Shane Douglas in the April 28 main event in Philadelphia, then works "
                      "Chikara's King of Trios in September."),
            dict(year="2013", title="Rey de Voladores",
                 desc="Beats A.C.H. for the Chikara tournament on February 2."),
            dict(year="2014", title="Hardcore Hall of Fame",
                 desc="Inducted with the Class of 2014."),
            dict(year="2018", title="WPW champion",
                 desc="Beats Kendo Kashin at Cheltenham Town Hall on February 18."),
            dict(year="2019", title="Head trainer",
                 desc="Takes over the Rocky Mountain Pro Wrestling Academy in Golden, Colorado, in "
                      "July and wins the RMP tag titles with Airborne Alex Anthony."),
            dict(year="2024", title="Arrest in Kansas City",
                 desc="Arrested June 15 after a stabbing at the travel center where he worked "
                      "security. He claims self-defense and pleads not guilty."),
            dict(year="2025", title="Last matches",
                 desc="Challenges Effy for the GCW World Championship in June and wins a six-man at "
                      "GCW/JCW The 2 Day War in August."),
            dict(year="2026", title="Guilty plea and sentence",
                 desc="Pleads guilty in August to second-degree assault and armed criminal action. "
                      "Sentenced October 9 to six years, with the chance to earn probation after a "
                      "120-day program."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he traded belts with.",
        cards=[
            dict(name="Shane Douglas", slug="shane-douglas",
                 desc="Beat Scorpio in the 1994 NWA tournament final and threw down the belt, took "
                      "his fourth TV title at A Matter of Respect in 1996, and beat him again in the "
                      "Extreme Reunion main event in 2012."),
            dict(name="Eddie Guerrero", slug="eddie-guerrero",
                 desc="Took the ECW TV title from Scorpio at Three Way Dance on April 8, 1995. "
                      "Scorpio won it back on August 25."),
            dict(name="Dean Malenko",
                 desc="Ended Scorpio's first TV reign the day after it began, November 4, 1994, and "
                      "lost the belt back to him at Extreme Warfare on March 18, 1995."),
            dict(name="Mikey Whipwreck",
                 desc="Took both of Scorpio's belts at Holiday Hell on December 29, 1995. Scorpio "
                      "regained the TV title a week later at House Party."),
            dict(name="Taz", slug="taz",
                 desc="A named ECW feud. Scorpio came back for one night at House Party 1998 as "
                      "Taz's mystery opponent."),
            dict(name="The Nasty Boys",
                 desc="Lost the WCW tag titles to Scorpio and Bagwell at an October 4, 1993 taping "
                      "and took them back at Halloween Havoc."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Interviews &amp; Coaching",
        lead="Most of what he said on the record, he said in one long interview.",
        rows=[
            dict(when="2004", title="Straight Shootin'", kind="Interview",
                 desc="An ROH shoot interview. He said he used crack cocaine in his ECW and WWF "
                      "years and did not stop until after his 1999 release."),
            dict(when="2015", title="Bleacher Report retrospective", kind="Feature",
                 desc="A full career look back by Erik Beaston, July 22, 2015."),
            dict(when="2019&ndash;", title="Rocky Mountain Pro Wrestling Academy", kind="Coaching",
                 desc="Head trainer in Golden, Colorado, with a production role for the promotion."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("4",    "ECW TV reigns, a record"),
            ("62",   "Days with two ECW titles"),
            ("2001", "First GHC tag champions"),
        ],
        rows=[
            dict(name="Most ECW World Television Championship reigns",
                 sub="Four, between November 1994 and May 1996, the most of any champion."),
            dict(name="ECW TV and tag champion at once",
                 sub="October 28 to December 29, 1995, after beating Rocco Rock title for title."),
            dict(name="Finalist on the night ECW broke from the NWA",
                 sub="NWA World Title Tournament final, August 27, 1994, lost to Shane Douglas."),
            dict(name="Inaugural GHC Tag Team champion",
                 sub="With Vader, October 19, 2001, Yokohama."),
            dict(name="Tag champion in WCW, ECW and NOAH",
                 sub="With Marcus Bagwell (1993), The Sandman (1995), Vader (2001) and Doug "
                     "Williams (2005)."),
            dict(name="Most Underrated Wrestler, 1997",
                 sub="Wrestling Observer Newsletter, per Wikipedia and a fan wiki. Bleacher Report "
                     "credits Pro Wrestling Illustrated."),
            dict(name="Hardcore Hall of Fame", sub="Class of 2014."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/2_Cold_Scorpio"),
        dict(k="Wikipedia", v="ECW World Television Champions",
             href="https://en.wikipedia.org/wiki/List_of_ECW_World_Television_Champions"),
        dict(k="Wikipedia", v="ECW World Tag Team Champions",
             href="https://en.wikipedia.org/wiki/List_of_ECW_World_Tag_Team_Champions"),
        dict(k="Wikipedia", v="NWA World Title Tournament (1994)",
             href="https://en.wikipedia.org/wiki/NWA_World_Title_Tournament"),
        dict(k="Wikipedia", v="GHC Tag Team Championship",
             href="https://en.wikipedia.org/wiki/GHC_Tag_Team_Championship"),
        dict(k="Bleacher Report", v="Career retrospective, 2015",
             href="https://bleacherreport.com/articles/2528368-full-career-retrospective-and-greatest-moments-for-2-cold-scorpio"),
        dict(k="Fightful", v="Guilty plea, August 3, 2026",
             href="https://fightful.com/wrestling-news/2-cold-scorpio-pleads-guilty-to-second-degree-assault-armed-criminal-action-will-be-sentenced-in-october"),
        dict(k="Wrestling Inc", v="Sentencing report, October 10, 2026",
             href="https://www.wrestlinginc.com/2283130/wwe-2-cold-scorpio-six-years-prison-sentence-probabtion/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/2-cold-scorpio.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What is 2 Cold Scorpio's real name?",
            a="Charles Bernard Scaggs. He was born October 25, 1965 in Denver, Colorado.",
            q_ld="What is 2 Cold Scorpio's real name?",
            a_ld="2 Cold Scorpio's real name is Charles Bernard Scaggs. He was born on October 25, "
                 "1965 in Denver, Colorado."),
        dict(
            q="Who was Flash Funk?",
            a="2 Cold Scorpio's WWF character. He debuted as Flash Funk at Survivor Series on "
              "November 17, 1996, a flamboyant dancer who came out with valets called the Funkettes "
              "or Fly Girls. He later went back to Scorpio. He used Flash Funk again in WWE "
              "developmental in 2006 and 2007.",
            q_ld="Who was Flash Funk in the WWF?",
            a_ld="Flash Funk was the WWF character of 2 Cold Scorpio (Charles Scaggs). He debuted at "
                 "Survivor Series on November 17, 1996, accompanied by valets called the Funkettes, "
                 "and later reverted to the name Scorpio."),
        dict(
            q="How many times did 2 Cold Scorpio win the ECW Television Championship?",
            a="Four, more than anyone else: November 3, 1994; March 18, 1995; August 25, 1995; and "
              "January 5, 1996. Shane Douglas ended the last reign on May 11, 1996.",
            q_ld="How many times did 2 Cold Scorpio win the ECW World Television Championship?",
            a_ld="2 Cold Scorpio won the ECW World Television Championship four times, the most of "
                 "any champion, between November 3, 1994 and January 5, 1996. His fourth reign ended "
                 "against Shane Douglas on May 11, 1996."),
        dict(
            q="Who did 2 Cold Scorpio hold the ECW tag titles with?",
            a="The Sandman. Scorpio beat Rocco Rock of The Public Enemy in a title-for-title match "
              "on October 28, 1995 and chose The Sandman as his partner. They held the belts 62 "
              "days. He never held them with Tommy Dreamer.",
            q_ld="Who did 2 Cold Scorpio win the ECW World Tag Team Championship with?",
            a_ld="2 Cold Scorpio won the ECW World Tag Team Championship once, with The Sandman, on "
                 "October 28, 1995, after beating Rocco Rock in a title-for-title match. They held "
                 "the titles for 62 days until December 29, 1995."),
        dict(
            q="Did 2 Cold Scorpio win a title in WCW?",
            a="Yes. With Marcus Bagwell he beat The Nasty Boys for the WCW World Tag Team "
              "Championship at a WCW Saturday Night taping on October 4, 1993, aired October 23. "
              "The Nasty Boys won the belts back at Halloween Havoc on October 24, 1993.",
            q_ld="Did 2 Cold Scorpio win a championship in WCW?",
            a_ld="Yes. 2 Cold Scorpio and Marcus Bagwell won the WCW World Tag Team Championship from "
                 "The Nasty Boys at a taping on October 4, 1993, and lost the titles back to them at "
                 "Halloween Havoc on October 24, 1993."),
        dict(
            q="What did 2 Cold Scorpio have to do with ECW leaving the NWA?",
            a="He was the other man in the final. On August 27, 1994 at the ECW Arena, Shane Douglas "
              "beat Scorpio to win the NWA World Title Tournament, then threw the NWA belt down and "
              "declared himself ECW champion. ECW announced its split from the NWA two days later.",
            q_ld="Who did Shane Douglas beat in the 1994 NWA World Title Tournament final?",
            a_ld="Shane Douglas beat 2 Cold Scorpio in the NWA World Title Tournament final on August "
                 "27, 1994 at the ECW Arena in Philadelphia, then threw down the NWA World "
                 "Heavyweight Championship belt."),
        dict(
            q="What titles did 2 Cold Scorpio win in NOAH?",
            a="The GHC Tag Team Championship twice and the GHC Openweight Hardcore Championship once. "
              "He and Vader were the first GHC tag champions, from October 19, 2001. He won the tag "
              "belts again with Doug Williams on January 23, 2005, and the Hardcore title on "
              "November 5, 2005.",
            q_ld="What championships did 2 Cold Scorpio win in Pro Wrestling NOAH?",
            a_ld="In Pro Wrestling NOAH, 2 Cold Scorpio won the GHC Tag Team Championship twice, "
                 "with Vader in 2001 as the first champions and with Doug Williams in 2005, and the "
                 "GHC Openweight Hardcore Championship in 2005."),
        dict(
            q="What happened in 2 Cold Scorpio's criminal case?",
            a="He was arrested in June 2024 after a man was stabbed at a Kansas City travel center "
              "where Scaggs worked as a security guard; he said it was self-defense. In August 2026 "
              "he pleaded guilty to second-degree assault and armed criminal action. On October 9, "
              "2026 he was sentenced to six years in prison, with the chance to earn probation after "
              "a 120-day program.",
            q_ld="What was 2 Cold Scorpio sentenced to?",
            a_ld="Charles Scaggs, known as 2 Cold Scorpio, pleaded guilty in August 2026 to "
                 "second-degree assault and armed criminal action over a June 2024 stabbing in "
                 "Kansas City, Missouri. On October 9, 2026 he was sentenced to six years in prison, "
                 "with the chance to earn probation after completing a 120-day program."),
        dict(
            q="What is 2 Cold Scorpio doing in 2026?",
            a="He was sentenced on October 9, 2026, and no later update had been reported as of "
              "November 9, 2026. His last match found was in August 2025, a six-man win at GCW/JCW "
              "The 2 Day War.",
            q_ld="What is 2 Cold Scorpio doing in 2026?",
            a_ld="As of November 9, 2026, 2 Cold Scorpio had been sentenced on October 9, 2026 to six "
                 "years in prison with the chance to earn probation after a 120-day program. His last "
                 "reported match was in August 2025."),
        dict(
            q="What was 2 Cold Scorpio's finisher?",
            a="The 450 splash. A fan wiki also lists the Tumbleweed, a somersault corkscrew leg drop.",
            q_ld="What was 2 Cold Scorpio's finishing move?",
            a_ld="2 Cold Scorpio's best-known finishing move was the 450 splash."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Charles Bernard Scaggs"),
        dict(label="Born", value="October 25, 1965", sub="Denver, Colorado &middot; age 61"),
        dict(label="Billed from", value="Denver, Colorado"),
        dict(label="Height", value="5&#8242;11&#8243;", sub="180 cm, as billed"),
        dict(label="Weight", value="243 lb", sub="110 kg &middot; as billed"),
        dict(label="Trained at", value="NJPW Dojo", sub="on Vader's recommendation"),
        dict(label="Debut", value="1985"),
        dict(label="WCW debut", value="November 18, 1992", sub="Clash of the Champions XXI"),
        dict(label="WWF debut", value="November 17, 1996", sub="Survivor Series, as Flash Funk"),
        dict(label="Last match", value="August 2025", sub="six-man win, GCW/JCW The 2 Day War"),
        dict(label="Finisher", value="450 splash"),
        dict(label="Also known as", value="Flash Funk &middot; Scorpio &middot; Black Wazuma &middot; 2 Gold Scorpio"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1965-10-25",
    bornplace="Denver, Colorado, United States",
    nationality="United States",
    height_cm=180,
    weight_kg=110,
    ld=dict(
        alternateName=["Charles Scaggs", "Charles Bernard Scaggs", "Flash Funk", "Too Cold Scorpio",
                       "Scorpio", "Black Wazuma", "2 Gold Scorpio"],
        award=["ECW World Television Championship (4 reigns, 1994-1996)",
               "ECW World Tag Team Championship (1 reign, with The Sandman, 1995)",
               "WCW World Tag Team Championship (1 reign, with Marcus Bagwell, 1993)",
               "GHC Tag Team Championship (2 reigns, with Vader in 2001 and Doug Williams in 2005)",
               "GHC Openweight Hardcore Championship (1 reign, 2005)",
               "Chikara Rey de Voladores (2013)",
               "WPW Championship (2018)",
               "Hardcore Hall of Fame (Class of 2014)"],
        knowsAbout=["Professional wrestling", "Extreme Championship Wrestling", "WCW", "WWF",
                    "Pro Wrestling NOAH", "Wrestling training"],
        description="2 Cold Scorpio (Charles Bernard Scaggs, born 1965) is an American professional "
                    "wrestler. He won the WCW World Tag Team Championship with Marcus Bagwell in "
                    "1993, held the ECW World Television Championship a record four times and the "
                    "ECW World Tag Team Championship with The Sandman, wrestled in the WWF as Flash "
                    "Funk from 1996 to 1999, and won the GHC Tag Team Championship twice in Pro "
                    "Wrestling NOAH. In October 2026 he was sentenced to six years in prison after "
                    "pleading guilty to second-degree assault and armed criminal action.",
        sameAs=["https://en.wikipedia.org/wiki/2_Cold_Scorpio"],
    ),
)
