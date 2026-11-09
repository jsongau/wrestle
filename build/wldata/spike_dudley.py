# -*- coding: utf-8 -*-
"""Spike Dudley - dossier data.

Built FROM data/spike-dudley.md (compiled November 9, 2026). Every fact below
traces to a source listed in that file: Wikipedia's Spike Dudley, Dudley Boyz,
event and title-history pages, thehistoryofwwe.com TV results, WWE.com,
Fightful, Cultaholic, Wrestling Inc and F4W.

Status, verified for November 9, 2026: RETIRED from the ring (last match
December 3, 2023) and working in finance. He walked Team 3D to the ring as
Brother Runt at Bound for Glory on October 12, 2025. In 2026 he filed to
trademark "Spike Dudley", WWE moved to oppose, he abandoned the filing, and
WWE filed its own application on November 6, 2026.

New page: there was no earlier /wrestlers/spike-dudley/ to harvest.

Brief premise check: the task brief mentions "tag titles with the Dudleys" in
WWF/WWE. No source shows Spike holding a WWE tag title WITH Bubba Ray or D-Von.
His one WWF tag reign was with Tazz, won FROM the Dudleys on January 7, 2002.
His ECW tag reigns were with Balls Mahoney, also won from the Dudleys.

Deliberate omissions:
  * No career win-loss total. Cagematch is JS-gated and no verified total exists.
  * No star ratings on the signature cards. No Observer figure was verified.
  * No walk-out theme band and no social links. Neither was verified.
  * The Undertaker chokeslam Bully Ray cites is undated in the source, so it has
    no record row.
"""

ROWS = [
    # ------------------------------------------------------------ ECW
    dict(result="W", date="1997-08-09", promo="ECW", landmark=True,
         event="Born to Be Wired", opponent="Bam Bam Bigelow",
         stip="Singles. Victory roll upset that made him the Giant Killer", title=""),
    dict(result="L", date="1997-08-17", promo="ECW",
         event="Hardcore Heaven", opponent="Bam Bam Bigelow",
         stip="Singles rematch, Bigelow's ECW pay-per-view debut", title=""),
    dict(result="L", date="1997-09-20", promo="ECW", landmark=True,
         event="As Good as It Gets", opponent="Bam Bam Bigelow",
         stip="Singles. Bigelow threw him into the crowd, and the fans carried him", title=""),
    dict(result="W", date="1999-07-18", promo="ECW", landmark=True, type="tag",
         event="Heat Wave", opponent="The Dudley Boyz",
         stip="Tag, with Balls Mahoney. Took the belts from his old brothers",
         title="ECW World Tag Team Championship"),
    dict(result="L", date="1999-08-13", promo="ECW", type="tag",
         event="Hardcore TV (Cleveland)", opponent="The Dudley Boyz",
         stip="Tag, with Balls Mahoney", title="ECW World Tag Team Championship"),
    dict(result="W", date="1999-08-14", promo="ECW", type="tag",
         event="Hardcore TV (Toledo)", opponent="The Dudley Boyz",
         stip="Tag, with Balls Mahoney. Regained a day later", title="ECW World Tag Team Championship"),
    dict(result="L", date="1999-08-26", promo="ECW", type="tag",
         event="The Last Show at the Madhouse", opponent="The Dudley Boyz",
         stip="Impromptu tag match, with Balls Mahoney", title="ECW World Tag Team Championship"),
    dict(result="L", date="2000-01-09", promo="ECW", landmark=True,
         event="Guilty as Charged", opponent="Mike Awesome",
         stip="Main event. Awesome Bomb off the top through a table",
         title="ECW World Heavyweight Championship"),
    # ------------------------------------------------------------ WWF / WWE
    dict(result="L", date="2001-06-12", promo="WWE",
         event="SmackDown (aired June 14)", opponent="Steve Austin",
         stip="Singles, Molly Holly in his corner. Austin won with the Stunner", title=""),
    dict(result="W", date="2002-01-07", promo="WWE", landmark=True, type="tag",
         event="Raw (Madison Square Garden)", opponent="The Dudley Boyz",
         stip="Hardcore match, with Tazz. Pinned Bubba Ray through a table",
         title="WWF Tag Team Championship"),
    dict(result="W", date="2002-01-20", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The Dudley Boyz",
         stip="Tag, with Tazz. Retained when D-Von tapped to the Tazzmission",
         title="WWF Tag Team Championship"),
    dict(result="L", date="2002-02-19", promo="WWE", type="tag",
         event="SmackDown (aired February 21)", opponent="Billy & Chuck",
         stip="Tag, with Tazz. The 43-day reign ends", title="WWF Tag Team Championship"),
    dict(result="W", date="2002-03-17", promo="WWE", landmark=True, type="tag",
         event="WrestleMania X8", opponent="Maven",
         stip="Pinned Maven during his defense against Goldust. The Hurricane took it backstage",
         title="WWF Hardcore Championship"),
    dict(result="W", date="2002-04-08", promo="WWE", landmark=True,
         event="Raw", opponent="William Regal",
         stip="Singles, about three seconds, with Regal's own brass knuckles",
         title="WWF European Championship"),
    dict(result="L", date="2002-05-06", promo="WWE",
         event="Raw", opponent="William Regal",
         stip="Singles. Half crab while Spike wrestled on a sprained ankle",
         title="WWF European Championship"),
    dict(result="W", date="2002-08-26", promo="WWE", type="tag",
         event="Raw (Madison Square Garden)", opponent="William Regal & Christopher Nowinski",
         stip="Tag, with Bubba Ray Dudley", title=""),
    dict(result="W", date="2002-11-17", promo="WWE", landmark=True, type="tag",
         event="Survivor Series", opponent="3-Minute Warning & Rico",
         stip="Tables match, with Bubba Ray and Jeff Hardy. D-Von returned to the team", title=""),
    dict(result="W", date="2002-11-18", promo="WWE", type="tag",
         event="Raw", opponent="Rosey, Jamal & Rico",
         stip="Six-man, with Bubba Ray and D-Von", title=""),
    dict(result="W", date="2004-07-29", promo="WWE", landmark=True,
         event="SmackDown", opponent="Rey Mysterio",
         stip="Singles. His brothers cheated for him, and the heel turn began",
         title="WWE Cruiserweight Championship"),
    dict(result="L", date="2004-12-12", promo="WWE",
         event="Armageddon", opponent="Funaki",
         stip="Singles. Funaki won with a bridging pin", title="WWE Cruiserweight Championship"),
    # ------------------------------------------------------------ TNA
    dict(result="W", date="2006-04-23", promo="TNA", type="tag",
         event="Lockdown", opponent="Team Canada",
         stip="Six-man Six Sides of Steel, as Brother Runt with Team 3D", title=""),
    dict(result="L", date="2006-08-13", promo="TNA",
         event="Hard Justice", opponent="Abyss",
         stip="Singles. Black Hole Slam onto thumbtacks", title=""),
    dict(result="L", date="2006-10-22", promo="TNA", landmark=True, type="tag",
         event="Bound for Glory", opponent="Samoa Joe; Abyss; Raven",
         stip="Monster's Ball, Jake Roberts as referee. Samoa Joe won", title=""),
    # ------------------------------------------------------------ independents
    dict(result="W", date="2023-12-03", promo="IND", landmark=True, type="tag",
         event="LIVE Pro Wrestling: Whaling City Rumble", opponent="Tag team",
         stip="His final match, a win", title=""),
]

DATA = dict(
    slug="spike-dudley",
    art="spike-dudley",
    name="Spike Dudley",
    realname="Matthew Jonathan Hyson",
    epithet="The Giant Killer",
    hook="Record & Titles",

    meta_desc=("Spike Dudley, ECW's Giant Killer: the 1997 Bam Bam Bigelow upset, a WWF tag title "
               "with Tazz, 7 Hardcore reigns, Cruiserweight gold and Brother Runt in TNA."),
    og_desc=("Matt Hyson, a Skidmore graduate at 150 pounds, beat Bam Bam Bigelow in 1997, got "
             "thrown into the ECW crowd, and won four different WWE titles."),
    tw_desc="Spike Dudley: the Giant Killer of ECW, 7-time Hardcore Champion, Cruiserweight Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1994",
    height_imp="5&#8242;8&#8243;",
    weight_lb="150",
    vitals_tagline="Acid Drop",
    support_note="Read &middot; Watch",
    sp_items=[
        dict(ic="W", title="WWE.com", sub="The Dudley Boyz family profile",
             tag="Visit", href="https://www.wwe.com/superstars/the-dudley-boyz"),
        dict(ic="FTF", title="Fightful", sub="WWE files the Spike Dudley trademark",
             tag="Read", href="https://www.fightful.com/wrestling-news/wwe-files-to-trademark-spike-dudley"),
        dict(ic="WI", title="Wrestling Inc", sub="Bully Ray's Hall of Fame case",
             tag="Read",
             href="https://www.wrestlinginc.com/2234926/wwe-ecw-bully-ray-spike-dudley-deserves-spot-hall-fame/"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Spike_Dudley"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Little Spike Dudley &middot; Brother Runt &middot; the runt of the Dudley family",
    hero_tag="Buffalo, New York &middot; <em>ECW &middot; WWF/WWE &middot; TNA &middot; independents "
             "&middot; 1994&ndash;2023</em>",
    now_label="NOW",
    now_bold="Retired, working in finance",
    now_tail=(" &middot; last match December 3, 2023 &middot; walked Team 3D to the ring as "
              "Brother Runt on October 12, 2025 &middot; WWE filed its own Spike Dudley trademark "
              "on November 6, 2026"),
    hstats=[
        dict(value="7", x=False, label="Hardcore Title Reigns"),
        dict(value="2", x=False, label="ECW Tag Title Reigns"),
        dict(value="4", x=False, label="Different WWF/WWE Titles Held"),
        dict(value="150", x=False, label="Pounds, Billed"),
    ],
    ghost_link="From a Skidmore degree to the ECW crowd and back to a desk job",
    vlabel="Est. 1994 &middot; Buffalo, New York",
    mono="SD",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Spike Dudley</b> (Matthew Hyson, born August 13, 1970, in Buffalo, New York) was the "
        "smallest member of the Dudley family, billed at 5 feet 8 and 150 pounds. On August 9, "
        '1997, at Born to Be Wired in the <a href="/promotions/ecw/">ECW</a> Arena, he beat Bam '
        "Bam Bigelow with a victory roll and became the Giant Killer. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">150</span>'
        '<span class="pull-cap">pounds, billed, when he beat Bam Bam Bigelow in 1997</span></span>'
        "Six weeks later, at As Good as It Gets, Bigelow threw him into the crowd and the fans "
        "carried him around the building. ECW ran the clip in its television intro for years.",

        "He was the runt of the family and its favorite victim. On February 1, 1997, "
        '<a href="/wrestlers/bully-ray/">Buh Buh Ray</a> and '
        '<a href="/wrestlers/d-von-dudley/">D-Von</a> turned on him, and he took the first 3D '
        "ever delivered. In July 1999 he and Balls Mahoney took the ECW tag titles from those same "
        "brothers. In WWE he took bumps for half the roster, including Brock Lesnar's debut "
        "attack on March 18, 2002. Bully Ray later called him the team's crash test dummy.",

        "A correction, because the brief version gets it wrong: <b>Spike never held a WWE tag "
        "title with the Dudley Boyz</b>. His one WWF tag reign was with Tazz, and they won it "
        "from Bubba Ray and D-Von in a hardcore match at Madison Square Garden on January 7, "
        "2002. His two ECW tag reigns were with Balls Mahoney, also won from the Dudleys. He "
        "did help them win, once: his Acid Drop on Christian set up their tag title win on the "
        "March 19, 2001 Raw.",

        "He won four different titles in WWF/WWE: the World Tag Team Championship with Tazz, "
        "the Hardcore Championship seven times starting at WrestleMania X8, the European "
        "Championship, and the Cruiserweight Championship from Rey Mysterio on July 29, 2004. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">7</span>'
        '<span class="pull-cap">Hardcore Championship reigns in 2002</span></span>'
        'As Brother Runt in <a href="/promotions/tna/">TNA</a> he rejoined Team 3D in 2006. His '
        "last match was in December 2023. In 2026 he works in finance, and WWE filed its own "
        "trademark on his ring name on November 6. Like the rest of "
        '<a href="/tag-teams/the-dudley-boyz/">the Dudley Boyz</a> family, he is not related to '
        "his on-screen brothers.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["ECW", "WWE", "TNA", "IND"],
        promo_labels={"ECW": "ECW", "WWE": "WWF / WWE", "TNA": "TNA", "IND": "Indies"},
        stats=[
            ("2",  "ECW tag reigns"),
            ("1",  "WWF tag reign"),
            ("7",  "Hardcore reigns"),
            ("1",  "European"),
            ("1",  "Cruiserweight"),
            ("3&times;", "vs. Bam Bam Bigelow, 1997"),
        ],
        lead=("Twenty-four documented bouts: the Bigelow trilogy, every title change that names "
              "an opponent, the TNA run and his last match. Six of his seven Hardcore reigns "
              "happened at house shows with no recorded opponent, so only the WrestleMania X8 "
              "win has a row. No win&ndash;loss total is given because no verified one exists. "
              "Taped television is dated by the taping."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The nights people remember him for. Star ratings are left off on purpose: "
                    "no Observer figure was verified for this page."),
    signature=[
        dict(rating="&mdash;", event="Born to Be Wired 1997", opponent="Bam Bam Bigelow",
             stip="Victory roll upset, the night he became the Giant Killer"),
        dict(rating="&mdash;", event="As Good as It Gets 1997", opponent="Bam Bam Bigelow",
             stip="Thrown into the ECW crowd"),
        dict(rating="&mdash;", event="Guilty as Charged 2000", opponent="Mike Awesome",
             stip="ECW World Heavyweight Championship main event"),
        dict(rating="&mdash;", event="Raw, January 7, 2002", opponent="The Dudley Boyz",
             stip="Hardcore match for the tag titles, with Tazz"),
        dict(rating="&mdash;", event="SmackDown, July 29, 2004", opponent="Rey Mysterio",
             stip="Cruiserweight title and the heel turn"),
    ],
    signature_count_word="five",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("12", "Major-promotion reigns"),
            ("4",  "WWF/WWE titles"),
            ("2",  "ECW tag reigns"),
            ("0",  "Halls of fame"),
        ],
        lead=("Every reign below follows the Wikipedia title histories as of November 2026. The "
              "biography text credits eight Hardcore reigns; the title list counts seven."),
        rows=[
            dict(ic="E", name="ECW World Tag Team Championship, with Balls Mahoney", count="2",
                 sub="Heat Wave, July 18, 1999, from the Dudley Boyz &middot; regained in Toledo on "
                     "August 14, 1999 &middot; lost at The Last Show at the Madhouse on August 26"),
            dict(ic="G", name="WWF World Tag Team Championship, with Tazz", count="1",
                 sub="Raw at Madison Square Garden, January 7, 2002, over the Dudley Boyz &middot; "
                     "retained at the Royal Rumble &middot; lost to Billy and Chuck in February"),
            dict(ic="H", name="WWF/WWE Hardcore Championship", count="7",
                 sub="First at WrestleMania X8 on March 17, 2002, from Maven &middot; six more at "
                     "house shows from April to July 2002 under the 24/7 rule"),
            dict(ic="U", name="WWF European Championship", count="1",
                 sub="Raw in Phoenix, April 8, 2002, over William Regal &middot; lost back to Regal "
                     "on May 6, 2002"),
            dict(ic="C", name="WWE Cruiserweight Championship", count="1",
                 sub="SmackDown, July 29, 2004, over Rey Mysterio &middot; lost to Funaki at "
                     "Armageddon on December 12, 2004"),
            dict(ic="I", name="Independent titles", count="4",
                 sub="BTW Heavyweight (Massachusetts, 2010) &middot; BTW Cruiserweight (California) "
                     "&middot; Chaotic Wrestling Tag with Kyle Storm &middot; NYWC Heavyweight"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Teams &amp; Factions",
        lead="The family that beat him up, and the partners he won gold with.",
        cards=[
            dict(era="1996&ndash;2007",
                 name="The Dudley family / Dudley Boyz",
                 members="Spike, Buh Buh Ray (Bubba Ray), D-Von, Big Dick Dudley, Sign Guy Dudley",
                 desc="He joined ECW as the little brother in 1996, was thrown out by Buh Buh Ray "
                      "and D-Von in 1997, then rejoined them in the WWF in 2001 and again in 2002."),
            dict(era="ECW &middot; 1999",
                 name="Spike Dudley and Balls Mahoney",
                 members="Spike Dudley, Balls Mahoney",
                 desc="Two ECW tag title reigns in the summer of 1999, both won from the Dudley "
                      "Boyz."),
            dict(era="WWF &middot; 2002",
                 name="Tazz and Spike Dudley",
                 members="Tazz, Spike Dudley",
                 desc="His trainer and partner. They took the World Tag titles from the Dudleys on "
                      "January 7, 2002 and held them 43 days."),
            dict(era="TNA &middot; 2006&ndash;2007",
                 name="Team 3D and Brother Runt",
                 members="Brother Ray, Brother Devon, Brother Runt",
                 desc="Renamed because WWE owned the Dudley name. The trio won the six-man Six "
                      "Sides of Steel match at Lockdown 2006."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names for the same undersized, unbreakable man.",
        cards=[
            dict(mono="LS", era="ECW &middot; 1996&ndash;2001", name="Little Spike Dudley",
                 desc="The runt with the Acid Drop. His initials and finisher were drug jokes, and "
                      "his best weapon was taking punishment."),
            dict(mono="SD", era="WWF/WWE &middot; 2001&ndash;2005", name="Spike Dudley",
                 desc="Fan favorite, Molly Holly's boyfriend, Hardcore Champion, then a heel "
                      "Cruiserweight Champion in 2004."),
            dict(mono="BR", era="TNA &middot; 2006&ndash;2007, 2025", name="Brother Runt",
                 desc="The TNA name. He wore it again to walk Team 3D out for their last match "
                      "in 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From a teacher's assistant in San Francisco to the ECW crowd and back to a desk job.",
        rows=[
            dict(year="1993", title="Boot camp",
                 desc="After graduating from Skidmore College, enters All Pro Wrestling's Boot Camp "
                      "in Hayward, California in May 1993."),
            dict(year="1996", title="Little Spike Dudley",
                 desc="ECW debut on September 14 at When Worlds Collide II, then on television "
                      "October 1."),
            dict(year="1997", title="The Giant Killer",
                 desc="Takes the first 3D on February 1. Beats Bam Bam Bigelow on August 9, then "
                      "loses rematches at Hardcore Heaven and As Good as It Gets."),
            dict(year="1999", title="ECW tag champion",
                 desc="Wins the tag titles twice with Balls Mahoney, both times from the Dudley Boyz."),
            dict(year="2000", title="Main event, then commissioner",
                 desc="Loses to Mike Awesome for the ECW title on January 9 and hurts his knee. "
                      "Returns as commissioner in June and wrestles again in November."),
            dict(year="2001", title="WWF",
                 desc="Rejoins the Dudleys in the WWF, takes a swanton through a table at "
                      "WrestleMania X-Seven, and loses to Steve Austin on SmackDown."),
            dict(year="2002", title="Three titles in four months",
                 desc="Wins the World Tag titles with Tazz on January 7, the Hardcore title at "
                      "WrestleMania X8, and the European title on April 8."),
            dict(year="2004", title="Cruiserweight Champion",
                 desc="Beats Rey Mysterio on July 29 with his brothers' help. Loses to Funaki on "
                      "December 12."),
            dict(year="2005", title="Released",
                 desc="Last WWE appearance at ECW One Night Stand on June 12. Released July 5."),
            dict(year="2006", title="Brother Runt",
                 desc="Debuts in TNA on April 14. Wins at Lockdown, loses to Abyss at Hard Justice "
                      "and works the Monster's Ball at Bound for Glory."),
            dict(year="2007", title="TNA release",
                 desc="Released on August 15 after months off television."),
            dict(year="2010", title="BTW Heavyweight Champion",
                 desc="Holds the Big Time Wrestling title from January to August and trains "
                      "students at the Lock-Up school."),
            dict(year="2023", title="Last match",
                 desc="Wins a tag match at LIVE Pro Wrestling's Whaling City Rumble on December 3."),
            dict(year="2025", title="One more walk",
                 desc="Accompanies Team 3D as Brother Runt for their retirement match on October 12."),
            dict(year="2026", title="The name",
                 desc="Files for a Spike Dudley trademark in May, abandons it after WWE moves to "
                      "oppose, and WWE files its own on November 6."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The giants and the family.",
        cards=[
            dict(name="Bam Bam Bigelow", slug="bam-bam-bigelow",
                 desc="The 1997 trilogy: the Born to Be Wired upset, then two losses where Bigelow "
                      "threw him into the crowd."),
            dict(name="The Dudley Boyz",
                 desc="The 1997 betrayal and the first 3D, the 1999 ECW tag title trades, and the "
                      "2002 hardcore match that cost them the World Tag titles."),
            dict(name="William Regal",
                 desc="A three-second European title win with Regal's own brass knuckles, then a "
                      "submission loss a month later."),
            dict(name="Rey Mysterio", slug="rey-mysterio",
                 desc="Spike took the Cruiserweight title from him in 2004 with his brothers' help."),
            dict(name="Abyss",
                 desc="The 2006 TNA feud: thumbtacks at Hard Justice and a Monster's Ball at Bound "
                      "for Glory."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="Moments that outlived the matches.",
        rows=[
            dict(when="1997", title="The ECW crowd surf", kind="Moment",
                 desc="Bigelow threw him into the audience at As Good as It Gets, and fans carried "
                      "him. The clip opened Hardcore TV for years."),
            dict(when="2002", title="Brock Lesnar's debut", kind="Moment",
                 desc="One of three men Lesnar attacked on his first Raw, March 18, 2002."),
            dict(when="2025", title="Bound for Glory", kind="Appearance",
                 desc="Walked Team 3D to the ring as Brother Runt for One Final Table."),
            dict(when="2026", title="Busted Open Radio", kind="Radio",
                 desc="Bully Ray argued on air that Spike belongs in the WWE Hall of Fame."),
            dict(when="2026", title="Spike Dudley trademark", kind="Legal",
                 desc="Hyson filed May 13. WWE moved to oppose, he abandoned it, and WWE filed on "
                      "November 6."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The marks and milestones, with the caveats stated plainly.",
        stats=[
            ("1st", "Man to take the 3D"),
            ("4",   "Different WWF/WWE titles"),
            ("7",   "Hardcore reigns"),
        ],
        rows=[
            dict(name="First recipient of the 3D",
                 sub="February 1, 1997, Crossing the Line Again, from Buh Buh Ray and D-Von."),
            dict(name="The Giant Killer",
                 sub="Beat Bam Bam Bigelow by victory roll at Born to Be Wired, August 9, 1997."),
            dict(name="Main-evented an ECW pay-per-view for the world title",
                 sub="Guilty as Charged, January 9, 2000, against Mike Awesome."),
            dict(name="Four different titles in WWF/WWE",
                 sub="World Tag, Hardcore, European and Cruiserweight, plus seven Hardcore reigns "
                     "in 2002 alone."),
            dict(name="Took tag gold from the Dudleys in two promotions",
                 sub="ECW in 1999 with Balls Mahoney, WWF in 2002 with Tazz."),
        ],
        footnote=("Not published: a career win-loss total, star ratings and an entrance theme. "
                  "None could be verified. He is not in the WWE Hall of Fame."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Spike_Dudley"),
        dict(k="Wikipedia", v="Born to Be Wired 1997", href="https://en.wikipedia.org/wiki/Born_to_Be_Wired"),
        dict(k="Wikipedia", v="Hardcore Championship history",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Hardcore_Champions"),
        dict(k="WWE", v="Armageddon 2004 results", href="https://www.wwe.com/shows/armageddon/2004/results"),
        dict(k="Fightful", v="WWE files Spike Dudley trademark",
             href="https://www.fightful.com/wrestling-news/wwe-files-to-trademark-spike-dudley"),
        dict(k="Cultaholic", v="The 2026 trademark dispute",
             href="https://cultaholic.com/posts/wwe-opposing-spike-dudleys-attempt-to-trademark-his-in-ring-name"),
        dict(k="Wrestling Inc", v="Bully Ray on Spike and the Hall of Fame",
             href="https://www.wrestlinginc.com/2234926/wwe-ecw-bully-ray-spike-dudley-deserves-spot-hall-fame/"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Spike Dudley still wrestling?",
            a="No. His last match was a tag win at LIVE Pro Wrestling's Whaling City Rumble on "
              "December 3, 2023. He works in finance. He walked Team 3D to the ring as Brother Runt "
              "at Bound for Glory on October 12, 2025.",
            q_ld="Is Spike Dudley still an active wrestler?",
            a_ld="No. Spike Dudley (Matt Hyson) wrestled his last match on December 3, 2023, and "
                 "works in finance. He appeared as Brother Runt at TNA Bound for Glory on October 12, "
                 "2025, accompanying Team 3D."),
        dict(
            q="Is Spike Dudley related to Bubba Ray and D-Von?",
            a="No. The Dudley family was an ECW storyline. Spike is Matthew Hyson from Buffalo, "
              "New York.",
            q_ld="Is Spike Dudley really related to the Dudley Boyz?",
            a_ld="No. Spike Dudley, real name Matthew Hyson, is not related to Bubba Ray Dudley or "
                 "D-Von Dudley. The Dudley family was a storyline created in ECW."),
        dict(
            q="Why was Spike Dudley called the Giant Killer?",
            a="He beat Bam Bam Bigelow with a victory roll at ECW Born to Be Wired on August 9, "
              "1997, while billed at 150 pounds. Quick wins over much bigger men followed.",
            q_ld="Why was Spike Dudley known as the Giant Killer?",
            a_ld="Spike Dudley earned the Giant Killer nickname after upsetting Bam Bam Bigelow "
                 "with a victory roll at ECW Born to Be Wired on August 9, 1997, and kept scoring "
                 "quick wins over much larger opponents."),
        dict(
            q="What was Spike Dudley's finisher?",
            a="The Acid Drop, a springboard cutter out of the corner. He was also the first person "
              "to take the Dudley Boyz's 3D, on February 1, 1997.",
            q_ld="What was Spike Dudley's finishing move?",
            a_ld="Spike Dudley's finishing move was the Acid Drop, a springboard cutter from the "
                 "corner. He was also the first wrestler to take the 3D, on February 1, 1997."),
        dict(
            q="Did Spike Dudley win tag titles with the Dudley Boyz?",
            a="No. He won the WWF World Tag titles with Tazz, from the Dudleys, on January 7, 2002. "
              "His two ECW tag reigns in 1999 were with Balls Mahoney, also won from the Dudleys.",
            q_ld="Did Spike Dudley win a tag team championship with the Dudley Boyz?",
            a_ld="No. Spike Dudley won the WWF World Tag Team Championship with Tazz by beating the "
                 "Dudley Boyz on January 7, 2002, and won the ECW World Tag Team Championship twice "
                 "in 1999 with Balls Mahoney."),
        dict(
            q="How many times was Spike Dudley Hardcore Champion?",
            a="Seven, per the title history: first at WrestleMania X8 on March 17, 2002, then six "
              "times at house shows from April to July 2002. His biography text says eight.",
            q_ld="How many times did Spike Dudley win the Hardcore Championship?",
            a_ld="The WWE Hardcore Championship history credits Spike Dudley with seven reigns in "
                 "2002, starting at WrestleMania X8 on March 17, 2002. Some sources say eight."),
        dict(
            q="When did Spike Dudley win the Cruiserweight Championship?",
            a="On the July 29, 2004 SmackDown, from Rey Mysterio, with D-Von and Bubba Ray "
              "cheating for him. Funaki beat him for it at Armageddon on December 12, 2004.",
            q_ld="When did Spike Dudley win the WWE Cruiserweight Championship?",
            a_ld="Spike Dudley won the WWE Cruiserweight Championship from Rey Mysterio on SmackDown "
                 "on July 29, 2004, and lost it to Funaki at Armageddon on December 12, 2004."),
        dict(
            q="Why was he called Brother Runt in TNA?",
            a="WWE owned the Dudley trademark, so TNA renamed him when he joined Team 3D in April "
              "2006.",
            q_ld="Why was Spike Dudley called Brother Runt in TNA?",
            a_ld="Spike Dudley wrestled as Brother Runt in TNA from April 2006 because WWE held the "
                 "Dudley trademark. He teamed with Brother Ray and Brother Devon of Team 3D."),
        dict(
            q="Who owns the Spike Dudley name?",
            a="Hyson filed to trademark it on May 13, 2026. WWE moved to oppose, he abandoned the "
              "filing, and WWE filed its own application on November 6, 2026.",
            q_ld="Who owns the Spike Dudley trademark?",
            a_ld="In 2026 Matt Hyson applied to trademark Spike Dudley, WWE moved to oppose, and "
                 "Hyson abandoned the application. WWE filed its own Spike Dudley trademark "
                 "application on November 6, 2026."),
        dict(
            q="Is Spike Dudley in the WWE Hall of Fame?",
            a="No. Bubba Ray and D-Von went in as the Dudley Boyz in 2018. In August 2026 Bully Ray "
              "said Spike deserves to be inducted too.",
            q_ld="Is Spike Dudley in the WWE Hall of Fame?",
            a_ld="No. As of November 2026 Spike Dudley has not been inducted. Bubba Ray and D-Von "
                 "Dudley were inducted in 2018, and Bully Ray said in August 2026 that Spike deserves "
                 "induction."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Matthew Jonathan Hyson"),
        dict(label="Born", value="August 13, 1970", sub="Buffalo, New York &middot; age 56"),
        dict(label="Billed from", value="Dudleyville"),
        dict(label="Height", value="5&#8242;8&#8243;", sub="173 cm (billed)"),
        dict(label="Weight", value="150 lb", sub="68 kg (billed)"),
        dict(label="Debut", value="1994", sub="year per his biography; ECW debut September 14, 1996"),
        dict(label="Trained by", value="Ric Thompson &middot; Taz"),
        dict(label="Signature", value="Acid Drop"),
        dict(label="Education", value="Skidmore College", sub="bachelor of arts"),
        dict(label="Also known as", value="Little Spike Dudley &middot; Brother Runt"),
        dict(label="Status", value="Retired", sub="last match December 3, 2023; works in finance"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1970-08-13",
    bornplace="Buffalo, New York, United States",
    nationality="United States",
    alumni="Skidmore College",
    height_cm=173,
    weight_kg=68,
    ld=dict(
        alternateName=["Matthew Hyson", "Matt Hyson", "Little Spike Dudley", "Brother Runt"],
        award=["ECW World Tag Team Championship (2 reigns, with Balls Mahoney)",
               "WWF World Tag Team Championship (1 reign, with Tazz)",
               "WWF/WWE Hardcore Championship (7 reigns)",
               "WWF European Championship (1 reign)",
               "WWE Cruiserweight Championship (1 reign)"],
        knowsAbout=["Professional wrestling", "Hardcore wrestling", "ECW", "WWE", "TNA",
                    "The Dudley Boyz"],
        description="Spike Dudley, born Matthew Hyson in Buffalo, New York, is a retired American "
                    "professional wrestler. Billed at 150 pounds, he became ECW's Giant Killer by "
                    "beating Bam Bam Bigelow in 1997, won the ECW tag titles twice, and in WWF/WWE "
                    "held the World Tag Team, Hardcore, European and Cruiserweight championships. "
                    "He wrestled in TNA as Brother Runt.",
        sameAs=["https://en.wikipedia.org/wiki/Spike_Dudley"],
    ),
)
