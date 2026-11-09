# -*- coding: utf-8 -*-
"""Raven (Scott Levy) - dossier data.

Compiled November 9, 2026 from data/raven.md, which carries a source URL on every
claim. New page: there was no old Wrestle Lore page to harvest.

The record is a verified sample: title changes, pay-per-view matches and career
milestones whose date and result were confirmed in an opened source. Cagematch is
JavaScript-gated, so no win-loss total is published and record.total is the honest
row count. The web-fetch budget ran out mid-research, so bouts whose exact dates
were not confirmed (Halloween Havoc 1998, Slamboree 1999, Living Dangerously 2000,
No Surrender 2005, Final Resolution 2006, Bound for Glory 2007) live in prose and
the career timeline, not the record table.

Deliberate omissions:
  * No Signature section. No star rating for any Raven match was verified.
  * No walk-out band. His entrance themes were not confirmed in an opened source.
  * No pulse section and no social links. No official account was verified.
  * No finisher named. The moves section was not in the fetched source.
  * Hardcore title count: WWE recognizes 27 reigns; Raven and current Wikipedia say
    39. The page prints 27 as the recognized figure and names 39 as his own count.
  * The WrestleMania X8 Hardcore title claim (single source, contradicts the
    biography) is not printed.
  * Medical and personal details are limited to what he said publicly in a January
    2026 interview (the tremor and the Parkinson's diagnosis he doubts).
"""

ROWS = [
    # ---- WCW as Scotty Flamingo
    dict(result="W", date="1992-06-20", promo="WCW", landmark=True,
         event="Beach Blast", opponent="Brian Pillman",
         stip="As Scotty Flamingo; his first major title", title="WCW Light Heavyweight Championship"),
    dict(result="L", date="1992-07-05", promo="WCW",
         event="WCW", opponent="Brad Armstrong",
         stip="Title change, 15 days into the reign", title="WCW Light Heavyweight Championship"),
    # ---- WWF as Johnny Polo
    dict(result="L", date="1994-10-02", promo="WWF",
         event="WWF, Auburn Hills", opponent="Adam Bomb",
         stip="His last WWF match as Johnny Polo", title=""),
    # ---- ECW 1995-1997
    dict(result="W", date="1995-04-08", promo="ECW",
         event="Three Way Dance", opponent="Tommy Dreamer",
         stip="First singles win over Dreamer in their feud", title=""),
    dict(result="W", date="1995-06-30", promo="ECW", type="tag", landmark=True,
         event="Mountain Top Madness", opponent="The Public Enemy",
         stip="Tag, with Stevie Richards; first ECW title", title="ECW World Tag Team Championship"),
    dict(result="L", date="1995-09-16", promo="ECW", type="tag",
         event="ECW", opponent="The Pitbulls",
         stip="Tag, with Stevie Richards; titles lost to his former Nest members",
         title="ECW World Tag Team Championship"),
    dict(result="W", date="1995-10-07", promo="ECW", type="tag",
         event="South Philly Jam", opponent="Opponents not named in source",
         stip="Tag, with Stevie Richards; titles regained", title="ECW World Tag Team Championship"),
    dict(result="L", date="1995-10-07", promo="ECW", type="tag",
         event="South Philly Jam", opponent="The Public Enemy",
         stip="Tag, with Stevie Richards; titles lost the same night",
         title="ECW World Tag Team Championship"),
    dict(result="W", date="1996-01-27", promo="ECW", landmark=True,
         event="ECW Arena, Philadelphia", opponent="The Sandman",
         stip="First world title; a 252-day reign", title="ECW World Heavyweight Championship"),
    dict(result="L", date="1996-10-05", promo="ECW",
         event="Ultimate Jeopardy", opponent="The Sandman",
         stip="Sandman pinned Stevie Richards in Raven's place to take the title",
         title="ECW World Heavyweight Championship"),
    dict(result="W", date="1996-12-07", promo="ECW", landmark=True,
         event="Holiday Hell", opponent="The Sandman",
         stip="Barbed wire match; second world title", title="ECW World Heavyweight Championship"),
    dict(result="L", date="1997-04-13", promo="ECW", landmark=True,
         event="Barely Legal", opponent="Terry Funk",
         stip="Main event of ECW's first pay-per-view", title="ECW World Heavyweight Championship"),
    dict(result="L", date="1997-06-06", promo="ECW", landmark=True,
         event="Wrestlepalooza", opponent="Tommy Dreamer",
         stip="Loser Leaves ECW; Dreamer finally wins the feud", title=""),
    # ---- WCW 1997-1999
    dict(result="W", date="1997-08-21", promo="WCW",
         event="Clash of the Champions XXXV", opponent="Stevie Richards",
         stip="Singles, two months after his WCW return", title=""),
    dict(result="W", date="1998-04-19", promo="WCW", landmark=True,
         event="Spring Stampede", opponent="Diamond Dallas Page",
         stip="Raven's Rules match, 11:52, Denver", title="WCW United States Championship"),
    dict(result="L", date="1998-04-20", promo="WCW", landmark=True,
         event="Nitro", opponent="Goldberg",
         stip="Loses the title the next night", title="WCW United States Championship"),
    dict(result="L", date="1998-09-13", promo="WCW", landmark=True,
         event="Fall Brawl", opponent="Saturn",
         stip="The Flock disbands on a Raven loss; Kidman helped Saturn", title=""),
    # ---- ECW 1999-2000
    dict(result="W", date="1999-08-26", promo="ECW", type="tag", landmark=True,
         event="The Last Show at the Madhouse, New York", opponent="The Dudley Boyz",
         stip="Tag, with Tommy Dreamer, on the night of his ECW return",
         title="ECW World Tag Team Championship"),
    # ---- WWF 2000-2003
    dict(result="W", date="2000-12-22", promo="WWF", landmark=True,
         event="WWF, Chattanooga", opponent="Steve Blackman",
         stip="First of his record Hardcore reigns", title="WWF Hardcore Championship"),
    dict(result="L", date="2001-04-01", promo="WWF", landmark=True,
         event="WrestleMania X-Seven", opponent="Kane",
         stip="Triple threat with Big Show; his only WrestleMania match",
         title="WWF Hardcore Championship"),
    # ---- TNA
    dict(result="L", date="2003-09-17", promo="TNA",
         event="TNA weekly pay-per-view", opponent="Shane Douglas",
         stip="Hair vs hair", title=""),
    dict(result="W", date="2005-06-19", promo="TNA", landmark=True,
         event="Slammiversary", opponent="A.J. Styles, Abyss, Sean Waltman & Monty Brown",
         stip="King of the Mountain, 14:17; hung the belt to win", title="NWA World Heavyweight Championship"),
    dict(result="L", date="2005-09-15", promo="TNA", landmark=True,
         event="Border City Wrestling, Oldcastle, Ontario", opponent="Jeff Jarrett",
         stip="Ends an 88-day reign at an outside show", title="NWA World Heavyweight Championship"),
    dict(result="W", date="2010-11-12", promo="TNA", landmark=True,
         event="Farewell at the Asylum", opponent="A.J. Styles",
         stip="His final TNA match", title=""),
    # ---- MLW
    dict(result="L", date="2023-04-08", promo="IND",
         event="MLW Battle Riot V", opponent="The Battle Riot field",
         stip="Entrant, did not win; leader of The Calling", title=""),
]

DATA = dict(
    slug="raven",
    name="Raven",
    realname="Scott Levy",
    epithet="Quoth the Raven",
    hook="Record, Titles & the Flock",
    art="raven",

    meta_desc=("Raven (Scott Levy): two-time ECW World Heavyweight Champion, Raven's Nest and "
               "The Flock, the Tommy Dreamer and Sandman feuds, WCW United States champion, "
               "record Hardcore title holder, 2005 NWA World champion in TNA, TNA Hall of Fame "
               "2022. Full sourced record and career."),
    og_desc=("Scotty Flamingo, Johnny Polo, then Raven: two ECW World titles, the Sandman "
             "crucifixion, The Flock, the Hardcore title record and the Slammiversary ladder, "
             "all sourced."),
    tw_desc="Raven: the grunge cult leader of ECW, two-time world champion, and the most frequent Hardcore champion WWE ever had.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1988",
    height_imp="6&#8242;1&#8243;",
    weight_lb="235",
    world_titles="3",
    vitals_tagline="Quoth the Raven, Nevermore",
    support_note="Podcast &middot; Documentary &middot; Watch",
    sp_items=[
        dict(ic="RE", title="The Raven Effect", sub="His podcast",
             tag="Listen", href="https://en.wikipedia.org/wiki/Raven_(wrestler)"),
        dict(ic="NM", title="Nevermore: The Raven Effect", sub="2025 documentary",
             tag="Read", href="https://www.vice.com/en/article/nevermore-the-raven-effect-documentary-on-ecw-legend-sets-release-date/"),
        dict(ic="CV", title="Chris Van Vliet interview", sub="January 2026",
             tag="Watch", charity=True,
             href="https://chrisvanvliet.com/2026/01/08/ravens-most-hardcore-ecw-moments-early-onset-parkinsons-wrestlemania-tna-wwe-run/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="2&times; ECW World Champion &middot; NWA World Champion 2005 &middot; TNA Hall of Fame 2022",
    hero_tag="Philadelphia, Pennsylvania &middot; billed from Short Hills, New Jersey, and The Bowery "
             "&middot; <em>WCW &middot; WWF &middot; ECW &middot; TNA &middot; MLW &middot; 1988&ndash;2023</em>",
    now_label="NOW",
    now_bold="Podcast host, TNA Hall of Famer",
    now_tail=(" &middot; hosts The Raven Effect; subject of the 2025 documentary Nevermore; last "
              "verified match at MLW Battle Riot V on April 8, 2023, and none found in 2026"),
    hstats=[
        dict(value="3",    x=True,  label="World Titles"),
        dict(value="27",   x=True,  label="Hardcore Reigns, WWE Count"),
        dict(value="4",    x=True,  label="ECW Tag Titles"),
        dict(value="2022", x=False, label="TNA Hall of Fame"),
    ],
    ghost_link="From Scotty Flamingo to the leader of the Nest",
    vlabel="Est. 1988 &middot; Philadelphia",
    mono="R",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Raven</b> was the brooding center of ECW in its loudest years. He arrived on Hardcore "
        "TV in January 1995 as a grunge-era cult leader who surrounded himself with followers "
        "called the Nest. Over the next "
        "two years he tormented Tommy Dreamer, took Beulah McGillicutty away from him, and traded "
        "the ECW World Heavyweight Championship back and forth with The Sandman. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">ECW World Heavyweight Championship reigns, January 1996 and December 1996</span></span>'
        "He won it first on January 27, 1996 and held it 252 days. He lost it when Sandman pinned "
        "Stevie Richards in his place at Ultimate Jeopardy, took it back in a barbed wire match at "
        "Holiday Hell on December 7, 1996, and dropped it to Terry Funk in the main event of "
        "Barely Legal, ECW's first pay-per-view.",

        "He had already been two other people. Scott Levy was born in Philadelphia on September 8, "
        "1964, trained under Larry Sharpe at the Monster Factory, and debuted on February 20, 1988. "
        "As Scotty Flamingo he beat Brian Pillman for the WCW Light Heavyweight Championship at "
        "Beach Blast in June 1992. As Johnny Polo in the WWF he was a preppy manager who led The "
        "Quebecers to three tag title reigns, did color commentary, and worked as an associate "
        "producer on Monday Night Raw. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1997</span>'
        '<span class="pull-cap">Lost the Loser Leaves ECW match to Tommy Dreamer at Wrestlepalooza, June 6</span></span>'
        "Dreamer finally beat him in the Loser Leaves ECW match on June 6, 1997, and Raven went to "
        "WCW. There he built The Flock, a new set of followers bound by Raven's Rules, beat Diamond "
        "Dallas Page for the United States Championship at Spring Stampede 1998, and lost it to "
        "Goldberg on Nitro the next night. Saturn freed the Flock from him at Fall Brawl that "
        "September.",

        "The rest of his career kept moving. He came back to ECW on August 26, 1999 and won the tag "
        "titles that night with Dreamer, his old enemy. In the WWF from 2000 he became the most "
        "frequent Hardcore champion in the title's history. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">27</span>'
        '<span class="pull-cap">Hardcore Championship reigns recognized by WWE; Raven counts 39</span></span>'
        "WWE recognizes 27 reigns; Raven says he counted 39, and current Wikipedia lists 39. In TNA "
        "he won the NWA World Heavyweight Championship by climbing a ladder in the King of the "
        "Mountain match at Slammiversary on June 19, 2005, then defended it against Abyss, whose "
        "feud with him ran through Monster's Ball matches for years. He led The Gathering, with a "
        "young CM Punk, and later Serotonin. His last TNA match was a win over A.J. Styles on "
        "November 12, 2010.",

        "The crucifixion angle is the part of his ECW run that is most often retold, and it is "
        "worth stating plainly. At High Incident on October 26, 1996, the Nest tied The Sandman to "
        "a cross in the ring. The angle drew wide criticism. Kurt Angle cut ties with ECW, and the angle is credited with delaying ECW's "
        "pay-per-view debut. Paul Heyman had Raven apologize to the crowd. In January 2026 Raven "
        "said he did not think it pushed the envelope and called it &ldquo;a metaphor.&rdquo;",

        "TNA inducted him into its Hall of Fame at Bound for Glory on October 7, 2022, with Tommy "
        "Dreamer giving the speech. He wrestled in MLW in 2023 as the leader of The Calling and "
        "entered Battle Riot V on April 8 that year. He hosts the podcast The Raven Effect, and the "
        "documentary Nevermore: The Raven Effect reached Amazon Prime on November 18, 2025. In a "
        "January 2026 interview he said doctors had told him he has early-onset Parkinson's, that "
        "he doubts it, and that a tremor is his only symptom. He said he has been sober for years.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WCW", "WWF", "ECW", "TNA", "IND"],
        promo_labels={"WCW": "WCW", "WWF": "WWF", "ECW": "ECW", "TNA": "TNA", "IND": "MLW &amp; indies"},
        stats=[
            ("2&times;", "ECW World titles"),
            ("4&times;", "ECW Tag titles"),
            ("1&times;", "WCW US title"),
            ("27",       "Hardcore reigns (WWE)"),
            ("2005",     "NWA World champion"),
            ("2010",     "Last TNA match"),
        ],
        lead=("Twenty-five documented bouts and title changes from 1992 to 2023, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. Bouts whose exact dates were not confirmed, including Halloween Havoc "
              "1998 and Bound for Glory 2007, are in the career timeline instead. Filter by "
              "promotion or match type, tap a column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",        "World title reigns"),
            ("2&times;", "ECW World"),
            ("1&times;", "NWA World"),
            ("2022",     "TNA Hall of Fame"),
        ],
        lead=("Two ECW World titles, one NWA World title, and more Hardcore title wins than anyone. "
              "The Hardcore count depends on who is counting."),
        rows=[
            dict(ic="E", name="ECW World Heavyweight Championship", count="2",
                 sub="January 27, 1996, from The Sandman, 252 days; lost October 5, 1996 at Ultimate "
                     "Jeopardy &middot; December 7, 1996, Holiday Hell, barbed wire match, from The "
                     "Sandman; lost to Terry Funk at Barely Legal, April 13, 1997"),
            dict(ic="N", name="NWA World Heavyweight Championship", count="1",
                 sub="June 19, 2005, Slammiversary, King of the Mountain over A.J. Styles, Abyss, Sean "
                     "Waltman and Monty Brown &middot; lost to Jeff Jarrett September 15, 2005 in "
                     "Oldcastle, Ontario"),
            dict(ic="ET", name="ECW World Tag Team Championship", count="4",
                 sub="With Stevie Richards: June 30, 1995 and October 7, 1995 &middot; with Tommy "
                     "Dreamer: August 26, 1999, from the Dudley Boyz &middot; with Mike Awesome: "
                     "March 4, 2000, lost to the Impact Players at Living Dangerously"),
            dict(ic="HC", name="WWF Hardcore Championship", count="27",
                 sub="WWE&rsquo;s recognized count, the most in the title&rsquo;s history &middot; "
                     "Raven says 39 &middot; first reign December 22, 2000, over Steve Blackman in "
                     "Chattanooga"),
            dict(ic="US", name="WCW United States Championship", count="1",
                 sub="April 19, 1998, Spring Stampede, Raven&rsquo;s Rules match over Diamond Dallas "
                     "Page &middot; lost to Goldberg on Nitro the next night"),
            dict(ic="WT", name="WCW World Tag Team Championship", count="1",
                 sub="With Saturn, won at Slamboree 1999 &middot; lost about three weeks later to "
                     "The Jersey Triad"),
            dict(ic="LH", name="WCW Light Heavyweight Championship", count="1",
                 sub="As Scotty Flamingo &middot; June 20, 1992, Beach Blast, from Brian Pillman "
                     "&middot; lost to Brad Armstrong July 5, 1992"),
            dict(ic="HOF", name="TNA Hall of Fame", count="1",
                 sub="October 7, 2022, Bound for Glory &middot; inducted by Tommy Dreamer"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He never worked alone for long. Every promotion got a new set of followers.",
        cards=[
            dict(era="ECW &middot; 1995&ndash;1997",
                 name="Raven's Nest",
                 members="Stevie Richards, Beulah McGillicutty, The Pitbulls, The Dudley Boyz, Cactus Jack, The Blue Meanie, Super Nova, Johnny Hotbody, Tony Stetson",
                 desc="Formed with Stevie Richards in January 1995. Cactus Jack joined in August 1995 "
                      "and The Blue Meanie in November. The Nest crucified The Sandman at High "
                      "Incident in October 1996."),
            dict(era="WCW &middot; 1997&ndash;1998",
                 name="The Flock",
                 members="Saturn, Kanyon, Kidman, Stevie Richards, Lodi, Riggs, Hammer, Horace, Reese, Sick Boy",
                 desc="Formed in August 1997 and run under Raven's Rules. It ended at Fall Brawl on "
                      "September 13, 1998, when Saturn beat Raven and won the members their freedom."),
            dict(era="TNA &middot; 2003",
                 name="The Gathering",
                 members="Raven, Julio Dinero, Alexis Laree, CM Punk",
                 desc="His first TNA group. CM Punk joined soon after it formed, and Punk and Dinero "
                      "turned on Raven on December 17, 2003."),
            dict(era="TNA &middot; 2006&ndash;2007",
                 name="Serotonin",
                 members="Led by Raven",
                 desc="Formed in 2006 as The New Movement and renamed Serotonin."),
            dict(era="MLW &middot; 2023",
                 name="The Calling",
                 members="Led by Raven",
                 desc="His MLW faction, active by March 2023. He entered Battle Riot V on April 8, 2023."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Several names before the one that stuck.",
        cards=[
            dict(mono="SB", era="Territories &middot; 1988&ndash;1992", name="Scotty the Body / Scott Anthony",
                 desc="Puerto Rico, the CWA in Memphis as Scotty the Body, Pacific Northwest, and the "
                      "Global Wrestling Federation as Scott Anthony."),
            dict(mono="SF", era="WCW &middot; 1992&ndash;1993", name="Scotty Flamingo",
                 desc="Beat Brian Pillman for the Light Heavyweight Championship at Beach Blast on "
                      "June 20, 1992."),
            dict(mono="JP", era="WWF &middot; 1993&ndash;1994", name="Johnny Polo",
                 desc="The preppy manager of Adam Bomb and The Quebecers, a color commentator and a "
                      "Raw associate producer."),
            dict(mono="R", era="ECW &middot; 1995&ndash;1997", name="Raven, leader of the Nest",
                 desc="The grunge cult leader. Two ECW World titles and the feuds with Dreamer and "
                      "Sandman."),
            dict(mono="FL", era="WCW &middot; 1997&ndash;1999", name="Raven of The Flock",
                 desc="Raven's Rules, the United States title, and a tag title run with Saturn."),
            dict(mono="HC", era="WWF &middot; 2000&ndash;2003", name="The Hardcore champion",
                 desc="27 recognized Hardcore title reigns, plus WrestleMania X-Seven."),
            dict(mono="NW", era="TNA &middot; 2003&ndash;2010", name="The NWA World champion",
                 desc="The Gathering, Serotonin, the Abyss feud and the 2005 King of the Mountain win."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Monster Factory trainee to ECW World champion, then a decade on the road between promotions.",
        rows=[
            dict(year="1988", title="Debut",
                 desc="Trained by Larry Sharpe at the Monster Factory, he debuts against Jimmy Jack Funk "
                      "on February 20."),
            dict(year="1992", title="Scotty Flamingo",
                 desc="Wins the WCW Light Heavyweight Championship from Brian Pillman at Beach Blast on "
                      "June 20 and loses it to Brad Armstrong on July 5."),
            dict(year="1993", title="Johnny Polo",
                 desc="First seen on WWF Superstars on May 22. Manages Adam Bomb, then The Quebecers to "
                      "three tag title reigns."),
            dict(year="1994", title="Last WWF match",
                 desc="Loses to Adam Bomb in Auburn Hills on October 2."),
            dict(year="1995", title="Raven arrives in ECW",
                 desc="Debuts on Hardcore TV in January with Stevie Richards. Beats Tommy Dreamer on "
                      "April 8 and wins the tag titles with Richards on June 30."),
            dict(year="1996", title="Two world titles and the cross",
                 desc="Beats The Sandman for the ECW World title on January 27, loses it October 5, "
                      "crucifies Sandman at High Incident on October 26, and regains the title at "
                      "Holiday Hell on December 7."),
            dict(year="1997", title="Barely Legal, then out",
                 desc="Loses the title to Terry Funk on April 13 and the Loser Leaves ECW match to "
                      "Dreamer on June 6. Returns to WCW on June 30 and forms The Flock in August."),
            dict(year="1998", title="United States champion",
                 desc="Beats Diamond Dallas Page at Spring Stampede on April 19 and loses to Goldberg "
                      "the next night. Saturn frees the Flock at Fall Brawl on September 13. Loses to "
                      "Chris Jericho at Halloween Havoc."),
            dict(year="1999", title="Back to ECW",
                 desc="Wins the WCW tag titles with Saturn at Slamboree. Leaves WCW in August and wins "
                      "the ECW tag titles with Dreamer on August 26."),
            dict(year="2000", title="Into the WWF",
                 desc="Wins the ECW tag titles with Mike Awesome on March 4. Last televised ECW match "
                      "July 15. Debuts at Unforgiven on September 24 and wins his first Hardcore title "
                      "on December 22."),
            dict(year="2001", title="WrestleMania X-Seven",
                 desc="Loses the Hardcore title to Kane in a triple threat with Big Show on April 1."),
            dict(year="2003", title="Released, then TNA",
                 desc="WWE releases him January 20. Two days later he debuts in TNA by stealing the NWA "
                      "World title belt from Jeff Jarrett. Loses a hair match to Shane Douglas on "
                      "September 17."),
            dict(year="2005", title="NWA World champion",
                 desc="Wins King of the Mountain at Slammiversary on June 19 and loses the title to "
                      "Jarrett on September 15."),
            dict(year="2006", title="Leaves and returns",
                 desc="Loses to Sean Waltman at Final Resolution under a leave-TNA stipulation and "
                      "returns at Lockdown on April 23."),
            dict(year="2007", title="Monster's Ball",
                 desc="Abyss beats him in a Monster's Ball match at Bound for Glory."),
            dict(year="2010", title="Farewell at the Asylum",
                 desc="Released in March 2008 and back in May 2009, he wrestles his last TNA match on "
                      "November 12, 2010, a win over A.J. Styles."),
            dict(year="2022", title="TNA Hall of Fame",
                 desc="Inducted by Tommy Dreamer at Bound for Glory on October 7."),
            dict(year="2023", title="MLW",
                 desc="Leads The Calling and enters Battle Riot V on April 8."),
            dict(year="2025", title="Nevermore",
                 desc="The documentary Nevermore: The Raven Effect screens in August and September and "
                      "reaches Amazon Prime on November 18."),
            dict(year="2026", title="Talking, not wrestling",
                 desc="Hosts The Raven Effect. In January he speaks about a tremor and an early-onset "
                      "Parkinson's diagnosis he doubts. No match found this year."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he could not shake.",
        cards=[
            dict(name="Tommy Dreamer",
                 desc="The defining feud of his career. Raven beat him again and again from 1995, took "
                      "Beulah McGillicutty, and landed the chair shot of July 15, 1995. Dreamer won the "
                      "Loser Leaves ECW match on June 6, 1997. They won the ECW tag titles together in "
                      "1999, and Dreamer inducted him into the TNA Hall of Fame in 2022."),
            dict(name="The Sandman",
                 desc="Four ECW World title changes between them in 1996, mind games with Sandman's "
                      "ex-wife and son, and the crucifixion at High Incident on October 26, 1996."),
            dict(name="Diamond Dallas Page",
                 desc="Raven took his United States title in a Raven's Rules match at Spring Stampede on "
                      "April 19, 1998."),
            dict(name="Saturn",
                 desc="The Flock member who beat him at Fall Brawl 1998 and freed the group. They won "
                      "the WCW tag titles together at Slamboree 1999."),
            dict(name="Abyss",
                 desc="His long TNA feud: a 2005 No Surrender title defense, Monster's Ball matches, a "
                      "Bound for Glory 2007 loss and a Hangman's Horror match on Impact."),
            dict(name="Jeff Jarrett",
                 desc="Raven stole his NWA World title belt on his TNA debut in January 2003. Jarrett "
                      "took the real title from him on September 15, 2005."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Film",
        lead="He talks for a living now.",
        rows=[
            dict(when="1993&ndash;94", title="Radio WWF and Raw", kind="Broadcast",
                 desc="As Johnny Polo he co-hosted Radio WWF, did color commentary and worked as an "
                      "associate producer of Monday Night Raw."),
            dict(when="Podcast", title="The Raven Effect", kind="Podcast",
                 desc="Co-hosted with Rich Bocchini and Joseph Feeney III."),
            dict(when="2025", title="Nevermore: The Raven Effect", kind="Film",
                 desc="Documentary directed by Geordie Day, with Chris Jericho, Diamond Dallas Page, Rob "
                      "Van Dam, Tommy Dreamer and The Sandman. Raven said he wanted it to show "
                      "&ldquo;all my baggage, all my issues.&rdquo;"),
            dict(when="2026", title="Chris Van Vliet interview", kind="Interview",
                 desc="Recorded at the DDPY Performance Center: the crucifixion, the WrestleMania "
                      "X-Seven golf cart, the Hardcore count, and his health."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("27", "Hardcore reigns, WWE count"),
            ("252", "Day first ECW World reign"),
            ("4", "Promotions where he held gold"),
        ],
        rows=[
            dict(name="Most Hardcore Championship reigns in the title's history",
                 sub="27 recognized by WWE. Raven says 39, and current Wikipedia lists 39."),
            dict(name="Two-time ECW World Heavyweight Champion",
                 sub="January 27, 1996 (252 days) and December 7, 1996, both from The Sandman."),
            dict(name="Main event of ECW's first pay-per-view",
                 sub="Barely Legal, April 13, 1997: lost the title to Terry Funk."),
            dict(name="Won a world title by ladder",
                 sub="King of the Mountain, Slammiversary, June 19, 2005, NWA World Heavyweight Championship."),
            dict(name="Champion in WCW under two names",
                 sub="Light Heavyweight as Scotty Flamingo (1992); United States and tag team as Raven (1998, 1999)."),
            dict(name="Four ECW tag title reigns with three partners",
                 sub="Stevie Richards twice, Tommy Dreamer, Mike Awesome."),
            dict(name="TNA Hall of Fame, Class of 2022",
                 sub="Inducted by Tommy Dreamer at Bound for Glory, October 7, 2022."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Wikipedia's "
                  "references cite other regional titles whose reign details were not confirmed, so "
                  "they are not counted here."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Raven_(wrestler)"),
        dict(k="Wikipedia", v="Raven's Nest and The Flock", href="https://en.wikipedia.org/wiki/Raven%27s_Nest"),
        dict(k="Wikipedia", v="WWE Hardcore Championship", href="https://en.wikipedia.org/wiki/WWE_Hardcore_Championship"),
        dict(k="Wikipedia", v="Slammiversary 2005", href="https://en.wikipedia.org/wiki/Slammiversary_(2005)"),
        dict(k="Wikipedia", v="Spring Stampede 1998", href="https://en.wikipedia.org/wiki/Spring_Stampede_(1998)"),
        dict(k="Wrestling Inc.", v="27 or 39 Hardcore titles, November 2022",
             href="https://www.wrestlinginc.com/1080002/raven-clarifies-how-many-times-he-won-wwe-hardcore-championship"),
        dict(k="Chris Van Vliet", v="January 2026 interview",
             href="https://chrisvanvliet.com/2026/01/08/ravens-most-hardcore-ecw-moments-early-onset-parkinsons-wrestlemania-tna-wwe-run/"),
        dict(k="VICE", v="Nevermore documentary release",
             href="https://www.vice.com/en/article/nevermore-the-raven-effect-documentary-on-ecw-legend-sets-release-date/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/raven.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times was Raven ECW World Heavyweight Champion?",
            a="Twice. He beat The Sandman on January 27, 1996 and held the title 252 days, then beat "
              "Sandman again in a barbed wire match at Holiday Hell on December 7, 1996. Terry Funk "
              "took it from him at Barely Legal on April 13, 1997.",
            q_ld="How many times was Raven ECW World Heavyweight Champion?",
            a_ld="Raven was ECW World Heavyweight Champion twice. He won it from The Sandman on January "
                 "27, 1996 and again on December 7, 1996 at Holiday Hell, and lost it to Terry Funk at "
                 "Barely Legal on April 13, 1997."),
        dict(
            q="What was the Raven and Sandman crucifixion angle?",
            a="At ECW High Incident on October 26, 1996, Raven's Nest tied The Sandman to a cross in the "
              "ring. It was widely criticized. Kurt Angle cut ties with ECW over it, it is credited with "
              "delaying ECW's pay-per-view debut, and Paul Heyman had Raven apologize to the crowd. "
              "Raven later called it a metaphor.",
            q_ld="What was the Raven crucifixion angle in ECW?",
            a_ld="On October 26, 1996 at ECW High Incident, Raven's Nest crucified The Sandman in the "
                 "ring. The angle drew widespread criticism, led Kurt Angle to cut ties with ECW, "
                 "delayed ECW's first pay-per-view, and ended with Raven apologizing at Paul Heyman's "
                 "instruction."),
        dict(
            q="How many times did Raven win the Hardcore Championship?",
            a="WWE recognizes 27 reigns, the most anyone held. Raven says the real number is 39, and "
              "current Wikipedia lists 39. His first reign began on December 22, 2000, when he beat "
              "Steve Blackman in Chattanooga.",
            q_ld="How many times did Raven win the WWE Hardcore Championship?",
            a_ld="WWE credits Raven with 27 Hardcore Championship reigns, the most in the title's "
                 "history. Raven has said he won it 39 times, a figure current Wikipedia also lists."),
        dict(
            q="Was Raven Johnny Polo and Scotty Flamingo?",
            a="Yes. As Scotty Flamingo he won the WCW Light Heavyweight Championship from Brian Pillman "
              "at Beach Blast on June 20, 1992. As Johnny Polo he managed The Quebecers in the WWF in "
              "1993 and 1994 and worked on Raw as a commentator and associate producer.",
            q_ld="Was Raven also Johnny Polo and Scotty Flamingo?",
            a_ld="Yes. Scott Levy wrestled as Scotty Flamingo in WCW, winning the Light Heavyweight "
                 "Championship in 1992, and worked as Johnny Polo in the WWF in 1993 and 1994 before "
                 "becoming Raven in ECW in 1995."),
        dict(
            q="Did Raven win a world title in TNA?",
            a="Yes. He won the NWA World Heavyweight Championship in the King of the Mountain match at "
              "Slammiversary on June 19, 2005, over A.J. Styles, Abyss, Sean Waltman and Monty Brown. "
              "Jeff Jarrett beat him for it on September 15, 2005.",
            q_ld="Did Raven win the NWA World Heavyweight Championship?",
            a_ld="Yes. Raven won the NWA World Heavyweight Championship at TNA Slammiversary on June 19, "
                 "2005 in a King of the Mountain match and lost it to Jeff Jarrett on September 15, "
                 "2005."),
        dict(
            q="What was The Flock?",
            a="Raven's WCW faction, formed in August 1997. Saturn, Kanyon, Kidman, Stevie Richards, "
              "Lodi, Riggs, Hammer, Horace, Reese and Sick Boy were members. It ended at Fall Brawl on "
              "September 13, 1998, when Saturn beat Raven and freed the others.",
            q_ld="What was The Flock in WCW?",
            a_ld="The Flock was Raven's faction in WCW from August 1997. It disbanded at Fall Brawl on "
                 "September 13, 1998, when Saturn defeated Raven under a stipulation that freed the "
                 "members."),
        dict(
            q="Why did Raven leave ECW in 1997?",
            a="He lost a Loser Leaves ECW match to Tommy Dreamer at Wrestlepalooza on June 6, 1997, "
              "after more than two years of beating him. He returned to WCW on June 30, 1997.",
            q_ld="Why did Raven leave ECW in 1997?",
            a_ld="Raven lost a Loser Leaves ECW match to Tommy Dreamer at Wrestlepalooza on June 6, "
                 "1997, and joined WCW later that month."),
        dict(
            q="What is Raven's real name and how old is he?",
            a="Scott Levy. He was born in Philadelphia on September 8, 1964, so he is 62 as of November "
              "2026.",
            q_ld="What is Raven the wrestler's real name?",
            a_ld="Raven's real name is Scott Levy. He was born on September 8, 1964 in Philadelphia, "
                 "Pennsylvania."),
        dict(
            q="Is Raven in a Hall of Fame?",
            a="Yes, the TNA Hall of Fame. Tommy Dreamer inducted him at Bound for Glory on October 7, "
              "2022. He is not in the WWE Hall of Fame.",
            q_ld="Is Raven in the TNA Hall of Fame?",
            a_ld="Yes. Raven was inducted into the TNA (Impact) Hall of Fame at Bound for Glory on "
                 "October 7, 2022 by Tommy Dreamer."),
        dict(
            q="Did Raven wrestle at WrestleMania?",
            a="Once, at WrestleMania X-Seven on April 1, 2001. He lost the Hardcore Championship to "
              "Kane in a triple threat that included Big Show.",
            q_ld="Did Raven ever wrestle at WrestleMania?",
            a_ld="Raven wrestled at WrestleMania X-Seven on April 1, 2001, losing the Hardcore "
                 "Championship to Kane in a triple threat match that also included Big Show."),
        dict(
            q="What is Raven doing in 2026?",
            a="He hosts the podcast The Raven Effect and promoted the documentary Nevermore: The Raven "
              "Effect. No match was found for him in 2026; his last verified appearance was MLW Battle "
              "Riot V in April 2023. In January 2026 he said he has a tremor and an early-onset "
              "Parkinson's diagnosis he doubts, and that he takes no medication for it.",
            q_ld="What is Raven doing in 2026?",
            a_ld="As of November 9, 2026, Raven hosts the podcast The Raven Effect and has no verified "
                 "matches in 2026. In a January 2026 interview he discussed a tremor and an early-onset "
                 "Parkinson's diagnosis that he said he doubts."),
        dict(
            q="What is Raven's catchphrase?",
            a="&ldquo;Quoth the Raven, Nevermore.&rdquo;",
            q_ld="What is Raven's catchphrase?",
            a_ld="Raven's catchphrase is \"Quoth the Raven, Nevermore.\""),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Scott Levy"),
        dict(label="Born", value="September 8, 1964", sub="Philadelphia, Pennsylvania &middot; age 62"),
        dict(label="Billed from", value="Short Hills, New Jersey",
             sub="also Palm Beach, Florida, and The Bowery, by era"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed"),
        dict(label="Weight", value="235 lb", sub="107 kg &middot; as billed"),
        dict(label="Trained by", value="Larry Sharpe", sub="Monster Factory, New Jersey"),
        dict(label="Debut", value="February 20, 1988", sub="against Jimmy Jack Funk"),
        dict(label="ECW debut", value="January 1995", sub="Hardcore TV, introduced by Stevie Richards"),
        dict(label="Last TNA match", value="November 12, 2010", sub="W over A.J. Styles"),
        dict(label="Hall of Fame", value="TNA, 2022", sub="inducted by Tommy Dreamer"),
        dict(label="Also known as", value="Scotty Flamingo &middot; Johnny Polo &middot; Scotty the Body"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1964-09-08",
    bornplace="Philadelphia, Pennsylvania, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=107,
    ld=dict(
        alternateName=["Scott Levy", "Scotty Flamingo", "Johnny Polo", "Scotty the Body", "Scott Anthony"],
        award=["ECW World Heavyweight Championship (2 reigns, 1996-1997)",
               "NWA World Heavyweight Championship (1 reign, 2005)",
               "ECW World Tag Team Championship (4 reigns)",
               "WWF Hardcore Championship (27 reigns recognized by WWE)",
               "WCW United States Heavyweight Championship (1 reign, 1998)",
               "WCW World Tag Team Championship (1 reign, with Saturn, 1999)",
               "WCW Light Heavyweight Championship (1 reign, 1992)",
               "TNA Hall of Fame (2022)"],
        knowsAbout=["Professional wrestling", "ECW", "WCW", "WWE", "TNA Wrestling"],
        description="Raven (Scott Levy) is an American professional wrestler. He led Raven's Nest in "
                    "ECW, where he won the ECW World Heavyweight Championship twice in 1996 during "
                    "feuds with Tommy Dreamer and The Sandman, then led The Flock in WCW and won the "
                    "WCW United States Championship in 1998. In the WWF he held the Hardcore "
                    "Championship a recognized 27 times, the most in its history. In TNA he won the "
                    "NWA World Heavyweight Championship in 2005, and he was inducted into the TNA Hall "
                    "of Fame in 2022. He earlier wrestled as Scotty Flamingo in WCW and worked as "
                    "Johnny Polo in the WWF.",
        sameAs=["https://en.wikipedia.org/wiki/Raven_(wrestler)"],
    ),
)
