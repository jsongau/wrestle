# -*- coding: utf-8 -*-
"""Christopher Daniels - dossier data.

Compiled November 9, 2026 from data/christopher-daniels.md. Every fact below is
traced there to a URL (Wikipedia and its event/title-history pages, Rolling
Stone, Fightful, Wrestling Inc., Sports Illustrated, F4W, Cultaholic,
Sportskeeda, TheSportster).

Harvested from the old ~909-word page and REJECTED after verification:
  * "TNA World Heavyweight Champion, 2012" and "lost to Kurt Angle at Bound for
    Glory 2012 for the world title": false. He never held the TNA World title;
    BFG 2012 was a tag title three-way.
  * ROH rows dated 2004 (Scramble Cage Melee, Death Before Dishonor II, Final
    Battle vs CM Punk): impossible, he was out of ROH from January 10, 2004 to
    June 18, 2005.
  * "AEW co-founder": he was an early signee and is Head of Talent Relations.
  * Born in Pontiac, 6 ft / 220 lb, trained at the Power Plant / by Kowalski,
    a 78-42 record and a method breakdown: unsourced, dropped.

Deliberate omissions and flags:
  * Not the first ROH World Champion. Low Ki won the inaugural title on
    July 27, 2002; Daniels finished second. He won the title in 2017.
  * The "EVP" role (May 29 - Dec 28, 2024) was an on-screen storyline.
  * Suicide's 2009 X Division reign is not counted as a Daniels reign: the
    character was shared.
  * X Division reign 2 end (April 10 vs 13, 2006) and reign 3 start (Nov 6 vs
    16, 2006) conflict between sources; neither gets a record row.
  * No walk-out band: entrance theme not verified.
  * No Instagram: no official handle verified. X @facdaniels is verified.
  * No career win-loss total: none verifiable. record.total is the row count.
"""

ROWS = [
    # ------------------------------------------------------------- ROH 2002-03
    dict(result="L", date="2002-02-23", promo="ROH", landmark=True, type="tag",
         event="The Era of Honor Begins", opponent="Low Ki & Bryan Danielson",
         stip="Triple threat, main event of the first ROH show", title=""),
    dict(result="L", date="2002-07-27", promo="ROH", landmark=True, type="tag",
         event="Crowning a Champion", opponent="Low Ki, Doug Williams & Spanky",
         stip="Four-way 60-minute Iron Man for the inaugural title. Daniels finished second",
         title="ROH World Championship"),
    dict(result="W", date="2002-09-21", promo="ROH", landmark=True, type="tag",
         event="Unscripted", opponent="Bryan Danielson & Michael Modest",
         stip="Tournament final, with Donovan Morgan. The first ROH tag champions",
         title="ROH World Tag Team Championship"),
    dict(result="L", date="2003-03-15", promo="ROH", type="tag",
         event="Expect the Unexpected", opponent="AJ Styles & Amazing Red",
         stip="Tag, with Donovan Morgan. Title lost after 175 days",
         title="ROH World Tag Team Championship"),
    # ------------------------------------------------------------- TNA 2003-07
    dict(result="W", date="2003-03-12", promo="TNA", type="tag",
         event="Weekly PPV #36", opponent="America's Most Wanted",
         stip="Triple X, for the vacant title", title="NWA World Tag Team Championship"),
    dict(result="L", date="2004-12-05", promo="TNA", type="tag",
         event="Turning Point", opponent="America's Most Wanted",
         stip="Six Sides of Steel, with Elix Skipper. Losers disband, and Triple X ended",
         title=""),
    dict(result="L", date="2005-02-13", promo="TNA", landmark=True,
         event="Against All Odds", opponent="AJ Styles",
         stip="30-minute Iron Man. Styles retained 2-1 in sudden-death overtime",
         title="TNA X Division Championship"),
    dict(result="W", date="2005-03-13", promo="TNA", landmark=True, type="tag",
         event="Destination X", opponent="AJ Styles, Elix Skipper & Ron Killings",
         stip="Ultimate X. First X Division title, a 182-day reign",
         title="TNA X Division Championship"),
    dict(result="L", date="2005-09-11", promo="TNA", landmark=True, type="tag",
         event="Unbreakable", opponent="AJ Styles & Samoa Joe",
         stip="Triple threat main event. Meltzer gave it five stars, TNA's first",
         title="TNA X Division Championship"),
    dict(result="W", date="2006-03-12", promo="TNA", landmark=True, type="tag",
         event="Destination X", opponent="Samoa Joe & AJ Styles",
         stip="Ultimate X. Second X Division title, taken from Joe",
         title="TNA X Division Championship"),
    dict(result="W", date="2006-06-18", promo="TNA", type="tag",
         event="Slammiversary", opponent="America's Most Wanted",
         stip="Last Chance match, with AJ Styles", title="NWA World Tag Team Championship"),
    dict(result="L", date="2006-10-22", promo="TNA", type="tag",
         event="Bound for Glory", opponent="Homicide & Hernandez (LAX)",
         stip="Six Sides of Steel, with AJ Styles. Title lost",
         title="NWA World Tag Team Championship"),
    dict(result="L", date="2007-01-14", promo="TNA", type="tag",
         event="Final Resolution", opponent="Chris Sabin & Jerry Lynn",
         stip="Three-way. Sabin pinned Lynn, so the third reign ended without Daniels being pinned",
         title="TNA X Division Championship"),
    # ------------------------------------------------------------- ROH 2005-11
    dict(result="D", date="2005-07-23", promo="ROH",
         event="The Homecoming", opponent="CM Punk",
         stip="60-minute time-limit draw with the reigning ROH World Champion", title=""),
    dict(result="W", date="2006-11-25", promo="ROH", type="tag",
         event="Dethroned", opponent="Chris Hero & Claudio Castagnoli",
         stip="Tag, with Matt Sydal", title="ROH World Tag Team Championship"),
    dict(result="L", date="2007-02-24", promo="ROH", type="tag",
         event="Fifth Year Festival: Chicago", opponent="The Briscoe Brothers",
         stip="Tag, with Matt Sydal. Title lost after 91 days",
         title="ROH World Tag Team Championship"),
    dict(result="L", date="2009-11-15", promo="TNA", type="tag",
         event="Turning Point", opponent="AJ Styles & Samoa Joe",
         stip="Triple threat. Styles retained. Meltzer 4.5 stars",
         title="TNA World Heavyweight Championship"),
    dict(result="W", date="2010-12-10", promo="ROH",
         event="Ring of Honor Wrestling taping, Louisville", opponent="Eddie Edwards",
         stip="Singles", title="ROH World Television Championship"),
    dict(result="L", date="2011-06-26", promo="ROH",
         event="Best in the World 2011", opponent="El Generico",
         stip="Singles. Title lost", title="ROH World Television Championship"),
    # ------------------------------------------------------------- TNA 2012
    dict(result="W", date="2012-05-13", promo="TNA", landmark=True, type="tag",
         event="Sacrifice", opponent="Samoa Joe & Magnus",
         stip="Tag, with Kazarian. Opened the show", title="TNA World Tag Team Championship"),
    dict(result="L", date="2012-06-10", promo="TNA", type="tag",
         event="Slammiversary X", opponent="AJ Styles & Kurt Angle",
         stip="Tag, with Kazarian. Kazarian tapped to the ankle lock",
         title="TNA World Tag Team Championship"),
    dict(result="L", date="2012-10-14", promo="TNA", type="tag",
         event="Bound for Glory", opponent="Chavo Guerrero & Hernandez; AJ Styles & Kurt Angle",
         stip="Three-way tag, with Kazarian. Second reign ended after 108 days",
         title="TNA World Tag Team Championship"),
    # ------------------------------------------------------------- ROH 2015-18
    dict(result="W", date="2015-04-04", promo="ROH", type="tag",
         event="Ring of Honor Wrestling taping", opponent="reDRagon",
         stip="The Addiction, with Kazarian", title="ROH World Tag Team Championship"),
    dict(result="L", date="2015-09-18", promo="ROH", type="tag",
         event="All Star Extravaganza VII", opponent="The Kingdom (Matt Taven & Mike Bennett)",
         stip="Tag, with Kazarian. Title lost after 167 days",
         title="ROH World Tag Team Championship"),
    dict(result="W", date="2016-05-09", promo="ROH", type="tag",
         event="War of the Worlds", opponent="War Machine",
         stip="The Addiction, with Kazarian. Fourth ROH tag reign",
         title="ROH World Tag Team Championship"),
    dict(result="L", date="2016-09-30", promo="ROH", type="tag",
         event="All Star Extravaganza VIII", opponent="The Young Bucks; Motor City Machine Guns",
         stip="Three-way Ladder War, with Kazarian. Title lost",
         title="ROH World Tag Team Championship"),
    dict(result="W", date="2017-03-10", promo="ROH", landmark=True,
         event="15th Anniversary Show", opponent="Adam Cole",
         stip="Singles, Las Vegas. His first world title, 24 years into his career",
         title="ROH World Championship"),
    dict(result="W", date="2017-04-01", promo="ROH",
         event="Supercard of Honor XI", opponent="Dalton Castle",
         stip="Singles. Title retained", title="ROH World Championship"),
    dict(result="L", date="2017-06-23", promo="ROH", landmark=True,
         event="Best in the World", opponent="Cody",
         stip="Main event, Lowell. Title lost after 105 days",
         title="ROH World Championship"),
    dict(result="W", date="2018-03-09", promo="ROH", landmark=True, type="tag",
         event="16th Anniversary Show", opponent="The Young Bucks & Adam Page",
         stip="Six-man, SCU with Kazarian & Scorpio Sky. Made him the first ROH Grand Slam champion",
         title="ROH World Six-Man Tag Team Championship"),
    # ------------------------------------------------------------- AEW
    dict(result="W", date="2019-05-25", promo="AEW", landmark=True, type="tag",
         event="Double or Nothing", opponent="Strong Hearts (CIMA, T-Hawk & El Lindaman)",
         stip="Six-man, SCU. Opening match of AEW's first pay-per-view", title=""),
    dict(result="L", date="2024-05-15", promo="AEW", type="tag",
         event="Dynamite", opponent="The Young Bucks",
         stip="Tag, with Matt Sydal. The Bucks then 'fired' him on-screen", title=""),
    dict(result="L", date="2024-09-14", promo="AEW",
         event="Collision", opponent="Jack Perry",
         stip="Singles", title="AEW TNT Championship"),
    dict(result="L", date="2025-01-18", promo="AEW", landmark=True,
         event="Collision: Maximum Carnage", opponent="Hangman Adam Page",
         stip="Texas Death match, taped January 16 in Cincinnati. His last match",
         title=""),
]

ROWS.sort(key=lambda r: r["date"])

DATA = dict(
    slug="christopher-daniels",
    name="Christopher Daniels",
    realname="Christopher Daniel Covell",
    epithet="The Fallen Angel",
    hook="Record & Titles",
    art="christopher-daniels",

    meta_desc=("Christopher Daniels, the Fallen Angel: main event of ROH's first show, 2017 ROH "
               "World Champion, first ROH Grand Slam champion, three-time TNA X Division "
               "Champion and part of TNA's first five-star match. Full record, titles and career."),
    og_desc=("The Fallen Angel: ROH's first main event in 2002, the ROH World title in 2017, three "
             "X Division reigns, Unbreakable 2005, Curry Man, SCU, and AEW's Head of Talent Relations."),
    tw_desc="Christopher Daniels: ROH World Champion 2017, 3x X Division, Unbreakable 2005, retired 2025.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1993",
    height_imp="5&#8242;11&#8243;",
    weight_lb="209",
    world_titles="1",
    vitals_tagline="The Fallen Angel",
    support_note="Follow &middot; Watch &middot; Read",
    x_url="https://x.com/facdaniels",
    sp_items=[
        dict(ic="X", title="@facdaniels", sub="His verified account on X",
             tag="Follow", href="https://x.com/facdaniels"),
        dict(ic="AEW", title="All Elite Wrestling", sub="Head of Talent Relations since 2019",
             tag="Watch", href="https://www.allelitewrestling.com/"),
        dict(ic="RS", title="Rolling Stone, 2017", sub="On ending a 24-year world title wait",
             tag="Read",
             href="https://www.rollingstone.com/culture/culture-sports/rohs-christopher-daniels-on-ending-wrestlings-longest-world-title-dry-spell-122239"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Christopher_Daniels"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Ring of Honor &middot; TNA X Division &middot; Curry Man &middot; SCU &middot; "
              "AEW Head of Talent Relations",
    hero_tag="Kalamazoo, Michigan &middot; raised in Fayetteville, North Carolina &middot; "
             "<em>Windy City &middot; ROH &middot; TNA &middot; NJPW &middot; AEW &middot; 1993&ndash;2025</em>",
    now_label="NOW",
    now_bold="Retired from the ring, January 2025",
    now_tail=" &middot; AEW's Head of Talent Relations, and in 2026 the man in the corner for "
             "SkyFlight. He walked Matt Sydal and Darius Martin to the ring on the October 31 Collision",
    hstats=[
        dict(value="1",  x=True,  label="ROH World Title"),
        dict(value="3",  x=True,  label="X Division Titles"),
        dict(value="4",  x=True,  label="ROH Tag Titles"),
        dict(value="32", x=False, label="Years in the Ring"),
    ],
    ghost_link="From ROH's first main event to its world title, fifteen years later",
    vlabel="Est. 1993 &middot; Windy City Pro Wrestling",
    mono="CD",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Christopher Daniels</b> wrestled in the main event of the first Ring of Honor show "
        "on February 23, 2002, and won that company's world title fifteen years later. Between "
        "those dates he became one of the two or three performers who defined what American "
        "independent wrestling looked like on national television. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">TNA X Division Championship reigns, 2005&ndash;2007</span></span>'
        "The record: three TNA X Division Championships, six NWA World Tag Team reigns in TNA, "
        "two TNA World Tag Team reigns, four ROH World Tag Team reigns, the ROH Television, "
        "World and Six-Man titles, and an IWGP Junior Heavyweight Tag title won under a mask "
        "as Curry Man. He was the first wrestler to complete ROH's Grand Slam.",

        "Two claims about him circulate widely, and this site's own old page repeated both. "
        "He was <b>not the first ROH World Champion</b>. Low Ki won the inaugural title at "
        "Crowning a Champion on July 27, 2002, in a four-way Iron Man scored on points, and "
        "Daniels finished second. He finally won the title on March 10, 2017, beating Adam Cole "
        "in Las Vegas. He also <b>never held the TNA World Heavyweight Championship</b>. His "
        "2012 gold in TNA was the World Tag Team title with Kazarian. One more: the "
        "&ldquo;executive vice president&rdquo; title he carried on AEW television in 2024 was "
        "a storyline. His real job since 2019 is Head of Talent Relations.",

        "He was born Christopher Daniel Covell in Kalamazoo, Michigan, on March 24, 1970, grew "
        "up in Fayetteville, North Carolina, and earned a theater degree before training at "
        "Windy City Pro Wrestling in Chicago. He debuted in April 1993. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">5&#9733;</span>'
        '<span class="pull-cap">Unbreakable, September 11, 2005: Dave Meltzer&rsquo;s first five-star rating for a TNA match</span></span>'
        "The national break came in two places at once in 2002. In ROH he refused the handshake "
        "after the first show and led the Prophecy. In TNA he formed Triple X. By 2005 he and "
        "AJ Styles were trading the X Division title, and the September 11, 2005 Unbreakable "
        "triple threat with Styles and Samoa Joe drew five stars from Dave Meltzer, the first "
        "TNA match to get that grade. Daniels said in 2025 that fans bring it up more than any "
        "other match of his career.",

        "The second half of the career belonged to his partnership with Frankie Kazarian: two "
        "TNA World Tag Team reigns in 2012, Bad Influence, two ROH tag reigns as The Addiction, "
        "and SoCal Uncensored with Scorpio Sky, who won the ROH six-man titles in 2018 and then "
        "opened AEW's first pay-per-view in 2019. He wrestled his last match on January 18, "
        "2025, a Texas Death match loss to Hangman Adam Page, and confirmed his retirement days "
        "later. As of November 9, 2026 he is still AEW's Head of Talent Relations and the "
        "on-screen guide for the SkyFlight group, which added his old tag partner Matt Sydal "
        "this summer.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["ROH", "TNA", "AEW"],
        promo_labels={"ROH": "ROH", "TNA": "TNA", "AEW": "AEW"},
        stats=[
            ("1&times;",  "ROH World title"),
            ("3&times;",  "X Division titles"),
            ("5&times;", "ROH tag &amp; six-man reigns"),
            ("2002",      "ROH's first main event"),
            ("5&#9733;",  "Unbreakable 2005"),
            ("2025",      "Last match"),
        ],
        lead=("Every title change, every pay-per-view landmark and the last match that the "
              "sources could pin to a date. It is a highlight set, not a career count: no "
              "career win&ndash;loss total is published because none could be verified, and "
              "the 1993&ndash;2001 independent years are outside this ledger. Rows whose "
              "dates conflict between sources (the April 2006 and November 2006 X Division "
              "changes) are left out rather than guessed. Filter by promotion or match type, "
              "sort any column, and turn spoilers on for results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("Three matches with published Dave Meltzer ratings, as reported by F4W. "
                    "All three are with AJ Styles, and two include Samoa Joe."),
    signature=[
        dict(rating="5.0", event="Unbreakable 2005", opponent="AJ Styles & Samoa Joe",
             stip="X Division triple threat. TNA's first five-star match",
             url="/matches/styles-vs-daniels-vs-joe-unbreakable-2005/"),
        dict(rating="4.75", event="Against All Odds 2005", opponent="AJ Styles",
             stip="30-minute Iron Man for the X Division title, decided in overtime",
             url="/matches/styles-vs-daniels-against-all-odds-2005/"),
        dict(rating="4.5", event="Turning Point 2009", opponent="AJ Styles & Samoa Joe",
             stip="Triple threat for the TNA World Heavyweight Championship"),
    ],
    signature_count_word="three",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "ROH World"),
            ("3&times;", "TNA X Division"),
            ("6&times;", "NWA World Tag"),
            ("4&times;", "ROH World Tag"),
        ],
        lead=("Twenty championships by Wikipedia's count, across ROH, TNA and NJPW. The "
              "headline is the ROH World title in 2017, after more than two decades without a "
              "world championship. Suicide's 2009 X Division reign is not counted here because "
              "the masked character was shared."),
        rows=[
            dict(ic="W", name="ROH World Championship", count="1",
                 sub="March 10, 2017, def. Adam Cole at the 15th Anniversary Show in Las Vegas "
                     "&middot; retained against Dalton Castle at Supercard of Honor XI on April 1 "
                     "&middot; lost to Cody at Best in the World on June 23, 2017 after 105 days"),
            dict(ic="X", name="TNA X Division Championship", count="3",
                 sub="Destination X 2005, Ultimate X, from AJ Styles, 182 days, lost to "
                     "Styles at Unbreakable &middot; Destination X 2006, Ultimate X, from Samoa "
                     "Joe, 29 days &middot; November 2006 on Impact, from Styles, "
                     "69 days, ended in a Final Resolution three-way on January 14, 2007"),
            dict(ic="T", name="ROH World Tag Team Championship", count="4",
                 sub="Inaugural champions with Donovan Morgan, September 21, 2002 &middot; with "
                     "Matt Sydal, November 25, 2006 &middot; as The Addiction with Kazarian, "
                     "April 4, 2015 and May 9, 2016 &middot; 577 combined days"),
            dict(ic="T", name="NWA World Tag Team Championship (TNA)", count="6",
                 sub="Three as Triple X with Low Ki and Elix Skipper (2003) &middot; one with "
                     "James Storm (2004) &middot; two with AJ Styles (Slammiversary and No "
                     "Surrender 2006)"),
            dict(ic="T", name="TNA World Tag Team Championship", count="2",
                 sub="With Kazarian: Sacrifice, May 13, 2012, from Samoa Joe &amp; Magnus "
                     "&middot; regained June 28, 2012 &middot; lost in a three-way at Bound for "
                     "Glory, October 14, 2012"),
            dict(ic="TV", name="ROH World Television Championship", count="1",
                 sub="December 10, 2010, def. Eddie Edwards &middot; lost to El Generico at Best "
                     "in the World 2011"),
            dict(ic="6", name="ROH World Six-Man Tag Team Championship", count="1",
                 sub="SoCal Uncensored with Kazarian and Scorpio Sky, March 9, 2018, def. the "
                     "Young Bucks and Adam Page &middot; the win that made him ROH's first Grand "
                     "Slam champion"),
            dict(ic="J", name="IWGP Junior Heavyweight Tag Team Championship", count="1",
                 sub="As Curry Man, with American Dragon (Bryan Danielson) &middot; Hyper Battle, "
                     "Tokyo, March 12, 2004 &middot; 85 days"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="Leader in 2002, tag specialist for two decades, corner man in 2026.",
        cards=[
            dict(era="ROH &middot; 2002&ndash;04", name="The Prophecy",
                 members="Christopher Daniels, Donovan Morgan, Xavier, B.J. Whitmer, Dan Maff",
                 desc="Born out of the handshake he refused after ROH's first main event. Daniels "
                      "and Morgan became the first ROH World Tag Team Champions, and Xavier "
                      "later held the world title."),
            dict(era="TNA &middot; 2002&ndash;04", name="Triple X",
                 members="Christopher Daniels, Low Ki, Elix Skipper",
                 desc="Three NWA World Tag Team reigns in 2003 under a freebird rule. The team "
                      "ended in a Six Sides of Steel loss to America's Most Wanted at Turning "
                      "Point 2004, where the losers had to split."),
            dict(era="TNA &middot; 2006", name="AJ Styles &amp; Christopher Daniels",
                 members="AJ Styles, Christopher Daniels",
                 desc="The rivals as partners: two NWA World Tag Team reigns in 2006 and PWI's "
                      "Tag Team of the Year."),
            dict(era="TNA, ROH, AEW &middot; 2012&ndash;21", name="Bad Influence / The Addiction / SCU",
                 members="Christopher Daniels, Frankie Kazarian; Scorpio Sky in SCU",
                 desc="One partnership, three names. Two TNA World Tag reigns and the 2012 Observer "
                      "Tag Team of the Year, two ROH tag reigns as The Addiction, the 2018 ROH "
                      "six-man titles as SoCal Uncensored, and the opener of AEW's first "
                      "pay-per-view. SCU split in May 2021."),
            dict(era="AEW &amp; ROH &middot; 2025&ndash;present", name="SkyFlight",
                 members="Christopher Daniels, Scorpio Sky, Dante Martin, Darius Martin, Leila Grey, Zayda Steel, Matt Sydal",
                 desc="Formed in July 2025 when Top Flight aligned with Daniels and Sky. Zayda "
                      "Steel joined in January 2026 and Matt Sydal, his 2006 ROH tag partner, "
                      "joined in the summer. Daniels works the group from ringside."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One long-running character, two masks, and a storyline office job.",
        cards=[
            dict(mono="FA", era="1990s&ndash;2025", name="The Fallen Angel",
                 desc="The scripture-quoting villain he played for most of three decades. The "
                      "name survived every company change and every partner."),
            dict(mono="CM", era="2004&ndash;2008", name="Curry Man",
                 desc="A masked comedy act built in Japan. He won the IWGP Junior Heavyweight Tag "
                      "title with American Dragon in 2004, appeared in the US from 2005, and ran in "
                      "TNA from January 2008 alongside Shark Boy. The press still plays along that "
                      "Curry Man is someone else."),
            dict(mono="SU", era="TNA &middot; 2011", name="Suicide",
                 desc="TNA's masked X Division character, which Daniels portrayed when he "
                      "returned on January 31, 2011 before going back to his own name in March. "
                      "Other wrestlers also wore the mask."),
            dict(mono="BI", era="TNA &middot; 2012&ndash;14", name="Bad Influence",
                 desc="After beating AJ Styles in their final TNA match in December 2012, he "
                      "reworked the Fallen Angel into a vice-ridden heel alongside Kazarian."),
            dict(mono="EVP", era="AEW &middot; 2024", name="The interim EVP",
                 desc="On-screen only. The Young Bucks 'fired' him on May 15, 2024. Two weeks "
                      "later he returned as Tony Khan's interim EVP and blocked them from handing "
                      "the TNT title to Jack Perry. He gave up the role at Worlds End on December "
                      "28, 2024."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Chicago in 1993, Philadelphia and Nashville in 2002, Las Vegas in 2017, Cincinnati in 2025.",
        rows=[
            dict(year="1993", title="Debut in Chicago",
                 desc="Trains at Windy City Pro Wrestling and debuts in April. Works Puerto Rico "
                      "in 1995 and wins the WWC tag titles with Kevin Quinn."),
            dict(year="1998&ndash;2001", title="Near misses with WWF and WCW",
                 desc="A WWF developmental deal in 1998, then WCW appearances. A missed "
                      "springboard moonsault on the January 22, 2001 Nitro injured his neck."),
            dict(year="2002", title="Two companies, one year",
                 desc="Main-events ROH's first show on February 23, finishes second in the "
                      "inaugural ROH World title final on July 27, wins the first ROH tag titles "
                      "on September 21, and debuts in TNA in July."),
            dict(year="2004", title="Curry Man in Tokyo",
                 desc="Wins the IWGP Junior Heavyweight Tag title with American Dragon on March 12. "
                      "Leaves ROH in January. Triple X ends at Turning Point in December."),
            dict(year="2005", title="The X Division year",
                 desc="Loses the Against All Odds Iron Man to AJ Styles in February, takes the X "
                      "Division title from him at Destination X in March, and drops it in the "
                      "five-star Unbreakable triple threat on September 11. Returns to ROH in June "
                      "and goes sixty minutes with CM Punk in July."),
            dict(year="2006", title="Champion again, twice",
                 desc="Takes the X Division title from Samoa Joe in March and from Styles in "
                      "November, and wins two NWA tag reigns as Styles's partner."),
            dict(year="2008&ndash;2011", title="Masks and returns",
                 desc="Back in TNA as Curry Man in 2008. Released in March 2010, back in ROH the "
                      "next month, ROH Television Champion in December. Back in TNA under the "
                      "Suicide mask in January 2011."),
            dict(year="2012", title="Kazarian",
                 desc="Two TNA World Tag Team reigns with Frankie Kazarian and the Observer's Tag "
                      "Team of the Year. Bad Influence forms in December."),
            dict(year="2014&ndash;2016", title="The Addiction",
                 desc="Leaves TNA, returns to ROH in June 2014, and wins the ROH tag titles twice "
                      "with Kazarian."),
            dict(year="2017", title="World champion at 47",
                 desc="Beats Adam Cole for the ROH World Championship on March 10, fifteen years "
                      "after losing the inaugural final. Loses it to Cody on June 23."),
            dict(year="2018", title="The first Grand Slam",
                 desc="SCU wins the ROH six-man titles on March 9, completing his ROH Grand Slam. "
                      "SCU leaves ROH after Final Battle."),
            dict(year="2019", title="All Elite",
                 desc="Among AEW's first signings in January, named Head of Talent Relations, and "
                      "part of the SCU win that opens Double or Nothing on May 25."),
            dict(year="2024", title="Fired and promoted, on camera",
                 desc="The Young Bucks 'fire' him on May 15. He returns as interim EVP on May 29 "
                      "and holds the storyline role until Worlds End. Challenges Jack Perry for "
                      "the TNT title on September 14."),
            dict(year="2025", title="The last bell",
                 desc="Loses a Texas Death match to Hangman Adam Page on the January 18 Collision "
                      "and confirms his retirement. Aligns with Top Flight and Scorpio Sky as "
                      "SkyFlight in July."),
            dict(year="2026", title="The corner man",
                 desc="Still Head of Talent Relations. Adds Zayda Steel and Matt Sydal to "
                      "SkyFlight and works ringside on AEW and ROH shows, including the October 31 "
                      "Collision."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who he measured himself against.",
        cards=[
            dict(name="AJ Styles", slug="aj-styles",
                 desc="The defining rivalry, and a partnership too. The 2005 Against All Odds Iron "
                      "Man went to overtime, Daniels took the X Division title from Styles at "
                      "Destination X, and Styles took it back in the Unbreakable triple threat. "
                      "In 2006 they won two NWA tag reigns together. They met again for the TNA "
                      "World title at Turning Point 2009."),
            dict(name="Samoa Joe", slug="samoa-joe",
                 desc="The third man at Unbreakable. Daniels took Joe's X Division title in the "
                      "2006 Destination X Ultimate X, Joe won it back within a month, and the "
                      "three-way returned at Turning Point 2009. In 2012 Daniels and Kazarian won "
                      "the TNA tag titles from Joe and Magnus."),
            dict(name="Low Ki",
                 desc="Opponent in ROH's first main event, winner of the inaugural ROH title final "
                      "that Daniels lost, and then a Triple X partner in TNA."),
            dict(name="CM Punk", slug="cm-punk",
                 desc="Daniels came back to ROH in June 2005 to challenge Punk, and their July 23, "
                      "2005 match at The Homecoming went the full sixty minutes to a draw."),
            dict(name="Cody Rhodes", slug="cody-rhodes",
                 desc="Attacked Daniels after his Supercard of Honor XI defense and took the ROH World "
                      "Championship from him in the Best in the World main event, June 23, 2017."),
            dict(name="The Young Bucks",
                 desc="The 2016 Ladder War that ended The Addiction's last ROH tag reign, the 2018 "
                      "six-man loss to SCU, and the 2024 storyline in which they 'fired' him."),
            dict(name="Hangman Adam Page",
                 desc="His last opponent. Page beat him in a Texas Death match on the January 18, "
                      "2025 Collision, and Daniels has since explained why he chose Page for it."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="A theater graduate with a comic book, a magazine profile and a podcast circuit.",
        rows=[
            dict(when="2014", title="The Fallen Angel comic", kind="Comics",
                 desc="Co-wrote a comic based on his persona, published by Aw Yeah Comics on "
                      "April 23, 2014."),
            dict(when="2017", title="Rolling Stone", kind="Press",
                 desc="Interviewed after the ROH World title win about ending one of wrestling's "
                      "longest waits for a world championship, and about having been on ROH's "
                      "first show."),
            dict(when="2025", title="Talk Is Jericho", kind="Podcast",
                 desc="Explained the talent relations job: he fields the inquiries and passes "
                      "them on, and Tony Khan makes the decisions."),
            dict(when="2025", title="Unbreakable at 20", kind="Social",
                 desc="On September 11, 2025 he marked twenty years since the triple threat, "
                      "saying fans bring it up more than any other match in his career."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Firsts that belong to him, and one he missed by two points.",
        stats=[
            ("1st", "ROH Grand Slam"),
            ("5&#9733;", "Unbreakable 2005"),
            ("15", "Years to the ROH title"),
        ],
        rows=[
            dict(name="Main event of the first ROH show",
                 sub="February 23, 2002, The Era of Honor Begins: a triple threat with Low Ki and "
                     "Bryan Danielson. He lost and refused the handshake."),
            dict(name="Half of the first ROH World Tag Team Champions",
                 sub="With Donovan Morgan, September 21, 2002, winning the tournament final at "
                     "Unscripted."),
            dict(name="First ROH Grand Slam champion",
                 sub="Completed with the SCU six-man title win on March 9, 2018, after the World, "
                     "Television and Tag Team titles. He was also ROH's fourth Triple Crown "
                     "champion."),
            dict(name="Part of TNA's first five-star match",
                 sub="Unbreakable, September 11, 2005, with AJ Styles and Samoa Joe, rated five "
                     "stars by Dave Meltzer."),
            dict(name="Fifteen years from the first ROH title match to the title",
                 sub="Second place in the inaugural final on July 27, 2002. Champion on March 10, "
                     "2017."),
            dict(name="Year-end honors",
                 sub="PWI Tag Team of the Year 2006 with AJ Styles, PWI 500 No. 15 in 2006, PWI "
                     "Most Inspirational 2017, Observer Tag Team of the Year 2012 with Kazarian."),
            dict(name="Cauliflower Alley Club Men's Wrestling Award, 2015",
                 sub="Plus the Southern California Pro-Wrestling Hall of Fame in 2020."),
        ],
        footnote=("No career win-loss total appears on this page because none could be verified. "
                  "The 78-42 figure on the previous version of this page had no source and was "
                  "removed."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="X", v="@facdaniels", href="https://x.com/facdaniels"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Christopher_Daniels"),
        dict(k="Rolling Stone", v="On the 2017 ROH World title",
             href="https://www.rollingstone.com/culture/culture-sports/rohs-christopher-daniels-on-ending-wrestlings-longest-world-title-dry-spell-122239"),
        dict(k="Sports Illustrated", v="Last match: Texas Death vs Hangman Page",
             href="https://www.si.com/fannation/wrestling/aew/aew-spoilers-for-collision-maximum-carnage-match-results-from-thursdays-taping"),
        dict(k="Fightful", v="Head of Talent Relations, in his words",
             href="https://www.fightful.com/wrestling/christopher-daniels-says-he-fields-lot-music-videos-and-resumes-aew-s-head-talent-relations/"),
        dict(k="Wrestling Inc.", v="SkyFlight and his 2026 role",
             href="https://www.wrestlinginc.com/2187916/christopher-daniels-praises-young-aew-stars/"),
        dict(k="F4W", v="Meltzer ratings for the Styles matches",
             href="https://www.f4wonline.com/opinion/best-aj-styles-matches-dave-meltzer-star-ratings"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/christopher-daniels.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Christopher Daniels still wrestling?",
            a="No. His last match was a Texas Death match loss to Hangman Adam Page on the "
              "<b>January 18, 2025</b> AEW Collision, taped two days earlier in Cincinnati, and he "
              "confirmed his retirement that week. He has said he has no desire to return. As of "
              "November 9, 2026 he is AEW's Head of Talent Relations and appears on-screen as the "
              "corner man for SkyFlight.",
            q_ld="Is Christopher Daniels still wrestling?",
            a_ld="No. Christopher Daniels wrestled his last match on January 18, 2025, losing a "
                 "Texas Death match to Hangman Adam Page on AEW Collision, and confirmed his "
                 "retirement that week. As of November 9, 2026 he is AEW's Head of Talent "
                 "Relations and appears on-screen with the SkyFlight group."),
        dict(
            q="Was Christopher Daniels the first ROH World Champion?",
            a="No. <b>Low Ki</b> was. He won the inaugural title at Crowning a Champion on July 27, "
              "2002, in a four-way Iron Man scored on points against Daniels, Doug Williams and "
              "Spanky. Daniels finished second. He won the ROH World Championship on <b>March 10, "
              "2017</b>, beating Adam Cole at the 15th Anniversary Show.",
            q_ld="Was Christopher Daniels the first ROH World Champion?",
            a_ld="No. Low Ki won the inaugural ROH World Championship on July 27, 2002, in a "
                 "four-way match in which Christopher Daniels finished second. Daniels won the "
                 "ROH World Championship fifteen years later, on March 10, 2017, by defeating "
                 "Adam Cole."),
        dict(
            q="When did Christopher Daniels win the ROH World Championship?",
            a="March 10, 2017, at the ROH 15th Anniversary Show in Las Vegas, beating Adam Cole. "
              "He told Rolling Stone he had been wrestling for nearly 25 years without a world "
              "title. He retained against Dalton Castle on April 1 and lost to Cody at Best in the "
              "World on June 23, 2017, after 105 days.",
            q_ld="When did Christopher Daniels win the ROH World Championship?",
            a_ld="Christopher Daniels won the ROH World Championship on March 10, 2017, at the ROH "
                 "15th Anniversary Show, defeating Adam Cole. He held it for 105 days before "
                 "losing to Cody at Best in the World on June 23, 2017."),
        dict(
            q="Did Christopher Daniels ever win the TNA World Heavyweight Championship?",
            a="No. He challenged for it in the Turning Point 2009 triple threat with AJ Styles and "
              "Samoa Joe, and Styles retained. His TNA titles were three X Division reigns, six "
              "NWA World Tag Team reigns and two TNA World Tag Team reigns.",
            q_ld="Did Christopher Daniels ever win the TNA World Heavyweight Championship?",
            a_ld="No. Christopher Daniels challenged for the TNA World Heavyweight Championship at "
                 "Turning Point 2009 but never won it. In TNA he held the X Division Championship "
                 "three times, the NWA World Tag Team Championship six times and the TNA World "
                 "Tag Team Championship twice."),
        dict(
            q="What happened at TNA Unbreakable 2005?",
            a="AJ Styles won the X Division title from Daniels in a triple threat that also "
              "included Samoa Joe, reversing Daniels's Angel's Wings into a pin. Dave Meltzer "
              "rated it five stars, the first TNA match to get that grade. "
              "<a href=\"/matches/styles-vs-daniels-vs-joe-unbreakable-2005/\">Read the match "
              "breakdown</a>.",
            q_ld="What happened in the Unbreakable 2005 triple threat?",
            a_ld="At TNA Unbreakable on September 11, 2005, AJ Styles won the X Division "
                 "Championship from Christopher Daniels in a triple threat that also included "
                 "Samoa Joe. Dave Meltzer rated it five stars, the first TNA match to receive that "
                 "rating."),
        dict(
            q="Is Christopher Daniels Curry Man?",
            a="Wikipedia lists Curry Man among his ring names: the masked character won the IWGP "
              "Junior Heavyweight Tag title with American Dragon in 2004 and wrestled in TNA in "
              "2008. On-screen and in much of the press, Curry Man is still treated as a separate "
              "person. A Curry Man 'retired' on the Chris Jericho Cruise in February 2025, two "
              "weeks after Daniels did.",
            q_ld="Is Christopher Daniels Curry Man?",
            a_ld="Curry Man is listed as one of Christopher Daniels's ring names. The masked "
                 "character won the IWGP Junior Heavyweight Tag Team Championship with American "
                 "Dragon in 2004 and appeared in TNA in 2008, though wrestling media often treat "
                 "Curry Man as a separate person."),
        dict(
            q="What is Christopher Daniels's job in AEW?",
            a="<b>Head of Talent Relations</b>, since 2019. He has said he fields inquiries from "
              "people who want to work with AEW and passes them on, and that Tony Khan makes the "
              "decisions. The &ldquo;interim EVP&rdquo; role he held on television from May to "
              "December 2024 was a storyline.",
            q_ld="What is Christopher Daniels's role in AEW?",
            a_ld="Christopher Daniels has been AEW's Head of Talent Relations since 2019. The "
                 "interim executive vice president role he held on AEW television from May 29 to "
                 "December 28, 2024 was a storyline."),
        dict(
            q="Who is Christopher Daniels's tag team partner?",
            a="Frankie Kazarian, across three names: Bad Influence in TNA, The Addiction in ROH, "
              "and SoCal Uncensored with Scorpio Sky in ROH and AEW. Together they won two TNA "
              "World Tag Team titles, two ROH World Tag Team titles and the ROH six-man titles. "
              "Earlier partners include Donovan Morgan, AJ Styles and Matt Sydal.",
            q_ld="Who was Christopher Daniels's main tag team partner?",
            a_ld="Christopher Daniels's main tag team partner was Frankie Kazarian, as Bad "
                 "Influence in TNA, The Addiction in ROH and SoCal Uncensored in ROH and AEW. "
                 "They won the TNA World Tag Team Championship twice and the ROH World Tag Team "
                 "Championship twice."),
        dict(
            q="What is SkyFlight?",
            a="The AEW and ROH group Daniels works with in retirement: Scorpio Sky, Top Flight "
              "(Dante and Darius Martin), Leila Grey, Zayda Steel and Matt Sydal. It formed in "
              "July 2025. Steel joined in January 2026 and Sydal in the summer.",
            q_ld="What is SkyFlight in AEW?",
            a_ld="SkyFlight is an AEW and Ring of Honor group formed in July 2025 that includes "
                 "Christopher Daniels, Scorpio Sky, Dante and Darius Martin, Leila Grey, Zayda "
                 "Steel and Matt Sydal. Daniels, retired from wrestling, acts as its on-screen "
                 "guide."),
        dict(
            q="Where is Christopher Daniels from, and what is his real name?",
            a="He was born <b>Christopher Daniel Covell</b> on March 24, 1970, in Kalamazoo, "
              "Michigan, and grew up in Fayetteville, North Carolina. TNA billed him from Los "
              "Angeles.",
            q_ld="What is Christopher Daniels's real name and where is he from?",
            a_ld="Christopher Daniels was born Christopher Daniel Covell on March 24, 1970, in "
                 "Kalamazoo, Michigan, and grew up in Fayetteville, North Carolina."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Christopher Daniel Covell"),
        dict(label="Born", value="March 24, 1970", sub="Kalamazoo, Michigan &middot; age 56"),
        dict(label="Raised", value="Fayetteville, North Carolina"),
        dict(label="Billed from", value="Los Angeles, California", sub="TNA billing"),
        dict(label="Height", value="5&#8242;11&#8243;", sub="180 cm, as billed"),
        dict(label="Weight", value="209 lb", sub="95 kg, as billed; 232 lb as Curry Man"),
        dict(label="Debut", value="April 1993", sub="Windy City Pro Wrestling, Chicago"),
        dict(label="Trained by", value="Sam DeCero &middot; Mike Anthony &middot; Kevin Quinn",
             sub="later the Inoki Dojo and Dory Funk Jr.&rsquo;s Funkin&rsquo; Dojo"),
        dict(label="Finishers", value="Angel&rsquo;s Wings &middot; Best Moonsault Ever"),
        dict(label="Last match", value="January 18, 2025",
             sub="L, Texas Death match vs Hangman Adam Page, AEW Collision"),
        dict(label="AEW role", value="Head of Talent Relations", sub="since 2019"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1970-03-24",
    bornplace="Kalamazoo, Michigan, United States",
    nationality="United States",
    height_cm=180,
    weight_kg=95,
    ld=dict(
        alternateName=["Christopher Daniel Covell", "The Fallen Angel", "Curry Man", "Suicide",
                       "Daniels"],
        award=["ROH World Championship (1 reign, 2017)",
               "TNA X Division Championship (3 reigns)",
               "NWA World Tag Team Championship (6 reigns)",
               "TNA World Tag Team Championship (2 reigns, with Kazarian)",
               "ROH World Tag Team Championship (4 reigns, inaugural champion)",
               "ROH World Television Championship (1 reign)",
               "ROH World Six-Man Tag Team Championship (1 reign)",
               "IWGP Junior Heavyweight Tag Team Championship (1 reign, as Curry Man)",
               "First ROH Grand Slam Champion",
               "Cauliflower Alley Club Men's Wrestling Award (2015)"],
        knowsAbout=["Professional wrestling", "Ring of Honor", "TNA Wrestling", "All Elite Wrestling",
                    "X Division", "Tag team wrestling", "Talent relations"],
        description="Christopher Daniels, born Christopher Daniel Covell, is an American retired "
                    "professional wrestler known as the Fallen Angel. He wrestled in the main event "
                    "of Ring of Honor's first show in 2002, won the ROH World Championship in 2017, "
                    "became ROH's first Grand Slam champion, held the TNA X Division Championship "
                    "three times, and was part of the five-star Unbreakable 2005 triple threat with "
                    "AJ Styles and Samoa Joe. He retired from the ring in January 2025 and is AEW's "
                    "Head of Talent Relations.",
        sameAs=["https://en.wikipedia.org/wiki/Christopher_Daniels", "https://x.com/facdaniels"],
    ),
)
