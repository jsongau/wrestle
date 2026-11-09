# -*- coding: utf-8 -*-
"""Rhyno (Rhino) - dossier data.

Compiled November 9, 2026, from data/rhyno.md (every fact there carries a URL).
New page; there was no old Wrestle Lore page to harvest. Terry Gerin is alive
and still wrestling. The "now" fields describe the latest report found (July
30, 2026, AEW's Detroit tapings) and invent nothing after it.

Research constraint: Wikipedia was rate-limited for fetches on 2026-11-09 and
the shared search budget ran out. The biography rests on an IPFS snapshot of
the Wikipedia article (c. late 2016), a February 2024 Wikipedia mini mirror,
WWE.com, sibling fact files and dated news articles. Headline-only facts are
flagged in the .md.

Spelling: "Rhino" in ECW, TNA and AEW; "Rhyno" in WWF/WWE. The page title uses
Rhyno, his WWE name and the slug; the prose uses Rhino for ECW and TNA nights.

Deliberate omissions:
  * No Signature section. No star rating for any of his matches was found.
  * No career win-loss total. Cagematch is JS-gated; record.total is the row count.
  * No social links and no pulse section: handles not verified.
  * TNA World Tag Team title reigns (two, per Wrestling Inc) are counted in the
    titles section but have no rows: partners and dates were not verified.
  * Hardcore title reigns two and three are undated in every opened source, so
    only the first win (April 17, 2001) and the Mike Awesome loss are rows.
  * Undated bouts (Hardcore Heaven and Heat Wave 2000, Backlash 2001,
    SummerSlam 2001, the 2007 AJ Styles matches, Final Resolution 2010,
    TakeOver: Unstoppable, No Mercy 2016, the late-2024 Ryan Nemeth match, the
    May 2025 Nick Wayne match) are in the prose, not the table.
  * The 2005 release backstory and a December 2018 retirement headline stay in
    the .md only (single source / headline only).
  * Chris Benoit: named once in plain text (the WrestleMania XIX partner) and
    never linked, per the standing site rule.
"""

ROWS = [
    # ---- early career, as Terry Richards
    dict(result="L", date="1995-08-05", promo="WCW",
         event="WCW TV", opponent="Hacksaw Jim Duggan",
         stip="As Terry Richards; enhancement bout", title=""),
    dict(result="L", date="1995-09-24", promo="WCW",
         event="WCW TV", opponent="Road Warrior Hawk",
         stip="As Terry Richards; enhancement bout", title=""),
    dict(result="L", date="1995-11-06", promo="WWE",
         event="Monday Night Raw", opponent="Henry O. Godwinn",
         stip="As Terry Richards; enhancement bout", title=""),
    # ---- CWA, Germany
    dict(result="W", date="1998-10-10", promo="IND", type="tag",
         event="CWA, Germany", opponent="Rico de Cuba & August Smisl",
         stip="As Rhino Richards, with XL Legend; vacant title", title="CWA World Tag Team Championship"),
    # ---- ECW
    dict(result="L", date="1999-11-07", promo="ECW", type="tag",
         event="November to Remember 1999, Buffalo", opponent="The Sandman, Raven & Tommy Dreamer",
         stip="Six-man, with Lance Storm and Justin Credible", title=""),
    dict(result="L", date="2000-03-12", promo="ECW",
         event="Living Dangerously 2000", opponent="Super Crazy",
         stip="Tournament final for the vacant title", title="ECW World Television Championship"),
    dict(result="W", date="2000-04-22", promo="ECW", landmark=True,
         event="CyberSlam 2000, ECW Arena", opponent="Tajiri",
         stip="First ECW title", title="ECW World Television Championship"),
    dict(result="L", date="2000-08-26", promo="ECW",
         event="ECW", opponent="Kid Kash",
         stip="Title change after 126 days", title="ECW World Television Championship"),
    dict(result="W", date="2001-01-07", promo="ECW", landmark=True,
         event="Guilty as Charged 2001, Hammerstein Ballroom", opponent="The Sandman",
         stip="Impromptu match of about a minute, right after Sandman won the title; ECW's last PPV",
         title="ECW World Heavyweight Championship"),
    dict(result="W", date="2001-01-12", promo="ECW",
         event="ECW", opponent="The Sandman",
         stip="Title defense", title="ECW World Heavyweight Championship"),
    dict(result="W", date="2001-01-13", promo="ECW", landmark=True,
         event="ECW's final event", opponent="Spike Dudley",
         stip="Title defense; he is still champion when ECW folds", title="ECW World Heavyweight Championship"),
    # ---- WWF / WWE, first run
    dict(result="W", date="2001-04-17", promo="WWE", landmark=True,
         event="SmackDown", opponent="Kane",
         stip="First of three Hardcore title reigns", title="WWF Hardcore Championship"),
    dict(result="L", date="2001-06-25", promo="WWE",
         event="Raw", opponent="Mike Awesome",
         stip="Loses the title under the 24/7 rule", title="WWF Hardcore Championship"),
    dict(result="W", date="2001-07-22", promo="WWE", type="tag", landmark=True,
         event="InVasion 2001, Cleveland", opponent="Team WWF: Austin, Angle, Undertaker, Kane & Jericho",
         stip="Inaugural Brawl, Team WCW/ECW with Page, Booker T and the Dudley Boyz", title=""),
    dict(result="W", date="2001-09-23", promo="WWE", landmark=True,
         event="Unforgiven 2001", opponent="Tajiri",
         stip="Title change", title="WCW United States Championship"),
    dict(result="L", date="2001-10-22", promo="WWE",
         event="Raw", opponent="Kurt Angle",
         stip="Title change; neck surgery follows November 12", title="WCW United States Championship"),
    dict(result="L", date="2003-03-30", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XIX", opponent="Team Angle; Los Guerreros",
         stip="Triple threat tag, with Chris Benoit", title="WWE Tag Team Championship"),
    dict(result="L", date="2005-06-12", promo="WWE",
         event="ECW One Night Stand 2005", opponent="Sabu",
         stip="WWE's ECW reunion, two months after his release", title=""),
    # ---- TNA
    dict(result="W", date="2005-10-23", promo="TNA",
         event="Bound for Glory 2005, Orlando", opponent="Jeff Hardy, Abyss & Sabu",
         stip="Monster's Ball, his first of three matches that night", title=""),
    dict(result="W", date="2005-10-23", promo="TNA",
         event="Bound for Glory 2005, Orlando", opponent="10-man gauntlet",
         stip="Gauntlet for the Gold; earns the title shot after Kevin Nash is hospitalized", title=""),
    dict(result="W", date="2005-10-23", promo="TNA", landmark=True,
         event="Bound for Glory 2005, Orlando", opponent="Jeff Jarrett",
         stip="Gore, 5:30; Tito Ortiz referees", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2005-11-03", promo="TNA",
         event="Impact! special", opponent="Jeff Jarrett",
         stip="Title change; air date, taped earlier", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2006-02-12", promo="TNA",
         event="Against All Odds 2006", opponent="Abyss",
         stip="Falls Count Anywhere", title=""),
    dict(result="L", date="2006-10-22", promo="TNA",
         event="Bound for Glory 2006", opponent="Christian Cage",
         stip="Eight Mile Street Fight", title=""),
    dict(result="L", date="2006-11-16", promo="TNA",
         event="Impact!", opponent="Christian Cage",
         stip="Six sides of steel barbed wire match", title=""),
    dict(result="L", date="2007-10-14", promo="TNA",
         event="Bound for Glory 2007", opponent="Abyss, Raven & Black Reign",
         stip="Monster's Ball; Abyss wins", title=""),
    dict(result="W", date="2010-08-08", promo="TNA",
         event="Hardcore Justice 2010", opponent="Al Snow",
         stip="Three-way; the third entrant is not named in the source", title=""),
    dict(result="L", date="2010-09-05", promo="TNA",
         event="No Surrender 2010", opponent="Abyss",
         stip="Falls Count Anywhere", title=""),
    # ---- NJPW / ROH / independents
    dict(result="W", date="2011-05-13", promo="NJPW", type="tag",
         event="NJPW Invasion Tour, Rahway, New Jersey", opponent="Hiroshi Tanahashi & Togi Makabe",
         stip="Tag, with Charlie Haas", title=""),
    dict(result="L", date="2011-05-15", promo="NJPW",
         event="NJPW Invasion Tour, Philadelphia", opponent="Togi Makabe",
         stip="South Philadelphia Street Fight", title=""),
    dict(result="L", date="2011-06-26", promo="ROH",
         event="Best in the World 2011", opponent="Homicide",
         stip="ROH debut", title=""),
    dict(result="W", date="2011-09-17", promo="ROH", type="tag",
         event="Death Before Dishonor IX", opponent="Homicide & Jay Lethal",
         stip="Tag, with Tommaso Ciampa", title=""),
    dict(result="L", date="2012-09-15", promo="ROH",
         event="Death Before Dishonor X", opponent="Kevin Steen",
         stip="Title challenge", title="ROH World Championship"),
    dict(result="W", date="2012-10-06", promo="IND",
         event="House of Hardcore", opponent="Sami Callihan",
         stip="Singles", title=""),
    dict(result="W", date="2014-05-30", promo="IND",
         event="UCW", opponent="Chase Stevens",
         stip="Title change", title="UCW Heavyweight Championship"),
    dict(result="L", date="2014-09-18", promo="TNA",
         event="Impact Wrestling", opponent="Ethan Carter III",
         stip="New York City Street Fight; his last TNA match of that run", title=""),
    # ---- WWE, second run
    dict(result="W", date="2015-02-18", promo="WWE", landmark=True,
         event="NXT", opponent="Elias Samson",
         stip="Unannounced return to WWE", title=""),
    dict(result="L", date="2015-10-07", promo="WWE", type="tag",
         event="NXT TakeOver: Respect", opponent="Finn Balor & Samoa Joe",
         stip="Dusty Rhodes Tag Team Classic final, with Baron Corbin", title=""),
    dict(result="L", date="2015-12-13", promo="WWE", type="tag",
         event="TLC 2015, Boston", opponent="The Wyatt Family",
         stip="Eight-man elimination tables match, as the ECW Originals with the Dudley Boyz and Tommy Dreamer",
         title=""),
    dict(result="L", date="2016-07-20", promo="WWE",
         event="NXT", opponent="Samoa Joe",
         stip="By submission", title=""),
    dict(result="W", date="2016-08-09", promo="WWE",
         event="SmackDown Live", opponent="Heath Slater",
         stip="Singles; the two become partners", title=""),
    dict(result="W", date="2016-09-11", promo="WWE", type="tag", landmark=True,
         event="Backlash 2016, Richmond, Virginia", opponent="The Usos",
         stip="Tournament final, with Heath Slater; the inaugural champions",
         title="SmackDown Tag Team Championship"),
    dict(result="W", date="2016-09-13", promo="WWE", type="tag",
         event="SmackDown Live", opponent="The Ascension",
         stip="Title defense, with Heath Slater", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2016-10-25", promo="WWE", type="tag",
         event="SmackDown Live", opponent="The Spirit Squad",
         stip="Title defense, with Heath Slater", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2016-12-04", promo="WWE", type="tag",
         event="TLC 2016", opponent="Bray Wyatt & Randy Orton",
         stip="Title change after 84 days, with Heath Slater", title="SmackDown Tag Team Championship"),
    # ---- TNA return, AEW
    dict(result="W", date="2020-03-24", promo="TNA", type="tag",
         event="Impact Wrestling", opponent="Ohio Versus Everything",
         stip="Tag, with Sabu, in Sabu's final TNA match", title=""),
    dict(result="W", date="2026-07-29", promo="AEW",
         event="AEW Dynamite taping, Detroit (dark match)", opponent="Nick Comoroto",
         stip="Answers an open challenge to anyone from Detroit; wins with the Gore", title=""),
]

DATA = dict(
    slug="rhyno",
    name="Rhyno",
    realname="Terrance Guido Gerin",
    epithet="The War Machine",
    hook="Record, Titles & the Last ECW Champion",
    art="rhyno",

    meta_desc=("Rhyno (Rhino, Terry Gerin): the last ECW World Heavyweight Champion, two-time ECW TV "
               "Champion, three-time WWF Hardcore Champion, NWA World Champion in TNA, inaugural "
               "SmackDown Tag Team Champion with Heath Slater. Full sourced record and career."),
    og_desc=("The Gore, the last ECW World title, the Invasion, the US title, Bound for Glory 2005, "
             "Heath Slater and the SmackDown tag titles, and the TNA Hall of Fame, all sourced."),
    tw_desc="Rhyno: the last ECW World Heavyweight Champion, and the man behind the Gore.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1995",
    height_imp="5&#8242;10&#8243;",
    weight_lb="295",
    vitals_tagline="The Gore",
    support_note="Official &middot; Reference",
    sp_items=[
        dict(ic="WWE", title="Rhyno superstar profile", sub="WWE.com", tag="Read",
             href="https://www.wwe.com/superstars/rhyno"),
        dict(ic="WP", title="Career reference", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Rhyno"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick=("Last ECW World Heavyweight Champion &middot; NWA World Champion &middot; "
               "Inaugural SmackDown Tag Team Champion"),
    hero_tag="Detroit, Michigan &middot; <em>ECW &middot; WWF &middot; TNA &middot; WWE &middot; 1995&ndash;present</em>",
    now_label="NOW",
    now_bold="Independent, TNA Hall of Famer",
    now_tail=(" &middot; left TNA at the end of 2024; AEW books him at its Detroit tapings without a "
              "contract; latest report found: a dark-match win over Nick Comoroto, July 2026"),
    hstats=[
        dict(value="1",  x=False, label="Last ECW World Champion"),
        dict(value="2",  x=True,  label="ECW TV Title Reigns"),
        dict(value="3",  x=True,  label="WWF Hardcore Reigns"),
        dict(value="84", x=False, label="Days as First SD Tag Champs"),
    ],
    ghost_link="From Windsor's Can-Am school to the last ECW title",
    vlabel="Est. 1995 &middot; Detroit, Michigan",
    mono="RH",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Rhyno</b> is Terry Gerin, a 5-foot-10, 295-pound Detroit native who trained across the "
        "river at the Can-Am Wrestling School in Windsor, Ontario, under Scott D'Amore. He started "
        "as Terry Richards, losing to Hacksaw Jim Duggan and Road Warrior Hawk on WCW TV in 1995, "
        "then became Rhino Richards in Canada and in Germany's CWA, where he won the tag title "
        "with XL Legend in October 1998. Extreme Championship Wrestling signed him that month. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">94</span>'
        '<span class="pull-cap">days as the final ECW World Heavyweight Champion, January 7 to April 11, 2001</span></span>'
        "In ECW he shortened the name to Rhino and arrived as a heel beside Steve Corino and Jack "
        "Victory. He took the ECW World Television Championship from Tajiri at CyberSlam on April "
        "22, 2000, lost it to Kid Kash after 126 days, and won it back on September 9.",

        "His biggest ECW night was Guilty as Charged on January 7, 2001, the company's last "
        "pay-per-view. The Sandman won the ECW World Heavyweight Championship in a three-way, and "
        "Rhino beat him for it in an impromptu match of about a minute. WWE.com credits him as the "
        "first man to hold both ECW singles titles at once. He defended against Sandman on January "
        "12 and Spike Dudley on January 13 at ECW's final event, and he was still champion when "
        "the promotion folded. That makes him the last ECW World Heavyweight Champion.",

        "Two details get garbled. First, he did not take the title from Steve Corino. Sandman beat "
        "Corino and Justin Credible, and Rhino beat Sandman minutes later. Second, ECW did not end "
        "the night he won. Its last show was January 13, 2001, it closed in April, and the title "
        "was deactivated on April 11. The spelling changes too: Rhino in ECW, TNA and AEW, Rhyno in "
        "WWE.",

        "The WWF brought him in on Raw on March 19, 2001, as the muscle for Edge and Christian. He "
        "helped them win TLC II at WrestleMania X-Seven, won the Hardcore title from Kane on April "
        "17, and won it twice more that year. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">WWF Hardcore Championship reigns, all in 2001</span></span>'
        "In the Invasion he sided with the Alliance and was on the winning side of the Inaugural "
        "Brawl at InVasion on July 22. He Gored Chris Jericho through the SmackDown set and took the "
        "WCW United States title from Tajiri at Unforgiven on September 23. Kurt Angle beat him for "
        "it a month later. Neck surgery for two herniated discs kept him out until February 2003. "
        "He lost a triple threat tag title match at WrestleMania XIX with Chris Benoit as his "
        "partner, teamed with Tajiri in 2004, and was released on April 9, 2005.",

        "TNA signed him in July 2005, and at the first Bound for Glory on October 23 he wrestled "
        "three times in one night. He won Monster's Ball, won the Gauntlet for the Gold after Kevin "
        "Nash was hospitalized, and beat Jeff Jarrett for the NWA World Heavyweight Championship "
        "with the Gore. Jarrett took it back on Impact! on November 3. Rhino stayed through 2010, "
        "feuding with Abyss, Christian Cage and AJ Styles and joining EV 2.0, the ECW alumni group. "
        "He lost a First Blood match to Rob Van Dam at Final Resolution 2010, and Eric Bischoff then "
        "denied him a new contract. "
        "After ROH, a New Japan tour and a 2014 TNA return, he came back to WWE through NXT on "
        "February 18, 2015.",

        "With Heath Slater he won the SmackDown Tag Team Championship tournament at Backlash on "
        "September 11, 2016, beating The Usos in the final. They were the first champions and "
        "held the belts 84 days, until Bray Wyatt and Randy Orton beat them at TLC. That year he "
        "also ran for the Michigan House as a Republican in Dearborn's 15th District and lost the "
        "general election to Abdullah Hammoud, 18,097 to 9,999. He left WWE in 2019, returned to "
        "TNA, entered the TNA Hall of Fame at Bound for Glory 2024 in Detroit, and left the company "
        "at the end of that year. As of the latest report found, July 30, 2026, AEW books him at "
        "its Detroit tapings without a contract.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WCW", "IND", "ECW", "WWE", "TNA", "NJPW", "ROH", "AEW"],
        promo_labels={"WCW": "WCW", "IND": "Independents", "ECW": "ECW", "WWE": "WWF &amp; WWE",
                      "TNA": "TNA", "NJPW": "NJPW", "ROH": "ROH", "AEW": "AEW"},
        stats=[
            ("1&times;", "ECW World title"),
            ("2&times;", "ECW TV titles"),
            ("3&times;", "WWF Hardcore"),
            ("1&times;", "NWA World title"),
            ("1&times;", "SmackDown Tag"),
            ("1995",     "Debut"),
        ],
        lead=("Forty-seven documented bouts and title changes from 1995 to 2026, a highlight subset and "
              "not a career count. No career win&ndash;loss total is published because none was "
              "verified. Matches without an exact date, including his 2000 wins over The Sandman "
              "and his 2007 wins over AJ Styles, are in the prose. Filter by promotion or match "
              "type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "ECW World"),
            ("2&times;", "ECW TV"),
            ("3&times;", "WWF Hardcore"),
            ("1&times;", "NWA World"),
        ],
        lead=("The last man to hold the ECW World Heavyweight Championship, a world champion again "
              "in TNA, and half of the first SmackDown tag team champions."),
        rows=[
            dict(ic="E", name="ECW World Heavyweight Championship", count="1",
                 sub="January 7, 2001, Guilty as Charged, Hammerstein Ballroom, from The Sandman "
                     "&middot; <b>94 days</b> &middot; still champion when ECW folded; title "
                     "deactivated April 11, 2001"),
            dict(ic="TV", name="ECW World Television Championship", count="2",
                 sub="April 22, 2000, CyberSlam, from Tajiri &middot; <b>126 days</b>, lost to Kid "
                     "Kash August 26, 2000 &middot; regained September 9, 2000"),
            dict(ic="HC", name="WWF Hardcore Championship", count="3",
                 sub="First won April 17, 2001 on SmackDown from Kane &middot; two more reigns in "
                     "2001 &middot; lost to Mike Awesome on Raw June 25, 2001"),
            dict(ic="US", name="WCW United States Championship", count="1",
                 sub="September 23, 2001, Unforgiven, from Tajiri &middot; lost to Kurt Angle on "
                     "Raw October 22, 2001"),
            dict(ic="NW", name="NWA World Heavyweight Championship", count="1",
                 sub="October 23, 2005, Bound for Glory, Orlando, from Jeff Jarrett, his third "
                     "match of the night &middot; lost to Jarrett on Impact!, aired November 3, 2005"),
            dict(ic="SD", name="WWE SmackDown Tag Team Championship", count="1",
                 sub="With Heath Slater, the inaugural champions &middot; September 11, 2016, "
                     "Backlash, over The Usos &middot; <b>84 days</b>, lost to Bray Wyatt and Randy "
                     "Orton at TLC, December 4, 2016"),
            dict(ic="TT", name="TNA World Tag Team Championship", count="2",
                 sub="Two reigns during his 2019&ndash;2024 TNA run, per Wrestling Inc; partners "
                     "and dates not verified"),
            dict(ic="CW", name="CWA World Tag Team Championship", count="1+",
                 sub="With XL Legend, October 10, 1998, over Rico de Cuba and August Smisl &middot; "
                     "sources disagree on a second reign"),
            dict(ic="IN", name="Independent titles", count="15+",
                 sub="UCW Heavyweight (May 30, 2014, from Chase Stevens), XICW Midwest Heavyweight "
                     "three times, and heavyweight titles in BCW, EWP, FGA, IWC, LCW, MPW, PTW, UWE, "
                     "UXW, WSW, XWA and more"),
            dict(ic="HF", name="TNA Hall of Fame", count="2024",
                 sub="Class of 2024 with Bob Ryder, inducted at Bound for Glory in Detroit"),
            dict(ic="GG", name="TNA Gauntlet for the Gold", count="2005",
                 sub="Won at Bound for Glory 2005 to earn the NWA title shot"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="The groups and partners that framed each run.",
        cards=[
            dict(era="ECW &middot; 1999&ndash;2000",
                 name="With Steve Corino and Jack Victory",
                 members="Rhino, Steve Corino, Jack Victory",
                 desc="His first ECW alliance, as a heel. He also teamed with Lance Storm and Justin "
                      "Credible in a six-man loss at November to Remember 1999."),
            dict(era="WWF &middot; 2001",
                 name="Team RECK",
                 members="Rhyno, Edge, Christian, Kurt Angle",
                 desc="Formed around Judgment Day 2001. All four reached the King of the Ring "
                      "semifinals, where Edge eliminated Rhyno. He was Edge and Christian's "
                      "enforcer from his March 19 debut."),
            dict(era="WWF &middot; 2001",
                 name="The Alliance",
                 members="Rhyno and the invading WCW and ECW wrestlers",
                 desc="He joined when ECW invaded on the July 9, 2001 Raw and won the Inaugural "
                      "Brawl at InVasion. The Alliance suspended him on October 25 to explain his "
                      "neck surgery."),
            dict(era="TNA &middot; 2009",
                 name="Team 3D",
                 members="Rhino, Brother Ray, Brother Devon",
                 desc="After a heel turn in 2009 he joined Team 3D's faction, the former Dudley Boyz "
                      "he had known since ECW."),
            dict(era="TNA &middot; 2010",
                 name="EV 2.0",
                 members="Mick Foley, Rhino and other ECW alumni",
                 desc="The ECW alumni group. He joined on July 1, 2010, won a three-way at Hardcore "
                      "Justice, then was revealed as the group's traitor."),
            dict(era="WWE &middot; 2015",
                 name="The ECW Originals",
                 members="Rhyno, Bubba Ray Dudley, D-Von Dudley, Tommy Dreamer",
                 desc="Formed on Raw on December 7, 2015. They lost an eight-man elimination tables "
                      "match to the Wyatt Family at TLC in Boston."),
            dict(era="WWE &middot; 2016&ndash;2017",
                 name="Heath Slater &amp; Rhyno",
                 members="Rhyno, Heath Slater",
                 desc="Rhyno Gored Slater on July 26, 2016 and beat him on August 9. Then they "
                      "teamed, won the SmackDown tag title tournament and held the belts 84 days."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four names for one man, and a spelling that depends on who signed the checks.",
        cards=[
            dict(mono="TR", era="Detroit &middot; WCW &middot; WWF &middot; 1995", name="Terry Richards",
                 desc="His first ring name. He lost enhancement bouts to Hacksaw Jim Duggan, The "
                      "Renegade, the Nasty Boys and Road Warrior Hawk on WCW TV and to Henry O. "
                      "Godwinn on Raw."),
            dict(mono="RR", era="Canada &middot; CWA, Germany, 1997&ndash;1998", name="Rhino Richards",
                 desc="In THUG Life with Christian and Edge in Canada, then in Hanover, Germany, where "
                      "he won the CWA tag title in 1998."),
            dict(mono="RI", era="ECW &middot; TNA &middot; AEW &middot; 1999&ndash;2001, 2005&ndash;2014, 2019&ndash;", name="Rhino",
                 desc="The ECW spelling, and the name he took back in TNA in 2005. In TNA he was also "
                      "called the War Machine."),
            dict(mono="RY", era="WWF &middot; WWE &middot; 2001&ndash;2005, 2015&ndash;2019", name="Rhyno",
                 desc="The WWE spelling, used from his March 2001 debut and again from his February "
                      "2015 NXT return."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Windsor's Can-Am school to AEW's Detroit tapings.",
        rows=[
            dict(year="1995", title="Terry Richards",
                 desc="Trained by Scott D'Amore in Windsor. Loses to Hacksaw Jim Duggan on WCW TV on "
                      "August 5 and to Henry O. Godwinn on Raw on November 6."),
            dict(year="1998", title="CWA tag champion",
                 desc="As Rhino Richards in Germany, wins the CWA World Tag Team title with XL Legend "
                      "on October 10. Signs with ECW that month."),
            dict(year="1999", title="ECW debut",
                 desc="Arrives as Rhino beside Steve Corino and Jack Victory."),
            dict(year="2000", title="TV champion twice",
                 desc="Beats Tajiri at CyberSlam on April 22. Feuds with The Sandman. Loses the belt "
                      "to Kid Kash August 26 and regains it September 9."),
            dict(year="2001", title="Last ECW champion, then the WWF",
                 desc="Wins the ECW World title January 7. Debuts on Raw March 19, wins the Hardcore "
                      "title three times, the US title at Unforgiven, and has neck surgery November 12."),
            dict(year="2003", title="SmackDown return",
                 desc="Returns February 27 and wrestles in a triple threat tag title match at "
                      "WrestleMania XIX."),
            dict(year="2004", title="With Tajiri",
                 desc="Enters the Royal Rumble at No. 6. Moves to Raw and teams with Tajiri from July."),
            dict(year="2005", title="Released, then world champion",
                 desc="WWE releases him April 9. Loses to Sabu at One Night Stand. Debuts in TNA July "
                      "17 and wins the NWA title at Bound for Glory on October 23."),
            dict(year="2006", title="Abyss and Christian Cage",
                 desc="Falls Count Anywhere loss to Abyss in February. Loses to Christian Cage in an "
                      "Eight Mile Street Fight at Bound for Glory."),
            dict(year="2007", title="AJ Styles",
                 desc="Beats Styles in a Last Man Standing match and in Elevation X at Destination X."),
            dict(year="2010", title="EV 2.0",
                 desc="Joins the ECW alumni group July 1 and turns on it. Loses a First Blood match to Rob Van Dam at Final Resolution."),
            dict(year="2011", title="New Japan and ROH",
                 desc="Beats Hiroshi Tanahashi and Togi Makabe with Charlie Haas on May 13. Debuts for "
                      "ROH June 26."),
            dict(year="2012", title="Title shot in ROH",
                 desc="Challenges Kevin Steen for the ROH World title at Death Before Dishonor X on "
                      "September 15."),
            dict(year="2014", title="TNA, briefly",
                 desc="Returns June 20 for Ethan Carter III and loses to him in a street fight "
                      "September 18."),
            dict(year="2015", title="Back in WWE",
                 desc="Returns on NXT February 18. Reaches the Dusty Rhodes Tag Team Classic final "
                      "with Baron Corbin. Joins the ECW Originals in December."),
            dict(year="2016", title="First SmackDown tag champions",
                 desc="Wins the title with Heath Slater at Backlash on September 11. Loses the "
                      "Michigan House race on November 8. Loses the belts at TLC December 4."),
            dict(year="2019", title="Leaves WWE",
                 desc="His contract expires and he returns to TNA, then called Impact Wrestling."),
            dict(year="2024", title="Hall of Fame and exit",
                 desc="Enters the TNA Hall of Fame at Bound for Glory in Detroit. Wrestles Ryan "
                      "Nemeth at TNA's last taping of the year and leaves the company."),
            dict(year="2025", title="AEW in Detroit",
                 desc="Loses to Nick Wayne on AEW Dynamite in May and works ROH tapings that week."),
            dict(year="2026", title="Still wrestling",
                 desc="Beats Gama Singh Jr. on Maple Leaf Pro's first Mayhem episode. Beats Nick "
                      "Comoroto in an AEW dark match in Detroit in July."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he kept running into.",
        cards=[
            dict(name="The Sandman",
                 desc="Rhino beat him in title matches at Hardcore Heaven and Heat Wave in 2000, took "
                      "the ECW World title from him minutes after Sandman won it on January 7, 2001, "
                      "and beat him again on January 12."),
            dict(name="Tajiri",
                 desc="Rhino took two titles from him: the ECW TV title at CyberSlam 2000 and the WCW "
                      "United States title at Unforgiven 2001. In 2004 they were partners on Raw."),
            dict(name="Jeff Jarrett",
                 desc="Rhino Gored him for the NWA title at Bound for Glory 2005. Jarrett won it back "
                      "on Impact! and kept it at Turning Point."),
            dict(name="Abyss",
                 desc="Rhino won Monster's Ball over him in 2005. Abyss beat him in Falls Count "
                      "Anywhere matches in 2006 and 2010 and won Monster's Ball in 2007."),
            dict(name="Christian Cage",
                 desc="Old friend, 2006 opponent. Cage beat him in an Eight Mile Street Fight at Bound "
                      "for Glory and in a six sides of steel barbed wire match on Impact!."),
            dict(name="Chris Jericho",
                 desc="During the Invasion, Rhyno Gored Jericho through the SmackDown set on August 9, "
                      "2001. Jericho beat him at SummerSlam."),
            dict(name="The Usos",
                 desc="Rhyno and Heath Slater beat them in the SmackDown tag title tournament final "
                      "at Backlash 2016 and again at No Mercy."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="TV, PPV &amp; Film",
        lead="Where his biggest nights aired.",
        rows=[
            dict(when="2001", title="ECW Guilty as Charged", kind="PPV",
                 desc="ECW's last pay-per-view, January 7, 2001, Hammerstein Ballroom. He won the "
                      "world title in about a minute."),
            dict(when="2001", title="WWF InVasion", kind="PPV",
                 desc="July 22, 2001, Cleveland. Team WCW/ECW won the Inaugural Brawl."),
            dict(when="2003", title="WrestleMania XIX", kind="PPV",
                 desc="March 30, 2003. A triple threat tag title match won by Team Angle."),
            dict(when="2005", title="TNA Bound for Glory", kind="PPV",
                 desc="The first Bound for Glory, October 23, 2005. Three matches and the NWA World "
                      "title in one night."),
            dict(when="2011", title="Death from Above", kind="Film",
                 desc="His first film role, alongside Kurt Angle."),
            dict(when="2015", title="NXT TakeOver: Respect", kind="Special",
                 desc="October 7, 2015. The Dusty Rhodes Tag Team Classic final with Baron Corbin."),
            dict(when="2016", title="WWE Backlash", kind="PPV",
                 desc="September 11, 2016, Richmond. He and Heath Slater became the first SmackDown "
                      "Tag Team Champions."),
            dict(when="2025", title="AEW Dynamite", kind="TV",
                 desc="A loss to Nick Wayne in Detroit in May 2025. He also worked ROH tapings that week."),
        ],
    ),

    # ---------------------------------------------------------------- walk-out
    theme=dict(
        kicker="Entrance theme",
        since="WWF &middot; 2001&ndash;2004, 2015&ndash;2019",
        track="Tusk",
        artist="Jim Johnston",
        meta="WWE in-house theme &middot; also used in NXT",
        note=("<b>&ldquo;Tusk&rdquo;</b> by WWE composer Jim Johnston played him out from 2001 to 2004 "
              "and again from his February 18, 2015 NXT return. In ECW he walked out to "
              "&ldquo;Debonaire&rdquo; by Dope, and in TNA to Dale Oliver&rsquo;s "
              "&ldquo;Stampede.&rdquo; With Heath Slater he used &ldquo;More Than One Man.&rdquo;"),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=Rhyno+Tusk+theme+Jim+Johnston"),
            dict(svc="Spotify", sub="Search the track",
                 href="https://open.spotify.com/search/Tusk%20Jim%20Johnston"),
        ],
        lineage=[
            dict(date="1999&ndash;2001", title="Debonaire", who="Dope &middot; ECW", now=False),
            dict(date="2001&ndash;2004", title="Tusk", who="Jim Johnston &middot; WWF/WWE", now=False),
            dict(date="2005&ndash;2010", title="Stampede", who="Dale Oliver &middot; TNA", now=False),
            dict(date="2015&ndash;2019", title="Tusk", who="Jim Johnston &middot; NXT, WWE", now=True),
            dict(date="2016", title="More Than One Man", who="Jim Johnston &middot; with Heath Slater", now=False),
        ],
        foot=("Source: the Wikipedia article&rsquo;s entrance theme list, single source, not "
              "cross-checked. No Spotify track id was verified, so the band ships links only."),
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("1",  "Last ECW World Champion"),
            ("3",  "Matches at Bound for Glory 2005"),
            ("84", "Days as first SD tag champs"),
        ],
        rows=[
            dict(name="The last ECW World Heavyweight Champion",
                 sub="Won January 7, 2001 and held it until ECW folded; the title was deactivated "
                     "April 11, 2001."),
            dict(name="First to hold both ECW singles titles at once",
                 sub="WWE.com credits him with holding the World and TV titles together in 2001."),
            dict(name="Three matches, three wins, one world title",
                 sub="Monster's Ball, the Gauntlet for the Gold and the NWA title match at Bound for "
                     "Glory, October 23, 2005."),
            dict(name="Inaugural SmackDown Tag Team Champions",
                 sub="With Heath Slater, Backlash, September 11, 2016."),
            dict(name="Champion in ECW, WWF, TNA and WWE",
                 sub="ECW TV and World, WWF Hardcore and WCW US, NWA World in TNA, SmackDown Tag in "
                     "WWE, and two TNA tag reigns."),
            dict(name="TNA Hall of Fame",
                 sub="Class of 2024, inducted at Bound for Glory in his hometown of Detroit."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. No star rating "
                  "for any of his matches was found, so the page has no Signature section."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Rhyno"),
        dict(k="WWE.com", v="Rhyno superstar profile", href="https://www.wwe.com/superstars/rhyno"),
        dict(k="WWE.com", v="Backlash 2016: first SmackDown tag champions",
             href="https://www.wwe.com/shows/backlash/2016/heath-slater-rhyno-vs-usos-smackdown-tag-team-championship-results"),
        dict(k="WWE.com", v="TLC 2016: the title change",
             href="https://www.wwe.com/shows/wwetlc/2016/heath-slater-rhyno-vs-bray-wyatt-randy-orton-results"),
        dict(k="Wrestling Inc", v="TNA Hall of Fame class of 2024",
             href="https://www.wrestlinginc.com/1691278/tna-hall-fame-2024-inductees-include-former-wwe-ecw-star/"),
        dict(k="Wrestling Observer", v="Rhino finishing up with TNA",
             href="https://www.f4wonline.com/news/tna-wrestling/rhino-finishing-up-with-tna-wrestling-this-weekend"),
        dict(k="Slam Wrestling", v="AEW return report, July 29, 2026",
             href="https://slamwrestling.net/news/former-wwe-ecw-champion-set-for-aew-return/"),
        dict(k="Cultaholic", v="Detroit dark match, July 30, 2026",
             href="https://cultaholic.com/posts/what-rhino-did-at-aews-dynamite-taping-in-detroit"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/rhyno.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who was the last ECW World Heavyweight Champion?",
            a="Rhino. He won the title at Guilty as Charged on January 7, 2001 and was still champion "
              "when ECW folded. The title was deactivated on April 11, 2001, after 94 days.",
            q_ld="Who was the last ECW World Heavyweight Champion?",
            a_ld="Rhyno (Rhino, Terry Gerin) was the last ECW World Heavyweight Champion. He won the "
                 "title on January 7, 2001 at Guilty as Charged and held it until ECW closed; the "
                 "title was deactivated on April 11, 2001."),
        dict(
            q="How did Rhino win the ECW World Heavyweight Championship?",
            a="The Sandman won the title in a three-way over Steve Corino and Justin Credible at "
              "Guilty as Charged 2001. Rhino then beat Sandman in an impromptu match that lasted "
              "about a minute.",
            q_ld="How did Rhyno win the ECW World Heavyweight Championship?",
            a_ld="At ECW Guilty as Charged on January 7, 2001, The Sandman won the ECW World "
                 "Heavyweight Championship in a three-way, and Rhyno beat him for it minutes later in "
                 "an impromptu match of about one minute."),
        dict(
            q="Is it Rhino or Rhyno?",
            a="Both. He was Rhino in ECW, in TNA and in AEW. WWE spelled it Rhyno in both of his runs "
              "there, 2001 to 2005 and 2015 to 2019.",
            q_ld="What is the difference between Rhino and Rhyno in wrestling?",
            a_ld="Rhino and Rhyno are the same wrestler, Terry Gerin. He used the spelling Rhino in "
                 "ECW, TNA and AEW, and Rhyno in WWE from 2001 to 2005 and 2015 to 2019."),
        dict(
            q="What is Rhyno's finishing move?",
            a="The Gore, a running spear. He also used a spike piledriver called the Rhino Driver.",
            q_ld="What is Rhyno's finishing move?",
            a_ld="Rhyno's finishing move is the Gore, a running spear. He also used a spike "
                 "piledriver known as the Rhino Driver."),
        dict(
            q="How many times was Rhyno Hardcore Champion?",
            a="Three, all in 2001. The first came against Kane on SmackDown on April 17, 2001. He "
              "lost the belt to Mike Awesome on Raw on June 25, 2001.",
            q_ld="How many times was Rhyno WWF Hardcore Champion?",
            a_ld="Rhyno won the WWF Hardcore Championship three times in 2001, first from Kane on "
                 "April 17, 2001."),
        dict(
            q="Did Rhino win a world title in TNA?",
            a="Yes. At the first Bound for Glory on October 23, 2005 he won Monster's Ball and the "
              "Gauntlet for the Gold, then beat Jeff Jarrett for the NWA World Heavyweight "
              "Championship. Jarrett won it back on Impact!, aired November 3, 2005.",
            q_ld="Did Rhino win the NWA World Heavyweight Championship in TNA?",
            a_ld="Rhino won the NWA World Heavyweight Championship from Jeff Jarrett at TNA Bound for "
                 "Glory on October 23, 2005, and lost it back to Jarrett on Impact!, aired November "
                 "3, 2005."),
        dict(
            q="Who were the first SmackDown Tag Team Champions?",
            a="Heath Slater and Rhyno. They beat The Usos in the tournament final at Backlash on "
              "September 11, 2016 and held the titles 84 days, until TLC on December 4.",
            q_ld="Who were the first WWE SmackDown Tag Team Champions?",
            a_ld="Heath Slater and Rhyno became the first WWE SmackDown Tag Team Champions at Backlash "
                 "on September 11, 2016, beating The Usos. They lost the titles to Bray Wyatt and "
                 "Randy Orton at TLC on December 4, 2016."),
        dict(
            q="Did Rhyno run for office?",
            a="Yes. In 2016 he ran as a Republican for the Michigan House of Representatives in the "
              "15th District, Dearborn. He won the primary and lost the November 8 general election "
              "to Abdullah Hammoud, 18,097 to 9,999.",
            q_ld="Did Rhyno run for the Michigan House of Representatives?",
            a_ld="Rhyno (Terry Gerin) ran as a Republican for the Michigan House of Representatives, "
                 "15th District, in 2016. He lost the general election on November 8, 2016 to "
                 "Abdullah Hammoud, 18,097 votes to 9,999."),
        dict(
            q="Is Rhyno in the Hall of Fame?",
            a="He is in the TNA Hall of Fame, class of 2024, inducted at Bound for Glory in Detroit. "
              "No WWE Hall of Fame induction was found.",
            q_ld="Is Rhyno in the TNA Hall of Fame?",
            a_ld="Rhino (Rhyno) was inducted into the TNA Hall of Fame in 2024, at Bound for Glory in "
                 "Detroit, alongside Bob Ryder."),
        dict(
            q="Where is Rhino wrestling now?",
            a="He left TNA at the end of 2024 and said he was not done wrestling. AEW books him at "
              "its Detroit tapings without a contract. The latest report found, from July 30, 2026, "
              "covers a dark-match win over Nick Comoroto in Detroit.",
            q_ld="Where is Rhino wrestling in 2026?",
            a_ld="As of the latest report found (July 30, 2026), Rhino works independent dates and "
                 "AEW's Detroit tapings without a contract, after leaving TNA at the end of 2024."),
        dict(
            q="Who trained Rhyno?",
            a="Scott D'Amore, with Doug Chevalier and Mickey Doyle, at the Can-Am Wrestling School "
              "in Windsor, Ontario, across the river from his hometown of Detroit.",
            q_ld="Who trained Rhyno?",
            a_ld="Rhyno was trained by Scott D'Amore, Doug Chevalier and Mickey Doyle at the Can-Am "
                 "Wrestling School in Windsor, Ontario."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Terrance Guido Gerin"),
        dict(label="Born", value="October 7, 1975", sub="Detroit, Michigan"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm, billed"),
        dict(label="Weight", value="295 lb", sub="134 kg, billed"),
        dict(label="Trained by", value="Scott D&rsquo;Amore", sub="Can-Am Wrestling School, Windsor"),
        dict(label="Debut", value="1995", sub="sources differ: 1994 or March 10, 1995"),
        dict(label="Finisher", value="Gore", sub="running spear"),
        dict(label="Also known as", value="Rhino &middot; Rhino Richards &middot; Terry Richards &middot; War Machine"),
        dict(label="Hall of Fame", value="TNA, 2024"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1975-10-07",
    bornplace="Detroit, Michigan, United States",
    nationality="United States",
    height_cm=178,
    weight_kg=134,
    ld=dict(
        alternateName=["Rhino", "Terrance Guido Gerin", "Terry Gerin", "Rhino Richards",
                       "Terry Richards", "War Machine"],
        award=["ECW World Heavyweight Championship (1 reign, 2001, final champion)",
               "ECW World Television Championship (2 reigns, 2000)",
               "WWF Hardcore Championship (3 reigns, 2001)",
               "WCW United States Championship (1 reign, 2001)",
               "NWA World Heavyweight Championship (1 reign, 2005)",
               "WWE SmackDown Tag Team Championship (1 reign, with Heath Slater, 2016)",
               "TNA World Tag Team Championship (2 reigns)",
               "TNA Hall of Fame (2024)"],
        knowsAbout=["Professional wrestling", "Hardcore wrestling", "Extreme Championship Wrestling",
                    "WWE", "Total Nonstop Action Wrestling"],
        description="Rhyno, born Terrance Guido Gerin in Detroit in 1975, is an American professional "
                    "wrestler, also known as Rhino. He was the last ECW World Heavyweight Champion "
                    "and a two-time ECW World Television Champion, held the WWF Hardcore "
                    "Championship three times and the WCW United States Championship in 2001, won "
                    "the NWA World Heavyweight Championship in TNA in 2005, and with Heath Slater "
                    "became the first WWE SmackDown Tag Team Champions in 2016. He entered the TNA "
                    "Hall of Fame in 2024.",
        sameAs=["https://en.wikipedia.org/wiki/Rhyno", "https://www.wwe.com/superstars/rhyno"],
    ),
)
