# -*- coding: utf-8 -*-
"""New Jack - dossier data.

Compiled November 9, 2026, from data/new-jack.md (every fact there carries a URL).
Jerome Young died May 14, 2021, in Greensboro, North Carolina, at 58. This is a
memorial page: the "now" fields describe his death and legacy and invent no
activity. The cause is printed only as first reported by his family (a heart
attack); the hedged medical examiner detail on Wikipedia stays in the .md, flagged.

Real-world incidents get exactly two sentences (overview[5]), limited to the legal
outcomes that were reported. No detail beyond that, anywhere on the page.

Deliberate omissions:
  * No career win-loss total. None was verified.
  * No Signature section. No star rating for any New Jack match was verified.
  * No slot-10 Feats section. Every honest feat is already a title or record row;
    a feats list would repeat them.
  * No record rows for undated or unresulted bouts: the June 1993 USWA tag win,
    the House Party 1996 street fight, Crossing the Line '99, CyberSlam 1999, the
    March 12, 2000 Danbury match with Vic Grimes, the 2003 TNA bouts and the 2008
    XPW reunion. They are in the prose and the career timeline.
  * The August 17, 1997 Hardcore Heaven forfeit has no row: no match was wrestled.
  * No WCW material. No opened source records a WCW run.
  * No "TNA 2002." No opened source puts him in TNA before 2003.
  * No social links: none verified, and he died in 2021.
  * The walk-out band ships links only. The theme is verified by WWE.com; no
    Spotify track id was verified.
"""

ROWS = [
    # ---- ECW
    dict(result="W", date="1996-08-03", promo="ECW", type="tag", landmark=True,
         event="The Doctor Is In, Philadelphia",
         opponent="Four-way with the Bruise Brothers & Samoan Gangsta Party",
         stip="With Mustafa as The Gangstas; ends the Eliminators' 182-day reign. First title, held 139 days",
         title="ECW World Tag Team Championship"),
    dict(result="L", date="1996-12-20", promo="ECW", type="tag",
         event="Hardcore TV taping, Middletown, NY", opponent="The Eliminators",
         stip="Title change, aired December 31, 1996", title="ECW World Tag Team Championship"),
    dict(result="W", date="1997-07-19", promo="ECW", type="tag", landmark=True,
         event="Heat Wave, Philadelphia", opponent="The Dudley Boyz",
         stip="Steel cage, with Mustafa; second reign, 29 days", title="ECW World Tag Team Championship"),
    dict(result="W", date="1997-09-20", promo="ECW", type="tag", landmark=True,
         event="As Good as It Gets, Philadelphia", opponent="The Dudley Boyz",
         stip="With John Kronus as The Gangstanators; Kronus pinned D-Von with a 450 splash",
         title="ECW World Tag Team Championship"),
    dict(result="L", date="1997-10-18", promo="ECW", type="tag",
         event="Hardcore TV, Philadelphia", opponent="Full Blooded Italians",
         stip="Little Guido and Tracy Smothers take the belts after 28 days; aired November 1",
         title="ECW World Tag Team Championship"),
    dict(result="L", date="1997-11-30", promo="ECW", type="tag",
         event="November to Remember, Monaca, PA", opponent="Full Blooded Italians",
         stip="The Gangstanators lose the rematch", title=""),
    dict(result="W", date="1999-03-21", promo="ECW", landmark=True,
         event="Living Dangerously, Asbury Park", opponent="Mustafa Saed",
         stip="Beats his old partner, who turned on him at Crossing the Line '99", title=""),
    dict(result="W", date="2000-05-14", promo="ECW", landmark=True,
         event="Hardcore Heaven, Milwaukee", opponent="Angel",
         stip="Back two months after the Danbury fall that cost him the sight in his right eye",
         title=""),
    # ---- independents
    dict(result="W", date="2021-04-08", promo="IND", type="tag", landmark=True,
         event="ICW No Holds Barred Vol. 11, Tampa",
         opponent="John Wayne Murdoch, Reed Bentley & Neil Diamond Cutter",
         stip="With The Carnage Crew, WrestleMania weekend; his last match", title=""),
]

DATA = dict(
    slug="new-jack",
    name="New Jack",
    realname="Jerome Young",
    epithet="The Gangsta of ECW",
    hook="Record, Titles & the Gangstas",
    art="new-jack",

    meta_desc=("New Jack (Jerome Young, 1963-2021): The Gangstas with Mustafa in SMW and ECW, "
               "three ECW World Tag Team Championship reigns with Mustafa and John Kronus, the "
               "Dudley Boyz feud, Natural Born Killaz, and a sourced record and career."),
    og_desc=("The shopping cart full of weapons, Natural Born Killaz on the speakers, three ECW tag "
             "title reigns. New Jack's career from Memphis in 1992 to Tampa in 2021, all sourced."),
    tw_desc="New Jack, 1963-2021: The Gangstas, The Gangstanators, three ECW tag title reigns.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1992",
    height_imp="6&#8242;1&#8243;",
    weight_lb="240",
    vitals_tagline="Natural Born Killaz",
    support_note="Read &middot; Watch &middot; Remember",
    sp_items=[
        dict(ic="WWE", title="WWE.com obituary", sub="May 14, 2021",
             tag="Read", href="https://www.wwe.com/article/new-jack-jerome-young-passes-away"),
        dict(ic="PW", title="POST Wrestling obituary", sub="Career and last match",
             tag="Read", href="https://www.postwrestling.com/2021/05/14/jerome-young-a-k-a-new-jack-dies-at-58-following-heart-attack/"),
        dict(ic="GL", title="Taking the Heat", sub="Long feature · Grantland",
             tag="Read", href="https://grantland.com/features/new-jack-violent-wrestler-retired-ecw/"),
        dict(ic="WP", title="Full biography", sub="Wikipedia, with the full title list",
             tag="Read", href="https://en.wikipedia.org/wiki/New_Jack"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="The Gangstas &middot; the shopping cart &middot; three ECW tag title reigns",
    hero_tag="Greensboro, North Carolina &middot; billed from South Central Los Angeles &middot; "
             "<em>USWA &middot; SMW &middot; ECW &middot; XPW &middot; TNA &middot; 1992&ndash;2021</em>",
    now_label="1963&ndash;2021",
    now_bold="Died May 14, 2021, at 58",
    now_tail=(" &middot; in Greensboro, North Carolina, first reported by his family as a heart "
              "attack &middot; playable in WWE 2K25 and WWE 2K26"),
    hstats=[
        dict(value="3",    x=True,  label="ECW World Tag reigns"),
        dict(value="196",  x=False, label="Days as ECW tag champion"),
        dict(value="1995", x=False, label="ECW debut"),
        dict(value="2021", x=False, label="Last match, April"),
    ],
    ghost_link="From Memphis in 1992 to the ECW Arena shopping cart",
    vlabel="Est. 1992 &middot; Greensboro, North Carolina",
    mono="NJ",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>New Jack</b> walked to the ring in <a href=\"/promotions/ecw/\">ECW</a> to &ldquo;Natural "
        "Born Killaz&rdquo; by Ice Cube and Dr. Dre, pushing a trash can or a shopping cart full of "
        "guitars, crutches and staple guns. Born Jerome Young in Greensboro, North Carolina, on "
        "January 3, 1963, he took his ring name from the 1991 film New Jack City. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">ECW World Tag Team Championship reigns, two with Mustafa Saed and one with John Kronus</span></span>'
        "With Mustafa Saed as The Gangstas, and later with John Kronus as The Gangstanators, he "
        "won the ECW World Tag Team Championship three times between 1996 and 1997. They arrived in ECW "
        "as heels and turned face in March 1996, as the northeastern crowd adopted them.",

        "Ray Candy trained him, and he debuted in 1992 in the Memphis-based USWA, where he and "
        "Homeboy held the USWA World Tag Team Championship for about two weeks in June 1993. In "
        "1994 he formed The Gangstas with Mustafa Saed in the North Georgia Wrestling Alliance. "
        "They won its tag title and vacated it when they left for Jim Cornette's Smoky Mountain "
        "Wrestling in July 1994. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">1994</span>'
        '<span class="pull-cap">The Gangstas arrive in Smoky Mountain Wrestling, with D&rsquo;Lo Brown, in July</span></span>'
        "In SMW they arrived as a trio with D'Lo Brown, cut promos built to anger a Southern "
        "crowd, won the SMW Tag Team Championship, and feuded with The Rock 'n' Roll Express, The "
        "Thugs and PG-13. Writer Mark Madden called the act racist. They left in June 1995.",

        "They debuted in ECW on June 17, 1995, attacking The Public Enemy, and turned face in "
        "March 1996. They won the tag titles from a four-way at The Doctor Is In on August 3, 1996 "
        "and held them 139 days before The Eliminators took them back. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">196</span>'
        '<span class="pull-cap">combined days as ECW World Tag Team champion across three reigns</span></span>'
        "They beat The Dudley Boyz in a steel cage at Heat Wave on July 19, 1997. When Mustafa "
        "left ECW a month later, the belts went to the Dudleys by forfeit. New Jack and Kronus "
        "won them back from the Dudleys at As Good as It Gets on September 20, 1997, then lost "
        "them to the Full Blooded Italians. In 1999 Mustafa returned and turned on him; New Jack "
        "beat him at Living Dangerously. On March 12, 2000, in Danbury, a planned fall with Vic "
        "Grimes went wrong. He suffered a skull fracture, a broken leg and permanent blindness in "
        "his right eye, and was back to beat Angel at Hardcore Heaven that May.",

        "New Jack never wrestled for WWE, and no WCW run appears in his recorded career. WWE "
        "still published an obituary for him on May 14, 2021, and added him to WWE 2K25 as "
        "downloadable content. Two dates are often printed wrong. The Gangstas lost their first "
        "title reign to The Eliminators at a taping on December 20, 1996, which aired on "
        "December 31, not on January 4, 1997. The Gangstanators lost to the Full Blooded Italians "
        "on October 18, 1997; November 1 was the air date.",

        "After ECW closed in 2001 he worked XPW, CZW, IWA Puerto Rico and many independents. In "
        "2003 he joined the ECW alumni group in <a href=\"/promotions/tna/\">TNA</a>, Team "
        "Extreme, later Extreme Revolution, with Raven, The Sandman, Justin Credible and Perry "
        "Saturn, and wrestled his last TNA match on July 16, 2003. He announced his retirement "
        "at XPW in 2008 and kept wrestling. He and Mustafa reunited at XPW that May and appeared "
        "at TNA's Hardcore Justice reunion on August 8, 2010. His last match came on April 8, "
        "2021, in Tampa, a win alongside The Carnage Crew. He died in Greensboro on May "
        "14, 2021, at 58. His family first reported a heart attack.",

        "His career also includes real violence outside the script. A jury acquitted him of "
        "assault over a 1996 match in Revere, Massachusetts, in which he cut 17-year-old Erich "
        "Kulas, and a civil jury found him not liable; in 2004 he was charged with aggravated "
        "battery after cutting an opponent at a Florida show, a charge he said was later dropped.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["ECW", "IND"],
        promo_labels={"ECW": "ECW", "IND": "ICW &amp; indies"},
        stats=[
            ("3&times;", "ECW Tag titles"),
            ("196",      "Days as champion"),
            ("139",      "Day first reign"),
            ("2",        "Title partners"),
            ("1995",     "ECW debut"),
            ("2021",     "Last match"),
        ],
        lead=("Nine documented bouts from 1996 to 2021, a highlight subset and not a career count. "
              "No career win&ndash;loss total is published because none was verified. Bouts with "
              "no verified day or result, including the March 2000 Danbury match and his 2003 TNA "
              "work, are in the career section, not this table. Filter by promotion or match type, "
              "tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "ECW World Tag Team"),
            ("196",      "Combined days"),
            ("1&times;", "SMW Tag Team"),
            ("1&times;", "USWA World Tag Team"),
        ],
        lead=("Every belt that matters on his record is a tag title, and Mustafa Saed is on most of "
              "them. He never held a singles world championship."),
        rows=[
            dict(ic="T", name="ECW World Tag Team Championship", count="3",
                 sub="With Mustafa Saed: August 3, 1996, The Doctor Is In, a four-way, 139 days, lost "
                     "to The Eliminators December 20, 1996 &middot; July 19, 1997, Heat Wave, steel "
                     "cage over The Dudley Boyz, 29 days, forfeited at Hardcore Heaven when Mustafa "
                     "left &middot; With John Kronus: September 20, 1997, As Good as It Gets, over "
                     "the Dudleys, 28 days, lost to the Full Blooded Italians October 18, 1997"),
            dict(ic="SM", name="SMW Tag Team Championship", count="1",
                 sub="With Mustafa Saed in Smoky Mountain Wrestling, 1994&ndash;1995 &middot; the "
                     "exact dates were not verified"),
            dict(ic="US", name="USWA World Tag Team Championship", count="1",
                 sub="With Homeboy, June 1993, held about two weeks"),
            dict(ic="NG", name="NGWA Tag Team Championship", count="1",
                 sub="With Mustafa Saed, North Georgia Wrestling Alliance, 1994 &middot; vacated when "
                     "they left in July 1994"),
            dict(ic="NG", name="NGWA Heavyweight Championship", count="1",
                 sub="North Georgia Wrestling Alliance, 1994"),
            dict(ic="H", name="ACPW and UCW Hardcore Championships", count="2",
                 sub="One reign each, on the independent circuit &middot; dates not verified"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He was almost never alone out there.",
        cards=[
            dict(era="NGWA &middot; SMW &middot; ECW &middot; 1994&ndash;1997",
                 name="The Gangstas",
                 members="New Jack, Mustafa Saed; D'Lo Brown and Killer Kyle in SMW",
                 desc="Formed in North Georgia in 1994. Heels in Smoky Mountain, then fan favorites "
                      "in ECW with two ECW tag title reigns and 168 combined days. They split when "
                      "Mustafa left in August 1997 and reunited at XPW in 2008 and at TNA's "
                      "Hardcore Justice in 2010."),
            dict(era="ECW &middot; 1997&ndash;1998",
                 name="The Gangstanators",
                 members="New Jack, John Kronus",
                 desc="Formed in August 1997 with one half of The Eliminators. They took the tag "
                      "titles from The Dudley Boyz at As Good as It Gets and lost them to the Full "
                      "Blooded Italians 28 days later. The team faded out in 1998."),
            dict(era="TNA &middot; 2003",
                 name="Team Extreme / Extreme Revolution",
                 members="Raven, The Sandman, Justin Credible, New Jack, Perry Saturn",
                 desc="The ECW alumni group in TNA's weekly pay-per-view era. New Jack took part in "
                      "the June 2003 Hard 10 Tournament that The Sandman won, and his last TNA "
                      "match was July 16, 2003."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name, from Memphis to Tampa. It came from a movie poster.",
        cards=[
            dict(mono="US", era="USWA &middot; 1992&ndash;1993", name="The Memphis rookie",
                 desc="Trained by Ray Candy, named after New Jack City, and a USWA tag champion with "
                      "Homeboy in June 1993."),
            dict(mono="GS", era="NGWA &middot; SMW &middot; 1994&ndash;1995", name="The Gangsta heel",
                 desc="Built to provoke a Southern crowd, alongside Mustafa and D'Lo Brown. Ring "
                      "announcers kept calling their hometown Louisiana instead of Los Angeles."),
            dict(mono="NJ", era="ECW &middot; 1995&ndash;2001", name="The shopping-cart hero",
                 desc="Natural Born Killaz, the trash can of weapons, and the staple gun. The "
                      "northeastern crowd adopted the Gangstas, who turned face in March 1996."),
            dict(mono="GN", era="ECW &middot; 1997&ndash;1998", name="The Gangstanator",
                 desc="The tag team with John Kronus that won the belts from the Dudleys."),
            dict(mono="IN", era="XPW &middot; TNA &middot; indies &middot; 2001&ndash;2021",
                 name="The surprise attraction",
                 desc="A hardcore name on independent cards for two decades, still wrestling at 58."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Memphis, North Georgia, Knoxville, Philadelphia, then everywhere else.",
        rows=[
            dict(year="1963", title="Born in Greensboro",
                 desc="Jerome Young is born on January 3, 1963, in Greensboro, North Carolina."),
            dict(year="1992", title="USWA debut",
                 desc="Trained by Ray Candy, he debuts in the Memphis-based USWA."),
            dict(year="1993", title="First title",
                 desc="Wins the USWA World Tag Team Championship with Homeboy in June and holds it "
                      "about two weeks."),
            dict(year="1994", title="The Gangstas",
                 desc="Forms the team with Mustafa Saed in North Georgia, wins the NGWA tag and "
                      "heavyweight titles, and arrives in Smoky Mountain Wrestling in July."),
            dict(year="1995", title="Into ECW",
                 desc="Leaves SMW in June. The Gangstas debut in ECW on June 17 by attacking The "
                      "Public Enemy."),
            dict(year="1996", title="First ECW tag title",
                 desc="Turns face in March. Wins the four-way at The Doctor Is In on August 3 and "
                      "holds the belts 139 days, until The Eliminators win them at a December 20 "
                      "taping."),
            dict(year="1997", title="Cage win, then the Gangstanators",
                 desc="Beats The Dudley Boyz in a cage at Heat Wave on July 19. Mustafa leaves and "
                      "the belts go to the Dudleys by forfeit on August 17. With John Kronus he wins "
                      "them back on September 20 and loses them to the Full Blooded Italians on "
                      "October 18."),
            dict(year="1999", title="Mustafa returns",
                 desc="Mustafa turns on him at Crossing the Line '99. New Jack beats him at Living "
                      "Dangerously on March 21 and drives him through a table from the top of the "
                      "cage at CyberSlam."),
            dict(year="2000", title="The Danbury fall",
                 desc="A planned fall with Vic Grimes at Living Dangerously on March 12 goes wrong. "
                      "He loses the sight in his right eye and is back to beat Angel at Hardcore "
                      "Heaven on May 14."),
            dict(year="2001", title="After ECW",
                 desc="ECW closes in April. He moves to XPW and the independent circuit."),
            dict(year="2003", title="TNA",
                 desc="Joins Team Extreme, later Extreme Revolution, enters the Hard 10 Tournament "
                      "in June and wrestles his last TNA match on July 16."),
            dict(year="2008", title="Announces his retirement",
                 desc="Announces it at XPW, reunites with Mustafa there on May 24, and keeps "
                      "wrestling anyway."),
            dict(year="2010", title="Hardcore Justice",
                 desc="On August 8 he and Mustafa appear at TNA's ECW reunion show and attack Team "
                      "3D and Joel Gertner."),
            dict(year="2020", title="Dark Side of the Ring",
                 desc="The documentary series covers his life in the episode The Life and Crimes of "
                      "New Jack."),
            dict(year="2021", title="Last match, and his death",
                 desc="Wins a six-man tag with The Carnage Crew in Tampa on April 8. Dies in "
                      "Greensboro on May 14, at 58."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams across the ring, and the partner who turned.",
        cards=[
            dict(name="The Dudley Boyz",
                 desc="The rivalry that ran from 1997 to 1999. The Gangstas took the tag titles from "
                      "Buh Buh Ray and D-Von in a steel cage at Heat Wave 1997, the Dudleys got them "
                      "back by forfeit, and New Jack won them again with Kronus at As Good as It "
                      "Gets."),
            dict(name="The Public Enemy",
                 desc="The Gangstas' first ECW targets, attacked on debut on June 17, 1995. The feud "
                      "ran into 1996 and ended with a street fight at House Party."),
            dict(name="The Eliminators",
                 desc="Kronus and Saturn held the belts before and after the Gangstas' first reign. "
                      "Kronus later became New Jack's partner."),
            dict(name="Mustafa Saed",
                 desc="His partner from 1994 to 1997. Mustafa returned in 1999 and turned on him at "
                      "Crossing the Line. New Jack beat him at Living Dangerously and put him "
                      "through a table from the cage at CyberSlam."),
            dict(name="Full Blooded Italians",
                 desc="Little Guido and Tracy Smothers ended the Gangstanators' reign on October 18, "
                      "1997 and beat them again at November to Remember."),
            dict(name="Angel",
                 desc="The 2000 feud over the unofficial King of the Streets title. Angel stapled New "
                      "Jack in the eye with his own staple gun. New Jack beat him at Hardcore Heaven "
                      "2000."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Film, television, a Weezer lyric and the video games.",
        rows=[
            dict(when="1996", title="El Scorcho", kind="Music",
                 desc="Weezer name-checks him in the song."),
            dict(when="1999", title="Beyond the Mat", kind="Film",
                 desc="Barry Blaustein's documentary. In a TV audition scene a casting agent "
                      "suggests he could play Denzel's best friend."),
            dict(when="2000", title="Early Edition", kind="TV",
                 desc="An appearance in the episode that aired May 6, 2000."),
            dict(when="2005", title="Forever Hardcore", kind="Film",
                 desc="A documentary film."),
            dict(when="2014", title="The Daily Show", kind="TV",
                 desc="Appeared on the May 9, 2014 episode."),
            dict(when="2020", title="Dark Side of the Ring", kind="TV",
                 desc="Season 2 episode, The Life and Crimes of New Jack."),
            dict(when="Games", title="Video games", kind="Game",
                 desc="ECW Anarchy Rulz, Backyard Wrestling 2, WWE 2K25 as downloadable content, "
                      "and WWE 2K26."),
        ],
    ),

    # ---------------------------------------------------------------- walk-out theme
    theme=dict(
        kicker="Entrance theme",
        since="ECW &middot; 1995&ndash;2001",
        track="Natural Born Killaz",
        artist="Dr. Dre &amp; Ice Cube",
        meta="ECW entrance theme, confirmed by WWE.com",
        note=("WWE.com&rsquo;s obituary confirms he used &ldquo;Natural Born Killaz&rdquo; by Ice "
              "Cube and Dr. Dre as his entrance theme. It played during The Gangstas&rsquo; ECW "
              "matches, and POST Wrestling called the entrance, with the weapons cart, an ECW "
              "staple."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="WWE.com", sub="Obituary naming the theme",
                 href="https://www.wwe.com/article/new-jack-jerome-young-passes-away"),
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=Natural+Born+Killaz+Dr+Dre+Ice+Cube"),
            dict(svc="Spotify", sub="Search the track",
                 href="https://open.spotify.com/search/Natural%20Born%20Killaz"),
        ],
        foot=("Sources: WWE.com, May 14, 2021, and POST Wrestling, May 14, 2021. No Spotify track "
              "id was verified, so the band ships links only."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Obituary, May 14, 2021", href="https://www.wwe.com/article/new-jack-jerome-young-passes-away"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/New_Jack"),
        dict(k="Wikipedia", v="The Gangstas", href="https://en.wikipedia.org/wiki/The_Gangstas"),
        dict(k="Wikipedia", v="ECW World Tag Team champions",
             href="https://en.wikipedia.org/wiki/List_of_ECW_World_Tag_Team_Champions"),
        dict(k="POST Wrestling", v="Obituary and last match",
             href="https://www.postwrestling.com/2021/05/14/jerome-young-a-k-a-new-jack-dies-at-58-following-heart-attack/"),
        dict(k="Fightful", v="ICW No Holds Barred Vol. 11 results, April 8, 2021",
             href="https://fightful.com/wrestling/results/icw-no-holds-barred-vol-11-then-and-now-48-results-jake-crist-new-jack-calvin-tankman-more"),
        dict(k="Grantland", v="Taking the Heat (feature)",
             href="https://grantland.com/features/new-jack-violent-wrestler-retired-ecw/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/new-jack.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="When did New Jack die?",
            a="Jerome Young died on May 14, 2021, in Greensboro, North Carolina, at 58. His wife, "
              "Jennifer, informed PWInsider, and the first reports said he had a heart attack. WWE "
              "published an obituary the same day.",
            q_ld="When did New Jack die?",
            a_ld="New Jack, whose real name was Jerome Young, died on May 14, 2021, in Greensboro, "
                 "North Carolina, at the age of 58. Initial reports, citing his family, said he had "
                 "a heart attack."),
        dict(
            q="What was New Jack's real name?",
            a="Jerome Young. He was born January 3, 1963, in Greensboro, North Carolina, and took "
              "his ring name from the 1991 film New Jack City. He was billed from South Central Los "
              "Angeles.",
            q_ld="What was New Jack's real name?",
            a_ld="New Jack's real name was Jerome Young. He was born on January 3, 1963, in "
                 "Greensboro, North Carolina, and took the ring name from the 1991 film New Jack "
                 "City."),
        dict(
            q="Who were The Gangstas?",
            a="New Jack and Mustafa Saed. They formed in the North Georgia Wrestling Alliance in "
              "1994, worked Smoky Mountain Wrestling from July 1994 to June 1995, and debuted in ECW "
              "on June 17, 1995. They held the ECW World Tag Team Championship twice, for 168 "
              "combined days, and split when Mustafa left ECW in 1997.",
            q_ld="Who were The Gangstas in ECW?",
            a_ld="The Gangstas were New Jack and Mustafa Saed. Formed in 1994, they worked Smoky "
                 "Mountain Wrestling and then ECW from June 17, 1995, where they won the ECW World "
                 "Tag Team Championship twice, in August 1996 and July 1997."),
        dict(
            q="How many times was New Jack ECW tag team champion?",
            a="Three times, for 196 combined days: August 3, 1996 and July 19, 1997 with Mustafa "
              "Saed, and September 20, 1997 with John Kronus as The Gangstanators.",
            q_ld="How many times did New Jack win the ECW World Tag Team Championship?",
            a_ld="New Jack won the ECW World Tag Team Championship three times: twice with Mustafa "
                 "Saed as The Gangstas, on August 3, 1996 and July 19, 1997, and once with John "
                 "Kronus as The Gangstanators, on September 20, 1997. The reigns total 196 days."),
        dict(
            q="Who were The Gangstanators?",
            a="New Jack and John Kronus, formed in August 1997 after Mustafa left ECW. They beat "
              "The Dudley Boyz for the tag titles at As Good as It Gets on September 20, 1997, when "
              "Kronus pinned D-Von with a 450 splash, and lost them to the Full Blooded Italians 28 "
              "days later.",
            q_ld="Who were The Gangstanators?",
            a_ld="The Gangstanators were New Jack and John Kronus in ECW. They won the ECW World Tag "
                 "Team Championship from The Dudley Boyz on September 20, 1997 and lost it to the "
                 "Full Blooded Italians on October 18, 1997."),
        dict(
            q="What was New Jack's entrance music?",
            a="&ldquo;Natural Born Killaz&rdquo; by Ice Cube and Dr. Dre, as WWE.com confirmed in "
              "its obituary. It played during The Gangstas&rsquo; ECW matches.",
            q_ld="What was New Jack's entrance theme?",
            a_ld="New Jack's entrance theme in ECW was Natural Born Killaz by Ice Cube and Dr. Dre."),
        dict(
            q="Did New Jack wrestle for WWE or WCW?",
            a="No WWE matches and no recorded WCW run. WWE still published an obituary for him and "
              "added him to WWE 2K25 as downloadable content. His promotions on record are the "
              "USWA, North Georgia, SMW, ECW, XPW, TNA, CZW, IWA Puerto Rico and many independents.",
            q_ld="Did New Jack ever wrestle for WWE or WCW?",
            a_ld="No. New Jack never wrestled for WWE, and no WCW run appears in his recorded "
                 "career. He was playable in WWE 2K25 as downloadable content and in WWE 2K26."),
        dict(
            q="Did New Jack wrestle in TNA?",
            a="Yes, in 2003, as part of the ECW alumni group Team Extreme, later Extreme Revolution, "
              "with Raven, The Sandman, Justin Credible and Perry Saturn. He was in the June 2003 "
              "Hard 10 Tournament and wrestled his last TNA match on July 16, 2003. He and Mustafa "
              "also appeared at TNA's Hardcore Justice reunion on August 8, 2010.",
            q_ld="Did New Jack wrestle in TNA?",
            a_ld="Yes. New Jack wrestled in TNA in 2003 as part of the ECW alumni group Extreme "
                 "Revolution, and his last TNA match was on July 16, 2003. He also appeared with "
                 "Mustafa Saed at TNA Hardcore Justice on August 8, 2010."),
        dict(
            q="What happened to New Jack at Living Dangerously 2000?",
            a="On March 12, 2000, in Danbury, Connecticut, a planned fall with Vic Grimes went "
              "wrong. New Jack suffered a skull fracture, a broken leg, brain damage and permanent "
              "blindness in his right eye. He was back to beat Angel at Hardcore Heaven on May 14, "
              "2000.",
            q_ld="What happened to New Jack at ECW Living Dangerously 2000?",
            a_ld="At ECW Living Dangerously on March 12, 2000, in Danbury, Connecticut, a planned "
                 "fall with Vic Grimes went wrong. New Jack suffered a skull fracture, a broken leg "
                 "and permanent blindness in his right eye."),
        dict(
            q="What was New Jack's last match?",
            a="April 8, 2021, at ICW No Holds Barred Vol. 11 in Tampa during WrestleMania weekend. "
              "He and The Carnage Crew beat John Wayne Murdoch, Reed Bentley and Neil Diamond "
              "Cutter. He died five weeks later.",
            q_ld="What was New Jack's last match?",
            a_ld="New Jack's last match was on April 8, 2021, at ICW No Holds Barred Vol. 11 in "
                 "Tampa, Florida, where he and The Carnage Crew beat John Wayne Murdoch, Reed Bentley "
                 "and Neil Diamond Cutter."),
        dict(
            q="Is New Jack in Beyond the Mat?",
            a="Yes. Barry Blaustein's 1999 documentary includes a TV audition scene in which a "
              "casting agent suggests he could play Denzel&rsquo;s best friend. He was also in "
              "Forever Hardcore (2005) and the subject of a 2020 Dark Side of the Ring episode.",
            q_ld="Was New Jack in the documentary Beyond the Mat?",
            a_ld="Yes. New Jack appears in Barry Blaustein's 1999 documentary Beyond the Mat. He was "
                 "also the subject of the 2020 Dark Side of the Ring episode The Life and Crimes of "
                 "New Jack."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Jerome Young"),
        dict(label="Born", value="January 3, 1963", sub="Greensboro, North Carolina"),
        dict(label="Died", value="May 14, 2021",
             sub="Greensboro, at 58 &middot; first reported by his family as a heart attack"),
        dict(label="Billed from", value="South Central Los Angeles"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm &middot; as billed"),
        dict(label="Weight", value="240 lb", sub="109 kg &middot; as billed"),
        dict(label="Trained by", value="Ray Candy"),
        dict(label="Debut", value="1992", sub="USWA, Memphis"),
        dict(label="ECW debut", value="June 17, 1995", sub="attacking The Public Enemy"),
        dict(label="Last match", value="April 8, 2021",
             sub="W, six-man tag with The Carnage Crew, ICW, Tampa"),
        dict(label="Entrance theme", value="Natural Born Killaz", sub="Dr. Dre &amp; Ice Cube, per WWE.com"),
        dict(label="Ring name from", value="New Jack City", sub="the 1991 film"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1963-01-03",
    bornplace="Greensboro, North Carolina, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=109,
    ld=dict(
        alternateName=["Jerome Young"],
        award=["ECW World Tag Team Championship (3 reigns: 2 with Mustafa Saed, 1 with John Kronus, 1996-1997)",
               "SMW Tag Team Championship (1 reign, with Mustafa Saed)",
               "USWA World Tag Team Championship (1 reign, with Homeboy, 1993)",
               "NGWA Tag Team Championship (1 reign, with Mustafa Saed, 1994)",
               "NGWA Heavyweight Championship (1 reign, 1994)"],
        knowsAbout=["Professional wrestling", "Extreme Championship Wrestling", "Smoky Mountain Wrestling",
                    "Tag team wrestling", "Hardcore wrestling"],
        description="New Jack (Jerome Young, January 3, 1963 to May 14, 2021) was an American "
                    "professional wrestler. With Mustafa Saed as The Gangstas he worked Smoky "
                    "Mountain Wrestling and ECW, where he won the ECW World Tag Team Championship "
                    "twice with Saed and once with John Kronus as The Gangstanators. He entered to "
                    "Natural Born Killaz by Ice Cube and Dr. Dre, later worked XPW, TNA and the "
                    "independents, and wrestled his last match on April 8, 2021.",
        sameAs=["https://en.wikipedia.org/wiki/New_Jack"],
    ),
)
