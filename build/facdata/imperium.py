# -*- coding: utf-8 -*-
"""Imperium (WWE NXT UK, NXT, SmackDown and Raw, 2019-2024).

Built from data/imperium.md. Sourcing notes:

  * WALTER won the NXT UK Championship on April 5, 2019, seven weeks before
    the group formed on May 22, 2019. Both dates are printed; the reign is
    counted with the split spelled out (870 days total, 823 inside the group).
  * The Imperium name was off TV from April 8 to September 3, 2022 while
    Gunther and Kaiser worked together on SmackDown. The Intercontinental reign
    is counted, with a note.
  * The World Heavyweight Championship was won on August 3, 2024 and the group
    dissolved on December 23, 2024, mid-reign. Counted, with a note.
  * Vinci expulsion: April 22, 2024 (Wikipedia, a Monday Raw), not April 23.
"""

W_IMP = "https://en.wikipedia.org/wiki/Imperium_(professional_wrestling)"

DATA = dict(
    slug="imperium",
    name="Imperium",
    alternate_names=["The Imperium"],
    promotion_full="World Wrestling Entertainment",
    brand="WWE &middot; 2019&ndash;2024",
    h1_a="The",
    h1_b="Imperium",
    founded_iso="2019-05-22",
    dissolved_iso="2024-12-23",
    founding_location="WWE NXT UK",

    title="Imperium: Gunther's WWE stable, 2019-2024 | Wrestle Lore",
    meta_desc=("Imperium, Gunther's stable from NXT UK to Raw, May 22, 2019 to December 23, 2024. "
               "Members, the 870-day UK title reign, two NXT Tag Team reigns, the 666-day "
               "Intercontinental reign, the Vinci expulsion and the quiet ending."),
    og_title="Imperium (WWE, 2019-2024)",
    og_desc=("Four Europeans, one motto, and a five-year run that protected two of the longest "
             "title reigns in modern WWE. It ended with no angle at all."),
    tw_desc=("Gunther, Ludwig Kaiser, Giovanni Vinci, Alexander Wolfe. 870 days, 666 days, two tag "
             "reigns, and a breakup nobody announced."),
    ld_page_name="Imperium: members, timeline and championships",
    ld_description=("Professional wrestling stable in WWE led by Gunther (WALTER), active from May "
                    "22, 2019 on NXT UK to December 23, 2024 on Raw, comprising Gunther, Ludwig "
                    "Kaiser (Marcel Barthel), Giovanni Vinci (Fabian Aichner) and Alexander Wolfe."),
    ld_knows=["Professional wrestling", "NXT UK", "European catch wrestling", "Gunther",
              "WWE Intercontinental Championship"],

    chips=[
        dict(html="<b>WWE</b> &middot; NXT UK, NXT, SmackDown, Raw", gold=False),
        dict(html="<b>May&nbsp;22, 2019</b> &ndash; <b>Dec&nbsp;23, 2024</b>", gold=True),
        dict(html="<b>4</b> members", gold=False),
        dict(html="<b>5</b> title reigns", gold=False),
    ],
    lede=("Imperium was WALTER's answer to what a wrestling stable should be: no catchphrases, no "
          "comedy, and a motto in German that means the mat is sacred. For five years it stood "
          "behind two of the longest championship reigns of the modern era. Then it stopped "
          "appearing together, and WWE never said a word."),

    tape=[
        dict(label="Promotion", value="WWE (NXT UK, NXT, SmackDown, Raw)"),
        dict(label="Active", value="May 22, 2019 &ndash; Dec 23, 2024",
             sub="Formed on NXT UK. Last seen together backstage on the December 23, 2024 Raw."),
        dict(label="Leader", value='<a href="/wrestlers/gunther/">Gunther</a> (WALTER)'),
        dict(label="Members", value="4",
             sub="Gunther, Ludwig Kaiser, Giovanni Vinci, Alexander Wolfe."),
        dict(label="Title reigns", value="5",
             sub="NXT UK, NXT Tag Team (2), Intercontinental, World Heavyweight."),
        dict(label="Motto", value="Die Matte ist heilig",
             sub="German for &ldquo;the mat is sacred,&rdquo; carried over from Ringkampf."),
        dict(label="Predecessor", value="Ringkampf (independents)"),
        dict(label="Ended by", value="No angle. The group quietly stopped appearing together."),
    ],

    overview_lead="A European stable that treated wrestling like a sport and its leader like a sovereign.",
    stats=[("67", "months active"), ("4", "members"), ("5", "title reigns"),
           ("870", "days NXT UK"), ("666", "days IC")],
    overview=[
        "Imperium was formed on the <b>May 22, 2019</b> episode of NXT UK. WALTER, already the NXT "
        "United Kingdom Champion, beat Pete Dunne in a rematch after <b>Fabian Aichner</b> and "
        "<b>Marcel Barthel</b> interfered, and the three were named Imperium. "
        "<b>Alexander Wolfe</b> joined on June 12, 2019. The group carried a motto from WALTER's "
        "independent unit Ringkampf: <i>die Matte ist heilig</i>, the mat is sacred.",

        "The idea was simple. Imperium presented wrestling as a serious contest and itself as "
        "the people who took it most seriously. In practice the stable was a guard around "
        "WALTER's championships. His NXT UK reign ran <b>870 days</b>, from April 5, 2019 to "
        "August 22, 2021. Barthel and Aichner won the NXT Tag Team Championship twice along the "
        "way, in May 2020 and October 2021.",

        "The main-roster version began when Gunther and <b>Ludwig Kaiser</b> (Barthel renamed) "
        "debuted on SmackDown on <b>April 8, 2022</b>. Gunther won the Intercontinental "
        "Championship on June 10, 2022. At Clash at the Castle on September 3, 2022, Kaiser "
        "brought back Aichner as <b>Giovanni Vinci</b>. Gunther held the Intercontinental title "
        "for <b>666 days</b>, the longest reign in its history, until Sami Zayn beat him at "
        "WrestleMania XL on April 6, 2024.",

        "Sixteen days later, on the April 22, 2024 Raw, Kaiser attacked Vinci and threw him out. "
        "Gunther won King of the Ring and the World Heavyweight Championship that summer with "
        "Kaiser beside him. The last time they appeared together was backstage on the "
        "<b>December 23, 2024</b> Raw. There was no breakup match and no announcement. Kaiser "
        "later said the split was &ldquo;Gunther's and my idea.&rdquo;",
    ],

    members_lead="Four men wore the colors. Two of them lasted the whole run.",
    members_note=("Timothy Thatcher and Axel Dieter Jr. belong to the Ringkampf story, not this one. "
                  "Axel Dieter Jr. is Marcel Barthel, later Ludwig Kaiser."),
    members=[
        dict(name="Gunther", slug="gunther", ld_role="Leader",
             dates="May 22, 2019 &ndash; Dec 23, 2024",
             start_iso="2019-05-22", end_iso="2024-12-23",
             role="Leader &middot; WALTER until January 2022",
             note=("Held the NXT UK Championship for 870 days and the Intercontinental Championship "
                   "for 666. Won King of the Ring and the World Heavyweight Championship in 2024 "
                   "while the group was still together. Kept the entrance music after it ended.")),
        dict(name="Ludwig Kaiser", slug="ludwig-kaiser", ld_role="Member",
             dates="May 22, 2019 &ndash; Dec 23, 2024",
             start_iso="2019-05-22", end_iso="2024-12-23",
             role="Member &middot; Marcel Barthel in NXT",
             note=("Gunther's partner since the Ringkampf days in Germany. Two NXT Tag Team "
                   "Championship reigns with Aichner. Announced the 2022 reformation, threw Vinci "
                   "out in 2024, and has worked as El Grande Americano since June 30, 2025.")),
        dict(name="Giovanni Vinci", ld_role="Former member",
             dates="May 22, 2019 &ndash; Apr 22, 2024",
             start_iso="2019-05-22", end_iso="2024-04-22",
             role="Member &middot; Fabian Aichner in NXT",
             sameAs=["https://en.wikipedia.org/wiki/Giovanni_Vinci"],
             note=("Italian. Won both NXT Tag Team reigns with Barthel. Walked out of NXT in April "
                   "2022, came back as Vinci at Clash at the Castle, and was expelled by Kaiser on "
                   "the April 22, 2024 Raw. Released February 8, 2025. Signed with TNA in May 2026.")),
        dict(name="Alexander Wolfe", ld_role="Former member",
             dates="Jun 12, 2019 &ndash; May 18, 2021",
             start_iso="2019-06-12", end_iso="2021-05-18",
             role="Member &middot; the NXT UK enforcer",
             note=("Joined by interfering in an Imperium match against British Strong Style. Removed "
                   "after losing to Killian Dain on the May 18, 2021 NXT, with his contract due to "
                   "expire in June, and released the next day.")),
    ],

    timeline_lead=("Two prologue beats come first, because the reign Imperium guarded started "
                   "before the group had a name."),
    timeline=[
        dict(when="2016", title="Prologue &middot; Ringkampf",
             desc="WALTER and Axel Dieter Jr. found Ringkampf on the European independents. Its "
                  "motto, die Matte ist heilig, becomes Imperium's."),
        dict(when="Apr 5, 2019", title="Prologue &middot; the title",
             desc="At NXT TakeOver: New York, WALTER beats Pete Dunne for the NXT United Kingdom "
                  "Championship and ends Dunne's 685-day reign."),
        dict(when="May 22, 2019", title="Imperium is named",
             desc="On NXT UK, WALTER beats Dunne in a rematch after Fabian Aichner and Marcel "
                  "Barthel interfere. The trio becomes Imperium."),
        dict(when="Jun 12, 2019", title="Wolfe joins",
             desc="Alexander Wolfe interferes in an Imperium match against British Strong Style "
                  "and joins the group."),
        dict(when="Aug 31, 2019", title="TakeOver: Cardiff",
             desc="WALTER retains the UK title against Tyler Bate."),
        dict(when="Nov 11, 2019", title="Raw invasion",
             desc="Imperium takes part in the NXT invasion of Raw. It is their last Raw appearance "
                  "until the 2023 draft."),
        dict(when="Jan 12, 2020", title="TakeOver: Blackpool II",
             desc="WALTER beats Joe Coffey. The Undisputed Era attacks Imperium afterward, setting "
                  "up Worlds Collide."),
        dict(when="May 13, 2020", title="NXT Tag Team Champions",
             desc="Barthel and Aichner beat Matt Riddle and Timothy Thatcher, who replaced Pete "
                  "Dunne, for the NXT Tag Team Championship."),
        dict(when="Aug 26, 2020", title="Titles lost",
             desc="Breezango (Fandango and Tyler Breeze) take the tag titles after 105 days."),
        dict(when="Feb 19, 2021", title="A new UK record",
             desc="WALTER passes Pete Dunne's 685 days and becomes the longest-reigning NXT UK "
                  "Champion."),
        dict(when="May 18, 2021", title="Wolfe is out",
             desc="Wolfe loses to Killian Dain on NXT and is removed from the group. WWE releases "
                  "him the next day."),
        dict(when="Aug 22, 2021", title="TakeOver 36",
             desc="Ilja Dragunov beats WALTER and ends the UK reign at 870 days."),
        dict(when="Oct 26, 2021", title="Tag titles again",
             desc="At Halloween Havoc, Barthel and Aichner beat MSK in a lumberjack match for "
                  "their second NXT Tag Team Championship."),
        dict(when="Apr 2, 2022", title="Stand &amp; Deliver",
             desc="MSK win the titles back in a triple threat that includes the Creed Brothers. "
                  "The reign lasted 158 days."),
        dict(when="Apr 5, 2022", title="Aichner walks",
             desc="Aichner walks out of a match against the Creed Brothers on NXT. It is the "
                  "team's last NXT appearance."),
        dict(when="Apr 8, 2022", title="SmackDown debut",
             desc="Gunther and Ludwig Kaiser debut on SmackDown. The Imperium name is dropped for "
                  "now, but the two stay together."),
        dict(when="Jun 10, 2022", title="Intercontinental Champion",
             desc="Gunther beats Ricochet on SmackDown. He is the first Austrian to hold the title."),
        dict(when="Sep 3, 2022", title="Clash at the Castle",
             desc="In Cardiff, Kaiser announces the reformation and brings back Aichner as "
                  "Giovanni Vinci. Gunther then beats Sheamus in a match Dave Meltzer rated five "
                  "stars."),
        dict(when="Oct 8, 2022", title="Extreme Rules",
             desc="Imperium loses to the Brawling Brutes in a six-man Good Old Fashioned "
                  "Donnybrook."),
        dict(when="Jan 28, 2023", title="71 minutes 25 seconds",
             desc="Gunther sets the Royal Rumble record for time spent in a single match."),
        dict(when="Apr 2, 2023", title="WrestleMania 39",
             desc="Gunther retains against Sheamus and Drew McIntyre in a triple threat on "
                  "Night 2."),
        dict(when="Spring 2023", title="Drafted to Raw",
             desc="The 2023 WWE Draft sends Imperium to Raw."),
        dict(when="Apr 6, 2024", title="WrestleMania XL",
             desc="Sami Zayn ends Gunther's Intercontinental reign at 666 days, the longest in "
                  "the title's history."),
        dict(when="Apr 22, 2024", title="Vinci thrown out",
             desc="After Kaiser and Vinci lose to The New Day on Raw, Kaiser attacks Vinci and "
                  "kicks him out of Imperium. Gunther is not involved."),
        dict(when="May 25, 2024", title="King of the Ring",
             desc="Gunther beats Randy Orton in the final, earning a world title match at "
                  "SummerSlam."),
        dict(when="Aug 3, 2024", title="World Heavyweight Champion",
             desc="Gunther beats Damian Priest at SummerSlam in Cleveland."),
        dict(when="Dec 23, 2024", title="The last appearance",
             desc="Gunther and Kaiser appear together backstage on Raw for the last time. No "
                  "announcement follows. Both men go on as singles wrestlers."),
        dict(when="Feb 8, 2025", title="Vinci released",
             desc="WWE releases Giovanni Vinci."),
        dict(when="Jun 30, 2025", title="El Grande Americano",
             desc="Kaiser first appears under the El Grande Americano mask on Raw."),
        dict(when="Sep 22, 2025", title="Whose idea it was",
             desc="Kaiser says on a German podcast that the split was &ldquo;Gunther's and my "
                  "idea,&rdquo; because staying behind Gunther would keep him a tag team wrestler."),
        dict(when="Jan 13, 2026", title="Mannheim",
             desc="WWE schedules Gunther against El Grande Americano at a non-televised live event "
                  "in Mannheim, Germany. The result is not verified here."),
        dict(when="May 14, 2026", title="Aichner in TNA",
             desc="Fabian Aichner debuts on TNA iMPACT, confronting X Division Champion Cedric "
                  "Alexander. TNA confirms the signing on May 28."),
    ],

    titles_lead="Five reigns across four championships. Two are counted with a note.",
    titles_note=("The NXT UK reign began April 5, 2019, before the group formed; 823 of its 870 "
                 "days came after May 22, 2019. From June 10 to September 3, 2022 the Imperium "
                 "name was off television, though Kaiser stood with Gunther. The World Heavyweight "
                 "reign began with the group together and ended 117 days after it dissolved."),
    titles=[
        dict(ic="&#9819;", name="NXT United Kingdom Championship",
             sub="<b>WALTER</b> &middot; won April 5, 2019 at TakeOver: New York from Pete Dunne. "
                 "Lost August 22, 2021 at TakeOver 36 to Ilja Dragunov. The longest reign in the "
                 "title's history.",
             count="870", unit="days"),
        dict(ic="&#9733;", name="NXT Tag Team Championship",
             sub="<b>Marcel Barthel &amp; Fabian Aichner</b> &middot; won May 13, 2020 from Matt "
                 "Riddle and Timothy Thatcher. Lost August 26, 2020 to Breezango.",
             count="105", unit="days"),
        dict(ic="&#9733;", name="NXT Tag Team Championship",
             sub="<b>Marcel Barthel &amp; Fabian Aichner</b> &middot; won October 26, 2021 at "
                 "Halloween Havoc from MSK. Lost April 2, 2022 at Stand &amp; Deliver to MSK.",
             count="158", unit="days"),
        dict(ic="&#9819;", name="WWE Intercontinental Championship",
             sub="<b>Gunther</b> &middot; won June 10, 2022 on SmackDown from Ricochet. Lost April "
                 "6, 2024 at WrestleMania XL to Sami Zayn. The longest reign in the title's history.",
             count="666", unit="days"),
        dict(ic="&#9819;", name="World Heavyweight Championship",
             sub="<b>Gunther</b> &middot; won August 3, 2024 at SummerSlam from Damian Priest. Lost "
                 "April 19, 2025 at WrestleMania 41 to Jey Uso, after the group had ended.",
             count="259", unit="days"),
    ],

    moments_lead="Five nights that explain the group.",
    moments=[
        dict(year="2019", kind="NXT UK", title="The rematch that named them",
             desc="<b>May 22, 2019</b>. WALTER keeps the UK title against Pete Dunne because "
                  "Aichner and Barthel get involved. The stable has a name by the end of the night."),
        dict(year="2020", kind="NXT", title="Barthel and Aichner win tag gold",
             desc="<b>May 13, 2020</b>. The first championship the stable won as a unit, against "
                  "Matt Riddle and Timothy Thatcher."),
        dict(year="2022", kind="Clash at the Castle", title="Vinci returns, Gunther beats Sheamus",
             desc="<b>September 3, 2022</b>, Cardiff. Kaiser reintroduces Aichner as Giovanni "
                  "Vinci, and Gunther retains the Intercontinental title in a match Dave Meltzer "
                  "rated five stars."),
        dict(year="2024", kind="Raw", title="Kaiser throws Vinci out",
             desc="<b>April 22, 2024</b>. After a loss to The New Day, Kaiser turns on his tag "
                  "partner of five years. Gunther stays out of it."),
        dict(year="2024", kind="SummerSlam", title="Gunther wins the World Heavyweight Championship",
             desc="<b>August 3, 2024</b>, Cleveland. The last championship won while Imperium "
                  "still existed, with Kaiser in Gunther's corner."),
    ],

    legacy_lead="A stable that existed to make one man look like a champion, and did.",
    legacy=[
        "Imperium's record is mostly Gunther's record. The group was there for the 870-day NXT UK "
        "reign and the 666-day Intercontinental reign, the longest in each title's history. "
        "Those two runs covered most of five years, and the stable was the reason challengers "
        "rarely got a clean look at the champion.",

        "The ending is the unusual part. Most stables get a breakup angle. Imperium got one for "
        "Vinci and none for itself. Gunther and Kaiser simply stopped appearing together after "
        "the December 23, 2024 Raw. Kaiser later said both men agreed it was time.",

        "As of November 30, 2026, searches found no reunion. Gunther is a singles wrestler on "
        "SmackDown with no championship. Kaiser wrestles under the El Grande Americano mask. "
        "Aichner signed with TNA in May 2026. WWE released Wolfe in 2021.",
    ],
    after=[
        dict(era="2025&ndash;2026", name="Gunther",
             desc="Lost the World Heavyweight title to Jey Uso, won it back on June 9, 2025, and lost "
                  "it to CM Punk on August 2, 2025. Won the final matches of Goldberg, John Cena "
                  "and AJ Styles."),
        dict(era="From June 2025", name="Ludwig Kaiser",
             desc="Took over the El Grande Americano character on Raw on June 30, 2025 and has "
                  "worked under the mask on WWE and AAA shows."),
        dict(era="From May 2026", name="Giovanni Vinci",
             desc="Released February 8, 2025. Returned as Fabian Aichner on TNA iMPACT on May 14, "
                  "2026 and signed with TNA."),
        dict(era="After May 2021", name="Alexander Wolfe",
             desc="Released by WWE on May 19, 2021, the day after he was removed from the group."),
    ],

    faq_lead="",
    faq=[
        dict(q="Who was in Imperium?",
             a="Four men. <b>Gunther</b> (WALTER) led it. <b>Ludwig Kaiser</b> (Marcel Barthel) was "
               "there from start to finish. <b>Giovanni Vinci</b> (Fabian Aichner) was a founder, "
               "left in April 2022, returned in September 2022 and was expelled in April 2024. "
               "<b>Alexander Wolfe</b> was a member from June 2019 to May 2021.",
             q_ld="Who was in Imperium?",
             a_ld="Imperium was led by Gunther, known as WALTER until 2022, and included Ludwig "
                  "Kaiser (Marcel Barthel), Giovanni Vinci (Fabian Aichner) and Alexander Wolfe."),
        dict(q="When did Imperium form?",
             a="On the <b>May 22, 2019</b> NXT UK, when WALTER beat Pete Dunne in a rematch for the "
               "UK title with help from Aichner and Barthel. WALTER had already won that title on "
               "April 5, 2019.",
             q_ld="When did Imperium form?",
             a_ld="Imperium formed on the May 22, 2019 episode of NXT UK, when WALTER beat Pete "
                  "Dunne in a UK Championship rematch after interference from Fabian Aichner and "
                  "Marcel Barthel."),
        dict(q="What does die Matte ist heilig mean?",
             a="It is German for &ldquo;the mat is sacred.&rdquo; The motto came from Ringkampf, "
               "the independent stable WALTER and Barthel ran before WWE, and it summed up "
               "Imperium's view of wrestling as a serious sport.",
             q_ld="What does Imperium's motto die Matte ist heilig mean?",
             a_ld="Die Matte ist heilig is German for the mat is sacred. Imperium carried the motto "
                  "over from Ringkampf, the independent stable led by WALTER."),
        dict(q="What championships did Imperium win?",
             a="Five reigns. WALTER's <b>NXT UK Championship</b> (870 days, begun just before the "
               "group formed), two <b>NXT Tag Team Championship</b> reigns for Barthel and Aichner "
               "(105 and 158 days), Gunther's <b>Intercontinental Championship</b> (666 days) and "
               "Gunther's <b>World Heavyweight Championship</b>, won in August 2024 while the group "
               "was still together.",
             q_ld="What championships did Imperium win?",
             a_ld="Imperium's members held the NXT United Kingdom Championship (WALTER, 870 days), "
                  "the NXT Tag Team Championship twice (Marcel Barthel and Fabian Aichner, 105 and "
                  "158 days), the WWE Intercontinental Championship (Gunther, 666 days) and the "
                  "World Heavyweight Championship (Gunther, won August 3, 2024)."),
        dict(q="Why was Giovanni Vinci kicked out of Imperium?",
             a="On the <b>April 22, 2024</b> Raw, Vinci and Kaiser lost to The New Day. Kaiser "
               "attacked Vinci after the match and threw him out of the group. Gunther was not "
               "part of it and did not comment.",
             q_ld="Why was Giovanni Vinci kicked out of Imperium?",
             a_ld="On the April 22, 2024 episode of Raw, after Giovanni Vinci and Ludwig Kaiser lost "
                  "to The New Day, Kaiser attacked Vinci and kicked him out of Imperium."),
        dict(q="When did Imperium break up?",
             a="There was no breakup angle. Gunther and Kaiser last appeared together backstage on "
               "the <b>December 23, 2024</b> Raw and then worked as singles wrestlers. Kaiser said "
               "in September 2025 that the split was &ldquo;Gunther's and my idea.&rdquo;",
             q_ld="When did Imperium break up?",
             a_ld="Imperium was never formally disbanded on television. Gunther and Ludwig Kaiser "
                  "last appeared together backstage on the December 23, 2024 episode of Raw, which "
                  "is treated as the end of the group."),
        dict(q="Is Imperium still together in 2026?",
             a="No. As of November 30, 2026, searches found no reunion. Gunther is on SmackDown, "
               "Kaiser works as El Grande Americano, and Aichner signed with TNA in May 2026. A "
               "Gunther vs. El Grande Americano match was booked for a January 13, 2026 live event "
               "in Mannheim, Germany.",
             q_ld="Is Imperium still together in 2026?",
             a_ld="No. As of November 30, 2026 Imperium had not reunited. Gunther wrestles on "
                  "SmackDown, Ludwig Kaiser performs as El Grande Americano, and Fabian Aichner "
                  "signed with TNA Wrestling in May 2026."),
        dict(q="Why did Gunther stop using the Imperium name in 2022?",
             a="When Gunther and Kaiser debuted on SmackDown on <b>April 8, 2022</b>, the name was "
               "dropped, though the two stayed together. Kaiser brought it back at Clash at the "
               "Castle on <b>September 3, 2022</b>, when Aichner returned as Giovanni Vinci.",
             q_ld="Why did Imperium stop using its name in 2022?",
             a_ld="The Imperium name was dropped when Gunther and Ludwig Kaiser debuted on "
                  "SmackDown on April 8, 2022, and reinstated at Clash at the Castle on September 3, "
                  "2022, when Giovanni Vinci joined them."),
        dict(q="What happened to Alexander Wolfe?",
             a="He lost to Killian Dain on the <b>May 18, 2021</b> NXT and was removed from the "
               "group. His contract was due to expire in June, and WWE released him the next day.",
             q_ld="What happened to Alexander Wolfe in Imperium?",
             a_ld="Alexander Wolfe was removed from Imperium after losing to Killian Dain on the May "
                  "18, 2021 episode of NXT and was released by WWE the next day."),
    ],

    sources_lead="Every date on this page traces to one of these.",
    sources_note=("Three conflicts came up: the UK reign start against the formation date, Kaiser's "
                  "SmackDown debut year (2022 here; one site file says 2023), and the Vinci "
                  "expulsion date (April 22, the Monday Raw, not April 23). Each is resolved in "
                  "the text above."),
    sources=[
        dict(k="Wikipedia", v="Imperium (professional wrestling)", href=W_IMP),
        dict(k="WWE.com", v="WALTER def. Pete Dunne, TakeOver: New York",
             href="https://www.wwe.com/shows/wwenxt/nxt-takeover-new-york/article/pete-dunne-vs-walter-results"),
        dict(k="WWE.com", v="Imperium def. British Strong Style; Wolfe joins",
             href="https://wwe.com/shows/nxtuk/2019-6-12/article/british-strong-style-vs-imperium"),
        dict(k="WWE.com", v="NXT results, May 13, 2020",
             href="https://www.wwe.com/shows/wwenxt/2020-05-13/article/wwe-nxt-results-may-13-2020"),
        dict(k="Last Word on Sports", v="Imperium win second NXT Tag Team Championship",
             href="https://lastwordonsports.com/prowrestling/2021/10/26/imperium-second-nxt-tag-team-championship/"),
        dict(k="POST Wrestling", v="Gunther wins Intercontinental Championship",
             href="https://www.postwrestling.com/2022/06/10/gunther-wins-wwe-intercontinental-championship/"),
        dict(k="F4W", v="Giovanni Vinci rejoins Imperium at Clash at the Castle",
             href="https://www.f4wonline.com/news/wwe/giovanni-vinci-rejoins-imperium-at-wwe-clash-at-the-castle"),
        dict(k="Wrestling Inc", v="Kaiser destroys Vinci, breaks up Imperium",
             href="https://www.wrestlinginc.com/1567736/ludwig-kaiser-destroys-giovanni-vinci-breaks-imperium-wwe-raw-loss-new-day"),
        dict(k="SI", v="Ludwig Kaiser reveals whose idea the split was",
             href="https://www.si.com/fannation/wrestling/wwe/ludwig-kaiser-reveals-whose-idea-it-was-to-split-from-gunther"),
        dict(k="Wrestling-Online", v="Former Imperium members to meet in Germany",
             href="https://www.wrestling-online.com/wwe/former-imperium-members-to-go-one-on-one-at-live-event-in-germany/"),
        dict(k="Fightful", v="Fabian Aichner debuts for TNA",
             href="https://www.fightful.com/wrestling/fabian-aichner-giovanni-vinci-debuts-for-tna-wrestling"),
        dict(k="Wrestleview", v="TNA signs Fabian Aichner",
             href="https://www.wrestleview.com/?p=384046"),
    ],

    explore=[
        dict(href="/wrestlers/gunther/", name="Gunther"),
        dict(href="/wrestlers/ludwig-kaiser/", name="Ludwig Kaiser"),
        dict(href="/titles/intercontinental-championship/", name="Intercontinental Championship"),
        dict(href="/titles/world-heavyweight-championship/", name="World Heavyweight Championship"),
        dict(href="/wrestlers/sheamus/", name="Sheamus"),
        dict(href="/wrestlers/sami-zayn/", name="Sami Zayn"),
        dict(href="/wrestlers/ilja-dragunov/", name="Ilja Dragunov"),
        dict(href="/tag-teams/the-new-day/", name="The New Day"),
        dict(href="/factions/", name="All factions"),
    ],
)
