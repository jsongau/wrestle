# -*- coding: utf-8 -*-
"""Bobby Roode - dossier data.

Compiled November 30, 2026 FROM data/bobby-roode.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: Roode has not wrestled since June 25, 2022.
Two neck fusions followed (reported September 2022, then May 2023). He has been
a WWE producer since August 2023; Fightful reported on September 26, 2026 that he
is still one, and on October 28, 2026 Michael Hayes said Triple H asked him to
groom Roode as his successor.

Sections and deliberate omissions:
  * slot5 is "factions" (Team Canada, Beer Money, Fourtune, the WWE teams).
    There is no Beer Money tag-team page on disk.
  * No Signature section: no star rating opened.
  * No walk-out band: the Glorious Domination credit was past the fetched
    excerpt and was not verified.
  * TNA tag reign count is printed as Wikipedia's lead figure (6) and flagged;
    the body numbering is inconsistent.
  * Undated TNA bouts (Hard Justice 2008, Slammiversary 2009 and others) and
    Fastlane 2018 / WrestleMania 34 are in prose, not the record table.
  * Family left out as not career-defining. No social links verified.
"""

ROWS = [
    # ---- TNA
    dict(result="W", date="2004-10-12", promo="TNA", type="tag", landmark=True,
         event="TNA Impact", opponent="Christopher Daniels & James Storm",
         stip="Team Canada, with Eric Young", title="NWA World Tag Team Championship"),
    dict(result="W", date="2005-09-11", promo="TNA",
         event="Unbreakable", opponent="Jeff Hardy",
         stip="Singles", title=""),
    dict(result="L", date="2010-07-11", promo="TNA", type="tag",
         event="Victory Road", opponent="Motor City Machine Guns",
         stip="Beer Money, with James Storm", title="TNA World Tag Team Championship"),
    dict(result="L", date="2010-08-12", promo="TNA", type="tag",
         event="TNA Impact", opponent="Motor City Machine Guns",
         stip="Best of five series decided", title="TNA World Tag Team Championship"),
    dict(result="W", date="2011-01-09", promo="TNA", type="tag", landmark=True,
         event="Genesis", opponent="Motor City Machine Guns",
         stip="Beer Money regain; reign runs 212 days", title="TNA World Tag Team Championship"),
    dict(result="W", date="2011-09-11", promo="TNA",
         event="No Surrender", opponent="Gunner, then Bully Ray",
         stip="Bound for Glory Series; tiebreaker win over Bully Ray", title=""),
    dict(result="L", date="2011-10-16", promo="TNA", landmark=True,
         event="Bound for Glory", opponent="Kurt Angle",
         stip="Pinned with his arm under the ropes", title="TNA World Heavyweight Championship"),
    dict(result="W", date="2011-11-03", promo="TNA", landmark=True,
         event="TNA Impact", opponent="James Storm",
         stip="Over his Beer Money partner; reign runs 256 days", title="TNA World Heavyweight Championship"),
    dict(result="W", date="2011-11-13", promo="TNA",
         event="Turning Point", opponent="AJ Styles",
         stip="Singles", title=""),
    dict(result="W", date="2012-03-11", promo="TNA",
         event="Victory Road", opponent="AJ Styles",
         stip="Singles", title=""),
    dict(result="L", date="2012-07-08", promo="TNA", landmark=True,
         event="Destination X", opponent="Austin Aries",
         stip="Reign ends at 256 days", title="TNA World Heavyweight Championship"),
    dict(result="L", date="2012-12-09", promo="TNA", type="tag",
         event="Final Resolution", opponent="AJ Styles & Kurt Angle",
         stip="With Austin Aries", title=""),
    dict(result="W", date="2013-01-31", promo="TNA", type="tag",
         event="TNA Impact", opponent="Chavo Guerrero Jr. & Hernandez",
         stip="With Austin Aries; taped January 25", title="TNA World Tag Team Championship"),
    dict(result="L", date="2013-04-11", promo="TNA", type="tag",
         event="TNA Impact", opponent="Chavo Guerrero Jr. & Hernandez",
         stip="Reign ends at 76 days", title="TNA World Tag Team Championship"),
    dict(result="W", date="2014-09-18", promo="TNA", landmark=True,
         event="TNA Impact (taping)", opponent="Bobby Lashley",
         stip="Second world title; aired October 28", title="TNA World Heavyweight Championship"),
    dict(result="L", date="2015-01-07", promo="TNA",
         event="TNA Impact", opponent="Bobby Lashley",
         stip="Reign ends", title="TNA World Heavyweight Championship"),
    dict(result="W", date="2015-09-02", promo="TNA",
         event="TNA Impact", opponent="PJ Black",
         stip="Title change", title="TNA King of the Mountain Championship"),
    dict(result="W", date="2015-10-04", promo="TNA",
         event="Bound for Glory", opponent="Bobby Lashley",
         stip="Title defense", title="TNA King of the Mountain Championship"),
    dict(result="L", date="2016-01-12", promo="TNA",
         event="TNA Impact", opponent="Eric Young",
         stip="Reign ends", title="TNA King of the Mountain Championship"),
    dict(result="W", date="2016-03-08", promo="TNA", type="tag",
         event="TNA Impact", opponent="The Wolves",
         stip="Feast or Fired cash-in, with Storm", title="TNA World Tag Team Championship"),
    # ---- NXT
    dict(result="W", date="2016-12-21", promo="NXT", type="tag",
         event="NXT", opponent="Fatal four-way field",
         stip="No. 1 contender's match", title=""),
    dict(result="W", date="2017-01-28", promo="NXT", landmark=True,
         event="NXT TakeOver: San Antonio", opponent="Shinsuke Nakamura",
         stip="Oldest NXT champion at the time", title="NXT Championship"),
    dict(result="W", date="2017-03-15", promo="NXT",
         event="NXT", opponent="Kassius Ohno",
         stip="Title defense", title="NXT Championship"),
    dict(result="W", date="2017-04-01", promo="NXT",
         event="NXT TakeOver: Orlando", opponent="Shinsuke Nakamura",
         stip="Title defense", title="NXT Championship"),
    dict(result="W", date="2017-05-20", promo="NXT",
         event="NXT TakeOver: Chicago", opponent="Hideo Itami",
         stip="Title defense", title="NXT Championship"),
    dict(result="W", date="2017-07-05", promo="NXT",
         event="NXT", opponent="Roderick Strong",
         stip="Title defense", title="NXT Championship"),
    dict(result="L", date="2017-08-19", promo="NXT", landmark=True,
         event="NXT TakeOver: Brooklyn III", opponent="Drew McIntyre",
         stip="First NXT singles loss", title="NXT Championship"),
    dict(result="W", date="2017-09-09", promo="NXT",
         event="NXT live event, Toronto", opponent="Velveteen Dream",
         stip="NXT farewell", title=""),
    # ---- WWE main roster
    dict(result="W", date="2017-08-22", promo="WWE",
         event="SmackDown", opponent="Aiden English",
         stip="Main roster debut", title=""),
    dict(result="W", date="2017-10-08", promo="WWE",
         event="Hell in a Cell", opponent="Dolph Ziggler",
         stip="Singles", title=""),
    dict(result="L", date="2017-12-17", promo="WWE", type="tag",
         event="Clash of Champions", opponent="Dolph Ziggler, Baron Corbin",
         stip="Triple threat; Ziggler wins", title="WWE United States Championship"),
    dict(result="W", date="2018-01-16", promo="WWE", landmark=True,
         event="SmackDown", opponent="Jinder Mahal",
         stip="Tournament final; first main-roster title, 54 days", title="WWE United States Championship"),
    dict(result="W", date="2018-12-10", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="AOP & Drake Maverick",
         stip="Three-on-two handicap, with Chad Gable", title="Raw Tag Team Championship"),
    dict(result="L", date="2019-02-11", promo="WWE", type="tag",
         event="Raw", opponent="The Revival",
         stip="Reign ends", title="Raw Tag Team Championship"),
    dict(result="W", date="2019-05-20", promo="WWE",
         event="Raw", opponent="Titus O'Neil",
         stip="Second 24/7 champion ever; lost to R-Truth the same night", title="WWE 24/7 Championship"),
    dict(result="W", date="2019-09-15", promo="WWE", type="tag", landmark=True,
         event="Clash of Champions", opponent="Seth Rollins & Braun Strowman",
         stip="With Dolph Ziggler", title="Raw Tag Team Championship"),
    dict(result="L", date="2019-10-14", promo="WWE", type="tag",
         event="Raw", opponent="The Viking Raiders",
         stip="Reign ends at 29 days", title="Raw Tag Team Championship"),
    dict(result="W", date="2021-01-08", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="The Street Profits",
         stip="With Ziggler; reign runs 128 days", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2022-06-25", promo="WWE", landmark=True,
         event="WWE live event", opponent="Omos",
         stip="Last match", title=""),
]
ROWS.sort(key=lambda r: r["date"])

DATA = dict(
    slug="bobby-roode",
    name="Bobby Roode",
    realname="Robert Francis Roode Jr.",
    epithet="The 256-Day Champion",
    hook="Record, Titles & Beer Money",
    art="bobby-roode",

    meta_desc=("Bobby Roode: two TNA World Heavyweight reigns including 256 days in 2011-12, Beer Money with "
               "James Storm, the NXT Championship, and WWE United States, Raw, SmackDown and 24/7 titles. Now a "
               "WWE producer. Sourced record."),
    og_desc=("Team Canada to Beer Money to NXT champion: Bobby Roode's TNA and WWE record, two neck fusions and "
             "the producer job, all sourced."),
    tw_desc="Bobby Roode: two-time TNA World Champion, NXT Champion, and now a WWE producer.",

    debut_label="EST.",
    debut_year="1998",
    height_imp="6&#8242;1&#8243;",
    weight_lb="235",
    vitals_tagline="Beer Money",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="WWE", title="WWE.com", sub="Official site", tag="Watch",
             href="https://www.wwe.com/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Bobby_Roode"),
    ],

    hero_kick="2&times; TNA World Heavyweight Champion &middot; NXT Champion &middot; Beer Money",
    hero_tag="Peterborough, Ontario &middot; billed from Toronto &middot; <em>TNA &middot; NXT &middot; WWE "
             "&middot; 1998&ndash;2022</em>",
    now_label="NOW",
    now_bold="Retired, WWE producer",
    now_tail=(" &middot; last match June 25, 2022; producer since August 2023, still one per Fightful on "
              "September 26, 2026"),
    hstats=[
        dict(value="2",   x=True,  label="World Title Reigns"),
        dict(value="256", x=False, label="Day TNA Title Reign"),
        dict(value="6",   x=True,  label="TNA Tag Title Reigns"),
        dict(value="1998", x=False, label="Pro Debut"),
    ],
    ghost_link="From Team Canada to the producer's chair",
    vlabel="Est. 1998 &middot; Peterborough, Ontario",
    mono="BR",

    correction=3,
    overview=[
        "<b>Bobby Roode</b> was born Robert Francis Roode Jr. on May 11, 1976 in Peterborough, Ontario. "
        "Scott D'Amore, Shane Sewell and Sean Morley trained him, and he debuted in June 1998 as \"Total\" Lee "
        "Awesome. Through 2004 he worked WWF and WWE dark matches and B-shows. D'Amore brought him to TNA in "
        "May 2004 as part of Team Canada, and on October 12, 2004 he and Eric Young won the NWA World Tag Team "
        "Championship.",

        "In 2008 he and James Storm became Beer Money, Inc., and the team won the TNA tag titles at Hard "
        "Justice that year. Their 2010 and 2011 series with the Motor City Machine Guns ended with Beer Money "
        "winning the belts back at Genesis on January 9, 2011. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">256</span>'
        '<span class="pull-cap">days as TNA World Heavyweight Champion, November 3, 2011 to July 8, 2012</span></span>'
        "After winning the 2011 Bound for Glory Series and losing to Kurt Angle at Bound for Glory, he took the "
        "TNA World Heavyweight Championship from Storm, his own partner, on November 3, 2011. Austin Aries ended "
        "the reign at Destination X after 256 days. He won the title again from Bobby Lashley in September 2014.",

        "He was in NXT by December 2016, when he won a No. 1 contender's four-way. On January 28, 2017 he beat Shinsuke Nakamura at TakeOver: San Antonio for the "
        "NXT Championship, then the oldest man to win it, and held it until Drew McIntyre beat him at TakeOver: "
        "Brooklyn III on August 19. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4</span>'
        '<span class="pull-cap">main-roster WWE titles: United States, Raw Tag, SmackDown Tag and 24/7</span></span>'
        "On the main roster he won the United States Championship on January 16, 2018, the Raw Tag Team "
        "Championship with Chad Gable and later with Dolph Ziggler, and the SmackDown Tag Team Championship with "
        "Ziggler in 2021.",

        "Some things this page does not claim. Wikipedia's lead calls him a six-time TNA tag champion, but its "
        "own reign list does not number cleanly, so the six is printed as the lead's figure. His entrance theme "
        "credit was not in the opened source, so this page has no theme band.",

        "As of November 30, 2026 Roode is retired from the ring and works as a WWE producer. His last match was "
        "a loss to Omos at a live event on June 25, 2022, followed by neck fusions reported in September 2022 and "
        "May 2023. He moved to producing in August 2023. Fightful reported on September 26, 2026 that he is still "
        "a producer, and on October 28 Michael Hayes said Triple H had asked him to groom Roode as his successor.",
    ],

    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["TNA", "NXT", "WWE"],
        promo_labels={"TNA": "TNA", "NXT": "NXT", "WWE": "WWE Raw &amp; SmackDown"},
        stats=[
            ("2&times;", "TNA World"),
            ("1&times;", "NXT Championship"),
            ("1&times;", "United States"),
            ("2&times;", "Raw tag titles"),
            ("1&times;", "SmackDown tag"),
            ("1&times;", "King of the Mountain"),
        ],
        lead=("Documented bouts and title changes from 2004 to 2022, a highlight set and not a career count. No "
              "career win&ndash;loss total is published because none was verified. Filter by promotion or "
              "match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    titles=dict(
        stats=[
            ("2&times;", "TNA World Heavyweight"),
            ("256",      "Day first reign"),
            ("1&times;", "NXT Championship"),
            ("6&times;", "TNA World Tag Team"),
        ],
        lead=("Counts follow Wikipedia. The TNA tag figure is the article's lead count; its reign list does not "
              "number cleanly."),
        rows=[
            dict(ic="W", name="TNA World Heavyweight Championship", count="2",
                 sub="Nov 3, 2011 from James Storm, lost to Austin Aries Jul 8, 2012, <b>256 days</b> &middot; "
                     "Sep 18, 2014 taping from Bobby Lashley, lost to him Jan 7, 2015"),
            dict(ic="T", name="TNA World Tag Team Championship", count="6",
                 sub="With James Storm as Beer Money, from 2008 to 2016, including Jan 9, 2011 from MCMG &middot; "
                     "with Austin Aries, Jan 31, 2013 from Chavo Guerrero Jr. and Hernandez, 76 days"),
            dict(ic="NW", name="NWA World Tag Team Championship", count="1",
                 sub="With Eric Young, Oct 12, 2004 from Daniels and Storm &middot; lost to 3Live Kru at Victory Road 2004"),
            dict(ic="KM", name="TNA King of the Mountain Championship", count="1",
                 sub="Sep 2, 2015 from PJ Black &middot; lost to Eric Young Jan 12, 2016"),
            dict(ic="NX", name="NXT Championship", count="1",
                 sub="Jan 28, 2017 from Shinsuke Nakamura at TakeOver: San Antonio &middot; lost to Drew "
                     "McIntyre Aug 19, 2017"),
            dict(ic="US", name="WWE United States Championship", count="1",
                 sub="Jan 16, 2018, tournament final over Jinder Mahal &middot; 54 days, lost to Randy Orton at "
                     "Fastlane"),
            dict(ic="RW", name="Raw Tag Team Championship", count="2",
                 sub="Dec 10, 2018 with Chad Gable &middot; Sep 15, 2019 with Dolph Ziggler, 29 days"),
            dict(ic="SD", name="SmackDown Tag Team Championship", count="1",
                 sub="Jan 8, 2021 with Ziggler from the Street Profits &middot; lost to the Mysterios, 128 days"),
            dict(ic="24", name="WWE 24/7 Championship", count="1",
                 sub="May 20, 2019 from Titus O'Neil &middot; lost to R-Truth the same night"),
            dict(ic="BG", name="Bound for Glory Series", count="2011",
                 sub="Won the tiebreaker over Bully Ray at No Surrender"),
        ],
    ),

    slot5=dict(
        id="factions",
        lead="A tag wrestler for most of his TNA run, and twice a WWE tag champion.",
        cards=[
            dict(era="TNA &middot; 2004&ndash;2006",
                 name="Team Canada",
                 members="Bobby Roode, Eric Young, A-1 and others",
                 desc="NWA tag champions in 2004; disbanded July 13, 2006."),
            dict(era="TNA &middot; 2008&ndash;2016",
                 name="Beer Money, Inc.",
                 members="Bobby Roode, James Storm",
                 desc="Several TNA tag title reigns, including the 2011 win back from the Motor City Machine Guns."),
            dict(era="TNA &middot; 2010&ndash;2011",
                 name="Fourtune",
                 members="Ric Flair, AJ Styles, Kazarian, Roode, Storm and others",
                 desc="Ric Flair's stable; Roode submitted Flair at Lockdown 2011."),
            dict(era="WWE &middot; 2018&ndash;2019",
                 name="Roode and Gable",
                 members="Bobby Roode, Chad Gable",
                 desc="Raw Tag Team Champions from December 10, 2018 to February 11, 2019."),
            dict(era="WWE &middot; 2019&ndash;2022",
                 name="Roode and Ziggler",
                 members="Robert Roode, Dolph Ziggler",
                 desc="Raw tag champions in 2019 and SmackDown tag champions in 2021."),
        ],
    ),

    personas=dict(
        lead="Four looks, from rookie to suit.",
        cards=[
            dict(mono="LA", era="Independents &middot; 1998", name="Lee Awesome",
                 desc="His debut name, against Pete Rock in June 1998."),
            dict(mono="TC", era="TNA &middot; 2004&ndash;2006", name="Team Canada's Bobby Roode",
                 desc="Part of TNA's Team Canada unit from 2004 to 2006."),
            dict(mono="$", era="TNA &middot; 2006&ndash;2016", name="The Wall Street businessman",
                 desc="Introduced at Bound for Glory 2006 with Traci Brooks as his manager."),
            dict(mono="NX", era="NXT &middot; 2017", name="The NXT champion",
                 desc="The oldest NXT champion at the time of his win."),
            dict(mono="RR", era="WWE &middot; 2019&ndash;2022", name="Robert Roode",
                 desc="The formal name from April 22, 2019, beside Dolph Ziggler."),
        ],
    ),

    career=dict(
        lead="Twenty-four years from debut to producer.",
        rows=[
            dict(year="1998", title="Debut", desc="June 19, as Lee Awesome."),
            dict(year="2004", title="Team Canada", desc="Signs with TNA in May; NWA tag titles with Eric Young October 12."),
            dict(year="2006", title="Singles", desc="Team Canada ends; Wall Street gimmick at Bound for Glory."),
            dict(year="2008", title="Beer Money", desc="Teams with James Storm; tag titles at Hard Justice."),
            dict(year="2010", title="Machine Guns", desc="Lose the titles to MCMG July 11 and the best of five August 12."),
            dict(year="2011", title="World champion", desc="Win the tag titles back January 9; wins the BFG Series; beats Storm for the world title November 3."),
            dict(year="2012", title="256 days", desc="Loses to Austin Aries at Destination X July 8."),
            dict(year="2013", title="With Aries", desc="Tag champions January 31 to April 11."),
            dict(year="2014", title="Second reign", desc="Beats Lashley at the September 18 tapings."),
            dict(year="2015", title="King of the Mountain", desc="Loses to Lashley January 7; KOTM champion September 2."),
            dict(year="2016", title="Last TNA gold", desc="Beer Money tag titles March 8; in NXT by December 21, winning a No. 1 contender's four-way."),
            dict(year="2017", title="NXT champion", desc="Beats Nakamura January 28; loses to McIntyre August 19; SmackDown August 22."),
            dict(year="2018", title="United States champion", desc="Wins the tournament January 16; Raw tag titles with Gable December 10."),
            dict(year="2019", title="Ziggler", desc="24/7 title May 20; Raw tag titles September 15."),
            dict(year="2021", title="SmackDown tag", desc="Beat the Street Profits January 8."),
            dict(year="2022", title="Last match", desc="Loses to Omos June 25; neck fusion reported September 29."),
            dict(year="2023", title="Producer", desc="Second fusion in May; WWE producer from August."),
            dict(year="2026", title="Successor talk", desc="Still a producer in September; Hayes says Triple H wants Roode groomed for his role."),
        ],
    ),

    rivalries=dict(
        lead="Partners and champions on the other side.",
        cards=[
            dict(name="James Storm",
                 desc="His Beer Money partner, and the man he beat for the TNA World Heavyweight Championship on "
                      "November 3, 2011."),
            dict(name="Austin Aries",
                 desc="Ended the 256-day reign at Destination X on July 8, 2012, then became his tag partner and "
                      "won the tag titles with him in 2013."),
            dict(name="Motor City Machine Guns",
                 desc="Took the TNA tag titles from Beer Money at Victory Road 2010. Beer Money won them back at "
                      "Genesis 2011."),
            dict(name="Bobby Lashley",
                 desc="Roode took the world title from him in September 2014 and lost it back on January 7, 2015."),
            dict(name="Shinsuke Nakamura",
                 desc="Beat him for the NXT Championship at TakeOver: San Antonio and again at TakeOver: Orlando."),
            dict(name="Drew McIntyre",
                 desc="Ended the NXT title reign at TakeOver: Brooklyn III, Roode's first NXT singles loss."),
        ],
    ),

    media=dict(
        h2="Outside the Ring",
        lead="Off-camera facts the sources support.",
        rows=[
            dict(when="Youth", title="Peterborough Petes", kind="Hockey",
                 desc="Stick boy for the OHL team in his hometown."),
            dict(when="1998&ndash;2004", title="WWF and WWE B-shows", kind="TV",
                 desc="Appearances on Jakked/Metal, Heat and Velocity before TNA."),
            dict(when="2018", title="Mixed Match Challenge", kind="TV",
                 desc="The Robe Warriors, with Charlotte Flair."),
            dict(when="2024", title="Insight with Chris Van Vliet", kind="Podcast",
                 desc="Said on February 22 he would not wrestle again despite medical clearance."),
            dict(when="2023&ndash;", title="WWE producer", kind="Career",
                 desc="Producing matches since August 2023."),
        ],
    ),

    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("256", "Day TNA title reign"),
            ("2", "World title reigns"),
            ("2011", "BFG Series winner"),
        ],
        rows=[
            dict(name="A 256-day TNA World Heavyweight reign",
                 sub="November 3, 2011 to July 8, 2012; Wikipedia calls it the second longest in the title's history."),
            dict(name="Oldest NXT champion at the time",
                 sub="Won the title at 40 on January 28, 2017."),
            dict(name="Second WWE 24/7 Champion",
                 sub="May 20, 2019."),
            dict(name="Tag champion in TNA, NWA and WWE",
                 sub="With Eric Young, James Storm, Austin Aries, Chad Gable and Dolph Ziggler."),
            dict(name="2011 Bound for Glory Series",
                 sub="Won the tiebreaker over Bully Ray."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    reference=[
        dict(k="Wikipedia", v="Bobby Roode", href="https://en.wikipedia.org/wiki/Bobby_Roode"),
        dict(k="Fightful", v="Roode still a WWE producer, Sep 26, 2026", href="https://www.fightful.com/?p=330601"),
        dict(k="Wrestling Inc.", v="Hayes on grooming Roode, Oct 28, 2026", href="https://www.wrestlinginc.com/2300498/wwe-nxt-michael-ps-hayes-bobby-roode-former-champ-training-replacement/"),
        dict(k="WWE.com", v="Roode and Gable win the Raw tag titles", href="https://www.wwe.com/shows/raw/2018-12-10/article/bobby-roode-chad-gable-aop-drake-maverick-results"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/bobby-roode.md"),
    ],

    faq=[
        dict(q="What is Bobby Roode's real name?",
             a="Robert Francis Roode Jr. He was born on May 11, 1976 in Peterborough, Ontario.",
             q_ld="What is Bobby Roode's real name?",
             a_ld="Bobby Roode's real name is Robert Francis Roode Jr. He was born on May 11, 1976 in "
                  "Peterborough, Ontario, Canada."),
        dict(q="How many times was Bobby Roode TNA World Heavyweight Champion?",
             a="Twice. The first reign, from November 3, 2011 to July 8, 2012, lasted 256 days. The second began "
               "with a win over Bobby Lashley in September 2014.",
             q_ld="How long was Bobby Roode's TNA World Heavyweight Championship reign?",
             a_ld="Bobby Roode's first TNA World Heavyweight Championship reign lasted 256 days, from November 3, "
                  "2011 to July 8, 2012. He held the title a second time from 2014 to 2015."),
        dict(q="Who was Bobby Roode's partner in Beer Money?",
             a="James Storm. They formed Beer Money, Inc. in 2008 and won the TNA tag titles several times.",
             q_ld="Who were Beer Money in TNA?",
             a_ld="Beer Money, Inc. was the TNA tag team of Bobby Roode and James Storm, formed in 2008."),
        dict(q="When did Bobby Roode win the NXT Championship?",
             a="January 28, 2017, from Shinsuke Nakamura at TakeOver: San Antonio. Drew McIntyre beat him for it "
               "on August 19, 2017.",
             q_ld="When did Bobby Roode win the NXT Championship?",
             a_ld="Bobby Roode won the NXT Championship from Shinsuke Nakamura at NXT TakeOver: San Antonio on "
                  "January 28, 2017 and lost it to Drew McIntyre on August 19, 2017."),
        dict(q="What titles did Bobby Roode win on WWE's main roster?",
             a="The United States Championship, the Raw Tag Team Championship twice, the SmackDown Tag Team "
               "Championship and the 24/7 Championship.",
             q_ld="What championships did Bobby Roode win in WWE?",
             a_ld="On WWE's main roster Bobby Roode won the United States Championship in 2018, the Raw Tag Team "
                  "Championship with Chad Gable and with Dolph Ziggler, the SmackDown Tag Team Championship with "
                  "Ziggler in 2021, and the 24/7 Championship in 2019."),
        dict(q="Why did Bobby Roode stop wrestling?",
             a="Neck injuries. He had a C5-C6 fusion reported in September 2022 and a C4-C5 fusion in May 2023. "
               "His last match was June 25, 2022.",
             q_ld="Why did Bobby Roode retire?",
             a_ld="Bobby Roode stopped wrestling after neck fusion surgeries reported in September 2022 and May "
                  "2023. In February 2024 he said he would not return to the ring."),
        dict(q="Who did Bobby Roode wrestle in his last match?",
             a="Omos, at a WWE live event on June 25, 2022. Omos won.",
             q_ld="What was Bobby Roode's last match?",
             a_ld="Bobby Roode's last match was a loss to Omos at a WWE live event on June 25, 2022."),
        dict(q="What does Bobby Roode do now?",
             a="He is a WWE producer. Fightful confirmed it on September 26, 2026, and Michael Hayes said in "
               "October that Triple H wants Roode groomed as his successor.",
             q_ld="Is Bobby Roode still with WWE?",
             a_ld="Yes. As of November 2026 Bobby Roode works for WWE as a match producer, a role he has held "
                  "since August 2023."),
    ],

    tape=[
        dict(label="Real name", value="Robert Francis Roode Jr."),
        dict(label="Born", value="May 11, 1976", sub="Peterborough, Ontario &middot; age 50"),
        dict(label="Billed from", value="Toronto, Ontario"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed"),
        dict(label="Weight", value="235 lb", sub="107 kg, as billed"),
        dict(label="Trained by", value="Scott D'Amore &middot; Shane Sewell", sub="and Sean Morley"),
        dict(label="Debut", value="June 19, 1998", sub="as Lee Awesome"),
        dict(label="Last match", value="June 25, 2022", sub="L to Omos, WWE live event"),
        dict(label="Tag partners", value="James Storm &middot; Dolph Ziggler", sub="also Eric Young, Aries, Gable"),
        dict(label="Also known as", value="Robert Roode &middot; Lee Awesome"),
    ],

    born_iso="1976-05-11",
    bornplace="Peterborough, Ontario, Canada",
    nationality="Canada",
    height_cm=185,
    weight_kg=107,
    ld=dict(
        alternateName=["Robert Roode", "Robert Francis Roode Jr.", "Lee Awesome", "Bobby Rude"],
        award=["TNA World Heavyweight Championship (2 reigns)",
               "TNA World Tag Team Championship (6 reigns per Wikipedia)",
               "NWA World Tag Team Championship (1 reign, with Eric Young)",
               "TNA King of the Mountain Championship (1 reign)",
               "NXT Championship (1 reign, 2017)",
               "WWE United States Championship (1 reign, 2018)",
               "WWE Raw Tag Team Championship (2 reigns)",
               "WWE SmackDown Tag Team Championship (1 reign)",
               "WWE 24/7 Championship (1 reign)",
               "TNA Bound for Glory Series (2011)"],
        knowsAbout=["Professional wrestling", "TNA Wrestling", "WWE", "Tag team wrestling", "Match production"],
        description="Bobby Roode is a Canadian retired professional wrestler and WWE producer. He was a two-time "
                    "TNA World Heavyweight Champion, including a 256-day reign in 2011 and 2012, half of Beer "
                    "Money with James Storm, NXT Champion in 2017, and a United States, Raw Tag Team, SmackDown "
                    "Tag Team and 24/7 Champion in WWE.",
        sameAs=["https://en.wikipedia.org/wiki/Bobby_Roode"],
    ),
)
