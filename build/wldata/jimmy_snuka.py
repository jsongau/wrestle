# -*- coding: utf-8 -*-
"""Jimmy Snuka - dossier data.

Built FROM data/jimmy-snuka.md (compiled November 9, 2026). Every fact below
traces to a source listed there: Wikipedia's Jimmy Snuka, WrestleMania 2,
WrestleMania VII, Survivor Series 1996 and US title list pages; WWE.com's
obituary statement and coconut feature; Sports Illustrated; Time; the Post and
Courier; and site dossiers already verified (ecw, roddy-piper, rick-rude,
ted-dibiase, bob-backlund, terry-funk, 2-cold-scorpio, tommy-dreamer).

Status, as of November 9, 2026: legacy. James Reiher Snuka died January 15,
2017, aged 73, in Florida. The page states his August 2015 stomach cancer
diagnosis, not a cause of death, because no official cause statement was
opened. Place of death conflicts (Coral Springs vs Pompano Beach), so the page
says Florida.

The Argentino case is stated in two neutral sentences (overview correction
paragraph) and one FAQ answer, exactly as reputable sources report: charged in
September 2015, found incompetent to stand trial in June 2016, charges
dismissed January 3, 2017, twelve days before his death. No further detail.

New page: there was no earlier /wrestlers/jimmy-snuka/ to harvest.

Brief premise check:
  * "WrestleMania 2 role": he had none. Wikipedia's WrestleMania 2 article does
    not list him anywhere; he had left the WWF in July 1985. The page says so
    in an FAQ rather than inventing a role.

Deliberate omissions:
  * No career win-loss total. Cagematch is JS-gated; none was verified.
  * No Signature section. No star rating for any Snuka match was verified.
  * No walk-out band. His entrance theme was not confirmed in an opened source.
  * No social links and no pulse: he died in 2017.
  * WrestleMania I is not a table row: he worked Hogan and Mr. T's corner and
    did not wrestle. Undated bouts (the 1982 MSG cage win over Lou Albano, WCW
    Slamboree 1993, Survivor Series 1990, The Night the Line Was Crossed, his
    last ECW and last career matches) stay in prose because a date or an
    opponent was not confirmed.
  * Hall of Fame inductor not printed; no opened source names one.
  * Chris Benoit: not relevant to this subject; never linked.
"""

ROWS = [
    # ---- NWA territories
    dict(result="W", date="1973-11-16", promo="NWA", landmark=True,
         event="Pacific Northwest Wrestling", opponent="Bull Ramos",
         stip="First of six Pacific Northwest heavyweight reigns",
         title="NWA Pacific Northwest Heavyweight"),
    dict(result="W", date="1979-09-01", promo="NWA", landmark=True,
         event="Mid-Atlantic, Charlotte", opponent="Ricky Steamboat",
         stip="Tournament final for the vacant title", title="NWA United States Heavyweight"),
    dict(result="L", date="1980-04-19", promo="NWA",
         event="Mid-Atlantic, Greensboro", opponent="Ric Flair",
         stip="Ends a 231-day reign", title="NWA United States Heavyweight"),
    # ---- WWF, first run
    dict(result="L", date="1982-06-28", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Bob Backlund",
         stip="Steel cage; Snuka missed the splash off the top and Backlund escaped; PWI Match of the Year",
         title=""),
    dict(result="L", date="1983-10-17", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Don Muraco",
         stip="Steel cage; after the loss he hit the Superfly Splash off the top of the cage",
         title=""),
    dict(result="W", date="1985-02-18", promo="WWF",
         event="The War to Settle the Score", opponent="Bob Orton Jr.",
         stip="Singles", title=""),
    # ---- WWF, return
    dict(result="L", date="1989-08-28", promo="WWF",
         event="SummerSlam", opponent="Ted DiBiase",
         stip="Countout, 6:27, after Virgil interfered", title=""),
    dict(result="L", date="1989-11-23", promo="WWF", type="tag",
         event="Survivor Series", opponent="Curt Hennig",
         stip="Elimination match; pinned as one of the last two men", title=""),
    dict(result="L", date="1990-01-21", promo="WWF", type="tag",
         event="Royal Rumble", opponent="The 1990 Rumble field",
         stip="Eliminated by Hulk Hogan after about 17 minutes", title=""),
    dict(result="L", date="1990-04-01", promo="WWF",
         event="WrestleMania VI", opponent="Rick Rude",
         stip="Singles, 3:59", title=""),
    dict(result="L", date="1991-03-24", promo="WWF", landmark=True,
         event="WrestleMania VII", opponent="The Undertaker",
         stip="Tombstone, 4:20; the first win of the WrestleMania streak", title=""),
    dict(result="L", date="1992-01-19", promo="WWF", type="tag",
         event="Royal Rumble", opponent="The 1992 Rumble field",
         stip="Eliminated by The Undertaker after three minutes", title=""),
    dict(result="L", date="1992-02-08", promo="WWF",
         event="Los Angeles", opponent="Shawn Michaels",
         stip="His last WWF match before leaving in 1992", title=""),
    # ---- ECW
    dict(result="W", date="1992-04-25", promo="ECW", landmark=True,
         event="ECW live event, Mount Tabor, Pa.", opponent="Salvatore Bellomo",
         stip="After winning a battle royal; becomes the first champion",
         title="ECW Heavyweight Championship"),
    dict(result="L", date="1992-04-26", promo="ECW",
         event="ECW live event, Philadelphia", opponent="Johnny Hotbody",
         stip="Loses the title the next night", title="ECW Heavyweight Championship"),
    dict(result="W", date="1992-07-14", promo="ECW",
         event="ECW live event, Philadelphia", opponent="Johnny Hotbody",
         stip="Second reign, 78 days", title="ECW Heavyweight Championship"),
    dict(result="W", date="1992-07-15", promo="ECW",
         event="ECW live event", opponent="The Sandman",
         stip="Title defense against Mr. Sandman", title="ECW Heavyweight Championship"),
    dict(result="L", date="1992-09-30", promo="ECW",
         event="ECW live event, Philadelphia", opponent="Don Muraco",
         stip="Title change", title="ECW Heavyweight Championship"),
    dict(result="W", date="1993-03-12", promo="ECW",
         event="ECW", opponent="Eight-man tournament",
         stip="Wins the vacant title at 49, its oldest champion", title="ECW Television Championship"),
    dict(result="L", date="1993-10-01", promo="ECW", landmark=True,
         event="NWA Bloodfest", opponent="Terry Funk",
         stip="Steel cage, title change", title="ECW Television Championship"),
    dict(result="W", date="1994-03-26", promo="ECW",
         event="Ultimate Jeopardy", opponent="Tommy Dreamer",
         stip="Steel cage", title=""),
    # ---- WWF / WWE, legend years
    dict(result="NC", date="1996-11-17", promo="WWF", type="tag", landmark=True,
         event="Survivor Series", opponent="Diesel, Faarooq, Razor Ramon & Vader",
         stip="4-on-4 with Flash Funk, Savio Vega and Yokozuna, 9:48; eliminated Razor Ramon; the night after his Hall of Fame induction",
         title=""),
    dict(result="W", date="2005-11-01", promo="WWE",
         event="Taboo Tuesday", opponent="Rob Conway",
         stip="Singles", title=""),
    dict(result="L", date="2007-06-24", promo="WWE", type="tag",
         event="Vengeance: Night of Champions", opponent="Deuce & Domino",
         stip="With Sgt. Slaughter; Deuce is his son, Jimmy Snuka Jr.", title="WWE Tag Team Championship"),
    dict(result="L", date="2009-04-05", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 25", opponent="Chris Jericho",
         stip="3-on-1 handicap elimination with Roddy Piper and Ricky Steamboat; Snuka eliminated first; 8:33",
         title=""),
]

DATA = dict(
    slug="jimmy-snuka",
    name="Jimmy Snuka",
    realname="James Reiher Snuka",
    epithet="Superfly",
    hook="Record, Titles & the Cage Dive",
    art="jimmy-snuka",

    meta_desc=("Superfly Jimmy Snuka: six-time Pacific Northwest champion, NWA United States "
               "champion, the 1983 Madison Square Garden cage dive onto Don Muraco, the Piper's "
               "Pit coconut, the first ECW Heavyweight Champion, 1996 Hall of Famer. Sourced record "
               "and career."),
    og_desc=("Superfly Jimmy Snuka: Hawaii and the Pacific Northwest, the Backlund and Muraco cage "
             "matches, WrestleMania I, the first ECW title, the Hall of Fame. All sourced."),
    tw_desc="Jimmy Snuka: the Superfly Splash off the top of a Madison Square Garden cage, and the first ECW champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1970",
    height_imp="5&#8242;10&#8243;",
    weight_lb="235",
    vitals_tagline="Superfly",
    support_note="Read &middot; Remember",
    sp_items=[
        dict(ic="WWE", title="WWE statement", sub="On his death, 2017",
             tag="Read", href="https://wwe.com/amp/article/wwe-hall-of-famer-jimmy-superfly-snuka-passes-away"),
        dict(ic="PP", title="The coconut", sub="WWE.com on the Piper's Pit segment",
             tag="Read", href="https://www.wwe.com/inside/listthis/roughsoftsuperstars/roughsoft8"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Jimmy_Snuka"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 1996 &middot; first ECW Heavyweight Champion &middot; the cage dive at the Garden",
    hero_tag="Born in Fiji &middot; billed from the Fiji Islands &middot; <em>Hawaii &middot; Pacific "
             "Northwest &middot; NWA &middot; WWF &middot; ECW &middot; 1970&ndash;2015</em>",
    now_label="1943&ndash;2017",
    now_bold="Died January 15, 2017, at 73",
    now_tail=(" &middot; in Florida &middot; WWE Hall of Famer since 1996; WWE called him &ldquo;the "
              "pioneer of high-flying offense&rdquo; to many"),
    hstats=[
        dict(value="6",    x=True,  label="Pacific NW Heavyweight Titles"),
        dict(value="2",    x=True,  label="ECW World Title Reigns"),
        dict(value="1996", x=False, label="Hall of Fame Class"),
        dict(value="1983", x=False, label="The Garden Cage Dive"),
    ],
    ghost_link="From Mr. Waikiki to the top of the Garden cage",
    vlabel="Est. 1970 &middot; Hawaii",
    mono="SF",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Jimmy Snuka</b> made the top rope a destination. On October 17, 1983 he lost a steel "
        "cage match to Don Muraco at Madison Square Garden, then climbed to the top of the cage "
        "and came down on Muraco with the Superfly Splash. About 20,000 people watched. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1983</span>'
        '<span class="pull-cap">The Garden cage dive onto Don Muraco, October 17, 1983</span></span>'
        "Mick Foley, Tommy Dreamer, The Sandman and Bubba Ray Dudley were in the building, and "
        "all of them later said that night pushed them toward wrestling. When he died, WWE "
        "called the dive one of its most iconic moments and called Snuka the pioneer of "
        "high-flying offense to many fans.",

        "He was born James Wiley Smith in Fiji on May 18, 1943, and grew up in the Marshall "
        "Islands and Hawaii, where he won Mr. Hawaii, Mr. Waikiki and Mr. North Shore as a "
        "bodybuilder. He trained at Dean Ho's gym and debuted in Hawaii in 1970 as Jimmy "
        "Kealoha. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">6&times;</span>'
        '<span class="pull-cap">NWA Pacific Northwest Heavyweight Championship reigns, the first on November 16, 1973</span></span>'
        "In Don Owen's Pacific Northwest territory he won the heavyweight title six times and "
        "the tag titles six times with Dutch Savage, and feuded with Jesse Ventura for two "
        "years. He won titles in Texas, then went to the Mid-Atlantic, where he teamed with "
        "Paul Orndorff and Ray Stevens and beat Ricky Steamboat for the vacant NWA United "
        "States Championship on September 1, 1979. In Georgia he won the National tag titles "
        "with Terry Gordy.",

        "The WWF signed him in January 1982 as a heel managed by Captain Lou Albano. That June "
        "he missed the splash off the top of the cage against Bob Backlund in a Garden match "
        "that PWI named its Match of the Year. Buddy Rogers became his manager, Snuka fired "
        "Albano and turned face, and in 1984 Roddy Piper broke a coconut over his head on "
        "Piper's Pit. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">ECW Heavyweight Champion, April 25, 1992</span></span>'
        "He worked Hulk Hogan and Mr. T's corner at WrestleMania I, left in July 1985, returned "
        "from 1989 to 1992, and lost to The Undertaker at WrestleMania VII, the first win of "
        "the streak. On April 25, 1992 he became the first <a href=\"/titles/ecw-world-championship/\">ECW Heavyweight Champion</a>, and he held "
        "that title twice and the ECW Television title once. WWE inducted him into its Hall of "
        "Fame in 1996.",

        "Nancy Argentino, 23, who traveled with Snuka, died on May 10, 1983, near Allentown, "
        "Pennsylvania. In September 2015 he was charged with third-degree murder and "
        "involuntary manslaughter in her death; in June 2016 a judge found him mentally "
        "incompetent to stand trial, and the charges were dismissed on January 3, 2017, twelve "
        "days before he died.",

        "He was diagnosed with stomach cancer in August 2015 and died on January 15, 2017, at "
        "73, in Florida. His daughter Tamina announced his death. She wrestles for WWE, and his "
        "son Jimmy Snuka Jr. wrestled there as Deuce. Through his marriage to Sharon Snuka he "
        "was part of the Anoa'i family, and Dwayne &ldquo;The Rock&rdquo; Johnson was his nephew by marriage. His "
        "last match came on May 15, 2015, at 71.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NWA", "WWF", "ECW", "WWE"],
        promo_labels={"NWA": "NWA territories", "WWF": "WWF", "ECW": "ECW", "WWE": "WWE"},
        stats=[
            ("6&times;", "Pacific NW titles"),
            ("1979",     "NWA US champion"),
            ("1982",     "PWI Match of the Year"),
            ("1983",     "Garden cage dive"),
            ("1992",     "First ECW champion"),
            ("2009",     "WrestleMania 25"),
        ],
        lead=("Twenty-five documented bouts and title changes from 1973 to 2009, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. WrestleMania I is not in the table because Snuka worked a corner "
              "that night and did not wrestle. Filter by promotion or match type, tap a column "
              "header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "ECW Heavyweight"),
            ("1&times;", "NWA United States"),
            ("6&times;", "Pacific NW Heavyweight"),
            ("1996",     "Hall of Fame"),
        ],
        lead=("He never held the WWF Championship. His gold came from the territories and from "
              "ECW, where his name sits first on the heavyweight title's list."),
        rows=[
            dict(ic="ECW", name="ECW Heavyweight Championship", count="2",
                 sub="First champion, April 25, 1992, after a battle royal and a win over Salvatore "
                     "Bellomo; lost to Johnny Hotbody the next night &middot; regained July 14, 1992; "
                     "lost to Don Muraco September 30, 1992 &middot; WWE counts ECW reigns only from "
                     "August 27, 1994"),
            dict(ic="TV", name="ECW Television Championship", count="1",
                 sub="Won the vacant title March 12, 1993, at 49, its oldest champion &middot; lost to "
                     "Terry Funk in a cage at NWA Bloodfest, October 1, 1993"),
            dict(ic="US", name="NWA United States Heavyweight Championship", count="1",
                 sub="September 1, 1979, Charlotte, over Ricky Steamboat in a tournament final &middot; "
                     "lost to Ric Flair April 19, 1980, Greensboro &middot; 231 days"),
            dict(ic="PNW", name="NWA Pacific Northwest Heavyweight Championship", count="6",
                 sub="First won from Bull Ramos, November 16, 1973"),
            dict(ic="PNW", name="NWA Pacific Northwest Tag Team Championship", count="6",
                 sub="With Dutch Savage"),
            dict(ic="MA", name="NWA Mid-Atlantic Tag Team Championship", count="1",
                 sub="1979, with Paul Orndorff, over Baron von Raschke and Greg Valentine"),
            dict(ic="NT", name="NWA National Tag Team Championship", count="1",
                 sub="With Terry Gordy, over Ted DiBiase and Steve Olsonoski"),
            dict(ic="TX", name="NWA Texas Heavyweight and Texas Tag Team Championships", count="1",
                 sub="1977"),
            dict(ic="IWS", name="IWS United States Championship", count="1",
                 sub="June 22, 2002"),
            dict(ic="HOF", name="WWF Hall of Fame", count="1",
                 sub="Class of 1996, inducted the night before Survivor Series 1996 in New York "
                     "&middot; Professional Wrestling Hall of Fame 2012 &middot; WWE lifetime "
                     "achievement award, August 26, 2002"),
            dict(ic="PWI", name="Awards", count="6",
                 sub="PWI Match of the Year 1982 &middot; PWI Most Popular Wrestler 1983 &middot; PWI "
                     "Tag Team of the Year 1980 with Ray Stevens &middot; Observer Best Flying Wrestler "
                     "1981 &middot; Observer Best Wrestling Maneuver 1981 and 1983 &middot; Observer Tag "
                     "Team of the Year 1981 with Terry Gordy"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Partners, managers and one stable.",
        cards=[
            dict(era="Pacific Northwest &middot; 1970s",
                 name="Snuka &amp; Dutch Savage",
                 members="Jimmy Snuka, Dutch Savage",
                 desc="Six Pacific Northwest tag title reigns in Don Owen's territory."),
            dict(era="Mid-Atlantic &middot; 1979&ndash;1980",
                 name="Paul Orndorff, then Ray Stevens",
                 members="Jimmy Snuka with Paul Orndorff; with Ray Stevens",
                 desc="Tag titles with Orndorff in 1979. With Stevens he was PWI's Tag Team of the "
                      "Year for 1980."),
            dict(era="Georgia &middot; All Japan &middot; 1981",
                 name="Terry Gordy, Bruiser Brody",
                 members="Jimmy Snuka with Terry Gordy; with Bruiser Brody",
                 desc="National tag titles and the Observer's 1981 Tag Team of the Year with Gordy. "
                      "The 1981 World's Strongest Tag Determination League with Brody."),
            dict(era="WWF &middot; 1982",
                 name="Albano, then Buddy Rogers",
                 members="Managers: Captain Lou Albano; Buddy Rogers",
                 desc="He arrived as Albano's heel, then took Rogers as his manager, fired Albano "
                      "and turned face. He later beat Albano in a Garden cage."),
            dict(era="ECW &middot; 1993",
                 name="Hotstuff International",
                 members="Paul E. Dangerously's stable",
                 desc="He joined on April 6, 1993, months after his heel turn, a chair attack on Tod "
                      "Gordon in October 1992."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One splash, several names.",
        cards=[
            dict(mono="JK", era="Hawaii &middot; 1970", name="Jimmy Kealoha",
                 desc="His debut name, against Maxwell &ldquo;Bunny&rdquo; Butler. He also worked "
                      "as Lani Kealoha."),
            dict(mono="SF", era="Pacific Northwest &middot; NWA &middot; 1973&ndash;1981", name="Superfly",
                 desc="Six heavyweight reigns for Don Owen, a feud with Jesse Ventura, then the US "
                      "title in the Mid-Atlantic."),
            dict(mono="JP", era="Japan &middot; 1981&ndash;1988", name="Big Snuka / Great Snuka",
                 desc="Names from his Japanese tours with All Japan and New Japan. In 1988 he won "
                      "All Japan's tag league Technique Award with Tiger Mask (Mitsuharu Misawa)."),
            dict(mono="H", era="WWF &middot; 1982", name="Albano's heel",
                 desc="The newcomer who missed the splash on Bob Backlund from the top of the "
                      "cage."),
            dict(mono="F", era="WWF &middot; 1982&ndash;1985", name="The Garden's hero",
                 desc="The Rogers-managed babyface: the Muraco cage dive, the coconut, the "
                      "WrestleMania I corner."),
            dict(mono="ECW", era="ECW &middot; 1992&ndash;1994", name="The first champion",
                 desc="ECW's first heavyweight champion, then a heel with Hotstuff International."),
            dict(mono="HOF", era="1996&ndash;2015", name="The legend",
                 desc="Hall of Famer, occasional WWE competitor through WrestleMania 25, and an "
                      "independent wrestler until 2015. Also billed as Tami Snuka."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Bodybuilder in Hawaii to the first name on the ECW title.",
        rows=[
            dict(year="1970", title="Debut in Hawaii",
                 desc="Trained at Dean Ho's gym, he debuts as Jimmy Kealoha. Older listings give "
                      "1968."),
            dict(year="1973", title="Pacific Northwest champion",
                 desc="Beats Bull Ramos on November 16 for the first of six heavyweight reigns; six "
                      "tag reigns with Dutch Savage follow."),
            dict(year="1977", title="Texas",
                 desc="Wins the NWA Texas heavyweight and tag titles."),
            dict(year="1979", title="United States champion",
                 desc="Tag titles with Paul Orndorff; beats Ricky Steamboat for the vacant US title "
                      "on September 1."),
            dict(year="1980", title="Loses the US title to Flair",
                 desc="Ric Flair takes it on April 19 in Greensboro. PWI Tag Team of the Year with "
                      "Ray Stevens."),
            dict(year="1981", title="Gordy and Brody",
                 desc="National tag titles with Terry Gordy; the tag league in All Japan with Bruiser "
                      "Brody; Observer Best Flying Wrestler."),
            dict(year="1982", title="WWF, the Backlund cage",
                 desc="Debuts in January with Lou Albano; loses the June 28 Garden cage match to Bob "
                      "Backlund; turns face with Buddy Rogers."),
            dict(year="1983", title="The cage dive",
                 desc="Loses to Don Muraco in a Garden cage on October 17, then dives from the top "
                      "of the cage onto him."),
            dict(year="1984", title="The coconut",
                 desc="Roddy Piper breaks a coconut over his head on Piper's Pit. Late in the year "
                      "he enters rehab."),
            dict(year="1985", title="WrestleMania I, then out",
                 desc="Beats Bob Orton Jr. on February 18; works Hogan and Mr. T's corner on March "
                      "31; leaves the WWF in July for New Japan and the AWA."),
            dict(year="1989", title="Back in the WWF",
                 desc="Appears at WrestleMania V, returns on TV May 27, loses to Ted DiBiase at "
                      "SummerSlam."),
            dict(year="1991", title="The streak's first win",
                 desc="Loses to The Undertaker at WrestleMania VII on March 24 in 4:20."),
            dict(year="1992", title="First ECW champion",
                 desc="Last WWF match against Shawn Michaels on February 8; wins the new ECW title "
                      "on April 25 and regains it July 14."),
            dict(year="1993", title="TV champion, then Hotstuff",
                 desc="Wins the ECW TV title March 12, joins Hotstuff International April 6, and "
                      "loses the TV title to Terry Funk at Bloodfest."),
            dict(year="1994", title="Dreamer, then out of ECW",
                 desc="Beats Tommy Dreamer in a cage at Ultimate Jeopardy; last ECW match beside "
                      "Tazz at Hardcore Heaven in August."),
            dict(year="1996", title="Hall of Fame",
                 desc="Inducted the night before Survivor Series, where he works the 4-on-4 match "
                      "at the Garden."),
            dict(year="2007", title="Against his son",
                 desc="With Sgt. Slaughter he loses to tag champions Deuce and Domino; Deuce is his "
                      "son."),
            dict(year="2009", title="WrestleMania 25",
                 desc="Teams with Roddy Piper and Ricky Steamboat against Chris Jericho on April 5."),
            dict(year="2015", title="Charged; last match",
                 desc="Wrestles his last match May 15. Diagnosed with stomach cancer in August, and "
                      "charged in September in the 1983 death of Nancy Argentino."),
            dict(year="2017", title="Case dismissed; dies",
                 desc="Found incompetent to stand trial in 2016, the charges are dismissed January 3. "
                      "He dies January 15, at 73."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men on the other side of the cage.",
        cards=[
            dict(name="Bob Backlund", slug="bob-backlund",
                 desc="The June 28, 1982 Garden cage match. Snuka went to the top of the cage, "
                      "missed the splash, and Backlund got out. PWI's Match of the Year."),
            dict(name="Don Muraco",
                 desc="Beat Snuka in the October 17, 1983 Garden cage match and took the dive "
                      "afterward. Muraco also took the ECW title from him on September 30, 1992."),
            dict(name="Roddy Piper", slug="roddy-piper",
                 desc="The 1984 Piper's Pit coconut, the feud that ran through that summer, and "
                      "the WrestleMania I main event, where Snuka stood in Hogan's corner. They "
                      "were partners at WrestleMania 25."),
            dict(name="Captain Lou Albano",
                 desc="His first WWF manager. Snuka fired him when Buddy Rogers took over and beat "
                      "him in a Garden cage."),
            dict(name="Jesse Ventura",
                 desc="A two-year feud in Don Owen's Pacific Northwest territory."),
            dict(name="Tommy Dreamer", slug="tommy-dreamer",
                 desc="Dreamer kicked out of the Superfly Splash at The Night the Line Was "
                      "Crossed in 1994. Snuka beat him in a cage at Ultimate Jeopardy."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="The moments people kept replaying.",
        rows=[
            dict(when="1983", title="The Garden cage dive", kind="Moment",
                 desc="WWE named it, in its 2017 statement, one of the company's most iconic "
                      "moments."),
            dict(when="1984", title="Piper's Pit: the coconut", kind="TV",
                 desc="Piper laid out fruit, broke a coconut over his head and sent him through "
                      "the backdrop. WWE.com ranked it No. 8 on a 2008 list."),
            dict(when="1985", title="WrestleMania I", kind="Event",
                 desc="In the corner of Hulk Hogan and Mr. T for the main event at Madison Square "
                      "Garden."),
            dict(when="1996", title="WWF Hall of Fame", kind="Honor",
                 desc="Inducted in New York the night before Survivor Series."),
            dict(when="2012", title="Autobiography", kind="Book",
                 desc="Superfly: The Jimmy Snuka Story."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1st", "ECW Heavyweight Champion"),
            ("49",  "Age at his ECW TV title"),
            ("6",   "Pacific NW heavyweight reigns"),
        ],
        rows=[
            dict(name="The first ECW Heavyweight Champion",
                 sub="April 25, 1992, after a battle royal and a win over Salvatore Bellomo."),
            dict(name="The oldest ECW Television Champion",
                 sub="Won the title on March 12, 1993, at 49."),
            dict(name="A dive that recruited a generation",
                 sub="Mick Foley, Tommy Dreamer, The Sandman and Bubba Ray Dudley attended the October "
                     "17, 1983 Garden cage match and credited it with their choice to wrestle."),
            dict(name="PWI Match of the Year, 1982",
                 sub="The Garden cage match with Bob Backlund."),
            dict(name="Observer Best Flying Wrestler, 1981",
                 sub="Plus Best Wrestling Maneuver in 1981 and 1983."),
            dict(name="The first WrestleMania loss to The Undertaker",
                 sub="WrestleMania VII, March 24, 1991, 4:20. The streak reached 21&ndash;0."),
            dict(name="Six and six in the Pacific Northwest",
                 sub="Six heavyweight reigns and six tag reigns with Dutch Savage."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The cage at "
                  "the Garden is often called 15 feet tall; that figure is not adopted here."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Statement on his death, January 2017",
             href="https://wwe.com/amp/article/wwe-hall-of-famer-jimmy-superfly-snuka-passes-away"),
        dict(k="WWE.com", v="The coconut segment", href="https://www.wwe.com/inside/listthis/roughsoftsuperstars/roughsoft8"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Jimmy_Snuka"),
        dict(k="Sports Illustrated", v="Obituary, January 15, 2017",
             href="https://www.si.com/extra-mustard/2017/01/15/jimmy-superfly-snuka-wwe-wrestler-dead"),
        dict(k="Time", v="Charges dismissed, January 3, 2017",
             href="https://time.com/4621383/jimmy-snuka-superfly-murder-charges-dismissed"),
        dict(k="Post and Courier", v="Career and case, January 2017",
             href="https://www.postandcourier.com/sports/the-rise-and-fall-of-superfly-jimmy-snuka/article_2ea642fa-e02a-11e6-8040-6fd7c3a81534.html"),
        dict(k="Wikipedia", v="NWA United States title history",
             href="https://en.wikipedia.org/wiki/List_of_WCW_United_States_Heavyweight_Champions"),
        dict(k="Wikipedia", v="WrestleMania VII", href="https://en.wikipedia.org/wiki/WrestleMania_VII"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/jimmy-snuka.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What happened in the Jimmy Snuka and Don Muraco cage match?",
            a="On October 17, 1983 at Madison Square Garden, Snuka lost a steel cage match to Don "
              "Muraco. Afterward he climbed to the top of the cage and hit the Superfly Splash on "
              "Muraco. Mick Foley, Tommy Dreamer, The Sandman and Bubba Ray Dudley were in the "
              "crowd and later credited it with their choice to wrestle.",
            q_ld="What happened in the Jimmy Snuka vs Don Muraco cage match in 1983?",
            a_ld="On October 17, 1983 at Madison Square Garden, Jimmy Snuka lost a steel cage match "
                 "to Don Muraco, then climbed to the top of the cage and dove onto Muraco with the "
                 "Superfly Splash. WWE calls it one of its most iconic moments."),
        dict(
            q="Who beat Jimmy Snuka in the 1982 cage match?",
            a="Bob Backlund, at Madison Square Garden on June 28, 1982. Snuka missed the splash "
              "off the top of the cage and Backlund got out to win. PWI named it the 1982 Match of "
              "the Year.",
            q_ld="Who won the 1982 Bob Backlund vs Jimmy Snuka cage match?",
            a_ld="Bob Backlund beat Jimmy Snuka in a steel cage match at Madison Square Garden on "
                 "June 28, 1982, after Snuka missed a splash off the top of the cage. Pro Wrestling "
                 "Illustrated named it Match of the Year."),
        dict(
            q="Why did Roddy Piper hit Jimmy Snuka with a coconut?",
            a="It was a 1984 Piper's Pit segment. Piper laid out tropical fruit to make Snuka "
              "&ldquo;feel more at home,&rdquo; broke a coconut over his head, knocked him "
              "through the backdrop and whipped him with a belt. It started their feud that summer.",
            q_ld="What happened in the Roddy Piper and Jimmy Snuka coconut segment?",
            a_ld="On a 1984 episode of Piper's Pit, Roddy Piper laid out tropical fruit for Jimmy "
                 "Snuka, then broke a coconut over his head, sent him through the backdrop and "
                 "whipped him with a belt, starting their feud."),
        dict(
            q="Was Jimmy Snuka the first ECW champion?",
            a="Yes. He won a battle royal and beat Salvatore Bellomo on April 25, 1992 to become "
              "the first ECW Heavyweight Champion. He lost it to Johnny Hotbody the next night, "
              "won it back on July 14, 1992, and lost it to Don Muraco on September 30, 1992.",
            q_ld="Who was the first ECW Heavyweight Champion?",
            a_ld="Jimmy Snuka was the first ECW Heavyweight Champion, winning the title on April "
                 "25, 1992. He held it twice in 1992."),
        dict(
            q="What did Jimmy Snuka do at WrestleMania I and WrestleMania 2?",
            a="At WrestleMania I on March 31, 1985 he was in the corner of Hulk Hogan and Mr. T, "
              "who beat Roddy Piper and Paul Orndorff. He had no role at WrestleMania 2 in April "
              "1986. He had left the WWF in July 1985 and was wrestling for New Japan and the AWA.",
            q_ld="Was Jimmy Snuka at WrestleMania I or WrestleMania 2?",
            a_ld="Jimmy Snuka was in Hulk Hogan and Mr. T's corner at WrestleMania I on March 31, "
                 "1985. He did not appear at WrestleMania 2 in 1986, having left the WWF in July "
                 "1985."),
        dict(
            q="Who did Jimmy Snuka lose to at WrestleMania VII?",
            a="The Undertaker, on March 24, 1991 in Los Angeles, in 4:20 with a Tombstone. It was "
              "the first win of the Undertaker's 21-match WrestleMania streak.",
            q_ld="Was Jimmy Snuka the Undertaker's first WrestleMania opponent?",
            a_ld="Yes. The Undertaker beat Jimmy Snuka at WrestleMania VII on March 24, 1991, the "
                 "first win of his WrestleMania streak."),
        dict(
            q="When was Jimmy Snuka inducted into the WWE Hall of Fame?",
            a="In 1996, the night before Survivor Series in New York. He wrestled in a 4-on-4 "
              "match at that Survivor Series on November 17, 1996, at Madison Square Garden.",
            q_ld="When was Jimmy Snuka inducted into the WWE Hall of Fame?",
            a_ld="Jimmy Snuka was inducted into the WWF Hall of Fame in 1996, the night before "
                 "Survivor Series 1996 in New York."),
        dict(
            q="Is Tamina Jimmy Snuka's daughter?",
            a="Yes. Tamina, born Sarona Snuka, is his daughter, and his son Jimmy Snuka Jr. "
              "wrestled in WWE as Deuce. Snuka was part of the Anoa'i family through his marriage "
              "to Sharon Snuka, and Dwayne Johnson was his nephew by marriage.",
            q_ld="Is Tamina the daughter of Jimmy Snuka?",
            a_ld="Yes. WWE wrestler Tamina is the daughter of Jimmy Snuka. Snuka was part of the "
                 "Anoa'i wrestling family through his marriage to Sharon Snuka."),
        dict(
            q="What happened with the charges against Jimmy Snuka?",
            a="Nancy Argentino, 23, who traveled with Snuka, died on May 10, 1983, near Allentown, "
              "Pennsylvania. In September 2015 he was charged with third-degree murder and "
              "involuntary manslaughter in her death; in June 2016 he was found mentally "
              "incompetent to stand trial, and the charges were dismissed on January 3, 2017, "
              "twelve days before he died.",
            q_ld="What happened to the charges against Jimmy Snuka?",
            a_ld="Jimmy Snuka was charged in September 2015 with third-degree murder and "
                 "involuntary manslaughter in the 1983 death of Nancy Argentino. In June 2016 he "
                 "was found mentally incompetent to stand trial, and the charges were dismissed on "
                 "January 3, 2017, twelve days before his death."),
        dict(
            q="When did Jimmy Snuka die?",
            a="On January 15, 2017, at 73, in Florida. He had been diagnosed with stomach cancer "
              "in August 2015. His daughter Tamina announced his death.",
            q_ld="When did Jimmy Snuka die?",
            a_ld="Jimmy Snuka died on January 15, 2017, at age 73, in Florida. He had been "
                 "diagnosed with stomach cancer in 2015."),
        dict(
            q="What was Jimmy Snuka's finishing move?",
            a="The Superfly Splash, a splash from the top rope. WWE called him the pioneer of "
              "high-flying offense to many because of it.",
            q_ld="What was Jimmy Snuka's finishing move?",
            a_ld="Jimmy Snuka's finishing move was the Superfly Splash, a splash from the top "
                 "turnbuckle."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="James Reiher Snuka", sub="born James Wiley Smith"),
        dict(label="Born", value="May 18, 1943", sub="Fiji"),
        dict(label="Died", value="January 15, 2017", sub="Florida &middot; age 73"),
        dict(label="Billed from", value="The Fiji Islands"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm &middot; as billed"),
        dict(label="Weight", value="235 lb", sub="107 kg &middot; as billed"),
        dict(label="Trained", value="Dean Ho's gym &middot; Danny Hodge"),
        dict(label="Debut", value="1970", sub="Hawaii, as Jimmy Kealoha; some listings say 1968"),
        dict(label="WWF debut", value="January 1982", sub="managed by Captain Lou Albano"),
        dict(label="Last match", value="May 15, 2015", sub="at 71"),
        dict(label="Finisher", value="Superfly Splash"),
        dict(label="Hall of Fame", value="Class of 1996"),
        dict(label="Also known as", value="Jimmy Kealoha &middot; Lani Kealoha &middot; Tami Snuka &middot; Big Snuka &middot; Great Snuka"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1943-05-18",
    bornplace="Suva, Fiji",
    nationality="Fiji",
    height_cm=178,
    weight_kg=107,
    world_titles="2",
    ld=dict(
        alternateName=["Superfly", "Superfly Jimmy Snuka", "James Reiher Snuka", "Jimmy Kealoha",
                       "Lani Kealoha", "Tami Snuka", "Big Snuka", "Great Snuka"],
        award=["ECW Heavyweight Championship (2 reigns, 1992; first champion)",
               "ECW Television Championship (1 reign, 1993)",
               "NWA United States Heavyweight Championship (1 reign, 1979-1980)",
               "NWA Pacific Northwest Heavyweight Championship (6 reigns)",
               "NWA Pacific Northwest Tag Team Championship (6 reigns, with Dutch Savage)",
               "NWA Mid-Atlantic Tag Team Championship (with Paul Orndorff, 1979)",
               "NWA National Tag Team Championship (with Terry Gordy)",
               "NWA Texas Heavyweight Championship (1977)",
               "WWF Hall of Fame (Class of 1996)",
               "Professional Wrestling Hall of Fame (2012)",
               "Pro Wrestling Illustrated Match of the Year (1982)"],
        knowsAbout=["Professional wrestling", "WWF", "Extreme Championship Wrestling",
                    "NWA Pacific Northwest", "High-flying wrestling"],
        description="Jimmy Snuka (1943-2017), known as Superfly, was a Fiji-born professional "
                    "wrestler. A six-time NWA Pacific Northwest Heavyweight Champion and 1979 NWA "
                    "United States Champion, he joined the WWF in 1982, where his October 17, 1983 "
                    "dive from the top of a steel cage onto Don Muraco at Madison Square Garden "
                    "became one of the company's best-known moments. He was the first ECW "
                    "Heavyweight Champion in 1992 and was inducted into the WWF Hall of Fame in "
                    "1996. He died on January 15, 2017.",
        sameAs=["https://en.wikipedia.org/wiki/Jimmy_Snuka"],
    ),
)
