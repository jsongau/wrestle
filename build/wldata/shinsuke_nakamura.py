# -*- coding: utf-8 -*-
"""Shinsuke Nakamura - dossier data.

Compiled November 9, 2026 from data/shinsuke-nakamura.md (every fact there carries
a URL). Sources opened for this build: Wikipedia, WWE.com profile and NXT title
history, Fightful, Wrestling Inc, Khel Now, Sacnilk, SI, Slam Wrestling, F4W, CBS
Sports, TJR Wrestling, Heavy, WWE.com event pages. The old page (~999 words) was
harvested and checked line by line; most of its title dates and four of its seven
match rows were wrong and are not carried over (list in the .md).

Deliberate omissions and choices:
  * No career win-loss total. The old page's 86-39 and its "method breakdown"
    had no source. record.total is the honest row count.
  * Slot 10 is "mma": the five MMA bouts (2002-2004) are sourced. NOTE: the
    generator's SEC_META heading for "mma" reads "MMA Record - UFC", written for
    Brock Lesnar. None of Nakamura's fights were in the UFC. slot10["h2"] carries
    the correct heading; the generator needs a one-line change to honor it (as
    sec_media already does). Reported to the caller rather than edited here.
  * No Signature section star ratings are invented. Two cards carry the
    Wrestling Observer ratings recorded in the site's own sourced data
    (data/aj-styles.md and the WK10 match page); the other cards use "&mdash;".
  * No pulse/live feed: no verified X post set was compiled.
  * DATA["art"] = "shinsuke-nakamura" (Mary draws it; placeholder until then).
"""

ROWS = [
    # ------------------------------------------------------------ NJPW
    dict(result="L", date="2002-08-29", promo="NJPW", landmark=True,
         event="NJPW", opponent="Tadao Yasuda",
         stip="Singles. His professional debut", title=""),
    dict(result="W", date="2003-12-09", promo="NJPW", landmark=True,
         event="NJPW", opponent="Hiroyoshi Tenzan",
         stip="Singles. Champion at 23 years 9 months, the youngest at the time",
         title="IWGP Heavyweight Championship"),
    dict(result="W", date="2004-01-04", promo="NJPW",
         event="Tokyo Dome", opponent="Yoshihiro Takayama",
         stip="Title unification. He leaves holding the IWGP and NWF belts",
         title="IWGP Heavyweight & NWF Heavyweight"),
    dict(result="W", date="2005-01-04", promo="NJPW",
         event="Tokyo Dome", opponent="Hiroshi Tanahashi",
         stip="Singles, against his own tag partner", title="IWGP U-30 Openweight"),
    dict(result="W", date="2008-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom II", opponent="Hiroshi Tanahashi",
         stip="Singles. Second IWGP Heavyweight title", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2008-02-17", promo="NJPW", landmark=True,
         event="NJPW", opponent="Kurt Angle",
         stip="Unification with the IGF version of the belt. He is its final holder",
         title="IWGP Heavyweight & IWGP 3rd Belt"),
    dict(result="L", date="2008-04-27", promo="NJPW",
         event="NJPW", opponent="Keiji Mutoh",
         stip="Singles. The second reign ends", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2009-09-27", promo="NJPW",
         event="NJPW", opponent="Togi Makabe",
         stip="Singles. Third IWGP Heavyweight title, as CHAOS leader",
         title="IWGP Heavyweight Championship"),
    dict(result="L", date="2010-05-03", promo="NJPW",
         event="Wrestling Dontaku 2010", opponent="Togi Makabe",
         stip="Singles. The third reign ends", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2011-08-14", promo="NJPW", landmark=True,
         event="G1 Climax 2011 final", opponent="Tetsuya Naito",
         stip="Tournament final. He wins the G1", title=""),
    dict(result="W", date="2012-07-22", promo="NJPW", landmark=True,
         event="NJPW", opponent="Hirooki Goto",
         stip="Singles. First of five IWGP Intercontinental reigns",
         title="IWGP Intercontinental Championship"),
    dict(result="W", date="2012-08-05", promo="NJPW",
         event="G1 Climax 2012", opponent="Kazuchika Okada",
         stip="Singles. The win that settled who led CHAOS", title=""),
    dict(result="L", date="2013-05-31", promo="NJPW",
         event="NJPW", opponent="La Sombra",
         stip="Singles. The 313-day first reign ends", title="IWGP Intercontinental Championship"),
    dict(result="W", date="2013-07-20", promo="NJPW",
         event="NJPW", opponent="La Sombra",
         stip="Singles. Second reign", title="IWGP Intercontinental Championship"),
    dict(result="L", date="2014-01-04", promo="NJPW",
         event="Wrestle Kingdom 8", opponent="Hiroshi Tanahashi",
         stip="Singles", title="IWGP Intercontinental Championship"),
    dict(result="W", date="2014-03-23", promo="NJPW",
         event="New Japan Cup 2014 final", opponent="Bad Luck Fale",
         stip="Tournament final. He wins the New Japan Cup", title=""),
    dict(result="W", date="2014-04-06", promo="NJPW",
         event="NJPW", opponent="Hiroshi Tanahashi",
         stip="Singles. Third reign", title="IWGP Intercontinental Championship"),
    dict(result="L", date="2014-06-21", promo="NJPW",
         event="NJPW", opponent="Bad Luck Fale",
         stip="Singles", title="IWGP Intercontinental Championship"),
    dict(result="W", date="2014-09-21", promo="NJPW",
         event="NJPW", opponent="Bad Luck Fale",
         stip="Singles. Fourth reign", title="IWGP Intercontinental Championship"),
    dict(result="W", date="2015-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom 9", opponent="Kota Ibushi",
         stip="Singles. Wrestling Observer Match of the Year, 2015",
         title="IWGP Intercontinental Championship"),
    dict(result="L", date="2015-05-03", promo="NJPW",
         event="NJPW", opponent="Hirooki Goto",
         stip="Singles", title="IWGP Intercontinental Championship"),
    dict(result="W", date="2015-09-27", promo="NJPW",
         event="NJPW", opponent="Hirooki Goto",
         stip="Singles. Fifth and final reign", title="IWGP Intercontinental Championship"),
    dict(result="W", date="2016-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom 10", opponent="AJ Styles",
         stip="Singles. His New Japan farewell. The WWE move is announced the same day",
         title="IWGP Intercontinental Championship"),
    # ------------------------------------------------------------ NXT
    dict(result="W", date="2016-04-01", promo="WWE", landmark=True,
         event="NXT TakeOver: Dallas", opponent="Sami Zayn",
         stip="Singles. His WWE debut", title=""),
    dict(result="W", date="2016-06-08", promo="WWE",
         event="NXT TakeOver: The End", opponent="Austin Aries",
         stip="Singles", title=""),
    dict(result="W", date="2016-08-20", promo="WWE", landmark=True,
         event="NXT TakeOver: Brooklyn II", opponent="Samoa Joe",
         stip="Singles. First NXT title", title="NXT Championship"),
    dict(result="L", date="2016-11-19", promo="WWE",
         event="NXT TakeOver: Toronto", opponent="Samoa Joe",
         stip="Singles. The 91-day reign ends", title="NXT Championship"),
    dict(result="W", date="2016-12-03", promo="WWE",
         event="NXT live event, Osaka", opponent="Samoa Joe",
         stip="Singles. Champion again, in Japan", title="NXT Championship"),
    dict(result="L", date="2017-01-28", promo="WWE",
         event="NXT TakeOver: San Antonio", opponent="Bobby Roode",
         stip="Singles. The 56-day second reign ends", title="NXT Championship"),
    dict(result="L", date="2017-04-01", promo="WWE",
         event="NXT TakeOver: Orlando", opponent="Bobby Roode",
         stip="Singles. His last NXT title shot", title="NXT Championship"),
    # ------------------------------------------------------------ WWE
    dict(result="W", date="2018-01-28", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The 30-man Royal Rumble field",
         stip="Entered No. 14, last eliminated Roman Reigns", title=""),
    dict(result="L", date="2018-04-08", promo="WWE", landmark=True,
         event="WrestleMania 34", opponent="AJ Styles",
         stip="Singles. The low blow and Kinshasa afterward turn him heel",
         title="WWE Championship"),
    dict(result="W", date="2018-07-15", promo="WWE", landmark=True,
         event="Extreme Rules", opponent="Jeff Hardy",
         stip="Singles. First US title", title="WWE United States Championship"),
    dict(result="W", date="2018-08-19", promo="WWE",
         event="SummerSlam", opponent="Jeff Hardy",
         stip="Singles. Retains", title="WWE United States Championship"),
    dict(result="W", date="2018-11-02", promo="WWE",
         event="Crown Jewel", opponent="Rusev",
         stip="Singles. Retains", title="WWE United States Championship"),
    dict(result="L", date="2018-12-25", promo="WWE",
         event="SmackDown", opponent="Rusev",
         stip="Singles. The 156-day reign ends", title="WWE United States Championship"),
    dict(result="W", date="2019-01-27", promo="WWE",
         event="Royal Rumble", opponent="Rusev",
         stip="Singles. Second US title", title="WWE United States Championship"),
    dict(result="L", date="2019-01-29", promo="WWE",
         event="SmackDown", opponent="R-Truth",
         stip="Singles. A two-day reign", title="WWE United States Championship"),
    dict(result="W", date="2019-07-14", promo="WWE", landmark=True,
         event="Extreme Rules pre-show", opponent="Finn Balor",
         stip="Singles. First WWE Intercontinental title",
         title="WWE Intercontinental Championship"),
    dict(result="L", date="2020-01-31", promo="WWE",
         event="SmackDown", opponent="Braun Strowman",
         stip="Singles. The 201-day reign ends", title="WWE Intercontinental Championship"),
    dict(result="W", date="2020-07-19", promo="WWE", type="tag", landmark=True,
         event="Extreme Rules: The Horror Show", opponent="Kofi Kingston & Big E",
         stip="Tables match, with Cesaro", title="SmackDown Tag Team Championship"),
    dict(result="L", date="2020-10-09", promo="WWE", type="tag",
         event="SmackDown", opponent="Kofi Kingston & Xavier Woods",
         stip="Tag, with Cesaro", title="SmackDown Tag Team Championship"),
    dict(result="W", date="2021-06-18", promo="WWE",
         event="SmackDown", opponent="Baron Corbin",
         stip="Battle for the Crown. He becomes King Nakamura", title=""),
    dict(result="W", date="2021-08-13", promo="WWE",
         event="SmackDown", opponent="Apollo Crews",
         stip="Singles. Second Intercontinental title",
         title="WWE Intercontinental Championship"),
    dict(result="W", date="2023-01-01", promo="NOAH", landmark=True,
         event="NOAH The New Year 2023, Nippon Budokan", opponent="The Great Muta",
         stip="Singles, during Muta's farewell run. Tokyo Sports Best Bout 2023", title=""),
    dict(result="L", date="2023-09-02", promo="WWE",
         event="Payback", opponent="Seth Rollins",
         stip="Singles", title="World Heavyweight Championship"),
    dict(result="L", date="2023-10-07", promo="WWE", landmark=True,
         event="Fastlane", opponent="Seth Rollins",
         stip="Last Man Standing, the main event", title="World Heavyweight Championship"),
    dict(result="L", date="2024-01-08", promo="WWE",
         event="Raw", opponent="Cody Rhodes",
         stip="Street fight", title=""),
    dict(result="L", date="2024-01-27", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 30-man Royal Rumble field",
         stip="Entered No. 6, eliminated by Cody Rhodes", title=""),
    dict(result="L", date="2024-02-05", promo="WWE",
         event="Raw", opponent="Cody Rhodes",
         stip="Bull Rope match. The feud ends", title=""),
    dict(result="W", date="2024-11-30", promo="WWE", landmark=True,
         event="Survivor Series: WarGames", opponent="LA Knight",
         stip="Singles. Third US title, in the samurai persona",
         title="WWE United States Championship"),
    dict(result="W", date="2025-01-01", promo="NOAH",
         event="NOAH The New Year 2025, Nippon Budokan", opponent="Ulka Sasaki",
         stip="Singles", title=""),
    dict(result="L", date="2025-03-07", promo="WWE",
         event="SmackDown", opponent="LA Knight",
         stip="Singles. The 97-day reign ends", title="WWE United States Championship"),
    dict(result="NC", date="2025-10-10", promo="WWE",
         event="SmackDown", opponent="Sami Zayn",
         stip="Singles. His return; both men attacked by the MFTs", title=""),
    dict(result="L", date="2026-01-24", promo="WWE", landmark=True,
         event="Saturday Night's Main Event XLIII", opponent="AJ Styles",
         stip="Singles. Their last match; Styles retired a week later", title=""),
    dict(result="W", date="2026-09-04", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="The Miz & Kit Wilson",
         stip="Tag, with Kyoki. Bakusai's first match", title=""),
    dict(result="NC", date="2026-10-23", promo="WWE", type="tag",
         event="SmackDown, Ontario, California", opponent="Tama Tonga & Talla Tonga",
         stip="Tag, with Kyoki. Thrown out after a brawl before the bell", title=""),
    dict(result="W", date="2026-11-06", promo="WWE",
         event="SmackDown, taped in Brooklyn", opponent="Tama Tonga",
         stip="Singles. Kinshasa for the pin; his most recent match", title=""),
]

MMA_ROWS = [
    dict(result="L", date="2002-12-31", event="Inoki Bom-Ba-Ye 2002", opponent="Daniel Gracie",
         method="Armbar, round 2", notes="MMA debut"),
    dict(result="W", date="2003-05-02", event="NJPW Ultimate Crush", opponent="Jan Nortje",
         method="Forearm choke, round 2", notes=""),
    dict(result="W", date="2003-09-13", event="Jungle Fight 1", opponent="Shane Eitner",
         method="Americana, round 1", notes="Brazil"),
    dict(result="NC", date="2003-12-31", event="K-1 PREMIUM 2003 Dynamite!!", opponent="Alexey Ignashov",
         method="No contest", notes="Original result overturned"),
    dict(result="W", date="2004-05-22", event="K-1 MMA ROMANEX", opponent="Alexey Ignashov",
         method="Forearm choke, round 2", notes="Last MMA fight"),
]

W = "https://en.wikipedia.org/wiki/Shinsuke_Nakamura"

DATA = dict(
    slug="shinsuke-nakamura",
    name="Shinsuke Nakamura",
    realname="Shinsuke Nakamura",
    epithet="The King of Strong Style",
    hook="Record & Titles",
    art="shinsuke-nakamura",

    meta_desc=("Shinsuke Nakamura: three IWGP Heavyweight titles, five IWGP Intercontinental reigns, "
               "two NXT Championships, the 2018 Royal Rumble, US and Intercontinental gold, and an MMA "
               "record from 2002 to 2004. Full record, titles and career, sourced."),
    og_desc=("The King of Strong Style: IWGP Heavyweight Champion at 23, five IWGP Intercontinental "
             "reigns, the Wrestle Kingdom 10 win over AJ Styles, two NXT titles and the 2018 Royal Rumble."),
    tw_desc="Nakamura: 3 IWGP Heavyweight titles, 2 NXT titles, the 2018 Rumble, and Bakusai in 2026.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2002",
    height_imp="6&#8242;2&#8243;",
    weight_lb="220",
    world_titles="3",
    vitals_tagline="The King of Strong Style",
    support_note="Merch &middot; Book &middot; Watch",
    x_url="https://x.com/ShinsukeN",
    ig_url="https://www.instagram.com/shinsukenakamura/",
    sp_items=[
        dict(ic="SN", title="Nakamura Merch", sub="Official gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="BK", title="King of Strong Style", sub="Autobiography · Viz Media English edition, 2018",
             tag="Read", href=W),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/shinsuke-nakamura"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Strong Style &middot; CHAOS &middot; the Kinshasa &middot; 2018 Royal Rumble winner",
    hero_tag="Kyotango, Kyoto, Japan &middot; billed from Kyoto &middot; "
             "<em>NJPW &middot; MMA &middot; NXT &middot; WWE &middot; 2002&ndash;present</em>",
    now_label="NOW",
    now_bold="SmackDown, half of Bakusai",
    now_tail=(" &middot; teaming with Kyoki against the MFTs; beat Tama Tonga on the November 6, "
              "2026 SmackDown"),
    hstats=[
        dict(value="3",    x=True,  label="IWGP Heavyweight Titles"),
        dict(value="5",    x=True,  label="IWGP Intercontinental Reigns"),
        dict(value="2",    x=True,  label="NXT Championships"),
        dict(value="2018", x=False, label="Royal Rumble Winner"),
    ],
    ghost_link="From the Inoki Dojo to the Royal Rumble",
    vlabel="Est. 2002 &middot; Inoki Dojo",
    mono="SN",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Shinsuke Nakamura</b> was the IWGP Heavyweight Champion at 23, eighteen months after his "
        "debut, and he has been one of wrestling's most watched performers ever since. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">23</span>'
        '<span class="pull-cap">his age winning the IWGP Heavyweight Championship on December 9, 2003</span></span>'
        "In New Japan he won the IWGP Heavyweight Championship three times, the IWGP Intercontinental "
        "title five times, the 2011 G1 Climax and the 2014 New Japan Cup. He led CHAOS from 2009, and "
        "the Wrestling Observer named him Wrestler of the Year in 2014 and inducted him into its Hall "
        "of Fame in 2015.",

        "He came to WWE in 2016 and won almost everything on offer. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2018</span>'
        '<span class="pull-cap">the year he won the Royal Rumble from No. 14</span></span>'
        "He beat Sami Zayn in his NXT debut, held the NXT Championship twice, won the 2018 Royal "
        "Rumble, and challenged AJ Styles for the WWE Championship at WrestleMania 34. Since then he "
        "has held the United States Championship three times, the Intercontinental Championship twice "
        "and the SmackDown Tag Team Championship with Cesaro. As of November 9, 2026 he is on "
        "SmackDown with a new partner, Kyoki, as the team Bakusai.",

        "One record needs updating. WWE.com still calls Nakamura the youngest IWGP Heavyweight "
        "Champion, and in 2003 he was: 23 years and 9 months old when he beat Hiroyoshi Tenzan. That "
        "record stood for more than twenty years. Callum Newman broke it at Sakura Genesis in April "
        "2026, winning the same title at 23 and a few months younger. Nakamura was the youngest for "
        "two decades. He is no longer the youngest.",

        "Before the WWE years there was a short MMA career. Nakamura fought five times from 2002 "
        "to 2004, on Inoki and K-1 cards and once in Brazil. He lost his debut to Daniel "
        "Gracie, then won three, with one no contest against Alexey Ignashov. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&ndash;1</span>'
        '<span class="pull-cap">his MMA record, with one no contest, 2002 to 2004</span></span>'
        "His last fight was a win over Ignashov in May 2004.",

        "His last night in New Japan was January 4, 2016. He beat AJ Styles at Wrestle Kingdom 10 "
        "and the WWE move was announced the same day. Seven years later he went back to Japan as a "
        "WWE star and beat The Great Muta on January 1, 2023 at Nippon Budokan, a match that won "
        "the Tokyo Sports Best Bout award. In 2023 he chased Seth Rollins for the World Heavyweight "
        "Championship and lost at Payback and in a Last Man Standing match at Fastlane. On January 24, "
        "2026 he lost to Styles one last time, a week before Styles retired.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NJPW", "WWE", "NOAH"],
        promo_labels={"NJPW": "NJPW", "WWE": "WWE / NXT", "NOAH": "NOAH"},
        stats=[
            ("3&times;", "IWGP Heavyweight"),
            ("5&times;", "IWGP Intercontinental"),
            ("2&times;", "NXT Championship"),
            ("3&times;", "US Championship"),
            ("2&times;", "Intercontinental"),
            ("2026",     "Most recent match"),
        ],
        lead=("Fifty-eight documented bouts from his 2002 debut to November 2026. This is a highlight "
              "set, not a career count, and no win&ndash;loss total is published because none was "
              "verified. NXT matches sit under WWE. The MMA fights have their own table below. Filter "
              "by promotion or match type, sort any column, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches people cite. Ratings are Wrestling Observer figures where the site's "
                    "sourced data records one; a dash means no verified rating."),
    signature=[
        dict(rating="4.75", event="Wrestle Kingdom 10 2016", opponent="AJ Styles",
             stip="IWGP Intercontinental title, his New Japan farewell",
             url="/matches/styles-vs-nakamura-wrestle-kingdom-10-2016/"),
        dict(rating="&mdash;", event="Wrestle Kingdom 9 2015", opponent="Kota Ibushi",
             stip="Wrestling Observer Match of the Year, 2015"),
        dict(rating="&mdash;", event="NXT TakeOver: Dallas 2016", opponent="Sami Zayn",
             stip="His WWE debut"),
        dict(rating="&mdash;", event="NOAH The New Year 2023", opponent="The Great Muta",
             stip="Tokyo Sports Best Bout, 2023"),
        dict(rating="3.75", event="WrestleMania 34 2018", opponent="AJ Styles",
             stip="WWE Championship, the heel turn"),
        dict(rating="&mdash;", event="Fastlane 2023", opponent="Seth Rollins",
             stip="World Heavyweight Championship, Last Man Standing"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "IWGP Heavyweight"),
            ("5&times;", "IWGP Intercontinental"),
            ("2&times;", "NXT"),
            ("6",        "WWE singles reigns"),
        ],
        lead=("Every reign below is dated from Wikipedia and WWE.com. NJPW belts first, then WWE. The "
              "IWGP Intercontinental and WWE Intercontinental titles are different belts."),
        rows=[
            dict(ic="I", name="IWGP Heavyweight Championship", count="3",
                 sub="2003, def. Hiroyoshi Tenzan on December 9 at 23, the youngest champion until 2026; "
                     "unified with the NWF belt January 4, 2004, vacated through injury &middot; 2008, "
                     "def. Hiroshi Tanahashi at Wrestle Kingdom II, lost to Keiji Mutoh April 27 "
                     "&middot; 2009, def. Togi Makabe September 27, lost to Makabe May 3, 2010"),
            dict(ic="IC", name="IWGP Intercontinental Championship", count="5",
                 sub="July 2012 to May 2013 (313 days, 8 defenses) &middot; July 2013 to January 4, 2014 "
                     "&middot; April to June 2014 &middot; September 2014 to May 2015 &middot; September "
                     "27, 2015 until he handed it back January 25, 2016. Five reigns was the record until "
                     "Tetsuya Naito tied it in 2020"),
            dict(ic="T", name="IWGP Tag Team Championship", count="1",
                 sub="With Hiroshi Tanahashi; lost to Cho-Ten"),
            dict(ic="U", name="IWGP U-30 Openweight Championship", count="1",
                 sub="January 4, 2005, def. Hiroshi Tanahashi"),
            dict(ic="3", name="IWGP 3rd Belt &amp; NWF Heavyweight", count="2",
                 sub="Final holder of both: the NWF belt unified January 4, 2004; the IGF 3rd Belt won "
                     "from Kurt Angle February 17, 2008 and unified"),
            dict(ic="N", name="NXT Championship", count="2",
                 sub="2016, def. Samoa Joe at TakeOver: Brooklyn II on August 20, lost to Joe at TakeOver: "
                     "Toronto (91 days) &middot; December 3, 2016, def. Joe in Osaka, lost to Bobby Roode "
                     "at TakeOver: San Antonio January 28, 2017 (56 days)"),
            dict(ic="US", name="WWE United States Championship", count="3",
                 sub="2018, def. Jeff Hardy at Extreme Rules July 15, lost to Rusev December 25 (156 days) "
                     "&middot; 2019, def. Rusev at the Royal Rumble, lost to R-Truth two days later "
                     "&middot; 2024, def. LA Knight at Survivor Series: WarGames November 30, lost to "
                     "Knight March 7, 2025 (97 days)"),
            dict(ic="IC", name="WWE Intercontinental Championship", count="2",
                 sub="2019, def. Finn Balor at Extreme Rules July 14, lost to Braun Strowman January 31, "
                     "2020 (201 days) &middot; 2021, def. Apollo Crews August 13, relinquished October 8"),
            dict(ic="ST", name="SmackDown Tag Team Championship", count="1",
                 sub="With Cesaro, July 19, 2020, tables match over Kofi Kingston and Big E; lost to "
                     "Kingston and Xavier Woods October 9, 2020"),
            dict(ic="RR", name="Royal Rumble &amp; tournaments", count="4",
                 sub="2011 G1 Climax &middot; 2014 New Japan Cup &middot; 2018 Royal Rumble, from No. 14 "
                     "&middot; 2021 Battle for the Crown"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="The stable he led, and the partners he won tag gold with or is chasing it with now.",
        cards=[
            dict(era="NJPW &middot; 2009&ndash;2016",
                 name="CHAOS",
                 members="Nakamura (founding leader), Kazuchika Okada, Tomohiro Ishii, Hirooki Goto and others",
                 desc="He turned heel in April 2009 and founded CHAOS as its leader. Beating Kazuchika "
                      "Okada on August 5, 2012 settled the question of who ran it. The group outlived "
                      "his departure and became Okada's stable."),
            dict(era="NJPW",
                 name="Nakamura &amp; Tanahashi",
                 members="Shinsuke Nakamura, Hiroshi Tanahashi",
                 desc="They held the IWGP Tag Team Championship together until Cho-Ten took it. They "
                      "also fought each other for the U-30, IWGP Heavyweight and IWGP Intercontinental belts."),
            dict(era="WWE &middot; 2020",
                 name="Nakamura &amp; Cesaro",
                 members="Shinsuke Nakamura, Cesaro",
                 desc="SmackDown Tag Team Champions from July 19 to October 9, 2020. They won the belts "
                      "in a tables match against Kofi Kingston and Big E and lost them to The New Day."),
            dict(era="WWE &middot; 2026&ndash;present",
                 name="Bakusai",
                 members="Shinsuke Nakamura, Kyoki",
                 desc="Kyoki, the former Hiromu Takahashi of New Japan, was revealed as Nakamura's "
                      "partner on the August 21, 2026 SmackDown. The team was named Bakusai a week "
                      "later, beat The Miz and Kit Wilson on September 4, and is feuding with the MFTs."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for 24 years. The presentation is what changed.",
        cards=[
            dict(mono="ID", era="NJPW &middot; 2002&ndash;2004", name="The Inoki Dojo prospect",
                 desc="Debuted August 29, 2002, fought MMA in Inoki's mixed-rules era, and was IWGP "
                      "Heavyweight Champion by December 2003."),
            dict(mono="CH", era="NJPW &middot; 2009&ndash;2016", name="CHAOS leader",
                 desc="The heel turn in 2009 brought out the loose-limbed, eccentric showman. The "
                      "Wrestling Observer named him Most Charismatic in 2014 and 2015."),
            dict(mono="KS", era="NXT &amp; WWE &middot; 2016&ndash;", name="The King of Strong Style",
                 desc="WWE's billing for him from the NXT debut onward, built on strikes, submissions "
                      "and the Kinshasa knee."),
            dict(mono="KN", era="SmackDown &middot; 2021", name="King Nakamura",
                 desc="Won the crown from Baron Corbin on June 18, 2021 and walked out as King Nakamura "
                      "with Rick Boogs playing guitar. He gave up the crown on October 8, 2021, before "
                      "that year's King of the Ring."),
            dict(mono="SA", era="SmackDown &middot; 2024&ndash;2025", name="The samurai",
                 desc="Returned November 15, 2024 attacking LA Knight, in a darker samurai persona with "
                      "poison mist, and took the US title from Knight two weeks later."),
            dict(mono="BK", era="SmackDown &middot; 2026&ndash;", name="Bakusai",
                 desc="Back to his old theme and a fan favorite since October 2025, now teaming with Kyoki."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Kyoto to the Tokyo Dome to the Royal Rumble.",
        rows=[
            dict(year="2002", title="Debut, and MMA",
                 desc="Debuts August 29 against Tadao Yasuda. Loses an MMA fight to Daniel Gracie on "
                      "December 31."),
            dict(year="2003", title="Youngest champion",
                 desc="Beats Hiroyoshi Tenzan on December 9 for the IWGP Heavyweight Championship at 23."),
            dict(year="2004", title="Unification, then injury",
                 desc="Beats Yoshihiro Takayama on January 4 to unify the IWGP and NWF belts, then vacates "
                      "through injury. Wins his last MMA fight on May 22."),
            dict(year="2008", title="Champion again, and Kurt Angle",
                 desc="Beats Hiroshi Tanahashi at Wrestle Kingdom II on January 4 and Kurt Angle on "
                      "February 17 to absorb the IGF belt."),
            dict(year="2009", title="CHAOS",
                 desc="Turns heel in April and founds CHAOS. Wins a third IWGP Heavyweight title on "
                      "September 27."),
            dict(year="2011", title="G1 Climax winner",
                 desc="Beats Tetsuya Naito in the final on August 14."),
            dict(year="2012", title="The IWGP Intercontinental era begins",
                 desc="Wins the IWGP Intercontinental title from Hirooki Goto on July 22. Beats Kazuchika "
                      "Okada on August 5."),
            dict(year="2014", title="Wrestler of the Year",
                 desc="Wins the New Japan Cup and two more IWGP Intercontinental reigns. The Wrestling "
                      "Observer names him Wrestler of the Year."),
            dict(year="2015", title="The Ibushi match",
                 desc="Beats Kota Ibushi at Wrestle Kingdom 9 on January 4, the Observer's Match of the "
                      "Year. Enters its Hall of Fame."),
            dict(year="2016", title="Goodbye Tokyo, hello Dallas",
                 desc="Beats AJ Styles at Wrestle Kingdom 10, leaves New Japan, beats Sami Zayn at "
                      "TakeOver: Dallas on April 1, and wins the NXT Championship twice."),
            dict(year="2017", title="SmackDown",
                 desc="Loses the NXT title to Bobby Roode in January and debuts on SmackDown on April 4."),
            dict(year="2018", title="The Rumble and WrestleMania",
                 desc="Wins the Royal Rumble on January 28, loses to Styles at WrestleMania 34 and turns "
                      "heel, then wins the US title from Jeff Hardy in July."),
            dict(year="2019", title="Intercontinental Champion",
                 desc="Wins the Intercontinental Championship from Finn Balor on July 14 and holds it "
                      "201 days."),
            dict(year="2020", title="Tag gold with Cesaro",
                 desc="SmackDown Tag Team Champions from July 19 to October 9."),
            dict(year="2021", title="King Nakamura",
                 desc="Wins the crown in June, a second Intercontinental title in August, and gives both up "
                      "on October 8."),
            dict(year="2023", title="Muta, then Rollins",
                 desc="Beats The Great Muta on January 1 in NOAH. Returns to WWE in April, turns on Seth "
                      "Rollins in July, and loses title matches at Payback and Fastlane."),
            dict(year="2024", title="The samurai and the US title",
                 desc="Loses to Cody Rhodes in January and February. Returns in November and beats LA Knight "
                      "for the US title on November 30."),
            dict(year="2025", title="Budokan, a break, a return",
                 desc="Beats Ulka Sasaki at Nippon Budokan on January 1, loses the US title on March 7, "
                      "steps away after June 13, and returns on October 10 with his old theme."),
            dict(year="2026", title="Styles one last time, then Bakusai",
                 desc="Loses to AJ Styles at Saturday Night's Main Event on January 24. Reveals Kyoki as his "
                      "partner in August. Beats Tama Tonga on the November 6 SmackDown."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The people he kept running into.",
        cards=[
            dict(name="AJ Styles", slug="aj-styles",
                 desc="Three chapters ten years apart. Nakamura won at Wrestle Kingdom 10 in 2016, Styles "
                      "kept the WWE Championship at WrestleMania 34 in 2018, and Styles won their final "
                      "match at Saturday Night's Main Event on January 24, 2026, a week before he retired."),
            dict(name="Hiroshi Tanahashi",
                 desc="Tag partner and main rival. They fought for the U-30 title in 2005, the IWGP "
                      "Heavyweight title in 2008 and the IWGP Intercontinental title in 2014. Nakamura said "
                      "he did everything he could to attend Tanahashi's retirement match on January 4, 2026."),
            dict(name="Samoa Joe", slug="samoa-joe",
                 desc="The NXT Championship changed hands between them three times in 2016: Brooklyn in "
                      "August, Toronto in November, Osaka in December."),
            dict(name="Sami Zayn", slug="sami-zayn",
                 desc="His WWE debut opponent at TakeOver: Dallas on April 1, 2016. Nakamura's October 10, "
                      "2025 return match against Zayn ended in a no contest."),
            dict(name="Seth Rollins", slug="seth-rollins",
                 desc="Nakamura attacked him in July 2023 and challenged him for the World Heavyweight "
                      "Championship at Payback and in a Last Man Standing match at Fastlane. Rollins won both."),
            dict(name="LA Knight", slug="la-knight",
                 desc="Nakamura took his US title at Survivor Series: WarGames in 2024. Knight took it back "
                      "on March 7, 2025, 97 days later."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Music",
        lead="A book, a long run in video games, and a theme a rapper sampled.",
        rows=[
            dict(when="2014", title="King of Strong Style: 1980&ndash;2014", kind="Book",
                 desc="His autobiography, published in Japan in 2014. Viz Media released the English "
                      "edition in 2018."),
            dict(when="2016&ndash;", title="The Rising Sun", kind="Music",
                 desc="His WWE entrance theme, by the WWE composers CFO$ with violinist Lee England Jr."),
            dict(when="2023", title="Nakamura, by Lil Uzi Vert", kind="Music",
                 desc="A track on the album Pink Tape that samples his WWE theme."),
            dict(when="2014", title="Happy, Japanese video", kind="Video",
                 desc="Appeared with Kazuchika Okada in a Japanese video for Pharrell Williams' song."),
            dict(when="2015", title="LOLLIPOP, Tempura Kidz", kind="Video",
                 desc="A music video appearance. The song was later used on the Sonic the Hedgehog 3 "
                      "soundtrack."),
            dict(when="2004&ndash;", title="King of Colosseum II to WWE 2K", kind="Game",
                 desc="Playable since King of Colosseum II in 2004, and a fixture of the WWE 2K series."),
            dict(when="2026", title="Talk show with Keiji Muto", kind="Event",
                 desc="A joint talk show with Keiji Muto was scheduled for October 19, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 10 mma
    slot10=dict(
        id="mma",
        h2="MMA Record &mdash; Japan &amp; Brazil",
        lead=("Five fights from 2002 to 2004, none in the UFC. Nakamura went 3&ndash;1 with one no contest. The December 31, 2003 "
              "Ignashov result was overturned to a no contest; he won the rematch in May 2004."),
        stats=[
            ("3", "Wins"),
            ("1", "Loss"),
            ("1", "No contest"),
        ],
        rows=MMA_ROWS,
    ),

    # ---------------------------------------------------------------- walk-out
    theme=dict(
        kicker="Entrance theme",
        since="NXT &middot; 2016",
        track="The Rising Sun",
        artist="CFO$ featuring Lee England Jr.",
        meta="WWE Music &middot; 2016",
        note=("The violin opening is the cue. CFO$ wrote it for his 2016 NXT arrival, with Lee England Jr. "
              "on violin. WWE swapped it out during later heel runs, brought it back in January 2021, and "
              "restored it again when he returned as a fan favorite on October 10, 2025. In 2023 Lil Uzi "
              "Vert sampled it on a track named Nakamura."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=The+Rising+Sun+CFO%24+Shinsuke+Nakamura"),
            dict(svc="Wrestling Roadshow", sub="Track credits",
                 href="https://www.thewrestlingroadshow.com/roadtrip-music-the-rising-sun-feat-lee-england-jr-by-cfo-shinsuke-nakamura/"),
            dict(svc="Wrestling Inc", sub="The 2021 return of the theme",
                 href="https://www.wrestlinginc.com/news/2021/01/shinsuke-nakamura-reacts-to-wwe-bringing-back-his-old-680112"),
        ],
        lineage=[
            dict(date="2016", title="The Rising Sun", who="CFO$ &middot; NXT debut"),
            dict(date="2021", title="The Rising Sun, restored", who="SmackDown"),
            dict(date="2025", title="The Rising Sun, restored again", who="SmackDown &middot; October 10",
                 now=True),
        ],
        foot=('Sources: <a href="https://www.thewrestlingroadshow.com/roadtrip-music-the-rising-sun-feat-lee-england-jr-by-cfo-shinsuke-nakamura/" '
              'target="_blank" rel="noopener">The Wrestling Roadshow</a>, '
              '<a href="https://www.wrestlinginc.com/1328182/wwe-star-shinsuke-nakamuras-theme-featured-new-song-rapper-lil-uzi-vert" '
              'target="_blank" rel="noopener">Wrestling Inc on the Lil Uzi Vert sample</a>, and Wikipedia for the 2025 return.'),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="X / Twitter", v="@ShinsukeN", href="https://x.com/ShinsukeN"),
        dict(k="Instagram", v="@shinsukenakamura", href="https://www.instagram.com/shinsukenakamura/"),
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/shinsuke-nakamura"),
        dict(k="Wikipedia", v="Full biography", href=W),
        dict(k="Fightful", v="Bakusai named, August 28, 2026",
             href="https://www.fightful.com/wrestling-news/bakusai-revealed-as-tag-team-name-for-shinsuke-nakamura-and-kyoki-on-8-28-wwe-smackdown/"),
        dict(k="Wrestling Inc", v="Bakusai's first win, September 4, 2026",
             href="https://www.wrestlinginc.com/2251637/wwe-smackdown-bakusai-shinsuke-nakamura-kyoki-win-debut-stare-down-mfts/"),
        dict(k="F4W", v="The Great Muta match, January 1, 2023",
             href="https://www.f4wonline.com/news/japan/wwes-shinsuke-nakamura-defeats-the-great-muta-at-noah-the-new-year-2023"),
        dict(k="SI", v="Callum Newman breaks the youngest-champion record, April 2026",
             href="https://www.si.com/fannation/wrestling/njpw/callum-newman-sets-record-by-winning-iwgp-heavyweight-championship-at-njpw-sakura-genesis"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/shinsuke-nakamura.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Shinsuke Nakamura still wrestling?",
            a="Yes. As of November 9, 2026 he is on <b>SmackDown</b> as half of the tag team <b>Bakusai</b> "
              "with Kyoki. His most recent match was a win over Tama Tonga on the November 6 SmackDown, "
              "taped in Brooklyn, with Kyoki keeping Talla Tonga away.",
            q_ld="Is Shinsuke Nakamura still wrestling in 2026?",
            a_ld="Yes. As of November 9, 2026 Shinsuke Nakamura wrestles on WWE SmackDown as half of the tag "
                 "team Bakusai with Kyoki. His most recent match was a win over Tama Tonga on the November 6, "
                 "2026 SmackDown."),
        dict(
            q="Who is Kyoki, Nakamura's tag partner?",
            a="Kyoki is the former <b>Hiromu Takahashi</b>, who spent 16 years in New Japan before leaving "
              "in February 2026. Nakamura revealed him as his partner on the August 21 SmackDown, the team "
              "was named Bakusai on August 28, and they beat The Miz and Kit Wilson in their first match on "
              "September 4.",
            q_ld="Who is Kyoki in WWE?",
            a_ld="Kyoki is the former Hiromu Takahashi, who left New Japan Pro-Wrestling in February 2026 after "
                 "16 years. He debuted in WWE as Shinsuke Nakamura's partner in August 2026, and the team was "
                 "named Bakusai on the August 28, 2026 SmackDown."),
        dict(
            q="Was Nakamura the youngest IWGP Heavyweight Champion?",
            a="He was, for more than twenty years. He won the title on December 9, 2003 at 23 years and 9 "
              "months. <b>Callum Newman</b> broke the record at Sakura Genesis in April 2026, so Nakamura is "
              "now the second youngest. WWE.com's profile still describes him as the youngest.",
            q_ld="Was Shinsuke Nakamura the youngest IWGP Heavyweight Champion?",
            a_ld="Shinsuke Nakamura became the youngest IWGP Heavyweight Champion on December 9, 2003, at 23 "
                 "years and 9 months. The record stood until Callum Newman won the title at Sakura Genesis in "
                 "April 2026."),
        dict(
            q="Did Shinsuke Nakamura fight in MMA?",
            a="Yes, five times between 2002 and 2004, none of them in the UFC. He lost his debut to Daniel "
              "Gracie at Inoki Bom-Ba-Ye 2002, then beat Jan Nortje, Shane Eitner and Alexey Ignashov. A "
              "first fight with Ignashov on December 31, 2003 was overturned to a no contest. His record is "
              "<b>3&ndash;1 with one no contest</b>.",
            q_ld="What is Shinsuke Nakamura's MMA record?",
            a_ld="Shinsuke Nakamura's MMA record is 3 wins, 1 loss and 1 no contest, from fights between 2002 "
                 "and 2004. He lost to Daniel Gracie and beat Jan Nortje, Shane Eitner and Alexey Ignashov."),
        dict(
            q="What titles has Nakamura won in WWE?",
            a="The <b>NXT Championship</b> twice (2016), the <b>United States Championship</b> three times "
              "(2018, 2019, 2024), the <b>Intercontinental Championship</b> twice (2019, 2021) and the "
              "SmackDown Tag Team Championship once, with Cesaro in 2020. He also won the 2018 Royal Rumble.",
            q_ld="What championships has Shinsuke Nakamura won in WWE?",
            a_ld="In WWE, Shinsuke Nakamura has won the NXT Championship twice, the United States Championship "
                 "three times, the Intercontinental Championship twice and the SmackDown Tag Team Championship "
                 "once with Cesaro. He won the 2018 men's Royal Rumble."),
        dict(
            q="What happened at Wrestle Kingdom 10?",
            a="On January 4, 2016 Nakamura beat AJ Styles at the Tokyo Dome to keep the IWGP Intercontinental "
              "title. It was his New Japan farewell: the WWE move was announced the same day, and he handed "
              "the belt back on January 25.",
            q_ld="Who won Shinsuke Nakamura vs AJ Styles at Wrestle Kingdom 10?",
            a_ld="Shinsuke Nakamura beat AJ Styles at Wrestle Kingdom 10 on January 4, 2016 to retain the IWGP "
                 "Intercontinental Championship. It was Nakamura's last major New Japan match before he joined WWE."),
        dict(
            q="Did Nakamura beat AJ Styles at WrestleMania 34?",
            a="No. Styles kept the WWE Championship on April 8, 2018. Nakamura hit him with a low blow and the "
              "Kinshasa afterward and turned heel, which set up their 2018 SmackDown feud.",
            q_ld="Who won AJ Styles vs Shinsuke Nakamura at WrestleMania 34?",
            a_ld="AJ Styles beat Shinsuke Nakamura at WrestleMania 34 on April 8, 2018 to retain the WWE "
                 "Championship. Nakamura attacked Styles after the match and turned heel."),
        dict(
            q="Did Nakamura really wrestle The Great Muta?",
            a="Yes. He beat The Great Muta, Keiji Muto's alter ego, on <b>January 1, 2023</b> at Pro Wrestling "
              "NOAH's The New Year show at Nippon Budokan, during Muto's farewell run. Tokyo Sports named it "
              "the Best Bout of 2023.",
            q_ld="Did Shinsuke Nakamura wrestle The Great Muta?",
            a_ld="Yes. Shinsuke Nakamura beat The Great Muta on January 1, 2023 at Pro Wrestling NOAH's The New "
                 "Year 2023 at Nippon Budokan. The match won the Tokyo Sports Best Bout award for 2023."),
        dict(
            q="What is the Kinshasa?",
            a="Nakamura's running knee strike. In New Japan it was called the <b>Bomaye</b>; WWE renamed it the "
              "<b>Kinshasa</b>.",
            q_ld="What is Shinsuke Nakamura's finishing move?",
            a_ld="Shinsuke Nakamura's finisher is a running knee strike called the Bomaye in New Japan and the "
                 "Kinshasa in WWE."),
        dict(
            q="What is Nakamura's entrance theme?",
            a="In WWE it is <b>The Rising Sun</b> by the WWE composers CFO$, featuring violinist Lee England "
              "Jr. He has walked out to other music at times: WWE brought the theme back in January 2021, and "
              "again on October 10, 2025 after the samurai run. Lil Uzi Vert sampled it on the 2023 track "
              "Nakamura.",
            q_ld="What is Shinsuke Nakamura's entrance theme?",
            a_ld="Shinsuke Nakamura's WWE entrance theme is The Rising Sun by CFO$. Lil Uzi Vert sampled it on "
                 "his 2023 track Nakamura."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Shinsuke Nakamura"),
        dict(label="Born", value="February 24, 1980", sub="Kyotango, Kyoto, Japan &middot; age 46"),
        dict(label="Billed from", value="Kyoto, Japan", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="188 cm"),
        dict(label="Weight", value="220 lb", sub="100 kg &middot; WWE.com; the old page said 229"),
        dict(label="Debut", value="August 29, 2002", sub="NJPW, a loss to Tadao Yasuda"),
        dict(label="WWE debut", value="April 1, 2016", sub="NXT TakeOver: Dallas, def. Sami Zayn"),
        dict(label="Trained by", value="Antonio Inoki &middot; Inoki Dojo",
             sub="also Kotetsu Yamamoto and Osamu Kido"),
        dict(label="College", value="Aoyama Gakuin University", sub="economics; collegiate wrestler"),
        dict(label="MMA", value="3&ndash;1, 1 NC", sub="2002&ndash;2004"),
        dict(label="Finisher", value="Kinshasa", sub="the Bomaye in New Japan"),
        dict(label="Last match", value="November 6, 2026", sub="W, SmackDown, def. Tama Tonga"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1980-02-24",
    bornplace="Kyotango, Kyoto, Japan",
    nationality="Japan",
    alumni="Aoyama Gakuin University",
    height_cm=188,
    weight_kg=100,
    ld=dict(
        alternateName=["The King of Strong Style", "King Nakamura", "中邑真輔"],
        award=["IWGP Heavyweight Championship (3 reigns, 2003-2010)",
               "IWGP Intercontinental Championship (5 reigns, 2012-2016)",
               "NXT Championship (2 reigns, 2016-2017)",
               "WWE United States Championship (3 reigns)",
               "WWE Intercontinental Championship (2 reigns)",
               "SmackDown Tag Team Championship (with Cesaro, 2020)",
               "Royal Rumble winner (2018)",
               "G1 Climax winner (2011)",
               "New Japan Cup winner (2014)",
               "Wrestling Observer Wrestler of the Year (2014)",
               "Wrestling Observer Newsletter Hall of Fame (2015)"],
        knowsAbout=["Professional wrestling", "Strong style", "New Japan Pro-Wrestling", "WWE",
                    "Mixed martial arts", "Brazilian jiu-jitsu"],
        description="Shinsuke Nakamura is a Japanese professional wrestler signed to WWE. A three-time IWGP "
                    "Heavyweight Champion and five-time IWGP Intercontinental Champion in New Japan, he won "
                    "the IWGP Heavyweight title at 23 in 2003. In WWE he won the NXT Championship twice, the "
                    "2018 Royal Rumble, the United States Championship three times and the Intercontinental "
                    "Championship twice. He fought MMA from 2002 to 2004 with a 3-1 record and one no contest. "
                    "As of November 2026 he teams with Kyoki as Bakusai on SmackDown.",
        sameAs=["https://x.com/ShinsukeN",
                "https://www.instagram.com/shinsukenakamura/",
                W,
                "https://www.wwe.com/superstars/shinsuke-nakamura"],
    ),
)
