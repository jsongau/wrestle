# -*- coding: utf-8 -*-
"""The Elite (NJPW / ROH 2016-2018, AEW 2019-present).

Built from data/the-elite.md. Every date below traces to a source key there.

Sourcing notes for anyone editing this file:

  * The group is ACTIVE as of 2026-11-30. build_factions.py requires a
    dissolved_iso that is later than founded_iso and emits it as the JSON-LD
    dissolutionDate. There is no honest dissolution date, so dissolved_iso is
    set to the as-of date (2026-11-30) and active=True is set as a flag for a
    template patch that drops dissolutionDate when the group is still running.
    The visible page never says the group ended.
  * Membership dates follow the Wikipedia member table and text. Cody Rhodes,
    Marty Scurll and Kota Ibushi have join dates that conflict between the
    article's text and its table; the page uses the text (October 30, 2018)
    and flags the rest in the .md.
  * Titles are counted only when the holder was in The Elite on the day the
    reign started. Excluded on purpose: the Bucks' IWGP Junior tag reign won
    January 4, 2016 (a day before the group), Cody's NWA title (won before he
    joined), Omega's 2025 International title and Perry's 2026 National title
    (both won while out of the group).
  * Page's September 30, 2026 appearance is a one-night reunion on the Tribute
    to Pac episode, not a rejoining. He is listed with that night as a third
    stint, worded as one night.
"""

DATA = dict(
    slug="the-elite",
    name="The Elite",
    alternate_names=["The Elite", "Bullet Club Elite"],
    promotion_full="All Elite Wrestling",
    brand="AEW &middot; NJPW &middot; ROH &middot; 2016&ndash;present",
    h1_a="The",
    h1_b="Elite",
    founded_iso="2016-01-05",
    dissolved_iso="2026-11-30",
    active=True,
    founding_location="NJPW New Year Dash, Tokyo",

    title="The Elite: Kenny Omega, the Young Bucks and AEW, 2016 to now | Wrestle Lore",
    meta_desc=("The Elite, from a Bullet Club subgroup in January 2016 to the founders of AEW. "
               "Every member and date, Being The Elite, the 2024 takeover, the 2025 reunion, "
               "every title reign and where the group stands in November 2026."),
    og_title="The Elite (NJPW, ROH, AEW, 2016 to present)",
    og_desc=("Kenny Omega and the Young Bucks took a subgroup of Bullet Club and turned it into a "
             "wrestling company. Members, titles, splits and reunions, dated."),
    tw_desc=("Omega, the Bucks, Hangman, Cole, Okada, Perry. Fourteen members in ten years, and a "
             "YouTube show that announced a promotion."),
    ld_page_name="The Elite: members, timeline, championships and status",
    ld_description=("Professional wrestling stable formed inside Bullet Club in New Japan Pro-Wrestling "
                    "on January 5, 2016 by Kenny Omega and the Young Bucks (Matt and Nick Jackson). "
                    "It left Bullet Club in October 2018, announced All Elite Wrestling on its YouTube "
                    "series Being The Elite on January 1, 2019, and remains active in AEW."),
    ld_knows=["Professional wrestling", "All Elite Wrestling", "New Japan Pro-Wrestling",
              "Bullet Club", "Being The Elite", "Tag team wrestling"],

    # ---- hero ----
    chips=[
        dict(html="<b>AEW</b> &middot; NJPW &middot; ROH", gold=False),
        dict(html="<b>Jan&nbsp;5, 2016</b> &ndash; <b>present</b>", gold=True),
        dict(html="<b>14</b> members", gold=False),
        dict(html="<b>23</b> title reigns", gold=False),
    ],
    lede=("Most stables are built by a promotion. The Elite built one. Kenny Omega and the Young "
          "Bucks started as a clique inside Bullet Club in January 2016. Three years later they "
          "announced All Elite Wrestling on their own YouTube show."),

    # ---- tale of the tape ----
    tape=[
        dict(label="Formed", value="January 5, 2016",
             sub="NJPW New Year Dash, when Omega ousted A.J. Styles from Bullet Club."),
        dict(label="Promotions", value="NJPW, ROH (2016&ndash;2018); AEW (2019&ndash;)"),
        dict(label="Leader", value='<a href="/wrestlers/kenny-omega/">Kenny Omega</a>',
             sub="Fired on screen by the Bucks March 6, 2024. Back since November 22, 2025."),
        dict(label="Current members", value="Omega, Matt Jackson, Nick Jackson, Jack Perry",
             sub="Wikipedia infobox, checked November 30, 2026."),
        dict(label="Members, all time", value="14"),
        dict(label="Title reigns counted", value="23",
             sub="Only reigns that began while the holder was in the group."),
        dict(label="Web series", value="Being The Elite (YouTube, from May 2016)"),
        dict(label="Status", value="Active",
             sub="The Bucks are reigning AEW World Tag Team Champions since September 26, 2026."),
    ],

    # ---- 01 overview ----
    overview_lead="What it is, how a clique became a company, and where it stands now.",
    stats=[("10", "years active"), ("14", "members"), ("23", "title reigns"),
           ("4", "Bucks AEW tag reigns"), ("2", "Omega AEW world reigns")],
    overview=[
        "The Elite is a wrestling stable founded on <b>January 5, 2016</b> by <b>Kenny Omega</b> and "
        "the Young Bucks, <b>Matt Jackson</b> and <b>Nick Jackson</b>. It began as a subgroup of "
        "Bullet Club in New Japan Pro-Wrestling, left Bullet Club in October 2018, and became the "
        "founding group of All Elite Wrestling. As of November 30, 2026 it is active in AEW with "
        "Omega, the Bucks and <b>Jack Perry</b>.",

        "The start was a takeover. On January 5, 2016, Omega ousted A.J. Styles from Bullet Club, and "
        "the Bucks have said they named The Elite that night without asking NJPW for permission. "
        "In May 2016 they launched <b>Being The Elite</b>, a YouTube series first shot and edited on "
        "an iPhone, with the members in full creative control. The show built an audience the "
        "promotions did not own, and that audience paid off at All In on <b>September 1, 2018</b>, "
        "which Cody Rhodes and the Bucks organized and sold out in 30 minutes.",

        "On <b>October 30, 2018</b> The Elite left Bullet Club, with Cody, Hangman Page, Marty Scurll "
        "and Kota Ibushi formally joining. On <b>January 1, 2019</b> an episode of Being The Elite "
        "announced AEW and its first event, Double or Nothing. From then the group was both a "
        "faction on television and the company's executive group off it, and its storylines kept "
        "turning on that overlap: Page's exile and return, the 2024 takeover in which the Bucks "
        "fired Omega and brought in Kazuchika Okada and Jack Perry, and the 2025 storyline that "
        "stripped the Bucks of their executive titles on screen.",

        "The current run dates from <b>Full Gear on November 22, 2025</b>, when the Bucks saved Omega "
        "from the Don Callis Family and embraced him. Since then Omega held the AEW World "
        "Championship for 53 days in 2026, Perry came back in May 2026, and the Bucks became the "
        "first four-time AEW World Tag Team Champions on <b>September 26, 2026</b>.",
    ],

    # ---- 02 members ----
    members_lead=("Fourteen members across ten years. Three founders, two exiles who came back, and "
                  "a 2024 heel line-up that removed the leader."),
    members_note=("<b>Not members:</b> Brandon Cutler and Michael Nakazawa appear on Being The Elite and "
                  "as close associates, not as members. Yujiro Takahashi and Chase Owens appear in one "
                  "member table with no dates and are left off this list until a dated source turns up."),
    members=[
        dict(name="Kenny Omega", slug="kenny-omega", ld_role="Leader and founder",
             dates="Jan 5, 2016 &ndash; Mar 6, 2024; Nov 22, 2025 &ndash; present",
             start_iso="2016-01-05",
             role="Leader &middot; founder",
             note=("Took over Bullet Club from A.J. Styles to start the group. Won the IWGP and AEW "
                   "world titles inside it. Fired on screen by the Bucks on March 6, 2024 and welcomed "
                   "back at Full Gear on November 22, 2025.")),
        dict(name="Matt Jackson", slug="matt-jackson", ld_role="Founder",
             dates="Jan 5, 2016 &ndash; present", start_iso="2016-01-05",
             role="Founder &middot; the Young Bucks",
             note=("Half of the Young Bucks and co-creator of Being The Elite. Co-organized All In in "
                   "2018 and was named an AEW executive vice president in January 2019.")),
        dict(name="Nick Jackson", slug="nick-jackson", ld_role="Founder",
             dates="Jan 5, 2016 &ndash; present", start_iso="2016-01-05",
             role="Founder &middot; the Young Bucks",
             note=("The other half of the Bucks. With Matt, a record four AEW World Tag Team "
                   "Championship reigns, the fourth won at All Out on September 26, 2026.")),
        dict(name="Hangman Page", slug="hangman-page", ld_role="Member",
             dates="Oct 30, 2018 &ndash; Aug 27, 2020; May 17, 2023 &ndash; Jul 24, 2024; one night Sep 30, 2026",
             start_iso="2018-10-30", end_iso="2024-07-24",
             role="Member &middot; the outsider",
             note=("Joined with the 2018 split from Bullet Club. Won the AEW tag titles with Omega, was "
                   "kicked out in August 2020, came back in May 2023, and left after Blood &amp; Guts "
                   "in July 2024. Teamed with the group for one night on September 30, 2026.")),
        dict(name="Cody Rhodes", slug="cody-rhodes", ld_role="Member",
             dates="Oct 30, 2018 &ndash; exit date unclear", start_iso="2018-10-30",
             role="Member &middot; All In co-organizer",
             note=("Organized All In with the Bucks and joined The Elite formally on October 30, 2018. "
                   "Later moved to his own Nightmare Family. Sources disagree on the dates.")),
        dict(name="Marty Scurll", ld_role="Member",
             dates="Oct 30, 2018 &ndash; Jan 4, 2019", start_iso="2018-10-30", end_iso="2019-01-04",
             role="Member &middot; the Villain",
             note=("Left Bullet Club with the group in October 2018. Stayed in Ring of Honor when the "
                   "rest of The Elite left it after Final Battle on December 15, 2018.")),
        dict(name="Kota Ibushi", ld_role="Member",
             dates="Oct 30, 2018 &ndash; Jan 4, 2019; Jul 2023 &ndash; Nov 15, 2023",
             start_iso="2018-10-30", end_iso="2023-11-15",
             role="Member &middot; Golden Lovers",
             note=("Omega's Golden Lovers partner. Teamed with the Bucks in the All In main event in "
                   "2018 and returned to the group for a short run in 2023.")),
        dict(name="Doc Gallows", ld_role="Member",
             dates="Jan 6, 2021 &ndash; Oct 23, 2021", start_iso="2021-01-06", end_iso="2021-10-23",
             role="Member &middot; the Good Brothers",
             sameAs=["https://en.wikipedia.org/wiki/Doc_Gallows"],
             note=("Joined with Karl Anderson during Omega's 2021 run across AEW and Impact "
                   "Wrestling.")),
        dict(name="Karl Anderson", ld_role="Member",
             dates="Jan 6, 2021 &ndash; Oct 23, 2021", start_iso="2021-01-06", end_iso="2021-10-23",
             role="Member &middot; the Good Brothers",
             sameAs=["https://en.wikipedia.org/wiki/Karl_Anderson"],
             note="Gallows's partner, in the group for the same ten months of 2021."),
        dict(name="Adam Cole", slug="adam-cole", ld_role="Member",
             dates="Sep 5, 2021 &ndash; Aug 3, 2022", start_iso="2021-09-05", end_iso="2022-08-03",
             role="Member &middot; the All Out debut",
             note=("Debuted in AEW at All Out on September 5, 2021 and joined on the spot. Split from "
                   "the group on his return from injury on August 3, 2022.")),
        dict(name="Bobby Fish", slug="bobby-fish", ld_role="Member",
             dates="Nov 10, 2021 &ndash; Aug 3, 2022", start_iso="2021-11-10", end_iso="2022-08-03",
             role="Member &middot; reDRagon",
             note="Cole's partner from the Undisputed Era. Left with Cole in August 2022."),
        dict(name="Kyle O'Reilly", slug="kyle-o-reilly", ld_role="Member",
             dates="Dec 22, 2021 &ndash; Aug 3, 2022", start_iso="2021-12-22", end_iso="2022-08-03",
             role="Member &middot; reDRagon",
             note="The third Undisputed Era alumnus. Left with Cole and Fish."),
        dict(name="Kazuchika Okada", slug="kazuchika-okada", ld_role="Member",
             dates="Mar 6, 2024 &ndash; Jun 21, 2025", start_iso="2024-03-06", end_iso="2025-06-21",
             role="Member &middot; the 2024 hire",
             note=("Omega's great NJPW rival, revealed as a member the night the Bucks fired Omega. Won "
                   "the AEW Continental title on March 20, 2024. Joined the Don Callis Family on June "
                   "21, 2025.")),
        dict(name="Jack Perry", ld_role="Member",
             dates="Apr 24, 2024 &ndash; Sep 20, 2025; May 2026 &ndash; present",
             start_iso="2024-04-24",
             role="Member &middot; the Scapegoat",
             sameAs=["https://en.wikipedia.org/wiki/Jack_Perry"],
             note=("Returned at Dynasty on April 21, 2024 to help the Bucks win the tag titles, then was "
                   "revealed as a member. Held the TNT title for 146 days. Turned on the Bucks at All "
                   "Out 2025 and rejoined in May 2026.")),
    ],

    # ---- 03 timeline ----
    timeline_lead=("Thirty-nine dated beats, from a Tokyo takeover to the Bucks' fourth tag title. "
                   "Days come from the sources listed at the bottom of the page."),
    timeline=[
        dict(when="Jan 5, 2016", title="Formation &middot; New Year Dash",
             desc="Kenny Omega ousts A.J. Styles from Bullet Club. The Young Bucks join him, and the "
                  "three call themselves The Elite."),
        dict(when="Feb 20, 2016", title="First title",
             desc="Omega and the Bucks win the NEVER Openweight 6-Man Tag Team Championship. They "
                  "hold it twice in 2016."),
        dict(when="May 2016", title="Being The Elite launches",
             desc="The YouTube series debuts, shot and edited on an iPhone, with the members in full "
                  "creative control."),
        dict(when="Aug 14, 2016", title="Omega wins the G1",
             desc="Omega beats Hirooki Goto in the G1 Climax 26 final, the first non-Japanese winner "
                  "of the tournament."),
        dict(when="Jan 4, 2017", title="Wrestle Kingdom 11",
             desc="Omega loses to Kazuchika Okada for the IWGP Heavyweight title. Dave Meltzer rates "
                  "it six stars."),
        dict(when="Jun 9, 2018", title="Dominion &middot; two belts in one night",
             desc="Omega beats Okada two falls to one for the IWGP Heavyweight Championship. The Bucks "
                  "win the IWGP Tag Team titles from Evil and Sanada."),
        dict(when="Sep 1, 2018", title="All In",
             desc="Cody Rhodes and the Bucks run their own show at the Sears Centre Arena near Chicago. "
                  "It sells out in 30 minutes."),
        dict(when="Oct 30, 2018", title="Leaving Bullet Club",
             desc="The Elite splits from Bullet Club. Cody, Hangman Page, Marty Scurll and Kota "
                  "Ibushi formally join."),
        dict(when="Dec 15, 2018", title="Leaving Ring of Honor",
             desc="Everyone but Scurll leaves ROH after Final Battle."),
        dict(when="Jan 1, 2019", title="AEW announced",
             desc="An episode of Being The Elite announces All Elite Wrestling and Double or Nothing."),
        dict(when="Jan 4, 2019", title="Omega's NJPW run ends",
             desc="Omega loses the IWGP Heavyweight title to Hiroshi Tanahashi at Wrestle Kingdom 13."),
        dict(when="May 25, 2019", title="Double or Nothing",
             desc="AEW's first event. At Fyter Fest that summer, Omega and the Bucks have their first "
                  "AEW match as The Elite, beating the Lucha Brothers and Laredo Kid."),
        dict(when="Jan 22, 2020", title="Omega and Page, tag champions",
             desc="Omega and Hangman Page win the AEW World Tag Team Championship. They hold it until "
                  "September 5, 2020."),
        dict(when="Feb 29, 2020", title="Revolution",
             desc="Omega and Page beat the Bucks. PWI and the Wrestling Observer name it the 2020 "
                  "Match of the Year."),
        dict(when="Aug 27, 2020", title="Page kicked out",
             desc="The Bucks remove Page from the group."),
        dict(when="Nov 7, 2020", title="Bucks win AEW gold",
             desc="The Bucks take the AEW tag titles from FTR at Full Gear and hold them for 302 days."),
        dict(when="Dec 2, 2020", title="Omega, world champion",
             desc="Omega beats Jon Moxley at Winter Is Coming. His reign lasts 346 days and adds the "
                  "Impact World title in April 2021."),
        dict(when="Jan 6, 2021", title="The Good Brothers join",
             desc="Doc Gallows and Karl Anderson come in during Omega's run across AEW and Impact."),
        dict(when="Sep 5, 2021", title="Adam Cole arrives",
             desc="Cole debuts at All Out and joins on the spot. Bobby Fish and Kyle O'Reilly follow by "
                  "December."),
        dict(when="Nov 13, 2021", title="Page beats Omega",
             desc="Hangman Page wins the AEW World Championship from Omega at Full Gear."),
        dict(when="Aug 3, 2022", title="Cole's group splits off",
             desc="Cole returns from a concussion and splits from The Elite with Fish and O'Reilly."),
        dict(when="Sep 4, 2022", title="Inaugural trios champions",
             desc="Omega and the Bucks win the first AEW World Trios Championship at All Out. The "
                  "titles are vacated on September 7 after a backstage altercation."),
        dict(when="Jan 11, 2023", title="Trios titles regained",
             desc="The Elite win a best-of-seven series over Death Triangle four matches to three. "
                  "They lose the belts to House of Black at Revolution on March 5."),
        dict(when="May 17, 2023", title="Page returns",
             desc="Hangman Page rejoins the group."),
        dict(when="Mar 6, 2024", title="The takeover",
             desc="The Bucks take control, fire Omega on screen and reveal Kazuchika Okada as a member. "
                  "Two weeks later Okada wins the AEW Continental title."),
        dict(when="Apr 21, 2024", title="Dynasty",
             desc="Jack Perry returns to help the Bucks beat FTR in a ladder match for the vacant AEW "
                  "tag titles. They hold them for 192 days."),
        dict(when="Apr 24, 2024", title="Perry joins",
             desc="Perry is revealed as a member, and The Elite attack Tony Khan on Dynamite."),
        dict(when="Jul 24, 2024", title="Page leaves again",
             desc="Page walks away after Blood &amp; Guts."),
        dict(when="Jun 21, 2025", title="Okada leaves",
             desc="Okada joins the Don Callis Family."),
        dict(when="Jul 12, 2025", title="All In: Texas",
             desc="The Bucks lose to Will Ospreay and Swerve Strickland and lose their executive vice "
                  "president titles in the storyline."),
        dict(when="Sep 20, 2025", title="Perry turns",
             desc="At All Out, Perry attacks the Bucks and reforms Jurassic Express with Luchasaurus."),
        dict(when="Nov 22, 2025", title="Reunion at Full Gear",
             desc="The Bucks and Josh Alexander beat Omega and Jurassic Express. When Alexander and the "
                  "Callis Family attack, the Bucks make the save and embrace Omega."),
        dict(when="Dec 15, 2025", title="Back as a trio",
             desc="Omega and the Bucks beat Konosuke Takeshita, Hechicero and Okada at Holiday Bash."),
        dict(when="May 24, 2026", title="Perry is back",
             desc="Perry quietly rejoins in May. At Double or Nothing all four are on Chris Jericho's "
                  "winning Stadium Stampede team."),
        dict(when="Jul 8, 2026", title="Omega's second world title",
             desc="Omega beats MJF at Beach Break. He loses the title to Will Ospreay at All In: London "
                  "on August 30, after 53 days."),
        dict(when="Sep 26, 2026", title="Four-time tag champions",
             desc="The Bucks win a three-way ladder match at All Out over Adam Copeland and Christian "
                  "Cage and FTR, the first team to hold the AEW tag titles four times."),
        dict(when="Sep 30, 2026", title="A Tribute to Pac",
             desc="PAC died on September 27, 2026, at 40. On the tribute episode of Dynamite, Omega, "
                  "the Bucks and Page team for one night and beat the Don Callis Family."),
        dict(when="Oct 17, 2026", title="WrestleDream",
             desc="The Bucks retain against Kevin Knight and Kyle Fletcher."),
        dict(when="Nov 14, 2026", title="Full Gear",
             desc="The Bucks retain the tag titles against Mark Davis and Jake Doyle in Phoenix."),
    ],

    # ---- 04 championships ----
    titles_lead=("Twenty-three reigns that began while the holder was in The Elite, in the order they "
                 "were won."),
    titles_note=("Not counted: the Bucks' IWGP Junior tag reign won January 4, 2016, one day before "
                 "the group formed; Cody's NWA World title, won at All In before he joined; Omega's "
                 "2025 International title and Perry's 2026 National title, both won while they were "
                 "out of the group; the Good Brothers' Impact tag reigns and Omega's AAA Mega title, "
                 "which have no day-precise dates in the sources used. Okada's Continental reign ran "
                 "647 days in total and ended after he had left. Day counts are the sources' figures."),
    titles=[
        dict(ic="&#9819;", name="NEVER Openweight 6-Man Tag Team Championship",
             sub="<b>Omega and the Bucks</b> &middot; February 20 to April 10, 2016.",
             count="1", unit="reign"),
        dict(ic="&#9819;", name="NEVER Openweight 6-Man Tag Team Championship",
             sub="<b>Omega and the Bucks</b> &middot; May 3 to July 3, 2016.",
             count="1", unit="reign"),
        dict(ic="&#9819;", name="IWGP Junior Heavyweight Tag Team Championship",
             sub="<b>The Young Bucks</b> &middot; June 19, 2016 to January 4, 2017.",
             count="1", unit="reign"),
        dict(ic="&#9819;", name="ROH World Tag Team Championship",
             sub="<b>The Young Bucks</b> &middot; September 30, 2016 to March 4, 2017.",
             count="1", unit="reign"),
        dict(ic="&#9819;", name="ROH World Tag Team Championship",
             sub="<b>The Young Bucks</b> &middot; April 1, 2017 to September 2017, lost to the Motor "
                 "City Machine Guns.",
             count="1", unit="reign"),
        dict(ic="&#9819;", name="IWGP Junior Heavyweight Tag Team Championship",
             sub="<b>The Young Bucks</b> &middot; June 11 to August 13, 2017.",
             count="1", unit="reign"),
        dict(ic="&#9819;", name="IWGP Junior Heavyweight Tag Team Championship",
             sub="<b>The Young Bucks</b> &middot; won January 4, 2018 from Roppongi 3K.",
             count="24", unit="days"),
        dict(ic="&#9733;", name="IWGP Heavyweight Championship",
             sub="<b>Kenny Omega</b> &middot; June 9, 2018 to January 4, 2019. Beat Okada at Dominion, "
                 "lost to Hiroshi Tanahashi at Wrestle Kingdom 13.",
             count="209", unit="days"),
        dict(ic="&#9819;", name="IWGP Tag Team Championship",
             sub="<b>The Young Bucks</b> &middot; won June 9, 2018 at Dominion from Evil and Sanada.",
             count="1", unit="reign"),
        dict(ic="&#9819;", name="AEW World Tag Team Championship",
             sub="<b>Omega and Hangman Page</b> &middot; January 22 to September 5, 2020.",
             count="1", unit="reign"),
        dict(ic="&#9819;", name="AEW World Tag Team Championship",
             sub="<b>The Young Bucks</b> &middot; November 7, 2020 to September 5, 2021. Won from FTR "
                 "at Full Gear, lost to the Lucha Brothers at All Out.",
             count="302", unit="days"),
        dict(ic="&#9733;", name="AEW World Championship",
             sub="<b>Kenny Omega</b> &middot; December 2, 2020 to November 13, 2021. Won from Jon "
                 "Moxley, lost to Hangman Page.",
             count="346", unit="days"),
        dict(ic="&#9733;", name="Impact World Championship",
             sub="<b>Kenny Omega</b> &middot; April 25 to August 13, 2021. Won from Rich Swann at "
                 "Rebellion, lost to Christian Cage.",
             count="1", unit="reign"),
        dict(ic="&#9819;", name="AEW World Tag Team Championship",
             sub="<b>The Young Bucks</b> &middot; won June 15, 2022 in a ladder match against Jurassic "
                 "Express.",
             count="28", unit="days"),
        dict(ic="&#9819;", name="AEW World Trios Championship",
             sub="<b>Omega and the Bucks</b> &middot; inaugural champions September 4, 2022 at All "
                 "Out. Vacated September 7, 2022.",
             count="1", unit="reign"),
        dict(ic="&#9819;", name="AEW World Trios Championship",
             sub="<b>Omega and the Bucks</b> &middot; January 11 to March 5, 2023. Won a best-of-seven "
                 "over Death Triangle, lost to House of Black.",
             count="53", unit="days"),
        dict(ic="&#9819;", name="ROH World Six-Man Tag Team Championship",
             sub="<b>The Bucks and Hangman Page</b> &middot; 2023, lost to Mogul Embassy on November "
                 "1, 2023.",
             count="1", unit="reign"),
        dict(ic="&#9733;", name="AEW Continental Championship",
             sub="<b>Kazuchika Okada</b> &middot; won March 20, 2024 from Eddie Kingston in Toronto. He "
                 "left the group on June 21, 2025 and lost the title to Jon Moxley on December 27, "
                 "2025.",
             count="647", unit="days"),
        dict(ic="&#9819;", name="AEW World Tag Team Championship",
             sub="<b>The Young Bucks</b> &middot; April 21 to October 30, 2024. Won the Dynasty ladder "
                 "final over FTR, lost to Private Party.",
             count="192", unit="days"),
        dict(ic="&#9733;", name="AEW TNT Championship",
             sub="<b>Jack Perry</b> &middot; June 30 to November 23, 2024. Won a ladder match at "
                 "Forbidden Door, lost to Daniel Garcia at Full Gear.",
             count="146", unit="days"),
        dict(ic="&#9819;", name="IWGP Tag Team Championship",
             sub="<b>The Young Bucks</b> &middot; January 5 to February 11, 2025. Won the vacant titles "
                 "at Wrestle Dynasty, lost to Tetsuya Naito and Hiromu Takahashi.",
             count="37", unit="days"),
        dict(ic="&#9733;", name="AEW World Championship",
             sub="<b>Kenny Omega</b> &middot; July 8 to August 30, 2026. Beat MJF at Beach Break, lost "
                 "to Will Ospreay at All In: London.",
             count="53", unit="days"),
        dict(ic="&#9819;", name="AEW World Tag Team Championship",
             sub="<b>The Young Bucks</b> &middot; won September 26, 2026 at All Out. Current champions "
                 "as of November 30, 2026.",
             count="65", unit="days"),
    ],

    # ---- 05 moments ----
    moments_lead="Six nights that explain the group.",
    moments=[
        dict(year="2016", kind="New Year Dash", title="The takeover",
             desc="<b>January 5, 2016</b>. Omega pushes A.J. Styles out of Bullet Club and the Bucks "
                  "stand with him. The Elite starts as a name nobody at NJPW signed off on."),
        dict(year="2018", kind="Dominion", title="Omega vs Okada, two out of three falls",
             desc="<b>June 9, 2018</b>. Omega finally beats Okada for the IWGP Heavyweight title. "
                  "Dave Meltzer gives it seven stars, the first match he rated that high."),
        dict(year="2018", kind="All In", title="The show they ran themselves",
             desc="<b>September 1, 2018</b>. Cody and the Bucks sell out an arena near Chicago in 30 "
                  "minutes with no promotion behind them. AEW is announced four months later."),
        dict(year="2020", kind="Revolution", title="Omega and Page vs the Bucks",
             desc="<b>February 29, 2020</b>. Two halves of The Elite wrestle for the AEW tag titles, "
                  "and the match is named 2020 Match of the Year by PWI and the Observer."),
        dict(year="2025", kind="Full Gear", title="The reunion",
             desc="<b>November 22, 2025</b>. After beating Omega in a $1,000,000 match, the Bucks turn "
                  "and save him from the Don Callis Family. The original three embrace for the first "
                  "time since 2024."),
        dict(year="2026", kind="Dynamite", title="A Tribute to Pac",
             desc="<b>September 30, 2026</b>. Three days after PAC's death, Omega, both Bucks and "
                  "Hangman Page team for one night. Omega pins Trent Beretta with the One-Winged "
                  "Angel."),
    ],

    # ---- 06 legacy / status ----
    legacy_lead="Status as of November 30, 2026, and what the group changed.",
    legacy=[
        "<b>Status:</b> The Elite is active in AEW. The Wikipedia infobox lists Kenny Omega as leader "
        "with Matt Jackson, Nick Jackson and Jack Perry as members. The Bucks are the reigning AEW "
        "World Tag Team Champions, a reign that began at All Out on September 26, 2026 and survived "
        "Full Gear on November 14. Hangman Page is not a member; his September 30 appearance was "
        "billed as one night, and on the November 18 Dynamite he was wrestling in the Continental "
        "Classic on his own.",

        "The bigger change is structural. Before The Elite, a wrestler's audience belonged to the "
        "promotion that put them on television. Being The Elite let a group of wrestlers build and "
        "own an audience on YouTube, prove it at the box office with All In, and turn it into a "
        "company. AEW was announced on their show, not at a press conference.",

        "Inside the ring, the group's history is a list of splits that became main events: Page "
        "against Omega for the world title in 2021, the Bucks firing Omega in 2024, Perry turning on "
        "the Bucks in 2025, and the reunion that followed. The faction never stayed the same for "
        "long, and the turnover is a large part of why people kept watching.",
    ],
    after=[
        dict(era="Since Nov 2025", name="Kenny Omega",
             desc="Back in the group. AEW World Champion July 8 to August 30, 2026. Booked in a "
                  "three-way at NJPW Power Struggle on November 3, 2026."),
        dict(era="Current champions", name="The Young Bucks",
             desc="Fourth AEW World Tag Team Championship reign since September 26, 2026, the record "
                  "for that title."),
        dict(era="Since May 2026", name="Jack Perry",
             desc="Rejoined after holding the AEW National title from March 15 to May 9, 2026. Lost to "
                  "Samoa Joe on the November 18, 2026 Dynamite."),
        dict(era="Left Jul 2024", name="Hangman Page",
             desc="Two-time AEW World Champion outside the group. In the 2026 Continental Classic."),
        dict(era="Left Jun 2025", name="Kazuchika Okada",
             desc="Joined the Don Callis Family and became AEW's first Unified Champion at All In: "
                  "Texas in July 2025."),
        dict(era="Left Aug 2022", name="Adam Cole",
             desc="Split from the group with Bobby Fish and Kyle O'Reilly on August 3, 2022."),
    ],

    # ---- 07 faq ----
    faq_lead="",
    faq=[
        dict(q="When was The Elite formed?",
             a="On <b>January 5, 2016</b>, at NJPW's New Year Dash, when Kenny Omega ousted A.J. Styles "
               "from Bullet Club. The Young Bucks have said they named the group that night without "
               "asking NJPW for permission.",
             q_ld="When was The Elite formed?",
             a_ld="The Elite was formed on January 5, 2016 at NJPW New Year Dash, when Kenny Omega "
                  "ousted A.J. Styles from Bullet Club and aligned with the Young Bucks, Matt and Nick "
                  "Jackson."),
        dict(q="Who is in The Elite right now?",
             a="As of November 30, 2026: <b>Kenny Omega</b> (leader), <b>Matt Jackson</b>, <b>Nick "
               "Jackson</b> and <b>Jack Perry</b>. Hangman Page teamed with them for one night on "
               "September 30, 2026 but is not listed as a member.",
             q_ld="Who is in The Elite in 2026?",
             a_ld="As of November 30, 2026, The Elite is Kenny Omega as leader, Matt Jackson, Nick "
                  "Jackson and Jack Perry. Hangman Page teamed with the group for one night on "
                  "September 30, 2026 but is not a member."),
        dict(q="Is The Elite the same thing as Bullet Club?",
             a="It started inside Bullet Club. From January 2016 to October 2018 The Elite was a "
               "subgroup of it. On <b>October 30, 2018</b> the group split from Bullet Club, and Matt "
               "Jackson confirmed the break that day on the Talk is Jericho podcast.",
             q_ld="Is The Elite part of Bullet Club?",
             a_ld="The Elite began as a subgroup of Bullet Club in January 2016 and split from it on "
                  "October 30, 2018, a break Matt Jackson confirmed on the Talk is Jericho podcast."),
        dict(q="Did The Elite start AEW?",
             a="The group was at the center of it. Cody Rhodes and the Bucks organized All In on "
               "September 1, 2018, and an episode of Being The Elite announced All Elite Wrestling on "
               "<b>January 1, 2019</b>. Cody and the Bucks signed as executive vice presidents with "
               "Tony Khan as president.",
             q_ld="Did The Elite start AEW?",
             a_ld="All Elite Wrestling was announced on the Being The Elite YouTube series on January "
                  "1, 2019, after Cody Rhodes and the Young Bucks organized All In on September 1, "
                  "2018. Cody and the Bucks became executive vice presidents and Tony Khan became "
                  "president."),
        dict(q="Why did the Young Bucks kick Kenny Omega out of The Elite?",
             a="It was a storyline. On the <b>March 6, 2024</b> Dynamite the Bucks took control of the "
               "group, fired Omega, suspended Page and revealed Kazuchika Okada as a member. Jack "
               "Perry joined on April 24, 2024. Omega came back at Full Gear on November 22, 2025.",
             q_ld="Why did the Young Bucks kick Kenny Omega out of The Elite?",
             a_ld="In a March 6, 2024 storyline on AEW Dynamite, the Young Bucks took control of The "
                  "Elite, fired Kenny Omega and introduced Kazuchika Okada. Omega reunited with the "
                  "Bucks at Full Gear on November 22, 2025."),
        dict(q="How did The Elite reunite with Kenny Omega?",
             a="At <b>Full Gear on November 22, 2025</b> the Bucks and Josh Alexander beat Omega and "
               "Jurassic Express in a $1,000,000 match. Alexander and the Don Callis Family then "
               "attacked Omega, the Bucks came back to save him, and the three embraced.",
             q_ld="How did The Elite reunite with Kenny Omega?",
             a_ld="At AEW Full Gear on November 22, 2025, after the Young Bucks and Josh Alexander beat "
                  "Kenny Omega and Jurassic Express, Alexander and the Don Callis Family attacked "
                  "Omega and the Bucks made the save, reuniting the original three."),
        dict(q="What championships has The Elite won?",
             a="Twenty-three reigns began while the holder was in the group. The biggest are Omega's "
               "IWGP Heavyweight title (2018) and two AEW World titles (2020 and 2026), the first two "
               "AEW World Trios reigns, and four of the Bucks' AEW tag reigns, including the "
               "current one.",
             q_ld="What championships has The Elite won?",
             a_ld="Members of The Elite started 23 title reigns while in the group, including Kenny "
                  "Omega's IWGP Heavyweight Championship in 2018, his AEW World Championship reigns "
                  "in 2020 and 2026, two AEW World Trios Championship reigns, and four AEW World Tag "
                  "Team Championship reigns by the Young Bucks."),
        dict(q="What is Being The Elite?",
             a="A YouTube series the group launched in <b>May 2016</b>, first shot and edited on an "
               "iPhone, with the members in full creative control. It announced AEW in 2019, went on "
               "hiatus in 2023, and returned in August 2025 with the focus on the Bucks.",
             q_ld="What is Being The Elite?",
             a_ld="Being The Elite is a YouTube series created by The Elite in May 2016, originally "
                  "shot and edited on an iPhone. It announced AEW in 2019, went on hiatus after "
                  "October 2023 and returned in August 2025."),
        dict(q="Was Adam Cole in The Elite?",
             a="Yes, for eleven months. He joined on his AEW debut at All Out on <b>September 5, "
               "2021</b>, Bobby Fish and Kyle O'Reilly followed, and all three split from the group "
               "on August 3, 2022.",
             q_ld="Was Adam Cole a member of The Elite?",
             a_ld="Adam Cole joined The Elite on his AEW debut at All Out on September 5, 2021 and "
                  "split from the group on August 3, 2022, along with Bobby Fish and Kyle O'Reilly."),
    ],

    # ---- 08 sources ----
    sources_lead="Every date on this page traces to one of these.",
    sources_note=("Where sources disagree, the fact file data/the-elite.md records both readings. "
                  "The member join dates for Cody Rhodes, Marty Scurll and Kota Ibushi are the main "
                  "case."),
    sources=[
        dict(k="Wikipedia", v="The Elite (professional wrestling)",
             href="https://en.wikipedia.org/wiki/The_Elite_(professional_wrestling)"),
        dict(k="Wikipedia", v="The Young Bucks",
             href="https://en.wikipedia.org/wiki/The_Young_Bucks"),
        dict(k="Wikipedia", v="Jack Perry",
             href="https://en.wikipedia.org/wiki/Jack_Perry"),
        dict(k="Wikipedia", v="AEW Continental Championship",
             href="https://en.wikipedia.org/wiki/AEW_Continental_Championship"),
        dict(k="Wrestling Inc.", v="The Elite reunite on the Tribute to Pac Dynamite",
             href="https://www.wrestlinginc.com/2274153/aew-dynamite-elite-reunite-don-callis-family-pac-tribute/"),
        dict(k="Wrestling Inc.", v="Young Bucks become four-time tag champions at All Out 2026",
             href="https://wrestlinginc.com/2269980/aew-all-out-2026-young-bucks-ladder-match-four-time-tag-team-champions/"),
        dict(k="Wrestling Inc.", v="Young Bucks retain at WrestleDream 2026",
             href="https://www.wrestlinginc.com/2289663/aew-wrestledream-2026-young-bucks-world-tag-titles-don-callis-family/"),
        dict(k="Sports Illustrated", v="AEW Dynamite results, November 18, 2026",
             href="https://www.si.com/fannation/wrestling/aew/aew-dynamite-results-nov18"),
        dict(k="Wrestling Inc.", v="Omega booked for NJPW Power Struggle 2026",
             href="https://www.wrestlinginc.com/2285416/aew-njpw-power-struggle-2026-kenny-omega-jon-moxley-matches-announced/"),
        dict(k="POST Wrestling", v="All In: London 2026, Ospreay takes the title",
             href="https://www.postwrestling.com/2026/08/30/aew-all-in-london-2026-results-will-ospreay-takes-aew-world-title-off-rival-kenny-omega-at-wembley-stadium/"),
        dict(k="ABC30", v="Benjamin Satterley (PAC) dies",
             href="https://abc30.com/post/benjamin-satterley-death-wrestler-known-pac-dies-day-aew-competition-chicago/19883443/"),
        dict(k="Fightful", v="Okada wins the Continental title, March 20, 2024",
             href="https://www.fightful.com/wrestling/kazuchika-okada-defeats-eddie-kingston-wins-aew-continental-championship-320-aew-dynamite"),
    ],

    # ---- outbound cross-links ----
    explore=[
        dict(href="/tag-teams/the-young-bucks/", name="The Young Bucks"),
        dict(href="/factions/bullet-club/", name="Bullet Club"),
        dict(href="/wrestlers/kenny-omega/", name="Kenny Omega"),
        dict(href="/wrestlers/hangman-page/", name="Hangman Page"),
        dict(href="/wrestlers/kazuchika-okada/", name="Kazuchika Okada"),
        dict(href="/titles/aew-world-championship/", name="AEW World Championship"),
        dict(href="/titles/iwgp-heavyweight-championship/", name="IWGP Heavyweight Championship"),
        dict(href="/factions/", name="All factions"),
    ],
)
