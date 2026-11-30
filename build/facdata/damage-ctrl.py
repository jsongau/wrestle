# -*- coding: utf-8 -*-
"""Damage CTRL (WWE, 2022-2025).

Built from data/damage-ctrl.md. Sourcing notes:

  * End date. Wikipedia calls Dakota Kai's May 2, 2025 release the "silent
    disbanding" and Asuka's June 23, 2025 Raw line ("We are not in Damage CTRL
    anymore") the confirmation. dissolved_iso uses June 23; May 2 is in the
    prose and FAQ.
  * Iyo Sky's 2025 Women's World Championship (March 3 - July 13) was won while
    the group nominally existed and ended after it was declared over. Counted,
    with a note.
  * First Kai/Sky tag reign: 49 days by date math, 48 in Wikipedia's Dakota Kai
    article. The page prints 49 and notes the 48.
  * Nikki Cross teamed with the group in WarGames 2022 but was not a member.
"""

W_DC = "https://en.wikipedia.org/wiki/Damage_CTRL"

DATA = dict(
    slug="damage-ctrl",
    name="Damage CTRL",
    alternate_names=["Damage Control", "Damage Ctrl"],
    promotion_full="World Wrestling Entertainment",
    brand="WWE &middot; 2022&ndash;2025",
    h1_a="Damage",
    h1_b="CTRL",
    founded_iso="2022-07-30",
    dissolved_iso="2025-06-23",
    founding_location="SummerSlam 2022",

    title="Damage CTRL: Bayley's WWE stable, 2022-2025 | Wrestle Lore",
    meta_desc=("Damage CTRL, from SummerSlam 2022 to June 2025. Bayley, Iyo Sky, Dakota Kai, Asuka "
               "and Kairi Sane: three Women's Tag Team reigns, Iyo Sky's world title runs, "
               "Bayley's expulsion, the WrestleMania XL match and the quiet ending."),
    og_title="Damage CTRL (WWE, 2022-2025)",
    og_desc=("Bayley built it, Iyo Sky became its champion, and the group threw its founder out "
             "a week after she won the Royal Rumble."),
    tw_desc=("Bayley, Iyo Sky, Dakota Kai, Asuka, Kairi Sane. Five title reigns, one expulsion, "
             "and an ending Asuka announced in one line."),
    ld_page_name="Damage CTRL: members, timeline and championships",
    ld_description=("Professional wrestling stable in WWE founded by Bayley with Iyo Sky and Dakota "
                    "Kai at SummerSlam on July 30, 2022, later joined by Asuka and Kairi Sane, and "
                    "declared over by Asuka on the June 23, 2025 episode of Raw."),
    ld_knows=["Professional wrestling", "WWE women's division", "WWE Women's Tag Team Championship",
              "Bayley", "Iyo Sky"],

    chips=[
        dict(html="<b>WWE</b> &middot; Raw, SmackDown", gold=False),
        dict(html="<b>Jul&nbsp;30, 2022</b> &ndash; <b>Jun&nbsp;23, 2025</b>", gold=True),
        dict(html="<b>5</b> members", gold=False),
        dict(html="<b>5</b> title reigns", gold=False),
    ],
    lede=("Bayley came back at SummerSlam 2022 with two women WWE had let slip: Dakota Kai, released "
          "three months earlier, and Io Shirai, renamed Iyo Sky. The group she built won tag gold "
          "within six weeks and a world title within a year. Then it threw her out."),

    tape=[
        dict(label="Promotion", value="WWE (Raw, SmackDown)"),
        dict(label="Active", value="Jul 30, 2022 &ndash; Jun 23, 2025",
             sub="Formed at SummerSlam 2022. Asuka declared it over on Raw, June 23, 2025."),
        dict(label="Founder", value='<a href="/wrestlers/bayley/">Bayley</a>',
             sub="Expelled February 2, 2024."),
        dict(label="Members", value="5",
             sub="Bayley, Iyo Sky, Dakota Kai, Asuka, Kairi Sane."),
        dict(label="Title reigns", value="5",
             sub="Women's Tag Team (3), WWE Women's, Women's World."),
        dict(label="Named", value="Clash at the Castle, Sep 3, 2022"),
        dict(label="Associated", value="Nikki Cross (WarGames 2022 partner, not a member)"),
        dict(label="Ended by", value="Dakota Kai's release, then one line from Asuka"),
    ],

    overview_lead="A stable that outgrew its founder.",
    stats=[("35", "months active"), ("5", "members"), ("5", "title reigns"),
           ("246", "days Sky's title"), ("3", "tag reigns")],
    overview=[
        "Damage CTRL debuted at <b>SummerSlam on July 30, 2022</b>. <b>Bayley</b> "
        "walked out with <b>Dakota Kai</b> and <b>Io Shirai</b>, now <b>Iyo Sky</b>. "
        "The trio won its first match under the Damage CTRL name at Clash at the Castle on "
        "September 3, 2022. Kai and Sky won the WWE Women's Tag Team Championship nine days later.",

        "The first year was built on the tag titles. Kai and Sky held them twice, lost them to "
        "Becky Lynch and Lita in February 2023, and the group lost to Lynch, Lita and Trish "
        "Stratus at WrestleMania 39. Kai tore her ACL on May 12, 2023. Sky carried the group "
        "from there. She won Money in the Bank in July 2023 and cashed in on Bianca Belair at "
        "SummerSlam on <b>August 5, 2023</b> to win the WWE Women's Championship.",

        "<b>Kairi Sane</b> returned at Crown Jewel in November 2023 to help Sky retain, and she "
        "and <b>Asuka</b> joined on November 10. The Kabuki Warriors won the tag titles on "
        "January 26, 2024. Bayley won the Royal Rumble the next night. A week later, on "
        "<b>February 2, 2024</b>, Asuka and Sane turned on her and threw her out. Bayley beat "
        "Sky for the title at WrestleMania XL on April 7, 2024, ending a 246-day reign.",

        "The group turned face in July 2024 but was hit by injuries to Kai, Asuka and Sane. "
        "Sky won the Women's World Championship from Rhea Ripley on March 3, 2025. WWE released "
        "Kai on <b>May 2, 2025</b>, which Wikipedia calls the stable's silent disbanding. On the "
        "<b>June 23, 2025</b> Raw, Asuka made it official: &ldquo;We are not in Damage CTRL "
        "anymore.&rdquo;",
    ],

    members_lead="Three founders, two additions, and one expulsion.",
    members_note=("Nikki Cross teamed with Damage CTRL in the WarGames match at Survivor Series in "
                  "November 2022 but was never a member."),
    members=[
        dict(name="Bayley", slug="bayley", ld_role="Founder and leader",
             dates="Jul 30, 2022 &ndash; Feb 2, 2024",
             start_iso="2022-07-30", end_iso="2024-02-02",
             role="Founder &middot; expelled",
             note=("Formed the group on her SummerSlam 2022 return. Won the 2024 Royal Rumble, then "
                   "was thrown out by Asuka and Sane six days later. Beat Iyo Sky for the WWE "
                   "Women's Championship at WrestleMania XL.")),
        dict(name="Iyo Sky", slug="iyo-sky", ld_role="Founder",
             dates="Jul 30, 2022 &ndash; Jun 23, 2025",
             start_iso="2022-07-30", end_iso="2025-06-23",
             role="Founder &middot; WWE Women's Champion",
             note=("Two Women's Tag Team reigns with Kai. Won Money in the Bank and the WWE Women's "
                   "Championship in 2023, holding it 246 days. Won the Women's World Championship "
                   "on March 3, 2025.")),
        dict(name="Dakota Kai", slug="dakota-kai", ld_role="Founder",
             dates="Jul 30, 2022 &ndash; May 2, 2025",
             start_iso="2022-07-30", end_iso="2025-05-02",
             role="Founder &middot; two tag reigns",
             note=("Returned at SummerSlam three months after her first WWE release. Tore her ACL in "
                   "May 2023. Saved Bayley in February 2024, then revealed it as a ruse on March 1. "
                   "Released May 2, 2025.")),
        dict(name="Asuka", slug="asuka", ld_role="Member",
             dates="Nov 10, 2023 &ndash; Jun 23, 2025",
             start_iso="2023-11-10", end_iso="2025-06-23",
             role="Member &middot; Kabuki Warriors",
             note=("Joined with Sane on the November 10, 2023 SmackDown. Won the tag titles on "
                   "January 26, 2024. Helped expel Bayley. Declared the group finished on the June "
                   "23, 2025 Raw.")),
        dict(name="Kairi Sane", slug="kairi-sane", ld_role="Member",
             dates="Nov 10, 2023 &ndash; Jun 23, 2025",
             start_iso="2023-11-10", end_iso="2025-06-23",
             role="Member &middot; Kabuki Warriors",
             note=("Returned to WWE at Crown Jewel on November 4, 2023, helping Sky retain. Held the "
                   "tag titles with Asuka for 99 days in 2024. Released by WWE in April 2026.")),
    ],

    timeline_lead="Three years on Raw and SmackDown, plus the aftermath through 2026.",
    timeline=[
        dict(when="Jul 30, 2022", title="SummerSlam return",
             desc="Bayley returns with Dakota Kai and Io Shirai, now Iyo Sky."),
        dict(when="Sep 3, 2022", title="Clash at the Castle",
             desc="In Cardiff the trio wins its first match under the Damage CTRL name."),
        dict(when="Sep 12, 2022", title="Tag Team Champions",
             desc="Kai and Sky beat Aliyah and Raquel Rodriguez on Raw for the WWE Women's Tag Team "
                  "Championship."),
        dict(when="Oct 31, 2022", title="Titles lost",
             desc="Alexa Bliss and Asuka win the titles on Raw after 49 days."),
        dict(when="Nov 5, 2022", title="Crown Jewel",
             desc="Kai and Sky win the titles back from Bliss and Asuka five days later."),
        dict(when="Nov 26, 2022", title="WarGames",
             desc="Damage CTRL, Nikki Cross and Rhea Ripley lose at Survivor Series. Becky Lynch "
                  "pins Kai."),
        dict(when="Feb 27, 2023", title="Lynch and Lita",
             desc="Becky Lynch and Lita take the tag titles on Raw after Trish Stratus returns. The "
                  "second reign lasted 114 days."),
        dict(when="Apr 1, 2023", title="WrestleMania 39",
             desc="Bayley, Kai and Sky lose to Lynch, Lita and Stratus on Night 1."),
        dict(when="May 12, 2023", title="Kai's ACL",
             desc="Kai tears her ACL on SmackDown in a tag title match with Bayley against Liv "
                  "Morgan and Raquel Rodriguez."),
        dict(when="Jul 1, 2023", title="Money in the Bank",
             desc="Sky wins the women's ladder match in London."),
        dict(when="Aug 5, 2023", title="SummerSlam cash-in",
             desc="Sky cashes in on Bianca Belair and wins the WWE Women's Championship. Kai makes "
                  "her first appearance since the injury to celebrate."),
        dict(when="Nov 4, 2023", title="Kairi Sane returns",
             desc="At Crown Jewel, Sane returns to WWE and helps Sky retain against Belair."),
        dict(when="Nov 10, 2023", title="Asuka and Sane join",
             desc="The Kabuki Warriors join Damage CTRL on SmackDown."),
        dict(when="Jan 26, 2024", title="Kabuki Warriors win gold",
             desc="Asuka and Sane beat Katana Chance and Kayden Carter for the tag titles on "
                  "SmackDown."),
        dict(when="Jan 27, 2024", title="Bayley wins the Rumble",
             desc="Bayley wins the women's Royal Rumble match."),
        dict(when="Feb 2, 2024", title="Bayley is thrown out",
             desc="Asuka and Sane turn on Bayley on SmackDown and expel her from the group she "
                  "founded."),
        dict(when="Feb 9, 2024", title="Kai's save",
             desc="Kai comes to Bayley's aid and is thrown out of the group herself."),
        dict(when="Mar 1, 2024", title="The ruse",
             desc="Kai reveals the save was a setup and joins Asuka and Sane in attacking Bayley."),
        dict(when="Apr 6, 2024", title="WrestleMania XL, Night 1",
             desc="Kai, Sane and Asuka lose to Belair, Jade Cargill and Naomi."),
        dict(when="Apr 7, 2024", title="WrestleMania XL, Night 2",
             desc="Bayley beats Sky for the WWE Women's Championship, ending Sky's reign at 246 "
                  "days."),
        dict(when="May 4, 2024", title="Backlash: France",
             desc="Belair and Cargill take the tag titles from Asuka and Sane after 99 days."),
        dict(when="Jul 29, 2024", title="Face turn",
             desc="Damage CTRL turns face on Raw and begins a feud with Pure Fusion Collective."),
        dict(when="Nov 2, 2024", title="Crown Jewel",
             desc="Sky and Sane lose a fatal four-way for the tag titles."),
        dict(when="Nov 11, 2024", title="Kai returns",
             desc="Back from a torn meniscus, Kai helps Damage CTRL beat Pure Fusion Collective on "
                  "Raw."),
        dict(when="Mar 3, 2025", title="Women's World Champion",
             desc="Sky beats Rhea Ripley on Raw for the Women's World Championship."),
        dict(when="Apr 20, 2025", title="WrestleMania 41",
             desc="Sky retains against Ripley and Belair in a triple threat Dave Meltzer rated five "
                  "stars."),
        dict(when="May 2, 2025", title="Kai released",
             desc="WWE releases Dakota Kai. With Asuka and Sane injured, the group goes quiet."),
        dict(when="Jun 23, 2025", title="&ldquo;Not in Damage CTRL anymore&rdquo;",
             desc="On Raw, Asuka tells Sky the group is finished and that it can finally be Asuka "
                  "vs. Iyo Sky."),
        dict(when="Jul 13, 2025", title="Sky's reign ends",
             desc="Naomi cashes in Money in the Bank at Evolution and ends Sky's Women's World "
                  "Championship reign at 132 days."),
        dict(when="Sep 22, 2025", title="Asuka turns on Sky",
             desc="After a Raw main event, Asuka and Sane attack Rhea Ripley. Sky makes peace, "
                  "embraces Asuka, and is knocked down by a spinning back fist. Sane adds the "
                  "InSane Elbow."),
        dict(when="Jan 5, 2026", title="Sky takes the belts",
             desc="Ripley and Sky win the tag titles from Asuka and Sane on Raw."),
        dict(when="Apr 20, 2026", title="Sane's last match",
             desc="Sane and Asuka lose to Ripley and Sky on Raw. Sane's WWE release is reported "
                  "four days later."),
        dict(when="May 9, 2026", title="Backlash",
             desc="Sky beats Asuka in Tampa. The two embrace afterward."),
    ],

    titles_lead="Five reigns across three championships. One is counted with a note.",
    titles_note=("Iyo Sky won the Women's World Championship on March 3, 2025, while the group still "
                 "existed on paper, and lost it on July 13, 2025, three weeks after Asuka declared "
                 "the group over. The first Kai and Sky reign is 49 days by date arithmetic; "
                 "Wikipedia's Dakota Kai article gives 48. The Kabuki Warriors' November 2025 tag "
                 "reign came after the group ended and is not counted."),
    titles=[
        dict(ic="&#9733;", name="WWE Women's Tag Team Championship",
             sub="<b>Dakota Kai &amp; Iyo Sky</b> &middot; won September 12, 2022 on Raw from Aliyah "
                 "and Raquel Rodriguez. Lost October 31, 2022 on Raw to Alexa Bliss and Asuka.",
             count="49", unit="days"),
        dict(ic="&#9733;", name="WWE Women's Tag Team Championship",
             sub="<b>Dakota Kai &amp; Iyo Sky</b> &middot; won November 5, 2022 at Crown Jewel from "
                 "Bliss and Asuka. Lost February 27, 2023 on Raw to Becky Lynch and Lita.",
             count="114", unit="days"),
        dict(ic="&#9819;", name="WWE Women's Championship",
             sub="<b>Iyo Sky</b> &middot; won August 5, 2023 at SummerSlam by cashing in on Bianca "
                 "Belair. Lost April 7, 2024 at WrestleMania XL to Bayley.",
             count="246", unit="days"),
        dict(ic="&#9733;", name="WWE Women's Tag Team Championship",
             sub="<b>Asuka &amp; Kairi Sane</b> &middot; won January 26, 2024 on SmackDown from "
                 "Katana Chance and Kayden Carter. Lost May 4, 2024 at Backlash: France to Bianca "
                 "Belair and Jade Cargill.",
             count="99", unit="days"),
        dict(ic="&#9819;", name="Women's World Championship",
             sub="<b>Iyo Sky</b> &middot; won March 3, 2025 on Raw from Rhea Ripley. Lost July 13, "
                 "2025 at Evolution to Naomi's Money in the Bank cash-in.",
             count="132", unit="days"),
    ],

    moments_lead="Five nights that tell the story.",
    moments=[
        dict(year="2022", kind="SummerSlam", title="Bayley brings back Kai and Shirai",
             desc="<b>July 30, 2022</b>. Bayley returns with Dakota Kai, released by WWE three months "
                  "earlier, and Io Shirai, renamed Iyo Sky."),
        dict(year="2023", kind="SummerSlam", title="Iyo Sky cashes in",
             desc="<b>August 5, 2023</b>, Detroit. Sky cashes in Money in the Bank on Bianca Belair "
                  "and wins her first main-roster world title. Kai, injured, walks out to celebrate."),
        dict(year="2024", kind="SmackDown", title="Bayley is thrown out",
             desc="<b>February 2, 2024</b>. Six days after winning the Royal Rumble, Bayley is "
                  "attacked by Asuka and Sane and expelled from her own group."),
        dict(year="2024", kind="WrestleMania XL", title="Bayley beats Iyo Sky",
             desc="<b>April 7, 2024</b>. The founder takes the WWE Women's "
                  "Championship from the stable's champion and ends a 246-day reign."),
        dict(year="2025", kind="Raw", title="Not in Damage CTRL anymore",
             desc="<b>June 23, 2025</b>. Asuka tells Sky the group is over and that their dream "
                  "match can finally happen. Three months later she turns on Sky for real."),
    ],

    legacy_lead="The faction that made Iyo Sky a main-roster world champion.",
    legacy=[
        "Damage CTRL's biggest result was Iyo Sky. She came to the main roster as part of a trio "
        "and left it a two-time world champion, with a 246-day WWE Women's Championship reign "
        "and a WrestleMania 41 match Dave Meltzer rated five stars. The group kept her in the "
        "title picture while Kai was out injured.",

        "It also gave Bayley the best stretch of her later career. Being thrown out of her own "
        "group a week after winning the Rumble turned her back into a crowd favorite, and the "
        "WrestleMania XL win over Sky closed the story cleanly.",

        "As of November 30, 2026, searches found no reunion. Bayley and Sky are on Raw. Asuka has "
        "been inactive since Backlash in May 2026 but says she has not quit. Kairi Sane left WWE "
        "in April 2026 and Dakota Kai wrestles on the independents as Charlie.",
    ],
    after=[
        dict(era="2024&ndash;2026", name="Bayley",
             desc="Held the WWE Women's Championship after WrestleMania XL. Returned to Raw on "
                  "September 7, 2026 and beat Lyra Valkyria on October 26, 2026."),
        dict(era="2025&ndash;2026", name="Iyo Sky",
             desc="Held the tag titles with Rhea Ripley in January and February 2026, beat Asuka at "
                  "Backlash on May 9, 2026, and won the 2026 Queen of the Ring."),
        dict(era="From 2026", name="Dakota Kai",
             desc="Released May 2, 2025. Returned to the ring as Charlie at Pro Wrestling EVE on "
                  "March 8, 2026."),
        dict(era="2025&ndash;2026", name="Asuka",
             desc="Turned on Sky on September 22, 2025. Lost to her at Backlash 2026 and has not "
                  "wrestled since. Says she is still with WWE."),
        dict(era="From April 2026", name="Kairi Sane",
             desc="Won the tag titles with Asuka again in November 2025. Released by WWE in April "
                  "2026; a free agent as of October 2026."),
    ],

    faq_lead="",
    faq=[
        dict(q="Who was in Damage CTRL?",
             a="Five women. <b>Bayley</b> founded it with <b>Iyo Sky</b> and <b>Dakota Kai</b> at "
               "SummerSlam 2022. <b>Asuka</b> and <b>Kairi Sane</b> joined on November 10, 2023. "
               "Bayley was expelled in February 2024 and Kai was released in May 2025.",
             q_ld="Who was in Damage CTRL?",
             a_ld="Damage CTRL was founded by Bayley with Iyo Sky and Dakota Kai on July 30, 2022. "
                  "Asuka and Kairi Sane joined on November 10, 2023."),
        dict(q="When did Damage CTRL form?",
             a="At <b>SummerSlam on July 30, 2022</b>, when Bayley returned with Kai and Io Shirai, "
               "who became Iyo Sky. They won their first match under the Damage CTRL name at Clash "
               "at the Castle on September 3, 2022.",
             q_ld="When did Damage CTRL form?",
             a_ld="Damage CTRL debuted at SummerSlam on July 30, 2022, when Bayley returned with "
                  "Dakota Kai and Io Shirai, renamed Iyo Sky. The group first competed under the "
                  "Damage CTRL name at Clash at the Castle on September 3, 2022."),
        dict(q="Why was Bayley kicked out of Damage CTRL?",
             a="Bayley won the Royal Rumble on <b>January 27, 2024</b>, which set her on a path "
               "toward Iyo Sky's championship. On the <b>February 2, 2024</b> SmackDown, Asuka and "
               "Kairi Sane attacked her and threw her out. She beat Sky for the title at "
               "WrestleMania XL.",
             q_ld="Why was Bayley kicked out of Damage CTRL?",
             a_ld="After Bayley won the 2024 Royal Rumble and became a threat to Iyo Sky's WWE "
                  "Women's Championship, Asuka and Kairi Sane attacked and expelled her on the "
                  "February 2, 2024 episode of SmackDown."),
        dict(q="What championships did Damage CTRL win?",
             a="Five reigns. Kai and Sky held the <b>WWE Women's Tag Team Championship</b> twice "
               "(49 and 114 days). Asuka and Sane held it once (99 days). Sky held the <b>WWE "
               "Women's Championship</b> for 246 days and won the <b>Women's World "
               "Championship</b> on March 3, 2025.",
             q_ld="What championships did Damage CTRL win?",
             a_ld="Damage CTRL members held the WWE Women's Tag Team Championship three times (Dakota "
                  "Kai and Iyo Sky twice, Asuka and Kairi Sane once), the WWE Women's Championship "
                  "(Iyo Sky, 246 days) and the Women's World Championship (Iyo Sky, from March 3, "
                  "2025)."),
        dict(q="When did Damage CTRL break up?",
             a="It faded first and was ended second. WWE released Dakota Kai on <b>May 2, 2025</b>, "
               "and with Asuka and Sane injured the group went quiet. On the <b>June 23, 2025</b> "
               "Raw, Asuka told Iyo Sky, &ldquo;We are not in Damage CTRL anymore.&rdquo;",
             q_ld="When did Damage CTRL break up?",
             a_ld="Damage CTRL went quiet after Dakota Kai's release on May 2, 2025, and Asuka "
                  "declared the group over on the June 23, 2025 episode of Raw."),
        dict(q="Is Damage CTRL still together in 2026?",
             a="No. As of November 30, 2026, searches found no reunion. Asuka turned on Iyo Sky in "
               "September 2025, Sky beat Asuka at Backlash in May 2026, Kairi Sane left WWE in "
               "April 2026, and Dakota Kai wrestles on the independents as Charlie.",
             q_ld="Is Damage CTRL still together in 2026?",
             a_ld="No. As of November 30, 2026 Damage CTRL had not reunited. Bayley and Iyo Sky "
                  "were on Raw, Asuka was inactive, Kairi Sane had left WWE in April 2026, and "
                  "Dakota Kai was wrestling on the independents as Charlie."),
        dict(q="Was Nikki Cross in Damage CTRL?",
             a="No. She teamed with the group in the women's WarGames match at Survivor Series in "
               "November 2022, but she was never a member.",
             q_ld="Was Nikki Cross a member of Damage CTRL?",
             a_ld="No. Nikki Cross teamed with Damage CTRL in the women's WarGames match at Survivor "
                  "Series in November 2022 but was not a member."),
        dict(q="Did Dakota Kai really turn on Bayley?",
             a="Yes, after appearing not to. On <b>February 9, 2024</b> Kai saved Bayley from the "
               "group and was thrown out. On <b>March 1, 2024</b> she revealed it was a ruse and "
               "attacked Bayley with Asuka and Sane.",
             q_ld="Did Dakota Kai turn on Bayley?",
             a_ld="Dakota Kai appeared to side with Bayley on February 9, 2024, but on March 1, 2024 "
                  "she revealed it was a ruse and rejoined Asuka and Kairi Sane in attacking her."),
        dict(q="What happened between Asuka and Iyo Sky after Damage CTRL?",
             a="On the <b>September 22, 2025</b> Raw, Asuka knocked Sky down with a spinning back "
               "fist after an embrace, and Sane hit her with the InSane Elbow. Sky and Rhea Ripley "
               "took the tag titles from Asuka and Sane on January 5, 2026, and Sky beat Asuka at "
               "Backlash on May 9, 2026.",
             q_ld="What happened between Asuka and Iyo Sky after Damage CTRL ended?",
             a_ld="Asuka turned on Iyo Sky on the September 22, 2025 episode of Raw. Sky and Rhea "
                  "Ripley won the Women's Tag Team Championship from Asuka and Kairi Sane on January "
                  "5, 2026, and Sky beat Asuka at Backlash on May 9, 2026."),
    ],

    sources_lead="Every date on this page traces to one of these.",
    sources_note=("Two conflicts came up: the end date (Kai's May 2, 2025 release against Asuka's "
                  "June 23, 2025 statement) and the length of the first tag reign (49 days by date "
                  "math, 48 in one Wikipedia article). Both are stated above."),
    sources=[
        dict(k="Wikipedia", v="Damage CTRL", href=W_DC),
        dict(k="F4W", v="Bayley, Dakota Kai, Io Shirai return at SummerSlam",
             href="https://www.f4wonline.com/news/wwe/bayley-dakota-kai-io-shirai-return-at-wwe-summerslam"),
        dict(k="Fightful", v="Kai and Sky win Women's Tag Team titles", href="https://www.fightful.com/?p=109737"),
        dict(k="F4W", v="Damage CTRL regain titles at Crown Jewel",
             href="https://www.f4wonline.com/news/wwe/damage-ctrl-regain-womens-tag-team-titles-at-wwe-crown-jewel"),
        dict(k="Fightful", v="Lynch and Lita win the tag titles", href="https://www.fightful.com/?p=120625"),
        dict(k="Bleacher Report", v="Kairi Sane returns at Crown Jewel",
             href="https://bleacherreport.com/articles/10095182-kairi-sane-returns-to-wwe-helps-iyo-sky-beat-bianca-belair-at-crown-jewel"),
        dict(k="Wrestling Inc", v="Asuka and Kairi Sane claim tag titles",
             href="https://www.wrestlinginc.com/1503190/asuka-kairi-sane-claim-wwe-womens-tag-titles-damage-ctrl-smackdown"),
        dict(k="Fightful", v="Bayley beats Iyo Sky at WrestleMania XL",
             href="https://www.fightful.com/wrestling/baylety-captures-wwe-women-s-title-defeating-iyo-sky-wwe-wrestlemania-xl"),
        dict(k="CBS Sports", v="WWE roster cuts include Dakota Kai",
             href="https://www.cbssports.com/wwe/news/wwe-roster-cuts-braun-strowman-shayna-baszler-dakota-kai-and-more-among-latest-releases"),
        dict(k="SEScoops", v="Asuka ends Damage CTRL in Iyo Sky face-off",
             href="https://www.sescoops.com/?p=328011"),
        dict(k="Last Word on Sports", v="Asuka turns on Iyo Sky, Sept 22, 2025 Raw",
             href="https://lastwordonsports.com/prowrestling/2025/09/23/asuka-turns-on-iyo-sky-during-9-22-wwe-raw/"),
        dict(k="WWE.com", v="Raw results, January 5, 2026",
             href="https://www.wwe.com/shows/raw/2026-01-05/results"),
        dict(k="Fightful", v="Iyo Sky and Asuka embrace after Backlash",
             href="https://www.fightful.com/wrestling/iyo-sky-asuka-embrace-after-iyo-picks-up-victory-at-wwe-backlash/"),
    ],

    explore=[
        dict(href="/wrestlers/bayley/", name="Bayley"),
        dict(href="/wrestlers/iyo-sky/", name="Iyo Sky"),
        dict(href="/wrestlers/dakota-kai/", name="Dakota Kai"),
        dict(href="/wrestlers/asuka/", name="Asuka"),
        dict(href="/wrestlers/kairi-sane/", name="Kairi Sane"),
        dict(href="/wrestlers/rhea-ripley/", name="Rhea Ripley"),
        dict(href="/titles/wwe-womens-championship/", name="WWE Women's Championship"),
        dict(href="/events/backlash-2026/", name="Backlash 2026"),
        dict(href="/factions/judgment-day/", name="The Judgment Day"),
        dict(href="/factions/", name="All factions"),
    ],
)
