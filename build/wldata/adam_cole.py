# -*- coding: utf-8 -*-
"""Adam Cole - dossier data.

Compiled November 9, 2026, FROM data/adam-cole.md (every claim is sourced there).
New page: there was no earlier /wrestlers/adam-cole/ to harvest.

Status was searched, not recalled. As of 2026-11-09 Fightful's injury report
(modified November 5, 2026) lists him "sidelined from action for the foreseeable
future with a concussion-related health issue," no estimated return. His last
documented match is the June 26, 2025 TNT title defense against Josh Alexander.
He relinquished the TNT title before All In: Texas on July 12, 2025. Health is
stated only as reported.

Sections and deliberate omissions:
  * No Signature section. No star rating was verified from an outside source.
    The site's own TakeOver: XXV match page claims Meltzer 5 stars and, wrongly,
    a two-out-of-three-falls stipulation (that was the TakeOver: Toronto rematch,
    August 10, 2019, per Wikipedia). The match page is linked from the overview
    and the reference grid instead of a rated card.
  * No walk-out theme band: no entrance-theme credit was verified this pass.
  * No x_url / ig_url: handles not verified.
  * Slot 10 is "feats": the reign records (CZW junior, PWG, NXT) and firsts.
  * Rows are only included where an exact date and result were sourced. Matches
    with no exact date in the sources opened (TakeOver 36, Stand & Deliver,
    WarGames 2018 and 2020, TakeOver: Phoenix) are in the career text instead.
  * No career win-loss total: none verified. record.total is the honest row count.
  * Research budget: web search ran out after five queries and WebFetch was capped
    near ten calls, so finisher list, billed WWE/AEW measurements and the full
    accolade list are thinner than the Cena bar. Gaps are marked in the .md.
"""

ROWS = [
    # ---- Independents: debut, CZW, PWG
    dict(result="L", date="2008-04-26", promo="IND", landmark=True,
         event="American Championship Pro Wrestling", opponent="Tsunami",
         stip="Singles. Professional debut", title=""),
    dict(result="W", date="2008-05-31", promo="IND",
         event="Eastern Wrestling Alliance", opponent="Alex Colon",
         stip="Singles. First win", title=""),
    dict(result="W", date="2011-04-09", promo="IND", landmark=True,
         event="CZW Best of the Best X", opponent="Tournament field",
         stip="Tournament winner", title=""),
    dict(result="L", date="2011-11-12", promo="IND",
         event="CZW", opponent="Sami Callihan",
         stip="Singles. Ended a record 553-day reign", title="CZW World Junior Heavyweight Championship"),
    dict(result="W", date="2012-12-01", promo="IND", landmark=True,
         event="PWG", opponent="Kevin Steen",
         stip="Singles. Became the longest-reigning PWG champion on January 31, 2014",
         title="PWG World Championship"),
    dict(result="L", date="2014-05-23", promo="IND",
         event="PWG", opponent="Kyle O'Reilly",
         stip="Singles. Ended a 538-day reign", title="PWG World Championship"),
    dict(result="L", date="2017-05-19", promo="IND",
         event="PWG", opponent="Sami Callihan",
         stip="Singles. PWG farewell", title=""),
    # ---- Ring of Honor (and the Wrestle Kingdom 11 ROH title match)
    dict(result="L", date="2009-02-28", promo="ROH",
         event="ROH (dark match)", opponent="John Kerman",
         stip="Singles. ROH debut", title=""),
    dict(result="L", date="2012-01-20", promo="ROH", type="tag",
         event="The Homecoming 2012", opponent="Charlie Haas & Shelton Benjamin",
         stip="Tag, with Kyle O'Reilly", title=""),
    dict(result="W", date="2012-06-29", promo="ROH", landmark=True,
         event="ROH", opponent="Roderick Strong",
         stip="Singles. First ROH title", title="ROH World Television Championship"),
    dict(result="L", date="2013-03-02", promo="ROH",
         event="ROH", opponent="Matt Taven",
         stip="Singles. Ended a 246-day reign", title="ROH World Television Championship"),
    dict(result="W", date="2013-09-20", promo="ROH", landmark=True,
         event="Death Before Dishonor XI", opponent="Tournament field",
         stip="Won the tournament for the vacant title. First ROH World title",
         title="ROH World Championship"),
    dict(result="L", date="2014-06-22", promo="ROH",
         event="ROH", opponent="Michael Elgin",
         stip="Singles. Ended a 275-day reign", title="ROH World Championship"),
    dict(result="W", date="2014-11-08", promo="ROH",
         event="Survival of the Fittest 2014", opponent="Tournament field",
         stip="Tournament winner", title=""),
    dict(result="W", date="2016-08-19", promo="ROH", landmark=True,
         event="Death Before Dishonor XIV", opponent="Jay Lethal",
         stip="Singles. Second ROH World title", title="ROH World Championship"),
    dict(result="L", date="2016-12-02", promo="ROH",
         event="ROH", opponent="Kyle O'Reilly",
         stip="Singles", title="ROH World Championship"),
    dict(result="W", date="2017-01-04", promo="ROH", landmark=True,
         event="Wrestle Kingdom 11, Tokyo Dome", opponent="Kyle O'Reilly",
         stip="Singles on NJPW's biggest show. Third ROH World title", title="ROH World Championship"),
    dict(result="L", date="2017-03-10", promo="ROH", landmark=True,
         event="ROH 15th Anniversary Show, Las Vegas", opponent="Christopher Daniels",
         stip="Singles. Ended his last ROH World reign", title="ROH World Championship"),
    dict(result="L", date="2017-05-12", promo="ROH",
         event="ROH", opponent="Hiroshi Tanahashi",
         stip="Singles. Bullet Club threw him out after this loss", title=""),
    dict(result="L", date="2017-05-14", promo="ROH",
         event="ROH", opponent="Marty Scurll",
         stip="Singles. ROH farewell", title=""),
    # ---- WWE / NXT (2017-2021)
    dict(result="W", date="2017-11-18", promo="WWE", type="tag",
         event="NXT TakeOver: WarGames", opponent="Sanity, The Authors of Pain & Roderick Strong",
         stip="WarGames, with Bobby Fish & Kyle O'Reilly. Date from the source's reference",
         title=""),
    dict(result="L", date="2018-01-28", promo="WWE",
         event="Royal Rumble", opponent="The 2018 Rumble field",
         stip="30-man Royal Rumble, won by Shinsuke Nakamura", title=""),
    dict(result="W", date="2018-04-07", promo="WWE", landmark=True,
         event="NXT TakeOver: New Orleans",
         opponent="EC3, Killian Dain, Lars Sullivan, Ricochet & Velveteen Dream",
         stip="Six-man ladder match. Inaugural champion", title="NXT North American Championship"),
    dict(result="W", date="2018-04-07", promo="WWE", type="tag", landmark=True,
         event="NXT TakeOver: New Orleans", opponent="Pete Dunne & Roderick Strong",
         stip="Dusty Classic final, with Kyle O'Reilly. Strong turned on Dunne",
         title="NXT Tag Team Championship"),
    dict(result="L", date="2018-08-18", promo="WWE",
         event="NXT TakeOver: Brooklyn 4", opponent="Ricochet",
         stip="Singles. Ended a 133-day reign", title="NXT North American Championship"),
    dict(result="W", date="2019-06-01", promo="WWE", landmark=True,
         event="NXT TakeOver: XXV", opponent="Johnny Gargano",
         stip="Singles. Completed the NXT Triple Crown", title="NXT Championship"),
    dict(result="W", date="2019-08-10", promo="WWE", landmark=True,
         event="NXT TakeOver: Toronto", opponent="Johnny Gargano",
         stip="Two out of three falls, 46:41. Singles, street fight, then barbed wire steel cage",
         title="NXT Championship"),
    dict(result="W", date="2020-05-06", promo="WWE",
         event="NXT", opponent="Velveteen Dream",
         stip="Singles", title="NXT Championship"),
    dict(result="W", date="2020-06-07", promo="WWE",
         event="NXT TakeOver: In Your House", opponent="Velveteen Dream",
         stip="Backlot Brawl", title="NXT Championship"),
    dict(result="L", date="2020-07-08", promo="WWE", landmark=True,
         event="The Great American Bash, Night 2", opponent="Keith Lee",
         stip="Winner Take All. Ended the 403-day reign (WWE count)",
         title="NXT Championship"),
    dict(result="L", date="2020-09-08", promo="WWE",
         event="NXT Super Tuesday II", opponent="Finn Balor",
         stip="Singles for the vacant title", title="NXT Championship"),
    # ---- AEW (2021-2025)
    dict(result="L", date="2022-03-06", promo="AEW", landmark=True,
         event="Revolution", opponent="Hangman Page",
         stip="Singles. First AEW World title match", title="AEW World Championship"),
    dict(result="L", date="2022-04-15", promo="AEW",
         event="AEW", opponent="Hangman Page",
         stip="Texas Deathmatch", title=""),
    dict(result="W", date="2022-05-29", promo="AEW", landmark=True,
         event="Double or Nothing", opponent="Samoa Joe",
         stip="Owen Hart Cup final", title="Owen Hart Cup"),
    dict(result="L", date="2023-07-29", promo="AEW", type="tag",
         event="AEW", opponent="FTR",
         stip="Tag, with MJF", title="AEW World Tag Team Championship"),
    dict(result="W", date="2023-08-27", promo="AEW", type="tag", landmark=True,
         event="All In, London", opponent="Aussie Open",
         stip="Tag, with MJF as Better Than You Bay Bay", title="ROH World Tag Team Championship"),
    dict(result="L", date="2024-12-28", promo="AEW",
         event="Worlds End", opponent="MJF",
         stip="Singles. MJF kept the Dynamite Diamond Ring", title=""),
    dict(result="W", date="2025-04-06", promo="AEW", landmark=True,
         event="Dynasty", opponent="Daniel Garcia",
         stip="Singles. First AEW singles title", title="AEW TNT Championship"),
    dict(result="W", date="2025-04-17", promo="AEW",
         event="Collision", opponent="Claudio Castagnoli",
         stip="Open challenge", title="AEW TNT Championship"),
    dict(result="L", date="2025-05-28", promo="AEW",
         event="AEW", opponent="Kyle Fletcher",
         stip="Cole disqualified. He kept the title", title="AEW TNT Championship"),
    dict(result="W", date="2025-06-26", promo="AEW", landmark=True,
         event="Collision", opponent="Josh Alexander",
         stip="Singles. Most recent documented match", title="AEW TNT Championship"),
]

DATA = dict(
    slug="adam-cole",
    name="Adam Cole",
    realname="Austin Kirk Jenkins",
    epithet="The Undisputed Champion",
    hook="Record, Titles & the Undisputed Era",
    art="adam-cole",

    meta_desc=("Adam Cole: three-time ROH World Champion, PWG World Champion, the longest-reigning "
               "NXT Champion at 403 days, Undisputed Era leader and AEW TNT Champion. Sourced "
               "record, titles and his 2026 status."),
    og_desc=("Three ROH World titles, a record CZW junior reign, PWG gold, 403 days as NXT "
             "Champion and the Undisputed Era. The sourced Adam Cole file."),
    tw_desc="Adam Cole: 3 ROH World titles, 403 days as NXT Champion, Undisputed Era. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2008",
    height_imp="6&#8242;0&#8243;",
    weight_lb="200",
    vitals_tagline="The Undisputed Era",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="XXV", title="Cole vs. Gargano", sub="TakeOver: XXV match page", tag="Read",
             href="/matches/adam-cole-vs-gargano-takeover-xxv-2019/"),
        dict(ic="NXT", title="NXT Championship", sub="Title lineage", tag="Read",
             href="/titles/nxt-championship/"),
        dict(ic="2K", title="WWE 2K", sub="Playable in 2K19 and 2K20", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Three-time ROH World Champion &middot; PWG World Champion &middot; 403 days as NXT Champion &middot; AEW TNT Champion",
    hero_tag="Lancaster, Pennsylvania &middot; <em>billed from Panama City, Florida &middot; CZW, PWG, "
             "ROH 2009&ndash;2017, NXT 2017&ndash;2021, AEW 2021&ndash;present</em>",
    now_label="NOW",
    now_bold="Sidelined, AEW",
    now_tail=(" &middot; out since July 2025 with what Fightful calls a concussion-related health "
              "issue; no estimated return date as of November 5, 2026"),
    hstats=[
        dict(value="403", x=False, label="Day NXT Title Reign"),
        dict(value="3",   x=True,  label="ROH World Titles"),
        dict(value="553", x=False, label="Day CZW Junior Reign"),
        dict(value="538", x=False, label="Day PWG Title Reign"),
    ],
    ghost_link="From the CZW Academy to the longest NXT title reign",
    vlabel="Est. 2008 &middot; Lancaster, Pennsylvania",
    mono="AC",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Adam Cole</b> is Austin Kirk Jenkins, born July 5, 1989 in Lancaster, Pennsylvania, and "
        "raised in nearby Manheim. He quit his high school wrestling team as a senior to work and "
        "pay for training, enrolled at the CZW Academy on November 14, 2007, and debuted on April "
        "26, 2008 with a loss to Tsunami. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">553</span>'
        '<span class="pull-cap">days as CZW World Junior Heavyweight Champion, the longest reign in the title&rsquo;s history</span></span>'
        "In CZW he held the World Junior Heavyweight Championship for 553 days, from May 2010 to "
        "November 2011, the longest reign that title has had. In PWG he beat Kevin Steen for the "
        "World Championship on December 1, 2012 and kept it until May 23, 2014.",

        'His home for most of a decade was <a href="/promotions/roh/">Ring of Honor</a>. He won the '
        "ROH Television title in 2012 and then the ROH World Championship three times: a tournament "
        "win on September 20, 2013, a win over Jay Lethal on August 19, 2016, and a win over Kyle "
        "O'Reilly at Wrestle Kingdom 11 in the Tokyo Dome on January 4, 2017. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">ROH World Champion, 2013, 2016 and 2017, the most reigns in the title&rsquo;s history</span></span>'
        "Three reigns is the most anyone has held that title. He joined "
        '<a href="/factions/bullet-club/">Bullet Club</a> on May 8, 2016 and was thrown out on May 12, '
        "2017. Christopher Daniels ended his last reign on March 10, 2017.",

        'He signed with WWE in August 2017 and debuted at <a href="/promotions/nxt/">NXT</a> '
        "TakeOver: Brooklyn III on August 19, forming the group that became The Undisputed Era with "
        "Bobby Fish and Kyle O'Reilly. On April 7, 2018 in New Orleans he won the ladder match to "
        "become the first NXT North American Champion and, with O'Reilly, the 2018 Dusty Classic tag "
        "tournament. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">403</span>'
        '<span class="pull-cap">days as NXT Champion as recognized by WWE, June 1, 2019 to July 8, 2020</span></span>'
        "He beat Johnny Gargano for the "
        '<a href="/titles/nxt-championship/">NXT Championship</a> at '
        '<a href="/matches/adam-cole-vs-gargano-takeover-xxv-2019/">TakeOver: XXV</a> on June 1, '
        "2019, which made him the second NXT Triple Crown winner, and held it until Keith Lee beat "
        "him on July 8, 2020. WWE counts that reign at 403 days, the longest in the title's history.",

        "One detail gets mixed up often, including on some fan pages. The Cole and Gargano match "
        "that went two out of three falls was not TakeOver: XXV. It was the rematch at TakeOver: "
        "Toronto on August 10, 2019, a 46-minute Three Stages of Hell match that ended in a barbed "
        "wire steel cage. TakeOver: XXV, where Cole won the title, was the first of their two "
        "championship matches that summer.",

        'He left WWE when his contract ran out in August 2021 and debuted in <a href="/promotions/aew/">AEW</a> '
        "at All Out on September 5, joining The Elite. He lost to Hangman Page for the AEW World "
        "Championship at Revolution on March 6, 2022 and won the first Owen Hart Cup over Samoa Joe "
        "that May. Injuries then shaped the run. A severe concussion at Forbidden Door in June 2022 "
        "and a broken ankle in September 2023 each cost him months. In between he and MJF won the "
        "ROH World Tag Team Championship at All In in London on August 27, 2023. At Worlds End on "
        "December 30, 2023 he was revealed as The Devil, a masked character, while still MJF's partner.",

        "He won the AEW TNT Championship from Daniel Garcia at Dynasty on April 6, 2025. On July 12, "
        "2025 he was not cleared for All In: Texas, gave up the title after 97 days, and told the "
        "crowd in tears that unnamed health issues would keep him away for a while. As of November "
        "9, 2026 he has not wrestled since. Matt Jackson said in March 2026 that he was improving "
        "every day. Fightful's injury report on November 5, 2026 listed him as sidelined for the "
        "foreseeable future with a concussion-related health issue and no estimated return.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["IND", "ROH", "WWE", "AEW"],
        promo_labels={"IND": "Indies", "ROH": "ROH", "WWE": "NXT / WWE", "AEW": "AEW"},
        stats=[
            ("3&times;", "ROH World titles"),
            ("403",      "Day NXT title reign"),
            ("1st",      "NXT North American Champion"),
            ("1&times;", "PWG World title"),
            ("97",       "Day TNT title reign"),
            ("2025",     "Most recent match"),
        ],
        lead=("Every row here is sourced in the research file, from his April 2008 debut loss to a "
              "TNT title defense against Josh Alexander on June 26, 2025. It is a documented subset, "
              "not a career count, and no career win&ndash;loss total is printed because none was "
              "verified. Matches without an exact date in the sources, such as TakeOver 36, are "
              "covered in the timeline instead. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",   "ROH World reigns"),
            ("403", "NXT title days (WWE count)"),
            ("553", "CZW junior days, a record"),
            ("5",   "Promotions with gold"),
        ],
        lead=("Gold in CZW, PWG, ROH, NXT and AEW. Reign lengths below come from the sources or "
              "are computed from sourced dates, and the computed ones say so."),
        rows=[
            dict(ic="R", name="ROH World Championship", count="3",
                 sub="September 20, 2013, won the tournament at Death Before Dishonor XI, lost to "
                     "Michael Elgin June 22, 2014, <b>275 days</b> &middot; August 19, 2016, beat Jay "
                     "Lethal at Death Before Dishonor XIV, lost to Kyle O'Reilly December 2, 2016 "
                     "&middot; January 4, 2017, beat O'Reilly at Wrestle Kingdom 11, lost to "
                     "Christopher Daniels March 10, 2017. The most reigns in the title's history"),
            dict(ic="N", name="NXT Championship", count="1",
                 sub="June 1, 2019, beat Johnny Gargano at TakeOver: XXV &middot; became the longest "
                     "reigning champion on March 19, 2020 &middot; lost to Keith Lee in a Winner Take "
                     "All match on July 8, 2020 &middot; <b>403 days</b> as recognized by WWE"),
            dict(ic="NA", name="NXT North American Championship", count="1",
                 sub="Inaugural champion &middot; April 7, 2018, won a six-man ladder match at "
                     "TakeOver: New Orleans &middot; lost to Ricochet at TakeOver: Brooklyn 4 after "
                     "<b>133 days</b>"),
            dict(ic="T", name="NXT Tag Team Championship", count="1",
                 sub="From April 7, 2018, as a Freebird Rule co-champion with Kyle O'Reilly, Bobby "
                     "Fish and Roderick Strong &middot; lost to the War Raiders at TakeOver: Phoenix. "
                     "With the singles titles, this made him the second NXT Triple Crown Champion"),
            dict(ic="P", name="PWG World Championship", count="1",
                 sub="December 1, 2012, beat Kevin Steen &middot; became the longest-reigning PWG "
                     "champion on January 31, 2014 &middot; lost to Kyle O'Reilly May 23, 2014, "
                     "<b>538 days</b> (computed)"),
            dict(ic="TV", name="ROH World Television Championship", count="1",
                 sub="June 29, 2012, beat Roderick Strong &middot; lost to Matt Taven March 2, 2013, "
                     "<b>246 days</b>"),
            dict(ic="C", name="CZW World Junior Heavyweight Championship", count="1",
                 sub="May 8, 2010 to November 12, 2011, lost to Sami Callihan &middot; <b>553 days</b>, "
                     "the longest reign in the title's history"),
            dict(ic="TT", name="ROH World Tag Team Championship", count="1",
                 sub="With MJF as Better Than You Bay Bay &middot; August 27, 2023, beat Aussie Open at "
                     "All In, London &middot; <b>123 days</b>. Samoa Joe defended the belts with MJF "
                     "while Cole's ankle healed"),
            dict(ic="TNT", name="AEW TNT Championship", count="1",
                 sub="April 6, 2025, beat Daniel Garcia at Dynasty &middot; relinquished before All "
                     "In: Texas on July 12, 2025 after <b>97 days</b>"),
            dict(ic="&#9733;", name="Tournaments", count="5",
                 sub="CZW Best of the Best X (2011) &middot; ROH Survival of the Fittest (2014) "
                     "&middot; Dusty Classic tag tournament with O'Reilly (2018) &middot; Owen Hart "
                     "Cup (2022) &middot; AEW Blind Eliminator with MJF (2023)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Six groups in three promotions. Kyle O'Reilly is in four of them.",
        cards=[
            dict(era="ROH and NJPW &middot; 2016&ndash;2017",
                 name="Bullet Club",
                 members="Joined May 8, 2016",
                 desc="He joined on May 8, 2016 and won his second and third ROH World titles as a "
                      "member. The group threw him out on May 12, 2017, after a loss to Hiroshi "
                      "Tanahashi."),
            dict(era="NXT &middot; 2017&ndash;2021",
                 name="The Undisputed Era",
                 members="Adam Cole, Kyle O'Reilly, Bobby Fish, Roderick Strong",
                 desc="Formed at TakeOver: Brooklyn III on August 19, 2017 and named that September. "
                      "From September 2019 to January 2020 it held every men's title in NXT. It ended "
                      "in March 2021 when O'Reilly turned on Cole."),
            dict(era="AEW &middot; 2021&ndash;2022",
                 name="The Elite",
                 members="Joined September 5, 2021",
                 desc="He joined at his AEW debut at All Out on September 5, 2021 and split from the "
                      "group when he returned from his concussion on August 3, 2022."),
            dict(era="AEW &middot; 2023",
                 name="Better Than You Bay Bay",
                 members="Adam Cole, MJF",
                 desc="The odd-couple team that won the 2023 Blind Eliminator and the ROH World Tag "
                      "Team Championship at All In in London. It ended when Cole was revealed as "
                      "The Devil."),
            dict(era="AEW &middot; 2023&ndash;2024",
                 name="Undisputed Kingdom",
                 members="Adam Cole, Matt Taven, Mike Bennett and others",
                 desc="Formed with the Devil reveal at Worlds End on December 30, 2023, and renamed "
                      "from The Kingdom on January 3, 2024. Taven and Bennett won the ROH tag titles "
                      "on December 27, 2023."),
            dict(era="AEW &middot; 2025",
                 name="The Paragon",
                 members="Adam Cole, Kyle O'Reilly, Roderick Strong",
                 desc="The trio name was revealed on April 10, 2025. O'Reilly and Strong joined The "
                      "Conglomeration after Cole stepped away."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One ring name for almost his whole career. The character changed around it.",
        cards=[
            dict(mono="AC", era="Indies &middot; 2008&ndash;2012", name="The CZW prospect",
                 desc="A CZW Academy graduate who set the CZW junior title record and was the "
                      "Wrestling Observer's Rookie of the Year in 2010. Wikipedia also lists an "
                      "early ring name, Adam Carelle, without dates."),
            dict(mono="RH", era="ROH &middot; 2010&ndash;2017", name="The ROH champion",
                 desc="Three world title reigns, a TV title and a Bullet Club run. Billed from "
                      "Panama City, Florida."),
            dict(mono="UE", era="NXT &middot; 2017&ndash;2021", name="The Undisputed leader",
                 desc="The smug leader of NXT's top faction and a 403-day champion. His finisher, "
                      "the Panama Sunrise, carried the Toronto cage fall."),
            dict(mono="DV", era="AEW &middot; 2023&ndash;2024", name="The Devil",
                 desc="A masked heel character. Cole was revealed under the mask at Worlds End on "
                      "December 30, 2023, while he was still MJF's tag team partner."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="CZW Academy, the indies, Ring of Honor, NXT and AEW.",
        rows=[
            dict(year="2007&ndash;08", title="Training and debut",
                 desc="Enrolls at the CZW Academy on November 14, 2007 and debuts on April 26, 2008 "
                      "with a loss to Tsunami."),
            dict(year="2009", title="Ring of Honor debut",
                 desc="Loses a dark match to John Kerman on February 28. ROH signs him in August 2010."),
            dict(year="2010&ndash;11", title="CZW record reign",
                 desc="Wins the CZW World Junior Heavyweight title on May 8, 2010, wins Best of the "
                      "Best X in April 2011, and loses the belt to Sami Callihan after 553 days."),
            dict(year="2012", title="ROH TV and PWG titles",
                 desc="Beats Roderick Strong for the ROH TV title on June 29 and Kevin Steen for the "
                      "PWG World Championship on December 1."),
            dict(year="2013", title="First ROH World title",
                 desc="Wins the tournament for the vacant title on September 20 and misses time with "
                      "a concussion that November."),
            dict(year="2014", title="Two titles lost, one tournament won",
                 desc="Loses the PWG title to Kyle O'Reilly on May 23 and the ROH title to Michael "
                      "Elgin on June 22, wrestles in Japan for the first time in August, and wins "
                      "Survival of the Fittest on November 8."),
            dict(year="2015", title="Shoulder surgery",
                 desc="Returns on May 12 from shoulder surgery announced in December 2014."),
            dict(year="2016", title="Bullet Club and a second reign",
                 desc="Joins Bullet Club on May 8, beats Jay Lethal for the ROH title on August 19, "
                      "and loses it to O'Reilly on December 2."),
            dict(year="2017", title="Tokyo Dome, then WWE",
                 desc="Wins a third ROH title at Wrestle Kingdom 11, loses it to Christopher Daniels "
                      "on March 10, leaves ROH and PWG in May, and debuts at TakeOver: Brooklyn III "
                      "on August 19."),
            dict(year="2018", title="First NXT North American Champion",
                 desc="Enters the Royal Rumble, then wins the North American ladder match and the "
                      "Dusty Classic at TakeOver: New Orleans on April 7. Ricochet takes the title "
                      "in August."),
            dict(year="2019", title="NXT Champion",
                 desc="Beats Johnny Gargano at TakeOver: XXV on June 1 and again in a two out of "
                      "three falls match at TakeOver: Toronto on August 10."),
            dict(year="2020", title="The longest reign",
                 desc="Passes Finn Balor's 292 days on March 19 and loses to Keith Lee on July 8. "
                      "Balor beats him for the vacant title on September 8."),
            dict(year="2021", title="The Undisputed Finale",
                 desc="O'Reilly breaks up the group in March. They split three singles matches, and "
                      "O'Reilly wins the last one at TakeOver 36 in August. Cole debuts at AEW All Out "
                      "on September 5."),
            dict(year="2022", title="Owen Hart Cup and a concussion",
                 desc="Loses to Hangman Page for the AEW World title on March 6, wins the Owen Hart "
                      "Cup on May 29, and suffers a severe concussion at Forbidden Door on June 26."),
            dict(year="2023", title="Bay Bay, a broken ankle and The Devil",
                 desc="Returns on January 11, wins the ROH tag titles with MJF on August 27, breaks "
                      "his ankle on September 20, and is revealed as The Devil on December 30."),
            dict(year="2024", title="Back at WrestleDream",
                 desc="Returns on October 12 and loses to MJF at Worlds End on December 28."),
            dict(year="2025", title="TNT Champion, then out",
                 desc="Wins the TNT title at Dynasty on April 6 and relinquishes it on July 12 when "
                      "he is not cleared for All In: Texas."),
            dict(year="2026", title="Still sidelined",
                 desc="Matt Jackson says in March that he is improving. In November Fightful lists him "
                      "out for the foreseeable future with no estimated return."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The names his record keeps returning to.",
        cards=[
            dict(name="Johnny Gargano",
                 desc="Cole took the NXT title from him at TakeOver: XXV on June 1, 2019 and beat him "
                      "again in the 46-minute Three Stages of Hell match at TakeOver: Toronto on "
                      "August 10."),
            dict(name="Kyle O'Reilly",
                 desc="Partner and rival in three promotions. O'Reilly took Cole's PWG title in 2014 "
                      "and his ROH title in 2016, Cole took the ROH title back in the Tokyo Dome, and "
                      "their 2021 split ran through three singles matches."),
            dict(name="MJF",
                 desc="Tag champions in 2023, then enemies after the Devil reveal on December 30, "
                      "2023. MJF beat him at Worlds End on December 28, 2024."),
            dict(name="Hangman Page",
                 desc="Page beat him for the AEW World Championship at Revolution on March 6, 2022 "
                      "and again in a Texas Deathmatch on April 15, 2022."),
            dict(name="Velveteen Dream",
                 desc="Cole beat him twice in 2020 to keep the NXT title, the second time in a "
                      "Backlot Brawl at TakeOver: In Your House."),
            dict(name="Daniel Garcia",
                 desc="Three TNT title matches in spring 2025. Cole won the title from him at Dynasty "
                      "on April 6 after a time-limit draw on Collision."),
            dict(name="Kevin Steen (Kevin Owens)", slug="kevin-owens",
                 desc="Cole beat him for the PWG World Championship on December 1, 2012 and began "
                      "the longest PWG reign to that point."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Video games, reality TV and a Twitch channel.",
        rows=[
            dict(when="2018", title="WWE 2K19", kind="Game",
                 desc="Playable during his NXT run."),
            dict(when="2019", title="WWE 2K20", kind="Game",
                 desc="Playable again the next year."),
            dict(when="AEW", title="AEW Fight Forever", kind="Game",
                 desc="On the roster of AEW's console game."),
            dict(when="2022", title="Bar Rescue", kind="TV",
                 desc="Appeared on the May 8, 2022 episode."),
            dict(when="Ongoing", title="TheCHUGS on Twitch", kind="Stream",
                 desc="He streams games on Twitch under the name TheCHUGS."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Reign records and firsts, each sourced in the research file.",
        stats=[
            ("403", "NXT title days (WWE count)"),
            ("553", "CZW junior days"),
            ("3",   "ROH World reigns"),
            ("2nd", "NXT Triple Crown"),
        ],
        rows=[
            dict(name="Longest NXT Championship reign",
                 sub="403 days as recognized by WWE, June 1, 2019 to July 8, 2020. He passed Finn "
                     "Balor's 292 days on March 19, 2020."),
            dict(name="Longest CZW World Junior Heavyweight reign",
                 sub="553 days, May 8, 2010 to November 12, 2011."),
            dict(name="Longest-reigning PWG World Champion (at the time)",
                 sub="Passed the record on January 31, 2014, day 426 of a 538-day reign."),
            dict(name="Most ROH World Championship reigns",
                 sub="Three, in 2013, 2016 and 2017."),
            dict(name="First NXT North American Champion",
                 sub="Won the inaugural ladder match at TakeOver: New Orleans on April 7, 2018."),
            dict(name="Second NXT Triple Crown Champion",
                 sub="NXT, North American and Tag Team titles, completed at TakeOver: XXV."),
            dict(name="First men's Owen Hart Cup winner",
                 sub="Beat Samoa Joe in the final at Double or Nothing, May 29, 2022."),
            dict(name="Awards",
                 sub="Wrestling Observer Rookie of the Year 2010, No. 2 in the PWI 500 in 2020, and "
                     "CBS Sports Wrestler, Feud and Match of the Year for 2019."),
        ],
        footnote=("NXT reign length uses WWE's count, which follows air dates. Taped dates give "
                  "a shorter figure. PWG reign length is computed from the sourced dates."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Adam_Cole"),
        dict(k="Wikipedia", v="The Undisputed Era", href="https://en.wikipedia.org/wiki/The_Undisputed_Era"),
        dict(k="Wikipedia", v="TakeOver: Toronto 2019, two out of three falls",
             href="https://en.wikipedia.org/wiki/NXT_TakeOver:_Toronto_(2019)"),
        dict(k="Wrestle Lore", v="Cole vs. Gargano, TakeOver: XXV",
             href="/matches/adam-cole-vs-gargano-takeover-xxv-2019/"),
        dict(k="Post Wrestling", v="Cole out of All In, TNT title vacated",
             href="https://www.postwrestling.com/2025/07/12/adam-cole-out-of-aew-all-in-with-injury-four-way-match-set-for-vacated-tnt-championship/"),
        dict(k="Fightful", v="Injury report, November 2026",
             href="https://www.fightful.com/wrestling/wwe-impact-njpw-roh-injury-report-expected-returns-more/"),
        dict(k="Wrestling Inc", v="Matt Jackson health update, March 2026",
             href="https://www.wrestlinginc.com/2132482/aew-matt-jackson-adam-cole-health-update-march-2026/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/adam-cole.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Adam Cole still wrestling in 2026?",
            a="No, not as of November 9, 2026. He has not wrestled since June 2025. He gave up the "
              "TNT title on July 12, 2025 when he was not cleared for All In: Texas. Fightful's injury "
              "report on <b>November 5, 2026</b> lists him sidelined for the foreseeable future with "
              "a concussion-related health issue and no estimated return. He has not announced a "
              "retirement.",
            q_ld="Is Adam Cole still wrestling in 2026?",
            a_ld="As of November 9, 2026, Adam Cole is not wrestling. His last documented match was a "
                 "TNT Championship defense against Josh Alexander on June 26, 2025. He relinquished "
                 "the title on July 12, 2025 after not being cleared for AEW All In: Texas. Fightful's "
                 "injury report of November 5, 2026 lists him sidelined for the foreseeable future "
                 "with a concussion-related health issue and no estimated return date."),
        dict(
            q="Why did Adam Cole give up the TNT Championship?",
            a="He was not cleared to wrestle Kyle Fletcher at All In: Texas on July 12, 2025, so he "
              "relinquished the title after 97 days. He spoke to the crowd in tears about unnamed "
              "health issues. Dustin Rhodes won the vacant title in a four-way that night. A July 15, "
              "2025 report said Cole had been ready to announce his retirement and decided against it.",
            q_ld="Why did Adam Cole give up the TNT Championship?",
            a_ld="Adam Cole relinquished the AEW TNT Championship on July 12, 2025, after 97 days, "
                 "because he was not cleared to defend it against Kyle Fletcher at AEW All In: Texas. "
                 "He cited unnamed health issues in a tearful speech. Dustin Rhodes won the vacated "
                 "title in a four-way match that night."),
        dict(
            q="How many times was Adam Cole ROH World Champion?",
            a="Three times, the most in the title's history. He won a tournament for it on September "
              "20, 2013, beat Jay Lethal on August 19, 2016, and beat Kyle O'Reilly at Wrestle Kingdom "
              "11 on January 4, 2017. Christopher Daniels ended the last reign on March 10, 2017.",
            q_ld="How many times was Adam Cole ROH World Champion?",
            a_ld="Adam Cole was ROH World Champion three times: from September 20, 2013 to June 22, "
                 "2014, from August 19, 2016 to December 2, 2016, and from January 4, 2017 to March "
                 "10, 2017. Three reigns is the most in the title's history."),
        dict(
            q="How long was Adam Cole's NXT Championship reign?",
            a="WWE recognizes it at <b>403 days</b>, from TakeOver: XXV on June 1, 2019 to his loss to "
              "Keith Lee on July 8, 2020. That is the longest reign in the title's history. WWE's count "
              "follows air dates, so a taped-date count is a few days shorter.",
            q_ld="How long was Adam Cole's NXT Championship reign?",
            a_ld="Adam Cole's NXT Championship reign is recognized by WWE at 403 days, from June 1, "
                 "2019 at NXT TakeOver: XXV to July 8, 2020, when he lost to Keith Lee. It is the "
                 "longest reign in the title's history."),
        dict(
            q="Was Cole vs. Gargano at TakeOver: XXV two out of three falls?",
            a="No. Cole beat Johnny Gargano for the NXT title at TakeOver: XXV on June 1, 2019. The "
              "two out of three falls rematch came at <b>TakeOver: Toronto</b> on August 10, 2019: "
              "singles, then a street fight, then a barbed wire steel cage, 46:41 in all. Cole won "
              "two falls to one.",
            q_ld="Was Adam Cole vs Johnny Gargano at NXT TakeOver: XXV a two out of three falls match?",
            a_ld="No. Adam Cole won the NXT Championship from Johnny Gargano at TakeOver: XXV on June "
                 "1, 2019. Their two out of three falls match, a Three Stages of Hell match lasting "
                 "46:41, was the rematch at NXT TakeOver: Toronto on August 10, 2019, which Cole won "
                 "two falls to one."),
        dict(
            q="Who was in The Undisputed Era?",
            a="Adam Cole, Bobby Fish and Kyle O'Reilly formed it at TakeOver: Brooklyn III on August "
              "19, 2017. Roderick Strong joined on April 7, 2018. From September 2019 to January 2020 "
              "the group held every men's title in NXT. It broke up in March 2021.",
            q_ld="Who was in The Undisputed Era?",
            a_ld="The Undisputed Era was Adam Cole, Bobby Fish, Kyle O'Reilly and, from April 7, 2018, "
                 "Roderick Strong. It formed at NXT TakeOver: Brooklyn III on August 19, 2017, held "
                 "every men's NXT title from September 2019 to January 2020, and disbanded in March 2021."),
        dict(
            q="Was Adam Cole the first NXT North American Champion?",
            a="Yes. He won a six-man ladder match at TakeOver: New Orleans on April 7, 2018 over EC3, "
              "Killian Dain, Lars Sullivan, Ricochet and Velveteen Dream. Ricochet beat him for it at "
              "TakeOver: Brooklyn 4 after 133 days.",
            q_ld="Was Adam Cole the first NXT North American Champion?",
            a_ld="Yes. Adam Cole became the inaugural NXT North American Champion by winning a ladder "
                 "match at NXT TakeOver: New Orleans on April 7, 2018. He held it 133 days before "
                 "losing to Ricochet at TakeOver: Brooklyn 4."),
        dict(
            q="Did Adam Cole ever challenge for the AEW World Championship?",
            a="Yes. Hangman Page beat him for the AEW World Championship at Revolution on March 6, "
              "2022. Page beat him again in a Texas Deathmatch on April 15, 2022. Cole has not held "
              "the AEW World title.",
            q_ld="Did Adam Cole challenge for the AEW World Championship?",
            a_ld="Yes. Adam Cole lost to Hangman Page for the AEW World Championship at AEW Revolution "
                 "on March 6, 2022, and lost to Page again in a Texas Deathmatch on April 15, 2022. He "
                 "has never held the AEW World Championship."),
        dict(
            q="What injuries has Adam Cole had in AEW?",
            a="As reported: a severe concussion at Forbidden Door on June 26, 2022, which kept him out "
              "until August; a broken ankle on September 20, 2023, which he later said needed a "
              "cadaver bone donation; and the concussion-related issue that has kept him out since "
              "July 2025. Earlier, in ROH, he had a concussion in 2013 and shoulder surgery in 2014.",
            q_ld="What injuries has Adam Cole had in AEW?",
            a_ld="Adam Cole suffered a severe concussion at AEW x NJPW Forbidden Door on June 26, 2022, "
                 "broke his ankle on September 20, 2023, and has been out since July 2025 with what "
                 "Fightful describes as a concussion-related health issue."),
        dict(
            q="Who is The Devil in AEW?",
            a="Adam Cole. He was revealed as the masked Devil at Worlds End on December 30, 2023, "
              "while he was still MJF's tag team partner, and formed the group that was renamed the "
              "Undisputed Kingdom on January 3, 2024.",
            q_ld="Who was The Devil in AEW?",
            a_ld="Adam Cole was revealed as The Devil at AEW Worlds End on December 30, 2023, while "
                 "he was MJF's tag team partner. Cole then "
                 "led the group renamed the Undisputed Kingdom on January 3, 2024."),
        dict(
            q="What is Adam Cole's real name?",
            a="Austin Kirk Jenkins. He was born July 5, 1989 in Lancaster, Pennsylvania and grew up "
              "in Manheim. He is billed from Panama City, Florida.",
            q_ld="What is Adam Cole's real name?",
            a_ld="Adam Cole's real name is Austin Kirk Jenkins. He was born on July 5, 1989 in "
                 "Lancaster, Pennsylvania, and was raised in Manheim, Pennsylvania."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Austin Kirk Jenkins"),
        dict(label="Born", value="July 5, 1989", sub="Lancaster, Pennsylvania &middot; age 37"),
        dict(label="Billed from", value="Panama City, Florida"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm &middot; billed"),
        dict(label="Weight", value="200 lb", sub="91 kg &middot; billed"),
        dict(label="Trained at", value="CZW Academy",
             sub="D. J. Hyde and Jon Dahmer &middot; enrolled November 14, 2007"),
        dict(label="Debut", value="April 26, 2008", sub="ACPW, lost to Tsunami"),
        dict(label="Last match", value="June 26, 2025",
             sub="W vs Josh Alexander, AEW Collision, TNT title"),
        dict(label="Finisher", value="Panama Sunrise"),
        dict(label="NXT reign", value="403 days", sub="WWE count &middot; the title's longest"),
        dict(label="Status", value="Sidelined",
             sub="concussion-related, per Fightful, November 5, 2026"),
        dict(label="Also known as", value="Adam Carelle"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1989-07-05",
    bornplace="Lancaster, Pennsylvania, USA",
    nationality="United States",
    height_cm=183,
    weight_kg=91,
    ld=dict(
        alternateName=["Austin Kirk Jenkins", "Adam Carelle"],
        award=["ROH World Championship (3 reigns, 2013-2017)",
               "NXT Championship (1 reign, 403 days as recognized by WWE, 2019-2020)",
               "NXT North American Championship (inaugural, 2018)",
               "NXT Tag Team Championship (1 reign, Freebird Rule, 2018)",
               "PWG World Championship (1 reign, 2012-2014)",
               "ROH World Television Championship (1 reign, 2012-2013)",
               "CZW World Junior Heavyweight Championship (1 reign, 553 days, 2010-2011)",
               "ROH World Tag Team Championship (1 reign, with MJF, 2023)",
               "AEW TNT Championship (1 reign, 2025)",
               "Owen Hart Cup (2022)",
               "ROH Survival of the Fittest (2014)",
               "Wrestling Observer Newsletter Rookie of the Year (2010)"],
        knowsAbout=["Professional wrestling", "Ring of Honor", "WWE NXT", "All Elite Wrestling"],
        description="Adam Cole is an American professional wrestler. He is a three-time ROH World "
                    "Champion, a former PWG World Champion, the inaugural NXT North American "
                    "Champion, the longest-reigning NXT Champion at 403 days as recognized by WWE, "
                    "the leader of The Undisputed Era and a former AEW TNT Champion. As of November "
                    "2026 he is sidelined from AEW with a concussion-related health issue.",
        sameAs=["https://en.wikipedia.org/wiki/Adam_Cole"],
    ),
)
