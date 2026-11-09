# -*- coding: utf-8 -*-
"""D-Von Dudley - dossier data.

Built FROM data/d-von-dudley.md (compiled November 9, 2026). Every fact below
traces to a source listed in that file: Wikipedia's D-Von Dudley, Dudley Boyz
and title-history pages, the Wikipedia event pages, WWE.com, thehistoryofwwe.com
TV results, PWTorch, POST Wrestling, Men's Journal and Wrestling Inc.

Status, verified for November 9, 2026: RETIRED from the ring. His final match
was the October 12, 2025 "One Final Table" loss to the Hardys at TNA Bound for
Glory in Lowell, Massachusetts. He runs the D-Von Dudley Academy in Florida,
which held its third show, Ascension, on October 24, 2026.

New page: there was no earlier /wrestlers/d-von-dudley/ to harvest.

Deliberate omissions:
  * No career win-loss total. Cagematch is JS-gated and no verified total exists.
  * No star ratings on the signature cards. No Observer figure was verified.
  * No walk-out theme band. No entrance track id was verified.
  * No Right Now (pulse) section and no social links. No verified handles.
  * The first WWF date (September 1999) and the end of the Deacon Batista pairing
    are undated in every source consulted, so neither has a record row.
"""

ROWS = [
    # ------------------------------------------------------------ ECW
    dict(result="W", date="1997-03-15", promo="ECW", landmark=True, type="tag",
         event="Hostile City Showdown", opponent="The Eliminators",
         stip="Tag, with Buh Buh Ray. First of eight ECW tag reigns", title="ECW World Tag Team Championship"),
    dict(result="W", date="1997-06-20", promo="ECW", type="tag",
         event="Hardcore TV (Waltham, MA)", opponent="John Kronus",
         stip="Handicap match after Perry Saturn was injured", title="ECW World Tag Team Championship"),
    dict(result="W", date="1997-08-17", promo="ECW", type="tag",
         event="Hardcore Heaven", opponent="PG-13",
         stip="Awarded the belts when the Gangstas were stripped, then defended", title="ECW World Tag Team Championship"),
    dict(result="L", date="1997-09-20", promo="ECW", type="tag",
         event="As Good as It Gets", opponent="The Gangstanators",
         stip="Main event. Kronus pinned D-Von with a 450 splash", title="ECW World Tag Team Championship"),
    dict(result="W", date="1999-04-17", promo="ECW", landmark=True,
         event="Hardcore TV (Buffalo, NY)", opponent="Rob Van Dam",
         stip="Singles. D-Von won the tag belts for the team on his own", title="ECW World Tag Team Championship"),
    dict(result="W", date="1999-08-26", promo="ECW", landmark=True, type="tag",
         event="The Last Show at the Madhouse", opponent="Spike Dudley & Balls Mahoney",
         stip="Eighth ECW reign, the team record. Lost to Dreamer and Raven the same night",
         title="ECW World Tag Team Championship"),
    # ------------------------------------------------------------ WWF / WWE
    dict(result="L", date="2000-01-23", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The Hardy Boyz",
         stip="The first Dudleys vs. Hardys tables match. Jeff's balcony swanton put D-Von through", title=""),
    dict(result="W", date="2000-02-27", promo="WWE", landmark=True, type="tag",
         event="No Way Out", opponent="New Age Outlaws",
         stip="Tag. First WWF tag title", title="WWF Tag Team Championship"),
    dict(result="L", date="2000-04-02", promo="WWE", landmark=True, type="tag",
         event="WrestleMania 2000", opponent="Edge & Christian; The Hardy Boyz",
         stip="Triangle ladder match", title="WWF Tag Team Championship"),
    dict(result="L", date="2000-08-27", promo="WWE", landmark=True, type="tag",
         event="SummerSlam", opponent="Edge & Christian; The Hardy Boyz",
         stip="The first TLC match", title="WWF Tag Team Championship"),
    dict(result="W", date="2001-01-21", promo="WWE", type="tag",
         event="Royal Rumble", opponent="Edge & Christian",
         stip="Tag. D-Von pinned Edge after the 3D", title="WWF Tag Team Championship"),
    dict(result="W", date="2001-03-19", promo="WWE", type="tag",
         event="Raw Is War", opponent="Edge & Christian",
         stip="Tag. Spike Dudley's Acid Drop helped", title="WWF Tag Team Championship"),
    dict(result="L", date="2001-04-01", promo="WWE", landmark=True, type="tag",
         event="WrestleMania X-Seven", opponent="Edge & Christian; The Hardy Boyz",
         stip="TLC II. Entered as champions", title="WWF Tag Team Championship"),
    dict(result="W", date="2001-06-19", promo="WWE", type="tag",
         event="SmackDown (aired June 21)", opponent="Chris Benoit & Chris Jericho",
         stip="Tag, after Steve Austin interfered", title="WWF Tag Team Championship"),
    dict(result="W", date="2001-09-17", promo="WWE", type="tag",
         event="Raw Is War", opponent="Kane & The Undertaker",
         stip="Tag, after Kronik interfered", title="WWF Tag Team Championship"),
    dict(result="W", date="2001-10-23", promo="WWE", type="tag",
         event="SmackDown (aired October 25)", opponent="The Hardy Boyz",
         stip="Tag, with Stacy Keibler. Their only WCW tag title", title="WCW Tag Team Championship"),
    dict(result="W", date="2001-11-18", promo="WWE", landmark=True, type="tag",
         event="Survivor Series", opponent="The Hardy Boyz",
         stip="Steel cage unification. The last WCW Tag Team Champions", title="WWF Tag Team Championship"),
    dict(result="L", date="2002-01-07", promo="WWE", type="tag",
         event="Raw (Madison Square Garden)", opponent="Tazz & Spike Dudley",
         stip="Hardcore match. Spike pinned Bubba through a table", title="WWF Tag Team Championship"),
    dict(result="L", date="2002-01-20", promo="WWE", type="tag",
         event="Royal Rumble", opponent="Tazz & Spike Dudley",
         stip="Title rematch. Tazz made D-Von tap to the Tazzmission", title="WWF Tag Team Championship"),
    dict(result="W", date="2002-05-09", promo="WWE", landmark=True,
         event="SmackDown", opponent="Triple H",
         stip="As Reverend D-Von, after Chris Jericho swung the collection box", title=""),
    dict(result="W", date="2002-11-17", promo="WWE", landmark=True, type="tag",
         event="Survivor Series", opponent="3-Minute Warning & Rico",
         stip="Tables match. D-Von's run-in reunited the Dudley Boyz", title=""),
    dict(result="W", date="2003-01-19", promo="WWE", type="tag",
         event="Royal Rumble", opponent="William Regal & Lance Storm",
         stip="Tag. D-Von pinned Storm after brass knuckles. Lost back the next night", title="World Tag Team Championship"),
    dict(result="W", date="2003-09-21", promo="WWE", type="tag",
         event="Unforgiven", opponent="La Résistance & Rob Conway",
         stip="Handicap tables match. D-Von put Dupree through with the 3D", title="World Tag Team Championship"),
    dict(result="W", date="2004-06-15", promo="WWE", type="tag",
         event="SmackDown (aired June 17)", opponent="Charlie Haas & Rico",
         stip="Tag. First team to hold both WWE tag titles", title="WWE Tag Team Championship"),
    dict(result="L", date="2004-06-27", promo="WWE", type="tag",
         event="The Great American Bash", opponent="The Undertaker",
         stip="Handicap Concrete Crypt match, Paul Heyman in their corner", title=""),
    dict(result="W", date="2005-06-12", promo="WWE", landmark=True, type="tag",
         event="ECW One Night Stand", opponent="Tommy Dreamer & The Sandman",
         stip="Main event, back in front of the ECW crowd", title=""),
    # ------------------------------------------------------------ TNA / NJPW
    dict(result="W", date="2007-04-15", promo="TNA", landmark=True, type="tag",
         event="Lockdown", opponent="LAX",
         stip="Electrified Six Sides of Steel, as Team 3D", title="NWA World Tag Team Championship"),
    dict(result="L", date="2007-07-15", promo="TNA", type="tag",
         event="Victory Road", opponent="Samoa Joe",
         stip="Loss of the inaugural TNA World Tag reign", title="TNA World Tag Team Championship"),
    dict(result="W", date="2009-01-04", promo="NJPW", landmark=True, type="tag",
         event="Wrestle Kingdom III", opponent="Togi Makabe & Toru Yano",
         stip="Hardcore match at the Tokyo Dome", title="IWGP Tag Team Championship"),
    dict(result="W", date="2009-04-19", promo="TNA", type="tag",
         event="Lockdown", opponent="Beer Money, Inc.",
         stip="Philadelphia Street Fight, IWGP titles also on the line", title="TNA World Tag Team Championship"),
    dict(result="L", date="2009-06-21", promo="TNA", type="tag",
         event="Slammiversary", opponent="Beer Money, Inc.",
         stip="Tag", title="TNA World Tag Team Championship"),
    dict(result="W", date="2009-10-18", promo="TNA", type="tag",
         event="Bound for Glory", opponent="Beer Money; The British Invasion; Booker T & Scott Steiner",
         stip="Four-way Full Metal Mayhem. Regained the IWGP belts", title="IWGP Tag Team Championship"),
    dict(result="L", date="2010-01-04", promo="NJPW", type="tag",
         event="Wrestle Kingdom IV", opponent="No Limit; Bad Intentions",
         stip="Three-way hardcore match", title="IWGP Tag Team Championship"),
    dict(result="L", date="2011-01-09", promo="TNA",
         event="Genesis", opponent="Bully Ray",
         stip="Singles against his old partner. D-Von's sons were part of the feud", title=""),
    dict(result="W", date="2012-03-18", promo="TNA", landmark=True,
         event="Victory Road", opponent="Robbie E",
         stip="Answered an open challenge. Held it a record 192 days", title="TNA Television Championship"),
    dict(result="W", date="2012-12-06", promo="TNA",
         event="Impact Wrestling", opponent="Samoa Joe",
         stip="Singles, after DOC hit Joe with a hammer. Second reign", title="TNA Television Championship"),
    dict(result="L", date="2013-06-02", promo="TNA",
         event="Slammiversary XI", opponent="Abyss",
         stip="Singles. The 178-day second reign ends", title="TNA Television Championship"),
    dict(result="W", date="2014-10-12", promo="TNA", type="tag",
         event="Bound for Glory (Tokyo)", opponent="Abyss & Tommy Dreamer",
         stip="Team 3D's last contracted TNA date", title=""),
    # ------------------------------------------------------------ WWE return
    dict(result="L", date="2015-10-25", promo="WWE", type="tag",
         event="Hell in a Cell", opponent="The New Day",
         stip="Tag title challenge after two disqualification wins", title="WWE Tag Team Championship"),
    dict(result="W", date="2015-11-22", promo="WWE", type="tag",
         event="Survivor Series", opponent="Five-man team",
         stip="Traditional elimination match with Goldust, Neville and Titus O'Neil", title=""),
    dict(result="L", date="2016-04-03", promo="WWE", type="tag",
         event="WrestleMania 32 Kickoff", opponent="The Usos",
         stip="Tag, as heels", title=""),
    dict(result="W", date="2016-04-04", promo="WWE", type="tag",
         event="Raw", opponent="The Usos",
         stip="Tables match, the night after WrestleMania", title=""),
    dict(result="L", date="2016-08-21", promo="WWE", type="tag",
         event="SummerSlam", opponent="Sami Zayn & Neville",
         stip="Tag. Their farewell came on Raw the next night", title=""),
    # ------------------------------------------------------------ last matches
    dict(result="W", date="2023-09-09", promo="TNA", type="tag",
         event="Impact 1000 (aired September 14)", opponent="Desi Hit Squad",
         stip="Team 3D reunion with Bully Ray", title=""),
    dict(result="L", date="2025-10-12", promo="TNA", landmark=True, type="tag",
         event="Bound for Glory", opponent="The Hardy Boyz",
         stip="One Final Table. Retirement match, boots handed to the Hardys",
         title="TNA World Tag Team Championship"),
]

_L = ('<a href="/tag-teams/the-dudley-boyz/">the Dudley Boyz</a>')

DATA = dict(
    slug="d-von-dudley",
    art="d-von-dudley",
    name="D-Von Dudley",
    realname="Devon Hughes",
    epithet="Testify",
    hook="Tag Record & Titles",

    meta_desc=("D-Von Dudley, one half of the Dudley Boyz: 8 ECW and 8 WWF tag reigns, Team 3D in "
               "TNA, two TNA TV titles, WWE Hall of Fame 2018. Retired October 12, 2025."),
    og_desc=("Devon Hughes from New Rochelle: ECW tag record holder, the TLC era, Reverend D-Von, "
             "Brother Devon in TNA, a WWE producer, and a 2025 retirement match against the Hardys."),
    tw_desc="D-Von Dudley: 8 ECW tag reigns, 8 WWF tag reigns, WWE Hall of Fame 2018, retired 2025.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1991",
    height_imp="6&#8242;2&#8243;",
    weight_lb="269",
    vitals_tagline="Get the tables",
    support_note="Watch &middot; Read &middot; Train",
    sp_items=[
        dict(ic="W", title="WWE.com", sub="The Dudley Boyz profile",
             tag="Visit", href="https://www.wwe.com/superstars/the-dudley-boyz"),
        dict(ic="HOF", title="WWE Hall of Fame 2018", sub="Induction feature",
             tag="Read",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2018/article/dudley-boyz-wwe-hall-of-fame-2018-inductees"),
        dict(ic="DDA", title="D-Von Dudley Academy", sub="PWTorch visit, October 2026",
             tag="Read",
             href="https://www.pwtorch.com/site/2026/10/17/in-person-report-on-d-von-dudley-academy-opening-doors-to-media-addresses-balancing-putting-on-shows-with-new-trainees-and-experienced-roster-members-ascension-event-details/"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/D-Von_Dudley"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="D-Von Dudley &middot; Reverend D-Von &middot; Brother Devon &middot; one half of the Dudley Boyz",
    hero_tag="New Rochelle, New York &middot; <em>ECW &middot; WWF/WWE &middot; TNA &middot; NJPW "
             "&middot; WWE again &middot; 1991&ndash;2025</em>",
    now_label="NOW",
    now_bold="Retired. Runs the D-Von Dudley Academy",
    now_tail=(" &middot; final match October 12, 2025, the One Final Table loss to the Hardys at "
              "Bound for Glory &middot; his Florida school ran its third show, Ascension, on "
              "October 24, 2026"),
    hstats=[
        dict(value="8", x=False, label="ECW Tag Title Reigns"),
        dict(value="8", x=False, label="WWF World Tag Reigns"),
        dict(value="2", x=False, label="TNA Television Title Reigns"),
        dict(value="2018", x=False, label="WWE Hall of Fame Class"),
    ],
    ghost_link="From Massacre on Queens Boulevard to One Final Table",
    vlabel="Est. 1991 &middot; New Rochelle, New York",
    mono="DV",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>D-Von Dudley</b> (Devon Hughes, born August 1, 1972, in New Rochelle, New York) is "
        "one half of " + _L + ", the tag team that took the tables match from "
        '<a href="/promotions/ecw/">ECW</a> to WrestleMania. With Bubba Ray Dudley he won the ECW '
        "World Tag Team Championship eight times, still the record for a team, and the WWF World "
        "Tag Team Championship eight more times. He retired on October 12, 2025, after losing a "
        "tables match to the Hardys at Bound for Glory. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">8</span>'
        '<span class="pull-cap">ECW World Tag Team Championship reigns, the record for a team</span></span>'
        "He was inducted into the WWE Hall of Fame with Bubba Ray on April 6, 2018.",

        "He debuted on ECW television on April 13, 1996, at Massacre on Queens Boulevard, as the "
        "Dudley who did not want to be a clown. He beat Buh Buh Ray at Ultimate Jeopardy, lost to "
        "him at November to Remember, and then joined him. On February 1, 1997, the two turned on "
        'little brother <a href="/wrestlers/spike-dudley/">Spike Dudley</a>, who took the first '
        "3D ever delivered. Six weeks later they won their first ECW tag title at Hostile City "
        "Showdown.",

        "A correction, because the number is printed three ways: <b>how many tag titles he has "
        "won depends on who counts</b>. WWE.com says 18: eight ECW, eight World Tag, one WCW and "
        "one WWE Tag. TNA adds the NWA title, two TNA World Tag reigns and two IWGP reigns for 23. "
        "Some reports, including a PWTorch story from October 2026, say 24. Every reign behind the "
        "first two numbers is listed on this page. The 24 has no reign list behind it.",

        "Alone, he had two notable runs. After the 2002 brand split he became Reverend D-Von on "
        "SmackDown, with a young Deacon Batista carrying his collection box. In "
        '<a href="/promotions/tna/">TNA</a> as Devon he won the TNA Television Championship twice '
        "and held it a record 192 days in 2012. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">192</span>'
        '<span class="pull-cap">days, his 2012 TNA Television Championship reign</span></span>'
        "He came back to WWE with Bubba Ray in August 2015, left in August 2016, and worked as a "
        "WWE backstage producer until January 2023. Today he runs the D-Von Dudley Academy in "
        "Florida.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["ECW", "WWE", "TNA", "NJPW"],
        promo_labels={"ECW": "ECW", "WWE": "WWF / WWE", "TNA": "TNA", "NJPW": "NJPW"},
        stats=[
            ("8",  "ECW tag reigns"),
            ("8",  "World Tag reigns"),
            ("1",  "WCW Tag reign"),
            ("2",  "TNA World Tag reigns"),
            ("2",  "IWGP Tag reigns"),
            ("2&times;", "TNA Television"),
        ],
        lead=("Forty-five documented bouts, almost all of them tag matches: title changes in ECW, "
              "WWF, TNA and New Japan, the TLC trilogy, the brand-split singles moments and the "
              "final match. This is a selected ledger, not a career count, and no win&ndash;loss "
              "total is given because no verified one exists. Taped television is dated by the "
              "taping, with the air date in the event name."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches his reputation rests on. Star ratings are left off on purpose: "
                    "no Observer figure was verified for this page."),
    signature=[
        dict(rating="&mdash;", event="Royal Rumble 2000", opponent="The Hardy Boyz",
             stip="The first tables match between the two teams"),
        dict(rating="&mdash;", event="SummerSlam 2000", opponent="Edge & Christian; The Hardy Boyz",
             stip="The first TLC match"),
        dict(rating="&mdash;", event="WrestleMania X-Seven", opponent="Edge & Christian; The Hardy Boyz",
             stip="TLC II", url="/matches/tlc-2-wrestlemania-x-seven-2001/"),
        dict(rating="&mdash;", event="Survivor Series 2001", opponent="The Hardy Boyz",
             stip="Steel cage, WWF and WCW tag titles unified"),
        dict(rating="&mdash;", event="Bound for Glory 2025", opponent="The Hardy Boyz",
             stip="One Final Table, the retirement match"),
    ],
    signature_count_word="five",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("18", "WWE-counted tag reigns"),
            ("23", "TNA-counted tag reigns"),
            ("2",  "TNA TV reigns"),
            ("2",  "Halls of fame"),
        ],
        lead=("Tag gold in ECW, WWF/WWE, TNA, the NWA and New Japan, and one singles title held "
              "twice. Counts follow the Wikipedia title histories and WWE.com as of November 2026."),
        rows=[
            dict(ic="E", name="ECW World Tag Team Championship, with Buh Buh Ray", count="8",
                 sub="First won March 15, 1997 at Hostile City Showdown &middot; D-Von won the sixth "
                     "alone, beating Rob Van Dam on April 17, 1999 &middot; the eighth began and ended "
                     "at The Last Show at the Madhouse on August 26, 1999"),
            dict(ic="G", name="WWF / World Tag Team Championship, with Bubba Ray", count="8",
                 sub="No Way Out, February 27, 2000, over the New Age Outlaws &middot; the Survivor "
                     "Series 2001 cage unification &middot; the last from Unforgiven, September 21, "
                     "2003, to Evolution on December 14, 2003"),
            dict(ic="C", name="WCW Tag Team Championship", count="1",
                 sub="From the Hardy Boyz on SmackDown, taped October 23, 2001 &middot; retired at "
                     "Survivor Series, so the Dudleys are the last WCW Tag Team Champions"),
            dict(ic="S", name="WWE Tag Team Championship (SmackDown)", count="1",
                 sub="From Charlie Haas and Rico, taped June 15, 2004 &middot; lost to Billy Kidman "
                     "and Paul London in July"),
            dict(ic="N", name="NWA and TNA World Tag Team Championships", count="3",
                 sub="NWA title at Lockdown, April 15, 2007 &middot; named the first TNA World Tag "
                     "Team Champions on May 17, 2007 &middot; TNA titles again at Lockdown, April 19, 2009"),
            dict(ic="I", name="IWGP Tag Team Championship", count="2",
                 sub="Wrestle Kingdom III at the Tokyo Dome, January 4, 2009 &middot; regained at "
                     "Bound for Glory, October 18, 2009 &middot; lost at Wrestle Kingdom IV"),
            dict(ic="T", name="TNA Television Championship", count="2",
                 sub="Victory Road, March 18, 2012, over Robbie E, stripped after a record 192 days "
                     "&middot; won from Samoa Joe on December 6, 2012, lost to Abyss at Slammiversary XI"),
            dict(ic="H", name="Hall of Fame", count="2",
                 sub="WWE Hall of Fame 2018, inducted by Edge and Christian &middot; TNA Hall of Fame "
                     "2014 as Team 3D"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Teams &amp; Factions",
        lead="One team for thirty years, and the groups around it.",
        cards=[
            dict(era="1996&ndash;2025",
                 name="The Dudley Boyz / Team 3D",
                 members="D-Von Dudley, Bubba Ray Dudley",
                 desc="Billed as half-brothers, not related in real life. Tag champions in ECW, WWF, "
                      "WCW, TNA, the NWA and New Japan. Called Team 3D in TNA because WWE owned the "
                      "Dudley name."),
            dict(era="ECW &middot; 1996&ndash;1999",
                 name="The Dudley family",
                 members="Buh Buh Ray, D-Von, Big Dick Dudley, Sign Guy Dudley, Spike Dudley, Joel Gertner",
                 desc="A family of fake brothers with one traveling-salesman father. In February 1997 "
                      "Bubba Ray and D-Von threw out everyone but Big Dick and Sign Guy."),
            dict(era="WWE &middot; 2002",
                 name="Reverend D-Von and Deacon Batista",
                 members="Reverend D-Von, Deacon Batista",
                 desc="D-Von's SmackDown preacher act, Mr. McMahon's spiritual advisor, with Batista as "
                      "his deacon. Batista debuted on May 9, 2002 and later turned on him."),
            dict(era="TNA &middot; 2012&ndash;2013",
                 name="Aces &amp; Eights",
                 members="Devon, Bully Ray, Mr. Anderson, DOC, Garett Bischoff and others",
                 desc="The biker stable. Devon turned heel at Bound for Glory 2012 and was its first "
                      "unmasked member."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names, one man who kept getting the tables.",
        cards=[
            dict(mono="DV", era="ECW, WWF/WWE &middot; 1996&ndash;2005, 2015&ndash;2016",
                 name="D-Von Dudley",
                 desc="The straight man of the family. Whassup, the diving headbutt and the "
                      "reminder that started it all: D-Von, get the tables."),
            dict(mono="RV", era="WWE &middot; 2002", name="Reverend D-Von",
                 desc="The SmackDown preacher after the brand split. He pinned Triple H on May 9, "
                      "2002 with help from a collection box."),
            dict(mono="BD", era="TNA &middot; 2005&ndash;2014", name="Brother Devon / Devon",
                 desc="Team 3D with Brother Ray, then Devon on his own: two TNA Television "
                      "Championship reigns and Aces &amp; Eights."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From Northeast independents in 1991 to a retirement match in 2025.",
        rows=[
            dict(year="1991", title="Debut",
                 desc="Trained by Johnny Rodz. Wins his first title, the WWO International "
                      "Heavyweight Championship, in New Jersey in 1995."),
            dict(year="1996", title="ECW",
                 desc="Debuts on television on April 13 at Massacre on Queens Boulevard. Feuds with "
                      "Buh Buh Ray, then partners with him."),
            dict(year="1997", title="First ECW tag title",
                 desc="Turns on Spike on February 1, then wins the tag belts at Hostile City Showdown "
                      "on March 15."),
            dict(year="1999", title="Eight reigns, then the WWF",
                 desc="Sets the ECW team record with the eighth reign on August 26 and debuts in the "
                      "WWF that September."),
            dict(year="2000", title="Tables go national",
                 desc="Loses the Royal Rumble tables match to the Hardys, wins the WWF tag titles at "
                      "No Way Out, and fights the first TLC at SummerSlam."),
            dict(year="2001", title="Five reigns in one year",
                 desc="TLC II at WrestleMania X-Seven, the WCW tag titles in October, and the "
                      "Survivor Series cage unification on November 18."),
            dict(year="2002", title="Reverend D-Von",
                 desc="Drafted to SmackDown in March. Pins Triple H on May 9, then rejoins Bubba Ray "
                      "and Spike at Survivor Series on November 17."),
            dict(year="2003", title="Two more World Tag reigns",
                 desc="Wins at the Royal Rumble on January 19 and at Unforgiven on September 21."),
            dict(year="2004", title="Both WWE tag titles",
                 desc="Moves to SmackDown, wins the WWE Tag titles in June and loses the Concrete "
                      "Crypt match to The Undertaker on June 27."),
            dict(year="2005", title="One Night Stand, then TNA",
                 desc="Main-events ECW One Night Stand on June 12. WWE lets the contract lapse in "
                      "July, and he signs with TNA in September as Brother Devon."),
            dict(year="2007", title="NWA and TNA tag titles",
                 desc="Wins the NWA titles at Lockdown on April 15 and is named the first TNA World "
                      "Tag Team Champion on May 17."),
            dict(year="2009", title="Tokyo Dome",
                 desc="Wins the IWGP tag titles at Wrestle Kingdom III on January 4 and the TNA "
                      "titles at Lockdown on April 19."),
            dict(year="2012", title="Television Champion",
                 desc="Wins the TNA TV title at Victory Road on March 18, holds it 192 days, then "
                      "joins Aces &amp; Eights at Bound for Glory."),
            dict(year="2014", title="TNA Hall of Fame",
                 desc="Inducted with Bully Ray. Their last contracted TNA date is Bound for Glory in "
                      "Tokyo on October 12."),
            dict(year="2015", title="Back in WWE",
                 desc="Returns on the August 24 Raw and feuds with the New Day."),
            dict(year="2016", title="Farewell and a new job",
                 desc="Leaves after SummerSlam with a goodbye on the August 22 Raw. Starts as a WWE "
                      "backstage producer on September 26."),
            dict(year="2018", title="WWE Hall of Fame",
                 desc="Inducted with Bubba Ray by Edge and Christian on April 6 in New Orleans."),
            dict(year="2023", title="Leaves WWE",
                 desc="Announces his exit on January 19. Reunites with Bully Ray at the Impact 1000 "
                      "taping in September."),
            dict(year="2025", title="One Final Table",
                 desc="Loses to the Hardys at Bound for Glory on October 12 in Lowell, Massachusetts, "
                      "and hands them his boots."),
            dict(year="2026", title="The Academy",
                 desc="Runs the D-Von Dudley Academy in Florida. Its third show, Ascension, streams "
                      "on October 24."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams he went to war with, and one partner.",
        cards=[
            dict(name="The Hardy Boyz",
                 desc="The first tables match at the 2000 Royal Rumble, the TLC trilogy, the 2001 "
                      "cage unification, and the One Final Table match that ended his career in 2025."),
            dict(name="Edge & Christian",
                 desc="Took tag titles from the Dudleys twice and beat them in two of the three TLC "
                      "matches."),
            dict(name="Bully Ray", slug="bully-ray",
                 desc="His partner for three decades. In 2010 and 2011 they split in TNA, and Ray beat "
                      "him at Genesis on January 9, 2011."),
            dict(name="The New Day",
                 desc="The 2015 WWE return feud. Two disqualification wins, then a loss at Hell in a "
                      "Cell."),
            dict(name="The Usos",
                 desc="The 2016 heel run: a loss at the WrestleMania 32 Kickoff and a tables-match "
                      "win the next night."),
            dict(name="The Undertaker", slug="the-undertaker",
                 desc="The 2004 Paul Heyman storyline ended in a Concrete Crypt handicap loss at The "
                      "Great American Bash."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="Television moments, a YouTube channel and a wrestling school.",
        rows=[
            dict(when="2000", title="Whassup?", kind="Catchphrase",
                 desc="The Budweiser-inspired routine Bubba Ray pitched. D-Von thought it was silly "
                      "until Mr. McMahon told him he liked it."),
            dict(when="2018", title="Raw 25 Years", kind="Television",
                 desc="A one-night Dudley Boyz return on January 22, 2018."),
            dict(when="2018", title="WWE Hall of Fame", kind="Ceremony",
                 desc="April 6, 2018, Smoothie King Center, New Orleans."),
            dict(when="2024", title="D-Von Dudley on YouTube", kind="Channel",
                 desc="Started in late 2024 to tell stories from his career."),
            dict(when="2024", title="NXT", kind="Television",
                 desc="Brought the table that Ethan Page went through when Bubba Ray and Trick "
                      "Williams beat him and Ridge Holland."),
            dict(when="2007&ndash;", title="D-Von Dudley Academy", kind="School",
                 desc="Formerly Team 3D Academy. First open press event October 15, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The marks and milestones, with the counting rules stated.",
        stats=[
            ("8",  "ECW tag reigns, a team record"),
            ("5",  "WWF tag reigns in 2001 alone"),
            ("192", "Days, TNA TV reign record (2012)"),
        ],
        rows=[
            dict(name="Most ECW World Tag Team Championship reigns by a team",
                 sub="Eight, from March 15, 1997 to August 26, 1999."),
            dict(name="The final WCW Tag Team Champions",
                 sub="Won October 2001 and unified with the WWF titles at Survivor Series 2001."),
            dict(name="First team to hold both WWE tag titles",
                 sub="World Tag in 2000 to 2003, then the SmackDown WWE Tag title in June 2004, per WWE.com."),
            dict(name="Inaugural TNA World Tag Team Champions",
                 sub="Named on May 17, 2007, after the NWA ended its deal with TNA."),
            dict(name="Longest TNA Television Championship reign at the time",
                 sub="Passed the record on September 15, 2012; stripped September 26 after 192 days."),
            dict(name="PWI Match of the Year, twice",
                 sub="2000 and 2001, both TLC matches. PWI Tag Team of the Year 2001 and 2009."),
        ],
        footnote=("Not published: a career win-loss total, star ratings and an entrance theme. None "
                  "could be verified. Tag title totals are given with the rule used to count them."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/D-Von_Dudley"),
        dict(k="Wikipedia", v="The Dudley Boyz", href="https://en.wikipedia.org/wiki/The_Dudley_Boyz"),
        dict(k="Wikipedia", v="ECW tag title history",
             href="https://en.wikipedia.org/wiki/List_of_ECW_World_Tag_Team_Champions"),
        dict(k="WWE", v="World Tag Team title history",
             href="https://www.wwe.com/titlehistory/world-tag-team-championship"),
        dict(k="WWE", v="Hall of Fame 2018",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2018/article/dudley-boyz-wwe-hall-of-fame-2018-inductees"),
        dict(k="POST Wrestling", v="Bound for Glory 2025 report",
             href="https://www.postwrestling.com/2025/10/12/the-hardys-defeat-team-3d-bully-ray-and-d-von-appear-to-retire/"),
        dict(k="Men's Journal", v="Why he left WWE in 2016",
             href="https://www.mensjournal.com/sports/former-wwe-superstar-d-von-dudley-explains-why-he-really-retired-from-wrestling"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is D-Von Dudley retired?",
            a="Yes. His last match was October 12, 2025, at TNA Bound for Glory in Lowell, "
              "Massachusetts. He and Bully Ray lost the One Final Table match to the Hardys and "
              "handed them their boots.",
            q_ld="Is D-Von Dudley retired from wrestling?",
            a_ld="Yes. D-Von Dudley wrestled his last match on October 12, 2025, at TNA Bound for "
                 "Glory in Lowell, Massachusetts, where Team 3D lost a tables match to the Hardys "
                 "and handed them their boots as a sign of retirement."),
        dict(
            q="What is D-Von Dudley doing in 2026?",
            a="He runs the D-Von Dudley Academy, formerly Team 3D Academy, in Florida. It held its "
              "first open press event on October 15, 2026 and its third show, Ascension, on "
              "October 24, 2026.",
            q_ld="What is D-Von Dudley doing now?",
            a_ld="As of November 2026 D-Von Dudley runs the D-Von Dudley Academy, a wrestling school "
                 "in Florida formerly called Team 3D Academy. Its third show, Ascension, streamed on "
                 "October 24, 2026."),
        dict(
            q="Are D-Von and Bubba Ray Dudley real brothers?",
            a="No. They were billed as half-brothers in ECW. D-Von is Devon Hughes from New Rochelle "
              "and Bubba Ray is Mark LoMonaco from Queens.",
            q_ld="Are D-Von Dudley and Bubba Ray Dudley related?",
            a_ld="No. D-Von Dudley (Devon Hughes) and Bubba Ray Dudley (Mark LoMonaco) are not "
                 "related. The Dudley family was an ECW storyline that billed them as half-brothers."),
        dict(
            q="How many tag team titles did D-Von Dudley win?",
            a="WWE.com counts 18: eight ECW, eight World Tag, one WCW and one WWE Tag. TNA counts "
              "23 by adding one NWA, two TNA and two IWGP reigns. Some reports say 24.",
            q_ld="How many tag team championships did D-Von Dudley win?",
            a_ld="WWE counts D-Von Dudley as an 18-time tag team champion (eight ECW, eight World "
                 "Tag, one WCW and one WWE Tag Team Championship). TNA counts 23 by adding the NWA, "
                 "two TNA World Tag Team and two IWGP Tag Team reigns."),
        dict(
            q="Who was Reverend D-Von?",
            a="His 2002 SmackDown character after the brand split. He played Mr. McMahon's "
              "spiritual advisor, with Deacon Batista carrying his collection box. Batista later "
              "turned on him.",
            q_ld="What was the Reverend D-Von gimmick?",
            a_ld="Reverend D-Von was D-Von Dudley's 2002 SmackDown character, a preacher billed as "
                 "Mr. McMahon's spiritual advisor. Batista made his WWE debut as his protégé, Deacon "
                 "Batista, on May 9, 2002."),
        dict(
            q="Did D-Von Dudley win a singles title?",
            a="Yes. As Devon in TNA he won the Television Championship twice: from Robbie E at "
              "Victory Road on March 18, 2012, and from Samoa Joe on December 6, 2012.",
            q_ld="Did D-Von Dudley ever win a singles championship?",
            a_ld="Yes. D-Von Dudley, as Devon, won the TNA Television Championship twice, first at "
                 "Victory Road on March 18, 2012 and again on December 6, 2012. His first reign "
                 "lasted 192 days."),
        dict(
            q="When was D-Von Dudley inducted into the WWE Hall of Fame?",
            a="April 6, 2018, in New Orleans, with Bubba Ray. Edge and Christian inducted the "
              "Dudley Boyz.",
            q_ld="When did the Dudley Boyz enter the WWE Hall of Fame?",
            a_ld="D-Von Dudley and Bubba Ray Dudley were inducted into the WWE Hall of Fame on April "
                 "6, 2018, in New Orleans, by Edge and Christian. They also entered the TNA Hall of "
                 "Fame in 2014."),
        dict(
            q="Why did the Dudley Boyz leave WWE in 2016?",
            a="D-Von told Men's Journal that Bubba Ray did not want to re-sign, and WWE would only "
              "keep them as a team. They said goodbye on the August 22, 2016 Raw. D-Von then worked "
              "as a WWE producer until January 2023.",
            q_ld="Why did the Dudley Boyz leave WWE in 2016?",
            a_ld="According to D-Von Dudley, Bubba Ray Dudley chose not to re-sign and WWE wanted "
                 "the team together or not at all. The Dudleys left after SummerSlam 2016, and D-Von "
                 "became a WWE backstage producer from September 2016 to January 2023."),
        dict(
            q="What was Team 3D?",
            a="The name D-Von and Bubba Ray used in TNA from 2005, as Brother Devon and Brother "
              "Ray, because WWE kept the Dudley trademark.",
            q_ld="What was Team 3D in TNA?",
            a_ld="Team 3D was the TNA name of the Dudley Boyz, D-Von Dudley and Bubba Ray Dudley, "
                 "who wrestled there as Brother Devon and Brother Ray from 2005 because WWE owned "
                 "the Dudley name."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Devon Hughes"),
        dict(label="Born", value="August 1, 1972", sub="New Rochelle, New York &middot; age 54"),
        dict(label="Billed from", value="The Southside of Dudleyville", sub="ECW billing"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="188 cm (billed)"),
        dict(label="Weight", value="269 lb", sub="122 kg (billed)"),
        dict(label="Debut", value="1991", sub="Northeast independents; ECW TV debut April 13, 1996"),
        dict(label="Trained by", value="Johnny Rodz"),
        dict(label="Signature", value="3D &middot; Whassup headbutt"),
        dict(label="Also known as", value="Reverend D-Von &middot; Brother Devon &middot; Devon"),
        dict(label="Partner", value="Bubba Ray Dudley", sub="billed as half-brothers; not related"),
        dict(label="Hall of Fame", value="WWE 2018 &middot; TNA 2014"),
        dict(label="Status", value="Retired", sub="final match October 12, 2025, Bound for Glory"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1972-08-01",
    bornplace="New Rochelle, New York, United States",
    nationality="United States",
    height_cm=188,
    weight_kg=122,
    ld=dict(
        alternateName=["Devon Hughes", "Reverend D-Von", "Brother Devon", "Devon"],
        award=["WWE Hall of Fame (Class of 2018)",
               "TNA Hall of Fame (2014)",
               "ECW World Tag Team Championship (8 reigns)",
               "WWF/World Tag Team Championship (8 reigns)",
               "WCW Tag Team Championship (1 reign)",
               "WWE Tag Team Championship (1 reign)",
               "NWA World Tag Team Championship (1 reign)",
               "TNA World Tag Team Championship (2 reigns)",
               "IWGP Tag Team Championship (2 reigns)",
               "TNA Television Championship (2 reigns)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "Tables matches", "TLC matches",
                    "ECW", "WWE", "TNA", "New Japan Pro-Wrestling", "The Dudley Boyz"],
        description="D-Von Dudley, born Devon Hughes in New Rochelle, New York, is a retired American "
                    "professional wrestler and one half of the Dudley Boyz (Team 3D) with Bubba Ray "
                    "Dudley. He won the ECW World Tag Team Championship a record eight times and the "
                    "WWF World Tag Team Championship eight times, held the TNA Television "
                    "Championship twice as Devon, and entered the WWE Hall of Fame in 2018. He "
                    "retired on October 12, 2025.",
        sameAs=["https://en.wikipedia.org/wiki/D-Von_Dudley",
                "https://www.wwe.com/superstars/the-dudley-boyz"],
    ),
)
