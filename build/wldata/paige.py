# -*- coding: utf-8 -*-
"""Paige - dossier data.

Compiled November 9, 2026, from data/paige.md (every fact there carries a URL).
New page; there was no old Wrestle Lore page to harvest. She is an active WWE
wrestler on the SmackDown roster as of November 9, 2026. Her most recent verified
result is a win over Nikki Bella on the October 16, 2026 SmackDown.

Deliberate omissions:
  * No career win-loss total. Cagematch is JS-gated and none was verified.
  * No Signature section. No star rating for any Paige match was verified.
  * No walk-out band. WWE.com links a single titled "WWE: Stars in the Night
    (Paige)", but the artist credit was not confirmed in an opened source.
  * No FCW Divas Championship. Often listed by fan sources; not confirmed.
  * Undated or result-unknown bouts (the December 27, 2017 house show where she
    was hurt, the 2014 Payback and Money in the Bank defenses, the 2015 losses to
    Nikki Bella, June 2026 SmackDown matches known only from headlines) are in
    prose, not the record table.
  * Personal matters from Wikipedia (relationships, private disclosures) are not
    career-relevant and are left out. The 2016 wellness suspensions are included,
    stated neutrally, because they shaped the career.
  * Research budget: the shared fetch budget ran out early. Ten pages were opened;
    the August 28, 2026 Women's US title loss is headline-confirmed only (flagged
    in the .md).
"""

ROWS = [
    # ---- NXT
    dict(result="W", date="2013-07-24", promo="NXT", landmark=True,
         event="NXT", opponent="Emma",
         stip="Tournament final, taped in late June, aired July 24; first NXT Women's Champion",
         title="NXT Women's Championship"),
    # ---- WWE main roster, first run
    dict(result="W", date="2014-04-07", promo="WWE", landmark=True,
         event="Raw, the night after WrestleMania XXX", opponent="AJ Lee",
         stip="Main-roster debut, wins the title in her first match", title="Divas Championship"),
    dict(result="NC", date="2014-04-28", promo="WWE",
         event="Raw", opponent="Brie Bella",
         stip="No contest, title retained", title="Divas Championship"),
    dict(result="W", date="2014-05-04", promo="WWE",
         event="Extreme Rules", opponent="Tamina Snuka",
         stip="Title retained", title="Divas Championship"),
    dict(result="L", date="2014-06-30", promo="WWE",
         event="Raw", opponent="AJ Lee",
         stip="Loses the title back to Lee", title="Divas Championship"),
    dict(result="L", date="2014-07-20", promo="WWE",
         event="Battleground", opponent="AJ Lee",
         stip="Title rematch", title="Divas Championship"),
    dict(result="W", date="2014-08-17", promo="WWE", landmark=True,
         event="SummerSlam", opponent="AJ Lee",
         stip="Second reign", title="Divas Championship"),
    dict(result="L", date="2014-09-21", promo="WWE",
         event="Night of Champions", opponent="AJ Lee & Nikki Bella",
         stip="Triple threat, Lee wins the title", title="Divas Championship"),
    dict(result="W", date="2015-03-29", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 31", opponent="The Bella Twins",
         stip="Tag, with AJ Lee", title=""),
    dict(result="W", date="2015-08-23", promo="WWE", type="tag",
         event="SummerSlam", opponent="Team Bella & Team B.A.D.",
         stip="Three-team match; Team PCB with Charlotte and Becky Lynch wins", title=""),
    dict(result="L", date="2015-11-22", promo="WWE",
         event="Survivor Series", opponent="Charlotte Flair",
         stip="Title match, after Paige turned on Team PCB", title="Divas Championship"),
    dict(result="L", date="2015-12-13", promo="WWE",
         event="TLC", opponent="Charlotte Flair",
         stip="Title match", title="Divas Championship"),
    dict(result="L", date="2016-06-20", promo="WWE",
         event="Raw", opponent="Charlotte Flair",
         stip="Title match", title="WWE Women's Championship"),
    dict(result="W", date="2017-12-04", promo="WWE", landmark=True,
         event="Raw", opponent="Sasha Banks",
         stip="Absolution era; her first match since June 2016", title=""),
    # ---- AEW
    dict(result="W", date="2022-11-19", promo="AEW", landmark=True,
         event="AEW Full Gear", opponent="Britt Baker",
         stip="As Saraya; her first match since 2017", title=""),
    dict(result="L", date="2023-03-05", promo="AEW",
         event="AEW Revolution", opponent="Jamie Hayter",
         stip="Title match", title="AEW Women's World Championship"),
    dict(result="W", date="2023-08-27", promo="AEW", landmark=True,
         event="AEW All In, Wembley Stadium", opponent="Hikaru Shida, Britt Baker & Toni Storm",
         stip="Four-way; pins Storm in London", title="AEW Women's World Championship"),
    dict(result="W", date="2023-09-20", promo="AEW",
         event="AEW Grand Slam", opponent="Toni Storm",
         stip="Title retained", title="AEW Women's World Championship"),
    dict(result="L", date="2023-10-10", promo="AEW",
         event="AEW Dynamite", opponent="Hikaru Shida",
         stip="Ends a 44-day reign", title="AEW Women's World Championship"),
    dict(result="L", date="2024-10-08", promo="AEW",
         event="AEW television", opponent="Four-way won by Willow Nightingale",
         stip="WrestleDream No. 1 contender match; her last AEW appearance", title=""),
    # ---- WWE return
    dict(result="W", date="2026-04-18", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 42 Night 1", opponent="Nia Jax & Lash Legend, Alexa Bliss & Charlotte Flair, Bayley & Lyra Valkyria",
         stip="Fatal four-way with Brie Bella, replacing the injured Nikki Bella; Rampaige on Bliss",
         title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2026-05-01", promo="WWE", type="tag",
         event="SmackDown", opponent="Nia Jax & Lash Legend",
         stip="Tag, with Brie Bella; titles retained", title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2026-05-23", promo="WWE", type="tag",
         event="Saturday Night's Main Event, Fort Wayne", opponent="Nia Jax & Lash Legend",
         stip="Tag, with Brie Bella; Paige pinned Jax", title="WWE Women's Tag Team Championship"),
    dict(result="W", date="2026-06-22", promo="WWE", type="tag",
         event="Raw, London", opponent="Bayley & Lyra Valkyria",
         stip="Tag, with Brie Bella; titles retained", title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-07-18", promo="WWE", type="tag", landmark=True,
         event="Saturday Night's Main Event, Madison Square Garden", opponent="Fallon Henley & Lainey Reid",
         stip="Jacy Jayne shifted Paige's victory roll so Reid was on top; ends a 91-day reign",
         title="WWE Women's Tag Team Championship"),
    dict(result="L", date="2026-08-01", promo="WWE", type="tag", landmark=True,
         event="SummerSlam Night 1", opponent="Fatal Influence",
         stip="Six-woman tag with Nikki and Brie Bella, who attacked her after", title=""),
    dict(result="L", date="2026-08-28", promo="WWE",
         event="SmackDown", opponent="Jacy Jayne",
         stip="Title match; Nikki Bella attacked her after", title="Women's United States Championship"),
    dict(result="L", date="2026-09-11", promo="WWE",
         event="SmackDown", opponent="Nikki Bella",
         stip="Singles", title=""),
    dict(result="L", date="2026-09-25", promo="WWE", type="tag",
         event="SmackDown", opponent="Fatal Influence",
         stip="Six-woman tag with Chelsea Green and Tiffany Stratton; Nikki Bella's interference", title=""),
    dict(result="W", date="2026-10-16", promo="WWE", landmark=True,
         event="SmackDown, Sacramento", opponent="Nikki Bella",
         stip="Counters a roll-up into her own pin; most recent result found", title=""),
]

DATA = dict(
    slug="paige",
    name="Paige",
    realname="Saraya-Jade Bevis",
    epithet="The Anti-Diva",
    hook="Record, Titles & Two Comebacks",
    art="paige",

    meta_desc=("Paige (Saraya-Jade Bevis, Saraya in AEW): Norwich's WAW, the first NXT Women's "
               "Champion, Divas Champion in her Raw debut, Absolution, the 2018 retirement, "
               "SmackDown GM, AEW Women's World Champion, and the WrestleMania 42 return. Full "
               "sourced record."),
    og_desc=("From a Norwich family promotion to the first NXT Women's title, a Divas title in "
             "her first Raw match, a neck injury that retired her at 25, an AEW world title as "
             "Saraya, and a WrestleMania 42 comeback, all sourced."),
    tw_desc="Paige: first NXT Women's Champion, Divas Champion in her debut, retired at 25, and back in WWE in 2026.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2005",
    height_imp="5&#8242;8&#8243;",
    weight_lb="121",
    vitals_tagline="This is my house",
    support_note="Book &middot; Film &middot; Watch",
    x_url="https://x.com/RealPaigeWWE",
    sp_items=[
        dict(ic="WWE", title="Paige Merch", sub="WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="HB", title="Hell in Boots", sub="Her 2025 memoir",
             tag="Read", href="https://en.wikipedia.org/wiki/Paige_(wrestler)"),
        dict(ic="FM", title="Fighting with My Family", sub="The 2019 film",
             tag="Watch", href="https://en.wikipedia.org/wiki/Fighting_with_My_Family"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/paige"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="First NXT Women&rsquo;s Champion &middot; Divas Champion in her debut &middot; AEW world champion as Saraya",
    hero_tag="Norwich, England &middot; <em>WAW &middot; NXT &middot; WWE &middot; AEW &middot; 2005&ndash;present</em>",
    now_label="NOW",
    now_bold="Active, SmackDown",
    now_tail=(" &middot; assigned to SmackDown in September 2026; feuding with Nikki Bella after "
              "the Bellas turned on her at SummerSlam; beat Nikki on October 16 and was "
              "advertised for the November 6 SmackDown"),
    hstats=[
        dict(value="2",   x=True,  label="Divas Title Reigns"),
        dict(value="301", x=False, label="Day First NXT Women's Reign"),
        dict(value="13",  x=False, label="Age at Her Debut"),
        dict(value="91",  x=False, label="Day Tag Reign in 2026"),
    ],
    ghost_link="From the family ring in Norwich to two WWE comebacks",
    vlabel="Est. 2005 &middot; Norwich, England",
    mono="P",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Paige</b> won a championship in her first main-roster match. On April 7, 2014, the Raw after WrestleMania XXX, she beat AJ Lee for the "
        "Divas Championship. She was 21. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">21</span>'
        '<span class="pull-cap">her age when she won the Divas title from AJ Lee in her Raw debut, April 7, 2014</span></span>'
        "She was still NXT Women's Champion at the time. She had become the first holder of that "
        "title by beating Emma in the 2013 tournament final, and WWE dates the reign from July "
        "24, 2013. She vacated it on April 24, 2014, after 301 days. She traded the Divas title "
        "with Lee across 2014, winning it back at SummerSlam on August 17 and losing it again at "
        "Night of Champions.",

        "She was born Saraya-Jade Bevis in Norwich on August 17, 1992, into the Knight wrestling "
        "family. Her parents, Ricky Knight and Sweet Saraya, run the World Association of "
        "Wrestling. She debuted for it at 13 as Britani Knight, filling in when her father needed "
        "someone for a no-show. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">13</span>'
        '<span class="pull-cap">her age at her 2005 debut for her family&rsquo;s promotion, as Britani Knight</span></span>'
        "By 2011 she held titles across Britain and Europe, had wrestled for Shimmer in the United "
        "States, and was signed by WWE after a scout saw her at a British show. The 2012 Channel 4 "
        "documentary about her family became the 2019 film Fighting with My Family, with Florence "
        "Pugh playing her.",

        "Her first run ended early. WWE suspended her twice in 2016 for wellness policy "
        "violations, 30 days in August and 60 days in October, and she had neck surgery on "
        "October 19, 2016. She came back on November 20, 2017 as the leader of Absolution with "
        "Mandy Rose and Sonya Deville, and beat Sasha Banks on December 4. On December 27, 2017, a "
        "kick at a house show injured her neck again. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">25</span>'
        '<span class="pull-cap">her age when she announced her retirement on Raw, April 9, 2018</span></span>'
        "She announced her retirement from in-ring competition on Raw on April 9, 2018. "
        "She was 25. The next night she became SmackDown General Manager, a job she held until December 17, 2018. In "
        "2019 she managed the Kabuki Warriors until Asuka and Kairi Sane attacked her on October "
        "28.",

        "The 2018 retirement was not the end of her career, though it is often written that way. "
        "Her WWE contract expired on July 7, 2022. As Saraya she debuted in AEW on September 21, "
        "2022, was cleared to wrestle that November, and beat Britt Baker at Full Gear on November "
        "19, 2022 in her first match in almost five years. She formed The Outcasts with Toni Storm "
        "and Ruby Soho, and won the AEW Women's World Championship at All In at Wembley Stadium on "
        "August 27, 2023. Hikaru Shida took it from her 44 days later. She left AEW in March 2025.",

        "Then she came home. At WrestleMania 42 on April 18, 2026, Nikki Bella was injured, and "
        "during the Bellas' entrance Nikki introduced an old friend to take her place. Paige and "
        "Brie Bella won the WWE Women's Tag Team Championship in a fatal four-way, Paige pinning "
        "Alexa Bliss with the Rampaige. It was her first WWE match since December 2017. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">91</span>'
        '<span class="pull-cap">days as WWE Women&rsquo;s Tag Team Champion with Brie Bella, April 18 to July 18, 2026</span></span>'
        "They held the titles for 91 days, until Fatal Influence beat them at Madison Square "
        "Garden on July 18. At SummerSlam the Bella Twins turned on her. She beat Nikki on "
        "SmackDown on October 16, 2026, and is on the SmackDown roster as of November 9, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NXT", "WWE", "AEW"],
        promo_labels={"NXT": "NXT", "WWE": "WWE", "AEW": "AEW"},
        stats=[
            ("1st",     "NXT Women's Champion"),
            ("2&times;", "Divas titles"),
            ("1&times;", "AEW world title"),
            ("1&times;", "WWE Women's Tag title"),
            ("2017",    "Last WWE match before return"),
            ("2026",    "WrestleMania return"),
        ],
        lead=("Thirty documented bouts and title changes from 2013 to 2026, a highlight subset and "
              "not a career count. No career win&ndash;loss total is published because none was "
              "verified. The December 27, 2017 house show where she was hurt is not listed because "
              "its result was not confirmed. Filter by promotion or match type, tap a column "
              "header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1st",      "NXT Women's Champion"),
            ("2&times;", "Divas Champion"),
            ("1&times;", "AEW Women's World"),
            ("1&times;", "WWE Women's Tag Team"),
        ],
        lead=("Championships in two companies, eleven years apart at the ends: the first NXT "
              "Women's title in 2013 and a WWE tag title in 2026."),
        rows=[
            dict(ic="NXT", name="NXT Women's Championship", count="1",
                 sub="Inaugural champion &middot; beat Emma in the 2013 tournament final, aired July "
                     "24, 2013 &middot; vacated April 24, 2014 after <b>301 days</b>"),
            dict(ic="D", name="WWE Divas Championship", count="2",
                 sub="April 7, 2014, Raw, from AJ Lee in her main-roster debut; lost to Lee June 30 "
                     "&middot; August 17, 2014, SummerSlam, from Lee; lost to Lee at Night of "
                     "Champions, September 21, in a triple threat with Nikki Bella"),
            dict(ic="AEW", name="AEW Women's World Championship", count="1",
                 sub="As Saraya &middot; August 27, 2023, All In, Wembley Stadium, four-way over "
                     "Hikaru Shida, Britt Baker and Toni Storm &middot; lost to Shida on Dynamite, "
                     "October 10, 2023, after 44 days"),
            dict(ic="TT", name="WWE Women's Tag Team Championship", count="1",
                 sub="With Brie Bella &middot; April 18, 2026, WrestleMania 42 Night 1 &middot; lost "
                     "to Fatal Influence July 18, 2026 at Madison Square Garden &middot; 91 days"),
            dict(ic="GM", name="WWE Year-End Award: General Manager of the Year", count="1",
                 sub="2018, for her SmackDown run"),
            dict(ic="PWI", name="PWI Female 50", count="1",
                 sub="Ranked No. 1 in 2014 and No. 2 in 2015"),
            dict(ic="RS", name="Rolling Stone Diva of the Year", count="1", sub="2014"),
            dict(ic="UK", name="British and European independent titles", count="9",
                 sub="WAWW Tag Team with Melodi as the Norfolk Dolls (June 2007), WAWW British, "
                     "HEW, RDW, RQW, Pro-Wrestling: EVE, SCW Ladies, German Stampede Ladies&rsquo;, "
                     "and PWF Ladies Tag Team with her mother"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Partner, leader, manager, and twice the one left behind.",
        cards=[
            dict(era="WAW &middot; 2007",
                 name="The Norfolk Dolls",
                 members="Britani Knight, Melodi",
                 desc="Her first team, in the family promotion. They won the WAWW Tag Team "
                      "Championship in June 2007."),
            dict(era="WWE &middot; 2015",
                 name="Team PCB",
                 members="Paige, Charlotte Flair, Becky Lynch",
                 desc="Formed in the Divas Revolution three-team war and winners of the three-team "
                      "match at SummerSlam 2015. Paige turned on both partners on September 21, "
                      "2015, the night after Charlotte won the Divas title."),
            dict(era="WWE &middot; 2017&ndash;2018",
                 name="Absolution",
                 members="Paige, Mandy Rose, Sonya Deville",
                 desc="Introduced November 20, 2017 on Raw. Paige disbanded it as SmackDown "
                      "General Manager on April 10, 2018."),
            dict(era="WWE &middot; 2019",
                 name="The Kabuki Warriors",
                 members="Asuka, Kairi Sane; Paige as manager",
                 desc="She managed them from April 2019. They won the WWE Women's Tag Team "
                      "Championship at Hell in a Cell on October 6 and attacked her on Raw on "
                      "October 28."),
            dict(era="AEW &middot; 2023",
                 name="The Outcasts",
                 members="Saraya, Toni Storm, Ruby Soho",
                 desc="The heel stable of former WWE women, named March 10, 2023. Saraya won the "
                      "AEW Women's World title with it behind her that August."),
            dict(era="WWE &middot; 2026",
                 name="Paige &amp; the Bella Twins",
                 members="Paige, Brie Bella, Nikki Bella",
                 desc="Nikki brought her in at WrestleMania 42 and she won the tag titles with "
                      "Brie. After the SummerSlam loss to Fatal Influence on August 1, the twins "
                      "attacked her."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Three ring names, one wrestler.",
        cards=[
            dict(mono="BK", era="WAW &middot; independents &middot; 2005&ndash;2011", name="Britani Knight",
                 desc="The teenage daughter of the family promotion, debuting at 13 and collecting "
                      "women's titles across Britain and Europe."),
            dict(mono="P", era="FCW &middot; NXT &middot; WWE &middot; 2012&ndash;2017", name="Paige, the Anti-Diva",
                 desc="Saraya at her first FCW house show in January 2012, then Paige from her "
                      "televised debut on February 26. Dark, loud and nothing like the division "
                      "around her."),
            dict(mono="AB", era="WWE &middot; 2017&ndash;2018", name="Absolution's leader",
                 desc="The heel return of November 2017, cut short by the December 27 neck injury."),
            dict(mono="GM", era="WWE &middot; 2018&ndash;2019", name="General Manager Paige",
                 desc="SmackDown's authority figure from April 10 to December 17, 2018, then the "
                      "Kabuki Warriors' manager."),
            dict(mono="S", era="AEW &middot; 2022&ndash;2025", name="Saraya",
                 desc="Her real first name as a ring name. Outcasts leader and AEW Women's World "
                      "Champion."),
            dict(mono="P", era="WWE &middot; 2026&ndash;present", name="Paige, returned",
                 desc="Back under the old name at WrestleMania 42, as a tag champion and then as "
                      "the Bellas' target."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A family ring in Norwich, two retirements that did not hold, and a world title in London.",
        rows=[
            dict(year="2005", title="Debuts at 13",
                 desc="Wrestles for her family's World Association of Wrestling as Britani Knight; "
                      "her earliest recorded match is from April 2006."),
            dict(year="2011", title="Shimmer, then WWE",
                 desc="Debuts for Shimmer on March 26 and signs with WWE in September."),
            dict(year="2012", title="FCW and NXT",
                 desc="First FCW house show as Saraya on January 5; renamed Paige on her February "
                      "26 television debut. A Channel 4 documentary about her family airs."),
            dict(year="2013", title="First NXT Women's Champion",
                 desc="Beats Emma in the tournament final; WWE dates the reign from July 24."),
            dict(year="2014", title="Divas Champion in her debut",
                 desc="Beats AJ Lee on Raw on April 7, vacates the NXT title April 24, loses to Lee "
                      "June 30, wins it back at SummerSlam August 17, and loses at Night of "
                      "Champions."),
            dict(year="2015", title="WrestleMania 31 and Team PCB",
                 desc="Beats the Bella Twins with AJ Lee on March 29, joins Team PCB, turns on it "
                      "in September, and loses title matches to Charlotte at Survivor Series and "
                      "TLC."),
            dict(year="2016", title="Suspensions and surgery",
                 desc="Drafted to Raw July 19; suspended 30 days in August and 60 days in October; "
                      "neck surgery October 19."),
            dict(year="2017", title="Absolution, then injury",
                 desc="Returns November 20 with Absolution, beats Sasha Banks on December 4, and "
                      "injures her neck at a December 27 house show."),
            dict(year="2018", title="Retires, becomes GM",
                 desc="Announces her in-ring retirement on April 9; SmackDown General Manager from "
                      "April 10 to December 17; GM of the Year at WWE's Year-End Awards."),
            dict(year="2019", title="Film and the Kabuki Warriors",
                 desc="Fighting with My Family is released. She manages Asuka and Kairi Sane until "
                      "they attack her on October 28, then joins WWE Backstage."),
            dict(year="2022", title="Leaves WWE, debuts as Saraya",
                 desc="Contract expires July 7; AEW debut at Grand Slam September 21; beats Britt "
                      "Baker at Full Gear November 19."),
            dict(year="2023", title="AEW Women's World Champion",
                 desc="The Outcasts are named March 10. She wins the title at All In, Wembley, on "
                      "August 27 and loses it to Hikaru Shida on October 10."),
            dict(year="2024", title="Hiatus",
                 desc="Last AEW appearance in an October 8 four-way; announces a break in November."),
            dict(year="2025", title="Out of AEW, memoir out",
                 desc="Publishes Hell in Boots on March 25 and announces her AEW exit the next day."),
            dict(year="2026", title="WrestleMania 42 return",
                 desc="Wins the WWE Women's Tag Team Championship with Brie Bella on April 18, "
                      "loses it July 18, is attacked by the Bellas at SummerSlam, joins SmackDown "
                      "in September, and beats Nikki Bella on October 16."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The women on the other side of her biggest nights.",
        cards=[
            dict(name="AJ Lee",
                 desc="Five Divas title matches in 2014: Paige won the belt from her on April 7 and "
                      "August 17, and Lee won it back on June 30 and at Night of Champions. Partners "
                      "at WrestleMania 31."),
            dict(name="Nikki Bella",
                 desc="The 2015 Divas title losses, then the 2026 friend who brought her back and "
                      "turned on her at SummerSlam. Nikki beat her on September 11; Paige won on "
                      "October 16."),
            dict(name="Charlotte Flair",
                 desc="Team PCB partner, then the opponent of the 2015 and 2016 Divas title series: "
                      "Survivor Series, TLC and the June 20, 2016 Raw. In the WrestleMania 42 "
                      "four-way Paige pinned Charlotte's partner."),
            dict(name="Britt Baker",
                 desc="Her first AEW feud. Saraya beat her at Full Gear 2022 in her first match in "
                      "almost five years, and beat her again in the All In four-way."),
            dict(name="Hikaru Shida",
                 desc="Lost the All In four-way to Saraya, then took the AEW Women's World title "
                      "from her on October 10, 2023."),
            dict(name="Fatal Influence",
                 desc="Fallon Henley and Lainey Reid took the tag titles from Paige and Brie on July "
                      "18, 2026, beat her again at SummerSlam, and Jacy Jayne kept the Women's US "
                      "title against her on August 28."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Film",
        lead="Her family's story reached the big screen before her comeback did.",
        rows=[
            dict(when="2012", title="The Wrestlers: Fighting with My Family", kind="Documentary",
                 desc="Channel 4 film about the Knight family and their Norwich promotion."),
            dict(when="2015&ndash;19", title="Total Divas", kind="TV",
                 desc="E! reality series cast member; she was also a Tough Enough judge in 2015."),
            dict(when="2015&ndash;17", title="Films", kind="Film",
                 desc="Santa's Little Helper (2015), Scooby-Doo! and WWE: Curse of the Speed Demon "
                      "(2016), Surf's Up 2: WaveMania (2017)."),
            dict(when="2019", title="Fighting with My Family", kind="Film",
                 desc="Florence Pugh plays Paige; Dwayne Johnson appears as himself and produced it."),
            dict(when="2019", title="WWE Backstage", kind="TV",
                 desc="Contributor from the premiere on November 5, 2019."),
            dict(when="2023", title="AEW All Access", kind="TV",
                 desc="Reality series appearance during her AEW run."),
            dict(when="2025", title="Hell in Boots", kind="Book",
                 desc="Memoir, Hell in Boots: Clawing My Way Through Nine Lives, published March 25, "
                      "2025. The title comes from a William Regal line about her."),
            dict(when="2014&ndash;20", title="WWE video games", kind="Game",
                 desc="WWE 2K15 through WWE 2K20 and WWE 2K Battlegrounds, plus WWE Supercard."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1st", "NXT Women's Champion"),
            ("No. 1", "PWI Female 50, 2014"),
            ("8+", "Years between WWE matches"),
        ],
        rows=[
            dict(name="The first NXT Women's Champion",
                 sub="Won the 2013 tournament final over Emma; reign dated from July 24, 2013, 301 days."),
            dict(name="A title in her first main-roster match",
                 sub="Beat AJ Lee for the Divas Championship on Raw, April 7, 2014, at 21."),
            dict(name="NXT and Divas Champion at once",
                 sub="Held both from April 7 to April 24, 2014, when she vacated the NXT title."),
            dict(name="World champion in two companies' women's divisions",
                 sub="Two Divas title reigns in WWE and the AEW Women's World Championship at All In, "
                     "August 27, 2023."),
            dict(name="A title in her first WWE match in more than eight years",
                 sub="From December 2017 to WrestleMania 42 on April 18, 2026, where she and Brie Bella "
                     "won the Women's Tag Team Championship."),
            dict(name="No. 1 in the PWI Female 50",
                 sub="2014; No. 2 in 2015."),
            dict(name="No. 17 on WWE's 50 Greatest Women Superstars",
                 sub="WWE list, March 2021."),
            dict(name="General Manager of the Year",
                 sub="WWE Year-End Awards, 2018."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. "
                  "&ldquo;Youngest Divas Champion&rdquo; claims were not confirmed in an opened "
                  "source and are not made here."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/paige"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Paige_(wrestler)"),
        dict(k="Cultaholic", v="WrestleMania 42 return and title win",
             href="https://cultaholic.com/posts/paige-returns-at-wrestlemania-42-wins-wwe-womens-tag-team-titles-with-brie-bella"),
        dict(k="POST Wrestling", v="Tag title loss at Madison Square Garden",
             href="https://www.postwrestling.com/2026/07/18/fatal-influence-wins-wwe-womens-tag-team-championships-at-saturday-nights-main-event/"),
        dict(k="Fightful", v="Moved to the SmackDown roster",
             href="https://www.fightful.com/wrestling/paige-moved-to-wwe-smackdown-roster-from-free-agency/"),
        dict(k="Wrestling Inc", v="SmackDown, October 16, 2026: beats Nikki Bella",
             href="https://www.wrestlinginc.com/2288459/wwe-smackdown-october-16-2026-results/"),
        dict(k="X", v="@RealPaigeWWE", href="https://x.com/RealPaigeWWE"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/paige.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who was the first NXT Women's Champion?",
            a="Paige. She beat Emma in the final of the 2013 tournament, and WWE dates the reign "
              "from July 24, 2013, when the match aired. She vacated the title on April 24, 2014, "
              "after 301 days, because she had won the Divas Championship.",
            q_ld="Who was the first NXT Women's Champion?",
            a_ld="Paige was the first NXT Women's Champion. She beat Emma in the 2013 tournament "
                 "final, with the reign dated from July 24, 2013, and vacated the title on April "
                 "24, 2014 after 301 days."),
        dict(
            q="Did Paige win the Divas title in her debut?",
            a="Yes. On April 7, 2014, the Raw after WrestleMania XXX, she beat AJ Lee for the "
              "Divas Championship in her first main-roster match. She was 21 and still NXT "
              "Women's Champion.",
            q_ld="Did Paige win the Divas Championship in her WWE main roster debut?",
            a_ld="Yes. Paige beat AJ Lee for the WWE Divas Championship on Raw on April 7, 2014, "
                 "the night after WrestleMania XXX, in her main-roster debut. She was 21."),
        dict(
            q="How many times was Paige Divas Champion?",
            a="Twice, both in 2014 and both at AJ Lee's expense: April 7 on Raw and August 17 at "
              "SummerSlam. Lee won it back on June 30 and at Night of Champions in September.",
            q_ld="How many times was Paige Divas Champion?",
            a_ld="Paige was a two-time WWE Divas Champion. She won the title from AJ Lee on April "
                 "7, 2014 and at SummerSlam on August 17, 2014."),
        dict(
            q="Why did Paige retire in 2018?",
            a="A neck injury. She had neck surgery in October 2016, returned in November 2017, and "
              "was hurt again by a kick at a house show on December 27, 2017. She announced her "
              "retirement from in-ring competition on Raw on April 9, 2018, at 25.",
            q_ld="Why did Paige retire from wrestling in 2018?",
            a_ld="Paige retired from in-ring competition on April 9, 2018 because of a neck injury "
                 "suffered at a WWE house show on December 27, 2017. She had already had neck "
                 "surgery in October 2016. She returned to wrestling in AEW in 2022."),
        dict(
            q="Was Paige the SmackDown General Manager?",
            a="Yes, from April 10, 2018, the day after she retired, until December 17, 2018, when "
              "WWE removed the role. She won General Manager of the Year at WWE's 2018 Year-End "
              "Awards.",
            q_ld="Was Paige the SmackDown General Manager?",
            a_ld="Yes. Paige was SmackDown General Manager from April 10, 2018 to December 17, "
                 "2018, and was named General Manager of the Year at the 2018 WWE Year-End Awards."),
        dict(
            q="Is Fighting with My Family a true story?",
            a="It is based on her family. The 2019 film, with Florence Pugh as Paige, grew out of "
              "the 2012 Channel 4 documentary The Wrestlers: Fighting with My Family about the "
              "Knights and their Norwich promotion. Dwayne Johnson produced it and appears as "
              "himself.",
            q_ld="Is Fighting with My Family based on a true story?",
            a_ld="Yes. Fighting with My Family (2019), starring Florence Pugh as Paige, is based "
                 "on Paige's family, the Knights of Norwich, England, and grew from a 2012 Channel "
                 "4 documentary. Dwayne Johnson produced the film."),
        dict(
            q="Is Saraya the same person as Paige?",
            a="Yes. Saraya is her real first name and the ring name she used in AEW from September "
              "2022 to March 2025, where she led The Outcasts and won the AEW Women's World "
              "Championship. Since returning to WWE in 2026 she works as Paige again.",
            q_ld="Is Saraya from AEW the same person as Paige from WWE?",
            a_ld="Yes. Saraya-Jade Bevis wrestled as Paige in WWE and as Saraya in AEW from 2022 to "
                 "2025. She returned to WWE as Paige at WrestleMania 42 in April 2026."),
        dict(
            q="When did Saraya win the AEW Women's World Championship?",
            a="August 27, 2023, at All In at Wembley Stadium in London, in a four-way with Hikaru "
              "Shida, Britt Baker and Toni Storm. She lost it to Shida on Dynamite on October 10, "
              "2023, after 44 days.",
            q_ld="When did Saraya win the AEW Women's World Championship?",
            a_ld="Saraya won the AEW Women's World Championship on August 27, 2023 at All In at "
                 "Wembley Stadium, beating Hikaru Shida, Britt Baker and Toni Storm. Hikaru Shida "
                 "beat her for it on October 10, 2023."),
        dict(
            q="What happened with Paige at WrestleMania 42?",
            a="She returned as a surprise replacement for the injured Nikki Bella on April 18, "
              "2026, and won the WWE Women's Tag Team Championship with Brie Bella in a fatal "
              "four-way, pinning Alexa Bliss. It was her first WWE match since December 2017. They "
              "held the titles for 91 days.",
            q_ld="What happened with Paige at WrestleMania 42?",
            a_ld="At WrestleMania 42 Night 1 on April 18, 2026, Paige returned to WWE in place of "
                 "an injured Nikki Bella and won the WWE Women's Tag Team Championship with Brie "
                 "Bella in a fatal four-way. They lost the titles to Fatal Influence on July 18, "
                 "2026."),
        dict(
            q="Why did the Bella Twins turn on Paige?",
            a="After the three lost a six-woman match to Fatal Influence at SummerSlam on August 1, "
              "2026, Nikki and Brie Bella attacked her. Nikki cost her a Women's US title match on "
              "August 28 and beat her on September 11. Paige beat Nikki on October 16.",
            q_ld="When did the Bella Twins turn on Paige?",
            a_ld="Nikki and Brie Bella attacked Paige after losing a six-woman tag match to Fatal "
                 "Influence at WWE SummerSlam on August 1, 2026. Paige beat Nikki Bella on "
                 "SmackDown on October 16, 2026."),
        dict(
            q="Where is Paige now?",
            a="On WWE SmackDown. WWE moved her from free agency to the SmackDown roster in "
              "September 2026. Her most recent verified match was a win over Nikki Bella on "
              "October 16, 2026, and she was advertised for the November 6 SmackDown.",
            q_ld="What is Paige doing in 2026?",
            a_ld="As of November 9, 2026, Paige is an active WWE wrestler on the SmackDown roster. "
                 "She returned at WrestleMania 42 in April 2026 and beat Nikki Bella on SmackDown "
                 "on October 16, 2026."),
        dict(
            q="What is Paige's finishing move?",
            a="WWE lists the Paige-Turner, the Ram-Paige and the PTO (Paige Tapout). The Rampaige "
              "won her the tag titles at WrestleMania 42.",
            q_ld="What are Paige's finishing moves?",
            a_ld="Paige's signature moves, per WWE.com, are the Paige-Turner, the Ram-Paige and the "
                 "PTO (Paige Tapout)."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Saraya-Jade Bevis"),
        dict(label="Born", value="August 17, 1992",
             sub="Norwich, England &middot; age 34"),
        dict(label="Billed from", value="Norwich, England", sub="per WWE.com"),
        dict(label="Height", value="5&#8242;8&#8243;", sub="173 cm, as billed"),
        dict(label="Weight", value="121 lb", sub="55 kg, per Wikipedia; WWE.com lists none"),
        dict(label="Trained by", value="Ricky Knight &middot; Sweet Saraya &middot; Zak Zodiac &middot; Roy Bevis &middot; Jason Cross"),
        dict(label="Debut", value="2005", sub="age 13, WAW, as Britani Knight"),
        dict(label="Raw debut", value="April 7, 2014", sub="won the Divas title from AJ Lee"),
        dict(label="Retired", value="April 9, 2018", sub="returned to the ring in AEW, November 19, 2022"),
        dict(label="WWE return", value="April 18, 2026", sub="WrestleMania 42 Night 1"),
        dict(label="Finishers", value="Paige-Turner &middot; Ram-Paige &middot; PTO"),
        dict(label="Also known as", value="Britani Knight &middot; Saraya &middot; The Anti-Diva"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1992-08-17",
    bornplace="Norwich, England, United Kingdom",
    nationality="United Kingdom",
    height_cm=173,
    weight_kg=55,
    ld=dict(
        alternateName=["Saraya-Jade Bevis", "Saraya", "Britani Knight", "The Anti-Diva"],
        award=["NXT Women's Championship (1 reign, inaugural, 2013-2014)",
               "WWE Divas Championship (2 reigns, 2014)",
               "AEW Women's World Championship (1 reign, 2023)",
               "WWE Women's Tag Team Championship (1 reign, with Brie Bella, 2026)",
               "WWE Year-End Award, General Manager of the Year (2018)",
               "PWI Female 50, ranked No. 1 (2014)",
               "Rolling Stone Diva of the Year (2014)"],
        knowsAbout=["Professional wrestling", "WWE", "NXT", "All Elite Wrestling",
                    "World Association of Wrestling"],
        description="Paige (Saraya-Jade Bevis) is an English professional wrestler from Norwich, "
                    "the daughter of the family that runs the World Association of Wrestling. She "
                    "was the first NXT Women's Champion, won the WWE Divas Championship from AJ "
                    "Lee in her main-roster debut on April 7, 2014, and held it twice. A neck "
                    "injury led to her retirement in April 2018, after which she was SmackDown "
                    "General Manager. As Saraya she won the AEW Women's World Championship at All "
                    "In in 2023. She returned to WWE at WrestleMania 42 in April 2026 and won the "
                    "WWE Women's Tag Team Championship with Brie Bella. Her family's story was "
                    "filmed as Fighting with My Family (2019).",
        sameAs=["https://en.wikipedia.org/wiki/Paige_(wrestler)",
                "https://www.wwe.com/superstars/paige",
                "https://x.com/RealPaigeWWE"],
    ),
)
