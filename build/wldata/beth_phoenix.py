# -*- coding: utf-8 -*-
"""Beth Phoenix - dossier data.

Compiled November 9, 2026, from data/beth-phoenix.md (every fact there carries a
URL). New page; there was no old Wrestle Lore page to harvest. She is a Hall of
Famer whose last match was February 18, 2023. The "now" fields describe her
real standing as of November 9, 2026: out of WWE since August 2024, AEW
appearances as Beth Copeland on September 20, 2025 (All Out) and May 24, 2026
(Double or Nothing), no AEW match and no reported signing. No activity is
invented.

Deliberate omissions:
  * No career win-loss total. None verified (Cagematch is JS-gated).
  * No Signature section. No star rating for any of her matches was verified
    in an opened source, and this page will not grade matches itself.
  * No walk-out band. Her entrance theme's title and credits were not
    confirmed in an opened source.
  * The 2001 debut (no result in the source) and the Shimmer bouts (no date)
    are in prose, not in the record table.
  * The No Way Out 2012 row carries a month-only date; the day was not
    confirmed in an opened source.
"""

ROWS = [
    # ---- independents & OVW
    dict(result="W", date="2003", promo="IND",
         event="Far North Wrestling", opponent="Joey Knight & Kevin Grace",
         stip="Three-way, as the promotion's only woman", title="FNW Cruiserweight Championship"),
    dict(result="L", date="2003", promo="IND",
         event="WXW Women's Elite 8", opponent="April Hunter",
         stip="Tournament final", title=""),
    dict(result="W", date="2005", promo="IND",
         event="WXW Women's Elite 8", opponent="Nikki Roxx",
         stip="Tournament, first round", title=""),
    dict(result="L", date="2005", promo="IND",
         event="WXW Women's Elite 8", opponent="Alicia",
         stip="Tournament, second round", title=""),
    dict(result="W", date="2006-10-04", promo="IND",
         event="OVW", opponent="Serena",
         stip="Singles, her only OVW title reign", title="OVW Women's Championship"),
    # ---- WWE, first run
    dict(result="W", date="2006-06-05", promo="WWE", landmark=True,
         event="Raw", opponent="Victoria",
         stip="Singles. Her jaw was broken during the match and she finished it; a titanium plate and nine screws followed",
         title=""),
    dict(result="W", date="2007-10-07", promo="WWE", landmark=True,
         event="No Mercy, Rosemont", opponent="Candice Michelle",
         stip="Singles. Her first title, held 190 days", title="WWE Women's Championship"),
    dict(result="L", date="2008-04-14", promo="WWE",
         event="Raw, London", opponent="Mickie James",
         stip="Singles", title="WWE Women's Championship"),
    dict(result="W", date="2008-08-17", promo="WWE", type="tag", landmark=True,
         event="SummerSlam, Indianapolis", opponent="Mickie James & Kofi Kingston",
         stip="Winner Takes All intergender tag with Santino Marella. Her second title",
         title="WWE Women's Championship"),
    dict(result="L", date="2009-01-25", promo="WWE",
         event="Royal Rumble, Detroit", opponent="Melina",
         stip="Singles", title="WWE Women's Championship"),
    dict(result="L", date="2009-04-05", promo="WWE", type="tag",
         event="WrestleMania 25", opponent="25-Diva Miss WrestleMania battle royal",
         stip="Twelve eliminations, then last eliminated by Santino Marella dressed as Santina",
         title=""),
    dict(result="L", date="2010-01-31", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The men's Royal Rumble field",
         stip="Entry No. 6, the second woman ever in a men's Rumble. Eliminated The Great Khali; eliminated by CM Punk",
         title=""),
    dict(result="W", date="2010-04-25", promo="WWE", landmark=True,
         event="Extreme Rules, Baltimore", opponent="Michelle McCool",
         stip="Extreme Makeover match. Her third title", title="WWE Women's Championship"),
    dict(result="L", date="2010-05-11", promo="WWE", type="tag",
         event="SmackDown, Buffalo (aired May 14)", opponent="Layla & Michelle McCool",
         stip="Two-on-one handicap, five days after she tore her ACL", title="WWE Women's Championship"),
    dict(result="W", date="2010-12-19", promo="WWE", type="tag", landmark=True,
         event="TLC", opponent="LayCool (Layla & Michelle McCool)",
         stip="With Natalya. The first Divas tag team tables match", title=""),
    dict(result="W", date="2011-10-02", promo="WWE", landmark=True,
         event="Hell in a Cell", opponent="Kelly Kelly",
         stip="Singles, with Natalya in her corner", title="WWE Divas Championship"),
    dict(result="W", date="2011-10-14", promo="WWE",
         event="SmackDown", opponent="Kelly Kelly",
         stip="Singles, title retained", title="WWE Divas Championship"),
    dict(result="W", date="2011-10-23", promo="WWE",
         event="Vengeance", opponent="Eve Torres",
         stip="Singles, title retained", title="WWE Divas Championship"),
    dict(result="W", date="2011-11-20", promo="WWE",
         event="Survivor Series", opponent="Eve Torres",
         stip="Lumberjill match, title retained", title="WWE Divas Championship"),
    dict(result="W", date="2011-12-18", promo="WWE",
         event="TLC", opponent="Kelly Kelly",
         stip="Singles, title retained", title="WWE Divas Championship"),
    dict(result="W", date="2012-02-19", promo="WWE",
         event="Elimination Chamber", opponent="Tamina",
         stip="Singles, title retained", title="WWE Divas Championship"),
    dict(result="L", date="2012-04-23", promo="WWE",
         event="Raw", opponent="Nikki Bella",
         stip="Lumberjill match, after a storyline ankle injury", title="WWE Divas Championship"),
    dict(result="L", date="2012-05-20", promo="WWE",
         event="Over the Limit", opponent="Layla",
         stip="Singles, title challenge", title="WWE Divas Championship"),
    dict(result="L", date="2012-06", promo="WWE",
         event="No Way Out", opponent="Layla",
         stip="Singles, title challenge", title="WWE Divas Championship"),
    dict(result="W", date="2012-10-29", promo="WWE", landmark=True,
         event="Raw", opponent="AJ Lee",
         stip="Won after a restart ordered by Vickie Guerrero, who then fired her on screen. Her last match for six and a half years",
         title=""),
    # ---- the returns
    dict(result="L", date="2018-01-28", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble", opponent="The first women's Royal Rumble field",
         stip="Entry No. 24, eliminated by Natalya. The first person to compete in both the men's and women's Rumbles",
         title=""),
    dict(result="W", date="2019-04-01", promo="WWE", type="tag",
         event="Raw", opponent="Nia Jax, Tamina & The IIconics",
         stip="Eight-woman tag with Natalya, Bayley and Sasha Banks. She pinned Peyton Royce in her first match in nearly seven years",
         title=""),
    dict(result="L", date="2019-04-07", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 35", opponent="The IIconics, Bayley & Sasha Banks, Nia Jax & Tamina",
         stip="Fatal four-way with Natalya. Her Glam Slam hit Bayley just after Billie Kay's blind tag, and Kay stole the pin",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2020-01-26", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2020 women's Royal Rumble field",
         stip="Entry No. 19, more than 23 minutes, third place. Eliminated by Shayna Baszler, with a cut head from a Bianca Belair slap",
         title=""),
    dict(result="W", date="2022-01-29", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The Miz & Maryse",
         stip="Mixed tag with Edge", title=""),
    dict(result="W", date="2023-02-18", promo="WWE", type="tag", landmark=True,
         event="Elimination Chamber, Montreal", opponent="Rhea Ripley & Finn Bálor",
         stip="Mixed tag with Edge, despite Dominik Mysterio. Her most recent match", title=""),
]

DATA = dict(
    slug="beth-phoenix",
    name="Beth Phoenix",
    realname="Elizabeth Kocianski Copeland",
    epithet="The Glamazon",
    hook="Record, Titles & the Rumble",
    art="beth-phoenix",

    meta_desc=("Beth Phoenix, the Glamazon: three WWE Women's Championships, the Divas title, a men's "
               "Royal Rumble entry in 2010, the Divas of Doom, the 2017 Hall of Fame and the Edge "
               "years. Full record, titles, career and FAQ."),
    og_desc=("The Glamazon: the first girl on her high school's varsity wrestling team, three Women's "
             "titles, the Divas title, the second woman in a men's Rumble, Hall of Fame 2017, and "
             "the mixed tags with Edge."),
    tw_desc="Beth Phoenix: 3 Women's titles, the Divas title, a men's Rumble in 2010, Hall of Fame 2017.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2001",
    height_imp="5&#8242;7&#8243;",
    weight_lb="150",
    world_titles="4",
    vitals_tagline="The Glamazon",
    support_note="Merch &middot; Music &middot; Watch",
    x_url="https://x.com/TheBethPhoenix",
    sp_items=[
        dict(ic="BP", title="Beth Phoenix Merch", sub="Legends gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="SR", title="Stone Rose & Bone", sub="Her 2021 EP, WWE Music Group",
             tag="Listen", href="https://en.wikipedia.org/wiki/Beth_Phoenix"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/beth-phoenix"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Three-time Women's Champion &middot; Divas Champion &middot; men's Royal Rumble 2010 &middot; Hall of Fame 2017",
    hero_tag="Elmira, New York &middot; billed from Buffalo, New York &middot; "
             "<em>Indies &middot; OVW &middot; WWE &middot; AEW &middot; 2001&ndash;present</em>",
    now_label="NOW",
    now_bold="Hall of Famer, last match February 18, 2023",
    now_tail=(" &middot; out of WWE since August 2024; appeared in AEW as Beth Copeland in "
              "September 2025 and May 2026 at her husband&rsquo;s side; no match is booked"),
    hstats=[
        dict(value="3",    x=True,  label="Women's Titles"),
        dict(value="1",    x=True,  label="Divas Title"),
        dict(value="2017", x=False, label="Hall of Fame Class"),
        dict(value="1st",  x=False, label="In Both Rumbles"),
    ],
    ghost_link="From Elmira's first female varsity wrestler to the Hall of Fame",
    vlabel="Est. 2001 &middot; Elmira, New York",
    mono="BP",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Beth Phoenix</b> came to WWE as a real wrestler first. At Notre Dame High School in "
        "Elmira, New York, she was the first female varsity wrestler in the school's history, on a "
        "squad of boys. She later told WWE.com about the teammate who kept picking on her in "
        "practice until she beat him in front of the team. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">WWE Women&rsquo;s Championship reigns, 2007 to 2010, plus one Divas Championship in 2011&ndash;12</span></span>'
        "The record that followed: three WWE Women's Championship reigns between 2007 and 2010, "
        "the Divas Championship in 2011, a spot in the 2010 men's Royal Rumble, the Divas of Doom "
        "with Natalya, and the WWE Hall of Fame in 2017, inducted at 36.",

        "Two dates on this page need a note, because capsule bios blur them. Her Divas "
        "Championship reign ran from October 2, 2011 to April 23, 2012. Most sources skip the day "
        "count; the 204 days printed here is computed from those dates, not quoted from WWE. "
        "Second, her 2012 exit was not her last match. She left after beating AJ Lee on the "
        "October 29, 2012 Raw, came back in 2018 and 2019, and her most recent match is the "
        "February 18, 2023 Elimination Chamber mixed tag with Edge. Her AEW appearances in 2025 "
        "and 2026 were run-ins, not matches.",

        "She was born Elizabeth Kocianski on November 24, 1980, in Elmira, to Polish parents. "
        "In 1999 she won the Northeast freestyle women's title and the New York State Fair "
        "tournament, then trained in Buffalo with Ron Hutchison and the All Knighters while "
        "earning a degree at Canisius College. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">9</span>'
        '<span class="pull-cap">screws, with a titanium plate, to repair the jaw broken in her June 5, 2006 match with Victoria</span></span>'
        "She debuted in May 2001, worked GLORY, Far North Wrestling and WXW, and reached Ohio "
        "Valley Wrestling in 2004. Her Raw debut on May 8, 2006 lasted a month before Victoria "
        "broke her jaw in a match she finished and won. She went back to OVW, won its Women's "
        "title, and returned to Raw in 2007 as the Glamazon.",

        "The Glamazon was a power wrestler in a division built around models. She beat Candice "
        "Michelle for the Women's title at No Mercy 2007, won it back at SummerSlam 2008 "
        "alongside Santino Marella, took a third reign from Michelle McCool in 2010, and entered "
        "the men's Royal Rumble that January, where she eliminated The Great Khali. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2017</span>'
        '<span class="pull-cap">her Hall of Fame class, inducted by Natalya, the same year Edge went in</span></span>'
        "With Natalya as the Divas of Doom she beat LayCool in the first Divas tag team tables "
        "match and won the Divas title. She left in 2012, frustrated, she said later, with where "
        "the company had the women. She married Adam Copeland in 2016, called NXT from 2019 to "
        "2021, and teamed with Edge against The Judgment Day in 2023. As of November 9, 2026 she "
        "is a Hall of Famer out of WWE since August 2024, with two AEW appearances as Beth "
        "Copeland and no match booked.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWE", "IND"],
        promo_labels={"WWE": "WWE", "IND": "Indies & OVW"},
        stats=[
            ("3&times;", "Women's titles"),
            ("1&times;", "Divas title"),
            ("2010",     "Men's Rumble"),
            ("2018",     "Women's Rumble"),
            ("2017",     "Hall of Fame"),
            ("2023",     "Most recent match"),
        ],
        lead=("Thirty-one documented bouts across twenty years. This is a highlight set, not a "
              "career count, and no career win&ndash;loss total is published because none was "
              "verified. Indie rows from 2003 and 2005 carry a year only, and No Way Out 2012 "
              "carries a month only, because the sources give no exact day. Her AEW run-ins of "
              "2025 and 2026 are not matches and are not in the table. Filter by match type, tap "
              "any column header to sort, and turn spoilers on to reveal results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "Women's title reigns"),
            ("1&times;", "Divas title reign"),
            ("204",      "Divas reign days (computed)"),
            ("2017",     "Hall of Fame"),
        ],
        lead=("Three reigns with the original Women's Championship, one with the Divas "
              "Championship, and indie gold before WWE. Day counts for the Women's title are "
              "Wikipedia's figures, with WWE's recognized count in brackets."),
        rows=[
            dict(ic="W", name="WWE Women's Championship", count="3",
                 sub="2007&ndash;08, def. Candice Michelle at No Mercy on October 7, 190 days "
                     "(189), lost to Mickie James in London on April 14 &middot; 2008&ndash;09, won "
                     "at SummerSlam on August 17 in a Winner Takes All tag with Santino Marella over "
                     "Mickie James and Kofi Kingston, 161 days (160), lost to Melina at the "
                     "Royal Rumble on January 25 &middot; 2010, def. Michelle McCool in an Extreme "
                     "Makeover match at Extreme Rules on April 25, 16 days (18), lost to "
                     "Layla in a handicap match taped May 11 after tearing her ACL"),
            dict(ic="D", name="WWE Divas Championship", count="1",
                 sub="2011&ndash;12, def. Kelly Kelly at Hell in a Cell on October 2 with Natalya "
                     "in her corner &middot; retained against Kelly Kelly, Eve Torres twice and "
                     "Tamina &middot; lost to Nikki Bella in a Lumberjill match on the April 23, "
                     "2012 Raw, 204 days, computed from those dates"),
            dict(ic="O", name="OVW Women's Championship", count="1",
                 sub="2006, def. Serena on October 4 &middot; a one-night loss to Victoria "
                     "Crawford on October 20 is not recognized, so it counts as one reign "
                     "&middot; dropped November 1, 2006"),
            dict(ic="G", name="GLORY Championship", count="1",
                 sub="2002, the inaugural champion"),
            dict(ic="F", name="FNW Cruiserweight Championship", count="1",
                 sub="2003, over Joey Knight and Kevin Grace, as the only woman on the Far North "
                     "Wrestling roster"),
            dict(ic="H", name="Honors", count="&nbsp;",
                 sub="WWE Hall of Fame 2017 &middot; Slammy, Diva of the Year 2008 &middot; George "
                     "Tragos/Lou Thesz Hall of Fame 2019, its first woman &middot; Frank Gotch "
                     "Award 2015 &middot; Cauliflower Alley Club Women's Wrestling Award 2015 "
                     "&middot; PWI Female 50 No. 2 in 2008 and 2012"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="A comedy pairing, a power duo, and a marriage that became a tag team.",
        cards=[
            dict(era="WWE &middot; 2008&ndash;09",
                 name="Glamarella",
                 members="Beth Phoenix, Santino Marella",
                 desc="Began with a kiss in July 2008. The pairing won her second Women's title "
                      "at SummerSlam 2008 in a Winner Takes All tag that also took Kofi "
                      "Kingston's Intercontinental title. It ended in the joke of WrestleMania "
                      "25: Santino, dressed as Santina, eliminated her last from the Miss "
                      "WrestleMania battle royal."),
            dict(era="WWE &middot; 2010&ndash;12, 2019",
                 name="Divas of Doom",
                 members="Beth Phoenix, Natalya",
                 desc="Two trained grapplers in a division that mostly booked models. They beat "
                      "LayCool in the first Divas tag team tables match at TLC 2010, turned heel "
                      "together on August 1, 2011, and called the rest of the Divas \"perky "
                      "bimbos.\" Natalya was in her corner for the Divas title win. They reformed "
                      "for her 2019 return and the WrestleMania 35 tag title match."),
            dict(era="WWE 2020&ndash;23 &middot; AEW 2025&ndash;26",
                 name="Edge &amp; Beth",
                 members="Edge (Adam Copeland), Beth Phoenix",
                 desc="Husband and wife on screen. They beat The Miz and Maryse at the 2022 "
                      "Royal Rumble. Rhea Ripley put her through a con-chair-to at Extreme Rules "
                      "2022, and the couple beat Ripley and Finn B&aacute;lor at Elimination "
                      "Chamber 2023. In AEW she twice saved Copeland and Christian Cage from "
                      "FTR, the second time in the May 2026 I Quit match that won them the AEW "
                      "tag titles."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One surname change, one nickname, and a career built around the same body of "
             "work.",
        cards=[
            dict(mono="PH", era="Indies &middot; 2001&ndash;05", name="Phoenix",
                 desc="Trained by Ron Hutchison and the All Knighters, she wrestled as Phoenix "
                      "in Cleveland All Pro Wrestling and Apocalypse Wrestling, won the first "
                      "GLORY title, and beat men for the FNW Cruiserweight belt. Wikipedia also "
                      "lists Fabulous Firebird and Firebird Phoenix among her ring names."),
            dict(mono="OV", era="OVW &middot; 2004&ndash;07", name="The developmental valet",
                 desc="Debuted on OVW television in July 2004 as Chris Masters' girlfriend, then "
                      "managed Aaron \"The Idol\" Stevens. Signed a WWE developmental deal on "
                      "October 20, 2005, and won the OVW Women's title in October 2006 after the "
                      "jaw injury sent her back down."),
            dict(mono="GZ", era="WWE &middot; 2007&ndash;12", name="The Glamazon",
                 desc="The name she took in September 2007, and the version fans remember: a "
                      "power wrestler with the Glam Slam, three Women's titles, the Divas title, "
                      "and a men's Rumble elimination of The Great Khali. Fightful reported she "
                      "found the word while watching Sex and the City."),
            dict(mono="BC", era="2016&ndash;present", name="Beth Copeland",
                 desc="Her married name since October 30, 2016, and the name AEW used for her "
                      "run-ins in 2025 and 2026. In between she was the Hall of Famer of 2017, an "
                      "NXT commentator from 2019 to 2021, and Edge's on-screen partner."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From a high school mat in Elmira to the Hall of Fame, with a broken jaw early "
             "and a commentary desk late.",
        rows=[
            dict(year="1999", title="Amateur titles",
                 desc="The first female varsity wrestler at Notre Dame High School. Wins the "
                      "Northeast freestyle women's championship and the New York State Fair "
                      "tournament."),
            dict(year="2001", title="Pro debut",
                 desc="Debuts in May against Alexis Laree, after training in Buffalo with Ron "
                      "Hutchison and the All Knighters."),
            dict(year="2002&ndash;03", title="Indie gold",
                 desc="Inaugural GLORY champion in 2002. In 2003 she wins the FNW Cruiserweight "
                      "title and reaches the WXW Elite 8 final, losing to April Hunter."),
            dict(year="2004&ndash;05", title="OVW",
                 desc="WWE tryout in May 2004, OVW television from July, a developmental "
                      "contract on October 20, 2005. She also works the first Shimmer shows, "
                      "losing to Allison Danger and beating MsChif."),
            dict(year="2006", title="Debut, then a broken jaw",
                 desc="Debuts on Raw May 8 saving Trish Stratus from Mickie James. On June 5 "
                      "Victoria breaks her jaw; she finishes and wins the match. Back in OVW, she "
                      "wins its Women's title on October 4."),
            dict(year="2007", title="The Glamazon, and gold",
                 desc="Takes the Glamazon name in September and beats Candice Michelle for the "
                      "Women's Championship at No Mercy on October 7."),
            dict(year="2008", title="Glamarella",
                 desc="Loses the title to Mickie James in April, wins it back at SummerSlam with "
                      "Santino Marella, and is named Slammy Diva of the Year in December."),
            dict(year="2010", title="The men's Rumble",
                 desc="Enters the men's Royal Rumble at No. 6 on January 31 and eliminates The "
                      "Great Khali. Wins a third Women's title at Extreme Rules, tears her ACL, and "
                      "with Natalya wins the first Divas tag tables match at TLC."),
            dict(year="2011&ndash;12", title="Divas of Doom, Divas Champion",
                 desc="Forms the Divas of Doom on August 1, 2011 and wins the Divas title at Hell "
                      "in a Cell on October 2. Loses it to Nikki Bella on April 23, 2012, gives "
                      "notice in September, and beats AJ Lee on October 29 in her farewell."),
            dict(year="2017", title="Hall of Fame",
                 desc="Inducted by Natalya on March 31 in Orlando, at 36, in the same class as "
                      "Edge."),
            dict(year="2018&ndash;19", title="Both Rumbles, then a return",
                 desc="Enters the first women's Royal Rumble at No. 24, the first person in both "
                      "Rumbles. Returns to the ring on April 1, 2019, wrestles WrestleMania 35 "
                      "with Natalya, and joins the NXT commentary team on May 15."),
            dict(year="2020&ndash;23", title="With Edge",
                 desc="Finishes third in the 2020 women's Rumble. Wins mixed tags with Edge at the "
                      "2022 Royal Rumble and at Elimination Chamber on February 18, 2023, her most "
                      "recent match."),
            dict(year="2024&ndash;26", title="Beth Copeland",
                 desc="Confirms on August 15, 2024 that her WWE contract has ended. Appears in AEW "
                      "at All Out on September 20, 2025 and at Double or Nothing on May 24, 2026, "
                      "helping Copeland and Christian Cage. No AEW match or signing reported as "
                      "of November 9, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who she fought for the belts, and who came for her husband.",
        cards=[
            dict(name="Mickie James",
                 desc="Her Raw debut in May 2006 broke up a James attack on Trish Stratus. The "
                      "title rivalry came later: James took the Women's title from her in London "
                      "in April 2008, and she won it back at SummerSlam that August in a Winner "
                      "Takes All mixed tag."),
            dict(name="LayCool",
                 desc="Michelle McCool and Layla. She beat McCool for her third title at Extreme "
                      "Rules 2010, lost it to the pair in a handicap match after tearing her ACL, "
                      "and beat them with Natalya in the first Divas tag team tables match at "
                      "TLC 2010. Layla also beat her twice for the Divas title in 2012."),
            dict(name="Kelly Kelly",
                 desc="The face of the Divas division in 2011. The Divas of Doom turn began with "
                      "an attack on her. She took the Divas title from Kelly Kelly at Hell in a "
                      "Cell, then beat her again on SmackDown and at TLC."),
            dict(name="Rhea Ripley", slug="rhea-ripley",
                 desc="The Judgment Day feud. Ripley attacked her during the August 2022 assault "
                      "on Edge and hit her with a con-chair-to at Extreme Rules. She answered with "
                      "spears in early 2023, and with Edge beat Ripley and Finn B&aacute;lor at "
                      "Elimination Chamber, her most recent match."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Commentary",
        lead="A headset, a microphone and an EP.",
        rows=[
            dict(when="2019&ndash;21", title="NXT commentary", kind="TV",
                 desc="Joined the NXT broadcast team full-time on May 15, 2019, called her first "
                      "TakeOver (XXV) on June 1, 2019, and stayed through December 2021."),
            dict(when="2018", title="Mixed Match Challenge", kind="TV",
                 desc="Part-time color commentator for the first season, January 16 to April 3, "
                      "2018."),
            dict(when="2021", title="Stone Rose &amp; Bone", kind="Music",
                 desc="Her debut EP, announced November 9 and released November 12, 2021, by WWE "
                      "Music Group."),
            dict(when="2008&ndash;", title="Video games", kind="Game",
                 desc="Twelve WWE games, starting with SmackDown vs. Raw 2009."),
            dict(when="2009", title="FLEX magazine", kind="Print",
                 desc="Featured in the February 2009 issue with Candice Michelle and Layla."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The firsts are attached to Rumbles, a mat room and a Hall of Fame.",
        stats=[
            ("2nd", "Woman in a men's Rumble"),
            ("1st", "To compete in both Rumbles"),
            ("36",  "Age at Hall of Fame induction"),
        ],
        rows=[
            dict(name="First female varsity wrestler at Notre Dame High School, Elmira",
                 sub="On a squad of boys. WWE.com and the National Wrestling Hall of Fame both "
                     "record it."),
            dict(name="The second woman to enter a men's Royal Rumble",
                 sub="January 31, 2010, entry No. 6, after Chyna. She eliminated The Great Khali "
                     "before CM Punk eliminated her."),
            dict(name="The first person to compete in both the men's and women's Rumbles",
                 sub="She entered the first women's Royal Rumble on January 28, 2018, at No. 24."),
            dict(name="Half of the first Divas tag team tables match",
                 sub="December 19, 2010, at TLC, with Natalya over LayCool."),
            dict(name="Three WWE Women's Championship reigns and one Divas Championship",
                 sub="Won from Candice Michelle, at SummerSlam 2008, from Michelle McCool, and "
                     "from Kelly Kelly."),
            dict(name="WWE Hall of Fame, Class of 2017",
                 sub="Inducted by Natalya at 36, which Wikipedia lists as the youngest inductee and "
                     "the quickest woman inducted after retirement. Edge went in the same year."),
            dict(name="First woman in the George Tragos/Lou Thesz Hall of Fame",
                 sub="Inducted in 2019, per the National Wrestling Hall of Fame. She received its "
                     "Frank Gotch Award for charity work in 2015."),
        ],
        footnote=("No career win-loss total appears anywhere on this page; none was verified. The "
                  "204-day Divas reign is computed from the start and end dates, not quoted from "
                  "WWE. The Hall of Fame age records are Wikipedia's claims and are printed as "
                  "attributed."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="X / Twitter", v="@TheBethPhoenix", href="https://x.com/TheBethPhoenix"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Beth_Phoenix"),
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/beth-phoenix"),
        dict(k="WWE.com", v="The Glamazon's high school story, 2007",
             href="https://www.wwe.com/shows/raw/archive/09242007/articles/glamazonevolution"),
        dict(k="National Wrestling HOF", v="Tragos/Thesz inductee, 2019",
             href="https://nwhof.org/hall_of_fame/bio/12620"),
        dict(k="Fightful", v="Confirms WWE exit, August 2024",
             href="https://www.fightful.com/wrestling/beth-phoenix-confirms-she-no-longer-under-contract-wwe-i-love-wwe-i-always-will"),
        dict(k="POST Wrestling", v="AEW Double or Nothing, May 2026",
             href="https://www.postwrestling.com/?p=135458"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/beth-phoenix.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Beth Phoenix still wrestling?",
            a="Her most recent match is the <b>February 18, 2023</b> Elimination Chamber mixed tag "
              "with Edge. She confirmed on August 15, 2024 that her WWE contract had ended. In AEW, "
              "as Beth Copeland, she ran in at All Out on September 20, 2025 and at Double or "
              "Nothing on May 24, 2026, but has not wrestled a match there. As of November 9, 2026 "
              "no match is booked and no AEW signing has been reported.",
            q_ld="Is Beth Phoenix still wrestling?",
            a_ld="Beth Phoenix's most recent match was a mixed tag with Edge at WWE Elimination "
                 "Chamber on February 18, 2023. She left WWE in August 2024. As Beth Copeland she "
                 "made AEW appearances on September 20, 2025 and May 24, 2026 without wrestling a "
                 "match. As of November 9, 2026 no match is booked."),
        dict(
            q="Was Beth Phoenix an amateur wrestler?",
            a="Yes. She was the <b>first female varsity wrestler</b> at Notre Dame High School in "
              "Elmira, New York, on a team of boys. In 1999 she won the Northeast freestyle "
              "women's championship and the New York State Fair tournament, and she was a member "
              "of USA Wrestling.",
            q_ld="Was Beth Phoenix an amateur wrestler?",
            a_ld="Yes. Beth Phoenix was the first female varsity wrestler at Notre Dame High School "
                 "in Elmira, New York. In 1999 she won the Northeast freestyle women's championship "
                 "and the New York State Fair tournament."),
        dict(
            q="How many championships did Beth Phoenix win in WWE?",
            a="Four: <b>three WWE Women's Championship reigns</b> (from Candice Michelle at No "
              "Mercy 2007, at SummerSlam 2008, and from Michelle McCool at Extreme Rules 2010) and "
              "<b>one Divas Championship</b> (from Kelly Kelly at Hell in a Cell 2011). Before WWE "
              "she held the OVW Women's, GLORY and FNW Cruiserweight titles.",
            q_ld="How many championships did Beth Phoenix win in WWE?",
            a_ld="Beth Phoenix won four championships in WWE: three WWE Women's Championship reigns "
                 "(2007, 2008 and 2010) and one WWE Divas Championship reign (2011 to 2012)."),
        dict(
            q="Did Beth Phoenix wrestle in a men's Royal Rumble?",
            a="Yes. On <b>January 31, 2010</b> she entered the men's Royal Rumble at No. 6, the "
              "second woman ever to do so after Chyna. She eliminated The Great Khali, and CM Punk "
              "eliminated her. In 2018 she entered the first women's Royal Rumble, making her the "
              "first person to compete in both.",
            q_ld="Did Beth Phoenix wrestle in a men's Royal Rumble?",
            a_ld="Yes. Beth Phoenix entered the men's Royal Rumble on January 31, 2010 at No. 6, the "
                 "second woman to do so after Chyna. She eliminated The Great Khali and was "
                 "eliminated by CM Punk. In 2018 she became the first person to compete in both "
                 "the men's and women's Royal Rumble matches."),
        dict(
            q="How did Beth Phoenix break her jaw?",
            a="In her match with Victoria on the <b>June 5, 2006</b> Raw, a month after her main "
              "roster debut. She finished the match and won it. Repairs took surgery, a titanium "
              "plate and nine screws, and she went back to OVW for about two months before "
              "returning there on August 16.",
            q_ld="How did Beth Phoenix break her jaw?",
            a_ld="Beth Phoenix fractured her jaw in a match against Victoria on Raw on June 5, 2006. "
                 "She finished and won the match. The repair needed surgery, a titanium plate and "
                 "nine screws, and she returned to Ohio Valley Wrestling about two months later."),
        dict(
            q="Who were the Divas of Doom?",
            a="Beth Phoenix and <b>Natalya</b>. They beat LayCool in the first Divas tag team "
              "tables match at TLC on December 19, 2010, turned heel together on August 1, 2011, "
              "and Natalya was in her corner when she won the Divas title. They reformed in 2019 "
              "for her return and the WrestleMania 35 tag title match.",
            q_ld="Who were the Divas of Doom?",
            a_ld="The Divas of Doom were Beth Phoenix and Natalya. They beat LayCool in the first "
                 "Divas tag team tables match at TLC 2010, formed as a heel team on August 1, 2011, "
                 "and reunited in 2019 for the WrestleMania 35 Women's Tag Team Championship match."),
        dict(
            q="Why did Beth Phoenix leave WWE in 2012?",
            a="She gave notice in September 2012 and wrestled her farewell on the <b>October 29, "
              "2012</b> Raw, beating AJ Lee. In a September 2019 interview she said she had been "
              "\"really frustrated with where the women were at from a company standpoint.\"",
            q_ld="Why did Beth Phoenix leave WWE in 2012?",
            a_ld="Beth Phoenix gave notice to WWE in September 2012 and wrestled her farewell match "
                 "on Raw on October 29, 2012. In 2019 she said she had been frustrated with where "
                 "the company had the women's division at the time."),
        dict(
            q="Is Beth Phoenix married to Edge?",
            a="Yes. She married <b>Adam Copeland</b> (Edge) on October 30, 2016, and they have two "
              "daughters, born in December 2013 and May 2016. Both were inducted into the WWE Hall "
              "of Fame in 2017. On screen they teamed in mixed tags in 2022 and 2023, and in AEW "
              "she has backed him and Christian Cage against FTR.",
            q_ld="Is Beth Phoenix married to Edge?",
            a_ld="Yes. Beth Phoenix married Adam Copeland, known as Edge, on October 30, 2016. They "
                 "have two daughters. Both were inducted into the WWE Hall of Fame in 2017."),
        dict(
            q="When was Beth Phoenix inducted into the Hall of Fame?",
            a="With the <b>Class of 2017</b>, announced February 27 and inducted by Natalya on "
              "March 31, 2017, in Orlando. She was 36. In 2019 she also became the first woman in "
              "the George Tragos/Lou Thesz Professional Wrestling Hall of Fame.",
            q_ld="When was Beth Phoenix inducted into the WWE Hall of Fame?",
            a_ld="Beth Phoenix was inducted into the WWE Hall of Fame on March 31, 2017, in Orlando, "
                 "by Natalya, at age 36. In 2019 she became the first woman inducted into the George "
                 "Tragos/Lou Thesz Professional Wrestling Hall of Fame."),
        dict(
            q="Did Beth Phoenix work as a commentator?",
            a="Yes. She called the first season of Mixed Match Challenge in 2018, then joined the "
              "<b>NXT</b> commentary team full-time on May 15, 2019. Her first TakeOver was XXV on "
              "June 1, 2019, and she stayed on the desk through December 2021.",
            q_ld="Did Beth Phoenix work as a commentator?",
            a_ld="Yes. Beth Phoenix was a color commentator for WWE Mixed Match Challenge in 2018 and "
                 "for NXT from May 2019 through December 2021."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Elizabeth Kocianski",
             sub="Elizabeth Copeland since 2016"),
        dict(label="Born", value="November 24, 1980", sub="Elmira, New York &middot; age 45"),
        dict(label="Billed from", value="Buffalo, New York"),
        dict(label="Height", value="5&#8242;7&#8243;", sub="170 cm &middot; as billed"),
        dict(label="Weight", value="150 lb", sub="68 kg &middot; as billed"),
        dict(label="Amateur", value="Notre Dame HS, Elmira",
             sub="first female varsity wrestler &middot; 1999 Northeast freestyle champion"),
        dict(label="Debut", value="May 2001", sub="vs Alexis Laree"),
        dict(label="WWE debut", value="May 8, 2006", sub="Raw, saving Trish Stratus"),
        dict(label="Trained by", value="Ron Hutchison &middot; the All Knighters &middot; OVW"),
        dict(label="Last match", value="February 18, 2023",
             sub="W, Elimination Chamber mixed tag with Edge"),
        dict(label="Finisher", value="Glam Slam"),
        dict(label="Hall of Fame", value="Class of 2017", sub="inducted by Natalya"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1980-11-24",
    bornplace="Elmira, New York, United States",
    nationality="United States",
    height_cm=170,
    weight_kg=68,
    ld=dict(
        alternateName=["Elizabeth Kocianski", "Elizabeth Copeland", "Beth Copeland",
                       "The Glamazon", "Phoenix", "Fabulous Firebird", "Firebird Phoenix"],
        award=["WWE Women's Championship (3 reigns, 2007-2010)",
               "WWE Divas Championship (1 reign, 2011-2012)",
               "WWE Hall of Fame (Class of 2017)",
               "OVW Women's Championship (1 reign, 2006)",
               "Slammy Award, Diva of the Year (2008)",
               "George Tragos/Lou Thesz Professional Wrestling Hall of Fame (2019)",
               "Frank Gotch Award (2015)",
               "Cauliflower Alley Club Women's Wrestling Award (2015)"],
        knowsAbout=["Professional wrestling", "WWE", "Amateur wrestling", "Freestyle wrestling",
                    "Women's professional wrestling", "Wrestling commentary"],
        description="Beth Phoenix, born Elizabeth Kocianski, is an American professional wrestler "
                    "and 2017 WWE Hall of Famer. The first female varsity wrestler at Notre Dame "
                    "High School in Elmira, New York, she won the WWE Women's Championship three "
                    "times and the Divas Championship once, entered the 2010 men's Royal Rumble, "
                    "and teamed with Natalya as the Divas of Doom. Married to Adam Copeland (Edge), "
                    "she called NXT from 2019 to 2021. Her most recent match was on February 18, "
                    "2023, and she has appeared in AEW as Beth Copeland.",
        sameAs=["https://x.com/TheBethPhoenix",
                "https://en.wikipedia.org/wiki/Beth_Phoenix",
                "https://www.wwe.com/superstars/beth-phoenix"],
    ),
)
