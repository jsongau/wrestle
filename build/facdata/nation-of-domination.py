# -*- coding: utf-8 -*-
"""The Nation of Domination (WWF, 1996-1998).

Sourcing notes (full sourced file: data/nation-of-domination.md):

  * Dates come from the Wikipedia article's member table and body. Debut is
    Survivor Series, November 17, 1996; the end is November 28, 1998, which a
    November 2025 Fightful piece also uses ("November 1996 to November 1998").
  * Wikipedia's infobox also shows December 15, 1996 for the first Nation.
    The body makes that Crush's join date, so it is used that way here.
  * The Rock's Intercontinental reign is his second career reign (WWE's count)
    and the only one he held as a Nation member. Both statements are on the
    page so the two counts cannot be read as a contradiction.
  * Ahmed Johnson's storyline firing used a racial-loyalty insult. The page
    says he was fired and why WWF reportedly wanted him off TV, and does not
    repeat the line (TV-PG).
  * D'Lo Brown's page is being built in parallel at /wrestlers/d-lo-brown/.
    The member card carries the slug; link_for stats the disk, so it stays
    plain text until that page lands and becomes a link on the next build.
"""

DATA = dict(
    slug="nation-of-domination",
    name="The Nation of Domination",
    alternate_names=["Nation of Domination", "The Nation", "NOD"],
    promotion_full="World Wrestling Federation",
    brand="WWF &middot; 1996&ndash;1998",
    h1_a="The Nation of",
    h1_b="Domination",
    founded_iso="1996-11-17",
    dissolved_iso="1998-11-28",
    founding_location="Madison Square Garden, New York",

    title="The Nation of Domination: members, timeline, titles, 1996-1998 | Wrestle Lore",
    meta_desc=("The Nation of Domination, Faarooq's WWF stable from Survivor Series 1996 to "
               "November 1998. Every member from PG-13 to Owen Hart, The Rock's takeover, the DX "
               "feud, the titles it held and how it fell apart."),
    og_title="The Nation of Domination (WWF, 1996-1998)",
    og_desc=("Faarooq built it, fired half of it, and lost it to a young heel he had recruited "
             "eight months earlier. The Rock's first stable, file by file."),
    tw_desc=("Faarooq, Crush, Savio, Kama, D'Lo, The Rock, Mark Henry, Owen Hart. Four line-ups "
             "in two years, and the stable that made The Rock."),
    ld_page_name="The Nation of Domination: members, timeline and championships",
    ld_description=("Professional wrestling stable in the World Wrestling Federation, active from "
                    "November 17, 1996 to November 28, 1998, founded by Faarooq and later led by "
                    "The Rock, with members including D'Lo Brown, Kama Mustafa, Mark Henry, "
                    "Owen Hart, Crush and Savio Vega."),
    ld_knows=["Professional wrestling", "WWF Raw", "Attitude Era", "The Rock", "Faarooq"],

    chips=[
        dict(html="<b>WWF</b> &middot; Raw", gold=False),
        dict(html="<b>Nov&nbsp;17, 1996</b> &ndash; <b>Nov&nbsp;28, 1998</b>", gold=True),
        dict(html="<b>12</b> members", gold=False),
        dict(html="<b>3</b> title reigns", gold=False),
    ],
    lede=("Faarooq founded the Nation at Survivor Series 1996 and rebuilt it twice. The third "
          "time, the new man he had brought in took it from him."),

    tape=[
        dict(label="Promotion", value="WWF (Raw)"),
        dict(label="Active", value="Nov 17, 1996 &ndash; Nov 28, 1998",
             sub="Debut at Survivor Series in Madison Square Garden. Official end per Wikipedia."),
        dict(label="Founder", value='<a href="/wrestlers/ron-simmons/">Faarooq</a>',
             sub="Led it until March 30, 1998, when he was expelled."),
        dict(label="Second leader", value='<a href="/wrestlers/the-rock/">The Rock</a>',
             sub="Took over the night after WrestleMania XIV."),
        dict(label="Members", value="12",
             sub="Counting the manager Clarence Mason and both members of PG-13."),
        dict(label="Line-ups", value="4",
             sub="Original, the June 1997 rebuild, The Rock's Nation, and a final Brown and Henry tag team."),
        dict(label="Title reigns", value="3",
             sub="One Intercontinental (The Rock), two European (D'Lo Brown)."),
        dict(label="Hall of Famers", value="3",
             sub="Faarooq 2012, The Godfather 2016, Mark Henry 2018."),
    ],

    overview_lead="Four line-ups in two years. The last one belonged to The Rock.",
    stats=[("2", "years active"), ("12", "members"), ("4", "line-ups"),
           ("3", "title reigns"), ("265", "days IC champion")],
    overview=[
        "The Nation of Domination was a WWF stable that ran from <b>November 17, 1996</b> to "
        "<b>November 28, 1998</b>. <b>Faarooq</b> (Ron Simmons) founded it, debuting at Survivor "
        "Series 1996 in Madison Square Garden with the manager <b>Clarence Mason</b> and the "
        "bodyguards <b>PG-13</b> at ringside. It was presented as a militant movement with Faarooq "
        "at its head. Over two years it went through four "
        "line-ups, and its best-known member was the young heel who took it from its founder: "
        "<b>The Rock</b>.",

        "The first Nation added <b>Crush</b> in December 1996 and <b>Savio Vega</b> in January "
        "1997, when Vega turned on his partner Ahmed Johnson. It lost the Chicago Street Fight at "
        "WrestleMania 13 to Johnson and the Legion of Doom. On the <b>June 9, 1997</b> Raw Faarooq "
        "fired almost everyone. A week later he unveiled a rebuilt group with <b>Kama Mustafa</b> "
        "and, in a surprise, Ahmed Johnson himself. The men he fired formed rival gangs. Crush led "
        "the Disciples of Apocalypse and Vega led Los Boricuas, and the three groups spent the "
        "summer in what the WWF billed as the Gang Wars.",

        "Johnson was gone by August. The replacement changed everything. <b>Rocky Maivia</b> joined "
        "on <b>August 11, 1997</b>, dropped the smile and started calling himself The Rock. By "
        "December he held the Intercontinental Championship, awarded to him after Steve Austin "
        "forfeited it. <b>Mark Henry</b> joined in January 1998. At WrestleMania XIV Faarooq walked "
        "away during The Rock's title defense. The next night, <b>March 30, 1998</b>, The Rock took "
        "the group over, expelled Faarooq and shortened the name to The Nation.",

        "The Rock's Nation added <b>Owen Hart</b> in April and spent the summer feuding with "
        "D-Generation X, the other big group of the era. It came apart in October 1998. Owen left, "
        "Kama (by then The Godfather) was thrown out, and <b>D'Lo Brown</b> and Mark Henry turned "
        "on The Rock. Brown and Henry carried on as a tag team until the end of November. Three "
        "weeks before that, The Rock won his first WWF Championship.",
    ],

    members_lead="Twelve people across four line-ups. Only D'Lo Brown was there for almost all of it.",
    members_note=("Clarence Mason and PG-13 (J.C. Ice and Wolfie D) are counted because Wikipedia's "
                  "member table counts them. Disciples of Apocalypse and Los Boricuas members other "
                  "than Crush and Savio Vega were never in the Nation and are not listed."),
    members=[
        dict(name="Faarooq", slug="ron-simmons", ld_role="Founder and leader",
             dates="Nov 17, 1996 &ndash; Mar 30, 1998",
             start_iso="1996-11-17", end_iso="1998-03-30",
             role="Founder &middot; leader to March 1998",
             note=("Ron Simmons, a former WCW World Heavyweight Champion. Built the group, fired "
                   "most of it in June 1997, rebuilt it, and was expelled by The Rock the night "
                   "after WrestleMania XIV. Formed the Acolytes with Bradshaw later in 1998.")),
        dict(name="Clarence Mason", ld_role="Manager",
             dates="Nov 17, 1996 &ndash; Jun 9, 1997",
             start_iso="1996-11-17", end_iso="1997-06-09",
             role="Manager",
             note=("Became Faarooq's manager on the October 28, 1996 Raw. "
                   "Fired with the rest of the first line-up on June 9, 1997.")),
        dict(name="J.C. Ice", ld_role="Bodyguard (PG-13)",
             dates="Nov 17, 1996 &ndash; May 12, 1997",
             start_iso="1996-11-17", end_iso="1997-05-12",
             role="PG-13 &middot; bodyguard",
             note=("Half of PG-13, the tag team that worked as the Nation's bodyguards. "
                   "Removed after a Raw loss to the Legion of Doom.")),
        dict(name="Wolfie D", ld_role="Bodyguard (PG-13)",
             dates="Nov 17, 1996 &ndash; May 12, 1997",
             start_iso="1996-11-17", end_iso="1997-05-12",
             role="PG-13 &middot; bodyguard",
             note="The other half of PG-13. Left the group on the same night as J.C. Ice."),
        dict(name="Crush", ld_role="Member",
             dates="Dec 15, 1996 &ndash; Jun 9, 1997",
             start_iso="1996-12-15", end_iso="1997-06-09",
             role="Member &middot; first line-up",
             note=("Brian Adams, formerly of Demolition. Fired by Faarooq on June 9, 1997, then "
                   "formed the Disciples of Apocalypse. Adams died on August 13, 2007, in "
                   "Tampa.")),
        dict(name="Savio Vega", slug="savio-vega", ld_role="Member",
             dates="Jan 25, 1997 &ndash; Jun 9, 1997",
             start_iso="1997-01-25", end_iso="1997-06-09",
             role="Member &middot; first line-up",
             note=("Joined by turning on his tag partner Ahmed Johnson. Fired in June 1997 and "
                   "formed Los Boricuas, then beat Faarooq and Crush in a three-way at Ground "
                   "Zero on September 7, 1997.")),
        dict(name="D'Lo Brown", slug="d-lo-brown", ld_role="Member",
             dates="Jan 4, 1997 &ndash; Nov 28, 1998",
             start_iso="1997-01-04", end_iso="1998-11-28",
             role="Member &middot; two-time European Champion",
             note=("The longest-serving member. Won the European Championship twice in 1998 while "
                   "in the group, turned on The Rock with Mark Henry in October, and finished the "
                   "Nation as Henry's tag partner.")),
        dict(name="Ahmed Johnson", ld_role="Member",
             dates="Jun 16, 1997 &ndash; Aug 4, 1997",
             start_iso="1997-06-16", end_iso="1997-08-04",
             role="Member &middot; seven weeks",
             note=("Fought the Nation for six months, then joined it by turning on The Undertaker. "
                   "Faarooq fired him in August. Wikipedia reports the WWF wanted him off "
                   "television because of injuries.")),
        dict(name="Kama Mustafa", slug="the-godfather", ld_role="Member",
             dates="Jun 16, 1997 &ndash; Oct 18, 1998",
             start_iso="1997-06-16", end_iso="1998-10-18",
             role="Member &middot; the muscle",
             note=("WWE.com calls him &ldquo;the muscle of The Nation of Domination.&rdquo; Stayed "
                   "under The Rock and became The Godfather on July 27, 1998. Thrown out by Brown "
                   "and Henry on Sunday Night Heat before Judgment Day.")),
        dict(name="The Rock", slug="the-rock", ld_role="Member, then leader",
             dates="Aug 11, 1997 &ndash; Oct 1998",
             start_iso="1997-08-11", end_iso="1998-10-12",
             role="Member &middot; leader from March 1998",
             note=("Joined as Rocky Maivia and left as the most talked-about heel in the company. "
                   "Intercontinental Champion for 265 days while in the group. Took over on March "
                   "30, 1998 and was attacked by Brown and Henry in October.")),
        dict(name="Mark Henry", slug="mark-henry", ld_role="Member",
             dates="Jan 12, 1998 &ndash; Nov 28, 1998",
             start_iso="1998-01-12", end_iso="1998-11-28",
             role="Member &middot; to the end",
             note=("Joined by turning on his tag partner Ken Shamrock. Beat The Rock at Judgment "
                   "Day on October 18, 1998 with Brown's help, then finished the year as Brown's "
                   "partner.")),
        dict(name="Owen Hart", slug="owen-hart", ld_role="Member",
             dates="Apr 27, 1998 &ndash; Oct 5, 1998",
             start_iso="1998-04-27", end_iso="1998-10-05",
             role="Member &middot; The Rock's Nation",
             note=("Joined by attacking Ken Shamrock. Pinned Triple H with a Pedigree at Over the "
                   "Edge 1998. Left in October and brought back the Blue Blazer. He died at Over "
                   "the Edge on May 23, 1999.")),
    ],

    timeline_lead="Two years, three leaders' worth of turnover, all on WWF television.",
    timeline=[
        dict(when="Oct 28, 1996", title="A manager first",
             desc="Clarence Mason becomes Faarooq's manager on Raw, three weeks before the group "
                  "debuts."),
        dict(when="Nov 17, 1996", title="Debut at Survivor Series",
             desc="Faarooq's team works a 4-on-4 elimination match in Madison Square Garden with "
                  "Mason and PG-13 at ringside. It ends in a no contest."),
        dict(when="Dec 1996 &ndash; Jan 1997", title="Crush and Savio Vega",
             desc="Crush joins in December. Savio Vega joins on January 25, 1997 by turning on his "
                  "partner Ahmed Johnson. D'Lo Brown's membership dates from January 4."),
        dict(when="Mar 23, 1997", title="WrestleMania 13",
             desc="Faarooq, Crush and Vega lose a Chicago Street Fight in Rosemont, Illinois to "
                  "Ahmed Johnson and the Legion of Doom, in 10:46."),
        dict(when="May 12, 1997", title="PG-13 out",
             desc="The bodyguards are removed after a Raw loss to the Legion of Doom."),
        dict(when="Jun 9, 1997", title="The first purge",
             desc="Faarooq fires Crush, Vega, Mason and the bodyguards on Raw."),
        dict(when="Jun 16, 1997", title="The new Nation",
             desc="Faarooq unveils a rebuilt group. Kama Mustafa joins, and Ahmed Johnson joins by "
                  "turning on The Undertaker."),
        dict(when="Summer 1997", title="The Gang Wars",
             desc="Crush forms the Disciples of Apocalypse and Vega forms Los Boricuas. The three "
                  "groups feud for the rest of the year."),
        dict(when="Aug 1997", title="Ahmed out, Rocky in",
             desc="Faarooq fires Johnson on August 4. Rocky Maivia joins on August 11, turns heel "
                  "and becomes The Rock."),
        dict(when="Sep 7, 1997", title="Ground Zero",
             desc="Savio Vega beats Faarooq and Crush in a three-way in Louisville."),
        dict(when="Nov 9, 1997", title="Survivor Series",
             desc="The Nation loses to the Legion of Doom, Ahmed Johnson and Ken Shamrock."),
        dict(when="Dec 8, 1997", title="Intercontinental Champion",
             desc="A night after a disputed finish at D-Generation X: In Your House, Steve Austin "
                  "forfeits the Intercontinental title to The Rock on Raw, then takes the belt "
                  "with him."),
        dict(when="Jan 12, 1998", title="Mark Henry joins",
             desc="Henry turns on his tag partner Ken Shamrock during a match against The Rock "
                  "and D'Lo Brown."),
        dict(when="Mar 29, 1998", title="WrestleMania XIV",
             desc="Faarooq walks away during The Rock's title defense against Ken Shamrock."),
        dict(when="Mar 30, 1998", title="The takeover",
             desc="On Raw The Rock takes the group, expels Faarooq and drops &ldquo;of "
                  "Domination&rdquo; from the name."),
        dict(when="Apr 27, 1998", title="Owen Hart joins",
             desc="Owen attacks Ken Shamrock and joins The Rock's Nation."),
        dict(when="May 31, 1998", title="Over the Edge",
             desc="The Nation beats D-Generation X in a six-man tag. Owen pins Triple H with a "
                  "Pedigree."),
        dict(when="Jun 28, 1998", title="King of the Ring",
             desc="The Rock reaches the tournament final and loses to Ken Shamrock."),
        dict(when="Jul 14, 1998", title="European title",
             desc="D'Lo Brown wins the European Championship on Raw in Binghamton, New York. It "
                  "airs July 20."),
        dict(when="Aug 30, 1998", title="SummerSlam ladder match",
             desc="Triple H beats The Rock in a ladder match for the Intercontinental title, "
                  "ending a 265-day reign."),
        dict(when="Sep 29, 1998", title="European title again",
             desc="Brown regains the European Championship from X-Pac, two weeks after losing it "
                  "to him."),
        dict(when="Oct 1998", title="The split",
             desc="Owen leaves on October 5. The Godfather is thrown out on Sunday Night Heat. "
                  "Brown and Henry attack The Rock, and at Judgment Day on October 18 Henry beats "
                  "The Rock with Brown's help. X-Pac takes the European title back the same "
                  "night."),
        dict(when="Nov 28, 1998", title="The end",
             desc="The Nation officially ends. Brown and Henry go on as a tag team without the "
                  "name."),
    ],

    titles_lead="Three reigns, all won by The Rock and D'Lo Brown.",
    titles_note=("The Rock's reign is the second Intercontinental reign of his career by WWE's "
                 "count; the first came as Rocky Maivia in 1997, before he joined. Day counts use "
                 "the taped dates; WWE dates D'Lo Brown's reigns from the air dates (56 and 12 "
                 "days). Owen Hart's European title reign ended in March 1998, before he joined, "
                 "so it is not listed."),
    titles=[
        dict(ic="&#9733;", name="WWF Intercontinental Championship",
             sub="<b>The Rock</b> &middot; awarded December 8, 1997 on Raw after Steve Austin "
                 "forfeited it. Defended against Ken Shamrock at WrestleMania XIV. Lost August 30, "
                 "1998 to Triple H in a ladder match at SummerSlam.",
             count="265", unit="days"),
        dict(ic="&#9819;", name="WWF European Championship",
             sub="<b>D'Lo Brown</b> &middot; won July 14, 1998 on Raw in Binghamton, New York. "
                 "Lost September 15, 1998 to X-Pac on Raw in Sacramento.",
             count="63", unit="days"),
        dict(ic="&#9819;", name="WWF European Championship",
             sub="<b>D'Lo Brown</b> &middot; won September 29, 1998 on Raw in East Lansing, "
                 "Michigan. Lost October 18, 1998 to X-Pac at Judgment Day in Rosemont, Illinois.",
             count="19", unit="days"),
    ],

    moments_lead="Six nights that tell the story, from the debut to the night it turned on its leader.",
    moments=[
        dict(year="1996", kind="Survivor Series",
             title="The debut in Madison Square Garden",
             desc="<b>November 17, 1996</b> &middot; Faarooq arrives with a manager, two "
                  "bodyguards and a 4-on-4 match that ends in a no contest. The group exists "
                  "before it wins anything."),
        dict(year="1997", kind="WrestleMania 13",
             title="The Chicago Street Fight",
             desc="<b>March 23, 1997</b> &middot; Rosemont, Illinois. Faarooq, Crush and Savio Vega "
                  "lose to Ahmed Johnson and the Legion of Doom in the first Nation's biggest "
                  "match."),
        dict(year="1997", kind="Raw",
             title="Faarooq fires everyone",
             desc="<b>June 9, 1997</b> &middot; The founder dismisses Crush, Vega, his manager and "
                  "his bodyguards in one segment. A week later he brings back a new group, with "
                  "his old enemy Ahmed Johnson in it."),
        dict(year="1998", kind="Raw",
             title="The Rock takes the Nation",
             desc="<b>March 30, 1998</b> &middot; The night after Faarooq walked away from him at "
                  "WrestleMania XIV, The Rock expels him and renames the group. The founder is out "
                  "of his own stable."),
        dict(year="1998", kind="Over the Edge",
             title="The Nation beats DX",
             desc="<b>May 31, 1998</b> &middot; Owen Hart pins Triple H with a Pedigree in a "
                  "six-man tag. It is the high point of the Nation and DX feud."),
        dict(year="1998", kind="SummerSlam",
             title="The Rock vs. Triple H, ladder match",
             desc="<b>August 30, 1998</b> &middot; The Intercontinental title on the line and two "
                  "future world champions climbing for it. Triple H wins and ends The Rock's "
                  "265-day reign."),
    ],

    legacy_lead="Its founder is in the Hall of Fame. So are two of the men who replaced him.",
    legacy=[
        "The Nation's place in history rests on The Rock. He joined as a rookie fans had booed off "
        "as a smiling babyface, and he left fourteen months later about to win the WWF "
        "Championship. Inside the group he found the third-person promos and the arrogance that "
        "carried him to the top. The Nation gave him a crew to stand in front of while he did it.",

        "It also did well by the people around him. Three members went into the WWE Hall of Fame: "
        "Faarooq in 2012, The Godfather in 2016 and Mark Henry in 2018. Faarooq's next team, the "
        "Acolytes with Bradshaw, won the tag titles three times. D'Lo Brown won two European "
        "titles inside the group and two more after it.",

        "The group has been back together once. A reunion was announced on April 26, 2021 for "
        "QPW SuperSlam 3 in Doha, held on February 26, 2022, with Henry, Brown, The Godfather and "
        "Faarooq. In November 2025 Brown said the Nation as a group belongs in the Hall of Fame. "
        "As of November 30, 2026 it has not been inducted as a group, and the 2026 class did not "
        "include it.",
    ],
    after=[
        dict(name="The Rock", era="November 15, 1998",
             desc="Won the WWF Championship at Survivor Series, three weeks after the Nation turned "
                  "on him, and joined Mr. McMahon's Corporation."),
        dict(name="Faarooq", era="Late 1998",
             desc="Formed the Acolytes with Bradshaw, enforcers in The Undertaker's Ministry of "
                  "Darkness, later the APA. WWE Hall of Fame 2012."),
        dict(name="D'Lo Brown and Mark Henry", era="1999",
             desc="Split in the summer. Henry turned on Brown at SummerSlam and was handed the "
                  "European title; Brown took it back at Unforgiven on September 26, 1999."),
        dict(name="The Godfather", era="1999",
             desc="Became a fan favorite and won the Intercontinental Championship from Goldust "
                  "on April 12, 1999. WWE Hall of Fame 2016."),
    ],

    faq_lead="",
    faq=[
        dict(q="Who was in the Nation of Domination?",
             a="<b>Faarooq</b> founded and led it. Over two years it also included the manager "
               "<b>Clarence Mason</b>, the bodyguards <b>PG-13</b> (J.C. Ice and Wolfie D), "
               "<b>Crush</b>, <b>Savio Vega</b>, <b>D'Lo Brown</b>, <b>Ahmed Johnson</b>, "
               "<b>Kama Mustafa</b> (later The Godfather), <b>The Rock</b>, <b>Mark Henry</b> and "
               "<b>Owen Hart</b>.",
             q_ld="Who was in the Nation of Domination?",
             a_ld="Faarooq founded and led the Nation of Domination. It also included Clarence "
                  "Mason, PG-13 (J.C. Ice and Wolfie D), Crush, Savio Vega, D'Lo Brown, Ahmed "
                  "Johnson, Kama Mustafa, The Rock, Mark Henry and Owen Hart."),
        dict(q="When did the Nation of Domination form and end?",
             a="It debuted at Survivor Series on <b>November 17, 1996</b> in Madison Square Garden "
               "and officially ended on <b>November 28, 1998</b>. The Rock's line-up broke apart in "
               "October 1998; D'Lo Brown and Mark Henry carried on as a tag team for the last few "
               "weeks.",
             q_ld="When did the Nation of Domination form and end?",
             a_ld="The Nation of Domination debuted at Survivor Series on November 17, 1996 and "
                  "officially ended on November 28, 1998. The Rock's line-up broke apart in "
                  "October 1998."),
        dict(q="When did The Rock join the Nation?",
             a="On <b>August 11, 1997</b>, as Rocky Maivia. He turned heel, started calling "
               "himself The Rock, and won the Intercontinental Championship that December.",
             q_ld="When did The Rock join the Nation of Domination?",
             a_ld="The Rock joined the Nation of Domination on August 11, 1997, as Rocky Maivia, "
                  "and turned heel."),
        dict(q="How did The Rock take over the Nation from Faarooq?",
             a="At WrestleMania XIV on <b>March 29, 1998</b>, Faarooq walked away during The "
               "Rock's Intercontinental title defense against Ken Shamrock. On Raw the next night, "
               "<b>March 30</b>, The Rock took over, expelled Faarooq and shortened the name to "
               "The Nation.",
             q_ld="How did The Rock take over the Nation of Domination?",
             a_ld="Faarooq walked away during The Rock's title defense at WrestleMania XIV on "
                  "March 29, 1998. The next night on Raw, The Rock took over the group, expelled "
                  "Faarooq and renamed it The Nation."),
        dict(q="What championships did the Nation of Domination win?",
             a="Three reigns. <b>The Rock</b> held the Intercontinental Championship from "
               "December 8, 1997 to August 30, 1998, 265 days. <b>D'Lo Brown</b> won the European "
               "Championship twice in 1998, on July 14 and September 29, losing it to X-Pac both "
               "times.",
             q_ld="What championships did the Nation of Domination win?",
             a_ld="The Rock held the WWF Intercontinental Championship from December 8, 1997 to "
                  "August 30, 1998. D'Lo Brown won the WWF European Championship twice in 1998, "
                  "on July 14 and September 29."),
        dict(q="Was The Godfather in the Nation of Domination?",
             a="Yes, as <b>Kama Mustafa</b>. He joined on June 16, 1997, stayed when The Rock took "
               "over, and became The Godfather on July 27, 1998. Brown and Henry threw him out in "
               "October 1998.",
             q_ld="Was The Godfather in the Nation of Domination?",
             a_ld="Yes. The Godfather was in the Nation of Domination as Kama Mustafa from June "
                  "16, 1997 to October 1998, and became The Godfather while in the group."),
        dict(q="Why did the Nation feud with D-Generation X?",
             a="They were the two biggest heel groups of 1998, with The Rock and Triple H as their "
               "rising stars. The feud ran through the summer: the Nation's six-man win at Over the "
               "Edge, DX's parody of the Nation, the SummerSlam ladder match for The Rock's "
               "Intercontinental title, and D'Lo Brown and X-Pac trading the European title.",
             q_ld="Why did the Nation feud with D-Generation X?",
             a_ld="The Nation and D-Generation X were the two biggest heel groups of 1998. Their "
                  "feud included a six-man match at Over the Edge, a parody segment, the "
                  "SummerSlam ladder match between The Rock and Triple H, and European title "
                  "changes between D'Lo Brown and X-Pac."),
        dict(q="How did the Nation of Domination break up?",
             a="In <b>October 1998</b>. Owen Hart left on October 5. The Godfather was thrown out "
               "on Sunday Night Heat, and D'Lo Brown and Mark Henry attacked The Rock. Henry beat "
               "The Rock at Judgment Day on October 18 with Brown's help.",
             q_ld="How did the Nation of Domination break up?",
             a_ld="The Nation broke up in October 1998. Owen Hart left, The Godfather was thrown "
                  "out, and D'Lo Brown and Mark Henry turned on The Rock. Henry beat The Rock at "
                  "Judgment Day on October 18, 1998."),
        dict(q="Has the Nation of Domination ever reunited?",
             a="Once in a ring. A reunion announced on April 26, 2021 took place at QPW SuperSlam 3 "
               "in Doha on <b>February 26, 2022</b>, with Henry, Brown, The Godfather and Faarooq. "
               "No 2026 reunion was found.",
             q_ld="Has the Nation of Domination ever reunited?",
             a_ld="Mark Henry, D'Lo Brown, The Godfather and Faarooq reunited at QPW SuperSlam 3 in "
                  "Doha on February 26, 2022."),
        dict(q="Is the Nation of Domination in the WWE Hall of Fame?",
             a="Not as a group, as of November 30, 2026. Three members are in individually: "
               "Faarooq (2012), The Godfather (2016) and Mark Henry (2018). D'Lo Brown said in "
               "November 2025 that the group belongs there.",
             q_ld="Is the Nation of Domination in the WWE Hall of Fame?",
             a_ld="The Nation of Domination has not been inducted as a group as of November 2026. "
                  "Faarooq (2012), The Godfather (2016) and Mark Henry (2018) are individual "
                  "inductees."),
    ],

    sources_lead="Every date on this page traces to one of these.",
    sources_note=("Where Wikipedia's infobox and member table disagree, the member table and body "
                  "text are used, and the gap is noted in the data file."),
    sources=[
        dict(k="Wikipedia", v="Nation of Domination",
             href="https://en.wikipedia.org/wiki/Nation_of_Domination"),
        dict(k="Wikipedia", v="Ron Simmons",
             href="https://en.wikipedia.org/wiki/Ron_Simmons"),
        dict(k="Wikipedia", v="The Godfather (wrestler)",
             href="https://en.wikipedia.org/wiki/The_Godfather_(wrestler)"),
        dict(k="Wikipedia", v="Mark Henry",
             href="https://en.wikipedia.org/wiki/Mark_Henry"),
        dict(k="Wikipedia", v="Owen Hart",
             href="https://en.wikipedia.org/wiki/Owen_Hart"),
        dict(k="Wikipedia", v="Savio Vega",
             href="https://en.wikipedia.org/wiki/Savio_Vega"),
        dict(k="Wikipedia", v="List of WWE European Champions",
             href="https://en.wikipedia.org/wiki/List_of_WWE_European_Champions"),
        dict(k="WWE.com", v="Intercontinental Championship title history",
             href="https://www.wwe.com/inside/titlehistory/intercontinental/"),
        dict(k="Wikipedia", v="WrestleMania 13",
             href="https://en.wikipedia.org/wiki/WrestleMania_13"),
        dict(k="Wikipedia", v="Over the Edge (1998)",
             href="https://en.wikipedia.org/wiki/Over_the_Edge_(1998)"),
        dict(k="Wikipedia", v="Demolition (Crush)",
             href="https://en.wikipedia.org/wiki/Demolition_(professional_wrestling)"),
        dict(k="WWE.com", v="The Godfather, Hall of Fame 2016",
             href="https://www.wwe.com/shows/wwe-hall-fame/article/godfather-inducted-wwe-hall-fame-class-2016"),
        dict(k="TheSportster", v="Nation of Domination reunion",
             href="https://www.thesportster.com/news/nation-of-domination-reunite/"),
        dict(k="Fightful", v="Nation of Domination tag (D'Lo Brown, Nov 2025)",
             href="https://www.fightful.com/tag/nation-of-domination/"),
    ],

    explore=[
        dict(href="/wrestlers/the-rock/", name="The Rock"),
        dict(href="/wrestlers/ron-simmons/", name="Faarooq (Ron Simmons)"),
        dict(href="/wrestlers/the-godfather/", name="The Godfather"),
        dict(href="/wrestlers/mark-henry/", name="Mark Henry"),
        dict(href="/wrestlers/owen-hart/", name="Owen Hart"),
        dict(href="/wrestlers/d-lo-brown/", name="D'Lo Brown"),
        dict(href="/factions/d-generation-x/", name="D-Generation X"),
        dict(href="/factions/ministry-of-darkness/", name="The Ministry of Darkness"),
        dict(href="/titles/intercontinental-championship/", name="Intercontinental Championship"),
        dict(href="/factions/", name="All factions"),
    ],

    hub_era="WWF &middot; 1996&ndash;1998",
    hub_members="Faarooq, The Rock, D'Lo Brown, Kama Mustafa, Mark Henry, Owen Hart",
    hub_desc=("Faarooq's militant stable went through four line-ups in two years, and the young "
              "heel he recruited in 1997 took it from him the night after WrestleMania XIV."),
)
