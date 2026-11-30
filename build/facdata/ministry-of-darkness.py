# -*- coding: utf-8 -*-
"""The Ministry of Darkness (WWF, 1998-1999).

Sourcing notes (full sourced file: data/ministry-of-darkness.md):

  * Three end dates exist and all three are true of something. WWE.com treats
    the storyline as finished on June 7, 1999 (the Higher Power reveal);
    Wikipedia's Corporate Ministry article has Shane McMahon disbanding the
    merged group on August 2, 1999; the Ministry of Darkness article's
    infobox and member table end the Ministry itself on September 23, 1999.
    dissolved_iso uses September 23 and the page explains the other two.
  * Start date: the member table starts on October 19, 1998 (the Raw where
    The Undertaker announced the Ministry); the infobox calls January 11, 1999
    the debut (Mideon's initiation). founded_iso uses October 19, 1998.
  * The Brood's exit is told two ways. The Ministry article says Edge and
    Gangrel refused to sacrifice Ken Shamrock; the Brood article says they
    refused to sacrifice Christian after he gave Shamrock Stephanie McMahon's
    location. The page uses the Brood article's account and the FAQ says so.
  * Corporate Ministry figures from the Corporation side (Shane and Vince
    McMahon, Big Boss Man, Triple H, Chyna, the Mean Street Posse) are named in
    prose and members_note, not in the Members grid, which lists the Ministry.
  * TV-PG: abductions, the symbol and the "Black Wedding" are named as the TV
    storylines they were, with no graphic detail.
  * Gangrel's page is being built in parallel at /wrestlers/gangrel/. The card
    carries the slug and becomes a link on the next build after that lands.
"""

DATA = dict(
    slug="ministry-of-darkness",
    name="The Ministry of Darkness",
    alternate_names=["Ministry of Darkness", "The Ministry", "Corporate Ministry"],
    promotion_full="World Wrestling Federation",
    brand="WWF &middot; 1998&ndash;1999",
    h1_a="The Ministry of",
    h1_b="Darkness",
    founded_iso="1998-10-19",
    dissolved_iso="1999-09-23",
    founding_location="WWF Raw Is War",

    title="The Ministry of Darkness: The Undertaker's WWF stable, 1998-1999 | Wrestle Lore",
    meta_desc=("The Ministry of Darkness, The Undertaker's WWF stable from October 1998 to "
               "September 1999. Paul Bearer, the Acolytes, Mideon, Viscera and the Brood, the "
               "Corporate Ministry, the Higher Power reveal and every title it held."),
    og_title="The Ministry of Darkness (WWF, 1998-1999)",
    og_desc=("The Undertaker's dark congregation, the merger with Shane McMahon's Corporation, "
             "and the night the Higher Power took off his hood."),
    tw_desc=("The Undertaker, Paul Bearer, the Acolytes, Mideon, Viscera, Edge, Christian, "
             "Gangrel. One WWF title, three tag and European reigns, one Higher Power."),
    ld_page_name="The Ministry of Darkness: members, timeline and championships",
    ld_description=("Professional wrestling stable in the World Wrestling Federation led by The "
                    "Undertaker with Paul Bearer, active from October 19, 1998 to September 23, "
                    "1999, with members including the Acolytes (Faarooq and Bradshaw), Mideon, "
                    "Viscera and the Brood (Edge, Christian and Gangrel). It merged with the "
                    "Corporation as the Corporate Ministry on April 29, 1999."),
    ld_knows=["Professional wrestling", "WWF Raw Is War", "Attitude Era", "The Undertaker",
              "Corporate Ministry"],

    chips=[
        dict(html="<b>WWF</b> &middot; Raw Is War", gold=False),
        dict(html="<b>Oct&nbsp;19, 1998</b> &ndash; <b>Sep&nbsp;23, 1999</b>", gold=True),
        dict(html="<b>9</b> members", gold=False),
        dict(html="<b>4</b> title reigns", gold=False),
    ],
    lede=("The Undertaker spent eleven months as the leader of a dark congregation that recruited "
          "by abduction. Then the man behind it took off his hood, and it was Mr. McMahon."),

    tape=[
        dict(label="Promotion", value="WWF (Raw Is War, SmackDown)"),
        dict(label="Active", value="Oct 19, 1998 &ndash; Sep 23, 1999",
             sub="Announced the night after Judgment Day 1998. Full line-up from January 11, 1999."),
        dict(label="Leader", value='<a href="/wrestlers/the-undertaker/">The Undertaker</a>'),
        dict(label="Manager", value="Paul Bearer",
             sub="Rejoined The Undertaker by turning on Kane at Judgment Day."),
        dict(label="Members", value="9",
             sub="The Undertaker, Paul Bearer, two Acolytes, Mideon, Viscera and three Brood members."),
        dict(label="Merged into", value="The Corporate Ministry",
             sub="With Shane McMahon's Corporation, April 29, 1999 to August 2, 1999."),
        dict(label="Higher Power", value='<a href="/wrestlers/vince-mcmahon/">Mr. McMahon</a>',
             sub="Unmasked on Raw, June 7, 1999."),
        dict(label="Title reigns", value="4",
             sub="WWF Championship, two WWF Tag Team reigns, one European."),
    ],

    overview_lead="A cult on Monday nights, then a corporate merger, then a reveal.",
    stats=[("11", "months active"), ("9", "members"), ("4", "title reigns"),
           ("36", "days WWF Champion"), ("1", "Higher Power")],
    overview=[
        "The Ministry of Darkness was a WWF stable led by <b>The Undertaker</b> with "
        "<b>Paul Bearer</b> at his side. It began on <b>October 19, 1998</b>, the night after "
        "Judgment Day, when Bearer turned on Kane and The Undertaker announced a &ldquo;plague of "
        "evil&rdquo; on Raw Is War. It ended on <b>September 23, 1999</b>. In between, The "
        "Undertaker played the leader of a dark congregation, and the group "
        "recruited by abduction. Its full line-up was the <b>Acolytes</b> (Faarooq and Bradshaw), "
        "<b>Mideon</b>, <b>Viscera</b> and, for ten weeks, the <b>Brood</b>.",

        "Most members arrived the same way on television. Dennis Knight was abducted on December "
        "28, 1998 and came back on January 11, 1999 as Mideon. Mabel was carried off during the "
        "Royal Rumble on January 24 and returned the next night as Viscera. The Acolytes simply "
        "came under The Undertaker's command after their manager, The Jackyl, left at the end of "
        "1998. The Brood (Edge, Christian and Gangrel) joined on February 1, 1999 and left in "
        "April, the only members to walk away before the merger.",

        "The Ministry's main target was Mr. McMahon's family. On December 7, 1998 it tied Steve "
        "Austin to The Undertaker's symbol and raised him in front of the TitanTron. After "
        "WrestleMania XV it abducted <b>Stephanie McMahon</b>. At Backlash on April 25, 1999 The "
        "Undertaker drove off with her as the broadcast ended, and on the next Raw he staged a "
        "&ldquo;Black Wedding&rdquo; that Austin broke up. The Undertaker kept saying the "
        "Ministry answered to a &ldquo;greater power&rdquo; above him.",

        "On the <b>April 29, 1999</b> SmackDown pilot The Undertaker and <b>Shane McMahon</b> "
        "joined forces, and the Ministry merged with the Corporation as the <b>Corporate "
        "Ministry</b>. The Undertaker won the WWF Championship from Austin at Over the Edge on May "
        "23. On the <b>June 7, 1999</b> Raw the hooded Higher Power took off his hood: it was "
        "<b>Mr. McMahon</b>, and the whole thing had been a plan to get back at Austin. Austin took "
        "the title back on June 28. Shane disbanded the Corporate Ministry on August 2, and the "
        "Ministry ended in September when The Undertaker was legitimately injured.",
    ],

    members_lead="Nine members, most of them recruited on camera. Two of them came back in 2004.",
    members_note=("The Corporate Ministry (April 29 to August 2, 1999) also included Shane McMahon, "
                  "Big Boss Man, Triple H, Chyna and the Mean Street Posse from the Corporation "
                  "side, with Mr. McMahon as co-leader from June 7. They were never Ministry of "
                  "Darkness members and are not counted here. The Jackyl managed the Acolytes "
                  "until the end of 1998 but was not a member."),
    members=[
        dict(name="The Undertaker", slug="the-undertaker", ld_role="Leader",
             dates="Oct 19, 1998 &ndash; Sep 23, 1999",
             start_iso="1998-10-19", end_iso="1999-09-23",
             role="Leader &middot; WWF Champion",
             note=("Led the group for eleven months. Won the WWF Championship at Over "
                   "the Edge on May 23, 1999 and held it 36 days. A legitimate injury in September "
                   "1999 ended the run; he came back in May 2000 as the American Badass.")),
        dict(name="Paul Bearer", ld_role="Manager",
             dates="Oct 19, 1998 &ndash; Sep 23, 1999",
             start_iso="1998-10-19", end_iso="1999-09-23",
             role="Manager",
             note=("Turned on Kane at Judgment Day 1998 and went back to The Undertaker's side, "
                   "where the group started. William Moody died in March 2013, aged 58.")),
        dict(name="Faarooq", slug="ron-simmons", ld_role="Enforcer (the Acolytes)",
             dates="Dec 28, 1998 &ndash; Aug 2, 1999",
             start_iso="1998-12-28", end_iso="1999-08-02",
             role="The Acolytes &middot; enforcer",
             note=("Ron Simmons, a year removed from leading the Nation of Domination. With "
                   "Bradshaw he won the WWF Tag Team Championship twice in 1999 while in the "
                   "group. The pair became the APA.")),
        dict(name="Bradshaw", slug="jbl", ld_role="Enforcer (the Acolytes)",
             dates="Dec 28, 1998 &ndash; Aug 2, 1999",
             start_iso="1998-12-28", end_iso="1999-08-02",
             role="The Acolytes &middot; enforcer",
             note=("John Layfield, later JBL. Attacked Ken Shamrock after Backlash 1999. In 2004, as "
                   "WWE Champion, he sent Gangrel and Viscera after The Undertaker in a callback "
                   "to the group.")),
        dict(name="Mideon", ld_role="Member",
             dates="Jan 11, 1999 &ndash; Sep 23, 1999",
             start_iso="1999-01-11", end_iso="1999-09-23",
             role="Member &middot; European Champion",
             note=("Dennis Knight, abducted on December 28, 1998 and brought back renamed. Shane "
                   "McMahon handed him the European title on June 21, 1999 after he found it in "
                   "a travel bag.")),
        dict(name="Viscera", ld_role="Member",
             dates="Jan 25, 1999 &ndash; Sep 23, 1999",
             start_iso="1999-01-25", end_iso="1999-09-23",
             role="Member &middot; the enforcer",
             note=("Formerly Mabel, the 1995 King of the Ring. Carried off during the 1999 Royal "
                   "Rumble and back the next night as Viscera. Nelson Frazier Jr. died on February "
                   "18, 2014.")),
        dict(name="Edge", slug="edge", ld_role="Member (the Brood)",
             dates="Feb 1, 1999 &ndash; Apr 12, 1999",
             start_iso="1999-02-01", end_iso="1999-04-12",
             role="The Brood &middot; ten weeks",
             note=("Joined with the Brood and left with Gangrel when they refused The Undertaker's "
                   "order. Within a year he and Christian were tag champions.")),
        dict(name="Christian", slug="christian", ld_role="Member (the Brood)",
             dates="Feb 1, 1999 &ndash; Apr 12, 1999",
             start_iso="1999-02-01", end_iso="1999-04-12",
             role="The Brood &middot; ten weeks",
             note=("Gave up Stephanie McMahon's location to Ken Shamrock under an ankle lock, which "
                   "the Ministry punished. Edge and Gangrel refused to go further and the Brood "
                   "walked out.")),
        dict(name="Gangrel", slug="gangrel", ld_role="Member (the Brood)",
             dates="Feb 1, 1999 &ndash; Apr 12, 1999",
             start_iso="1999-02-01", end_iso="1999-04-12",
             role="The Brood &middot; leader of the Brood",
             note=("Led the Brood into the Ministry and out of it. Came back with Viscera as "
                   "&ldquo;the Ministry&rdquo; for one SmackDown handicap match in September "
                   "2004.")),
    ],

    timeline_lead="Eleven months on Raw Is War and SmackDown, plus one callback in 2004.",
    timeline=[
        dict(when="Oct 18, 1998", title="Judgment Day",
             desc="Paul Bearer hits Kane with a steel chair during his title match with The "
                  "Undertaker and goes back to The Undertaker's side."),
        dict(when="Oct 19, 1998", title="A plague of evil",
             desc="On Raw Is War The Undertaker announces the Ministry with Bearer beside him and "
                  "turns heel."),
        dict(when="Dec 7, 1998", title="Austin on the symbol",
             desc="The Ministry ties Steve Austin to The Undertaker's symbol and raises him in front "
                  "of the TitanTron."),
        dict(when="Dec 13, 1998", title="Rock Bottom",
             desc="Kane costs The Undertaker his Buried Alive match with Austin."),
        dict(when="Dec 28, 1998", title="The Acolytes arrive",
             desc="Faarooq and Bradshaw come under The Undertaker's command. Dennis Knight is "
                  "abducted the same night."),
        dict(when="Jan 11, 1999", title="Mideon",
             desc="Knight returns renamed Mideon. Wikipedia treats this as the full group's "
                  "debut."),
        dict(when="Jan 24, 1999", title="Royal Rumble",
             desc="The Undertaker, Bradshaw, Faarooq and Mideon carry Mabel out of the Rumble. He "
                  "returns the next night on Raw Is War as Viscera."),
        dict(when="Feb 1, 1999", title="The Brood joins",
             desc="Edge, Christian and Gangrel join after a short feud with the Ministry."),
        dict(when="Mar 28, 1999", title="WrestleMania XV",
             desc="The Undertaker beats Big Boss Man inside Hell in a Cell."),
        dict(when="Apr 1999", title="Stephanie McMahon",
             desc="The Ministry abducts Stephanie McMahon. Ken Shamrock finds her in a boiler room "
                  "after Christian gives up her location."),
        dict(when="Apr 12, 1999", title="The Brood walks out",
             desc="Edge and Gangrel refuse The Undertaker's order, attack the Acolytes and leave "
                  "with Christian."),
        dict(when="Apr 25, 1999", title="Backlash",
             desc="The Undertaker beats Ken Shamrock and drives off with Stephanie as the show goes "
                  "off the air. The Acolytes and Mideon beat the Brood."),
        dict(when="Apr 26, 1999", title="The Black Wedding",
             desc="On Raw The Undertaker stages a ceremony with Stephanie. Big Show and Shamrock "
                  "fail to stop it; Steve Austin does."),
        dict(when="Apr 29, 1999", title="The Corporate Ministry",
             desc="On the SmackDown pilot The Undertaker and Shane McMahon merge the Ministry with "
                  "the Corporation."),
        dict(when="May 23, 1999", title="Over the Edge",
             desc="The Undertaker beats Austin for the WWF Championship after a fast count from "
                  "Shane McMahon. The same night, Owen Hart died at the event in Kansas City."),
        dict(when="May 31, 1999", title="Acolytes win the tag titles",
             desc="Faarooq and Bradshaw beat Kane and X-Pac for the WWF Tag Team Championship."),
        dict(when="Jun 7, 1999", title="The Higher Power",
             desc="On Raw the hooded Higher Power is unmasked as Mr. McMahon: &ldquo;It's me, "
                  "Austin! It was me all along, Austin!&rdquo;"),
        dict(when="Jun 21, 1999", title="Mideon's European title",
             desc="Shane McMahon hands Mideon the European Championship on Raw in Memphis after "
                  "Mideon finds the belt in a travel bag."),
        dict(when="Jun 27 &ndash; 28, 1999", title="King of the Ring, then the title goes",
             desc="The Undertaker beats The Rock at King of the Ring with help from Triple H. On "
                  "the next night's Raw, Austin takes the WWF Championship back."),
        dict(when="Jul 25, 1999", title="Fully Loaded",
             desc="The Acolytes regain the tag titles from the Hardy Boyz. Mideon loses the "
                  "European title to D'Lo Brown. Austin beats The Undertaker in a First Blood "
                  "match, and Mr. McMahon is forced out."),
        dict(when="Aug 2, 1999", title="The merger ends",
             desc="Shane McMahon disbands the Corporate Ministry on Raw. The Acolytes' time in the "
                  "group ends the same night."),
        dict(when="Aug 22, 1999", title="The Unholy Alliance",
             desc="The Undertaker and Big Show win the tag titles at SummerSlam, with Mideon and "
                  "Viscera in their corner."),
        dict(when="Sep 23, 1999", title="The end",
             desc="With a legitimate injury, The Undertaker quits rather than take a match Mr. "
                  "McMahon ordered. The Ministry is finished."),
        dict(when="Sep 2004", title="A callback",
             desc="On SmackDown, Gangrel and Viscera attack The Undertaker for JBL. On September "
                  "23, introduced as the Ministry, they lose a handicap match to him."),
    ],

    titles_lead="Four reigns, three of them inside the Corporate Ministry months.",
    titles_note=("Not counted: The Undertaker and Big Show's two WWF Tag Team reigns (August 22 and "
                 "September 9, 1999, 7 and 10 days), because Big Show was never a member, and Big "
                 "Boss Man's Hardcore title from the Corporation side. The Acolytes' second reign "
                 "began July 25 and ended August 9, a week after their Ministry run ended on August "
                 "2. Tag reign lengths are WWE's figures."),
    titles=[
        dict(ic="&#9733;", name="WWF Championship",
             sub="<b>The Undertaker</b> &middot; won May 23, 1999 at Over the Edge from Steve "
                 "Austin, with Shane McMahon's fast count. Retained against The Rock at King of the "
                 "Ring on June 27. Lost to Austin on Raw on June 28, 1999.",
             count="36", unit="days"),
        dict(ic="&#9819;", name="WWF Tag Team Championship",
             sub="<b>The Acolytes (Faarooq &amp; Bradshaw)</b> &middot; won May 31, 1999 from Kane "
                 "and X-Pac. Lost July 5, 1999 to the Hardy Boyz.",
             count="28", unit="days"),
        dict(ic="&#9819;", name="WWF European Championship",
             sub="<b>Mideon</b> &middot; given the title on Raw in Memphis on June 21, 1999 by "
                 "Shane McMahon, who had retired it in April. Lost July 25, 1999 to D'Lo Brown at "
                 "Fully Loaded.",
             count="34", unit="days"),
        dict(ic="&#9819;", name="WWF Tag Team Championship",
             sub="<b>The Acolytes (Faarooq &amp; Bradshaw)</b> &middot; won July 25, 1999 at Fully "
                 "Loaded from the Hardy Boyz. Lost August 9, 1999 to Kane and X-Pac.",
             count="14", unit="days"),
    ],

    moments_lead="Six television nights that carried the storyline.",
    moments=[
        dict(year="1998", kind="Raw Is War",
             title="Austin raised on the symbol",
             desc="<b>December 7, 1998</b> &middot; The Ministry ties Steve Austin to The "
                  "Undertaker's symbol and lifts him in front of the TitanTron. The group's first "
                  "big statement against Austin."),
        dict(year="1999", kind="Royal Rumble",
             title="Mabel carried out of the Rumble",
             desc="<b>January 24, 1999</b> &middot; Four Ministry members take Mabel out of the "
                  "match. The next night he is Viscera. Recruitment, Ministry style."),
        dict(year="1999", kind="Backlash",
             title="The limo drives off",
             desc="<b>April 25, 1999</b> &middot; The Undertaker beats Ken Shamrock, then leaves "
                  "with Stephanie McMahon in her father's limousine as the broadcast ends."),
        dict(year="1999", kind="SmackDown pilot",
             title="The Corporate Ministry forms",
             desc="<b>April 29, 1999</b> &middot; The Undertaker and Shane McMahon stand together on "
                  "the first SmackDown. Shane: &ldquo;My plan is getting bigger and better as we "
                  "speak.&rdquo;"),
        dict(year="1999", kind="Over the Edge",
             title="The Undertaker wins the WWF Championship",
             desc="<b>May 23, 1999</b> &middot; Kansas City. The Undertaker beats Steve Austin with "
                  "a fast count from Shane McMahon. The night is remembered for Owen Hart's death "
                  "at the event."),
        dict(year="1999", kind="Raw",
             title="The Higher Power unmasked",
             desc="<b>June 7, 1999</b> &middot; The hood comes off and it is Mr. McMahon, telling "
                  "Austin it had been him all along. The storyline's answer, and its end."),
    ],

    legacy_lead="The Undertaker's darkest character, and the first WWF home for Edge and Christian.",
    legacy=[
        "The Ministry was the furthest the Undertaker character ever went. For most of 1999 he "
        "played a cult leader rather than a supernatural avenger, and the group gave him a WWF "
        "Championship reign at Over the Edge. The Undertaker has said he did not like the "
        "Corporate Ministry, which folded his group into the McMahon storyline. Once the Higher "
        "Power was revealed, the story had nowhere to go. A legitimate injury ended it, and he "
        "came back in May 2000 as the American Badass, a different character altogether.",

        "Its members did better after it than in it. Faarooq and Bradshaw became the APA, and "
        "Bradshaw became JBL, a WWE Champion in 2004. Edge and Christian spent ten weeks in the "
        "group and then became one of the best tag teams of the era. The group came back "
        "only once, as a 2004 callback when JBL sent Gangrel and Viscera after The Undertaker on "
        "SmackDown.",

        "Several of the people in it have died. Paul Bearer died in March 2013, aged 58. Viscera, "
        "Nelson Frazier Jr., died on February 18, 2014. As of November 30, 2026 no Ministry "
        "reunion has been found. The Undertaker retired in 2020 and entered the WWE Hall of Fame "
        "on April 1, 2022.",
    ],
    after=[
        dict(name="The Undertaker", era="May 2000",
             desc="Returned at Judgment Day 2000 as the American Badass, the biker character that "
                  "replaced the Ministry leader."),
        dict(name="The Acolytes", era="Late 1999",
             desc="Became the APA (Acolytes Protection Agency). Faarooq retired in 2004 and entered "
                  "the Hall of Fame in 2012."),
        dict(name="Edge and Christian", era="1999 to 2001",
             desc="Left the Brood and won seven WWF Tag Team Championships in 13 months, including "
                  "the ladder and TLC matches with the Hardy Boyz and the Dudley Boyz."),
        dict(name="Gangrel", era="2024",
             desc="Reunited with Edge, by then Adam Copeland in AEW, at Double or Nothing on May "
                  "26, 2024."),
    ],

    faq_lead="",
    faq=[
        dict(q="Who was in the Ministry of Darkness?",
             a="<b>The Undertaker</b> led it with <b>Paul Bearer</b> as manager. The members were "
               "the <b>Acolytes</b> (Faarooq and Bradshaw), <b>Mideon</b>, <b>Viscera</b> and the "
               "<b>Brood</b> (Edge, Christian and Gangrel), who left in April 1999.",
             q_ld="Who was in the Ministry of Darkness?",
             a_ld="The Ministry of Darkness was led by The Undertaker with Paul Bearer as manager. "
                  "Its members were the Acolytes (Faarooq and Bradshaw), Mideon, Viscera, and the "
                  "Brood (Edge, Christian and Gangrel)."),
        dict(q="When did the Ministry of Darkness form and end?",
             a="The Undertaker announced it on Raw Is War on <b>October 19, 1998</b>, the night "
               "after Judgment Day. Wikipedia dates the full group's debut to January 11, 1999. "
               "It merged into the Corporate Ministry on April 29, 1999 and ended on "
               "<b>September 23, 1999</b>.",
             q_ld="When did the Ministry of Darkness form and end?",
             a_ld="The Undertaker announced the Ministry of Darkness on October 19, 1998. It merged "
                  "into the Corporate Ministry on April 29, 1999 and ended on September 23, "
                  "1999."),
        dict(q="What was the Corporate Ministry?",
             a="The merger of The Undertaker's Ministry with <b>Shane McMahon's</b> Corporation, "
               "formed on the SmackDown pilot on <b>April 29, 1999</b>. It added Big Boss Man, "
               "Triple H, Chyna and the Mean Street Posse to the Ministry, and it lasted until "
               "Shane disbanded it on <b>August 2, 1999</b>.",
             q_ld="What was the Corporate Ministry?",
             a_ld="The Corporate Ministry was the merger of the Ministry of Darkness with Shane "
                  "McMahon's Corporation, formed on April 29, 1999 on the SmackDown pilot. Shane "
                  "McMahon disbanded it on August 2, 1999."),
        dict(q="Who was the Higher Power?",
             a="<b>Mr. McMahon</b>. He was unmasked on the <b>June 7, 1999</b> Raw and told Steve "
               "Austin, &ldquo;It's me, Austin! It was me all along, Austin!&rdquo; The storyline "
               "had been a plan to get back at Austin.",
             q_ld="Who was the Higher Power in the Ministry of Darkness?",
             a_ld="The Higher Power was revealed as Mr. McMahon on the June 7, 1999 episode of Raw. "
                  "The storyline had been a plan to get revenge on Steve Austin."),
        dict(q="What championships did the Ministry of Darkness win?",
             a="Four reigns. <b>The Undertaker</b> held the WWF Championship from May 23 to June 28, "
               "1999. The <b>Acolytes</b> won the WWF Tag Team Championship on May 31 and again on "
               "July 25, 1999. <b>Mideon</b> held the European title from June 21 to July 25, "
               "1999.",
             q_ld="What championships did the Ministry of Darkness win?",
             a_ld="The Undertaker held the WWF Championship from May 23 to June 28, 1999. The "
                  "Acolytes won the WWF Tag Team Championship twice in 1999, and Mideon held the "
                  "WWF European Championship from June 21 to July 25, 1999."),
        dict(q="What happened with Stephanie McMahon in the Ministry storyline?",
             a="In the TV storyline, the Ministry abducted her after WrestleMania XV and Ken "
               "Shamrock found her. At Backlash on <b>April 25, 1999</b> The Undertaker drove off "
               "with her, and on the next Raw he staged a &ldquo;Black Wedding&rdquo; that Steve "
               "Austin stopped.",
             q_ld="What happened with Stephanie McMahon in the Ministry of Darkness storyline?",
             a_ld="In the storyline, the Ministry abducted Stephanie McMahon after WrestleMania XV. "
                  "The Undertaker drove off with her at Backlash on April 25, 1999, and Steve "
                  "Austin stopped a staged ceremony on the next night's Raw."),
        dict(q="Were Edge and Christian in the Ministry of Darkness?",
             a="Yes, as part of the <b>Brood</b> with Gangrel, from February 1 to April 12, 1999. "
               "Accounts differ on why they left. The Brood's Wikipedia article says Edge and "
               "Gangrel refused to sacrifice Christian after he gave Ken Shamrock Stephanie "
               "McMahon's location. The Ministry article says they refused to sacrifice Shamrock.",
             q_ld="Were Edge and Christian in the Ministry of Darkness?",
             a_ld="Yes. Edge and Christian were in the Ministry of Darkness as part of the Brood "
                  "with Gangrel, from February 1 to April 12, 1999, when they left the group."),
        dict(q="How did the Ministry of Darkness end?",
             a="In stages. The Higher Power reveal on June 7, 1999 ended the storyline. Shane "
               "McMahon disbanded the Corporate Ministry on August 2. The Undertaker kept Mideon "
               "and Viscera around while teaming with Big Show, then was legitimately injured and "
               "quit in September. The Ministry ended on <b>September 23, 1999</b>.",
             q_ld="How did the Ministry of Darkness end?",
             a_ld="The Higher Power reveal on June 7, 1999 ended the storyline, Shane McMahon "
                  "disbanded the Corporate Ministry on August 2, 1999, and the Ministry ended on "
                  "September 23, 1999 after The Undertaker was injured."),
        dict(q="Did the Ministry of Darkness ever come back?",
             a="Briefly, in <b>September 2004</b>. JBL, the former Acolyte Bradshaw, sent Gangrel and "
               "Viscera after The Undertaker on SmackDown. On September 23, introduced as the "
               "Ministry, they lost a handicap match to him.",
             q_ld="Did the Ministry of Darkness ever come back?",
             a_ld="In September 2004 Gangrel and Viscera, introduced as the Ministry, attacked The "
                  "Undertaker on SmackDown for JBL and lost a handicap match to him on September "
                  "23, 2004."),
    ],

    sources_lead="Every date on this page traces to one of these.",
    sources_note=("Where sources give different start or end dates, the page names each one "
                  "and says what it marks. The full sourced file is data/ministry-of-darkness.md."),
    sources=[
        dict(k="Wikipedia", v="Ministry of Darkness",
             href="https://en.wikipedia.org/wiki/Ministry_of_Darkness"),
        dict(k="Wikipedia", v="Corporate Ministry",
             href="https://en.wikipedia.org/wiki/Corporate_Ministry"),
        dict(k="WWE.com", v="The Corporate Ministry: A History",
             href="https://www.wwe.com/classics/the-corporate-ministry-a-history"),
        dict(k="Wikipedia", v="The Brood",
             href="https://en.wikipedia.org/wiki/The_Brood_(professional_wrestling)"),
        dict(k="Wikipedia", v="Viscera (wrestler)",
             href="https://en.wikipedia.org/wiki/Viscera_(wrestler)"),
        dict(k="Wikipedia", v="List of WWE European Champions",
             href="https://en.wikipedia.org/wiki/List_of_WWE_European_Champions"),
        dict(k="WWE.com", v="World Tag Team Championship title history",
             href="https://www.wwe.com/titlehistory/world-tag-team-championship"),
        dict(k="WWE.com", v="WrestleMania XV results",
             href="https://www.wwe.com/shows/wrestlemania/15/results"),
        dict(k="NPR", v="Paul Bearer dies at age 58",
             href="https://www.npr.org/sections/thetwo-way/2013/03/06/173621534/pro-wrestlings-paul-bearer-dies-at-age-58"),
        dict(k="Wikipedia", v="Ron Simmons",
             href="https://en.wikipedia.org/wiki/Ron_Simmons"),
        dict(k="Wikipedia", v="John Layfield",
             href="https://en.wikipedia.org/wiki/John_Layfield"),
    ],

    explore=[
        dict(href="/wrestlers/the-undertaker/", name="The Undertaker"),
        dict(href="/wrestlers/the-american-badass/", name="The American Badass"),
        dict(href="/wrestlers/ron-simmons/", name="Faarooq (Ron Simmons)"),
        dict(href="/wrestlers/jbl/", name="JBL"),
        dict(href="/wrestlers/edge/", name="Edge"),
        dict(href="/wrestlers/christian/", name="Christian"),
        dict(href="/wrestlers/gangrel/", name="Gangrel"),
        dict(href="/tag-teams/edge-and-christian/", name="Edge and Christian"),
        dict(href="/wrestlers/vince-mcmahon/", name="Mr. McMahon"),
        dict(href="/wrestlers/shane-mcmahon/", name="Shane McMahon"),
        dict(href="/factions/nation-of-domination/", name="The Nation of Domination"),
        dict(href="/factions/", name="All factions"),
    ],

    hub_era="WWF &middot; 1998&ndash;1999",
    hub_members="The Undertaker, Paul Bearer, the Acolytes, Mideon, Viscera, the Brood",
    hub_desc=("The Undertaker's dark congregation recruited by abduction, merged with Shane "
              "McMahon's Corporation, and answered to a Higher Power who turned out to be Mr. "
              "McMahon."),
)
