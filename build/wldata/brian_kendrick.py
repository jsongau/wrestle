# -*- coding: utf-8 -*-
"""Brian Kendrick - dossier data.

Compiled November 30, 2026, FROM data/brian-kendrick.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest. Researched
together with Paul London (build/wldata/paul_london.py); the shared tag rows
are copied from that module unchanged.

Status was searched, not recalled: Fightful's free agent list (modified
November 17, 2026) includes Kendrick. Oceania Pro Wrestling announced him for
WrestleWave 2 in Torquay, Australia on September 27, 2026; no result was found.
No opened source says whether he still produces or coaches for WWE in 2026.

Sections and deliberate omissions:
  * No Signature section: no star rating was opened for a Kendrick match.
  * No walk-out theme band: no entrance-theme credit was verified.
  * Height and weight are billed figures (flagged in the .md).
  * The 2022 AEW cancellation is career-defining (it ended the AEW run before
    it started), so it gets one plain sourced sentence in the overview and
    nothing more.
  * The No Surrender 2011 X Division loss is a row with no named winner: the
    opened text does not name one.
  * Roadblock 2016 and the 2019 Gulak qualifier are text only: no date opened.
  * No career win-loss total. record.total is the honest row count.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    dict(result="D", date="1999-10-08", promo="IND", landmark=True,
         event="Debut", opponent="Daniel Bryan", stip="As American Dragon; 10-minute time-limit draw", title=""),
    # ---- WWE with Paul London (same rows as paul_london.py)
    dict(result="L", date="2006-02-10", promo="WWE", type="tag",
         event="SmackDown", opponent="MNM", stip="With London; non-title", title=""),
    dict(result="W", date="2006-04-07", promo="WWE", type="tag",
         event="SmackDown", opponent="MNM", stip="With London; non-title", title=""),
    dict(result="W", date="2006-05-21", promo="WWE", type="tag", landmark=True,
         event="Judgment Day", opponent="MNM",
         stip="With London; the long reign begins", title="WWE Tag Team Championship"),
    dict(result="L", date="2006-12-08", promo="WWE", type="tag",
         event="SmackDown", opponent="William Regal & Dave Taylor", stip="Non-title", title=""),
    dict(result="W", date="2006-12-17", promo="WWE", type="tag", landmark=True,
         event="Armageddon", opponent="The Hardy Boyz, MNM, William Regal & Dave Taylor",
         stip="Four-way ladder match", title="WWE Tag Team Championship"),
    dict(result="W", date="2007-01-12", promo="WWE", type="tag",
         event="SmackDown", opponent="William Regal & Dave Taylor",
         stip="Title defense (reference date)", title="WWE Tag Team Championship"),
    dict(result="W", date="2007-02-18", promo="WWE", type="tag",
         event="No Way Out", opponent="Deuce 'n Domino",
         stip="Title defense (reference date)", title="WWE Tag Team Championship"),
    dict(result="L", date="2007-04-20", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Deuce 'n Domino",
         stip="Milan, Italy; reign ends at 333 days per WWE.com", title="WWE Tag Team Championship"),
    dict(result="W", date="2007-06-18", promo="WWE", type="tag",
         event="Raw", opponent="The World's Greatest Tag Team",
         stip="Raw debut; Sliced Bread #2 on Charlie Haas", title=""),
    dict(result="L", date="2007-07-23", promo="WWE", type="tag",
         event="Raw", opponent="The World's Greatest Tag Team", stip="Tag", title=""),
    dict(result="W", date="2007-09-03", promo="WWE", type="tag",
         event="Raw", opponent="The World's Greatest Tag Team",
         stip="No. 1 contenders; Columbus, Ohio", title=""),
    dict(result="W", date="2007-09-05", promo="WWE", type="tag", landmark=True,
         event="WWE house show", opponent="Lance Cade & Trevor Murdoch",
         stip="South Africa", title="World Tag Team Championship"),
    dict(result="L", date="2007-09-08", promo="WWE", type="tag",
         event="WWE house show", opponent="Lance Cade & Trevor Murdoch",
         stip="Three days later", title="World Tag Team Championship"),
    dict(result="L", date="2008-02-04", promo="WWE", type="tag",
         event="Raw", opponent="Carlito & Santino Marella", stip="London's return from a foot injury", title=""),
    dict(result="W", date="2008-03-31", promo="WWE", type="tag",
         event="Raw", opponent="Cody Rhodes & Hardcore Holly", stip="Tag", title=""),
    dict(result="L", date="2008-05-26", promo="WWE", type="tag",
         event="Raw", opponent="Hardcore Holly & Cody Rhodes",
         stip="Title match", title="World Tag Team Championship"),
    # ---- independents with London
    dict(result="W", date="2010-01-30", promo="IND", type="tag",
         event="PWG WrestleReunion 4", opponent="Generation Me",
         stip="With London; non-title", title=""),
    dict(result="W", date="2012-10-06", promo="IND", type="tag",
         event="House of Hardcore", opponent="The Young Bucks",
         stip="With London; the promotion's first show", title=""),
    dict(result="W", date="2014-10-05", promo="IND", type="tag", landmark=True,
         event="ICW Helter Skelter", opponent="The New Age Kliq",
         stip="With London (date flagged in the .md)", title="ICW Tag Team Championship"),
    dict(result="L", date="2014-11-02", promo="IND", type="tag",
         event="ICW", opponent="Polo Promotions",
         stip="With London; Glasgow", title="ICW Tag Team Championship"),
    # ---- NJPW and TNA
    dict(result="W", date="2011-06-18", promo="NJPW", type="tag",
         event="Dominion 6.18", opponent="Team with Kushida",
         stip="With Gedo and Jado; NJPW debut; Sliced Bread #2 on Kushida", title=""),
    dict(result="W", date="2011-07-10", promo="TNA", landmark=True,
         event="Destination X", opponent="Abyss", stip="Singles", title="TNA X Division Championship"),
    dict(result="W", date="2011-07-21", promo="TNA",
         event="TNA Impact", opponent="Alex Shelley", stip="Title defense", title="TNA X Division Championship"),
    dict(result="L", date="2011-09-11", promo="TNA", type="tag",
         event="No Surrender", opponent="Three-way field (winner not named in the source)",
         stip="Three-way; reign ends", title="TNA X Division Championship"),
    # ---- WWE 2016-2020
    dict(result="L", date="2016-08-26", promo="WWE", landmark=True,
         event="Cruiserweight Classic", opponent="Kota Ibushi", stip="Quarterfinal", title=""),
    dict(result="W", date="2016-10-30", promo="WWE", landmark=True,
         event="Hell in a Cell", opponent="TJ Perkins",
         stip="After faking an injury", title="WWE Cruiserweight Championship"),
    dict(result="W", date="2016-11-20", promo="WWE",
         event="Survivor Series", opponent="Kalisto",
         stip="By disqualification; title retained (date flagged in the .md)", title="WWE Cruiserweight Championship"),
    dict(result="L", date="2016-11-29", promo="WWE", landmark=True,
         event="205 Live", opponent="Rich Swann",
         stip="The first 205 Live; reign ends at 30 days", title="WWE Cruiserweight Championship"),
    dict(result="W", date="2020-10-30", promo="WWE", type="tag", landmark=True,
         event="205 Live", opponent="Ever-Rise",
         stip="With Mansoor; planned as his semi-retirement match", title=""),
    dict(result="L", date="2023-10-27", promo="IND", type="tag",
         event="Lucha VaVoom", opponent="Ronda Rousey & Marina Shafir",
         stip="With Taya Valkyrie; Los Angeles", title=""),
]
ROWS.sort(key=lambda r: r["date"])

DATA = dict(
    slug="brian-kendrick",
    name="Brian Kendrick",
    realname="Brian David Kendrick",
    epithet="The Man With The Plan",
    hook="Record, Titles & the London Team",
    art="brian-kendrick",

    meta_desc=("Brian Kendrick: WWE Tag Team Champion with Paul London for 333 days in 2006 and 2007, "
               "2016 WWE Cruiserweight Champion, 2011 TNA X Division Champion, Performance Center trainer "
               "and producer. Sourced record."),
    og_desc=("Spanky, The Brian Kendrick, Cruiserweight Champion and trainer: the long 2006 to 2007 tag "
             "reign with Paul London and a sourced record."),
    tw_desc="Brian Kendrick: half of the 2006 to 2007 WWE Tag Team Champions and the 2016 Cruiserweight Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1999",
    vitals_tagline="Cruiserweight",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="OPW", title="Oceania Pro Wrestling", sub="WrestleWave 2, 2026", tag="Watch",
             href="https://www.oceaniaprowrestling.com/news/briankendrick"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Brian_Kendrick"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="WWE Tag Team Champion &middot; World Tag Team Champion &middot; Cruiserweight Champion 2016 &middot; X Division Champion",
    hero_tag="Fairfax, Virginia &middot; <em>WWE &middot; ROH &middot; Zero1 &middot; TNA &middot; NJPW &middot; "
             "1999&ndash;present</em>",
    now_label="NOW",
    now_bold="Free agent",
    now_tail=(" &middot; on Fightful's free agent list as of November 17, 2026; booked for Oceania Pro "
              "Wrestling in Australia on September 27, 2026"),
    hstats=[
        dict(value="333",  x=False, label="Days, London Reign"),
        dict(value="1",    x=True,  label="Cruiserweight Reign"),
        dict(value="1",    x=True,  label="X Division Reign"),
        dict(value="1999", x=False, label="Pro Debut"),
    ],
    ghost_link="One long tag reign, two singles titles, a coaching career",
    vlabel="Est. 1999 &middot; Fairfax, Virginia",
    mono="BK",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Brian Kendrick</b> was born Brian David Kendrick on May 29, 1979 in Fairfax, Virginia. He "
        "trained at the Texas Wrestling Academy and at Shawn Michaels' school. His first match, on "
        "October 8, 1999, was a 10-minute draw with Daniel Bryan, then wrestling as American Dragon. He "
        "won a contract on Ring of Honor's first show on February 23, 2002 and became Zero1's first "
        "International Junior Heavyweight Champion that June.",

        "WWE used him as Spanky from January 2003 to January 2004. He came back on August 22, 2005 and "
        "re-formed his team with Paul London. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">333</span>'
        '<span class="pull-cap">Days as WWE Tag Team Champions with Paul London, per WWE.com</span></span>'
        "They beat MNM at Judgment Day on May 21, 2006 and held the WWE Tag Team Championship until "
        "Deuce 'n Domino won it on April 20, 2007. It was the longest reign in the title's history "
        "until The New Day passed it in 2016. In September 2007 they held the World Tag Team "
        "Championship for three days.",

        "As The Brian Kendrick, with Ezekiel Jackson as his bodyguard, he returned on July 18, 2008. "
        "WWE released him on July 30, 2009. In TNA he took the X Division Championship from Abyss at "
        "Destination X on July 10, 2011. He began training wrestlers for WWE in 2014, reached the "
        "Cruiserweight Classic quarterfinal in 2016, and beat TJ Perkins for the Cruiserweight "
        "Championship at Hell in a Cell on October 30, 2016. Rich Swann took it 30 days later.",

        "Some things this page does not claim. The tag reign length differs by source: WWE.com says "
        "333 days, Wikipedia 331, the calendar 334. The page uses WWE.com. No source opened here says "
        "who won the X Division title from him at No Surrender 2011, or whether he still works for WWE "
        "in 2026.",

        "After a match on October 30, 2020 he semi-retired and became a producer and NXT coach. WWE "
        "granted his release on February 1, 2022, and AEW pulled him from a scheduled Dynamite match "
        "with Jon Moxley the next day after a video of past antisemitic comments spread; he apologized. "
        "He produced matches for WWE again from November 2022. As of November 30, 2026 he is on "
        "Fightful's free agent list.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE", "TNA", "NJPW", "IND"],
        promo_labels={"WWE": "WWE", "TNA": "TNA", "NJPW": "New Japan",
                      "IND": "PWG, ICW &amp; indies"},
        stats=[
            ("1&times;", "WWE tag title"),
            ("1&times;", "World tag title"),
            ("1&times;", "Cruiserweight"),
            ("1&times;", "X Division"),
            ("333", "Days, 2006&ndash;07"),
            ("1999", "Debut"),
        ],
        lead=("Documented bouts and title changes from 1999 to 2023, a highlight set and not a career "
              "count. Tag rows with Paul London match his page. No career win&ndash;loss total is "
              "published because none was verified. Filter by promotion or match type, tap a column "
              "header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "WWE Tag Team"),
            ("1&times;", "WWE Cruiserweight"),
            ("1&times;", "TNA X Division"),
            ("2007",     "PWI Tag Team of the Year"),
        ],
        lead="Counts follow Wikipedia's title lists. Early regional belts are grouped at the bottom.",
        rows=[
            dict(ic="T", name="WWE Tag Team Championship", count="1",
                 sub="With Paul London, May 21, 2006 from MNM &middot; lost Apr 20, 2007, 333 days per WWE.com"),
            dict(ic="WT", name="World Tag Team Championship", count="1",
                 sub="With London, Sep 5, 2007 in South Africa from Cade and Murdoch &middot; lost Sep 8"),
            dict(ic="CW", name="WWE Cruiserweight Championship", count="1",
                 sub="Oct 30, 2016 at Hell in a Cell from TJ Perkins &middot; lost to Rich Swann Nov 29, 2016, 30 days"),
            dict(ic="X", name="TNA X Division Championship", count="1",
                 sub="Jul 10, 2011 at Destination X from Abyss &middot; lost Sep 11, 2011 at No Surrender"),
            dict(ic="IC", name="ICW Tag Team Championship", count="1",
                 sub="With London, October 2014 &middot; lost to Polo Promotions Nov 2, 2014"),
            dict(ic="Z1", name="Zero1 International Junior Heavyweight", count="1st",
                 sub="First champion, Jun 29, 2002 &middot; dropped to Low Ki"),
            dict(ic="NW", name="NWA International Lightweight Tag Team", count="2",
                 sub="With Low Ki, Feb 19, 2004 &middot; with Kaz Hayashi, Sep 19, 2004"),
            dict(ic="RG", name="Early regional titles", count="5+",
                 sub="MCW Southern Light Heavyweight (3), MCW Southern Tag with American Dragon, Zero-One "
                     "US Openweight, FIP Tag Team with Sal Rinauro"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Best known as half of a team with '
              '<a class="opp-link" href="/wrestlers/paul-london/">Paul London</a>. They trained at the same '
              'Texas academy and first teamed on Velocity in 2003.'),
        cards=[
            dict(era="2003&ndash;2014",
                 name="London and Kendrick",
                 members="Brian Kendrick, Paul London",
                 desc="The Hooligans on the independents. WWE Tag Team Champions from May 21, 2006 to April "
                      "20, 2007; World Tag Team Champions in September 2007; ICW champions in 2014."),
            dict(era="WWE &middot; 2008&ndash;2009",
                 name="Kendrick and Ezekiel Jackson",
                 members="The Brian Kendrick, Ezekiel Jackson",
                 desc="Jackson was his bodyguard when he returned as a heel on July 18, 2008."),
            dict(era="NJPW &middot; 2012&ndash;2013",
                 name="Chaos",
                 members="Associate member",
                 desc="Toured with the group after debuting alongside Gedo and Jado on June 18, 2011."),
            dict(era="Early 2000s",
                 name="American Dragon",
                 members="Brian Kendrick, Daniel Bryan",
                 desc="Debut opponents in 1999; MCW Southern Tag Team Champions on December 1, 2000."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names in WWE, one style.",
        cards=[
            dict(mono="SP", era="WWE &middot; 2003&ndash;2004", name="Spanky",
                 desc="A nickname from staying awake on long drives. Leonardo Spanky in Zero1."),
            dict(mono="BK", era="1999&ndash;present", name="Brian Kendrick",
                 desc="The tag champion with London, the X Division Champion and the 2016 Cruiserweight Champion."),
            dict(mono="TBK", era="WWE &middot; 2008&ndash;2009", name="The Brian Kendrick",
                 desc="A heel run with Ezekiel Jackson at his side."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A cruiserweight who became the coach behind other people's matches.",
        rows=[
            dict(year="1999", title="Debut", desc="Draw with American Dragon October 8."),
            dict(year="2002", title="ROH and Zero1", desc="Wins a contract on ROH's first show February 23; first Zero1 junior champion June 29."),
            dict(year="2003", title="Spanky", desc="WWE Velocity debut January 11; SmackDown contract March 20."),
            dict(year="2005", title="Back in WWE", desc="Returns August 22; re-forms the team with London in September."),
            dict(year="2006", title="Tag champions", desc="Beat MNM at Judgment Day May 21; win the Armageddon ladder match."),
            dict(year="2007", title="Raw", desc="Lose the titles April 20; drafted to Raw June 17; World Tag Team Champions September 5 to 8."),
            dict(year="2008", title="The Brian Kendrick", desc="Drafted to SmackDown in June; returns as a heel July 18."),
            dict(year="2009", title="Released", desc="WWE releases him July 30; signs with Dragon Gate USA August 6."),
            dict(year="2011", title="X Division Champion", desc="NJPW debut June 18; beats Abyss July 10; loses the title September 11."),
            dict(year="2014", title="Trainer", desc="Begins working with WWE as a trainer; ICW tag champion with London."),
            dict(year="2016", title="Cruiserweight Champion", desc="Classic quarterfinal August 26; beats TJ Perkins October 30; loses to Rich Swann November 29."),
            dict(year="2020", title="Last WWE match", desc="Beats Ever-Rise with Mansoor October 30."),
            dict(year="2021", title="Producer", desc="Semi-retirement video March 31; later resigns as an NXT coach."),
            dict(year="2022", title="Release and return", desc="WWE release February 1; AEW pulls him February 2; produces at Survivor Series in November."),
            dict(year="2023", title="Backlash", desc="Produces Bad Bunny's match May 6; tags at Lucha VaVoom October 27."),
            dict(year="2026", title="Free agent", desc="Booked in Australia September 27; on Fightful's free agent list in November."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents that shaped the record.",
        cards=[
            dict(name="MNM",
                 desc="Lost the WWE Tag Team Championship to London and Kendrick at Judgment Day on May 21, 2006."),
            dict(name="Deuce 'n Domino",
                 desc="Ended the long reign on April 20, 2007 in Milan."),
            dict(name="Charlie Haas",
                 desc="With Shelton Benjamin as The World's Greatest Tag Team, faced London and Kendrick three "
                      "times on Raw in 2007."),
            dict(name="Abyss",
                 desc="Lost the TNA X Division Championship to Kendrick at Destination X on July 10, 2011."),
            dict(name="TJ Perkins",
                 desc="Lost the Cruiserweight Championship to Kendrick at Hell in a Cell on October 30, 2016."),
            dict(name="Rich Swann",
                 desc="Took the title on the first 205 Live on November 29, 2016. Kendrick failed to regain it "
                      "at Roadblock."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Outside the Ring",
        lead="Coaching, screen work and the backstage role.",
        rows=[
            dict(when="2004", title="Slammed", kind="Film", desc="Played Skull."),
            dict(when="2013", title="Wrestling school", kind="Coaching",
                 desc="Opened his own school in Bell Gardens, California."),
            dict(when="2014&ndash;2021", title="WWE trainer and NXT coach", kind="Coaching",
                 desc="Trainees include Eva Marie and Tough Enough contestants Daria Berenato and Mada "
                      "Abdelhamid. Ronda Rousey lists him among her trainers."),
            dict(when="Season 4", title="Total Divas", kind="TV", desc="Recurring cast member."),
            dict(when="2022&ndash;2023", title="WWE producer", kind="Backstage",
                 desc="Produced Rousey vs Shotzi at Survivor Series WarGames 2022 and Bad Bunny's Backlash "
                      "match on May 6, 2023."),
            dict(when="DVD", title="Best of Spanky: Danger! Danger!", kind="Video", desc="Independent compilation."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("333", "Days, 2006&ndash;07 reign"),
            ("1st", "Zero1 junior champion"),
            ("No. 43", "PWI 500, 2003"),
        ],
        rows=[
            dict(name="Longest WWE Tag Team Championship reign of its time",
                 sub="With London, from October 14, 2006 until The New Day passed it on July 20, 2016."),
            dict(name="Titles in WWE and TNA",
                 sub="WWE Cruiserweight Champion in 2016 and TNA X Division Champion in 2011."),
            dict(name="First Zero1 International Junior Heavyweight Champion",
                 sub="June 29, 2002."),
            dict(name="Cruiserweight Classic quarterfinalist",
                 sub="Lost to Kota Ibushi on August 26, 2016."),
            dict(name="PWI Tag Team of the Year",
                 sub="2007, with London."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Reign length varies "
                  "by source (331 to 334 days); the page uses WWE.com's 333."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Brian Kendrick", href="https://en.wikipedia.org/wiki/Brian_Kendrick"),
        dict(k="Wikipedia", v="Paul London and Brian Kendrick", href="https://en.wikipedia.org/wiki/Paul_London_and_Brian_Kendrick"),
        dict(k="WWE", v="Longest tag title reigns", href="https://www.wwe.com/article/new-day-wwe-tag-team-championship-longest-reigns-record"),
        dict(k="Sports Illustrated", v="AEW pulls Kendrick, 2022", href="https://www.si.com/wrestling/2022/02/03/brian-kendrick-anti-semitic-remarks-aew-dynamite"),
        dict(k="Cultaholic", v="Survivor Series 2022 producer", href="https://cultaholic.com/posts/report-update-on-brian-kendrick-s-wwe-status-following-survivor-series-wargames-return"),
        dict(k="OPW", v="WrestleWave 2 booking", href="https://www.oceaniaprowrestling.com/news/briankendrick"),
        dict(k="Fightful", v="Free agent list", href="https://www.fightful.com/wrestling/pro-wrestling-free-agents/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/brian-kendrick.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(q="When was Brian Kendrick born?",
             a="May 29, 1979, in Fairfax, Virginia. His full name is Brian David Kendrick.",
             q_ld="When and where was Brian Kendrick born?",
             a_ld="Brian Kendrick, born Brian David Kendrick, was born on May 29, 1979 in Fairfax, Virginia."),
        dict(q="How long did Kendrick and London hold the WWE Tag Team Championship?",
             a="333 days by WWE.com's count, from May 21, 2006 to April 20, 2007.",
             q_ld="How long was Brian Kendrick and Paul London's WWE Tag Team Championship reign?",
             a_ld="Brian Kendrick and Paul London held the WWE Tag Team Championship from May 21, 2006 to "
                  "April 20, 2007, listed as 333 days by WWE.com."),
        dict(q="When was Brian Kendrick Cruiserweight Champion?",
             a="He beat TJ Perkins at Hell in a Cell on October 30, 2016 and lost to Rich Swann on the first "
               "205 Live on November 29, 2016.",
             q_ld="When did Brian Kendrick win the WWE Cruiserweight Championship?",
             a_ld="Brian Kendrick won the WWE Cruiserweight Championship from TJ Perkins at Hell in a Cell on "
                  "October 30, 2016 and lost it to Rich Swann on November 29, 2016."),
        dict(q="Was Brian Kendrick X Division Champion?",
             a="Yes. He beat Abyss at Destination X on July 10, 2011 and lost the title at No Surrender on "
               "September 11, 2011.",
             q_ld="Did Brian Kendrick hold the TNA X Division Championship?",
             a_ld="Yes. Brian Kendrick won the TNA X Division Championship from Abyss at Destination X on "
                  "July 10, 2011 and held it until No Surrender on September 11, 2011."),
        dict(q="Why was he called Spanky?",
             a="It was a nickname from staying awake on long drives between independent shows. WWE used it "
               "from 2003 to 2004.",
             q_ld="Why did Brian Kendrick wrestle as Spanky?",
             a_ld="Brian Kendrick's Spanky name came from a nickname for staying awake on long independent "
                  "circuit drives. He used it in WWE from 2003 to 2004."),
        dict(q="Who trained Brian Kendrick?",
             a="Shawn Michaels, Rudy Boy Gonzalez at the Texas Wrestling Academy, and Tracy Smothers.",
             q_ld="Who trained Brian Kendrick to wrestle?",
             a_ld="Brian Kendrick trained at the Shawn Michaels Wrestling Academy and the Texas Wrestling "
                  "Academy under Rudy Boy Gonzalez, and with Tracy Smothers."),
        dict(q="Did Brian Kendrick coach at the WWE Performance Center?",
             a="Yes. He began working with WWE as a trainer in 2014 and later coached in NXT. Trainees "
               "include Eva Marie, and Ronda Rousey lists him among her trainers.",
             q_ld="Was Brian Kendrick a WWE coach?",
             a_ld="Yes. Brian Kendrick began working with WWE as a trainer in 2014, later coached and "
                  "produced in NXT, and is listed among Ronda Rousey's trainers."),
        dict(q="When did Brian Kendrick retire?",
             a="WWE announced his semi-retirement on March 31, 2021. His October 30, 2020 tag win over "
               "Ever-Rise was planned as his last WWE match. He has wrestled since on the independents.",
             q_ld="Is Brian Kendrick retired from wrestling?",
             a_ld="Brian Kendrick semi-retired in 2021 to work as a WWE producer, but he has wrestled since, "
                  "including a tag match at Lucha VaVoom on October 27, 2023."),
        dict(q="Where is Brian Kendrick now?",
             a="He is on Fightful's free agent list as of November 17, 2026, and Oceania Pro Wrestling "
               "booked him for September 27, 2026.",
             q_ld="Is Brian Kendrick signed to a wrestling promotion?",
             a_ld="As of November 2026 Brian Kendrick is listed as a free agent by Fightful. Oceania Pro "
                  "Wrestling booked him for its WrestleWave 2 event in Torquay, Australia on September 27, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Brian David Kendrick"),
        dict(label="Born", value="May 29, 1979", sub="Fairfax, Virginia &middot; age 47"),
        dict(label="Billed", value="5 ft 7 in &middot; 175 lb"),
        dict(label="Trained by", value="Shawn Michaels", sub="Also Rudy Boy Gonzalez, Tracy Smothers"),
        dict(label="Debut", value="October 8, 1999", sub="Draw with American Dragon"),
        dict(label="Tag partner", value="Paul London", sub="WWE Tag Team Champions 2006&ndash;07"),
        dict(label="Finisher", value="Sliced Bread #2"),
        dict(label="Status", value="Free agent", sub="Fightful, Nov 17, 2026"),
        dict(label="Also known as", value="Spanky &middot; The Brian Kendrick"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1979-05-29",
    bornplace="Fairfax, Virginia, United States",
    nationality="United States",
    ld=dict(
        alternateName=["Brian David Kendrick", "Spanky", "The Brian Kendrick", "Leonardo Spanky"],
        award=["WWE Tag Team Championship (1 reign, with Paul London)",
               "World Tag Team Championship (1 reign, with Paul London)",
               "WWE Cruiserweight Championship (1 reign)",
               "TNA X Division Championship (1 reign)",
               "ICW Tag Team Championship (1 reign, with Paul London)",
               "Pro Wrestling Illustrated Tag Team of the Year (2007, with Paul London)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "Cruiserweight wrestling", "WWE", "Wrestling coaching"],
        description="Brian Kendrick is an American professional wrestler and trainer. He held the WWE Tag "
                    "Team Championship with Paul London from May 21, 2006 to April 20, 2007 and won the WWE "
                    "Cruiserweight Championship in 2016.",
        sameAs=["https://en.wikipedia.org/wiki/Brian_Kendrick"],
    ),
)
