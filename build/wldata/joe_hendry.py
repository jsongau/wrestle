# -*- coding: utf-8 -*-
"""Joe Hendry - dossier data.

Compiled November 30, 2026, from data/joe-hendry.md (every fact there carries a
URL). New page, nothing harvested. Status: WWE Raw roster since April 2026. His
latest verified match is a September 6, 2026 loss to Dominik Mysterio at Sunday
Night's Main Event. He released the album Beyond Belief on October 5, 2026 and
plays himself in WWE's ReelShort microdrama Agent of Shadows. The "now" fields say
exactly that.

Deliberate omissions:
  * No Signature section. No star rating for any of his matches was verified.
  * Walk-out band is links only. No Spotify track id was verified, and no opened
    source says WWE still uses the same song on Raw, so no lineage entry is
    flagged "now".
  * No social links. Handles were not verified in an opened source.
  * No pro debut row: the October 12, 2013 opponent is not in the source.
  * No WCPW title-win row: the source gives "mid-2017" with no date.
  * No row for the September 7, 2026 Raw match with JD McDonagh: the opened page
    was a preview with no result.
  * The December 13, 2025 Saturday Night's Main Event "pin" of The Miz was a
    segment, not a sanctioned match, so it is not a record row.
  * world_titles="1" is the TNA World Championship. WWE does not class the NXT
    Championship as a world title, and the WCPW title is an independent belt.
  * No career win-loss total. record.total is the row count.
"""

ROWS = [
    # ---- Scottish and British independents
    dict(result="L", date="2015-04-06", promo="IND",
         event="PWU", opponent="Drew Galloway",
         stip="Singles, title match", title="ICW World Heavyweight Championship"),
    dict(result="W", date="2016-07-31", promo="IND", type="tag", landmark=True,
         event="ICW Shug's Hoose Party 3", opponent="Vacant title match",
         stip="With Davey Boy, wins the vacant titles", title="ICW Tag Team Championship"),
    dict(result="L", date="2016-09-11", promo="IND", type="tag",
         event="ICW", opponent="Polo Promotions",
         stip="With Davey Boy, ladder match, the reign ends", title="ICW Tag Team Championship"),
    dict(result="L", date="2017-10-02", promo="IND", type="tag",
         event="WCPW Refuse to Lose", opponent="Marty Scurll & Will Ospreay",
         stip="Triple threat, Scurll wins the title", title="WCPW World Championship"),
    dict(result="L", date="2019-07-27", promo="IND",
         event="ICW Shug's Hoose Party 6", opponent="Leyton Buzzard",
         stip="Loser leaves ICW", title=""),
    # ---- ROH and the first Impact run
    dict(result="L", date="2018-05-24", promo="ROH",
         event="Honor United (Edinburgh)", opponent="Silas Young",
         stip="Singles, title match", title="ROH World Television Championship"),
    dict(result="W", date="2018-07-17", promo="TNA",
         event="Impact!", opponent="Eli Drake",
         stip="First Impact match", title=""),
    dict(result="L", date="2018-08-16", promo="ROH",
         event="Honor ReUnited", opponent="Hangman Page",
         stip="Singles", title=""),
    dict(result="L", date="2019-10-25", promo="ROH",
         event="ROH", opponent="Shane Taylor",
         stip="Singles, title match", title="ROH World Television Championship"),
    dict(result="L", date="2022-04-01", promo="ROH",
         event="Supercard of Honor XV", opponent="Dalton Castle",
         stip="Singles, against his former partner", title=""),
    # ---- Impact / TNA
    dict(result="L", date="2022-10-07", promo="TNA", type="tag",
         event="Bound for Glory 2022", opponent="Call Your Shot Gauntlet field",
         stip="Eliminated by Moose", title=""),
    dict(result="W", date="2022-10-22", promo="TNA", landmark=True,
         event="Impact", opponent="Brian Myers",
         stip="Singles, title change", title="Impact Digital Media Championship"),
    dict(result="W", date="2023-01-13", promo="TNA",
         event="Hard To Kill 2023", opponent="Moose",
         stip="Singles, title defense", title="Impact Digital Media Championship"),
    dict(result="W", date="2023-02-09", promo="TNA",
         event="Impact!", opponent="Matt Cardona",
         stip="Singles, title defense", title="Impact Digital Media Championship"),
    dict(result="W", date="2023-06-09", promo="TNA",
         event="Against All Odds 2023", opponent="Dirty Dango",
         stip="Singles, title defense", title="Impact Digital Media Championship"),
    dict(result="L", date="2023-07-15", promo="TNA", landmark=True,
         event="Slammiversary 2023", opponent="Kenny King",
         stip="Singles, the 266-day reign ends", title="Impact Digital Media Championship"),
    dict(result="L", date="2024-07-20", promo="TNA", type="tag",
         event="Slammiversary 2024", opponent="Nic Nemeth, Moose, Josh Alexander, Steve Maclin & Frankie Kazarian",
         stip="Six-way elimination, eliminated after a Josh Alexander low blow, Nemeth wins",
         title="TNA World Championship"),
    dict(result="W", date="2024-09-26", promo="TNA",
         event="Impact!", opponent="Frankie Kazarian",
         stip="No. 1 contender's match", title=""),
    dict(result="L", date="2024-10-26", promo="TNA", landmark=True,
         event="Bound for Glory 2024", opponent="Nic Nemeth",
         stip="Singles, John Layfield interferes", title="TNA World Championship"),
    dict(result="W", date="2025-01-19", promo="TNA", landmark=True,
         event="Genesis 2025", opponent="Nic Nemeth",
         stip="Singles, title change", title="TNA World Championship"),
    dict(result="W", date="2025-04-27", promo="TNA", type="tag",
         event="Rebellion 2025", opponent="Ethan Page & Frankie Kazarian",
         stip="Three-way, title defense", title="TNA World Championship"),
    dict(result="L", date="2025-07-20", promo="TNA", type="tag",
         event="Slammiversary 2025", opponent="Trick Williams, AJ Francis & Mike Santana",
         stip="Four-way title match, Williams retains", title="TNA World Championship"),
    dict(result="L", date="2025-10-10", promo="TNA",
         event="TNA", opponent="Eric Young",
         stip="No DQ, his last TNA match under contract", title=""),
    dict(result="W", date="2026-01-17", promo="TNA", type="tag",
         event="Genesis 2026", opponent="Cedric Alexander & Moose",
         stip="Three-way, one-night return", title=""),
    # ---- NXT and WWE
    dict(result="L", date="2024-06-18", promo="NXT", type="tag",
         event="NXT", opponent="25-man battle royal field",
         stip="NXT in-ring debut, eliminated by Frankie Kazarian", title=""),
    dict(result="L", date="2024-09-01", promo="NXT", landmark=True,
         event="NXT No Mercy 2024", opponent="Ethan Page",
         stip="Singles, Page retains", title="NXT Championship"),
    dict(result="L", date="2025-02-01", promo="WWE", type="tag", landmark=True,
         event="Royal Rumble 2025", opponent="Men's Royal Rumble field",
         stip="Entered No. 15 as TNA World Champion, eliminated by Roman Reigns", title=""),
    dict(result="L", date="2025-04-20", promo="WWE", landmark=True,
         event="WrestleMania 41 (Las Vegas)", opponent="Randy Orton",
         stip="Answered Orton's open challenge, pinned after an RKO", title=""),
    dict(result="L", date="2025-05-25", promo="NXT", landmark=True,
         event="NXT Battleground 2025", opponent="Trick Williams",
         stip="Singles, the 126-day reign ends", title="TNA World Championship"),
    dict(result="W", date="2025-12-26", promo="WWE", landmark=True,
         event="SmackDown (taped a week earlier)", opponent="The Miz",
         stip="Miracle on 34th Street Fight, first WWE main roster match after signing", title=""),
    dict(result="W", date="2026-02-03", promo="NXT", type="tag", landmark=True,
         event="NXT", opponent="Ricky Saints, Keanu Carver, Shiloh Hill and the ladder match field",
         stip="Ladder match for the vacant title, his first WWE title", title="NXT Championship"),
    dict(result="W", date="2026-03-07", promo="NXT",
         event="NXT Vengeance Day 2026", opponent="Ricky Saints",
         stip="Singles, title defense", title="NXT Championship"),
    dict(result="L", date="2026-04-04", promo="NXT", type="tag", landmark=True,
         event="NXT Stand & Deliver 2026", opponent="Tony D'Angelo, Ethan Page & Ricky Saints",
         stip="Four-way, D'Angelo pins Hendry, the 60-day reign ends", title="NXT Championship"),
    dict(result="L", date="2026-04-21", promo="NXT",
         event="NXT", opponent="Keanu Carver",
         stip="His last NXT match", title=""),
    dict(result="L", date="2026-09-06", promo="WWE",
         event="Sunday Night's Main Event", opponent="Dominik Mysterio",
         stip="Singles, Judgment Day interferes, latest verified match as of November 30, 2026",
         title=""),
]

for _r in ROWS:
    if "&amp;" in _r["opponent"] or "<a " in _r["opponent"]:
        _r["opponent_html"] = True

DATA = dict(
    slug="joe-hendry",
    name="Joe Hendry",
    realname="Joe Hendry",
    epithet="Believe in Joe Hendry",
    hook="Record & Titles",
    art="joe-hendry",

    meta_desc=("Joe Hendry: Scottish amateur wrestler turned TNA World Champion, 266-day Digital "
               "Media Champion, 2025 Royal Rumble entrant, Randy Orton's WrestleMania 41 opponent, "
               "2026 NXT Champion and now on WWE Raw. Sourced record, titles and career."),
    og_desc=("From a 2018 Commonwealth Games mat to the TNA World title, WrestleMania 41 and the "
             "NXT Championship. Sourced record, titles, timeline and the song behind it."),
    tw_desc="Joe Hendry: TNA World Champion 2025, NXT Champion 2026, WrestleMania 41, now on Raw.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2013",
    height_imp="6&#8242;2&#8243;",
    weight_lb="230",
    world_titles="1",
    vitals_tagline="Local Hero",
    support_note="Listen &middot; Read",
    sp_items=[
        dict(ic="TNA", title="TNA Wrestling", sub="Where he won the TNA World Championship",
             tag="Visit", href="/promotions/tna/"),
        dict(ic="NXT", title="NXT, February 3, 2026", sub="The ladder match that made him NXT Champion",
             tag="Read", href="https://www.wwe.com/shows/wwenxt/2026-02-03/results"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Joe_Hendry"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="TNA World Champion &middot; NXT Champion &middot; WrestleMania 41 &middot; Raw",
    hero_tag="Edinburgh, Scotland &middot; <em>ICW &middot; ROH &middot; Impact &middot; TNA &middot; NXT &middot; WWE &middot; 2013&ndash;present</em>",
    now_label="NOW",
    now_bold="WWE Raw roster",
    now_tail=(" &middot; latest verified match a September 6, 2026 loss to Dominik Mysterio; "
              "released the album Beyond Belief on October 5 and plays himself in the ReelShort "
              "series Agent of Shadows"),
    hstats=[
        dict(value="126", x=False, label="Days as TNA World Champion"),
        dict(value="266", x=False, label="Days as Digital Media Champion"),
        dict(value="60",  x=False, label="Days as NXT Champion"),
        dict(value="No. 4", x=False, label="UK Singles Downloads peak"),
    ],
    ghost_link="From the Commonwealth Games to WrestleMania in seven years",
    vlabel="Est. 2013 &middot; Edinburgh, Scotland",
    mono="JH",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Joe Hendry</b> held the TNA World Championship for 126 days in 2025. In that run he "
        "entered the Royal Rumble at No. 15 and answered Randy Orton's open challenge at "
        "WrestleMania 41. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">No. 15</span>'
        '<span class="pull-cap">his entry number in the 2025 Royal Rumble, as the reigning TNA World Champion</span></span>'
        "He lost both, to Roman Reigns and to an RKO. WWE signed him that November. On February 3, "
        "2026 he climbed a ladder on NXT and pulled down the vacant NXT Championship, his first WWE "
        "title. Since April 2026 he has been on Raw.",

        "Two points the usual summary gets wrong. First, the NXT title was not a world title win. "
        "WWE does not class it as one, so this page counts one world title, the TNA belt. Second, "
        "he did not lose the TNA title in a TNA ring. Trick Williams took it from him at NXT "
        "Battleground on May 25, 2025, a WWE show. One more detail: WWE's own list gives the NXT "
        "reign as 59 days. Counted from the dates, February 3 to April 4, it is 60.",

        "He was born in Edinburgh on May 1, 1988, holds a judo black belt and took up freestyle "
        "wrestling at 26. He won British senior titles in freestyle and Greco-Roman and wrestled for "
        "Scotland at the 2018 Commonwealth Games. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2018</span>'
        '<span class="pull-cap">the year he wrestled for Team Scotland at the Commonwealth Games on the Gold Coast</span></span>'
        "In pro wrestling he debuted in 2013, worked ICW as the Local Hero and WCPW as the "
        "Prestigious One, and won the WCPW World Championship in 2017. ROH signed him in 2019. "
        "His entrance song, \"I Believe in Joe Hendry,\" dates from that ROH run.",

        "Impact signed him in September 2022. He won the Digital Media Championship from Brian "
        "Myers that October and held it 266 days. In 2024 the song went viral and reached No. 4 on "
        "the UK Singles Downloads Chart, and he started appearing on NXT. He beat Nic Nemeth for "
        "the TNA World title at Genesis on January 19, 2025. On Raw he has mixed matches with "
        "concerts. Austin Theory hit him with a chair during one on May 25, 2026. In October 2026 he "
        "released his first album, Beyond Belief, through WWE Music.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "ROH", "TNA", "NXT", "WWE"],
        promo_labels={"IND": "Independents", "ROH": "ROH", "TNA": "Impact / TNA", "NXT": "NXT", "WWE": "WWE"},
        stats=[
            ("1&times;", "TNA World"),
            ("1&times;", "Digital Media"),
            ("1&times;", "NXT"),
            ("126",      "Days as TNA World Champion"),
            ("1",        "Royal Rumble"),
            ("1",        "WrestleMania"),
        ],
        lead=("Thirty-five documented bouts from 2015 to September 6, 2026. This is a highlight set, "
              "not a career count: title changes, key defenses, the Royal Rumble, WrestleMania and "
              "his first and latest matches in each company. Only bouts with a sourced date and "
              "opponent are listed. No career win-loss total is published because none was "
              "verified. Filter by promotion or match type, tap a column header to sort, and turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "TNA World"),
            ("266", "Days, Digital Media title"),
            ("1st", "WWE title, NXT 2026"),
            ("1,280", "Days, Discovery Y Division"),
        ],
        lead=("Reign lengths are computed from the dates in the sources. Where WWE's figure differs, "
              "both are given."),
        rows=[
            dict(ic="T", name="TNA World Championship", count="1",
                 sub="January 19, 2025, Genesis, from Nic Nemeth &middot; defenses incl. Ethan Page "
                     "and Frankie Kazarian at Rebellion &middot; lost to Trick Williams at NXT "
                     "Battleground, May 25, 2025 &middot; <b>126 days</b>"),
            dict(ic="N", name="NXT Championship", count="1",
                 sub="February 3, 2026, ladder match for the vacant title &middot; retained against "
                     "Ricky Saints at Vengeance Day &middot; lost at Stand &amp; Deliver, April 4, 2026, "
                     "when Tony D'Angelo pinned him &middot; <b>60 days</b> (59 on WWE's list)"),
            dict(ic="D", name="Impact Digital Media Championship", count="1",
                 sub="October 22, 2022, from Brian Myers &middot; defenses against Moose, Matt Cardona, "
                     "Brian Myers and Dirty Dango &middot; lost to Kenny King at Slammiversary, July 15, "
                     "2023 &middot; <b>266 days</b>"),
            dict(ic="W", name="WCPW World Championship", count="1",
                 sub="Won from Martin Kirby by referee stoppage in 2017 &middot; lost to Marty Scurll "
                     "in a triple threat with Will Ospreay, October 2, 2017"),
            dict(ic="Y", name="Discovery Wrestling Y Division Championship", count="1",
                 sub="October 6, 2019, from Joe Coffey &middot; a record 1,280 days &middot; lost to "
                     "Gene Munny, April 8, 2023"),
            dict(ic="IC", name="ICW Tag Team Championship", count="1",
                 sub="With Davey Boy &middot; won the vacant titles July 31, 2016 &middot; lost to Polo "
                     "Promotions in a ladder match, September 11, 2016"),
            dict(ic="I", name="Other independent titles", count="13",
                 sub="NGW Tag (with Lionheart and Kid Fite), DW Tag (with Dave Conrad), Fight Forever "
                     "Men's World, Defiant Internet, BWR Heavyweight, CPW Heavyweight, PWU All-Ulster "
                     "(2), Reckless Intent World and UK, Respect Pro, N7, SWA Laird of the Ring, SWE "
                     "Heavyweight"),
            dict(ic="C", name="Tournaments", count="3",
                 sub="WCPW Kurt Angle Invitational Rumble (2016) &middot; Glasgow Cup (2023) &middot; TNA "
                     "Turkey Bowl (2024)"),
            dict(ic="Y", name="Year-end awards", count="5",
                 sub="TNA Moment of the Year and Male Wrestler of the Year (2024) &middot; TNA Crossover "
                     "Moment of the Year (2025) &middot; NXT Moment of the Year (2024) &middot; ROH Best "
                     "Entrance (2020)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="Mostly a singles act. These are the groups and partners on the record.",
        cards=[
            dict(era="ICW &middot; 2013",
                 name="The Kennedy Administration",
                 members="James R. Kennedy and his group, Joe Hendry",
                 desc="His first regular group in ICW, the Glasgow promotion where he became the "
                      "Local Hero."),
            dict(era="NGW &middot; 2015&ndash;2016",
                 name="Team Scotland and Insane Fight Club",
                 members="Joe Hendry, Lionheart, Kid Fite",
                 desc="Team Scotland lost an eight-man match to Nathan Cruz's side in November 2015. "
                      "As Insane Fight Club the trio won the NGW Tag Team Championship in May 2016."),
            dict(era="ICW &middot; 2016",
                 name="Hendry and Davey Boy",
                 members="Joe Hendry, Davey Boy",
                 desc="Won the vacant ICW Tag Team Championship on July 31, 2016 and lost it to Polo "
                      "Promotions in a ladder match on September 11."),
            dict(era="WCPW &middot; 2017",
                 name="The Prestige",
                 members="Led by Joe Hendry",
                 desc="Formed at Exit Wounds on March 6, 2017, when he turned heel and became the "
                      "Prestigious One. He won the WCPW World Championship that year."),
            dict(era="ROH &middot; 2019&ndash;2022",
                 name="Hendry and Dalton Castle",
                 members="Joe Hendry, Dalton Castle",
                 desc="He debuted full time by interrupting Castle in August 2019 and teamed with him "
                      "until the COVID-19 pause. Castle beat him at Supercard of Honor XV in 2022."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One ring name, his own. Four versions of the act.",
        cards=[
            dict(mono="LH", era="ICW &middot; 2013&ndash;2019", name="Local Hero",
                 desc="The Scottish crowd favorite with parody entrances, from Phil Collins to the "
                      "EastEnders theme."),
            dict(mono="P1", era="WCPW &middot; 2017", name="The Prestigious One",
                 desc="The heel turn at Exit Wounds, leader of The Prestige and WCPW World Champion."),
            dict(mono="IB", era="ROH &amp; Impact &middot; 2019&ndash;2025", name="I Believe in Joe Hendry",
                 desc="The self-written entrance song from 2019 became a 2024 chart hit and carried "
                      "him to the TNA World title."),
            dict(mono="JH", era="NXT &amp; WWE &middot; 2024&ndash;present", name="Joe Hendry, WWE",
                 desc="Crossover star, NXT Champion, then a Raw act built around live concerts and "
                      "parody songs such as \"Fire Logan Paul.\""),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Judo, amateur wrestling, the Scottish scene, ROH, TNA, then WWE.",
        rows=[
            dict(year="2013", title="Debut",
                 desc="Debuts on October 12, 2013 and becomes an ICW regular with the Kennedy "
                      "Administration."),
            dict(year="2014", title="Freestyle at 26",
                 desc="Takes up freestyle wrestling. Works brief non-wrestling extra roles for WWE, "
                      "including a Russian diplomat on Raw."),
            dict(year="2016", title="ICW tag champion",
                 desc="Wins the vacant ICW Tag Team title with Davey Boy on July 31 and the WCPW Kurt "
                      "Angle Invitational Rumble."),
            dict(year="2017", title="The Prestigious One",
                 desc="Turns heel in WCPW on March 6, wins the WCPW World title and loses it to Marty "
                      "Scurll on October 2. Wins British Senior freestyle gold at 97 kg."),
            dict(year="2018", title="Commonwealth Games",
                 desc="Wrestles for Team Scotland on the Gold Coast and loses in the round of 16. "
                      "Debuts on Impact on July 5 and beats Eli Drake on July 17."),
            dict(year="2019", title="ROH",
                 desc="Leaves ICW after losing to Leyton Buzzard on July 27. Signs with ROH on "
                      "August 8 and creates \"I Believe in Joe Hendry.\""),
            dict(year="2022", title="Back to Impact",
                 desc="Impact signs him on September 15. Wins the Digital Media title from Brian "
                      "Myers on October 22."),
            dict(year="2023", title="266 days",
                 desc="Defends the Digital Media title against Moose, Matt Cardona and Dirty Dango, "
                      "then loses it to Kenny King at Slammiversary on July 15. Wins the Glasgow Cup."),
            dict(year="2024", title="The song goes viral",
                 desc="Reaches No. 4 on the UK Singles Downloads Chart. Debuts on NXT on June 18 and "
                      "loses to Ethan Page at No Mercy. Loses to Nic Nemeth at Bound for Glory."),
            dict(year="2025", title="TNA World Champion",
                 desc="Beats Nemeth at Genesis on January 19. Enters the Royal Rumble at No. 15 and "
                      "faces Randy Orton at WrestleMania 41. Loses the title to Trick Williams on May "
                      "25. WWE signs him in November."),
            dict(year="2026", title="NXT Champion, then Raw",
                 desc="Wins the vacant NXT title on February 3 and loses it at Stand &amp; Deliver on "
                      "April 4. Debuts on Raw with a concert on April 27. Releases Beyond Belief on "
                      "October 5."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents who shaped his record.",
        cards=[
            dict(name="Nic Nemeth",
                 desc="Won the 2024 Slammiversary six-way Hendry was in and beat him at Bound for Glory "
                      "with John Layfield's help. Hendry took the TNA World title from him at Genesis "
                      "2025."),
            dict(name="Trick Williams",
                 desc="Beat him for the TNA World Championship at NXT Battleground 2025 and kept it in "
                      "a four-way at Slammiversary that July."),
            dict(name="Ethan Page",
                 desc="Kept the NXT title against him at No Mercy 2024. Hendry beat Page at Rebellion "
                      "2025. Both lost the 2026 Stand &amp; Deliver four-way."),
            dict(name="Randy Orton",
                 desc="Hendry answered his open challenge at WrestleMania 41 on April 20, 2025 and "
                      "lost to the RKO."),
            dict(name="The Miz",
                 desc="A Saturday Night's Main Event brawl on December 13, 2025, then a Miracle on 34th "
                      "Street Fight on SmackDown that Hendry won."),
            dict(name="Ricky Saints",
                 desc="Nearly won the February 2026 ladder match for the vacant NXT title. Hendry "
                      "beat him at Vengeance Day on March 7."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Music",
        lead="A singer before he was a wrestler. Only what was verified is here.",
        rows=[
            dict(when="2026", title="Beyond Belief", kind="Album",
                 desc="His first album, released October 5, 2026 through WWE Music."),
            dict(when="2026", title="Agent of Shadows", kind="Series",
                 desc="WWE's first ReelShort microdrama. He plays himself alongside Drew McIntyre and "
                      "Jacob Fatu."),
            dict(when="2019&ndash;2024", title="I Believe in Joe Hendry", kind="Single",
                 desc="Written in 2019. Peaked in 2024 at No. 4 on the UK Singles Downloads Chart, No. 6 "
                      "on the UK Singles Sales Chart and No. 4 on the Official Big Top 40."),
            dict(when="Before 2013", title="Lost in Audio", kind="Band",
                 desc="Lead singer of a band that came close to a Sony Music deal. He started making "
                      "music at 15 on GarageBand."),
            dict(when="2014&ndash;2018", title="Amateur wrestling", kind="Sport",
                 desc="British Senior freestyle gold (2017), British Senior Greco-Roman gold (2018) and "
                      "Team Scotland at the 2018 Commonwealth Games."),
        ],
    ),

    # ---------------------------------------------------------------- walk-out
    theme=dict(
        kicker="Entrance theme",
        since="ROH &middot; 2019",
        track="I Believe in Joe Hendry",
        artist="Joe Hendry",
        meta="Self-written &middot; 2019 &middot; UK chart hit 2024",
        note=("He wrote the song during his ROH run in 2019. In 2024, with Hendry on TNA and NXT "
              "television, it went viral and reached No. 4 on the UK Singles Downloads Chart and No. 4 "
              "on the Official Big Top 40. Crowds sang along when he walked out at WrestleMania 41."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="Wrestling Inc.", sub="The single tops UK iTunes",
                 href="https://www.wrestlinginc.com/1571912/tna-wrestling-star-joe-hendrys-new-single-tops-uk-itunes-chart"),
            dict(svc="Last.fm", sub="Track page",
                 href="https://last.fm/music/Joe+Hendry/I+Believe+In+Joe+Hendry"),
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=I+Believe+in+Joe+Hendry"),
        ],
        lineage=[
            dict(date="2013&ndash;2019", title="Parody entrances", who="ICW &middot; Scottish independents"),
            dict(date="2019", title="I Believe in Joe Hendry", who="ROH"),
            dict(date="2024", title="I Believe in Joe Hendry", who="TNA &middot; NXT &middot; UK charts"),
        ],
        foot=("Source: Wikipedia and Wrestling Inc. No Spotify id was verified, and no opened source "
              "confirms the song he uses on Raw, so no entry is marked current."),
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Firsts and totals, stated the way the sources state them.",
        stats=[
            ("126", "TNA World title days"),
            ("1,280", "Discovery Y Division days"),
            ("No. 4", "UK Downloads peak"),
        ],
        rows=[
            dict(name="TNA World Champion at the Royal Rumble and WrestleMania",
                 sub="Wikipedia calls him the first TNA World Champion to do both, in 2025."),
            dict(name="First WWE title",
                 sub="The vacant NXT Championship, won in a ladder match on February 3, 2026."),
            dict(name="Commonwealth Games wrestler",
                 sub="Team Scotland, 2018. British Senior gold in freestyle (2017) and Greco-Roman "
                     "(2018)."),
            dict(name="Chart hit",
                 sub="His entrance song reached No. 4 on the UK Singles Downloads Chart in 2024."),
            dict(name="Record Y Division reign",
                 sub="1,280 days as Discovery Wrestling Y Division Champion, 2019 to 2023."),
        ],
        footnote=("No career win-loss total is published. None was verified. Height and weight are "
                  "billed figures. Reign lengths are computed from sourced start and end dates."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Joe_Hendry"),
        dict(k="TNA", v="Hendry wins the TNA World title at Genesis 2025",
             href="https://tnawrestling.com/2025/01/19/joe-hendry-becomes-the-new-tna-world-champion-at-genesis"),
        dict(k="Wrestling Inc", v="WrestleMania 41 vs. Randy Orton",
             href="https://www.wrestlinginc.com/1839118/tna-world-champion-joe-hendry-answers-loses-randy-orton-challenge-wwe-wrestlemania"),
        dict(k="WWE.com", v="NXT results, February 3, 2026",
             href="https://www.wwe.com/shows/wwenxt/2026-02-03/results"),
        dict(k="Cultaholic", v="Status and SummerSlam, August 2026",
             href="https://cultaholic.com/posts/why-joe-hendry-has-been-absent-from-wwe-tv"),
        dict(k="TV Insider", v="Agent of Shadows interview",
             href="https://www.tvinsider.com/1298792/joe-hendry-wwe-agent-of-shadows-interview/"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Was Joe Hendry TNA World Champion?",
            a="Yes, once. He beat Nic Nemeth at Genesis on January 19, 2025 and lost the title to Trick "
              "Williams at NXT Battleground on May 25, 2025, after 126 days.",
            q_ld="When was Joe Hendry TNA World Champion?",
            a_ld="Joe Hendry was TNA World Champion from January 19, 2025, when he beat Nic Nemeth at "
                 "Genesis, to May 25, 2025, when Trick Williams beat him at NXT Battleground. The reign "
                 "lasted 126 days."),
        dict(
            q="Who did Joe Hendry face at WrestleMania 41?",
            a="Randy Orton. Kevin Owens was hurt, so Orton issued an open challenge on April 20, 2025 in "
              "Las Vegas. Hendry answered it as TNA World Champion and lost to an RKO.",
            q_ld="Who did Joe Hendry wrestle at WrestleMania 41?",
            a_ld="Joe Hendry answered Randy Orton's open challenge at WrestleMania 41 on April 20, 2025, "
                 "at Allegiant Stadium in Las Vegas, and lost to an RKO. He was TNA World Champion at "
                 "the time."),
        dict(
            q="Was Joe Hendry in the Royal Rumble?",
            a="Yes. He entered the 2025 Royal Rumble at No. 15 as TNA World Champion. Roman Reigns "
              "eliminated him.",
            q_ld="Was Joe Hendry in the 2025 Royal Rumble?",
            a_ld="Yes. Joe Hendry entered the 2025 men's Royal Rumble at No. 15 on February 1, 2025, as "
                 "the reigning TNA World Champion, and was eliminated by Roman Reigns."),
        dict(
            q="Has Joe Hendry won the NXT Championship?",
            a="Yes. He won the vacant title in a ladder match on NXT on February 3, 2026, and lost it at "
              "Stand &amp; Deliver on April 4, when Tony D'Angelo pinned him in a four-way.",
            q_ld="When did Joe Hendry win the NXT Championship?",
            a_ld="Joe Hendry won the vacant NXT Championship in a ladder match on NXT on February 3, "
                 "2026, his first WWE title. He lost it on April 4, 2026 at NXT Stand & Deliver, where "
                 "Tony D'Angelo pinned him in a four-way match."),
        dict(
            q="What is Joe Hendry's entrance song?",
            a="\"I Believe in Joe Hendry,\" a song he wrote himself in 2019 during his ROH run. It went "
              "viral in 2024 and reached No. 4 on the UK Singles Downloads Chart.",
            q_ld="What is Joe Hendry's entrance theme called?",
            a_ld="Joe Hendry's entrance theme is \"I Believe in Joe Hendry,\" which he wrote in 2019. "
                 "In 2024 it reached No. 4 on the UK Singles Downloads Chart and No. 4 on the Official "
                 "Big Top 40."),
        dict(
            q="Did Joe Hendry compete in amateur wrestling?",
            a="Yes. He started freestyle at 26, won British Senior titles in freestyle (2017) and "
              "Greco-Roman (2018), and wrestled for Scotland at the 2018 Commonwealth Games.",
            q_ld="Did Joe Hendry wrestle at the Commonwealth Games?",
            a_ld="Yes. Joe Hendry wrestled for Team Scotland at the 2018 Commonwealth Games on the Gold "
                 "Coast and lost in the round of 16. He also won British Senior freestyle gold in 2017 "
                 "and British Senior Greco-Roman gold in 2018."),
        dict(
            q="When did Joe Hendry sign with WWE?",
            a="His WWE signing was reported on November 13, 2025, after WWE bought out his TNA deal. He "
              "won the NXT title in February 2026 and joined Raw in April.",
            q_ld="When did Joe Hendry sign with WWE?",
            a_ld="Joe Hendry's WWE signing was reported on November 13, 2025. WWE bought out his TNA "
                 "contract. He was called up to the Raw roster in April 2026."),
        dict(
            q="What is Joe Hendry doing now?",
            a="He is on Raw. His latest verified match was a loss to Dominik Mysterio on September 6, "
              "2026. He released the album Beyond Belief on October 5 and plays himself in WWE's "
              "ReelShort series Agent of Shadows.",
            q_ld="Is Joe Hendry on WWE Raw?",
            a_ld="Yes. As of November 30, 2026 Joe Hendry is on the WWE Raw roster. His latest verified "
                 "match was a loss to Dominik Mysterio at Sunday Night's Main Event on September 6, "
                 "2026. He released the album Beyond Belief on October 5, 2026."),
        dict(
            q="Where is Joe Hendry from?",
            a="Edinburgh, Scotland. He was born there on May 1, 1988, and has a master's degree in "
              "business and marketing from Heriot-Watt University.",
            q_ld="Where was Joe Hendry born?",
            a_ld="Joe Hendry was born on May 1, 1988 in Edinburgh, Scotland. He holds a master's degree "
                 "in business and marketing from Heriot-Watt University."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Joe Hendry"),
        dict(label="Born", value="May 1, 1988", sub="Edinburgh, Scotland &middot; age 38"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="188 cm (billed)"),
        dict(label="Weight", value="230 lb", sub="104 kg (billed)"),
        dict(label="Debut", value="October 12, 2013"),
        dict(label="Trained by", value="Source Wrestling School", sub="Ace Steel &middot; Killian Dain &middot; Mikey Whiplash &middot; Robbie Brookside"),
        dict(label="WWE debut", value="June 18, 2024", sub="NXT battle royal"),
        dict(label="Moves", value="Standing Ovation &middot; fallaway slam"),
        dict(label="Status", value="Raw", sub="latest match September 6, 2026"),
        dict(label="Also known as", value="Local Hero &middot; The Prestigious One"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1988-05-01",
    bornplace="Edinburgh, Scotland",
    nationality="United Kingdom",
    height_cm=188,
    weight_kg=104,
    ld=dict(
        alternateName=["Local Hero", "The Prestigious One"],
        award=["TNA World Championship (1 reign, 126 days)",
               "NXT Championship (1 reign)",
               "Impact Digital Media Championship (1 reign, 266 days)",
               "WCPW World Championship (1 reign)",
               "ICW Tag Team Championship (1 reign, with Davey Boy)",
               "TNA Male Wrestler of the Year (2024)",
               "British Senior freestyle wrestling champion (2017)"],
        knowsAbout=["Professional wrestling", "Amateur wrestling", "TNA Wrestling", "WWE", "NXT", "Music"],
        description="Joe Hendry is a Scottish professional wrestler and musician from Edinburgh. He "
                    "was TNA World Champion in 2025, wrestled Randy Orton at WrestleMania 41, won the "
                    "NXT Championship in 2026 and is on the WWE Raw roster.",
        sameAs=["https://en.wikipedia.org/wiki/Joe_Hendry"],
    ),
)
