# -*- coding: utf-8 -*-
"""Matt Jackson - dossier data.

Compiled November 16, 2026, FROM data/matt-jackson.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest. Researched
together with Nick (build/wldata/nick_jackson.py); the tag rows are shared.

Status was searched, not recalled: as of 2026-11-16 the Young Bucks are the
reigning AEW World Tag Team Champions, a record fourth reign that began at All
Out on September 26, 2026. They retained at WrestleDream (October 17) and, per
two results aggregators, at Full Gear on November 14, 2026 (flagged in the .md).

Sections and deliberate omissions:
  * No Signature section: no Meltzer star rating for any Bucks match was
    confirmed in an opened source.
  * No walk-out theme band: no entrance-theme credit was verified.
  * No height or weight: the Wikipedia infobox was not in the fetched excerpt.
  * No singles rows for Matt: no Matt Jackson singles match on AEW or NJPW
    television was confirmed. The brief's "Matt's Shoot Your Shot" was searched
    and not found; it is flagged in the .md and left off the page.
  * No x_url / ig_url: handles not verified.
  * No career win-loss total. record.total is the honest row count.
  * Several title changes have no published opponent or exact date in the
    sources opened (ROH reign 1 loss, NEVER six-man losses, the 2018 IWGP loss
    to Guerrillas of Destiny, the AAA title loss). They are in the titles
    section, not the record table.
  * The 2023-24 "suspension" storyline: the exact on-screen terms were not
    confirmed, so the page describes the hiatus, the EVP heel turn and the
    aired All In footage, neutrally, and invents no suspension dates.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- PWG and independents
    dict(result="L", date="2007-06-10", promo="IND", type="tag",
         event="PWG", opponent="Arrogance",
         stip="Tag, with Nick; PWG debut", title=""),
    dict(result="W", date="2008-08-31", promo="IND", type="tag",
         event="PWG", opponent="The Age of the Fall",
         stip="Tag, with Nick; first reign, 616 days", title="PWG World Tag Team Championship"),
    dict(result="L", date="2010-05-09", promo="IND", type="tag",
         event="PWG", opponent="¡Peligro Abejas!",
         stip="Tag, with Nick; first reign ends", title="PWG World Tag Team Championship"),
    dict(result="W", date="2011-04-09", promo="IND", type="tag",
         event="PWG", opponent="El Generico & Ricochet",
         stip="Tag, with Nick; second reign", title="PWG World Tag Team Championship"),
    dict(result="L", date="2011-12-10", promo="IND", type="tag",
         event="PWG", opponent="Appetite for Destruction",
         stip="Tag, with Nick; second reign ends after 245 days", title="PWG World Tag Team Championship"),
    # ---- New Japan, Bullet Club
    dict(result="W", date="2013-11-06", promo="NJPW", type="tag",
         event="Super Jr. Tag Tournament final", opponent="Forever Hooligans",
         stip="Tag, with Nick; tournament won in their first NJPW tour", title=""),
    dict(result="W", date="2013-11-09", promo="NJPW", type="tag", landmark=True,
         event="NJPW", opponent="Suzuki-gun",
         stip="Tag, with Nick; first of seven reigns", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2014-06-21", promo="NJPW", type="tag",
         event="NJPW", opponent="Time Splitters",
         stip="Tag, with Nick; first reign ends", title="IWGP Junior Heavyweight Tag Team Championship"),
    # ---- Ring of Honor
    dict(result="W", date="2014-03-08", promo="ROH", type="tag",
         event="Ring of Honor", opponent="reDRagon",
         stip="Tag, with Nick; first ROH reign", title="ROH World Tag Team Championship"),
    dict(result="L", date="2014-07-27", promo="IND", type="tag",
         event="PWG", opponent="Candice LeRae & Joey Ryan",
         stip="Tag, with Nick; third PWG reign ends", title="PWG World Tag Team Championship"),
    dict(result="L", date="2015-04-05", promo="NJPW", type="tag",
         event="NJPW", opponent="Roppongi Vice",
         stip="Tag, with Nick; second reign ends", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="W", date="2015-05-03", promo="NJPW", type="tag",
         event="NJPW", opponent="reDRagon",
         stip="Three-way, with Nick; third reign", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2015-08-16", promo="NJPW", type="tag",
         event="NJPW", opponent="reDRagon",
         stip="Tag, with Nick; third reign ends", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="W", date="2015-06-26", promo="IND", type="tag",
         event="PWG", opponent="Andrew Everett & Trevor Lee",
         stip="Tag, with Nick; fourth PWG reign", title="PWG World Tag Team Championship"),
    dict(result="W", date="2016-01-04", promo="NJPW", type="tag",
         event="Wrestle Kingdom 10", opponent="Title match field",
         stip="With Nick; fourth reign", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2016-02-11", promo="NJPW", type="tag",
         event="NJPW", opponent="Matt Sydal & Ricochet",
         stip="Tag, with Nick; fourth reign ends", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="W", date="2016-02-20", promo="NJPW", type="tag",
         event="NJPW", opponent="The Briscoes & Toru Yano",
         stip="Six-man, with Nick and Kenny Omega", title="NEVER Openweight 6-Man Tag Team Championship"),
    dict(result="W", date="2016-06-19", promo="NJPW", type="tag",
         event="Dominion", opponent="Four-way elimination field",
         stip="With Nick; fifth reign", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="W", date="2016-09-30", promo="ROH", type="tag",
         event="All Star Extravaganza VIII", opponent="Three-way ladder field",
         stip="Ladder match, with Nick; second ROH reign", title="ROH World Tag Team Championship"),
    dict(result="L", date="2017-01-04", promo="NJPW", type="tag",
         event="Wrestle Kingdom 11", opponent="Roppongi Vice",
         stip="Tag, with Nick; fifth reign ends", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2017-03-04", promo="ROH", type="tag",
         event="Manhattan Mayhem VI", opponent="The Hardys",
         stip="Tag, with Nick; second ROH reign ends", title="ROH World Tag Team Championship"),
    dict(result="L", date="2017-03-18", promo="IND", type="tag",
         event="PWG", opponent="Penta el Zero M & Rey Fénix",
         stip="Tag, with Nick; fourth PWG reign ends", title="PWG World Tag Team Championship"),
    dict(result="W", date="2017-04-01", promo="ROH", type="tag",
         event="Ring of Honor", opponent="The Hardys",
         stip="Ladder match, with Nick; third ROH reign", title="ROH World Tag Team Championship"),
    dict(result="W", date="2017-06-11", promo="NJPW", type="tag",
         event="Dominion", opponent="Roppongi Vice",
         stip="Tag, with Nick; sixth reign", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2017-08-13", promo="NJPW", type="tag",
         event="NJPW", opponent="Funky Future",
         stip="Tag, with Nick; sixth reign ends", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="W", date="2017-08-20", promo="ROH", type="tag",
         event="Ring of Honor", opponent="Six-man title match",
         stip="Six-man, with Nick and Hangman Page (The Hung Bucks)", title="ROH World Six-Man Tag Team Championship"),
    dict(result="L", date="2017-09-22", promo="ROH", type="tag",
         event="Ring of Honor", opponent="Motor City Machine Guns",
         stip="Tag, with Nick; third ROH reign ends (date flagged in the .md)", title="ROH World Tag Team Championship"),
    dict(result="W", date="2018-01-04", promo="NJPW", type="tag",
         event="Wrestle Kingdom 12", opponent="Roppongi 3K",
         stip="Tag, with Nick; seventh and last reign", title="IWGP Junior Heavyweight Tag Team Championship"),
    dict(result="L", date="2018-03-09", promo="ROH", type="tag",
         event="ROH 16th Anniversary Show", opponent="SoCal Uncensored",
         stip="Six-man, with Nick and Hangman Page", title="ROH World Six-Man Tag Team Championship"),
    dict(result="W", date="2018-06-09", promo="NJPW", type="tag", landmark=True,
         event="Dominion", opponent="Evil & Sanada",
         stip="Tag, with Nick; the move up to heavyweight", title="IWGP Tag Team Championship"),
    dict(result="W", date="2018-09-01", promo="IND", type="tag", landmark=True,
         event="All In", opponent="Bandido, Rey Fénix & Rey Mysterio",
         stip="Six-man main event, with Nick and Kota Ibushi; the show they promoted with Cody", title=""),
    dict(result="W", date="2019-03-16", promo="IND", type="tag",
         event="AAA Rey de Reyes", opponent="Lucha Brothers",
         stip="Tag, with Nick; AAA debut and first title in Mexico", title="AAA World Tag Team Championship"),
    # ---- AEW
    dict(result="L", date="2020-02-29", promo="AEW", type="tag", landmark=True,
         event="Revolution", opponent="Kenny Omega & Hangman Page",
         stip="Tag title match; PWI and Observer Match of the Year", title="AEW World Tag Team Championship"),
    dict(result="W", date="2020-11-07", promo="AEW", type="tag", landmark=True,
         event="Full Gear", opponent="FTR",
         stip="Tag, with Nick; first AEW reign, 302 days", title="AEW World Tag Team Championship"),
    dict(result="L", date="2021-09-05", promo="AEW", type="tag", landmark=True,
         event="All Out", opponent="Lucha Brothers",
         stip="Steel cage; first reign ends", title="AEW World Tag Team Championship"),
    dict(result="W", date="2022-06-15", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="Jurassic Express",
         stip="Ladder match; second reign", title="AEW World Tag Team Championship"),
    dict(result="L", date="2022-07-13", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="Swerve In Our Glory",
         stip="Three-way with Team Taz; second reign ends after 28 days (date derived)",
         title="AEW World Tag Team Championship"),
    dict(result="W", date="2022-09-04", promo="AEW", type="tag", landmark=True,
         event="All Out", opponent="Hangman Page & The Dark Order",
         stip="Six-man, with Nick and Kenny Omega; inaugural champions", title="AEW World Trios Championship"),
    dict(result="W", date="2023-01-11", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="Death Triangle",
         stip="Game seven of a best-of-seven series, won 4-3; second trios reign", title="AEW World Trios Championship"),
    dict(result="L", date="2023-03-05", promo="AEW", type="tag",
         event="Revolution", opponent="House of Black",
         stip="Second trios reign ends after 53 days", title="AEW World Trios Championship"),
    dict(result="L", date="2023-08-27", promo="AEW", type="tag", landmark=True,
         event="All In", opponent="FTR",
         stip="Tag title match at Wembley Stadium", title="AEW World Tag Team Championship"),
    dict(result="W", date="2023-10-01", promo="AEW", type="tag",
         event="WrestleDream", opponent="Four-way field",
         stip="Four-way for a future tag title shot", title=""),
    dict(result="L", date="2023-11-18", promo="AEW", type="tag",
         event="Full Gear", opponent="The Golden Jets",
         stip="With the tag title shot on the line", title=""),
    dict(result="L", date="2024-03-03", promo="AEW", type="tag", landmark=True,
         event="Revolution", opponent="Sting & Darby Allin",
         stip="Tornado tag; Sting's retirement match", title=""),
    dict(result="W", date="2024-04-21", promo="AEW", type="tag", landmark=True,
         event="Dynasty", opponent="FTR",
         stip="Ladder match for the vacant titles, with Jack Perry's help; third reign", title="AEW World Tag Team Championship"),
    dict(result="L", date="2024-10-30", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="Private Party",
         stip="Fright Night Dynamite; third reign ends after 192 days", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-01-05", promo="NJPW", type="tag",
         event="Wrestle Dynasty", opponent="Vacant-title match",
         stip="Tokyo Dome; second IWGP heavyweight tag reign", title="IWGP Tag Team Championship"),
    dict(result="L", date="2025-02-11", promo="NJPW", type="tag",
         event="The New Beginning in Osaka", opponent="Tetsuya Naito & Hiromu Takahashi",
         stip="First defense; reign ends after 37 days", title="IWGP Tag Team Championship"),
    dict(result="L", date="2025-07-12", promo="AEW", type="tag", landmark=True,
         event="All In", opponent="Swerve Strickland & Will Ospreay",
         stip="The Bucks lose their on-screen EVP titles by stipulation", title=""),
    dict(result="L", date="2025-10-18", promo="AEW", type="tag",
         event="WrestleDream", opponent="Jurassic Express",
         stip="Tag", title=""),
    dict(result="W", date="2025-11-22", promo="AEW", type="tag", landmark=True,
         event="Full Gear", opponent="Kenny Omega & Jurassic Express",
         stip="With Josh Alexander, $1,000,000 match; The Elite reunite with Omega afterward", title=""),
    dict(result="L", date="2026-03-15", promo="AEW", type="tag",
         event="Revolution", opponent="FTR",
         stip="FTR vs the Young Bucks V", title="AEW World Tag Team Championship"),
    dict(result="W", date="2026-07-26", promo="AEW", type="tag",
         event="Redemption", opponent="Jon Moxley & Will Ospreay",
         stip="Tag", title=""),
    dict(result="L", date="2026-08-30", promo="AEW", type="tag",
         event="All In: London", opponent="Adam Copeland & Christian Cage",
         stip="Tag title match at Wembley Stadium", title="AEW World Tag Team Championship"),
    dict(result="W", date="2026-09-26", promo="AEW", type="tag", landmark=True,
         event="All Out", opponent="Adam Copeland & Christian Cage, FTR",
         stip="Three-team ladder match; first four-time AEW tag champions", title="AEW World Tag Team Championship"),
    dict(result="W", date="2026-09-30", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="Trent Beretta, Rocky Romero, Kevin Knight & Kyle Fletcher",
         stip="Eight-man tag", title=""),
    dict(result="W", date="2026-10-17", promo="AEW", type="tag",
         event="WrestleDream", opponent="Kevin Knight & Kyle Fletcher",
         stip="Title defense; Nick pins Knight with the BTE Trigger", title="AEW World Tag Team Championship"),
    dict(result="L", date="2026-10-21", promo="AEW", type="tag",
         event="AEW Dynamite", opponent="Mark Davis & Jake Doyle",
         stip="Non-title eliminator; Matt pinned after two piledrivers", title=""),
    dict(result="L", date="2026-11-04", promo="AEW", type="tag",
         event="Blood & Guts", opponent="Don Callis Family",
         stip="Blood and Guts, Team Allin; Adam Copeland surrenders", title=""),
    dict(result="W", date="2026-11-14", promo="AEW", type="tag",
         event="Full Gear", opponent="Mark Davis & Jake Doyle",
         stip="Title defense in Phoenix (result per two aggregators)", title="AEW World Tag Team Championship"),
]
ROWS.sort(key=lambda r: r["date"])

DATA = dict(
    slug="matt-jackson",
    name="Matt Jackson",
    realname="Matthew Massie",
    epithet="The Older Buck",
    hook="Record, Titles & the Tag Team",
    art="matt-jackson",

    meta_desc=("Matt Jackson of the Young Bucks: four-time AEW World Tag Team Champion, seven-time "
               "IWGP Junior tag champion, AEW co-founder and EVP, two AEW Trios reigns with Kenny "
               "Omega, the FTR rivalry and the 2026 title run. Sourced record and career."),
    og_desc=("Seven IWGP Junior tag reigns, the All In gamble, AEW's founding and a record four AEW "
             "tag title reigns with his brother Nick. All sourced."),
    tw_desc="Matt Jackson: the older Young Buck, AEW co-founder and a four-time AEW World Tag Team Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2004",
    vitals_tagline="The Young Bucks",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW Shop", sub="Official merch", tag="Shop",
             href="https://www.shopaew.com/"),
        dict(ic="AEW", title="All Elite Wrestling", sub="Official site", tag="Watch",
             href="https://www.allelitewrestling.com/"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/The_Young_Bucks"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="4&times; AEW World Tag Team Champion &middot; 7&times; IWGP Junior Heavyweight Tag Team Champion &middot; AEW co-founder",
    hero_tag="Montebello, California &middot; billed from Rancho Cucamonga &middot; <em>PWG &middot; TNA "
             "&middot; ROH &middot; NJPW &middot; AEW &middot; 2004&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW World Tag Team Champion",
    now_tail=(" &middot; with Nick, a record fourth reign since All Out on September 26, 2026; retained "
              "against Mark Davis and Jake Doyle at Full Gear on November 14"),
    hstats=[
        dict(value="4",    x=True,  label="AEW Tag Title Reigns"),
        dict(value="7",    x=True,  label="IWGP Junior Tag Reigns"),
        dict(value="9",    x=True,  label="Observer Tag Team of the Year"),
        dict(value="2019", x=False, label="Co-founded AEW"),
    ],
    ghost_link="From a backyard ring in Southern California to an executive office at AEW",
    vlabel="Est. 2004 &middot; Montebello, California",
    mono="MJ",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Matt Jackson</b> is the older half of the Young Bucks, the tag team he formed with his "
        "brother Nick in a backyard ring in Southern California. They wrestled their first match on "
        "August 8, 2004. In 2008 they won the PWG World Tag Team Championship for the first time, "
        "and they held it four times in all. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">7&times;</span>'
        '<span class="pull-cap">IWGP Junior Heavyweight Tag Team Championship reigns, 2013 to 2018</span></span>'
        "In New Japan, as members of Bullet Club, they won the IWGP Junior Heavyweight Tag Team "
        "Championship seven times. In 2018 they moved up and beat Evil and Sanada for the IWGP Tag "
        "Team Championship. They also held the ROH World Tag Team Championship three times.",

        "In 2016 they formed The Elite with Kenny Omega inside Bullet Club. With Cody they promoted "
        "All In on September 1, 2018, a show that sold out in 30 minutes, and the Bucks and Kota "
        "Ibushi won the main event. AEW was announced on their Being The Elite series on January 1, "
        "2019. The next day Matt, Nick and Cody signed as executive vice presidents. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4&times;</span>'
        '<span class="pull-cap">AEW World Tag Team Championship reigns, the most by any team</span></span>'
        "They lost a title match to Omega and Hangman Page at Revolution in February 2020 that won "
        "Match of the Year from both PWI and the Wrestling Observer. They won the AEW tag titles from "
        "FTR at Full Gear in November 2020 and held them 302 days.",

        "The FTR rivalry has run through most of their AEW years. FTR beat them at All In at Wembley "
        "in 2023. The Bucks won the vacant titles from FTR in a ladder match at Dynasty on April 21, "
        "2024. In between came the heel turn: in January 2024 they came back as on-screen executive "
        "vice presidents, wrote Omega out of The Elite and brought in Kazuchika Okada. That run ended "
        "when Swerve Strickland and Will Ospreay beat them at All In on July 12, 2025 and the "
        "stipulation took the EVP titles away. At Full Gear in November 2025 they reunited with Omega.",

        "Some things this page does not claim. No Matt Jackson singles match on AEW or New Japan "
        "television was confirmed in any source opened for it, so his record table holds team "
        "matches only. A reported \"Shoot Your Shot\" match could not be found. Wikipedia still "
        "lists three AEW tag title reigns; the September 26, 2026 win at All Out made it four. Height "
        "and weight are left off because no source opened for this page printed them.",

        "As of November 16, 2026 Matt and Nick are the AEW World Tag Team Champions. They beat Adam "
        "Copeland and Christian Cage and FTR in a three-team ladder match at All Out on September 26, "
        "2026, retained against Kevin Knight and Kyle Fletcher at WrestleDream, and retained against "
        "Mark Davis and Jake Doyle at Full Gear in Phoenix on November 14. Davis took the pin on Matt "
        "in a non-title eliminator on Dynamite on October 21.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "ROH", "NJPW", "AEW"],
        promo_labels={"IND": "PWG, AAA &amp; All In", "ROH": "Ring of Honor", "NJPW": "New Japan",
                      "AEW": "AEW"},
        stats=[
            ("4&times;", "AEW tag titles"),
            ("2&times;", "AEW Trios titles"),
            ("7&times;", "IWGP Junior tag"),
            ("2&times;", "IWGP tag"),
            ("3&times;", "ROH tag titles"),
            ("4&times;", "PWG tag titles"),
        ],
        lead=("Documented team bouts and title changes from 2007 to 2026, a highlight set and not a "
              "career count. Every row is a tag, trios or multi-man match with Nick: no Matt singles "
              "match was confirmed in the sources opened. No career win&ndash;loss total is "
              "published because none was verified. Filter by promotion or match type, tap a column "
              "header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("4&times;", "AEW World Tag Team"),
            ("7&times;", "IWGP Junior Tag"),
            ("9",        "Observer Tag Teams of the Year"),
            ("2024",     "Observer Hall of Fame"),
        ],
        lead=("Every title here was won with Nick, some with a third partner. Counts follow the "
              "Wikipedia title list, updated for the 2026 AEW reign."),
        rows=[
            dict(ic="T", name="AEW World Tag Team Championship", count="4",
                 sub="The record &middot; Nov 7, 2020 from FTR, 302 days &middot; Jun 15, 2022 from Jurassic "
                     "Express, 28 days &middot; Apr 21, 2024 from FTR, 192 days &middot; <b>Sep 26, 2026</b> "
                     "at All Out, current"),
            dict(ic="3", name="AEW World Trios Championship", count="2",
                 sub="With Nick and Kenny Omega &middot; inaugural champions Sep 4, 2022, vacated Sep 7 "
                     "&middot; Jan 11 to Mar 5, 2023, 53 days"),
            dict(ic="IW", name="IWGP Junior Heavyweight Tag Team Championship", count="7",
                 sub="Nov 9, 2013 to Jan 2018 &middot; first won from Suzuki-gun, last from Roppongi 3K at "
                     "Wrestle Kingdom 12"),
            dict(ic="IW", name="IWGP Tag Team Championship", count="2",
                 sub="Jun 9, 2018 at Dominion from Evil and Sanada &middot; Jan 5, 2025 at Wrestle Dynasty, "
                     "37 days"),
            dict(ic="NV", name="NEVER Openweight 6-Man Tag Team Championship", count="3",
                 sub="Twice with Kenny Omega in 2016 &middot; once with Marty Scurll in 2018"),
            dict(ic="R", name="ROH World Tag Team Championship", count="3",
                 sub="Mar 8, 2014 from reDRagon &middot; Sep 30, 2016 ladder match &middot; Apr 1, 2017 "
                     "from The Hardys"),
            dict(ic="6", name="ROH World Six-Man Tag Team Championship", count="3",
                 sub="Twice with Hangman Page (2017 and 2023) &middot; once with Cody Rhodes (2018)"),
            dict(ic="P", name="PWG World Tag Team Championship", count="4",
                 sub="First won Aug 31, 2008 from The Age of the Fall &middot; DDT4 winners 2009, 2011 "
                     "and 2013"),
            dict(ic="AAA", name="AAA World Tag Team Championship", count="1",
                 sub="Mar 16, 2019 at Rey de Reyes from the Lucha Brothers &middot; lost back to them in "
                     "June 2019"),
            dict(ic="+", name="Other titles", count="3",
                 sub="Chikara Campeonatos de Parejas (2012&ndash;13) &middot; Dragon Gate USA Open the "
                     "United Gate (2&times;, 2013)"),
            dict(ic="HOF", name="Wrestling Observer Hall of Fame", count="2024",
                 sub="Inducted with Nick as the Young Bucks"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Always half of a team. The team has its own page: '
              '<a class="opp-link" href="/tag-teams/the-young-bucks/">The Young Bucks</a>. Their longest '
              'rivalry is with <a class="opp-link" href="/tag-teams/ftr/">FTR</a>. The Elite runs '
              'through <a class="opp-link" href="/wrestlers/kenny-omega/">Kenny Omega</a>, '
              '<a class="opp-link" href="/wrestlers/hangman-page/">Hangman Page</a> and '
              '<a class="opp-link" href="/wrestlers/cody-rhodes/">Cody Rhodes</a>, and AEW added '
              '<a class="opp-link" href="/wrestlers/adam-cole/">Adam Cole</a> in 2021.'),
        cards=[
            dict(era="2004&ndash;present",
                 name="The Young Bucks",
                 members="Matt Jackson, Nick Jackson",
                 desc="Brothers from Montebello, California. Tag titles in PWG, ROH, New Japan, AAA "
                      "and AEW, including a record four AEW reigns."),
            dict(era="TNA &middot; 2010&ndash;2011",
                 name="Generation Me",
                 members="Max Buck (Matt), Jeremy Buck (Nick)",
                 desc="Debuted on Impact! on January 14, 2010 and asked for their release after "
                      "Destination X on July 10, 2011."),
            dict(era="NJPW &middot; ROH &middot; 2013&ndash;2018",
                 name="Bullet Club",
                 members="The Young Bucks, Kenny Omega, Cody Rhodes, Hangman Page, Marty Scurll and others",
                 desc="Joined for their NJPW debut in October 2013. Seven IWGP Junior tag reigns came in "
                      "Bullet Club colors."),
            dict(era="2016&ndash;present",
                 name="The Elite",
                 members="Matt and Nick Jackson, Kenny Omega; at times Cody Rhodes, Hangman Page, Adam "
                         "Cole, Kazuchika Okada",
                 desc="Formed inside Bullet Club in 2016 and split off in 2018. Its core founded AEW. The "
                      "Bucks wrote Omega out in 2024 and took him back at Full Gear 2025."),
            dict(era="AEW &middot; 2025",
                 name="Death Riders",
                 members="Jon Moxley and others, with the Bucks",
                 desc="The Bucks joined after helping Moxley keep the world title at Dynasty on April 6, "
                      "2025."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One team, renamed a few times.",
        cards=[
            dict(mono="YB", era="2005&ndash;present", name="Matt Jackson",
                 desc="Named the Young Bucks in February 2005. Another promoter added the Jackson "
                      "surname later."),
            dict(mono="MB", era="TNA &middot; 2010&ndash;2011", name="Max Buck",
                 desc="Half of Generation Me on Impact!."),
            dict(mono="EV", era="AEW &middot; 2024&ndash;2025", name="Matthew Jackson, EVP",
                 desc="The heel executive vice president. The run ended with the All In loss on "
                      "July 12, 2025."),
            dict(mono="MJ", era="AEW &middot; 2025&ndash;present", name="The Elite again",
                 desc="Back with Kenny Omega from Full Gear 2025, then the 2026 title run."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A backyard ring, a lot of superkicks, and a company of their own.",
        rows=[
            dict(year="2004", title="Debut",
                 desc="First match August 8 with Nick. Opens High Risk Wrestling in October."),
            dict(year="2007", title="PWG",
                 desc="Debuts June 10 against Arrogance."),
            dict(year="2008", title="First PWG title",
                 desc="Tag champions from August 31 for 616 days. Works on SmackDown as an "
                      "enhancement wrestler."),
            dict(year="2010", title="Generation Me",
                 desc="TNA debut January 14 as Max and Jeremy Buck."),
            dict(year="2011", title="Out of TNA",
                 desc="Leave after Destination X on July 10; win the DDT4 a second time."),
            dict(year="2013", title="New Japan",
                 desc="Join Bullet Club; win the Super Jr. Tag Tournament and the IWGP Junior tag "
                      "titles in November."),
            dict(year="2014", title="ROH champions",
                 desc="First ROH World Tag Team title, March 8, from reDRagon. Observer Tag Team of "
                      "the Year for the first of five straight years."),
            dict(year="2016", title="The Elite",
                 desc="Form The Elite with Kenny Omega; NEVER six-man titles with him."),
            dict(year="2018", title="All In",
                 desc="IWGP Tag Team champions June 9; win the All In main event September 1."),
            dict(year="2019", title="AEW",
                 desc="AEW announced January 1; sign as EVPs January 2; AAA tag titles March 16."),
            dict(year="2020", title="First AEW reign",
                 desc="Revolution loss to Omega and Page is Match of the Year; beat FTR at Full Gear "
                      "November 7."),
            dict(year="2022", title="Trios champions",
                 desc="Second AEW tag reign June 15; inaugural Trios champions with Omega September 4."),
            dict(year="2024", title="The EVPs",
                 desc="Heel turn; lose to Sting and Darby Allin March 3; win the tag titles at Dynasty "
                      "April 21; lose them October 30."),
            dict(year="2025", title="Lost titles, found Omega",
                 desc="IWGP tag titles January 5; lose the EVP titles at All In July 12; reunite with "
                      "Omega at Full Gear November 22."),
            dict(year="2026", title="Four-time champions",
                 desc="Lose to FTR at Revolution and to Copeland and Cage at All In: London; win the "
                      "titles at All Out September 26; retain at WrestleDream and Full Gear."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams that measured them.",
        cards=[
            dict(name="FTR",
                 desc="Bucks won at Full Gear 2020 and Dynasty 2024. FTR won at All In 2023 and "
                      "Revolution 2026. The Bucks won the All Out 2026 ladder match that FTR was in."),
            dict(name="Lucha Brothers",
                 desc="Took the AAA titles from them in 2019. Lost the AEW titles to them in a steel cage "
                      "at All Out on September 5, 2021."),
            dict(name="Kenny Omega",
                 desc="Partner, then the Revolution 2020 opponent, then written out of The Elite in "
                      "2024, then back at Full Gear 2025."),
            dict(name="Adam Copeland",
                 desc="He and Christian Cage beat the Bucks at All In: London. The Bucks took the titles "
                      "from them at All Out four weeks later."),
            dict(name="Swerve Strickland",
                 desc="His team ended the second AEW reign in 2022. He and Will Ospreay ended the EVP "
                      "run at All In 2025."),
            dict(name="Roppongi Vice",
                 desc="Traded the IWGP Junior tag titles with them in 2015 and 2017."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Business &amp; Media",
        lead="They built an audience on their own before AEW gave them a company.",
        rows=[
            dict(when="2004", title="High Risk Wrestling", kind="Promotion",
                 desc="Matt's own promotion, opened in October 2004 and closed in 2009."),
            dict(when="2016", title="Being The Elite", kind="YouTube",
                 desc="The weekly series with Kenny Omega. AEW was announced on it."),
            dict(when="2018", title="All In", kind="Event",
                 desc="Promoted with Cody; sold out in 30 minutes."),
            dict(when="2019", title="AEW executive vice president", kind="Role",
                 desc="Signed January 2, 2019 with Nick and Cody."),
            dict(when="2020", title="Killing the Business", kind="Book",
                 desc="The Bucks' autobiography, released November 17, 2020. Observer Best Pro "
                      "Wrestling Book."),
            dict(when="2024", title="Wrestling Observer Hall of Fame", kind="Award",
                 desc="Inducted with Nick."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("4", "AEW tag reigns, the record"),
            ("7", "IWGP Junior tag reigns"),
            ("9", "Observer Tag Teams of the Year"),
        ],
        rows=[
            dict(name="First four-time AEW World Tag Team Champions",
                 sub="The fourth reign began at All Out on September 26, 2026."),
            dict(name="Junior, heavyweight and six-man titles in New Japan",
                 sub="Wikipedia calls them the only team to hold the IWGP Junior tag, IWGP tag and "
                     "NEVER six-man titles."),
            dict(name="Observer Tag Team of the Decade",
                 sub="For the 2010s, plus nine Tag Team of the Year awards from 2014 to 2025."),
            dict(name="Match of the Year 2020",
                 sub="From PWI and the Observer for the Revolution loss to Omega and Page."),
            dict(name="Three DDT4 wins",
                 sub="2009, 2011 and 2013, the only team to win PWG's tag tournament three times."),
            dict(name="Inaugural AEW World Trios Champions",
                 sub="With Kenny Omega at All Out, September 4, 2022."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Award counts "
                  "come from the Wikipedia accomplishments list."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="The Young Bucks", href="https://en.wikipedia.org/wiki/The_Young_Bucks"),
        dict(k="Wrestling Inc.", v="All Out 2026 ladder win", href="https://wrestlinginc.com/2269980/aew-all-out-2026-young-bucks-ladder-match-four-time-tag-team-champions/"),
        dict(k="Wrestling Inc.", v="WrestleDream 2026 defense", href="https://www.wrestlinginc.com/2289663/aew-wrestledream-2026-young-bucks-world-tag-titles-don-callis-family/"),
        dict(k="Wrestling Inc.", v="Davis and Doyle eliminator", href="https://www.wrestlinginc.com/2293740/davis-doyle-dominate-aew-world-tag-champions-earn-title-match/"),
        dict(k="SmackDown Hotel", v="Full Gear 2026 results", href="https://www.thesmackdownhotel.com/events-results/ppv-special/aew-full-gear-2026"),
        dict(k="Wrazzlin", v="Matt Jackson 2026 match timeline", href="https://d1ppoy4pjmghru.cloudfront.net/wrestlers/aew/675/matt-jackson"),
        dict(k="Post Wrestling", v="IWGP tag titles at Wrestle Dynasty", href="https://www.postwrestling.com/2025/01/05/the-young-bucks-win-vacant-iwgp-tag-team-titles-at-wrestle-dynasty/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/matt-jackson.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="When was Matt Jackson born?",
            a="March 13, 1985, in Montebello, California. He is four years older than Nick.",
            q_ld="When was Matt Jackson of the Young Bucks born?",
            a_ld="Matt Jackson, born Matthew Massie, was born on March 13, 1985 in Montebello, "
                 "California. He is the older brother of Nick Jackson."),
        dict(
            q="How many times have the Young Bucks won the AEW World Tag Team Championship?",
            a="Four, the most by any team. They won in November 2020, June 2022, April 2024 and at All "
              "Out on September 26, 2026.",
            q_ld="How many times have the Young Bucks held the AEW World Tag Team Championship?",
            a_ld="Matt Jackson and Nick Jackson have won the AEW World Tag Team Championship four times, "
                 "a record. The fourth reign began at AEW All Out on September 26, 2026, when they won "
                 "a three-team ladder match over Adam Copeland and Christian Cage and FTR."),
        dict(
            q="Are the Young Bucks the AEW tag champions now?",
            a="Yes, as of November 16, 2026. They won the titles at All Out on September 26, retained "
              "against Kevin Knight and Kyle Fletcher at WrestleDream, and retained against Mark Davis "
              "and Jake Doyle at Full Gear on November 14.",
            q_ld="Are Matt and Nick Jackson the current AEW World Tag Team Champions?",
            a_ld="As of November 16, 2026, Matt Jackson and Nick Jackson held the AEW World Tag Team "
                 "Championship. They won it at All Out on September 26, 2026 and retained it at "
                 "WrestleDream and at Full Gear on November 14, 2026."),
        dict(
            q="Did Matt Jackson help found AEW?",
            a="Yes. AEW was announced on Being The Elite on January 1, 2019. On January 2, Matt, Nick "
              "and Cody signed five-year contracts as executive vice presidents, with Tony Khan as "
              "president.",
            q_ld="Is Matt Jackson a founder of AEW?",
            a_ld="Yes. Matt Jackson, Nick Jackson and Cody Rhodes signed with All Elite Wrestling as "
                 "executive vice presidents on January 2, 2019, the day after the company was announced "
                 "on the Being The Elite YouTube series."),
        dict(
            q="How many IWGP tag titles did the Young Bucks win?",
            a="Seven IWGP Junior Heavyweight Tag Team reigns from 2013 to 2018, and two IWGP Tag Team "
              "reigns: June 9, 2018 at Dominion and January 5, 2025 at Wrestle Dynasty.",
            q_ld="How many IWGP tag team championships have the Young Bucks won?",
            a_ld="The Young Bucks won the IWGP Junior Heavyweight Tag Team Championship seven times "
                 "between 2013 and 2018 and the IWGP Tag Team Championship twice, in 2018 and 2025."),
        dict(
            q="What is the Young Bucks vs FTR rivalry?",
            a="The Bucks beat FTR for the AEW titles at Full Gear 2020 and in the Dynasty 2024 ladder "
              "match. FTR beat them at All In 2023 and Revolution 2026. The Bucks won the All Out 2026 "
              "ladder match that FTR was also in.",
            q_ld="What happened in the Young Bucks and FTR rivalry?",
            a_ld="The Young Bucks won the AEW World Tag Team Championship from FTR at Full Gear on "
                 "November 7, 2020 and in a ladder match at Dynasty on April 21, 2024. FTR beat the "
                 "Bucks at All In on August 27, 2023 and at Revolution on March 15, 2026."),
        dict(
            q="What were the Young Bucks' EVP characters?",
            a="In January 2024 they returned as heel on-screen executive vice presidents and wrote "
              "Kenny Omega out of The Elite. They lost the EVP titles by stipulation when Swerve "
              "Strickland and Will Ospreay beat them at All In on July 12, 2025.",
            q_ld="What was the Young Bucks' executive vice president storyline?",
            a_ld="From January 2024 the Young Bucks played heel executive vice presidents on AEW "
                 "television. The storyline ended at AEW All In on July 12, 2025, when Swerve "
                 "Strickland and Will Ospreay beat them and the stipulation stripped their EVP titles."),
        dict(
            q="Has Matt Jackson had singles matches?",
            a="None was confirmed in the sources opened for this page. His record here is all tag, trios "
              "and multi-man matches with Nick.",
            q_ld="Does Matt Jackson wrestle singles matches?",
            a_ld="Matt Jackson wrestles almost entirely as part of the Young Bucks tag team with his "
                 "brother Nick. No Matt Jackson singles match on AEW or NJPW television was confirmed "
                 "in the sources used for this Wrestle Lore profile."),
        dict(
            q="What was Matt Jackson's name in TNA?",
            a="Max Buck. He and Nick were Generation Me from January 2010 to July 2011.",
            q_ld="What was Matt Jackson called in TNA?",
            a_ld="Matt Jackson wrestled in TNA as Max Buck, with his brother Nick as Jeremy Buck. The "
                 "team was called Generation Me and debuted on January 14, 2010."),
        dict(
            q="Are the Young Bucks in the Hall of Fame?",
            a="Yes. They went into the Wrestling Observer Hall of Fame in 2024.",
            q_ld="Are the Young Bucks in the Wrestling Observer Hall of Fame?",
            a_ld="Yes. Matt Jackson and Nick Jackson were inducted into the Wrestling Observer "
                 "Newsletter Hall of Fame as the Young Bucks in 2024."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Matthew Massie"),
        dict(label="Born", value="March 13, 1985", sub="Montebello, California &middot; age 41"),
        dict(label="Billed from", value="Rancho Cucamonga, California"),
        dict(label="Trained at", value="Rudos Dojo", sub="Revolution Pro"),
        dict(label="Debut", value="August 8, 2004"),
        dict(label="Tag partner", value="Nick Jackson", sub="his younger brother"),
        dict(label="Title now", value="AEW World Tag Team", sub="4th reign, since Sep 26, 2026"),
        dict(label="AEW role", value="Co-founder &middot; EVP", sub="signed January 2, 2019"),
        dict(label="Hall of Fame", value="Wrestling Observer, 2024"),
        dict(label="Also known as", value="Max Buck &middot; Matthew Jackson"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1985-03-13",
    bornplace="Montebello, California, United States",
    nationality="United States",
    ld=dict(
        alternateName=["Matthew Massie", "Max Buck", "Matthew Jackson", "The Young Bucks"],
        award=["AEW World Tag Team Championship (4 reigns, with Nick Jackson)",
               "AEW World Trios Championship (2 reigns, with Nick Jackson and Kenny Omega)",
               "IWGP Junior Heavyweight Tag Team Championship (7 reigns)",
               "IWGP Tag Team Championship (2 reigns)",
               "NEVER Openweight 6-Man Tag Team Championship (3 reigns)",
               "ROH World Tag Team Championship (3 reigns)",
               "ROH World Six-Man Tag Team Championship (3 reigns)",
               "PWG World Tag Team Championship (4 reigns)",
               "AAA World Tag Team Championship (1 reign)",
               "Wrestling Observer Tag Team of the Decade (2010s)",
               "Wrestling Observer Hall of Fame (2024)"],
        knowsAbout=["Professional wrestling", "Tag team wrestling", "All Elite Wrestling",
                    "New Japan Pro-Wrestling", "Ring of Honor"],
        description="Matt Jackson is an American professional wrestler and one half of the Young "
                    "Bucks with his brother Nick Jackson. A co-founder and executive vice president "
                    "of All Elite Wrestling, he has won the AEW World Tag Team Championship a record "
                    "four times and the IWGP Junior Heavyweight Tag Team Championship seven times.",
        sameAs=["https://en.wikipedia.org/wiki/The_Young_Bucks"],
    ),
)
