# -*- coding: utf-8 -*-
"""Michelle McCool - dossier data.

Compiled November 30, 2026 from data/michelle-mccool.md (new page, nothing
harvested). Every fact below is in that file with its URL. She is a retired
Hall of Famer, not an active wrestler. Status as of November 30, 2026: WWE
ambassador and WWE LFG coach; no 2026 WWE appearance or match was found in
the sources checked, and none is invented.

Deliberate omissions:
  * No career win-loss total. None verified.
  * No walk-out theme band and no finisher names. Neither her entrance theme
    nor her finishers were printed in any source opened for this build.
  * No Signature section. No star ratings were verified.
  * The Bash 2009 title win, Survivor Series 2009 and TLC 2009 are prose only:
    the source text does not print their dates.
  * The LFG "championship" listed by Wikipedia is single-source and is not
    printed as a title.
  * The "Piggy James" angle is described, not quoted, to keep the page TV-PG
    and plain.
"""

ROWS = [
    dict(result="W", date="2005-03-03", promo="WWE", type="tag",
         event="SmackDown", opponent="Dawn Marie & René Duprée",
         stip="Mixed tag, with Big Show. Her first SmackDown match", title=""),
    dict(result="L", date="2005-03-24", promo="WWE",
         event="SmackDown", opponent="Dawn Marie",
         stip="Singles debut", title=""),
    dict(result="W", date="2006-07-28", promo="WWE",
         event="SmackDown", opponent="Jillian Hall",
         stip="Singles. Her first singles win, as the teacher", title=""),
    dict(result="W", date="2007-11-18", promo="WWE", type="tag",
         event="Survivor Series", opponent="Beth Phoenix, Melina, Jillian Hall, Victoria & Layla",
         stip="Five-on-five, with Mickie James, Maria, Kelly Kelly and Torrie Wilson", title=""),
    dict(result="W", date="2008-07-04", promo="WWE", type="tag",
         event="SmackDown", opponent="Golden Dreams match field",
         stip="Golden Dreams match for a shot at the new Divas Championship", title=""),
    dict(result="W", date="2008-07-20", promo="WWE", landmark=True,
         event="The Great American Bash", opponent="Natalya",
         stip="Singles. Becomes the first WWE Divas Champion", title="WWE Divas Championship"),
    dict(result="L", date="2008-12-22", promo="WWE", landmark=True,
         event="SmackDown", opponent="Maryse",
         stip="Singles, Maria as special referee. Aired December 26; the first reign ends",
         title="WWE Divas Championship"),
    dict(result="W", date="2009-05-22", promo="WWE",
         event="SmackDown", opponent="Gail Kim",
         stip="Singles. Earns a Women's Championship shot", title=""),
    dict(result="W", date="2009-07-26", promo="WWE",
         event="Night of Champions", opponent="Melina",
         stip="Singles defense", title="WWE Women's Championship"),
    dict(result="W", date="2009-10-02", promo="WWE",
         event="SmackDown", opponent="Melina",
         stip="Lumberjill match defense", title="WWE Women's Championship"),
    dict(result="L", date="2010-01-31", promo="WWE",
         event="Royal Rumble", opponent="Mickie James",
         stip="Singles. Pinned in about 20 seconds", title="WWE Women's Championship"),
    dict(result="W", date="2010-02-26", promo="WWE", landmark=True,
         event="SmackDown", opponent="Mickie James",
         stip="Singles, Vickie Guerrero as special referee. Second Women's reign",
         title="WWE Women's Championship"),
    dict(result="L", date="2010-04-25", promo="WWE",
         event="Extreme Rules", opponent="Beth Phoenix",
         stip="Extreme Makeover match", title="WWE Women's Championship"),
    dict(result="W", date="2010-07-30", promo="WWE",
         event="SmackDown", opponent="Tiffany",
         stip="Singles, in Layla's place as co-champion", title="WWE Women's Championship"),
    dict(result="W", date="2010-09-19", promo="WWE", landmark=True,
         event="Night of Champions", opponent="Melina",
         stip="Lumberjill unification match. First and only Unified Divas Champion",
         title="WWE Divas Championship"),
    dict(result="L", date="2010-11-21", promo="WWE", type="tag", landmark=True,
         event="Survivor Series", opponent="Natalya",
         stip="Two-on-one handicap, with Layla", title="WWE Divas Championship"),
    dict(result="L", date="2010-12-19", promo="WWE", type="tag",
         event="TLC", opponent="Natalya & Beth Phoenix",
         stip="Tag, with Layla. The first Divas tag team tables match", title=""),
    dict(result="L", date="2011-01-30", promo="WWE", type="tag",
         event="Royal Rumble", opponent="Eve Torres, Natalya & Layla",
         stip="Fatal four-way, won by Eve Torres", title="WWE Divas Championship"),
    dict(result="L", date="2011-05-01", promo="WWE", landmark=True,
         event="Extreme Rules", opponent="Layla",
         stip="No DQ, no count-out, loser leaves WWE. Her last full-time match", title=""),
    dict(result="L", date="2018-01-28", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The first women's Royal Rumble field",
         stip="Royal Rumble. She eliminated Molly Holly", title=""),
    dict(result="L", date="2018-10-28", promo="WWE", type="tag",
         event="Evolution", opponent="The Evolution battle royal field",
         stip="Battle royal at WWE's first all-women pay-per-view", title=""),
    dict(result="L", date="2022-01-29", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2022 women's Rumble field",
         stip="Royal Rumble. Eliminated by Mickie James", title=""),
    dict(result="L", date="2023-01-28", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2023 women's Rumble field",
         stip="Royal Rumble. Lasted 13 minutes; eliminated by Rhea Ripley. Her most recent match",
         title=""),
]

DATA = dict(
    slug="michelle-mccool",
    name="Michelle McCool",
    realname="Michelle Leigh McCool",
    epithet="The First Divas Champion",
    hook="Record & Titles",
    art="michelle-mccool",

    meta_desc=("Michelle McCool was the first WWE Divas Champion, a two-time Women's Champion, "
               "half of LayCool and the only Unified Divas Champion. A 2025 Hall of Famer. Full "
               "record, titles and career."),
    og_desc=("A science teacher from Palatka who became WWE's first Divas Champion in 2008, unified "
             "the women's titles in 2010, and entered the Hall of Fame in 2025."),
    tw_desc="Michelle McCool: first Divas Champion, 4 title reigns, LayCool, Hall of Fame 2025.",

    debut_label="EST.",
    debut_year="2004",
    height_imp="5&#8242;10&#8243;",
    weight_lb="127",
    world_titles="",
    vitals_tagline="The All-American Diva",
    support_note="Merch &middot; LFG &middot; Watch",
    sp_items=[
        dict(ic="MM", title="WWE Shop", sub="Official merchandise", tag="Shop",
             href="https://shop.wwe.com/"),
        dict(ic="LFG", title="WWE LFG Season 2", sub="A&amp;E, WWE.com announcement", tag="Watch",
             href="https://www.wwe.com/article/ae-and-wwe-to-premiere-wwe-lfg-season-2-in-june"),
        dict(ic="DV", title="Divas Championship history", sub="WWE.com title history", tag="Visit",
             href="https://www.wwe.com/titlehistory/divas-championship"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Michelle_McCool"),
    ],

    hero_kick="First Divas Champion &middot; four-time champion &middot; Hall of Fame 2025",
    hero_tag="Palatka, Florida &middot; <em>WWE &middot; 2004&ndash;2011 &middot; and returns since</em>",
    now_label="NOW",
    now_bold="Hall of Famer and WWE LFG coach",
    now_tail=(" &middot; retired since May 1, 2011; last match the 2023 Royal Rumble; no 2026 "
              "appearance found as of November 30, 2026"),
    hstats=[
        dict(value="4",    x=True,  label="Women's Title Reigns"),
        dict(value="2008", x=False, label="First Divas Champion"),
        dict(value="2010", x=False, label="PWI Woman of the Year"),
        dict(value="2025", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From a Palatka classroom to the first name on the Divas title",
    vlabel="Est. 2004 &middot; Palatka, Florida",
    mono="MM",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Michelle McCool</b> is the first name on the WWE Divas Championship. She beat Natalya "
        "for it at The Great American Bash on <b>July 20, 2008</b>, and two years later she was "
        "the woman who merged it with the original Women's Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4</span>'
        '<span class="pull-cap">women&rsquo;s title reigns in WWE: two Divas, two Women&rsquo;s, 2008&ndash;2010</span></span>'
        "In between she became the first woman to hold both titles, formed LayCool with Layla, and "
        "won PWI's Woman of the Year award for 2010. She left WWE after losing a loser-leaves "
        "match to Layla on May 1, 2011, and entered the WWE Hall of Fame in 2025, inducted by her "
        "husband, The Undertaker.",

        "Two counts need a note. Her Women's Championship total is two reigns, not three; one "
        "LayCool summary reads otherwise, but her own record and later coverage both say two "
        "Women's and four overall. And the 2010 &ldquo;co-champion&rdquo; period was "
        "unofficial. Layla held the Women's title from May 2010, and McCool shared the "
        "presentation and sometimes defended it in her place. Her own reigns are the four listed "
        "here.",

        "She was born Michelle Leigh McCool on January 25, 1980 in Palatka, Florida, earned a "
        "master's degree in educational leadership at Florida State, and taught seventh-grade "
        "science in Palatka for four years. She placed seventh in the 2004 Diva Search, which "
        "Christy Hemme won, and signed with WWE that November. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2006</span>'
        '<span class="pull-cap">the year she came back from developmental as the teacher, with K.C. James and Idol Stevens as her Teacher&rsquo;s Pets</span></span>'
        "After developmental time at Deep South Wrestling and Ohio Valley Wrestling she returned "
        "to SmackDown on June 2, 2006 as a heel teacher, managed K.C. James and Idol Stevens, and "
        "in 2007 became the All-American Diva alongside Chuck Palumbo. A Golden Dreams match win "
        "on July 4, 2008 earned her the first shot at the new Divas title.",

        "Maryse took the title from her in December 2008, and she turned heel by attacking Maria "
        "that night. In 2009 she won the Women's Championship from Melina at The Bash, lost it to "
        "Mickie James at the 2010 Royal Rumble and took it back on February 26, 2010 with Vickie "
        "Guerrero refereeing. Beth Phoenix beat her for it at Extreme Rules. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1</span>'
        '<span class="pull-cap">Unified Divas Champion in history: McCool, after the Night of Champions lumberjill match, September 19, 2010</span></span>'
        "At Night of Champions on September 19, 2010 she beat Melina in a lumberjill match and "
        "the two titles became one. LayCool split in April 2011, and Layla beat her at Extreme "
        "Rules. Since then she has returned for the 2018, 2022 and 2023 Royal Rumbles and the "
        "2018 Evolution battle royal. She married The Undertaker on June 26, 2010. Today she "
        "coaches on WWE LFG. As of November 30, 2026 no 2026 WWE appearance by her was found.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE"],
        promo_labels={"WWE": "WWE"},
        stats=[
            ("2&times;", "Divas titles"),
            ("2&times;", "Women's titles"),
            ("2008",     "First Divas Champion"),
            ("2010",     "Titles unified"),
            ("2025",     "Hall of Fame"),
            ("2023",     "Most recent match"),
        ],
        lead=("Twenty-three documented matches, from her first SmackDown tag in March 2005 to the "
              "2023 Royal Rumble. This is a highlight set, not a career count. No career "
              "win&ndash;loss total is published because none was verified. Filter by match type, "
              "tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "Divas title reigns"),
            ("2&times;", "Women's title reigns"),
            ("1st",      "Divas Champion"),
            ("2025",     "Hall of Fame"),
        ],
        lead=("Four reigns across two titles in 28 months, and the night that made the two titles "
              "one. Day counts are by date; WWE counts by air date."),
        rows=[
            dict(ic="D", name="WWE Divas Championship", count="2",
                 sub="July 20, 2008, The Great American Bash, beat Natalya to become the first "
                     "champion; lost to Maryse on SmackDown, taped December 22 and aired December "
                     "26, 2008, 155 days (WWE: 158) &middot; September 19, 2010, Night of "
                     "Champions, beat Melina in the lumberjill unification match; lost to Natalya "
                     "in a handicap match at Survivor Series, November 21, 2010, 63 days (WWE: "
                     "62)."),
            dict(ic="W", name="WWE Women's Championship", count="2",
                 sub="2009, won from Melina at The Bash, the first woman to hold both titles; "
                     "lost to Mickie James at the Royal Rumble, January 31, 2010 &middot; "
                     "February 26, 2010, SmackDown, beat Mickie James with Vickie Guerrero "
                     "refereeing; lost to Beth Phoenix at Extreme Rules, April 25, 2010."),
            dict(ic="HF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2025. Announced February 14, 2025; inducted by The Undertaker "
                     "during WrestleMania 41 weekend in Las Vegas."),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions &amp; Partners",
        lead="Her best-known work was as half of a team.",
        cards=[
            dict(era="SmackDown &middot; 2009&ndash;2011",
                 name="LayCool",
                 members="Michelle McCool, Layla",
                 desc="Formed in mid-2009. They tormented Mickie James through the 2009&ndash;10 "
                      "title feud, presented themselves as co-champions in 2010, and held both "
                      "women's titles between them. McCool attacked Layla on April 22, 2011, and "
                      "Layla beat her in the loser-leaves match nine days later. WWE.com ranks "
                      "them No. 36 among its 50 greatest tag teams."),
            dict(era="SmackDown &middot; 2006",
                 name="The Teacher's Pets",
                 members="K.C. James, Idol Stevens; Michelle McCool as manager",
                 desc="Her first real role on SmackDown, as the teacher, managing a tag team she "
                      "had also worked with in Ohio Valley Wrestling."),
            dict(era="SmackDown &middot; 2007",
                 name="The All-American Diva and Chuck Palumbo",
                 members="Michelle McCool, Chuck Palumbo",
                 desc="Her babyface reset after a late-2006 hospital stay. The pairing ended with a "
                      "storyline concussion."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name, four versions of her.",
        cards=[
            dict(mono="TR", era="WWE &middot; 2004&ndash;05", name="The fitness trainer",
                 desc="The Diva Search contestant who placed seventh and was signed anyway, "
                      "debuting on SmackDown in March 2005."),
            dict(mono="TE", era="WWE &middot; 2006", name="The teacher",
                 desc="A heel built on her real job: she had taught seventh-grade science in "
                      "Palatka for four years."),
            dict(mono="AA", era="WWE &middot; 2007&ndash;08", name="The All-American Diva",
                 desc="The babyface who won the Golden Dreams match and then the first Divas "
                      "Championship."),
            dict(mono="LC", era="WWE &middot; 2008&ndash;11", name="The heel champion",
                 desc="Turned on Maria the night she lost the Divas title, then won the Women's "
                      "title, formed LayCool, and unified the belts. PWI's Woman of the Year for "
                      "2010."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Classroom to champion in four years, retired at 31, and back as a Hall of Famer.",
        rows=[
            dict(year="2004", title="The Diva Search",
                 desc="Places seventh. Signs a three-year WWE deal in November; debut date "
                      "November 18."),
            dict(year="2005", title="SmackDown debut",
                 desc="Wins a mixed tag with Big Show on March 3, then goes to Deep South "
                      "Wrestling and Ohio Valley Wrestling."),
            dict(year="2006", title="The teacher",
                 desc="Returns June 2 as a heel teacher and manages K.C. James and Idol Stevens. "
                      "Hospitalized from November 28 to December 2."),
            dict(year="2007", title="The All-American Diva",
                 desc="Returns March 30 with Chuck Palumbo. Wins with her team at Survivor Series "
                      "on November 18."),
            dict(year="2008", title="The first Divas Champion",
                 desc="Wins the Golden Dreams match July 4 and beats Natalya at The Great American "
                      "Bash July 20. Loses to Maryse in December and turns heel."),
            dict(year="2009", title="Women's Champion and LayCool",
                 desc="Beats Gail Kim on May 22 for a shot, wins the Women's title from Melina at "
                      "The Bash, and starts teaming with Layla."),
            dict(year="2010", title="Unification",
                 desc="Loses the Women's title to Mickie James on January 31, regains it February "
                      "26, loses it to Beth Phoenix April 25. Marries The Undertaker June 26. "
                      "Unifies the titles at Night of Champions September 19. Loses to Natalya "
                      "November 21."),
            dict(year="2011", title="Loser leaves",
                 desc="LayCool splits April 22. Layla beats her at Extreme Rules on May 1, and she "
                      "retires the same day."),
            dict(year="2018", title="The first women's Rumble",
                 desc="Honored on Raw 25 Years in January, enters the first women's Royal Rumble "
                      "on January 28, and works the Evolution battle royal on October 28."),
            dict(year="2022&ndash;23", title="More Rumbles",
                 desc="Eliminated by Mickie James in 2022. Lasts 13 minutes in 2023 before Rhea "
                      "Ripley eliminates her, her most recent match."),
            dict(year="2025", title="Hall of Fame and LFG",
                 desc="Announced for the Hall of Fame on February 14 and inducted by The "
                      "Undertaker in April. Coaches in WWE LFG season 2 from June 22. Appears on "
                      "NXT in Houston on July 22."),
            dict(year="2026", title="Coach, not competitor",
                 desc="Credited by LFG talent BJ Ray in April. No WWE appearance or match found "
                      "as of November 30."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who she fought for the belts.",
        cards=[
            dict(name="Layla",
                 desc="Her LayCool partner from 2009, her co-champion in 2010, and the woman who "
                      "sent her out of WWE at Extreme Rules 2011. Layla attended her Hall of Fame "
                      "induction in 2025."),
            dict(name="Mickie James",
                 desc="The 2009&ndash;10 Women's title feud: McCool retained at TLC 2009, lost "
                      "the title in about 20 seconds at the 2010 Royal Rumble, and took it back "
                      "four weeks later. James also eliminated her from the 2022 Rumble."),
            dict(name="Melina",
                 desc="Opponent in 2005, the woman she beat for the Women's title in 2009, and the "
                      "opponent in the 2010 unification match."),
            dict(name="Natalya",
                 desc="McCool beat her for the first Divas title in 2008. Natalya beat McCool and "
                      "Layla in a handicap match for the unified title in 2010, then beat them "
                      "again through a table with Beth Phoenix."),
            dict(name="Maryse",
                 desc="Took the first Divas title from her in December 2008 after several "
                      "defenses."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; After WWE",
        lead="Mostly WWE's own programming since 2011.",
        rows=[
            dict(when="2020", title="Undertaker: The Last Ride", kind="Documentary",
                 desc="Appears in the five-part docuseries about her husband's last years in the "
                      "ring."),
            dict(when="2025", title="WWE Hall of Fame", kind="TV",
                 desc="Learned of her induction on ESPN's Get Up on February 14, 2025, and was "
                      "inducted by The Undertaker that April."),
            dict(when="2025&ndash;", title="WWE LFG", kind="TV",
                 desc="Coach on the A&amp;E series in season 2, from June 22, 2025, with The "
                      "Undertaker, Booker T and Bubba Ray Dudley."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The firsts, with the dates that make them true.",
        stats=[
            ("1st", "Divas Champion"),
            ("1st", "To hold both titles"),
            ("1",   "Unified Divas Champion"),
        ],
        rows=[
            dict(name="The first WWE Divas Champion",
                 sub="July 20, 2008, The Great American Bash, Uniondale, New York, over Natalya."),
            dict(name="The first woman to hold both the Divas and Women's Championships",
                 sub="She added the Women's title at The Bash in 2009."),
            dict(name="The first and only Unified Divas Champion",
                 sub="Night of Champions, September 19, 2010. The win retired the original "
                     "Women's Championship."),
            dict(name="PWI Woman of the Year, 2010",
                 sub="Also No. 1 in that year's PWI Female 50, and two Slammy Awards."),
            dict(name="WWE Hall of Fame, Class of 2025",
                 sub="Inducted by The Undertaker, fourteen years after her last full-time match."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Day counts are "
                  "computed from dates; WWE's recognized counts are 158 and 62."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Michelle_McCool"),
        dict(k="Wikipedia", v="LayCool", href="https://en.wikipedia.org/wiki/LayCool"),
        dict(k="Wikipedia", v="List of WWE Divas Champions",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Divas_Champions"),
        dict(k="WWE.com", v="Extreme Rules 2011: Layla def. McCool",
             href="https://www.wwe.com/shows/extremerules/2011/michelle-mccool-layla"),
        dict(k="POST Wrestling", v="Announced for the Hall of Fame",
             href="https://www.postwrestling.com/2025/02/14/michelle-mccool-announced-for-wwe-hall-of-fame/"),
        dict(k="Sports Illustrated", v="On Evolution 2 and LFG",
             href="https://www.si.com/fannation/wrestling/wwe/wwe-hall-of-famer-michelle-mccool-gives-update-on-possible-evolution-2-appearance"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/michelle-mccool.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who was the first WWE Divas Champion?",
            a="Michelle McCool. She beat Natalya at The Great American Bash on <b>July 20, "
              "2008</b> to win the new title, which SmackDown general manager Vickie Guerrero had "
              "announced that June.",
            q_ld="Who was the first WWE Divas Champion?",
            a_ld="Michelle McCool was the first WWE Divas Champion. She defeated Natalya at The "
                 "Great American Bash on July 20, 2008."),
        dict(
            q="How many championships did Michelle McCool win?",
            a="Four reigns: the Divas Championship twice (2008 and 2010) and the Women's "
              "Championship twice (2009 and 2010). She was the first woman to hold both titles.",
            q_ld="How many championships did Michelle McCool win in WWE?",
            a_ld="Michelle McCool held four women's title reigns in WWE: two with the Divas "
                 "Championship and two with the Women's Championship. She was the first woman to "
                 "hold both."),
        dict(
            q="Is Michelle McCool married to The Undertaker?",
            a="Yes. They married on June 26, 2010, in Houston, Texas.",
            q_ld="Is Michelle McCool married to The Undertaker?",
            a_ld="Yes. Michelle McCool married Mark Calaway, The Undertaker, on June 26, 2010 in "
                 "Houston, Texas."),
        dict(
            q="Who was in LayCool?",
            a="Michelle McCool and Layla. They teamed from mid-2009 until McCool attacked Layla on "
              "April 22, 2011. Layla then beat her in a loser-leaves-WWE match at Extreme Rules "
              "on May 1, 2011.",
            q_ld="Who was in LayCool?",
            a_ld="LayCool was Michelle McCool and Layla, a SmackDown team from 2009 to 2011. It "
                 "ended when McCool attacked Layla in April 2011, and Layla beat McCool in a "
                 "loser-leaves-WWE match at Extreme Rules on May 1, 2011."),
        dict(
            q="Why did Michelle McCool leave WWE in 2011?",
            a="On screen, she lost a loser-leaves match to Layla on May 1, 2011. Off screen, she "
              "cited injuries, including a torn MCL, creative conflicts, and wanting to start a "
              "family.",
            q_ld="Why did Michelle McCool leave WWE?",
            a_ld="Michelle McCool left WWE after losing a loser-leaves-WWE match to Layla at Extreme "
                 "Rules on May 1, 2011. She cited injuries, creative conflicts and a wish to start "
                 "a family."),
        dict(
            q="Is Michelle McCool in the WWE Hall of Fame?",
            a="Yes, Class of 2025. She found out on ESPN's Get Up on February 14, 2025, and The "
              "Undertaker inducted her during WrestleMania 41 weekend in Las Vegas.",
            q_ld="Is Michelle McCool in the WWE Hall of Fame?",
            a_ld="Yes. Michelle McCool was inducted into the WWE Hall of Fame in 2025 by her "
                 "husband, The Undertaker."),
        dict(
            q="What did Michelle McCool do before wrestling?",
            a="She taught seventh-grade science in Palatka, Florida for four years and holds a "
              "master's degree in educational leadership from Florida State. WWE later turned "
              "that job into her 2006 teacher character.",
            q_ld="What did Michelle McCool do before wrestling?",
            a_ld="Before WWE, Michelle McCool taught seventh-grade science in Palatka, Florida for "
                 "four years. She has a master's degree in educational leadership from Florida "
                 "State University."),
        dict(
            q="Has Michelle McCool wrestled in 2026?",
            a="No 2026 match or WWE appearance was found as of November 30, 2026. Her most recent "
              "match was the 2023 Royal Rumble. She coaches on WWE LFG, and in June 2026 Layla "
              "said she would love to wrestle her again.",
            q_ld="Has Michelle McCool wrestled in 2026?",
            a_ld="No 2026 match by Michelle McCool was found as of November 30, 2026. Her most "
                 "recent match was the January 28, 2023 Royal Rumble. She is a coach on WWE "
                 "LFG."),
        dict(
            q="What is the Unified Divas Championship?",
            a="The title that resulted when McCool beat Melina at Night of Champions on September "
              "19, 2010, merging the Divas and Women's Championships. She is the first and only "
              "wrestler to hold it under that name.",
            q_ld="What was the Unified Divas Championship?",
            a_ld="The Unified Divas Championship was created when Michelle McCool beat Melina at "
                 "Night of Champions on September 19, 2010, merging the Divas and Women's "
                 "Championships and retiring the Women's title. McCool was its first and only "
                 "champion under that name."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Michelle Leigh McCool", sub="married name Calaway"),
        dict(label="Born", value="January 25, 1980", sub="Palatka, Florida &middot; age 46"),
        dict(label="Billed from", value="Palatka, Florida"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm &middot; billed"),
        dict(label="Weight", value="127 lb", sub="58 kg &middot; billed"),
        dict(label="Debut", value="November 18, 2004", sub="after the 2004 Diva Search"),
        dict(label="Trained at", value="Deep South &middot; OVW"),
        dict(label="Retired", value="May 1, 2011", sub="loser-leaves match vs. Layla"),
        dict(label="Last match", value="January 28, 2023", sub="Royal Rumble"),
        dict(label="Hall of Fame", value="Class of 2025", sub="inducted by The Undertaker"),
        dict(label="Spouse", value="The Undertaker", sub="married June 26, 2010"),
        dict(label="Also known as", value="The All-American Diva"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1980-01-25",
    bornplace="Palatka, Florida, U.S.",
    nationality="United States",
    height_cm=178,
    weight_kg=58,
    ld=dict(
        alternateName=["Michelle Leigh McCool", "Michelle Calaway", "The All-American Diva"],
        award=["WWE Divas Championship (2 reigns; inaugural champion, 2008)",
               "WWE Women's Championship (2 reigns, 2009-2010)",
               "Unified WWE Divas Championship (2010)",
               "Pro Wrestling Illustrated Woman of the Year (2010)",
               "PWI Female 50 No. 1 (2010)",
               "WWE Hall of Fame (Class of 2025)"],
        knowsAbout=["Professional wrestling", "WWE", "Women's professional wrestling",
                    "Education", "Fitness"],
        description="Michelle McCool is an American retired professional wrestler and former "
                    "teacher. She was the first WWE Divas Champion in 2008, a two-time Women's "
                    "Champion, half of LayCool with Layla, and the only Unified Divas Champion "
                    "after merging the titles in 2010. She retired in 2011 and was inducted into "
                    "the WWE Hall of Fame in 2025.",
        sameAs=["https://en.wikipedia.org/wiki/Michelle_McCool"],
    ),
)
