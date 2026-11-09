# -*- coding: utf-8 -*-
"""Gail Kim - dossier data.

Compiled November 9, 2026, FROM data/gail-kim.md (every claim is sourced there).
New page: there was no earlier Wrestle Lore page to harvest. Status was searched,
not recalled: as of 2026-11-09 she is retired from regular competition (she said
so on September 28, 2025), out of TNA since she was fired on March 25, 2025, and
the subject of a declaratory lawsuit Anthem filed in Nashville Chancery Court in
early 2026. Mediation was set for June 24, 2026; no outcome was found. She was
inducted into the Women's Wrestling Hall of Fame in March 2026 and refereed at
JCW BloodyMania 19 on August 21, 2026.

Sections and deliberate omissions:
  * Slot 5 is "factions": America's Most Wanted (managed), the 2011-12 heel trio
    with Madison Rayne and Karen Jarrett, and Team Over at Impact 1000.
  * Slot 10 is "feats".
  * Signature: three cards. Only Final Resolution 2008 carries a published star
    grade (Wade Keller, PWTorch, 3.75); the other two show a dash, by design.
  * No walk-out theme band: no entrance-theme title or credit was verified.
  * No x_url / ig_url: not verified this pass.
  * No career win-loss total: none verified. record.total is the honest row count.
  * Undated or result-unknown bouts (Turning Point 2007 DQ, Victory Road 2006
    debut, Southside 2018, the November 3, 2011 tag title win, the April 2009
    Divas title shot) are in the prose, not the table.
  * world_titles "8" counts the WWE Women's Championship once and the TNA
    Knockouts Championship seven times. The rule is printed in the tape.
"""

ROWS = [
    # ---- WWE, first run (2003-2004)
    dict(result="W", date="2003-06-30", promo="WWE", type="tag", landmark=True,
         event="Raw, Buffalo", opponent="Trish Stratus, Victoria, Molly Holly, Jazz, Jacqueline & Ivory",
         stip="Seven-woman battle royal in her debut match; eliminated Victoria last at 4:10",
         title="WWE Women's Championship"),
    dict(result="L", date="2003-07-28", promo="WWE",
         event="Raw", opponent="Molly Holly",
         stip="Singles. Ended a four-week reign", title="WWE Women's Championship"),
    dict(result="L", date="2004-06-13", promo="WWE", type="tag",
         event="Bad Blood", opponent="Trish Stratus, Lita & Victoria",
         stip="Fatal four-way; Stratus won", title="WWE Women's Championship"),
    # ---- TNA, first run (2005-2008)
    dict(result="W", date="2007-04-15", promo="TNA", landmark=True,
         event="Lockdown", opponent="Jacqueline",
         stip="Six Sides of Steel cage match", title=""),
    dict(result="W", date="2007-10-14", promo="TNA", type="tag", landmark=True,
         event="Bound for Glory, Duluth", opponent="The ten-woman gauntlet field, Awesome Kong among them",
         stip="Gauntlet for the Gold. Inaugural champion", title="TNA Knockouts Championship"),
    dict(result="W", date="2008-01-06", promo="TNA", landmark=True,
         event="Final Resolution, Orlando", opponent="Awesome Kong",
         stip="No Disqualification, 12:44. Roll-up after Kong went for an Awesome Bomb on a replacement referee",
         title="TNA Knockouts Championship"),
    dict(result="L", date="2008-01-07", promo="TNA", landmark=True,
         event="Impact (taping)", opponent="Awesome Kong",
         stip="Singles. Taped January 7, aired January 10; ended an 85-day reign",
         title="TNA Knockouts Championship"),
    # ---- WWE, second run (2009-2011)
    dict(result="L", date="2009-04-05", promo="WWE", type="tag",
         event="WrestleMania XXV", opponent="The Miss WrestleMania field",
         stip="Battle royal. Her WrestleMania debut", title=""),
    dict(result="W", date="2009-04-17", promo="WWE",
         event="SmackDown", opponent="Maryse",
         stip="Singles. Earned a title shot the next week, which she lost", title=""),
    dict(result="W", date="2009-08-10", promo="WWE", type="tag",
         event="Raw", opponent="Fatal four-way field",
         stip="No. 1 contender's match", title=""),
    dict(result="L", date="2009-08-17", promo="WWE", landmark=True,
         event="Raw", opponent="Mickie James",
         stip="Singles title challenge", title="WWE Women's Championship"),
    dict(result="L", date="2010-02-22", promo="WWE", landmark=True,
         event="Raw", opponent="Maryse",
         stip="Tournament final for the vacant title", title="WWE Divas Championship"),
    dict(result="L", date="2010-06-20", promo="WWE", type="tag",
         event="Fatal 4-Way", opponent="Alicia Fox and the four-way field",
         stip="Fatal four-way; Alicia Fox won", title="WWE Divas Championship"),
    dict(result="L", date="2011-08-01", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="The battle royal field",
         stip="Eliminated herself after WWE reportedly told her to go out quickly, then quit",
         title=""),
    # ---- TNA, second run (2011-2025)
    dict(result="W", date="2011-11-13", promo="TNA", landmark=True,
         event="Turning Point, Orlando", opponent="Velvet Sky",
         stip="Singles. Second reign, 210 days", title="TNA Knockouts Championship"),
    dict(result="L", date="2012-03-08", promo="TNA", type="tag",
         event="Impact Wrestling", opponent="Eric Young & ODB",
         stip="Tag, with Madison Rayne", title="TNA Knockouts Tag Team Championship"),
    dict(result="L", date="2012-06-10", promo="TNA",
         event="Slammiversary, Arlington", opponent="Miss Tessmacher",
         stip="Singles. Ended the then-longest reign", title="TNA Knockouts Championship"),
    dict(result="W", date="2013-10-20", promo="TNA", type="tag", landmark=True,
         event="Bound for Glory, San Diego", opponent="Brooke and the defending champion",
         stip="Three-way. Third reign", title="TNA Knockouts Championship"),
    dict(result="L", date="2014-01-16", promo="TNA",
         event="Impact Wrestling: Genesis, Huntsville", opponent="Madison Rayne",
         stip="Singles. Ended an 88-day reign", title="TNA Knockouts Championship"),
    dict(result="W", date="2014-06-20", promo="TNA",
         event="Impact Wrestling (taping), Bethlehem", opponent="Angelina Love",
         stip="Singles. Taped June 20, aired July 3; fourth reign", title="TNA Knockouts Championship"),
    dict(result="L", date="2014-09-16", promo="TNA",
         event="Impact Wrestling, Bethlehem", opponent="Havok",
         stip="Singles", title="TNA Knockouts Championship"),
    dict(result="W", date="2015-07-29", promo="TNA", type="tag", landmark=True,
         event="Impact Wrestling (taping), Orlando", opponent="Awesome Kong, Lei'D Tapa & the defending champion",
         stip="Four-way. Fifth reign, 232 days, her longest", title="TNA Knockouts Championship"),
    dict(result="L", date="2016-03-17", promo="TNA",
         event="Impact Wrestling, Orlando", opponent="Jade",
         stip="Singles", title="TNA Knockouts Championship"),
    dict(result="W", date="2016-10-02", promo="TNA", landmark=True,
         event="Bound for Glory, Orlando", opponent="Maria Kanellis",
         stip="Same night as her Hall of Fame induction. Vacated October 9 with an injury",
         title="TNA Knockouts Championship"),
    dict(result="W", date="2017-11-05", promo="TNA", type="tag", landmark=True,
         event="Bound for Glory, Ottawa", opponent="Allie and the defending champion",
         stip="Three-way. Record seventh reign, vacated the next night when she retired",
         title="TNA Knockouts Championship"),
    dict(result="L", date="2019-04-28", promo="TNA", landmark=True,
         event="Rebellion", opponent="Tessa Blanchard",
         stip="Singles. Out of retirement for one match", title=""),
    dict(result="W", date="2023-09-09", promo="TNA", type="tag", landmark=True,
         event="Impact 1000 (taping), White Plains", opponent="Gisele Shaw, Angelina Love, Deonna Purrazzo, Savannah Evans & Tasha Steelz",
         stip="Ten-Knockout tag as Team Over, with Jordynne Grace, Mickie James, Trinity & Awesome Kong. Aired September 21; last match",
         title=""),
]

DATA = dict(
    slug="gail-kim",
    name="Gail Kim",
    realname="Gail Kim-Irvine",
    epithet="Queen of the Knockouts",
    hook="Record, Titles & the Knockouts",
    art="gail-kim",

    meta_desc=("Gail Kim: WWE Women's Champion in her debut match, the first TNA Knockouts "
               "Champion, a record seven Knockouts reigns, and the first woman in the TNA Hall "
               "of Fame. Full sourced record and her 2026 status."),
    og_desc=("Women's Champion in her first WWE match, first Knockouts Champion, seven reigns, "
             "711 days with the belt, and the Awesome Kong feud."),
    tw_desc="Gail Kim: 7 Knockouts title reigns, 711 days, first woman in the TNA Hall of Fame.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2000",
    height_imp="5&#8242;4&#8243;",
    weight_lb="121",
    world_titles="8",
    vitals_tagline="Queen of the Knockouts",
    support_note="Watch &middot; Read &middot; Games",
    sp_items=[
        dict(ic="TNA", title="TNA Wrestling", sub="Official site", tag="Visit",
             href="https://tnawrestling.com/"),
        dict(ic="W", title="Knockouts title history", sub="Wikipedia, all seven reigns", tag="Read",
             href="https://en.wikipedia.org/wiki/List_of_TNA_Knockouts_World_Champions"),
        dict(ic="1K", title="Impact 1000", sub="Her last match, 2023", tag="Read",
             href="https://en.wikipedia.org/wiki/Impact_1000"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="WWE Women's Champion in her debut match &middot; first Knockouts Champion &middot; seven reigns &middot; first woman in the TNA Hall of Fame",
    hero_tag="Toronto, Ontario &middot; <em>WWE 2002&ndash;2004 and 2008&ndash;2011, TNA "
             "2005&ndash;2008 and 2011&ndash;2025</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer",
    now_tail=(" &middot; out of TNA since March 2025 and in a lawsuit with its parent company; "
              "Women's Wrestling Hall of Fame in March 2026, guest referee at JCW BloodyMania 19 "
              "in August"),
    hstats=[
        dict(value="7",   x=True,  label="Knockouts Titles"),
        dict(value="711", x=False, label="Days As Knockouts Champion"),
        dict(value="1",   x=True,  label="WWE Women's Title"),
        dict(value="3",   x=False, label="Halls of Fame"),
    ],
    ghost_link="From La Felina in Ontario to the first Knockouts Champion",
    vlabel="Est. 2000 &middot; Toronto, Ontario",
    mono="GK",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Gail Kim</b> won a championship in her first WWE match. On June 30, 2003, on Raw in "
        "Buffalo, she entered a seven-woman battle royal for the Women's Championship against "
        "Trish Stratus, Victoria, Molly Holly, Jazz, Jacqueline and Ivory. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">4:10</span>'
        '<span class="pull-cap">to win the Women\'s Championship in her WWE debut, June 30, 2003</span></span>'
        "She sent Victoria over the top rope with a head scissors and won at 4:10. Wikipedia calls "
        "it a first for a Diva in a debut match. Molly Holly took the title back on July 28.",

        "She came from Toronto, the daughter of Korean immigrants, and studied kinesiology and "
        "nutrition before wrestling. She debuted in December 2000 as the masked La Felina in the "
        "Apocalypse Wrestling Federation and lost the mask to Tracy Brooks. Two years on the "
        "Canadian circuit got her a WWE deal in October 2002. The first run ended with her release "
        "on November 3, 2004, in cost cutting.",

        "TNA signed her in September 2005, first as the manager of America's Most Wanted. On "
        "October 14, 2007 she won a ten-woman gauntlet at Bound for Glory to become the first "
        "Knockouts Champion. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">Knockouts Champion, Bound for Glory, October 14, 2007</span></span>'
        "The feud that followed with Awesome Kong is the one people still cite. Their No "
        "Disqualification match at Final Resolution on January 6, 2008 drew 3.75 stars from Wade "
        "Keller, and TNA ranked it No. 1 on its 2021 list of Knockouts title matches. Kong took "
        "the belt the next night.",

        "WWE brought her back in 2009. She challenged Mickie James for the Women's title and lost "
        "the 2010 Divas tournament final to Maryse, then spent long stretches off television. On "
        "the August 1, 2011 Raw she eliminated herself from a battle royal after WWE reportedly "
        "told her to go out quickly, and she quit. She was back in TNA by October 20, 2011.",

        "One claim needs fixing. Many profiles say her last match was in 2019, when she came out "
        "of retirement to lose to Tessa Blanchard at Rebellion on April 28. She wrestled once more. "
        "At the Impact 1000 tapings on September 9, 2023 she teamed with Jordynne Grace, Mickie "
        "James, Trinity and Awesome Kong as Team Over and won a ten-Knockout tag. That is her last "
        "documented match.",

        "The second TNA run made the record. She held the Knockouts title six more times between "
        "2011 and 2017, for seven reigns and 711 combined days, both the most in the title's "
        "history. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">711</span>'
        '<span class="pull-cap">combined days as Knockouts Champion, the most of anyone</span></span>'
        "Her 210-day reign from November 2011 was the longest at the time. On October 2, 2016 she "
        "became the first woman in the TNA Hall of Fame and won the title on the same card. She "
        "won her seventh title at Bound for Glory in Ottawa on November 5, 2017 and vacated it the "
        "next night when she retired.",

        "After retiring she worked as a TNA producer and agent and joined the creative team. TNA "
        "fired her on March 25, 2025. In early 2026 its parent company, Anthem, sued her in "
        "Nashville to have her declared an independent contractor after she raised possible "
        "whistleblower and civil rights claims. Mediation was set for June 24, 2026, and no "
        "outcome was reported as of November 9, 2026. She has said she is retired from the ring.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["WWE", "TNA"],
        promo_labels={"WWE": "WWE", "TNA": "TNA"},
        stats=[
            ("7&times;", "Knockouts titles"),
            ("711",      "Days as champion"),
            ("1&times;", "WWE Women's title"),
            ("1&times;", "Knockouts tag title"),
            ("210",      "Day 2011 reign"),
            ("2023",     "Last match"),
        ],
        lead=("Every row here is sourced in the research file, from the 2003 debut battle royal to "
              "the Impact 1000 tag in 2023. It is a documented subset, not a career count, and no "
              "career win&ndash;loss total is printed because none was verified. TNA matches taped "
              "before they aired carry the taping date. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature=[
        dict(rating="3.75", event="Final Resolution 2008", opponent="Awesome Kong",
             stip="No Disqualification, Knockouts title. Ranked No. 1 by TNA in 2021"),
        dict(rating="&mdash;", event="Bound for Glory 2007", opponent="The gauntlet field",
             stip="Ten-woman gauntlet. The first Knockouts Champion"),
        dict(rating="&mdash;", event="Raw, June 30, 2003", opponent="Trish Stratus, Victoria, Molly Holly and others",
             stip="Battle royal. Women's Champion in her debut match"),
    ],
    signature_lead=("Three nights that define her. Only Final Resolution carries a published star "
                    "grade: 3.75 of 5 from Wade Keller of the Pro Wrestling Torch."),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("7",   "Knockouts reigns, a record"),
            ("711", "Combined days, a record"),
            ("232", "Longest reign (days)"),
            ("3",   "Halls of Fame"),
        ],
        lead=("One WWE title and eight TNA reigns. The Knockouts counts are the records."),
        rows=[
            dict(ic="KO", name="TNA Knockouts Championship", count="7",
                 sub="October 14, 2007, gauntlet at Bound for Glory, inaugural champion, 85 days "
                     "&middot; November 13, 2011, beat Velvet Sky, <b>210 days</b> &middot; October "
                     "20, 2013, Bound for Glory, 88 days &middot; June 20, 2014, beat Angelina Love, "
                     "88 days &middot; July 29, 2015, four-way, <b>232 days</b> &middot; October 2, "
                     "2016, beat Maria Kanellis, vacated after 7 days with an injury &middot; "
                     "November 5, 2017, Bound for Glory in Ottawa, vacated the next night. 711 days "
                     "in all. Part of her years in "
                     '<a href="/promotions/tna/">TNA</a>'),
            dict(ic="W", name="WWE Women's Championship", count="1",
                 sub="June 30, 2003, won a battle royal on Raw in her debut match &middot; lost to "
                     "Molly Holly on July 28, 2003. See the "
                     '<a href="/titles/wwe-womens-championship/">WWE Women\'s Championship</a> '
                     "lineage"),
            dict(ic="TT", name="TNA Knockouts Tag Team Championship", count="1",
                 sub="With Madison Rayne &middot; won November 3, 2011 &middot; lost to Eric Young "
                     "and ODB on March 8, 2012"),
            dict(ic="HOF", name="TNA Hall of Fame", count="1",
                 sub="Bound for Glory, October 2, 2016. The first woman inducted"),
            dict(ic="HOF", name="Canadian Pro-Wrestling and Women's Wrestling Halls of Fame", count="2",
                 sub="Canadian Pro-Wrestling Hall of Fame, Class of 2025 &middot; Women's Wrestling "
                     "Hall of Fame, Class of 2026, inducted in March 2026"),
            dict(ic="&#9733;", name="Tournaments and awards", count="&mdash;",
                 sub="Gauntlet for the Gold 2007 and 2016 &middot; Queen of the Knockouts 2013 "
                     "&middot; 2015 TNA World Cup &middot; No. 1 in the 2012 PWI Female 50 &middot; "
                     "PWI Stanley Weston Award 2024 &middot; Cauliflower Alley Club women's award 2015"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Three groups, from her TNA arrival to her last match.",
        cards=[
            dict(era="TNA &middot; 2005&ndash;2006",
                 name="America's Most Wanted",
                 members="James Storm, Chris Harris, with Jeff Jarrett; Gail Kim managing",
                 desc="Her TNA debut on October 8, 2005 was as manager of Jeff Jarrett and "
                      "America's Most Wanted. Her in-ring debut came at Victory Road in July 2006."),
            dict(era="TNA &middot; 2011&ndash;2012",
                 name="The heel Knockouts",
                 members="Gail Kim, Madison Rayne, Karen Jarrett",
                 desc="Her October 2011 return. She and Rayne won the Knockouts tag titles on "
                      "November 3, 2011, and she took the singles title ten days later."),
            dict(era="TNA &middot; 2023",
                 name="Team Over",
                 members="Gail Kim, Jordynne Grace, Mickie James, Trinity, Awesome Kong; Raisha Saeed",
                 desc="One night at Impact 1000. The team won a ten-Knockout tag, with her old "
                      "rival Kong on her side. It is her last documented match."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Two ring names. The presentation changed four times.",
        cards=[
            dict(mono="LF", era="Canada &middot; 2000&ndash;2002", name="La Felina",
                 desc="The masked Queen of the Cats in the Apocalypse Wrestling Federation, until "
                      "Tracy Brooks won her mask in a Mask vs. Hair match."),
            dict(mono="GK", era="WWE &middot; 2003&ndash;2004", name="The debut champion",
                 desc="A fan favorite with a Matrix-inspired look who won the title on night one, "
                      "then a 2003&ndash;2004 feud with Trish Stratus and Lita."),
            dict(mono="KO", era="TNA &middot; 2005&ndash;2017", name="Queen of the Knockouts",
                 desc="Manager, then the first Knockouts Champion and the division's measuring "
                      "stick. She won the Queen of the Knockouts tournament in 2013."),
            dict(mono="PR", era="TNA &middot; 2017&ndash;2025", name="The producer",
                 desc="Producer and agent after retiring, then part of the creative team by "
                      "February 2024."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Toronto, WWE, TNA, WWE again, and fourteen more years in TNA.",
        rows=[
            dict(year="2000", title="La Felina",
                 desc="Debuts masked in the Apocalypse Wrestling Federation in December."),
            dict(year="2002", title="WWE signs her",
                 desc="Hired in October; about eight months at Ohio Valley Wrestling."),
            dict(year="2003", title="Champion in her debut",
                 desc="Wins the Women's Championship battle royal on Raw on June 30 and loses it to "
                      "Molly Holly on July 28."),
            dict(year="2004", title="Released",
                 desc="Loses the Bad Blood four-way on June 13. WWE releases her on November 3."),
            dict(year="2005", title="TNA",
                 desc="Works in South Korea and Australia, signs with TNA on September 6 and "
                      "debuts as a manager on October 8."),
            dict(year="2007", title="First Knockouts Champion",
                 desc="Beats Jacqueline in a cage at Lockdown and wins the Bound for Glory "
                      "gauntlet on October 14. Named TNA Knockout of the Year."),
            dict(year="2008", title="Awesome Kong",
                 desc="Beats Kong at Final Resolution on January 6 and loses the title to her the "
                      "next night. Leaves TNA in August."),
            dict(year="2009", title="WWE return",
                 desc="Returns on SmackDown on March 27, works WrestleMania XXV, and challenges "
                      "Mickie James for the Women's title on August 17."),
            dict(year="2010", title="Divas tournament final",
                 desc="Loses the final to Maryse on February 22."),
            dict(year="2011", title="The walk-off and the return",
                 desc="Eliminates herself from a Raw battle royal on August 1 and quits. Back in "
                      "TNA on October 20 and champion again by November 13."),
            dict(year="2012", title="The 210-day reign",
                 desc="Holds the title until Slammiversary on June 10. Ranked No. 1 in the PWI "
                      "Female 50. Marries Robert Irvine on May 11."),
            dict(year="2013&ndash;15", title="Third, fourth and fifth reigns",
                 desc="Wins at Bound for Glory 2013, again in 2014, and holds the 2015 reign for "
                      "232 days."),
            dict(year="2016", title="Hall of Fame",
                 desc="First woman in the TNA Hall of Fame on October 2, and champion again the "
                      "same night."),
            dict(year="2017", title="Seventh reign, retirement",
                 desc="Wins at Bound for Glory in Ottawa on November 5 and vacates the title the "
                      "next night."),
            dict(year="2019", title="Rebellion",
                 desc="Loses to Tessa Blanchard on April 28 while working as a producer."),
            dict(year="2023", title="Impact 1000",
                 desc="Wins a ten-Knockout tag as Team Over on September 9, her last match."),
            dict(year="2025", title="Fired by TNA",
                 desc="Released on March 25 after 14 years. Says in September she is retired."),
            dict(year="2026", title="Lawsuit and Hall of Fame",
                 desc="Anthem sues her in Nashville. She joins the Women's Wrestling Hall of Fame "
                      "in March and referees at JCW BloodyMania 19 on August 21."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names her record keeps returning to.",
        cards=[
            dict(name="Awesome Kong",
                 desc="The defining feud. A disqualification at Turning Point 2007, a No "
                      "Disqualification win at Final Resolution 2008, and the title loss the next "
                      "night. Kong was in her 2015 title four-way, at her Hall of Fame ceremony, "
                      "and on her side at Impact 1000."),
            dict(name="Molly Holly",
                 desc="In the debut battle royal. Kim defended the Women's title against her once, "
                      "then lost it to her on July 28, 2003."),
            dict(name="Trish Stratus",
                 desc="In the debut battle royal, then a 2003&ndash;2004 feud that ran through the "
                      "Bad Blood four-way Stratus won."),
            dict(name="Madison Rayne",
                 desc="Tag champion beside her in 2011, then took the Knockouts title from her at "
                      "Genesis in January 2014."),
            dict(name="Maryse",
                 desc="Kim beat her on SmackDown in April 2009 and lost the title shot. Maryse beat "
                      "her again in the February 2010 Divas tournament final."),
            dict(name="Mickie James",
                 desc="Kim challenged her for the Women's title on August 17, 2009. Fourteen years "
                      "later they were partners at Impact 1000."),
            dict(name="Tessa Blanchard",
                 desc="Beat her at Rebellion on April 28, 2019, a one-match return while Kim worked "
                      "as a producer."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Food television, reality competition, documentaries and two WWE games.",
        rows=[
            dict(when="2009", title="Royal Kill", kind="Film",
                 desc="Plays an assassin."),
            dict(when="2011", title="BrainSurge", kind="TV",
                 desc="Game-show appearance on October 13."),
            dict(when="2012", title="Restaurant: Impossible", kind="TV",
                 desc="Her wedding to Robert Irvine aired on August 18. She also appeared on "
                      "Dinner: Impossible and Guy's Family Road Trip."),
            dict(when="2017&ndash;20", title="Documentaries", kind="Film",
                 desc="Ballerina I'm Not (2017) and Learning the Ropes (2020)."),
            dict(when="2019&ndash;24", title="Ring The Belle", kind="Podcast",
                 desc="Her podcast. She also co-launched the KAYfABE show with Lita and Christy "
                      "Hemme in March 2020."),
            dict(when="2023", title="The Amazing Race Canada", kind="TV",
                 desc="Season 9 with Gisele Shaw. They were the first team eliminated."),
            dict(when="2024", title="The Traitors Canada", kind="TV",
                 desc="Season 2 contestant."),
            dict(when="2009&ndash;10", title="WWE SmackDown vs. Raw", kind="Game",
                 desc="Playable in the 2010 and 2011 editions."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record supports.",
        stats=[
            ("7",   "Knockouts reigns"),
            ("711", "Combined days"),
            ("1st", "Woman in the TNA Hall of Fame"),
        ],
        rows=[
            dict(name="Women's Champion in her WWE debut match",
                 sub="Raw, June 30, 2003, Buffalo. Wikipedia calls it a first for a Diva in a "
                     "debut match."),
            dict(name="The first Knockouts Champion",
                 sub="Bound for Glory, October 14, 2007, by winning a ten-woman gauntlet."),
            dict(name="Most Knockouts Championship reigns",
                 sub="Seven, 2007 to 2017. Angelina Love is next with six."),
            dict(name="Most combined days as Knockouts Champion",
                 sub="711. Jordynne Grace is next with 677."),
            dict(name="The longest reign of its time",
                 sub="210 days, November 13, 2011 to June 10, 2012. Taya Valkyrie's 377 days now "
                     "hold the record."),
            dict(name="The shortest reign too",
                 sub="Her seventh, vacated the night after she won it in 2017: 18 hours by the "
                     "title list's text, one day by its table."),
            dict(name="First woman in the TNA Hall of Fame",
                 sub="Bound for Glory, October 2, 2016."),
            dict(name="No. 1 in the 2012 PWI Female 50",
                 sub="Plus the PWI Stanley Weston Award in 2024."),
            dict(name="Three halls of fame",
                 sub="TNA (2016), Canadian Pro-Wrestling (2025), Women's Wrestling (2026)."),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Gail_Kim"),
        dict(k="Wikipedia", v="Knockouts title history",
             href="https://en.wikipedia.org/wiki/List_of_TNA_Knockouts_World_Champions"),
        dict(k="Wikipedia", v="Final Resolution 2008 vs. Awesome Kong",
             href="https://en.wikipedia.org/wiki/Final_Resolution_(January_2008)"),
        dict(k="WrestleView", v="Raw, June 30, 2003 results", href="https://wrestleview.com/news/1057036425.shtml"),
        dict(k="Wrestling-Online", v="TNA Hall of Fame induction, 2016",
             href="https://wrestling-online.com/tna/gail-kim-inducted-into-the-tna-hall-of-fame"),
        dict(k="PWInsider", v="Anthem vs. Gail Kim, March 2026",
             href="https://pwinsider.com/article/206199/tna-vs-gail-kim-update.html?p=1"),
        dict(k="Slam Wrestling", v="Women's Wrestling Hall of Fame 2026",
             href="https://slamwrestling.net/news/gail-kim-melina-perez-headline-2026-womens-wrestling-hall-of-fame-inductees"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/gail-kim.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Gail Kim still wrestling in 2026?",
            a="No. She said on September 28, 2025 that she is retired. Her last documented match "
              "was the Impact 1000 ten-Knockout tag, taped <b>September 9, 2023</b>. In 2026 she "
              "was inducted into the Women's Wrestling Hall of Fame in March and worked as a "
              "special guest referee at JCW BloodyMania 19 on August 21.",
            q_ld="Is Gail Kim still wrestling in 2026?",
            a_ld="No. Gail Kim said on September 28, 2025 that she is retired from wrestling. Her "
                 "last documented match was a ten-Knockout tag win at the Impact 1000 tapings on "
                 "September 9, 2023. In 2026 she was inducted into the Women's Wrestling Hall of "
                 "Fame and refereed a match at JCW BloodyMania 19 on August 21."),
        dict(
            q="Did Gail Kim win the WWE Women's Championship in her debut?",
            a="Yes. On Raw on June 30, 2003 in Buffalo she won a seven-woman battle royal against "
              "Trish Stratus, Victoria, Molly Holly, Jazz, Jacqueline and Ivory, eliminating "
              "Victoria last at 4:10. Molly Holly beat her for the title on July 28, 2003.",
            q_ld="Did Gail Kim win the WWE Women's Championship in her debut?",
            a_ld="Yes. Gail Kim won the WWE Women's Championship in her debut match, a seven-woman "
                 "battle royal on Raw on June 30, 2003 in Buffalo, New York. She lost the title to "
                 "Molly Holly on July 28, 2003."),
        dict(
            q="Who was the first TNA Knockouts Champion?",
            a="Gail Kim. She won a ten-woman gauntlet at Bound for Glory on <b>October 14, "
              "2007</b> in Duluth, Georgia, and held the title 85 days until Awesome Kong beat her "
              "in January 2008.",
            q_ld="Who was the first TNA Knockouts Champion?",
            a_ld="Gail Kim was the first TNA Knockouts Champion. She won a ten-woman gauntlet "
                 "match at Bound for Glory on October 14, 2007 and held the title for 85 days "
                 "until Awesome Kong won it in January 2008."),
        dict(
            q="How many times was Gail Kim Knockouts Champion?",
            a="Seven, a record, for 711 combined days, also a record. Her reigns began in 2007, "
              "2011, 2013, 2014, 2015, 2016 and 2017. The longest lasted 232 days.",
            q_ld="How many times was Gail Kim Knockouts Champion?",
            a_ld="Gail Kim held the TNA Knockouts Championship seven times between 2007 and 2017, "
                 "the most of any wrestler, for a record 711 combined days."),
        dict(
            q="What happened between Gail Kim and Awesome Kong?",
            a="The feud that set the standard for the Knockouts division. Kong was disqualified "
              "against Kim at Turning Point 2007. Kim retained in a No Disqualification match at "
              "Final Resolution on January 6, 2008, then lost the title to Kong on the next "
              "night's Impact taping. TNA ranked the Final Resolution match first on its 2021 list "
              "of Knockouts title matches. They teamed at Impact 1000 in 2023.",
            q_ld="What happened between Gail Kim and Awesome Kong?",
            a_ld="Gail Kim and Awesome Kong feuded over the TNA Knockouts Championship in 2007 and "
                 "2008. Kim retained in a No Disqualification match at Final Resolution on January "
                 "6, 2008, and Kong won the title at an Impact taping on January 7, 2008. TNA "
                 "ranked the Final Resolution match first among Knockouts title matches in 2021."),
        dict(
            q="Why did Gail Kim leave WWE in 2011?",
            a="On the August 1, 2011 Raw she eliminated herself from a battle royal after WWE "
              "reportedly told her to go out quickly, and then she quit. WWE.com removed her "
              "profile on September 30, 2011, and she returned to TNA on October 20.",
            q_ld="Why did Gail Kim leave WWE in 2011?",
            a_ld="Gail Kim eliminated herself from a battle royal on the August 1, 2011 Raw after "
                 "WWE reportedly instructed her to go out quickly, and then quit the company. She "
                 "returned to TNA on October 20, 2011."),
        dict(
            q="Was Gail Kim the first woman in the TNA Hall of Fame?",
            a="Yes. She was inducted at Bound for Glory on <b>October 2, 2016</b> as the first "
              "female inductee, and won the Knockouts title on the same card.",
            q_ld="Was Gail Kim the first woman in the TNA Hall of Fame?",
            a_ld="Yes. Gail Kim was inducted into the TNA Hall of Fame at Bound for Glory on "
                 "October 2, 2016, the first woman to receive the honor."),
        dict(
            q="Why did TNA fire Gail Kim?",
            a="TNA fired her on March 25, 2025, ending 14 years in her second run. Wrestling Inc. "
              "reported the cut as part of a restructuring to save money and change creative "
              "direction. In early 2026 TNA's parent, Anthem, sued her in Nashville Chancery Court "
              "to have her declared an independent contractor after she raised possible "
              "whistleblower and civil rights claims. Mediation was set for June 24, 2026, and no "
              "outcome had been reported as of November 9, 2026.",
            q_ld="Why did TNA fire Gail Kim?",
            a_ld="TNA released Gail Kim on March 25, 2025 in what Wrestling Inc. described as a "
                 "restructuring to save money and change creative direction. In early 2026 "
                 "Anthem Wrestling Exhibitions sued her in Nashville Chancery Court seeking a "
                 "declaration that she was an independent contractor. Mediation was scheduled for "
                 "June 24, 2026, and no outcome was reported as of November 9, 2026."),
        dict(
            q="When was Gail Kim's last match?",
            a="September 9, 2023, at the Impact 1000 tapings in White Plains, New York, aired "
              "September 21. Many profiles give April 28, 2019, her loss to Tessa Blanchard at "
              "Rebellion, but the 2023 tag came later.",
            q_ld="When was Gail Kim's last match?",
            a_ld="Gail Kim's last documented match was a ten-Knockout tag win at the Impact 1000 "
                 "tapings on September 9, 2023, which aired on September 21, 2023."),
        dict(
            q="Who is Gail Kim married to?",
            a="Celebrity chef Robert Irvine. They met on the set of Dinner: Impossible and married "
              "on May 11, 2012.",
            q_ld="Who is Gail Kim married to?",
            a_ld="Gail Kim is married to celebrity chef Robert Irvine. They met on Dinner: "
                 "Impossible and married on May 11, 2012."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Gail Kim-Irvine"),
        dict(label="Born", value="February 20, 1977", sub="Toronto, Ontario, Canada &middot; age 49"),
        dict(label="Billed from", value="Tampa, Toronto or Korea", sub="varied by promotion"),
        dict(label="Height", value="5&#8242;4&#8243;", sub="163 cm &middot; as billed"),
        dict(label="Weight", value="121 lb", sub="55 kg &middot; as billed"),
        dict(label="Trained by", value="Ron Hutchison", sub="School of Pro Wrestling, Toronto"),
        dict(label="Debut", value="December 2000", sub="as La Felina, Apocalypse Wrestling Federation"),
        dict(label="Last match", value="September 9, 2023",
             sub="W, Team Over, Impact 1000 &middot; aired September 21"),
        dict(label="Finisher", value="Eat Defeat"),
        dict(label="Women's world titles", value="8",
             sub="1 WWE Women's + 7 TNA Knockouts"),
        dict(label="Hall of Fame", value="TNA 2016", sub="the first woman inducted"),
        dict(label="Also known as", value="La Felina &middot; Queen of the Knockouts"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1977-02-20",
    bornplace="Toronto, Ontario, Canada",
    nationality="Canada",
    alumni="Ryerson University",
    height_cm=163,
    weight_kg=55,
    ld=dict(
        alternateName=["Gail Kim-Irvine", "La Felina", "Queen of the Knockouts"],
        award=["WWE Women's Championship (1 reign, 2003)",
               "TNA Knockouts Championship (7 reigns, 2007-2017, inaugural champion)",
               "TNA Knockouts Tag Team Championship (1 reign, with Madison Rayne, 2011-2012)",
               "TNA Hall of Fame (2016, first woman)",
               "Canadian Pro-Wrestling Hall of Fame (2025)",
               "Women's Wrestling Hall of Fame (2026)",
               "PWI Female 50 No. 1 (2012)",
               "PWI Stanley Weston Award (2024)"],
        knowsAbout=["Professional wrestling", "Women's wrestling", "WWE", "TNA Wrestling",
                    "Wrestling production"],
        description="Gail Kim is a Canadian-American retired professional wrestler. She won the "
                    "WWE Women's Championship in her debut match in 2003, became the first TNA "
                    "Knockouts Champion in 2007, held that title a record seven times for a record "
                    "711 days, and in 2016 became the first woman inducted into the TNA Hall of "
                    "Fame. She later worked as a TNA producer until her release in March 2025.",
        sameAs=["https://en.wikipedia.org/wiki/Gail_Kim"],
    ),
)
