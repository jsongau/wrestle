# -*- coding: utf-8 -*-
"""The Dangerous Alliance (WCW, 1991-1992).

Built from data/the-dangerous-alliance.md. Every date traces to a source key there.

Sourcing notes for anyone editing this file:

  * founded_iso is November 19, 1991, Clash of the Champions XVII, the night
    Rick Rude won the U.S. title through Dangerously's contract loophole.
    Wikipedia says the group was announced "on the next WCW episode"; that
    episode's air date was not opened, so the page dates the group from the
    Clash and says the announcement followed.
  * dissolved_iso is November 18, 1992, Clash of the Champions XXI, the last
    dated event before the group was gone. Wikipedia only says it had
    disbanded "by the end of November 1992" after Dangerously left WCW in a
    contract dispute. There was no on-air breakup; the page says so.
  * Arn Anderson and Larry Zbyszko are dated November 1991 by the Dangerous
    Alliance article and December 1991 by their own biographies. The member
    cards say "late 1991".
  * Steve Austin's WCW TV title change dates with Barry Windham conflict
    (April 27 / May 23, 1992 on the site's Austin file vs May 9 / June 13,
    1992 in Windham's biography). The page uses month wording and flags it.
  * The Wikipedia infobox spans 1987-1995 because it folds in the AWA clients
    and the ECW revival. This page is the WCW stable; the ECW groups are in
    the timeline as a postscript and in the legacy prose.
  * Two members have died: Rick Rude (April 20, 1999) and Bobby Eaton (August
    4, 2021). Stated plainly, sourced in the .md.
"""

DATA = dict(
    slug="the-dangerous-alliance",
    name="The Dangerous Alliance",
    alternate_names=["Dangerous Alliance", "The Dangerous Alliance"],
    promotion_full="World Championship Wrestling",
    brand="WCW &middot; 1991&ndash;1992",
    h1_a="The Dangerous",
    h1_b="Alliance",
    founded_iso="1991-11-19",
    dissolved_iso="1992-11-18",
    founding_location="Clash of the Champions XVII, Savannah, Georgia",

    title="The Dangerous Alliance: Paul E. Dangerously's WCW stable, 1991-1992 | Wrestle Lore",
    meta_desc=("The Dangerous Alliance, Paul E. Dangerously's WCW stable with Rick Rude, Arn Anderson, "
               "Bobby Eaton, Larry Zbyszko, Steve Austin and Madusa. Members, dated timeline, the "
               "five-star WarGames of 1992, its titles and how it ended."),
    og_title="The Dangerous Alliance (WCW, 1991-1992)",
    og_desc=("Paul E. Dangerously with Rude, Anderson, Eaton, Zbyszko, Austin and Madusa: a year of WCW "
             "gold and a five-star WarGames."),
    tw_desc=("Seven people, one year, three title reigns and a five-star WarGames. Paul Heyman's first "
             "great faction, dated."),
    ld_page_name="The Dangerous Alliance: members, timeline and legacy",
    ld_description=("Professional wrestling stable in World Championship Wrestling led by Paul E. "
                    "Dangerously (Paul Heyman) from November 1991 to November 1992, with Rick Rude, "
                    "Arn Anderson, Bobby Eaton, Larry Zbyszko, Steve Austin and Madusa."),
    ld_knows=["Professional wrestling", "World Championship Wrestling", "WarGames", "Paul Heyman"],

    # ---- hero ----
    chips=[
        dict(html="<b>WCW</b>", gold=False),
        dict(html="<b>Nov&nbsp;19, 1991</b> &ndash; <b>Nov 1992</b>", gold=True),
        dict(html="<b>7</b> members", gold=False),
        dict(html="<b>3</b> title reigns", gold=False),
    ],
    lede=("Paul E. Dangerously got himself fired as an announcer and came back with an army. For one "
          "year in WCW his Dangerous Alliance held the U.S. title, the World tag titles and the "
          "Television title, and lost the best WarGames match of its era."),

    # ---- tale of the tape ----
    tape=[
        dict(label="Promotion", value="World Championship Wrestling"),
        dict(label="Active", value="Nov 19, 1991 &ndash; Nov 1992",
             sub="From Clash XVII to Dangerously's exit from WCW. No single on-air breakup."),
        dict(label="Leader", value='<a href="/wrestlers/paul-heyman/">Paul E. Dangerously</a>',
             sub="Paul Heyman, under the managing name he used from 1987."),
        dict(label="Members", value="7"),
        dict(label="Titles held", value="U.S., World Tag Team, Television"),
        dict(label="Biggest match", value="WarGames, WrestleWar, May 17, 1992",
             sub="Lost to Sting's Squadron. Five stars from Dave Meltzer."),
        dict(label="Expelled", value="Larry Zbyszko (May 1992)"),
        dict(label="Fired", value="Madusa (October 25, 1992)"),
    ],

    # ---- 01 overview ----
    overview_lead="What it was, how it started, and why it ended.",
    stats=[("12", "months"), ("7", "members"), ("3", "title reigns"),
           ("378", "days Rude held the U.S. title"), ("5", "stars for WarGames")],
    overview=[
        "The Dangerous Alliance was a WCW stable led by <b>Paul E. Dangerously</b>, the name Paul "
        "Heyman used as a manager. It ran from <b>November 19, 1991</b>, when Rick Rude won the "
        "United States title at Clash of the Champions XVII, to <b>November 1992</b>, when Heyman left "
        "WCW. The members were <b>Rick Rude</b>, <b>Arn Anderson</b>, <b>Bobby Eaton</b>, <b>Larry "
        "Zbyszko</b>, <b>Steve Austin</b> and <b>Madusa</b>.",

        "The story began with a storyline firing. WCW &ldquo;fired&rdquo; Dangerously as an announcer, "
        "and at Halloween Havoc on <b>October 27, 1991</b> in Chattanooga he unmasked the Halloween "
        "Phantom as Rick Rude. Three weeks later in Savannah, Lex Luger attacked Sting's knee while "
        "Madusa distracted him, Dangerously used a contract loophole to put Rude in the ring with the "
        "injured Sting, and Rude won the U.S. title. On the next WCW broadcast Dangerously named the "
        "whole group.",

        "It was a stable of specialists. Rude was the singles champion. Anderson and Eaton won the "
        "World tag titles on <b>January 16, 1992</b>. Austin, still called &ldquo;Stunning&rdquo; "
        "Steve Austin, carried the Television title. Zbyszko was the veteran, and Madusa was Rude's "
        "valet. Their rivals were the top babyfaces of WCW: Sting, Ricky Steamboat, Barry Windham, "
        "Dustin Rhodes and Nikita Koloff.",

        "The peak and the turn came on the same night. At WrestleWar on <b>May 17, 1992</b> the "
        "Alliance lost a two-ring WarGames match to Sting's Squadron when Zbyszko swung a metal hook "
        "at Sting and hit Eaton instead. Dave Meltzer rated it five stars. Zbyszko was thrown out, "
        "Dangerously fired Madusa at Halloween Havoc in October, and by the end of November 1992 "
        "Dangerously had left WCW in a contract dispute and the group was gone.",
    ],

    # ---- 02 members ----
    members_lead=("Seven people, counting the manager: three champions, two veterans, a valet and the man "
                  "doing the talking."),
    members_note=("<b>Not members:</b> Lex Luger attacked Sting at Clash XVII but is not listed with the "
                  "group. Michael Hayes is listed as a manager Anderson and Eaton worked with for a "
                  "time. The 1993 to 1995 ECW versions of the Dangerous Alliance had different "
                  "members and are covered in the timeline."),
    members=[
        dict(name="Paul E. Dangerously", slug="paul-heyman", ld_role="Leader and manager",
             dates="Oct 1991 &ndash; Nov 1992", start_iso="1991-10-27", end_iso="1992-11-18",
             role="Leader &middot; manager",
             note=("Paul Heyman under his managing name. Unmasked Rude as the Halloween Phantom, "
                   "announced the group, and ended it by leaving WCW after a contract dispute in late "
                   "1992. PWI named him Manager of the Year for 1992.")),
        dict(name="Rick Rude", slug="rick-rude", ld_role="Member",
             dates="Oct 27, 1991 &ndash; Nov 1992", start_iso="1991-10-27", end_iso="1992-11-18",
             role="U.S. Champion &middot; the centerpiece",
             note=("Returned to WCW as the masked Halloween Phantom and won the U.S. title from Sting on "
                   "November 19, 1991. Held it 378 days until it was vacated through injury on "
                   "December 1, 1992. Died April 20, 1999, at 40.")),
        dict(name="Arn Anderson", slug="arn-anderson", ld_role="Member",
             dates="Late 1991 &ndash; Nov 1992", start_iso="1991-11-19", end_iso="1992-11-18",
             role="Tag champion &middot; the Enforcer",
             note=("Came in from the Enforcers with Zbyszko. Won the WCW World tag titles with Eaton "
                   "on January 16, 1992. Later called the group one of the greatest gatherings of "
                   "talent ever.")),
        dict(name="Bobby Eaton", slug="bobby-eaton", ld_role="Member",
             dates="Nov 1991 &ndash; Nov 1992", start_iso="1991-11-19", end_iso="1992-11-18",
             role="Tag champion &middot; the Midnight Express veteran",
             note=("Helped Dangerously and Rude at Clash XVII. Held the World tag titles with Anderson "
                   "for 108 days. Was the man who submitted in WarGames. Died August 4, 2021, at 62.")),
        dict(name="Larry Zbyszko", slug="larry-zbyszko", ld_role="Member",
             dates="Late 1991 &ndash; May 17, 1992", start_iso="1991-11-19", end_iso="1992-05-17",
             role="Member &middot; expelled",
             note=("Anderson's tag partner in the Enforcers. His missed swing with a metal hook cost "
                   "the Alliance WarGames, and he was thrown out of the group. He moved into "
                   "commentary by the end of 1992.")),
        dict(name="Steve Austin", slug="stunning-steve-austin", ld_role="Member",
             dates="Nov 1991 &ndash; 1992", start_iso="1991-11-19",
             role="TV Champion &middot; &ldquo;Stunning&rdquo; Steve",
             note=("WCW World Television Champion when the group formed. Lost the title to Barry "
                   "Windham in spring 1992, won it back, and lost it to Steamboat on September 2, "
                   "1992. Later formed a tag team with Brian Pillman.")),
        dict(name="Madusa", slug="alundra-blayze", ld_role="Valet",
             dates="Nov 19, 1991 &ndash; Oct 25, 1992", start_iso="1991-11-19", end_iso="1992-10-25",
             role="Valet &middot; fired on air",
             note=("Rude's valet. Distracted Sting at Clash XVII so Luger could attack his knee. Fired "
                   "by Dangerously at Halloween Havoc on October 25, 1992, then went after him. Later "
                   "wrestled in the WWF as Alundra Blayze.")),
    ],

    # ---- 03 timeline ----
    timeline_lead=("Three prologue beats come first, because the Alliance was built from titles and "
                   "grudges that already existed. The ECW postscript is last."),
    timeline=[
        dict(when="Jun 3, 1991", title="Prologue &middot; Austin's TV title",
             desc="Steve Austin beats Bobby Eaton for the WCW World Television Championship in a match "
                  "that aired June 29. Austin is still champion when the group forms."),
        dict(when="Sep 5, 1991", title="Prologue &middot; the Enforcers",
             desc="Arn Anderson and Larry Zbyszko win the vacant WCW World Tag Team titles at Clash of "
                  "the Champions XVI in Augusta."),
        dict(when="Oct 27, 1991", title="Halloween Havoc &middot; the Phantom unmasked",
             desc="In Chattanooga, Paul E. Dangerously, written off as a fired announcer, unmasks the "
                  "Halloween Phantom as Rick Rude. The same night Anderson and Zbyszko slam a car door "
                  "on Barry Windham's hand."),
        dict(when="Nov 19, 1991", title="Clash XVII &middot; the founding night",
             desc="In Savannah, Lex Luger attacks Sting's knee while Madusa distracts him, and Rude beats "
                  "the injured Sting for the U.S. title through Dangerously's contract loophole. The "
                  "Enforcers lose the tag titles to Ricky Steamboat and Dustin Rhodes."),
        dict(when="Nov 1991", title="The group is named",
             desc="On the next WCW broadcast Dangerously announces the Dangerous Alliance: Rude, Eaton, "
                  "Anderson, Zbyszko, Madusa and Steve Austin."),
        dict(when="Jan 16, 1992", title="World tag titles",
             desc="Anderson and Eaton beat Steamboat and Rhodes for the WCW World Tag Team titles at a "
                  "house show in Jacksonville."),
        dict(when="Feb 29, 1992", title="SuperBrawl II",
             desc="In Milwaukee, Rude retains the U.S. title against Steamboat. Anderson and Eaton keep "
                  "the tag titles when the Steiner Brothers are disqualified after a reversed pinfall."),
        dict(when="Spring 1992", title="Austin and Windham trade the TV title",
             desc="Austin loses the Television title to Barry Windham in a two out of three falls match "
                  "and wins it back a few weeks later. The sources give two sets of dates."),
        dict(when="May 3, 1992", title="Tag titles lost",
             desc="The Steiner Brothers take the World tag titles from Anderson and Eaton after 108 "
                  "days."),
        dict(when="May 17, 1992", title="WrestleWar &middot; WarGames",
             desc="In Jacksonville, Sting's Squadron (Sting, Windham, Rhodes, Steamboat and Nikita "
                  "Koloff) beat the Alliance. Rude pulls off a turnbuckle, Zbyszko swings the metal hook "
                  "at Sting and hits Eaton, and Sting wins with an armbar on Eaton. Zbyszko is thrown "
                  "out of the group."),
        dict(when="Jun 20, 1992", title="Beach Blast",
             desc="Steamboat beats Rude in an Iron Man match. Rude stays U.S. Champion."),
        dict(when="Sep 2, 1992", title="Clash XX &middot; Austin loses the TV title",
             desc="Steamboat beats Austin for the Television Championship in Atlanta."),
        dict(when="Oct 25, 1992", title="Halloween Havoc &middot; Madusa fired",
             desc="Dangerously fires Madusa in public. Rude wins by disqualification over NWA champion "
                  "Masahiro Chono."),
        dict(when="Nov 18, 1992", title="Clash XXI &middot; Madusa vs Dangerously",
             desc="In Macon, Madusa gets her match with Dangerously. Sources disagree on the finish: a "
                  "count-out win for Madusa or a five-minute time limit."),
        dict(when="Nov 1992", title="The end",
             desc="By the end of the month Dangerously has left WCW after a contract dispute, and the "
                  "group is finished. There is no on-air breakup."),
        dict(when="Dec 1, 1992", title="Rude's title vacated",
             desc="An injury forces Rude to give up the U.S. title after 378 days."),
        dict(when="1993", title="Postscript &middot; the ECW revival",
             desc="Heyman revives the name in Eastern Championship Wrestling with Jimmy Snuka, Don "
                  "Muraco, The Dark Patriot and Eddie Gilbert. A final version with The Tazmaniac, "
                  "Sabu and 911 ends in July 1995."),
    ],

    # ---- 04 championships ----
    titles_lead="Three reigns, all on WCW's main title ladder below the world championship.",
    titles_note=("Austin's first Television reign began June 3, 1991, before the group, and ran into its "
                 "first months; it is not counted as a group reign. The Dangerous Alliance article also "
                 "credits Anderson and Zbyszko's tag reign, which ended on November 19, 1991, the night "
                 "the group started, and a later Anderson TV reign outside this window. Neither is "
                 "counted. The Austin reign dates are flagged in the fact file because two sources "
                 "disagree."),
    titles=[
        dict(ic="&#9733;", name="WCW United States Heavyweight Championship",
             sub="<b>Rick Rude</b> &middot; won November 19, 1991 at Clash XVII from Sting. Vacated "
                 "through injury on December 1, 1992. WWE counts 377 days.",
             count="378", unit="days"),
        dict(ic="&#9819;", name="WCW World Tag Team Championship",
             sub="<b>Arn Anderson &amp; Bobby Eaton</b> &middot; won January 16, 1992 from Ricky "
                 "Steamboat and Dustin Rhodes. Lost May 3, 1992 to the Steiner Brothers.",
             count="108", unit="days"),
        dict(ic="&#9819;", name="WCW World Television Championship",
             sub="<b>Steve Austin</b> &middot; regained from Barry Windham in May or June 1992. Lost "
                 "September 2, 1992 to Ricky Steamboat at Clash XX.",
             count="1", unit="reign"),
    ],

    # ---- 05 moments ----
    moments_lead="Six nights that tell the story.",
    moments=[
        dict(year="1991", kind="Halloween Havoc", title="The Phantom unmasked",
             desc="<b>October 27, 1991</b> &middot; Chattanooga. Dangerously pulls the mask off the "
                  "Halloween Phantom and shows the crowd Rick Rude. The group's first member is "
                  "revealed before the group has a name."),
        dict(year="1991", kind="Clash XVII", title="Rude takes the U.S. title",
             desc="<b>November 19, 1991</b> &middot; Savannah. Luger hurts Sting's knee, Madusa "
                  "provides the distraction, and Dangerously's loophole gets Rude the title. The "
                  "Alliance's founding night."),
        dict(year="1992", kind="SuperBrawl II", title="Rude vs Steamboat",
             desc="<b>February 29, 1992</b> &middot; Milwaukee. Rude keeps the U.S. title against "
                  "Steamboat, the start of a rivalry that runs through WarGames and Beach Blast."),
        dict(year="1992", kind="WrestleWar", title="WarGames",
             desc="<b>May 17, 1992</b> &middot; Jacksonville. Two rings and two five-man teams. "
                  "Zbyszko's missed swing gives Sting the submission on Eaton. Dave Meltzer rated it "
                  "five stars."),
        dict(year="1992", kind="Beach Blast", title="The Iron Man match",
             desc="<b>June 20, 1992</b>. Steamboat beats Rude in an Iron Man match, the singles peak of "
                  "their feud."),
        dict(year="1992", kind="Halloween Havoc", title="Madusa fired",
             desc="<b>October 25, 1992</b>. Dangerously fires Madusa on camera. She comes after him, "
                  "and a month later the group is over."),
    ],

    # ---- 06 legacy ----
    legacy_lead="What one year of the Alliance left behind.",
    legacy=[
        "<b>Status:</b> the WCW Dangerous Alliance ended in November 1992. Heyman reused the name in Eastern Championship Wrestling from 1993 to 1995, with "
        "different members. Two of the WCW members have died: Rick Rude on April 20, 1999, at 40, and "
        "Bobby Eaton on August 4, 2021, at 62.",

        "Arn Anderson later called the group &ldquo;one of the greatest gatherings of talent "
        "ever&rdquo; and blamed WCW's bookers of the time, Jim Herd, Kip Allen Frey and Bill Watts, for "
        "not building on it. The awards back up the talent: PWI named Heyman Manager of the Year for "
        "1992, and the Wrestling Observer named Rude Best Heel of 1992.",

        "The group is also the first full version of Paul Heyman's later role: a manager who talks for "
        "a set of very different wrestlers and makes them read as one threat. Austin left it for the "
        "Hollywood Blonds with Brian Pillman and later became Stone Cold Steve Austin in the WWF. "
        "Heyman went on to book ECW from 1993.",
    ],
    after=[
        dict(era="After November 1992", name="Paul E. Dangerously",
             desc="Left WCW after a contract dispute. Revived the Dangerous Alliance name in Eastern "
                  "Championship Wrestling in 1993."),
        dict(era="After 1992", name="Steve Austin",
             desc="Formed the Hollywood Blonds with Brian Pillman. Won the WCW World tag titles with "
                  "him in 1993."),
        dict(era="After May 1992", name="Larry Zbyszko",
             desc="A babyface for the first time since 1980. Moved to commentary, with his first major "
                  "appearance at Starrcade 1992."),
        dict(era="Died April 20, 1999", name="Rick Rude",
             desc="Held the U.S. title until December 1, 1992. A 1994 back injury ended his in-ring career. "
                  "In 1997 he appeared in ECW, with D-Generation X, and on Raw and Nitro on the same "
                  "night, November 17."),
        dict(era="Died August 4, 2021", name="Bobby Eaton",
             desc="Released by Bill Watts, worked Smoky Mountain Wrestling, and was rehired by WCW in "
                  "1993."),
        dict(era="After October 1992", name="Madusa",
             desc="Joined the WWF as Alundra Blayze and won the WWF Women's Championship three times "
                  "between 1993 and 1995."),
    ],

    # ---- 07 faq ----
    faq_lead="",
    faq=[
        dict(q="Who was in the Dangerous Alliance?",
             a="Paul E. Dangerously (Paul Heyman) as leader, with <b>Rick Rude</b>, <b>Arn "
               "Anderson</b>, <b>Bobby Eaton</b>, <b>Larry Zbyszko</b>, <b>Steve Austin</b> and "
               "<b>Madusa</b>.",
             q_ld="Who was in the Dangerous Alliance?",
             a_ld="The Dangerous Alliance in WCW was led by Paul E. Dangerously (Paul Heyman) and "
                  "included Rick Rude, Arn Anderson, Bobby Eaton, Larry Zbyszko, Steve Austin and "
                  "Madusa."),
        dict(q="When was the Dangerous Alliance formed?",
             a="It dates from <b>Clash of the Champions XVII on November 19, 1991</b>, when Rick Rude "
               "beat Sting for the U.S. title through Dangerously's contract loophole. Dangerously "
               "announced the full group on the next WCW broadcast. Rude had been revealed as his "
               "client at Halloween Havoc on October 27, 1991.",
             q_ld="When was the Dangerous Alliance formed?",
             a_ld="The Dangerous Alliance formed around Clash of the Champions XVII on November 19, "
                  "1991, when Rick Rude won the WCW United States Championship from Sting, and Paul "
                  "E. Dangerously announced the group on the following WCW broadcast."),
        dict(q="When did the Dangerous Alliance break up?",
             a="By the end of <b>November 1992</b>. Zbyszko was thrown out after WrestleWar in May, "
               "Madusa was fired at Halloween Havoc on October 25, and the group ended when "
               "Dangerously left WCW after a contract dispute. There was no single on-air breakup.",
             q_ld="When did the Dangerous Alliance break up?",
             a_ld="The Dangerous Alliance had disbanded by the end of November 1992, after Paul E. "
                  "Dangerously left WCW following a contract dispute. Larry Zbyszko had been expelled "
                  "in May 1992 and Madusa fired in October 1992."),
        dict(q="What titles did the Dangerous Alliance hold?",
             a="Three main reigns: Rick Rude's WCW U.S. title (378 days from November 19, 1991), Arn "
               "Anderson and Bobby Eaton's WCW World Tag Team title (January 16 to May 3, 1992), and "
               "Steve Austin's WCW Television title, which he held when the group formed and won "
               "back in 1992.",
             q_ld="What championships did the Dangerous Alliance hold?",
             a_ld="Rick Rude held the WCW United States Championship from November 19, 1991 for 378 "
                  "days, Arn Anderson and Bobby Eaton held the WCW World Tag Team Championship from "
                  "January 16 to May 3, 1992, and Steve Austin held the WCW World Television "
                  "Championship."),
        dict(q="Was the 1992 WarGames match really five stars?",
             a="Yes, by Dave Meltzer's rating. The WarGames match at WrestleWar on <b>May 17, 1992</b> "
               "in Jacksonville, Sting's Squadron against the Alliance, is on the list of matches he "
               "rated five stars or higher.",
             q_ld="Was the Dangerous Alliance WarGames match rated five stars?",
             a_ld="Yes. Dave Meltzer rated the WarGames match at WCW WrestleWar on May 17, 1992, Sting's "
                  "Squadron against the Dangerous Alliance, five stars."),
        dict(q="Why was Larry Zbyszko kicked out of the Dangerous Alliance?",
             a="In the WarGames match he swung a metal hook taken from the turnbuckle at Sting, hit "
               "teammate Bobby Eaton instead, and Sting made Eaton submit to an armbar. The Alliance "
               "lost and Zbyszko was expelled.",
             q_ld="Why was Larry Zbyszko expelled from the Dangerous Alliance?",
             a_ld="During the WarGames match at WrestleWar on May 17, 1992, Larry Zbyszko swung a metal "
                  "hook at Sting and hit Bobby Eaton, who then submitted to Sting's armbar. Zbyszko "
                  "was expelled from the group afterward."),
        dict(q="Was Steve Austin in the Dangerous Alliance?",
             a="Yes, as &ldquo;Stunning&rdquo; Steve Austin. He was WCW Television Champion when the "
               "group formed and held that title twice during its run. After the Alliance he formed "
               "the Hollywood Blonds with Brian Pillman.",
             q_ld="Was Steve Austin a member of the Dangerous Alliance?",
             a_ld="Yes. Stunning Steve Austin was a member of the Dangerous Alliance in WCW from "
                  "November 1991 and held the WCW World Television Championship during the group's "
                  "run. He later teamed with Brian Pillman as the Hollywood Blonds."),
        dict(q="Why was Madusa fired from the group?",
             a="It was a storyline. Dangerously fired her in public at <b>Halloween Havoc on October "
               "25, 1992</b>, and she went after him. They met at Clash of the Champions XXI on "
               "November 18, 1992, where sources disagree on whether she won by count-out or the "
               "match went to a time limit.",
             q_ld="Why was Madusa fired from the Dangerous Alliance?",
             a_ld="In a storyline, Paul E. Dangerously fired Madusa publicly at Halloween Havoc on "
                  "October 25, 1992. She then feuded with him and faced him at Clash of the Champions "
                  "XXI on November 18, 1992."),
        dict(q="Was there a Dangerous Alliance in ECW?",
             a="Yes. Heyman revived the name in Eastern Championship Wrestling in 1993 with Jimmy "
               "Snuka, Don Muraco, The Dark Patriot and Eddie Gilbert. A final version with The "
               "Tazmaniac, Sabu and 911 ended in July 1995 after Taz suffered a neck injury.",
             q_ld="Was there a Dangerous Alliance in ECW?",
             a_ld="Paul Heyman revived the Dangerous Alliance name in Eastern Championship Wrestling "
                  "in 1993 with Jimmy Snuka, Don Muraco, The Dark Patriot and Eddie Gilbert. The last "
                  "version, with The Tazmaniac, Sabu and 911, disbanded in July 1995."),
    ],

    # ---- 08 sources ----
    sources_lead="Every date on this page traces to one of these.",
    sources_note=("Where sources disagree, both readings are kept in data/the-dangerous-alliance.md: "
                  "the join month for Anderson and Zbyszko, Austin's TV title dates, and the Clash XXI "
                  "finish."),
    sources=[
        dict(k="Wikipedia", v="Dangerous Alliance",
             href="https://en.wikipedia.org/wiki/Dangerous_Alliance"),
        dict(k="Wikipedia", v="WrestleWar (1992)",
             href="https://en.wikipedia.org/wiki/WrestleWar_(1992)"),
        dict(k="Wikipedia", v="List of WCW United States Heavyweight Champions",
             href="https://en.wikipedia.org/wiki/List_of_WCW_United_States_Heavyweight_Champions"),
        dict(k="Wikipedia", v="List of WCW World Tag Team Champions",
             href="https://en.wikipedia.org/wiki/List_of_WCW_World_Tag_Team_Champions"),
        dict(k="Wikipedia", v="SuperBrawl II",
             href="https://en.wikipedia.org/wiki/SuperBrawl_II"),
        dict(k="Wikipedia", v="Beach Blast (1992)",
             href="https://en.wikipedia.org/wiki/Beach_Blast_(1992)"),
        dict(k="Wikipedia", v="Halloween Havoc (1991)",
             href="https://en.wikipedia.org/wiki/Halloween_Havoc_(1991)"),
        dict(k="Wikipedia", v="Halloween Havoc (1992)",
             href="https://en.wikipedia.org/wiki/Halloween_Havoc_(1992)"),
        dict(k="Wikipedia", v="Barry Windham",
             href="https://en.wikipedia.org/wiki/Barry_Windham"),
        dict(k="Wikipedia", v="Madusa",
             href="https://en.wikipedia.org/wiki/Madusa"),
        dict(k="Wikipedia", v="Matches rated five stars or more by Dave Meltzer",
             href="https://en.wikipedia.org/wiki/List_of_professional_wrestling_matches_rated_5_or_more_stars_by_Dave_Meltzer"),
        dict(k="Las Vegas Sun (AP)", v="Rick Rude obituary, April 1999",
             href="https://lasvegassun.com/news/1999/apr/29/wrestling-villain-was-not-the-real-rick-rude/"),
        dict(k="Sports Illustrated", v="Bobby Eaton dies at 62",
             href="https://www.si.com/wrestling/2021/08/05/bobby-eaton-midnight-express-death"),
    ],

    # ---- outbound cross-links ----
    explore=[
        dict(href="/wrestlers/paul-heyman/", name="Paul Heyman"),
        dict(href="/wrestlers/sting/", name="Sting"),
        dict(href="/wrestlers/ricky-steamboat/", name="Ricky Steamboat"),
        dict(href="/wrestlers/barry-windham/", name="Barry Windham"),
        dict(href="/factions/four-horsemen/", name="The Four Horsemen"),
        dict(href="/tag-teams/the-midnight-express/", name="The Midnight Express"),
        dict(href="/tag-teams/the-steiner-brothers/", name="The Steiner Brothers"),
        dict(href="/titles/united-states-championship/", name="United States Championship"),
        dict(href="/factions/", name="All factions"),
    ],
)
