# -*- coding: utf-8 -*-
"""Swerve Strickland - dossier data.

Compiled November 9, 2026, FROM data/swerve-strickland.md (every claim is
sourced there). New page: there was no old Wrestle Lore page to harvest.
Status was searched, not recalled: as of 2026-11-09 he is an active AEW heel
aligned with The New Level (Kofi and Austin Creed). They lost the AEW World
Trios Championship at WrestleDream on October 17, 2026, and a Texas Death match
for those titles against Hangman Page and Brodido was made official on the
November 4, 2026 Dynamite for Full Gear.

Sections and deliberate omissions:
  * Slot 5 is "factions": Lucha Underground trios, Hit Row, Swerve in Our Glory,
    Mogul Embassy, and the 2026 trio with The New Level.
  * Slot 10 is "feats": the AEW history line, the Triple Crown, the 608-day
    Lucha Underground trios reign, honors and Army Reserve service.
  * No Signature section: no star rating was confirmed in an opened source.
    data/expansion-matches.md carries approximate ratings on a misdated row
    (it puts the Texas Death match at Full Gear 2024; it was Full Gear 2023).
  * No walk-out theme band: Wikipedia says a new theme featuring Raekwon
    debuted at Full Gear 2025, but title, credits and a streaming link were not
    verified.
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total: none verified. record.total is the honest row count.
  * World-title count "1" counts only the AEW World Championship. His MLW, CZW,
    Evolve and DEFY world titles are independent-promotion titles, listed in
    Championships but not counted. The rule is printed on the page.
  * The Full Gear 2026 date (November 14, Phoenix) rests on a headline and a
    ticket listing; the page prints it as "set for Full Gear" without the day.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- Independents
    dict(result="W", date="2014-03-08", promo="IND", landmark=True,
         event="CZW High Stakes", opponent="Devon Moore",
         stip="Singles. First CZW title, as Shane Strickland", title="CZW Wired TV Championship"),
    dict(result="W", date="2018-08-04", promo="IND", landmark=True,
         event="Evolve 108", opponent="Matt Riddle",
         stip="Singles, as Shane Strickland", title="Evolve Championship"),
    # ---- Lucha Underground (taped in 2016 and 2018; dates are air dates)
    dict(result="W", date="2017-09-27", promo="LU",
         event="Ultima Lucha Tres, Part 1 (aired)", opponent="Dante Fox",
         stip="Hell of War: First Blood, No Disqualification, Medical Evac stages. Won 2-1. Taped June 2016",
         title=""),
    dict(result="W", date="2017-10-11", promo="LU", type="tag", landmark=True,
         event="Ultima Lucha Tres, Part 3 (aired)", opponent="The Reptile Tribe (Drago, Pindar & Vibora)",
         stip="Trios, with Willie Mack & Dante Fox. Began a 608-day reign, the title's longest. Taped June 2016",
         title="Lucha Underground Trios Championship"),
    dict(result="L", date="2018-10-31", promo="LU", landmark=True,
         event="Ultima Lucha Cuatro (aired)", opponent="Son of Havoc",
         stip="Mask vs. mask. Unmasked and left Lucha Underground", title=""),
    # ---- WWE (2019-2021), as Isaiah "Swerve" Scott
    dict(result="L", date="2019-07-03", promo="WWE", landmark=True,
         event="NXT", opponent="Cameron Grimes",
         stip="NXT Breakout Tournament. NXT debut", title=""),
    dict(result="L", date="2019-07-23", promo="WWE",
         event="205 Live", opponent="Drew Gulak",
         stip="Singles. 205 Live debut", title=""),
    dict(result="L", date="2020-01-25", promo="WWE", type="tag",
         event="Worlds Collide", opponent="The fatal four-way field",
         stip="Fatal four-way title match", title="NXT Cruiserweight Championship"),
    dict(result="L", date="2020-10-04", promo="WWE",
         event="NXT TakeOver 31", opponent="Santos Escobar",
         stip="Singles", title=""),
    dict(result="W", date="2021-06-29", promo="WWE", landmark=True,
         event="NXT", opponent="Bronson Reed",
         stip="Singles. First title in WWE, with Hit Row behind him", title="NXT North American Championship"),
    dict(result="L", date="2021-10-12", promo="WWE", landmark=True,
         event="NXT", opponent="Carmelo Hayes",
         stip="Singles. Ended a 105-day reign", title="NXT North American Championship"),
    # ---- AEW (2022-present)
    dict(result="W", date="2022-03-11", promo="AEW", landmark=True,
         event="Rampage", opponent="Tony Nese",
         stip="Singles. AEW in-ring debut", title=""),
    dict(result="W", date="2022-07-13", promo="AEW", type="tag", landmark=True,
         event="Fyter Fest Night 1 (Dynamite)", opponent_html=True,
         opponent='<a class="opp-link" href="/tag-teams/the-young-bucks/">The Young Bucks</a> &amp; Team &#84;az',
         stip="Triple or Nothing three-way tag, with Keith Lee", title="AEW World Tag Team Championship"),
    dict(result="L", date="2022-09-21", promo="AEW", type="tag",
         event="Dynamite: Grand Slam", opponent="The Acclaimed",
         stip="Tag, with Keith Lee. Ended a 70-day reign", title="AEW World Tag Team Championship"),
    dict(result="L", date="2022-11-19", promo="AEW", type="tag",
         event="Full Gear, Newark", opponent="The Acclaimed",
         stip="Tag, with Keith Lee, 19:40. Lee walked out afterward", title="AEW World Tag Team Championship"),
    dict(result="L", date="2023-08-27", promo="AEW", type="tag",
         event="All In, Wembley", opponent="Sting & Darby Allin",
         stip="Coffin match, with Christian", title=""),
    dict(result="W", date="2023-10-01", promo="AEW", landmark=True,
         event="WrestleDream", opponent="Hangman Page",
         stip="Singles. First match of the Page feud", title=""),
    dict(result="W", date="2023-11-18", promo="AEW", landmark=True,
         event="Full Gear", opponent="Hangman Page",
         stip="Texas Death match", title=""),
    dict(result="W", date="2024-01-31", promo="AEW",
         event="Dynamite", opponent="Rob Van Dam",
         stip="Hardcore match", title=""),
    dict(result="W", date="2024-04-21", promo="AEW", landmark=True,
         event="Dynasty", opponent="Samoa Joe",
         stip="Singles. Swerve Stomp; first African-American AEW World Champion",
         title="AEW World Championship"),
    dict(result="W", date="2024-04-27", promo="AEW",
         event="AEW television", opponent="Claudio Castagnoli",
         stip="Singles. First defense", title="AEW World Championship"),
    dict(result="W", date="2024-05-26", promo="AEW",
         event="Double or Nothing", opponent="Christian Cage",
         stip="Singles. Countered a spear into the House Call", title="AEW World Championship"),
    dict(result="W", date="2024-06-30", promo="AEW",
         event="Forbidden Door", opponent="Will Ospreay",
         stip="Singles", title="AEW World Championship"),
    dict(result="L", date="2024-08-25", promo="AEW", landmark=True,
         event="All In, Wembley Stadium", opponent="Bryan Danielson",
         stip="Title vs. Danielson's career. Lost by submission after 126 days", title="AEW World Championship"),
    dict(result="L", date="2024-09-07", promo="AEW", landmark=True,
         event="All Out", opponent="Hangman Page",
         stip="Lights Out Steel Cage, three days after the house fire angle", title=""),
    dict(result="L", date="2024-11-23", promo="AEW",
         event="Full Gear", opponent="Bobby Lashley",
         stip="Singles. Passed out in the Hurt Lock", title=""),
    dict(result="L", date="2025-02-05", promo="AEW",
         event="Dynamite", opponent="Ricochet",
         stip="Singles", title=""),
    dict(result="W", date="2025-03-09", promo="AEW",
         event="Revolution", opponent="Ricochet",
         stip="Singles", title=""),
    dict(result="L", date="2025-04-06", promo="AEW",
         event="Dynasty", opponent="Jon Moxley",
         stip="Singles challenge", title="AEW World Championship"),
    dict(result="W", date="2025-05-25", promo="AEW", type="tag",
         event="Double or Nothing", opponent="Anarchy in the Arena field",
         stip="Anarchy in the Arena", title=""),
    dict(result="L", date="2025-08-24", promo="AEW",
         event="Forbidden Door", opponent="Kazuchika Okada",
         stip="Singles. Meniscus surgery followed", title=""),
    dict(result="L", date="2025-12-27", promo="AEW", type="tag",
         event="Worlds End", opponent="MJF, Samoa Joe & Hangman Page",
         stip="Four-way. MJF won", title="AEW World Championship"),
    dict(result="W", date="2026-02-18", promo="AEW", landmark=True,
         event="Dynamite", opponent="Kenny Omega",
         stip="Singles. Heel turn the same night", title=""),
    dict(result="W", date="2026-03-15", promo="AEW",
         event="Revolution", opponent="Brody King",
         stip="Singles", title=""),
    dict(result="L", date="2026-03-25", promo="AEW",
         event="Dynamite", opponent="Kenny Omega",
         stip="Rematch. No. 1 contendership at stake; Omega won it", title=""),
    dict(result="L", date="2026-06-28", promo="AEW", landmark=True,
         event="Forbidden Door", opponent="Will Ospreay",
         stip="Owen Hart Cup final", title="Owen Hart Cup"),
    dict(result="W", date="2026-08-30", promo="AEW", type="tag", landmark=True,
         event="All In: London, Wembley Stadium", opponent="Trios Roulette Royale field",
         stip="Seven-team royale, with Kofi & Austin Creed. Third AEW Triple Crown",
         title="AEW World Trios Championship"),
    dict(result="W", date="2026-09-02", promo="AEW", type="tag",
         event="Dynamite, Allen, Texas", opponent="The Rascalz",
         stip="Trios. House Call set up Kofi's pin", title="AEW World Trios Championship"),
    dict(result="W", date="2026-09-09", promo="AEW", type="tag",
         event="Dynamite", opponent="Orange Cassidy, Kyle O'Reilly & Roderick Strong",
         stip="Trios", title="AEW World Trios Championship"),
    dict(result="W", date="2026-09-23", promo="AEW", type="tag",
         event="Dynamite", opponent="The Demand",
         stip="Trios", title="AEW World Trios Championship"),
    dict(result="W", date="2026-09-26", promo="AEW", type="tag",
         event="All Out", opponent="Hangman Page, Brody King & Bandido",
         stip="Trios", title="AEW World Trios Championship"),
    dict(result="L", date="2026-10-17", promo="AEW", type="tag", landmark=True,
         event="WrestleDream", opponent="Hangman Page, Brody King & Bandido",
         stip="Two out of three falls. Ended a 48-day reign; most recent documented match",
         title="AEW World Trios Championship"),
]

DATA = dict(
    slug="swerve-strickland",
    name="Swerve Strickland",
    realname="Stephon Strickland",
    epithet="Swerve",
    hook="Record, Titles & the Page Feud",
    art="swerve-strickland",

    meta_desc=("Swerve Strickland: Killshot in Lucha Underground, NXT North American Champion "
               "with Hit Row, AEW's first African-American world champion and the third AEW "
               "Triple Crown winner. Sourced record, titles and the Hangman Page feud."),
    og_desc=("From Killshot to Isaiah \"Swerve\" Scott to AEW World Champion at Dynasty 2024. "
             "The sourced record of Swerve Strickland."),
    tw_desc="Swerve Strickland: AEW World Champion 2024, AEW Triple Crown, NXT NA Champion. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2008",
    height_imp="6&#8242;1&#8243;",
    weight_lb="240",
    world_titles="1",
    vitals_tagline="Whose house?",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="WWE", title="WWE Profile", sub="Isaiah \"Swerve\" Scott", tag="Visit",
             href="https://www.wwe.com/superstars/isaiah-swerve-scott"),
        dict(ic="&#9733;", title="Dynasty 2024", sub="AEW's report on the title win", tag="Read",
             href="https://www.allelitewrestling.com/post/swerve-strickland-makes-history-at-aew-dynasty"),
        dict(ic="2K", title="WWE 2K22", sub="Playable as Isaiah Scott", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Army Reserve &middot; Killshot &middot; NXT North American Champion &middot; AEW World Champion &middot; AEW Triple Crown",
    hero_tag="Tacoma, Washington &middot; <em>Lucha Underground 2014&ndash;2018, WWE "
             "2019&ndash;2021, AEW 2022&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, with The New Level",
    now_tail=(" &middot; a heel since February 2026; lost the trios titles at WrestleDream on "
              "October 17 and has a Texas Death match for them set for Full Gear"),
    hstats=[
        dict(value="1",   x=True,  label="AEW World Title"),
        dict(value="126", x=False, label="Day World Title Reign"),
        dict(value="3",   x=False, label="AEW Titles, Triple Crown"),
        dict(value="608", x=False, label="Day LU Trios Reign"),
    ],
    ghost_link="From Army Reserve signal specialist to AEW World Champion",
    vlabel="Est. 2008 &middot; Tacoma, Washington",
    mono="SS",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Swerve Strickland</b> was born Stephon Strickland on September 30, 1990, in "
        "Tacoma, Washington. His father was an Army cook, and the family moved to Germany "
        "when he was two months old before settling in Mount Joy, Pennsylvania. He enlisted "
        "in the Army Reserve at 17 and served eight years as a signal support systems "
        "specialist. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">8</span>'
        '<span class="pull-cap">years in the U.S. Army Reserve, enlisted at 17, out in 2015</span></span>'
        "He started training at Ground Xero Wrestling in August 2008 and worked the "
        "independents as Shane Strickland. He won titles in CZW, Evolve and MLW, including "
        "the Evolve Championship from Matt Riddle on August 4, 2018.",

        "Lucha Underground made him a masked soldier. As Killshot, a military veteran named "
        "Lt. Jermaine Strickland, he beat Dante Fox in a three-stage Hell of War match and won "
        "the Trios Championship with Willie Mack and Fox at Ultima Lucha Tres, taped in June "
        "2016. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">608</span>'
        '<span class="pull-cap">days as Lucha Underground Trios Champion, the longest reign in the title&#39;s history</span></span>'
        "That reign lasted 608 days, the longest in the title's history. He lost a mask vs. "
        "mask match to Son of Havoc at Ultima Lucha Cuatro, unmasked and left the company.",

        "WWE signed him on April 17, 2019, and renamed him Isaiah \"Swerve\" Scott. He lost "
        "his NXT debut to Cameron Grimes and spent two years in the cruiserweight division. "
        "In May 2021 he formed Hit Row with Top Dolla, Ashante \"Thee\" Adonis and B-Fab. On "
        "June 29, 2021 he beat Bronson Reed for the NXT North American Championship and held "
        "it 105 days, until Carmelo Hayes beat him on October 12. Hit Row was drafted to "
        "SmackDown that October. WWE released him on November 18, 2021.",

        "One claim needs exact wording. When he beat Samoa Joe for the AEW World Championship "
        "at Dynasty on April 21, 2024, AEW's own report quoted Excalibur calling him \"the first "
        "ever African American World Champion of All Elite Wrestling.\" Wikipedia says \"the "
        "first recognized African-American AEW World Champion.\" Neither source uses the word "
        "Black, so this page uses AEW's phrase. A second point is often mixed up. The Texas "
        "Death match with Hangman Page was at Full Gear 2023, on November 18. At Full Gear "
        "2024 he lost to Bobby Lashley.",

        'He signed with <a href="/promotions/aew/">AEW</a> on March 6, 2022, and won the AEW '
        "World Tag Team Championship with Keith Lee as Swerve in Our Glory on July 13, 2022. "
        "They lost the belts to The Acclaimed after 70 days. Lee walked out after a second loss "
        "at Full Gear, and Strickland turned on him that December. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">126</span>'
        '<span class="pull-cap">days as AEW World Champion, April 21 to August 25, 2024</span></span>'
        "Mogul Embassy came next, and then the Page feud: wins at WrestleDream and in the Texas "
        "Death match in 2023. His world title reign lasted 126 days, through defenses against "
        "Claudio Castagnoli, Christian Cage and Will Ospreay. Bryan Danielson made him submit at "
        "Wembley on August 25, 2024. Two weeks later Page beat him in a Lights Out Steel Cage "
        "match, days after burning down Strickland's childhood home on television.",

        "He turned heel after beating Kenny Omega on February 18, 2026, and lost the Owen Hart "
        "Cup final to Ospreay on June 28. At All In London on August 30, 2026, he came out with "
        "Kofi and Austin Creed, the former New Day pair now called The New Level, and won the "
        "AEW World Trios Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">3rd</span>'
        '<span class="pull-cap">AEW Triple Crown Champion: world, tag team and trios titles</span></span>'
        "It made him the third AEW Triple Crown Champion. Page, Brody King and Bandido took the "
        "belts back at WrestleDream on October 17 after 48 days. As of November 9, 2026 a "
        "Texas Death match for those titles is set for Full Gear.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["IND", "LU", "WWE", "AEW"],
        promo_labels={"IND": "Independent", "LU": "Lucha Underground", "WWE": "WWE / NXT", "AEW": "AEW"},
        stats=[
            ("1&times;", "AEW World title"),
            ("126",      "Day world reign"),
            ("3",        "World title defenses"),
            ("105",      "Day NXT NA reign"),
            ("70",       "Day AEW tag reign"),
            ("48",       "Day trios reign"),
        ],
        lead=("Every row here is sourced in the research file, from a 2014 CZW title win to the "
              "WrestleDream trios loss on October 17, 2026. It is a documented subset, not a "
              "career count, and no career win&ndash;loss total is printed because none was "
              "verified. Lucha Underground rows carry their air dates; the matches were taped "
              "earlier. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",   "Major world title (AEW)"),
            ("3rd", "AEW Triple Crown Champion"),
            ("621", "Days as LU Trios Champion"),
            ("4",   "Promotions with gold"),
        ],
        lead=("Gold in AEW, WWE's NXT, Lucha Underground and across the independents. This "
              "page counts one major world title, the AEW World Championship. His MLW, CZW, "
              "Evolve and DEFY world titles are listed but not counted."),
        rows=[
            dict(ic="W", name="AEW World Championship", count="1",
                 sub="April 21, 2024, beat Samoa Joe at Dynasty with the Swerve Stomp &middot; "
                     "first African-American AEW World Champion, in AEW's words &middot; "
                     "defended against Claudio Castagnoli, Christian Cage and Will Ospreay "
                     "&middot; <b>126 days</b>, lost to Bryan Danielson by submission at All In, "
                     "August 25, 2024"),
            dict(ic="TT", name="AEW World Tag Team Championship", count="1",
                 sub="With Keith Lee as Swerve in Our Glory &middot; July 13, 2022, Triple or "
                     "Nothing at Fyter Fest over The Young Bucks and Team &#84;az &middot; lost to "
                     "The Acclaimed at Grand Slam, September 21, 2022, after 70 days"),
            dict(ic="T3", name="AEW World Trios Championship", count="1",
                 sub="With Kofi and Austin Creed &middot; won the Trios Roulette Royale at All In "
                     "London, August 30, 2026 &middot; lost to Hangman Page, Brody King and "
                     "Bandido in two out of three falls at WrestleDream, October 17, 2026, after "
                     "48 days &middot; completed the AEW Triple Crown, the third ever"),
            dict(ic="NA", name="NXT North American Championship", count="1",
                 sub="As Isaiah \"Swerve\" Scott &middot; June 29, 2021, beat Bronson Reed on NXT "
                     "&middot; <b>105 days</b>, lost to Carmelo Hayes on October 12, 2021"),
            dict(ic="LU", name="Lucha Underground Trios Championship", count="2",
                 sub="As Killshot &middot; with Willie Mack and Dante Fox, beat The Reptile Tribe "
                     "at Ultima Lucha Tres, <b>608 days</b>, the title's longest reign, ended when "
                     "Fox had to relinquish &middot; with Mack and Son of Havoc, February 24, "
                     "2018, 13 days"),
            dict(ic="M", name="MLW World Heavyweight Championship", count="1",
                 sub="As Shane Strickland &middot; won April 12, 2018 &middot; 91 days, lost to "
                     "Low Ki"),
            dict(ic="E", name="Evolve Championship", count="1",
                 sub="Beat Matt Riddle at Evolve 108, August 4, 2018 &middot; lost to Fabian "
                     "Aichner at Evolve 114"),
            dict(ic="C", name="CZW World Heavyweight Championship", count="1",
                 sub="Won in a four-way, July 2017 &middot; lost to Joe Gacy, November 2017. "
                     "Also CZW Wired TV Champion from March 8, 2014, beating Devon Moore"),
            dict(ic="D", name="DEFY World Championship", count="3",
                 sub="Plus the DEFY Tag Team title with Christopher Daniels, the wXw World Tag "
                     "Team title with David Starr, and GXW, NGW, VOW and WrestleCircus titles"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Five teams, from a masked trio in Boyle Heights to Wembley.",
        cards=[
            dict(era="Lucha Underground &middot; 2016&ndash;2018",
                 name="Killshot's trios",
                 members="Killshot, Willie Mack, Dante Fox; later Son of Havoc",
                 desc="Won the Trios Championship from The Reptile Tribe at Ultima Lucha Tres and "
                      "held it 608 days. Son of Havoc replaced Fox for a 13-day second reign in "
                      "2018."),
            dict(era="NXT and SmackDown &middot; 2021",
                 name="Hit Row",
                 members="Isaiah \"Swerve\" Scott, Top Dolla, Ashante \"Thee\" Adonis, B-Fab",
                 desc="Formed in May 2021. Scott won the NXT North American Championship a month "
                      "later, and the group was drafted to SmackDown that October. WWE released "
                      "him in November."),
            dict(era="AEW &middot; 2022",
                 name="Swerve in Our Glory",
                 members="Swerve Strickland, Keith Lee",
                 desc="AEW World Tag Team Champions for 70 days in 2022. Lee walked out after the "
                      "Full Gear loss to The Acclaimed, and Strickland turned on him on December "
                      "21, 2022."),
            dict(era="AEW &middot; 2022&ndash;2023",
                 name="Mogul Embassy",
                 members="Swerve Strickland, Parker Boudreaux, Trench, Rick Ross, Prince Nana's Embassy",
                 desc="Began as Mogul Affiliates in December 2022. It merged with Prince Nana's "
                      "Embassy in April 2023 and backed him through the first Page matches."),
            dict(era="AEW &middot; 2026&ndash;present",
                 name="With The New Level",
                 members="Swerve Strickland, Kofi, Austin Creed",
                 desc="Kofi and Austin Creed, formerly Kofi Kingston and Xavier Woods of The New "
                      "Day, debuted with him at All In London and won the AEW World Trios "
                      "Championship. They held it 48 days."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four names in fifteen years.",
        cards=[
            dict(mono="SH", era="Independents &middot; 2008&ndash;2019", name="Shane Strickland",
                 desc="CZW, Evolve, MLW and DEFY. He won the Evolve title from Matt Riddle and "
                      "held the MLW World Heavyweight Championship for 91 days in 2018."),
            dict(mono="KS", era="Lucha Underground &middot; 2014&ndash;2018", name="Killshot",
                 desc="A masked veteran, Lt. Jermaine Strickland. The mask came off after the loss to Son of Havoc."),
            dict(mono="IS", era="WWE &middot; 2019&ndash;2021", name="Isaiah \"Swerve\" Scott",
                 desc="Cruiserweight contender, then the leader of Hit Row and NXT North American "
                      "Champion for 105 days."),
            dict(mono="SW", era="AEW &middot; 2022&ndash;present", name="Swerve Strickland",
                 desc="Mogul heel, then a babyface world champion in 2024, then a heel again "
                      "from February 2026. Swerve the Realest is his name in music."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Army Reserve, the independents, Lucha Underground, NXT and AEW.",
        rows=[
            dict(year="2008", title="Training begins",
                 desc="Starts at the Ground Xero Wrestling Training Academy in August while "
                      "serving in the Army Reserve."),
            dict(year="2011&ndash;12", title="Independent debuts",
                 desc="Debuts in the NWA in September 2011, then CZW on February 4, 2012 and "
                      "Evolve on May 5, 2012."),
            dict(year="2014", title="First CZW title",
                 desc="Beats Devon Moore for the CZW Wired TV Championship at High Stakes on "
                      "March 8."),
            dict(year="2016", title="Killshot's big night",
                 desc="Tapes Ultima Lucha Tres in June. He beats Dante Fox in a Hell of War match "
                      "and wins the trios titles with Willie Mack and Fox. The episodes air in "
                      "2017."),
            dict(year="2017", title="CZW World Champion",
                 desc="Wins the CZW World Heavyweight Championship in a four-way in July and "
                      "loses it to Joe Gacy in November."),
            dict(year="2018", title="MLW and Evolve titles, unmasked",
                 desc="Wins the MLW World title on April 12 and the Evolve title on August 4. "
                      "Loses his mask to Son of Havoc in the Lucha Underground finale."),
            dict(year="2019", title="WWE",
                 desc="Signs on April 17 and debuts in the NXT Breakout Tournament on July 3 as "
                      "Isaiah \"Swerve\" Scott."),
            dict(year="2021", title="Hit Row and the North American title",
                 desc="Forms Hit Row in May, wins the NXT North American title on June 29, loses "
                      "it to Carmelo Hayes on October 12, and is released on November 18."),
            dict(year="2022", title="AEW tag champion",
                 desc="Debuts at Revolution, wins the tag titles with Keith Lee on July 13, loses "
                      "them on September 21, and turns on Lee on December 21."),
            dict(year="2023", title="Mogul Embassy and Hangman Page",
                 desc="Merges with The Embassy in April, beats Page at WrestleDream on October 1, "
                      "and wins the Texas Death match at Full Gear on November 18."),
            dict(year="2024", title="AEW World Champion",
                 desc="Beats Samoa Joe at Dynasty on April 21, holds the title 126 days, loses it "
                      "to Bryan Danielson at Wembley, then loses the All Out cage match to Page."),
            dict(year="2025", title="Moxley, Okada and surgery",
                 desc="Challenges Jon Moxley at Dynasty, wins Anarchy in the Arena, loses to "
                      "Kazuchika Okada in August, has meniscus surgery and returns at Full Gear."),
            dict(year="2026", title="Heel turn and Triple Crown",
                 desc="Turns heel after beating Kenny Omega, reaches the Owen Hart Cup "
                      "final, wins the trios titles at All In and loses them at WrestleDream."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents his record keeps returning to.",
        cards=[
            dict(name="Hangman Page",
                 desc="The defining feud. Strickland won at WrestleDream 2023 and in the Full "
                      "Gear 2023 Texas Death match. Page burned down his childhood home in a 2024 "
                      "angle and won the All Out cage match. In 2026 they traded the trios titles, "
                      "and a second Texas Death match is set for Full Gear."),
            dict(name="Samoa Joe",
                 desc="Strickland ended Joe's 113-day reign at Dynasty 2024. He returned from "
                      "knee surgery at Full Gear 2025 to confront Joe as champion again."),
            dict(name="Bryan Danielson",
                 desc="Danielson put his career on the line at All In 2024 and won the title by "
                      "submission."),
            dict(name="Kenny Omega",
                 desc="Strickland beat him on February 18, 2026 and turned heel. Omega won the "
                      "March 25 rematch and the No. 1 contender spot."),
            dict(name="Will Ospreay",
                 desc="Strickland retained over him at Forbidden Door 2024. Ospreay beat him in "
                      "the 2026 Owen Hart Cup final."),
            dict(name="Keith Lee",
                 desc="His tag partner and champion in 2022. Lee walked out at Full Gear, and "
                      "Strickland attacked him that December."),
            dict(name="Bobby Lashley",
                 desc="Lashley attacked him in his AEW debut on October 30, 2024 and made him "
                      "pass out in the Hurt Lock at Full Gear three weeks later."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Hip-hop, a Raekwon entrance and two wrestling games.",
        rows=[
            dict(when="Swerve City", title="Hip-hop group", kind="Music",
                 desc="His group, alongside solo work as Swerve the Realest."),
            dict(when="2022", title="WWE 2K22", kind="Game",
                 desc="Playable as Isaiah \"Swerve\" Scott."),
            dict(when="DLC", title="AEW Fight Forever", kind="Game",
                 desc="Added as downloadable content."),
            dict(when="2025", title="New entrance theme", kind="Music",
                 desc="Debuted at Full Gear on November 22, 2025, featuring Raekwon."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The marks that set his career apart, each sourced in the research file.",
        stats=[
            ("1st", "African-American AEW World Champion"),
            ("3rd", "AEW Triple Crown Champion"),
            ("608", "Day LU trios reign"),
            ("8",   "Years in the Army Reserve"),
        ],
        rows=[
            dict(name="First African-American AEW World Champion",
                 sub="AEW's report on Dynasty, April 21, 2024, quoted Excalibur: the first ever "
                     "African American World Champion of All Elite Wrestling."),
            dict(name="Third AEW Triple Crown Champion",
                 sub="World title in 2024, tag titles with Keith Lee in 2022, and trios titles with "
                     "Kofi and Austin Creed at All In London on August 30, 2026."),
            dict(name="Longest Lucha Underground Trios reign",
                 sub="608 days with Willie Mack and Dante Fox, the longest in the title's history."),
            dict(name="Three world title defenses",
                 sub="Claudio Castagnoli, Christian Cage at Double or Nothing and Will Ospreay at "
                     "Forbidden Door, all in 2024."),
            dict(name="ESPN Breakout Wrestler of the Year, 2024",
                 sub="Sports Illustrated also ranked him No. 8 in its 2023 top 10."),
            dict(name="Army Reserve veteran",
                 sub="Enlisted at 17 and served eight years as a 25U Signal Support Systems "
                     "Specialist, leaving in 2015."),
        ],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Swerve_Strickland"),
        dict(k="AEW", v="Dynasty 2024: Swerve makes history",
             href="https://www.allelitewrestling.com/post/swerve-strickland-makes-history-at-aew-dynasty"),
        dict(k="WWE.com", v="NXT, June 29, 2021: North American title win",
             href="https://www.wwe.com/shows/wwenxt/2021-06-29"),
        dict(k="Wikipedia", v="Lucha Underground Trios Championship",
             href="https://en.wikipedia.org/wiki/Lucha_Underground_Trios_Championship"),
        dict(k="Fightful", v="All In London 2026: trios title win", href="https://www.fightful.com/?p=325462"),
        dict(k="Wrestling Inc.", v="Texas Death made official for Full Gear 2026",
             href="https://www.wrestlinginc.com/2307450/hangman-page-gives-in-texas-death-official-aew-full-gear/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/swerve-strickland.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Swerve Strickland still in AEW in 2026?",
            a="Yes. As of November 9, 2026 he is an active AEW heel aligned with The New Level, "
              "Kofi and Austin Creed. They lost the AEW World Trios Championship at WrestleDream "
              "on October 17, 2026, and a Texas Death match for those titles against Hangman Page, "
              "Brody King and Bandido was made official on <b>November 4, 2026</b> for Full Gear.",
            q_ld="Is Swerve Strickland still in AEW in 2026?",
            a_ld="Yes. As of November 9, 2026, Swerve Strickland is an active AEW wrestler aligned "
                 "with The New Level (Kofi and Austin Creed). They lost the AEW World Trios "
                 "Championship at WrestleDream on October 17, 2026, and a Texas Death match for "
                 "the titles against Hangman Page, Brody King and Bandido is set for AEW Full Gear."),
        dict(
            q="Was Swerve Strickland the first Black AEW World Champion?",
            a="AEW's wording is \"the first ever African American World Champion of All Elite "
              "Wrestling,\" from Excalibur's call of his win over Samoa Joe at Dynasty on "
              "<b>April 21, 2024</b>. Wikipedia says \"the first recognized African-American AEW "
              "World Champion.\" No AEW world champion before him was African-American.",
            q_ld="Was Swerve Strickland the first Black AEW World Champion?",
            a_ld="AEW described Swerve Strickland as the first African-American AEW World Champion "
                 "when he beat Samoa Joe at AEW Dynasty on April 21, 2024. Wikipedia calls him the "
                 "first recognized African-American AEW World Champion."),
        dict(
            q="How long was Swerve Strickland AEW World Champion?",
            a="<b>126 days</b>, from April 21 to August 25, 2024. He beat Samoa Joe with the "
              "Swerve Stomp, defended against Claudio Castagnoli, Christian Cage and Will Ospreay, "
              "and lost to Bryan Danielson by submission at All In at Wembley Stadium, where "
              "Danielson's career was on the line.",
            q_ld="How long was Swerve Strickland AEW World Champion?",
            a_ld="Swerve Strickland held the AEW World Championship for 126 days, from April 21, "
                 "2024, when he beat Samoa Joe at Dynasty, to August 25, 2024, when Bryan "
                 "Danielson beat him by submission at All In at Wembley Stadium."),
        dict(
            q="What was Swerve Strickland's name in WWE?",
            a="<b>Isaiah \"Swerve\" Scott</b>. He signed on April 17, 2019, led Hit Row with Top "
              "Dolla, Ashante \"Thee\" Adonis and B-Fab, and won the NXT North American "
              "Championship from Bronson Reed on June 29, 2021. He held it 105 days before losing "
              "to Carmelo Hayes. WWE released him on November 18, 2021.",
            q_ld="What was Swerve Strickland's name in WWE?",
            a_ld="In WWE, Swerve Strickland wrestled as Isaiah \"Swerve\" Scott from 2019 to 2021. "
                 "He led Hit Row and won the NXT North American Championship from Bronson Reed "
                 "on June 29, 2021, holding it 105 days. WWE released him on November 18, 2021."),
        dict(
            q="Was Swerve Strickland Killshot in Lucha Underground?",
            a="Yes. He wrestled masked as Killshot, a military veteran named Lt. Jermaine "
              "Strickland. With Willie Mack and Dante Fox he won the Trios Championship at "
              "Ultima Lucha Tres and held it <b>608 days</b>, the longest reign in the title's "
              "history. He lost his mask to Son of Havoc at Ultima Lucha Cuatro in 2018.",
            q_ld="Was Swerve Strickland Killshot in Lucha Underground?",
            a_ld="Yes. Swerve Strickland wrestled as the masked Killshot in Lucha Underground from "
                 "2014 to 2018. He held the Lucha Underground Trios Championship twice, including "
                 "a 608-day reign with Willie Mack and Dante Fox, and lost a mask vs. mask match "
                 "to Son of Havoc at Ultima Lucha Cuatro."),
        dict(
            q="What happened between Swerve Strickland and Hangman Page?",
            a="Strickland beat Page at WrestleDream on "
              "October 1, 2023 and in a Texas Death match at Full Gear on November 18, 2023. In "
              "September 2024 Page burned down Strickland's childhood home in a storyline angle "
              "and beat him in a Lights Out Steel Cage match at All Out. In 2026 they traded the "
              "trios titles, and a second Texas Death match is set for Full Gear.",
            q_ld="What happened between Swerve Strickland and Hangman Page?",
            a_ld="Swerve Strickland beat Hangman Page at AEW WrestleDream on October 1, 2023 and "
                 "in a Texas Death match at Full Gear on November 18, 2023. In a September 2024 "
                 "storyline Page burned down Strickland's childhood home and beat him in a Lights "
                 "Out Steel Cage match at All Out. In 2026 they traded the AEW World Trios "
                 "Championship, and a Texas Death rematch is set for Full Gear."),
        dict(
            q="Is Swerve Strickland an AEW Triple Crown Champion?",
            a="Yes, the <b>third</b> one. He won the AEW World Tag Team Championship with Keith "
              "Lee in 2022, the AEW World Championship in 2024, and the AEW World Trios "
              "Championship with Kofi and Austin Creed at All In London on August 30, 2026.",
            q_ld="Is Swerve Strickland an AEW Triple Crown Champion?",
            a_ld="Yes. Swerve Strickland became the third AEW Triple Crown Champion when he won the "
                 "AEW World Trios Championship with Kofi and Austin Creed at All In London on "
                 "August 30, 2026, after earlier winning the AEW World Tag Team Championship in "
                 "2022 and the AEW World Championship in 2024."),
        dict(
            q="Who is in Swerve in Our Glory?",
            a="Swerve Strickland and Keith Lee. They won the AEW World Tag Team Championship in a "
              "Triple Or Nothing match on July 13, 2022 and lost it to The Acclaimed at Grand Slam "
              "on September 21, 2022. After a second loss to The Acclaimed at Full Gear, Lee "
              "walked out, and Strickland turned on him on December 21, 2022.",
            q_ld="Who is in Swerve in Our Glory?",
            a_ld="Swerve in Our Glory was the AEW tag team of Swerve Strickland and Keith Lee. "
                 "They held the AEW World Tag Team Championship from July 13 to September 21, "
                 "2022 and split after Full Gear 2022."),
        dict(
            q="What is Swerve Strickland's real name?",
            a="Stephon Strickland. He was born September 30, 1990, in Tacoma, Washington, and "
              "grew up in Germany and Mount Joy, Pennsylvania. Before WWE he wrestled as Shane "
              "Strickland.",
            q_ld="What is Swerve Strickland's real name?",
            a_ld="Swerve Strickland's real name is Stephon Strickland. He was born on September "
                 "30, 1990, in Tacoma, Washington, and wrestled as Shane Strickland on the "
                 "independent circuit."),
        dict(
            q="Did Swerve Strickland serve in the military?",
            a="Yes. He enlisted in the U.S. Army Reserve at 17 and served eight years as a 25U "
              "Signal Support Systems Specialist, leaving in 2015. His father was an Army "
              "sergeant first class.",
            q_ld="Did Swerve Strickland serve in the military?",
            a_ld="Yes. Swerve Strickland served eight years in the U.S. Army Reserve as a Signal "
                 "Support Systems Specialist, enlisting at 17 and leaving in 2015."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Stephon Strickland"),
        dict(label="Born", value="September 30, 1990", sub="Tacoma, Washington &middot; age 36"),
        dict(label="Billed from", value="Tacoma, Washington"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm &middot; Wikipedia billing"),
        dict(label="Weight", value="240 lb", sub="109 kg &middot; Wikipedia billing"),
        dict(label="Military", value="U.S. Army Reserve", sub="Eight years, 25U signal support, out in 2015"),
        dict(label="Trained", value="Ground Xero Wrestling", sub="From August 2008 &middot; also CZW and D. J. Hyde"),
        dict(label="AEW debut", value="March 11, 2022", sub="Rampage, beat Tony Nese"),
        dict(label="Last match", value="October 17, 2026",
             sub="L, trios title, WrestleDream &middot; most recent documented"),
        dict(label="Finishers", value="Swerve Stomp &middot; House Call",
             sub="Swerve Stomp won the world title at Dynasty 2024"),
        dict(label="World titles", value="1", sub="AEW &middot; independent world titles not counted"),
        dict(label="Also known as", value="Killshot &middot; Isaiah \"Swerve\" Scott &middot; Shane Strickland"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1990-09-30",
    bornplace="Tacoma, Washington, USA",
    nationality="United States",
    height_cm=185,
    weight_kg=109,
    ld=dict(
        alternateName=["Stephon Strickland", "Shane Strickland", "Killshot",
                       "Isaiah \"Swerve\" Scott", "SW3RVE"],
        award=["AEW World Championship (1 reign, 2024)",
               "AEW World Tag Team Championship (1 reign, with Keith Lee, 2022)",
               "AEW World Trios Championship (1 reign, with Kofi and Austin Creed, 2026)",
               "Third AEW Triple Crown Champion",
               "NXT North American Championship (1 reign, 2021)",
               "Lucha Underground Trios Championship (2 reigns)",
               "MLW World Heavyweight Championship (1 reign, 2018)",
               "Evolve Championship (1 reign, 2018)",
               "CZW World Heavyweight Championship (1 reign, 2017)",
               "ESPN Breakout Wrestler of the Year (2024)"],
        knowsAbout=["Professional wrestling", "All Elite Wrestling", "WWE", "NXT",
                    "Lucha Underground", "Hip-hop"],
        description="Swerve Strickland is an American professional wrestler and Army Reserve "
                    "veteran. He wrestled as Killshot in Lucha Underground and as Isaiah \"Swerve\" "
                    "Scott in WWE, where he won the NXT North American Championship. In AEW he "
                    "became the first African-American AEW World Champion at Dynasty 2024 and the "
                    "third AEW Triple Crown Champion in 2026. As of November 2026 he wrestles for "
                    "AEW alongside The New Level.",
        sameAs=["https://en.wikipedia.org/wiki/Swerve_Strickland",
                "https://www.wwe.com/superstars/isaiah-swerve-scott"],
    ),
)
