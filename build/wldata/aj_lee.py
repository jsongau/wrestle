# -*- coding: utf-8 -*-
"""AJ Lee - dossier data.

Compiled November 30, 2026 from data/aj-lee.md (new page, nothing harvested).
Every fact below is in that file with its URL. Status is as of November 30,
2026: not on WWE television since WrestleMania 42 Night 1 (April 18, 2026),
reported as not returning before 2027, no match booked. No activity invented.

Deliberate omissions:
  * No career win-loss total. None verified.
  * No walk-out theme band. Her entrance theme was not verified in any source
    opened for this build.
  * No Signature section. No star ratings were verified for any of her matches,
    and the brief forbids invented grades.
  * The brief's premise "one record-long reign" is corrected: the 295-day first
    reign was the longest Divas reign at the time, but Nikki Bella's 301 days is
    the single-reign record. Lee holds the combined record, 406 days.
  * The SummerSlam 2013 mixed tag and the March 30, 2015 six-woman tag (her last
    match before retirement) are prose only: partners or result were not named
    in the opened text.
  * Her mental-health advocacy is stated as diagnosis plus advocacy only.
"""

ROWS = [
    dict(result="W", date="2013-04-22", promo="WWE", type="tag",
         event="Raw", opponent="Divas battle royal field",
         stip="Battle royal for a Divas Championship shot", title=""),
    dict(result="W", date="2013-06-16", promo="WWE", landmark=True,
         event="Payback", opponent="Kaitlyn",
         stip="Singles. Beats her former Chickbusters partner for her first title",
         title="WWE Divas Championship"),
    dict(result="W", date="2013-07-14", promo="WWE",
         event="Money in the Bank", opponent="Kaitlyn",
         stip="Singles. First defense", title="WWE Divas Championship"),
    dict(result="W", date="2013-09-15", promo="WWE", type="tag",
         event="Night of Champions", opponent="Brie Bella, Naomi & Natalya",
         stip="Fatal four-way defense", title="WWE Divas Championship"),
    dict(result="L", date="2013-11-24", promo="WWE", type="tag",
         event="Survivor Series", opponent="The opposing seven",
         stip="Seven-on-seven elimination tag. She captained the losing side", title=""),
    dict(result="W", date="2013-12-15", promo="WWE",
         event="TLC", opponent="Natalya",
         stip="Singles defense", title="WWE Divas Championship"),
    dict(result="W", date="2014-04-06", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XXX", opponent="The 13 other Divas",
         stip="14-woman Vickie Guerrero Invitational, forced on her by Guerrero",
         title="WWE Divas Championship"),
    dict(result="L", date="2014-04-07", promo="WWE", landmark=True,
         event="Raw", opponent="Paige",
         stip="Singles. Paige's main-roster debut ends the 295-day reign",
         title="WWE Divas Championship"),
    dict(result="W", date="2014-06-30", promo="WWE",
         event="Raw", opponent="Paige",
         stip="Singles. Regains the title, her second reign", title="WWE Divas Championship"),
    dict(result="W", date="2014-07-20", promo="WWE",
         event="Battleground", opponent="Paige",
         stip="Singles rematch", title="WWE Divas Championship"),
    dict(result="L", date="2014-08-17", promo="WWE",
         event="SummerSlam", opponent="Paige",
         stip="Singles. The second reign ends at 48 days", title="WWE Divas Championship"),
    dict(result="W", date="2014-09-21", promo="WWE", type="tag", landmark=True,
         event="Night of Champions", opponent="Paige & Nikki Bella",
         stip="Triple threat. Third reign, tying the record for most", title="WWE Divas Championship"),
    dict(result="L", date="2014-11-23", promo="WWE",
         event="Survivor Series", opponent="Nikki Bella",
         stip="Singles. The third reign ends at 63 days", title="WWE Divas Championship"),
    dict(result="W", date="2015-03-29", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 31", opponent="The Bella Twins",
         stip="Tag, with Paige. Her last WrestleMania before retiring", title=""),
    dict(result="W", date="2025-09-20", promo="WWE", type="tag", landmark=True,
         event="Wrestlepalooza", opponent="Becky Lynch & Seth Rollins",
         stip="Mixed tag, with CM Punk. Her first match in more than ten years", title=""),
    dict(result="W", date="2025-11-29", promo="WWE", type="tag", landmark=True,
         event="Survivor Series: WarGames", opponent="Becky Lynch's WarGames team",
         stip="Women's WarGames, with Rhea Ripley, Iyo Sky, Alexa Bliss and Charlotte Flair. She made Lynch submit",
         title=""),
    dict(result="W", date="2026-02-28", promo="WWE", landmark=True,
         event="Elimination Chamber", opponent="Becky Lynch",
         stip="Singles. Wins by submission", title="WWE Women's Intercontinental Championship"),
    dict(result="W", date="2026-03-16", promo="WWE",
         event="Raw", opponent="Bayley",
         stip="Singles defense", title="WWE Women's Intercontinental Championship"),
    dict(result="L", date="2026-04-18", promo="WWE", landmark=True,
         event="WrestleMania 42 Night 1", opponent="Becky Lynch",
         stip="Singles. Lynch used an exposed turnbuckle. The 49-day reign ends; her most recent match",
         title="WWE Women's Intercontinental Championship"),
]

DATA = dict(
    slug="aj-lee",
    name="AJ Lee",
    realname="April Jeanette Mendez",
    epithet="The Black Widow",
    hook="Record & Titles",
    art="aj-lee",

    meta_desc=("AJ Lee held the WWE Divas Championship three times for a record 406 combined days, "
               "ran Raw as general manager, retired in 2015 and came back in 2025 to win the Women's "
               "Intercontinental title. Full record, titles and career."),
    og_desc=("Three Divas title reigns, 406 combined days, a 2015 retirement, a 2017 bestseller, and a "
             "2025 WWE return that ended with the Women's Intercontinental title."),
    tw_desc="AJ Lee: 3 Divas reigns, 406 days, retired in 2015, back in 2025, Women's IC Champion in 2026.",

    debut_label="EST.",
    debut_year="2007",
    height_imp="5&#8242;2&#8243;",
    weight_lb="115",
    world_titles="",
    vitals_tagline="Crazy Is My Superpower",
    support_note="Merch &middot; Books &middot; Watch",
    sp_items=[
        dict(ic="AJ", title="WWE Shop", sub="Official merchandise", tag="Shop",
             href="https://shop.wwe.com/"),
        dict(ic="EC", title="Elimination Chamber 2026", sub="Results, WWE.com", tag="Watch",
             href="https://www.wwe.com/shows/eliminationchamber/2026/results"),
        dict(ic="DV", title="Divas Championship history", sub="WWE.com title history", tag="Visit",
             href="https://www.wwe.com/titlehistory/divas-championship"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/AJ_Lee"),
    ],

    hero_kick="Three-time Divas Champion &middot; Women's Intercontinental Champion 2026 &middot; author and screenwriter",
    hero_tag="Union City, New Jersey &middot; <em>WWE &middot; 2009&ndash;2015 &middot; and 2025&ndash;26</em>",
    now_label="NOW",
    now_bold="Away from WWE since WrestleMania 42",
    now_tail=(" &middot; lost the Women's Intercontinental title to Becky Lynch on April 18, 2026; a "
              "November 2026 report says no return before the 2027 Royal Rumble at the earliest"),
    hstats=[
        dict(value="3",   x=True,  label="Divas Titles"),
        dict(value="406", x=False, label="Combined Days, a Record"),
        dict(value="295", x=False, label="Day First Reign"),
        dict(value="1",   x=True,  label="Women's IC Title"),
    ],
    ghost_link="From the indies to Raw general manager, then out, then back ten years later",
    vlabel="Est. 2007 &middot; Union City, New Jersey",
    mono="AJ",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>AJ Lee</b> held the WWE Divas Championship three times between 2013 and 2014, for "
        "<b>406 combined days</b>. No one has held that title longer in total. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">406</span>'
        '<span class="pull-cap">combined days as Divas Champion across three reigns, 2013&ndash;2014, the most in the title&rsquo;s history</span></span>'
        "She was also Raw's general manager for three months of 2012, retired in April 2015 at 28, "
        "wrote a New York Times bestseller, and returned to WWE on September 5, 2025. Her return "
        "run peaked with the Women's Intercontinental Championship, which she won from Becky Lynch "
        "at Elimination Chamber on February 28, 2026.",

        "One claim needs fixing. Her first reign, 295 days from Payback 2013 to the night after "
        "WrestleMania XXX, is often called the longest Divas reign. It was the longest at the "
        "time; she passed the old mark in January 2014. Nikki Bella later held the title for 301 "
        "days, and that is the single-reign record. What AJ Lee still owns is the combined "
        "record, 406 days (WWE counts 405), and a share of the most reigns, three, with Eve "
        "Torres.",

        "She was born April Jeanette Mendez on March 19, 1987 in Union City, New Jersey. She "
        "enrolled in a wrestling school in March 2007 under Jay Lethal, worked the New Jersey "
        "independents as Miss April, and won the Women Superstars Uncensored tag title with "
        "Brooke Carter. WWE signed her in May 2009 after she paid $1,500 to attend a tryout camp. "
        "In Florida Championship Wrestling she became the first woman to hold both of its women's "
        "titles, and she finished third on NXT season 3. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">2012</span>'
        '<span class="pull-cap">the year of Daniel Bryan, CM Punk, Kane and the Raw general manager&rsquo;s office, all before her first title</span></span>'
        "Her main-roster debut came on SmackDown on May 27, 2011, as one half of the Chickbusters "
        "with Kaitlyn. In 2012 the unstable character took over: the Daniel Bryan storyline that "
        "peaked at WrestleMania XXVIII, the CM Punk and Kane triangle, her turn as Punk's "
        "referee at Money in the Bank, and the general manager's job from Raw 1000 on July 23 "
        "until she stepped down on October 22.",

        "The title run started on June 16, 2013, when she beat Kaitlyn at Payback. Paige took the "
        "belt from her on April 7, 2014, and they traded it twice more that year before AJ won a "
        "triple threat at Night of Champions for her third reign. Nikki Bella ended it at "
        "Survivor Series. She won a tag match with Paige at WrestleMania 31, wrestled once more "
        "on Raw the next night, and WWE announced her retirement on April 3, 2015. She married "
        "CM Punk on June 13, 2014. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">49</span>'
        '<span class="pull-cap">days as Women&rsquo;s Intercontinental Champion, February 28 to April 18, 2026</span></span>'
        "The comeback opened with an attack on Becky Lynch on SmackDown. She and Punk beat Lynch "
        "and Seth Rollins at Wrestlepalooza, she made Lynch submit in WarGames, and she took "
        "Lynch's title at Elimination Chamber. Lynch won it back at WrestleMania 42 by driving her "
        "into an exposed turnbuckle. She has not been on WWE television since. As of November "
        "30, 2026 no match is booked, and a November 17 report says she will not return before "
        "the 2027 Royal Rumble at the earliest.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE"],
        promo_labels={"WWE": "WWE"},
        stats=[
            ("3&times;", "Divas titles"),
            ("406",      "Combined days"),
            ("295",      "Day first reign"),
            ("1&times;", "Women's IC title"),
            ("49",       "Day IC reign"),
            ("2026",     "Most recent match"),
        ],
        lead=("Nineteen documented matches, from the 2013 battle royal that earned her first title "
              "shot to the WrestleMania 42 loss. This is a highlight set, not a career count. No "
              "career win&ndash;loss total is published because none was verified. Filter by match "
              "type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "Divas title reigns"),
            ("406",      "Combined days, the record"),
            ("1&times;", "Women's IC title"),
            ("3&times;", "PWI Woman of the Year"),
        ],
        lead=("Three Divas reigns in 17 months, then one modern title eleven years later. Day "
              "counts are by date; WWE's official counts differ by a day on two reigns."),
        rows=[
            dict(ic="D", name="WWE Divas Championship", count="3",
                 sub="June 16, 2013, Payback, beat Kaitlyn; lost to Paige on Raw, April 7, 2014, "
                     "<b>295 days</b> &middot; June 30, 2014, Raw, beat Paige; lost to Paige at "
                     "SummerSlam, August 17, 2014, 48 days &middot; September 21, 2014, Night of "
                     "Champions, triple threat with Paige and Nikki Bella; lost to Nikki Bella at "
                     "Survivor Series, November 23, 2014, 63 days. <b>406 combined days</b>, the "
                     "record for the title."),
            dict(ic="IC", name="WWE Women's Intercontinental Championship", count="1",
                 sub="February 28, 2026, Elimination Chamber, beat Becky Lynch by submission; "
                     "retained against Bayley on Raw, March 16; lost to Lynch at WrestleMania 42 "
                     "Night 1, April 18, 2026. 49 days."),
            dict(ic="F", name="FCW Divas Championship &middot; Queen of FCW", count="2",
                 sub="Queen of FCW from Serena Mancini (February 2010) to Rosa Mendes (November "
                     "2010). FCW Divas title from Naomi Knight, lost to Aksana in April 2011. The "
                     "first woman to hold both FCW women's titles."),
            dict(ic="T", name="WSU Tag Team Championship", count="1",
                 sub="With Brooke Carter, February 2009. Relinquished when she signed with WWE in "
                     "May 2009."),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions &amp; Partners",
        lead="Four alliances, each tied to a different chapter.",
        cards=[
            dict(era="SmackDown &middot; 2011",
                 name="The Chickbusters",
                 members="AJ Lee, Kaitlyn",
                 desc="Her main-roster debut on May 27, 2011. They lost to the Divas of Doom, "
                      "Natalya and Beth Phoenix, in the months after. Two years later Kaitlyn was "
                      "the champion AJ beat for her first title."),
            dict(era="Raw &middot; 2012&ndash;2013",
                 name="AJ, Dolph Ziggler and Big E",
                 members="AJ Lee, Dolph Ziggler, Big E Langston",
                 desc="It began the night after TLC 2012, when she pushed John Cena off a ladder. "
                      "Ziggler was the storyline boyfriend and Big E the bodyguard while she "
                      "chased and won the Divas title."),
            dict(era="WWE &middot; 2015",
                 name="AJ and Paige",
                 members="AJ Lee, Paige",
                 desc="After three title changes between them in 2014, Paige was her partner for "
                      "the last run. AJ saved her from the Bella Twins on March 2, 2015, and they "
                      "beat the Bellas at WrestleMania 31."),
            dict(era="WWE &middot; 2025",
                 name="AJ Lee and CM Punk",
                 members="AJ Lee, CM Punk",
                 desc="Married since 2014, they teamed on screen for the first time at "
                      "Wrestlepalooza on September 20, 2025 and beat Becky Lynch and Seth "
                      "Rollins."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names, then one character that kept changing what it wanted.",
        cards=[
            dict(mono="MA", era="Independents &middot; 2007&ndash;2009", name="Miss April",
                 desc="The New Jersey independent name, from late 2007, including her Women "
                      "Superstars Uncensored run and its tag title."),
            dict(mono="AL", era="FCW &middot; 2009", name="April Lee",
                 desc="Her name at her first FCW house show in late July 2009. She was renamed AJ "
                      "Lee soon after."),
            dict(mono="GM", era="WWE &middot; 2011&ndash;2013", name="The unstable one",
                 desc="The character the media called the crazy chick: Daniel Bryan's girlfriend, "
                      "CM Punk's referee, Raw's general manager, then Dolph Ziggler's partner. It "
                      "made her a main-event character before she held a title."),
            dict(mono="BW", era="WWE &middot; 2013&ndash;2015, 2025&ndash;26", name="The champion",
                 desc="Three Divas reigns finished with the Black Widow, an octopus hold. The "
                      "same hold made Becky Lynch submit in WarGames and at Elimination Chamber "
                      "after the 2025 return."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Eight years in, four years out of the ring, and a return that lasted seven months.",
        rows=[
            dict(year="2007", title="Wrestling school",
                 desc="Enrolls in March under Jay Lethal and debuts late in the year on the New "
                      "Jersey independents as Miss April."),
            dict(year="2009", title="WSU gold, then WWE",
                 desc="Wins the WSU Tag Team title with Brooke Carter in February. Signs with WWE "
                      "in May after paying $1,500 for a tryout camp."),
            dict(year="2010", title="FCW and NXT",
                 desc="Queen of FCW in February. NXT season 3 with Primo as her pro; eliminated "
                      "in third place on November 23. Wins the FCW Divas title from Naomi."),
            dict(year="2011", title="SmackDown debut",
                 desc="Debuts on May 27 as the Chickbusters with Kaitlyn. Begins the Daniel Bryan "
                      "storyline in November."),
            dict(year="2012", title="General manager",
                 desc="WrestleMania XXVIII with Bryan on April 1. Referees Punk's title defense at "
                      "Money in the Bank on July 15. Named Raw general manager at Raw 1000 on "
                      "July 23; steps down October 22. Turns on John Cena at TLC on December 16. "
                      "Diva of the Year at the Slammys."),
            dict(year="2013", title="First title",
                 desc="Beats Kaitlyn at Payback on June 16. Defends through the year against "
                      "Kaitlyn, Brie Bella, Naomi and Natalya."),
            dict(year="2014", title="Three reigns",
                 desc="Becomes the longest-reigning Divas Champion to that point in January. Wins "
                      "at WrestleMania XXX, loses to Paige the next night after 295 days, then "
                      "trades the title with Paige and wins it a third time at Night of "
                      "Champions. Marries CM Punk on June 13. Loses to Nikki Bella in "
                      "November."),
            dict(year="2015", title="Retirement",
                 desc="Wins at WrestleMania 31 with Paige on March 29 and wrestles on Raw the "
                      "next night. WWE announces her retirement on April 3."),
            dict(year="2017", title="The memoir",
                 desc="Crazy Is My Superpower comes out on April 4 and debuts at No. 10 on the "
                      "New York Times hardcover nonfiction list."),
            dict(year="2021", title="Women of Wrestling",
                 desc="Joins WOW as executive producer in October, adds color commentary in "
                      "September 2022, and leaves in August 2023."),
            dict(year="2025", title="The return",
                 desc="Attacks Becky Lynch on SmackDown on September 5. Wins with CM Punk at "
                      "Wrestlepalooza on September 20 and wins WarGames at Survivor Series on "
                      "November 29."),
            dict(year="2026", title="Intercontinental Champion",
                 desc="Takes the Women's Intercontinental title from Lynch at Elimination Chamber "
                      "on February 28, beats Bayley on March 16, and loses to Lynch at "
                      "WrestleMania 42 on April 18. Off television since. A November report says "
                      "no return before 2027."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who she fought, and who she fought beside.",
        cards=[
            dict(name="Becky Lynch",
                 desc="The whole 2025&ndash;26 return. AJ won the mixed tag at Wrestlepalooza, made "
                      "Lynch submit in WarGames, and took her Women's Intercontinental title at "
                      "Elimination Chamber. Lynch's one win came at WrestleMania 42, with an "
                      "exposed turnbuckle."),
            dict(name="Paige",
                 desc="Paige ended the 295-day reign in her main-roster debut on April 7, 2014. "
                      "They traded the title twice more that summer, then teamed at WrestleMania "
                      "31."),
            dict(name="Kaitlyn",
                 desc="Her first tag partner in WWE and, in June 2013, the champion she beat at "
                      "Payback for her first title."),
            dict(name="Nikki Bella",
                 desc="Part of the Night of Champions triple threat AJ won in September 2014, then "
                      "the woman who ended her third reign at Survivor Series."),
            dict(name="Daniel Bryan",
                 desc="The 2012 storyline that made her a television character: the "
                      "WrestleMania XXVIII kiss, the 18-second loss, and the CM Punk and Kane "
                      "triangle that followed."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Books, Screen &amp; Production",
        lead="Her second career was writing.",
        rows=[
            dict(when="2017", title="Crazy Is My Superpower", kind="Book",
                 desc="Her memoir, published April 4, 2017. It debuted at No. 10 on the New York "
                      "Times hardcover nonfiction list. It covers her bipolar disorder diagnosis; "
                      "she is an ambassador for NAMI and received its Multicultural Outreach "
                      "Award in 2018."),
            dict(when="2019&ndash;", title="Comics", kind="Writing",
                 desc="GLOW vs. The Babyface (2019), Dungeons &amp; Dragons: At the Spine of the "
                      "World (2020), a Wonder Woman: Black and Gold story (2021) and Day of the "
                      "Dead Girl (2024)."),
            dict(when="2020&ndash;", title="Scrappy Heart Productions", kind="Screen",
                 desc="Co-founded with Aimee Garcia. Co-wrote the Netflix film Blade of the 47 "
                      "Ronin (2022) with Garcia and John Swetman, acted in Heels (2023) as Elle "
                      "Dorado, and executive produced Aimee Comes First (2025)."),
            dict(when="2021&ndash;23", title="WOW &ndash; Women of Wrestling", kind="TV",
                 desc="Executive producer from October 2021 and color commentator from September "
                      "2022. She left in August 2023 at the end of her contract."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records, with the counting rules that make them true.",
        stats=[
            ("406", "Combined Divas days"),
            ("3",   "Divas reigns, tied for most"),
            ("3",   "PWI Woman of the Year"),
        ],
        rows=[
            dict(name="Longest combined Divas Championship reign: 406 days",
                 sub="Three reigns, 2013 to 2014. WWE's own count is 405."),
            dict(name="Most Divas Championship reigns: three, tied with Eve Torres",
                 sub="June 2013, June 2014 and September 2014."),
            dict(name="Longest single Divas reign at the time",
                 sub="She became the longest-reigning champion in January 2014 and held on to "
                     "295 days. Nikki Bella's 301 days later became the record."),
            dict(name="First woman to hold both FCW women's titles",
                 sub="Queen of FCW and the FCW Divas Championship, in developmental."),
            dict(name="PWI Woman of the Year, 2012, 2013 and 2014",
                 sub="Plus Slammy Diva of the Year in 2012 and 2014, and No. 2 in the 2014 PWI "
                     "Female 50."),
            dict(name="A title win ten years after retiring",
                 sub="Retired April 2015; Women's Intercontinental Champion February 28, 2026."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Day counts are "
                  "computed from dates; WWE's recognized counts are 295, 47 and 63."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/AJ_Lee"),
        dict(k="Wikipedia", v="List of WWE Divas Champions",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Divas_Champions"),
        dict(k="WWE.com", v="Payback 2013: AJ Lee def. Kaitlyn",
             href="https://www.wwe.com/shows/wwepayback/2013/kaitlyn-aj-lee"),
        dict(k="WWE.com", v="Elimination Chamber 2026 results",
             href="https://www.wwe.com/shows/eliminationchamber/2026/results"),
        dict(k="POST Wrestling", v="Becky Lynch beats AJ Lee at WrestleMania 42",
             href="https://www.postwrestling.com/?p=133584"),
        dict(k="Khel Now", v="Status report, November 17, 2026",
             href="https://khelnow.com/wwe/wwe-rumor-roundup-november-17-202611"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/aj-lee.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is AJ Lee still wrestling?",
            a="Not right now. Her most recent match was the WrestleMania 42 Night 1 loss to Becky "
              "Lynch on <b>April 18, 2026</b>, and she has not been on WWE television since. In "
              "August 2026 Fightful's sources said they did not believe she had wrestled her last "
              "match. A November 17 report said she will not return before the end of 2026. As of "
              "November 30, 2026 no match is booked.",
            q_ld="Is AJ Lee still wrestling in 2026?",
            a_ld="AJ Lee has not wrestled since WrestleMania 42 Night 1 on April 18, 2026, where she "
                 "lost the Women's Intercontinental Championship to Becky Lynch. As of November 30, "
                 "2026 she has no match booked, and a November 2026 report said she would not "
                 "return before the end of the year."),
        dict(
            q="When did AJ Lee return to WWE?",
            a="On the <b>September 5, 2025</b> SmackDown, ten years after retiring, when she "
              "attacked Becky Lynch. Her first match back was a mixed tag with CM Punk at "
              "Wrestlepalooza on September 20, 2025, a win over Lynch and Seth Rollins.",
            q_ld="When did AJ Lee return to WWE?",
            a_ld="AJ Lee returned on the September 5, 2025 episode of SmackDown by attacking Becky "
                 "Lynch. Her first match back was on September 20, 2025 at Wrestlepalooza, where "
                 "she and CM Punk beat Lynch and Seth Rollins."),
        dict(
            q="How many times was AJ Lee Divas Champion?",
            a="Three: from Payback 2013 (295 days), from the June 30, 2014 Raw (48 days), and from "
              "Night of Champions 2014 (63 days). Three reigns ties Eve Torres for the most.",
            q_ld="How many times was AJ Lee Divas Champion?",
            a_ld="AJ Lee won the WWE Divas Championship three times: at Payback on June 16, 2013, on "
                 "Raw on June 30, 2014, and at Night of Champions on September 21, 2014. Her three "
                 "reigns tie Eve Torres for the most in the title's history."),
        dict(
            q="Did AJ Lee have the longest Divas Championship reign?",
            a="At the time, yes. Her 295-day first reign became the longest in January 2014. Nikki "
              "Bella's 301-day reign later passed it. AJ still holds the longest <b>combined</b> "
              "time with the title, 406 days.",
            q_ld="Did AJ Lee have the longest Divas Championship reign?",
            a_ld="AJ Lee's 295-day first reign was the longest Divas Championship reign when it "
                 "happened, but Nikki Bella later held the title for 301 days. AJ Lee holds the "
                 "record for the most combined days as Divas Champion, 406."),
        dict(
            q="Is AJ Lee married to CM Punk?",
            a="Yes. They married on June 13, 2014.",
            q_ld="Is AJ Lee married to CM Punk?",
            a_ld="Yes. AJ Lee and CM Punk married on June 13, 2014."),
        dict(
            q="Why did AJ Lee retire in 2015?",
            a="WWE announced her retirement from in-ring competition on <b>April 3, 2015</b>, days "
              "after she and Paige beat the Bella Twins at WrestleMania 31. Her last match before "
              "it was a six-woman tag on Raw on March 30. The sources opened for this page "
              "record the announcement, not a stated reason, so none is given here.",
            q_ld="When did AJ Lee retire?",
            a_ld="WWE announced AJ Lee's retirement from in-ring competition on April 3, 2015, "
                 "shortly after she teamed with Paige to beat the Bella Twins at WrestleMania 31. "
                 "She returned to WWE in September 2025."),
        dict(
            q="Did AJ Lee win the Women's Intercontinental Championship?",
            a="Yes. She made Becky Lynch submit at Elimination Chamber on <b>February 28, "
              "2026</b>, beat Bayley in a defense on March 16, and lost the title back to Lynch at "
              "WrestleMania 42 Night 1 on April 18. The reign lasted 49 days.",
            q_ld="Did AJ Lee win the WWE Women's Intercontinental Championship?",
            a_ld="Yes. AJ Lee beat Becky Lynch by submission at Elimination Chamber on February 28, "
                 "2026 to win the Women's Intercontinental Championship. She lost it back to Lynch "
                 "at WrestleMania 42 Night 1 on April 18, 2026, after 49 days."),
        dict(
            q="Was AJ Lee the Raw general manager?",
            a="Yes. She was named general manager at Raw 1000 on July 23, 2012, started on July "
              "30, and stepped down on October 22, 2012.",
            q_ld="Was AJ Lee the Raw general manager?",
            a_ld="Yes. AJ Lee was announced as Raw general manager at Raw 1000 on July 23, 2012 and "
                 "stepped down on October 22, 2012."),
        dict(
            q="What books has AJ Lee written?",
            a="Her memoir, Crazy Is My Superpower (April 4, 2017), debuted at No. 10 on the New "
              "York Times hardcover nonfiction list. She has also written comics, including GLOW "
              "vs. The Babyface and Dungeons &amp; Dragons: At the Spine of the World, and "
              "co-wrote the Netflix film Blade of the 47 Ronin.",
            q_ld="What books has AJ Lee written?",
            a_ld="AJ Lee wrote the memoir Crazy Is My Superpower, published April 4, 2017, which "
                 "debuted at No. 10 on the New York Times hardcover nonfiction list. She has also "
                 "written comics and co-wrote the Netflix film Blade of the 47 Ronin (2022)."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="April Jeanette Mendez"),
        dict(label="Born", value="March 19, 1987", sub="Union City, New Jersey &middot; age 39"),
        dict(label="Billed from", value="Union City, New Jersey"),
        dict(label="Height", value="5&#8242;2&#8243;", sub="157 cm &middot; billed"),
        dict(label="Weight", value="115 lb", sub="52 kg &middot; billed"),
        dict(label="Trained by", value="Jay Lethal", sub="from March 2007"),
        dict(label="Signed", value="May 2009", sub="after a paid tryout camp"),
        dict(label="Retired", value="April 3, 2015", sub="returned September 5, 2025"),
        dict(label="Last match", value="April 18, 2026",
             sub="L to Becky Lynch, WrestleMania 42, Women's IC title"),
        dict(label="Finisher", value="Black Widow", sub="octopus hold submission"),
        dict(label="Spouse", value="CM Punk", sub="married June 13, 2014"),
        dict(label="Also known as", value="Miss April &middot; April Lee"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1987-03-19",
    bornplace="Union City, New Jersey, U.S.",
    nationality="United States",
    height_cm=157,
    weight_kg=52,
    ld=dict(
        alternateName=["April Jeanette Mendez", "Miss April", "April Lee"],
        award=["WWE Divas Championship (3 reigns, 406 combined days, 2013-2014)",
               "WWE Women's Intercontinental Championship (1 reign, 2026)",
               "FCW Divas Championship (1 reign)",
               "Queen of FCW (1 reign)",
               "Pro Wrestling Illustrated Woman of the Year (2012, 2013, 2014)",
               "Slammy Award, Diva of the Year (2012, 2014)",
               "NAMI Multicultural Outreach Award (2018)"],
        knowsAbout=["Professional wrestling", "WWE", "Women's professional wrestling",
                    "Comics", "Screenwriting", "Mental health advocacy"],
        description="AJ Lee is an American professional wrestler, author and screenwriter. She "
                    "won the WWE Divas Championship three times for a record 406 combined days, "
                    "served as Raw general manager in 2012, and retired in April 2015. She "
                    "returned to WWE in September 2025 and held the Women's Intercontinental "
                    "Championship from February 28 to April 18, 2026.",
        sameAs=["https://en.wikipedia.org/wiki/AJ_Lee"],
    ),
)
