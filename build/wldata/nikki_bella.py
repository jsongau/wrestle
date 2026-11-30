# -*- coding: utf-8 -*-
"""Nikki Bella - dossier data.

Compiled November 30, 2026 from data/nikki-bella.md, never from memory. New
page: there was no wrestlers/nikki-bella/ to harvest. Status is as searched on
November 30, 2026: active on SmackDown as a heel; most recent verified match a
WWE Women's Championship loss to Chelsea Green on October 30, 2026. No later
match was found, and none is invented.

Deliberate omissions:
  * No Signature section. No star rating for any Nikki Bella match was found
    in an opened source, and this page does not invent editorial grades.
  * No walk-out theme band. No entrance theme was verified.
  * No Instagram link. Only the shared @BellaTwins X account was verified.
  * No career win-loss total. record.total is the honest row count.
  * Her later marriage and divorce are left out as not career-relevant;
    John Cena gets one sourced sentence because the relationship ran on WWE
    TV and in the WrestleMania 33 match.
  * The retirement timeline in an August 2026 Bleacher Report headline was not
    read, so it is not printed.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    dict(result="W", date="2012-04-23", promo="WWE", landmark=True,
         event="Raw", opponent="Beth Phoenix",
         stip="Lumberjill match. Her first championship", title="WWE Divas Championship"),
    dict(result="L", date="2012-04-29", promo="WWE",
         event="Extreme Rules", opponent="Layla",
         stip="Singles. Twin Magic fails; the reign lasts 5 days by WWE's count",
         title="WWE Divas Championship"),
    dict(result="L", date="2014-09-21", promo="WWE",
         event="Night of Champions", opponent="AJ Lee & Paige",
         stip="Triple threat, won by AJ Lee", title="WWE Divas Championship"),
    dict(result="W", date="2014-11-23", promo="WWE", landmark=True,
         event="Survivor Series", opponent="AJ Lee",
         stip="Singles, with Brie's help. The 301-day reign begins",
         title="WWE Divas Championship"),
    dict(result="W", date="2014-12-16", promo="WWE",
         event="Super SmackDown", opponent="Naomi",
         stip="Singles. Retained", title="WWE Divas Championship"),
    dict(result="W", date="2015-02-22", promo="WWE",
         event="Fastlane", opponent="Paige",
         stip="Singles. Retained", title="WWE Divas Championship"),
    dict(result="L", date="2015-03-29", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 31", opponent="Paige & AJ Lee",
         stip="Tag, with Brie Bella", title=""),
    dict(result="W", date="2015-05-18", promo="WWE",
         event="Raw", opponent="Naomi",
         stip="Disqualification after Tamina interfered. Retained",
         title="WWE Divas Championship"),
    dict(result="L", date="2015-08-23", promo="WWE", type="tag",
         event="SummerSlam", opponent="Team PCB & Team B.A.D.",
         stip="Three-team elimination, as Team Bella with Brie and Alicia Fox", title=""),
    dict(result="L", date="2015-09-20", promo="WWE", landmark=True,
         event="Night of Champions", opponent="Charlotte Flair",
         stip="Singles. The 301-day reign ends", title="WWE Divas Championship"),
    dict(result="W", date="2017-04-02", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 33", opponent="The Miz & Maryse",
         stip="Mixed tag, with John Cena", title=""),
    dict(result="L", date="2018-01-28", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The first women's Royal Rumble field",
         stip="Eliminated Brie Bella minutes after Brie entered at No. 28", title=""),
    dict(result="W", date="2018-10-06", promo="WWE", type="tag",
         event="Super Show-Down", opponent="The Riott Squad",
         stip="Six-woman tag, with Brie Bella & Ronda Rousey", title=""),
    dict(result="L", date="2018-10-28", promo="WWE", landmark=True,
         event="Evolution", opponent="Ronda Rousey",
         stip="Singles. Main event of WWE's first all-women pay-per-view",
         title="Raw Women's Championship"),
    dict(result="L", date="2022-01-29", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2022 women's Rumble field",
         stip="Entered No. 24; eliminated by Brie Bella", title=""),
    dict(result="L", date="2025-07-13", promo="WWE", type="tag",
         event="Evolution", opponent="The Evolution battle royal field",
         stip="Battle royal. Finished fourth; eliminated by Nia Jax", title=""),
    dict(result="W", date="2025-07-14", promo="WWE",
         event="Raw", opponent="Chelsea Green",
         stip="Singles. Her first singles match since 2018", title=""),
    dict(result="L", date="2025-08-31", promo="WWE", landmark=True,
         event="Clash in Paris", opponent="Becky Lynch",
         stip="Singles", title="Women's Intercontinental Championship"),
    dict(result="L", date="2025-11-29", promo="WWE", landmark=True,
         event="Survivor Series: WarGames", opponent="Stephanie Vaquer",
         stip="Singles, after her heel turn on Vaquer on November 10",
         title="Women's World Championship"),
    dict(result="L", date="2026-01-31", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2026 women's Rumble field",
         stip="Eliminated Bayley; Brie returned in the same match", title=""),
    dict(result="NC", date="2026-03-20", promo="WWE", type="tag",
         event="SmackDown", opponent="Nia Jax & Lash Legend",
         stip="Tag, with Brie Bella. No contest after Charlotte Flair interfered",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2026-03-27", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Charlotte Flair & Alexa Bliss",
         stip="Tag, with Brie Bella. She tore, sprained and fractured her ankle and finished the match",
         title=""),
    dict(result="L", date="2026-08-01", promo="WWE", type="tag", landmark=True,
         event="SummerSlam Night 1", opponent="Fallon Henley, Jacy Jayne & Lainey Reid",
         stip="Six-woman tag, with Brie Bella & Paige. She attacked Paige afterward",
         title=""),
    dict(result="W", date="2026-09-11", promo="WWE",
         event="SmackDown", opponent="Paige",
         stip="Singles", title=""),
    dict(result="L", date="2026-10-16", promo="WWE",
         event="SmackDown", opponent="Paige",
         stip="Singles, in Sacramento. Paige pinned her with her feet on the ropes", title=""),
    dict(result="L", date="2026-10-30", promo="WWE", landmark=True,
         event="SmackDown", opponent="Chelsea Green",
         stip="Singles. Green won with a roll-up after The Judgment Day interfered",
         title="WWE Women's Championship"),
]

DATA = dict(
    slug="nikki-bella",
    name="Nikki Bella",
    realname="Stephanie Nicole Garcia-Colace",
    epithet="The longest-reigning Divas Champion",
    hook="Record & Titles",
    art="nikki-bella",

    meta_desc=("Nikki Bella: two-time Divas Champion with the title's longest reign (301 days), "
               "Evolution 2018 main eventer, Hall of Fame Class of 2020, and a 2025-26 comeback. "
               "Sourced record, titles, career timeline and status."),
    og_desc=("Nikki Bella held the Divas Championship for 301 days, main evented Evolution 2018, "
             "and came back in 2025 to chase singles gold again."),
    tw_desc="Nikki Bella: the longest Divas reign, the Hall of Fame, and a 2026 heel run on SmackDown.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2007",
    height_imp="5&#8242;6&#8243;",
    weight_lb="125",
    world_titles="2",
    vitals_tagline="Twin Magic",
    support_note="Merch &middot; Games &middot; Watch",
    x_url="https://x.com/BellaTwins",
    sp_items=[
        dict(ic="NB", title="Bella Twins Merch", sub="Official gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="2K", title="WWE 2K26", sub="Playable, in WWE games since 2009",
             tag="Play", href="https://wwe.2k.com/"),
        dict(ic="WWE", title="The Bella Twins", sub="WWE.com profile", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/the-bella-twins"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Two-time Divas Champion &middot; 301-day reign &middot; Hall of Fame 2020",
    hero_tag="San Diego, California &middot; <em>WWE &middot; 2007&ndash;2019 &middot; returns 2022, 2025&ndash;</em>",
    now_label="NOW",
    now_bold="SmackDown heel, chasing singles gold",
    now_tail=(" &middot; lost a WWE Women's Championship match to Chelsea Green on October 30, 2026; "
              "no later match found as of November 30, 2026"),
    hstats=[
        dict(value="2",    x=True,  label="Divas Titles"),
        dict(value="301",  x=False, label="Day Divas Reign"),
        dict(value="2020", x=False, label="Hall of Fame Class"),
        dict(value="1",    x=False, label="PWI Female 50 Rank, 2015"),
    ],
    ghost_link="From Twin Magic to the longest reign the Divas title ever had",
    vlabel="Est. 2007 &middot; San Diego, California",
    mono="NB",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Nikki Bella</b> is the Bella twin who held a title longest. Her second <b>Divas "
        "Championship</b> reign ran from Survivor Series on November 23, 2014 to Night of Champions "
        "on September 20, 2015, the longest in that title's history. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">301</span>'
        '<span class="pull-cap">days as Divas Champion, 2014&ndash;15, per Wikipedia; WWE&rsquo;s title history counts 300</span></span>'
        "She also main evented Evolution, WWE's first all-women pay-per-view, against Ronda Rousey "
        "in 2018. She entered the Hall of Fame with Brie as part of the Class of 2020, and came back "
        "full-time in 2025, at 41, to chase singles gold again.",

        "Two numbers need calibrating. Wikipedia and Guinness World Records give the reign as 301 "
        "days, passing AJ Lee's 295. WWE's own title history lists 300. Both counts make it the "
        "longest Divas reign; the gap is how the day she won is counted. Her first reign is the "
        "opposite story: she beat Beth Phoenix on April 23, 2012 and lost to Layla six days later, "
        "five days by WWE's count.",

        "She was born Stephanie Nicole Garcia-Colace in San Diego on November 21, 1983, sixteen "
        "minutes before Brie. The twins debuted in Florida Championship Wrestling in September "
        "2007, and Nikki was revealed on SmackDown in November 2008 as the other half of Twin Magic. "
        "WWE let the twins go in April 2012 and brought them back in 2013 for Total Divas. In August "
        "2014 she turned on Brie at SummerSlam, beat her at Hell in a Cell, and reunited with her as "
        "a heel before taking the title from AJ Lee with Brie's help. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">No.&nbsp;1</span>'
        '<span class="pull-cap">her ranking in the 2015 PWI Female 50</span></span>'
        "A neck injury in 2015 needed surgery. She returned at SummerSlam in August 2016.",

        "Her relationship with John Cena reached the ring in 2017. They beat The Miz and Maryse in a "
        "mixed tag at WrestleMania 33 on April 2, and Cena proposed afterward. The engagement ended "
        "on April 15, 2018. That October she teamed with Brie and Ronda Rousey at Super Show-Down, "
        "then lost to Rousey for the Raw Women's Championship in the Evolution main event. The "
        "twins retired in 2019, entered the Hall of Fame, and left WWE in March 2023 as The Garcia "
        "Twins.",

        "The comeback began at the 2025 Royal Rumble and went full-time on Raw on June 9, 2025. She "
        "beat Chelsea Green, lost to Becky Lynch for the Women's Intercontinental title at Clash in "
        "Paris, turned on Stephanie Vaquer in November and lost to her at Survivor Series. With Brie "
        "back in 2026, the Bellas chased the tag titles until Nikki tore, sprained and fractured her "
        "ankle on March 27 and missed WrestleMania 42. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">42</span>'
        '<span class="pull-cap">the WrestleMania she missed; Paige took her place and won the tag titles with Brie</span></span>'
        "At SummerSlam on August 1 she turned on Paige: &ldquo;Lesson learned, don&rsquo;t ever "
        "take my spot.&rdquo; She and Paige split two SmackDown singles matches that fall, and on "
        "October 30 she lost a WWE Women's Championship match to Chelsea Green. As of November 30, "
        "2026 no later match was found.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE"],
        promo_labels={"WWE": "WWE"},
        stats=[
            ("2&times;", "Divas titles"),
            ("301",      "Day reign"),
            ("2018",     "Evolution main event"),
            ("2020",     "Hall of Fame"),
            ("4",        "Title bouts here since 2025"),
            ("2026",     "Most recent match"),
        ],
        lead=("Twenty-six documented bouts from 2012 to 2026. This is a highlight subset, not a "
              "career count, and no career win&ndash;loss total is printed because none was verified. "
              "The 2014&ndash;15 rows trace the 301-day reign; the rows from July 2025 on are the "
              "comeback. Filter by match type, tap any column header to sort, and turn spoilers on to "
              "reveal results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "Divas title reigns"),
            ("301",      "Longest reign (days)"),
            ("5",        "Shortest reign (days)"),
            ("2020",     "Hall of Fame"),
        ],
        lead=("Two reigns with one title: the shortest and the longest of her career. Reign "
              "lengths are WWE's except the 301, which is Wikipedia's and Guinness's count; WWE "
              "lists 300."),
        rows=[
            dict(ic="D", name="WWE Divas Championship", count="2",
                 sub="2012, won from Beth Phoenix in a Lumberjill match on Raw, April 23; lost to "
                     "Layla at Extreme Rules on April 29 when Twin Magic failed, 5 days by WWE's "
                     "count &middot; 2014&ndash;15, won from AJ Lee at Survivor Series on November "
                     "23, 2014 with Brie's help; retained against Naomi, Paige and others; lost to "
                     "Charlotte Flair at Night of Champions on September 20, 2015. <b>301 days</b>, "
                     "the longest reign in the title's history (WWE counts 300)."),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Her career ran through her sister. These are the teams in the record.",
        cards=[
            dict(era="FCW &middot; WWE &middot; 2007&ndash;present",
                 name="The Bella Twins",
                 members="Nikki Bella, Brie Bella",
                 desc="Twin Magic from 2007, three Divas reigns between them, Hall of Fame Class of "
                      "2020, and a 2026 reunion that started at the Royal Rumble and turned on Paige "
                      "at SummerSlam."),
            dict(era="WWE &middot; 2015",
                 name="Team Bella",
                 members="Nikki Bella, Brie Bella, Alicia Fox",
                 desc="The heel trio formed in June 2015, while Nikki held the title. It lost the "
                      "three-team SummerSlam match to Team PCB and faded out by early 2016."),
            dict(era="WWE &middot; 2017",
                 name="John Cena &amp; Nikki Bella",
                 members="John Cena, Nikki Bella",
                 desc="A mixed-tag pairing built on their real relationship. They beat The Miz and "
                      "Maryse at WrestleMania 33 on April 2, 2017."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three names, and the family name used twice.",
        cards=[
            dict(mono="NC", era="FCW &middot; 2007&ndash;08", name="Nicole Bella",
                 desc="Her developmental name in Florida Championship Wrestling, where the twins "
                      "debuted in September 2007."),
            dict(mono="NB", era="WWE &middot; 2008&ndash;2023, 2025&ndash;", name="Nikki Bella",
                 desc="The name on both Divas reigns, on Total Divas and in the Hall of Fame. It came "
                      "back with the 2025 return."),
            dict(mono="NG", era="2023&ndash;2025", name="Nikki Garcia",
                 desc="After the WWE contracts expired in March 2023, the twins called themselves "
                      "The Garcia Twins, after their maiden name. Wikipedia lists Nikki Garcia among "
                      "her ring names."),
            dict(mono="HL", era="WWE &middot; 2025&ndash;26", name="The comeback heel",
                 desc="Two heel turns in one run: on Stephanie Vaquer in November 2025, and on Paige "
                      "at SummerSlam 2026 with a Rack Attack 2.0."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Two title reigns, two retirements from the spotlight, and two comebacks.",
        rows=[
            dict(year="2007", title="Signed with her twin",
                 desc="Developmental contracts in June; FCW debut as The Bella Twins in September."),
            dict(year="2008", title="Twin Magic",
                 desc="Revealed on SmackDown on November 7 as Brie's twin."),
            dict(year="2012", title="Divas Champion, briefly",
                 desc="Beats Beth Phoenix on April 23 and loses to Layla on April 29. WWE announces "
                      "the twins' departure on April 30."),
            dict(year="2013", title="Back for Total Divas",
                 desc="The twins return in March, and Total Divas premieres in July."),
            dict(year="2014", title="The turn and the title",
                 desc="Turns on Brie at SummerSlam, beats her at Hell in a Cell, and wins the Divas "
                      "title from AJ Lee at Survivor Series on November 23."),
            dict(year="2015", title="301 days",
                 desc="Loses to Paige and AJ Lee at WrestleMania 31, forms Team Bella, passes AJ "
                      "Lee's record in September and loses the title to Charlotte Flair on "
                      "September 20. A neck injury follows."),
            dict(year="2016", title="Back from neck surgery",
                 desc="Returns at SummerSlam on August 21."),
            dict(year="2017", title="WrestleMania 33",
                 desc="Wins the mixed tag with John Cena on April 2. Competes on Dancing with the "
                      "Stars that fall."),
            dict(year="2018", title="Evolution main event",
                 desc="Eliminates Brie in the first women's Royal Rumble, wins at Super Show-Down "
                      "with Brie and Ronda Rousey, then loses to Rousey for the Raw Women's title in "
                      "the Evolution main event on October 28."),
            dict(year="2020", title="Hall of Fame",
                 desc="Announced with Brie for the Class of 2020 on February 21."),
            dict(year="2022", title="Royal Rumble cameo",
                 desc="Enters at No. 24 on January 29 and is eliminated by Brie."),
            dict(year="2023", title="The Garcia Twins",
                 desc="The twins say on March 14 that their WWE contracts expired."),
            dict(year="2025", title="The comeback",
                 desc="Royal Rumble return, then full-time on Raw from June 9. Fourth in the Evolution "
                      "battle royal, a win over Chelsea Green, a loss to Becky Lynch at Clash in "
                      "Paris, a heel turn on Stephanie Vaquer and a Survivor Series loss to her."),
            dict(year="2026", title="Injury, a missed WrestleMania, a turn",
                 desc="Reunites with Brie at the Royal Rumble. Hurts her ankle on March 27 and misses "
                      "WrestleMania 42. Turns on Paige at SummerSlam on August 1, splits two singles "
                      "matches with her, and loses to Chelsea Green for the WWE Women's Championship "
                      "on October 30."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents who shaped the record.",
        cards=[
            dict(name="Brie Bella",
                 desc="Her twin and partner. Nikki turned on her at SummerSlam 2014 and beat her at "
                      "Hell in a Cell; they eliminated each other from the Royal Rumble in 2018 and "
                      "2022. Brie's 2014 help won Nikki the title, and Brie won tag gold in Nikki's "
                      "place in 2026."),
            dict(name="Paige", slug="paige",
                 desc="Nikki kept the title against her at Fastlane 2015 and lost to her and AJ Lee at "
                      "WrestleMania 31. In 2026 Paige took her WrestleMania spot; Nikki answered at "
                      "SummerSlam. They split singles matches on September 11 and October 16."),
            dict(name="AJ Lee",
                 desc="Lost to her at Night of Champions 2014, took the title from her at Survivor "
                      "Series that November, and passed her 295-day record in 2015."),
            dict(name="Charlotte Flair", slug="charlotte-flair",
                 desc="Ended the 301-day reign at Night of Champions on September 20, 2015. Nikki "
                      "and Brie beat Flair and Alexa Bliss on March 27, 2026."),
            dict(name="Ronda Rousey", slug="ronda-rousey",
                 desc="A partner at Super Show-Down, then the champion Nikki challenged in the "
                      "Evolution 2018 main event."),
            dict(name="Stephanie Vaquer",
                 desc="Nikki attacked her with the Women's World Championship on the November 10, "
                      "2025 Raw and lost to her at Survivor Series, then demanded a rematch."),
            dict(name="Chelsea Green", slug="chelsea-green",
                 desc="Nikki's first singles win of the comeback in July 2025. In October 2026 she "
                      "mocked Green from Paris, then lost to her for the WWE Women's Championship on "
                      "October 30."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Business",
        lead="Reality TV, competition shows and a business portfolio built with Brie.",
        rows=[
            dict(when="2013&ndash;19", title="Total Divas", kind="TV",
                 desc="Main cast for seasons 1 to 8, guest in season 9."),
            dict(when="2016&ndash;", title="Total Bellas", kind="TV",
                 desc="Premiered on E! on October 5, 2016."),
            dict(when="2017", title="Dancing with the Stars", kind="TV",
                 desc="Season 25 contestant; eliminated October 30, 2017."),
            dict(when="2022&ndash;24", title="Hosting and judging", kind="TV",
                 desc="Barmageddon host, America's Got Talent: Extreme judge (2022), Twin Love "
                      "co-host (2023), and a contestant on The Traitors."),
            dict(when="2019&ndash;", title="The Bellas Podcast", kind="Audio",
                 desc="Launched March 27, 2019 with Brie."),
            dict(when="2017&ndash;", title="Businesses", kind="Business",
                 desc="Belle Radici wine, Birdiebee, Nicole + Brizee and Bonita Bonita wine, with "
                      "Brie. Incomparable, their memoir, was a New York Times best seller."),
            dict(when="2009&ndash;", title="WWE video games", kind="Game",
                 desc="From SmackDown vs. Raw 2010 through WWE 2K26."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records, with the counting rules that make them true.",
        stats=[
            ("301", "Day Divas reign"),
            ("295", "AJ Lee's record she passed"),
            ("1",   "PWI Female 50 rank, 2015"),
        ],
        rows=[
            dict(name="The longest reign in Divas Championship history",
                 sub="November 23, 2014 to September 20, 2015. Wikipedia and Guinness World Records "
                     "count 301 days; WWE's title history lists 300. The title was retired in 2016, "
                     "so the record is closed."),
            dict(name="Main event of WWE's first all-women pay-per-view",
                 sub="Evolution, October 28, 2018, against Ronda Rousey for the Raw Women's "
                     "Championship. She lost."),
            dict(name="No. 1 in the 2015 PWI Female 50",
                 sub="The same year as the record reign. Rolling Stone named her Diva of the Year in "
                     "December 2015."),
            dict(name="WWE Hall of Fame, Class of 2020",
                 sub="Announced February 21, 2020 with Brie, as The Bella Twins."),
            dict(name="A world title match after a decade away from singles gold",
                 sub="Survivor Series: WarGames, November 29, 2025, against Stephanie Vaquer, at 42; "
                     "then a WWE Women's Championship match on October 30, 2026."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Height and "
                  "weight are as billed by Wikipedia: 5'6\" (168 cm) and 125 lb (57 kg)."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="X / Twitter", v="@BellaTwins", href="https://x.com/BellaTwins"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Nikki_Bella"),
        dict(k="Wikipedia", v="The Bella Twins", href="https://en.wikipedia.org/wiki/The_Bella_Twins"),
        dict(k="WWE.com", v="Divas Championship title history",
             href="https://www.wwe.com/titlehistory/divas-championship"),
        dict(k="Wrestling Inc", v="The ankle injury and WrestleMania 42",
             href="https://www.wrestlinginc.com/2159740/wwe-wrestlemania-42-nikki-bella-injury-details-change-plans/"),
        dict(k="Wrestling Inc", v="SummerSlam 2026: the turn on Paige",
             href="https://www.wrestlinginc.com/2228524/wwe-summerslam-2026-bella-twins-turn-paige-loss-fatal-influence/"),
        dict(k="Wrestling Inc", v="Chelsea Green vs. Nikki Bella, October 30, 2026",
             href="https://www.wrestlinginc.com/2303186/wwe-smackdown-chelsea-green-defeats-nikki-bella-womens-title/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/nikki-bella.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Nikki Bella still wrestling?",
            a="Yes. She is on SmackDown as a heel. Her most recent verified match was a WWE Women's "
              "Championship loss to Chelsea Green on <b>October 30, 2026</b>. No later match was "
              "found as of November 30, 2026. In April 2026 she said she likely has one more "
              "WrestleMania left.",
            q_ld="Is Nikki Bella still wrestling in 2026?",
            a_ld="Yes. Nikki Bella is an active WWE wrestler on SmackDown as of November 30, 2026. Her "
                 "most recent verified match was a loss to Chelsea Green for the WWE Women's "
                 "Championship on October 30, 2026."),
        dict(
            q="What is the longest Divas Championship reign?",
            a="Nikki Bella's second reign, from <b>November 23, 2014</b> to September 20, 2015. "
              "Wikipedia and Guinness World Records count 301 days; WWE's title history lists 300. "
              "Either way it passed AJ Lee's 295 days and is the longest in the title's history.",
            q_ld="What is the longest WWE Divas Championship reign?",
            a_ld="Nikki Bella holds the longest WWE Divas Championship reign, from November 23, 2014 to "
                 "September 20, 2015. Wikipedia and Guinness World Records count it as 301 days, while "
                 "WWE's title history lists 300 days."),
        dict(
            q="How many times was Nikki Bella Divas Champion?",
            a="Twice. The first reign lasted from April 23 to April 29, 2012, five days by WWE's "
              "count. The second lasted 301 days, from Survivor Series 2014 to Night of Champions "
              "2015, when Charlotte Flair beat her.",
            q_ld="How many times was Nikki Bella WWE Divas Champion?",
            a_ld="Nikki Bella was WWE Divas Champion twice: for five days in April 2012, and for 301 "
                 "days from November 23, 2014 to September 20, 2015."),
        dict(
            q="Why did Nikki Bella miss WrestleMania 42?",
            a="She tore, sprained and fractured her ankle in a tag match against Charlotte Flair and "
              "Alexa Bliss on the <b>March 27, 2026</b> SmackDown and was not medically cleared. "
              "Paige replaced her, and Paige and Brie won the Women's Tag Team Championship.",
            q_ld="Why did Nikki Bella miss WrestleMania 42?",
            a_ld="Nikki Bella injured her ankle in a tag team match on SmackDown on March 27, 2026 "
                 "and was not medically cleared for WrestleMania 42. Paige replaced her and won the "
                 "WWE Women's Tag Team Championship with Brie Bella."),
        dict(
            q="Why did Nikki Bella turn on Paige?",
            a="After the Bellas and Paige lost to Fatal Influence at SummerSlam on <b>August 1, "
              "2026</b>, Nikki attacked Paige's neck and hit a Rack Attack 2.0, telling her, "
              "&ldquo;Lesson learned, don&rsquo;t ever take my spot.&rdquo; The line points back to "
              "Paige replacing her at WrestleMania 42.",
            q_ld="Why did Nikki Bella turn on Paige?",
            a_ld="Nikki Bella turned on Paige after their SummerSlam loss on August 1, 2026, saying "
                 "Paige should never have taken her spot. Paige had replaced the injured Nikki at "
                 "WrestleMania 42 and won the tag titles with Brie Bella."),
        dict(
            q="Did Nikki Bella main event Evolution?",
            a="Yes. She challenged Ronda Rousey for the Raw Women's Championship in the main event of "
              "Evolution on <b>October 28, 2018</b>, WWE's first all-women pay-per-view. She lost.",
            q_ld="Did Nikki Bella main event WWE Evolution?",
            a_ld="Yes. Nikki Bella faced Ronda Rousey for the Raw Women's Championship in the main "
                 "event of WWE Evolution on October 28, 2018. Rousey retained."),
        dict(
            q="When were the Bella Twins inducted into the Hall of Fame?",
            a="WWE announced them for the <b>Class of 2020</b> on February 21, 2020. Wikipedia also "
              "gives 2021, the year the ceremony took place.",
            q_ld="When was Nikki Bella inducted into the WWE Hall of Fame?",
            a_ld="Nikki Bella and her sister Brie were named to the WWE Hall of Fame Class of 2020, as "
                 "The Bella Twins, on February 21, 2020. The ceremony took place in 2021."),
        dict(
            q="Were Nikki Bella and John Cena engaged?",
            a="Yes. They began dating in 2012, and Cena proposed after they won a mixed tag at "
              "WrestleMania 33 on April 2, 2017. The engagement was called off on April 15, 2018.",
            q_ld="Were Nikki Bella and John Cena engaged?",
            a_ld="Yes. John Cena proposed to Nikki Bella after their mixed tag team win at WrestleMania "
                 "33 on April 2, 2017. The engagement ended on April 15, 2018."),
        dict(
            q="What is Nikki Bella's real name?",
            a="Stephanie Nicole Garcia-Colace. She worked as Nicole Bella in FCW, and as Nikki Garcia "
              "after the twins left WWE in 2023 and called themselves The Garcia Twins.",
            q_ld="What is Nikki Bella's real name?",
            a_ld="Nikki Bella was born Stephanie Nicole Garcia-Colace. She has also used the names "
                 "Nicole Bella and Nikki Garcia."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Stephanie Nicole Garcia-Colace", sub="per Wikipedia"),
        dict(label="Born", value="November 21, 1983", sub="San Diego, California &middot; age 43"),
        dict(label="Billed from", value="San Diego, California"),
        dict(label="Height", value="5&#8242;6&#8243;", sub="168 cm &middot; billed, per Wikipedia"),
        dict(label="Weight", value="125 lb", sub="57 kg &middot; billed, per Wikipedia"),
        dict(label="Trained by", value="Tom Prichard &middot; Natalya",
             sub="and the WWE Performance Center"),
        dict(label="Debut", value="September 15, 2007", sub="FCW, as The Bella Twins"),
        dict(label="Last match", value="October 30, 2026",
             sub="L to Chelsea Green, SmackDown, WWE Women's Championship"),
        dict(label="Finisher", value="Rack Attack 2.0", sub="plus Twin Magic with Brie"),
        dict(label="Hall of Fame", value="Class of 2020", sub="with Brie, as The Bella Twins"),
        dict(label="Also known as", value="Nicole Bella &middot; Nikki Garcia"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1983-11-21",
    bornplace="San Diego, California, United States",
    nationality="United States",
    height_cm=168,
    weight_kg=57,
    ld=dict(
        alternateName=["Stephanie Nicole Garcia-Colace", "Nikki Garcia", "Nicole Bella"],
        award=["WWE Divas Championship (2 reigns, 2012 and 2014-2015)",
               "Longest WWE Divas Championship reign (301 days per Guinness World Records; WWE lists 300)",
               "WWE Hall of Fame (Class of 2020, as The Bella Twins)",
               "Pro Wrestling Illustrated Female 50, No. 1 (2015)",
               "Rolling Stone Diva of the Year (2015)",
               "Teen Choice Award, Choice Female Athlete (2016, with Brie Bella)"],
        knowsAbout=["Professional wrestling", "WWE", "Women's professional wrestling",
                    "Reality television"],
        description="Nikki Bella is an American professional wrestler and one half of The Bella "
                    "Twins. A two-time WWE Divas Champion, she holds the longest reign in that "
                    "title's history, from November 23, 2014 to September 20, 2015. She main evented "
                    "Evolution 2018 against Ronda Rousey and was named to the WWE Hall of Fame Class "
                    "of 2020 with her sister Brie. She returned to WWE full-time in 2025 and as of "
                    "November 30, 2026 wrestles on SmackDown.",
        sameAs=["https://x.com/BellaTwins",
                "https://en.wikipedia.org/wiki/Nikki_Bella"],
    ),
)
