# -*- coding: utf-8 -*-
"""Mark Briscoe - dossier data.

Compiled November 16, 2026, FROM data/mark-briscoe.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: as of 2026-11-16 he is an AEW wrestler who
has been out injured since his July 1, 2026 AEW World Championship loss to MJF
on Dynamite. On October 18, 2026 Dave Meltzer said he "is not ready yet" with no
timetable (Ringside News). No return was found in searches run on 2026-11-16.

Sections and deliberate omissions:
  * No Signature section: only one Meltzer rating was confirmed in an opened
    source (FTR vs the Briscoes III, Final Battle 2022, five and a half stars).
    It is printed in the feats slot instead.
  * No walk-out theme band: no entrance-theme credit was verified.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total. record.total is the honest row count.
  * ROH World Tag Team reigns 1 to 5 are not individually dated in any opened
    source (the Wikipedia title list fetch was blocked), so they are not rows.
  * Two dates are derived from published reign lengths and flagged in the .md:
    Final Battle 2021 (2021-12-11, 111 days before April 1, 2022) and the
    Final Battle 2019 loss (2019-12-13, 146 days after the July 2019 win).
    Slammiversary 2022 (2022-06-19) is 43 days after May 7.
  * AAW: the brief asked for AAW titles. The AAW Tag Team title history lists
    no Briscoe reign, so none is claimed.
  * /wrestlers/jay-briscoe/ appeared on disk during this build (another Ross,
    2026-11-16); the generator auto-links Jay's first prose mention. The FTR
    tag-team page is linked from the factions lead.
  * The Crockett Cup final row date (2022-03-20) comes from the dated URL of
    the Last Word on Sports report, flagged in the .md.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- CZW / independents
    dict(result="W", date="2001-07-14", promo="IND", type="tag",
         event="CZW", opponent="The H8 Club",
         stip="Tag, with Jay; the brothers' first title, at 16 and 17", title="CZW Tag Team Championship"),
    # ---- Ring of Honor, first era
    dict(result="W", date="2009-12-19", promo="ROH", type="tag",
         event="Final Battle 2009", opponent="The American Wolves",
         stip="Tag, with Jay; sixth reign", title="ROH World Tag Team Championship"),
    dict(result="L", date="2010-04-03", promo="ROH", type="tag",
         event="The Big Bang!", opponent="Kings of Wrestling",
         stip="Tag, with Jay; sixth reign ends", title="ROH World Tag Team Championship"),
    dict(result="W", date="2011-12-23", promo="ROH", type="tag",
         event="Final Battle 2011", opponent="Charlie Haas & Shelton Benjamin",
         stip="Tag, with Jay; seventh reign", title="ROH World Tag Team Championship"),
    dict(result="L", date="2012-05-12", promo="ROH", type="tag",
         event="Border Wars 2012", opponent="Charlie Haas & Shelton Benjamin",
         stip="Tag, with Jay; seventh reign ends", title="ROH World Tag Team Championship"),
    dict(result="W", date="2012-12-16", promo="ROH", type="tag",
         event="Final Battle 2012: Doomsday", opponent="Three-way tag field",
         stip="Three-way, with Jay; eighth reign", title="ROH World Tag Team Championship"),
    dict(result="L", date="2013-06-22", promo="ROH", landmark=True,
         event="Best in the World 2013", opponent="Jay Briscoe",
         stip="Brother vs brother for the world title", title="ROH World Championship"),
    # ---- New Japan
    dict(result="W", date="2016-01-04", promo="NJPW", type="tag", landmark=True,
         event="Wrestle Kingdom 10", opponent="Inaugural title match",
         stip="Six-man, with Jay and Toru Yano; NJPW debut, first champions",
         title="NEVER Openweight 6-Man Tag Team Championship"),
    dict(result="W", date="2016-06-19", promo="NJPW", type="tag", landmark=True,
         event="Dominion 6.19", opponent="Guerrillas of Destiny",
         stip="Tag, with Jay", title="IWGP Tag Team Championship"),
    # ---- Ring of Honor, second era
    dict(result="W", date="2018-03-09", promo="ROH", type="tag",
         event="ROH 16th Anniversary Show", opponent="Motor City Machine Guns",
         stip="Tag, with Jay; ninth reign", title="ROH World Tag Team Championship"),
    dict(result="W", date="2018-12-14", promo="ROH", type="tag",
         event="Final Battle 2018", opponent="Ladder War VII field",
         stip="Three-team ladder match, with Jay; tenth reign", title="ROH World Tag Team Championship"),
    dict(result="L", date="2019-12-13", promo="ROH", type="tag",
         event="Final Battle 2019", opponent="Jay Lethal & Jonathan Gresham",
         stip="Tag, with Jay; eleventh reign ends after 146 days", title="ROH World Tag Team Championship"),
    dict(result="W", date="2021-12-11", promo="ROH", type="tag", landmark=True,
         event="Final Battle 2021", opponent="The Kingdom",
         stip="Tag, with Jay; twelfth reign; FTR confront them afterward",
         title="ROH World Tag Team Championship"),
    # ---- 2022: Crockett Cup, Impact, the FTR trilogy
    dict(result="W", date="2022-03-20", promo="NWA", type="tag",
         event="Crockett Cup 2022", opponent="The Commonwealth Connection",
         stip="Tournament final, with Jay", title="Crockett Cup"),
    dict(result="L", date="2022-04-01", promo="ROH", type="tag", landmark=True,
         event="Supercard of Honor XV", opponent="FTR",
         stip="FTR vs the Briscoes I, with Jay; twelfth reign ends at 111 days",
         title="ROH World Tag Team Championship"),
    dict(result="L", date="2022-04-01", promo="TNA", type="tag",
         event="Impact Multiverse of Matches", opponent="The Good Brothers",
         stip="Tag, with Jay; Impact debut, same night as Supercard", title=""),
    dict(result="W", date="2022-05-07", promo="TNA", type="tag",
         event="Impact Under Siege", opponent="Violent By Design",
         stip="Tag, with Jay", title="Impact World Tag Team Championship"),
    dict(result="L", date="2022-06-19", promo="TNA", type="tag",
         event="Impact Slammiversary", opponent="The Good Brothers",
         stip="Tag, with Jay; reign ends after 43 days", title="Impact World Tag Team Championship"),
    dict(result="L", date="2022-07-23", promo="ROH", type="tag", landmark=True,
         event="Death Before Dishonor 2022", opponent="FTR",
         stip="FTR vs the Briscoes II, two out of three falls, 2-1, 43:26",
         title="ROH World Tag Team Championship"),
    dict(result="W", date="2022-12-10", promo="ROH", type="tag", landmark=True,
         event="Final Battle 2022", opponent="FTR",
         stip="FTR vs the Briscoes III, Double Dog Collar, 22:20; record thirteenth reign",
         title="ROH World Tag Team Championship"),
    # ---- AEW / ROH, after Jay
    dict(result="W", date="2023-01-25", promo="AEW", landmark=True,
         event="AEW Dynamite", opponent="Jay Lethal",
         stip="AEW debut, on Jay's 39th birthday; dedicated to Jay", title=""),
    dict(result="L", date="2023-03-31", promo="ROH",
         event="Supercard of Honor 2023", opponent="Samoa Joe",
         stip="Title match", title="ROH World Television Championship"),
    dict(result="W", date="2023-12-15", promo="ROH", type="tag", landmark=True,
         event="Final Battle 2023", opponent="Bryan Danielson, Jon Moxley & Claudio Castagnoli",
         stip="With FTR; double count-out turned Fight Without Honor; pinned Danielson with the Jay Driller",
         title=""),
    dict(result="W", date="2024-04-05", promo="ROH", landmark=True,
         event="Supercard of Honor 2024", opponent="Eddie Kingston",
         stip="Wins his first singles world title", title="ROH World Championship"),
    dict(result="W", date="2024-07-26", promo="ROH",
         event="Death Before Dishonor 2024", opponent="Roderick Strong",
         stip="Title defense", title="ROH World Championship"),
    dict(result="L", date="2024-09-07", promo="AEW",
         event="All Out 2024", opponent="Kazuchika Okada",
         stip="Four-way; Okada retains", title="AEW Continental Championship"),
    dict(result="L", date="2024-10-23", promo="AEW", landmark=True,
         event="AEW Dynamite", opponent="Chris Jericho",
         stip="Ladder War; reign ends at 201 days", title="ROH World Championship"),
    dict(result="L", date="2025-04-06", promo="AEW",
         event="Dynasty 2025", opponent="Kyle Fletcher",
         stip="Owen Hart Cup first round", title=""),
    dict(result="L", date="2025-05-25", promo="AEW",
         event="Double or Nothing 2025", opponent="Ricochet",
         stip="Stretcher match", title=""),
    dict(result="L", date="2025-07-12", promo="AEW",
         event="All In 2025", opponent="Casino Gauntlet field",
         stip="Entered first after winning a June 25 four-way", title=""),
    dict(result="W", date="2025-09-20", promo="AEW",
         event="All Out 2025", opponent="MJF",
         stip="Tables 'n' Tacks", title=""),
    dict(result="L", date="2025-10-18", promo="AEW",
         event="WrestleDream 2025", opponent="Kyle Fletcher",
         stip="Title match", title="AEW TNT Championship"),
    dict(result="W", date="2025-11-12", promo="AEW", type="tag",
         event="Blood & Guts 2025", opponent="Death Riders",
         stip="Blood and Guts, with Darby Allin, Kyle O'Reilly, Orange Cassidy and Roderick Strong",
         title=""),
    dict(result="W", date="2025-11-22", promo="AEW", landmark=True,
         event="Full Gear 2025", opponent="Kyle Fletcher",
         stip="No Disqualification; his first AEW title", title="AEW TNT Championship"),
    dict(result="L", date="2026-01-31", promo="AEW",
         event="AEW Collision", opponent="Tommaso Ciampa",
         stip="Reign ends at 70 days", title="AEW TNT Championship"),
    dict(result="W", date="2026-06-28", promo="AEW", type="tag",
         event="Forbidden Door 2026", opponent="MJF & the Don Callis Family",
         stip="Death's Door steel cage, six-man side; earns a world title shot", title=""),
    dict(result="L", date="2026-07-01", promo="AEW", landmark=True,
         event="AEW Dynamite", opponent="MJF",
         stip="Bloodied, beaten after the bell until Kenny Omega made the save; injured, last match to date",
         title="AEW World Championship"),
]

DATA = dict(
    slug="mark-briscoe",
    name="Mark Briscoe",
    realname="Mark Pugh",
    epithet="Sandy Fork's Own",
    hook="Record, Titles & the Tag Team",
    art="mark-briscoe",

    meta_desc=("Mark Briscoe: 13-time ROH World Tag Team Champion with his brother Jay, IWGP tag "
               "champion, the 2022 FTR trilogy, the AEW debut against Jay Lethal, ROH World "
               "Champion in 2024 and TNT Champion in 2025. Full sourced record and career."),
    og_desc=("Thirteen ROH tag title reigns with Jay, the FTR trilogy, the Final Battle 2023 fight "
             "for his brother, and the singles titles that came after. All sourced."),
    tw_desc="Mark Briscoe: half of the most decorated tag team in Ring of Honor history, then a world champion on his own.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2000",
    height_imp="6&#8242;0&#8243;",
    weight_lb="229",
    vitals_tagline="Dem Boys from Sandy Fork",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW Shop", sub="Official merch", tag="Shop",
             href="https://www.shopaew.com/"),
        dict(ic="ROH", title="Ring of Honor", sub="Watch on Honor Club", tag="Watch",
             href="https://www.honorclub.com/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Mark_Briscoe"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="13&times; ROH World Tag Team Champion &middot; ROH World Champion 2024 &middot; ROH Hall of Fame 2022",
    hero_tag="Laurel, Delaware &middot; billed from Sandy Fork, Delaware &middot; <em>CZW &middot; ROH "
             "&middot; NJPW &middot; Impact &middot; AEW &middot; 2000&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, out injured",
    now_tail=(" &middot; hurt in his July 1, 2026 AEW World title match with MJF; on October 18 "
              "Dave Meltzer said he was &ldquo;not ready yet,&rdquo; with no return date as of "
              "November 16, 2026"),
    hstats=[
        dict(value="13",   x=True,  label="ROH Tag Title Reigns"),
        dict(value="201",  x=False, label="Day ROH World Reign"),
        dict(value="1",    x=True,  label="AEW TNT Title"),
        dict(value="2022", x=False, label="ROH Hall of Fame"),
    ],
    ghost_link="From the chicken-farm kid in CZW to a world champion on his own",
    vlabel="Est. 2000 &middot; Laurel, Delaware",
    mono="MB",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Mark Briscoe</b> is the younger half of the Briscoe Brothers, the most decorated tag "
        "team Ring of Honor ever had. With his brother Jay he won the ROH World Tag Team "
        "Championship 13 times, a record. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">13&times;</span>'
        '<span class="pull-cap">ROH World Tag Team Championship reigns with Jay, the most by any team</span></span>'
        "They also held the IWGP Tag Team Championship in New Japan, the NEVER Openweight 6-Man "
        "titles with Toru Yano, the GHC Junior Heavyweight tag titles in Noah and the Impact World "
        "Tag Team Championship, and won the 2022 Crockett Cup. Wikipedia counts 21 championships "
        "for Mark. All but two were won beside Jay.",

        "The brothers started young. Mark debuted on May 20, 2000, and he and Jay won the CZW Tag "
        "Team Championship from the H8 Club on July 14, 2001, when Mark was 16. Pennsylvania child "
        "labor laws kept him off ROH's first show in 2002. By 2007 the Wrestling Observer named "
        "them Tag Team of the Year. In January 2022 they were the first inductees into the ROH "
        "Hall of Fame. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5&frac12;&#9733;</span>'
        '<span class="pull-cap">Dave Meltzer&rsquo;s rating for FTR vs the Briscoes III, Final Battle, December 10, 2022</span></span>'
        "That year FTR beat them for the titles at Supercard of Honor XV on April 1 and again in a "
        "43-minute two out of three falls match at Death Before Dishonor on July 23. The Briscoes "
        "won the third match, a Double Dog Collar match at Final Battle on December 10, for their "
        "13th reign. The Observer named it Feud of the Year.",

        "Jay Briscoe died in a car accident on January 17, 2023. Eight days later, on what would "
        "have been Jay's 39th birthday, Mark made his AEW debut on Dynamite and beat Jay Lethal in "
        "a match dedicated to his brother. The two hugged afterward. At Final Battle on December "
        "15, 2023 he and FTR beat the Blackpool Combat Club in a Fight Without Honor, and Mark "
        "pinned Bryan Danielson with Jay's own finisher, the Jay Driller. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">201</span>'
        '<span class="pull-cap">days as ROH World Champion, April 5 to October 23, 2024</span></span>'
        "On April 5, 2024 he beat Eddie Kingston for the ROH World Championship, his first singles "
        "world title. Chris Jericho took it in a Ladder War on October 23, 2024. On November 22, "
        "2025 he beat Kyle Fletcher in a No Disqualification match at Full Gear for the TNT "
        "Championship, his first AEW title, and held it 70 days.",

        "A few counts need setting straight. The Briscoe Brothers' Wikipedia entry lists the team "
        "with three ROH World Championships, but those are two of Jay's singles reigns and one of "
        "Mark's. This page counts Mark's own: one. The Briscoes never held the AAW Tag Team "
        "Championship; its title history has no Briscoe reign. Only reigns six through thirteen "
        "of the 13 ROH tag reigns are dated in the sources opened for this page, so the record "
        "table starts its ROH tag rows at Final Battle 2009.",

        "As of November 16, 2026 he is out injured. He earned an AEW World title shot by winning "
        "the Death's Door cage match at Forbidden Door on June 28, 2026, and lost to MJF on "
        "Dynamite on July 1. His Conglomeration partners said the next night that they did not "
        "know when he would be back. AEW has not named the injury. On October 18 Dave Meltzer "
        "said he was not ready yet. It was his second absence of the year; he had also been off "
        "TV from March to May.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "ROH", "NJPW", "NWA", "TNA", "AEW"],
        promo_labels={"IND": "CZW &amp; indies", "ROH": "Ring of Honor", "NJPW": "New Japan",
                      "NWA": "NWA", "TNA": "Impact", "AEW": "AEW"},
        stats=[
            ("13&times;", "ROH tag titles"),
            ("1&times;",  "ROH World title"),
            ("1&times;",  "AEW TNT title"),
            ("1&times;",  "IWGP tag title"),
            ("2022",      "Feud of the Year"),
            ("2026",      "Last match"),
        ],
        lead=("Thirty-seven documented bouts and title changes from 2001 to 2026, a highlight "
              "subset and not a career count. No career win&ndash;loss total is published because "
              "none was verified. ROH tag reigns one through five are not in the table because no "
              "opened source dated them. Filter by promotion or match type, tap a column header "
              "to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",         "World title reign"),
            ("13&times;", "ROH World Tag Team"),
            ("21",        "Titles, per Wikipedia"),
            ("2022",      "ROH Hall of Fame"),
        ],
        lead=("Nineteen of the 21 titles Wikipedia credits him with were won with Jay. The ROH "
              "World and TNT belts are his alone."),
        rows=[
            dict(ic="W", name="ROH World Championship", count="1",
                 sub="April 5, 2024, Supercard of Honor, from Eddie Kingston &middot; retained against "
                     "Roderick Strong at Death Before Dishonor, July 26 &middot; lost to Chris Jericho in a "
                     "Ladder War on Dynamite, October 23, 2024 &middot; <b>201 days</b>"),
            dict(ic="TNT", name="AEW TNT Championship", count="1",
                 sub="November 22, 2025, Full Gear, No DQ, from Kyle Fletcher &middot; defenses against "
                     "Daniel Garcia, Hechicero and El Clon &middot; lost to Tommaso Ciampa on Collision, "
                     "January 31, 2026 &middot; 70 days"),
            dict(ic="T", name="ROH World Tag Team Championship", count="13",
                 sub="With Jay &middot; the record &middot; dated reigns: April 12, 2008 at Injustice; "
                     "December 19, 2009; December 23, 2011; December 16, 2012; March 9, 2018; December 14, "
                     "2018; July 2019 (146 days); December 2021 (111 days); December 10, 2022, the 13th, "
                     "from FTR"),
            dict(ic="6", name="ROH World Six-Man Tag Team Championship", count="1",
                 sub="With Jay and Bully Ray &middot; March 11, 2017 to June 23, 2017, Best in the World"),
            dict(ic="IW", name="IWGP Tag Team Championship", count="1",
                 sub="With Jay &middot; June 19, 2016, Dominion, from Guerrillas of Destiny &middot; lost "
                     "October 10, 2016, King of Pro-Wrestling"),
            dict(ic="NV", name="NEVER Openweight 6-Man Tag Team Championship", count="2",
                 sub="With Jay and Toru Yano &middot; inaugural champions January 4, 2016, Wrestle Kingdom "
                     "10 &middot; lost February 11, regained February 14, lost February 20, 2016"),
            dict(ic="GHC", name="GHC Junior Heavyweight Tag Team Championship", count="1",
                 sub="With Jay, in Pro Wrestling Noah"),
            dict(ic="IM", name="Impact World Tag Team Championship", count="1",
                 sub="With Jay &middot; May 7, 2022, Under Siege, from Violent By Design &middot; lost to "
                     "The Good Brothers at Slammiversary after 43 days"),
            dict(ic="CZ", name="CZW Tag Team Championships", count="2",
                 sub="With Jay &middot; CZW Tag Team, July 14 to July 28, 2001, from the H8 Club &middot; "
                     "CZW World Tag Team, February 12, 2011"),
            dict(ic="CC", name="NWA Crockett Cup", count="1",
                 sub="2022, with Jay, beating The Commonwealth Connection in the final"),
            dict(ic="+", name="Other tag titles with Jay", count="9",
                 sub="GCW (3), FIP, HOG, NWA Wildside, UXW, 2CW and PWU &middot; plus a JCW Light "
                     "Heavyweight title of his own"),
            dict(ic="HOF", name="Halls of Fame", count="2",
                 sub="ROH Hall of Fame, inaugural class, January 31, 2022 &middot; Indie Wrestling Hall of "
                     "Fame, Class of 2024 &middot; both with Jay"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('A tag wrestler first. The team that defined his last run with Jay has its own page: '
              '<a class="opp-link" href="/tag-teams/ftr/">FTR</a>.'),
        cards=[
            dict(era="2000&ndash;2023",
                 name="The Briscoe Brothers",
                 members="Mark Briscoe, Jay Briscoe",
                 desc="Brothers from Delaware who won 13 ROH World Tag Team titles plus belts in "
                      "CZW, New Japan, Noah, Impact and a run of independents. The team ended when "
                      "Jay died on January 17, 2023, with the 13th reign still theirs."),
            dict(era="NJPW &middot; 2016",
                 name="With Toru Yano",
                 members="Mark Briscoe, Jay Briscoe, Toru Yano",
                 desc="The first NEVER Openweight 6-Man Tag Team Champions, crowned at Wrestle "
                      "Kingdom 10 on January 4, 2016, in the brothers' NJPW debut."),
            dict(era="ROH &middot; 2017",
                 name="With Bully Ray",
                 members="Mark Briscoe, Jay Briscoe, Bully Ray",
                 desc="ROH World Six-Man Tag Team Champions from March 11 to June 23, 2017."),
            dict(era="AEW &middot; 2024&ndash;present",
                 name="The Conglomeration",
                 members="Mark Briscoe, Kyle O'Reilly, Orange Cassidy, Willow Nightingale, Tomohiro Ishii",
                 desc="Formed in June 2024; Ishii joined on July 19. Briscoe, O'Reilly, Cassidy, "
                      "Darby Allin and Roderick Strong won Blood and Guts on November 12, 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="The same Delaware brawler at every stop. The names changed less than the stakes.",
        cards=[
            dict(mono="MO", era="CZW &middot; 2001", name="Midnight Outlaw",
                 desc="He and Jay worked Cage of Death 3 on December 15, 2001 as the Midnight "
                      "Outlaws, under Pennsylvania's age limit."),
            dict(mono="KM", era="Early career", name="Keno Murdoch",
                 desc="An early ring name listed by Wikipedia alongside Mark Briscoe."),
            dict(mono="BB", era="ROH &middot; 2002&ndash;2023", name="The younger Briscoe",
                 desc="The wilder half of the team, with Jay as the anchor. Thirteen tag title "
                      "reigns and a Hall of Fame plaque."),
            dict(mono="MB", era="AEW &middot; ROH &middot; 2023&ndash;present", name="Mark Briscoe, singles",
                 desc="After Jay: the tribute matches, the ROH World title in 2024, the TNT title in "
                      "2025 and an AEW World title shot in 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Two kids from Delaware, a record no team has matched, and the run after.",
        rows=[
            dict(year="2000", title="Debut",
                 desc="Debuts on May 20, trained by Angelo Bonaccorso, Glen Osbourne and Jim Kettner."),
            dict(year="2001", title="First title at 16",
                 desc="CZW debut January 20; CZW tag titles with Jay from July 14 to July 28; the "
                      "Midnight Outlaws at Cage of Death 3 on December 15."),
            dict(year="2002", title="Too young for ROH's first show",
                 desc="Pennsylvania child labor laws keep him off The Era of Honor Begins."),
            dict(year="2003", title="Chasing gold",
                 desc="Tag title matches against AJ Styles and Amazing Red; loses to Samoa Joe for "
                      "the ROH World title at Final Battle."),
            dict(year="2007", title="Tag Team of the Year",
                 desc="The Wrestling Observer names the Briscoes its Tag Team of the Year."),
            dict(year="2009", title="Honor Rumble and a sixth reign",
                 desc="Co-wins the Honor Rumble with Jay and takes the tag titles from the American "
                      "Wolves at Final Battle on December 19."),
            dict(year="2011", title="Seventh reign",
                 desc="CZW World tag titles February 12; ROH titles from Haas and Benjamin at Final "
                      "Battle on December 23."),
            dict(year="2013", title="Brother against brother",
                 desc="Wins the Honor Rumble and challenges Jay for the ROH World title at Best in "
                      "the World on June 22."),
            dict(year="2016", title="New Japan",
                 desc="NEVER six-man champions in their NJPW debut on January 4; IWGP tag champions "
                      "from June 19 to October 10."),
            dict(year="2018", title="Ninth and tenth reigns",
                 desc="Titles from the Motor City Machine Guns on March 9, then Ladder War VII at "
                      "Final Battle on December 14."),
            dict(year="2021", title="Twelfth reign",
                 desc="Win the titles from The Kingdom at Final Battle. FTR confront them that night."),
            dict(year="2022", title="Hall of Fame, Impact and FTR",
                 desc="Inaugural ROH Hall of Fame class January 31; Crockett Cup; Impact tag titles "
                      "May 7; lose to FTR on April 1 and July 23, beat them on December 10 for the "
                      "13th reign."),
            dict(year="2023", title="Jay",
                 desc="Jay dies January 17. Mark debuts in AEW on January 25, signs on February 15, "
                      "and wins the Final Battle Fight Without Honor with FTR on December 15."),
            dict(year="2024", title="ROH World Champion",
                 desc="Beats Eddie Kingston on April 5; forms The Conglomeration in June; loses the "
                      "title to Chris Jericho on October 23."),
            dict(year="2025", title="TNT Champion",
                 desc="Beats MJF in Tables 'n' Tacks at All Out, wins Blood and Guts, and takes the "
                      "TNT title from Kyle Fletcher at Full Gear on November 22."),
            dict(year="2026", title="World title shot, then injury",
                 desc="Loses the TNT title to Tommaso Ciampa January 31; returns from injury May 13; "
                      "wins at Forbidden Door June 28; loses to MJF July 1 and has been out since."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams and men who measured him.",
        cards=[
            dict(name="FTR",
                 desc="The 2022 trilogy: FTR won at Supercard of Honor XV and in a 43:26 two out of "
                      "three falls match at Death Before Dishonor. The Briscoes won the Double Dog "
                      "Collar match at Final Battle on December 10. Observer Feud of the Year. A "
                      "year later FTR were his partners for Jay's Final Battle fight."),
            dict(name="Kyle Fletcher",
                 desc="Beat him in the 2025 Owen Hart Cup and at WrestleDream. Briscoe took the TNT "
                      "title from him in a No DQ match at Full Gear on November 22, 2025."),
            dict(name="MJF",
                 desc="Briscoe beat him in Tables 'n' Tacks at All Out 2025. MJF beat him for the AEW "
                      "World title on July 1, 2026 and kept attacking after the bell."),
            dict(name="Tommaso Ciampa",
                 desc="Took the TNT title on January 31, 2026 and turned on him on Collision on "
                      "March 7."),
            dict(name="Chris Jericho",
                 desc="Ended his ROH World title reign in the Ladder War on October 23, 2024."),
            dict(name="Jay Lethal",
                 desc="He and Jonathan Gresham took the Briscoes' 11th reign at Final Battle 2019. "
                      "In 2023 Lethal was Mark's opponent for the AEW debut dedicated to Jay."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Tributes &amp; Recognition",
        lead="Most of what was said about him after 2023 was about his brother too.",
        rows=[
            dict(when="2023", title="PWI Inspirational Wrestler of the Year", kind="Award",
                 desc="For the year after Jay's death."),
            dict(when="2023", title="Shad Gaspard/Jon Huber Memorial Award", kind="Award",
                 desc="Wrestling Observer award, shared with the Pugh family."),
            dict(when="2023", title="Final Battle as therapy", kind="Interview",
                 desc="He called the December 15 Fight Without Honor therapy after the year he had."),
            dict(when="2025", title="Nearly quit", kind="Interview",
                 desc="Said he considered quitting wrestling after Jay's death."),
            dict(when="2025", title="Custom TNT title", kind="Belt",
                 desc="AEW gave him a custom TNT Championship after Full Gear."),
            dict(when="2025", title="PWI 500, No. 28", kind="Ranking",
                 desc="His highest listed singles ranking in the sources opened."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("13", "ROH tag reigns, the record"),
            ("5.5", "Meltzer stars, FTR III"),
            ("21", "Titles, per Wikipedia"),
        ],
        rows=[
            dict(name="The most ROH World Tag Team reigns",
                 sub="Thirteen, all with Jay, the last won December 10, 2022."),
            dict(name="Five and a half stars for FTR vs the Briscoes III",
                 sub="Dave Meltzer's rating for the Double Dog Collar match at Final Battle 2022."),
            dict(name="Observer Feud of the Year 2022",
                 sub="The Briscoes vs FTR."),
            dict(name="Inaugural ROH Hall of Fame class",
                 sub="Inducted with Jay on January 31, 2022."),
            dict(name="First NEVER Openweight 6-Man Tag Team Champions",
                 sub="With Jay and Toru Yano at Wrestle Kingdom 10, January 4, 2016."),
            dict(name="Tag titles in the U.S. and Japan",
                 sub="ROH, CZW and Impact in America; IWGP, NEVER six-man and GHC Junior tag in Japan."),
            dict(name="A tag champion at 16",
                 sub="CZW Tag Team Championship, July 14, 2001."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 21-title "
                  "figure is Wikipedia's count and includes regional tag titles."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Mark Briscoe", href="https://en.wikipedia.org/wiki/Mark_Briscoe"),
        dict(k="Wikipedia", v="The Briscoe Brothers", href="https://en.wikipedia.org/wiki/Briscoe_Brothers"),
        dict(k="Ringside News", v="Status after months away, October 18, 2026",
             href="https://www.ringsidenews.com/mark-briscoes-current-aew-status-revealed-months-away-ring/"),
        dict(k="Wrestling Inc.", v="MJF beats Briscoe for the AEW title, July 1, 2026",
             href="https://www.wrestlinginc.com/2206492/aew-dynamite-mjf-mark-briscoe-kenny-omega-world-title/"),
        dict(k="Wrestling Inc.", v="Final Battle 2023 Fight Without Honor",
             href="https://www.wrestlinginc.com/1472640/mark-briscoe-ftr-honor-jay-briscoes-memory-roh-final-battle-victory-bcc"),
        dict(k="Fightful", v="AEW debut over Jay Lethal",
             href="https://www.fightful.com/wrestling/mark-briscoe-makes-aew-debut-defeats-jay-lethal-jay-briscoe-tribute-bout-125-dynamite"),
        dict(k="TJR Wrestling", v="FTR vs the Briscoes III review",
             href="https://tjrwrestling.net/feature/match-review-ftr-briscoes-iii-roh-2022"),
        dict(k="Sports Illustrated", v="TNT title win at Full Gear 2025",
             href="https://www.si.com/fannation/wrestling/aew/mark-briscoe-survives-violent-match-with-kyle-fletcher-to-win-first-aew-singles-title"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/mark-briscoe.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times did the Briscoes win the ROH World Tag Team Championship?",
            a="Thirteen, the record. Mark and Jay won the 13th on December 10, 2022, beating FTR in "
              "a Double Dog Collar match at Final Battle.",
            q_ld="How many times did the Briscoe Brothers win the ROH World Tag Team Championship?",
            a_ld="Mark Briscoe and Jay Briscoe won the ROH World Tag Team Championship 13 times, a "
                 "record. Their 13th reign began on December 10, 2022, when they beat FTR in a "
                 "Double Dog Collar match at ROH Final Battle."),
        dict(
            q="What happened in the Briscoes vs FTR trilogy?",
            a="FTR won the ROH tag titles from them at Supercard of Honor XV on April 1, 2022, and "
              "won again in a two out of three falls match at Death Before Dishonor on July 23, "
              "2022. The Briscoes won the third match, a Double Dog Collar match at Final Battle on "
              "December 10, 2022. Dave Meltzer rated it five and a half stars, and the Observer "
              "named the series Feud of the Year.",
            q_ld="What happened in the FTR vs Briscoe Brothers trilogy?",
            a_ld="FTR beat the Briscoe Brothers for the ROH World Tag Team Championship at "
                 "Supercard of Honor XV on April 1, 2022, and beat them again two falls to one at "
                 "Death Before Dishonor on July 23, 2022. The Briscoes won the titles back in a "
                 "Double Dog Collar match at Final Battle on December 10, 2022. The Wrestling "
                 "Observer named it the 2022 Feud of the Year."),
        dict(
            q="Did Mark Briscoe win the ROH World Championship?",
            a="Yes, once. He beat Eddie Kingston at Supercard of Honor on April 5, 2024 and lost the "
              "title to Chris Jericho in a Ladder War on Dynamite on October 23, 2024, after 201 days.",
            q_ld="Has Mark Briscoe held the ROH World Championship?",
            a_ld="Yes. Mark Briscoe won the ROH World Championship from Eddie Kingston at Supercard "
                 "of Honor on April 5, 2024 and held it for 201 days until Chris Jericho beat him in "
                 "a Ladder War on AEW Dynamite on October 23, 2024."),
        dict(
            q="When did Mark Briscoe debut in AEW?",
            a="January 25, 2023, on Dynamite, eight days after Jay died. It was Jay's 39th birthday. "
              "Mark beat Jay Lethal in a match dedicated to his brother, and they hugged afterward.",
            q_ld="When did Mark Briscoe make his AEW debut?",
            a_ld="Mark Briscoe made his AEW debut on AEW Dynamite on January 25, 2023, beating Jay "
                 "Lethal in a match dedicated to his late brother Jay Briscoe, on what would have "
                 "been Jay's 39th birthday."),
        dict(
            q="What happened at ROH Final Battle 2023?",
            a="Mark and FTR beat Bryan Danielson, Jon Moxley and Claudio Castagnoli on December 15, "
              "2023. The trios match ended in a double count-out, Mark asked for a Fight Without "
              "Honor, and he pinned Danielson with Jay's Jay Driller. They pointed to the sky for Jay "
              "afterward.",
            q_ld="What happened in Mark Briscoe's match at ROH Final Battle 2023?",
            a_ld="At ROH Final Battle on December 15, 2023, Mark Briscoe and FTR beat the Blackpool "
                 "Combat Club of Bryan Danielson, Jon Moxley and Claudio Castagnoli in a Fight "
                 "Without Honor. Mark Briscoe pinned Danielson with the Jay Driller, his late "
                 "brother Jay Briscoe's finisher, in a match that honored Jay."),
        dict(
            q="How did Jay Briscoe die?",
            a="In a car accident on January 17, 2023. He was 38. The Briscoes still held the ROH "
              "World Tag Team Championship from their 13th reign.",
            q_ld="How did Jay Briscoe die?",
            a_ld="Jay Briscoe, Mark Briscoe's brother and tag team partner, died in a car accident "
                 "on January 17, 2023, at age 38."),
        dict(
            q="Did the Briscoes hold the AAW or IWGP tag titles?",
            a="IWGP, yes: they beat Guerrillas of Destiny at Dominion on June 19, 2016 and held the "
              "titles until October 10, 2016. AAW, no: the AAW Tag Team title history has no "
              "Briscoe reign.",
            q_ld="Did the Briscoe Brothers win the IWGP Tag Team Championship?",
            a_ld="Yes. The Briscoe Brothers won the IWGP Tag Team Championship from Guerrillas of "
                 "Destiny at NJPW Dominion on June 19, 2016 and lost it on October 10, 2016 at King "
                 "of Pro-Wrestling. They never held the AAW Tag Team Championship."),
        dict(
            q="Did Mark Briscoe win the TNT Championship?",
            a="Yes. He beat Kyle Fletcher in a No Disqualification match at Full Gear on November 22, "
              "2025, his first AEW title, and lost it to Tommaso Ciampa on Collision on January 31, "
              "2026, after 70 days.",
            q_ld="Has Mark Briscoe won the AEW TNT Championship?",
            a_ld="Yes. Mark Briscoe won the AEW TNT Championship from Kyle Fletcher at AEW Full Gear "
                 "on November 22, 2025 and lost it to Tommaso Ciampa on January 31, 2026."),
        dict(
            q="What is Mark Briscoe's status in November 2026?",
            a="He is with AEW and out injured. He was hurt in his July 1, 2026 AEW World title loss "
              "to MJF on Dynamite. AEW has not named the injury, and on October 18 Dave Meltzer said "
              "he was not ready to return. No return had been reported as of November 16, 2026.",
            q_ld="Is Mark Briscoe injured in 2026?",
            a_ld="Yes. As of November 16, 2026, Mark Briscoe had not wrestled since losing to MJF for "
                 "the AEW World Championship on AEW Dynamite on July 1, 2026, a match in which he was "
                 "injured. AEW had not disclosed the injury or a return date."),
        dict(
            q="Is Mark Briscoe in the ROH Hall of Fame?",
            a="Yes. He and Jay were the first inductees, on January 31, 2022. They also went into the "
              "Indie Wrestling Hall of Fame with its Class of 2024.",
            q_ld="Is Mark Briscoe in the ROH Hall of Fame?",
            a_ld="Yes. Mark Briscoe and Jay Briscoe were the first inductees into the Ring of Honor "
                 "Hall of Fame, on January 31, 2022."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Mark Pugh"),
        dict(label="Born", value="January 18, 1985", sub="Laurel, Delaware &middot; age 41"),
        dict(label="Billed from", value="Sandy Fork, Delaware"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm, as billed"),
        dict(label="Weight", value="229 lb", sub="104 kg &middot; as billed"),
        dict(label="Trained by", value="Angelo Bonaccorso &middot; Glen Osbourne &middot; Jim Kettner"),
        dict(label="Debut", value="May 20, 2000"),
        dict(label="AEW debut", value="January 25, 2023", sub="W over Jay Lethal, Dynamite"),
        dict(label="Last match", value="July 1, 2026", sub="L to MJF, AEW World title, Dynamite"),
        dict(label="Tag partner", value="Jay Briscoe", sub="his brother, 2000&ndash;2023"),
        dict(label="Hall of Fame", value="ROH, 2022", sub="inaugural class, with Jay"),
        dict(label="Also known as", value="Keno Murdoch &middot; Midnight Outlaw"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1985-01-18",
    bornplace="Laurel, Delaware, United States",
    nationality="United States",
    height_cm=183,
    weight_kg=104,
    ld=dict(
        alternateName=["Mark Pugh", "Keno Murdoch", "The Briscoe Brothers"],
        award=["ROH World Championship (1 reign, 2024)",
               "AEW TNT Championship (1 reign, 2025-2026)",
               "ROH World Tag Team Championship (13 reigns, with Jay Briscoe)",
               "ROH World Six-Man Tag Team Championship (1 reign, with Jay Briscoe and Bully Ray)",
               "IWGP Tag Team Championship (1 reign, with Jay Briscoe)",
               "NEVER Openweight 6-Man Tag Team Championship (2 reigns, with Jay Briscoe and Toru Yano)",
               "GHC Junior Heavyweight Tag Team Championship (1 reign, with Jay Briscoe)",
               "Impact World Tag Team Championship (1 reign, with Jay Briscoe)",
               "Crockett Cup (2022, with Jay Briscoe)",
               "ROH Hall of Fame (2022)",
               "Wrestling Observer Feud of the Year (2022, vs FTR)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "Ring of Honor",
                    "All Elite Wrestling", "New Japan Pro-Wrestling"],
        description="Mark Briscoe is an American professional wrestler signed to All Elite "
                    "Wrestling. With his late brother Jay Briscoe he won the ROH World Tag Team "
                    "Championship a record 13 times, along with the IWGP and Impact tag titles, "
                    "and the pair were the first inductees into the ROH Hall of Fame. He won the "
                    "ROH World Championship in 2024 and the AEW TNT Championship in 2025.",
        sameAs=["https://en.wikipedia.org/wiki/Mark_Briscoe"],
    ),
)
