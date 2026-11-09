# -*- coding: utf-8 -*-
"""Cesaro / Claudio Castagnoli - dossier data.

Compiled November 9, 2026, FROM data/cesaro.md (every claim is sourced there).
New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: as of 2026-11-09 he is an active AEW wrestler
in the Death Riders (babyface since a Dynamite on October 21, year implied by
Wikipedia), also under a CMLL dual contract since March 18, 2026. He brawled
with The Cut on the October 28, 2026 Fright Night Dynamite (Bleacher Report).
The most recent documented MATCH found is a loss to Shingo Takagi at NJPW
Destruction in Kobe on September 27, 2026 (single source, flagged).

Naming: the page is titled "Cesaro" (slug cesaro), the name most fans search,
and the real name / current ring name Claudio Castagnoli is carried in the
realname field, the overview, the personas and the JSON-LD alternateName.

Sections and deliberate omissions:
  * No Signature section: no sourced star ratings were gathered.
  * No walk-out theme band: no entrance theme title and composer were
    confirmed in an opened source.
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total. record.total is the honest row count.
  * Slot 10 is "feats": awards and records that do not fit the title list.
  * CMLL, wXw, CHIKARA, CZW, PWG, JCW and the 2011 NOAH/wXw match are filed
    under "IND" (independents and international), because the generator has
    no CMLL chip. NJPW has its own chip.
  * Rows whose date or opponent could not be sourced were left out (his
    2012 SmackDown debut opponent, the 2024 CMLL debut opponents, Full Gear
    2022, All Out 2024, Double or Nothing 2023, the 2010 CHIKARA tag win).
  * World-title count "3" = ROH World x2 + CMLL World Heavyweight x1 (SI calls
    the CMLL title his "third career major world championship"). The PWG
    World title is listed but not counted. The rule is printed on the page.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- Europe and the U.S. independents (2000-2011)
    dict(result="L", date="2000-12-24", promo="IND", landmark=True,
         event="wXw, Essen", opponent="SigMasta Rappo",
         stip="Singles. Pro debut, wrestling as Double C", title=""),
    dict(result="L", date="2005-08-06", promo="IND",
         event="PWG", opponent="Joey Ryan",
         stip="Singles. PWG debut", title=""),
    dict(result="W", date="2005-09-10", promo="IND", type="tag",
         event="CZW", opponent="Necro Butcher & Toby Klein",
         stip="Tag, with Chris Hero", title="CZW World Tag Team Championship"),
    dict(result="L", date="2005-12-17", promo="ROH",
         event="ROH", opponent="Nigel McGuinness",
         stip="Singles challenge", title="ROH Pure Championship"),
    dict(result="L", date="2006-07-15", promo="ROH", type="tag",
         event="Death Before Dishonor 4", opponent="Team ROH",
         stip="Cage of Death, for Team CZW with Hero, Necro Butcher, Nate Webb and Eddie Kingston",
         title=""),
    dict(result="W", date="2006-09-16", promo="ROH", type="tag", landmark=True,
         event="Glory By Honor V Night 2", opponent="Austin Aries & Roderick Strong",
         stip="Tag, with Chris Hero. First ROH title", title="ROH World Tag Team Championship"),
    dict(result="W", date="2006-10-14", promo="IND", type="tag",
         event="CZW Last Team Standing", opponent="The tournament field",
         stip="One-night tag tournament, with Chris Hero", title="CZW World Tag Team Championship"),
    dict(result="L", date="2006-11-11", promo="IND", type="tag",
         event="CZW", opponent="Sabian & Robbie Mireno",
         stip="Tag, with Chris Hero. BLKOUT interfered", title="CZW World Tag Team Championship"),
    dict(result="L", date="2006-11-17", promo="IND", type="tag",
         event="CHIKARA", opponent="Gran Akuma & Icarus",
         stip="Tag, with Chris Hero. Lost the inaugural Campeonatos de Parejas",
         title="CHIKARA Campeonatos de Parejas"),
    dict(result="L", date="2006-11-25", promo="ROH", type="tag",
         event="Dethroned", opponent="Christopher Daniels & Matt Sydal",
         stip="Tag, with Chris Hero", title="ROH World Tag Team Championship"),
    dict(result="W", date="2007-07-28", promo="ROH", type="tag",
         event="ROH", opponent="The Race to the Top field",
         stip="Race to the Top tournament winner", title="Race to the Top"),
    dict(result="L", date="2007-08-10", promo="ROH", landmark=True,
         event="ROH", opponent="Takeshi Morishima",
         stip="Singles. First ROH world title shot", title="ROH World Championship"),
    dict(result="W", date="2007-12-09", promo="IND",
         event="CHIKARA", opponent="Chris Hero",
         stip="Singles. Ended their CHIKARA feud", title=""),
    dict(result="W", date="2008-06-28", promo="ROH",
         event="ROH", opponent="Bryan Danielson",
         stip="Singles. Pinned Danielson", title=""),
    dict(result="L", date="2008-07-26", promo="ROH",
         event="ROH", opponent="Nigel McGuinness",
         stip="Singles challenge", title="ROH World Championship"),
    dict(result="L", date="2008-08-02", promo="ROH",
         event="ROH", opponent="Nigel McGuinness",
         stip="Singles rematch", title="ROH World Championship"),
    dict(result="W", date="2008-09-07", promo="IND",
         event="CHIKARA", opponent="Brodie Lee",
         stip="First steel cage match in CHIKARA history", title=""),
    dict(result="W", date="2010-04-03", promo="ROH", type="tag", landmark=True,
         event="The Big Bang!", opponent="The Briscoe Brothers",
         stip="Tag, with Chris Hero. Start of the 363-day reign", title="ROH World Tag Team Championship"),
    dict(result="W", date="2010-06-19", promo="ROH", type="tag",
         event="ROH", opponent="The Briscoe Brothers",
         stip="No Disqualification, with Chris Hero", title="ROH World Tag Team Championship"),
    dict(result="W", date="2010-08-15", promo="IND", type="tag",
         event="JCW Bloodymania IV", opponent="The Thomaselli Brothers, The Briscoe Brothers & Ring Rydas",
         stip="Four-way tag, with Chris Hero", title="JCW Tag Team Championship"),
    dict(result="W", date="2010-08-28", promo="ROH", type="tag",
         event="Tag Wars 2010", opponent="The Tag Wars field",
         stip="Ultimate Endurance, with Chris Hero. Retained", title="ROH World Tag Team Championship"),
    dict(result="W", date="2010-10-09", promo="IND", landmark=True,
         event="PWG The Curse of Guerrilla Island", opponent="Brandon Gatson, Chris Hero & Joey Ryan",
         stip="Four-way", title="PWG World Championship"),
    dict(result="L", date="2010-12-12", promo="IND", type="tag",
         event="CHIKARA", opponent="Jigsaw & Mike Quackenbush",
         stip="Tag, with Ares", title="CHIKARA Campeonatos de Parejas"),
    dict(result="W", date="2011-01-29", promo="IND",
         event="PWG", opponent="El Generico",
         stip="Singles", title="PWG World Championship"),
    dict(result="W", date="2011-03-13", promo="IND",
         event="CHIKARA", opponent="Eddie Kingston",
         stip="Grudge match", title=""),
    dict(result="L", date="2011-04-01", promo="ROH", type="tag", landmark=True,
         event="Honor Takes Center Stage", opponent="Charlie Haas & Shelton Benjamin",
         stip="Tag, with Chris Hero. Ended the 363-day reign", title="ROH World Tag Team Championship"),
    dict(result="L", date="2011-05-15", promo="IND",
         event="NOAH and wXw, Germany", opponent="Takashi Sugiura",
         stip="Singles. Lost to the Olympic Slam", title="GHC Heavyweight Championship"),
    dict(result="W", date="2011-05-27", promo="IND",
         event="PWG", opponent="Chris Hero",
         stip="Singles", title="PWG World Championship"),
    dict(result="W", date="2011-05-28", promo="IND",
         event="PWG", opponent="Low Ki",
         stip="Singles", title="PWG World Championship"),
    dict(result="L", date="2011-07-23", promo="IND",
         event="PWG", opponent="Kevin Steen",
         stip="Singles. Ended a 287-day reign", title="PWG World Championship"),
    dict(result="L", date="2011-08-27", promo="IND",
         event="CHIKARA 12 Large: Summit", opponent="Icarus",
         stip="Singles. Eliminated from the tournament", title=""),
    # ---- WWE (2011-2022)
    dict(result="W", date="2012-08-19", promo="WWE", landmark=True,
         event="SummerSlam", opponent="Santino Marella",
         stip="Singles. First WWE title", title="WWE United States Championship"),
    dict(result="L", date="2012-08-23", promo="WWE", type="tag",
         event="NXT (untelevised)", opponent="CM Punk & Seth Rollins",
         stip="Tag, with Kassius Ohno (Chris Hero)", title=""),
    dict(result="L", date="2013-04-15", promo="WWE",
         event="Raw", opponent="Kofi Kingston",
         stip="Singles. Ended a 239-day reign", title="WWE United States Championship"),
    dict(result="L", date="2014-02-23", promo="WWE", type="tag",
         event="Elimination Chamber", opponent="The Elimination Chamber field",
         stip="Elimination Chamber", title="WWE World Heavyweight Championship"),
    dict(result="W", date="2014-02-27", promo="WWE", landmark=True,
         event="NXT Arrival", opponent="Sami Zayn",
         stip="Singles", title=""),
    dict(result="W", date="2014-04-06", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XXX", opponent="The battle royal field",
         stip="Andre the Giant Memorial Battle Royal. Eliminated Big Show last",
         title="Andre the Giant Memorial Trophy"),
    dict(result="W", date="2015-02-22", promo="WWE", type="tag", landmark=True,
         event="Fastlane", opponent="The Usos",
         stip="Tag, with Tyson Kidd", title="WWE Tag Team Championship"),
    dict(result="W", date="2015-03-29", promo="WWE", type="tag",
         event="WrestleMania 31 pre-show", opponent="Three challenging teams",
         stip="Fatal four-way tag, with Tyson Kidd. Retained", title="WWE Tag Team Championship"),
    dict(result="L", date="2015-04-26", promo="WWE", type="tag",
         event="Extreme Rules", opponent="The New Day",
         stip="Tag, with Tyson Kidd", title="WWE Tag Team Championship"),
    dict(result="W", date="2016-12-18", promo="WWE", type="tag", landmark=True,
         event="Roadblock: End of the Line", opponent="The New Day",
         stip="Tag, with Sheamus. Ended New Day's 483-day reign", title="WWE Raw Tag Team Championship"),
    dict(result="L", date="2017-04-02", promo="WWE", type="tag",
         event="WrestleMania 33", opponent="The Hardy Boyz, Enzo & Cass, Gallows & Anderson",
         stip="Four-way ladder match, with Sheamus. The Hardys won", title="WWE Raw Tag Team Championship"),
    dict(result="W", date="2017-06-04", promo="WWE", type="tag",
         event="Extreme Rules", opponent="The Hardy Boyz",
         stip="Steel cage, with Sheamus", title="WWE Raw Tag Team Championship"),
    dict(result="W", date="2017-07-09", promo="WWE", type="tag",
         event="Great Balls of Fire", opponent="The Hardy Boyz",
         stip="30-minute Iron Man match, with Sheamus. Retained", title="WWE Raw Tag Team Championship"),
    dict(result="W", date="2017-11-06", promo="WWE", type="tag",
         event="Raw, Manchester", opponent="Dean Ambrose & Seth Rollins",
         stip="Tag, with Sheamus. Third reign as a team", title="WWE Raw Tag Team Championship"),
    dict(result="L", date="2017-12-25", promo="WWE", type="tag",
         event="Raw", opponent="Seth Rollins & Jason Jordan",
         stip="Tag, with Sheamus", title="WWE Raw Tag Team Championship"),
    dict(result="W", date="2018-01-28", promo="WWE", type="tag",
         event="Royal Rumble", opponent="Seth Rollins & Jason Jordan",
         stip="Tag, with Sheamus. Fourth reign as a team", title="WWE Raw Tag Team Championship"),
    dict(result="L", date="2018-04-08", promo="WWE", type="tag",
         event="WrestleMania 34", opponent="Braun Strowman & Nicholas",
         stip="Tag, with Sheamus. Strowman picked a 10-year-old fan as his partner",
         title="WWE Raw Tag Team Championship"),
    dict(result="W", date="2018-10-16", promo="WWE", type="tag", landmark=True,
         event="SmackDown 1000", opponent="The New Day",
         stip="Tag, with Sheamus. Big Show helped", title="WWE SmackDown Tag Team Championship"),
    dict(result="L", date="2019-01-27", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The Miz & Shane McMahon",
         stip="Tag, with Sheamus", title="WWE SmackDown Tag Team Championship"),
    dict(result="L", date="2019-04-07", promo="WWE", type="tag",
         event="WrestleMania 35", opponent="The Usos and two other teams",
         stip="Fatal four-way tag, with Sheamus. The Usos retained", title="WWE SmackDown Tag Team Championship"),
    dict(result="W", date="2020-04-04", promo="WWE",
         event="WrestleMania 36 kickoff", opponent="Drew Gulak",
         stip="Singles", title=""),
    dict(result="W", date="2020-07-19", promo="WWE", type="tag",
         event="The Horror Show at Extreme Rules", opponent="The New Day",
         stip="Tables match, with Shinsuke Nakamura", title="WWE SmackDown Tag Team Championship"),
    dict(result="L", date="2020-10-09", promo="WWE", type="tag",
         event="SmackDown", opponent="Kofi Kingston & Xavier Woods",
         stip="Tag, with Shinsuke Nakamura", title="WWE SmackDown Tag Team Championship"),
    dict(result="W", date="2021-04-10", promo="WWE", landmark=True,
         event="WrestleMania 37 Night 1", opponent="Seth Rollins",
         stip="Singles", title=""),
    dict(result="L", date="2021-05-16", promo="WWE", landmark=True,
         event="WrestleMania Backlash", opponent="Roman Reigns",
         stip="Singles challenge", title="WWE Universal Championship"),
    dict(result="L", date="2021-06-20", promo="WWE",
         event="Hell in a Cell", opponent="Seth Rollins",
         stip="Singles", title=""),
    dict(result="L", date="2021-07-09", promo="WWE",
         event="SmackDown", opponent="Seth Rollins",
         stip="Singles", title=""),
    dict(result="L", date="2022-02-11", promo="WWE", landmark=True,
         event="SmackDown", opponent="Baron Corbin",
         stip="Singles. Last televised WWE match; contract expired February 24", title=""),
    # ---- AEW, ROH, NJPW and CMLL (2022-present)
    dict(result="W", date="2022-06-26", promo="AEW", landmark=True,
         event="Forbidden Door", opponent="Zack Sabre Jr.",
         stip="Singles. AEW debut, replacing the injured Bryan Danielson", title=""),
    dict(result="W", date="2022-07-23", promo="ROH", landmark=True,
         event="Death Before Dishonor", opponent="Jonathan Gresham",
         stip="Singles. First world title", title="ROH World Championship"),
    dict(result="W", date="2022-08-05", promo="ROH",
         event="Battle of the Belts III", opponent="Konosuke Takeshita",
         stip="Singles", title="ROH World Championship"),
    dict(result="L", date="2022-09-04", promo="AEW", type="tag",
         event="All Out", opponent="The Casino Ladder field",
         stip="Casino Ladder Match", title=""),
    dict(result="L", date="2022-09-21", promo="ROH", landmark=True,
         event="Grand Slam", opponent="Chris Jericho",
         stip="Singles. Ended a 60-day reign", title="ROH World Championship"),
    dict(result="W", date="2022-12-10", promo="ROH", landmark=True,
         event="Final Battle", opponent="Chris Jericho",
         stip="Singles. Second reign", title="ROH World Championship"),
    dict(result="W", date="2023-03-31", promo="ROH",
         event="Supercard of Honor", opponent="Eddie Kingston",
         stip="Singles", title="ROH World Championship"),
    dict(result="L", date="2023-06-04", promo="NJPW", type="tag",
         event="Dominion 6.4, Osaka-jo Hall", opponent="Kazuchika Okada, Hiroshi Tanahashi & Tomohiro Ishii",
         stip="Six-man, with Jon Moxley and Shota Umino", title="NEVER Openweight 6-Man Tag Team Championship"),
    dict(result="L", date="2023-07-19", promo="AEW", type="tag",
         event="Blood and Guts", opponent="The Elite",
         stip="Blood and Guts, for the Blackpool Combat Club", title=""),
    dict(result="L", date="2023-09-20", promo="ROH", landmark=True,
         event="Grand Slam", opponent="Eddie Kingston",
         stip="Title vs. title. Ended in a handshake and a babyface turn", title="ROH World Championship"),
    dict(result="L", date="2024-04-27", promo="AEW", landmark=True,
         event="Collision", opponent="Swerve Strickland",
         stip="Singles challenge", title="AEW World Championship"),
    dict(result="D", date="2024-08-21", promo="AEW",
         event="Dynamite", opponent="Kazuchika Okada",
         stip="20-minute time-limit draw", title="AEW Continental Championship"),
    dict(result="W", date="2024-08-25", promo="AEW", type="tag", landmark=True,
         event="All In, London", opponent="Three trios teams",
         stip="Four-way London Ladder match, with Pac and Wheeler Yuta", title="AEW World Trios Championship"),
    dict(result="W", date="2024-09-28", promo="AEW", type="tag",
         event="Grand Slam (Collision)", opponent="Komander & Private Party",
         stip="Trios, with Pac and Wheeler Yuta", title="AEW World Trios Championship"),
    dict(result="L", date="2025-01-05", promo="NJPW",
         event="Wrestle Dynasty", opponent="Shota Umino",
         stip="Singles", title=""),
    dict(result="W", date="2025-04-06", promo="AEW", type="tag",
         event="Dynasty", opponent="Rated FTR",
         stip="Trios, with Pac and Wheeler Yuta", title="AEW World Trios Championship"),
    dict(result="L", date="2025-04-16", promo="AEW", type="tag", landmark=True,
         event="Dynamite: Spring BreakThru", opponent="Powerhouse Hobbs, Samoa Joe & Katsuyori Shibata",
         stip="Trios. Ended a 234-day reign", title="AEW World Trios Championship"),
    dict(result="L", date="2025-04-17", promo="AEW",
         event="Collision: Spring BreakThru", opponent="Adam Cole",
         stip="Singles challenge", title="AEW TNT Championship"),
    dict(result="L", date="2025-07-12", promo="AEW", type="tag",
         event="All In", opponent="The Opps",
         stip="Trios rematch", title="AEW World Trios Championship"),
    dict(result="L", date="2025-11-12", promo="AEW", type="tag",
         event="Blood and Guts", opponent="Darby Allin, Roderick Strong & The Conglomeration",
         stip="Blood and Guts, for the Death Riders", title=""),
    dict(result="W", date="2025-11-28", promo="IND", landmark=True,
         event="CMLL Viernes Espectacular, Arena Mexico", opponent="Gran Guerrero",
         stip="Singles. Third world title", title="CMLL World Heavyweight Championship"),
    dict(result="W", date="2025-12-19", promo="IND",
         event="CMLL", opponent="Ultimo Guerrero",
         stip="Singles. First defense", title="CMLL World Heavyweight Championship"),
    dict(result="L", date="2026-03-20", promo="IND", landmark=True,
         event="CMLL Homenaje a Dos Leyendas", opponent="Hechicero",
         stip="Singles. Ended a 112-day reign", title="CMLL World Heavyweight Championship"),
    dict(result="L", date="2026-05-27", promo="AEW",
         event="Dynamite", opponent="Brody King",
         stip="Owen Hart Cup quarterfinal", title=""),
    dict(result="W", date="2026-08-08", promo="AEW",
         event="Collision", opponent="Ace Austin",
         stip="Continental Challenge Cup (result per headline)", title=""),
    dict(result="L", date="2026-08-26", promo="AEW",
         event="Dynamite", opponent="Jon Moxley",
         stip="Continental Challenge Cup semifinal against his Death Riders leader", title=""),
    dict(result="L", date="2026-09-18", promo="IND",
         event="CMLL 93rd Anniversary Show", opponent="Hechicero & Zack Sabre Jr.",
         stip="Three-way", title="CMLL World Heavyweight Championship"),
    dict(result="L", date="2026-09-27", promo="NJPW",
         event="Destruction in Kobe", opponent="Shingo Takagi",
         stip="Singles. Most recent documented match", title=""),
]

DATA = dict(
    slug="cesaro",
    name="Cesaro",
    realname="Claudio Castagnoli",
    epithet="The King of Swing",
    hook="Record, Titles & Tag History",
    art="cesaro",

    meta_desc=("Cesaro, now Claudio Castagnoli: Swiss powerhouse, Kings of Wrestling with Chris "
               "Hero, US Champion, seven WWE tag titles, the WrestleMania 37 win over Seth "
               "Rollins, two ROH World titles and the Death Riders in AEW. Sourced record."),
    og_desc=("From Lucerne to the Death Riders: Kings of Wrestling, the first Andre the Giant "
             "battle royal, seven WWE tag titles, two ROH World titles and a CMLL world title."),
    tw_desc="Cesaro / Claudio Castagnoli: 7 WWE tag titles, 2 ROH World titles, 1 CMLL world title. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2000",
    height_imp="6&#8242;5&#8243;",
    weight_lb="232",
    world_titles="3",
    vitals_tagline="The King of Swing",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="WWE", title="WWE Alumni Profile", sub="WWE.com, as Cesaro", tag="Visit",
             href="https://www.wwe.com/superstars/cesaro"),
        dict(ic="ROH", title="Ring of Honor", sub="Roster profile", tag="Visit",
             href="https://ringofhonor.com/active-roster/claudio-castagnoli"),
        dict(ic="2K", title="WWE 2K", sub="Playable as Cesaro, WWE '13 to 2K22", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Lucerne, Switzerland &middot; Kings of Wrestling &middot; 7&times; WWE tag champion &middot; 2&times; ROH World Champion",
    hero_tag="Lucerne, Switzerland &middot; <em>wXw debut 2000, CHIKARA, ROH, PWG, WWE "
             "2011&ndash;2022 as Cesaro, AEW and ROH 2022&ndash;present as Claudio Castagnoli</em>",
    now_label="NOW",
    now_bold="AEW, the Death Riders",
    now_tail=(" &middot; with Jon Moxley and Wheeler Yuta, babyfaces since October 2026 and "
              "feuding with The Cut; also under a CMLL contract since March 2026"),
    hstats=[
        dict(value="7",   x=True,  label="WWE Tag Titles"),
        dict(value="2",   x=True,  label="ROH World Titles"),
        dict(value="363", x=False, label="Day ROH Tag Reign"),
        dict(value="1",   x=True,  label="CMLL World Title"),
    ],
    ghost_link="From a Lucerne green card to the WrestleMania 37 win",
    vlabel="Est. 2000 &middot; Lucerne, Switzerland",
    mono="CC",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Claudio Castagnoli</b> was born in Lucerne, Switzerland, on December 27, 1980, and "
        "debuted on December 24, 2000 for wXw in Essen, Germany, as Double C. He speaks Swiss "
        "German, English, French, German and Italian. He moved to the United States in 2004 "
        "after winning the green card lottery. WWE fans know him as Cesaro, the name he used "
        "from 2012 to 2022. Since 2022 he has wrestled under his own name again.",

        "His American reputation was built in tag teams. On February 20, 2005, Chris Hero turned "
        "on Mike Quackenbush in the CHIKARA Tag World Grand Prix final and joined Castagnoli, "
        "forming the Kings of Wrestling. They won the CZW tag titles, the first CHIKARA "
        "Campeonatos de Parejas, and the ROH World Tag Team Championship in 2006. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">363</span>'
        '<span class="pull-cap">days as ROH tag champions with Chris Hero, April 3, 2010 to April 1, 2011</span></span>'
        "Their second ROH reign began April 3, 2010 and ran 363 days, the longest in ROH at the "
        "time. The Kings were the Wrestling Observer's 2010 Tag Team of the Year. He was also "
        "PWG World Champion for 287 days from October 2010.",

        "WWE signed him in September 2011. As Antonio Cesaro he won the United States title from "
        "Santino Marella at SummerSlam on August 19, 2012 and held it 239 days. He teamed with Jack "
        "Swagger as The Real Americans, spent the spring of 2014 with Paul Heyman, and won the "
        "first Andre the Giant Memorial Battle Royal at WrestleMania XXX on April 6, 2014. Big "
        "Show was the last man he eliminated. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">7&times;</span>'
        '<span class="pull-cap">WWE tag title reigns: Tyson Kidd once, Sheamus five times, Shinsuke Nakamura once</span></span>'
        "Then came the tag years: one reign with Tyson Kidd, four Raw reigns and one SmackDown "
        "reign with Sheamus as The Bar, and a SmackDown reign with Shinsuke Nakamura in 2020. "
        "That is seven WWE tag title reigns.",

        "The singles moment arrived late. He beat Seth Rollins at WrestleMania 37 on April 10, "
        "2021, and challenged Roman Reigns for the Universal Championship at WrestleMania "
        "Backlash on May 16. Reigns won. His last televised WWE match was a loss to Baron Corbin "
        "on February 11, 2022, and his contract ran out on February 24 after 11 years.",

        "One correction. Cesaro is often described as a great wrestler who never won a world "
        "title. That is true of his WWE years only. After WWE he won the ROH World Championship "
        "twice, in 2022 from Jonathan Gresham and again from Chris Jericho, and the CMLL World "
        "Heavyweight Championship from Gran Guerrero on November 28, 2025. Sports Illustrated "
        "called the CMLL title his third major world championship. This page counts three. The "
        "2010 PWG World title is an independent belt and is listed separately.",

        "He debuted in AEW at Forbidden Door on June 26, 2022, replacing the injured Bryan "
        "Danielson and beating Zack Sabre Jr. He joined the Blackpool Combat Club with Jon Moxley "
        "and Danielson. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">234</span>'
        '<span class="pull-cap">days as AEW World Trios Champion with Pac and Wheeler Yuta</span></span>'
        "With Pac and Wheeler Yuta he held the AEW World Trios Championship for 234 days from "
        "All In 2024. That September he and Moxley threw Danielson out of the group, which "
        "became the Death Riders. As of November 9, 2026 he is active in AEW with the Death "
        "Riders, who turned babyface in October 2026, and he has also been signed to CMLL since "
        "March 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["IND", "ROH", "WWE", "AEW", "NJPW"],
        promo_labels={"IND": "Indies &amp; CMLL", "ROH": "ROH", "WWE": "WWE",
                      "AEW": "AEW", "NJPW": "NJPW"},
        stats=[
            ("7&times;", "WWE tag titles"),
            ("2&times;", "ROH World titles"),
            ("2&times;", "ROH tag titles"),
            ("1&times;", "US title"),
            ("234",      "Day trios reign"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row is sourced in the research file, from the 2000 debut in Essen to an NJPW "
              "loss on September 27, 2026. It is a documented subset, not a career count, and no "
              "career win&ndash;loss total is printed because none was verified. ROH World title "
              "matches from 2022 and 2023 are filed under ROH even when they aired on AEW shows. "
              "CMLL matches sit with the independents. Turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",   "World titles (ROH x2, CMLL)"),
            ("7",   "WWE tag reigns"),
            ("363", "Longest tag reign (days)"),
            ("4",   "Major promotions with gold"),
        ],
        lead=("Gold in ROH, WWE, AEW and CMLL, plus a long list of independent belts. The "
              "world-title rule is in the CMLL row."),
        rows=[
            dict(ic="R", name="ROH World Championship", count="2",
                 sub="July 23, 2022, beat Jonathan Gresham at Death Before Dishonor &middot; lost to "
                     "Chris Jericho at Grand Slam on September 21, 2022 after 60 days &middot; "
                     "regained from Jericho at Final Battle on December 10, 2022 &middot; lost to "
                     "Eddie Kingston in a title vs. title match on September 20, 2023"),
            dict(ic="C", name="CMLL World Heavyweight Championship", count="1",
                 sub="November 28, 2025, beat Gran Guerrero at Arena Mexico &middot; <b>112 days</b>, "
                     "lost to Hechicero on March 20, 2026. With the two ROH reigns, this page counts "
                     "<b>three world titles</b>; the PWG belt below is not counted"),
            dict(ic="US", name="WWE United States Championship", count="1",
                 sub="August 19, 2012, beat Santino Marella at SummerSlam &middot; <b>239 days</b>, "
                     "lost to Kofi Kingston on Raw on April 15, 2013"),
            dict(ic="TT", name="WWE Tag Team / Raw Tag Team Championship", count="5",
                 sub="With Tyson Kidd: February 22, 2015 at Fastlane, from The Usos, lost to The New "
                     "Day on April 26 &middot; with Sheamus as The Bar, four times between December "
                     "18, 2016 and April 8, 2018, starting at Roadblock and ending at WrestleMania 34. "
                     'See the <a href="/titles/wwe-tag-team-championship/">WWE Tag Team '
                     "Championship</a> page"),
            dict(ic="SD", name="WWE SmackDown Tag Team Championship", count="2",
                 sub="With Sheamus: October 16, 2018 at SmackDown 1000, lost to The Miz and Shane "
                     "McMahon at the 2019 Royal Rumble &middot; with Shinsuke Nakamura: July 19, "
                     "2020 in a tables match, lost to Kofi Kingston and Xavier Woods on October 9, 2020"),
            dict(ic="3", name="AEW World Trios Championship", count="1",
                 sub="With Pac and Wheeler Yuta &middot; August 25, 2024, London Ladder match at All In "
                     "&middot; <b>234 days</b>, lost to Powerhouse Hobbs and The Opps on April 16, 2025"),
            dict(ic="RT", name="ROH World Tag Team Championship", count="2",
                 sub="With Chris Hero &middot; September 16, 2006, from Austin Aries and Roderick "
                     "Strong, lost November 25, 2006 &middot; April 3, 2010, from The Briscoe "
                     "Brothers, lost to Charlie Haas and Shelton Benjamin on April 1, 2011 after "
                     "<b>363 days</b>"),
            dict(ic="P", name="PWG World Championship", count="1",
                 sub="October 9, 2010, four-way over Brandon Gatson, Chris Hero and Joey Ryan "
                     "&middot; <b>287 days</b>, lost to Kevin Steen on July 23, 2011"),
            dict(ic="CH", name="CHIKARA Campeonatos de Parejas", count="2",
                 sub="With Chris Hero as the first champions, 2006 &middot; with Ares from March 20, "
                     "2010, the first wrestler to hold the belts twice"),
            dict(ic="CZ", name="CZW World Tag Team Championship", count="2",
                 sub="With Chris Hero &middot; September 10, 2005 and October 14, 2006"),
            dict(ic="I", name="Independent and European titles", count="7",
                 sub="IWA Switzerland World Heavyweight &middot; GSW Tag Team (2, with Ares) "
                     "&middot; IPW:UK Tag Team (with Ares) &middot; RPW Undisputed British Tag Team "
                     "(with Ares) &middot; JCW Tag Team (with Hero) &middot; CAPW Unified "
                     "Heavyweight &middot; reign counts per Wikipedia"),
            dict(ic="&#9733;", name="Andre the Giant Memorial Battle Royal", count="1",
                 sub="April 6, 2014 at WrestleMania XXX, the first one held. Also: ROH Race to the "
                     "Top 2007, ROH Tag Wars 2010, CHIKARA King of Trios 2010, Tag World Grand Prix "
                     "2005 and 2006, CMLL International Grand Prix 2024"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="A career spent in teams, from the Kings of Wrestling to the Death Riders.",
        cards=[
            dict(era="CHIKARA, CZW, ROH &middot; 2005&ndash;2011",
                 name="Kings of Wrestling",
                 members="Chris Hero, Claudio Castagnoli; Arik Cannon, Larry Sweeney, Sara Del Rey, Shane Hagadorn",
                 desc="Formed February 20, 2005. Two ROH tag reigns, two CZW reigns, the first "
                      "CHIKARA tag titles and the 2010 Observer Tag Team of the Year. Hero later "
                      "wrestled in WWE as Kassius Ohno."),
            dict(era="CHIKARA &middot; 2009&ndash;2011",
                 name="Bruderschaft des Kreuzes",
                 members="Claudio Castagnoli, Ares, Tursas and others",
                 desc="The European heel group. Castagnoli and Ares won the Campeonatos de Parejas "
                      "on March 20, 2010, and he won King of Trios 2010 with Ares and Tursas."),
            dict(era="WWE &middot; 2013&ndash;2014",
                 name="The Real Americans",
                 members="Antonio Cesaro, Jack Swagger, Zeb Colter",
                 desc="Formed June 17, 2013. A Swiss wrestler in a team called The Real Americans. "
                      "Colter dropped him on April 7, 2014, the night after WrestleMania XXX."),
            dict(era="WWE &middot; 2016&ndash;2019",
                 name="The Bar",
                 members="Cesaro, Sheamus",
                 desc="Four Raw tag reigns and one SmackDown reign, plus WWE's 2018 Tag Team of the "
                      "Year award. The team ended in April 2019 after Sheamus's concussion and "
                      "Cesaro's draft to Raw."),
            dict(era="AEW &middot; 2022&ndash;present",
                 name="Blackpool Combat Club / Death Riders",
                 members="Jon Moxley, Claudio Castagnoli, Wheeler Yuta, Marina Shafir; Bryan Danielson until 2024",
                 desc="He joined at Forbidden Door 2022. At All Out 2024 he and Moxley threw "
                      "Danielson out. The group became the Death Riders that November and turned "
                      "babyface on October 21, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Eight recorded ring names. Three of them carried the career.",
        cards=[
            dict(mono="DC", era="wXw &middot; 2000", name="Double C",
                 desc="His debut name in Essen. Wikipedia also lists Tenshi, Takami and "
                      "Castaglerious from his early years."),
            dict(mono="CC", era="Independents &middot; 2000&ndash;2011", name="Claudio Castagnoli",
                 desc="The very European heel with the uppercut. Kings of Wrestling, ROH tag "
                      "champion, PWG World Champion."),
            dict(mono="IC", era="CHIKARA &middot; 2007", name="A Very Mysterious Ice Cream",
                 desc="A masked comeback gimmick in CHIKARA, starting February 16, 2007."),
            dict(mono="AC", era="WWE &middot; 2011&ndash;2014", name="Antonio Cesaro",
                 desc="The WWE debut name. United States Champion in 2012 and a Real American in "
                      "2013."),
            dict(mono="CE", era="WWE &middot; 2014&ndash;2022", name="Cesaro",
                 desc="The King of Swing, per WWE.com. The Giant Swing, seven tag reigns and the "
                      "WrestleMania 37 win."),
            dict(mono="CL", era="AEW, ROH, CMLL &middot; 2022&ndash;present", name="Claudio Castagnoli",
                 desc="His own name again. Two ROH World titles, the trios belts and the CMLL "
                      "world title."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Switzerland, Germany, the U.S. independents, WWE, then AEW, CMLL and NJPW.",
        rows=[
            dict(year="2000", title="Debut in Essen",
                 desc="Wrestles his first match for wXw on December 24 as Double C, a loss to "
                      "SigMasta Rappo."),
            dict(year="2003&ndash;04", title="CHIKARA, then America",
                 desc="Debuts in CHIKARA on July 5, 2003 with Ares and moves to the U.S. in 2004 "
                      "after winning the green card lottery."),
            dict(year="2005", title="Kings of Wrestling",
                 desc="Chris Hero joins him on February 20. ROH debut July 16, PWG debut August 6, "
                      "first CZW tag title September 10."),
            dict(year="2006", title="ROH tag champions",
                 desc="Wins the ROH World Tag Team Championship with Hero on September 16 and "
                      "becomes the first CHIKARA tag champion. Hero turns on him in November."),
            dict(year="2007", title="Race to the Top",
                 desc="Wins the ROH tournament on July 28 and loses to Takeshi Morishima for the "
                      "ROH World title on August 10. Beats Hero to end their feud on December 9."),
            dict(year="2008", title="Danielson and McGuinness",
                 desc="Pins Bryan Danielson on June 28, loses two ROH World title matches to Nigel "
                      "McGuinness, and appears briefly in the film The Wrestler."),
            dict(year="2010", title="The record reign",
                 desc="The reunited Kings beat The Briscoe Brothers for the ROH tag titles on April "
                      "3. He wins King of Trios in April and the PWG World title on October 9."),
            dict(year="2011", title="Signed by WWE",
                 desc="The Kings lose the ROH titles on April 1 after 363 days. He drops the PWG "
                      "title on July 23 and signs with WWE in September."),
            dict(year="2012", title="United States Champion",
                 desc="Debuts on SmackDown on April 20 and beats Santino Marella for the US title at "
                      "SummerSlam on August 19."),
            dict(year="2013", title="The Real Americans",
                 desc="Loses the US title to Kofi Kingston on April 15 and joins Jack Swagger and "
                      "Zeb Colter on June 17."),
            dict(year="2014", title="The first Andre battle royal",
                 desc="Beats Sami Zayn at NXT Arrival on February 27 and wins the Andre the Giant "
                      "Memorial Battle Royal at WrestleMania XXX on April 6."),
            dict(year="2015", title="Tag champion with Kidd",
                 desc="Beats The Usos at Fastlane on February 22. Loses to The New Day on April 26. "
                      "Wins a Slammy for the John Cena U.S. Open Challenge."),
            dict(year="2016&ndash;18", title="The Bar",
                 desc="Four Raw tag reigns with Sheamus, from Roadblock on December 18, 2016 to "
                      "WrestleMania 34 on April 8, 2018, then SmackDown tag titles at SmackDown 1000."),
            dict(year="2020", title="Tag titles with Nakamura",
                 desc="Beats Drew Gulak at WrestleMania 36 and wins the SmackDown tag titles from "
                      "The New Day on July 19."),
            dict(year="2021", title="WrestleMania 37",
                 desc="Beats Seth Rollins on April 10 and challenges Roman Reigns for the Universal "
                      "title at WrestleMania Backlash on May 16."),
            dict(year="2022", title="WWE exit, AEW debut, ROH World Champion",
                 desc="Leaves WWE on February 24, beats Zack Sabre Jr. at Forbidden Door on June 26, "
                      "and wins the ROH World title from Jonathan Gresham on July 23."),
            dict(year="2023", title="Second ROH reign ends",
                 desc="Holds the ROH World title until Eddie Kingston beats him on September 20."),
            dict(year="2024", title="Trios champion, Death Riders",
                 desc="Challenges Swerve Strickland on April 27, wins the trios titles at All In on "
                      "August 25, and turns on Bryan Danielson with Moxley at All Out."),
            dict(year="2025", title="CMLL world champion",
                 desc="Loses the trios titles on April 16 after 234 days and wins the CMLL World "
                      "Heavyweight Championship from Gran Guerrero on November 28."),
            dict(year="2026", title="Dual deal, Death Riders turn",
                 desc="Signs with CMLL on March 18 and loses its title on March 20. Reaches the "
                      "Continental Challenge Cup semifinals. The Death Riders turn babyface on "
                      "October 21."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Partners who became opponents, and opponents who became partners.",
        cards=[
            dict(name="Seth Rollins",
                 desc="Cesaro beat him at WrestleMania 37 on April 10, 2021. Rollins won the rematch "
                      "at Hell in a Cell on June 20 and again on SmackDown on July 9."),
            dict(name="Chris Jericho",
                 desc="They traded the ROH World Championship. Jericho won it at Grand Slam on "
                      "September 21, 2022, and Castagnoli took it back at Final Battle on December 10."),
            dict(name="Eddie Kingston",
                 desc="Their history runs from a 2006 CZW tag title loss and a 2011 CHIKARA grudge "
                      "match to Kingston taking the ROH World title on September 20, 2023. It ended "
                      "with a handshake."),
            dict(name="Sami Zayn",
                 desc="Their 2013 NXT series ended at NXT Arrival on February 27, 2014, where Cesaro "
                      "won."),
            dict(name="Roman Reigns",
                 desc="Reigns eliminated him from the 2014 Royal Rumble and beat him for the Universal "
                      "Championship at WrestleMania Backlash on May 16, 2021."),
            dict(name="The Hardy Boyz",
                 desc="In 2017 The Bar lost the WrestleMania 33 ladder match to them, took the Raw tag "
                      "titles in a steel cage on June 4, and kept them in a 30-minute Iron Man match "
                      "on July 9."),
            dict(name="Bryan Danielson",
                 desc="Team Uppercut partner in 2009 and Blackpool Combat Club partner from 2022. At "
                      "All Out 2024 Castagnoli and Moxley attacked him and threw him out of the group."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="A film cameo, WWE web series and a decade of video games.",
        rows=[
            dict(when="2008", title="The Wrestler", kind="Film",
                 desc="A brief appearance in the feature film."),
            dict(when="to 2015", title="The JBL and Cole Show", kind="Web",
                 desc="A regular on the WWE web series until June 2015."),
            dict(when="2010s", title="Total Divas", kind="TV",
                 desc="Brief appearances on the reality series."),
            dict(when="2012&ndash;21", title="WWE games", kind="Game",
                 desc="Playable as Cesaro from WWE '13 through WWE 2K22, plus WWE 2K Battlegrounds."),
            dict(when="2023&ndash;", title="AEW Fight Forever", kind="Game",
                 desc="Playable as Claudio Castagnoli through downloadable content."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="Awards and firsts that sit outside the title list.",
        stats=[
            ("4",    "Straight Most Underrated awards"),
            ("1st",  "Andre battle royal winner"),
            ("5",    "Languages spoken"),
            ("2010", "Observer Tag Team of the Year"),
        ],
        rows=[
            dict(name="Wrestling Observer Most Underrated, 2013 to 2016",
                 sub="Four years in a row, all during his WWE run."),
            dict(name="First Andre the Giant Memorial Battle Royal winner",
                 sub="WrestleMania XXX, April 6, 2014. Big Show was the last man he eliminated."),
            dict(name="Longest ROH tag reign at the time",
                 sub="With Chris Hero, 363 days from April 3, 2010. It passed The Briscoe Brothers' 275 days on January 4, 2011."),
            dict(name="Wrestling Observer Tag Team of the Year, 2010",
                 sub="With Chris Hero as the Kings of Wrestling."),
            dict(name="WWE Tag Team of the Year, 2018",
                 sub="WWE Year-End Award, with Sheamus as The Bar."),
            dict(name="2015 Slammy Award",
                 sub="Best John Cena U.S. Open Challenge."),
            dict(name="First steel cage match in CHIKARA",
                 sub="Beat Brodie Lee on September 7, 2008."),
            dict(name="First two-time CHIKARA tag champion",
                 sub="Inaugural champion with Chris Hero in 2006, then again with Ares in 2010."),
        ],
        footnote="Per Wikipedia and the Kings of Wrestling article; see the research file for every URL.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Claudio_Castagnoli"),
        dict(k="WWE.com", v="Alumni profile, as Cesaro", href="https://www.wwe.com/superstars/cesaro"),
        dict(k="Wikipedia", v="Kings of Wrestling", href="https://en.wikipedia.org/wiki/Kings_of_Wrestling"),
        dict(k="Wikipedia", v="The Bar", href="https://en.wikipedia.org/wiki/The_Bar_(professional_wrestling)"),
        dict(k="WWE.com", v="WrestleMania 37: Cesaro def. Seth Rollins",
             href="https://www.wwe.com/index%2Ephp/shows/wrestlemania/wrestlemania-37/cesaro-vs-seth-rollins-results"),
        dict(k="WWE.com", v="SummerSlam 2012: US title win",
             href="https://www.wwe.com/shows/summerslam/2012/santino-marella-antonio-cesaro"),
        dict(k="Sports Illustrated", v="CMLL world title win, November 2025",
             href="https://www.si.com/fannation/wrestling/aew/aew-star-claudio-castagnoli-wins-third-career-major-world-championship"),
        dict(k="Bleacher Report", v="Dynamite, October 28, 2026",
             href="https://bleacherreport.com/articles/25523570-aew-dynamite-results-winners-live-grades-reaction-highlights-october-28"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/cesaro.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Cesaro still wrestling in 2026?",
            a="Yes, as Claudio Castagnoli. As of November 9, 2026 he is active in AEW with the "
              "Death Riders, who turned babyface on October 21, 2026, and he has also been signed "
              "to CMLL since March 18, 2026. On the October 28 Dynamite he brawled with The Cut. "
              "His most recent documented match was a loss to Shingo Takagi at NJPW Destruction in "
              "Kobe on <b>September 27, 2026</b>.",
            q_ld="Is Cesaro still wrestling in 2026?",
            a_ld="Yes. As of November 9, 2026, Cesaro wrestles as Claudio Castagnoli in AEW, where "
                 "he is a member of the Death Riders with Jon Moxley, and he has also been signed "
                 "to CMLL since March 18, 2026. His most recent documented match was a loss to "
                 "Shingo Takagi at NJPW Destruction in Kobe on September 27, 2026."),
        dict(
            q="Are Cesaro and Claudio Castagnoli the same person?",
            a="Yes. Claudio Castagnoli is his real name. WWE called him Antonio Cesaro from 2012 and "
              "then just Cesaro until he left in February 2022. In AEW, ROH and CMLL he uses his own "
              "name again.",
            q_ld="Are Cesaro and Claudio Castagnoli the same person?",
            a_ld="Yes. Claudio Castagnoli is the real name of the Swiss wrestler WWE billed as "
                 "Antonio Cesaro and later Cesaro from 2012 to 2022. Since joining AEW in June 2022 "
                 "he has wrestled as Claudio Castagnoli."),
        dict(
            q="Why did Cesaro leave WWE?",
            a="His contract expired on <b>February 24, 2022</b>, ending 11 years with the company. "
              "His last televised WWE match was a loss to Baron Corbin on SmackDown on February 11, "
              "2022. He debuted in AEW four months later at Forbidden Door.",
            q_ld="When did Cesaro leave WWE?",
            a_ld="Cesaro's WWE contract expired on February 24, 2022, after 11 years with the "
                 "company. His last televised WWE match was a loss to Baron Corbin on SmackDown on "
                 "February 11, 2022."),
        dict(
            q="Did Cesaro ever win a world title?",
            a="Not in WWE. His biggest WWE title shot was a loss to Roman Reigns for the Universal "
              "Championship on May 16, 2021. After WWE he won the ROH World "
              "Championship twice, in 2022, and the CMLL World Heavyweight Championship on November "
              "28, 2025. That makes <b>three</b> world titles. He also held the independent PWG "
              "World title in 2010 and 2011.",
            q_ld="Did Cesaro ever win a world championship?",
            a_ld="Cesaro never won a world title in WWE; he lost to Roman Reigns for the Universal "
                 "Championship at WrestleMania Backlash on May 16, 2021. As Claudio Castagnoli he "
                 "won the ROH World Championship twice in 2022 and the CMLL World Heavyweight "
                 "Championship on November 28, 2025."),
        dict(
            q="How many tag team titles did Cesaro win in WWE?",
            a="Seven reigns. One WWE Tag Team Championship with Tyson Kidd in 2015, four Raw Tag "
              "Team Championships with Sheamus from 2016 to 2018, and two SmackDown Tag Team "
              "Championships, with Sheamus in 2018 and Shinsuke Nakamura in 2020.",
            q_ld="How many tag team championships did Cesaro win in WWE?",
            a_ld="Cesaro won seven tag team title reigns in WWE: the WWE Tag Team Championship with "
                 "Tyson Kidd in 2015, the Raw Tag Team Championship four times with Sheamus between "
                 "2016 and 2018, and the SmackDown Tag Team Championship with Sheamus in 2018 and "
                 "with Shinsuke Nakamura in 2020."),
        dict(
            q="Who did Cesaro beat at WrestleMania 37?",
            a="Seth Rollins, on Night 1, April 10, 2021. It was his first WrestleMania singles win "
              "on the main card. Rollins won their rematches at Hell in a Cell and on SmackDown.",
            q_ld="Who did Cesaro beat at WrestleMania 37?",
            a_ld="Cesaro beat Seth Rollins on Night 1 of WrestleMania 37 on April 10, 2021. Rollins "
                 "won their rematches at Hell in a Cell on June 20, 2021 and on SmackDown on July 9, "
                 "2021."),
        dict(
            q="How did Cesaro win the Andre the Giant Memorial Battle Royal?",
            a="He won the first one, at WrestleMania XXX on April 6, 2014, eliminating Big Show "
              "last. Zeb Colter dropped him from The Real Americans the next night, and "
              "he joined Paul Heyman.",
            q_ld="How did Cesaro win the Andre the Giant Memorial Battle Royal?",
            a_ld="Cesaro won the first Andre the Giant Memorial Battle Royal at WrestleMania XXX on "
                 "April 6, 2014, eliminating Big Show last."),
        dict(
            q="Who were the Kings of Wrestling?",
            a="Chris Hero and Claudio Castagnoli. The team formed on February 20, 2005 in CHIKARA and "
              "won two ROH World Tag Team titles, two CZW tag titles and the first CHIKARA tag "
              "titles. Their second ROH reign lasted 363 days, the longest at the time. Hero later "
              "wrestled in WWE as Kassius Ohno.",
            q_ld="Who were the Kings of Wrestling?",
            a_ld="The Kings of Wrestling were Chris Hero and Claudio Castagnoli, a team formed in "
                 "CHIKARA on February 20, 2005. They held the ROH World Tag Team Championship twice, "
                 "including a 363-day reign from April 3, 2010 to April 1, 2011, and were the "
                 "Wrestling Observer's 2010 Tag Team of the Year."),
        dict(
            q="What is the Blackpool Combat Club, and who are the Death Riders?",
            a="The BCC was Jon Moxley and Bryan Danielson's AEW group. Castagnoli joined at his "
              "debut on June 26, 2022, and Wheeler Yuta was also a member. At All Out 2024 "
              "Castagnoli and Moxley threw Danielson out, and in November 2024 the group became the "
              "Death Riders. They turned babyface on October 21, 2026.",
            q_ld="What is the Death Riders stable in AEW?",
            a_ld="The Death Riders are Jon Moxley's AEW stable, renamed from the Blackpool Combat "
                 "Club in November 2024 after Moxley and Claudio Castagnoli expelled Bryan "
                 "Danielson at All Out 2024. Members include Wheeler Yuta and Marina Shafir. The "
                 "group turned babyface on October 21, 2026."),
        dict(
            q="What is the Cesaro Swing?",
            a="His Giant Swing: he grabs an opponent's legs and spins them in circles. WWE.com lists "
              "it with the Neutralizer as his signature moves. His other finisher is the Very "
              "European Uppercut, and he has used the Sharpshooter since 2015, adopted from Tyson "
              "Kidd.",
            q_ld="What are Cesaro's signature moves?",
            a_ld="Cesaro's signature moves are the Giant Swing, known in WWE as the Cesaro Swing, "
                 "and the Neutralizer, a belly-to-back inverted mat slam. He also uses the Very "
                 "European Uppercut and, since 2015, the Sharpshooter."),
        dict(
            q="Where is Cesaro from?",
            a="Lucerne, Switzerland, where he was born on December 27, 1980. He speaks Swiss German, "
              "English, French, German and Italian, and he moved to the United States in 2004 after "
              "winning the green card lottery.",
            q_ld="Where is Cesaro from?",
            a_ld="Cesaro, Claudio Castagnoli, was born in Lucerne, Switzerland on December 27, 1980. "
                 "He moved to the United States in 2004 after winning the green card lottery."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Claudio Castagnoli"),
        dict(label="Born", value="December 27, 1980", sub="Lucerne, Switzerland &middot; age 45"),
        dict(label="Billed from", value="Lucerne, Switzerland"),
        dict(label="Height", value="6&#8242;5&#8243;", sub="196 cm &middot; WWE.com billing"),
        dict(label="Weight", value="232 lb", sub="105 kg &middot; WWE.com billing"),
        dict(label="Languages", value="Five",
             sub="Swiss German, English, French, German, Italian"),
        dict(label="Trained by", value="SigMasta Rappo &middot; Chris Hero",
             sub="also Dave Taylor, Mike Quackenbush, Skayde"),
        dict(label="Debut", value="December 24, 2000", sub="wXw, Essen, as Double C"),
        dict(label="Last match", value="September 27, 2026",
             sub="L vs Shingo Takagi, NJPW Destruction in Kobe"),
        dict(label="Finishers", value="Neutralizer &middot; Very European Uppercut",
             sub="signature: Giant Swing, Sharpshooter"),
        dict(label="World titles", value="3",
             sub="ROH World x2 + CMLL World Heavyweight &middot; PWG not counted"),
        dict(label="Also known as", value="Cesaro &middot; Antonio Cesaro &middot; The King of Swing"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1980-12-27",
    bornplace="Lucerne, Switzerland",
    nationality="Switzerland",
    height_cm=196,
    weight_kg=105,
    ld=dict(
        alternateName=["Claudio Castagnoli", "Antonio Cesaro", "The King of Swing", "Double C",
                       "A Very Mysterious Ice Cream"],
        award=["ROH World Championship (2 reigns, 2022-2023)",
               "CMLL World Heavyweight Championship (1 reign, 2025-2026)",
               "WWE United States Championship (1 reign, 2012-2013)",
               "WWE Tag Team / Raw Tag Team Championship (5 reigns)",
               "WWE SmackDown Tag Team Championship (2 reigns)",
               "AEW World Trios Championship (1 reign, with Pac and Wheeler Yuta, 2024-2025)",
               "ROH World Tag Team Championship (2 reigns, with Chris Hero)",
               "PWG World Championship (1 reign, 2010-2011)",
               "Andre the Giant Memorial Battle Royal (2014)",
               "Wrestling Observer Newsletter Most Underrated (2013-2016)"],
        knowsAbout=["Professional wrestling", "WWE", "All Elite Wrestling", "Ring of Honor",
                    "CMLL", "Tag team wrestling"],
        description="Claudio Castagnoli, known in WWE as Cesaro, is a Swiss professional wrestler "
                    "from Lucerne. He was a WWE United States Champion and a seven-time WWE tag "
                    "team champion, won the first Andre the Giant Memorial Battle Royal in 2014, "
                    "and beat Seth Rollins at WrestleMania 37. In AEW and ROH he has won the ROH "
                    "World Championship twice and the AEW World Trios Championship, and he won the "
                    "CMLL World Heavyweight Championship in 2025. As of November 2026 he wrestles "
                    "for AEW as a member of the Death Riders.",
        sameAs=["https://en.wikipedia.org/wiki/Claudio_Castagnoli",
                "https://www.wwe.com/superstars/cesaro"],
    ),
)
