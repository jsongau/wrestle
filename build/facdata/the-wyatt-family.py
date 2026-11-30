# -*- coding: utf-8 -*-
"""The Wyatt Family (WWE, 2012-2017).

Built from data/the-wyatt-family.md. Sourcing notes:

  * Founded November 7, 2012 in NXT; officially disbanded May 9, 2017 per
    Wikipedia. Orton burning the compound on February 28, 2017 is the on-screen
    end most fans remember; both dates are on the page.
  * Member exit dates conflict inside the source (Bryan: Jan 13 vs Jan 15,
    2014; Harper: January vs February 1, 2017; Orton: Feb 28 vs Mar 1, 2017).
    The page uses the on-screen date and says so where it matters.
  * Deaths are stated plainly: Brodie Lee (Luke Harper) on December 26, 2020
    and Bray Wyatt on August 24, 2023. Harper's cause is given only as his
    wife's public statement. Wyatt's cause was never officially announced, so
    the page does not state one (site legends rule).
  * The Wyatt Sicks (2024-2026) get one related paragraph, not a merge.
  * The member card for Luke Harper links /wrestlers/brodie-lee/, his later
    and better-known AEW name.
"""

DATA = dict(
    slug="the-wyatt-family",
    name="The Wyatt Family",
    alternate_names=["Wyatt Family", "The Wyatts"],
    promotion_full="WWE",
    brand="WWE &middot; 2012&ndash;2017",
    h1_a="The Wyatt",
    h1_b="Family",
    founded_iso="2012-11-07",
    dissolved_iso="2017-05-09",
    founding_location="WWE NXT",

    title="The Wyatt Family: Bray Wyatt's WWE faction, 2012-2017 | Wrestle Lore",
    meta_desc=("The Wyatt Family: Bray Wyatt, Luke Harper, Erick Rowan, Braun Strowman, Daniel "
               "Bryan and Randy Orton. Every member, the full timeline from NXT to the burned "
               "compound, three championships, and what happened after."),
    og_title="The Wyatt Family (WWE, 2012-2017)",
    og_desc=("A swamp preacher and his two sons walked out of NXT in 2013 and spent four years "
             "recruiting, losing and burning down their own house."),
    tw_desc=("Wyatt, Harper, Rowan, Strowman, Bryan, Orton. Three titles, a children's choir, "
             "and a compound set on fire."),
    ld_page_name="The Wyatt Family: members, timeline and championships",
    ld_description=("Professional wrestling stable in WWE led by Bray Wyatt, founded in NXT on "
                    "November 7, 2012 with Luke Harper and Erick Rowan, later including Daniel "
                    "Bryan, Braun Strowman and Randy Orton, and officially disbanded on May 9, "
                    "2017."),
    ld_knows=["Professional wrestling", "WWE", "WWE NXT", "Bray Wyatt",
              "NXT Tag Team Championship", "SmackDown Tag Team Championship"],

    chips=[
        dict(html="<b>WWE</b> &middot; NXT, Raw, SmackDown", gold=False),
        dict(html="<b>Nov&nbsp;7, 2012</b> &ndash; <b>May&nbsp;9, 2017</b>", gold=True),
        dict(html="<b>6</b> members", gold=False),
        dict(html="<b>3</b> championships", gold=False),
    ],
    lede=("Bray Wyatt built a backwoods cult in NXT with two men he called his sons, Luke Harper "
          "and Erick Rowan. For four years it took in recruits and lost them: Daniel Bryan for "
          "two weeks, Braun Strowman for a year, and Randy Orton, who joined to burn it down."),

    tape=[
        dict(label="Promotion", value="WWE (NXT, Raw, SmackDown)"),
        dict(label="Active", value="Nov 7, 2012 &ndash; May 9, 2017",
             sub="Founded in NXT. Compound burned February 28, 2017. Officially disbanded May 9."),
        dict(label="Leader", value='<a href="/wrestlers/bray-wyatt/">Bray Wyatt</a>'),
        dict(label="Members", value="6",
             sub="Harper and Rowan were there from the start. Bryan, Strowman and Orton came and went."),
        dict(label="Titles", value="3",
             sub="NXT Tag Team, SmackDown Tag Team, and Wyatt's WWE Championship."),
        dict(label="Main roster debut", value="Jul 8, 2013",
             sub="Raw, attacking Kane."),
        dict(label="Award", value="Best Gimmick 2013",
             sub="Wrestling Observer Newsletter, shared by Wyatt, Harper and Rowan."),
        dict(label="Members who have died", value="2",
             sub="Luke Harper (Brodie Lee), December 26, 2020. Bray Wyatt, August 24, 2023."),
    ],

    overview_lead="A cult on a wrestling show, and it lasted four and a half years.",
    stats=[("6", "members"), ("3", "championships"), ("4.5", "years"),
           ("7", "Rumble eliminations in 2016"), ("1", "compound burned")],
    overview=[
        "The Wyatt Family was the WWE faction led by <b>Bray Wyatt</b>, a backwoods preacher "
        "character, with <b>Luke Harper</b> and <b>Erick Rowan</b> as his &ldquo;sons.&rdquo; It "
        "was founded in NXT on <b>November 7, 2012</b> and reached Raw on <b>July 8, 2013</b> by "
        "attacking Kane. <b>Daniel Bryan</b>, <b>Braun Strowman</b> and <b>Randy Orton</b> each "
        "joined later. WWE disbanded it officially on <b>May 9, 2017</b>.",

        "Harper and Rowan won the NXT Tag Team Championship in May 2013 before the group went to "
        "the main roster. There the formula was a feud with a top name. Wyatt beat Kane in a Ring "
        "of Fire match at SummerSlam 2013. Bryan joined on December 30, 2013 and turned on them two "
        "weeks later. The Wyatts beat The Shield at Elimination Chamber 2014. Wyatt lost to John "
        '<a href="/wrestlers/john-cena/">Cena</a> at WrestleMania XXX, led a children\'s choir to '
        "the ring, then beat Cena in a steel cage.",

        "In September 2014 Wyatt &ldquo;set free&rdquo; Harper and Rowan, and they ended up on "
        "opposite teams at Survivor Series. They reunited in 2015 and added Strowman on August 24. "
        "That version attacked The Undertaker, lost to the Brothers of Destruction, and threw seven "
        "men out of the 2016 Royal Rumble, Brock Lesnar among them. The 2016 draft sent Strowman "
        "to Raw.",

        "The last recruit was the one who ended it. Randy Orton joined on October 25, 2016, won the "
        "SmackDown Tag Team Championship with Wyatt at TLC, and watched Wyatt win the WWE "
        "Championship at Elimination Chamber 2017. Sixteen days later, on <b>February 28, 2017</b>, "
        "Orton set the Wyatt compound on fire. He took the title from Wyatt at WrestleMania 33. "
        "Harper died on December 26, 2020, and Wyatt died on August 24, 2023.",
    ],

    members_lead="Two sons from the start, and three men who came and went.",
    members_note=("Exit dates for Bryan, Harper and Orton differ by a day or a few weeks between "
                  "the source's text and its table. The cards use the on-screen dates."),
    members=[
        dict(name="Bray Wyatt", slug="bray-wyatt", ld_role="Leader",
             dates="Nov 7, 2012 &ndash; May 9, 2017",
             start_iso="2012-11-07", end_iso="2017-05-09",
             role="Leader &middot; WWE Champion",
             sameAs=["https://en.wikipedia.org/wiki/Bray_Wyatt"],
             note=("Windham Rotunda, formerly Husky Harris. Led the group from NXT to SmackDown, "
                   "won the SmackDown Tag Team Championship with Orton and the WWE Championship "
                   "at Elimination Chamber 2017. Died August 24, 2023, at 36.")),
        dict(name="Luke Harper", slug="brodie-lee", ld_role="Founding member",
             dates="Nov 7, 2012 &ndash; Jan 2017",
             start_iso="2012-11-07",
             role="Founder &middot; NXT and SmackDown Tag Team Champion",
             sameAs=["https://en.wikipedia.org/wiki/Brodie_Lee"],
             note=("Jonathan Huber, known later in AEW as Brodie Lee. NXT Tag Team Champion with "
                   "Rowan in 2013 and a Freebird co-holder of the SmackDown tag titles in 2016. "
                   "Split from the group in 2014 and again in early 2017. Died December 26, "
                   "2020, at 41.")),
        dict(name="Erick Rowan", slug="erick-rowan", ld_role="Founding member",
             dates="Nov 7, 2012 &ndash; May 9, 2017",
             start_iso="2012-11-07", end_iso="2017-05-09",
             role="Founder &middot; NXT Tag Team Champion",
             sameAs=["https://en.wikipedia.org/wiki/Erick_Rowan"],
             note=("Joseph Ruud, introduced as Wyatt's second son. NXT Tag Team Champion with Harper. On "
                   "Team Cena at Survivor Series 2014 after the split. Lost to The Rock in six "
                   "seconds at WrestleMania 32. Still with Wyatt in sheep mask in April 2017.")),
        dict(name="Daniel Bryan", slug="daniel-bryan", ld_role="Member",
             dates="Dec 30, 2013 &ndash; Jan 2014",
             start_iso="2013-12-30", end_iso="2014-01-15",
             role="Member &middot; two weeks",
             sameAs=["https://en.wikipedia.org/wiki/Bryan_Danielson"],
             note=("Joined on the December 30, 2013 Raw after losing a handicap match to the "
                   "group at TLC. Turned on them two weeks later. Lost to Wyatt at the 2014 Royal "
                   "Rumble.")),
        dict(name="Braun Strowman", slug="braun-strowman", ld_role="Member",
             dates="Aug 24, 2015 &ndash; Jul 19, 2016",
             start_iso="2015-08-24", end_iso="2016-07-19",
             role="Member &middot; 2015&ndash;2016",
             sameAs=["https://en.wikipedia.org/wiki/Braun_Strowman"],
             note=("Debuted with the group on Raw the night after SummerSlam 2015. Part of the "
                   "seven eliminations at the 2016 Royal Rumble. The 2016 draft sent him to Raw "
                   "and the rest to SmackDown.")),
        dict(name="Randy Orton", slug="randy-orton", ld_role="Member",
             dates="Oct 25, 2016 &ndash; Feb 28, 2017",
             start_iso="2016-10-25", end_iso="2017-02-28",
             role="Member &middot; SmackDown Tag Team Champion",
             sameAs=["https://en.wikipedia.org/wiki/Randy_Orton"],
             note=("Joined in October 2016, won the SmackDown tag titles with Wyatt at TLC, and "
                   "won the 2017 Royal Rumble. Burned the Wyatt compound on February 28, 2017 and "
                   "beat Wyatt for the WWE Championship at WrestleMania 33.")),
    ],

    timeline_lead="From an NXT debut to a fire on SmackDown.",
    timeline=[
        dict(when="Nov 7, 2012", title="Founded in NXT",
             desc="Bray Wyatt introduces Luke Harper and Erick Rowan as his sons."),
        dict(when="May 8, 2013", title="NXT Tag Team Champions",
             desc="Harper and Rowan beat Adrian Neville and Bo Dallas for the titles on an episode "
                  "taped May 2. They lose them to Neville and Corey Graves on July 17."),
        dict(when="Jul 8, 2013", title="Raw debut",
             desc="The Wyatt Family arrive on the main roster by attacking Kane."),
        dict(when="Aug 18, 2013", title="SummerSlam",
             desc="Wyatt beats Kane in a Ring of Fire match."),
        dict(when="Dec 30, 2013", title="Bryan joins",
             desc="Daniel Bryan, beaten by all three at TLC on December 15, joins the group. Two "
                  "weeks later he turns on them."),
        dict(when="Jan 26, 2014", title="Royal Rumble",
             desc="Wyatt beats Bryan."),
        dict(when="Feb 23, 2014", title="Elimination Chamber",
             desc="The Wyatt Family beat The Shield in a six-man tag. They win the rematch on Raw "
                  "on March 3."),
        dict(when="Apr 6, 2014", title="WrestleMania XXX",
             desc="John Cena beats Wyatt. On April 28 Wyatt leads a children's choir to the ring "
                  "on Raw."),
        dict(when="May 4, 2014", title="Extreme Rules",
             desc="Wyatt beats Cena in a steel cage. Cena wins the Last Man Standing rematch at "
                  "Payback on June 1, named PWI Match of the Year."),
        dict(when="Sep 29, 2014", title="Set free",
             desc="Vignettes promise to set Harper and Rowan free. At Survivor Series on November "
                  "23 Rowan is on Team Cena and Harper on Team Authority."),
        dict(when="Mar 29, 2015", title="WrestleMania 31",
             desc="The Undertaker beats Wyatt."),
        dict(when="May 11, 2015", title="Reunion",
             desc="Harper and Rowan reunite. On July 19 Harper helps Wyatt beat Roman Reigns at "
                  "Battleground."),
        dict(when="Aug 24, 2015", title="Strowman arrives",
             desc="Braun Strowman debuts with the group on Raw, the night after Wyatt and Harper "
                  "lose to Reigns and Dean Ambrose at SummerSlam."),
        dict(when="Nov 22, 2015", title="Survivor Series",
             desc="After attacking The Undertaker at Hell in a Cell, Wyatt and Harper lose to the "
                  "Brothers of Destruction."),
        dict(when="Jan 24, 2016", title="Royal Rumble",
             desc="The group eliminates seven men, including Brock Lesnar."),
        dict(when="Apr 3, 2016", title="WrestleMania 32",
             desc="The Rock beats Rowan in six seconds. Ten days later Wyatt is injured in Italy."),
        dict(when="Jul 19, 2016", title="The draft",
             desc="Wyatt and Rowan go to SmackDown, Strowman to Raw. On July 24 the group beats "
                  "The New Day at Battleground."),
        dict(when="Oct 25, 2016", title="Orton joins",
             desc="Randy Orton aligns with Wyatt. Harper had returned at No Mercy on October 9."),
        dict(when="Dec 4, 2016", title="SmackDown Tag Team Champions",
             desc="Wyatt and Orton beat Heath Slater and Rhyno at TLC, with Harper recognized "
                  "under the Freebird Rule. American Alpha win the titles on December 27."),
        dict(when="Jan 29, 2017", title="Royal Rumble",
             desc="Orton wins the Rumble. Harper attacks Orton and Wyatt along the way and leaves "
                  "the group."),
        dict(when="Feb 12, 2017", title="WWE Champion",
             desc="Wyatt wins the WWE Championship at Elimination Chamber."),
        dict(when="Feb 28, 2017", title="The compound burns",
             desc="Orton sets fire to the Wyatt compound on SmackDown."),
        dict(when="Apr 2, 2017", title="WrestleMania 33",
             desc="Orton beats Wyatt for the WWE Championship. Rowan returns in a new sheep mask "
                  "on April 4 to help Wyatt."),
        dict(when="May 9, 2017", title="Officially disbanded",
             desc="Commentary calls Harper and Rowan former members of the group."),
    ],

    titles_lead="Three championships, one in NXT and two on SmackDown.",
    titles_note=("Day counts are computed from the dates shown. The WWE Championship is counted "
                 "because the source lists it among the group's titles; Orton burned the "
                 "compound 16 days into the reign."),
    titles=[
        dict(ic="&#9819;", name="NXT Tag Team Championship",
             sub="<b>Luke Harper &amp; Erick Rowan</b> &middot; beat Adrian Neville and Bo Dallas, "
                 "aired May 8, 2013 (taped May 2). Lost to Neville and Corey Graves, aired July "
                 "17, 2013.",
             count="70", unit="days"),
        dict(ic="&#9819;", name="SmackDown Tag Team Championship",
             sub="<b>Bray Wyatt &amp; Randy Orton</b>, with Luke Harper under the Freebird Rule "
                 "&middot; won at TLC, December 4, 2016, from Heath Slater and Rhyno. Lost to "
                 "American Alpha in a four-way elimination match, December 27, 2016.",
             count="23", unit="days"),
        dict(ic="&#9733;", name="WWE Championship",
             sub="<b>Bray Wyatt</b> &middot; won at Elimination Chamber, February 12, 2017. Lost "
                 "to Randy Orton at WrestleMania 33, April 2, 2017.",
             count="49", unit="days"),
    ],

    moments_lead="Six nights that carry the story.",
    moments=[
        dict(year="2013", kind="Raw", title="The Raw debut",
             desc="<b>July 8, 2013</b>. After weeks of vignettes, the group's first act on the "
                  "main roster is an attack on Kane. Wyatt beats him in a Ring of Fire match at "
                  "SummerSlam."),
        dict(year="2014", kind="Elimination Chamber", title="The Wyatts beat The Shield",
             desc="<b>February 23, 2014</b>. The two dominant young groups of the era meet in a "
                  "six-man tag, and the Wyatts win. They win the rematch on Raw too."),
        dict(year="2014", kind="Raw", title="The children's choir",
             desc="<b>April 28, 2014</b>. In the middle of the Cena feud, Wyatt leads a children's "
                  "choir to the ring. Six days later he beats Cena in a steel cage at Extreme "
                  "Rules."),
        dict(year="2016", kind="Royal Rumble", title="Seven eliminations",
             desc="<b>January 24, 2016</b>. Wyatt, Harper, Rowan and Strowman clear the ring of "
                  "seven men, Brock Lesnar included."),
        dict(year="2017", kind="Elimination Chamber", title="Wyatt wins the WWE Championship",
             desc="<b>February 12, 2017</b>. The group's leader wins a world title, with Orton "
                  "still beside him."),
        dict(year="2017", kind="SmackDown", title="The compound burns",
             desc="<b>February 28, 2017</b>. Orton sets fire to the Wyatt compound. The group is "
                  "finished on screen; WWE makes it official on May 9."),
    ],

    legacy_lead="Two members are gone. The characters they built are still being borrowed.",
    legacy=[
        "The Wyatt Family won the Wrestling Observer's Best Gimmick award for 2013 and produced "
        "three world champions: Wyatt, Strowman and Orton, who already had several. Its leader "
        "went on to The Fiend and two Universal Championship reigns. Its two original sons went "
        "on to a SmackDown tag title as The Bludgeon Brothers in 2018.",

        "Two of the six members have died. <b>Luke Harper</b>, by then wrestling as Brodie Lee in "
        "AEW, died on <b>December 26, 2020</b>, at 41. His wife, Amanda, said he died &ldquo;after "
        "a hard fought battle with a non Covid related lung issue.&rdquo; AEW held a Celebration of "
        "Life show on December 30, 2020, and Rowan appeared. <b>Bray Wyatt</b> died at his home in "
        "Brooksville, Florida on <b>August 24, 2023</b>, at 36. No cause was officially announced. "
        "Rowan and Strowman appeared in SmackDown's tribute the next night.",

        "A related group, not a continuation: <b>The Wyatt Sicks</b> debuted on Raw on June 17, "
        "2024, led by Bray's brother Taylor Rotunda as Uncle Howdy, with Rowan among them. Its "
        "characters came from Bray Wyatt's Firefly Fun House. WWE released all of its members on "
        "April 24, 2026. On December 5, 2026, Strowman and Rowan are booked to team on an "
        "independent show in Milwaukee, which the promoter billed as a Wyatt Family reunion.",
    ],
    after=[
        dict(name="Bray Wyatt", era="2017&ndash;2023",
             desc="Became The Fiend and held the Universal Championship twice in 2019 and 2020. "
                  "Released July 31, 2021, returned October 8, 2022. Died August 24, 2023."),
        dict(name="Luke Harper", era="2017&ndash;2020",
             desc="SmackDown Tag Team Champion with Rowan as The Bludgeon Brothers in 2018. As "
                  "Brodie Lee in AEW, The Exalted One of The Dark Order and TNT Champion in 2020. "
                  "Died December 26, 2020."),
        dict(name="Erick Rowan", era="2017&ndash;2026",
             desc="Bludgeon Brothers, then Erick Redbeard after his 2020 release. In The Wyatt "
                  "Sicks from 2024 until April 2026. Debuted in TNA at Bound for Glory on October "
                  "11, 2026."),
        dict(name="Braun Strowman", era="2016&ndash;2026",
             desc="Universal Champion from WrestleMania 36 until The Fiend beat him at SummerSlam "
                  "2020. Released by WWE in 2021 and again in May 2025. Wrestling on the "
                  "independents in 2026."),
        dict(name="Randy Orton", era="2017&ndash;2026",
             desc="Took the WWE Championship from Wyatt at WrestleMania 33. Still with WWE in "
                  "November 2026, injured at Crown Jewel on November 7."),
    ],

    faq_lead="",
    faq=[
        dict(q="Who was in The Wyatt Family?",
             a="<b>Bray Wyatt</b> led it, with <b>Luke Harper</b> and <b>Erick Rowan</b> from the "
               "start in November 2012. <b>Daniel Bryan</b> joined for about two weeks around the "
               "new year of 2014. <b>Braun Strowman</b> was a member from August 2015 to July "
               "2016, and <b>Randy Orton</b> from October 2016 to February 2017.",
             q_ld="Who was in The Wyatt Family?",
             a_ld="The Wyatt Family was led by Bray Wyatt with Luke Harper and Erick Rowan. Daniel "
                  "Bryan joined briefly from December 30, 2013 into January 2014, Braun Strowman "
                  "was a member from August 2015 to July 2016, and Randy Orton from October 2016 "
                  "to February 2017."),
        dict(q="When did The Wyatt Family form and end?",
             a="It formed in NXT on <b>November 7, 2012</b> and reached Raw on July 8, 2013. Orton "
               "burned the Wyatt compound on February 28, 2017, and WWE treated the group as "
               "officially disbanded on <b>May 9, 2017</b>.",
             q_ld="When did The Wyatt Family form and end?",
             a_ld="The Wyatt Family formed in WWE NXT on November 7, 2012 and debuted on Raw on "
                  "July 8, 2013. Randy Orton burned the Wyatt compound on February 28, 2017, and "
                  "the group was officially disbanded on May 9, 2017."),
        dict(q="What championships did The Wyatt Family win?",
             a="Three. Harper and Rowan held the <b>NXT Tag Team Championship</b> from May 8 to "
               "July 17, 2013. Wyatt and Orton, with Harper under the Freebird Rule, held the "
               "<b>SmackDown Tag Team Championship</b> from December 4 to December 27, 2016. Wyatt "
               "won the <b>WWE Championship</b> at Elimination Chamber on February 12, 2017.",
             q_ld="What championships did The Wyatt Family win?",
             a_ld="The Wyatt Family won three championships: the NXT Tag Team Championship (Luke "
                  "Harper and Erick Rowan, 2013), the SmackDown Tag Team Championship (Bray Wyatt "
                  "and Randy Orton with Harper under the Freebird Rule, 2016), and the WWE "
                  "Championship (Bray Wyatt, February 12, 2017)."),
        dict(q="When did Bray Wyatt die?",
             a="Bray Wyatt, Windham Rotunda, died at his home in Brooksville, Florida on <b>August "
               "24, 2023</b>. He was 36. No cause was officially announced by WWE or his family. "
               "SmackDown held a ten-bell salute for him the next night.",
             q_ld="When did Bray Wyatt die?",
             a_ld="Bray Wyatt (Windham Rotunda) died at his home in Brooksville, Florida on August "
                  "24, 2023, at age 36. No cause was officially announced by WWE or his family."),
        dict(q="What happened to Luke Harper?",
             a="Luke Harper, Jonathan Huber, left WWE in December 2019 and wrestled in AEW as "
               "Brodie Lee. He died on <b>December 26, 2020</b>, at the Mayo Clinic in "
               "Jacksonville, Florida, at 41. His wife, Amanda, said he died after &ldquo;a hard "
               "fought battle with a non Covid related lung issue.&rdquo;",
             q_ld="What happened to Luke Harper?",
             a_ld="Luke Harper (Jonathan Huber) left WWE in December 2019 and wrestled in AEW as "
                  "Brodie Lee. He died on December 26, 2020, at the Mayo Clinic in Jacksonville, "
                  "Florida, at age 41. His wife said he died after a battle with a lung issue "
                  "that was not related to COVID-19."),
        dict(q="Why did Randy Orton burn the Wyatt compound?",
             a="Orton joined the group in October 2016 and stayed while Wyatt won the WWE "
               "Championship on February 12, 2017. On the <b>February 28, 2017</b> SmackDown he set "
               "the Wyatt compound on fire, ending the alliance. He beat Wyatt for the title at "
               "WrestleMania 33 on April 2.",
             q_ld="Why did Randy Orton burn the Wyatt compound?",
             a_ld="Randy Orton joined The Wyatt Family in October 2016 and turned on it on the "
                  "February 28, 2017 episode of SmackDown by setting fire to the Wyatt compound. "
                  "He then beat Bray Wyatt for the WWE Championship at WrestleMania 33 on April 2, "
                  "2017."),
        dict(q="Was Daniel Bryan really in The Wyatt Family?",
             a="Yes, briefly. After the group beat him in a three-on-one handicap match at TLC on "
               "December 15, 2013, Bryan joined on the <b>December 30</b> Raw. Two weeks later he "
               "turned on them, and Wyatt beat him at the Royal Rumble on January 26, 2014.",
             q_ld="Was Daniel Bryan in The Wyatt Family?",
             a_ld="Yes. Daniel Bryan joined The Wyatt Family on the December 30, 2013 episode of "
                  "Raw and turned on the group about two weeks later. Bray Wyatt beat him at the "
                  "2014 Royal Rumble."),
        dict(q="When did Braun Strowman join The Wyatt Family?",
             a="On the <b>August 24, 2015</b> Raw, the night after SummerSlam. He stayed until the "
               "2016 WWE Draft on July 19, 2016, which sent him to Raw and Wyatt and Rowan to "
               "SmackDown.",
             q_ld="When did Braun Strowman join The Wyatt Family?",
             a_ld="Braun Strowman debuted as a member of The Wyatt Family on the August 24, 2015 "
                  "episode of Raw. He left when the 2016 WWE Draft on July 19, 2016 sent him to "
                  "Raw."),
        dict(q="Are The Wyatt Sicks the same group as The Wyatt Family?",
             a="No. The Wyatt Sicks debuted on June 17, 2024, led by Bray's brother Taylor Rotunda "
               "as Uncle Howdy, with characters drawn from Bray's Firefly Fun House. Erick Rowan "
               "was the only Wyatt Family member in it. WWE released the group on April 24, 2026.",
             q_ld="Are The Wyatt Sicks the same group as The Wyatt Family?",
             a_ld="No. The Wyatt Sicks were a separate WWE group that debuted on June 17, 2024, led "
                  "by Bray Wyatt's brother Taylor Rotunda as Uncle Howdy. Erick Rowan was the only "
                  "former Wyatt Family member in it. WWE released its members on April 24, 2026."),
    ],

    sources_lead="Every date on this page traces to one of these, or to the member dossiers.",
    sources_note=("Member exit dates for Bryan, Harper and Orton differ slightly within the main "
                  "source. Bray Wyatt's cause of death is not stated because it was never "
                  "officially announced."),
    sources=[
        dict(k="Wikipedia", v="The Wyatt Family",
             href="https://en.wikipedia.org/wiki/The_Wyatt_Family"),
        dict(k="Wikipedia", v="Bray Wyatt",
             href="https://en.wikipedia.org/wiki/Bray_Wyatt"),
        dict(k="Wikipedia", v="Brodie Lee",
             href="https://en.wikipedia.org/wiki/Brodie_Lee"),
        dict(k="Wikipedia", v="The Wyatt Sicks",
             href="https://en.wikipedia.org/wiki/The_Wyatt_Sicks"),
        dict(k="ESPN", v="Brodie Lee dies at 41",
             href="https://www.espn.com/wwe/story/_/id/30602723"),
        dict(k="TV Insider", v="Bray Wyatt dead at 36",
             href="https://www.tvinsider.com/1103316/wwe-bray-wyatt-windham-rotunda-dead-36"),
        dict(k="WWE.com", v="The Shield vs The Wyatt Family, Elimination Chamber 2014",
             href="https://www.wwe.com/shows/eliminationchamber/2014/the-shield-vs-the-wyatt-family"),
        dict(k="WWE.com", v="Randy Orton vs Bray Wyatt, WrestleMania 33",
             href="https://www.wwe.com/shows/wrestlemania/33/bray-wyatt-vs-randy-orton-results"),
    ],

    explore=[
        dict(href="/wrestlers/bray-wyatt/", kicker="Dossier", name="Bray Wyatt",
             desc="The leader's full record."),
        dict(href="/wrestlers/brodie-lee/", kicker="Dossier", name="Brodie Lee (Luke Harper)",
             desc="From the first son to The Exalted One."),
        dict(href="/wrestlers/erick-rowan/", kicker="Dossier", name="Erick Rowan",
             desc="The founding member still wrestling."),
        dict(href="/wrestlers/braun-strowman/", kicker="Dossier", name="Braun Strowman",
             desc="The 2015 recruit who became Universal Champion."),
        dict(href="/wrestlers/randy-orton/", kicker="Dossier", name="Randy Orton",
             desc="The recruit who burned it down."),
        dict(href="/factions/the-shield/", kicker="Faction", name="The Shield",
             desc="Lost to the Wyatts at Elimination Chamber 2014."),
        dict(href="/factions/the-new-nexus/", kicker="Faction", name="The New Nexus",
             desc="Where Wyatt wrestled as Husky Harris in 2011."),
        dict(href="/tag-teams/the-usos/", kicker="Tag team", name="The Usos",
             desc="Beat Harper and Rowan twice in 2014."),
        dict(href="/tag-teams/the-new-day/", kicker="Tag team", name="The New Day",
             desc="The 2016 feud."),
        dict(href="/factions/", kicker="Index", name="All factions",
             desc="Every stable filed on Wrestle Lore."),
    ],

    hub_era="WWE &middot; 2012&ndash;2017",
    hub_members="Bray Wyatt, Luke Harper, Erick Rowan, Braun Strowman, Daniel Bryan, Randy Orton",
    hub_desc=("Bray Wyatt's backwoods cult took in Harper, Rowan, Bryan, Strowman and Orton, won "
              "three titles, and ended when Orton set the compound on fire."),
)
