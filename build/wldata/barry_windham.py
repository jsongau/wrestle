# -*- coding: utf-8 -*-
"""Barry Windham - dossier data.

Compiled November 9, 2026, from data/barry-windham.md (every fact there carries a
URL). New page; there was no old page to harvest. He is alive and retired from the
ring since February 26, 2010. The "now" fields describe his standing: two-time WWE
Hall of Famer (2012 with the Four Horsemen, 2024 with the U.S. Express), with the
two family-confirmed heart attacks (October 2011, December 2022) stated plainly.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No walk-out band. No entrance theme was confirmed in an opened source.
  * No social links or merch row beyond WWE's own pages; no official account verified.
  * Bouts with no verified result (the 1979 debut, February 14, 1986 vs Ric Flair,
    the 1987 Flair title match, WrestleRock 86, the 2010 final match) are in prose,
    not the record table.
  * Signature: only the 1992 WarGames carries a verified Meltzer rating. The other
    cards show a dash rather than an invented number.
  * Chris Benoit: the 1999 tag title rows name him as an opponent in plain text
    (the generator never links him). No feature card.
"""

ROWS = [
    # ---- WWF, the U.S. Express
    dict(result="W", date="1985-01-21", promo="WWF", type="tag", landmark=True,
         event="House show, Hartford", opponent="Dick Murdoch & Adrian Adonis",
         stip="U.S. Express with Mike Rotunda; first WWF tag title reign",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1985-03-31", promo="WWF", type="tag", landmark=True,
         event="WrestleMania I", opponent="The Iron Sheik & Nikolai Volkoff",
         stip="With Mike Rotunda; titles change hands at the first WrestleMania",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1985-07-13", promo="WWF", type="tag",
         event="Championship Wrestling", opponent="The Iron Sheik & Nikolai Volkoff",
         stip="With Mike Rotunda; second reign", title="WWF Tag Team Championship"),
    dict(result="L", date="1985-08-24", promo="WWF", type="tag",
         event="The Spectrum, Philadelphia", opponent="Greg Valentine & Brutus Beefcake",
         stip="With Mike Rotunda; the Dream Team take the titles", title="WWF Tag Team Championship"),
    # ---- Jim Crockett Promotions / NWA
    dict(result="W", date="1986-12-09", promo="NWA", type="tag",
         event="Title change", opponent="Ivan Koloff & Khrusher Khruschev",
         stip="With Ron Garvin", title="NWA United States Tag Team Championship"),
    dict(result="W", date="1987-06-20", promo="NWA",
         event="Tournament final", opponent="Black Bart",
         stip="Becomes the first champion", title="NWA Western States Heritage Championship"),
    dict(result="L", date="1987-11-26", promo="NWA",
         event="Starrcade '87", opponent="Steve Williams",
         stip="Title match", title="UWF Heavyweight Championship"),
    dict(result="W", date="1988-03-27", promo="NWA", type="tag", landmark=True,
         event="Clash of the Champions I, Greensboro", opponent="Arn Anderson & Tully Blanchard",
         stip="The Twin Towers, with Lex Luger", title="NWA World Tag Team Championship"),
    dict(result="L", date="1988-04-20", promo="NWA", type="tag", landmark=True,
         event="Jacksonville, Florida", opponent="Arn Anderson & Tully Blanchard",
         stip="Turns on Lex Luger and hands the titles back; joins the Four Horsemen",
         title="NWA World Tag Team Championship"),
    dict(result="W", date="1988-05-13", promo="NWA", landmark=True,
         event="House show, Houston", opponent="Nikita Koloff",
         stip="Tournament final for the vacant title; 283-day reign",
         title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1988-12-26", promo="NWA",
         event="Starrcade '88, Norfolk", opponent="Bam Bam Bigelow",
         stip="Countout; title retained", title="NWA United States Heavyweight Championship"),
    dict(result="L", date="1989-02-20", promo="NWA", landmark=True,
         event="Chi-Town Rumble, Chicago", opponent="Lex Luger",
         stip="10:43; the reign ends", title="NWA United States Heavyweight Championship"),
    # ---- WCW 1990-1994
    dict(result="W", date="1990-06-13", promo="WCW",
         event="Clash of the Champions XI", opponent="Doug Furnas",
         stip="Singles, back in the Horsemen", title=""),
    dict(result="D", date="1990-12-16", promo="WCW", type="tag",
         event="Starrcade 1990", opponent="Doom (Ron Simmons & Butch Reed)",
         stip="Street fight, with Arn Anderson; draw", title=""),
    dict(result="W", date="1991-02-24", promo="WCW", type="tag",
         event="WrestleWar 1991, Phoenix", opponent="Sting, Brian Pillman & the Steiner Brothers",
         stip="WarGames, with Ric Flair, Sid Vicious and Larry Zbyszko", title=""),
    dict(result="W", date="1991-05-19", promo="WCW",
         event="SuperBrawl I", opponent="Brian Pillman",
         stip="Taped fist match", title=""),
    dict(result="L", date="1991-07-14", promo="WCW", landmark=True,
         event="The Great American Bash 1991, Baltimore", opponent="Lex Luger",
         stip="Steel cage, 12:25, after Harley Race's interference",
         title="WCW World Heavyweight Championship (vacant)"),
    dict(result="W", date="1992-05-09", promo="WCW",
         event="Saturday Night", opponent="Steve Austin",
         stip="Two out of three falls", title="WCW World Television Championship"),
    dict(result="W", date="1992-05-17", promo="WCW", type="tag", landmark=True,
         event="WrestleWar 1992, Jacksonville", opponent="The Dangerous Alliance",
         stip="WarGames for Sting's Squadron; rated five stars by Dave Meltzer", title=""),
    dict(result="L", date="1992-06-13", promo="WCW",
         event="WorldWide", opponent="Steve Austin",
         stip="Title change", title="WCW World Television Championship"),
    dict(result="W", date="1992-09-02", promo="WCW", type="tag", landmark=True,
         event="Saturday Night taping", opponent="Steve Williams & Terry Gordy",
         stip="With Dustin Rhodes; aired October 3", title="WCW and NWA World Tag Team Championships"),
    dict(result="L", date="1992-11-18", promo="WCW", type="tag",
         event="Clash of the Champions XXI, Macon", opponent="Ricky Steamboat & Shane Douglas",
         stip="With Dustin Rhodes, whom he turned on afterward",
         title="WCW and NWA World Tag Team Championships"),
    dict(result="L", date="1992-12-28", promo="WCW", type="tag",
         event="Starrcade 1992, Atlanta", opponent="Ricky Steamboat & Shane Douglas",
         stip="With Brian Pillman", title="WCW and NWA World Tag Team Championships"),
    dict(result="W", date="1993-02-21", promo="WCW", landmark=True,
         event="SuperBrawl III, Asheville", opponent="The Great Muta",
         stip="24:10; refuses to let Ric Flair put the belt on him",
         title="NWA World Heavyweight Championship"),
    dict(result="L", date="1993-07-18", promo="WCW", landmark=True,
         event="Beach Blast 1993, Biloxi", opponent="Ric Flair",
         stip="11:15; the last WCW pay-per-view with the NWA title",
         title="NWA World Heavyweight Championship"),
    dict(result="L", date="1994-05-22", promo="WCW",
         event="Slamboree 1994", opponent="Ric Flair",
         stip="As Col. Robert Parker's Stable Stud", title="WCW World Heavyweight Championship"),
    # ---- WWF 1996-1998
    dict(result="W", date="1996-08-19", promo="WWF",
         event="Raw taping, Wheeling (dark match)", opponent="Justin Bradshaw",
         stip="Debut as The Stalker", title=""),
    dict(result="L", date="1996-11-17", promo="WWF", type="tag",
         event="Survivor Series 1996", opponent="Elimination match",
         stip="The Stalker's only PPV; eliminated by Goldust", title=""),
    dict(result="L", date="1998-05-11", promo="WWF",
         event="Raw", opponent="Vader",
         stip="His last WWF TV match", title=""),
    # ---- WCW 1999
    dict(result="W", date="1999-02-21", promo="WCW", type="tag", landmark=True,
         event="SuperBrawl IX, Oakland", opponent="Chris Benoit & Dean Malenko",
         stip="With Curt Hennig; tournament final for the vacant titles",
         title="WCW World Tag Team Championship"),
    dict(result="L", date="1999-03-14", promo="WCW", type="tag",
         event="Uncensored 1999, Louisville", opponent="Chris Benoit & Dean Malenko",
         stip="With Curt Hennig; lumberjack match, 21-day reign ends",
         title="WCW World Tag Team Championship"),
    dict(result="W", date="1999-08-23", promo="WCW", type="tag", landmark=True,
         event="Nitro", opponent="Harlem Heat",
         stip="The West Texas Rednecks, with Kendall Windham", title="WCW World Tag Team Championship"),
    dict(result="L", date="1999-09-12", promo="WCW", type="tag",
         event="Fall Brawl 1999, Winston-Salem", opponent="Harlem Heat",
         stip="With Kendall Windham, 13:07", title="WCW World Tag Team Championship"),
    # ---- independents
    dict(result="L", date="2005-01-29", promo="IND", type="tag",
         event="WrestleReunion I", opponent="Larry Zbyszko & Ron Bass",
         stip="U.S. Express reunion with Mike Rotunda", title=""),
]

DATA = dict(
    slug="barry-windham",
    name="Barry Windham",
    realname="Barry Clinton Windham",
    epithet="The Lone Wolf",
    hook="Record, Titles & the Horsemen",
    art="barry-windham",

    meta_desc=("Barry Windham: Blackjack Mulligan's son, two-time WWF tag champion in the U.S. "
               "Express, Four Horseman, NWA United States champion, 1993 NWA World Heavyweight "
               "Champion, four NWA/WCW world tag reigns, two-time WWE Hall of Famer. Full sourced "
               "record and career."),
    og_desc=("The U.S. Express, the Flair series, the 1988 turn on Lex Luger, the Horsemen, the "
             "1993 NWA World title, the Widowmaker and the Stalker, all sourced."),
    tw_desc="Barry Windham: the big Texan who went an hour with Flair, joined the Horsemen, and took the NWA title in 1993.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1979",
    height_imp="6&#8242;6&#8243;",
    weight_lb="275",
    vitals_tagline="Blackjack Mulligan's son",
    support_note="Shop &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="Legends gear", sub="WWE Shop", tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="4H", title="The Four Horsemen", sub="WWE.com Hall of Fame", tag="Visit",
             href="https://www.wwe.com/superstars/the-four-horsemen"),
        dict(ic="HOF", title="Hall of Fame 2024", sub="The U.S. Express", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2024)"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="NWA World Champion 1993 &middot; Four Horseman &middot; WWE Hall of Fame 2012 and 2024",
    hero_tag="Sweetwater, Texas &middot; <em>Florida &middot; WWF &middot; Jim Crockett Promotions "
             "&middot; WCW &middot; 1979&ndash;2010 in the ring</em>",
    now_label="NOW",
    now_bold="Retired, two-time Hall of Famer",
    now_tail=(" &middot; out of the ring since February 26, 2010; inducted with the Four Horsemen in "
              "2012 and with the U.S. Express in 2024; family-confirmed heart attacks in 2011 and "
              "2022, out of intensive care by December 9, 2022"),
    hstats=[
        dict(value="1",    x=True,  label="NWA World Title"),
        dict(value="4",    x=True,  label="NWA/WCW World Tag Titles"),
        dict(value="2",    x=True,  label="WWF Tag Titles"),
        dict(value="2",    x=False, label="Hall of Fame Classes"),
    ],
    ghost_link="From Blackjack Mulligan's son to the Horseman who said no to Flair",
    vlabel="Est. 1979 &middot; Sweetwater, Texas",
    mono="BW",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Barry Windham</b> was the big Texan who could work an hour with Ric Flair and look "
        "fresh at the end of it. He was 6 feet 6, the son of Blackjack Mulligan, and he moved "
        "like a man half his size. On February 14, 1986 his match with Flair won the Wrestling "
        "Observer's Match of the Year. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1993</span>'
        '<span class="pull-cap">NWA World Heavyweight Champion, from The Great Muta at SuperBrawl III, February 21</span></span>'
        "Seven years later he finally held the title Flair had kept from him. He beat The Great "
        "Muta for the NWA World Heavyweight Championship at SuperBrawl III on February 21, 1993, "
        "and then refused to let Flair put the belt around his waist. Flair took it back at Beach "
        "Blast on July 18, 1993.",

        "He started at 19, against J.J. Dillon in San Angelo, Texas, on November 27, 1979, and "
        "the Wrestling Observer named him Rookie of the Year in 1980. Championship Wrestling from "
        "Florida made him a star. There he won the Florida heavyweight title six times and formed "
        "a team with Mike Rotunda, who married his sister. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">WWF Tag Team Championship reigns as the U.S. Express, 1985</span></span>'
        "As the U.S. Express they won the WWF Tag Team Championship on January 21, 1985, lost it "
        "at the first WrestleMania to The Iron Sheik and Nikolai Volkoff, and won it back on July "
        "13. In Jim Crockett Promotions he teamed with Lex Luger as the Twin Towers and took the "
        "NWA World tag titles from Arn Anderson and Tully Blanchard at Clash of the Champions I. "
        "On April 20, 1988 he turned on Luger, handed the titles back, and joined the Four "
        "Horsemen.",

        "As a Horseman he wore his father's black glove and used the clawhold. He won the vacant "
        "NWA United States Heavyweight Championship over Nikita Koloff on May 13, 1988 and held it "
        "283 days, until Luger beat him at Chi-Town Rumble. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4&times;</span>'
        '<span class="pull-cap">NWA and WCW World Tag Team reigns, with four different partners</span></span>'
        "He won the NWA and WCW world tag titles four times with four partners: Luger in 1988, "
        "Dustin Rhodes in 1992, and Curt Hennig and his brother Kendall Windham in 1999. In "
        "between came the WWF's Widowmaker in 1989, the WCW Television title in 1992, The Stalker "
        "in 1996, and the New Blackjacks with Justin Bradshaw in 1997.",

        "Two corrections to the usual summary. He never held the NWA World tag titles with Arn "
        "Anderson; his 1988 reign was with Luger, and they won it from Anderson and Blanchard. "
        "And he is a two-time WWE Hall of Famer, not one. He went in with the Four Horsemen in "
        "2012 and with the U.S. Express on April 5, 2024, when his nephew Bo Dallas and niece "
        "Mika Rotunda inducted him and Rotunda in Philadelphia.",

        "He wrestled his last match for American Combat Wrestling on February 26, 2010, after "
        "years as a WWE producer. His family confirmed a heart attack in October 2011, when "
        "Rotunda found him at his ranch. He had a second heart attack at the Atlanta airport in "
        "December 2022, and his niece reported on December 9 that he was out of intensive care, "
        "talking and able to stand. He is the uncle of Bray Wyatt, who died in 2023, and Bo "
        "Dallas. In October 2025 he spoke publicly about Rotunda's health and asked fans to pray "
        "for him.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "NWA", "WCW", "IND"],
        promo_labels={"WWF": "WWF", "NWA": "Crockett / NWA", "WCW": "WCW", "IND": "Indies"},
        stats=[
            ("1&times;", "NWA World title"),
            ("4&times;", "World Tag titles"),
            ("2&times;", "WWF Tag titles"),
            ("283",      "Day US title reign"),
            ("1979",     "Debut"),
            ("2010",     "Last match"),
        ],
        lead=("Thirty-four documented bouts and title changes from 1985 to 2005, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. Bouts with no verified result, including the 1986 Match of the Year "
              "with Ric Flair, are in the prose instead. Two dates are disputed between sources "
              "and use the Windham biography's date: the 1992 TV title and the 1992 tag title. "
              "Filter by promotion or match type, tap a column header to sort, and turn spoilers "
              "on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the reputation rests on. Only the 1992 WarGames carries a Dave "
                    "Meltzer rating in the list Wikipedia keeps of his five-star matches. The "
                    "other cards show a dash instead of an invented number."),
    signature=[
        dict(rating="5.0", event="WrestleWar 1992", opponent="The Dangerous Alliance",
             stip="WarGames for Sting's Squadron, May 17, 1992"),
        dict(rating="&mdash;", event="SuperBrawl III", opponent="The Great Muta",
             stip="NWA World Heavyweight Championship, 24:10"),
        dict(rating="&mdash;", event="Championship Wrestling from Florida", opponent="Ric Flair",
             stip="February 14, 1986; Observer Match of the Year"),
        dict(rating="&mdash;", event="Clash of the Champions I", opponent="Arn Anderson & Tully Blanchard",
             stip="The Twin Towers win the NWA World tag titles"),
        dict(rating="&mdash;", event="The Great American Bash 1991", opponent="Lex Luger",
             stip="Steel cage for the vacant WCW World title"),
        dict(rating="&mdash;", event="Beach Blast 1993", opponent="Ric Flair",
             stip="NWA World Heavyweight Championship, 11:15"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "NWA World Heavyweight"),
            ("4&times;", "NWA / WCW World Tag"),
            ("2&times;", "WWF Tag Team"),
            ("2",        "Hall of Fame classes"),
        ],
        lead=("A world champion, a tag champion with six different partners across promotions, and "
              "a Florida heavyweight champion six times over."),
        rows=[
            dict(ic="W", name="NWA World Heavyweight Championship", count="1",
                 sub="Won from The Great Muta at SuperBrawl III, February 21, 1993, Asheville, 24:10 "
                     "&middot; lost to Ric Flair at Beach Blast, July 18, 1993, Biloxi, 11:15"),
            dict(ic="US", name="NWA United States Heavyweight Championship", count="1",
                 sub="Won May 13, 1988, Houston, tournament final over Nikita Koloff after Dusty Rhodes "
                     "was stripped &middot; <b>283 days</b> &middot; lost to Lex Luger at Chi-Town "
                     "Rumble, February 20, 1989"),
            dict(ic="TV", name="WCW World Television Championship", count="1",
                 sub="From Steve Austin, two out of three falls, Saturday Night, May 9, 1992 &middot; "
                     "lost to Austin on WorldWide, June 13, 1992 &middot; another source dates the "
                     "changes April 27 and May 23"),
            dict(ic="T", name="NWA / WCW World Tag Team Championship", count="4",
                 sub="With Lex Luger, March 27, 1988 (24 days) &middot; with Dustin Rhodes, taped "
                     "September 2, 1992 (the title list says September 21), lost November 18 "
                     "&middot; with Curt Hennig, February 21, 1999 (21 days) &middot; with Kendall "
                     "Windham, August 23, 1999, lost September 12"),
            dict(ic="T", name="WWF Tag Team Championship", count="2",
                 sub="With Mike Rotunda as the U.S. Express &middot; January 21, 1985, Hartford, from "
                     "Dick Murdoch and Adrian Adonis, lost at WrestleMania I &middot; July 13, 1985, "
                     "lost August 24, 1985 to the Dream Team"),
            dict(ic="T", name="NWA United States Tag Team Championship", count="1",
                 sub="With Ron Garvin, December 9, 1986, over Ivan Koloff and Khrusher Khruschev"),
            dict(ic="WS", name="NWA Western States Heritage Championship", count="1",
                 sub="First champion, June 20, 1987, over Black Bart &middot; lost to Larry Zbyszko "
                     "at the 1988 Bunkhouse Stampede"),
            dict(ic="FL", name="NWA Florida Heavyweight Championship", count="6",
                 sub="Championship Wrestling from Florida &middot; also Florida Television (3), "
                     "Southern Heavyweight (2), and Florida tag titles with Mike Rotunda (three or "
                     "four reigns, sources differ), Mike Graham, Scott McGhee and Ron Bass"),
            dict(ic="TC", name="TCW Heavyweight Championship", count="2",
                 sub="Turnbuckle Championship Wrestling, 2000s"),
            dict(ic="HOF", name="WWE Hall of Fame", count="2",
                 sub="Class of 2012 with the Four Horsemen, March 31, 2012, Miami &middot; Class of "
                     "2024 with the U.S. Express, April 5, 2024, Philadelphia, inducted by Bo Dallas "
                     "and Mika Rotunda"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Family first, then the Horsemen, then family again.",
        cards=[
            dict(era="Florida &middot; WWF &middot; 1984&ndash;1985",
                 name="The U.S. Express",
                 members="Barry Windham, Mike Rotunda",
                 desc="Brothers-in-law. Florida tag champions in 1984 and two-time WWF Tag Team "
                      "Champions in 1985. Inducted into the WWE Hall of Fame in 2024."),
            dict(era="Crockett &middot; 1988",
                 name="The Twin Towers",
                 members="Barry Windham, Lex Luger",
                 desc="Won the NWA World tag titles at Clash of the Champions I on March 27, 1988. "
                      "Windham ended it 24 days later by turning on Luger."),
            dict(era="Crockett &amp; WCW &middot; 1988&ndash;1991",
                 name="The Four Horsemen",
                 members="Ric Flair, Arn Anderson, Tully Blanchard, J.J. Dillon; later Sid Vicious, Ole Anderson",
                 desc="He joined in April 1988 and came back in May 1990. In 1993 he refused to "
                      "rejoin. Inducted with the group into the WWE Hall of Fame in 2012."),
            dict(era="WWF &middot; 1997&ndash;1998",
                 name="The New Blackjacks",
                 members="Barry Windham, Justin &ldquo;Hawk&rdquo; Bradshaw",
                 desc="A tribute to his father's team, with hair and mustache dyed black. He turned "
                      "on Bradshaw in January 1998 to join Jim Cornette's NWA group."),
            dict(era="WCW &middot; 1999",
                 name="The West Texas Rednecks",
                 members="Barry Windham, Kendall Windham, Curt Hennig, Bobby Duncum Jr.",
                 desc="Booked as heels, cheered in the South. The Windham brothers won the WCW tag "
                      "titles from Harlem Heat on August 23, 1999."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for most of it. The detours were short.",
        cards=[
            dict(mono="BW", era="Florida &middot; 1979&ndash;1986", name="Blackjack's son",
                 desc="The young babyface in Championship Wrestling from Florida. Rookie of the Year "
                      "in 1980, Most Improved in 1982."),
            dict(mono="US", era="WWF &middot; 1984&ndash;1985", name="The U.S. Express",
                 desc="The all-American team with Mike Rotunda, debuting on Maple Leaf Wrestling, "
                      "November 17, 1984."),
            dict(mono="4H", era="Crockett &amp; WCW &middot; 1988&ndash;1991", name="The Horseman",
                 desc="Black glove, clawhold, and the United States title. The heel turn on Luger "
                      "started it."),
            dict(mono="WM", era="WWF &middot; 1989", name="The Widowmaker",
                 desc="A heelish cowboy, unbeaten for about four months. He left in October and "
                      "Earthquake took his Survivor Series spot."),
            dict(mono="LW", era="WCW &middot; 1993", name="The Lone Wolf",
                 desc="The NWA World champion who would not take the belt from Flair's hands or "
                      "rejoin the Horsemen. In 1994 he was briefly the Stable Stud."),
            dict(mono="ST", era="WWF &middot; 1996", name="The Stalker",
                 desc="Camouflage face paint, billed from &ldquo;The Environment.&rdquo; One "
                      "pay-per-view, Survivor Series 1996."),
            dict(mono="BJ", era="WWF &middot; 1997&ndash;1998", name="Blackjack Windham",
                 desc="The New Blackjacks with Bradshaw, his father's name and his father's look."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="San Angelo to SuperBrawl, and two trips to the Hall of Fame.",
        rows=[
            dict(year="1979", title="Debut at 19",
                 desc="Trained by his father and Harley Race; first match November 27 against J.J. "
                      "Dillon in San Angelo."),
            dict(year="1984", title="Florida, then the WWF",
                 desc="Florida tag titles with Mike Rotunda from March; signs with the WWF in "
                      "October and debuts November 17."),
            dict(year="1985", title="U.S. Express tag champions",
                 desc="Win the titles January 21, lose them at WrestleMania I, regain them July 13, "
                      "lose them August 24. Back to Florida to face Ric Flair."),
            dict(year="1986", title="The Flair series",
                 desc="February 14 vs Flair is the Observer Match of the Year. Joins Crockett in the "
                      "fall; US tag champion with Ron Garvin December 9."),
            dict(year="1987", title="First Western States Heritage champion",
                 desc="Wins the tournament June 20. Loses a disputed NWA title match to Flair and the "
                      "UWF title match to Steve Williams at Starrcade."),
            dict(year="1988", title="The turn",
                 desc="Tag champion with Lex Luger March 27; turns on him April 20 and joins the "
                      "Horsemen; United States champion May 13."),
            dict(year="1989", title="The Widowmaker",
                 desc="Loses the US title to Luger February 20; in the WWF from June to October."),
            dict(year="1990", title="Back to the Horsemen",
                 desc="Returns to WCW May 5. Plays the fake Sting at Halloween Havoc."),
            dict(year="1991", title="The cage",
                 desc="WarGames win at WrestleWar; loses the vacant WCW World title to Luger in a "
                      "cage on July 14; hand broken by a car door at Halloween Havoc."),
            dict(year="1992", title="TV champion, tag champion",
                 desc="TV title from Steve Austin; five-star WarGames on May 17; tag titles with "
                      "Dustin Rhodes, then the turn on Dustin November 18."),
            dict(year="1993", title="NWA World Heavyweight Champion",
                 desc="Beats The Great Muta February 21; loses to Flair July 18; a knee injury "
                      "keeps him out almost a year."),
            dict(year="1996", title="The Stalker",
                 desc="WWF debut in the gimmick August 19; Survivor Series November 17."),
            dict(year="1997", title="The New Blackjacks",
                 desc="Teams with Bradshaw from February; last WWF match May 16, 1998."),
            dict(year="1999", title="Two more tag reigns",
                 desc="With Curt Hennig from February 21, and with Kendall Windham from August 23. "
                      "Released after Fall Brawl."),
            dict(year="2008", title="WWE producer",
                 desc="Works backstage for WWE until his release on December 31."),
            dict(year="2010", title="Last match",
                 desc="February 26, for American Combat Wrestling."),
            dict(year="2012", title="Hall of Fame with the Horsemen",
                 desc="Inducted March 31 in Miami with Flair, Arn Anderson, Tully Blanchard and J.J. "
                      "Dillon."),
            dict(year="2022", title="Second heart attack",
                 desc="At the Atlanta airport in December; out of intensive care by December 9."),
            dict(year="2024", title="Hall of Fame with the U.S. Express",
                 desc="Announced March 8, inducted April 5 in Philadelphia by Bo Dallas and Mika "
                      "Rotunda."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Most of his rivals were also, at some point, his partners.",
        cards=[
            dict(name="Ric Flair",
                 desc="The 1986 Match of the Year, the disputed 1987 pinfall, two Horsemen runs, "
                      "the 1993 refusal at SuperBrawl III, and the Beach Blast loss that ended his "
                      "NWA reign."),
            dict(name="Lex Luger",
                 desc="Twin Towers partner until April 20, 1988. Luger took the US title from him "
                      "in 1989 and beat him in the 1991 cage match for the vacant WCW World title."),
            dict(name="Dustin Rhodes",
                 desc="His 1992 tag partner. After they lost the titles to Steamboat and Douglas "
                      "on November 18, Windham turned on him."),
            dict(name="Steve Austin",
                 desc="They traded the WCW Television title in the spring of 1992, starting with a "
                      "two out of three falls match."),
            dict(name="Ricky Steamboat",
                 desc="With Shane Douglas, took the tag titles from Windham and Dustin, then beat "
                      "Windham and Brian Pillman at Starrcade 1992."),
            dict(name="Harlem Heat",
                 desc="Traded the WCW tag titles with the Windham brothers in three weeks: lost them "
                      "on Nitro August 23, 1999, won them back at Fall Brawl."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Honors",
        lead="A short list. He did his talking in the ring.",
        rows=[
            dict(when="2000s", title="WWE producer", kind="Backstage",
                 desc="Worked as a producer for WWE until his release on December 31, 2008."),
            dict(when="2007", title="Ric Flair and the Four Horsemen", kind="DVD",
                 desc="Interviewed for WWE's Horsemen release."),
            dict(when="2008", title="WrestleMania Rewind", kind="TV",
                 desc="A U.S. Express reunion on Raw, March 10, 2008; the match with Sheik and "
                      "Volkoff never started."),
            dict(when="2012", title="WWE Hall of Fame", kind="Ceremony",
                 desc="On stage with Flair, Arn Anderson, Tully Blanchard and J.J. Dillon in Miami."),
            dict(when="2024", title="WWE Hall of Fame", kind="Ceremony",
                 desc="The U.S. Express, inducted by his nephew Bo Dallas and niece Mika Rotunda."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("2",   "Hall of Fame classes"),
            ("5",   "World and WWF tag partners"),
            ("283", "Day US title reign"),
        ],
        rows=[
            dict(name="Two WWE Hall of Fame inductions",
                 sub="2012 with the Four Horsemen and 2024 with the U.S. Express."),
            dict(name="Wrestling Observer Rookie of the Year",
                 sub="1980, his first full year."),
            dict(name="Wrestling Observer Match of the Year",
                 sub="1986, against Ric Flair, February 14."),
            dict(name="NWA World Heavyweight Champion",
                 sub="February 21 to July 18, 1993."),
            dict(name="Four NWA/WCW world tag reigns with four partners",
                 sub="Lex Luger, Dustin Rhodes, Curt Hennig and Kendall Windham."),
            dict(name="A five-star WarGames",
                 sub="WrestleWar, May 17, 1992, on Dave Meltzer's five-star list."),
            dict(name="First NWA Western States Heritage Champion",
                 sub="June 20, 1987."),
            dict(name="No. 11 in the 1993 PWI 500",
                 sub="Also PWI's Most Improved Wrestler of 1982."),
        ],
        footnote="No career win-loss total appears on this page; none was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Barry_Windham"),
        dict(k="WWE.com", v="The Four Horsemen, Hall of Fame", href="https://www.wwe.com/superstars/the-four-horsemen"),
        dict(k="Wikipedia", v="WWE Hall of Fame 2024", href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2024)"),
        dict(k="Wikipedia", v="SuperBrawl III", href="https://en.wikipedia.org/wiki/SuperBrawl_III"),
        dict(k="Wikipedia", v="Beach Blast 1993", href="https://en.wikipedia.org/wiki/Beach_Blast_(1993)"),
        dict(k="ProWrestling.net", v="Health update, December 9, 2022",
             href="https://prowrestling.net/site/2022/12/09/barry-windham-health-update-shared-by-family-member/"),
        dict(k="POST Wrestling", v="News archive", href="https://www.postwrestling.com/tag/barry-windham/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/barry-windham.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Was Barry Windham a world champion?",
            a="Yes. He beat The Great Muta for the NWA World Heavyweight Championship at SuperBrawl "
              "III on February 21, 1993 in Asheville, North Carolina, and lost it to Ric Flair at "
              "Beach Blast on July 18, 1993.",
            q_ld="Was Barry Windham a world heavyweight champion?",
            a_ld="Yes. Barry Windham won the NWA World Heavyweight Championship from The Great Muta "
                 "at WCW SuperBrawl III on February 21, 1993, and lost it to Ric Flair at Beach Blast "
                 "on July 18, 1993."),
        dict(
            q="Was Barry Windham in the Four Horsemen?",
            a="Yes. He joined in April 1988 after turning on his tag partner Lex Luger, and came back "
              "in May 1990. He was inducted into the WWE Hall of Fame with the Four Horsemen in 2012.",
            q_ld="Was Barry Windham a member of the Four Horsemen?",
            a_ld="Yes. Barry Windham joined the Four Horsemen in April 1988 and rejoined in 1990. He "
                 "was inducted into the WWE Hall of Fame as a member of the Four Horsemen in 2012."),
        dict(
            q="Did Barry Windham win the tag titles with Arn Anderson?",
            a="No. His 1988 NWA World tag reign was with Lex Luger, and they won it from Arn "
              "Anderson and Tully Blanchard at Clash of the Champions I on March 27, 1988.",
            q_ld="Did Barry Windham win tag team titles with Arn Anderson?",
            a_ld="No. Barry Windham won the NWA World Tag Team Championship with Lex Luger on March "
                 "27, 1988, beating Arn Anderson and Tully Blanchard. He never held it with Anderson."),
        dict(
            q="Who was in the U.S. Express?",
            a="Windham and Mike Rotunda, his brother-in-law. They won the WWF Tag Team Championship "
              "twice in 1985 and were inducted into the WWE Hall of Fame on April 5, 2024.",
            q_ld="Who were the members of the U.S. Express?",
            a_ld="The U.S. Express was Barry Windham and Mike Rotunda. They held the WWF Tag Team "
                 "Championship twice in 1985 and entered the WWE Hall of Fame in 2024."),
        dict(
            q="How many times is Barry Windham in the WWE Hall of Fame?",
            a="Twice: in 2012 with the Four Horsemen and in 2024 with the U.S. Express.",
            q_ld="How many times has Barry Windham been inducted into the WWE Hall of Fame?",
            a_ld="Barry Windham has been inducted into the WWE Hall of Fame twice, in 2012 as a member "
                 "of the Four Horsemen and in 2024 as a member of the U.S. Express."),
        dict(
            q="How is Barry Windham related to Bray Wyatt?",
            a="He is Bray Wyatt's uncle. Bray Wyatt and Bo Dallas are the sons of Mike Rotunda and "
              "Windham's sister. Windham's father was Blackjack Mulligan.",
            q_ld="How is Barry Windham related to Bray Wyatt?",
            a_ld="Barry Windham is the maternal uncle of Bray Wyatt and Bo Dallas, the sons of Mike "
                 "Rotunda. Windham is the son of Blackjack Mulligan."),
        dict(
            q="Who was the Widowmaker in the WWF?",
            a="Barry Windham, from June to October 1989. He went unbeaten for about four months, then "
              "left, and Earthquake took his place on Randy Savage's Survivor Series team.",
            q_ld="Who was The Widowmaker in the WWF?",
            a_ld="The Widowmaker was Barry Windham, a cowboy character he played in the WWF from June "
                 "to October 1989."),
        dict(
            q="Who was The Stalker in the WWF?",
            a="Windham again, in 1996: a camouflage-painted character billed from &ldquo;The "
              "Environment.&rdquo; His only pay-per-view in the gimmick was Survivor Series 1996.",
            q_ld="Who was The Stalker in the WWF?",
            a_ld="The Stalker was Barry Windham in 1996. He debuted in the gimmick on August 19, 1996 "
                 "and wrestled one pay-per-view with it, Survivor Series 1996."),
        dict(
            q="What happened to Barry Windham's health?",
            a="His family confirmed a heart attack in October 2011. He had another at the Atlanta "
              "airport in December 2022; his niece Mika Rotunda reported on December 9 that he was "
              "out of intensive care, talking and able to stand. No later official update was found "
              "as of November 9, 2026.",
            q_ld="What happened to Barry Windham's health?",
            a_ld="Barry Windham suffered a heart attack in October 2011 and another in December 2022 "
                 "at the Atlanta airport. His niece reported on December 9, 2022 that he was out of "
                 "intensive care. No later official update was reported as of November 9, 2026."),
        dict(
            q="When was Barry Windham's last match?",
            a="February 26, 2010, for American Combat Wrestling. His last WWF match was May 16, 1998, "
              "and his last WCW reign ended at Fall Brawl 1999.",
            q_ld="When did Barry Windham wrestle his last match?",
            a_ld="Barry Windham wrestled his last match on February 26, 2010, for American Combat "
                 "Wrestling."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Barry Clinton Windham"),
        dict(label="Born", value="July 4, 1960", sub="Sweetwater, Texas &middot; age 66"),
        dict(label="Billed from", value="Sweetwater, Texas", sub="&ldquo;The Environment&rdquo; as The Stalker"),
        dict(label="Height", value="6&#8242;6&#8243;", sub="198 cm &middot; as billed"),
        dict(label="Weight", value="275 lb", sub="125 kg &middot; as billed"),
        dict(label="Trained by", value="Blackjack Mulligan &middot; Harley Race"),
        dict(label="Debut", value="November 27, 1979", sub="vs J.J. Dillon, San Angelo, Texas"),
        dict(label="Last match", value="February 26, 2010", sub="American Combat Wrestling"),
        dict(label="Signature hold", value="Clawhold", sub="his father's hold"),
        dict(label="Family", value="Son of Blackjack Mulligan",
             sub="brother Kendall Windham &middot; uncle of Bray Wyatt and Bo Dallas"),
        dict(label="Hall of Fame", value="2012 &middot; 2024", sub="Four Horsemen &middot; U.S. Express"),
        dict(label="Also known as", value="The Widowmaker &middot; The Stalker &middot; The Lone Wolf"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1960-07-04",
    bornplace="Sweetwater, Texas, United States",
    nationality="United States",
    height_cm=198,
    weight_kg=125,
    ld=dict(
        alternateName=["Barry Clinton Windham", "The Widowmaker", "The Stalker", "The Lone Wolf",
                       "Blackjack Windham", "Blackjack Mulligan Jr."],
        award=["NWA World Heavyweight Championship (1 reign, 1993)",
               "NWA United States Heavyweight Championship (1 reign, 1988-1989)",
               "WCW World Television Championship (1 reign, 1992)",
               "NWA/WCW World Tag Team Championship (4 reigns)",
               "WWF Tag Team Championship (2 reigns, with Mike Rotunda)",
               "NWA United States Tag Team Championship (1 reign, with Ron Garvin)",
               "NWA Western States Heritage Championship (1 reign)",
               "NWA Florida Heavyweight Championship (6 reigns)",
               "WWE Hall of Fame (2012, The Four Horsemen)",
               "WWE Hall of Fame (2024, The U.S. Express)",
               "Wrestling Observer Newsletter Rookie of the Year (1980)",
               "Wrestling Observer Newsletter Match of the Year (1986)"],
        knowsAbout=["Professional wrestling", "WWE", "World Championship Wrestling",
                    "Jim Crockett Promotions", "Championship Wrestling from Florida"],
        description="Barry Windham is an American retired professional wrestler, the son of "
                    "Blackjack Mulligan. He won the WWF Tag Team Championship twice with Mike "
                    "Rotunda as the U.S. Express, was a member of the Four Horsemen, held the NWA "
                    "United States Heavyweight Championship, and won the NWA World Heavyweight "
                    "Championship in 1993. He is a two-time WWE Hall of Fame inductee (2012 and "
                    "2024) and the uncle of Bray Wyatt and Bo Dallas.",
        sameAs=["https://en.wikipedia.org/wiki/Barry_Windham"],
    ),
)
