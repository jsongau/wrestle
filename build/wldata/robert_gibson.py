# -*- coding: utf-8 -*-
"""Robert Gibson - dossier data.

Compiled November 16, 2026, FROM data/robert-gibson.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest. Facts shared
with data/ricky-morton.md and data/the-rock-n-roll-express.md keep those
files' URLs.

Status was searched, not recalled: no 2026 match, appearance or health report
for Gibson turned up on 2026-11-16. His last confirmed TV was AEW in January
and April 2025. Wikipedia says the team still works the independents as of
2025. The page says "no 2026 match found," never "retired."

Sections and deliberate omissions:
  * No Signature section: no star rating for a Gibson match was verified.
  * No walk-out band: the entrance theme was not verified.
  * No finisher line and no x_url / ig_url: not verified.
  * No career win-loss total. record.total is the honest row count.
  * Rows without a sourced result stay out of the table: Starrcade 1986
    (cage vs Ole and Arn Anderson), the January 22, 2022 farewell opener vs
    FTR, and Spring Break 8 (April 5, 2024, headline only).
  * Ric Flair's Last Match (July 31, 2022) is prose only: Gibson worked the
    corner, not the match.
  * The January 12, 1998 Raw award had no match, so it is in Titles only.
  * The real name "Reuben Cain" is Wikipedia-only (the brother's article backs
    the surname; mirrors spell it "Kane"), so the tape labels it "per Wikipedia".
  * The team page is hand-linked in the factions lead. Ricky Morton, the
    Midnight Express and Nikita Koloff are auto-linked by the generator.
"""

ROWS = [
    # ---- Jim Crockett Promotions (NWA)
    dict(result="W", date="1985-07-09", promo="NWA", type="tag", landmark=True,
         event="House show, Shelby, NC", opponent="Ivan Koloff & Krusher Khrushchev",
         stip="With Ricky Morton; first NWA World Tag Team reign, 96 days",
         title="NWA World Tag Team"),
    dict(result="W", date="1985-11-28", promo="NWA", type="tag", landmark=True,
         event="Starrcade 1985, Greensboro", opponent="Ivan Koloff & Nikita Koloff",
         stip="Steel cage; Morton pinned Ivan with a roll-up; second reign",
         title="NWA World Tag Team"),
    dict(result="L", date="1986-02-02", promo="NWA", type="tag",
         event="Superstars on the Superstation, Atlanta", opponent="The Midnight Express",
         stip="Title change; date disputed (Feb 1, 2 or 7, 1986)", title="NWA World Tag Team"),
    dict(result="W", date="1986-07-01", promo="NWA", type="tag",
         event="Great American Bash tour, Philadelphia", opponent="Midnight Express & Jim Cornette",
         stip="Six-person, with Morton and Baby Doll", title=""),
    dict(result="W", date="1986-07-03", promo="NWA", type="tag",
         event="Great American Bash tour, Washington, D.C.", opponent="The Midnight Express",
         stip="Tag, with Morton", title=""),
    dict(result="D", date="1986-07-23", promo="NWA", type="tag",
         event="Great American Bash tour, Johnson City", opponent="Ole Anderson & Arn Anderson",
         stip="Double disqualification", title=""),
    dict(result="W", date="1986-07-25", promo="NWA", type="tag",
         event="Great American Bash tour, Norfolk", opponent="Midnight Express & Jim Cornette",
         stip="Six-person, with Morton and Baby Doll", title=""),
    dict(result="W", date="1986-08-02", promo="NWA", type="tag",
         event="Great American Bash tour, Atlanta", opponent="Ole Anderson & Arn Anderson",
         stip="Bunkhouse match, with Morton", title=""),
    dict(result="W", date="1986-08-16", promo="NWA", type="tag", landmark=True,
         event="House show, Philadelphia", opponent="The Midnight Express",
         stip="Title change; third reign, 112 days", title="NWA World Tag Team"),
    dict(result="W", date="1986-10-27", promo="NWA", type="tag",
         event="Greenville, SC", opponent="Manny Fernandez & Rick Rude",
         stip="Tag, as champions", title=""),
    dict(result="W", date="1987-05-26", promo="NWA", type="tag",
         event="Spokane, WA", opponent="Manny Fernandez & Ivan Koloff",
         stip="Phantom title change; fourth reign, 126 days", title="NWA World Tag Team"),
    dict(result="W", date="1987-07-04", promo="NWA", type="tag",
         event="Great American Bash, Atlanta", opponent="Bobby Eaton & Stan Lane",
         stip="Title defense against the Midnight Express", title="NWA World Tag Team"),
    dict(result="W", date="1987-07-31", promo="NWA", type="tag",
         event="Great American Bash, Miami", opponent="Bobby Eaton & Stan Lane",
         stip="Title defense against the Midnight Express", title="NWA World Tag Team"),
    dict(result="L", date="1987-09-29", promo="NWA", type="tag", landmark=True,
         event="TV taping, Misenheimer, NC", opponent="Arn Anderson & Tully Blanchard",
         stip="Title change after the Midnight Express injured Morton before the bell",
         title="NWA World Tag Team"),
    dict(result="W", date="1987-11-26", promo="NWA", type="tag", landmark=True,
         event="Starrcade 1987, Chicago", opponent="The Midnight Express",
         stip="Scaffold match, non-title; sources disagree on the winner", title=""),
    # ---- WCW
    dict(result="L", date="1990-07-07", promo="WCW", type="tag",
         event="Great American Bash 1990, Baltimore", opponent="Doom",
         stip="Tag, with Morton, vs Butch Reed & Ron Simmons", title="World Tag Team"),
    dict(result="L", date="1991-07-14", promo="WCW", landmark=True,
         event="Great American Bash 1991, Baltimore", opponent="Ricky Morton",
         stip="Singles against his own partner, a month after the York Foundation turn", title=""),
    dict(result="W", date="1993-02-21", promo="WCW", type="tag",
         event="SuperBrawl III, Asheville", opponent="The Heavenly Bodies",
         stip="Tag, with Morton, vs Tom Prichard & Stan Lane; non-title, 12:52", title=""),
    dict(result="L", date="2000-02-12", promo="WCW", landmark=True,
         event="WCW Saturday Night", opponent="Jim Duggan",
         stip="Singles title challenge", title="WCW World Television"),
    # ---- WWF
    dict(result="L", date="1993-11-24", promo="WWF", type="tag", landmark=True,
         event="Survivor Series 1993", opponent="The Heavenly Bodies",
         stip="SMW title change on WWF pay-per-view", title="SMW Tag Team"),
    dict(result="L", date="1998-02-17", promo="WWF", type="tag",
         event="WWF", opponent="The Headbangers",
         stip="Title change, 36 days into the WWF NWA angle", title="NWA World Tag Team"),
    dict(result="L", date="1998-03-29", promo="WWF", type="tag",
         event="WrestleMania XIV, Boston", opponent="Tag team battle royal field",
         stip="Won by the Legion of Doom", title=""),
    # ---- Smoky Mountain Wrestling
    dict(result="L", date="1995-11-26", promo="SMW", type="tag", landmark=True,
         event="SMW Thanksgiving Thunder, Cookeville", opponent="Ricky Morton & the Thugz",
         stip="Six-man, as a heel with the Heavenly Bodies; Morton pinned Gibson, 11:45", title=""),
    # ---- Modern NWA lineage
    dict(result="W", date="1995-04-11", promo="NWA", type="tag", landmark=True,
         event="Dallas", opponent="Dick Murdoch & Randy Rhodes",
         stip="Tournament final; first reign of the modern lineage", title="NWA World Tag Team"),
    dict(result="W", date="1995-07-03", promo="NWA", type="tag",
         event="USWA, Memphis", opponent="PG-13",
         stip="Wins the held-up title back", title="NWA World Tag Team"),
    dict(result="W", date="2000-04-12", promo="NWA", type="tag",
         event="Waegwan, South Korea", opponent="Steven Dunn & Jackie Fulton",
         stip="Title change, a five-day reign", title="NWA World Tag Team"),
    dict(result="W", date="2019-10-01", promo="NWA", type="tag", landmark=True,
         event="NWA Power taping, Atlanta", opponent="The Wildcards",
         stip="Ninth reign, aired December 3, 2019; 115 days", title="NWA World Tag Team"),
    dict(result="L", date="2020-01-24", promo="NWA", type="tag",
         event="NWA Hard Times, Atlanta", opponent="James Storm & Eli Drake; The Wildcards",
         stip="Triple threat; Drake pinned Morton. Date given as Jan 24 or 25", title="NWA World Tag Team"),
]

DATA = dict(
    slug="robert-gibson",
    name="Robert Gibson",
    realname="Reuben Cain",
    epithet="The Rock 'n' Roll Express",
    hook="Record, Titles &amp; the Tag Team",
    art="robert-gibson",

    meta_desc=("Robert Gibson of the Rock 'n' Roll Express: nine NWA World Tag Team title reigns "
               "with Ricky Morton, the Midnight Express feud, the Koloffs, the 1991 York Foundation "
               "split, Smoky Mountain, the WWF in 1993 and 1998, brother Ricky Gibson and the WWE "
               "Hall of Fame in 2017. Full sourced record."),
    og_desc=("Ricky Morton's partner since 1983: the Crockett tag titles, the Midnight Express, "
             "the Koloffs' cage, the brother who trained him and the 2017 Hall of Fame. Sourced."),
    tw_desc="Robert Gibson: the steady half of the Rock 'n' Roll Express, nine NWA tag title reigns deep.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1977",
    height_imp="5&#8242;11&#8243;",
    weight_lb="224",
    vitals_tagline="The other half of the Express",
    support_note="Team &middot; Read",
    sp_items=[
        dict(ic="RR", title="The Rock 'n' Roll Express", sub="Team page · Wrestle Lore",
             tag="Read", href="/tag-teams/the-rock-n-roll-express/"),
        dict(ic="HOF", title="Hall of Fame 2017", sub="WWE.com", tag="Read",
             href="https://www.wwe.com/shows/wwe-hall-fame/wwe-hall-of-fame-2017/article/jim-cornette-rock-n-roll-express-wwe-hall-of-fame"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/rock-n-roll-express"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2017 &middot; nine NWA World Tag Team reigns &middot; Ricky Morton's partner since 1983",
    hero_tag="Pensacola, Florida &middot; billed from the Volunteer State &middot; <em>Gulf Coast "
             "&middot; Memphis &middot; Mid-South &middot; Crockett &middot; WCW &middot; SMW &middot; WWF "
             "&middot; NWA &middot; 1977&ndash;present</em>",
    now_label="NOW",
    now_bold="Not retired",
    now_tail=(" &middot; last seen on AEW TV in April 2025; runs a wrestling school in Douglasville, "
              "Georgia; no 2026 match found as of November 16, 2026"),
    hstats=[
        dict(value="9",    x=True,  label="NWA World Tag Titles"),
        dict(value="3",    x=True,  label="Mid-South Tag Titles"),
        dict(value="1983", x=False, label="Rock 'n' Roll Express Formed"),
        dict(value="2017", x=False, label="WWE Hall of Fame"),
    ],
    ghost_link="From his brother's tag partner to Ricky Morton's for four decades",
    vlabel="Est. 1977 &middot; Pensacola, Florida",
    mono="RG",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Robert Gibson</b> learned the business from his older brother, Ricky Gibson, and "
        "debuted in 1977 against Eddie Sullivan. The brothers teamed across the Gulf Coast and "
        "Tennessee and held the AWA Southern Tag Team title three times. In 1983 Robert left that "
        "team to form a new one with Ricky Morton. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1983</span>'
        '<span class="pull-cap">Jerry Lawler names the Rock &rsquo;n&rsquo; Roll Express in Memphis that March</span></span>'
        "Jerry Lawler named them the Rock 'n' Roll Express in Memphis that March. Morton took most "
        "of the beatings. Gibson made the hot tag.",

        "The Midnight Express were the rivals that mattered most. WWE.com calls Jim Cornette's team "
        "their greatest. The feud started in Mid-South in 1984 and followed both teams to Jim "
        "Crockett Promotions, where they traded the NWA World Tag Team title in 1986. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">9&times;</span>'
        '<span class="pull-cap">NWA World Tag Team reigns with Ricky Morton, 1985 to 2019</span></span>'
        "The Russians gave them the first two reigns. They beat Ivan Koloff and Krusher Khrushchev "
        "on July 9, 1985, then beat Ivan and Nikita Koloff in a cage at Starrcade on November 28, "
        "1985. They held the belts four times under Crockett and five more in the NWA lineage "
        "recognized from 1992, the last in October 2019.",

        "Gibson was injured in 1990. Tommy Rich took his place beside Morton at Halloween Havoc that October. "
        "When he came back in 1991, Morton turned on him to join the York Foundation. Morton beat "
        "him at the Great American Bash on July 14, 1991. Gibson tried a team with Tom Zenk, then "
        "worked singles in Puerto Rico. The pair reunited in Smoky Mountain Wrestling in August "
        "1992, where Cornette's Heavenly Bodies became the new enemy. That feud reached WCW at "
        "SuperBrawl III and the WWF at Survivor Series 1993.",

        "Late in 1995 Gibson turned heel and joined Cornette's Army. Morton pinned him in a six-man "
        "at SMW Thanksgiving Thunder on November 26, 1995. The team came back together for the "
        "WWF's 1998 NWA angle, WCW, TNA in 2003, the NWA in 2019 and AEW from 2019 to 2025. Jim "
        "Cornette inducted them into the WWE Hall of Fame on March 31, 2017. No 2026 match was "
        "found for this page.",

        "Some counts need care. Gibson's own Wikipedia article lists seven NWA World Tag reigns, "
        "four Crockett and three NWA. The team article and the two title histories support nine. "
        "The SMW Tag Team count splits the same way, four on his article and ten on the team's. "
        "Wikipedia gives his real name as Reuben Cain, and some copies spell the surname with a K. Sources also "
        "disagree on who won the Starrcade 1987 scaffold match and on the exact date the Midnight "
        "Express took the belts in February 1986.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NWA", "WCW", "WWF", "SMW"],
        promo_labels={"NWA": "NWA &amp; Crockett", "WCW": "WCW", "WWF": "WWF",
                      "SMW": "Smoky Mountain"},
        stats=[
            ("9&times;", "NWA World Tag titles"),
            ("4&times;", "Crockett reigns"),
            ("5&times;", "Modern NWA reigns"),
            ("1985",     "Starrcade cage"),
            ("1987",     "Scaffold match"),
            ("2019",     "Last title win"),
        ],
        lead=("Twenty-eight documented bouts and title changes from 1985 to 2020, a highlight set "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. Filter by promotion or match type, tap a column header to sort, "
              "and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("9",    "NWA World Tag reigns"),
            ("3",    "Mid-South Tag reigns"),
            ("4",    "MACW Tag reigns"),
            ("2017", "WWE Hall of Fame"),
        ],
        lead="Almost everything won with Ricky Morton. The early belts came with his brother.",
        rows=[
            dict(ic="T", name="NWA World Tag Team Championship", count="9",
                 sub="With Ricky Morton &middot; Crockett: July 9, 1985; November 28, 1985, Starrcade; August "
                     "16, 1986; May 26, 1987 &middot; NWA: April 11, 1995; July 3, 1995; January 12, 1998, "
                     "Raw; April 12, 2000; October 1, 2019 &middot; his own Wikipedia article counts seven"),
            dict(ic="SM", name="SMW Tag Team Championship", count="4&ndash;10",
                 sub="With Morton &middot; ten per the team article, four per Gibson's article"),
            dict(ic="TV", name="SMW Beat the Champ Television Championship", count="1",
                 sub="Singles, per Wikipedia"),
            dict(ic="MS", name="Mid-South Tag Team Championship", count="3",
                 sub="With Morton, 1984"),
            dict(ic="MA", name="NWA Mid-Atlantic Tag Team Championship", count="4",
                 sub="Three with Morton, one with Brad Armstrong"),
            dict(ic="UW", name="USWA World Tag Team Championship", count="2",
                 sub="With Morton"),
            dict(ic="AS", name="AWA Southern Tag Team Championship", count="5",
                 sub="With Ricky Gibson, Bill Dundee and Morton, per Wikipedia; the partner splits do "
                     "not add up across articles"),
            dict(ic="GC", name="NWA United States Tag Team Championship (Gulf Coast)", count="1",
                 sub="With his brother Ricky Gibson"),
            dict(ic="MH", name="NWA Mid-America Heavyweight Championship", count="1",
                 sub="Singles"),
            dict(ic="UL", name="Ultimate Wrestling Tag Team Championship", count="1",
                 sub="With Bobby Doll, the first champions, Pensacola, 2007&ndash;2009"),
            dict(ic="HOF", name="Halls of Fame", count="4",
                 sub="WWE, March 31, 2017 &middot; NWA, 2006 &middot; Wrestling Observer, 2014 &middot; "
                     "Professional Wrestling Hall of Fame, 2021"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('His brother came first. Since 1983 he has been one half of <a class="opp-link" '
              'href="/tag-teams/the-rock-n-roll-express/">The Rock &rsquo;n&rsquo; Roll Express</a>.'),
        cards=[
            dict(era="1977&ndash;1983",
                 name="The Gibson Brothers",
                 members="Robert Gibson, Ricky Gibson",
                 desc="Ricky trained him and teamed with him, mostly in the CWA in Tennessee. They "
                      "held the AWA Southern Tag Team title three times and the Gulf Coast version "
                      "of the NWA United States Tag Team title once."),
            dict(era="1983&ndash;present",
                 name="The Rock 'n' Roll Express",
                 members="Robert Gibson, Ricky Morton; managed by Jim Cornette in the 1998 WWF run",
                 desc="Named in Memphis in March 1983. Nine NWA World Tag Team reigns, the Midnight "
                      "Express feud and the WWE Hall of Fame in 2017."),
            dict(era="SMW &middot; late 1995",
                 name="Cornette's Army",
                 members="Robert Gibson, the Heavenly Bodies, Jim Cornette",
                 desc="His heel turn near the end of Smoky Mountain Wrestling. Morton pinned him in "
                      "a six-man on November 26, 1995."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for almost the whole run.",
        cards=[
            dict(mono="RG", era="1977&ndash;present", name="Robert Gibson",
                 desc="The hot-tag half of the Rock 'n' Roll Express, billed with Morton from the "
                      "Volunteer State of Tennessee."),
            dict(mono="HL", era="SMW &middot; 1995", name="Cornette's Army heel",
                 desc="Turned on the fans and his partner near the end of Smoky Mountain."),
            dict(mono="RF", era="2002", name="Robert Fuller Jr.",
                 desc="Used on one Wrestle Birmingham show, per Wikipedia."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Pensacola, Memphis, Mid-South, the Carolinas, Knoxville, the WWF and the modern NWA.",
        rows=[
            dict(year="1977", title="Debut",
                 desc="Trained by brother Ricky Gibson; debuts against Eddie Sullivan."),
            dict(year="1982", title="Ricky's accident",
                 desc="His brother spends 39 days in intensive care after a car crash."),
            dict(year="1983", title="The Rock 'n' Roll Express",
                 desc="Leaves the brother team; Jerry Lawler names the new team with Ricky Morton in March."),
            dict(year="1984", title="Mid-South",
                 desc="Three Mid-South tag reigns; the Midnight Express feud begins."),
            dict(year="1985", title="Crockett gold",
                 desc="NWA World Tag champions July 9; beat the Koloffs in a cage at Starrcade November 28."),
            dict(year="1986", title="Trading belts",
                 desc="Lose the titles to the Midnight Express in February, win them back August 16; "
                      "Great American Bash tour."),
            dict(year="1987", title="Fourth reign",
                 desc="Phantom title change May 26; lose to Arn Anderson and Tully Blanchard September 29; "
                      "Starrcade scaffold match November 26."),
            dict(year="1990", title="Injury",
                 desc="Lose to Doom at the Bash July 7; Tommy Rich replaces him at Halloween Havoc."),
            dict(year="1991", title="Betrayed",
                 desc="Morton joins the York Foundation and beats him at the Bash July 14. Teams with "
                      "Tom Zenk, then works singles in Puerto Rico."),
            dict(year="1992", title="Smoky Mountain",
                 desc="The Express reunite in SMW on August 8."),
            dict(year="1993", title="Heavenly Bodies",
                 desc="Beat them at SuperBrawl III February 21; lose the SMW belts to them at Survivor "
                      "Series November 24."),
            dict(year="1995", title="Heel turn",
                 desc="NWA tag reigns April 11 and July 3. Joins Cornette's Army late in the year."),
            dict(year="1998", title="WWF NWA angle",
                 desc="Awarded the NWA tag titles on Raw January 12; WrestleMania XIV battle royal; "
                      "also works ECW alone."),
            dict(year="2000", title="WCW TV title shot",
                 desc="Loses to Jim Duggan February 12; eighth NWA tag reign in South Korea April 12."),
            dict(year="2003", title="TNA",
                 desc="Joins Vince Russo's Sports Entertainment Xtreme with Morton."),
            dict(year="2007", title="Ultimate Wrestling",
                 desc="First Ultimate Wrestling tag champions with Bobby Doll in Pensacola."),
            dict(year="2016", title="School",
                 desc="Opens a wrestling school in Douglasville, Georgia; Impact's Tag Team Apocalypto."),
            dict(year="2017", title="Hall of Fame",
                 desc="Inducted by Jim Cornette March 31 in Orlando."),
            dict(year="2019", title="Ninth reign",
                 desc="NJPW debut; NWA tag title October 1; AEW debut October 30."),
            dict(year="2022", title="Farewell tour",
                 desc="Tour announced in January; seconds Ricky and Kerry Morton at Ric Flair's Last Match July 31."),
            dict(year="2025", title="AEW",
                 desc="January and April angles with Jon Moxley's Death Riders and FTR."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams that made the Express.",
        cards=[
            dict(name="The Midnight Express",
                 desc="Mid-South 1984 into Crockett. Took the belts in February 1986, lost them back "
                      "August 16, 1986, injured Morton before the 1987 title loss and met the Express "
                      "on a scaffold at Starrcade 1987."),
            dict(name="Nikita Koloff",
                 desc="Ivan and Nikita Koloff lost the NWA tag belts to the Express in a cage at "
                      "Starrcade 1985. Ivan was also on the losing end of the first and fourth reigns."),
            dict(name="Ricky Morton",
                 desc="His partner turned on him for the York Foundation in 1991 and beat him at the "
                      "Bash. Gibson returned the favor as a heel in 1995 and lost that one too."),
            dict(name="Arn Anderson",
                 desc="With Ole on the 1986 Bash tour, then with Tully Blanchard took the belts on "
                      "September 29, 1987."),
            dict(name="Rick Rude",
                 desc="With Manny Fernandez ended the third reign in December 1986."),
            dict(name="The Heavenly Bodies",
                 desc="Cornette's SMW team. Lost to the Express at SuperBrawl III, beat them for the "
                      "SMW belts at Survivor Series 1993, then took Gibson in as a partner in 1995."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Television &amp; Big Shows",
        lead="No films or records found. These are the broadcasts that carried the team.",
        rows=[
            dict(when="1985", title="Starrcade", kind="Event",
                 desc="November 28, Greensboro: the cage win over Ivan and Nikita Koloff."),
            dict(when="1987", title="Starrcade", kind="Event",
                 desc="November 26, Chicago: the scaffold match with the Midnight Express."),
            dict(when="1993", title="SuperBrawl III", kind="PPV",
                 desc="February 21, Asheville: beat the Heavenly Bodies in 12:52."),
            dict(when="1993", title="Survivor Series", kind="PPV",
                 desc="November 24: the SMW tag belts change hands on WWF pay-per-view."),
            dict(when="1998", title="Raw Is War", kind="TV",
                 desc="January 12, State College, PA: awarded the NWA tag titles in the WWF's NWA angle."),
            dict(when="1998", title="WrestleMania XIV", kind="PPV",
                 desc="March 29, Boston: the tag team battle royal won by the Legion of Doom."),
            dict(when="2016", title="Impact Wrestling", kind="TV",
                 desc="The Tag Team Apocalypto match."),
            dict(when="2017", title="WWE Hall of Fame", kind="Ceremony",
                 desc="March 31, Amway Center, Orlando; Jim Cornette inducts the team."),
            dict(when="2019", title="NWA Power", kind="TV",
                 desc="Ninth NWA World Tag reign, taped October 1 and aired December 3."),
            dict(when="2019", title="AEW Dynamite", kind="TV",
                 desc="AEW debut, October 30."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("9",    "NWA World Tag reigns"),
            ("34",   "Years between first and last"),
            ("1986", "PWI Tag Team of the Year"),
        ],
        rows=[
            dict(name="Nine NWA World Tag Team reigns",
                 sub="July 9, 1985 to October 1, 2019, all with Ricky Morton."),
            dict(name="WWE Hall of Fame 2017",
                 sub="Inducted March 31, 2017 at the Amway Center in Orlando by Jim Cornette."),
            dict(name="PWI Tag Team of the Year 1986",
                 sub="With Morton. PWI Years ranks them No. 4 among tag teams."),
            dict(name="Four halls of fame",
                 sub="WWE, NWA, the Wrestling Observer and the Professional Wrestling Hall of Fame."),
            dict(name="Cauliflower Alley Club Tag Team Award",
                 sub="With Morton, 2022."),
            dict(name="Signs in the ring",
                 sub="A hearing child of deaf parents, he knows sign language and sometimes uses it in the ring."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Title counts "
                  "follow the title histories and note where Wikipedia's articles disagree."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Robert Gibson", href="https://en.wikipedia.org/wiki/Robert_Gibson_(wrestler)"),
        dict(k="Wikipedia", v="Ricky Gibson", href="https://en.wikipedia.org/wiki/Ricky_Gibson_(wrestler)"),
        dict(k="Wikipedia", v="Rock 'n' Roll Express", href="https://en.wikipedia.org/wiki/Rock_%27n%27_Roll_Express"),
        dict(k="WWE.com", v="Hall of Fame 2017 induction",
             href="https://www.wwe.com/shows/wwe-hall-fame/wwe-hall-of-fame-2017/article/jim-cornette-rock-n-roll-express-wwe-hall-of-fame"),
        dict(k="Wikipedia", v="NWA World Tag Team champions", href="https://en.wikipedia.org/wiki/List_of_NWA_World_Tag_Team_Champions"),
        dict(k="Wikipedia", v="WCW World Tag Team champions", href="https://en.wikipedia.org/wiki/List_of_WCW_World_Tag_Team_Champions"),
        dict(k="WWE.com", v="Great American Bash results, WCW era", href="https://www.wwe.com/shows/thebash/wcwera/results"),
        dict(k="Fightful", v="NWA Hard Times 2020 title change", href="https://www.fightful.com/?p=54286"),
        dict(k="Blog of Doom", v="SMW Thanksgiving Thunder 1995",
             href="https://www.blogofdoom.com/2021/03/03/what-the-world-was-watching-smw-thanksgiving-thunder-95-cookeville-last-of-the-series/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/robert-gibson.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times did Robert Gibson win the NWA World Tag Team title?",
            a="Nine times, all with Ricky Morton: four under Jim Crockett from 1985 to 1987 and five in "
              "the NWA lineage recognized from 1992, the last on October 1, 2019. His own Wikipedia "
              "article counts seven.",
            q_ld="How many times was Robert Gibson NWA World Tag Team Champion?",
            a_ld="Robert Gibson held the NWA World Tag Team Championship nine times with Ricky Morton as "
                 "the Rock 'n' Roll Express: four reigns in Jim Crockett Promotions from 1985 to 1987 and "
                 "five in the NWA lineage from 1995 to 2019."),
        dict(
            q="Who was Robert Gibson's brother?",
            a="Ricky Gibson, who trained him. The two held the AWA Southern Tag Team title three times "
              "before Robert joined Morton in 1983. Ricky retired in 1987 and died of a heart attack on "
              "September 15, 2006, at 53.",
            q_ld="Who was Robert Gibson's brother in wrestling?",
            a_ld="Robert Gibson's older brother was Ricky Gibson, who trained him and teamed with him in "
                 "the Gulf Coast and Tennessee territories. Ricky Gibson died of a heart attack on "
                 "September 15, 2006."),
        dict(
            q="When did the Rock 'n' Roll Express form?",
            a="In Memphis in 1983. Jerry Lawler created the name that March as an alternative to the "
              "Fabulous Ones.",
            q_ld="When was the Rock 'n' Roll Express formed?",
            a_ld="The Rock 'n' Roll Express, Ricky Morton and Robert Gibson, was formed in Memphis in "
                 "1983. Jerry Lawler created the name in March 1983."),
        dict(
            q="Why did the Rock 'n' Roll Express feud with the Midnight Express?",
            a="The feud began in Mid-South in 1984 and moved to Jim Crockett Promotions. The Midnight "
              "Express took the NWA tag belts in February 1986 and lost them back on August 16, 1986. "
              "WWE.com calls them the team's greatest rivals.",
            q_ld="What was the Rock 'n' Roll Express vs Midnight Express feud?",
            a_ld="The Rock 'n' Roll Express and Jim Cornette's Midnight Express feuded from Mid-South "
                 "Wrestling in 1984 through Jim Crockett Promotions, trading the NWA World Tag Team "
                 "Championship in 1986 and meeting in a scaffold match at Starrcade 1987."),
        dict(
            q="Did the Rock 'n' Roll Express beat the Koloffs?",
            a="Yes. They beat Ivan Koloff and Krusher Khrushchev for their first NWA title on July 9, "
              "1985, then beat Ivan and Nikita Koloff in a steel cage at Starrcade on November 28, 1985.",
            q_ld="Did the Rock 'n' Roll Express defeat Ivan and Nikita Koloff?",
            a_ld="Yes. The Rock 'n' Roll Express beat Ivan and Nikita Koloff in a steel cage at Starrcade "
                 "on November 28, 1985 to win the NWA World Tag Team Championship."),
        dict(
            q="Did Ricky Morton ever turn on Robert Gibson?",
            a="Yes, in 1991. Morton joined Alexandra York's York Foundation and beat Gibson at the Great "
              "American Bash on July 14, 1991. They reunited in Smoky Mountain Wrestling in August 1992.",
            q_ld="When did Ricky Morton turn on Robert Gibson?",
            a_ld="Ricky Morton turned on Robert Gibson in 1991 to join the York Foundation in WCW and beat "
                 "him at the Great American Bash on July 14, 1991. They reunited in 1992."),
        dict(
            q="Did Robert Gibson ever wrestle as a heel?",
            a="Yes. Late in 1995 he turned on the fans in Smoky Mountain Wrestling and joined Jim "
              "Cornette's Army. Morton pinned him in a six-man on November 26, 1995.",
            q_ld="Was Robert Gibson ever a heel?",
            a_ld="Yes. Robert Gibson turned heel in Smoky Mountain Wrestling in late 1995 and joined Jim "
                 "Cornette's Army, wrestling Ricky Morton at SMW Thanksgiving Thunder in November 1995."),
        dict(
            q="When was Robert Gibson inducted into the WWE Hall of Fame?",
            a="March 31, 2017, at the Amway Center in Orlando, as half of the Rock 'n' Roll Express. Jim "
              "Cornette inducted them.",
            q_ld="When did Robert Gibson enter the WWE Hall of Fame?",
            a_ld="Robert Gibson was inducted into the WWE Hall of Fame with Ricky Morton as the Rock 'n' "
                 "Roll Express on March 31, 2017 in Orlando, by Jim Cornette."),
        dict(
            q="Was the Rock 'n' Roll Express in the WWF?",
            a="Twice. They lost the SMW belts to the Heavenly Bodies at Survivor Series 1993. In 1998 "
              "they were awarded the NWA tag titles on Raw on January 12 and worked the WrestleMania XIV "
              "battle royal.",
            q_ld="Did the Rock 'n' Roll Express wrestle in the WWF?",
            a_ld="Yes. The Rock 'n' Roll Express worked the WWF in 1993, including Survivor Series 1993, "
                 "and in 1998 as part of the NWA angle, including WrestleMania XIV."),
        dict(
            q="Is Robert Gibson still wrestling in 2026?",
            a="No retirement has been announced. His last confirmed TV was AEW in January and April "
              "2025. No 2026 match was found in a search on November 16, 2026.",
            q_ld="Is Robert Gibson retired?",
            a_ld="No retirement has been announced for Robert Gibson. His last confirmed television "
                 "appearances were on AEW in 2025, and no 2026 match was found as of November 16, 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Reuben Cain", sub="per Wikipedia"),
        dict(label="Born", value="July 19, 1958", sub="Pensacola, Florida &middot; age 68"),
        dict(label="Billed from", value="The Volunteer State", sub="Tennessee, with the team"),
        dict(label="Height", value="5&#8242;11&#8243;", sub="180 cm, as billed"),
        dict(label="Weight", value="224 lb", sub="102 kg &middot; as billed"),
        dict(label="Trained by", value="Ricky Gibson", sub="his brother"),
        dict(label="Debut", value="1977", sub="vs Eddie Sullivan"),
        dict(label="Team", value="The Rock 'n' Roll Express", sub="with Ricky Morton, since 1983"),
        dict(label="Also known as", value="Robert Fuller Jr.", sub="one show, 2002"),
        dict(label="Hall of Fame", value="WWE, 2017", sub="inducted by Jim Cornette"),
        dict(label="Now", value="Not retired", sub="no 2026 match found"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1958-07-19",
    bornplace="Pensacola, Florida, United States",
    nationality="United States",
    height_cm=180,
    weight_kg=102,
    ld=dict(
        alternateName=["Reuben Cain", "Robert Fuller Jr."],
        award=["NWA World Tag Team Championship (9 reigns, with Ricky Morton)",
               "Mid-South Tag Team Championship (3 reigns, with Ricky Morton)",
               "NWA Mid-Atlantic Tag Team Championship (4 reigns)",
               "USWA World Tag Team Championship (2 reigns, with Ricky Morton)",
               "Pro Wrestling Illustrated Tag Team of the Year (1986, with Ricky Morton)",
               "WWE Hall of Fame (2017, Rock 'n' Roll Express)",
               "Wrestling Observer Newsletter Hall of Fame (2014)",
               "Professional Wrestling Hall of Fame (2021)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "Jim Crockett Promotions",
                    "Smoky Mountain Wrestling", "National Wrestling Alliance"],
        description="Robert Gibson is an American professional wrestler and one half of the Rock 'n' "
                    "Roll Express with Ricky Morton. Trained by his brother Ricky Gibson, he debuted "
                    "in 1977, formed the Rock 'n' Roll Express in Memphis in 1983 and held the NWA "
                    "World Tag Team Championship nine times from 1985 to 2019. The team entered the "
                    "WWE Hall of Fame in 2017.",
        sameAs=["https://en.wikipedia.org/wiki/Robert_Gibson_(wrestler)"],
    ),
)
