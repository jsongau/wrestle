# -*- coding: utf-8 -*-
"""The Hurt Business (WWE Raw, 2020-2022).

Sourcing notes (full sourced file: data/the-hurt-business.md):

  * The Wikipedia article on The Hurt Business was blocked during research.
    WWE-era facts come from the background section and member table of
    Wikipedia's The Hurt Syndicate article, plus the members' site dossiers.
  * founded_iso is May 11, 2020, when MVP aligned with Bobby Lashley (the
    Syndicate article's member table). Lashley's own article dates the group to
    June 22, 2020; the name came on July 20, 2020 with Shelton Benjamin. All
    three dates are on the page.
  * dissolved_iso is January 10, 2022, the date the Syndicate article gives for
    the stable dissolving. Benjamin and Alexander kept teaming until August 8,
    2022, and the page says so.
  * The AEW Hurt Syndicate (MVP, Lashley, Benjamin) is covered as the group's
    continuation in Legacy and the FAQ, not as WWE members. Its one title is in
    the titles note, not the WWE reign list.
  * Cedric Alexander's page is being built in parallel; link_for stats the disk,
    so his card stays plain until /wrestlers/cedric-alexander/ lands.
"""

DATA = dict(
    slug="the-hurt-business",
    name="The Hurt Business",
    alternate_names=["Hurt Business", "The Hurt Syndicate (AEW continuation)"],
    promotion_full="World Wrestling Entertainment",
    brand="WWE &middot; 2020&ndash;2022",
    h1_a="The Hurt",
    h1_b="Business",
    founded_iso="2020-05-11",
    dissolved_iso="2022-01-10",
    founding_location="WWE Raw",

    title="The Hurt Business: MVP, Lashley, Benjamin, Alexander, 2020-2022 | Wrestle Lore",
    meta_desc=("The Hurt Business, MVP's WWE Raw stable with Bobby Lashley, Shelton Benjamin and "
               "Cedric Alexander. Every title it won, Lashley's WWE Championship, the 2021 split and "
               "reunion, the 2022 end, and the AEW Hurt Syndicate as of November 2026."),
    og_title="The Hurt Business (WWE, 2020-2022)",
    og_desc=("MVP promised Bobby Lashley a WWE Championship in May 2020 and delivered it ten months "
             "later. Along the way he built a four-man stable that won something every few months."),
    tw_desc=("MVP, Lashley, Benjamin, Alexander. Seven title reigns in WWE, then a second life in AEW "
             "as The Hurt Syndicate."),
    ld_page_name="The Hurt Business: members, timeline and championships",
    ld_description=("Professional wrestling stable on WWE Raw, active from May 11, 2020 to January "
                    "10, 2022, managed by MVP with Bobby Lashley, Shelton Benjamin and Cedric "
                    "Alexander. MVP, Lashley and Benjamin later re-formed it in AEW as The Hurt "
                    "Syndicate."),
    ld_knows=["Professional wrestling", "WWE Raw", "WWE Championship",
              "WWE United States Championship", "WWE Raw Tag Team Championship",
              "The Hurt Syndicate", "All Elite Wrestling"],

    chips=[
        dict(html="<b>WWE</b> &middot; Raw", gold=False),
        dict(html="<b>May&nbsp;11, 2020</b> &ndash; <b>Jan&nbsp;10, 2022</b>", gold=True),
        dict(html="<b>4</b> members", gold=False),
        dict(html="<b>7</b> title reigns", gold=False),
    ],
    lede=("MVP told Bobby Lashley he would make him WWE Champion. Ten months and two new members "
          "later, he did. The group came apart in 2022, and three of the four rebuilt it in AEW."),

    tape=[
        dict(label="Promotion", value="WWE (Raw)"),
        dict(label="Active", value="May 11, 2020 &ndash; Jan 10, 2022",
             sub="MVP aligned with Lashley on May 11. Named The Hurt Business on July 20, 2020."),
        dict(label="Manager", value='<a href="/wrestlers/mvp/">MVP</a>',
             sub="Founder. Promised Lashley a WWE Championship reign."),
        dict(label="Champion", value='<a href="/wrestlers/bobby-lashley/">Bobby Lashley</a>',
             sub="United States Champion in 2020, WWE Champion in 2021."),
        dict(label="Tag team", value=('<a href="/wrestlers/shelton-benjamin/">Shelton Benjamin</a> '
                                      'and Cedric Alexander'),
             sub="Raw Tag Team Champions for 85 days."),
        dict(label="Title reigns", value="7",
             sub="WWE, US, Raw Tag Team, and four 24/7 reigns."),
        dict(label="Split", value="Mar 29, 2021",
             sub="Lashley threw out Benjamin and Alexander. They came back on September 27."),
        dict(label="Today", value="The Hurt Syndicate",
             sub="MVP, Lashley and Benjamin in AEW since October 2024."),
    ],

    overview_lead="One promise, four men, and a title for almost every member.",
    stats=[("20", "months active"), ("4", "members"), ("7", "title reigns"),
           ("196", "days WWE Champion"), ("85", "days tag champions")],
    overview=[
        "The Hurt Business was a WWE Raw stable that ran from <b>May 11, 2020</b> to <b>January 10, "
        "2022</b>. <b>MVP</b> founded and managed it. <b>Bobby Lashley</b> was its champion, and "
        "<b>Shelton Benjamin</b> and <b>Cedric Alexander</b> were its tag team. Between them they "
        "held the WWE Championship, the United States Championship, the Raw Tag Team Championship "
        "and the 24/7 title.",

        "It started on the May 11, 2020 Raw, when MVP aligned with Lashley and promised to manage "
        "him to a WWE Championship. On June 22 Lashley attacked US Champion Apollo Crews after Crews "
        "turned down MVP's offer to join. On July 20 MVP and Lashley helped Benjamin win the 24/7 "
        "title from R-Truth, he joined, and the group was named The Hurt Business. Lashley beat "
        "Crews for the US title at Payback on August 30. Alexander turned heel and joined on "
        "September 7.",

        "Alexander and Benjamin beat The New Day for the Raw Tag Team Championship at TLC on "
        "December 20, 2020. On <b>March 1, 2021</b> Lashley beat The Miz in a lumberjack match for "
        "the WWE Championship, the title MVP had promised him. Two weeks later the tag team lost "
        "their belts back to The New Day, and on March 29 Lashley threw both of them out. MVP stayed "
        "at his side through a 196-day reign that ended with Big E's Money in the Bank cash-in on "
        "September 13.",

        "Benjamin and Alexander came back on September 27, 2021, helping Lashley against The New "
        "Day. The second run was short. The stable dissolved on January 10, 2022. In April MVP "
        "turned on Lashley and brought in Omos, and at Hell in a Cell in June Lashley made MVP tap "
        "to the Hurt Lock. Alexander beat Benjamin at a Main Event taping on August 8, 2022, and the "
        "last piece was gone.",
    ],

    members_lead="Four men. MVP and Lashley were the only two there for every day of it.",
    members_note=("Dates follow the member table in Wikipedia's The Hurt Syndicate article. MJF was "
                  "a member of the AEW Hurt Syndicate from May to August 2025 and is not counted "
                  "here."),
    members=[
        dict(name="MVP", slug="mvp", ld_role="Founder and manager",
             dates="May 11, 2020 &ndash; Jan 2022",
             start_iso="2020-05-11", end_iso="2022-01-10",
             role="Founder &middot; manager",
             note=("Montel Vontavious Porter, back in WWE from 2020 and also a backstage producer. "
                   "Promised Lashley the WWE Championship and got it for him. Turned on Lashley in "
                   "April 2022 and lost to him at Hell in a Cell.")),
        dict(name="Bobby Lashley", slug="bobby-lashley", ld_role="Founding member",
             dates="May 11, 2020 &ndash; Jan 2022",
             start_iso="2020-05-11", end_iso="2022-01-10",
             role="Founding member &middot; WWE and US Champion",
             note=("Won the United States Championship at Payback 2020 and the WWE Championship on "
                   "March 1, 2021. Threw out Benjamin and Alexander in March 2021. Re-formed the "
                   "group with MVP and Benjamin in AEW in October 2024.")),
        dict(name="Shelton Benjamin", slug="shelton-benjamin", ld_role="Member",
             dates="Jul 20, 2020 &ndash; Mar 29, 2021; Sep 27, 2021 &ndash; Jan 2022",
             start_iso="2020-07-20", end_iso="2022-01-10",
             role="Member &middot; Raw Tag and 24/7 Champion",
             note=("Joined by winning the 24/7 title from R-Truth, the night the group got its name. "
                   "Won the 24/7 title three times and the Raw Tag Team Championship with "
                   "Alexander. Part of the AEW Hurt Syndicate since October 2024.")),
        dict(name="Cedric Alexander", slug="cedric-alexander", ld_role="Member",
             dates="Sep 7, 2020 &ndash; Mar 29, 2021; Sep 27, 2021 &ndash; Jan 2022",
             start_iso="2020-09-07", end_iso="2022-01-10",
             role="Member &middot; Raw Tag and 24/7 Champion",
             note=("Turned heel to join. Raw Tag Team Champion with Benjamin and a one-night 24/7 "
                   "Champion in November 2021. Beat Benjamin on August 8, 2022 to end the team. "
                   "Turned down AEW and signed with TNA in 2025.")),
    ],

    timeline_lead="Twenty months on Raw, then a second act in another company.",
    timeline=[
        dict(when="May 11, 2020", title="The promise",
             desc="MVP aligns with Bobby Lashley on Raw and promises to manage him to the WWE "
                  "Championship."),
        dict(when="Jun 14, 2020", title="Backlash",
             desc="Lashley loses a WWE Championship match to Drew McIntyre."),
        dict(when="Jun 22, 2020", title="Apollo Crews says no",
             desc="Crews turns down MVP's offer to join. Lashley attacks him."),
        dict(when="Jul 20, 2020", title="Benjamin joins",
             desc="MVP and Lashley help Shelton Benjamin win the 24/7 title from R-Truth. The group "
                  "is named The Hurt Business."),
        dict(when="Aug 30, 2020", title="Payback",
             desc="Lashley beats Apollo Crews for the United States Championship."),
        dict(when="Sep 7, 2020", title="Alexander joins",
             desc="Cedric Alexander turns heel and becomes the fourth member."),
        dict(when="Dec 20, 2020", title="TLC",
             desc="Alexander and Benjamin beat The New Day for the Raw Tag Team Championship."),
        dict(when="Feb 21, 2021", title="Elimination Chamber",
             desc="Lashley loses the US title in a triple threat won by Riddle."),
        dict(when="Mar 1, 2021", title="WWE Champion",
             desc="Lashley beats The Miz in a lumberjack match on Raw and wins the WWE "
                  "Championship with the Hurt Lock."),
        dict(when="Mar 15, 2021", title="Tag titles lost",
             desc="The New Day takes the Raw Tag Team Championship back after 85 days."),
        dict(when="Mar 29, 2021", title="The expulsion",
             desc="Lashley throws Benjamin and Alexander out of the group. MVP stays."),
        dict(when="Apr 10, 2021", title="WrestleMania 37",
             desc="Lashley retains the WWE Championship against Drew McIntyre on Night 1."),
        dict(when="Sep 13, 2021", title="Big E cashes in",
             desc="Lashley loses the WWE Championship to Big E's Money in the Bank cash-in after "
                  "196 days."),
        dict(when="Sep 27, 2021", title="Back in business",
             desc="Benjamin and Alexander help Lashley fight off The New Day. The group re-forms."),
        dict(when="Nov 22, 2021", title="Alexander's 24/7 night",
             desc="Alexander wins the 24/7 title from Reggie and loses it to Dana Brooke."),
        dict(when="Jan 10, 2022", title="Dissolved",
             desc="The stable ends, by the date in Wikipedia's account of the group."),
        dict(when="Apr 2022", title="MVP turns",
             desc="On the Raw after WrestleMania 38 MVP turns on Lashley and reveals a new client, "
                  "Omos."),
        dict(when="Jun 2022", title="Hell in a Cell",
             desc="Lashley beats Omos and MVP in a handicap match. MVP taps to the Hurt Lock."),
        dict(when="Aug 8, 2022", title="Tag team over",
             desc="Alexander beats Benjamin at a Main Event taping."),
        dict(when="Oct 2024", title="The Hurt Syndicate",
             desc="MVP, Benjamin and Lashley reunite in AEW. Lashley's debut at Fright Night "
                  "Dynamite on October 30 completes the trio."),
        dict(when="Jan 22, 2025", title="AEW tag champions",
             desc="Lashley and Benjamin beat Private Party for the AEW World Tag Team Championship. "
                  "They hold it 214 days."),
        dict(when="Nov 2025", title="All four again",
             desc="MVP, Lashley and Benjamin are joined by Cedric Alexander on a 4th Rope "
                  "Wrestling show at WrestleCade."),
        dict(when="Oct 31, 2026", title="Still in business",
             desc="Lashley and Benjamin, with MVP, beat Aaron Solo and Nick Comoroto on AEW "
                  "Collision."),
    ],

    titles_lead="Seven reigns in WWE. Every member but MVP held something.",
    titles_note=("Day counts for the US reign are arithmetic on the dates shown. Lashley's second "
                 "WWE Championship (January 29, 2022) came after the group ended and is not "
                 "listed. In AEW, Lashley and Benjamin held the AEW World Tag Team Championship from "
                 "January 22 to August 24, 2025, 214 days, as The Hurt Syndicate."),
    titles=[
        dict(ic="&#9733;", name="WWE United States Championship",
             sub="<b>Bobby Lashley</b> &middot; won August 30, 2020 at Payback from Apollo Crews. "
                 "Lost February 21, 2021 in a triple threat at Elimination Chamber won by Riddle.",
             count="175", unit="days"),
        dict(ic="&#9719;", name="WWE 24/7 Championship",
             sub="<b>Shelton Benjamin</b> &middot; won July 20, 2020 on Raw from R-Truth, with MVP "
                 "and Lashley's help. The night the group got its name.",
             count="1st", unit="reign"),
        dict(ic="&#9719;", name="WWE 24/7 Championship",
             sub="<b>Shelton Benjamin</b> &middot; won on Raw, August 17, 2020.",
             count="2nd", unit="reign"),
        dict(ic="&#9719;", name="WWE 24/7 Championship",
             sub="<b>Shelton Benjamin</b> &middot; won again the same night, August 17, 2020.",
             count="3rd", unit="reign"),
        dict(ic="&#9819;", name="WWE Raw Tag Team Championship",
             sub="<b>Cedric Alexander and Shelton Benjamin</b> &middot; won December 20, 2020 at TLC "
                 "from The New Day. Lost back to The New Day on Raw, March 15, 2021.",
             count="85", unit="days"),
        dict(ic="&#9733;", name="WWE Championship",
             sub="<b>Bobby Lashley</b> &middot; won March 1, 2021 on Raw from The Miz in a lumberjack "
                 "match. Retained against Drew McIntyre at WrestleMania 37. Lost September 13, 2021 "
                 "to Big E's cash-in.",
             count="196", unit="days"),
        dict(ic="&#9719;", name="WWE 24/7 Championship",
             sub="<b>Cedric Alexander</b> &middot; won November 22, 2021 on Raw from Reggie and lost "
                 "it to Dana Brooke the same night.",
             count="1", unit="night"),
    ],

    moments_lead="Six nights that tell the story, from the name to the end.",
    moments=[
        dict(year="2020", kind="Raw",
             title="Benjamin joins, the name arrives",
             desc="<b>July 20, 2020</b> &middot; MVP and Lashley help Shelton Benjamin take the 24/7 "
                  "title from R-Truth. He joins, and the group becomes The Hurt Business."),
        dict(year="2020", kind="Payback",
             title="Lashley takes the US title",
             desc="<b>August 30, 2020</b> &middot; Lashley beats Apollo Crews, the champion who had "
                  "turned down MVP's offer in June."),
        dict(year="2020", kind="TLC",
             title="Tag team gold",
             desc="<b>December 20, 2020</b> &middot; Alexander and Benjamin beat The New Day for the "
                  "Raw Tag Team Championship."),
        dict(year="2021", kind="Raw",
             title="The promise kept",
             desc="<b>March 1, 2021</b> &middot; Lashley beats The Miz in a lumberjack match for the "
                  "WWE Championship, ten months after MVP promised it to him."),
        dict(year="2021", kind="Raw",
             title="Lashley fires the tag team",
             desc="<b>March 29, 2021</b> &middot; Two weeks after losing the tag titles, Benjamin and "
                  "Alexander are thrown out by their own champion."),
        dict(year="2022", kind="Hell in a Cell",
             title="Lashley vs. Omos and MVP",
             desc="<b>June 2022</b> &middot; MVP tells Alexander the group &ldquo;will never, ever "
                  "come back.&rdquo; Then he taps to the Hurt Lock in a handicap match."),
    ],

    legacy_lead="MVP said it would never come back. Two years later it did, in AEW.",
    legacy=[
        "The Hurt Business did what MVP said it would. He promised Lashley a WWE Championship in May "
        "2020, and Lashley won it in March 2021. Along the way the group collected the US title, the "
        "Raw tag titles and four 24/7 reigns, and every member but MVP held a belt.",

        "The end in WWE was messy. Lashley expelled the tag team in March 2021, took them back in "
        "September, and the stable was gone by January 2022. In June 2022, before the Hell in a Cell "
        "handicap match, MVP told Alexander, &ldquo;The Hurt Business is over and it will never, "
        "ever come back.&rdquo; Lashley later said the end of the group in WWE felt like &ldquo;kind "
        "of a spit in the face.&rdquo;",

        "MVP was wrong about never. He debuted in AEW in September 2024, Benjamin followed in "
        "October, and Lashley arrived on October 30. As The Hurt Syndicate they held the AEW World "
        "Tag Team Championship for 214 days in 2025 and had MJF in the group from May to August. "
        "Alexander, now in TNA, joined them for one night on a 4th Rope Wrestling show in November "
        "2025 but turned down AEW. As of November 30, 2026 the Syndicate is still active in AEW. Its "
        "last documented match was on Collision on October 31, 2026, and it was not on the Full Gear "
        "card on November 14.",
    ],
    after=[
        dict(name="Bobby Lashley", era="2022 onward",
             desc="Won the WWE Championship again at the 2022 Royal Rumble. Left WWE in August 2024 "
                  "and joined AEW. AEW World Tag Team Champion with Benjamin in 2025."),
        dict(name="MVP", era="2022 onward",
             desc="Managed Omos after turning on Lashley. Debuted in AEW in September 2024 and "
                  "manages The Hurt Syndicate, on a deal that runs through age 57."),
        dict(name="Shelton Benjamin", era="2022 onward",
             desc="Released by WWE on September 21, 2023. In the AEW Hurt Syndicate since October "
                  "2024."),
        dict(name="Cedric Alexander", era="2022 onward",
             desc="Released by WWE in February 2025. Joined TNA in June 2025 and held the X Division "
                  "Championship from May to August 2026."),
    ],

    faq_lead="",
    faq=[
        dict(q="Who was in The Hurt Business?",
             a="<b>MVP</b> founded and managed it, with <b>Bobby Lashley</b>, <b>Shelton "
               "Benjamin</b> and <b>Cedric Alexander</b>.",
             q_ld="Who was in The Hurt Business?",
             a_ld="The Hurt Business was MVP, Bobby Lashley, Shelton Benjamin and Cedric Alexander."),
        dict(q="When did The Hurt Business form?",
             a="MVP aligned with Lashley on Raw on <b>May 11, 2020</b>. The name came on <b>July 20, "
               "2020</b>, when Benjamin joined. Lashley's Wikipedia article dates the group to June "
               "22, 2020, the night Lashley attacked Apollo Crews.",
             q_ld="When did The Hurt Business form?",
             a_ld="MVP aligned with Bobby Lashley on May 11, 2020, and the group was named The Hurt "
                  "Business on July 20, 2020 when Shelton Benjamin joined."),
        dict(q="What championships did The Hurt Business win?",
             a="Seven reigns in WWE. Lashley held the <b>United States Championship</b> and the "
               "<b>WWE Championship</b>. Alexander and Benjamin held the <b>Raw Tag Team "
               "Championship</b>. Benjamin won the 24/7 title three times and Alexander once.",
             q_ld="What championships did The Hurt Business win?",
             a_ld="Bobby Lashley held the WWE United States and WWE Championships, Cedric Alexander "
                  "and Shelton Benjamin held the Raw Tag Team Championship, and Benjamin (three "
                  "times) and Alexander (once) held the 24/7 Championship."),
        dict(q="When did Bobby Lashley win the WWE Championship?",
             a="On <b>March 1, 2021</b>, on Raw, beating The Miz in a lumberjack match. He held it "
               "196 days, until Big E cashed in Money in the Bank on September 13, 2021.",
             q_ld="When did Bobby Lashley win the WWE Championship with The Hurt Business?",
             a_ld="Bobby Lashley won the WWE Championship from The Miz on Raw on March 1, 2021 and "
                  "held it for 196 days."),
        dict(q="Why did Lashley kick Benjamin and Alexander out?",
             a="On <b>March 29, 2021</b>, two weeks after they lost the Raw Tag Team Championship "
               "back to The New Day, Lashley threw both of them out. They returned on September 27, "
               "2021.",
             q_ld="Why did Bobby Lashley kick Shelton Benjamin and Cedric Alexander out of The Hurt "
                  "Business?",
             a_ld="Lashley expelled Benjamin and Alexander on March 29, 2021, two weeks after they "
                  "lost the Raw Tag Team Championship. They rejoined on September 27, 2021."),
        dict(q="How did The Hurt Business end?",
             a="The stable dissolved on <b>January 10, 2022</b>. MVP turned on Lashley in April and "
               "lost to him at Hell in a Cell in June. Alexander beat Benjamin on August 8, 2022, "
               "ending their team.",
             q_ld="How did The Hurt Business end?",
             a_ld="The Hurt Business dissolved on January 10, 2022. MVP turned on Bobby Lashley in "
                  "April 2022, and Cedric Alexander beat Shelton Benjamin on August 8, 2022."),
        dict(q="What is The Hurt Syndicate?",
             a="The AEW version of the group. MVP, Benjamin and Lashley reunited in AEW in October "
               "2024. Lashley and Benjamin held the <b>AEW World Tag Team Championship</b> from "
               "January 22 to August 24, 2025. MJF was a member from May to August 2025.",
             q_ld="What is The Hurt Syndicate?",
             a_ld="The Hurt Syndicate is the AEW reunion of MVP, Bobby Lashley and Shelton Benjamin, "
                  "formed in October 2024. Lashley and Benjamin held the AEW World Tag Team "
                  "Championship for 214 days in 2025."),
        dict(q="Has Cedric Alexander reunited with The Hurt Business?",
             a="For one night. He joined MVP, Lashley and Benjamin on a 4th Rope Wrestling show at "
               "WrestleCade in November 2025. He has said he turned down AEW to do his own thing, and "
               "he wrestles for TNA.",
             q_ld="Has Cedric Alexander reunited with The Hurt Business?",
             a_ld="Cedric Alexander appeared with MVP, Bobby Lashley and Shelton Benjamin on a 4th "
                  "Rope Wrestling show at WrestleCade in November 2025, but turned down AEW and "
                  "wrestles for TNA."),
        dict(q="Is The Hurt Business still together?",
             a="Not in WWE. As of <b>November 30, 2026</b>, MVP, Lashley and Benjamin are active in "
               "AEW as The Hurt Syndicate. Their last documented match was on Collision on October "
               "31, 2026.",
             q_ld="Is The Hurt Business still together in 2026?",
             a_ld="As of November 30, 2026, MVP, Bobby Lashley and Shelton Benjamin are active in AEW "
                  "as The Hurt Syndicate. The WWE group ended in 2022."),
    ],

    sources_lead="Every date on this page traces to one of these.",
    sources_note=("Wikipedia's article on The Hurt Business could not be opened during research. "
                  "WWE-era dates come from the WWE section of the Syndicate article and the "
                  "members' own pages."),
    sources=[
        dict(k="Wikipedia", v="The Hurt Syndicate (includes The Hurt Business)",
             href="https://en.wikipedia.org/wiki/The_Hurt_Syndicate"),
        dict(k="Wikipedia", v="Bobby Lashley",
             href="https://en.wikipedia.org/wiki/Bobby_Lashley"),
        dict(k="WWE.com", v="Lashley def. The Miz for the WWE Championship",
             href="https://www.wwe.com/shows/raw/article/results-bobby-lashley-the-miz-wwe-title"),
        dict(k="Ringside News", v="Benjamin wins 24/7 title, joins The Hurt Business",
             href="https://www.ringsidenews.com/2020/07/20/shelton-benjamin-wins-wwe-24-7-title-joins-mvps-hurt-business-stable/"),
        dict(k="Fightful", v="The Hurt Business is back, Raw, September 27, 2021",
             href="https://www.fightful.com/wrestling/hurt-business-back-business-927-wwe-raw"),
        dict(k="Fightful", v="MVP says The Hurt Business is done, Hell in a Cell 2022",
             href="https://www.fightful.com/?p=103456"),
        dict(k="Cultaholic", v="MVP turns on Bobby Lashley after WrestleMania",
             href="https://cultaholic.com/posts/mvp-turns-on-bobby-lashley-on-wwe-raw-after-wrestlemania"),
        dict(k="POST Wrestling", v="Lashley on the end of The Hurt Business",
             href="https://www.postwrestling.com/?p=104597"),
        dict(k="411Mania", v="The Hurt Syndicate reunites with Cedric Alexander",
             href="https://411mania.com/wrestling/the-hurt-syndicate-reunites-cedric-alexander-4th-rope-wrestling-show/"),
        dict(k="PWTorch", v="AEW Collision results, October 31, 2026",
             href="https://www.pwtorch.com/site/2026/10/31/aew-collision-results-10-31-the-cut-vs-the-conglomeration-triangle-of-madness-defend-stardom-titles-hurt-syndicate-takeshita-speedball-and-dragunov-in-action/"),
        dict(k="Wrestling Inc", v="AEW Full Gear results, November 14, 2026",
             href="https://www.wrestlinginc.com/2316784/aew-full-gear-november-14-2026-results/"),
        dict(k="F4W", v="Hurt Syndicate news archive",
             href="https://react.f4wonline.com/tag/hurt-syndicate/"),
    ],

    explore=[
        dict(href="/wrestlers/mvp/", name="MVP"),
        dict(href="/wrestlers/bobby-lashley/", name="Bobby Lashley"),
        dict(href="/wrestlers/shelton-benjamin/", name="Shelton Benjamin"),
        dict(href="/wrestlers/cedric-alexander/", name="Cedric Alexander"),
        dict(href="/tag-teams/the-new-day/", name="The New Day"),
        dict(href="/wrestlers/big-e/", name="Big E"),
        dict(href="/wrestlers/mjf/", name="MJF"),
        dict(href="/titles/undisputed-wwe-championship/", name="WWE Championship"),
        dict(href="/titles/united-states-championship/", name="United States Championship"),
        dict(href="/factions/", name="All factions"),
    ],

    hub_era="WWE &middot; 2020&ndash;2022",
    hub_members="MVP, Bobby Lashley, Shelton Benjamin, Cedric Alexander",
    hub_desc=("MVP promised Bobby Lashley the WWE Championship and delivered it, then watched the "
              "group fall apart and rebuilt it in AEW as The Hurt Syndicate."),
)
