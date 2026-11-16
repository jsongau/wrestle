# -*- coding: utf-8 -*-
"""Jordynne Grace - dossier data.

Compiled November 16, 2026, from data/jordynne-grace.md (every fact there carries
a URL). New page, nothing harvested. She is on the SmackDown roster but has been
off TV since a June 18, 2026 Main Event loss to Kiana James. A tag team return
with Ivy Nile ("Iron Built") was reported in September and had not happened as of
the October 22, 2026 report. The "now" fields say exactly that.

Deliberate omissions:
  * No Signature section. No star rating for any of her matches was verified.
  * No walk-out band. "Fire Def Rebel" was her TNA theme and WWE replaced it;
    the WWE theme title and a streaming link were not verified.
  * No social links. Handles were not verified in an opened source.
  * Shimmer and RISE's Phoenix title: not verified in any source, so absent.
  * No 2012 debut row: the MPX debut opponent is not in the source.
  * world_titles="3" counts the three TNA/Impact Knockouts World title reigns.
    She has won no WWE or NXT title.
  * No career win-loss total. record.total is the row count.
"""

ROWS = [
    # ---- Independents
    dict(result="L", date="2018-09-01", promo="INDIE", landmark=True, type="tag",
         event="All In", opponent="Over the Budget Battle Royal field",
         stip="The only woman of 19, eliminated Brian Cage, eliminated by Bully Ray", title=""),
    dict(result="L", date="2018-10-28", promo="INDIE",
         event="Women's Wrestling Revolution", opponent="Jazz",
         stip="Singles, title match", title="NWA World Women's Championship"),
    # ---- Impact / TNA
    dict(result="W", date="2018-11-08", promo="TNA",
         event="Impact!", opponent="Katarina",
         stip="Impact debut", title=""),
    dict(result="W", date="2019-03-15", promo="TNA",
         event="Impact!", opponent="Tessa Blanchard",
         stip="No. 1 contender's match", title=""),
    dict(result="W", date="2019-03-29", promo="TNA",
         event="Against All Odds 2019", opponent="Taya Valkyrie",
         stip="Wins by count-out, title does not change hands", title="Impact Knockouts Championship"),
    dict(result="L", date="2019-04-28", promo="TNA",
         event="Rebellion 2019", opponent="Taya Valkyrie",
         stip="Singles, title rematch", title="Impact Knockouts Championship"),
    dict(result="L", date="2020-01-12", promo="TNA", type="tag",
         event="Hard To Kill 2020", opponent="Taya Valkyrie & ODB",
         stip="Three-way title match", title="Impact Knockouts Championship"),
    dict(result="W", date="2020-01-18", promo="TNA", landmark=True,
         event="Impact! (aired February 11)", opponent="Taya Valkyrie",
         stip="Singles, first Knockouts title", title="Impact Knockouts Championship"),
    dict(result="W", date="2020-02-22", promo="TNA",
         event="Sacrifice 2020", opponent="Havok",
         stip="Singles, title defense", title="Impact Knockouts Championship"),
    dict(result="L", date="2020-07-18", promo="TNA", landmark=True,
         event="Slammiversary 2020", opponent="Deonna Purrazzo",
         stip="Singles, the 182-day reign ends", title="Impact Knockouts Championship"),
    dict(result="L", date="2020-08-25", promo="TNA",
         event="Emergence 2020", opponent="Deonna Purrazzo",
         stip="Iron Man match, 2 falls to 1", title="Impact Knockouts Championship"),
    dict(result="L", date="2020-10-03", promo="TNA",
         event="Victory Road 2020", opponent="Tenille Dashwood",
         stip="Singles", title=""),
    dict(result="W", date="2021-04-25", promo="TNA", landmark=True, type="tag",
         event="Rebellion 2021", opponent="Fire 'N Flava",
         stip="With Rachael Ellering, title change", title="Impact Knockouts Tag Team Championship"),
    dict(result="L", date="2021-05-15", promo="TNA", type="tag",
         event="Under Siege 2021", opponent="Fire 'N Flava",
         stip="With Rachael Ellering, the reign ends", title="Impact Knockouts Tag Team Championship"),
    dict(result="W", date="2021-10-23", promo="TNA", landmark=True, type="tag",
         event="Bound for Glory 2021",
         opponent="Chelsea Green, Crazzy Steve, Fallah Bahh, John Skyler & Madison Rayne",
         stip="Six-way tournament final, inaugural champion, completes the Knockouts Triple Crown",
         title="Impact Digital Media Championship"),
    dict(result="L", date="2022-01-21", promo="TNA",
         event="Impact! (aired February 3)", opponent="Matt Cardona",
         stip="Singles, the 90-day reign ends", title="Impact Digital Media Championship"),
    dict(result="W", date="2022-06-19", promo="TNA", landmark=True, type="tag",
         event="Slammiversary 2022", opponent="Queen of the Mountain field",
         stip="Inaugural Queen of the Mountain match, second Knockouts title",
         title="Impact Knockouts World Championship"),
    dict(result="W", date="2022-10-07", promo="TNA",
         event="Bound for Glory 2022", opponent="Masha Slamovich",
         stip="Singles, title defense", title="Impact Knockouts World Championship"),
    dict(result="W", date="2022-11-18", promo="TNA",
         event="Over Drive 2022", opponent="Masha Slamovich",
         stip="Last Knockout Standing match", title="Impact Knockouts World Championship"),
    dict(result="L", date="2023-01-13", promo="TNA", landmark=True,
         event="Hard To Kill 2023", opponent="Mickie James",
         stip="Title vs. Career, the 208-day reign ends", title="Impact Knockouts World Championship"),
    dict(result="W", date="2023-09-08", promo="TNA",
         event="Victory Road 2023", opponent="Deonna Purrazzo",
         stip="Return match, first win over Purrazzo", title=""),
    dict(result="W", date="2023-10-21", promo="TNA", landmark=True, type="tag",
         event="Bound for Glory 2023", opponent="Call Your Shot Gauntlet field",
         stip="Last eliminates Bully Ray, first woman to win it", title=""),
    dict(result="W", date="2024-01-13", promo="TNA", landmark=True,
         event="Hard To Kill 2024", opponent="Trinity",
         stip="Singles, first TNA show after the rebrand, third reign",
         title="TNA Knockouts World Championship"),
    # ---- WWE crossover as TNA champion
    dict(result="L", date="2024-01-27", promo="WWE", landmark=True, type="tag",
         event="Royal Rumble 2024", opponent="Women's Royal Rumble field",
         stip="Entered No. 5 as TNA champion, eliminated by Bianca Belair", title=""),
    dict(result="W", date="2024-06-04", promo="NXT",
         event="NXT", opponent="Stevie Turner",
         stip="First NXT match, won with the Juggernaut Driver", title=""),
    dict(result="L", date="2024-06-09", promo="NXT", landmark=True,
         event="NXT Battleground 2024", opponent="Roxanne Perez",
         stip="Singles, Perez retains with Pop Rox", title="NXT Women's Championship"),
    dict(result="W", date="2024-07-20", promo="TNA",
         event="Slammiversary 2024", opponent="Ash by Elegance",
         stip="Singles, title defense", title="TNA Knockouts World Championship"),
    dict(result="W", date="2024-09-13", promo="TNA",
         event="Victory Road 2024", opponent="Wendy Choo",
         stip="Singles, title defense", title="TNA Knockouts World Championship"),
    dict(result="L", date="2024-10-26", promo="TNA", landmark=True,
         event="Bound for Glory 2024", opponent="Masha Slamovich",
         stip="Singles, the 287-day reign ends, TNA Match of the Year",
         title="TNA Knockouts World Championship"),
    dict(result="L", date="2024-11-29", promo="TNA",
         event="Turning Point 2024", opponent="Masha Slamovich",
         stip="Two out of three falls rematch", title="TNA Knockouts World Championship"),
    dict(result="L", date="2025-01-19", promo="TNA", landmark=True,
         event="Genesis 2025", opponent="Tessa Blanchard",
         stip="Singles, her last TNA match", title=""),
    # ---- WWE / NXT
    dict(result="L", date="2025-02-01", promo="WWE", type="tag",
         event="Royal Rumble 2025", opponent="Women's Royal Rumble field",
         stip="Entered No. 19, eliminated Jaida Parker, eliminated by Giulia", title=""),
    dict(result="L", date="2025-04-19", promo="NXT", type="tag",
         event="NXT Stand & Deliver 2025", opponent="Stephanie Vaquer, Giulia & Jaida Parker",
         stip="Four-way, Vaquer pins Parker", title="NXT Women's Championship"),
    dict(result="W", date="2025-05-06", promo="NXT",
         event="NXT", opponent="Giulia",
         stip="No. 1 contender's match", title=""),
    dict(result="L", date="2025-05-25", promo="NXT", landmark=True,
         event="NXT Battleground 2025", opponent="Stephanie Vaquer",
         stip="Singles, Vaquer retains with the Spiral Tap", title="NXT Women's Championship"),
    dict(result="L", date="2025-07-13", promo="WWE",
         event="Evolution 2025", opponent="Jacy Jayne",
         stip="Title match, ally Blake Monroe turns on her", title="NXT Women's Championship"),
    dict(result="L", date="2025-08-24", promo="NXT",
         event="NXT Heatwave 2025", opponent="Blake Monroe",
         stip="Singles", title=""),
    dict(result="W", date="2025-09-27", promo="NXT", landmark=True,
         event="NXT No Mercy 2025", opponent="Blake Monroe",
         stip="Weaponized Steel Cage match, ends the feud", title=""),
    dict(result="W", date="2026-01-09", promo="WWE", landmark=True,
         event="SmackDown", opponent="Alba Fyre",
         stip="Main roster debut, torture rack bomb", title=""),
    dict(result="L", date="2026-04-17", promo="WWE",
         event="SmackDown", opponent="Tiffany Stratton",
         stip="No. 1 contender's match for the Women's United States title", title=""),
    dict(result="L", date="2026-06-18", promo="WWE",
         event="Main Event", opponent="Kiana James",
         stip="Singles, her last match as of November 16, 2026", title=""),
]

DATA = dict(
    slug="jordynne-grace",
    name="Jordynne Grace",
    realname="Patricia Parker",
    epithet="The Forever TNA Champion",
    hook="Record & Titles",
    art="jordynne-grace",

    meta_desc=("Jordynne Grace: three-time TNA Knockouts World Champion with 677 days at the top, the "
               "first Knockouts Triple Crown winner, inaugural Digital Media Champion, 2024 Royal "
               "Rumble entrant and now on WWE SmackDown. Full sourced record and career."),
    og_desc=("Three Knockouts World title reigns, 677 days, the first Knockouts Triple Crown and the "
             "first woman to win Call Your Shot. Sourced record, titles and career."),
    tw_desc="Jordynne Grace: 3x TNA Knockouts World Champion, first Knockouts Triple Crown, now on SmackDown.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2012",
    height_imp="5&#8242;3&#8243;",
    weight_lb="150",
    world_titles="3",
    vitals_tagline="The Forever TNA Champion",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="TNA", title="TNA Wrestling", sub="Where she held the Knockouts title three times",
             tag="Visit", href="/promotions/tna/"),
        dict(ic="NXT", title="NXT Battleground 2025", sub="Her title shot against Stephanie Vaquer",
             tag="Read", href="https://www.wwe.com/shows/nxtple/battleground-2025/article/results"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Jordynne_Grace"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Knockouts World Champion &middot; Knockouts Triple Crown &middot; SmackDown",
    hero_tag="Austin, Texas &middot; <em>Independents &middot; Impact &middot; TNA &middot; NXT &middot; WWE &middot; 2012&ndash;present</em>",
    now_label="NOW",
    now_bold="SmackDown roster",
    now_tail=(" &middot; off TV since a June 18, 2026 loss on Main Event; a tag team return with Ivy "
              "Nile was reported but had not aired as of October 22, 2026"),
    hstats=[
        dict(value="3",   x=True,  label="Knockouts World reigns"),
        dict(value="677", x=False, label="Days as Knockouts Champion"),
        dict(value="1st", x=False, label="Knockouts Triple Crown"),
        dict(value="1st", x=False, label="Woman to win Call Your Shot"),
    ],
    ghost_link="From Texas powerlifter to the second-longest Knockouts champion ever",
    vlabel="Est. 2012 &middot; Austin, Texas",
    mono="JG",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Jordynne Grace</b> spent 677 days as Knockouts Champion across three reigns. Only Gail "
        "Kim, with 711 days over seven reigns, has more. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">677</span>'
        '<span class="pull-cap">combined days as Knockouts Champion, second all time behind Gail Kim</span></span>'
        "She was also the first Knockouts Triple Crown winner, the first Digital Media Champion, the "
        "first Queen of the Mountain and the first woman to win the Call Your Shot Gauntlet. When she "
        "left in January 2025, TNA handed her a signed belt and called her the Forever TNA Champion.",

        "Two corrections to the common retelling. First, she has never held the NXT Women's "
        "Championship. She challenged Roxanne Perez in 2024 and <b>Stephanie Vaquer</b> in 2025 and "
        "lost both times. Second, Perez beat her clean at Battleground 2024 with Pop Rox. The "
        "attempted belt theft by Tatum Paxley and Ash by Elegance did not decide that match.",

        "She was born Patricia Parker on March 5, 1996, in Austin, Texas. Before wrestling took over "
        "she set WNPF Georgia state and national powerlifting records at 165 pounds, including a 355 "
        "pound deadlift. She debuted on September 22, 2012. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">No. 5</span>'
        '<span class="pull-cap">her entry number in the 2024 Royal Rumble, as the reigning TNA Knockouts World Champion</span></span>'
        "In 2018 she was the only woman in the All In battle royal, and Impact signed her that "
        "October. Her first Knockouts reign started in January 2020. The second came from the "
        "first Queen of the Mountain match in 2022. The third began at Hard To Kill 2024, the first "
        "show under the TNA name. Two weeks later she entered the Royal Rumble as TNA's champion.",

        "WWE signed her in January 2025. She worked NXT for a year, ending a feud with Blake Monroe "
        "in a cage at No Mercy. She joined SmackDown on January 9, 2026 and beat Alba Fyre the same "
        "night, with Chelsea Green and Jade Cargill both in the picture. An ankle injury in March "
        "slowed her down. As of November 16, 2026 she has not wrestled since a June 18 Main Event "
        "loss to Kiana James. A tag team with Ivy Nile was reported in September but had not "
        "debuted.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["INDIE", "TNA", "NXT", "WWE"],
        promo_labels={"INDIE": "Independents", "TNA": "Impact / TNA", "NXT": "NXT", "WWE": "WWE"},
        stats=[
            ("3&times;", "Knockouts World"),
            ("1&times;", "Knockouts Tag"),
            ("1&times;", "Digital Media"),
            ("677",      "Days as Knockouts Champion"),
            ("2",        "Royal Rumbles"),
            ("0",        "WWE or NXT titles"),
        ],
        lead=("Forty-one documented bouts. This is a highlight set, not a career count: title changes, "
              "key defenses, Royal Rumbles, NXT title shots, and her first and latest matches. Only "
              "bouts with a sourced date and opponent are listed. No career win-loss total is "
              "published because none was verified. Filter by promotion or match type, tap a column "
              "header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "Knockouts World reigns"),
            ("677", "Total days"),
            ("1st", "Knockouts Triple Crown"),
            ("1st", "Digital Media Champion"),
        ],
        lead=("All of her major gold came in Impact and TNA. Reign lengths are computed from the "
              "dates in the sources and match F4W's 677-day total. She has won no WWE or NXT title."),
        rows=[
            dict(ic="K", name="TNA Knockouts World Championship", count="3",
                 sub="January 18 &ndash; July 18, 2020 (182 days, from Taya Valkyrie, to Deonna "
                     "Purrazzo) &middot; June 19, 2022 &ndash; January 13, 2023 (208 days, Queen of the "
                     "Mountain, to Mickie James) &middot; January 13 &ndash; October 26, 2024 (287 "
                     "days, from Trinity, to Masha Slamovich) &middot; <b>677 days</b>"),
            dict(ic="T", name="Impact Knockouts Tag Team Championship", count="1",
                 sub="With Rachael Ellering &middot; April 25 &ndash; May 15, 2021 &middot; won from and "
                     "lost to Fire 'N Flava"),
            dict(ic="D", name="Impact Digital Media Championship", count="1",
                 sub="Inaugural champion &middot; October 23, 2021 &ndash; January 21, 2022 (aired "
                     "February 3) &middot; won a six-way final at Bound for Glory, lost to Matt Cardona "
                     "&middot; 90 days"),
            dict(ic="3", name="Knockouts Triple Crown", count="1st",
                 sub="Completed at Bound for Glory 2021 with the Digital Media title"),
            dict(ic="Q", name="Queen of the Mountain", count="2022",
                 sub="The inaugural match, Slammiversary, June 19, 2022"),
            dict(ic="C", name="Call Your Shot Gauntlet", count="2023",
                 sub="Bound for Glory, October 21, 2023 &middot; last eliminated Bully Ray &middot; "
                     "first woman to win it"),
            dict(ic="P", name="Progress World Women's Championship", count="1",
                 sub="Plus the 2019 Revelations of Divine Love tournament"),
            dict(ic="I", name="Other independent titles", count="9",
                 sub="WSW Women's (2, inaugural), BCP ICONS, BLP Heavyweight, LCW Vixen, PWM Women's, "
                     "WSU Spirit, Zelo Pro Women's, and LOUIS Ladies Tag with Nina Monet"),
            dict(ic="Y", name="TNA year-end awards", count="4",
                 sub="Knockouts Tag Team of the Year 2021 (with Ellering) &middot; Knockout of the "
                     "Year 2022 and 2024 &middot; Match of the Year 2024, vs. Masha Slamovich"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="She has mostly worked alone. These are the partnerships on the record.",
        cards=[
            dict(era="Independents &middot; 2017&ndash;2018",
                 name="Team PAWG",
                 members="Jordynne Grace, LuFisto",
                 desc="A tag team mainly seen in Beyond Wrestling in the year before Impact signed "
                      "her."),
            dict(era="Impact &middot; 2021",
                 name="Grace and Jazz",
                 members="Jordynne Grace, Jazz",
                 desc="Jazz beat her for the NWA World Women's Championship in 2018. Three years later "
                      "they teamed in Impact, and Grace partnered Jazz in her final match before "
                      "retirement in April 2021."),
            dict(era="Impact &middot; 2021",
                 name="Grace and Rachael Ellering",
                 members="Jordynne Grace, Rachael Ellering",
                 desc="Won the Knockouts Tag Team Championship from Fire 'N Flava at Rebellion on April "
                      "25, 2021 and lost it back on May 15. Named TNA's Knockouts Tag Team of the Year."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One ring name since 2012. Three chapters under it.",
        cards=[
            dict(mono="IN", era="Independents &middot; 2012&ndash;2018", name="Jordynne Grace, indie powerhouse",
                 desc="A powerlifter turned wrestler who held titles across the U.S. indies and Progress "
                      "in England, and the only woman in the All In battle royal."),
            dict(mono="KO", era="Impact &amp; TNA &middot; 2018&ndash;2025", name="The Forever TNA Champion",
                 desc="Three Knockouts World reigns, the first Triple Crown, and the honorific TNA gave "
                      "her on the way out after Genesis 2025."),
            dict(mono="JG", era="NXT &amp; WWE &middot; 2025&ndash;present", name="Jordynne Grace, WWE",
                 desc="Introduced with the Juggernaut Driver and a new entrance theme in place of her "
                      "TNA song \"Fire Def Rebel.\" On SmackDown since January 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Powerlifter, indie worker, TNA's most decorated Knockout of her era, then WWE.",
        rows=[
            dict(year="2012", title="Debut",
                 desc="Debuts at an MPX event on September 22, 2012, trained by Mr. B and Papa Don "
                      "George de la Isla."),
            dict(year="2017", title="Team PAWG",
                 desc="Teams with LuFisto, mainly in Beyond Wrestling, and wins the Women's Wrestling "
                      "Revolution Tournament for Tomorrow."),
            dict(year="2018", title="All In, then Impact",
                 desc="The only woman in the All In battle royal on September 1. Loses to Jazz for the "
                      "NWA World Women's title on October 28. Signs with Impact and debuts November 8."),
            dict(year="2019", title="Contender",
                 desc="Beats Tessa Blanchard for a title shot and wrestles Taya Valkyrie twice for the "
                      "Knockouts Championship. Wins the Progress Revelations of Divine Love tournament."),
            dict(year="2020", title="First Knockouts reign",
                 desc="Wins the title from Valkyrie on January 18 and loses it to Deonna Purrazzo at "
                      "Slammiversary on July 18, after 182 days. Marries Jonathan Gresham in September."),
            dict(year="2021", title="Triple Crown",
                 desc="Wins the Knockouts Tag Team title with Rachael Ellering on April 25. Becomes the "
                      "first Digital Media Champion at Bound for Glory on October 23, completing the "
                      "first Knockouts Triple Crown."),
            dict(year="2022", title="Queen of the Mountain",
                 desc="Loses the Digital Media title to Matt Cardona. Wins the first Queen of the "
                      "Mountain match at Slammiversary on June 19 for her second Knockouts reign."),
            dict(year="2023", title="Title vs. Career, then Call Your Shot",
                 desc="Loses the title to Mickie James on January 13. Leaves when her contract expires, "
                      "returns in September, beats Purrazzo, and wins Call Your Shot at Bound for Glory "
                      "on October 21."),
            dict(year="2024", title="Champion in two companies' rings",
                 desc="Beats Trinity at Hard To Kill on January 13. Enters the Royal Rumble at No. 5 "
                      "on January 27. Challenges Roxanne Perez at NXT Battleground in June. Loses the "
                      "title to Masha Slamovich at Bound for Glory on October 26, after 287 days."),
            dict(year="2025", title="WWE and NXT",
                 desc="Loses to Tessa Blanchard in her last TNA match on January 19 and signs with WWE. "
                      "Enters the Royal Rumble at No. 19. Loses NXT title shots to Stephanie Vaquer and "
                      "Jacy Jayne, then beats Blake Monroe in a cage at No Mercy."),
            dict(year="2026", title="SmackDown",
                 desc="Joins SmackDown on January 9 and beats Alba Fyre. Hurts her ankle in March, "
                      "returns in April, and has not wrestled since a June 18 Main Event loss."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The women who shaped her record.",
        cards=[
            dict(name="Deonna Purrazzo",
                 desc="Ended her first Knockouts reign at Slammiversary 2020 and beat her again in an "
                      "Iron Man match that August. Grace finally beat her at Victory Road 2023."),
            dict(name="Masha Slamovich",
                 desc="Grace beat her twice in 2022 defenses. Slamovich took the title at Bound for "
                      "Glory 2024 in TNA's Match of the Year and won the two out of three falls "
                      "rematch."),
            dict(name="Taya Valkyrie",
                 desc="Three title matches in 2019 and early 2020 ended without the belt. The fourth, "
                      "on January 18, 2020, gave Grace her first Knockouts reign."),
            dict(name="Mickie James",
                 desc="Took the Knockouts World Championship from her at Hard To Kill 2023 in a Title "
                      "vs. Career match, ending a 208-day reign."),
            dict(name="Blake Monroe",
                 desc="An NXT ally who turned on her during the Evolution 2025 title match. Monroe won "
                      "at Heatwave. Grace ended it in a Weaponized Steel Cage at No Mercy."),
            dict(name="Stephanie Vaquer",
                 desc="Beat her in a four-way at Stand &amp; Deliver 2025 and one on one at "
                      "Battleground, both for the NXT Women's Championship."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="A short list. Only what was verified is here.",
        rows=[
            dict(when="2025&ndash;2026", title="WWE 2K series", kind="Game",
                 desc="Listed on the WWE 2K25 and WWE 2K26 rosters, with a Juggernaut Grace alternate "
                      "in 2K26. Single fan-database source."),
            dict(when="2023", title="Heels", kind="TV",
                 desc="An uncredited role as a Dystopia wrestler in the Starz drama."),
            dict(when="Before 2018", title="Powerlifting", kind="Sport",
                 desc="WNPF Georgia state and national records at 165 pounds: 320 pound squat, 210 "
                      "pound bench, 355 pound deadlift."),
            dict(when="2026", title="Fitness competition", kind="Sport",
                 desc="Competed in a fitness event while off WWE television."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Firsts and totals, stated the way the sources state them.",
        stats=[
            ("677", "Knockouts title days"),
            ("1st", "Knockouts Triple Crown"),
            ("No. 2", "PWI Women's 250, 2024"),
        ],
        rows=[
            dict(name="Second-longest combined Knockouts title run",
                 sub="677 days across three reigns. Gail Kim holds the record with 711 across seven."),
            dict(name="First Knockouts Triple Crown winner",
                 sub="Knockouts, Knockouts Tag and Digital Media titles, completed October 23, 2021."),
            dict(name="Three inaugural wins",
                 sub="First Digital Media Champion (2021), first Queen of the Mountain winner (2022), "
                     "first woman to win Call Your Shot (2023)."),
            dict(name="Only woman in the All In battle royal",
                 sub="September 1, 2018. She eliminated Brian Cage."),
            dict(name="Ranked",
                 sub="PWI Women's 250 No. 2 (2024), PWI Women's 150 No. 6 (2022), ESPN's 30 under 30 "
                     "No. 24 (2023)."),
        ],
        footnote=("No career win-loss total is published. None was verified. Height and weight are "
                  "billed figures. Reign lengths are computed from sourced start and end dates."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Jordynne_Grace"),
        dict(k="Wikipedia", v="TNA Digital Media Championship",
             href="https://en.wikipedia.org/wiki/TNA_Digital_Media_Championship"),
        dict(k="F4W", v="TNA names her the Forever TNA Champion, January 2025",
             href="https://www.f4wonline.com/news/impact-wrestling/tna-wrestling-honors-jordynne-grace-after-genesis-declares-her-forever-champ"),
        dict(k="WWE.com", v="NXT Battleground 2025 results",
             href="https://www.wwe.com/shows/nxtple/battleground-2025/article/results"),
        dict(k="Fightful", v="Joins SmackDown and beats Alba Fyre, January 2026",
             href="https://www.fightful.com/?p=281007"),
        dict(k="Fightful", v="Planned return with Ivy Nile, September 2026",
             href="https://www.fightful.com/wrestling-news/jordynne-grace-ivy-nile-are-planned-to-return-to-wwe-tv-as-a-team"),
        dict(k="Bleacher Report", v="Status and contract, October 2026",
             href="https://bleacherreport.com/articles/25518880-backstage-wwe-and-aew-rumors-jordynne-grace-new-level-and-more"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times was Jordynne Grace Knockouts Champion?",
            a="Three. January 18 to July 18, 2020 (182 days), June 19, 2022 to January 13, 2023 (208 "
              "days), and January 13 to October 26, 2024 (287 days). That is 677 days in all.",
            q_ld="How many times was Jordynne Grace TNA Knockouts World Champion?",
            a_ld="Jordynne Grace held the Impact and TNA Knockouts World Championship three times: from "
                 "January 18 to July 18, 2020, from June 19, 2022 to January 13, 2023, and from January "
                 "13 to October 26, 2024. The three reigns total 677 days."),
        dict(
            q="Who has held the Knockouts title longer than Jordynne Grace?",
            a="Only Gail Kim, with 711 combined days across seven reigns. Grace is second with 677 across "
              "three.",
            q_ld="Who has the most combined days as Knockouts Champion?",
            a_ld="Gail Kim has the most combined days as Knockouts Champion, 711 across seven reigns. "
                 "Jordynne Grace is second with 677 days across three reigns."),
        dict(
            q="What is the Knockouts Triple Crown, and who won it first?",
            a="Holding the Knockouts, Knockouts Tag Team and Digital Media titles. Jordynne Grace was the "
              "first to do it, when she won the inaugural Digital Media Championship at Bound for Glory "
              "on October 23, 2021.",
            q_ld="Who was the first Knockouts Triple Crown winner?",
            a_ld="Jordynne Grace was the first Knockouts Triple Crown winner. She completed it on October "
                 "23, 2021 at Bound for Glory by winning the inaugural Impact Digital Media "
                 "Championship, having already held the Knockouts and Knockouts Tag Team titles."),
        dict(
            q="Was Jordynne Grace in the Royal Rumble?",
            a="Twice. In 2024 she entered at No. 5 while TNA Knockouts World Champion and was eliminated "
              "by Bianca Belair. In 2025, newly signed by WWE, she entered at No. 19, eliminated Jaida "
              "Parker and was eliminated by Giulia.",
            q_ld="Was Jordynne Grace in the WWE Royal Rumble?",
            a_ld="Yes. Jordynne Grace entered the 2024 Women's Royal Rumble at No. 5 as the TNA Knockouts "
                 "World Champion and was eliminated by Bianca Belair. She entered the 2025 Women's Royal "
                 "Rumble at No. 19 and was eliminated by Giulia."),
        dict(
            q="Has Jordynne Grace won a title in WWE or NXT?",
            a="No. She lost NXT Women's Championship matches to Roxanne Perez (June 9, 2024), Stephanie "
              "Vaquer (a four-way on April 19, 2025 and a singles match on May 25, 2025) and Jacy Jayne "
              "(Evolution, July 13, 2025).",
            q_ld="Has Jordynne Grace won a WWE or NXT championship?",
            a_ld="No. As of November 16, 2026 Jordynne Grace has not won a WWE or NXT title. She lost NXT "
                 "Women's Championship matches to Roxanne Perez in 2024 and to Stephanie Vaquer and Jacy "
                 "Jayne in 2025."),
        dict(
            q="When did Jordynne Grace sign with WWE?",
            a="Her signing was reported on January 27, 2025, eight days after her last TNA match, a loss "
              "to Tessa Blanchard at Genesis. She appeared in the Royal Rumble on February 1 and joined "
              "SmackDown on January 9, 2026.",
            q_ld="When did Jordynne Grace sign with WWE?",
            a_ld="Jordynne Grace's WWE signing was reported on January 27, 2025, after her final TNA match "
                 "on January 19, 2025. She worked in NXT and joined the SmackDown roster on January 9, "
                 "2026."),
        dict(
            q="What is Jordynne Grace doing now?",
            a="She is under WWE contract on SmackDown, signed through 2029, but has not wrestled since "
              "losing to Kiana James on the June 18, 2026 Main Event. A tag team return with Ivy Nile was "
              "reported in September. As of October 22, 2026 it had not aired.",
            q_ld="Is Jordynne Grace still in WWE?",
            a_ld="Yes. Jordynne Grace is on the WWE SmackDown roster and is reported to be signed through "
                 "2029. Her last match was on the June 18, 2026 episode of Main Event. A planned tag team "
                 "return with Ivy Nile had not aired as of October 22, 2026."),
        dict(
            q="Who beat Jordynne Grace for her last Knockouts title?",
            a="Masha Slamovich, at Bound for Glory on October 26, 2024, ending a 287-day reign. TNA named "
              "it the 2024 Match of the Year. Slamovich also won the rematch at Turning Point.",
            q_ld="Who did Jordynne Grace lose the TNA Knockouts World Championship to in 2024?",
            a_ld="Jordynne Grace lost the TNA Knockouts World Championship to Masha Slamovich at Bound for "
                 "Glory on October 26, 2024, ending a 287-day reign. The match was TNA's 2024 Match of "
                 "the Year."),
        dict(
            q="What is Jordynne Grace's real name?",
            a="Patricia Parker, Patricia Gresham by marriage. She was born March 5, 1996, in Austin, Texas, "
              "and married wrestler Jonathan Gresham in September 2020.",
            q_ld="What is Jordynne Grace's real name?",
            a_ld="Jordynne Grace's real name is Patricia Forrest Parker, and her married name is Patricia "
                 "Gresham. She was born on March 5, 1996 in Austin, Texas."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Patricia Parker", sub="Patricia Gresham by marriage"),
        dict(label="Born", value="March 5, 1996", sub="Austin, Texas &middot; age 30"),
        dict(label="Height", value="5&#8242;3&#8243;", sub="160 cm (billed)"),
        dict(label="Weight", value="150 lb", sub="68 kg (billed)"),
        dict(label="Debut", value="September 22, 2012", sub="MPX"),
        dict(label="Trained by", value="Mr. B &middot; Papa Don George de la Isla"),
        dict(label="WWE debut", value="January 27, 2024", sub="Royal Rumble, as TNA champion"),
        dict(label="Finisher", value="Juggernaut Driver"),
        dict(label="Status", value="SmackDown", sub="off TV since June 18, 2026"),
        dict(label="Also known as", value="The Forever TNA Champion"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1996-03-05",
    bornplace="Austin, Texas, U.S.",
    nationality="United States",
    height_cm=160,
    weight_kg=68,
    ld=dict(
        alternateName=["Patricia Parker", "Patricia Gresham", "The Forever TNA Champion"],
        award=["TNA Knockouts World Championship (3 reigns, 677 days)",
               "Impact Knockouts Tag Team Championship (1 reign, with Rachael Ellering)",
               "Impact Digital Media Championship (1 reign, inaugural)",
               "First Knockouts Triple Crown winner",
               "Queen of the Mountain (2022, inaugural)",
               "Call Your Shot Gauntlet (2023)",
               "Progress World Women's Championship (1 reign)",
               "TNA Knockout of the Year (2022, 2024)",
               "TNA Match of the Year (2024)"],
        knowsAbout=["Professional wrestling", "TNA Wrestling", "Impact Wrestling", "WWE", "NXT",
                    "Powerlifting"],
        description="Jordynne Grace, born Patricia Parker, is an American professional wrestler. She "
                    "held the Impact and TNA Knockouts World Championship three times for 677 days, "
                    "became the first Knockouts Triple Crown winner and the first Digital Media "
                    "Champion, and signed with WWE in 2025. She is on the SmackDown roster.",
        sameAs=["https://en.wikipedia.org/wiki/Jordynne_Grace"],
    ),
)
