# -*- coding: utf-8 -*-
"""The Legacy (WWE Raw, 2008-2010).

Sourcing notes (full sourced file: data/legacy.md):

  * founded_iso is June 29, 2008, the night Cody Rhodes turned on Hardcore
    Holly and won the World Tag Team Championship with Ted DiBiase. That is the
    first date in Wikipedia's member table. The Legacy name itself dates from
    December 1, 2008, and the page says so.
  * dissolved_iso is March 28, 2010, WrestleMania XXVI, where Rhodes and
    DiBiase attacked each other after Orton pinned DiBiase.
  * Manu and Sim Snuka: dates are Wikipedia's member table. Afa Anoa'i Jr.'s
    article explains Manu's December 29, 2008 exit: Orton tested each member
    on Raw, Manu lost to Matt Hardy and was thrown out. DiBiase's article says
    he attacked Manu and Snuka on his January 12, 2009 return, by which time
    both were out of the group.
  * The second tag reign's start (August 11, 2008) is computed from Wikipedia's
    "the following week". The reign's end (Raw, October 27, 2008) follows
    Wikipedia; two site files say Cyber Sunday, October 26. Flagged in the .md.
  * Orton's three 2009 WWE Championship reigns use the site's Orton module,
    cross-checked against WWE.com page titles for Extreme Rules and the June 15
    Raw. Day counts are arithmetic.
  * Ted DiBiase Jr. and Cody Rhodes link to existing pages. Manu and Sim Snuka
    have no pages and render as plain text.
"""

DATA = dict(
    slug="legacy",
    name="The Legacy",
    alternate_names=["Legacy", "Rhodes and DiBiase", "Cody Rhodes and Ted DiBiase"],
    promotion_full="World Wrestling Entertainment",
    brand="WWE &middot; 2008&ndash;2010",
    h1_a="The",
    h1_b="Legacy",
    founded_iso="2008-06-29",
    dissolved_iso="2010-03-28",
    founding_location="Night of Champions 2008",

    title="The Legacy: Randy Orton, Cody Rhodes, Ted DiBiase, 2008-2010 | Wrestle Lore",
    meta_desc=("The Legacy, Randy Orton's WWE stable with Cody Rhodes and Ted DiBiase from 2008 to "
               "2010. Every member including Manu and Sim Snuka, two tag title reigns, Orton's three "
               "2009 WWE Championships, the DX feud and the WrestleMania XXVI split."),
    og_title="The Legacy (WWE, 2008-2010)",
    og_desc=("Two sons of famous fathers won the tag titles, then Randy Orton took them in. Fourteen "
             "months later they turned on him and he beat them both at WrestleMania."),
    tw_desc=("Orton, Rhodes, DiBiase. Plus Manu and Sim Snuka, briefly. Five title reigns and the "
             "stable that put Cody Rhodes on television."),
    ld_page_name="The Legacy: members, timeline and championships",
    ld_description=("Professional wrestling stable on WWE Raw, active from June 29, 2008 to March "
                    "28, 2010, led by Randy Orton with Cody Rhodes and Ted DiBiase, and briefly "
                    "including Manu and Sim Snuka. Its members were second- and third-generation "
                    "wrestlers."),
    ld_knows=["Professional wrestling", "WWE Raw", "Randy Orton", "Cody Rhodes",
              "Ted DiBiase Jr.", "World Tag Team Championship", "WWE Championship"],

    chips=[
        dict(html="<b>WWE</b> &middot; Raw", gold=False),
        dict(html="<b>Jun&nbsp;29, 2008</b> &ndash; <b>Mar&nbsp;28, 2010</b>", gold=True),
        dict(html="<b>5</b> members", gold=False),
        dict(html="<b>5</b> title reigns", gold=False),
    ],
    lede=("Cody Rhodes and Ted DiBiase won the tag titles in June 2008. Randy Orton took them under "
          "his wing that fall. Every member came from a wrestling family, and that was the point of "
          "the name."),

    tape=[
        dict(label="Promotion", value="WWE (Raw)"),
        dict(label="Active", value="Jun 29, 2008 &ndash; Mar 28, 2010",
             sub="Rhodes and DiBiase from Night of Champions 2008. Named The Legacy on December 1, 2008."),
        dict(label="Leader", value='<a href="/wrestlers/randy-orton/">Randy Orton</a>',
             sub="From September 1, 2008 to February 22, 2010."),
        dict(label="Core", value=('<a href="/wrestlers/cody-rhodes/">Cody Rhodes</a> and '
                                  '<a href="/wrestlers/ted-dibiase-jr/">Ted DiBiase</a>'),
             sub="Son of Dusty Rhodes. Son of Ted DiBiase, the Million Dollar Man."),
        dict(label="Members", value="5",
             sub="Counting Manu and Sim Snuka, who lasted weeks."),
        dict(label="Title reigns", value="5",
             sub="Two World Tag Team (Rhodes and DiBiase), three WWE Championship (Orton)."),
        dict(label="Royal Rumble", value="2009",
             sub="Orton won it, last eliminating Triple H."),
        dict(label="How it ended", value="WrestleMania XXVI",
             sub="Orton pinned DiBiase in a triple threat."),
    ],

    overview_lead="Three sons of wrestling families, one leader, and twenty-one months on Raw.",
    stats=[("21", "months active"), ("5", "members"), ("2", "tag title reigns"),
           ("3", "WWE title reigns"), ("1", "Royal Rumble win")],
    overview=[
        "The Legacy was a WWE Raw stable that ran from <b>June 29, 2008</b> to <b>March 28, "
        "2010</b>. <b>Randy Orton</b> led it. Its core was <b>Cody Rhodes</b> and <b>Ted "
        "DiBiase</b>, and for a few weeks it also included <b>Manu</b> and <b>Sim Snuka</b>. Every "
        "member was the son or grandson of a wrestler, and the name was a reference to that.",

        "It started as a tag team. At Night of Champions 2008 Rhodes turned on his partner Hardcore "
        "Holly and won the World Tag Team Championship with DiBiase. They lost the titles to John "
        "Cena and Batista on August 4, won them back a week later, and dropped them to CM Punk and "
        "Kofi Kingston in October. Orton aligned with the pair on September 1, 2008. Manu debuted "
        "with them at Unforgiven six days later.",

        "The group took the name The Legacy on <b>December 1, 2008</b>. DiBiase was off television "
        "for two months, written out by an Orton punt so he could film The Marine 2. On the "
        "December 29 Raw Orton tested each member. Manu lost to Matt Hardy and was thrown out, and "
        "Sim Snuka took his place for one week. When DiBiase came back on January 12, 2009, he "
        "attacked both of them, and the line-up was set at three.",

        "Orton won the 2009 Royal Rumble and then three WWE Championships in six months. Rhodes and "
        "DiBiase spent the summer fighting D-Generation X. The cracks showed at Elimination Chamber "
        "2010, when DiBiase hit Orton with a pipe. Orton turned on them the next night, and at "
        "WrestleMania XXVI he pinned DiBiase in a triple threat. Rhodes and DiBiase went after each "
        "other, and the group was finished.",
    ],

    members_lead="Five men. Rhodes and DiBiase were there from the first night to the last.",
    members_note=("Hardcore Holly was Rhodes' tag partner before the group and is not counted. "
                  "Manu and Sim Snuka's dates follow Wikipedia's member table. Manu was released by "
                  "WWE on February 23, 2009."),
    members=[
        dict(name="Randy Orton", slug="randy-orton", ld_role="Leader",
             dates="Sep 1, 2008 &ndash; Feb 22, 2010",
             start_iso="2008-09-01", end_iso="2010-02-22",
             role="Leader &middot; three WWE title reigns",
             note=("Son of Bob Orton Jr. and grandson of Bob Orton Sr. Won the 2009 Royal Rumble and "
                   "the WWE Championship three times in 2009. Turned on his students the night "
                   "after Elimination Chamber 2010.")),
        dict(name="Cody Rhodes", slug="cody-rhodes", ld_role="Member",
             dates="Jun 29, 2008 &ndash; Mar 28, 2010",
             start_iso="2008-06-29", end_iso="2010-03-28",
             role="Founding member &middot; two tag title reigns",
             note=("Son of Dusty Rhodes. Turned on Hardcore Holly to start the team and held the "
                   "World Tag Team Championship twice with DiBiase. Moved to SmackDown in the April "
                   "2010 Supplemental Draft.")),
        dict(name="Ted DiBiase", slug="ted-dibiase-jr", ld_role="Member",
             dates="Jun 29 &ndash; Nov 3, 2008; Jan 12, 2009 &ndash; Mar 28, 2010",
             start_iso="2008-06-29", end_iso="2010-03-28",
             role="Founding member &middot; two tag title reigns",
             note=("Son of Ted DiBiase, the Million Dollar Man. Written off television in November "
                   "2008 to film The Marine 2. Hit Orton with the pipe at Elimination Chamber 2010 "
                   "and was pinned by him at WrestleMania XXVI.")),
        dict(name="Manu", ld_role="Member",
             dates="Sep 7 &ndash; Dec 29, 2008",
             start_iso="2008-09-07", end_iso="2008-12-29",
             role="Early member &middot; 2008",
             note=("Afa Anoa'i Jr., son of Afa of the Wild Samoans. Debuted with Orton, Rhodes and "
                   "DiBiase at Unforgiven 2008. Thrown out on December 29, 2008 after losing Orton's "
                   "test match to Matt Hardy. Released by WWE on February 23, 2009.")),
        dict(name="Sim Snuka", ld_role="Member",
             dates="Dec 29, 2008 &ndash; Jan 5, 2009",
             start_iso="2008-12-29", end_iso="2009-01-05",
             role="Early member &middot; one week",
             note=("Jimmy Snuka Jr., son of Jimmy Snuka, who had earlier wrestled as Deuce. Removed "
                   "after he failed to take the pinfall in a tag match against Cryme Tyme.")),
    ],

    timeline_lead="From a tag team turn in June 2008 to a three-way split at WrestleMania.",
    timeline=[
        dict(when="Jun 29, 2008", title="Night of Champions",
             desc="Cody Rhodes turns on Hardcore Holly. Rhodes and Ted DiBiase win the World Tag "
                  "Team Championship."),
        dict(when="Aug 2008", title="Lost and regained",
             desc="John Cena and Batista take the titles on Raw on August 4. Rhodes and DiBiase win "
                  "them back the following week."),
        dict(when="Sep 1, 2008", title="Orton steps in",
             desc="Randy Orton aligns with Rhodes and DiBiase, the date Wikipedia's member table "
                  "gives for his start."),
        dict(when="Sep 7, 2008", title="Unforgiven",
             desc="Manu debuts alongside Rhodes and DiBiase, and the three help Orton attack CM Punk "
                  "and Kofi Kingston. Rhodes and DiBiase retain the tag titles over Cryme Tyme."),
        dict(when="Oct 27, 2008", title="Titles lost",
             desc="CM Punk and Kofi Kingston beat Rhodes and DiBiase on Raw, ending the second "
                  "reign."),
        dict(when="Nov 2008", title="DiBiase written off",
             desc="An Orton punt takes DiBiase off television so he can film The Marine 2."),
        dict(when="Dec 1, 2008", title="The Legacy",
             desc="The group is officially formed under the name."),
        dict(when="Dec 29, 2008", title="Orton's test",
             desc="Orton tests each member on Raw. Manu loses to ECW Champion Matt Hardy and is "
                  "thrown out. Sim Snuka joins."),
        dict(when="Jan 5, 2009", title="Snuka out",
             desc="Snuka is thrown out after he fails to take a pinfall in a tag match "
                  "against Cryme Tyme."),
        dict(when="Jan 12, 2009", title="DiBiase returns",
             desc="DiBiase comes back and attacks Manu and Snuka, both now outside the group. The "
                  "Legacy is down to three."),
        dict(when="Jan 25, 2009", title="Royal Rumble",
             desc="Orton wins the Rumble, last eliminating Triple H. DiBiase reaches the final four."),
        dict(when="Early 2009", title="The McMahon feud",
             desc="The Legacy backs Orton in his attacks on the McMahon family."),
        dict(when="Apr 5, 2009", title="WrestleMania 25",
             desc="Orton fails to take the WWE Championship from Triple H."),
        dict(when="Apr 26, 2009", title="Backlash",
             desc="The Legacy beats Triple H, Batista and Shane McMahon. By the stipulation, Orton "
                  "becomes WWE Champion."),
        dict(when="Jun 2009", title="Lost and won back",
             desc="Batista beats Orton in a steel cage at Extreme Rules on June 7. On June 15 Orton "
                  "wins the vacant title on Raw over Triple H, Big Show and Cena."),
        dict(when="Jun 28, 2009", title="The Bash",
             desc="Rhodes and DiBiase help Orton keep the title against Triple H."),
        dict(when="Aug 23, 2009", title="SummerSlam",
             desc="Orton retains against Cena. Rhodes and DiBiase lose to D-Generation X."),
        dict(when="Sep 13, 2009", title="Breaking Point",
             desc="Orton loses an I Quit match to Cena. Rhodes and DiBiase beat DX in a Submissions "
                  "Count Anywhere match."),
        dict(when="Oct 4, 2009", title="Hell in a Cell",
             desc="Orton wins the title back inside the cell. DX beats Rhodes and DiBiase."),
        dict(when="Oct 25, 2009", title="Bragging Rights",
             desc="Cena beats Orton in a 60-minute Iron Man match for the title."),
        dict(when="Nov 22, 2009", title="Survivor Series",
             desc="Team Orton loses to Team Kofi. Christian eliminates Rhodes and DiBiase."),
        dict(when="Feb 21, 2010", title="Elimination Chamber",
             desc="DiBiase hits Orton with a pipe passed by Rhodes and eliminates him."),
        dict(when="Feb 22, 2010", title="Orton turns",
             desc="Orton attacks his students and leaves the group."),
        dict(when="Mar 28, 2010", title="WrestleMania XXVI",
             desc="Orton pins DiBiase in a triple threat. Rhodes and DiBiase attack each other, and "
                  "the team is over."),
    ],

    titles_lead="Five reigns. Two belonged to the tag team, three to the leader.",
    titles_note=("Day counts are arithmetic on the dates shown. The second tag reign's start is "
                 "Wikipedia's &ldquo;the following week,&rdquo; read as the August 11, 2008 Raw. "
                 "Titles Rhodes won with Hardcore Holly before June 29, 2008 are not counted."),
    titles=[
        dict(ic="&#9819;", name="World Tag Team Championship",
             sub="<b>Cody Rhodes and Ted DiBiase</b> &middot; won June 29, 2008 at Night of "
                 "Champions after Rhodes turned on Hardcore Holly. Lost August 4, 2008 to John Cena "
                 "and Batista on Raw.",
             count="36", unit="days"),
        dict(ic="&#9819;", name="World Tag Team Championship",
             sub="<b>Cody Rhodes and Ted DiBiase</b> &middot; regained the following week on Raw. "
                 "Lost October 27, 2008 to CM Punk and Kofi Kingston.",
             count="77", unit="days"),
        dict(ic="&#9733;", name="WWE Championship",
             sub="<b>Randy Orton</b> &middot; won April 26, 2009 at Backlash when The Legacy beat "
                 "Triple H, Batista and Shane McMahon. Lost June 7 to Batista in a steel cage at "
                 "Extreme Rules.",
             count="42", unit="days"),
        dict(ic="&#9733;", name="WWE Championship",
             sub="<b>Randy Orton</b> &middot; won the vacant title June 15, 2009 on Raw in a fatal "
                 "four-way. Lost September 13 to John Cena in an I Quit match at Breaking Point.",
             count="90", unit="days"),
        dict(ic="&#9733;", name="WWE Championship",
             sub="<b>Randy Orton</b> &middot; won October 4, 2009 at Hell in a Cell. Lost October 25 "
                 "to Cena in the Iron Man match at Bragging Rights.",
             count="21", unit="days"),
    ],

    moments_lead="Six nights that tell the story, from a tag team turn to the end of the group.",
    moments=[
        dict(year="2008", kind="Night of Champions",
             title="Rhodes turns on Holly",
             desc="<b>June 29, 2008</b> &middot; Rhodes walks out on his partner and wins the World "
                  "Tag Team Championship with DiBiase. The team that became The Legacy starts here."),
        dict(year="2009", kind="Royal Rumble",
             title="Orton wins the Rumble",
             desc="<b>January 25, 2009</b> &middot; Orton last eliminates Triple H. DiBiase lasts "
                  "into the final four. The win sets up Orton and Triple H at WrestleMania 25."),
        dict(year="2009", kind="Backlash",
             title="The six-man for the title",
             desc="<b>April 26, 2009</b> &middot; The Legacy beats Triple H, Batista and Shane "
                  "McMahon. The stipulation makes Orton WWE Champion."),
        dict(year="2009", kind="Breaking Point",
             title="Submissions Count Anywhere",
             desc="<b>September 13, 2009</b> &middot; Rhodes and DiBiase beat Triple H and Shawn "
                  "Michaels, the one win of their summer series with DX."),
        dict(year="2010", kind="Elimination Chamber",
             title="The pipe",
             desc="<b>February 21, 2010</b> &middot; Rhodes passes DiBiase a pipe and DiBiase uses "
                  "it on Orton to eliminate him. Orton turns on both of them the next night."),
        dict(year="2010", kind="WrestleMania XXVI",
             title="Orton vs. Rhodes vs. DiBiase",
             desc="<b>March 28, 2010</b> &middot; Orton pins DiBiase. Rhodes and DiBiase turn on each "
                  "other, and the group ends in the ring."),
    ],

    legacy_lead="The tag team broke up in 2010. The leader and Cody Rhodes were still fighting in 2026.",
    legacy=[
        "The Legacy carried Randy Orton through his biggest heel year. He "
        "won the 2009 Royal Rumble and three WWE Championships with Rhodes and DiBiase at his side. "
        "Losing the group turned him into a fan favorite in the spring of 2010.",

        "Rhodes and DiBiase reunited on SmackDown on May 20, 2011. Rhodes attacked DiBiase that "
        "August, and at Night of Champions on September 18, 2011 DiBiase failed to take the "
        "Intercontinental Championship from him. Rhodes and Orton feuded later in 2011.",

        "The story came back in 2026. Orton turned on Rhodes on March 13, 2026, lost to him at "
        "WrestleMania 42, cost him the title at SummerSlam and beat him on September 6. Rhodes beat "
        "Orton in a Last Man Standing match at Crown Jewel on November 7, 2026. As of November 30, "
        "2026 no reunion of the three-man group has been found. DiBiase is retired and attended "
        "WrestleMania 42 as a fan.",
    ],
    after=[
        dict(name="Randy Orton", era="2010 onward",
             desc="Turned fan favorite after the split and won the WWE Championship again at Night "
                  "of Champions on September 19, 2010. Feuded with Rhodes again in 2026."),
        dict(name="Cody Rhodes", era="2010 onward",
             desc="Moved to SmackDown in April 2010. Left WWE in 2016, returned in 2022, and has "
                  "held the Undisputed WWE Championship three times."),
        dict(name="Ted DiBiase", era="2010&ndash;2013",
             desc="Became the Million Dollar heir in 2010, then a SmackDown fan favorite. Left WWE "
                  "in September 2013. Retirement announced in 2020."),
        dict(name="Manu and Sim Snuka", era="After 2009",
             desc="Manu was released on February 23, 2009 and went back to the independents, "
                  "reforming the Sons of Samoa with his brother Samu. Neither returned to the group."),
    ],

    faq_lead="",
    faq=[
        dict(q="Who was in The Legacy?",
             a="<b>Randy Orton</b> led it, with <b>Cody Rhodes</b> and <b>Ted DiBiase</b>. "
               "<b>Manu</b> was a member from September to December 2008 and <b>Sim Snuka</b> for "
               "one week around the turn of 2009.",
             q_ld="Who was in The Legacy?",
             a_ld="Randy Orton led The Legacy with Cody Rhodes and Ted DiBiase. Manu was a member in "
                  "late 2008 and Sim Snuka for one week around the turn of 2009."),
        dict(q="Why was the group called The Legacy?",
             a="Every member came from a wrestling family. Orton is the son of Bob Orton Jr., Rhodes "
               "the son of Dusty Rhodes, DiBiase the son of the Million Dollar Man, Manu the son of "
               "Afa Anoa'i and Sim Snuka the son of Jimmy Snuka.",
             q_ld="Why was the group called The Legacy?",
             a_ld="The name referred to the members' wrestling families: Orton, Rhodes, DiBiase, "
                  "Manu and Sim Snuka were all sons of wrestlers."),
        dict(q="When did The Legacy form and end?",
             a="Rhodes and DiBiase started teaming on <b>June 29, 2008</b>. Orton joined on "
               "September 1, 2008, and the name came on <b>December 1, 2008</b>. It ended at "
               "WrestleMania XXVI on <b>March 28, 2010</b>.",
             q_ld="When did The Legacy form and end?",
             a_ld="Rhodes and DiBiase began teaming on June 29, 2008, Orton joined on September 1, "
                  "2008, the group was named The Legacy on December 1, 2008, and it ended at "
                  "WrestleMania XXVI on March 28, 2010."),
        dict(q="Were Manu and Sim Snuka in The Legacy?",
             a="Yes, briefly. Manu debuted with the group at Unforgiven on September 7, 2008 and "
               "was thrown out on December 29 after losing Orton's test match to Matt Hardy. Sim "
               "Snuka joined that night and was removed on January 5, 2009 after a loss to "
               "Cryme Tyme. DiBiase attacked both of them on his return on January 12, 2009.",
             q_ld="Were Manu and Sim Snuka in The Legacy?",
             a_ld="Yes. Manu was a member from September 7 to December 29, 2008, and Sim Snuka from "
                  "December 29, 2008 to January 5, 2009. Ted DiBiase attacked both on his return on "
                  "January 12, 2009."),
        dict(q="What championships did The Legacy win?",
             a="Five reigns. Rhodes and DiBiase held the <b>World Tag Team Championship</b> twice in "
               "2008. Orton held the <b>WWE Championship</b> three times in 2009, starting at "
               "Backlash on April 26.",
             q_ld="What championships did The Legacy win?",
             a_ld="Cody Rhodes and Ted DiBiase held the World Tag Team Championship twice in 2008, "
                  "and Randy Orton held the WWE Championship three times in 2009."),
        dict(q="How did Randy Orton win the WWE Championship at Backlash 2009?",
             a="The Legacy beat Triple H, Batista and Shane McMahon in a six-man match on <b>April "
               "26, 2009</b>. The stipulation said Orton would win the title if his team won.",
             q_ld="How did Randy Orton win the WWE Championship at Backlash 2009?",
             a_ld="The Legacy beat Triple H, Batista and Shane McMahon at Backlash on April 26, "
                  "2009, and the stipulation gave Orton the WWE Championship."),
        dict(q="Why did The Legacy feud with D-Generation X?",
             a="Orton's feud with Triple H spilled over to his partners. Rhodes and DiBiase met "
               "Triple H and Shawn Michaels at SummerSlam, Breaking Point and Hell in a Cell 2009, "
               "and DX won two of the three.",
             q_ld="Why did The Legacy feud with D-Generation X?",
             a_ld="Rhodes and DiBiase faced Triple H and Shawn Michaels at SummerSlam, Breaking "
                  "Point and Hell in a Cell 2009 as part of Orton's feud with Triple H. DX won two "
                  "of the three."),
        dict(q="How did The Legacy break up?",
             a="At Elimination Chamber on <b>February 21, 2010</b> DiBiase hit Orton with a pipe. "
               "Orton turned on both men the next night. At WrestleMania XXVI he pinned DiBiase in "
               "a triple threat, and Rhodes and DiBiase attacked each other.",
             q_ld="How did The Legacy break up?",
             a_ld="DiBiase hit Orton with a pipe at Elimination Chamber 2010, Orton turned on the "
                  "group the next night, and he won a triple threat over Rhodes and DiBiase at "
                  "WrestleMania XXVI on March 28, 2010."),
        dict(q="Did Cody Rhodes and Ted DiBiase ever team again?",
             a="Yes, on SmackDown from May 20, 2011. Rhodes attacked DiBiase that August, and Rhodes "
               "beat him for the Intercontinental Championship at Night of Champions on September "
               "18, 2011.",
             q_ld="Did Cody Rhodes and Ted DiBiase ever team again?",
             a_ld="Rhodes and DiBiase reunited on SmackDown on May 20, 2011 until Rhodes attacked "
                  "DiBiase in August 2011."),
        dict(q="Has The Legacy reunited?",
             a="Not as a group, as of November 30, 2026. Orton and Rhodes feuded through 2026, ending "
               "with Rhodes' Last Man Standing win at Crown Jewel on November 7. DiBiase is retired "
               "and was not part of that story.",
             q_ld="Has The Legacy reunited?",
             a_ld="No reunion of The Legacy was found as of November 30, 2026. Orton and Rhodes "
                  "feuded in 2026, and DiBiase is retired."),
    ],

    sources_lead="Every date on this page traces to one of these.",
    sources_note=("Wikipedia flags its own member table as inconsistent with its narrative in "
                  "places, including DiBiase's November 2008 date. The data file notes each case."),
    sources=[
        dict(k="Wikipedia", v="The Legacy (professional wrestling)",
             href="https://en.wikipedia.org/wiki/The_Legacy_(professional_wrestling)"),
        dict(k="Wikipedia", v="Ted DiBiase Jr.",
             href="https://en.wikipedia.org/wiki/Ted_DiBiase_Jr."),
        dict(k="WWE.com", v="Night of Champions 2008, World Tag Team title match",
             href="https://www.wwe.com/shows/nightofchampions/2008/matches/7284636"),
        dict(k="WWE.com", v="Batista def. Orton, steel cage, Extreme Rules 2009",
             href="https://www.wwe.com/shows/extremerules/history/2009/matches/10253106"),
        dict(k="WWE.com", v="Fatal 4-Way for the vacant WWE Championship, Raw, June 15, 2009",
             href="https://www.wwe.com/amp/videos/randy-orton-vs-triple-h-vs-big-show-vs-john-cena-fatal-4-way-for-the-vacant-wwe-championship-raw-june-15-2009"),
        dict(k="Wikipedia", v="WrestleMania 25",
             href="https://en.wikipedia.org/wiki/WrestleMania_25"),
        dict(k="Wikipedia", v="Jimmy Snuka (family)",
             href="https://en.wikipedia.org/wiki/Jimmy_Snuka"),
        dict(k="Wikipedia", v="Afa Anoa'i Jr.",
             href="https://en.wikipedia.org/wiki/Afa_Anoa%CA%BBi_Jr."),
        dict(k="Online World of Wrestling", v="Ted DiBiase Jr. PPV results",
             href="https://onlineworldofwrestling.com/?p=38374"),
    ],

    explore=[
        dict(href="/wrestlers/randy-orton/", name="Randy Orton"),
        dict(href="/wrestlers/cody-rhodes/", name="Cody Rhodes"),
        dict(href="/wrestlers/ted-dibiase-jr/", name="Ted DiBiase Jr."),
        dict(href="/wrestlers/ted-dibiase/", name="Ted DiBiase"),
        dict(href="/wrestlers/dusty-rhodes/", name="Dusty Rhodes"),
        dict(href="/factions/evolution/", name="Evolution"),
        dict(href="/factions/d-generation-x/", name="D-Generation X"),
        dict(href="/titles/undisputed-wwe-championship/", name="WWE Championship"),
        dict(href="/factions/", name="All factions"),
    ],

    hub_era="WWE &middot; 2008&ndash;2010",
    hub_members="Randy Orton, Cody Rhodes, Ted DiBiase, Manu, Sim Snuka",
    hub_desc=("Two sons of famous fathers won the tag titles, Randy Orton took them in, and the "
              "group ended in a three-way at WrestleMania XXVI."),
)
