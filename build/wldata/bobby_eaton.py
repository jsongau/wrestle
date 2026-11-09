# -*- coding: utf-8 -*-
"""Bobby Eaton - dossier data.

Compiled November 9, 2026, from data/bobby-eaton.md (every fact there carries a
URL). New page; there was no old page to harvest. He died on August 4, 2021, at
home in Nashville, at 62. No cause was officially reported, so none is printed.
The "now" fields describe legacy only: his halls of fame and the tributes.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No walk-out band. No entrance theme was confirmed in an opened source.
  * No social links and no WWE.com profile. Neither was found for him.
  * "Alabama Hall of Fame" is not printed. The brief asked for it, but no
    Alabama induction appears in Wikipedia's honors list or in any search run
    on 2026-11-09. Flagged in the .md.
  * Undated or result-less bouts (the 1976 debut, the 1987 US Tag win, the 1987
    Crockett Cup semifinal, the 2008 NWA 60th match, the 2016 battle royal) are
    in the timeline and the rail, not the record table.
  * Signature cards carry a Meltzer rating only for the 1992 WarGames, the one
    Eaton match on Wikipedia's five-star list. The rest show a dash.
  * The Midnight Express tag-team page is linked by the prose auto-linker at its
    first mention, which is the overview; the factions slot names the team again.
  * Chris Benoit (a 1990s WCW opponent) is not mentioned. Not career-defining.
"""

ROWS = [
    # ---- Jim Crockett Promotions / NWA, the Condrey era
    dict(result="L", date="1985-11-28", promo="NWA", type="tag",
         event="Starrcade '85", opponent="Jimmy Valiant & Miss Atlanta Lively",
         stip="Atlanta Street Fight, with Dennis Condrey; Lively pinned Eaton off the top rope", title=""),
    dict(result="W", date="1986-02-02", promo="NWA", type="tag", landmark=True,
         event="Superstars on the Superstation, Atlanta", opponent="Rock 'n' Roll Express",
         stip="With Condrey; first world tag title (some sources say February 7)",
         title="NWA World Tag Team"),
    dict(result="L", date="1986-08-16", promo="NWA", type="tag",
         event="House show, Philadelphia", opponent="Rock 'n' Roll Express",
         stip="Title change after 195 days", title="NWA World Tag Team"),
    dict(result="L", date="1986-11-27", promo="NWA", type="tag", landmark=True,
         event="Starrcade '86", opponent="The Road Warriors",
         stip="Scaffold match, 20 feet above the ring; Cornette hurt his knee in the fall", title=""),
    # ---- the Stan Lane era
    dict(result="L", date="1987-11-26", promo="NWA", type="tag", landmark=True,
         event="Starrcade '87", opponent="Rock 'n' Roll Express",
         stip="Scaffold match with Stan Lane, non-title (one source says the Express won)", title=""),
    dict(result="W", date="1988-09-10", promo="NWA", type="tag", landmark=True,
         event="House show, Philadelphia", opponent="Arn Anderson & Tully Blanchard",
         stip="With Lane; second world tag title", title="NWA World Tag Team"),
    dict(result="L", date="1988-10-29", promo="NWA", type="tag",
         event="Title change", opponent="The Road Warriors",
         stip="Reign ends after 49 days", title="NWA World Tag Team"),
    dict(result="W", date="1988-12-26", promo="NWA", type="tag",
         event="Starrcade '88", opponent="Dennis Condrey & Randy Rose",
         stip="Against the Original Midnight Express; Lane pinned Rose", title=""),
    dict(result="W", date="1989-07-23", promo="WCW", type="tag",
         event="The Great American Bash 1989", opponent="The Fabulous Freebirds & Samoan SWAT Team",
         stip="WarGames, with Lane, the Road Warriors and Steve Williams, 22:18", title=""),
    dict(result="W", date="1990-05-19", promo="WCW", type="tag", landmark=True,
         event="Capital Combat", opponent="Brian Pillman & Tom Zenk",
         stip="With Lane; their third US tag reign", title="NWA United States Tag Team"),
    dict(result="L", date="1990-08-24", promo="WCW", type="tag",
         event="East Rutherford, NJ", opponent="The Steiner Brothers",
         stip="Title change", title="NWA United States Tag Team"),
    dict(result="L", date="1990-10-27", promo="WCW", type="tag",
         event="Halloween Havoc 1990", opponent="Tommy Rich & Ricky Morton",
         stip="The last pay-per-view before Cornette and Lane quit", title=""),
    # ---- WCW singles and the Dangerous Alliance
    dict(result="W", date="1991-05-19", promo="WCW", landmark=True,
         event="SuperBrawl I", opponent="Arn Anderson",
         stip="Pinfall, 11:50; his first major singles title", title="WCW World Television"),
    dict(result="L", date="1991-06-03", promo="WCW", landmark=True,
         event="WCW TV taping (aired June 29)", opponent="Stunning Steve Austin",
         stip="Title change; Austin's first WCW singles title", title="WCW World Television"),
    dict(result="L", date="1991-06-12", promo="WCW",
         event="Clash of the Champions XV", opponent="Ric Flair",
         stip="Two out of three falls; Eaton pinned Flair in the first fall", title=""),
    dict(result="W", date="1991-10-27", promo="WCW",
         event="Halloween Havoc 1991", opponent="Terry Taylor",
         stip="Billed as Terrance Taylor, with Alexandra York; 16:00", title=""),
    dict(result="W", date="1992-01-16", promo="WCW", type="tag", landmark=True,
         event="House show, Jacksonville", opponent="Ricky Steamboat & Dustin Rhodes",
         stip="With Arn Anderson; third world tag title, third partner", title="WCW World Tag Team"),
    dict(result="W", date="1992-02-29", promo="WCW", type="tag",
         event="SuperBrawl II", opponent="The Steiner Brothers",
         stip="Disqualification after a reversed pinfall, 20:06; titles retained",
         title="WCW World Tag Team"),
    dict(result="L", date="1992-05-03", promo="WCW", type="tag",
         event="Title change", opponent="The Steiner Brothers",
         stip="Reign ends after 108 days", title="WCW World Tag Team"),
    dict(result="L", date="1992-05-17", promo="WCW", type="tag", landmark=True,
         event="WrestleWar 1992", opponent="Sting's Squadron",
         stip="Double-ring WarGames for the Dangerous Alliance; five stars from Dave Meltzer", title=""),
    # ---- later years
    dict(result="L", date="2003-08-13", promo="TNA",
         event="TNA weekly pay-per-view", opponent="Kid Kash",
         stip="One-night appearance", title=""),
    dict(result="L", date="2015-10-23", promo="IND", landmark=True,
         event="Independent show", opponent="Ricky Morton",
         stip="The match that closed the Rock 'n' Roll Express feud", title=""),
]

DATA = dict(
    slug="bobby-eaton",
    name="Bobby Eaton",
    realname="Bobby Lee Eaton",
    epithet="Beautiful Bobby",
    hook="Record, Titles & the Midnight Express",
    art="bobby-eaton",

    meta_desc=("\"Beautiful\" Bobby Eaton of the Midnight Express: three NWA/WCW World Tag Team "
               "titles with Dennis Condrey, Stan Lane and Arn Anderson, three US Tag titles, the "
               "Rock 'n' Roll Express rivalry, the 1991 WCW TV title. Sourced record, 1958 to 2021."),
    og_desc=("Bobby Eaton: Jim Cornette's Midnight Express, the Starrcade scaffold matches, the "
             "TV title win over Arn Anderson and the Dangerous Alliance, all sourced."),
    tw_desc="Bobby Eaton: world tag champion with three different partners and the wrestler other wrestlers studied.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1976",
    height_imp="6&#8242;0&#8243;",
    weight_lb="233",
    vitals_tagline="Alabama Jam",
    support_note="Team &middot; Tributes &middot; Read",
    sp_items=[
        dict(ic="MX", title="The Midnight Express", sub="Team page · Wrestle Lore",
             tag="Read", href="/tag-teams/the-midnight-express/"),
        dict(ic="RR", title="The Rock 'n' Roll Express", sub="The rivals · Wrestle Lore",
             tag="Read", href="/tag-teams/the-rock-n-roll-express/"),
        dict(ic="TR", title="Tributes, August 2021", sub="WWE, AEW, NWA, Impact · Wrestling Inc.",
             tag="Read", href="https://www.wrestlinginc.com/news/2021/08/wwe-aew-impact-ric-flair-edge-and-many-others-pay-tribute-to-bobby-eaton"),
        dict(ic="SI", title="Obituary", sub="Sports Illustrated", tag="Read", charity=True,
             href="https://www.si.com/wrestling/2021/08/05/bobby-eaton-midnight-express-death"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="The Midnight Express &middot; three world tag titles, three partners &middot; 1991 TV champion",
    hero_tag="Huntsville, Alabama &middot; <em>Mid-America &middot; Memphis &middot; Mid-South &middot; "
             "Crockett &middot; WCW &middot; 1976&ndash;2016</em>",
    now_label="1958&ndash;2021",
    now_bold="Died August 4, 2021, at 62",
    now_tail=(" &middot; at home in Nashville &middot; NWA Hall of Fame 2008, Observer Hall of Fame "
              "2009, Professional Wrestling Hall of Fame 2019 &middot; not in the WWE Hall of Fame "
              "as of November 2026"),
    hstats=[
        dict(value="3",  x=True,  label="World Tag Titles"),
        dict(value="3",  x=True,  label="US Tag Titles"),
        dict(value="4",  x=True,  label="Observer Most Underrated"),
        dict(value="40", x=False, label="Years in the Ring"),
    ],
    ghost_link="From Tojo Yamamoto's trainee to the best half of the best tag team",
    vlabel="Est. 1976 &middot; Huntsville, Alabama",
    mono="BE",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Bobby Eaton</b> was the working half of the Midnight Express, the tag team Jim "
        "Cornette managed and the one wrestlers still study. With Dennis Condrey and then Stan "
        "Lane he won the NWA World Tag Team Championship twice, and in 1992 he won the WCW "
        "version a third time beside Arn Anderson. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">world tag team title reigns, each with a different partner: Condrey, Lane, Anderson</span></span>'
        "Three reigns with three partners is the short version of his reputation. The partners "
        "changed and the matches stayed good. The Wrestling Observer named him its Most Underrated "
        "wrestler four times, and the Express was its Tag Team of the Year in 1986, 1987 and 1988.",

        "He was born in Huntsville, Alabama, on August 14, 1958, trained under Tojo Yamamoto, and "
        "debuted in NWA Mid-America in May 1976 at 17, losing to Bearcat Wright as a last-minute "
        "substitute. His first title came in 1978 with Lanny Poffo. In Memphis he teamed with "
        "Sweet Brown Sugar, later known as Koko B. Ware, as the New Wave, and won the AWA Southern "
        "tag titles. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">1983</span>'
        '<span class="pull-cap">the talent trade that sent him to Mid-South, Dennis Condrey and Jim Cornette</span></span>'
        "A 1983 talent trade sent him to Mid-South Wrestling, where he joined Condrey under "
        "Cornette and became &ldquo;Beautiful&rdquo; Bobby. The team's war with the Rock 'n' Roll "
        "Express started there and ran, on and off, for 31 years. It ended on October 23, 2015, "
        "when Ricky Morton beat him.",

        "In Jim Crockett Promotions the Express took the NWA World Tag Team titles from the Rock "
        "'n' Roll Express in February 1986. When Condrey left in March 1987, Lane replaced him, "
        "and the new team won the NWA United States Tag Team title three times and the world tag "
        "titles from Arn Anderson and Tully Blanchard on September 10, 1988. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">11:50</span>'
        '<span class="pull-cap">the SuperBrawl I win over Arn Anderson for the WCW World Television title, May 19, 1991</span></span>'
        "Cornette and Lane quit WCW in October 1990. Eaton stayed for his family and moved into "
        "singles. He beat Anderson in 11:50 for the WCW World Television Championship at "
        "SuperBrawl I on May 19, 1991, lost it to Stunning Steve Austin two weeks later, then "
        "joined Paul E. Dangerously's Dangerous Alliance and won the world tag titles with "
        "Anderson on January 16, 1992.",

        "One match gets misremembered. The scaffold match at Starrcade '86, on November 27, 1986, "
        "was against the Road Warriors, not the Rock 'n' Roll Express. That was the night Cornette "
        "fell from the scaffold and hurt his knee. The Midnight Express met the Rock 'n' Roll "
        "Express on a scaffold a year later, at Starrcade '87 in Chicago. The event's results list "
        "that one as a Rock 'n' Roll Express win, though one account says the reverse.",

        "Later he worked as Earl Robert Eaton of the Blue Bloods, teamed with Sabu in ECW in 1994, "
        "trained wrestlers for the WWF from 2001 to 2002, and wrestled his last match on March 19, "
        "2016, in a battle royal in Fayetteville, North Carolina. His wife Donna died on June 26, "
        "2021. Bobby Eaton died in his sleep at home in Nashville on August 4, 2021, ten days "
        "before his 63rd birthday. No cause was reported. WWE, AEW, the NWA and Impact all issued "
        "statements. Edge wrote that anyone who had studied wrestling with real attention had "
        "studied Bobby Eaton. He is in the NWA, Wrestling Observer, Memphis and Professional "
        "Wrestling halls of fame. He is not in WWE's.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NWA", "WCW", "TNA", "IND"],
        promo_labels={"NWA": "Crockett / NWA", "WCW": "WCW", "TNA": "TNA", "IND": "Independents"},
        stats=[
            ("3&times;", "World tag titles"),
            ("3&times;", "US tag titles"),
            ("1&times;", "WCW TV title"),
            ("1986",     "First world title"),
            ("1992",     "WarGames, five stars"),
            ("2016",     "Last match"),
        ],
        lead=("Twenty-two documented bouts and title changes from 1985 to 2015, a highlight subset and "
              "not a career count. No career win&ndash;loss total is published because none was "
              "verified. Bouts with no confirmed opponent or result, including his 1976 debut and his "
              "2016 last match, are in the timeline instead. Filter by promotion or match type, tap a "
              "column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the reputation rests on. The one rating is Dave Meltzer&rsquo;s, from "
                    "Wikipedia&rsquo;s list of five-star matches. The other cards show a dash instead "
                    "of an invented number."),
    signature=[
        dict(rating="5.0", event="WrestleWar 1992", opponent="Sting's Squadron",
             stip="Double-ring WarGames for the Dangerous Alliance"),
        dict(rating="&mdash;", event="Starrcade '86", opponent="The Road Warriors",
             stip="The scaffold match, 20 feet above the ring"),
        dict(rating="&mdash;", event="Starrcade '87", opponent="Rock 'n' Roll Express",
             stip="The rivals, on a scaffold, in Chicago"),
        dict(rating="&mdash;", event="SuperBrawl I", opponent="Arn Anderson",
             stip="WCW World Television Championship, 11:50"),
        dict(rating="&mdash;", event="Clash of the Champions XV", opponent="Ric Flair",
             stip="Two out of three falls; Eaton took the first"),
        dict(rating="&mdash;", event="SuperBrawl II", opponent="The Steiner Brothers",
             stip="WCW World Tag Team Championship, 20:06"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "NWA/WCW World Tag"),
            ("3&times;", "NWA US Tag"),
            ("1&times;", "WCW TV"),
            ("4",        "Halls of fame"),
        ],
        lead=("He never held a singles world title. He won almost everything a tag team can win, "
              "with whoever stood beside him, and one major singles belt in 1991."),
        rows=[
            dict(ic="WT", name="NWA / WCW World Tag Team Championship", count="3",
                 sub="With Dennis Condrey, February 2, 1986, from the Rock 'n' Roll Express, 195 days "
                     "&middot; with Stan Lane, September 10, 1988, from Arn Anderson and Tully "
                     "Blanchard, 49 days &middot; with Arn Anderson, January 16, 1992, from Ricky "
                     "Steamboat and Dustin Rhodes, 108 days"),
            dict(ic="US", name="NWA United States Tag Team Championship", count="3",
                 sub="All with Stan Lane &middot; first won May 16, 1987 &middot; last won May 19, "
                     "1990 at Capital Combat from Brian Pillman and Tom Zenk, lost to the Steiner "
                     "Brothers August 24, 1990"),
            dict(ic="TV", name="WCW World Television Championship", count="1",
                 sub="Beat Arn Anderson at SuperBrawl I, May 19, 1991 &middot; lost to Stunning Steve "
                     "Austin in a match taped June 3, 1991"),
            dict(ic="MS", name="Mid-South Tag Team Championship", count="2",
                 sub="With Dennis Condrey, Mid-South Wrestling, 1983&ndash;1984"),
            dict(ic="AM", name="NWA American Tag Team Championship (WCCW)", count="1",
                 sub="With Condrey, January 1985, from the Fantastics"),
            dict(ic="AS", name="AWA Southern Tag Team Championship (CWA)", count="4",
                 sub="Twice with Sweet Brown Sugar as the New Wave, twice with Duke Myers, per "
                     "Wikipedia&rsquo;s honors list; its text counts three New Wave reigns"),
            dict(ic="CW", name="CWA World Heavyweight Championship", count="1",
                 sub="Memphis"),
            dict(ic="MA", name="NWA Mid-America titles", count="12",
                 sub="Heavyweight &times;5, Tag Team &times;6 (the first with Lanny Poffo in 1978, "
                     "three with George Gulas as the Jet Set), Television &times;1"),
            dict(ic="6M", name="NWA World Six-Man Tag Team Championship", count="4",
                 sub="Mid-America"),
            dict(ic="SM", name="SMW Beat the Champ Television Championship", count="1",
                 sub="Smoky Mountain Wrestling, 1992&ndash;1993"),
            dict(ic="HOF", name="Halls of fame", count="4",
                 sub="NWA (2008) &middot; Wrestling Observer, with Condrey and Lane (2009) &middot; "
                     "Memphis (2017) &middot; Professional Wrestling Hall of Fame, with Condrey and "
                     "Randy Rose (2019)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He made every partner look better, and every partner said so.",
        cards=[
            dict(era="CWA &middot; early 1980s",
                 name="The New Wave",
                 members="Bobby Eaton, Sweet Brown Sugar (Koko B. Ware)",
                 desc="His Memphis team. They won the AWA Southern tag titles, and the act ended when "
                      "Eaton forced Sugar out of town in a loser-leaves-town match."),
            dict(era="Mid-South, WCCW, Crockett &middot; 1983&ndash;1987",
                 name="The Midnight Express",
                 members="Bobby Eaton, Dennis Condrey; managed by Jim Cornette",
                 desc="Two Mid-South tag reigns, the WCCW American tag title, and the NWA World Tag "
                      "Team title in 1986. Condrey left in March 1987. He died in March 2026."),
            dict(era="Crockett &amp; WCW &middot; 1987&ndash;1990",
                 name="The Midnight Express, second edition",
                 members="Bobby Eaton, Stan Lane; managed by Jim Cornette",
                 desc="Three US tag reigns and a 1988 world tag title. The team broke up in October "
                      "1990 when Cornette and Lane quit WCW."),
            dict(era="WCW &middot; 1991&ndash;1992",
                 name="The Dangerous Alliance",
                 members="Paul E. Dangerously's group, with Rick Rude, Arn Anderson and Eaton",
                 desc="Eaton and Anderson held the WCW World Tag Team title for 108 days. The group "
                      "lost the five-star WarGames at WrestleWar 1992."),
            dict(era="WCW &middot; mid-1990s",
                 name="Bad Attitude, then the Blue Bloods",
                 members="With Steve Keirn; then Lord Steven Regal and Dave Taylor",
                 desc="After his WCW rehiring he teamed with Keirn, then became Earl Robert Eaton, a "
                      "mock English aristocrat billed from Stoke-on-Trent."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="The name changed twice. The work did not.",
        cards=[
            dict(mono="BE", era="Mid-America &middot; Memphis &middot; 1976&ndash;1983", name="The Huntsville kid",
                 desc="A Tojo Yamamoto trainee who debuted at 17. The Jet Set with George Gulas, the "
                      "New Wave with Sweet Brown Sugar, and a CWA world title."),
            dict(mono="BB", era="Mid-South to WCW &middot; 1983&ndash;1990", name="&ldquo;Beautiful&rdquo; Bobby",
                 desc="The Midnight Express under Jim Cornette. The nickname came with the team in "
                      "1983, and so did the Alabama Jam, his diving legdrop."),
            dict(mono="TV", era="WCW &middot; 1990&ndash;1992", name="The singles star",
                 desc="TV champion over Arn Anderson, a first fall over Ric Flair, and a world tag "
                      "title inside the Dangerous Alliance."),
            dict(mono="ER", era="WCW &middot; 1996", name="Earl Robert Eaton",
                 desc="A Blue Blood beside Lord Steven Regal. The Alabama Jam became the Tower of "
                      "London."),
            dict(mono="TR", era="2001&ndash;2016", name="The teacher",
                 desc="WWF developmental trainer, MCW camps with Ricky Morton, and indie reunions of "
                      "the Midnight Express until his last match in 2016."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Forty years, from a substitute's loss in 1976 to a battle royal in 2016.",
        rows=[
            dict(year="1976", title="Debut at 17",
                 desc="Trained by Tojo Yamamoto, he debuts in NWA Mid-America in May as a last-minute "
                      "substitute against Bearcat Wright."),
            dict(year="1978", title="First title",
                 desc="Wins the NWA Mid-America Tag Team title with Lanny Poffo."),
            dict(year="1979", title="Heel turn and back",
                 desc="Feuds with Chris Colt, joins Tojo Yamamoto's group at year's end, then turns "
                      "face again."),
            dict(year="1983", title="The Midnight Express",
                 desc="After the New Wave in Memphis, a talent trade sends him to Mid-South, where he "
                      "teams with Dennis Condrey under Jim Cornette."),
            dict(year="1985", title="World Class, then Crockett",
                 desc="Wins the NWA American tag title from the Fantastics in January, joins Jim "
                      "Crockett Promotions in June, and loses a street fight at Starrcade on November 28."),
            dict(year="1986", title="World tag champions",
                 desc="Takes the NWA World Tag Team title from the Rock 'n' Roll Express in February, "
                      "loses it back on August 16, and loses the Starrcade scaffold match to the Road "
                      "Warriors on November 27."),
            dict(year="1987", title="Stan Lane arrives",
                 desc="Condrey leaves in March. Eaton and Lane reach the Crockett Cup semifinals on "
                      "April 11, win the US tag title on May 16, and lose the Starrcade scaffold match "
                      "to the Rock 'n' Roll Express on November 26."),
            dict(year="1988", title="Second world tag title",
                 desc="Beats Arn Anderson and Tully Blanchard on September 10, loses to the Road "
                      "Warriors on October 29, and beats the Original Midnight Express at Starrcade."),
            dict(year="1989", title="WarGames winners",
                 desc="Wins the July 23 WarGames at the Great American Bash with Lane, the Road "
                      "Warriors and Steve Williams."),
            dict(year="1990", title="The split",
                 desc="Wins the US tag title at Capital Combat on May 19 and loses it to the Steiner "
                      "Brothers on August 24. Cornette and Lane quit after Halloween Havoc. Eaton stays."),
            dict(year="1991", title="Television champion",
                 desc="Beats Arn Anderson at SuperBrawl I on May 19, loses to Stunning Steve Austin in a "
                      "match taped June 3, takes a fall from Ric Flair at Clash XV, and joins the "
                      "Dangerous Alliance."),
            dict(year="1992", title="Third world tag title",
                 desc="Wins the WCW World Tag Team title with Anderson on January 16 and loses it to the "
                      "Steiners on May 3. Bill Watts later releases him in budget cuts."),
            dict(year="1993", title="Smoky Mountain and New Japan",
                 desc="Wins SMW's Beat the Champ TV title, tours New Japan, and returns to WCW under "
                      "Eric Bischoff."),
            dict(year="1994", title="ECW",
                 desc="Teams with Sabu in ECW and with Steve Keirn as Bad Attitude in WCW."),
            dict(year="1996", title="Earl Robert Eaton",
                 desc="Joins the Blue Bloods with Lord Steven Regal and Dave Taylor."),
            dict(year="2000", title="Released by WCW",
                 desc="Leaves in March after motion capture work for WCW Mayhem; returns briefly to "
                      "ECW in July."),
            dict(year="2001", title="WWF trainer",
                 desc="Signs in January to train at Power Pro, Ohio Valley Wrestling and Heartland "
                      "Wrestling Association; released in 2002."),
            dict(year="2003", title="TNA and a new Express",
                 desc="Loses to Kid Kash in a one-night TNA appearance on August 13 and teams with "
                      "Rikki Nelson as a Midnight Express in NWA Mid-Atlantic."),
            dict(year="2008", title="NWA 60th Anniversary",
                 desc="The Midnight Express faces the Rock 'n' Roll Express in Atlanta on June 7."),
            dict(year="2015", title="The feud ends",
                 desc="Loses to Ricky Morton on October 23, closing the rivalry that began in "
                      "Mid-South in 1984."),
            dict(year="2016", title="Last match",
                 desc="A 15-man battle royal in Fayetteville, North Carolina, on March 19."),
            dict(year="2021", title="Death",
                 desc="His wife Donna dies on June 26. He dies at home in Nashville on August 4, at 62. "
                      "His memorial service is held on August 24 in Antioch, Tennessee."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams that made the Midnight Express, and the ones it made.",
        cards=[
            dict(name="Rock 'n' Roll Express",
                 desc="From Mid-South in 1984 to an indie ring in 2015. They traded the NWA World Tag "
                      "Team title in 1986, met on a scaffold at Starrcade '87, and Ricky Morton closed "
                      "it out with a win over Eaton on October 23, 2015."),
            dict(name="The Road Warriors",
                 desc="Beat Eaton and Condrey in the Starrcade '86 scaffold match and took the world "
                      "tag titles from Eaton and Lane on October 29, 1988. They were partners in the "
                      "1989 WarGames."),
            dict(name="The Fantastics",
                 desc="Bobby Fulton and Tommy Rogers. The WCCW feud that won the Express the American "
                      "tag title in 1985, renewed in 1988 for the Observer's Feud of the Year."),
            dict(name="The Original Midnight Express",
                 desc="Dennis Condrey and Randy Rose, with Paul E. Dangerously, in 1988. Eaton and Lane "
                      "beat them at Starrcade '88."),
            dict(name="The Steiner Brothers",
                 desc="Took the US tag titles in 1990 and the WCW World tag titles from Eaton and "
                      "Anderson on May 3, 1992, after losing to them by disqualification at SuperBrawl II."),
            dict(name="Arn Anderson", slug="arn-anderson",
                 desc="Eaton beat him for the TV title at SuperBrawl I. Eight months later they were "
                      "world tag champions together. Anderson attended his memorial in 2021."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Legacy &amp; Tributes",
        lead="The peers said it plainest.",
        rows=[
            dict(when="1999&ndash;2000", title="WCW Mayhem", kind="Game",
                 desc="He did motion capture work for the WCW video game before his release."),
            dict(when="2001&ndash;02", title="WWF developmental", kind="Coaching",
                 desc="Trainer at Power Pro Wrestling, Ohio Valley Wrestling and Heartland Wrestling "
                      "Association."),
            dict(when="2000s", title="MCW training camps", kind="Coaching",
                 desc="Ran camps with Ricky Morton for MCW. Mickie James was one of the trainees."),
            dict(when="2009&ndash;19", title="Halls of fame", kind="Honor",
                 desc="Wrestling Observer (2009), Memphis (2017) and the Professional Wrestling Hall of "
                      "Fame (2019), after the NWA's in 2008."),
            dict(when="Aug 5, 2021", title="Statements", kind="Tribute",
                 desc="WWE, AEW, the NWA and Impact. Ric Flair called the Express one of the greatest "
                      "tag teams in history; Samoa Joe called Eaton a master of the craft."),
            dict(when="Aug 24, 2021", title="Memorial service", kind="Tribute",
                 desc="Antioch, Tennessee. Stan Lane, Tom Prichard, Jim Cornette, Arn Anderson, Charles "
                      "Robinson and Bill Dundee attended."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("3", "Partners, 3 world tag titles"),
            ("4", "Most Underrated awards"),
            ("27", "PWI 500 rank, 1992"),
        ],
        rows=[
            dict(name="World tag champion with three different partners",
                 sub="Dennis Condrey (1986), Stan Lane (1988) and Arn Anderson (1992)."),
            dict(name="Three Observer Tag Team of the Year awards in a row",
                 sub="1986 with Condrey; 1987 and 1988 with Lane."),
            dict(name="Wrestling Observer Most Underrated, four times",
                 sub="1985, 1986, 1990 and 1993."),
            dict(name="Part of a five-star match",
                 sub="WarGames at WrestleWar 1992, on Dave Meltzer's list. It was a loss."),
            dict(name="Pinned Ric Flair",
                 sub="The first fall at Clash of the Champions XV, June 12, 1991. Flair won the match."),
            dict(name="No. 27 in the 1992 PWI 500",
                 sub="And No. 91 in the PWI Years 500 (2003)."),
            dict(name="Credited with 53 tag titles beside Condrey",
                 sub="Wikipedia calls it a record. Only one source makes the claim, so this page "
                     "repeats it as a credit, not a fact."),
            dict(name="Forty years in the ring",
                 sub="May 1976 to March 19, 2016."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. One 1991 award "
                  "went the other way: the Observer's Worst Worked Match of the Year, a tag match with "
                  "P.N. News against Terry Taylor and Steve Austin."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Bobby_Eaton"),
        dict(k="Wikipedia", v="The Midnight Express",
             href="https://en.wikipedia.org/wiki/The_Midnight_Express_(professional_wrestling)"),
        dict(k="Sports Illustrated", v="Obituary, August 5, 2021",
             href="https://www.si.com/wrestling/2021/08/05/bobby-eaton-midnight-express-death"),
        dict(k="Wrestling Inc.", v="Death reported at 62",
             href="https://www.wrestlinginc.com/news/2021/08/pro-wrestling-legend-bobby-eaton-passes-away-at-age-62"),
        dict(k="Wrestling Inc.", v="WWE, AEW, NWA and Impact tributes",
             href="https://www.wrestlinginc.com/news/2021/08/wwe-aew-impact-ric-flair-edge-and-many-others-pay-tribute-to-bobby-eaton"),
        dict(k="Wikipedia", v="World tag champions list",
             href="https://en.wikipedia.org/wiki/List_of_WCW_World_Tag_Team_Champions"),
        dict(k="Wrestle Lore", v="The Midnight Express", href="/tag-teams/the-midnight-express/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/bobby-eaton.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="When did Bobby Eaton die?",
            a="On August 4, 2021, at his home in Nashville, Tennessee. He was 62, ten days short of "
              "his 63rd birthday. He died in his sleep. No cause was officially reported. His wife "
              "Donna had died on June 26, 2021.",
            q_ld="When did Bobby Eaton die?",
            a_ld="Bobby Eaton died on August 4, 2021, at his home in Nashville, Tennessee, at the age "
                 "of 62. He died in his sleep, and no cause of death was officially reported."),
        dict(
            q="Who were Bobby Eaton's partners in the Midnight Express?",
            a="Dennis Condrey from 1983 to March 1987, then Stan Lane from 1987 to October 1990, both "
              "managed by Jim Cornette. In 2003 he also teamed with Rikki Nelson under the name, and "
              "he reunited with Condrey, sometimes with Lane, from 2004 to 2011.",
            q_ld="Who were Bobby Eaton's partners in the Midnight Express?",
            a_ld="Bobby Eaton teamed with Dennis Condrey in the Midnight Express from 1983 to 1987 and "
                 "with Stan Lane from 1987 to 1990, with Jim Cornette as manager. He later worked "
                 "reunion dates with Condrey and Lane."),
        dict(
            q="How many world tag team titles did Bobby Eaton win?",
            a="Three NWA/WCW World Tag Team Championship reigns, each with a different partner: with "
              "Dennis Condrey from February 1986, with Stan Lane from September 10, 1988, and with "
              "Arn Anderson from January 16, 1992.",
            q_ld="How many times did Bobby Eaton win the NWA/WCW World Tag Team Championship?",
            a_ld="Bobby Eaton won the NWA/WCW World Tag Team Championship three times: with Dennis "
                 "Condrey in February 1986, with Stan Lane on September 10, 1988, and with Arn "
                 "Anderson on January 16, 1992."),
        dict(
            q="Who did the Midnight Express face in the Starrcade '86 scaffold match?",
            a="The Road Warriors, on November 27, 1986. The Road Warriors won. Jim Cornette fell from "
              "the scaffold and hurt his knee. The scaffold match against the Rock 'n' Roll Express "
              "was a year later, at Starrcade '87.",
            q_ld="Who did the Midnight Express face in the Starrcade 1986 scaffold match?",
            a_ld="At Starrcade 1986, on November 27, 1986, the Midnight Express (Bobby Eaton and "
                 "Dennis Condrey) lost a scaffold match to the Road Warriors. Their scaffold match "
                 "with the Rock 'n' Roll Express was at Starrcade 1987."),
        dict(
            q="When did Bobby Eaton win the WCW Television Championship?",
            a="At SuperBrawl I on May 19, 1991, when he beat Arn Anderson in 11:50. He lost the title "
              "to Stunning Steve Austin in a match taped June 3, 1991 and aired June 29.",
            q_ld="When did Bobby Eaton win the WCW World Television Championship?",
            a_ld="Bobby Eaton won the WCW World Television Championship by beating Arn Anderson at "
                 "SuperBrawl I on May 19, 1991. He lost it to Steve Austin in a match taped June 3, "
                 "1991."),
        dict(
            q="Was Bobby Eaton in the Dangerous Alliance?",
            a="Yes. He joined Paul E. Dangerously's group in late 1991 and won the WCW World Tag Team "
              "title with Arn Anderson on January 16, 1992. The Alliance lost the WarGames match at "
              "WrestleWar on May 17, 1992, which Dave Meltzer rated five stars.",
            q_ld="Was Bobby Eaton a member of the Dangerous Alliance?",
            a_ld="Yes. Bobby Eaton joined Paul E. Dangerously's Dangerous Alliance in WCW in late 1991, "
                 "won the WCW World Tag Team Championship with Arn Anderson in January 1992, and "
                 "wrestled in the five-star WarGames match at WrestleWar 1992."),
        dict(
            q="Is Bobby Eaton in the WWE Hall of Fame?",
            a="No, not as of November 2026. He is in the NWA Hall of Fame (2008), the Wrestling "
              "Observer Hall of Fame (2009), the Memphis Wrestling Hall of Fame (2017) and the "
              "Professional Wrestling Hall of Fame (2019). FTR's Dax Harwood has publicly urged WWE "
              "to induct the Midnight Express.",
            q_ld="Is Bobby Eaton in the WWE Hall of Fame?",
            a_ld="No. As of November 2026 Bobby Eaton has not been inducted into the WWE Hall of Fame. "
                 "He is in the NWA Hall of Fame, the Wrestling Observer Newsletter Hall of Fame, the "
                 "Memphis Wrestling Hall of Fame and the Professional Wrestling Hall of Fame."),
        dict(
            q="What was Bobby Eaton's finishing move?",
            a="The Alabama Jam, a diving legdrop named for his home state. As Earl Robert Eaton he "
              "called it the Tower of London. He also used a spinning neckbreaker and an armbar DDT "
              "called Divorce Court.",
            q_ld="What was Bobby Eaton's finishing move?",
            a_ld="Bobby Eaton's finishing move was the Alabama Jam, a diving legdrop."),
        dict(
            q="Why did the Midnight Express break up in 1990?",
            a="In late October 1990 the team was left off one set of WCW tapings and booked to lose "
              "four matches at the next. Jim Cornette and Stan Lane quit after confronting Ole "
              "Anderson. Eaton stayed with WCW for family reasons.",
            q_ld="Why did the Midnight Express break up in 1990?",
            a_ld="The Midnight Express split in October 1990 after a booking dispute in WCW. Jim "
                 "Cornette and Stan Lane quit, and Bobby Eaton stayed with the company for family "
                 "reasons."),
        dict(
            q="When was Bobby Eaton's last match?",
            a="March 19, 2016, a 15-man battle royal in Fayetteville, North Carolina. A few months "
              "earlier, on October 23, 2015, Ricky Morton beat him in the match that closed the Rock "
              "'n' Roll Express feud.",
            q_ld="When was Bobby Eaton's last match?",
            a_ld="Bobby Eaton's final match was a 15-man battle royal in Fayetteville, North Carolina, "
                 "on March 19, 2016."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Bobby Lee Eaton"),
        dict(label="Born", value="August 14, 1958", sub="Huntsville, Alabama"),
        dict(label="Died", value="August 4, 2021",
             sub="Nashville, Tennessee &middot; age 62 &middot; no cause reported"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm &middot; as billed, per Wikipedia"),
        dict(label="Weight", value="233 lb", sub="106 kg &middot; as billed"),
        dict(label="Trained by", value="Tojo Yamamoto"),
        dict(label="Debut", value="May 1976", sub="NWA Mid-America, at 17, vs Bearcat Wright"),
        dict(label="Last match", value="March 19, 2016", sub="15-man battle royal, Fayetteville, NC"),
        dict(label="Manager", value="Jim Cornette", sub="the Midnight Express, 1983&ndash;1990"),
        dict(label="Finisher", value="Alabama Jam", sub="diving legdrop"),
        dict(label="Hall of Fame", value="NWA &middot; Observer &middot; Memphis &middot; PWHF",
             sub="2008, 2009, 2017, 2019 &middot; not WWE"),
        dict(label="Also known as", value="Beautiful Bobby &middot; Earl Robert Eaton"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1958-08-14",
    bornplace="Huntsville, Alabama, United States",
    nationality="United States",
    height_cm=183,
    weight_kg=106,
    ld=dict(
        alternateName=["Beautiful Bobby Eaton", "Bobby Lee Eaton", "Earl Robert Eaton"],
        award=["NWA/WCW World Tag Team Championship (3 reigns, with Dennis Condrey, Stan Lane and Arn Anderson)",
               "NWA United States Tag Team Championship (3 reigns, with Stan Lane)",
               "WCW World Television Championship (1 reign, 1991)",
               "Mid-South Tag Team Championship (2 reigns, with Dennis Condrey)",
               "NWA American Tag Team Championship (1 reign, with Dennis Condrey)",
               "CWA World Heavyweight Championship (1 reign)",
               "NWA Hall of Fame (2008)",
               "Wrestling Observer Newsletter Hall of Fame (2009)",
               "Memphis Wrestling Hall of Fame (2017)",
               "Professional Wrestling Hall of Fame (2019)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "Jim Crockett Promotions",
                    "World Championship Wrestling", "Mid-South Wrestling"],
        description="Bobby Eaton (1958-2021) was an American professional wrestler known as "
                    "Beautiful Bobby, a member of the Midnight Express tag team managed by Jim "
                    "Cornette. He won the NWA/WCW World Tag Team Championship three times with "
                    "Dennis Condrey, Stan Lane and Arn Anderson, the NWA United States Tag Team "
                    "Championship three times with Lane, and the WCW World Television Championship "
                    "in 1991. He died on August 4, 2021, in Nashville, Tennessee.",
        sameAs=["https://en.wikipedia.org/wiki/Bobby_Eaton"],
    ),
)
