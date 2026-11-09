# -*- coding: utf-8 -*-
"""Bully Ray (Bubba Ray Dudley / Brother Ray) - dossier data.

Built FROM data/bully-ray.md (compiled November 9, 2026). Every fact below traces to a
source listed there: Wikipedia's Bubba Ray Dudley, Dudley Boyz and title-history pages,
the TNA, ROH, NWA, NJPW and WWE event pages, WWE.com, POST Wrestling, F4W, Wrestling Inc,
WrestlingNewsSource, TJR Wrestling and TV Insider.

Jay's brief: one career under three names, with the TNA years carrying the most depth.
So the record leads with the Team 3D and Bully Ray rows (NWA, TNA and IWGP tag titles,
both TNA World Heavyweight reigns, the Aces & Eights arc), and ECW, WWF/WWE, ROH and NWA
fill in around it.

Status, verified for November 9, 2026: RETIRED from the ring. Last match October 12, 2025
(Bound for Glory, the "One Final Table" loss to the Hardys); he confirmed the retirement
on X on October 24, 2025. Co-host of Busted Open on SiriusXM (cited on air October 13,
2026). WWE Hall of Fame 2018, TNA Hall of Fame 2014.

Harvest notes: the old page (~964 words) carried a fake 86-42 record and a "method
breakdown", called WrestleMania 2000 a TLC match he won (it was a triangle ladder match
he lost), dated the Bully Ray name to 2012 (December 2010), dated the TNA debut to 2006
(October 1, 2005), and listed Lockdown 2013 as a title defense (it was the title win).
None of that is repeated.

Deliberate omissions:
  * No career win-loss total. Cagematch is JS-gated and no verified total exists.
  * No star ratings on the signature cards. No Observer figure was verified.
  * No walk-out theme band. No current entrance theme or Spotify id was verified.
  * No Right Now (pulse) section. No verified social posts were collected beyond the
    October 24, 2025 retirement reply, which is quoted in the FAQ instead.
  * No row for the 2004 WWE Tag Team title win: the title list does not name the
    defeated team. It is covered in the titles section.
  * The eight 2002 Hardcore Championship reigns have no rows: dates and opponents were
    not verified one by one.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ECW
    dict(result="W", date="1997-03-15", promo="ECW", landmark=True, type="tag",
         event="Hostile City Showdown, Philadelphia", opponent="The Eliminators",
         stip="Tag, with D-Von. First of a record eight ECW tag reigns", title="ECW World Tag Team Championship"),
    dict(result="W", date="1999-08-26", promo="ECW", type="tag",
         event="The Last Show at the Madhouse, New York", opponent="Spike Dudley & Balls Mahoney",
         stip="Tag, with D-Von. Eighth reign, lost to Tommy Dreamer & Raven the same night",
         title="ECW World Tag Team Championship"),
    # WWF / WWE
    dict(result="W", date="2000-02-27", promo="WWE", landmark=True, type="tag",
         event="No Way Out, Hartford", opponent="New Age Outlaws",
         stip="Tag, with D-Von. First WWF tag title", title="WWF Tag Team Championship"),
    dict(result="L", date="2000-04-02", promo="WWE", type="tag",
         event="WrestleMania 2000", opponent="Edge & Christian; The Hardy Boyz",
         stip="Triangle ladder match", title="WWF Tag Team Championship"),
    dict(result="L", date="2000-08-27", promo="WWE", landmark=True, type="tag",
         event="SummerSlam", opponent="Edge & Christian; The Hardy Boyz",
         stip="The first TLC match", title="WWF Tag Team Championship"),
    dict(result="W", date="2001-01-21", promo="WWE", type="tag",
         event="Royal Rumble, New Orleans", opponent="Edge & Christian",
         stip="Tag, with D-Von. Second WWF reign", title="WWF Tag Team Championship"),
    dict(result="L", date="2001-04-01", promo="WWE", landmark=True, type="tag",
         event="WrestleMania X-Seven", opponent="Edge & Christian; The Hardy Boyz",
         stip="TLC II", title="WWF Tag Team Championship"),
    dict(result="W", date="2001-11-18", promo="WWE", landmark=True, type="tag",
         event="Survivor Series, Greensboro", opponent="The Hardy Boyz",
         stip="Steel cage unification match, with D-Von", title="WWF and WCW Tag Team Championships"),
    dict(result="L", date="2002-03-17", promo="WWE", type="tag",
         event="WrestleMania X8", opponent="Billy & Chuck; The APA; The Hardy Boyz",
         stip="Four corners elimination match", title="WWF Tag Team Championship"),
    dict(result="W", date="2003-09-21", promo="WWE", type="tag",
         event="Unforgiven, Hershey", opponent="La Résistance & Rob Conway",
         stip="Handicap tables match, with D-Von. Eighth World Tag reign", title="World Tag Team Championship"),
    dict(result="L", date="2004-06-27", promo="WWE", type="tag",
         event="The Great American Bash", opponent="The Undertaker",
         stip="Handicap match, with D-Von", title=""),
    dict(result="W", date="2005-06-12", promo="WWE", type="tag",
         event="ECW One Night Stand", opponent="Tommy Dreamer & The Sandman",
         stip="Tag, with D-Von, a month before WWE let them go", title=""),
    # TNA: Team 3D
    dict(result="L", date="2006-01-15", promo="TNA", type="tag",
         event="Final Resolution", opponent="America's Most Wanted",
         stip="Tag, as Team 3D. Referee gave AMW the match after Team Canada interfered",
         title="NWA World Tag Team Championship"),
    dict(result="W", date="2007-04-15", promo="TNA", landmark=True, type="tag",
         event="Lockdown, St. Charles", opponent="LAX",
         stip="Electrified Six Sides of Steel, as Team 3D", title="NWA World Tag Team Championship"),
    dict(result="L", date="2007-07-15", promo="TNA", landmark=True, type="tag",
         event="Victory Road, Orlando", opponent="Kurt Angle & Samoa Joe",
         stip="Champions vs champions. Joe pinned Ray; the inaugural TNA tag reign ends",
         title="TNA World Tag Team Championship"),
    dict(result="L", date="2007-10-14", promo="TNA", type="tag",
         event="Bound for Glory, Duluth", opponent="The Steiner Brothers",
         stip="Two-out-of-three-falls tables match", title=""),
    dict(result="L", date="2008-10-12", promo="TNA", type="tag",
         event="Bound for Glory IV, Hoffman Estates", opponent="Beer Money, Inc.; Abyss & Matt Morgan; LAX",
         stip="Four-way Monster's Ball", title="TNA World Tag Team Championship"),
    dict(result="W", date="2009-01-04", promo="NJPW", landmark=True, type="tag",
         event="Wrestle Kingdom III, Tokyo Dome", opponent="Togi Makabe & Toru Yano",
         stip="Tag, as Team 3D", title="IWGP Tag Team Championship"),
    dict(result="W", date="2009-04-19", promo="TNA", landmark=True, type="tag",
         event="Lockdown, Philadelphia", opponent="Beer Money, Inc.",
         stip="Philadelphia Street Fight, IWGP titles also defended", title="TNA World Tag Team Championship"),
    dict(result="L", date="2009-06-21", promo="TNA", type="tag",
         event="Slammiversary", opponent="Beer Money, Inc.",
         stip="Tag, British Invasion interference", title="TNA World Tag Team Championship"),
    dict(result="W", date="2009-10-18", promo="TNA", type="tag",
         event="Bound for Glory, Irvine", opponent="Beer Money; British Invasion; Booker T & Scott Steiner",
         stip="Four-way Full Metal Mayhem. Team 3D left with the IWGP belts", title="IWGP Tag Team Championship"),
    dict(result="L", date="2010-01-04", promo="NJPW", type="tag",
         event="Wrestle Kingdom IV, Tokyo Dome", opponent="No Limit; Bad Intentions",
         stip="Three-way hardcore match", title="IWGP Tag Team Championship"),
    dict(result="L", date="2010-11-07", promo="TNA", type="tag",
         event="Turning Point", opponent="Motor City Machine Guns",
         stip="Billed as Team 3D's retirement match. They re-signed", title=""),
    # TNA: Bully Ray
    dict(result="W", date="2011-01-09", promo="TNA",
         event="Genesis", opponent="Brother Devon",
         stip="Singles, by DQ. Brother vs brother, weeks after the Bully Ray name", title=""),
    dict(result="W", date="2011-06-12", promo="TNA",
         event="Slammiversary IX, Orlando", opponent="AJ Styles",
         stip="Last man standing, as Immortal's enforcer", title=""),
    dict(result="W", date="2011-08-07", promo="TNA",
         event="Hardcore Justice", opponent="Mr. Anderson",
         stip="Singles, won with a low blow", title=""),
    dict(result="L", date="2011-10-16", promo="TNA",
         event="Bound for Glory, Philadelphia", opponent="Mr. Anderson",
         stip="Falls Count Anywhere Philadelphia Street Fight", title=""),
    dict(result="L", date="2012-09-09", promo="TNA",
         event="No Surrender", opponent="Jeff Hardy",
         stip="Bound for Glory Series final, after beating James Storm in the semifinal", title=""),
    dict(result="L", date="2012-10-14", promo="TNA", type="tag",
         event="Bound for Glory, Phoenix", opponent="Aces & Eights (D.O.C. & Knux)",
         stip="No DQ, with Sting. The loss gave the bikers access to TNA", title=""),
    dict(result="L", date="2012-12-09", promo="TNA",
         event="Final Resolution, Orlando", opponent="Austin Aries",
         stip="Singles, after Aries exposed the Brooke Hogan relationship", title=""),
    dict(result="W", date="2013-03-10", promo="TNA", landmark=True,
         event="Lockdown, Alamodome, San Antonio", opponent="Jeff Hardy",
         stip="Steel cage. The hammer, then the Aces & Eights president reveal",
         title="TNA World Heavyweight Championship"),
    dict(result="W", date="2013-06-02", promo="TNA", landmark=True,
         event="Slammiversary XI, Boston", opponent="Sting",
         stip="No Holds Barred. Sting barred from future title shots", title="TNA World Heavyweight Championship"),
    dict(result="L", date="2013-07-18", promo="TNA", landmark=True,
         event="Impact: Destination X, Louisville", opponent="Chris Sabin",
         stip="Singles. Sabin used Ray's own hammer", title="TNA World Heavyweight Championship"),
    dict(result="W", date="2013-08-15", promo="TNA", landmark=True,
         event="Impact: Hardcore Justice, Norfolk", opponent="Chris Sabin",
         stip="Steel cage. Second reign", title="TNA World Heavyweight Championship"),
    dict(result="W", date="2013-09-12", promo="TNA",
         event="Impact: No Surrender, St. Louis", opponent="Mr. Anderson",
         stip="Last man standing. Anderson speared through a table", title="TNA World Heavyweight Championship"),
    dict(result="L", date="2013-10-20", promo="TNA", landmark=True,
         event="Bound for Glory, San Diego", opponent="AJ Styles",
         stip="No DQ, 28:31", title="TNA World Heavyweight Championship"),
    dict(result="L", date="2013-11-21", promo="TNA",
         event="Impact: Turning Point, Orlando", opponent="Mr. Anderson",
         stip="No DQ. The loss disbanded Aces & Eights", title=""),
    dict(result="L", date="2014-06-15", promo="TNA",
         event="Slammiversary XII, Arlington", opponent="Ethan Carter III",
         stip="Texas Death match", title=""),
    dict(result="W", date="2014-10-12", promo="TNA", type="tag",
         event="Bound for Glory, Korakuen Hall, Tokyo", opponent="Abyss & Tommy Dreamer",
         stip="Hardcore tag, as Team 3D. Their last contracted date", title=""),
    # WWE return
    dict(result="L", date="2015-01-25", promo="WWE",
         event="Royal Rumble", opponent="Rumble field",
         stip="Entered No. 3, eliminated The Miz and R-Truth, out to Bray Wyatt", title=""),
    dict(result="W", date="2015-11-22", promo="WWE", type="tag",
         event="Survivor Series", opponent="Five-man elimination team",
         stip="5-on-5 elimination, with D-Von, Goldust, Neville and Titus O'Neil", title=""),
    dict(result="L", date="2016-04-03", promo="WWE", type="tag",
         event="WrestleMania 32 Kickoff", opponent="The Usos",
         stip="Tag, with D-Von, as heels", title=""),
    # ROH
    dict(result="W", date="2017-03-11", promo="ROH", type="tag",
         event="ROH TV taping, Las Vegas", opponent="The Kingdom & Silas Young",
         stip="Six-man, with Jay and Mark Briscoe", title="ROH World Six-Man Tag Team Championship"),
    dict(result="L", date="2017-12-15", promo="ROH", type="tag",
         event="Final Battle, New York", opponent="The Briscoes",
         stip="New York Street Fight, with Tommy Dreamer", title=""),
    dict(result="L", date="2018-12-14", promo="ROH",
         event="Final Battle", opponent="Flip Gordon",
         stip="I Quit match", title=""),
    # NWA / Impact
    dict(result="W", date="2022-08-27", promo="NWA",
         event="NWA 74th Anniversary Show, St. Louis", opponent="Mike Knox",
         stip="Tables match. His NWA in-ring debut", title=""),
    dict(result="W", date="2022-10-07", promo="TNA", type="tag",
         event="Bound for Glory, Albany", opponent="Call Your Shot field",
         stip="20-person gauntlet, last eliminated Steve Maclin with a Bully Bomb", title=""),
    dict(result="L", date="2023-01-13", promo="TNA", landmark=True,
         event="Hard To Kill, Atlanta", opponent="Josh Alexander",
         stip="Full Metal Mayhem, Call Your Shot cash-in", title="Impact World Championship"),
    dict(result="W", date="2023-03-24", promo="TNA",
         event="Sacrifice", opponent="Tommy Dreamer",
         stip="Busted Open match", title=""),
    dict(result="L", date="2024-11-06", promo="WWE", type="tag",
         event="NXT, 2300 Arena, Philadelphia", opponent="Ethan Page & Ridge Holland",
         stip="Tag, with Trick Williams. D-Von joined him after", title=""),
    dict(result="L", date="2025-10-12", promo="TNA", landmark=True, type="tag",
         event="Bound for Glory, Lowell", opponent="The Hardy Boyz",
         stip="One Final Table, winner takes all. Team 3D's retirement match",
         title="TNA World and NXT Tag Team Championships"),
]

DATA = dict(
    slug="bully-ray",
    art="bully-ray",
    name="Bully Ray",
    realname="Mark LoMonaco",
    epithet="Bubba Ray Dudley",
    hook="Record & Titles",

    meta_desc=("Bully Ray, once Bubba Ray Dudley: 23 tag titles with D-Von, two TNA World "
               "titles in 2013 as Aces & Eights president, Hall of Fame 2018. Record and TNA years."),
    og_desc=("Bubba Ray Dudley, Brother Ray and Bully Ray: 8 ECW and 8 WWF tag titles, the TLC era, "
             "Team 3D's NWA, TNA and IWGP belts, and the 2013 heel turn that made him TNA World Champion twice."),
    tw_desc="Bully Ray: 23-time tag champion with D-Von and two-time TNA World Heavyweight Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1991",
    height_imp="6&#8242;3&#8243;",
    weight_lb="280",
    world_titles="2",
    vitals_tagline="Get the tables",
    support_note="Listen &middot; Games &middot; Hall of Fame",
    sp_items=[
        dict(ic="BO", title="Busted Open", sub="SiriusXM wrestling talk, co-host since 2018",
             tag="Listen", href="https://www.iheart.com/podcast/867-busted-open-85810937/"),
        dict(ic="2K", title="WWE 2K", sub="Playable through WWE 2K26",
             tag="Play", href="https://wwe.2k.com/"),
        dict(ic="HOF", title="WWE.com profile", sub="Bubba Ray Dudley, Hall of Fame 2018",
             tag="Visit", charity=True, href="https://www.wwe.com/superstars/bubba-ray-dudley"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Bubba Ray Dudley &middot; Brother Ray &middot; Bully Ray &middot; 23 tag titles &middot; Hall of Fame 2018",
    hero_tag=("Queens, New York &middot; <em>ECW &middot; WWF/WWE &middot; TNA &middot; NJPW &middot; "
              "ROH &middot; NWA &middot; 1991&ndash;2025</em>"),
    now_label="NOW",
    now_bold="Retired. Last match October 12, 2025",
    now_tail=(" &middot; lost the One Final Table match to the Hardys at Bound for Glory and handed over "
              "his boots; co-hosts Busted Open on SiriusXM"),
    hstats=[
        dict(value="23",   x=False, label="Tag Titles with D-Von"),
        dict(value="2",    x=False, label="TNA World Titles"),
        dict(value="8",    x=False, label="ECW Tag Reigns, a Record"),
        dict(value="2018", x=True,  label="WWE Hall of Fame"),
    ],
    ghost_link="From the Dudley family to president of Aces & Eights",
    vlabel="Est. 1991 &middot; Queens, New York",
    mono="BR",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Bully Ray</b> is Mark LoMonaco, the wrestler fans first knew as <b>Bubba Ray Dudley</b>. "
        "Born July 14, 1971 in Queens and trained by Johnny Rodz, he debuted in 1991 and won 23 tag "
        "team championships with D-Von Dudley across ECW, the WWF, TNA and New Japan. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">23</span>'
        '<span class="pull-cap">tag team championships with D-Von, by Wikipedia&rsquo;s count across ECW, WWF/WWE, WCW, NWA, TNA and IWGP</span></span>'
        "Renamed Bully Ray in TNA in December 2010, he won the TNA World Heavyweight Championship twice "
        "in 2013, the first time at Lockdown on March 10, when he revealed himself as president of the "
        "Aces &amp; Eights biker gang. He retired on October 12, 2025, after the Hardys put him through "
        "the last table at Bound for Glory.",

        "ECW built the act. He arrived for a tryout in September 1995 and was recast as Buh Buh Ray, "
        "the stuttering half-brother in the Dudley family. With D-Von he won the ECW World Tag Team "
        "Championship eight times between March 15, 1997 and August 26, 1999, still the record for "
        "that title. In the WWF the spelling straightened and the tables came out. The Dudley Boyz won "
        "their first WWF tag title from the New Age Outlaws at No Way Out on February 27, 2000, and "
        "spent the next two years in the three-way war with Edge &amp; Christian and the Hardy Boyz: "
        "the triangle ladder match at WrestleMania 2000, the first TLC at SummerSlam 2000, TLC II at "
        "WrestleMania X-Seven. At Survivor Series 2001 they beat the Hardys in a cage to unify the "
        "WWF and WCW tag titles. WWE let both men go on July 5, 2005.",

        "The part most tributes skip is TNA, and it is the longer and better half of the career. "
        "Barred from the Dudley name, LoMonaco debuted there as Brother Ray of Team 3D on October 1, "
        "2005. Team 3D won the NWA World Tag Team Championship from LAX in an electrified cage at "
        "Lockdown on April 15, 2007, became the first TNA World Tag Team Champions when TNA split from "
        "the NWA that May, and took the IWGP Tag Team titles at the Tokyo Dome on January 4, 2009. "
        "Then he went solo. A heel turn at Sacrifice in May 2010, the Bully Ray name that December, "
        "and a year as Immortal&rsquo;s enforcer led to the long con of 2012: the secret romance with "
        "Brooke Hogan, the engagement to Hulk Hogan&rsquo;s daughter, and the wedding that Aces &amp; "
        "Eights crashed. The payoff came in the Alamodome, before more than 7,200 fans. He beat Jeff "
        "Hardy in a steel cage with a hammer and named himself the gang&rsquo;s president. He held the "
        "title 130 days, lost it to Chris Sabin, took it back in a cage on August 15, 2013, and lost "
        "it to AJ Styles at Bound for Glory that October.",

        "After TNA came everything else. He had a Royal Rumble cameo in January 2015 and a Dudley Boyz "
        "return to WWE from August 2015 to August 2016. In Ring of Honor he won the Six-Man Tag Team "
        "title with the Briscoes in 2017. He wrestled in the NWA in 2022 and back in Impact in "
        "2022&ndash;23, where he won the Call Your Shot Gauntlet and challenged Josh Alexander for the "
        "world title. He and D-Von went into the WWE Hall of Fame on April 6, 2018, inducted by Edge "
        "and Christian. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Oct 12, 2025</span>'
        '<span class="pull-cap">the One Final Table match: the Hardys won, and Team 3D handed them their boots</span></span>'
        "The finish was in TNA. The Hardys beat Team 3D in the One Final Table match at Bound for "
        "Glory on October 12, 2025, and Ray and D-Von left their boots in the ring. He co-hosts Busted "
        "Open on SiriusXM and coached on WWE LFG.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["ECW", "WWE", "TNA", "NJPW", "ROH", "NWA"],
        promo_labels={"ECW": "ECW", "WWE": "WWF/WWE", "TNA": "TNA/Impact", "NJPW": "NJPW",
                      "ROH": "ROH", "NWA": "NWA"},
        stats=[
            ("23",       "Tag titles with D-Von"),
            ("8",        "ECW tag reigns"),
            ("8",        "WWF/World tag reigns"),
            ("2",        "TNA World Heavyweight"),
            ("130",      "Days, first TNA reign"),
            ("2018",     "WWE Hall of Fame"),
        ],
        lead=("Fifty-one documented bouts from ECW in 1997 to the last table in 2025, with the TNA "
              "years in the most detail: the NWA and TNA tag titles, the IWGP run, both TNA World "
              "Heavyweight reigns and the Aces &amp; Eights arc. It is a selected ledger, not a career "
              "count. No verified win&ndash;loss total exists across six promotions, so none is "
              "shown. The 2004 WWE Tag Team title win and the eight 2002 Hardcore reigns are covered "
              "in the titles section without rows, because their opponents were not verified one by "
              "one. Filter by promotion or match type, tap a column header to sort, and turn spoilers "
              "on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the reputation rests on. No Dave Meltzer star rating was verified "
                    "for these, so none is shown. The dash means no verified rating."),
    signature=[
        dict(rating="&mdash;", event="WrestleMania X-Seven 2001", opponent="Edge & Christian, The Hardy Boyz",
             stip="TLC II. The three-team war at its peak", url="/matches/tlc-2-wrestlemania-x-seven-2001/"),
        dict(rating="&mdash;", event="SummerSlam 2000", opponent="Edge & Christian, The Hardy Boyz",
             stip="The first Tables, Ladders and Chairs match"),
        dict(rating="&mdash;", event="Lockdown 2013, Alamodome", opponent="Jeff Hardy",
             stip="Steel cage for the TNA World title, then the president reveal"),
        dict(rating="&mdash;", event="Bound for Glory 2025", opponent="The Hardy Boyz",
             stip="One Final Table. The retirement match"),
    ],
    signature_count_word="four",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("23",       "Tag titles (Wikipedia)"),
            ("2&times;", "TNA World Heavyweight"),
            ("8&times;", "WWF/WWE Hardcore"),
            ("1",        "ROH Six-Man"),
        ],
        lead=("Twenty-three tag team championships with D-Von by Wikipedia&rsquo;s count. "
              "WWE&rsquo;s own profile says 18, because it counts only the ECW, WWF/World and WWE "
              "Tag reigns. Both counts are real; they measure different sets. Reign dates below come "
              "from the title-history lists."),
        rows=[
            dict(ic="T", name="TNA World Heavyweight Championship", count="2",
                 sub=('<a href="/titles/tna-world-championship/">The TNA World Championship</a> lineage. '
                      "Won March 10, 2013 at Lockdown in San Antonio, steel cage over Jeff Hardy; lost "
                      "July 18, 2013 to Chris Sabin at Destination X (130 days). Won August 15, 2013 at "
                      "Hardcore Justice in Norfolk, steel cage over Sabin; lost October 20, 2013 to AJ "
                      "Styles at Bound for Glory, No DQ (66 days)")),
            dict(ic="N", name="NWA World Tag Team Championship", count="1",
                 sub=("With Brother Devon. Won April 15, 2007 at TNA Lockdown in St. Charles, Missouri, "
                      "Electrified Six Sides of Steel over LAX; stripped May 13, 2007 when the NWA and TNA "
                      "ended their agreement (28 days)")),
            dict(ic="T", name="TNA World Tag Team Championship", count="2",
                 sub=("Inaugural champions: awarded May 17, 2007 by Jim Cornette and Jeremy Borash, lost "
                      "July 15, 2007 at Victory Road to Kurt Angle and Samoa Joe (59 days). Won April 19, "
                      "2009 at Lockdown in Philadelphia, street fight over Beer Money, lost back to them "
                      "June 21, 2009 at Slammiversary (63 days)")),
            dict(ic="I", name="IWGP Tag Team Championship", count="2",
                 sub=("New Japan. Won January 4, 2009 at Wrestle Kingdom III over Togi Makabe and Toru "
                      "Yano (198 days, lost to the British Invasion on Impact). Won again October 18, 2009 "
                      "at Bound for Glory in Irvine; lost January 4, 2010 to No Limit at Wrestle Kingdom IV")),
            dict(ic="E", name="ECW World Tag Team Championship", count="8",
                 sub=("A record for the title, 230 combined days. First won March 15, 1997 at Hostile City "
                      "Showdown over the Eliminators; eighth won and lost on August 26, 1999 at the Last "
                      "Show at the Madhouse, to Tommy Dreamer and Raven")),
            dict(ic="W", name="WWF / World Tag Team Championship", count="8",
                 sub=("281 combined days, 2000&ndash;2003. First won February 27, 2000 at No Way Out from "
                      "the New Age Outlaws; the November 18, 2001 Survivor Series cage win over the Hardy "
                      "Boyz unified the WWF and WCW tag titles")),
            dict(ic="W", name="WCW Tag Team Championship", count="1",
                 sub="Held in 2001 during the Invasion and unified at Survivor Series 2001"),
            dict(ic="S", name="WWE Tag Team Championship", count="1",
                 sub=("SmackDown, 2004. Won at the June 15 taping in Rosemont, Illinois; WWE recognizes "
                      "June 17 to July 8, 2004. Lost to Billy Kidman and Paul London. It made the Dudleys "
                      "the first team to hold both WWE tag title sets")),
            dict(ic="H", name="WWF/WWE Hardcore Championship", count="8",
                 sub="All in 2002, under the title&rsquo;s 24/7 rule"),
            dict(ic="R", name="ROH World Six-Man Tag Team Championship", count="1",
                 sub=("With Jay and Mark Briscoe. Won at the March 11, 2017 ROH TV taping in Las Vegas "
                      "over The Kingdom and Silas Young; lost June 23, 2017 to Dalton Castle and The Boys")),
            dict(ic="&#9733;", name="Halls of Fame", count="3",
                 sub=("WWE Hall of Fame, April 6, 2018, with D-Von, inducted by Edge and Christian. TNA "
                      "Hall of Fame, October 11, 2014, as Team 3D. Cauliflower Alley Club, 1997")),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Teams &amp; Factions",
        lead=("D-Von is the constant. The Dudley Boyz have their own page: "
              '<a href="/tag-teams/the-dudley-boyz/">The Dudley Boyz and Team 3D</a>.'),
        cards=[
            dict(era="ECW &middot; WWF/WWE &middot; TNA &middot; 1996&ndash;2025",
                 name="The Dudley Boyz / Team 3D",
                 members="Bubba Ray / Brother Ray / Bully Ray, D-Von / Brother Devon",
                 desc=("Formed in ECW after D-Von debuted on April 13, 1996. Eight ECW tag titles, eight "
                       "WWF/World titles, then Team 3D in TNA with the NWA, TNA and IWGP belts. The "
                       "team retired together on October 12, 2025.")),
            dict(era="ECW &middot; 1995&ndash;1999",
                 name="The Dudley family",
                 members="Buh Buh Ray, D-Von, Spike Dudley and others",
                 desc=("The ECW gimmick of half-brothers from Dudleyville. Spike later rejoined them in "
                       "TNA as Brother Runt on April 13, 2006.")),
            dict(era="TNA &middot; 2011",
                 name="Immortal",
                 members="Hulk Hogan, Eric Bischoff, Jeff Jarrett, Bully Ray and others",
                 desc=("The Hogan and Bischoff power faction. Bully Ray was its enforcer in the war with "
                       "Fortune, losing Lethal Lockdown on April 17, 2011.")),
            dict(era="TNA &middot; 2012&ndash;2013",
                 name="Aces & Eights (president)",
                 members="Bully Ray, Devon, D.O.C., Mr. Anderson, Knux, Wes Brisco, Garett Bischoff, Taz, D'Lo Brown",
                 desc=("The masked biker gang that attacked Sting on June 14, 2012. Bully Ray was "
                       "revealed as president after winning the world title on March 10, 2013. Mr. "
                       "Anderson beat him on November 21, 2013, and the group disbanded.")),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead=("One wrestler, three names: <b>Bubba Ray Dudley</b> (1995&ndash;2005), <b>Brother Ray</b> "
              "(2005&ndash;2010), <b>Bully Ray</b> (2010&ndash;2025), with Bubba Ray back for WWE in "
              "2015&ndash;16 and 2024."),
        cards=[
            dict(mono="MV", era="Independents &middot; 1991&ndash;1995", name="Mongo Vyle and The Terminator",
                 desc=("Trained by Johnny Rodz. A biker from Hell's Kitchen, then The Terminator in "
                       "International World Class Championship Wrestling in 1993 and 1994.")),
            dict(mono="BB", era="ECW &amp; WWF/WWE &middot; 1995&ndash;2005", name="Buh Buh Ray / Bubba Ray Dudley",
                 desc=("The stuttering ECW Dudley, then the WWF's tables specialist. Eight ECW and eight "
                       "WWF/World tag reigns, the TLC trilogy, eight Hardcore titles in 2002.")),
            dict(mono="BR", era="TNA &middot; 2005&ndash;2010", name="Brother Ray",
                 desc=("The Dudley name belonged to WWE, so Team 3D became Brother Ray and Brother "
                       "Devon. NWA, TNA and IWGP tag titles, and the Team 3D Academy in Kissimmee.")),
            dict(mono="BY", era="TNA, ROH, Impact &middot; 2010&ndash;2025", name="Bully Ray",
                 desc=("The singles heel. Immortal's enforcer, Brooke Hogan's fiance on TV, president "
                       "of Aces & Eights and twice TNA World Heavyweight Champion. PWI ranked him No. 4 "
                       "in the 2013 PWI 500.")),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From a Johnny Rodz class to the last table in Lowell.",
        rows=[
            dict(year="1991", title="Debut",
                 desc="Trained by Johnny Rodz, he debuts in 1991 and works as Mongo Vyle and The Terminator."),
            dict(year="1995", title="ECW tryout",
                 desc=("Tries out in September 1995 as Mongo, bodyguard to Bill Alfonso, takes a chokeslam "
                       "from 911, and is hired. He becomes Buh Buh Ray Dudley.")),
            dict(year="1997", title="First ECW tag title",
                 desc=("With D-Von, beats the Eliminators at Hostile City Showdown on March 15. Seven more "
                       "reigns follow through August 26, 1999, a record for the title.")),
            dict(year="2000", title="WWF tag champions",
                 desc=("Win the WWF Tag Team Championship from the New Age Outlaws at No Way Out on February "
                       "27, then lose the triangle ladder match at WrestleMania and the first TLC at "
                       "SummerSlam.")),
            dict(year="2001", title="TLC II and the unification",
                 desc=("TLC II at WrestleMania X-Seven on April 1. On November 18 at Survivor Series they "
                       "beat the Hardy Boyz in a cage to unify the WWF and WCW tag titles.")),
            dict(year="2002", title="Brand split",
                 desc=("Drafted to Raw in May while D-Von goes to SmackDown. He wins the Hardcore "
                       "Championship eight times and challenges Triple H for the World Heavyweight "
                       "Championship.")),
            dict(year="2005", title="Out of WWE, into TNA",
                 desc=("Beats Tommy Dreamer and The Sandman at ECW One Night Stand on June 12. WWE lets the "
                       "team go on July 5. He signs with TNA on September 21 and debuts as Brother Ray of "
                       "Team 3D on October 1.")),
            dict(year="2007", title="NWA, then the first TNA tag champions",
                 desc=("Team 3D beats LAX for the NWA World Tag Team Championship at Lockdown on April 15. "
                       "After the NWA split they are awarded the new TNA World Tag Team title on May 17. "
                       "The Team 3D Academy opens in Kissimmee on May 21.")),
            dict(year="2009", title="Tokyo Dome and the TNA belts again",
                 desc=("Win the IWGP Tag Team titles at Wrestle Kingdom III on January 4, and the TNA tag "
                       "titles from Beer Money in a Philadelphia Street Fight at Lockdown on April 19.")),
            dict(year="2010", title="The heel turn and the new name",
                 desc=("Turns on Jesse Neal at Sacrifice on May 16. Team 3D's announced retirement match "
                       "with the Motor City Machine Guns comes and goes, and on December 16 he renames "
                       "himself Bully Ray.")),
            dict(year="2011", title="Immortal",
                 desc=("Joins the Hogan and Bischoff faction against Fortune. Beats AJ Styles in a last man "
                       "standing match at Slammiversary IX on June 12 and loses a Philadelphia street "
                       "fight to Mr. Anderson at Bound for Glory on October 16.")),
            dict(year="2012", title="The con begins",
                 desc=("Teams with Sting against Aces & Eights at Bound for Glory on October 14 and loses. "
                       "Austin Aries exposes his relationship with Brooke Hogan and beats him at Final "
                       "Resolution on December 9.")),
            dict(year="2013", title="President and champion",
                 desc=("The January 17 wedding to Brooke is crashed by Aces & Eights. At Lockdown on March "
                       "10 he beats Jeff Hardy for the TNA World title and reveals himself as the gang's "
                       "president. Loses to Chris Sabin on July 18, regains on August 15, loses to AJ "
                       "Styles at Bound for Glory on October 20. Aces & Eights disbands on November 21.")),
            dict(year="2014", title="Face again, and goodbye to TNA",
                 desc=("Turns on Bobby Roode at Lockdown on March 9. Puts Dixie Carter through a table in "
                       "August. Team 3D enters the TNA Hall of Fame on October 11 in Tokyo and wins its "
                       "last contracted match the next day.")),
            dict(year="2015", title="Back to WWE",
                 desc=("Enters the Royal Rumble at No. 3 on January 25. The Dudley Boyz return on Raw on "
                       "August 24 and chase the New Day for the tag titles.")),
            dict(year="2017", title="Ring of Honor",
                 desc=("Wins the ROH World Six-Man Tag Team title with the Briscoes at the March 11 Las "
                       "Vegas taping. The Briscoes turn on him that fall.")),
            dict(year="2018", title="Hall of Fame and Busted Open",
                 desc=("Inducted into the WWE Hall of Fame with D-Von on April 6, by Edge and Christian. "
                       "Becomes a co-host of Busted Open on SiriusXM.")),
            dict(year="2022", title="NWA and Impact",
                 desc=("Wins a tables match over Mike Knox in his NWA debut on August 27, then the Call "
                       "Your Shot Gauntlet at Bound for Glory on October 7.")),
            dict(year="2024", title="WWE again",
                 desc=("Special guest referee at WrestleMania XL Night 2 on April 7. Teams with Trick "
                       "Williams on NXT at the old ECW Arena on November 6, where the Dudley Boyz reunite.")),
            dict(year="2025", title="One Final Table",
                 desc=("Coaches on A&E's WWE LFG. Loses the winner-takes-all tables match to the Hardys at "
                       "Bound for Glory on October 12 and leaves his boots in the ring. Confirms his "
                       "retirement on October 24.")),
            dict(year="2026", title="Behind the microphone",
                 desc=("Guest commentator for the main event of TNA's first show on AMC on January 15. "
                       "Still co-hosting Busted Open in October.")),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who he went to war with, in and out of the tag division.",
        cards=[
            dict(name="Jeff Hardy",
                 desc=("Twenty-five years of it. The TLC trilogy against the Hardy Boyz, the 2012 Bound for "
                       "Glory Series final, the March 10, 2013 Lockdown cage where Bully Ray took Jeff's "
                       "TNA World title, and the October 12, 2025 tables match that retired Team 3D.")),
            dict(name="Edge & Christian",
                 desc=("The third team in the TLC era. They beat the Dudleys and Hardys in the WrestleMania "
                       "2000 ladder match and in TLC II. In 2018 they inducted the Dudley Boyz into the WWE "
                       "Hall of Fame.")),
            dict(name="Sting",
                 desc=("Partner first: they lost to Aces & Eights at Bound for Glory 2012. Then opponent: "
                       "the Aces & Eights president beat Sting at Slammiversary XI on June 2, 2013, and "
                       "Sting lost his right to another title shot.")),
            dict(name="Hulk Hogan",
                 desc=("The 2012–13 story ran through Hogan's family. Bully Ray courted and became engaged "
                       "to Brooke Hogan, Hogan suspended him as TNA general manager, and the reveal at Lockdown "
                       "showed the romance had been part of the con.")),
            dict(name="Mr. Anderson",
                 desc=("Beat him at Hardcore Justice 2011 and lost the Bound for Glory 2011 street fight. "
                       "Anderson then served as his Aces & Eights vice president, was thrown out after the "
                       "September 12, 2013 last man standing match, and beat Bully Ray on November 21, "
                       "2013 to end the gang.")),
            dict(name="Austin Aries",
                 desc=("Aries exposed the secret relationship with Brooke Hogan in late 2012 and beat Bully "
                       "Ray at Final Resolution on December 9, 2012.")),
            dict(name="AJ Styles",
                 desc=("Lost to Bully Ray in a last man standing match at Slammiversary IX in 2011. Took the "
                       "TNA World title from him in a No DQ match at Bound for Glory on October 20, 2013.")),
            dict(name="Tommy Dreamer",
                 desc=("Took the last ECW tag title off the Dudleys on August 26, 1999 and lost to them at "
                       "One Night Stand 2005. Later an ally in 2014 and in the 2017 ROH street fight, then "
                       "an opponent again in the Busted Open match at Sacrifice on March 24, 2023.")),
            dict(name="Kurt Angle",
                 desc=("He and Samoa Joe ended Team 3D's inaugural TNA tag reign at Victory Road on July 15, "
                       "2007. In 2013 Angle fought Aces & Eights as part of Team TNA.")),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="Radio host, coach, school owner and Hall of Famer.",
        rows=[
            dict(when="2018&ndash;", title="Busted Open", kind="Radio",
                 desc=("Co-host of SiriusXM's daily wrestling show since 2018, and of Busted Open After "
                       "Dark on NXT. Still on air as of October 2026.")),
            dict(when="2007&ndash;", title="Team 3D Academy", kind="School",
                 desc=("Opened with Devon on May 21, 2007 at the X-Cel Fitness gym in Kissimmee, "
                       "Florida.")),
            dict(when="2025", title="WWE LFG", kind="TV",
                 desc=("Coach on A&E's WWE LFG: Legends & Future Greats, announced December 2024, with The "
                       "Undertaker, Booker T and Michelle McCool in season two.")),
            dict(when="2026", title="TNA iMPACT on AMC", kind="TV",
                 desc=("Special guest commentator for the main event of the January 15, 2026 premiere, "
                       "Frankie Kazarian vs Mike Santana.")),
            dict(when="2018", title="WWE Hall of Fame", kind="Honor",
                 desc=("Inducted with D-Von on April 6, 2018, by Edge and Christian.")),
            dict(when="2000&ndash;2026", title="WWE video games", kind="Game",
                 desc="Playable across the WWF and WWE series, most recently WWE 2K26."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records the sources support.",
        stats=[
            ("23", "Tag titles"),
            ("8",  "ECW tag reigns"),
            ("7,200+", "Lockdown 2013 crowd"),
        ],
        rows=[
            dict(name="Most ECW World Tag Team Championship reigns",
                 sub=("Eight with D-Von, 230 combined days, 1997–1999. No team held the title more often.")),
            dict(name="23 tag team championships across seven titles",
                 sub=("ECW 8, WWF/World 8, WWE Tag 1, WCW 1, NWA World 1, TNA World 2, IWGP 2, by "
                       "Wikipedia's count. WWE's profile counts 18.")),
            dict(name="The first TNA World Tag Team Champions",
                 sub=("Awarded the new title on May 17, 2007, days after the NWA stripped them of its "
                       "belts when the NWA and TNA split.")),
            dict(name="World champion in TNA's biggest domestic crowd of the time",
                 sub=("Lockdown, March 10, 2013, drew more than 7,200 fans to the Alamodome. Bully Ray "
                       "won the TNA World title there.")),
            dict(name="Tag titles in the U.S. and Japan",
                 sub=("IWGP Tag Team Champion twice with Devon, first at the Tokyo Dome on January 4, "
                       "2009.")),
            dict(name="PWI Tag Team of the Decade, 2000–2009",
                 sub=("With D-Von, plus PWI Match of the Year in 2000 and 2001 and Tag Team of the Year in "
                       "2001 and 2009.")),
            dict(name="Three halls of fame",
                 sub=("Cauliflower Alley Club (1997), TNA Hall of Fame (2014) and WWE Hall of Fame "
                       "(2018).")),
        ],
        footnote=("No career win-loss total is shown. None can be verified across ECW, WWF/WWE, TNA, NJPW, "
                  "ROH and the NWA. The 23 count is Wikipedia's; WWE counts 18."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Bubba_Ray_Dudley"),
        dict(k="Wikipedia", v="The Dudley Boyz / Team 3D", href="https://en.wikipedia.org/wiki/Team_3D"),
        dict(k="WWE.com", v="Bubba Ray Dudley profile", href="https://www.wwe.com/superstars/bubba-ray-dudley"),
        dict(k="WWE.com", v="Hall of Fame 2018: Edge & Christian induct the Dudleys",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2018/article/edge-christian-induct-dudley-boyz-wwe-hall-of"),
        dict(k="Wikipedia", v="TNA World Champions list", href="https://en.wikipedia.org/wiki/List_of_TNA_World_Champions"),
        dict(k="Wikipedia", v="Aces & Eights", href="https://en.wikipedia.org/wiki/Aces_%26_Eights"),
        dict(k="POST Wrestling", v="Bound for Glory 2025: the Hardys beat Team 3D",
             href="https://www.postwrestling.com/2025/10/12/the-hardys-defeat-team-3d-bully-ray-and-d-von-appear-to-retire/"),
        dict(k="Busted Open", v="SiriusXM show, on iHeart", href="https://www.iheart.com/podcast/867-busted-open-85810937/"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Are Bubba Ray Dudley and Bully Ray the same person?",
            a=("Yes. Both are Mark LoMonaco. He was Buh Buh Ray and then Bubba Ray Dudley in ECW and the "
               "WWF, Brother Ray in TNA from 2005 because WWE owned the Dudley name, and Bully Ray from "
               "<b>December 16, 2010</b>. WWE still bills him as Bubba Ray Dudley."),
            q_ld="Are Bubba Ray Dudley and Bully Ray the same wrestler?",
            a_ld=("Yes. Bubba Ray Dudley and Bully Ray are both Mark LoMonaco. He wrestled as Buh Buh Ray "
                  "and Bubba Ray Dudley in ECW and the WWF, as Brother Ray in TNA from 2005 because WWE "
                  "owned the Dudley name, and as Bully Ray from December 16, 2010. WWE still bills him as "
                  "Bubba Ray Dudley.")),
        dict(
            q="Is Bully Ray retired?",
            a=("Yes. His last match was the One Final Table match at TNA Bound for Glory on <b>October 12, "
               "2025</b>, in Lowell, Massachusetts. The Hardys won, and he and D-Von handed them their "
               "boots. On October 24, 2025 he wrote on X: &ldquo;In retirement, we decided to hand the "
               "Hardys our boots.&rdquo; As of November 2026 he co-hosts Busted Open on SiriusXM."),
            q_ld="Is Bully Ray retired from wrestling?",
            a_ld=("Yes. Bully Ray's last match was the One Final Table tables match at TNA Bound for Glory "
                  "on October 12, 2025, in Lowell, Massachusetts, where the Hardys beat Team 3D. He and "
                  "D-Von handed the Hardys their boots, and he confirmed the retirement on X on October "
                  "24, 2025. As of November 2026 he co-hosts Busted Open on SiriusXM.")),
        dict(
            q="How many times was Bully Ray TNA World Heavyweight Champion?",
            a=("Twice, both in 2013. He beat Jeff Hardy in a steel cage at Lockdown on <b>March 10, "
               "2013</b> and held the title 130 days until Chris Sabin beat him on July 18. He won it back "
               "from Sabin in a cage on <b>August 15, 2013</b> and lost it to AJ Styles at Bound for Glory "
               "on October 20 after 66 days."),
            q_ld="How many times did Bully Ray win the TNA World Heavyweight Championship?",
            a_ld=("Bully Ray won the TNA World Heavyweight Championship twice. He beat Jeff Hardy in a "
                  "steel cage at Lockdown on March 10, 2013 and held it 130 days before losing to Chris "
                  "Sabin on July 18, 2013. He regained it from Sabin in a steel cage on August 15, 2013 "
                  "and lost it to AJ Styles at Bound for Glory on October 20, 2013, after 66 days.")),
        dict(
            q="Who was the president of Aces &amp; Eights?",
            a=("Bully Ray. After he beat Jeff Hardy for the TNA World title at Lockdown on March 10, 2013, "
               "with help from a hammer, he revealed himself as the gang&rsquo;s president. TNA framed it "
               "as a nine-month con aimed at Sting and the Hogans. The group disbanded after Mr. Anderson "
               "beat him on November 21, 2013."),
            q_ld="Who was the president of Aces & Eights in TNA?",
            a_ld=("Bully Ray was the president of Aces & Eights. He revealed it at TNA Lockdown on March "
                  "10, 2013, after beating Jeff Hardy for the TNA World Heavyweight Championship with the "
                  "help of a hammer. The group disbanded after Mr. Anderson beat Bully Ray in a No DQ "
                  "match on November 21, 2013.")),
        dict(
            q="Did Bully Ray really marry Brooke Hogan?",
            a=("Only on television, and not even there. The storyline wedding on the <b>January 17, "
               "2013</b> Impact was crashed by Aces &amp; Eights, and Taz revealed himself as a member. "
               "Bully Ray&rsquo;s Lockdown reveal that March showed the romance had been part of his plan "
               "to get close to Hulk Hogan and a title shot."),
            q_ld="Did Bully Ray marry Brooke Hogan in TNA?",
            a_ld=("No. The Bully Ray and Brooke Hogan wedding was a TNA storyline. The ceremony on the "
                  "January 17, 2013 episode of Impact Wrestling was crashed by Aces & Eights, and Taz "
                  "revealed himself as a member. At Lockdown in March 2013 Bully Ray revealed himself as "
                  "Aces & Eights president, framing the romance as part of a plan to get a title shot.")),
        dict(
            q="How many tag team titles did the Dudley Boyz win?",
            a=("Twenty-three by Wikipedia&rsquo;s count: 8 ECW, 8 WWF/World, 1 WWE Tag, 1 WCW, 1 NWA "
               "World, 2 TNA World and 2 IWGP. WWE&rsquo;s profile says 18-time tag champion, because it "
               "counts only the ECW, WWF/World and WWE Tag reigns."),
            q_ld="How many tag team championships did the Dudley Boyz win?",
            a_ld=("By Wikipedia's count the Dudley Boyz, also known as Team 3D, won 23 tag team "
                  "championships: 8 ECW World, 8 WWF/World, 1 WWE Tag Team, 1 WCW, 1 NWA World, 2 TNA "
                  "World and 2 IWGP. WWE's profile of Bubba Ray Dudley says 18, because it counts only "
                  "the ECW, WWF/World and WWE Tag Team reigns.")),
        dict(
            q="What titles did Team 3D win in TNA?",
            a=("Three different belts. The <b>NWA World Tag Team Championship</b> from LAX at Lockdown "
               "on April 15, 2007; the <b>TNA World Tag Team Championship</b> twice, first as its "
               "inaugural champions on May 17, 2007 and again from Beer Money at Lockdown on April 19, "
               "2009; and New Japan&rsquo;s <b>IWGP Tag Team Championship</b> twice, which they defended "
               "on TNA shows."),
            q_ld="What championships did Team 3D win in TNA?",
            a_ld=("In TNA, Team 3D (Brother Ray and Brother Devon) won the NWA World Tag Team Championship "
                  "from LAX at Lockdown on April 15, 2007, became the inaugural TNA World Tag Team "
                  "Champions on May 17, 2007, and won the TNA titles again from Beer Money at Lockdown on "
                  "April 19, 2009. They also held New Japan's IWGP Tag Team Championship twice, winning "
                  "it at Wrestle Kingdom III on January 4, 2009 and at Bound for Glory on October 18, "
                  "2009.")),
        dict(
            q="When were the Dudley Boyz inducted into the WWE Hall of Fame?",
            a=("On <b>April 6, 2018</b>, in the Class of 2018. Edge and Christian, their TLC rivals, "
               "inducted them. TNA had already inducted Team 3D into its own Hall of Fame on October 11, "
               "2014."),
            q_ld="When were the Dudley Boyz inducted into the WWE Hall of Fame?",
            a_ld=("The Dudley Boyz, Bubba Ray Dudley and D-Von Dudley, were inducted into the WWE Hall of "
                  "Fame on April 6, 2018, as part of the Class of 2018. Edge and Christian inducted them. "
                  "TNA had inducted them as Team 3D into the TNA Hall of Fame on October 11, 2014.")),
        dict(
            q="Did Bully Ray win the ROH tag titles with Tommy Dreamer?",
            a=("No. His only Ring of Honor title was the <b>ROH World Six-Man Tag Team Championship</b>, "
               "won with Jay and Mark Briscoe at the March 11, 2017 Las Vegas TV taping. He and Tommy "
               "Dreamer teamed at Final Battle on December 15, 2017 and lost a New York Street Fight to "
               "the Briscoes."),
            q_ld="Did Bully Ray win a Ring of Honor tag team title with Tommy Dreamer?",
            a_ld=("No. Bully Ray's only Ring of Honor championship was the ROH World Six-Man Tag Team "
                  "Championship, won with Jay and Mark Briscoe at the March 11, 2017 ROH TV taping in Las "
                  "Vegas. He and Tommy Dreamer teamed at ROH Final Battle on December 15, 2017 and lost a "
                  "New York Street Fight to the Briscoes.")),
        dict(
            q="What does Bully Ray do now?",
            a=("He co-hosts <b>Busted Open</b> on SiriusXM and Busted Open After Dark, coached on A&amp;E&rsquo;s "
               "WWE LFG, and was guest commentator for the main event of TNA&rsquo;s first show on AMC on "
               "January 15, 2026. With D-Von he runs the Team 3D Academy in Kissimmee, Florida."),
            q_ld="What is Bully Ray doing in 2026?",
            a_ld=("In 2026 Bully Ray co-hosts Busted Open on SiriusXM. He was a coach on A&E's WWE LFG, "
                  "was guest commentator for the main event of TNA's first episode on AMC on January 15, "
                  "2026, and runs the Team 3D Academy in Kissimmee, Florida with D-Von Dudley. He retired "
                  "from in-ring competition in October 2025.")),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Mark LoMonaco"),
        dict(label="Born", value="July 14, 1971", sub="Queens, New York City &middot; age 55"),
        dict(label="Billed from", value="Dudleyville", sub="WWE billing"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="191 cm (billed)"),
        dict(label="Weight", value="280 lb", sub="127 kg (billed)"),
        dict(label="Debut", value="1991"),
        dict(label="Trained by", value="Johnny Rodz"),
        dict(label="Partner", value="D-Von Dudley / Brother Devon"),
        dict(label="Last match", value="October 12, 2025",
             sub="Bound for Glory, Lowell &middot; lost the One Final Table match to the Hardys"),
        dict(label="Ring names", value="Bubba Ray Dudley &middot; Brother Ray &middot; Bully Ray",
             sub="also Buh Buh Ray, Mongo Vyle, The Terminator"),
        dict(label="Finishers", value="3D &middot; Bubba Bomb / Bully Bomb &middot; Bubba Cutter"),
        dict(label="Hall of Fame", value="WWE 2018 &middot; TNA 2014",
             sub="WWE induction by Edge and Christian"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1971-07-14",
    bornplace="Queens, New York City, New York",
    nationality="United States",
    height_cm=191,
    weight_kg=127,
    ld=dict(
        alternateName=["Bubba Ray Dudley", "Brother Ray", "Buh Buh Ray Dudley", "Mark LoMonaco",
                       "Buh Buh Ray"],
        award=["TNA World Heavyweight Championship (2 reigns, 2013)",
               "ECW World Tag Team Championship (8 reigns, with D-Von Dudley)",
               "WWF/World Tag Team Championship (8 reigns, with D-Von Dudley)",
               "WWE Tag Team Championship (1 reign, 2004)",
               "WCW Tag Team Championship (1 reign, 2001)",
               "NWA World Tag Team Championship (1 reign, 2007, in TNA)",
               "TNA World Tag Team Championship (2 reigns, inaugural champions)",
               "IWGP Tag Team Championship (2 reigns)",
               "WWF/WWE Hardcore Championship (8 reigns)",
               "ROH World Six-Man Tag Team Championship (1 reign, with the Briscoes)",
               "TNA Hall of Fame (2014)",
               "WWE Hall of Fame (2018)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "ECW", "TNA", "WWE",
                    "Tables, Ladders and Chairs match", "Aces & Eights"],
        description=("Bully Ray, born Mark LoMonaco on July 14, 1971 in Queens, New York, is a retired "
                     "American professional wrestler known as Bubba Ray Dudley of the Dudley Boyz and as "
                     "Brother Ray of Team 3D. With D-Von Dudley he won 23 tag team championships in ECW, "
                     "the WWF/WWE, TNA and New Japan. As Bully Ray he was twice TNA World Heavyweight "
                     "Champion in 2013 and the president of Aces & Eights. He was inducted into the WWE "
                     "Hall of Fame in 2018, retired after TNA Bound for Glory on October 12, 2025, and "
                     "co-hosts Busted Open on SiriusXM."),
        sameAs=["https://en.wikipedia.org/wiki/Bubba_Ray_Dudley",
                "https://www.wwe.com/superstars/bubba-ray-dudley"],
    ),
)
