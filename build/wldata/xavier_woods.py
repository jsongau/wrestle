# -*- coding: utf-8 -*-
"""Xavier Woods - dossier data.

Compiled November 9, 2026, FROM data/xavier-woods.md (every claim is sourced
there). New page: there was no old Wrestle Lore page to harvest. Status was
searched, not recalled: as of 2026-11-09 he wrestles in AEW as Austin Creed,
one half of The New Level with Kofi, aligned with Swerve Strickland. The trio
held the AEW World Trios Championship from All In London (August 30, 2026) to
WrestleDream (October 17, 2026). On November 4, 2026 a Texas Death rematch with
Hangman Page, Bandido and Brody King was made official for Full Gear.

Sections and deliberate omissions:
  * Slot 5 is "factions": NWA Anarchy tag team, Lethal Consequences, The New
    Day (linked to /tag-teams/the-new-day/ here and in the overview), The New
    Level.
  * Slot 10 is "feats": the 13 WWE tag reigns, the 483-day reign, Tag Team
    Triple Crown, King of the Ring, the Guinness record.
  * Signature section ships with dashes, not stars: no Wrestling Observer
    rating was verified for any of these matches.
  * Walk-out band: the AEW theme, A$AP Ferg's "New Level" (Wrestling Inc.,
    September 3, 2026, plus Kofi's file). Links only. WWE theme credits were
    not verified, so there is no lineage.
  * No x_url / ig_url: only the pre-exit WWE.com snapshot lists handles.
  * Ph.D.: WWE.com says "working toward." Completion is not verified, so the
    page never calls him Dr.
  * No last-WWE-match row: he last wrestled in an undated dark match before
    the January 31, 2026 Royal Rumble.
  * No career win-loss total: none verified. record.total is the row count.
  * Not printed: the Full Gear day (headline only), the TNA tag reign length
    (sources disagree), rows for titles whose opponents are not in sources.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- TNA (2007-2009)
    dict(result="L", date="2007-10-14", promo="TNA", type="tag", landmark=True,
         event="Bound for Glory, Duluth, Ga.", opponent="AJ Styles & Tomko",
         stip="Tag, with Ron Killings, as Rasheed Lucius Creed. TNA debut, 8:48",
         title="TNA World Tag Team Championship"),
    dict(result="W", date="2008-08-07", promo="TNA", type="tag",
         event="Impact!", opponent="Motor City Machineguns",
         stip="Tag, with Jay Lethal. The team's first match", title=""),
    dict(result="W", date="2008-12-16", promo="TNA", type="tag", landmark=True,
         event="Impact! (aired Jan. 8, 2009)", opponent="Beer Money, Inc.",
         stip="Tag, with Jay Lethal. Feast or Fired cash-in", title="TNA World Tag Team Championship"),
    dict(result="L", date="2009-01-11", promo="TNA", type="tag",
         event="Genesis", opponent="Beer Money, Inc. and Matt Morgan & Abyss",
         stip="Three-way dance, with Jay Lethal. Beer Money won", title="TNA World Tag Team Championship"),
    # ---- WWE (2012-2025)
    dict(result="L", date="2012-10-31", promo="WWE",
         event="NXT", opponent="Leo Kruger",
         stip="Singles. NXT television debut", title=""),
    dict(result="W", date="2013-11-18", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Drew McIntyre & Jinder Mahal",
         stip="Tag, with R-Truth, against 3MB. Main roster debut", title=""),
    dict(result="W", date="2013-11-25", promo="WWE",
         event="Raw", opponent="Heath Slater",
         stip="Singles. First singles match on Raw", title=""),
    dict(result="L", date="2014-04-06", promo="WWE", type="tag",
         event="WrestleMania XXX", opponent="The battle royal field",
         stip="Andre the Giant Memorial Battle Royal. WrestleMania debut", title=""),
    dict(result="W", date="2015-04-26", promo="WWE", type="tag", landmark=True,
         event="Extreme Rules", opponent="Tyson Kidd & Cesaro",
         stip="Big E and Kingston wrestled. The New Day's first title", title="WWE Tag Team Championship"),
    dict(result="W", date="2015-08-23", promo="WWE", type="tag", landmark=True,
         event="SummerSlam", opponent="Los Matadores, The Lucha Dragons & The Prime Time Players",
         stip="Fatal four-way. Starts the 483-day reign", title="WWE Tag Team Championship"),
    dict(result="L", date="2016-04-03", promo="WWE", type="tag",
         event="WrestleMania 32", opponent="Sheamus, Alberto Del Rio & Rusev",
         stip="Six-man tag with Big E and Kingston. Sheamus pinned Woods", title=""),
    dict(result="L", date="2016-12-18", promo="WWE", type="tag", landmark=True,
         event="Roadblock: End of the Line", opponent="Cesaro & Sheamus",
         stip="Tag. Ended the record 483-day reign", title="Raw Tag Team Championship"),
    dict(result="W", date="2017-09-12", promo="WWE", type="tag",
         event="SmackDown", opponent="The Usos",
         stip="Sin City Street Fight", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2018-10-16", promo="WWE", type="tag",
         event="SmackDown 1000", opponent="Cesaro & Sheamus",
         stip="Tag", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2019-09-15", promo="WWE", type="tag",
         event="Clash of Champions", opponent="The Revival",
         stip="Tag, with Big E. Lost by submission", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2020-10-09", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Cesaro & Shinsuke Nakamura",
         stip="Tag, with Kingston. Return from a torn Achilles", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2020-12-20", promo="WWE", type="tag",
         event="TLC", opponent="The Hurt Business",
         stip="Tag", title="Raw Tag Team Championship"),
    dict(result="L", date="2021-04-10", promo="WWE", type="tag",
         event="WrestleMania 37 Night 1", opponent="AJ Styles & Omos",
         stip="Tag, with Kingston", title="Raw Tag Team Championship"),
    dict(result="W", date="2021-10-21", promo="WWE", landmark=True,
         event="Crown Jewel, Riyadh", opponent="Finn Balor",
         stip="Singles. King of the Ring tournament final", title=""),
    dict(result="W", date="2022-12-10", promo="WWE", type="tag", landmark=True,
         event="NXT Deadline", opponent="Pretty Deadly",
         stip="Tag, with Kingston. Tag Team Triple Crown", title="NXT Tag Team Championship"),
    dict(result="L", date="2023-02-04", promo="WWE", type="tag",
         event="NXT Vengeance Day", opponent="Gallus, Pretty Deadly & Chase University",
         stip="Fatal four-way. Gallus won", title="NXT Tag Team Championship"),
    dict(result="W", date="2025-04-19", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 41 Night 1", opponent="The War Raiders",
         stip="Tag, with Kingston", title="World Tag Team Championship"),
    dict(result="L", date="2025-06-30", promo="WWE", type="tag",
         event="Raw", opponent="Finn Balor & JD McDonagh",
         stip="Tag. Ended a 72-day reign", title="World Tag Team Championship"),
    # ---- AEW (2026)
    dict(result="W", date="2026-08-30", promo="AEW", type="tag", landmark=True,
         event="All In: London, Wembley Stadium", opponent="Trios Roulette Royale field",
         stip="Seven-team royale, 39:03, with Kofi & Swerve Strickland. AEW debut as Austin Creed",
         title="AEW World Trios Championship"),
    dict(result="W", date="2026-09-02", promo="AEW", type="tag",
         event="Dynamite, Allen, Texas", opponent="The Rascalz",
         stip="Trios. Kofi scored the pin", title="AEW World Trios Championship"),
    dict(result="W", date="2026-09-09", promo="AEW", type="tag",
         event="Dynamite", opponent="Orange Cassidy, Kyle O'Reilly & Roderick Strong",
         stip="Trios", title="AEW World Trios Championship"),
    dict(result="W", date="2026-09-23", promo="AEW", type="tag",
         event="Dynamite", opponent="The Demand",
         stip="Trios", title="AEW World Trios Championship"),
    dict(result="W", date="2026-09-26", promo="AEW", type="tag",
         event="All Out", opponent="Hangman Adam Page, Bandido & Brody King",
         stip="Trios", title="AEW World Trios Championship"),
    dict(result="L", date="2026-10-17", promo="AEW", type="tag", landmark=True,
         event="WrestleDream, Orlando", opponent="Hangman Adam Page, Bandido & Brody King",
         stip="Two out of three falls. Ended a 48-day reign", title="AEW World Trios Championship"),
]

_FAQ = [
    ("Is Xavier Woods still wrestling in 2026?",
     "Yes. He left WWE in May 2026 and has wrestled in AEW since All In London on August 30, 2026, "
     "under the name <b>Austin Creed</b>. He teams with Kofi as The New Level, alongside Swerve "
     "Strickland. On November 4, 2026 a Texas Death match with Hangman Page, Bandido and Brody King "
     "for the AEW World Trios Championship was made official for Full Gear.",
     "Yes. As of November 9, 2026, Xavier Woods wrestles for AEW as Austin Creed, teaming with Kofi "
     "(Kofi Kingston) as The New Level alongside Swerve Strickland. They held the AEW World Trios "
     "Championship from August 30 to October 17, 2026 and are booked against Hangman Page, Bandido "
     "and Brody King in a Texas Death match at AEW Full Gear."),
    ("Why is Xavier Woods called Austin Creed in AEW?",
     "Austin Creed is his original ring name, modeled on Apollo Creed from Rocky. He started using "
     "\"Awesome\" Austin Creed at about 17 and kept it as the name of his UpUpDownDown and Twitch "
     "channels. At All In he was announced as \"Awesome\" Austin Creed, and he said hearing it at "
     "Wembley made him emotional the next morning.",
     "Austin Creed is the ring name Xavier Woods used before WWE, based on Apollo Creed from Rocky. "
     "He also used it for his UpUpDownDown and Twitch channels. AEW announced him as \"Awesome\" "
     "Austin Creed at his All In debut on August 30, 2026."),
    ("Did Xavier Woods wrestle in TNA?",
     "Yes, from 2007 to 2010. He debuted at Bound for Glory on October 14, 2007 as Rasheed Lucius "
     "Creed, teaming with Ron Killings, and later wrestled as Consequences Creed. With Jay Lethal as "
     "Lethal Consequences he won the TNA World Tag Team Championship from Beer Money, Inc. on an "
     "Impact! taped December 16, 2008. TNA released him on March 29, 2010.",
     "Yes. Xavier Woods wrestled in TNA from 2007 to 2010 as Rasheed Lucius Creed and then "
     "Consequences Creed. With Jay Lethal, as Lethal Consequences, he won the TNA World Tag Team "
     "Championship from Beer Money, Inc. on Impact! (taped December 16, 2008, aired January 8, 2009) "
     "and lost it at Genesis 2009."),
    ("Does Xavier Woods have a Ph.D.?",
     "WWE.com says he is working toward a Ph.D. in educational psychology. He holds bachelor's "
     "degrees in psychology and philosophy and a master's in psychology, and he graduated from "
     "Furman University in 2008. Wikipedia lists Capella University. No source opened for this page "
     "confirms that the doctorate is finished, so it is not called complete here.",
     "Xavier Woods has been working toward a Ph.D. in educational psychology, according to WWE.com. "
     "He holds two bachelor's degrees, in psychology and philosophy, and a master's in psychology. "
     "Completion of the doctorate was not confirmed in the sources checked."),
    ("Where did The New Day's trombone come from?",
     "WWE wanted The New Day to sing to the ring, so Woods asked for a trombone. He was supposed to "
     "hand it back after a promo, kept it, and played it through the match. Vince McMahon's reaction "
     "made it permanent. Headlines give the trombone's name as Francesca.",
     "Xavier Woods asked WWE for a trombone when The New Day were told to sing their way to the "
     "ring. He kept playing it during a match instead of returning it, and Vince McMahon's reaction "
     "made it a permanent part of the act. The trombone is known as Francesca."),
    ("Did Xavier Woods win King of the Ring?",
     "Yes. He beat Finn Balor in the 2021 final at Crown Jewel on <b>October 21, 2021</b>. He became "
     "King Woods, with a cape, crown and scepter, and went back to Xavier Woods on March 25, 2022.",
     "Yes. Xavier Woods won the 2021 King of the Ring tournament by beating Finn Balor in the final "
     "at WWE Crown Jewel on October 21, 2021. He used the name King Woods until March 2022."),
    ("How many tag team titles has Xavier Woods won?",
     "Wikipedia counts <b>13</b> WWE tag titles with The New Day: seven SmackDown, five in the Raw "
     "and World lineage, and one NXT. Some were won by two members and shared with the third under "
     "the Freebird Rule. Add the TNA World Tag Team title with Jay Lethal, the FCW Florida tag title, "
     "the NWA Anarchy tag title and the AEW World Trios Championship.",
     "Xavier Woods won 13 WWE tag team championships with The New Day (seven SmackDown, five Raw or "
     "World, one NXT), the TNA World Tag Team Championship with Jay Lethal, and the AEW World Trios "
     "Championship with Kofi and Swerve Strickland in 2026."),
    ("Why did Xavier Woods leave WWE?",
     "The exit was reported on May 2, 2026 as a mutual decision. Reports said he and Kofi Kingston "
     "turned down a pay cut of more than 50 percent. That reason comes from reporting, not an "
     "official statement. He had been out with a shoulder injury since early 2026.",
     "Xavier Woods' departure from WWE was reported on May 2, 2026 as a mutual decision to part "
     "ways. Reports said he and Kofi Kingston declined a pay cut of more than 50 percent."),
    ("What is UpUpDownDown?",
     "His YouTube gaming channel, started in 2015 under the name Austin Creed. In August 2018 "
     "Guinness World Records named it the most subscribed-to celebrity video gaming channel, at 1.6 "
     "million subscribers. He also hosted G4 after its 2020 revival.",
     "UpUpDownDown is the YouTube gaming channel Xavier Woods started in 2015 as Austin Creed. In "
     "August 2018 Guinness World Records recognized it as the most subscribed-to celebrity video "
     "gaming channel."),
    ("Has Xavier Woods ever been a world champion?",
     "No. He has never held a singles world title in any promotion. His titles are tag and trios "
     "belts, plus the 2007 DSW Heavyweight Championship in WWE's developmental system and the 2021 "
     "King of the Ring.",
     "No. Xavier Woods has not held a singles world championship. His record is built on tag team "
     "titles, including 13 with The New Day, plus the 2021 King of the Ring."),
]

DATA = dict(
    slug="xavier-woods",
    name="Xavier Woods",
    realname="Austin Watson",
    epithet="Austin Creed",
    hook="Record, Titles & The New Day",
    art="xavier-woods",

    meta_desc=("Xavier Woods (Austin Creed in AEW): TNA tag champion as Consequences Creed, 13 WWE tag "
               "titles with The New Day, the trombone, King of the Ring 2021, UpUpDownDown, and his "
               "2026 AEW debut. Full sourced record."),
    og_desc=("Lethal Consequences, The New Day's 483-day reign, the trombone, King Woods, and a 2026 AEW "
             "debut as Austin Creed. Every row sourced."),
    tw_desc="Xavier Woods: TNA and 13-time WWE tag champion, 2021 King of the Ring, now Austin Creed in AEW.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2005",
    height_imp="5&#8242;11&#8243;",
    weight_lb="205",
    world_titles="0",
    vitals_tagline="Austin Creed",
    support_note="Games &middot; Watch &middot; Follow",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="WWE", title="WWE Alumni Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/xavier-woods"),
        dict(ic="2K", title="WWE 2K", sub="Playable from WWE 2K15 to 2K26", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="TNA tag champion &middot; 13 WWE tag titles &middot; King of the Ring 2021 &middot; now Austin Creed in AEW",
    hero_tag="Columbus, Georgia &middot; <em>TNA 2007&ndash;2010, WWE 2010&ndash;2026, AEW 2026&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, The New Level",
    now_tail=(" &middot; with Kofi and Swerve Strickland; trios champions from All In to WrestleDream, "
              "Texas Death rematch set for Full Gear"),
    hstats=[
        dict(value="13",   x=True,  label="WWE Tag Titles"),
        dict(value="483",  x=False, label="Day Tag Reign"),
        dict(value="1",    x=True,  label="TNA Tag Title"),
        dict(value="2021", x=False, label="King of the Ring"),
    ],
    ghost_link="From Consequences Creed in TNA to the trombone, the crown and back to Austin Creed",
    vlabel="Est. 2005 &middot; Columbus, Georgia",
    mono="XW",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Xavier Woods</b> was born Austin Watson in Columbus, Georgia, on September 4, 1986. He "
        "trained under Rob Adonis and wrestled his first part-time matches in 2005 as \"Awesome\" "
        "Austin Creed, a name built on Apollo Creed from Rocky. He graduated from Furman University "
        "in 2008 with degrees in psychology and philosophy. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2007</span>'
        '<span class="pull-cap">NWA Anarchy tag title in April, DSW title in July, TNA debut in October</span></span>'
        "In 2007 he won the NWA Anarchy tag title with Hayden Young and the last DSW Heavyweight "
        "Championship, where he first met Kofi Kingston.",

        'He debuted in <a href="/promotions/tna/">TNA</a> at Bound for Glory on October 14, 2007, '
        "teaming with Ron Killings as Rasheed Lucius Creed. By 2008 he was Consequences Creed. He "
        "teamed with Jay Lethal from August, and the pair joined The Front Line against the Main "
        "Event Mafia. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Lethal Consequences</span>'
        '<span class="pull-cap">TNA World Tag Team Champions, taped December 16, 2008</span></span>'
        "Lethal cashed in a Feast or Fired briefcase, and they beat Beer Money, Inc. for the TNA World "
        "Tag Team Championship on an Impact! taped December 16, 2008. Beer Money took the belts back "
        "at Genesis. TNA released him on March 29, 2010.",

        "Two points need care. First, the doctorate. WWE.com says he is working toward a Ph.D. in "
        "educational psychology, and no source checked for this page confirms it is finished. He "
        "holds two bachelor's degrees and a master's in psychology. Second, the tag count. Wikipedia "
        "credits him with 13 WWE tag titles, all with The New Day. Several were won by two members "
        "and shared with the third under the Freebird Rule, so he was not in every title match.",

        "WWE signed him in July 2010. He worked in FCW and NXT, then debuted on Raw on November 18, "
        "2013, beating 3MB with R-Truth. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">483</span>'
        '<span class="pull-cap">days as tag champions, August 23, 2015 to December 18, 2016</span></span>'
        'In 2014 he pitched a group to Big E and <a href="/wrestlers/kofi-kingston/">Kofi Kingston</a>. '
        '<a href="/tag-teams/the-new-day/">The New Day</a> debuted on November 28, 2014. He brought a '
        "trombone to the ring, kept playing it, and Vince McMahon let it stay. The group's second "
        "reign ran 483 days and broke Demolition's record.",

        "A torn Achilles on October 21, 2019 cost him a year. He came back on October 9, 2020 and won "
        "the SmackDown tag titles with Kingston that night. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">King Woods</span>'
        '<span class="pull-cap">beat Finn Balor for King of the Ring, October 21, 2021</span></span>'
        "On October 21, 2021 he beat Finn Balor at Crown Jewel to win King of the Ring and ruled as "
        "King Woods until March 2022. Away from the ring he built UpUpDownDown, the YouTube gaming "
        "channel Guinness named the most subscribed-to celebrity gaming channel in 2018.",

        "The last WWE years were tag runs and a turn. He and Kingston won the NXT Tag Team titles in "
        "December 2022 and the World Tag Team Championship at WrestleMania 41 on April 19, 2025. On "
        "December 2, 2024 they threw Big E out of the group. A shoulder injury kept him off TV from "
        "early 2026, and the exit was reported on May 2, 2026 as mutual.",

        'At All In London on August 30, 2026 he walked out at Wembley as Austin Creed. With Kofi as '
        'The New Level and Swerve Strickland, he won the <a href="/promotions/aew/">AEW</a> World '
        "Trios Championship in his debut. They held it 48 days and lost it to Hangman Page, Bandido and "
        "Brody King at WrestleDream on October 17. As of November 9, 2026 a Texas Death rematch is set "
        "for Full Gear in Phoenix.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["TNA", "WWE", "AEW"],
        promo_labels={"TNA": "TNA", "WWE": "WWE", "AEW": "AEW"},
        stats=[
            ("1&times;",  "TNA tag title"),
            ("13&times;", "WWE tag titles"),
            ("1&times;",  "King of the Ring"),
            ("1&times;",  "AEW trios title"),
            ("0",         "Singles world titles"),
            ("2026",      "Most recent match"),
        ],
        lead=("Every row here is sourced in the research file, from the 2007 TNA debut to the "
              "WrestleDream trios loss on October 17, 2026. It is a documented subset, not a career "
              "count, and no win&ndash;loss total is printed because none was verified. NXT rows are "
              "filed under WWE. New Day title rows count for him under the Freebird Rule; the "
              "stipulation says who wrestled when the source does. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("Six nights the career turns on. No Wrestling Observer rating was verified for any "
                    "of them, so none is quoted."),
    signature=[
        dict(rating="&mdash;", event="Impact! 2008", opponent="Beer Money, Inc.",
             stip="Lethal Consequences win the TNA World Tag Team titles"),
        dict(rating="&mdash;", event="SummerSlam 2015", opponent="Los Matadores, The Lucha Dragons & The Prime Time Players",
             stip="The New Day start a 483-day reign"),
        dict(rating="&mdash;", event="SmackDown 2017", opponent="The Usos",
             stip="Sin City Street Fight for the SmackDown tag titles"),
        dict(rating="&mdash;", event="Crown Jewel 2021", opponent="Finn Balor",
             stip="King of the Ring final"),
        dict(rating="&mdash;", event="WrestleMania 41", opponent="The War Raiders",
             stip="World Tag Team titles with Kingston"),
        dict(rating="&mdash;", event="All In London 2026", opponent="The Trios Roulette Royale field",
             stip="AEW debut as Austin Creed and the World Trios titles"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("13",  "WWE tag titles (Wikipedia count)"),
            ("483", "Longest tag reign (days)"),
            ("1",   "TNA World Tag Team title"),
            ("48",  "AEW trios reign (days)"),
        ],
        lead=("Tag and trios gold across five promotions, and one tournament crown. He has never held "
              "a singles world title. The WWE count follows Wikipedia and the Freebird Rule."),
        rows=[
            dict(ic="SD", name="SmackDown Tag Team Championship", count="7",
                 sub="All with The New Day, 2017&ndash;2020, a record. Includes the October 9, 2020 win "
                     "with Kingston over Cesaro and Shinsuke Nakamura on his return from a torn Achilles"),
            dict(ic="TT", name="WWE / Raw / World Tag Team Championship lineage", count="5",
                 sub="With The New Day &middot; the <b>483-day</b> reign from SummerSlam 2015 to December "
                     "18, 2016 &middot; the WrestleMania 41 win over The War Raiders on April 19, 2025, "
                     "lost June 30, 2025 after 72 days"),
            dict(ic="NX", name="NXT Tag Team Championship", count="1",
                 sub="With Kingston, December 10, 2022 at NXT Deadline over Pretty Deadly &middot; "
                     "completed the Tag Team Triple Crown, the third ever"),
            dict(ic="T", name="TNA World Tag Team Championship", count="1",
                 sub="With Jay Lethal as Lethal Consequences &middot; beat Beer Money, Inc. on Impact! "
                     "(taped December 16, 2008, aired January 8, 2009) &middot; lost at Genesis 2009"),
            dict(ic="A", name="AEW World Trios Championship", count="1",
                 sub="With Kofi and Swerve Strickland &middot; won in his AEW debut at All In London, "
                     "August 30, 2026 &middot; <b>48 days</b>, lost at WrestleDream on October 17, 2026"),
            dict(ic="K", name="King of the Ring", count="2021",
                 sub="Beat Finn Balor in the final at Crown Jewel, October 21, 2021"),
            dict(ic="F", name="FCW Florida Tag Team Championship", count="1",
                 sub="With Wes Brisco, won November 4, 2010, vacated December 1, 2010"),
            dict(ic="D", name="DSW Heavyweight Championship", count="1",
                 sub="Won the vacant title July 12, 2007, the last champion before Deep South Wrestling closed"),
            dict(ic="N", name="NWA Anarchy Tag Team Championship", count="1",
                 sub="With Hayden Young, April 7, 2007, Cornelia, Georgia"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Four teams. The longest lasted more than eleven years.",
        cards=[
            dict(era="NWA Anarchy &middot; 2007",
                 name="Creed and Hayden Young",
                 members="Austin Creed, Hayden Young",
                 desc="NWA Anarchy tag champions on April 7, 2007. Young texted him after the All In "
                      "debut in 2026."),
            dict(era="TNA &middot; 2008&ndash;2010",
                 name="Lethal Consequences",
                 members="Consequences Creed, Jay Lethal",
                 desc="First match August 7, 2008 against the Motor City Machineguns. Front Line "
                      "members and TNA World Tag Team Champions after beating Beer Money, Inc."),
            dict(era="WWE &middot; 2014&ndash;2026",
                 name="The New Day",
                 members="Xavier Woods, Big E, Kofi Kingston",
                 desc="Debuted November 28, 2014. A record 13 WWE tag reigns as a team and the 483-day "
                      "run. Woods and Kingston threw Big E out on December 2, 2024."),
            dict(era="AEW &middot; 2026&ndash;present",
                 name="The New Level",
                 members="Austin Creed, Kofi; with Swerve Strickland",
                 desc="The New Day's AEW name. Debuted and won the World Trios titles at All In London "
                      "on August 30, 2026, then lost them at WrestleDream on October 17."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Six names, one through-line: the gamer with a degree who kept his first name for last.",
        cards=[
            dict(mono="AC", era="Independents &middot; 2005&ndash;2007", name="\"Awesome\" Austin Creed",
                 desc="His first ring name, built on Apollo Creed from Rocky. He started using it at "
                      "about 17."),
            dict(mono="CC", era="TNA &middot; 2007&ndash;2010", name="Consequences Creed",
                 desc="Debuted as Rasheed Lucius Creed at Bound for Glory 2007. As Consequences Creed he "
                      "won the TNA tag titles with Jay Lethal."),
            dict(mono="XW", era="WWE &middot; 2010&ndash;2014", name="Xavier Woods",
                 desc="Named in FCW in 2010. A 1990s pop-culture fan in NXT, then a Raw debut with "
                      "R-Truth in November 2013."),
            dict(mono="ND", era="WWE &middot; 2014&ndash;2026", name="The New Day",
                 desc="Positivity, unicorn horns and a trombone. Heel in 2015, beloved by 2016, heel "
                      "again in December 2024."),
            dict(mono="KW", era="WWE &middot; 2021&ndash;2022", name="King Woods",
                 desc="Cape, crown and scepter after winning King of the Ring. Back to Xavier Woods on "
                      "March 25, 2022."),
            dict(mono="AC", era="AEW &middot; 2026&ndash;present", name="Austin Creed",
                 desc="His original name, announced as \"Awesome\" Austin Creed at Wembley, as one half "
                      "of The New Level."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A Georgia start, TNA, two WWE decades, and a return to his first name.",
        rows=[
            dict(year="2005", title="First matches",
                 desc="Debuts part-time in a promotion run by his trainer, Rob Adonis."),
            dict(year="2007", title="Three promotions",
                 desc="NWA Anarchy tag title April 7, DSW title July 12, TNA debut at Bound for Glory "
                      "October 14."),
            dict(year="2008", title="Consequences Creed",
                 desc="Returns as Consequences Creed on April 10, teams with Jay Lethal from August 7, "
                      "and wins the TNA tag titles on a December 16 taping."),
            dict(year="2009", title="Lethal Consequences",
                 desc="Loses the titles at Genesis and feuds with the Motor City Machineguns."),
            dict(year="2010", title="TNA to WWE",
                 desc="Released by TNA March 29, tours NJPW tournaments, wins the ECWA Super 8, and "
                      "signs with WWE in July."),
            dict(year="2012", title="NXT",
                 desc="NXT television debut against Leo Kruger on October 31."),
            dict(year="2013", title="Raw debut",
                 desc="Beats 3MB with R-Truth on November 18."),
            dict(year="2014", title="The New Day",
                 desc="WrestleMania XXX battle royal on April 6; The New Day debuts on November 28."),
            dict(year="2015&ndash;16", title="483 days",
                 desc="Launches UpUpDownDown, then the record 483-day tag reign from SummerSlam 2015 "
                      "to December 18, 2016."),
            dict(year="2017&ndash;19", title="SmackDown tag division",
                 desc="SmackDown title trades with The Usos, a Guinness record for UpUpDownDown in "
                      "2018, and a torn Achilles on October 21, 2019."),
            dict(year="2020", title="Return",
                 desc="Comes back October 9 and wins the SmackDown titles with Kingston that night."),
            dict(year="2021", title="King of the Ring",
                 desc="Loses the Raw titles at WrestleMania 37 and beats Finn Balor at Crown Jewel on "
                      "October 21."),
            dict(year="2022", title="Tag Team Triple Crown",
                 desc="King Woods ends March 25. NXT Tag Team titles with Kingston on December 10."),
            dict(year="2024", title="Heel turn",
                 desc="Throws Big E out of The New Day on the December 2 Raw."),
            dict(year="2025", title="WrestleMania 41",
                 desc="Wins the World Tag Team titles from The War Raiders on April 19 and holds them "
                      "until June 30."),
            dict(year="2026", title="WWE exit, AEW debut",
                 desc="Shoulder layoff from early in the year, exit reported May 2, AEW debut and trios "
                      "gold at All In London on August 30, title loss at WrestleDream on October 17."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams his record keeps running into.",
        cards=[
            dict(name="Beer Money, Inc.",
                 desc="Lethal Consequences took the TNA World Tag Team titles from Robert Roode and "
                      "James Storm, then lost them back at Genesis 2009."),
            dict(name="Motor City Machineguns",
                 desc="The first Lethal and Creed win, in August 2008, then a 2009 feud over tag wins "
                      "and the X Division title."),
            dict(name="The Usos",
                 desc="The 2017 SmackDown tag series, settled for a time in the Sin City Street Fight "
                      "on September 12."),
            dict(name="Cesaro",
                 desc="With Sheamus he ended the 483-day reign and took the titles at SmackDown 1000. "
                      "With Nakamura he lost them to Woods and Kingston on October 9, 2020."),
            dict(name="The Revival",
                 desc="Made Woods tap at Clash of Champions on September 15, 2019 to take the SmackDown "
                      "tag titles from him and Big E."),
            dict(name="Finn Balor",
                 desc="Lost the 2021 King of the Ring final to Woods. With JD McDonagh he took the World "
                      "Tag Team titles from The New Day on June 30, 2025."),
            dict(name="Hangman Adam Page",
                 desc="With Bandido and Brody King: lost the trios titles at All In, lost again at All "
                      "Out, won them back at WrestleDream. A Texas Death rematch is set for Full Gear."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="A gaming channel, a TV network, a book, a voice role and a decade of WWE games.",
        rows=[
            dict(when="2015&ndash;", title="UpUpDownDown", kind="YouTube",
                 desc="His gaming channel. Guinness record for the most subscribed-to celebrity gaming "
                      "channel in August 2018."),
            dict(when="2017", title="The Book of Booty", kind="Book",
                 desc="Written with Big E and Kofi Kingston."),
            dict(when="2017", title="2064: Read Only Memories", kind="Game",
                 desc="Voice of Vincent Mensah."),
            dict(when="2020&ndash;22", title="G4", kind="TV",
                 desc="Host after the network's 2020 revival, until it ended in 2022."),
            dict(when="2021", title="Escape the Undertaker", kind="Film",
                 desc="Netflix interactive film with The New Day, released October 5, 2021."),
            dict(when="2025", title="Dimension 20: Titan Takedown", kind="Web",
                 desc="Played Julius Mortem."),
            dict(when="2008&ndash;", title="Video games", kind="Game",
                 desc="TNA Impact! Cross the Line as Consequences Creed, then WWE 2K15 through WWE 2K26."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Records and firsts, each with the source rule that makes it true.",
        stats=[
            ("13",  "WWE tag reigns, New Day"),
            ("3rd", "Tag Team Triple Crown"),
            ("483", "Day Raw tag reign"),
        ],
        rows=[
            dict(name="483-day tag reign",
                 sub="August 23, 2015 to December 18, 2016. Passed Demolition's 478 days on July 22, 2016."),
            dict(name="Seven SmackDown tag titles",
                 sub="A record, with The New Day. The team's 13 WWE tag reigns are also a record."),
            dict(name="Tag Team Triple Crown",
                 sub="The third ever, completed with the NXT tag titles on December 10, 2022."),
            dict(name="King of the Ring 2021",
                 sub="Beat Finn Balor in the final at Crown Jewel on October 21, 2021."),
            dict(name="Guinness World Record",
                 sub="UpUpDownDown, most subscribed-to celebrity video gaming channel, August 2018."),
            dict(name="Title won in AEW debut",
                 sub="AEW World Trios Championship at All In London, August 30, 2026."),
        ],
        footnote=("No win-loss total appears here because none is verified. The 13 WWE tag titles are "
                  "Wikipedia's count under the Freebird Rule; the grouping is in the research file."),
    ),

    # ---------------------------------------------------------------- walk-out
    theme=dict(
        kicker="Entrance theme",
        since="AEW &middot; August 30, 2026",
        track="New Level",
        artist="A$AP Ferg",
        meta="The New Level's AEW entrance",
        note=("<b>Austin Creed and Kofi walked out at Wembley to A$AP Ferg's New Level</b>, which also "
              "gave the team its AEW name. The ring announcer called him \"Awesome\" Austin Creed. His "
              "WWE-era New Day theme credits were not verified, so no lineage is listed."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=A%24AP+Ferg+New+Level"),
            dict(svc="Spotify", sub="Search the track",
                 href="https://open.spotify.com/search/A%24AP%20Ferg%20New%20Level"),
            dict(svc="Wrestling Inc.", sub="The All In entrance",
                 href="https://www.wrestlinginc.com/2250118/awesome-austin-creed-announced-original-name-aew-all-in-2026-debut-kofi/"),
        ],
        foot=("Source: Wrestling Inc., September 3, 2026. No Spotify id was verified, so the band ships "
              "links only."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Xavier_Woods"),
        dict(k="Wikipedia", v="Lethal Consequences", href="https://en.wikipedia.org/wiki/Lethal_Consequences"),
        dict(k="WWE.com", v="Profile", href="https://www.wwe.com/superstars/xavier-woods"),
        dict(k="Wrestling Inc.", v="How the trombone joined The New Day",
             href="https://www.wrestlinginc.com/1327607/xavier-woods-details-trombone-became-part-new-day-wwe"),
        dict(k="POST Wrestling", v="WWE departure, May 2, 2026",
             href="https://www.postwrestling.com/2026/05/02/kofi-kingston-and-xavier-woods-depart-wwe/"),
        dict(k="Wrestling Inc.", v="Announced as \"Awesome\" Austin Creed at All In",
             href="https://www.wrestlinginc.com/2250118/awesome-austin-creed-announced-original-name-aew-all-in-2026-debut-kofi/"),
        dict(k="Wrestling Inc.", v="Texas Death match set for Full Gear, November 4, 2026",
             href="https://www.wrestlinginc.com/2307450/hangman-page-gives-in-texas-death-official-aew-full-gear/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/xavier-woods.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[dict(q=q, a=a, q_ld=q, a_ld=ald) for (q, a, ald) in _FAQ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Austin Watson"),
        dict(label="Born", value="September 4, 1986", sub="Columbus, Georgia &middot; age 40"),
        dict(label="Billed from", value="Atlanta, Ga.", sub="WWE.com"),
        dict(label="Height", value="5&#8242;11&#8243;", sub="180 cm &middot; WWE.com billing"),
        dict(label="Weight", value="205 lb", sub="93 kg &middot; WWE.com billing"),
        dict(label="College", value="Furman University", sub="Psychology and philosophy, 2008"),
        dict(label="Ph.D.", value="In progress", sub="Educational psychology, per WWE.com"),
        dict(label="Trained by", value="Rob Adonis"),
        dict(label="Debut", value="2005", sub="Part-time, for trainer Rob Adonis &middot; WWE Raw debut November 18, 2013"),
        dict(label="Last match", value="October 17, 2026",
             sub="L, AEW WrestleDream, Orlando, trios titles"),
        dict(label="Signature moves", value="Honor Roll", sub="Lost in the Woods &middot; Midnight Hour (WWE.com)"),
        dict(label="World titles", value="0", sub="Tag and trios titles only"),
        dict(label="Also known as", value="Austin Creed &middot; Consequences Creed &middot; King Woods"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1986-09-04",
    bornplace="Columbus, Georgia, U.S.",
    nationality="United States",
    alumni="Furman University",
    height_cm=180,
    weight_kg=93,
    ld=dict(
        alternateName=["Austin Watson", "Austin Creed", "Awesome Austin Creed", "Consequences Creed",
                       "Rasheed Lucius Creed", "Lucius Creed", "King Woods"],
        award=["TNA World Tag Team Championship (1 reign, with Jay Lethal)",
               "SmackDown Tag Team Championship (7 reigns, with The New Day)",
               "WWE, Raw and World Tag Team Championship lineage (5 reigns, with The New Day)",
               "NXT Tag Team Championship (1 reign, with Kofi Kingston, 2022)",
               "AEW World Trios Championship (1 reign, with Kofi and Swerve Strickland, 2026)",
               "King of the Ring (2021)",
               "FCW Florida Tag Team Championship (1 reign, with Wes Brisco)",
               "DSW Heavyweight Championship (1 reign)",
               "NWA Anarchy Tag Team Championship (1 reign, with Hayden Young)"],
        knowsAbout=["Professional wrestling", "WWE", "All Elite Wrestling", "TNA Wrestling",
                    "Tag team wrestling", "Video games"],
        description="Xavier Woods (Austin Watson) is an American professional wrestler from Columbus, "
                    "Georgia. He won the TNA World Tag Team Championship as Consequences Creed, 13 WWE "
                    "tag team titles with The New Day, and the 2021 King of the Ring. He left WWE in "
                    "2026 and, as of November 2026, wrestles for AEW as Austin Creed in The New Level "
                    "with Kofi.",
        sameAs=["https://en.wikipedia.org/wiki/Xavier_Woods",
                "https://www.wwe.com/superstars/xavier-woods"],
    ),
)
