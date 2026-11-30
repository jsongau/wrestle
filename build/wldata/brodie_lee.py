# -*- coding: utf-8 -*-
"""Brodie Lee - dossier data.

Compiled November 30, 2026, from data/brodie-lee.md (every fact there carries a
URL). New page, nothing harvested. Jonathan Huber wrestled as Luke Harper in WWE
(2012-2019) and as Mr. Brodie Lee in AEW (2020). He died on December 26, 2020,
at 41. The "now" fields describe legacy only.

Deliberate omissions:
  * No career win-loss total. The table is a highlight set of dated bouts with a
    sourced result.
  * Out of the table because no opponent or result was sourced: the 2003 debut,
    the JAPW tag and heavyweight title wins, the ROH debut, the Greatest Royal
    Rumble and Extreme Rules 2018 defenses, the SummerSlam 2018 DQ loss, and the
    two September 2020 TNT defenses (which opponent on which night is unclear).
    They appear in prose or the titles grid.
  * Signature: four cards. Only the dog collar match carries a rating (4.5,
    Wrestling Observer, as reported by ESPN). The others show a dash.
  * No walk-out band. No entrance theme was verified in an opened source.
  * Cause of death: the page prints only his wife's original public statement
    (a non-COVID-related lung issue). A later, more specific diagnosis appears
    only on Wikipedia in what was opened, so it stays in the .md under a flag.
  * Rochester Pro / NWA Upstate titles are undated, and Wikipedia's other indie
    titles were garbled, so neither is in the titles grid.
  * PWI rankings: not found in an opened source.
  * Slot 5 is "factions": The Wyatt Family, Harper and Rowan / The Bludgeon
    Brothers, The Dark Order, The Roughnecks.
"""

ROWS = [
    # ---- independents
    dict(result="L", date="2007-03-24", promo="IND",
         event="Chikara", opponent="Equinox",
         stip="Chikara debut", title=""),
    dict(result="L", date="2008-09-07", promo="IND",
         event="Chikara", opponent="Claudio Castagnoli",
         stip="Steel cage, Chikara's first cage match", title=""),
    dict(result="L", date="2009-05-30", promo="ROH",
         event="Ring of Honor", opponent="Delirious",
         stip="His last ROH match", title=""),
    dict(result="L", date="2009-10-17", promo="IND", type="tag",
         event="Chikara", opponent="The Colony",
         stip="Tag title challenge", title="Campeonatos de Parejas"),
    dict(result="W", date="2010-05-22", promo="IND",
         event="Jersey All Pro Wrestling", opponent="Charlie Haas",
         stip="Title change, pinfall", title="JAPW New Jersey State Championship"),
    dict(result="L", date="2012-03-25", promo="IND",
         event="Chikara", opponent="Eddie Kingston",
         stip="Title challenge, his last Chikara match", title="Chikara Grand Championship"),
    # ---- NXT
    dict(result="W", date="2013-05-08", promo="NXT", type="tag", landmark=True,
         event="NXT", opponent="Adrian Neville & Bo Dallas",
         stip="Title change, with Erick Rowan", title="NXT Tag Team Championship"),
    dict(result="L", date="2013-07-17", promo="NXT", type="tag",
         event="NXT", opponent="Adrian Neville & Corey Graves",
         stip="Title change, with Erick Rowan", title="NXT Tag Team Championship"),
    # ---- WWE
    dict(result="W", date="2013-07-26", promo="WWE", type="tag",
         event="SmackDown", opponent="Tons of Funk",
         stip="Main roster in-ring debut, with Rowan", title=""),
    dict(result="W", date="2014-02-23", promo="WWE", type="tag", landmark=True,
         event="Elimination Chamber 2014", opponent="The Shield",
         stip="Six-man tag, The Wyatt Family", title=""),
    dict(result="L", date="2014-06-29", promo="WWE", type="tag",
         event="Money in the Bank 2014", opponent="The Usos",
         stip="Title challenge, with Rowan", title="WWE Tag Team Championship"),
    dict(result="L", date="2014-07-20", promo="WWE", type="tag",
         event="Battleground 2014", opponent="The Usos",
         stip="Title challenge, with Rowan", title="WWE Tag Team Championship"),
    dict(result="W", date="2014-11-17", promo="WWE", landmark=True,
         event="Raw", opponent="Dolph Ziggler",
         stip="Title change, Seth Rollins interfered", title="Intercontinental Championship"),
    dict(result="L", date="2014-11-23", promo="WWE", type="tag",
         event="Survivor Series 2014", opponent="Team Cena",
         stip="5-on-5 elimination for Team Authority; Slammy Match of the Year", title=""),
    dict(result="L", date="2014-12-14", promo="WWE",
         event="TLC 2014", opponent="Dolph Ziggler",
         stip="Ladder match, title change", title="Intercontinental Championship"),
    dict(result="L", date="2015-03-29", promo="WWE",
         event="WrestleMania 31", opponent="Daniel Bryan",
         stip="Seven-man ladder match, Bryan won", title="Intercontinental Championship"),
    dict(result="L", date="2015-08-23", promo="WWE", type="tag",
         event="SummerSlam 2015", opponent="Roman Reigns & Dean Ambrose",
         stip="Tag, with Bray Wyatt", title=""),
    dict(result="L", date="2015-11-22", promo="WWE", type="tag",
         event="Survivor Series 2015", opponent="The Brothers of Destruction",
         stip="Tag, with Bray Wyatt", title=""),
    dict(result="W", date="2017-05-21", promo="WWE",
         event="Backlash 2017", opponent="Erick Rowan",
         stip="Singles", title=""),
    dict(result="W", date="2018-04-08", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 34", opponent="The Usos & The New Day",
         stip="Triple threat, title change, The Bludgeon Brothers",
         title="SmackDown Tag Team Championship"),
    dict(result="W", date="2018-06-17", promo="WWE", type="tag",
         event="Money in the Bank 2018", opponent="Luke Gallows & Karl Anderson",
         stip="Title defense, with Rowan", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2018-08-21", promo="WWE", type="tag",
         event="SmackDown", opponent="The New Day",
         stip="No-DQ, title change after 135 days", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2019-10-31", promo="WWE",
         event="Crown Jewel 2019", opponent="Battle royal field",
         stip="Battle royal, his last televised WWE match", title=""),
    # ---- AEW
    dict(result="L", date="2020-05-23", promo="AEW", landmark=True,
         event="Double or Nothing 2020", opponent="Jon Moxley",
         stip="Title challenge, his first AEW match", title="AEW World Championship"),
    dict(result="W", date="2020-08-22", promo="AEW", landmark=True,
         event="Dynamite", opponent="Cody Rhodes",
         stip="Title change", title="AEW TNT Championship"),
    dict(result="L", date="2020-10-07", promo="AEW", landmark=True,
         event="Dynamite", opponent="Cody Rhodes",
         stip="Dog collar match, title change, his last match; 4.5 stars (Observer)",
         title="AEW TNT Championship"),
]

DATA = dict(
    slug="brodie-lee",
    name="Brodie Lee",
    realname="Jonathan Huber",
    epithet="The Exalted One",
    hook="Luke Harper, Mr. Brodie Lee &amp; a Sourced Record",
    art="brodie-lee",

    meta_desc=("Brodie Lee (Jon Huber): Luke Harper of The Wyatt Family and The Bludgeon Brothers "
               "in WWE, then AEW TNT Champion and leader of The Dark Order. Titles, record and "
               "career, all sourced."),
    og_desc=("From Rochester indies to The Wyatt Family, the Intercontinental title, WrestleMania 34 "
             "tag gold and the AEW TNT Championship. Jon Huber died on December 26, 2020, at 41."),
    tw_desc="Luke Harper in WWE, Mr. Brodie Lee in AEW: the sourced career of Jon Huber.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2003",
    height_imp="6&#8242;5&#8243;",
    weight_lb="275",
    world_titles="",
    vitals_tagline="The Exalted One",
    support_note="Profile &middot; Tribute",
    sp_items=[
        dict(ic="WWE", title="Luke Harper", sub="WWE.com profile", tag="Visit",
             href="https://www.wwe.com/superstars/harper"),
        dict(ic="ESPN", title="Death report", sub="ESPN, Dec. 26, 2020", tag="Read",
             href="https://www.espn.com/wwe/story/_/id/30602723"),
        dict(ic="AEW", title="Celebration of Life", sub="Tribute show, Dec. 30, 2020", tag="Read",
             href="https://en.wikipedia.org/wiki/Brodie_Lee_Celebration_of_Life"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="AEW TNT Champion 2020 &middot; Intercontinental Champion 2014 &middot; SmackDown Tag Team Champion 2018",
    hero_tag="Rochester, New York &middot; <em>Chikara &middot; ROH &middot; JAPW &middot; NXT &middot; WWE "
             "&middot; AEW &middot; 2003&ndash;2020 in the ring</em>",
    now_label="LEGACY",
    now_bold="Died December 26, 2020, at 41",
    now_tail=(" &middot; AEW named his son TNT Champion for life; the Wrestling Observer award "
              "bears his name with Shad Gaspard&rsquo;s"),
    hstats=[
        dict(value="5",    x=False, label="Title reigns in NXT, WWE &amp; AEW"),
        dict(value="1",    x=True,  label="AEW TNT Championship"),
        dict(value="135",  x=False, label="Days as Bludgeon Brothers champs"),
        dict(value="2003", x=False, label="Debut, Rochester"),
    ],
    ghost_link="From Huberboy #2 in Rochester to the leader of The Dark Order",
    vlabel="Est. 2003 &middot; Rochester, New York",
    mono="BL",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Brodie Lee</b> was the ring name of Jonathan Huber, born in Rochester, New York, on "
        "December 16, 1979. WWE fans knew him as Luke Harper, the heavyweight at Bray "
        "Wyatt&rsquo;s side. AEW fans knew him as Mr. Brodie Lee, the leader of The Dark Order. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">6&#8242;5&#8243;</span>'
        '<span class="pull-cap">billed height, 275 lb, per WWE.com</span></span>'
        "He started in 2003 for Roc City Wrestling as Huberboy #2. He was trained in Rochester "
        "by Kirby Marcos and Rik Matrix and in Schenectady by Tony Mamaluke.",

        "The independents came first. He debuted in Chikara on March 24, 2007, and lost Chikara&rsquo;s "
        "first steel cage match to Claudio Castagnoli on September 7, 2008. He worked Ring of Honor, "
        "EVOLVE and Dragon Gate, and in Jersey All Pro Wrestling he won tag, state and heavyweight "
        "titles. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">JAPW titles: tag with Necro Butcher (2009), New Jersey State (2010), heavyweight (2010)</span></span>'
        "He beat Charlie Haas for the New Jersey State title on May 22, 2010. His last Chikara match "
        "was a Grand Championship challenge against Eddie Kingston on March 25, 2012.",

        "WWE signed him in 2012. He debuted on NXT television on November 7, 2012, in The Wyatt "
        "Family with Bray Wyatt and Erick Rowan. Harper and Rowan won the NXT Tag Team Championship "
        "on May 8, 2013, and the family reached Raw on July 8. "
        '<span class="pull pull--q" aria-hidden="true"><span class="pull-quote">&ldquo;A fierce and '
        'captivating talent.&rdquo; AEW, December 2020</span></span>'
        "On his own he took the Intercontinental Championship from Dolph Ziggler on November 17, "
        "2014, and held it 27 days. With Rowan as The Bludgeon Brothers he won the SmackDown Tag Team "
        "Championship at WrestleMania 34 and kept it 135 days.",

        "WWE denied a release request in April 2019 and released him that December. He arrived in "
        "AEW on March 18, 2020, revealed as The Exalted One. He lost to Jon Moxley for the world "
        "title at Double or Nothing, then took the TNT Championship from Cody on August 22, 2020. "
        "Cody won it back in a dog collar match on October 7, 2020. The Wrestling Observer rated "
        "that match 4.5 stars. It was his last match.",

        "Jon Huber died on December 26, 2020, at the Mayo Clinic in Jacksonville, Florida, 10 days "
        "after his 41st birthday. His wife, Amanda, said he died after a hard-fought battle with a "
        "lung issue that was not related to COVID-19. AEW held a Celebration of Life on Dynamite on "
        "December 30, 2020. It retired the TNT belt design and named his son Brodie TNT Champion "
        "for life. He is survived by Amanda and their sons, Brodie and Nolan.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "ROH", "NXT", "WWE", "AEW"],
        promo_labels={"IND": "Independents", "ROH": "Ring of Honor", "NXT": "NXT",
                      "WWE": "WWE", "AEW": "AEW"},
        stats=[
            ("27",    "Days as IC champion"),
            ("135",   "Days, Bludgeon reign"),
            ("46",    "Days as TNT champion"),
            ("4.5",   "Stars, dog collar match"),
            ("2",     "WrestleMania matches"),
            ("2020",  "Last match"),
        ],
        lead=("Twenty-six documented bouts from 2007 to 2020, a highlight subset and not a career "
              "count. No career win&ndash;loss total is published because none was verified. Bouts "
              "with no sourced opponent or result, such as his 2003 debut and the JAPW title wins, "
              "are left out. Filter by promotion or match type, tap a column header to sort, and "
              "turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature=[
        dict(rating="4.5", event="AEW Dynamite, October 7, 2020", opponent="Cody Rhodes",
             stip="Dog collar match for the TNT Championship. His last match"),
        dict(rating="&mdash;", event="Elimination Chamber 2014", opponent="The Shield",
             stip="Six-man tag. The Wyatt Family win"),
        dict(rating="&mdash;", event="WrestleMania 34", opponent="The Usos &amp; The New Day",
             stip="Triple threat. The Bludgeon Brothers win the SmackDown tag titles"),
        dict(rating="&mdash;", event="TLC 2014", opponent="Dolph Ziggler",
             stip="Ladder match for the Intercontinental Championship"),
    ],
    signature_count_word="four",
    signature_lead=("Four nights that defined Luke Harper and Brodie Lee. Only the dog collar match "
                    "has a verified Wrestling Observer rating; the rest show a dash."),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "AEW TNT"),
            ("1&times;", "Intercontinental"),
            ("2&times;", "SmackDown Tag"),
            ("1&times;", "NXT Tag"),
        ],
        lead=("Singles gold in WWE and AEW, tag gold in NXT and SmackDown, and three titles in Jersey "
              "All Pro. AEW counts the TNT reign as 46 days because of tape delay."),
        rows=[
            dict(ic="TNT", name="AEW TNT Championship", count="1",
                 sub="<b>46 days</b>: August 22, 2020, beat Cody on Dynamite, to October 7, 2020, lost to "
                     "Cody in a dog collar match &middot; two defenses in September"),
            dict(ic="IC", name="Intercontinental Championship", count="1",
                 sub="<b>27 days</b>: November 17, 2014, beat Dolph Ziggler on Raw, to December 14, 2014, "
                     "lost to Ziggler in a ladder match at TLC"),
            dict(ic="T", name="SmackDown Tag Team Championship", count="2",
                 sub="With Bray Wyatt and Randy Orton under the Freebird Rule, December 4 to 27, 2016 "
                     "&middot; with Rowan as The Bludgeon Brothers, April 8 to August 21, 2018 (135 days)"),
            dict(ic="T", name="NXT Tag Team Championship", count="1",
                 sub="With Erick Rowan, May 8, 2013, over Adrian Neville and Bo Dallas, to July 17, 2013"),
            dict(ic="J", name="JAPW Heavyweight Championship", count="1",
                 sub="Won November 20, 2010, unifying the titles; stripped, announced December 30, 2011"),
            dict(ic="J", name="JAPW New Jersey State Championship", count="1",
                 sub="Pinned Charlie Haas, May 22, 2010"),
            dict(ic="J", name="JAPW Tag Team Championship", count="1",
                 sub="With Necro Butcher, August 1, 2009"),
            dict(ic="WON", name="Wrestling Observer Best Gimmick", count="1",
                 sub="2013, The Wyatt Family"),
            dict(ic="SL", name="Slammy Award, Match of the Year", count="1",
                 sub="2014, Team Cena vs Team Authority at Survivor Series"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="A family, a brother in arms, and a cult he finally led himself.",
        cards=[
            dict(era="2012&ndash;2017",
                 name="The Wyatt Family",
                 members="Bray Wyatt &middot; Luke Harper &middot; Erick Rowan &middot; later Braun Strowman, Randy Orton",
                 desc="NXT debut November 7, 2012; Raw debut July 8, 2013, attacking Kane. Beat The "
                      "Shield at Elimination Chamber 2014. Disbanded May 9, 2017."),
            dict(era="2012&ndash;2019",
                 name="Harper and Rowan / The Bludgeon Brothers",
                 members="Luke Harper &middot; Erick Rowan",
                 desc="NXT tag champions in 2013. Repackaged as The Bludgeon Brothers in October 2017 "
                      "and SmackDown tag champions at WrestleMania 34. Last tag match together at Hell "
                      "in a Cell 2019."),
            dict(era="2020",
                 name="The Dark Order",
                 members="AEW &middot; led by Mr. Brodie Lee",
                 desc="Revealed as The Exalted One on Dynamite, March 18, 2020. The group won his "
                      "tribute match on December 30, 2020, with Rowan in their corner."),
            dict(era="Chikara",
                 name="The Roughnecks",
                 members="Chikara",
                 desc="His Chikara team. Wikipedia names the group; its other members were not "
                      "confirmed, so none are listed."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One man, five names.",
        cards=[
            dict(mono="H2", era="2003", name="Huberboy #2",
                 desc="His first name in the ring, for Roc City Wrestling in Rochester."),
            dict(mono="BL", era="2003&ndash;2012", name="Brodie Lee",
                 desc="The indie heavyweight of Chikara, ROH, JAPW, EVOLVE and Dragon Gate."),
            dict(mono="LH", era="WWE &middot; 2012&ndash;2019", name="Luke Harper",
                 desc="The silent, unpredictable follower of Bray Wyatt. WWE.com lists the discus "
                      "clothesline as his signature move."),
            dict(mono="HB", era="2017&ndash;2019", name="Harper",
                 desc="One half of The Bludgeon Brothers with Rowan, SmackDown tag champions in 2018."),
            dict(mono="XO", era="AEW &middot; 2020", name="Mr. Brodie Lee",
                 desc="The Exalted One, revealed as the leader of The Dark Order on March 18, 2020."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Rochester, the indies, The Wyatt Family and The Dark Order.",
        rows=[
            dict(year="1979", title="Born in Rochester", desc="December 16, as Jonathan Huber."),
            dict(year="2003", title="Debut", desc="Roc City Wrestling, as Huberboy #2."),
            dict(year="2007", title="Chikara", desc="Debuts March 24, losing to Equinox."),
            dict(year="2008", title="Cage and ROH", desc="Loses Chikara&rsquo;s first cage match to Claudio Castagnoli on September 7. ROH debut October 25."),
            dict(year="2009", title="JAPW tag champion", desc="With Necro Butcher, August 1."),
            dict(year="2010", title="JAPW champion", desc="New Jersey State title over Charlie Haas, May 22; heavyweight title November 20. Dragon Gate debut in Tokyo, December 21."),
            dict(year="2012", title="WWE", desc="Last Chikara match March 25. FCW debut as Luke Harper May 18. NXT TV debut in The Wyatt Family, November 7."),
            dict(year="2013", title="NXT tag champion", desc="With Rowan, May 8 to July 17. Raw debut with the family July 8."),
            dict(year="2014", title="Intercontinental Champion", desc="Beats The Shield with the family on February 23. Wins the IC title November 17; loses it at TLC December 14."),
            dict(year="2015", title="WrestleMania 31", desc="In the Intercontinental ladder match won by Daniel Bryan."),
            dict(year="2016", title="Knee injury, then gold", desc="Knee injury March 21. SmackDown tag co-champion under the Freebird Rule from December 4."),
            dict(year="2017", title="The Bludgeon Brothers", desc="Beats Rowan at Backlash May 21, then reunites with him in October."),
            dict(year="2018", title="WrestleMania 34 champions", desc="Win the SmackDown tag titles April 8; lose them to The New Day August 21."),
            dict(year="2019", title="Release", desc="Request denied April 16. Last televised WWE match October 31. Release announced December 8."),
            dict(year="2020", title="AEW TNT Champion", desc="Debuts March 18; loses to Jon Moxley May 23; wins the TNT title August 22; loses it October 7."),
            dict(year="2020", title="Dies at 41", desc="December 26, in Jacksonville, Florida. AEW&rsquo;s Celebration of Life airs December 30."),
            dict(year="2026", title="Brodie Lee Jr.", desc="His son wins his first singles match at GCW&rsquo;s Spring Break X, per news reports."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The leader, the partner, and the men across the ring.",
        cards=[
            dict(name="Bray Wyatt",
                 desc="Led The Wyatt Family that brought Harper to Raw. Partners again in 2015 and "
                      "co-champions in 2016. Wyatt honored him at WrestleMania 37."),
            dict(name="Cody Rhodes",
                 desc="Lost the TNT title to Lee on August 22, 2020, and took it back in a dog collar "
                      "match on October 7. The Observer rated the rematch 4.5 stars."),
            dict(name="Dolph Ziggler",
                 desc="Harper took the Intercontinental title from him on Raw in November 2014. Ziggler "
                      "won it back in a ladder match at TLC 27 days later."),
            dict(name="The Usos",
                 desc="Beat Harper and Rowan for the tag titles twice in 2014. The Bludgeon Brothers "
                      "took the SmackDown belts from them at WrestleMania 34."),
            dict(name="The New Day",
                 desc="Lost to The Bludgeon Brothers at WrestleMania 34, then won the titles from them "
                      "on SmackDown on August 21, 2018. They wore tribute gear at the 2021 Royal Rumble."),
            dict(name="Jon Moxley",
                 desc="Beat Lee for the AEW World Championship at Double or Nothing on May 23, 2020, "
                      "Lee&rsquo;s first AEW match."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="Two films, six WWE games, an AEW game, and a tribute show.",
        rows=[
            dict(when="WWE 2K", title="WWE 2K15 to WWE 2K20", kind="Games",
                 desc="Playable as Luke Harper."),
            dict(when="2017", title="Damnation", kind="Screen",
                 desc="Played Pitchfork Perry."),
            dict(when="2018", title="Mohawk", kind="Film",
                 desc="Played Lachlan Allsopp."),
            dict(when="2020", title="Brodie Lee Celebration of Life", kind="Tribute",
                 desc="AEW Dynamite, December 30, 2020, with a ten-bell salute."),
            dict(when="2021", title="Shad Gaspard/Jon Huber Memorial Award", kind="Legacy",
                 desc="Wrestling Observer award, first presented by Dave Meltzer in March 2021."),
            dict(when="AEW", title="AEW Fight Forever", kind="Game",
                 desc="Mr. Brodie Lee as a legend character."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("5",   "Reigns in NXT, WWE &amp; AEW"),
            ("2",   "WrestleMania matches"),
            ("4.5", "Stars, last match"),
        ],
        rows=[
            dict(name="Champion in NXT, WWE and AEW",
                 sub="NXT Tag Team (2013), Intercontinental (2014), SmackDown Tag Team (2016, 2018), AEW TNT (2020)."),
            dict(name="Beat The Shield at Elimination Chamber",
                 sub="February 23, 2014, with Bray Wyatt and Erick Rowan."),
            dict(name="Won tag gold at WrestleMania 34",
                 sub="Triple threat over The Usos and The New Day, April 8, 2018."),
            dict(name="Challenged for the world title in his first AEW match",
                 sub="Double or Nothing, May 23, 2020, against Jon Moxley."),
            dict(name="Last match rated 4.5 stars",
                 sub="The dog collar match with Cody, October 7, 2020, per the Wrestling Observer as reported by ESPN."),
            dict(name="TNT Champion for life",
                 sub="AEW retired the belt design and gave the title to his son on December 30, 2020."),
        ],
        footnote=("Wikipedia lists more indie titles, from Rochester Pro Wrestling and other groups. Their "
                  "dates were not confirmed, so they are not printed as fact above."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Luke Harper profile", href="https://www.wwe.com/superstars/harper"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Brodie_Lee"),
        dict(k="Wikipedia", v="Luke Harper and Erick Rowan",
             href="https://en.wikipedia.org/wiki/Luke_Harper_and_Erick_Rowan"),
        dict(k="Wikipedia", v="Brodie Lee Celebration of Life",
             href="https://en.wikipedia.org/wiki/Brodie_Lee_Celebration_of_Life"),
        dict(k="ESPN", v="Death report, December 26, 2020",
             href="https://www.espn.com/wwe/story/_/id/30602723"),
        dict(k="WWE.com", v="WrestleMania 34 tag title result",
             href="https://wwe.com/shows/wrestlemania/wrestlemania-34/the-usos-the-new-day-the-bludgeon-brothers-results"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/brodie-lee.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Brodie Lee the same wrestler as Luke Harper?",
            a="Yes. Jonathan Huber wrestled as Luke Harper in WWE from 2012 to 2019 and as Mr. Brodie "
              "Lee in AEW in 2020. Brodie Lee was also his name on the independent circuit.",
            q_ld="Was Brodie Lee Luke Harper in WWE?",
            a_ld="Yes. Jonathan Huber wrestled as Luke Harper in WWE from 2012 to 2019 and as Mr. Brodie "
                 "Lee in AEW in 2020."),
        dict(
            q="When did Brodie Lee die?",
            a="December 26, 2020, at the Mayo Clinic in Jacksonville, Florida. He was 41. His wife, "
              "Amanda, said he died of a lung issue that was not related to COVID-19.",
            q_ld="When did Brodie Lee die?",
            a_ld="Brodie Lee (Jonathan Huber) died on December 26, 2020, in Jacksonville, Florida, at "
                 "the age of 41."),
        dict(
            q="What titles did Brodie Lee win?",
            a="The AEW TNT Championship, the Intercontinental Championship, the SmackDown Tag Team "
              "Championship twice and the NXT Tag Team Championship, plus three JAPW titles.",
            q_ld="What championships did Brodie Lee win?",
            a_ld="Brodie Lee won the AEW TNT Championship, the WWE Intercontinental Championship, the "
                 "SmackDown Tag Team Championship twice and the NXT Tag Team Championship."),
        dict(
            q="Who did Brodie Lee beat for the TNT title?",
            a="Cody, on Dynamite on August 22, 2020. Cody won it back in a dog collar match on October "
              "7, 2020, which was Lee&rsquo;s last match.",
            q_ld="Who did Brodie Lee beat for the AEW TNT Championship?",
            a_ld="Brodie Lee beat Cody Rhodes for the AEW TNT Championship on Dynamite on August 22, 2020."),
        dict(
            q="Was Luke Harper Intercontinental Champion?",
            a="Yes, once. He beat Dolph Ziggler on Raw on November 17, 2014, and lost to him in a ladder "
              "match at TLC on December 14, 2014, a 27-day reign.",
            q_ld="When was Luke Harper Intercontinental Champion?",
            a_ld="Luke Harper held the WWE Intercontinental Championship from November 17 to December "
                 "14, 2014, winning and losing it against Dolph Ziggler."),
        dict(
            q="Who were The Bludgeon Brothers?",
            a="Harper and Erick Rowan, repackaged in October 2017. They won the SmackDown Tag Team "
              "Championship at WrestleMania 34 and held it 135 days, until The New Day beat them on "
              "August 21, 2018.",
            q_ld="Who were The Bludgeon Brothers in WWE?",
            a_ld="The Bludgeon Brothers were Luke Harper and Erick Rowan. They held the SmackDown Tag "
                 "Team Championship from WrestleMania 34 on April 8, 2018 to August 21, 2018."),
        dict(
            q="Who was in The Wyatt Family?",
            a="Bray Wyatt, Luke Harper and Erick Rowan from 2012, later joined by Braun Strowman and "
              "Randy Orton. The group disbanded on May 9, 2017.",
            q_ld="Who were the members of The Wyatt Family?",
            a_ld="The Wyatt Family was Bray Wyatt, Luke Harper and Erick Rowan, later joined by Braun "
                 "Strowman and Randy Orton."),
        dict(
            q="What was Brodie Lee's role in AEW?",
            a="He debuted on March 18, 2020, revealed as The Exalted One, the leader of The Dark Order. "
              "He challenged Jon Moxley for the world title and won the TNT Championship.",
            q_ld="Who was The Exalted One in AEW?",
            a_ld="The Exalted One, leader of AEW's Dark Order, was revealed as Brodie Lee on Dynamite "
                 "on March 18, 2020."),
        dict(
            q="Why is Brodie Lee Jr. called TNT Champion for life?",
            a="At the Celebration of Life on December 30, 2020, AEW retired that TNT belt design and "
              "presented it to his son. Tony Khan called young Brodie TNT Champion for life.",
            q_ld="Why is Brodie Lee Jr. the TNT Champion for life?",
            a_ld="AEW presented the retired TNT Championship belt to Brodie Lee's son at the Brodie Lee "
                 "Celebration of Life on December 30, 2020, and Tony Khan named him TNT Champion for life."),
        dict(
            q="Where was Brodie Lee from?",
            a="Rochester, New York. He went to McQuaid Jesuit High School and started wrestling there "
              "in 2003.",
            q_ld="Where was Brodie Lee born?",
            a_ld="Brodie Lee was born Jonathan Huber in Rochester, New York, on December 16, 1979."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Jonathan Huber"),
        dict(label="Born", value="December 16, 1979", sub="Rochester, New York"),
        dict(label="Died", value="December 26, 2020", sub="Jacksonville, Florida &middot; age 41"),
        dict(label="Height", value="6&#8242;5&#8243;", sub="196 cm &middot; as billed"),
        dict(label="Weight", value="275 lb", sub="125 kg &middot; as billed"),
        dict(label="Trained by", value="Kirby Marcos &middot; Rik Matrix &middot; Tony Mamaluke"),
        dict(label="Debut", value="2003", sub="Roc City Wrestling, as Huberboy #2"),
        dict(label="Last match", value="October 7, 2020", sub="AEW Dynamite, vs Cody, dog collar"),
        dict(label="Signature", value="Discus clothesline", sub="per WWE.com"),
        dict(label="Factions", value="The Wyatt Family &middot; The Dark Order"),
        dict(label="Family", value="Wife Amanda &middot; sons Brodie and Nolan"),
        dict(label="Also known as", value="Luke Harper &middot; Mr. Brodie Lee &middot; The Exalted One"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1979-12-16",
    bornplace="Rochester, New York, United States",
    nationality="United States",
    height_cm=196,
    weight_kg=125,
    ld=dict(
        alternateName=["Luke Harper", "Mr. Brodie Lee", "Jonathan Huber", "Jon Huber",
                       "Harper", "The Exalted One", "Huberboy #2"],
        award=["AEW TNT Championship (1 reign, 2020)",
               "WWE Intercontinental Championship (1 reign, 2014)",
               "WWE SmackDown Tag Team Championship (2 reigns, 2016 and 2018)",
               "NXT Tag Team Championship (1 reign, with Erick Rowan, 2013)",
               "JAPW Heavyweight Championship (2010)",
               "Wrestling Observer Newsletter Best Gimmick (2013, The Wyatt Family)"],
        knowsAbout=["Professional wrestling", "WWE", "All Elite Wrestling"],
        description="Brodie Lee (Jonathan Huber) was an American professional wrestler from Rochester, "
                    "New York. He wrestled in WWE as Luke Harper of The Wyatt Family and The Bludgeon "
                    "Brothers, winning the Intercontinental, SmackDown Tag Team and NXT Tag Team "
                    "championships, and in AEW as Mr. Brodie Lee, leader of The Dark Order and TNT "
                    "Champion in 2020. He died on December 26, 2020, at 41.",
        deathDate="2020-12-26",
        sameAs=["https://en.wikipedia.org/wiki/Brodie_Lee",
                "https://www.wwe.com/superstars/harper"],
    ),
)
