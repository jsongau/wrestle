# -*- coding: utf-8 -*-
"""Test (Andrew Martin) - dossier data.

Compiled November 9, 2026, from data/test.md (every fact there carries a URL).
He died on March 13, 2009, in Tampa, Florida, at 33. The Hillsborough County
Medical Examiner ruled the cause an accidental oxycodone overdose. The "now"
fields describe his legacy only.

NAME / AUTO-LINK NOTE: DATA["name"] is "Test (Andrew Martin)", not "Test".
build_dossier._name_index() reads the Person JSON-LD "name" of every wrestler
page and turns any name of 4+ characters into a sitewide auto-link alias. A bare
"Test" would link every capitalized "Test" on the site to this page. The
disambiguated name keeps the page <title>, h1 and JSON-LD unique and harmless.
"Test" stays in ld.alternateName, the epithet line, the prose and the tape.

Deliberate omissions:
  * No career win-loss total. None exists in any opened source.
  * No Signature section. No star rating for any Test match was verified.
  * No walk-out band. Wikipedia names the themes ("This Is a Test" by Jim
    Johnston; "F.U. System" by Dale Oliver in TNA), but no streaming link was
    opened, and verify() requires links.
  * No social links. He died in 2009; no official account to link.
  * No Pulse section. Not applicable to a legend.
  * DUI arrests (2007, 2008) stay in the .md and off the page (legends rule:
    no sensational detail). Rehab is mentioned once because his father spoke
    about it publicly.
  * Chris Benoit is not mentioned (Wikipedia's CTE paragraph names him; not
    needed here).
"""

ROWS = [
    # ---- Independents, 1997
    dict(result="W", date="1997-10-26", promo="IND", type="multi", landmark=True,
         event="IWA, debut", opponent="Battle royal",
         stip="Debut as Martin Kane, wins the battle royal the same night", title=""),
    # ---- WWF, 1999
    dict(result="L", date="1999-01-24", promo="WWF", type="multi",
         event="Royal Rumble", opponent="The 1999 Rumble field",
         stip="Entered No. 21, eliminated by Steve Austin", title=""),
    dict(result="L", date="1999-03-28", promo="WWF", type="tag",
         event="WrestleMania XV", opponent="Jeff Jarrett & Owen Hart",
         stip="Tag, with D'Lo Brown", title="WWF Tag Team Championship"),
    dict(result="W", date="1999-05-23", promo="WWF", type="tag",
         event="Over the Edge", opponent="The Corporate Ministry",
         stip="The Union's last win before the group dissolved", title=""),
    dict(result="W", date="1999-08-22", promo="WWF", landmark=True,
         event="SummerSlam", opponent="Shane McMahon",
         stip="\"Love Her or Leave Her\" Greenwich Street Fight, for Stephanie McMahon", title=""),
    # ---- WWF, 2000
    dict(result="W", date="2000-01-17", promo="WWF", landmark=True,
         event="Raw is War", opponent="Big Boss Man",
         stip="First WWF title", title="WWF Hardcore Championship"),
    dict(result="L", date="2000-02-24", promo="WWF",
         event="SmackDown!", opponent="Crash Holly",
         stip="Title change", title="WWF Hardcore Championship"),
    dict(result="W", date="2000-04-02", promo="WWF", type="tag", landmark=True,
         event="WrestleMania 2000", opponent="Head Cheese (Al Snow & Steve Blackman)",
         stip="T&A, with Albert; Trish Stratus in their corner", title=""),
    dict(result="W", date="2000-04-30", promo="WWF", type="tag",
         event="Backlash", opponent="The Dudley Boyz",
         stip="T&A, with Albert", title=""),
    dict(result="L", date="2000-06-25", promo="WWF", type="tag",
         event="King of the Ring", opponent="Edge & Christian (four-way)",
         stip="Four-way tag, with Albert; Edge & Christian won", title="WWF Tag Team Championship"),
    dict(result="L", date="2000-07-23", promo="WWF", type="tag",
         event="Fully Loaded", opponent="The Hardy Boyz & Lita",
         stip="Mixed six-person, with Albert and Trish Stratus", title=""),
    dict(result="L", date="2000-11-19", promo="WWF", type="tag",
         event="Survivor Series", opponent="Steve Blackman, Crash Holly & Molly Holly",
         stip="Six-person, with Albert and Trish Stratus", title=""),
    # ---- WWF, 2001
    dict(result="W", date="2001-01-22", promo="WWF", landmark=True,
         event="Raw", opponent="William Regal",
         stip="Title change", title="WWF European Championship"),
    dict(result="L", date="2001-04-01", promo="WWF", landmark=True,
         event="WrestleMania X-Seven", opponent="Eddie Guerrero",
         stip="Dean Malenko and Perry Saturn interfered", title="WWF European Championship"),
    dict(result="W", date="2001-06-14", promo="WWF",
         event="SmackDown!", opponent="Rhyno",
         stip="Second Hardcore reign", title="WWF Hardcore Championship"),
    dict(result="L", date="2001-06-25", promo="WWF",
         event="Raw", opponent="Rhyno",
         stip="Rematch, title change", title="WWF Hardcore Championship"),
    dict(result="W", date="2001-09-25", promo="WWF", type="tag", landmark=True,
         event="SmackDown!", opponent="The Undertaker & Kane",
         stip="With Booker T, for the Alliance; taped in Dayton, aired September 27",
         title="WCW Tag Team Championship"),
    dict(result="L", date="2001-10-08", promo="WWF", type="tag",
         event="Raw", opponent="The Hardy Boyz",
         stip="With Booker T, title change", title="WCW Tag Team Championship"),
    dict(result="W", date="2001-11-01", promo="WWF", type="tag", landmark=True,
         event="SmackDown!", opponent="The Rock & Chris Jericho",
         stip="With Booker T", title="WWF Tag Team Championship"),
    dict(result="W", date="2001-11-05", promo="WWF", landmark=True,
         event="Raw", opponent="Edge",
         stip="Title change", title="WWF Intercontinental Championship"),
    dict(result="L", date="2001-11-12", promo="WWF", type="tag",
         event="Raw, Boston", opponent="The Hardy Boyz",
         stip="With Booker T, title change", title="WWF Tag Team Championship"),
    dict(result="L", date="2001-11-18", promo="WWF", landmark=True,
         event="Survivor Series", opponent="Edge",
         stip="Unification with the WCW United States title",
         title="WWF Intercontinental Championship"),
    dict(result="W", date="2001-11-18", promo="WWF", type="multi", landmark=True,
         event="Survivor Series", opponent="Immunity battle royal",
         stip="Winner protected from being fired for one year", title=""),
    dict(result="L", date="2001-12-09", promo="WWF", type="tag",
         event="Vengeance", opponent="Albert & Scotty 2 Hotty",
         stip="Tag, with Christian", title=""),
    # ---- WWF/WWE, 2002-2003
    dict(result="L", date="2002-02-17", promo="WWF", type="tag",
         event="No Way Out", opponent="Spike Dudley & Tazz",
         stip="With Booker T", title="WWF Tag Team Championship"),
    dict(result="L", date="2002-06-23", promo="WWE",
         event="King of the Ring", opponent="Brock Lesnar",
         stip="Tournament semifinal", title=""),
    dict(result="W", date="2002-10-21", promo="WWE",
         event="Raw", opponent="D'Lo Brown",
         stip="Stacy Keibler refereed; Test cut his hair and turned face", title=""),
    dict(result="L", date="2003-05-18", promo="WWE", type="tag",
         event="Judgment Day", opponent="La Résistance",
         stip="Tag, with Scott Steiner", title=""),
    dict(result="L", date="2003-06-15", promo="WWE",
         event="Bad Blood", opponent="Scott Steiner",
         stip="For Stacy Keibler's managerial services", title=""),
    dict(result="W", date="2003-09-21", promo="WWE", landmark=True,
         event="Unforgiven", opponent="Scott Steiner",
         stip="Wins control of both Keibler and Steiner", title=""),
    # ---- Independents, 2005
    dict(result="W", date="2005-10-05", promo="IND",
         event="World Series Wrestling, Melbourne", opponent="Samoa Joe",
         stip="Singles, during the year away from WWE", title=""),
    # ---- WWE's ECW brand, 2006-2007
    dict(result="W", date="2006-07-04", promo="ECW", landmark=True,
         event="ECW on Sci Fi", opponent="Al Snow",
         stip="Return to WWE, ECW brand debut", title=""),
    dict(result="W", date="2006-10-03", promo="ECW",
         event="ECW on Sci Fi", opponent="Rob Van Dam",
         stip="Singles", title=""),
    dict(result="L", date="2006-11-26", promo="ECW", type="tag",
         event="Survivor Series", opponent="Team Cena",
         stip="Team Big Show; Sabu eliminated Test", title=""),
    dict(result="L", date="2006-12-03", promo="ECW", type="multi", landmark=True,
         event="December to Dismember", opponent="Bobby Lashley",
         stip="Extreme Elimination Chamber; eliminated Hardcore Holly and Rob Van Dam, then pinned by Lashley",
         title="ECW World Championship"),
    dict(result="L", date="2007-01-16", promo="ECW", type="multi",
         event="ECW on Sci Fi", opponent="Bobby Lashley",
         stip="Triple threat", title="ECW World Championship"),
    dict(result="L", date="2007-01-23", promo="ECW",
         event="ECW on Sci Fi", opponent="Bobby Lashley",
         stip="The next week's title match", title="ECW World Championship"),
    dict(result="L", date="2007-01-28", promo="ECW", landmark=True,
         event="Royal Rumble", opponent="Bobby Lashley",
         stip="Countout", title="ECW World Championship"),
    dict(result="L", date="2007-01-30", promo="ECW", landmark=True,
         event="ECW on Sci Fi", opponent="Bobby Lashley",
         stip="Chair attack afterward, chokeslam from The Undertaker; his last televised WWE match",
         title="ECW World Championship"),
    # ---- TNA, 2007
    dict(result="W", date="2007-08-12", promo="TNA", type="multi", landmark=True,
         event="Hard Justice", opponent="Christian's Coalition",
         stip="Doomsday Chamber of Blood, with Sting and Abyss; his only TNA match", title=""),
    # ---- Japan, 2009
    dict(result="W", date="2009-02-01", promo="IND",
         event="Japan tour", opponent="Lance Hoyt",
         stip="Singles", title=""),
    dict(result="W", date="2009-02-03", promo="IND", landmark=True,
         event="Japan tour", opponent="Mitsuya Nagai",
         stip="His last documented match", title=""),
]

DATA = dict(
    slug="test",
    name="Test (Andrew Martin)",
    realname="Andrew James Robert Patrick Martin",
    epithet="The Big Man from Whitby",
    hook="Record, Titles & Legacy",
    art="test",

    meta_desc=("Test (Andrew Martin), 1975&ndash;2009: Corporation enforcer, Stephanie McMahon's "
               "storyline fiancé, T&amp;A with Albert and Trish Stratus, Intercontinental, "
               "European and two-time Hardcore champion, tag champion with Booker T, ECW title "
               "challenger and TNA. Full sourced record and career."),
    og_desc=("Test: the SummerSlam 1999 street fight with Shane McMahon, T&A, six WWF title reigns, "
             "the 2006 ECW title chase against Bobby Lashley, and his death at 33 in 2009, all sourced."),
    tw_desc="Test: a 6-foot-6 Bret Hart trainee who held six WWF title reigns and almost married Stephanie McMahon on TV.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1997",
    height_imp="6&#8242;6&#8243;",
    weight_lb="285",
    vitals_tagline="This is a Test",
    support_note="Read &middot; Remember",
    sp_items=[
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read",
             href="https://en.wikipedia.org/wiki/Test_(wrestler)"),
        dict(ic="SL", title="SLAM! Wrestling", sub="1998 profile by Greg Oliver", tag="Read",
             href="https://slamwrestling.net/legend/test-2/"),
        dict(ic="SL", title="A father's grief", sub="SLAM! Wrestling, March 16, 2009", tag="Read",
             href="https://slamwrestling.net/interviews/a-fathers-grief-test-had-shown-progress/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Intercontinental &middot; European &middot; Hardcore &middot; tag champion with Booker T",
    hero_tag="Whitby, Ontario &middot; billed from Toronto &middot; <em>WWF &middot; WWE &middot; "
             "ECW &middot; TNA &middot; 1997&ndash;2009</em>",
    now_label="1975&ndash;2009",
    now_bold="Died March 13, 2009, at 33",
    now_tail=(" &middot; at home in Tampa, Florida; the Hillsborough County Medical Examiner ruled it "
              "an accidental oxycodone overdose &middot; four days short of his 34th birthday"),
    hstats=[
        dict(value="6", x=True,  label="WWF Title Reigns"),
        dict(value="2", x=True,  label="Tag Reigns with Booker T"),
        dict(value="2", x=True,  label="Hardcore Reigns"),
        dict(value="1", x=True,  label="Intercontinental Reign"),
    ],
    ghost_link="From a Whitby bouncer to the man who almost married Stephanie",
    vlabel="Est. 1997 &middot; Whitby, Ontario",
    mono="T",

    # ---------------------------------------------------------------- 01 overview
    overview=[
        "<b>Test</b> was a 6-foot-6 Canadian who arrived in the WWF as a hired body and left it "
        "with six title reigns. Andrew Martin was working the door at bars in Oshawa when WWF "
        "Canada's president introduced him to Bret Hart. He trained about eight months under Hart "
        "and Leo Burke and debuted on October 26, 1997 as Martin Kane, winning a battle royal "
        "that night. The WWF signed him in May 1998 and first put him on Sunday Night Heat on "
        "October 25 as an unnamed bodyguard for Mötley Crüe. On December 14 he sided with "
        "The Rock against Triple H and joined The Corporation. He got the name Test because he "
        "kept checking the microphone.",

        "The 1999 Stephanie McMahon storyline made him a main-roster babyface. After he left The "
        "Corporation for The Union with Ken Shamrock, Big Show and Mankind, he began an on-screen "
        "romance with Vince McMahon's daughter. Her brother objected. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">Aug 22, 1999</span>'
        '<span class="pull-cap">SummerSlam: Test beats Shane McMahon in the &ldquo;Love Her or Leave Her&rdquo; street fight</span></span>'
        "At SummerSlam on August 22, 1999 Test beat Shane McMahon in a &ldquo;Love Her or Leave "
        "Her&rdquo; Greenwich Street Fight, and Shane gave his blessing. The engagement led to a "
        "televised wedding in November 1999. Triple H interrupted it to reveal he had drugged "
        "Stephanie and married her in Las Vegas, and she sided with Triple H at Armageddon.",

        "In March 2000 he turned heel and formed T&amp;A with Albert, with Trish Stratus as their "
        "manager in her first WWF role. They beat Head Cheese at WrestleMania 2000 and the Dudley "
        "Boyz at Backlash. Albert turned on him on December 28, 2000, on Stephanie's orders. The "
        "titles came next. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">6&times;</span>'
        '<span class="pull-cap">WWF title reigns: two Hardcore, one European, one Intercontinental and two tag titles with Booker T</span></span>'
        "He beat Big Boss Man for the Hardcore Championship on January 17, 2000 and William Regal "
        "for the European Championship on January 22, 2001. He lost the European title to Eddie "
        "Guerrero at WrestleMania X-Seven. In the 2001 Alliance he won the WCW and WWF tag titles "
        "with Booker T and took the Intercontinental Championship from Edge on November 5, 2001. "
        "Edge took it back at Survivor Series, the same night Test won a battle royal for a year "
        "of immunity from being fired.",

        "Later runs paired him with Stacy Keibler, his partner off screen from 2001 to 2005, and "
        "Scott Steiner, whose servitude he won at Unforgiven in 2003. Spinal fusion surgery in "
        "July 2004 put him out, and WWE released him that November. He wrestled in Italy, "
        "Australia and at WrestleReunion, then came back on WWE's ECW brand on July 4, 2006. He "
        "made the Extreme Elimination Chamber at December to Dismember, eliminated Hardcore Holly "
        "and Rob Van Dam, and was pinned by Bobby Lashley, who left with the ECW World "
        "Championship. Four more title losses to Lashley followed in January 2007. A 30-day "
        "Wellness Program suspension came in February, and WWE released him on February 27, "
        "2007. He called it mutual.",

        "TNA brought him in under his real name on August 2, 2007. His only TNA match was the "
        "Doomsday Chamber of Blood at Hard Justice on August 12, a win alongside Sting and Abyss. "
        "He completed a rehab program in August 2008. He beat Lance Hoyt and Mitsuya Nagai in "
        "Japan in February 2009 and was booked to wrestle in France. On March 13, 2009 he was "
        "found dead in his Tampa apartment at 33. The Hillsborough County Medical Examiner ruled "
        "the cause oxycodone intoxication from an accidental overdose. A later examination by "
        "forensic pathologist Bennet Omalu found severe chronic traumatic encephalopathy. His "
        "father, Bob Martin, said his son &ldquo;was putting a real fight up.&rdquo;",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "WWF", "WWE", "ECW", "TNA"],
        promo_labels={"IND": "Independents", "WWF": "WWF", "WWE": "WWE",
                      "ECW": "ECW brand (WWE)", "TNA": "TNA"},
        stats=[
            ("6&times;", "WWF title reigns"),
            ("2&times;", "Hardcore titles"),
            ("1&times;", "IC title"),
            ("1&times;", "European title"),
            ("2001",     "Immunity battle royal"),
            ("2009",     "Last match"),
        ],
        lead=("Forty-two documented matches and title changes from 1997 to 2009, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. The 1999 wedding angle and his August 2, 2007 TNA debut are in the "
              "prose, not the table, because no match result for them was confirmed. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "World title reigns"),
            ("2&times;", "Hardcore"),
            ("2&times;", "Tag, with Booker T"),
            ("1&times;", "Intercontinental"),
        ],
        lead=("Six WWF title reigns in 22 months, from January 2000 to November 2001. He never "
              "held a world championship; his closest shots were the ECW title matches against "
              "Bobby Lashley."),
        rows=[
            dict(ic="IC", name="WWF Intercontinental Championship", count="1",
                 sub="Won from Edge on Raw, November 5, 2001 &middot; lost back to Edge at Survivor "
                     "Series, November 18, 2001, in a unification match with the WCW United States "
                     "Championship"),
            dict(ic="EU", name="WWF European Championship", count="1",
                 sub="Won from William Regal on Raw, January 22, 2001 &middot; lost to Eddie Guerrero "
                     "at WrestleMania X-Seven, April 1, 2001"),
            dict(ic="HC", name="WWF Hardcore Championship", count="2",
                 sub="January 17, 2000, from Big Boss Man on Raw is War; lost to Crash Holly February "
                     "24, 2000 &middot; June 14, 2001, from Rhyno on SmackDown!; lost back to Rhyno "
                     "June 25, 2001"),
            dict(ic="WT", name="WWF Tag Team Championship", count="1",
                 sub="With Booker T &middot; won from The Rock and Chris Jericho on SmackDown!, "
                     "November 1, 2001 &middot; lost to The Hardy Boyz on Raw, November 12, 2001"),
            dict(ic="WC", name="WCW Tag Team Championship", count="1",
                 sub="With Booker T &middot; won from The Undertaker and Kane on SmackDown! (taped "
                     "September 25, aired September 27, 2001) &middot; lost to The Hardy Boyz on Raw, "
                     "October 8, 2001"),
            dict(ic="BR", name="Survivor Series immunity battle royal", count="1",
                 sub="November 18, 2001 &middot; a year's protection from being fired"),
            dict(ic="WW", name="WWW Heavyweight Championship (Wild West Wrestling)", count="1",
                 sub="Triangle match on the Saskatchewan promotion's final show, 1998"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He was usually somebody's muscle, then somebody's partner.",
        cards=[
            dict(era="WWF &middot; 1998&ndash;1999",
                 name="The Corporation",
                 members="Vince and Shane McMahon's heel stable, with The Rock, Ken Shamrock and Big Boss Man",
                 desc="He joined on December 14, 1998 after siding with The Rock against Triple H. "
                      "He was removed from the group in spring 1999."),
            dict(era="WWF &middot; 1999",
                 name="The Union",
                 members="Test, Ken Shamrock, Big Show, Mankind",
                 desc="Corporation castoffs turned babyface. They beat the Corporate Ministry at Over "
                      "the Edge on May 23, 1999, then quietly broke up."),
            dict(era="WWF &middot; 2000",
                 name="T&amp;A",
                 members="Test, Albert; managed by Trish Stratus",
                 desc="Formed in March 2000. They beat Head Cheese at WrestleMania 2000 and the "
                      "Dudley Boyz at Backlash. Albert attacked Test on December 28, 2000 and "
                      "ended the team."),
            dict(era="WWF &middot; 2001",
                 name="The Alliance, with Booker T",
                 members="Test, Booker T",
                 desc="He joined the WCW/ECW invasion on August 9, 2001. With Booker T he held the "
                      "WCW tag titles in September and October and the WWF tag titles in November."),
            dict(era="WWE &middot; 2002",
                 name="The Un-Americans",
                 members="Test, Christian, Lance Storm",
                 desc="Three Canadians in an anti-American act, formed July 4, 2002. They moved to "
                      "Raw and split on September 30, 2002."),
            dict(era="ECW brand &middot; 2006",
                 name="The ECW heels",
                 members="Test, Big Show, Mike Knox, Matt Striker",
                 desc="The group that fought the ECW Originals in 2006, including a Survivor Series "
                      "loss as Team Big Show."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Same big boot, eight different jobs.",
        cards=[
            dict(mono="MK", era="Independents &middot; 1997&ndash;1998", name="Martin Kane and T.J. Thunder",
                 desc="Early names around Winnipeg and the IWA. T.J. Thunder was billed as a former "
                      "bodyguard for Wayne Newton."),
            dict(mono="MC", era="WWF &middot; October 1998", name="Mötley Crüe's bodyguard",
                 desc="His first WWF appearance, on Sunday Night Heat, October 25, 1998. He had no "
                      "name yet."),
            dict(mono="TC", era="WWF &middot; 1998&ndash;1999", name="The Corporation's Test",
                 desc="The heel enforcer for the McMahons. The name came from his habit of checking "
                      "the microphone."),
            dict(mono="SF", era="WWF &middot; 1999", name="Stephanie's fiancé",
                 desc="The babyface who beat Shane McMahon at SummerSlam and was left at the altar "
                      "when Triple H revealed his Las Vegas wedding."),
            dict(mono="TA", era="WWF &middot; 2000", name="T&amp;A",
                 desc="A heel team with Albert and Trish Stratus, built on size and attitude."),
            dict(mono="UA", era="WWE &middot; 2002", name="The Un-American",
                 desc="One of three Canadians who burned American flags on TV as heels, with "
                      "Christian and Lance Storm."),
            dict(mono="SK", era="WWE &middot; 2002&ndash;2003", name="Stacy Keibler's man",
                 desc="Short hair, face turn, then the heel turn that led to the Scott Steiner feud."),
            dict(mono="AM", era="TNA &middot; 2007", name="Andrew Martin",
                 desc="His real name in TNA, entering to Dale Oliver's &ldquo;F.U. System.&rdquo;"),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Bouncer, Hart Dungeon pupil, McMahon family storyline, Alliance champion, ECW challenger.",
        rows=[
            dict(year="1997", title="Debut as Martin Kane",
                 desc="Trained by Bret Hart and Leo Burke; wins a battle royal on his IWA debut, "
                      "October 26."),
            dict(year="1998", title="Signs with the WWF",
                 desc="Trains with Dory Funk Jr., wins Wild West Wrestling's title on its last show, "
                      "signs in May, debuts on Heat on October 25 and joins The Corporation on "
                      "December 14."),
            dict(year="1999", title="The Union and the McMahon storyline",
                 desc="Loses a tag title match at WrestleMania XV, joins The Union, beats Shane "
                      "McMahon at SummerSlam on August 22, and is jilted at the November wedding."),
            dict(year="2000", title="Hardcore champion, then T&amp;A",
                 desc="Wins the Hardcore title from Big Boss Man on January 17, loses it to Crash "
                      "Holly on February 24, forms T&amp;A in March and wins at WrestleMania 2000."),
            dict(year="2001", title="Four titles in one year",
                 desc="European champion from January 22, Hardcore champion in June, WCW and WWF tag "
                      "champion with Booker T, and Intercontinental champion from November 5."),
            dict(year="2002", title="The Un-Americans",
                 desc="King of the Ring semifinalist against Brock Lesnar on June 23; forms The "
                      "Un-Americans on July 4; turns face with Stacy Keibler in October."),
            dict(year="2003", title="Steiner and Keibler",
                 desc="Loses Keibler to Scott Steiner at Bad Blood on June 15, wins Steiner's "
                      "servitude at Unforgiven on September 21, and is fired on screen December 1."),
            dict(year="2004", title="Surgery and release",
                 desc="Spinal fusion surgery in July; WWE releases him on November 1."),
            dict(year="2005", title="Italy, Australia, WrestleReunion",
                 desc="Back in the ring on May 28 in Italy; beats Samoa Joe in Melbourne on "
                      "October 5."),
            dict(year="2006", title="ECW brand",
                 desc="Returns on July 4 by beating Al Snow, beats Rob Van Dam on October 3, and "
                      "reaches the Extreme Elimination Chamber on December 3."),
            dict(year="2007", title="WWE exit, TNA run",
                 desc="Last televised WWE match January 30; 30-day suspension confirmed February 18; "
                      "released February 27; TNA debut August 2 and a Hard Justice win August 12."),
            dict(year="2008", title="Rehab and a farewell tour plan",
                 desc="Announces a final Ireland tour; completes a rehab program in August."),
            dict(year="2009", title="Japan, then his death at 33",
                 desc="Beats Lance Hoyt and Mitsuya Nagai in February. Found dead in Tampa on "
                      "March 13. The death was ruled an accidental oxycodone overdose."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The people on the other side of his biggest nights.",
        cards=[
            dict(name="Shane McMahon",
                 desc="Lost to Test in the &ldquo;Love Her or Leave Her&rdquo; street fight at "
                      "SummerSlam 1999, gave his blessing, and became an ally. Test and Albert "
                      "helped him beat Big Show at Judgment Day 2000."),
            dict(name="Triple H",
                 desc="Test's Corporation run began by attacking him in December 1998. A year later "
                      "Triple H ended the Stephanie McMahon wedding by revealing he had already "
                      "married her."),
            dict(name="Edge",
                 desc="Lost the Intercontinental Championship to Test on November 5, 2001 and won it "
                      "back thirteen days later at Survivor Series."),
            dict(name="Scott Steiner",
                 desc="Partner, then rival, in 2003. Steiner won Stacy Keibler's services at Bad "
                      "Blood; Test won Steiner's servitude at Unforgiven."),
            dict(name="Bobby Lashley",
                 desc="Pinned Test in the December to Dismember Chamber, then beat him four times for "
                      "the ECW World Championship in January 2007."),
            dict(name="Rhyno",
                 desc="Traded the Hardcore Championship with Test in June 2001, eleven days apart."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Screen &amp; Television",
        lead="A handful of TV and film credits, one of them released after his death.",
        rows=[
            dict(when="2001", title="Biography", kind="TV",
                 desc="Appeared as himself in the episode on Owen Hart."),
            dict(when="2001", title="18 Wheels of Justice", kind="TV",
                 desc="Played Nicolas James Barton in the episode &ldquo;The Cage.&rdquo;"),
            dict(when="2002", title="Kim Possible", kind="Voice",
                 desc="Voiced Steel Toe in &ldquo;Pain King vs. Cleopatra.&rdquo;"),
            dict(when="2002", title="Fear Factor", kind="TV",
                 desc="Appeared as himself."),
            dict(when="2003", title="The New Tom Green Show", kind="TV",
                 desc="Appeared as himself."),
            dict(when="2007", title="Grindhouse", kind="Film",
                 desc="Uncredited as a Nazi boxer in the fake trailer &ldquo;Werewolf Women of "
                      "the SS.&rdquo;"),
            dict(when="2010", title="Medium Raw: Night of the Wolf", kind="Film",
                 desc="Played Benjamin Jacobs in a TV film released after his death."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("6",  "WWF title reigns"),
            ("22", "Months, first to last"),
            ("2",  "Tag titles in two companies' names"),
        ],
        rows=[
            dict(name="Beat Shane McMahon at SummerSlam",
                 sub="August 22, 1999, &ldquo;Love Her or Leave Her&rdquo; Greenwich Street Fight."),
            dict(name="Six WWF title reigns in 22 months",
                 sub="Hardcore (January 2000), European (January 2001), Hardcore (June 2001), WCW "
                     "tag (September 2001), WWF tag and Intercontinental (November 2001)."),
            dict(name="Held the WCW and WWF tag titles with Booker T in the same fall",
                 sub="September 25 to October 8, 2001, and November 1 to 12, 2001."),
            dict(name="Won at WrestleMania 2000",
                 sub="T&amp;A over Head Cheese, April 2, 2000, with Trish Stratus in their corner."),
            dict(name="Survivor Series 2001 immunity battle royal winner",
                 sub="November 18, 2001: one year of protection from being fired."),
            dict(name="Extreme Elimination Chamber finalist stretch",
                 sub="December 3, 2006: eliminated Hardcore Holly and Rob Van Dam before Bobby "
                     "Lashley pinned him."),
            dict(name="Beat Samoa Joe in Melbourne",
                 sub="World Series Wrestling, October 5, 2005."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Wikipedia's "
                  "PWI 500 citation for 2001 showed no position in the copy read, so no rank is "
                  "printed."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Test_(wrestler)"),
        dict(k="NBC Washington", v="Found dead in Florida, March 16, 2009",
             href="https://www.nbcwashington.com/local/ex-wwe_champ__andrew_martin__found_dead_in_florida/2098867/"),
        dict(k="Wrestling Inc", v="Medical examiner's ruling, April 10, 2009",
             href="https://www.wrestlinginc.com/news/2009/04/more-on-andrew-test-martin-death-517830"),
        dict(k="Tampa Bay Times", v="Death ruled accidental overdose, April 2009",
             href="https://www.tampabay.com/archive/2009/04/11/wrestler-s-death-ruled-accidental-overdose/"),
        dict(k="SLAM! Wrestling", v="A father's grief, March 16, 2009",
             href="https://slamwrestling.net/interviews/a-fathers-grief-test-had-shown-progress/"),
        dict(k="SLAM! Wrestling", v="1998 profile", href="https://slamwrestling.net/legend/test-2/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/test.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What was Test's real name?",
            a="Andrew James Robert Patrick Martin. He was born on March 17, 1975 in Whitby, Ontario, "
              "and was billed from Toronto. In TNA in 2007 he wrestled as Andrew Martin.",
            q_ld="What was the wrestler Test's real name?",
            a_ld="Test's real name was Andrew James Robert Patrick Martin. He was born on March 17, "
                 "1975 in Whitby, Ontario, Canada."),
        dict(
            q="How did Test die?",
            a="He was found dead in his Tampa, Florida apartment on March 13, 2009, at 33. The "
              "Hillsborough County Medical Examiner ruled the cause oxycodone intoxication from an "
              "accidental overdose. A later examination by Bennet Omalu found severe chronic "
              "traumatic encephalopathy.",
            q_ld="How did Andrew 'Test' Martin die?",
            a_ld="Andrew 'Test' Martin was found dead in his Tampa, Florida apartment on March 13, "
                 "2009, aged 33. The Hillsborough County Medical Examiner ruled his death an "
                 "accidental overdose of oxycodone."),
        dict(
            q="Why was he called Test?",
            a="According to Wikipedia, The Corporation's new enforcer got the name because he "
              "frequently checked the microphone. His WWF theme was Jim Johnston's &ldquo;This Is a "
              "Test.&rdquo;",
            q_ld="Why was the wrestler called Test?",
            a_ld="Andrew Martin was named Test in the WWF because he frequently checked the "
                 "microphone. His entrance theme was \"This Is a Test\" by Jim Johnston."),
        dict(
            q="Did Test marry Stephanie McMahon?",
            a="Only in a storyline that never finished. He beat Shane McMahon at SummerSlam on "
              "August 22, 1999 to win the family's blessing, and the couple got engaged. At the "
              "November 1999 wedding Triple H revealed he had drugged Stephanie and married her in "
              "Las Vegas.",
            q_ld="Did Test marry Stephanie McMahon in WWE?",
            a_ld="No. Test and Stephanie McMahon were engaged in a 1999 WWF storyline after Test beat "
                 "Shane McMahon at SummerSlam, but at their November 1999 televised wedding Triple H "
                 "revealed he had already married Stephanie in Las Vegas."),
        dict(
            q="What titles did Test win?",
            a="Six WWF reigns: the Hardcore Championship twice (2000 and 2001), the European "
              "Championship (2001), the Intercontinental Championship (2001), and the WCW and WWF "
              "tag titles with Booker T (2001). He also won the Wild West Wrestling heavyweight "
              "title in 1998. He never held a world championship.",
            q_ld="What championships did Test win in WWE?",
            a_ld="Test won the WWF Hardcore Championship twice, the WWF European Championship once, "
                 "the WWF Intercontinental Championship once, and the WCW and WWF Tag Team "
                 "Championships once each with Booker T, all between January 2000 and November 2001."),
        dict(
            q="Who were T&amp;A?",
            a="Test and Albert, a heel team managed by Trish Stratus from March 2000. They beat Head "
              "Cheese at WrestleMania 2000 and the Dudley Boyz at Backlash. Albert attacked Test on "
              "SmackDown! on December 28, 2000, on Stephanie McMahon-Helmsley's orders, and the team "
              "was over.",
            q_ld="Who were T&A in the WWF?",
            a_ld="T&A were Test and Albert, a WWF tag team managed by Trish Stratus in 2000. They "
                 "beat Head Cheese at WrestleMania 2000 and split on December 28, 2000."),
        dict(
            q="Did Test win the ECW World Championship?",
            a="No. He was in the Extreme Elimination Chamber at December to Dismember on December 3, "
              "2006, eliminated Hardcore Holly and Rob Van Dam, and was pinned by Bobby Lashley. He "
              "then lost four more title matches to Lashley in January 2007, including a countout at "
              "the Royal Rumble.",
            q_ld="Did Test ever win the ECW World Championship?",
            a_ld="No. Test lost to Bobby Lashley in the Extreme Elimination Chamber at December to "
                 "Dismember 2006 and in four more ECW World Championship matches in January 2007."),
        dict(
            q="Why did Test leave WWE in 2007?",
            a="Jim Ross confirmed on February 18, 2007 that Test had been suspended for 30 days for "
              "violating WWE's Wellness Program. WWE released him on February 27, 2007. Test called "
              "the release mutual.",
            q_ld="Why did Test leave WWE in 2007?",
            a_ld="Test received a 30-day suspension for violating WWE's Wellness Program in February "
                 "2007 and was released on February 27, 2007. He described the release as mutual."),
        dict(
            q="Did Test wrestle in TNA?",
            a="Yes, briefly. He debuted on Impact! on August 2, 2007 as Andrew Martin, siding with "
              "Sting and Abyss. His only TNA match was a win with them in the Doomsday Chamber of "
              "Blood at Hard Justice on August 12, 2007.",
            q_ld="Did Test wrestle in TNA?",
            a_ld="Yes. Andrew 'Test' Martin debuted in TNA on August 2, 2007 and wrestled one TNA "
                 "match, a Doomsday Chamber of Blood win with Sting and Abyss at Hard Justice on "
                 "August 12, 2007."),
        dict(
            q="Who trained Test?",
            a="Bret Hart and Leo Burke, for about eight months, after WWF Canada president Carl De "
              "Marco introduced him to Hart. He later trained with Dory Funk Jr. in Ocala, Florida.",
            q_ld="Who trained the wrestler Test?",
            a_ld="Test was trained by Bret Hart and Leo Burke, and later by Dory Funk Jr."),
        dict(
            q="What was Test's finishing move?",
            a="The pumphandle slam and the big boot. He also used a diving elbow drop (1999&ndash;2001), "
              "the Test Drive rolling cutter (2002&ndash;2004) and the Test Grade, a spinning "
              "fireman's carry cutter (2006&ndash;2007).",
            q_ld="What was Test's finishing move?",
            a_ld="Test's finishing moves were the pumphandle slam and the big boot. He also used the "
                 "Test Drive and the Test Grade."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Andrew James Robert Patrick Martin"),
        dict(label="Born", value="March 17, 1975", sub="Whitby, Ontario, Canada"),
        dict(label="Died", value="March 13, 2009",
             sub="Tampa, Florida &middot; age 33 &middot; accidental oxycodone overdose, per the "
                 "Hillsborough County Medical Examiner"),
        dict(label="Billed from", value="Toronto, Ontario"),
        dict(label="Height", value="6&#8242;6&#8243;", sub="198 cm, as billed"),
        dict(label="Weight", value="285 lb",
             sub="129 kg as billed &middot; SLAM! listed 320 lb in 1998"),
        dict(label="Trained by", value="Bret Hart &middot; Leo Burke &middot; Dory Funk Jr."),
        dict(label="Debut", value="October 26, 1997", sub="IWA, as Martin Kane"),
        dict(label="WWF debut", value="October 25, 1998", sub="Sunday Night Heat"),
        dict(label="Last match", value="February 3, 2009", sub="W over Mitsuya Nagai, Japan"),
        dict(label="Finisher", value="Pumphandle slam &middot; big boot"),
        dict(label="Theme", value="This Is a Test", sub="Jim Johnston &middot; in TNA, F.U. System by Dale Oliver"),
        dict(label="Also known as", value="Test &middot; Martin Kane &middot; T.J. Thunder"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1975-03-17",
    bornplace="Whitby, Ontario, Canada",
    nationality="Canada",
    height_cm=198,
    weight_kg=129,
    ld=dict(
        alternateName=["Test", "Andrew Martin", "Andrew 'Test' Martin", "Martin Kane", "T.J. Thunder"],
        award=["WWF Intercontinental Championship (1 reign, 2001)",
               "WWF European Championship (1 reign, 2001)",
               "WWF Hardcore Championship (2 reigns, 2000 and 2001)",
               "WWF Tag Team Championship (1 reign, with Booker T, 2001)",
               "WCW Tag Team Championship (1 reign, with Booker T, 2001)",
               "WWW Heavyweight Championship (Wild West Wrestling, 1 reign)"],
        knowsAbout=["Professional wrestling", "WWE", "ECW", "TNA"],
        description="Test (Andrew Martin, 1975-2009) was a Canadian professional wrestler trained by "
                    "Bret Hart and Leo Burke. In the WWF he was a member of The Corporation and The "
                    "Union, beat Shane McMahon at SummerSlam 1999 in the Stephanie McMahon storyline, "
                    "teamed with Albert as T&A, and held the Intercontinental, European and Hardcore "
                    "Championships plus the WCW and WWF tag titles with Booker T. He wrestled on "
                    "WWE's ECW brand in 2006 and 2007 and briefly in TNA in 2007. He died on March "
                    "13, 2009 in Tampa, Florida.",
        sameAs=["https://en.wikipedia.org/wiki/Test_(wrestler)"],
    ),
)
