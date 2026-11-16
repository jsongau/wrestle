# -*- coding: utf-8 -*-
"""Nick Bockwinkel - dossier data.

Compiled November 16, 2026, from data/nick-bockwinkel.md (every fact there carries a
URL). New page, nothing harvested. He died in Las Vegas on November 14, 2015, at 80.
The "now" fields describe legacy only: Hall of Fame classes and tributes.

Deliberate omissions:
  * No career win-loss total. None was verified.
  * No Signature section. No star rating for any Bockwinkel match was verified.
  * No walk-out band. No entrance theme was verified.
  * No social links (deceased).
  * Cause of death is not printed. Fox Sports reported it was not released.
    Wikipedia's note on Alzheimer's disease is not a stated cause and stays off the page.
  * The brief asked about a 1993 WCW match with Dick Murdoch. It did not happen:
    his Slamboree 1993 opponent was Dory Funk Jr. Murdoch worked a six-man on the same card.
  * The Ric Flair match (Winnipeg, 1986) and the 60-minute ESPN draw with Curt Hennig
    are prose only: no source gave a date or, for Flair, a result.
  * Tag rows: who the team beat for the first reign is not printed. The other
    opponents are read from the order of the Wikipedia title table (flagged in the .md).
  * The 1986 title award (Stan Hansen forfeit) is not a match, so it is in titles and
    career, not the table.
  * Slot 5 is "factions": the Ray Stevens team and the AWA Heenan Family.
"""

ROWS = [
    # ---- AWA tag team with Ray Stevens
    dict(result="W", date="1972-01-20", promo="AWA", type="tag", landmark=True,
         event="Denver", opponent="Title change, with Ray Stevens",
         stip="First AWA tag title reign begins; 345 days",
         title="AWA World Tag Team Championship"),
    dict(result="L", date="1972-12-30", promo="AWA", type="tag",
         event="Minneapolis", opponent="Verne Gagne & Billy Robinson",
         stip="With Ray Stevens; first reign ends", title="AWA World Tag Team Championship"),
    dict(result="W", date="1973-01-06", promo="AWA", type="tag",
         event="St. Paul", opponent="Verne Gagne & Billy Robinson",
         stip="With Ray Stevens; second reign, 561 days", title="AWA World Tag Team Championship"),
    dict(result="L", date="1974-07-21", promo="AWA", type="tag",
         event="Green Bay", opponent="The Crusher & Billy Robinson",
         stip="With Ray Stevens; second reign ends", title="AWA World Tag Team Championship"),
    dict(result="W", date="1974-10-24", promo="AWA", type="tag",
         event="Winnipeg", opponent="The Crusher & Billy Robinson",
         stip="With Ray Stevens; third reign, 296 days", title="AWA World Tag Team Championship"),
    dict(result="L", date="1975-08-16", promo="AWA", type="tag",
         event="Chicago", opponent="The Crusher & Dick the Bruiser",
         stip="With Ray Stevens; last tag reign ends", title="AWA World Tag Team Championship"),
    # ---- AWA singles
    dict(result="W", date="1975-11-08", promo="AWA", landmark=True,
         event="St. Paul", opponent="Verne Gagne",
         stip="Ends Gagne's seven-year reign; a 1,714-day reign follows",
         title="AWA World Heavyweight Championship"),
    dict(result="D", date="1979-03-25", promo="AWA", landmark=True,
         event="AWA champion vs WWF champion", opponent="Bob Backlund",
         stip="Title vs title, double count-out", title="AWA World Heavyweight Championship"),
    dict(result="L", date="1980-07-18", promo="AWA", landmark=True,
         event="AWA", opponent="Verne Gagne",
         stip="First reign ends after 1,714 days", title="AWA World Heavyweight Championship"),
    dict(result="L", date="1981-05-10", promo="AWA", landmark=True,
         event="St. Paul Civic Center", opponent="Verne Gagne",
         stip="Gagne's retirement match, sleeper hold; the title is awarded to Bockwinkel May 19",
         title="AWA World Heavyweight Championship"),
    dict(result="L", date="1982-04-18", promo="AWA", landmark=True,
         event="St. Paul", opponent="Hulk Hogan",
         stip="Hogan declared champion; reversed April 24 over a foreign object, title returned",
         title="AWA World Heavyweight Championship"),
    dict(result="L", date="1982-08-29", promo="AWA",
         event="AWA", opponent="Otto Wanz",
         stip="Second reign ends after 467 days", title="AWA World Heavyweight Championship"),
    dict(result="W", date="1982-10-09", promo="AWA", landmark=True,
         event="Chicago", opponent="Otto Wanz",
         stip="Third reign begins; 501 days", title="AWA World Heavyweight Championship"),
    dict(result="W", date="1983-01-10", promo="AWA",
         event="AWA", opponent="Jerry Lawler",
         stip="Rematch; the title held up on December 27, 1982 is restored",
         title="AWA World Heavyweight Championship"),
    dict(result="NC", date="1983-04-24", promo="AWA", landmark=True,
         event="Super Sunday, St. Paul", opponent="Hulk Hogan",
         stip="18:12; Hogan appears to win, decision reversed; 20,000 fans",
         title="AWA World Heavyweight Championship"),
    dict(result="L", date="1984-02-22", promo="AJPW", landmark=True,
         event="Kuramae Kokugikan, Tokyo", opponent="Jumbo Tsuruta",
         stip="Title vs title, Terry Funk as special referee; third reign ends",
         title="AWA World Heavyweight Championship"),
    dict(result="L", date="1987-05-02", promo="AWA", landmark=True,
         event="SuperClash II, Daly City", opponent="Curt Hennig",
         stip="Larry Zbyszko hands Hennig a roll of coins; fourth reign ends after 308 days",
         title="AWA World Heavyweight Championship"),
    dict(result="D", date="1993-05-23", promo="WCW", landmark=True,
         event="Slamboree 1993, Atlanta", opponent="Dory Funk Jr.",
         stip="15:00 time-limit draw, Verne Gagne in his corner; last match", title=""),
]

DATA = dict(
    slug="nick-bockwinkel",
    name="Nick Bockwinkel",
    realname="Nicholas Warren Francis Bockwinkel",
    epithet="The Smartest Wrestler Alive",
    hook="Record, Titles &amp; the AWA Years",
    art="nick-bockwinkel",

    meta_desc=("Nick Bockwinkel, son of Warren Bockwinkel: three AWA tag title reigns with "
               "Ray Stevens, four AWA World title reigns, Verne Gagne's retirement match, the "
               "Hulk Hogan reversals, Bobby Heenan, Hall of Fame 2007. Sourced record and career."),
    og_desc=("Ended Verne Gagne's seven-year reign in 1975, held the AWA title four times for "
             "2,990 days, kept it when Hulk Hogan's 1982 win was reversed, and went into the "
             "Hall of Fame with Bobby Heenan beside him. All sourced."),
    tw_desc="Nick Bockwinkel: four AWA World title reigns, three tag reigns with Ray Stevens, and Bobby Heenan in his corner.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1954",
    height_imp="5&#8242;10&#8243;",
    weight_lb="240",
    world_titles="4",
    vitals_tagline="The Smartest Wrestler Alive",
    support_note="Profile &middot; Hall of Fame &middot; Tribute",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/nickbockwinkel"),
        dict(ic="HOF", title="Hall of Fame 2007", sub="Inducted by Bobby Heenan", tag="Read",
             href="https://www.wwe.com/shows/wrestlemania/23/exclusives/heenanbockwinkel"),
        dict(ic="RIP", title="WWE tribute", sub="November 15, 2015", tag="Read",
             href="https://www.wwe.com/inside/nick-bockwinkel-passes-away"),
        dict(ic="F4W", title="Wrestling Observer obituary", sub="Dave Meltzer", tag="Read",
             href="https://www.f4wonline.com/news/all-time-great-nick-bockwinkel-passes-away-201736"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2007 &middot; four AWA World title reigns &middot; three AWA tag reigns with Ray Stevens",
    hero_tag="St. Louis, Missouri &middot; St. Paul, Minnesota &middot; <em>Los Angeles &middot; Hawaii "
             "&middot; Georgia &middot; AWA &middot; WCW &middot; 1954&ndash;1993 in the ring</em>",
    now_label="LEGACY",
    now_bold="Died November 14, 2015, in Las Vegas, age 80",
    now_tail=(" &middot; WWE Hall of Fame 2007, inducted by Bobby Heenan; Wrestling Observer, "
              "Professional Wrestling and NWA halls of fame"),
    hstats=[
        dict(value="4",     x=True,  label="AWA World Titles"),
        dict(value="1,714", x=False, label="Day First Reign"),
        dict(value="3",     x=True,  label="Tag Reigns w/ Stevens"),
        dict(value="2007",  x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From his father's St. Louis rings to the top of the AWA",
    vlabel="Est. 1954 &middot; St. Paul, Minnesota",
    mono="NB",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Nick Bockwinkel</b> held the AWA World Heavyweight Championship four times. He "
        "first won it on November 8, 1975 in St. Paul by beating Verne Gagne, the promotion's "
        "owner, who had held it for seven years. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2,990</span>'
        '<span class="pull-cap">combined days as AWA World Heavyweight Champion across four reigns, 1975&ndash;1987</span></span>'
        "That first reign lasted 1,714 days. He called himself the smartest wrestler alive, and "
        "with Bobby Heenan in his corner he was the AWA's top villain for most of a decade. His "
        "last reign ended at SuperClash II on May 2, 1987, when Curt Hennig beat him with a roll "
        "of coins from Larry Zbyszko.",

        "He was born in St. Louis on December 6, 1934. His father, Warren Bockwinkel, was a "
        "St. Louis wrestler who never won a world title and helped train Wilbur Snyder. Warren "
        "and Lou Thesz trained Nick, and father and son teamed in Georgia, Texas and the Pacific "
        "Northwest. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1,202</span>'
        '<span class="pull-cap">combined days as AWA World Tag Team Champions with Ray Stevens, three reigns, 1972&ndash;1975</span></span>'
        "Nick played football at the University of Oklahoma until two knee injuries cost him his "
        "scholarship. He started wrestling to pay for classes at UCLA and worked Los Angeles, "
        "Hawaii, the Pacific Northwest and Georgia before the AWA.",

        "In the AWA he first made his name in a tag team with Ray Stevens. They won the AWA "
        "World Tag Team Championship in Denver on January 20, 1972 and held it three times, "
        "the last reign ending in Chicago on August 16, 1975. Three months later he beat Gagne. "
        "Gagne took the title back on July 18, 1980, then beat Bockwinkel with the sleeper hold "
        "in his retirement match at the St. Paul Civic Center on May 10, 1981. Nine days later "
        "the AWA gave the vacant title back to Bockwinkel, and the fans hated him for it.",

        "Hulk Hogan never officially took his title. On April 18, 1982 in St. Paul, Hogan pinned "
        "him and was declared champion. AWA president Stanley Blackburn reversed the decision "
        "because Hogan had used a foreign object, and the title went back to Bockwinkel on "
        "April 24. At Super Sunday on April 24, 1983, Hogan again appeared to win in front of "
        "20,000 fans. That decision was reversed too, and the official result is a no contest.",

        "He wrestled his last match at Slamboree 1993 in Atlanta, a 15-minute draw with Dory "
        "Funk Jr. He worked as a WWF road agent from 1987 to 1989 and was WCW's on-screen "
        "commissioner in 1994. Bobby Heenan inducted him into the WWE Hall of Fame on March 31, "
        "2007 in Detroit. He died in Las Vegas on November 14, 2015, at 80. Dave Meltzer called "
        "him &ldquo;one of the great teachers and philosophers in this business.&rdquo;",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["AWA", "AJPW", "WCW"],
        promo_labels={"AWA": "AWA", "AJPW": "All Japan", "WCW": "WCW"},
        stats=[
            ("4&times;", "AWA World titles"),
            ("3&times;", "AWA tag titles"),
            ("2,990",    "Days as world champion"),
            ("2",        "Hogan wins reversed"),
            ("1981",     "Gagne retirement match"),
            ("1993",     "Last match"),
        ],
        lead=("Eighteen documented bouts from 1972 to 1993, a highlight subset and not a career "
              "count. No career win&ndash;loss total is published because none was verified. "
              "The tag opponents come from the order of the AWA title table. The Ric Flair match "
              "and the ESPN draw with Curt Hennig are left out because no source gave a date. "
              "Filter by promotion or match type, tap a column header to sort, and turn spoilers "
              "on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("4&times;", "AWA World Heavyweight"),
            ("2,990",    "Combined days"),
            ("3&times;", "AWA tag, with Ray Stevens"),
            ("2007",     "Hall of Fame"),
        ],
        lead=("Four world reigns and three recognized tag reigns, with the exact days from the "
              "AWA title tables. Some lists count more tag reigns; the card below says why."),
        rows=[
            dict(ic="W", name="AWA World Heavyweight Championship", count="4",
                 sub="<b>1,714 days</b>: November 8, 1975, beat Verne Gagne in St. Paul, to July 18, 1980 "
                     "&middot; <b>467 days</b>: awarded May 19, 1981 after Gagne retired, to August 29, "
                     "1982, lost to Otto Wanz &middot; <b>501 days</b>: October 9, 1982, beat Wanz in "
                     "Chicago, to February 22, 1984, lost to Jumbo Tsuruta in Tokyo &middot; <b>308 "
                     "days</b>: awarded June 28, 1986 when Stan Hansen left the AWA, to May 2, 1987, "
                     "lost to Curt Hennig"),
            dict(ic="T", name="AWA World Tag Team Championship", count="3",
                 sub="With Ray Stevens &middot; <b>345 days</b>: January 20, 1972, Denver &middot; "
                     "<b>561 days</b>: January 6, 1973, St. Paul &middot; <b>296 days</b>: October 24, "
                     "1974, Winnipeg, to August 16, 1975 &middot; wrestling-titles.com lists five, adding "
                     "a December 1972 return and a June 1974 change recognized only in Denver"),
            dict(ic="T", name="NWA Florida Tag Team Championship", count="1",
                 sub="With Ray Stevens, 1972"),
            dict(ic="S", name="AWA Southern Heavyweight Championship", count="1",
                 sub="October 1982, beat Jerry Lawler; lost it back to Lawler in a hair vs title match"),
            dict(ic="R", name="Regional titles before the AWA", count="~20",
                 sub="Hawaii, Pacific Northwest, Los Angeles, San Francisco, Amarillo and Georgia, "
                     "1955&ndash;1970, about 20 reigns (Wikipedia's San Francisco tag count is inconsistent), including Georgia Television ×3 and Georgia Heavyweight ×2"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2007 &middot; inducted by Bobby Heenan at the Fox Theatre, Detroit, "
                     "March 31, 2007"),
            dict(ic="HOF", name="Other halls of fame", count="4",
                 sub="Wrestling Observer (1996) &middot; Professional Wrestling Hall of Fame (2003) "
                     "&middot; George Tragos/Lou Thesz (2009) &middot; NWA (2016)"),
            dict(ic="PWI", name="PWI Tag Team of the Year", count="1", sub="1973, with Ray Stevens"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="A partner, a manager, and a father who started it all.",
        cards=[
            dict(era="1950s",
                 name="Warren and Nick Bockwinkel",
                 members="Father and son",
                 desc="Teamed in Georgia, Texas and the Pacific Northwest. Warren also talked Hawaii "
                      "promoter Lord James Blears into booking his son."),
            dict(era="AWA &middot; 1972&ndash;1975",
                 name="Bockwinkel and Ray Stevens",
                 members="Nick Bockwinkel, Ray Stevens; managed by Bobby Heenan",
                 desc="Three AWA World Tag Team title reigns and 1,202 days. PWI named them Tag Team "
                      "of the Year in 1973."),
            dict(era="AWA &middot; to 1984",
                 name="The Heenan Family (AWA)",
                 members="Nick Bockwinkel, Ray Stevens, Bobby Duncum Sr., Blackjack Lanza",
                 desc="Bobby Heenan was in his corner for the first three world title reigns. Heenan "
                      "left for the WWF in September 1984."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="The old ladies' favorite became the man they loved to hate.",
        cards=[
            dict(mono="YN", era="1954&ndash;1960s", name="Young Nicky Bockwinkel",
                 desc="Billed as &ldquo;the old ladies' favorite&rdquo; on the West Coast. He also "
                      "worked as Dick Warren, Nick Warren, Nick Bock, The Phantom and Roy Diamond."),
            dict(mono="SW", era="AWA &middot; 1970&ndash;1987", name="The Smartest Wrestler Alive",
                 desc="A pompous Beverly Hills heel with a big vocabulary, the piledriver and the "
                      "sleeper hold."),
            dict(mono="AG", era="WWF &middot; 1987&ndash;1989", name="Road agent",
                 desc="Worked behind the scenes for the WWF until budget cuts."),
            dict(mono="CM", era="WCW &middot; 1994&ndash;1995", name="The Commissioner",
                 desc="WCW's on-screen commissioner in 1994. Released in December 1995."),
            dict(mono="CAC", era="Later years", name="Cauliflower Alley Club president",
                 desc="Led the wrestlers' fraternal club for years and stepped down for health "
                      "reasons in his last year."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="St. Louis to St. Paul, and back to St. Louis for the memorial.",
        rows=[
            dict(year="1934", title="Born in St. Louis",
                 desc="December 6, to wrestler Warren Bockwinkel and Helen Bockwinkel."),
            dict(year="1953", title="Fullback",
                 desc="Wins an outstanding player trophy in high school, then goes to Oklahoma on a "
                      "football scholarship until two knee injuries end it."),
            dict(year="1954", title="Debut",
                 desc="Los Angeles, per Wikipedia. Fox Sports says 1955."),
            dict(year="1958", title="U.S. Army",
                 desc="Two years, stationed at Fort Ord, California. Wins a San Francisco tag title "
                      "with Ramón Torres in April."),
            dict(year="1962", title="Hawaii",
                 desc="The first of several Hawaii title runs through 1969."),
            dict(year="1970", title="Georgia, then the AWA",
                 desc="Holds Georgia titles, then arrives in the AWA around 1970."),
            dict(year="1972", title="Tag champions",
                 desc="Wins the AWA World Tag Team title with Ray Stevens in Denver on January 20."),
            dict(year="1975", title="Ends Gagne's reign",
                 desc="Loses the tag title on August 16, then beats Verne Gagne for the world title "
                      "in St. Paul on November 8."),
            dict(year="1979", title="Champion vs champion",
                 desc="Double count-out with WWF champion Bob Backlund on March 25."),
            dict(year="1980", title="Gagne again",
                 desc="Gagne ends the 1,714-day reign on July 18."),
            dict(year="1981", title="The retirement match",
                 desc="Gagne beats him on May 10 and retires. The title is awarded to Bockwinkel "
                      "on May 19."),
            dict(year="1982", title="Hogan, Wanz, Lawler",
                 desc="Hogan's April 18 win is reversed. Otto Wanz takes the title August 29; "
                      "Bockwinkel wins it back October 9. Held up after a December 27 match with "
                      "Jerry Lawler."),
            dict(year="1983", title="Super Sunday",
                 desc="Title restored January 10. Hogan appears to win again on April 24; no contest."),
            dict(year="1984", title="Tsuruta in Tokyo",
                 desc="Loses the title to Jumbo Tsuruta in February. Heenan leaves for the WWF in "
                      "September."),
            dict(year="1986", title="Fourth reign",
                 desc="Wrestles Ric Flair in Winnipeg, and is awarded the title on June 28 when Stan "
                      "Hansen leaves."),
            dict(year="1987", title="SuperClash II",
                 desc="Curt Hennig takes the title on May 2. Joins the WWF as a road agent."),
            dict(year="1993", title="Last match",
                 desc="Draws with Dory Funk Jr. at Slamboree in Atlanta on May 23."),
            dict(year="1994", title="WCW commissioner",
                 desc="On-screen commissioner. Released in December 1995."),
            dict(year="2007", title="Hall of Fame",
                 desc="Bobby Heenan inducts him in Detroit on March 31."),
            dict(year="2015", title="Dies at 80",
                 desc="November 14, in Las Vegas. A memorial mass follows in St. Louis on November 21."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The owner, the Hulkster, and the men who finally beat him.",
        cards=[
            dict(name="Verne Gagne",
                 desc="Lost his title to Bockwinkel in 1975, took it back in 1980, and beat him in "
                      "his own retirement match on May 10, 1981."),
            dict(name="Hulk Hogan",
                 desc="Pinned him on April 18, 1982 and again at Super Sunday on April 24, 1983. "
                      "Both decisions were reversed, and Bockwinkel kept the title."),
            dict(name="Jerry Lawler",
                 desc="Traded the AWA Southern title with him in 1982. Their December 27, 1982 world "
                      "title match left the belt held up until January 10, 1983."),
            dict(name="Curt Hennig",
                 desc="Went 60 minutes with him on ESPN, then took the title at SuperClash II on May "
                      "2, 1987 with help from Larry Zbyszko."),
            dict(name="Jumbo Tsuruta",
                 desc="Beat him in a title vs title match in Tokyo in February 1984, with Terry Funk "
                      "refereeing."),
            dict(name="Bob Backlund",
                 desc="The 1979 meeting of the AWA and WWF champions ended in a double count-out."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="Sitcoms, cop shows and a game show prize.",
        rows=[
            dict(when="1967", title="The Monkees", kind="TV",
                 desc="&ldquo;I Was a 99-Pound Weakling,&rdquo; as Shah-Ku Strong Man #1."),
            dict(when="1968", title="Hollywood Squares", kind="TV",
                 desc="Contestant. Won a Pontiac Firebird, a kitchen set and $1,300."),
            dict(when="1969", title="Hawaii Five-O", kind="TV",
                 desc="&ldquo;Savage Sunday,&rdquo; as Harry."),
            dict(when="1974", title="The Wrestler", kind="Film",
                 desc="Appeared as himself."),
            dict(when="2007", title="WWE Hall of Fame", kind="Honor",
                 desc="Heenan: &ldquo;He was a great second-generation star and he's deserving of "
                      "being in the Hall.&rdquo;"),
            dict(when="2015", title="Tributes", kind="Legacy",
                 desc="Jim Ross called him &ldquo;1 of best ever.&rdquo; Mick Foley called him "
                      "&ldquo;a great champion and a true gentleman.&rdquo;"),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("2,990", "Days as AWA champion"),
            ("1,202", "Days as tag champion"),
            ("5",     "Halls of fame"),
        ],
        rows=[
            dict(name="Ended Verne Gagne's seven-year reign",
                 sub="November 8, 1975, St. Paul, per WWE.com and the AWA title list."),
            dict(name="A 1,714-day first reign",
                 sub="November 8, 1975 to July 18, 1980. The Bockwinkel Wikipedia article says 1,716; "
                     "the title list and the dates give 1,714."),
            dict(name="Kept the title through two Hogan pinfalls",
                 sub="April 18, 1982 (reversed April 24) and Super Sunday, April 24, 1983 (no contest)."),
            dict(name="First AWA vs WWF champion match",
                 sub="Double count-out with Bob Backlund, March 25, 1979, per WWE.com."),
            dict(name="Three AWA tag reigns with Ray Stevens",
                 sub="1972&ndash;1975, 1,202 days, and PWI Tag Team of the Year 1973."),
            dict(name="Wrestled past 58",
                 sub="His last match, Slamboree on May 23, 1993, came at 58."),
        ],
        footnote=("No career win-loss total was verified. Tag reign counts differ by source: three "
                  "recognized (Wikipedia, WWE.com), five on wrestling-titles.com."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/nickbockwinkel"),
        dict(k="WWE.com", v="Heenan inducts Bockwinkel, 2007",
             href="https://www.wwe.com/shows/wrestlemania/23/exclusives/heenanbockwinkel"),
        dict(k="WWE.com", v="Tribute, November 15, 2015", href="https://www.wwe.com/inside/nick-bockwinkel-passes-away"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Nick_Bockwinkel"),
        dict(k="Wikipedia", v="AWA World Heavyweight title history",
             href="https://en.wikipedia.org/wiki/AWA_World_Heavyweight_Championship"),
        dict(k="Wikipedia", v="AWA World Tag Team title history",
             href="https://en.wikipedia.org/wiki/AWA_World_Tag_Team_Championship"),
        dict(k="Wrestling Observer", v="Obituary by Dave Meltzer",
             href="https://www.f4wonline.com/news/all-time-great-nick-bockwinkel-passes-away-201736"),
        dict(k="Fox Sports", v="Obituary, 2015",
             href="https://www.foxsports.com/stories/wwe/wrestling-great-nick-bockwinkel-dead-at-80"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/nick-bockwinkel.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times was Nick Bockwinkel AWA World Champion?",
            a="Four times: 1975&ndash;1980 (1,714 days), 1981&ndash;1982 (467), 1982&ndash;1984 (501) and "
              "1986&ndash;1987 (308). That is 2,990 days in all.",
            q_ld="How many times was Nick Bockwinkel AWA World Heavyweight Champion?",
            a_ld="Nick Bockwinkel was AWA World Heavyweight Champion four times, from 1975 to 1980, "
                 "1981 to 1982, 1982 to 1984 and 1986 to 1987, for 2,990 days combined."),
        dict(
            q="How many times did Bockwinkel and Ray Stevens hold the AWA tag titles?",
            a="Three recognized reigns: from January 20, 1972 (Denver), January 6, 1973 (St. Paul) and "
              "October 24, 1974 (Winnipeg), 1,202 days in all. wrestling-titles.com lists five, adding a "
              "December 1972 return and a June 1974 change recognized only in Denver.",
            q_ld="How many times were Nick Bockwinkel and Ray Stevens AWA World Tag Team Champions?",
            a_ld="Nick Bockwinkel and Ray Stevens held the AWA World Tag Team Championship three times "
                 "between 1972 and 1975, for 1,202 days combined."),
        dict(
            q="Did Hulk Hogan ever beat Nick Bockwinkel for the AWA title?",
            a="Not officially. Hogan pinned him in St. Paul on April 18, 1982, but AWA president "
              "Stanley Blackburn reversed it on April 24 because Hogan used a foreign object. At Super "
              "Sunday on April 24, 1983, a second apparent Hogan win was reversed to a no contest.",
            q_ld="Did Hulk Hogan win the AWA World Heavyweight Championship from Nick Bockwinkel?",
            a_ld="No. Hulk Hogan pinned Nick Bockwinkel on April 18, 1982, but the AWA reversed the "
                 "decision on April 24, 1982. Hogan's apparent win at Super Sunday on April 24, 1983 "
                 "was also reversed, to a no contest."),
        dict(
            q="What happened in Verne Gagne's retirement match?",
            a="Gagne beat Bockwinkel with the sleeper hold at the St. Paul Civic Center on May 10, "
              "1981 and retired as champion. The AWA awarded the title to Bockwinkel on May 19.",
            q_ld="Who did Verne Gagne beat in his retirement match?",
            a_ld="Verne Gagne beat Nick Bockwinkel with a sleeper hold at the St. Paul Civic Center on "
                 "May 10, 1981, then retired. The AWA title was awarded to Bockwinkel on May 19, 1981."),
        dict(
            q="Who was Nick Bockwinkel's father?",
            a="Warren Bockwinkel, a St. Louis wrestler from 1934 to 1957. He trained Nick with Lou "
              "Thesz and teamed with him in Georgia, Texas and the Pacific Northwest.",
            q_ld="Who was Nick Bockwinkel's father?",
            a_ld="Nick Bockwinkel's father was Warren Bockwinkel, a St. Louis professional wrestler "
                 "who trained him alongside Lou Thesz and teamed with him."),
        dict(
            q="Was Bobby Heenan Nick Bockwinkel's manager?",
            a="Yes. Heenan managed him in the AWA until Heenan left for the WWF in September 1984, and "
              "he inducted Bockwinkel into the WWE Hall of Fame in 2007.",
            q_ld="Did Bobby Heenan manage Nick Bockwinkel?",
            a_ld="Yes. Bobby Heenan managed Nick Bockwinkel in the AWA and inducted him into the WWE "
                 "Hall of Fame on March 31, 2007."),
        dict(
            q="Who ended Nick Bockwinkel's last AWA title reign?",
            a="Curt Hennig, at SuperClash II in Daly City on May 2, 1987, after Larry Zbyszko handed "
              "Hennig a roll of coins.",
            q_ld="Who beat Nick Bockwinkel for the AWA World Heavyweight Championship in 1987?",
            a_ld="Curt Hennig beat Nick Bockwinkel for the AWA World Heavyweight Championship at "
                 "SuperClash II in Daly City, California, on May 2, 1987."),
        dict(
            q="What was Nick Bockwinkel's last match?",
            a="A 15-minute time-limit draw with Dory Funk Jr. at WCW Slamboree in Atlanta on May 23, "
              "1993. Verne Gagne was in his corner. He did not wrestle Dick Murdoch that night.",
            q_ld="What was Nick Bockwinkel's last match?",
            a_ld="Nick Bockwinkel's last match was a 15-minute time-limit draw with Dory Funk Jr. at "
                 "WCW Slamboree 1993 in Atlanta on May 23, 1993."),
        dict(
            q="Was Nick Bockwinkel the WCW commissioner?",
            a="Yes, on screen in 1994. WCW released him in December 1995.",
            q_ld="Was Nick Bockwinkel WCW commissioner?",
            a_ld="Yes. Nick Bockwinkel was WCW's on-screen commissioner in 1994."),
        dict(
            q="When was Nick Bockwinkel inducted into the WWE Hall of Fame?",
            a="March 31, 2007, at the Fox Theatre in Detroit, the night before WrestleMania 23. Bobby "
              "Heenan inducted him.",
            q_ld="When was Nick Bockwinkel inducted into the WWE Hall of Fame?",
            a_ld="Nick Bockwinkel was inducted into the WWE Hall of Fame by Bobby Heenan on March 31, "
                 "2007, in Detroit."),
        dict(
            q="When did Nick Bockwinkel die?",
            a="November 14, 2015, in Las Vegas, at 80. No cause was released.",
            q_ld="When did Nick Bockwinkel die?",
            a_ld="Nick Bockwinkel died on November 14, 2015, in Las Vegas, Nevada, at the age of 80."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Nicholas Warren Francis Bockwinkel"),
        dict(label="Born", value="December 6, 1934", sub="St. Louis, Missouri"),
        dict(label="Died", value="November 14, 2015", sub="Las Vegas, Nevada &middot; age 80"),
        dict(label="Billed from", value="St. Paul, Minnesota", sub="per WWE.com &middot; also Beverly Hills"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm &middot; as billed"),
        dict(label="Weight", value="240 lb", sub="109 kg &middot; as billed"),
        dict(label="Trained by", value="Warren Bockwinkel &middot; Lou Thesz"),
        dict(label="Debut", value="1954", sub="Los Angeles &middot; Fox Sports says 1955"),
        dict(label="Last match", value="May 23, 1993", sub="Slamboree, draw with Dory Funk Jr."),
        dict(label="Finisher", value="Piledriver", sub="also the sleeper hold"),
        dict(label="Manager", value="Bobby Heenan", sub="AWA, to 1984"),
        dict(label="Hall of Fame", value="Class of 2007", sub="inducted by Bobby Heenan"),
        dict(label="Family", value="Father Warren &middot; wife Darlene &middot; two daughters"),
        dict(label="Also known as", value="Dick Warren &middot; Nick Warren &middot; Nick Bock &middot; The Phantom &middot; Roy Diamond"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1934-12-06",
    bornplace="St. Louis, Missouri",
    nationality="United States",
    height_cm=178,
    weight_kg=109,
    ld=dict(
        alternateName=["The Smartest Wrestler Alive", "Nicholas Warren Francis Bockwinkel",
                       "Dick Warren", "Nick Warren", "Nick Bock", "The Phantom", "Roy Diamond"],
        award=["AWA World Heavyweight Championship (4 reigns, 1975-1987)",
               "AWA World Tag Team Championship (3 reigns, with Ray Stevens, 1972-1975)",
               "AWA Southern Heavyweight Championship (1982)",
               "WWE Hall of Fame (Class of 2007)",
               "Wrestling Observer Newsletter Hall of Fame (1996)",
               "Professional Wrestling Hall of Fame (2003)",
               "PWI Tag Team of the Year (1973, with Ray Stevens)"],
        knowsAbout=["Professional wrestling", "AWA", "Tag team wrestling"],
        description="Nick Bockwinkel was an American professional wrestler, the son of wrestler Warren "
                    "Bockwinkel. He held the AWA World Tag Team Championship three times with Ray "
                    "Stevens and the AWA World Heavyweight Championship four times, first by beating "
                    "Verne Gagne on November 8, 1975. Managed by Bobby Heenan, he was inducted into the "
                    "WWE Hall of Fame in 2007 and died on November 14, 2015.",
        deathDate="2015-11-14",
        sameAs=["https://en.wikipedia.org/wiki/Nick_Bockwinkel",
                "https://www.wwe.com/superstars/nickbockwinkel"],
    ),
)
