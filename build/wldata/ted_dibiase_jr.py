# -*- coding: utf-8 -*-
"""Ted DiBiase Jr. - dossier data.

Compiled November 30, 2026, FROM data/ted-dibiase-jr.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: retired from the ring (announced 2020). In
2026 he was booked for WrestleCon (announced April 4) and attended WrestleMania
42 as a fan. Fightful's tag archive shows nothing after May 2, 2026 (flagged).

Legal matter: stated once, in one plain sourced sentence (overview paragraph 3),
because the 2023 to 2026 federal case defined his post-WWE years. He was found
not guilty on all 13 counts on March 20, 2026. A 2008 DUI arrest and the state
civil suit are not career-defining and are left out.

Sections and deliberate omissions:
  * No Signature section: no star rating for any DiBiase Jr. match was opened.
  * No walk-out theme band: no entrance theme credit was verified.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total. record.total is the honest row count.
  * The second tag reign start (2008-08-11) is computed from "the following
    week"; the reign's end follows Wikipedia (Raw, October 27, 2008), which
    conflicts with data/cm-punk.md (Cyber Sunday, October 26). Both flagged.
  * WrestleMania 25 is not claimed: no opened source gives his role there.
  * The Legacy faction page (/factions/legacy/) is being built in parallel and
    is linked from the factions lead and the support rail.
"""

ROWS = [
    # ---- independents and FCW
    dict(result="W", date="2007-02-17", promo="IND", type="tag",
         event="Fusion Pro", opponent="Raheem Rashaad & Juntsi",
         stip="Tag, with his brother Mike DiBiase", title="Fusion Pro Tag Team Championship"),
    dict(result="W", date="2007-08-04", promo="FCW", type="tag",
         event="FCW", opponent="Keith Walker & Heath Miller",
         stip="FCW debut, with Jake Hager", title=""),
    dict(result="W", date="2007-12-18", promo="FCW",
         event="FCW, New Port Richey", opponent="TJ Wilson",
         stip="Title change; injuries later forced him to give it up", title="FCW Southern Heavyweight Championship"),
    # ---- WWE 2008: tag champion with Cody Rhodes
    dict(result="W", date="2008-06-29", promo="WWE", type="tag", landmark=True,
         event="Night of Champions", opponent="Hardcore Holly",
         stip="Mystery partner Cody Rhodes turned on his own partner, Holly", title="World Tag Team Championship"),
    dict(result="L", date="2008-08-04", promo="WWE", type="tag",
         event="Raw", opponent="John Cena & Batista",
         stip="Tag, with Cody Rhodes; first reign ends", title="World Tag Team Championship"),
    dict(result="W", date="2008-08-11", promo="WWE", type="tag",
         event="Raw", opponent="John Cena & Batista",
         stip="Rematch clause, one week later (date computed); second reign", title="World Tag Team Championship"),
    dict(result="W", date="2008-09-07", promo="WWE", type="tag",
         event="Unforgiven", opponent="Cryme Tyme",
         stip="Tag, with Cody Rhodes; titles retained", title="World Tag Team Championship"),
    dict(result="L", date="2008-10-27", promo="WWE", type="tag",
         event="Raw", opponent="CM Punk & Kofi Kingston",
         stip="Tag, with Cody Rhodes; second reign ends (date per Wikipedia)", title="World Tag Team Championship"),
    # ---- The Legacy
    dict(result="L", date="2009-01-25", promo="WWE",
         event="Royal Rumble", opponent="The 2009 Rumble field",
         stip="Entered No. 10; eliminated by Triple H in the final four", title=""),
    dict(result="W", date="2009-04-26", promo="WWE", type="tag", landmark=True,
         event="Backlash", opponent="Triple H, Batista & Shane McMahon",
         stip="Legacy six-man, with Randy Orton and Cody Rhodes; Orton won the title by stipulation",
         title="WWE Championship"),
    dict(result="L", date="2009-06-28", promo="WWE", type="tag",
         event="The Bash", opponent="Edge & Chris Jericho, The Colons",
         stip="Three-way tag, with Cody Rhodes", title="Unified Tag Team Championship"),
    dict(result="L", date="2009-07-26", promo="WWE", type="tag",
         event="Night of Champions", opponent="Chris Jericho & Big Show",
         stip="Tag, with Cody Rhodes", title="Unified Tag Team Championship"),
    dict(result="L", date="2009-08-23", promo="WWE", type="tag",
         event="SummerSlam", opponent="Triple H & Shawn Michaels",
         stip="Tag, with Cody Rhodes, against D-Generation X", title=""),
    dict(result="W", date="2009-09-13", promo="WWE", type="tag", landmark=True,
         event="Breaking Point", opponent="Triple H & Shawn Michaels",
         stip="Submissions Count Anywhere, with Cody Rhodes, over D-Generation X", title=""),
    dict(result="L", date="2009-10-04", promo="WWE", type="tag",
         event="Hell in a Cell", opponent="Triple H & Shawn Michaels",
         stip="Tag, with Cody Rhodes, against D-Generation X", title=""),
    dict(result="L", date="2009-11-22", promo="WWE", type="tag",
         event="Survivor Series", opponent="Team Kofi",
         stip="Team Orton elimination match; Christian eliminated Rhodes and DiBiase", title=""),
    dict(result="L", date="2010-01-31", promo="WWE",
         event="Royal Rumble", opponent="The 2010 Rumble field",
         stip="Entered No. 10; eliminated by Shawn Michaels", title=""),
    dict(result="L", date="2010-02-21", promo="WWE", landmark=True,
         event="Elimination Chamber", opponent="John Cena, Sheamus, Triple H, Randy Orton & Kofi Kingston",
         stip="Eliminated Orton with a pipe from Rhodes, then was eliminated by Kingston",
         title="WWE Championship"),
    dict(result="L", date="2010-03-28", promo="WWE", landmark=True,
         event="WrestleMania XXVI", opponent="Randy Orton & Cody Rhodes",
         stip="Triple threat; Orton pinned DiBiase and The Legacy was over", title=""),
    # ---- the Million Dollar heir, then SmackDown
    dict(result="L", date="2010-05-23", promo="WWE",
         event="Over the Limit", opponent="R-Truth",
         stip="First singles PPV match, Virgil in his corner; he suffered a concussion", title=""),
    dict(result="L", date="2010-07-18", promo="WWE",
         event="Money in the Bank", opponent="The Miz and six others",
         stip="Ladder match; The Miz won the briefcase", title=""),
    dict(result="W", date="2010-10-24", promo="WWE", type="tag",
         event="Bragging Rights", opponent="Goldust & Aksana",
         stip="Mixed tag, with Maryse", title=""),
    dict(result="L", date="2010-11-21", promo="WWE",
         event="Survivor Series", opponent="Daniel Bryan",
         stip="Singles, Maryse in his corner", title="United States Championship"),
    dict(result="L", date="2011-01-30", promo="WWE",
         event="Royal Rumble", opponent="The 2011 Rumble field",
         stip="Entered No. 6; eliminated by The Nexus", title=""),
    dict(result="L", date="2011-09-18", promo="WWE", landmark=True,
         event="Night of Champions", opponent="Cody Rhodes",
         stip="Singles, against his old partner, two days after turning face",
         title="Intercontinental Championship"),
    dict(result="L", date="2012-09-16", promo="WWE",
         event="Night of Champions", opponent="Battle royal field",
         stip="Return from ankle and shoulder injuries; Zack Ryder won", title=""),
    dict(result="W", date="2013-05-09", promo="WWE", landmark=True,
         event="Superstars", opponent="Michael McGillicutty",
         stip="Singles; his last televised WWE match", title=""),
    # ---- after WWE
    dict(result="W", date="2013-10-12", promo="IND", landmark=True,
         event="FWE Grand Prix", opponent="Colt Cabana",
         stip="Singles; his first match after leaving WWE", title=""),
]

DATA = dict(
    slug="ted-dibiase-jr",
    name="Ted DiBiase Jr.",
    realname="Theodore Marvin DiBiase Jr.",
    epithet="The Legacy",
    hook="Record, Titles & The Legacy",
    art="ted-dibiase-jr",

    meta_desc=("Ted DiBiase Jr.: third-generation wrestler, two-time World Tag Team Champion with "
               "Cody Rhodes in 2008, Randy Orton's partner in The Legacy, Million Dollar Champion "
               "in 2010, star of The Marine 2. Full sourced record and career."),
    og_desc=("The Million Dollar Man's son: two World Tag Team title reigns with Cody Rhodes, "
             "The Legacy with Randy Orton, Backlash 2009, WrestleMania XXVI, all sourced."),
    tw_desc="Ted DiBiase Jr.: third-generation tag champion, a third of The Legacy, and the heir to the Million Dollar belt.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2006",
    height_imp="6&#8242;3&#8243;",
    weight_lb="214",
    vitals_tagline="Third generation",
    support_note="Profile &middot; Family &middot; Faction",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/teddibiase"),
        dict(ic="$", title="Ted DiBiase", sub="His father, the Million Dollar Man",
             tag="Read", href="/wrestlers/ted-dibiase/"),
        dict(ic="LG", title="The Legacy", sub="Orton, Rhodes &amp; DiBiase",
             tag="Read", href="/factions/legacy/"),
        dict(ic="CR", title="Cody Rhodes", sub="His tag team partner",
             tag="Read", href="/wrestlers/cody-rhodes/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="2&times; World Tag Team Champion &middot; The Legacy &middot; third generation",
    hero_tag="Baton Rouge, Louisiana &middot; billed from Madison, Mississippi &middot; <em>FCW &middot; "
             "WWE &middot; 2006&ndash;2013 full time</em>",
    now_label="NOW",
    now_bold="Retired, businessman, speaker",
    now_tail=(" &middot; retirement announced in 2020; co-founded 16 Creative in 2021; booked for "
              "WrestleCon 2026 and in the crowd at WrestleMania 42; no wrestling activity reported "
              "since May 2026"),
    hstats=[
        dict(value="2",    x=True,  label="World Tag Titles"),
        dict(value="3",    x=False, label="Generations in the Ring"),
        dict(value="3",    x=False, label="Royal Rumbles Entered"),
        dict(value="2013", x=False, label="Left WWE"),
    ],
    ghost_link="From the Million Dollar Man's son to a third of The Legacy",
    vlabel="Est. 2006 &middot; Clinton, Mississippi",
    mono="TD",

    # ---------------------------------------------------------------- 01 overview
    correction=None,
    overview=[
        "<b>Ted DiBiase Jr.</b> won gold in his fifth week on WWE television. On June 29, 2008 "
        "at Night of Champions he walked out as a mystery partner, Cody Rhodes turned on Hardcore "
        "Holly, and the two sons of famous fathers left as World Tag Team Champions. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">World Tag Team Championship reigns with Cody Rhodes, June to October 2008</span></span>'
        "They lost the belts to John Cena and Batista on August 4, won them back a week later, "
        "and lost them for good to CM Punk and Kofi Kingston in October. By January 2009 both "
        "were standing behind Randy Orton as The Legacy, a group named for the wrestling "
        "families its members came from.",

        "He was born in Baton Rouge on November 8, 1982 and grew up in Clinton, Mississippi, "
        "the son of Ted DiBiase, the Million Dollar Man, and the grandson of Iron Mike DiBiase "
        "and Helen Hild. He played quarterback in high school and wide receiver at Mississippi "
        "College, then trained with Chris Youngblood in Amarillo and at Harley Race's academy. "
        "He debuted with his brother Mike on July 8, 2006, toured Japan with Pro Wrestling Noah "
        "in 2007, and won the FCW Southern Heavyweight title from TJ Wilson that December.",

        "The Legacy carried him through 2009. The three beat Triple H, Batista and Shane McMahon "
        "at Backlash on April 26 to make Orton WWE Champion, and DiBiase and Rhodes beat "
        "D-Generation X in a Submissions Count Anywhere match at Breaking Point on September 13. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2010</span>'
        '<span class="pull-cap">The year he eliminated Randy Orton from the Elimination Chamber and lost to him at WrestleMania XXVI</span></span>'
        "At Elimination Chamber on February 21, 2010 he hit Orton with a pipe and eliminated "
        "him. Orton turned on both of them the next night and pinned DiBiase in a triple threat "
        "at WrestleMania XXVI. In April 2010 his father handed him the Million Dollar "
        "Championship on Raw, and he took on a Virgil of his own and then Maryse.",

        "SmackDown made him a babyface in September 2011, with a paper bag over his head for "
        "the attack on Rhodes and a tailgating crew called the DiBiase Posse. Injuries cost him "
        "most of 2012. He wrestled his last televised WWE match on May 9, 2013, announced that "
        "August he would not renew, and left on September 1, 2013, citing depression and "
        "anxiety. He starred in The Marine 2, started a foundation, co-founded the agency 16 "
        "Creative in 2021, and announced his retirement from wrestling in 2020. On March 20, "
        "2026 a federal jury found him not guilty on all 13 counts he faced in the Mississippi "
        "welfare fraud case.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "FCW", "WWE"],
        promo_labels={"IND": "Independents", "FCW": "FCW", "WWE": "WWE"},
        stats=[
            ("2&times;", "World Tag titles"),
            ("1&times;", "FCW Southern title"),
            ("2008",     "WWE debut"),
            ("2009",     "Backlash win"),
            ("3",        "Royal Rumbles"),
            ("2013",     "Last WWE match"),
        ],
        lead=("Twenty-eight documented matches and title changes from 2007 to 2013, a highlight "
              "subset and not a career count. No career win&ndash;loss total is published because "
              "none was verified. Filter by promotion or match type, tap a column header to sort, "
              "and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "World Tag Team"),
            ("1&times;", "Million Dollar"),
            ("1&times;", "FCW Southern"),
            ("1&times;", "Fusion Pro Tag"),
        ],
        lead=("Every reign he had in WWE came with Cody Rhodes beside him, plus one belt his "
              "father gave him."),
        rows=[
            dict(ic="T", name="World Tag Team Championship", count="2",
                 sub="With Cody Rhodes &middot; won June 29, 2008 at Night of Champions; lost to John "
                     "Cena and Batista on Raw, August 4 &middot; regained the next week; lost to CM "
                     "Punk and Kofi Kingston on Raw, October 27, 2008"),
            dict(ic="$", name="Million Dollar Championship", count="1",
                 sub="Handed to him with a trust fund by his father on Raw, April 5, 2010 &middot; "
                     "Goldust took it and gave it back to Ted Sr. on November 15, 2010"),
            dict(ic="FS", name="FCW Southern Heavyweight Championship", count="1",
                 sub="Won from TJ Wilson, December 18, 2007, New Port Richey &middot; given up to "
                     "Heath Miller on January 19, 2008 because of injuries"),
            dict(ic="FP", name="Fusion Pro Tag Team Championship", count="1",
                 sub="With his brother Mike &middot; February 17, 2007, over Raheem Rashaad and Juntsi"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('His WWE career ran through one group: <a class="opp-link" href="/factions/legacy/">The '
              'Legacy</a>, with Randy Orton and Cody Rhodes.'),
        cards=[
            dict(era="WWE &middot; 2008",
                 name="Cody Rhodes & Ted DiBiase",
                 members="Cody Rhodes, Ted DiBiase Jr.",
                 desc="Two World Tag Team Championship reigns in 2008. They reunited on SmackDown on "
                      "May 20, 2011, and fought each other for the Intercontinental title that "
                      "September."),
            dict(era="WWE &middot; 2008&ndash;2010",
                 name="The Legacy",
                 members="Randy Orton, Cody Rhodes, Ted DiBiase Jr.; Manu and Sim Snuka briefly",
                 desc="Named December 1, 2008. DiBiase rejoined on January 12, 2009 by attacking Manu "
                      "and Snuka. Backlash 2009 made Orton WWE Champion. It ended when Orton pinned "
                      "DiBiase at WrestleMania XXVI on March 28, 2010."),
            dict(era="WWE &middot; 2010&ndash;2011",
                 name="The Million Dollar act",
                 members="Ted DiBiase Jr., Virgil, then Maryse",
                 desc="Virgil was revealed on May 17, 2010 and fired on June 21 in favor of Maryse. "
                      "As an NXT Season 4 pro he mentored Brodus Clay."),
            dict(era="WWE &middot; 2011&ndash;2012",
                 name="The DiBiase Posse",
                 members="Ted DiBiase Jr. and fans in the parking lot",
                 desc="A babyface tailgating act on SmackDown from September 2011. WWE.com opened his "
                      "bio with the line \"Wanna have a good time? Join the Posse.\""),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name, three generations deep. The gimmicks changed around it.",
        cards=[
            dict(mono="FC", era="Independents &middot; FCW &middot; 2006&ndash;2008", name="The prospect",
                 desc="Trained by Chris Youngblood and at Harley Race's academy. He debuted with his "
                      "brother Mike, toured Noah, and won the FCW Southern title."),
            dict(mono="TT", era="WWE &middot; 2008", name="The tag champion",
                 desc="A heel debut on Raw on May 26, 2008, and the tag titles with Cody Rhodes five "
                      "weeks later."),
            dict(mono="LG", era="WWE &middot; 2008&ndash;2010", name="The Legacy",
                 desc="Randy Orton's enforcer beside Rhodes, from Backlash 2009 to WrestleMania XXVI."),
            dict(mono="$", era="WWE &middot; 2010&ndash;2011", name="The Million Dollar heir",
                 desc="The rich heel with his father's belt, a Virgil of his own, and then Maryse. He "
                      "later said the gimmick did not really work out."),
            dict(mono="DP", era="WWE &middot; 2011&ndash;2013", name="The DiBiase Posse",
                 desc="A babyface who went looking for fans at tailgates before SmackDown."),
            dict(mono="16", era="2013&ndash;present", name="The businessman",
                 desc="Executive, foundation founder, speaker, and co-founder of 16 Creative."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Mississippi College receiver to tag champion in five weeks of WWE television.",
        rows=[
            dict(year="2006", title="Debut",
                 desc="Wrestles his first match with his brother Mike for World League Wrestling in "
                      "Eldon, Missouri, on July 8."),
            dict(year="2007", title="Japan, then FCW",
                 desc="Tours Pro Wrestling Noah, wins the Fusion Pro tag titles with Mike, signs with "
                      "WWE in July, and wins the FCW Southern title from TJ Wilson on December 18."),
            dict(year="2008", title="Tag champion",
                 desc="Debuts on Raw on May 26 and wins the World Tag Team title with Cody Rhodes at "
                      "Night of Champions on June 29. Two reigns before October ends."),
            dict(year="2009", title="The Legacy",
                 desc="Rejoins Orton and Rhodes on January 12. Backlash makes Orton champion; Breaking "
                      "Point brings a win over D-Generation X. The Marine 2 comes out December 29."),
            dict(year="2010", title="The split and the belt",
                 desc="Eliminates Orton at Elimination Chamber, loses the WrestleMania XXVI triple "
                      "threat, receives the Million Dollar Championship on April 5, and pairs with "
                      "Maryse."),
            dict(year="2011", title="SmackDown and a face turn",
                 desc="Drafted to SmackDown on April 26; turns on Rhodes on September 16 and loses to "
                      "him for the Intercontinental title two days later."),
            dict(year="2012", title="Injuries",
                 desc="Breaks an ankle on March 6, has shoulder surgery, and returns at Night of "
                      "Champions on September 16. Starts the Ted DiBiase Foundation in May."),
            dict(year="2013", title="Leaves WWE",
                 desc="Last televised match May 9; announces August 26 he will not renew; the contract "
                      "ends September 1. Beats Colt Cabana on October 12."),
            dict(year="2020", title="Retires",
                 desc="Announces his retirement from wrestling. He had worked two Pro Wrestling EGO "
                      "matches in 2016 and 2017."),
            dict(year="2021", title="16 Creative",
                 desc="Co-founds the agency with Jared Ashley and David Keller."),
            dict(year="2026", title="Back around wrestling",
                 desc="Booked for WrestleCon, announced April 4, his first wrestling appearance in "
                      "years; attends WrestleMania 42 as a fan."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Most of his fights were with the men he stood beside.",
        cards=[
            dict(name="Randy Orton", slug="randy-orton",
                 desc="His leader from 2008 to 2010. DiBiase eliminated him with a pipe at Elimination "
                      "Chamber 2010; Orton turned on The Legacy and pinned DiBiase at WrestleMania XXVI."),
            dict(name="Cody Rhodes", slug="cody-rhodes",
                 desc="His partner for both tag reigns and the other half of The Legacy's young core. "
                      "In September 2011 DiBiase attacked him in a paper bag and challenged him for "
                      "the Intercontinental title."),
            dict(name="D-Generation X",
                 desc="Triple H and Shawn Michaels beat DiBiase and Rhodes at SummerSlam and Hell in a "
                      "Cell 2009. The young pair won the Breaking Point match between them."),
            dict(name="Goldust", slug="goldust",
                 desc="Took the Million Dollar Championship from him in 2010 and lost a mixed tag to "
                      "DiBiase and Maryse at Bragging Rights."),
            dict(name="Daniel Bryan", slug="daniel-bryan",
                 desc="Beat him for the United States title at Survivor Series 2010."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Life After",
        lead="Film first, then business and the pulpit.",
        rows=[
            dict(when="2009", title="The Marine 2", kind="Film",
                 desc="He played Joe Linwood. Shot over six weeks in Thailand from late 2008, released "
                      "on DVD December 29, 2009. His first acting role."),
            dict(when="2009", title="The Tonight Show with Conan O'Brien", kind="TV",
                 desc="Guest on August 26, 2009."),
            dict(when="2008&ndash;12", title="WWE video games", kind="Game",
                 desc="Playable from WWE SmackDown vs. Raw 2009 through WWE '13."),
            dict(when="2012&ndash;", title="Ted DiBiase Foundation", kind="Nonprofit",
                 desc="Started in May 2012. He also works with his father's Heart of David Ministry and "
                      "gave Mississippi College's commencement address on August 3, 2019."),
            dict(when="2021&ndash;", title="16 Creative", kind="Business",
                 desc="Co-founded with Jared Ashley and David Keller, after executive roles at "
                      "CollegeGarageSale.com and One Life."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("5", "Weeks from Raw debut to gold"),
            ("2", "Tag reigns in 2008"),
            ("3", "Generations"),
        ],
        rows=[
            dict(name="Tag champion five weeks after his Raw debut",
                 sub="Debuted May 26, 2008; won the World Tag Team title June 29, 2008."),
            dict(name="Third-generation wrestler",
                 sub="Grandson of Iron Mike DiBiase and Helen Hild, son of Ted DiBiase."),
            dict(name="Helped make Randy Orton WWE Champion",
                 sub="Backlash, April 26, 2009: the Legacy six-man win carried the title stipulation."),
            dict(name="Beat D-Generation X",
                 sub="Breaking Point, September 13, 2009, Submissions Count Anywhere, with Cody Rhodes."),
            dict(name="Eliminated Randy Orton from the Elimination Chamber",
                 sub="February 21, 2010."),
            dict(name="Million Dollar Champion",
                 sub="Given the belt by his father on Raw, April 5, 2010."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/teddibiase"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Ted_DiBiase_Jr."),
        dict(k="Wikipedia", v="The Legacy", href="https://en.wikipedia.org/wiki/The_Legacy_(professional_wrestling)"),
        dict(k="WWE.com", v="Night of Champions 2008 result",
             href="https://www.wwe.com/shows/nightofchampions/2008/matches/7284636"),
        dict(k="OWOW", v="Pay-per-view results", href="https://onlineworldofwrestling.com/?p=38374"),
        dict(k="Fightful", v="2026 news archive", href="https://www.fightful.com/tag/ted-dibiase-jr/"),
        dict(k="Mississippi Today", v="Verdict, March 20, 2026",
             href="https://mississippitoday.org/2026/03/20/ex-wrestler-not-guilty-welfare-trial/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/ted-dibiase-jr.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who is Ted DiBiase Jr.'s father?",
            a="Ted DiBiase, the Million Dollar Man, a 2010 WWE Hall of Famer. His grandparents Iron "
              "Mike DiBiase and Helen Hild also wrestled, and his brothers Mike and Brett did too.",
            q_ld="Who is Ted DiBiase Jr.'s father?",
            a_ld="Ted DiBiase Jr.'s father is Ted DiBiase, the Million Dollar Man, inducted into the "
                 "WWE Hall of Fame in 2010. His grandparents Iron Mike DiBiase and Helen Hild were "
                 "also wrestlers."),
        dict(
            q="What titles did Ted DiBiase Jr. win in WWE?",
            a="Two World Tag Team Championship reigns with Cody Rhodes in 2008, the first at Night "
              "of Champions on June 29. His father also gave him the Million Dollar Championship on "
              "Raw on April 5, 2010. In developmental he held the FCW Southern Heavyweight title.",
            q_ld="What championships did Ted DiBiase Jr. win in WWE?",
            a_ld="Ted DiBiase Jr. won the World Tag Team Championship twice with Cody Rhodes in 2008, "
                 "first at Night of Champions on June 29, 2008. He received the Million Dollar "
                 "Championship from his father on Raw on April 5, 2010, and held the FCW Southern "
                 "Heavyweight Championship in WWE's developmental system."),
        dict(
            q="What was The Legacy?",
            a="Randy Orton's group with Cody Rhodes and DiBiase, named on December 1, 2008 for the "
              "members' wrestling families. Their six-man win at Backlash on April 26, 2009 made "
              "Orton WWE Champion.",
            q_ld="What was The Legacy in WWE?",
            a_ld="The Legacy was a WWE stable of Randy Orton, Cody Rhodes and Ted DiBiase Jr., named "
                 "in December 2008 after the members' multi-generational wrestling families. Its "
                 "six-man win at Backlash on April 26, 2009 gave Orton the WWE Championship."),
        dict(
            q="How did The Legacy break up?",
            a="DiBiase eliminated Orton from the Elimination Chamber on February 21, 2010 with a pipe "
              "Rhodes handed him. Orton turned on both the next night and pinned DiBiase in a triple "
              "threat at WrestleMania XXVI on March 28, 2010.",
            q_ld="How did The Legacy break up?",
            a_ld="Ted DiBiase Jr. eliminated Randy Orton from the Elimination Chamber on February 21, "
                 "2010. Orton turned on DiBiase and Cody Rhodes the next night, and beat both in a "
                 "triple threat at WrestleMania XXVI on March 28, 2010, pinning DiBiase."),
        dict(
            q="Why did Ted DiBiase Jr. leave WWE?",
            a="He announced on August 26, 2013 that he would not renew his contract, which expired "
              "September 1, 2013. He cited depression and anxiety; WWE.com says he left after "
              "becoming a father.",
            q_ld="Why did Ted DiBiase Jr. leave WWE?",
            a_ld="Ted DiBiase Jr. chose not to renew his WWE contract, which expired on September 1, "
                 "2013. He cited depression and anxiety, and WWE.com notes he left after becoming a "
                 "father."),
        dict(
            q="Was Ted DiBiase Jr. in The Marine 2?",
            a="Yes. He played the lead, Joe Linwood, in his first acting role. It was filmed in "
              "Thailand and released on DVD on December 29, 2009.",
            q_ld="Did Ted DiBiase Jr. star in The Marine 2?",
            a_ld="Yes. Ted DiBiase Jr. played Joe Linwood in The Marine 2, his first acting role, "
                 "released direct to DVD on December 29, 2009."),
        dict(
            q="What was Ted DiBiase Jr.'s finishing move?",
            a="Dream Street, per WWE.com. He also used his father's Million Dollar Dream.",
            q_ld="What was Ted DiBiase Jr.'s finishing move?",
            a_ld="Ted DiBiase Jr.'s finishing move was Dream Street. He also used the Million Dollar "
                 "Dream."),
        dict(
            q="Who trained Ted DiBiase Jr.?",
            a="Chris Youngblood in Amarillo, then Harley Race's Wrestling Academy. He debuted on July "
              "8, 2006 with his brother Mike.",
            q_ld="Who trained Ted DiBiase Jr.?",
            a_ld="Ted DiBiase Jr. trained with Chris Youngblood in Amarillo, Texas, and at Harley "
                 "Race's Wrestling Academy. He debuted on July 8, 2006."),
        dict(
            q="What is Ted DiBiase Jr. doing in 2026?",
            a="He is retired from wrestling. He was booked for WrestleCon 2026, his first wrestling "
              "appearance in years, and attended WrestleMania 42 as a fan. He co-founded the agency "
              "16 Creative in 2021. No wrestling activity was reported between May and November 30, "
              "2026.",
            q_ld="What is Ted DiBiase Jr. doing in 2026?",
            a_ld="As of November 30, 2026, Ted DiBiase Jr. is retired from wrestling. He appeared at "
                 "WrestleCon 2026, attended WrestleMania 42 as a fan, and works in business as a "
                 "co-founder of 16 Creative."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Theodore Marvin DiBiase Jr."),
        dict(label="Born", value="November 8, 1982",
             sub="Baton Rouge, Louisiana &middot; raised in Clinton, Mississippi &middot; age 44"),
        dict(label="Billed from", value="Madison, Mississippi", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="191 cm &middot; as billed"),
        dict(label="Weight", value="214 lb", sub="97 kg &middot; as billed"),
        dict(label="Trained by", value="Chris Youngblood &middot; Harley Race's academy"),
        dict(label="Debut", value="July 8, 2006", sub="with his brother Mike, World League Wrestling"),
        dict(label="WWE TV debut", value="May 26, 2008", sub="Raw"),
        dict(label="Last WWE match", value="May 9, 2013", sub="W Michael McGillicutty, Superstars"),
        dict(label="Finisher", value="Dream Street", sub="per WWE.com"),
        dict(label="College", value="Mississippi College", sub="B.S. and B.B.A., 2005"),
        dict(label="Family", value="Son of Ted DiBiase", sub="third-generation wrestler"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1982-11-08",
    bornplace="Baton Rouge, Louisiana, United States",
    nationality="United States",
    height_cm=191,
    weight_kg=97,
    ld=dict(
        alternateName=["Theodore Marvin DiBiase Jr.", "Ted DiBiase Jr"],
        award=["World Tag Team Championship (2 reigns, with Cody Rhodes, 2008)",
               "Million Dollar Championship (2010)",
               "FCW Southern Heavyweight Championship (1 reign, 2007-2008)",
               "Fusion Pro Tag Team Championship (1 reign, with Mike DiBiase, 2007)"],
        knowsAbout=["Professional wrestling", "WWE", "Tag team wrestling", "Business development"],
        description="Ted DiBiase Jr. is an American retired professional wrestler and actor, the son "
                    "of Ted DiBiase. He won the World Tag Team Championship twice with Cody Rhodes in "
                    "2008, was a member of The Legacy with Randy Orton and Rhodes from 2008 to 2010, "
                    "received the Million Dollar Championship in 2010, and starred in The Marine 2. "
                    "He left WWE in September 2013.",
        sameAs=["https://en.wikipedia.org/wiki/Ted_DiBiase_Jr.",
                "https://www.wwe.com/superstars/teddibiase"],
    ),
)
