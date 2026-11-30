# -*- coding: utf-8 -*-
"""Brie Bella - dossier data.

Compiled November 30, 2026 from data/brie-bella.md, never from memory. New
page: there was no wrestlers/brie-bella/ to harvest. Status is as searched on
November 30, 2026: injured since SummerSlam (August 1, 2026) with a broken
shoulder blade, aiming to return at the start of 2027. No activity is invented.

Deliberate omissions:
  * No Signature section. No star rating for any Brie Bella match was found in
    an opened source, and this page does not invent editorial grades.
  * No walk-out theme band. No entrance theme was verified.
  * No Instagram link. Only the shared @BellaTwins X account was verified
    (WWE.com).
  * No career win-loss total. Cagematch is JS-gated; record.total is the
    honest row count.
  * Over the Limit 2011, the 2013 title challenges and Hell in a Cell 2014
    stay in prose because the opened sources gave no exact date.
  * The 2013 "Diva of the Year" credit on WWE.com conflicts with Wikipedia,
    which gives that Slammy to Nikki. Not printed.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    dict(result="W", date="2008-08-29", promo="WWE", landmark=True,
         event="SmackDown", opponent="Victoria",
         stip="Singles. Her SmackDown debut; Twin Magic began here", title=""),
    dict(result="W", date="2008-11-21", promo="WWE", type="tag",
         event="SmackDown", opponent="Victoria & Natalya",
         stip="The first official Bella Twins tag match", title=""),
    dict(result="W", date="2011-04-11", promo="WWE", landmark=True,
         event="Raw", opponent="Eve Torres",
         stip="Singles. The first title either twin won in WWE",
         title="WWE Divas Championship"),
    dict(result="L", date="2011-06-20", promo="WWE",
         event="Raw", opponent="Kelly Kelly",
         stip="Singles. The 70-day reign ends on the Power to the People Raw",
         title="WWE Divas Championship"),
    dict(result="L", date="2011-07-17", promo="WWE",
         event="Money in the Bank", opponent="Kelly Kelly",
         stip="Singles. Rematch for the title", title="WWE Divas Championship"),
    dict(result="L", date="2014-04-06", promo="WWE", type="tag",
         event="WrestleMania XXX", opponent="The Divas Invitational field",
         stip="Vickie Guerrero Divas Championship Invitational, won by AJ Lee",
         title="WWE Divas Championship"),
    dict(result="NC", date="2014-04-28", promo="WWE",
         event="Raw", opponent="Paige",
         stip="Singles. No contest", title="WWE Divas Championship"),
    dict(result="L", date="2014-08-17", promo="WWE", landmark=True,
         event="SummerSlam", opponent="Stephanie McMahon",
         stip="Singles. Nikki turned on her during the match", title=""),
    dict(result="L", date="2015-03-29", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 31", opponent="Paige & AJ Lee",
         stip="Tag, with Nikki Bella", title=""),
    dict(result="L", date="2015-08-23", promo="WWE", type="tag",
         event="SummerSlam", opponent="Team PCB & Team B.A.D.",
         stip="Three-team elimination, as Team Bella with Nikki and Alicia Fox", title=""),
    dict(result="W", date="2016-04-03", promo="WWE", type="tag",
         event="WrestleMania 32 Kickoff", opponent="The ten-woman kickoff opposition",
         stip="Ten-woman tag, as Team Total Divas. Her last match before the 2016 break", title=""),
    dict(result="L", date="2018-01-28", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The first women's Royal Rumble field",
         stip="Entered No. 28; eliminated by Nikki Bella minutes later", title=""),
    dict(result="W", date="2018-10-06", promo="WWE", type="tag",
         event="Super Show-Down", opponent="The Riott Squad",
         stip="Six-woman tag, with Nikki Bella & Ronda Rousey", title=""),
    dict(result="L", date="2022-01-29", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2022 women's Rumble field",
         stip="Entered No. 19; eliminated by Ronda Rousey", title=""),
    dict(result="L", date="2026-01-31", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 2026 women's Rumble field",
         stip="Surprise return at No. 29. Eliminated Lyra Valkyria; eliminated by Lash Legend", title=""),
    dict(result="NC", date="2026-03-20", promo="WWE", type="tag",
         event="SmackDown", opponent="Nia Jax & Lash Legend",
         stip="Tag, with Nikki Bella. No contest after Charlotte Flair interfered",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2026-03-27", promo="WWE", type="tag",
         event="SmackDown", opponent="Charlotte Flair & Alexa Bliss",
         stip="Tag, with Nikki Bella, who hurt her ankle in the match", title=""),
    dict(result="W", date="2026-04-18", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 42 Night 1", opponent="Nia Jax & Lash Legend, Alexa Bliss & Charlotte Flair, Bayley & Lyra Valkyria",
         stip="Fatal four-way, with Paige replacing Nikki. Paige pinned Bliss with Rampaige",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2026-05-01", promo="WWE", type="tag",
         event="SmackDown", opponent="Nia Jax & Lash Legend",
         stip="Tag, with Paige. Retained", title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2026-05-23", promo="WWE", type="tag",
         event="Saturday Night's Main Event", opponent="Nia Jax & Lash Legend",
         stip="Tag, with Paige, in Fort Wayne. Paige pinned Jax after Brie's help",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2026-06-22", promo="WWE", type="tag",
         event="Raw", opponent="Bayley & Lyra Valkyria",
         stip="Tag, with Paige, in London. Retained", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-07-18", promo="WWE", type="tag", landmark=True,
         event="Saturday Night's Main Event", opponent="Fallon Henley & Lainey Reid",
         stip="Tag, with Paige, at Madison Square Garden. Fatal Influence take the titles",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-08-01", promo="WWE", type="tag", landmark=True,
         event="SummerSlam Night 1", opponent="Fallon Henley, Jacy Jayne & Lainey Reid",
         stip="Six-woman tag, with Nikki Bella & Paige. She broke her shoulder blade in the match; the Bellas turned on Paige after",
         title=""),
]

DATA = dict(
    slug="brie-bella",
    name="Brie Bella",
    realname="Brianna Monique Garcia-Colace",
    epithet="The Bella Twin who came back for gold",
    hook="Record & Titles",
    art="brie-bella",

    meta_desc=("Brie Bella: Divas Champion in 2011, Hall of Fame Class of 2020 with Nikki, and WWE "
               "Women's Tag Team Champion with Paige at WrestleMania 42. Sourced record, titles, "
               "career timeline and 2026 status."),
    og_desc=("Brie Bella won the Divas title in 2011, retired, entered the Hall of Fame, and came back "
             "in 2026 to win tag gold at WrestleMania 42 at 42."),
    tw_desc="Brie Bella: Divas Champion, Hall of Famer, and a 2026 WrestleMania tag champion with Paige.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2007",
    height_imp="5&#8242;6&#8243;",
    weight_lb="119",
    world_titles="1",
    vitals_tagline="Twin Magic",
    support_note="Merch &middot; Games &middot; Watch",
    x_url="https://x.com/BellaTwins",
    sp_items=[
        dict(ic="BB", title="Bella Twins Merch", sub="Official gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="2K", title="WWE 2K", sub="Playable in twelve WWE games since 2009",
             tag="Play", href="https://wwe.2k.com/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/brie-bella"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Divas Champion 2011 &middot; Hall of Fame 2020 &middot; Women's Tag Team Champion 2026",
    hero_tag="San Diego, California &middot; <em>WWE &middot; 2007&ndash;2016 &middot; returns 2018, 2022, 2026</em>",
    now_label="NOW",
    now_bold="Injured, aiming for early 2027",
    now_tail=(" &middot; broke her shoulder blade in the SummerSlam six-woman tag on August 1, 2026; "
              "on November 13 she said her doctor has her on track and she hopes to return to start 2027"),
    hstats=[
        dict(value="1",    x=True,  label="Divas Title"),
        dict(value="1",    x=True,  label="Women's Tag Title"),
        dict(value="2020", x=False, label="Hall of Fame Class"),
        dict(value="91",   x=False, label="Day Tag Title Reign"),
    ],
    ghost_link="From Twin Magic to tag gold, fifteen years apart",
    vlabel="Est. 2007 &middot; San Diego, California",
    mono="BB",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Brie Bella</b> is one half of The Bella Twins and the twin who won both the first "
        "championship and the most recent one. She took the <b>Divas Championship</b> from Eve Torres "
        "on Raw on April 11, 2011, the first title either twin won in WWE. Fifteen years later she "
        "won the <b>WWE Women's Tag Team Championship</b> with Paige at WrestleMania 42. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">15</span>'
        '<span class="pull-cap">years between her Divas title in 2011 and tag gold at WrestleMania 42</span></span>'
        "Between those dates sit a release and a return, Total Divas, the 2014 storylines with "
        "Stephanie McMahon and her own sister, a 2016 break, a 2019 retirement, and the WWE Hall of "
        "Fame Class of 2020 alongside Nikki.",

        "She was born Brianna Monique Garcia-Colace in San Diego on November 21, 1983, sixteen "
        "minutes after Nikki. The twins signed developmental deals in June 2007 and debuted in "
        "Florida Championship Wrestling that September. Brie reached SmackDown first, beating "
        "Victoria on August 29, 2008. Nikki was revealed that November, and the switch behind the "
        "referee's back became Twin Magic, the gimmick that defined their first run. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">70</span>'
        '<span class="pull-cap">days as Divas Champion, April 11 to June 20, 2011, per WWE&rsquo;s title history</span></span>'
        "The Divas reign lasted 70 days and ended against Kelly Kelly on June 20, 2011. WWE let the "
        "twins go in April 2012. They were back in March 2013, and Total Divas premiered that July.",

        "Two claims need calibrating. The first is that the Bellas were only reality stars. The "
        "record says otherwise: two Divas reigns between them, a WrestleMania 31 match, Nikki's "
        "301-day reign, and Brie's tag title run in 2026. The second is the Hall of Fame year. WWE "
        "announced the twins for the Class of 2020 on February 21, 2020, and Wikipedia also gives "
        "2021, the year the ceremony took place. This page uses Class of 2020, as WWE does.",

        "Her personal life touched the story once on screen. She married Daniel Bryan on April 11, "
        "2014, and the marriage ran through the 2014 storylines and Total Divas. She stepped away "
        "from the ring in April 2016 for family reasons, entered the first women's Royal Rumble in "
        "2018, teamed with Nikki and Ronda Rousey at Super Show-Down, and announced her retirement on "
        "Total Bellas on March 10, 2019. The twins left WWE in March 2023 and called themselves The "
        "Garcia Twins.",

        "Then came 2026. Brie returned as No. 29 in the Royal Rumble on January 31 and eliminated "
        "Lyra Valkyria. The Bellas went after the tag titles, but Nikki tore, sprained and fractured "
        "her ankle on the March 27 SmackDown. Paige took her place, and on April 18 Brie and Paige won "
        "a four-way at WrestleMania 42 in Las Vegas. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">42</span>'
        '<span class="pull-cap">her age when she won the Women&rsquo;s Tag Team Championship at WrestleMania 42</span></span>'
        "They held the belts for 91 days and lost them to Fatal Influence at Madison Square Garden on "
        "July 18. At SummerSlam on August 1 the Bellas and Paige lost again, the twins turned on Paige, "
        "and Brie came out of it with a shoulder blade broken in about five places. As of November "
        "30, 2026 she has not wrestled since. She told Wrestling Inc on November 13 that she hopes to "
        "return to start 2027.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE"],
        promo_labels={"WWE": "WWE"},
        stats=[
            ("1&times;", "Divas title"),
            ("70",       "Day Divas reign"),
            ("1&times;", "Women's tag title"),
            ("91",       "Day tag reign"),
            ("2020",     "Hall of Fame"),
            ("2026",     "Most recent match"),
        ],
        lead=("Twenty-three documented bouts from 2008 to 2026. This is a highlight subset, not a "
              "career count, and no career win&ndash;loss total is printed because none was verified. "
              "The 2026 rows are the full return run, from the Royal Rumble to the SummerSlam injury. "
              "Filter by match type, tap any column header to sort, and turn spoilers on to reveal "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "Divas title"),
            ("1&times;", "Women's tag title"),
            ("91",       "Longest reign (days)"),
            ("2020",     "Hall of Fame"),
        ],
        lead=("One singles title and one tag title, fifteen years apart. Reign lengths come from "
              "WWE's title history for the Divas belt and from date math for the tag belt."),
        rows=[
            dict(ic="D", name="WWE Divas Championship", count="1",
                 sub="Won from Eve Torres on Raw, April 11, 2011, the first title either twin won in "
                     "WWE. Kept it against Kelly Kelly at Over the Limit after a switch with Nikki. "
                     "Lost to Kelly Kelly on the Power to the People Raw, June 20, 2011. "
                     "<b>70 days</b>."),
            dict(ic="T", name="WWE Women's Tag Team Championship", count="1",
                 sub="With Paige. Won the WrestleMania 42 Night 1 four-way on April 18, 2026 over The "
                     "Irresistible Forces, Alexa Bliss and Charlotte Flair, and Bayley and Lyra "
                     "Valkyria. Defended against Nia Jax and Lash Legend twice and against Bayley and "
                     "Valkyria in London. Lost to Fatal Influence at Saturday Night's Main Event, "
                     "Madison Square Garden, July 18, 2026. <b>91 days</b> by date math."),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Almost every chapter of her career was a team. Here are the four that mattered.",
        cards=[
            dict(era="FCW &middot; WWE &middot; 2007&ndash;present",
                 name="The Bella Twins",
                 members="Brie Bella, Nikki Bella",
                 desc="Debuted in FCW in September 2007 and on SmackDown in 2008, built on Twin "
                      "Magic. Three Divas reigns between them, Hall of Fame Class of 2020, and a 2026 "
                      "reunion that started at the Royal Rumble."),
            dict(era="WWE &middot; 2015",
                 name="Team Bella",
                 members="Brie Bella, Nikki Bella, Alicia Fox",
                 desc="The heel trio of the 2015 Divas Revolution, formed in June. It lost the "
                      "three-team SummerSlam match to Team PCB and quietly broke up by early 2016."),
            dict(era="WWE &middot; 2016",
                 name="Team Total Divas",
                 members="Brie Bella and the Total Divas cast",
                 desc="Won the ten-woman WrestleMania 32 Kickoff match on April 3, 2016, three days "
                      "before Brie announced her break from the ring."),
            dict(era="WWE &middot; 2026",
                 name="Brie Bella &amp; Paige",
                 members="Brie Bella, Paige",
                 desc="Formed when Paige replaced the injured Nikki at WrestleMania 42. Women's Tag "
                      "Team Champions for 91 days, then broken up at SummerSlam when the twins turned "
                      "on Paige."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four names in the record. The family name came and went twice.",
        cards=[
            dict(mono="BR", era="FCW &middot; 2007&ndash;08", name="Brianna Bella",
                 desc="Her developmental name in Florida Championship Wrestling, where the twins "
                      "debuted on September 15, 2007 against Nattie Neidhart and Krissy Vaine."),
            dict(mono="BB", era="WWE &middot; 2008&ndash;2023, 2026&ndash;", name="Brie Bella",
                 desc="The name on the Divas title, on Total Divas and in the Hall of Fame. "
                      "She took it back for the 2026 return."),
            dict(mono="BD", era="WWE &middot; listed ring name", name="Brie Danielson",
                 desc="Wikipedia lists it among her ring names, after her married name, Brianna "
                      "Danielson."),
            dict(mono="BG", era="2023&ndash;2025", name="Brie Garcia",
                 desc="After the WWE contracts expired in March 2023, the twins called themselves "
                      "The Garcia Twins, after their maiden name, and worked under it in media "
                      "until the 2026 return."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Signed in 2007, champion in 2011, retired in 2019, champion again in 2026.",
        rows=[
            dict(year="2007", title="Signed with her twin",
                 desc="Developmental contracts in June; FCW debut as The Bella Twins in September."),
            dict(year="2008", title="SmackDown debut",
                 desc="Beats Victoria on August 29. Nikki is revealed on November 7, and the first "
                      "official tag match follows on November 21."),
            dict(year="2011", title="Divas Champion",
                 desc="Wins the title from Eve Torres on April 11 and loses it to Kelly Kelly on June "
                      "20, after 70 days."),
            dict(year="2012", title="Released",
                 desc="WWE announces the twins' departure on April 30. Brie works a Northeast "
                      "Wrestling show the next day."),
            dict(year="2013", title="Back, and on Total Divas",
                 desc="Returns on Raw on March 11. Total Divas premieres in July. Her engagement to "
                      "Daniel Bryan is announced in September."),
            dict(year="2014", title="Stephanie McMahon and Nikki",
                 desc="Marries Daniel Bryan on April 11. Loses to Stephanie McMahon at SummerSlam "
                      "when Nikki turns on her, then loses to Nikki at Hell in a Cell. The twins "
                      "reunite as heels by November."),
            dict(year="2015", title="Team Bella",
                 desc="Loses to Paige and AJ Lee at WrestleMania 31. Forms Team Bella with Nikki and "
                      "Alicia Fox in June."),
            dict(year="2016", title="The break",
                 desc="Wins the WrestleMania 32 Kickoff ten-woman tag on April 3, then announces an "
                      "extended break on April 6."),
            dict(year="2018", title="The first women's Rumble",
                 desc="Enters at No. 28 on January 28 and is eliminated by Nikki. Teams with Nikki and "
                      "Ronda Rousey to beat The Riott Squad at Super Show-Down on October 6."),
            dict(year="2019", title="Retires",
                 desc="Announces her retirement on Total Bellas on March 10."),
            dict(year="2020", title="Hall of Fame",
                 desc="Announced with Nikki for the Class of 2020 on February 21."),
            dict(year="2022", title="Royal Rumble cameo",
                 desc="Enters at No. 19 on January 29 and is eliminated by Ronda Rousey."),
            dict(year="2023", title="The Garcia Twins",
                 desc="The twins say on March 14 that their WWE contracts expired and were not "
                      "renewed."),
            dict(year="2026", title="Return, gold, injury",
                 desc="Royal Rumble return at No. 29 on January 31. Wins the Women's Tag Team "
                      "Championship with Paige at WrestleMania 42 on April 18, loses it July 18, and "
                      "breaks her shoulder blade at SummerSlam on August 1, the night the Bellas turn "
                      "on Paige."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents who shaped the record.",
        cards=[
            dict(name="Nikki Bella",
                 desc="Her twin, partner and most important opponent. Nikki turned on her at "
                      "SummerSlam 2014 and beat her at Hell in a Cell that October. They eliminated "
                      "each other from the Royal Rumble in 2018 and 2022, and reunited in 2026."),
            dict(name="Stephanie McMahon",
                 desc="The 2014 storyline: a forced quit, a slap, an arrest, a rehiring and a "
                      "SummerSlam match that Brie lost when Nikki attacked her."),
            dict(name="AJ Lee",
                 desc="Brie's 2013 Divas title challenges all ended in losses to Lee, as did the "
                      "WrestleMania XXX Invitational. Lee and Paige beat the Bellas at WrestleMania 31."),
            dict(name="Paige", slug="paige",
                 desc="A Divas title no contest in 2014 and the WrestleMania 31 loss, then a 91-day "
                      "tag title partnership in 2026. It ended at SummerSlam, when the twins turned "
                      "on her."),
            dict(name="The Irresistible Forces",
                 desc="Nia Jax and Lash Legend. Their March 20 title match with the Bellas ended in a "
                      "no contest. Brie and Paige took the belts from them at WrestleMania 42 and beat "
                      "them twice more."),
            dict(name="Fatal Influence",
                 desc="Fallon Henley, Lainey Reid and Jacy Jayne took the tag titles from Brie and "
                      "Paige on July 18 and won the SummerSlam six-woman tag in which Brie was hurt."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Business",
        lead="A decade of reality television made the twins famous outside wrestling.",
        rows=[
            dict(when="2013&ndash;19", title="Total Divas", kind="TV",
                 desc="Main cast for seasons 1 to 8 and a guest in season 9."),
            dict(when="2016&ndash;21", title="Total Bellas", kind="TV",
                 desc="Premiered October 5, 2016. Six seasons, with Brie as an executive producer."),
            dict(when="2019&ndash;", title="The Bellas Podcast", kind="Audio",
                 desc="Launched March 27, 2019 and renamed The Nikki &amp; Brie Show in March 2023."),
            dict(when="2016&ndash;23", title="The Bella Twins channel", kind="Online",
                 desc="YouTube channel launched November 21, 2016, closed in 2023."),
            dict(when="2017&ndash;", title="Businesses", kind="Business",
                 desc="Belle Radici wine (2017), Birdiebee (2017), Nicole + Brizee (2019) and "
                      "Bonita Bonita wine (2021), all with Nikki."),
            dict(when="Book", title="Incomparable", kind="Book",
                 desc="A memoir written with Nikki."),
            dict(when="2009&ndash;", title="WWE video games", kind="Game",
                 desc="Twelve WWE titles, starting with SmackDown vs. Raw 2010 and including WWE 2K23."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records, with the counting rules that make them true.",
        stats=[
            ("1st",  "Bella to win a WWE title"),
            ("15",   "Years between titles"),
            ("29",   "Rumble entry, 2026"),
        ],
        rows=[
            dict(name="The first title won by either Bella twin in WWE",
                 sub="Divas Championship, April 11, 2011, from Eve Torres. Nikki's first reign "
                     "came a year later."),
            dict(name="Champion again fifteen years later",
                 sub="WWE Women's Tag Team Championship with Paige, WrestleMania 42 Night 1, April 18, "
                     "2026, at age 42."),
            dict(name="Part of the first women's Royal Rumble",
                 sub="Entered No. 28 on January 28, 2018, less than two years after her break from the ring."),
            dict(name="WWE Hall of Fame, Class of 2020",
                 sub="Announced February 21, 2020 with Nikki, as The Bella Twins."),
            dict(name="PWI Female 50: No. 12 in 2015",
                 sub="Nikki was No. 1 the same year."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Height is "
                  "billed at 5'6\" (168 cm) by WWE.com and Wikipedia. Wikipedia bills her from "
                  "Scottsdale, Arizona; WWE.com lists San Diego."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="X / Twitter", v="@BellaTwins", href="https://x.com/BellaTwins"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Brie_Bella"),
        dict(k="Wikipedia", v="The Bella Twins", href="https://en.wikipedia.org/wiki/The_Bella_Twins"),
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/brie-bella"),
        dict(k="WWE.com", v="Divas Championship title history",
             href="https://www.wwe.com/titlehistory/divas-championship"),
        dict(k="Wrestling Inc", v="Injury update, November 13, 2026",
             href="https://www.wrestlinginc.com/2316743/wwe-brie-bella-injury-scapula-goal-date-training/"),
        dict(k="Wrestling Inc", v="SummerSlam 2026: the Bellas turn on Paige",
             href="https://www.wrestlinginc.com/2228524/wwe-summerslam-2026-bella-twins-turn-paige-loss-fatal-influence/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/brie-bella.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Brie Bella still wrestling?",
            a="She is under contract and injured. She broke her shoulder blade in the SummerSlam "
              "six-woman tag on <b>August 1, 2026</b> and has not wrestled since. On November 13, "
              "2026 she said her recovery was slow but on track and that she hopes to return to the "
              "ring to start 2027. As of November 30, 2026 no return date is announced.",
            q_ld="Is Brie Bella still wrestling in 2026?",
            a_ld="Brie Bella is injured as of November 30, 2026. She broke her shoulder blade in a "
                 "six-woman tag match at SummerSlam on August 1, 2026 and has not wrestled since. In "
                 "November 2026 she said she hopes to return to the ring at the start of 2027."),
        dict(
            q="How did Brie Bella get hurt?",
            a="In the SummerSlam six-woman tag on August 1, 2026, where she, Nikki and Paige lost to "
              "Fatal Influence. Triple H disclosed a shoulder injury after the show. Brie later said, "
              "&ldquo;I shattered my shoulder blade,&rdquo; broken &ldquo;in like five different "
              "spots.&rdquo;",
            q_ld="How did Brie Bella get injured?",
            a_ld="Brie Bella broke her shoulder blade in the six-woman tag team match at WWE "
                 "SummerSlam on August 1, 2026, which she, Nikki Bella and Paige lost to Fatal "
                 "Influence. She said the bone was broken in about five places."),
        dict(
            q="Did Brie Bella win a title at WrestleMania 42?",
            a="Yes. On <b>April 18, 2026</b>, WrestleMania 42 Night 1, she and Paige won the WWE "
              "Women's Tag Team Championship in a four-way over Nia Jax and Lash Legend, Alexa Bliss "
              "and Charlotte Flair, and Bayley and Lyra Valkyria. Paige pinned Bliss. Paige was in "
              "the match because Nikki had hurt her ankle on the March 27 SmackDown.",
            q_ld="Did Brie Bella win a title at WrestleMania 42?",
            a_ld="Yes. Brie Bella and Paige won the WWE Women's Tag Team Championship in a fatal "
                 "four-way at WrestleMania 42 Night 1 on April 18, 2026. Paige replaced Nikki Bella, "
                 "who had injured her ankle in March, and pinned Alexa Bliss for the win."),
        dict(
            q="How long were Brie Bella and Paige tag team champions?",
            a="91 days by date math, from April 18 to July 18, 2026. They retained twice against Nia "
              "Jax and Lash Legend and once against Bayley and Lyra Valkyria, then lost to Fatal "
              "Influence's Fallon Henley and Lainey Reid at Saturday Night's Main Event in Madison "
              "Square Garden.",
            q_ld="How long did Brie Bella and Paige hold the WWE Women's Tag Team Championship?",
            a_ld="Brie Bella and Paige held the WWE Women's Tag Team Championship for 91 days, from "
                 "April 18, 2026 to July 18, 2026, when they lost to Fallon Henley and Lainey Reid of "
                 "Fatal Influence at Saturday Night's Main Event."),
        dict(
            q="Is Brie Bella a heel now?",
            a="After the SummerSlam loss on August 1, 2026, Nikki attacked Paige and hit her with a "
              "Rack Attack 2.0, and Wikipedia says the twins turned on Paige. Brie was hurt in the "
              "same match and has not been on TV since, so her side of the turn has not played out "
              "in the ring.",
            q_ld="Did Brie Bella turn heel in 2026?",
            a_ld="The Bella Twins turned on Paige after losing to Fatal Influence at SummerSlam on "
                 "August 1, 2026. Nikki Bella led the attack. Brie Bella was injured in the same "
                 "match and has not wrestled since."),
        dict(
            q="How many times was Brie Bella Divas Champion?",
            a="Once. She beat Eve Torres on Raw on <b>April 11, 2011</b> and lost to Kelly Kelly on "
              "June 20, 2011, a 70-day reign by WWE's count. It was the first title either Bella "
              "won in WWE. Nikki held the same title twice.",
            q_ld="How many times was Brie Bella WWE Divas Champion?",
            a_ld="Brie Bella was WWE Divas Champion once, for 70 days, from April 11, 2011 to June "
                 "20, 2011. She won it from Eve Torres and lost it to Kelly Kelly."),
        dict(
            q="When were the Bella Twins inducted into the Hall of Fame?",
            a="WWE announced them for the <b>Class of 2020</b> on SmackDown on February 21, 2020. "
              "Wikipedia also gives 2021 as the induction year, which is when the ceremony took "
              "place.",
            q_ld="When were the Bella Twins inducted into the WWE Hall of Fame?",
            a_ld="The Bella Twins, Brie and Nikki, were named to the WWE Hall of Fame Class of 2020 "
                 "on February 21, 2020. The induction ceremony took place in 2021."),
        dict(
            q="Who is Brie Bella married to?",
            a="Daniel Bryan. They married on April 11, 2014, and the relationship was part of her "
              "2014 storylines and of Total Divas and Total Bellas.",
            q_ld="Who is Brie Bella married to?",
            a_ld="Brie Bella is married to wrestler Daniel Bryan (Bryan Danielson). They married on "
                 "April 11, 2014."),
        dict(
            q="What is Brie Bella's real name?",
            a="Brianna Monique Garcia-Colace, now Brianna Danielson. She has also used Brie Garcia, "
              "from the twins' 2023 rebrand as The Garcia Twins, and Wikipedia lists Brie Danielson "
              "among her ring names.",
            q_ld="What is Brie Bella's real name?",
            a_ld="Brie Bella was born Brianna Monique Garcia-Colace and her married name is Brianna "
                 "Danielson. She has also been known as Brie Garcia."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Brianna Monique Garcia-Colace",
             sub="Brianna Danielson since her 2014 marriage"),
        dict(label="Born", value="November 21, 1983", sub="San Diego, California &middot; age 43"),
        dict(label="Billed from", value="San Diego, California",
             sub="per WWE.com; Wikipedia bills Scottsdale, Arizona"),
        dict(label="Height", value="5&#8242;6&#8243;", sub="168 cm &middot; WWE.com and Wikipedia"),
        dict(label="Weight", value="119 lb", sub="54 kg &middot; billed, per Wikipedia"),
        dict(label="Trained by", value="Tom Prichard &middot; Natalya",
             sub="and the WWE Performance Center"),
        dict(label="Debut", value="September 15, 2007", sub="FCW, as The Bella Twins"),
        dict(label="WWE TV debut", value="August 29, 2008", sub="SmackDown, beat Victoria"),
        dict(label="Last match", value="August 1, 2026",
             sub="L, SummerSlam six-woman tag &middot; injured"),
        dict(label="Signature move", value="Bella Buster", sub="per WWE.com &middot; plus Twin Magic"),
        dict(label="Hall of Fame", value="Class of 2020", sub="with Nikki, as The Bella Twins"),
        dict(label="Also known as", value="Brianna Bella &middot; Brie Garcia &middot; Brie Danielson"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1983-11-21",
    bornplace="San Diego, California, United States",
    nationality="United States",
    height_cm=168,
    weight_kg=54,
    ld=dict(
        alternateName=["Brianna Monique Garcia-Colace", "Brianna Danielson", "Brie Garcia",
                       "Brie Danielson", "Brianna Bella"],
        award=["WWE Divas Championship (1 reign, 2011)",
               "WWE Women's Tag Team Championship (1 reign, with Paige, 2026)",
               "WWE Hall of Fame (Class of 2020, as The Bella Twins)",
               "Teen Choice Award, Choice Female Athlete (2016, with Nikki Bella)",
               "Pro Wrestling Illustrated Female 50, No. 12 (2015)"],
        knowsAbout=["Professional wrestling", "WWE", "Women's professional wrestling",
                    "Tag team wrestling", "Reality television"],
        description="Brie Bella is an American professional wrestler and one half of The Bella "
                    "Twins. She was WWE Divas Champion in 2011, was named to the WWE Hall of Fame "
                    "Class of 2020 with her sister Nikki, and won the WWE Women's Tag Team "
                    "Championship with Paige at WrestleMania 42 on April 18, 2026. She broke her "
                    "shoulder blade at SummerSlam on August 1, 2026 and as of November 30, 2026 "
                    "hopes to return at the start of 2027.",
        sameAs=["https://x.com/BellaTwins",
                "https://en.wikipedia.org/wiki/Brie_Bella",
                "https://www.wwe.com/superstars/brie-bella"],
    ),
)
