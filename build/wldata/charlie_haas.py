# -*- coding: utf-8 -*-
"""Charlie Haas - dossier data.

Compiled November 9, 2026, from data/charlie-haas.md (every fact there carries a
URL). New page: there was no old Wrestle Lore page to harvest.

Status: semi-active. Wikipedia says that as of 2026 he "occasionally wrestles."
No dated 2026 match or announcement was found, so the "now" line says only that.
His brother Russ Haas died on December 15, 2001; the death is stated plainly
from Wikipedia's Russ Haas article (heart failure, after a heart attack that
September), with no further detail.

Deliberate omissions:
  * No career win-loss total. None was verified (Cagematch is JS-gated).
  * No Signature section. No star rating for any Haas match was verified.
  * No walk-out band. His entrance themes were not confirmed in an opened source.
  * No social links. No official account was verified.
  * No Team Angle tag-team page exists, so the factions slot is plain text.
  * Undated or opponent-less bouts (the 2000 WWF tryout against the Dupps with no
    published result, the WrestleMania XX four-way, the April 22, 2004 title win
    with Rico, the last Heat match, the 2013 turn on Benjamin, the 2016 Jax Dane
    match) are in the prose, not the record table.
  * Chris Benoit appears only as plain text in the WrestleMania XIX row
    (opponent_html, so no autolink), per the standing site rule.
"""

ROWS = [
    # ---- The Haas Brothers, independents and developmental
    dict(result="W", date="1998-07-22", promo="IND", type="tag", landmark=True,
         event="JAPW", opponent="The Skin Head Express",
         stip="With Russ; wins the vacant JAPW tag titles, the brothers' first belts",
         title="JAPW Tag Team Championship"),
    dict(result="L", date="1998-08-25", promo="IND", type="tag",
         event="JAPW", opponent="The Nation of Immigration",
         stip="With Russ; first reign ends", title="JAPW Tag Team Championship"),
    dict(result="W", date="1999-05-21", promo="IND", type="tag",
         event="JAPW", opponent="The Big Unit",
         stip="With Russ; second reign, 280 days, the longest in JAPW tag history",
         title="JAPW Tag Team Championship"),
    dict(result="L", date="1999-11-20", promo="IND", type="tag",
         event="CZW The War Begins", opponent="The King Pinz",
         stip="With Russ; CZW debut", title=""),
    dict(result="W", date="2000-02-12", promo="IND", type="tag",
         event="CZW Climbing the Ladder", opponent="Three-way tag match",
         stip="With Russ; wins the CZW tag titles", title="CZW World Tag Team Championship"),
    dict(result="L", date="2000-02-25", promo="IND", type="tag",
         event="JAPW", opponent="Da Hit Squad",
         stip="With Russ; ends the 280-day reign", title="JAPW Tag Team Championship"),
    dict(result="L", date="2000-07-10", promo="IND", type="tag",
         event="CZW Caged to the End", opponent="The Backseat Boyz",
         stip="With Russ; date disputed, some sources say June", title="CZW World Tag Team Championship"),
    dict(result="W", date="2001-02-21", promo="IND", type="tag",
         event="Memphis Championship Wrestling", opponent="The Dupps",
         stip="With Russ, in WWF developmental; first of three MCW reigns",
         title="MCW Southern Tag Team Championship"),
    dict(result="L", date="2001-04-07", promo="IND", type="tag",
         event="ECWA", opponent="Low Ki & American Dragon",
         stip="With Russ; their last ECWA date", title="ECWA Tag Team Championship"),
    dict(result="L", date="2001-06-13", promo="IND", type="tag",
         event="Memphis Championship Wrestling", opponent="The APA",
         stip="With Russ; third MCW reign ends", title="MCW Southern Tag Team Championship"),
    dict(result="L", date="2001-09-18", promo="WWF", type="tag", landmark=True,
         event="Sunday Night Heat dark match", opponent="The Island Boyz",
         stip="The Haas Brothers' last match together; Russ died December 15, 2001", title=""),
    dict(result="W", date="2002-01-02", promo="IND",
         event="HWA, Cincinnati", opponent="Val Venis",
         stip="His first singles title, wrestling as R.C. Haas", title="HWA Heavyweight Championship"),
    dict(result="L", date="2002-10-22", promo="WWE", type="tag",
         event="Velocity dark match", opponent="Bill DeMott & Val Venis",
         stip="First match with Shelton Benjamin", title=""),
    # ---- Team Angle / World's Greatest Tag Team, WWE
    dict(result="W", date="2003-02-06", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Los Guerreros",
         stip="Team Angle, with Benjamin, six weeks after their TV debut",
         title="WWE Tag Team Championship"),
    dict(result="W", date="2003-03-30", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XIX", opponent_html=True,
         opponent="Los Guerreros; Chris Benoit &amp; Rhyno",
         stip="Triple threat, titles retained", title="WWE Tag Team Championship"),
    dict(result="L", date="2003-05-18", promo="WWE", type="tag", landmark=True,
         event="Judgment Day", opponent="Eddie Guerrero & Tajiri",
         stip="Ladder match, titles lost", title="WWE Tag Team Championship"),
    dict(result="W", date="2003-07-03", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Eddie Guerrero & Tajiri",
         stip="Second reign, three weeks after Angle fired them", title="WWE Tag Team Championship"),
    dict(result="L", date="2003-09-18", promo="WWE", type="tag",
         event="SmackDown", opponent="Los Guerreros",
         stip="Second reign ends", title="WWE Tag Team Championship"),
    dict(result="L", date="2004-06-17", promo="WWE", type="tag",
         event="SmackDown", opponent="The Dudley Boyz",
         stip="With Rico; third reign ends after 56 days", title="WWE Tag Team Championship"),
    dict(result="W", date="2005-08-13", promo="IND",
         event="Ballpark Brawl V", opponent="Christopher Daniels & Chris Sabin",
         stip="Triple threat, a month after his first WWE release", title="Ballpark Brawl title"),
    dict(result="W", date="2006-04-17", promo="WWE", landmark=True,
         event="Raw", opponent="Shelton Benjamin",
         stip="WWE return as Rob Van Dam's pick, against his old partner", title=""),
    dict(result="W", date="2006-12-11", promo="WWE", type="tag",
         event="Raw", opponent="The Highlanders",
         stip="The World's Greatest Tag Team is back", title=""),
    dict(result="W", date="2007-01-29", promo="WWE", type="tag",
         event="Raw", opponent="Cryme Tyme",
         stip="Ends Cryme Tyme's unbeaten streak", title=""),
    dict(result="L", date="2007-04-02", promo="WWE", type="tag",
         event="Raw", opponent="Ric Flair & Carlito", stip="Tag", title=""),
    dict(result="W", date="2007-04-16", promo="WWE", type="tag",
         event="Raw", opponent="Ric Flair & Carlito",
         stip="Haas distracts Carlito for the win", title=""),
    dict(result="L", date="2007-06-03", promo="WWE", type="tag", landmark=True,
         event="One Night Stand", opponent="The Hardy Boyz",
         stip="Ladder match", title="World Tag Team Championship"),
    dict(result="W", date="2007-07-23", promo="WWE", type="tag",
         event="Raw", opponent="Paul London & Brian Kendrick",
         stip="Ends the feud; the team adds \"Self-Proclaimed\"", title=""),
    dict(result="L", date="2008-08-25", promo="WWE",
         event="Raw", opponent="Primo",
         stip="First impersonation, as \"Charlito\"", title=""),
    dict(result="L", date="2009-05-08", promo="WWE",
         event="SmackDown", opponent="John Morrison",
         stip="Returns as a heel, Benjamin in his corner", title=""),
    dict(result="L", date="2009-05-15", promo="WWE", type="tag",
         event="SmackDown", opponent="John Morrison & CM Punk",
         stip="Unofficial reunion with Benjamin", title=""),
    dict(result="L", date="2009-07-24", promo="WWE",
         event="SmackDown", opponent="R-Truth", stip="Singles", title=""),
    dict(result="NC", date="2009-07-31", promo="WWE",
         event="SmackDown", opponent="The Great Khali",
         stip="No contest after Kane interferes", title=""),
    dict(result="L", date="2009-12-31", promo="WWE", type="tag", landmark=True,
         event="Superstars", opponent="Cryme Tyme",
         stip="With Mike Knox; his last WWE match", title=""),
    # ---- Independents, ROH, NJPW
    dict(result="W", date="2010-03-20", promo="IND",
         event="JAPW", opponent="Devon Moore",
         stip="Three weeks after his WWE release", title="JAPW New Jersey State Championship"),
    dict(result="W", date="2010-09-10", promo="NWA",
         event="NWA, Amarillo", opponent="Michael Faith",
         stip="Singles", title="NWA Texas Heavyweight Championship"),
    dict(result="L", date="2010-09-11", promo="ROH", type="tag",
         event="Glory By Honor IX", opponent="Kings of Wrestling",
         stip="ROH debut with Benjamin, non-title", title=""),
    dict(result="W", date="2010-12-09", promo="ROH", type="tag",
         event="ROH TV tapings", opponent="The Bravado Brothers",
         stip="With Benjamin", title=""),
    dict(result="W", date="2011-02-26", promo="ROH", type="tag",
         event="9th Anniversary Show", opponent="The Briscoe Brothers",
         stip="Main event, earns a title shot", title=""),
    dict(result="W", date="2011-04-01", promo="ROH", type="tag", landmark=True,
         event="Honor Takes Center Stage, Chapter 1", opponent="Kings of Wrestling",
         stip="With Benjamin; first ROH title reign", title="ROH World Tag Team Championship"),
    dict(result="W", date="2011-05-13", promo="NJPW", type="tag",
         event="NJPW Invasion Tour, Rahway", opponent="Hiroshi Tanahashi & Togi Makabe",
         stip="With Rhyno", title=""),
    dict(result="L", date="2011-05-14", promo="NJPW",
         event="NJPW Invasion Tour, New York", opponent="Hiroshi Tanahashi",
         stip="Singles challenge", title=""),
    dict(result="W", date="2011-06-26", promo="ROH", type="tag",
         event="Best in the World 2011", opponent="Briscoes, Kings of Wrestling, All Night Express",
         stip="Four-way, titles retained", title="ROH World Tag Team Championship"),
    dict(result="L", date="2011-12-17", promo="IND",
         event="FWE", opponent="Eric Young",
         stip="Loses the title he won as inaugural champion", title="FWE Heavyweight Championship"),
    dict(result="L", date="2011-12-23", promo="ROH", type="tag",
         event="Final Battle 2011", opponent="The Briscoe Brothers",
         stip="Titles lost; the team turns heel", title="ROH World Tag Team Championship"),
    dict(result="W", date="2012-05-12", promo="ROH", type="tag", landmark=True,
         event="Border Wars 2012", opponent="The Briscoe Brothers",
         stip="With Benjamin; second ROH reign", title="ROH World Tag Team Championship"),
    dict(result="L", date="2012-06-24", promo="ROH", type="tag",
         event="Best in the World 2012", opponent="Kenny King & Rhett Titus",
         stip="Titles lost", title="ROH World Tag Team Championship"),
    dict(result="L", date="2013-03-02", promo="ROH",
         event="11th Anniversary Show", opponent="B.J. Whitmer",
         stip="No-holds-barred; four weeks before he announced his retirement", title=""),
    dict(result="W", date="2014-11-15", promo="IND", type="tag", landmark=True,
         event="JAPW 18th Anniversary Show", opponent="Chris Sabin & Teddy Hart",
         stip="Main event with Benjamin; Kurt Angle on hand for the Team Angle reunion", title=""),
    dict(result="W", date="2015-11-21", promo="IND", type="tag",
         event="OVW Danny Davis Invitational", opponent="The Wild Boyz",
         stip="With Benjamin; tournament win", title=""),
    dict(result="W", date="2021-02-06", promo="IND",
         event="SWE, Irving, Texas", opponent="Tim Storm",
         stip="Singles, after a two-year retirement", title="SWE Heavyweight Championship"),
    dict(result="L", date="2022-01-20", promo="TNA", landmark=True,
         event="Impact", opponent="Josh Alexander",
         stip="Impact debut match (air date); he took a concussion", title=""),
]

DATA = dict(
    slug="charlie-haas",
    name="Charlie Haas",
    realname="Charles Doyle Haas II",
    epithet="Team Angle",
    hook="Record, Tag Titles & Russ",
    art="charlie-haas",

    meta_desc=("Charlie Haas: Seton Hall wrestler, half of the Haas Brothers with his late brother "
               "Russ, Team Angle and the World's Greatest Tag Team with Shelton Benjamin, three-time "
               "WWE tag champion, two-time ROH tag champion. Full sourced record and career."),
    og_desc=("The Haas Brothers, Team Angle, the World's Greatest Tag Team, Miss Jackie, the 2008 "
             "impersonations and two ROH title reigns, all sourced."),
    tw_desc="Charlie Haas: a Seton Hall wrestler who lost his brother and partner at 27, then won three WWE tag titles.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1996",
    height_imp="6&#8242;2&#8243;",
    weight_lb="249",
    vitals_tagline="The World's Greatest Tag Team",
    support_note="Read &middot; Watch &middot; History",
    sp_items=[
        dict(ic="W", title="WWE.com Archive", sub="Haas gets a second chance, 2006",
             tag="Read", href="https://www.wwe.com/inside/news/archive/haasgetssecondchance"),
        dict(ic="TA", title="World's Greatest Tag Team", sub="Team history",
             tag="Read", href="https://en.wikipedia.org/wiki/World%27s_Greatest_Tag_Team"),
        dict(ic="RH", title="Russ Haas", sub="His brother and first partner",
             tag="Read", href="https://en.wikipedia.org/wiki/Russ_Haas"),
        dict(ic="CVV", title="On the impersonations", sub="Chris Van Vliet interview, via Fightful",
             tag="Read", charity=True,
             href="https://www.fightful.com/wrestling/charlie-haas-not-proud-his-impersonation-gimmick-wwe-shares-who-he-regrets-impersonating"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Three WWE tag titles &middot; two ROH tag titles &middot; PWI Tag Team of the Year 2003",
    hero_tag="Edmond, Oklahoma &middot; billed from Dallas, Texas &middot; <em>JAPW &middot; CZW &middot; "
             "WWE &middot; ROH &middot; Texas indies &middot; 1996&ndash;present</em>",
    now_label="NOW",
    now_bold="Occasional independent dates",
    now_tail=(" &middot; based in Texas; Wikipedia lists him as wrestling occasionally as of 2026; his last "
              "national TV match was against Josh Alexander on Impact in January 2022"),
    hstats=[
        dict(value="3",    x=True,  label="WWE Tag Titles"),
        dict(value="2",    x=True,  label="ROH Tag Titles"),
        dict(value="280",  x=False, label="Day JAPW Reign with Russ"),
        dict(value="2003", x=False, label="PWI Tag Team of the Year"),
    ],
    ghost_link="From Seton Hall to Team Angle, with Russ on his wrist tape",
    vlabel="Est. 1996 &middot; Edmond, Oklahoma",
    mono="CH",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Charlie Haas</b> came to pro wrestling from the amateur mat. He wrestled at Seton Hall "
        "University on a scholarship, won the Big East twice, took a degree in economics and "
        "business, and worked as a stockbroker at Goldman Sachs before he started wrestling in "
        "1996. His younger brother Russ, also a Seton Hall wrestler, became his partner. As the "
        "<b>Haas Brothers</b> they won tag titles in JAPW, CZW, PCW, ECWA and Memphis Championship "
        "Wrestling. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">280</span>'
        '<span class="pull-cap">days, the Haas Brothers&rsquo; second JAPW tag reign, the longest in the title&rsquo;s history</span></span>'
        "Their second JAPW reign lasted 280 days, the longest in that title's history. A tryout at "
        "Madison Square Garden on August 7, 2000 earned both brothers WWF developmental contracts "
        "the next day.",

        "Russ Haas died on December 15, 2001, in Cincinnati, at 27. Wikipedia records the cause as "
        "heart failure, after a heart attack that September. Charlie kept wrestling as "
        "<b>R.C. Haas</b>, for Russ and Charlie, and wrote RUSS on his wrist tape. He won the HWA "
        "Heavyweight Championship from Val Venis on January 2, 2002, his first singles title. In "
        "2022 he said Russ was supposed to be part of the team WWE built next.",

        "That team was <b>Team Angle</b>. Paul Heyman introduced Haas and Shelton Benjamin on "
        "SmackDown on December 26, 2002 as a gift to Kurt Angle. Six weeks later, on February 6, "
        "2003, they won the WWE Tag Team Championship from Los Guerreros, and they kept it at "
        "WrestleMania XIX. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">WWE Tag Team Championship reigns: two with Shelton Benjamin in 2003, one with Rico in 2004</span></span>'
        "Angle fired them on June 12, 2003, and they renamed themselves the <b>World's Greatest Tag "
        "Team</b>. They regained the titles on July 3 and won Pro Wrestling Illustrated's Tag Team "
        "of the Year. Haas won the belts a third time with Rico on April 22, 2004, with Miss Jackie "
        "in his corner. WWE released him in July 2005 and brought him back in April 2006. In 2008 "
        "he spent eight months impersonating other wrestlers, a run that won him a Slammy and that "
        "he later said he was not proud of. WWE released him again on February 28, 2010. In Ring "
        "of Honor he and Benjamin won the ROH World Tag Team Championship twice, in April 2011 and "
        "May 2012.",

        "Charlie Haas did not stay retired. He announced his retirement on March 30, 2013, the "
        "same day he left ROH, and was back within months. After a later two-year break he "
        "returned in 2020 on the Texas independent scene, won the SWE Heavyweight Championship on "
        "February 6, 2021, and debuted for Impact in January 2022, where he took a concussion "
        "against Josh Alexander and said the match &ldquo;lit a new fire&rdquo; in him. As of "
        "2026 he still wrestles occasionally.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "WWF", "WWE", "NWA", "ROH", "NJPW", "TNA"],
        promo_labels={"IND": "Indies", "WWF": "WWF", "WWE": "WWE", "NWA": "NWA",
                      "ROH": "Ring of Honor", "NJPW": "NJPW", "TNA": "Impact"},
        stats=[
            ("3&times;", "WWE Tag titles"),
            ("2&times;", "ROH Tag titles"),
            ("2&times;", "JAPW Tag titles"),
            ("3&times;", "MCW Southern Tag"),
            ("2003",     "PWI Team of the Year"),
            ("2009",     "Last WWE match"),
        ],
        lead=("Fifty-one documented bouts and title changes from 1998 to 2022, a highlight subset and "
              "not a career count. No career win&ndash;loss total is published because none was "
              "verified. Filter by promotion or match type, tap a column header to sort, and turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "WWE Tag Team"),
            ("2&times;", "ROH World Tag Team"),
            ("9",        "Tag reigns with Russ"),
            ("2003",     "PWI Tag Team of the Year"),
        ],
        lead=("A tag wrestler first. Every major title he held was won with a partner: his brother, "
              "then Shelton Benjamin, then Rico. The singles belts came on the independents."),
        rows=[
            dict(ic="T", name="WWE Tag Team Championship", count="3",
                 sub="With Shelton Benjamin: February 6, 2003 from Los Guerreros, lost May 18, 2003 to "
                     "Eddie Guerrero and Tajiri in a ladder match at Judgment Day &middot; July 3, 2003 "
                     "from Guerrero and Tajiri, lost September 18, 2003 to Los Guerreros &middot; with "
                     "Rico: April 22, 2004, lost June 17, 2004 to the Dudley Boyz"),
            dict(ic="R", name="ROH World Tag Team Championship", count="2",
                 sub="With Benjamin: April 1, 2011 from the Kings of Wrestling at Honor Takes Center "
                     "Stage, lost December 23, 2011 to the Briscoes at Final Battle &middot; May 12, 2012 "
                     "from the Briscoes at Border Wars, lost June 24, 2012 to Kenny King and Rhett Titus"),
            dict(ic="J", name="JAPW Tag Team Championship", count="2",
                 sub="With Russ: July 22, 1998 to August 25, 1998 &middot; May 21, 1999 to February 25, "
                     "2000, 280 days, the longest reign in the title&rsquo;s history"),
            dict(ic="M", name="MCW Southern Tag Team Championship", count="3",
                 sub="With Russ, in WWF developmental: from February 21, 2001; twice regained the same "
                     "night they lost it, May 25 and June 1; lost June 13, 2001 to the APA"),
            dict(ic="C", name="CZW World Tag Team Championship", count="1",
                 sub="With Russ: February 12, 2000, three-way at Climbing the Ladder; lost to the "
                     "Backseat Boyz in summer 2000 (sources disagree on June or July)"),
            dict(ic="E", name="ECWA &amp; PCW Tag Team Championships", count="2",
                 sub="With Russ, one reign each, 2000&ndash;2001; the ECWA reign ended April 7, 2001 "
                     "against Low Ki and American Dragon"),
            dict(ic="H", name="HWA Heavyweight Championship", count="1",
                 sub="January 2, 2002 from Val Venis, his first singles title; stripped January 29 on a "
                     "scripted contract loophole"),
            dict(ic="TX", name="NWA Texas Heavyweight Championship", count="1",
                 sub="September 10, 2010 from Michael Faith in Amarillo"),
            dict(ic="NJ", name="JAPW New Jersey State Championship", count="1",
                 sub="March 20, 2010 from Devon Moore"),
            dict(ic="F", name="FWE Heavyweight Championship", count="1",
                 sub="Inaugural champion, August 20, 2011; lost December 17, 2011 to Eric Young"),
            dict(ic="S", name="SWE Heavyweight Championship", count="1",
                 sub="February 6, 2021 from Tim Storm in Irving, Texas"),
            dict(ic="HOF", name="ECWA and JAPW Halls of Fame", count="2",
                 sub="ECWA Class of 2004 and JAPW Class of 2007 (October 27, 2007), both with Russ"),
            dict(ic="PWI", name="PWI Tag Team of the Year", count="1",
                 sub="2003, with Benjamin &middot; No. 25 in the PWI 500 that year"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He was almost never on his own.",
        cards=[
            dict(era="Indies &middot; 1998&ndash;2001",
                 name="The Haas Brothers",
                 members="Charlie Haas, Russ Haas",
                 desc="Brothers and Seton Hall wrestlers. Tag titles in JAPW, CZW, PCW, ECWA and MCW, "
                      "a WWF tryout at Madison Square Garden in 2000, and a last match together on "
                      "September 18, 2001. Russ died that December."),
            dict(era="WWE &middot; 2002&ndash;2003",
                 name="Team Angle",
                 members="Kurt Angle, Charlie Haas, Shelton Benjamin; introduced by Paul Heyman",
                 desc="Heyman's contingency plan for Angle, debuted December 26, 2002. Haas and "
                      "Benjamin won the WWE Tag Team Championship on February 6, 2003. Angle fired "
                      "them on June 12, 2003. The trio reunited in JAPW on November 15, 2014."),
            dict(era="WWE &middot; ROH &middot; 2003&ndash;2013",
                 name="The World's Greatest Tag Team",
                 members="Charlie Haas, Shelton Benjamin",
                 desc="Self-named after Angle fired them. Two WWE tag reigns, PWI Tag Team of the Year "
                      "2003, a 2006&ndash;2007 Raw reunion, and two ROH tag reigns as Wrestling's "
                      "Greatest Tag Team. Haas turned on Benjamin on February 2, 2013."),
            dict(era="WWE &middot; 2004",
                 name="Haas &amp; Rico, with Miss Jackie",
                 members="Charlie Haas, Rico; managed by Jackie Gayda",
                 desc="Won the WWE Tag Team Championship on April 22, 2004 and lost it to the Dudley "
                      "Boyz on June 17. Haas married Gayda in 2005."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="The amateur, the brother, the partner, and for eight months, everyone else.",
        cards=[
            dict(mono="SH", era="Seton Hall &middot; to 1990s", name="The amateur",
                 desc="Scholarship wrestler and two-time Big East champion, then a Goldman Sachs "
                      "stockbroker before his 1996 debut."),
            dict(mono="HB", era="Indies &middot; 1998&ndash;2001", name="Half of the Haas Brothers",
                 desc="Russ's partner in the New Jersey and Philadelphia independents, then in WWF "
                      "developmental in Memphis and Cincinnati."),
            dict(mono="RC", era="HWA &middot; OVW &middot; 2002", name="R.C. Haas",
                 desc="Russ-Charlie. The name he wrestled under after his brother's death, with RUSS "
                      "on his wrist tape, until SmackDown called."),
            dict(mono="TA", era="WWE &middot; 2002&ndash;2007", name="Team Angle, then the WGTT",
                 desc="Kurt Angle's hired help, then the self-proclaimed World's Greatest Tag Team. "
                      "Miss Jackie came in 2004."),
            dict(mono="IM", era="WWE &middot; 2008&ndash;2009", name="The impersonator",
                 desc="A masked luchador act early in 2008, then from August 25 impressions of John "
                      "Cena, JBL, Jim Ross, Hulk Hogan, Beth Phoenix and more. He regretted the JR one most."),
            dict(mono="RO", era="ROH &middot; 2010&ndash;2013", name="Wrestling's Greatest Tag Team",
                 desc="Two ROH World Tag Team title reigns with Benjamin, a heel turn at Final Battle "
                      "2011, and a turn on his partner in 2013."),
            dict(mono="TX", era="Texas &middot; 2020&ndash;present", name="The comeback",
                 desc="SWE champion in 2021, an Impact run in 2022, and occasional dates since."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From the Big East to SmackDown, and back to the Texas independents.",
        rows=[
            dict(year="1996", title="Debut",
                 desc="Leaves stockbroking for wrestling after his Seton Hall career."),
            dict(year="1998", title="The Haas Brothers",
                 desc="Teams with Russ in JAPW and wins the vacant tag titles on July 22."),
            dict(year="1999", title="The 280-day reign",
                 desc="Second JAPW tag title reign from May 21, the longest in its history; CZW debut "
                      "on November 20."),
            dict(year="2000", title="Signed by the WWF",
                 desc="CZW tag champions on February 12. A Madison Square Garden tryout against the "
                      "Dupps on August 7 earns both brothers developmental deals the next day."),
            dict(year="2001", title="Russ dies",
                 desc="Three MCW Southern tag reigns. The brothers' last match is a Heat dark match on "
                      "September 18. Russ dies on December 15, aged 27. Raw pays tribute two days later."),
            dict(year="2002", title="R.C. Haas, then Team Angle",
                 desc="HWA Heavyweight champion on January 2. Paired with Shelton Benjamin, he debuts on "
                      "SmackDown on December 26 as Team Angle."),
            dict(year="2003", title="WWE tag champions twice",
                 desc="Wins the titles on February 6, keeps them at WrestleMania XIX, loses the "
                      "Judgment Day ladder match, is fired by Angle on June 12 and wins the titles back "
                      "on July 3. PWI Tag Team of the Year."),
            dict(year="2004", title="Rico and Miss Jackie",
                 desc="Benjamin goes to Raw on March 22. Haas wins the tag titles with Rico on April 22 "
                      "and loses them to the Dudley Boyz on June 17."),
            dict(year="2005", title="First release",
                 desc="Released with Jackie Gayda on July 8; wins the Ballpark Brawl title on August 13."),
            dict(year="2006", title="Back on Raw",
                 desc="Beats Benjamin in his return on April 17. The WGTT reunites on December 11."),
            dict(year="2007", title="One Night Stand ladder match",
                 desc="Loses to the Hardy Boyz for the World Tag Team Championship on June 3. The team "
                      "ends when Benjamin moves to ECW in November."),
            dict(year="2008", title="The impersonations",
                 desc="A masked luchador act, then impressions from August 25. Wins a Slammy for Best "
                      "Impersonation as the GlamaHaas."),
            dict(year="2009", title="Last WWE match",
                 desc="Drafted to SmackDown in April. Loses with Mike Knox to Cryme Tyme on Superstars "
                      "on December 31."),
            dict(year="2010", title="Released; Ring of Honor",
                 desc="Released February 28. NWA Texas champion September 10; ROH debut with Benjamin "
                      "September 11."),
            dict(year="2011", title="ROH tag champions",
                 desc="Win the titles from the Kings of Wrestling on April 1, work NJPW's Invasion Tour "
                      "in May, and lose the belts to the Briscoes on December 23."),
            dict(year="2012", title="Second ROH reign",
                 desc="Regain the titles on May 12 and lose them on June 24."),
            dict(year="2013", title="Turn and retirement",
                 desc="Turns on Benjamin on February 2, loses to B.J. Whitmer on March 2, and announces "
                      "his retirement on March 30. He is back within months."),
            dict(year="2014", title="Team Angle reunion",
                 desc="Angle, Haas and Benjamin together again at JAPW on November 15, 11 years on."),
            dict(year="2020", title="Comeback in Texas",
                 desc="Returns after a two-year retirement, working SWE Fury."),
            dict(year="2021", title="SWE champion",
                 desc="Beats Tim Storm for the SWE Heavyweight Championship on February 6."),
            dict(year="2022", title="Impact",
                 desc="Debuts January 13 confronting Josh Alexander and loses to him on January 20, "
                      "taking a concussion."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Most of his rivals came in pairs.",
        cards=[
            dict(name="Kurt Angle", slug="kurt-angle",
                 desc="The boss. Angle took Team Angle as a gift in December 2002 and fired Haas and "
                      "Benjamin on June 12, 2003 after they blamed him for losing the titles. They "
                      "wrestled him for weeks. All three reunited in JAPW in 2014."),
            dict(name="Eddie Guerrero",
                 desc="Los Guerreros lost the titles to them on February 6, 2003. Guerrero and Tajiri "
                      "took them back in the Judgment Day ladder match, lost them on July 3, and the "
                      "reformed Los Guerreros won them on September 18."),
            dict(name="The Briscoe Brothers",
                 desc="Haas and Benjamin beat them in the ROH 9th Anniversary Show main event, lost the "
                      "ROH titles to them at Final Battle 2011, and took the belts back at Border Wars "
                      "2012. The 2013 turn on Benjamin happened in a match against them."),
            dict(name="Kings of Wrestling",
                 desc="Beat the WGTT in its ROH debut on September 11, 2010, then lost the ROH World Tag "
                      "Team Championship to them on April 1, 2011."),
            dict(name="Cryme Tyme",
                 desc="The 2006&ndash;2007 Raw feud. Haas and Benjamin ended their unbeaten streak on "
                      "January 29, 2007. Cryme Tyme beat Haas in his last WWE match, December 31, 2009."),
            dict(name="Shelton Benjamin",
                 desc="His partner for most of a decade, his opponent in the 2006 Raw return, and the man "
                      "he turned on in ROH on February 2, 2013."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Life",
        lead="What exists on the record outside the ring.",
        rows=[
            dict(when="2004&ndash;05", title="Miss Jackie storyline", kind="TV",
                 desc="Jackie Gayda as his valet and on-screen fiancée; a love triangle with Dawn Marie "
                      "ended at Armageddon 2004 with Haas as special referee."),
            dict(when="2008", title="Slammy Award", kind="Award",
                 desc="Best Impersonation, for the GlamaHaas, his Beth Phoenix impression on Raw on "
                      "October 27, 2008."),
            dict(when="2008", title="Custom Muscle Nutrition", kind="Business",
                 desc="A nutrition and smoothie shop he and Gayda opened in Frisco, Texas in October "
                      "2008. It has since closed."),
            dict(when="2021", title="Chris Van Vliet interview", kind="Interview",
                 desc="On the impersonation run: &ldquo;I am not proud of it.&rdquo; He said the only "
                      "one he did not like doing was Jim Ross."),
            dict(when="2022", title="PWMania interview", kind="Interview",
                 desc="On signing with the WWF, Vince McMahon, and inventing the Haas of Pain and the "
                      "Haas Lock."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("6", "Weeks from TV debut to WWE tag title"),
            ("280", "Day JAPW reign with Russ"),
            ("5", "Tag reigns in WWE and ROH"),
        ],
        rows=[
            dict(name="WWE tag champion six weeks after his TV debut",
                 sub="Team Angle debuted on SmackDown December 26, 2002 and won the titles February 6, 2003."),
            dict(name="Retained at WrestleMania XIX",
                 sub="Triple threat against two other teams, Los Guerreros among them, March 30, 2003."),
            dict(name="PWI Tag Team of the Year 2003",
                 sub="With Shelton Benjamin; No. 25 in that year's PWI 500."),
            dict(name="The longest JAPW tag title reign",
                 sub="280 days with Russ, May 21, 1999 to February 25, 2000."),
            dict(name="Tag champion with three different partners in major promotions",
                 sub="Benjamin and Rico in WWE, Benjamin in ROH; Russ in five independent promotions."),
            dict(name="Two-time ROH World Tag Team Champion",
                 sub="April 1, 2011 and May 12, 2012."),
            dict(name="Won the last match on WWE Heat",
                 sub="The show ended May 30, 2008."),
            dict(name="Two-time Big East champion at Seton Hall",
                 sub="Per Wikipedia; no Seton Hall athletics record was found to confirm the years."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Charlie_Haas"),
        dict(k="Wikipedia", v="World's Greatest Tag Team", href="https://en.wikipedia.org/wiki/World%27s_Greatest_Tag_Team"),
        dict(k="Wikipedia", v="Haas Brothers", href="https://en.wikipedia.org/wiki/Haas_Brothers"),
        dict(k="Wikipedia", v="Russ Haas", href="https://en.wikipedia.org/wiki/Russ_Haas"),
        dict(k="WWE.com", v="Haas gets a second chance (2006)", href="https://www.wwe.com/inside/news/archive/haasgetssecondchance"),
        dict(k="F4W", v="Impact injury update and bookings, 2022",
             href="https://www.f4wonline.com/news/tna-wrestling/charlie-haas-update-impact-injury-looking-for-bookings"),
        dict(k="Fightful", v="On the impersonation gimmick, 2021",
             href="https://www.fightful.com/wrestling/charlie-haas-not-proud-his-impersonation-gimmick-wwe-shares-who-he-regrets-impersonating"),
        dict(k="ProWrestling.net", v="Haas of Pain and the Haas Lock, 2022",
             href="https://prowrestling.net/site/2022/07/20/charlie-haas-on-interacting-with-vince-mcmahon-signing-with-wwe-the-haas-of-pain-and-the-haas-lock/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/charlie-haas.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who was Russ Haas?",
            a="Charlie's younger brother and first tag partner. Born March 11, 1974 in Edmond, "
              "Oklahoma, he wrestled at Seton Hall and teamed with Charlie as the Haas Brothers from "
              "1998. Both signed WWF developmental deals in August 2000. Russ died on December 15, "
              "2001 in Cincinnati, aged 27, of heart failure after a heart attack that September.",
            q_ld="Who was Russ Haas?",
            a_ld="Russ Haas was Charlie Haas's younger brother and tag team partner in the Haas "
                 "Brothers. Born March 11, 1974, he signed a WWF developmental contract with Charlie in "
                 "August 2000 and died of heart failure on December 15, 2001, aged 27."),
        dict(
            q="What was Team Angle?",
            a="Kurt Angle's group on SmackDown: Haas and Shelton Benjamin, introduced by Paul Heyman "
              "on December 26, 2002 as a gift to Angle. Haas and Benjamin won the WWE Tag Team "
              "Championship on February 6, 2003. Angle fired them on June 12, 2003.",
            q_ld="What was Team Angle in WWE?",
            a_ld="Team Angle was a WWE SmackDown group of Kurt Angle, Charlie Haas and Shelton "
                 "Benjamin, introduced by Paul Heyman on December 26, 2002. Haas and Benjamin won the "
                 "WWE Tag Team Championship on February 6, 2003, and Angle fired them on June 12, 2003."),
        dict(
            q="How many tag titles did Charlie Haas win in WWE?",
            a="Three WWE Tag Team Championship reigns: February 6, 2003 and July 3, 2003 with Shelton "
              "Benjamin, and April 22, 2004 with Rico.",
            q_ld="How many WWE tag team championships did Charlie Haas win?",
            a_ld="Charlie Haas won the WWE Tag Team Championship three times: twice with Shelton "
                 "Benjamin in 2003 (February 6 and July 3) and once with Rico on April 22, 2004."),
        dict(
            q="Why were they called the World's Greatest Tag Team?",
            a="They gave themselves the name after Kurt Angle fired them from Team Angle in June "
              "2003. Announcers added &ldquo;Self-Proclaimed.&rdquo; In Ring of Honor they were "
              "billed as Wrestling's Greatest Tag Team.",
            q_ld="Why were Charlie Haas and Shelton Benjamin called the World's Greatest Tag Team?",
            a_ld="Charlie Haas and Shelton Benjamin named themselves the World's Greatest Tag Team "
                 "after Kurt Angle fired them from Team Angle on June 12, 2003. WWE announcers added "
                 "the label Self-Proclaimed."),
        dict(
            q="Did Charlie Haas win titles in Ring of Honor?",
            a="Yes. With Shelton Benjamin he won the ROH World Tag Team Championship twice: from the "
              "Kings of Wrestling on April 1, 2011, and from the Briscoe Brothers on May 12, 2012.",
            q_ld="Did Charlie Haas win the ROH World Tag Team Championship?",
            a_ld="Yes. Charlie Haas and Shelton Benjamin won the ROH World Tag Team Championship "
                 "twice, on April 1, 2011 from the Kings of Wrestling and on May 12, 2012 from the "
                 "Briscoe Brothers."),
        dict(
            q="Who did Charlie Haas impersonate in WWE?",
            a="From August 2008 he impersonated John Cena, JBL, Jim Ross, The Great Khali, MVP, Stone "
              "Cold Steve Austin, Bret Hart, Mr. Perfect, Jimmy Snuka, Roddy Piper, The Undertaker, "
              "Hulk Hogan and Beth Phoenix. The Beth Phoenix act, the GlamaHaas, won a 2008 Slammy. "
              "He later said he was not proud of the run.",
            q_ld="Who did Charlie Haas impersonate in WWE?",
            a_ld="In 2008 and 2009 Charlie Haas impersonated wrestlers including John Cena, JBL, Jim "
                 "Ross, The Great Khali, Stone Cold Steve Austin, Hulk Hogan and Beth Phoenix. His "
                 "Beth Phoenix impression, the GlamaHaas, won the 2008 Slammy for Best Impersonation."),
        dict(
            q="Was Miss Jackie Charlie Haas's wife?",
            a="Yes. Jackie Gayda became his valet in 2004 and was later acknowledged on screen as his "
              "fiancée. They married in 2005 and had four children. Their divorce was announced in "
              "December 2020.",
            q_ld="Was Jackie Gayda married to Charlie Haas?",
            a_ld="Yes. Jackie Gayda, known in WWE as Miss Jackie, married Charlie Haas in 2005. They "
                 "had four children, and their divorce was announced in December 2020."),
        dict(
            q="Did Charlie Haas wrestle in college?",
            a="Yes. He wrestled at Seton Hall University on a scholarship, was a two-time Big East "
              "champion according to Wikipedia, and graduated with a degree in economics and business.",
            q_ld="Did Charlie Haas wrestle in college?",
            a_ld="Yes. Charlie Haas wrestled at Seton Hall University on a wrestling scholarship and is "
                 "credited as a two-time Big East champion. He graduated with a degree in economics "
                 "and business."),
        dict(
            q="When did Charlie Haas leave WWE?",
            a="Twice. WWE released him on July 8, 2005 and re-signed him in April 2006. His last WWE "
              "match was on Superstars on December 31, 2009, and his second release was announced "
              "on February 28, 2010.",
            q_ld="When was Charlie Haas released by WWE?",
            a_ld="Charlie Haas was released by WWE on July 8, 2005, re-signed in April 2006, and "
                 "released again on February 28, 2010. His last WWE match was on December 31, 2009."),
        dict(
            q="Is Charlie Haas retired?",
            a="No. He announced his retirement on March 30, 2013 but returned within months. After a "
              "two-year break he came back in 2020, won the SWE Heavyweight Championship in 2021, and "
              "wrestled for Impact in January 2022. As of 2026 he wrestles occasionally.",
            q_ld="Is Charlie Haas still wrestling in 2026?",
            a_ld="As of 2026, Charlie Haas wrestles occasionally on the independent circuit, mainly in "
                 "Texas. He announced a retirement in 2013 but returned, won the SWE Heavyweight "
                 "Championship in 2021, and appeared on Impact Wrestling in January 2022."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Charles Doyle Haas II", sub="per Wikipedia"),
        dict(label="Born", value="March 27, 1972", sub="Edmond, Oklahoma &middot; age 54"),
        dict(label="Billed from", value="Dallas, Texas", sub="per Wikipedia"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="188 cm &middot; as billed"),
        dict(label="Weight", value="249 lb", sub="113 kg &middot; as billed"),
        dict(label="College", value="Seton Hall University", sub="wrestling scholarship; economics and business"),
        dict(label="Trained by", value="Mike Sharpe &middot; Jim Kettner &middot; John Smith",
             sub="also Vince Sylva and Jim Rogers"),
        dict(label="Debut", value="1996", sub="Haas Brothers from 1998"),
        dict(label="WWE TV debut", value="December 26, 2002", sub="SmackDown, as Team Angle"),
        dict(label="Last WWE match", value="December 31, 2009", sub="Superstars, with Mike Knox vs Cryme Tyme"),
        dict(label="Signature holds", value="Haas of Pain &middot; Haas Lock", sub="named by Haas in a 2022 interview"),
        dict(label="Also known as", value="R.C. Haas &middot; Charlito &middot; The GlamaHaas"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1972-03-27",
    bornplace="Edmond, Oklahoma, United States",
    nationality="United States",
    height_cm=188,
    weight_kg=113,
    alumni="Seton Hall University",
    ld=dict(
        alternateName=["Charles Doyle Haas II", "R.C. Haas"],
        award=["WWE Tag Team Championship (3 reigns: 2 with Shelton Benjamin, 1 with Rico)",
               "ROH World Tag Team Championship (2 reigns, with Shelton Benjamin)",
               "JAPW Tag Team Championship (2 reigns, with Russ Haas)",
               "MCW Southern Tag Team Championship (3 reigns, with Russ Haas)",
               "CZW World Tag Team Championship (1 reign, with Russ Haas)",
               "HWA Heavyweight Championship (2002)",
               "NWA Texas Heavyweight Championship (2010)",
               "SWE Heavyweight Championship (2021)",
               "Pro Wrestling Illustrated Tag Team of the Year (2003)",
               "WWE Slammy Award, Best Impersonation (2008)"],
        knowsAbout=["Professional wrestling", "Amateur wrestling", "Tag team wrestling", "WWE",
                    "Ring of Honor"],
        description="Charlie Haas is an American professional wrestler. A former Seton Hall amateur "
                    "wrestler, he teamed with his late brother Russ Haas as the Haas Brothers, then "
                    "with Shelton Benjamin as Team Angle and the World's Greatest Tag Team in WWE, "
                    "winning the WWE Tag Team Championship twice with Benjamin and once with Rico. "
                    "He and Benjamin later held the ROH World Tag Team Championship twice.",
        sameAs=["https://en.wikipedia.org/wiki/Charlie_Haas"],
    ),
)
