# -*- coding: utf-8 -*-
"""Rob Van Dam - dossier data.

Compiled November 9, 2026, FROM data/rob-van-dam.md (every claim is sourced
there). Status was searched, not recalled: as of 2026-11-09 he works a part-time
independent schedule. He came back from two broken heels (MLW Battle Riot VII,
April 5, 2025) in Australia in February 2026, won a six-man tag at JCW
Strangle-Mania in Las Vegas on April 18, 2026, and on September 22, 2026 told
Wrestling Headlines he expected "three, maybe four" more matches in 2026 with
nothing announced. No later match was verified, so none is printed.

New page: no old /wrestlers/rob-van-dam/ existed to harvest.

Sections and deliberate omissions:
  * Signature section ships with no star ratings. No Wrestling Observer rating
    was verified this pass, so every card carries a dash, and the lead says so.
  * Slot 5 is "factions" (Sabu and RVD, the Bill Alfonso years, The Alliance,
    Kane and RVD, Cancel Culture).
  * Slot 10 is "feats".
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total: none verified. record.total is the honest row count.
  * The walk-out band carries no Spotify id (none verified), links only.
  * World-title count "3" counts the 2006 ECW Championship on WWE's ECW brand,
    which WWE treats as the revived ECW World Heavyweight lineage. The rule is
    printed on the page. He never held the original 1992-2001 ECW world title.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- ECW (1996-2001)
    dict(result="W", date="1997-04-13", promo="ECW",
         event="Barely Legal, ECW Arena", opponent="Lance Storm",
         stip="Singles, on ECW's first pay-per-view", title=""),
    dict(result="W", date="1998-04-04", promo="ECW", landmark=True,
         event="Hardcore TV, Buffalo", opponent="Bam Bam Bigelow",
         stip="Singles. The start of a 700-day reign, the longest in the title's history",
         title="ECW World Television Championship"),
    dict(result="W", date="1998-06-29", promo="ECW", type="tag", landmark=True,
         event="ECW", opponent="Lance Storm & Chris Candido",
         stip="Tag, with Sabu. First tag title reign", title="ECW World Tag Team Championship"),
    dict(result="L", date="1998-10-24", promo="ECW", type="tag",
         event="Hardcore TV, Cleveland", opponent="The Dudley Boyz",
         stip="Tag, with Sabu", title="ECW World Tag Team Championship"),
    dict(result="W", date="1998-12-13", promo="ECW", type="tag",
         event="ECW/FMW Supershow II, Tokyo", opponent="The Dudley Boyz",
         stip="Tag, with Sabu. Second reign", title="ECW World Tag Team Championship"),
    dict(result="L", date="1999-04-17", promo="ECW",
         event="Hardcore TV, Buffalo", opponent="D-Von Dudley",
         stip="Singles. D-Von won the tag belts for his team", title="ECW World Tag Team Championship"),
    dict(result="W", date="1999-05-16", promo="ECW", landmark=True,
         event="Hardcore Heaven, Poughkeepsie", opponent="Jerry Lynn",
         stip="Singles, 26:57. The peak of the Lynn series",
         title="ECW World Television Championship"),
    dict(result="W", date="2001-01-07", promo="ECW",
         event="Guilty as Charged, New York", opponent="Jerry Lynn",
         stip="Singles, on ECW's last pay-per-view", title=""),
    # ---- WWF/WWE (2001-2007)
    dict(result="W", date="2001-07-22", promo="WWE", landmark=True,
         event="Invasion", opponent="Jeff Hardy",
         stip="Singles. First WWF title, for The Alliance", title="WWF Hardcore Championship"),
    dict(result="W", date="2001-08-19", promo="WWE",
         event="SummerSlam", opponent="Jeff Hardy",
         stip="Ladder match. Regains the title", title="WWF Hardcore Championship"),
    dict(result="W", date="2002-02-17", promo="WWE",
         event="No Way Out", opponent="Goldust",
         stip="Singles", title=""),
    dict(result="W", date="2002-03-17", promo="WWE", landmark=True,
         event="WrestleMania X8", opponent="William Regal",
         stip="Singles. First of six reigns, won with the Five-Star Frog Splash",
         title="WWE Intercontinental Championship"),
    dict(result="L", date="2002-04-21", promo="WWE",
         event="Backlash", opponent="Eddie Guerrero",
         stip="Singles. First reign ends", title="WWE Intercontinental Championship"),
    dict(result="L", date="2002-05-20", promo="WWE",
         event="Raw", opponent="The Undertaker",
         stip="He won, the match was restarted, and he lost", title="Undisputed WWE Championship"),
    dict(result="W", date="2002-05-27", promo="WWE",
         event="Raw", opponent="Eddie Guerrero",
         stip="Ladder match. Second reign", title="WWE Intercontinental Championship"),
    dict(result="W", date="2002-07-22", promo="WWE", landmark=True,
         event="Raw", opponent="Jeff Hardy",
         stip="Ladder match. Unifies the European title into the IC title",
         title="WWE European Championship"),
    dict(result="W", date="2002-08-25", promo="WWE",
         event="SummerSlam", opponent="Chris Benoit",
         stip="Singles. Third reign", title="WWE Intercontinental Championship"),
    dict(result="L", date="2002-09-22", promo="WWE",
         event="Unforgiven", opponent="Triple H",
         stip="Singles", title="World Heavyweight Championship"),
    dict(result="L", date="2002-11-17", promo="WWE", type="tag",
         event="Survivor Series", opponent="Triple H, Shawn Michaels, Chris Jericho, Booker T & Kane",
         stip="The first Elimination Chamber, won by Shawn Michaels",
         title="World Heavyweight Championship"),
    dict(result="W", date="2003-05-12", promo="WWE", type="tag",
         event="Raw", opponent="Legion of Doom",
         stip="Tag, with Kane. Hawk and Animal's last title shot together",
         title="World Tag Team Championship"),
    dict(result="L", date="2003-06-15", promo="WWE", type="tag",
         event="Bad Blood", opponent="La Resistance",
         stip="Tag, with Kane. The reign ends", title="World Tag Team Championship"),
    dict(result="W", date="2003-09-29", promo="WWE",
         event="Raw", opponent="Christian",
         stip="Ladder match. Fourth reign", title="WWE Intercontinental Championship"),
    dict(result="W", date="2004-02-16", promo="WWE", type="tag",
         event="Raw", opponent="Ric Flair & Batista",
         stip="Tag, with Booker T", title="World Tag Team Championship"),
    dict(result="L", date="2004-06-27", promo="WWE", type="tag",
         event="The Great American Bash", opponent="John Cena, Booker T & Rene Dupree",
         stip="Fatal four-way elimination, won by Cena", title="WWE United States Championship"),
    dict(result="L", date="2004-07-27", promo="WWE", type="tag",
         event="SmackDown", opponent="Booker T and six others",
         stip="Eight-man elimination for the vacant title, won by Booker T",
         title="WWE United States Championship"),
    dict(result="W", date="2004-12-09", promo="WWE", type="tag",
         event="SmackDown", opponent="Rene Dupree & Kenzo Suzuki",
         stip="Tag, with Rey Mysterio", title="WWE Tag Team Championship"),
    dict(result="L", date="2005-01-13", promo="WWE", type="tag",
         event="SmackDown", opponent="The Basham Brothers",
         stip="Tag, with Rey Mysterio. Days before knee surgery", title="WWE Tag Team Championship"),
    dict(result="W", date="2006-04-02", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 22", opponent="Money in the Bank field",
         stip="Six-man ladder match. Wins the briefcase", title=""),
    dict(result="W", date="2006-06-11", promo="WWE", landmark=True,
         event="ECW One Night Stand", opponent="John Cena",
         stip="Extreme rules, 20:40. Briefcase cash-in; Paul Heyman counted the pin",
         title="WWE Championship"),
    dict(result="W", date="2006-06-25", promo="WWE",
         event="Vengeance", opponent="Edge",
         stip="Singles. Retains", title="WWE Championship"),
    dict(result="L", date="2006-07-03", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Edge & John Cena",
         stip="Triple threat. Edge pins him", title="WWE Championship"),
    dict(result="L", date="2006-07-04", promo="WWE", landmark=True,
         event="ECW on Sci Fi", opponent="Big Show",
         stip="Extreme rules. Heyman turns on him", title="ECW Championship (WWE brand)"),
    dict(result="W", date="2006-11-26", promo="WWE", type="tag",
         event="Survivor Series", opponent="Team Big Show",
         stip="Five-on-five elimination, for Team Cena", title=""),
    dict(result="L", date="2006-12-03", promo="WWE", type="tag",
         event="December to Dismember", opponent="Bobby Lashley and four others",
         stip="Extreme Elimination Chamber, won by Lashley", title="ECW Championship (WWE brand)"),
    dict(result="L", date="2007-06-03", promo="WWE",
         event="One Night Stand", opponent="Randy Orton",
         stip="Stretcher match. Last match before he leaves WWE", title=""),
    dict(result="L", date="2009-01-25", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2009 Rumble field",
         stip="Surprise entrant, eliminated by Chris Jericho", title=""),
    # ---- TNA (2010-2013)
    dict(result="W", date="2010-03-08", promo="TNA",
         event="Impact", opponent="Sting",
         stip="Singles. TNA in-ring debut", title=""),
    dict(result="W", date="2010-04-19", promo="TNA", landmark=True,
         event="Impact", opponent="Jeff Hardy, then AJ Styles",
         stip="Beats Hardy for the shot, then Styles for the title", title="TNA World Heavyweight Championship"),
    dict(result="W", date="2010-10-10", promo="TNA",
         event="Bound for Glory", opponent="Abyss",
         stip="Monster's Ball", title=""),
    dict(result="W", date="2012-10-14", promo="TNA", landmark=True,
         event="Bound for Glory", opponent="Zema Ion",
         stip="Singles. The start of a 137-day reign", title="TNA X Division Championship"),
    dict(result="L", date="2013-02-28", promo="TNA",
         event="Impact", opponent="Kenny King",
         stip="Singles. Reign ends at 137 days", title="TNA X Division Championship"),
    # ---- WWE return (2013-2014)
    dict(result="L", date="2013-07-14", promo="WWE", type="tag",
         event="Money in the Bank", opponent="Money in the Bank field",
         stip="WWE Championship contract ladder match, won by Randy Orton", title=""),
    dict(result="L", date="2013-10-06", promo="WWE",
         event="Battleground", opponent="Alberto Del Rio",
         stip="Singles", title="World Heavyweight Championship"),
    dict(result="L", date="2014-08-29", promo="WWE",
         event="SmackDown", opponent="Seth Rollins",
         stip="Singles. His last WWE match", title=""),
    # ---- later years
    dict(result="W", date="2015-06-07", promo="IND",
         event="Legends of Wrestling, Citi Field", opponent="Scott Steiner",
         stip="Singles", title=""),
    dict(result="W", date="2020-09-22", promo="TNA",
         event="Impact (aired)", opponent="Sami Callihan",
         stip="Singles. Last Impact match", title=""),
    dict(result="L", date="2023-08-09", promo="AEW",
         event="Dynamite", opponent="Jack Perry",
         stip="FTW Rules, a week after his AEW debut", title="FTW Championship"),
    dict(result="L", date="2024-01-31", promo="AEW",
         event="Dynamite", opponent="Swerve Strickland",
         stip="Hardcore match", title=""),
    dict(result="W", date="2024-04-20", promo="AEW", type="tag",
         event="Rampage", opponent="Isiah Kassidy, Komander & Lee Johnson",
         stip="Four-way elimination. First AEW singles win", title=""),
    dict(result="L", date="2025-04-05", promo="IND", type="tag", landmark=True,
         event="MLW Battle Riot VII", opponent="The 40-man Battle Riot field",
         stip="Entered No. 40; broke both heels when Matt Riddle pushed him off the top", title=""),
    dict(result="W", date="2026-04-18", promo="IND", type="tag", landmark=True,
         event="JCW Strangle-Mania, Las Vegas", opponent="KENTA & The Good Brothers",
         stip="Six-man tag, with 2 Tuff Tony & Willie Mack. Most recent verified match", title=""),
]

DATA = dict(
    slug="rob-van-dam",
    name="Rob Van Dam",
    realname="Robert Szatkowski",
    epithet="Mr. Monday Night",
    hook="Record & Titles",
    art="rob-van-dam",

    meta_desc=("Rob Van Dam held the ECW Television title for 700 days, cashed in Money in the "
               "Bank to beat John Cena for the WWE Championship at ECW One Night Stand 2006, won "
               "the TNA World title in 2010 and entered the Hall of Fame in 2021. Full record, "
               "titles and career."),
    og_desc=("RVD: a 700-day ECW TV title reign, six Intercontinental titles, the 2006 WWE and ECW "
             "double, TNA World Champion, Hall of Fame 2021."),
    tw_desc="Rob Van Dam: 700 days as ECW TV champ, WWE Champion in 2006, TNA World Champion in 2010.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1990",
    height_imp="6&#8242;0&#8243;",
    weight_lb="235",
    world_titles="3",
    vitals_tagline="Mr. Monday Night",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="RVD", title="RVD Official Site", sub="robvandam.com",
             tag="Visit", href="https://www.robvandam.com/"),
        dict(ic="1K", title="1 Of A Kind With RVD", sub="His YouTube show, since 2023",
             tag="Watch", href="https://www.youtube.com/results?search_query=1+Of+A+Kind+With+RVD"),
        dict(ic="2K", title="WWE 2K", sub="Playable legend, including WWE 2K26",
             tag="Play", href="https://wwe.2k.com/"),
        dict(ic="WWE", title="Hall of Fame Profile", sub="WWE.com, Class of 2021", tag="Visit",
             charity=True,
             href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2021/article/rob-van-dam-wwe-hall-of-fame-class-2021"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="ECW Television Champion for 700 days &middot; WWE, ECW and TNA world champion "
              "&middot; Hall of Fame 2021",
    hero_tag="Battle Creek, Michigan &middot; <em>ECW &middot; WWF/WWE &middot; TNA &middot; AEW "
             "&middot; 1990&ndash;present</em>",
    now_label="NOW",
    now_bold="Part-time, independents",
    now_tail=(" &middot; back from two broken heels; won a six-man tag at JCW Strangle-Mania on "
              "April 18, 2026, and says three or four more matches may come before the year ends"),
    hstats=[
        dict(value="3",    x=True,  label="World Titles"),
        dict(value="700",  x=False, label="Day ECW TV Reign"),
        dict(value="6",    x=True,  label="Intercontinental Titles"),
        dict(value="2021", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From the ECW Arena to the WWE Championship, in front of the same crowd",
    vlabel="Est. 1990 &middot; Battle Creek, Michigan",
    mono="RVD",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Rob Van Dam</b> is the ECW wrestler who made the jump to the top of WWE without "
        "losing what made him popular in Philadelphia: the Five-Star Frog Splash, the Van "
        "Terminator dropkick across the ring and the chair surf. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">700</span>'
        '<span class="pull-cap">days as ECW World Television Champion, 1998&ndash;2000, the longest reign in that title&rsquo;s history</span></span>'
        "The record holds up. He won the ECW World Television Championship from Bam Bam Bigelow "
        "on April 4, 1998 and held it for 700 days, the longest reign the title ever had. He "
        "won the ECW tag titles twice with Sabu. In WWE he collected six Intercontinental "
        "titles, four Hardcore titles, the European title and three tag title reigns. In 2006 "
        "he won Money in the Bank and used it to beat John Cena for the WWE Championship at ECW "
        "One Night Stand. In 2010 he won the TNA World Heavyweight Championship. WWE inducted "
        "him into its Hall of Fame in 2021.",

        "Two numbers on his record need their counting rules. The first is the TV title reign. "
        "Wikipedia and the published title history say 700 days, from April 4, 1998 until an "
        "injury forced him to vacate on March 4, 2000. WWE.com's Hall of Fame article says 699. "
        "This page prints both. The second is the world title count of three. It includes the "
        "ECW Championship Paul Heyman handed him on June 13, 2006, on WWE's revived ECW brand. "
        "WWE treats that belt as the old ECW world title brought back. He never held the "
        "original ECW World Heavyweight Championship between 1992 and 2001. Count it the "
        "WWE way and he is one of two men, with Bobby Lashley, to hold the WWE, ECW and TNA "
        "world titles.",

        "He was born Robert Szatkowski on December 18, 1970 in Battle Creek, Michigan, trained "
        "under The Sheik and debuted in 1990. WCW used him briefly as Robbie V in 1993, and he "
        "spent the mid-1990s on ten All Japan tours. ECW signed him in early 1996. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">1997</span>'
        '<span class="pull-cap">the year Jerry Lawler named him &ldquo;Mr. Monday Night&rdquo; during his Raw appearances</span></span>'
        "He turned heel under Bill Alfonso, appeared on Raw in 1997, where Jerry Lawler gave him "
        "the name Mr. Monday Night, and built the TV title reign around a series with Jerry Lynn. "
        "Their no-time-limit match at Hardcore Heaven on May 16, 1999 went 26:57. He beat Lynn "
        "again at Guilty as Charged on January 7, 2001, ECW's last pay-per-view. When the "
        "company went bankrupt that April, he was its largest talent creditor, owed $150,000.",

        "WWF signed him for the Invasion. He debuted on Raw on July 9, 2001 and won the Hardcore "
        "title from Jeff Hardy at the Invasion pay-per-view thirteen days later. He beat William "
        "Regal for the Intercontinental title at WrestleMania X8, unified the European title "
        "into it in a ladder match with Hardy, and challenged for the world title against The "
        "Undertaker, Triple H and the first Elimination Chamber field in 2002. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">22</span>'
        '<span class="pull-cap">days as WWE Champion: June 11 to July 3, 2006, after the One Night Stand cash-in</span></span>'
        "A torn ACL cost him most of 2005. He came back to win Money in the Bank at WrestleMania "
        "22, then beat Cena in the Hammerstein Ballroom on June 11, 2006 after Edge speared Cena "
        "through a table and Heyman counted the pin. For three weeks he held the WWE and ECW "
        "titles at once. He lost the first to Edge on July 3 and the second to Big Show on July "
        "4, during a 30-day suspension that Wikipedia ties to a drug possession arrest. He left "
        "WWE after a stretcher match with Randy Orton on June 3, 2007.",

        "TNA came next. He beat Sting in his debut on March 8, 2010 and won the TNA World title "
        "on April 19, beating Jeff Hardy and then AJ Styles on the same Impact. The title was "
        "vacated on August 10. He added the X Division title in 2012, returned to WWE for short "
        "stints in 2013 and 2014, worked Impact in 2019 and 2020, and wrestled for AEW from 2023 "
        "into 2024. Two broken heels at MLW Battle Riot on April 5, 2025 kept him out for most of "
        "a year. He came back in Australia in February 2026 and won a six-man tag at JCW "
        "Strangle-Mania in Las Vegas on April 18. As of November 9, 2026 nothing is announced. "
        "He told Wrestling Headlines in September that he might have three or four more matches "
        "before the year ends.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["ECW", "WWE", "TNA", "AEW", "IND"],
        promo_labels={"ECW": "ECW", "WWE": "WWF/WWE", "TNA": "TNA/Impact", "AEW": "AEW",
                      "IND": "Indie"},
        stats=[
            ("700",      "Day TV title reign"),
            ("6&times;", "Intercontinental titles"),
            ("4&times;", "Hardcore titles"),
            ("2&times;", "ECW tag titles"),
            ("2006",     "WWE Champion"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row is sourced in the research file, from Barely Legal in 1997 to a six-man "
              "tag in Las Vegas in April 2026. It is a documented subset, not a career count, and "
              "no career win&ndash;loss total is printed because none was verified. Matches on "
              "WWE's ECW brand in 2006 are filed under WWF/WWE, because WWE ran that brand. Turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("Five matches the reputation rests on. No Wrestling Observer star rating was "
                    "verified for any of them in this pass, so none is printed."),
    signature=[
        dict(rating="&mdash;", event="Hardcore Heaven 1999", opponent="Jerry Lynn",
             stip="ECW World Television Championship, 26:57, no time limit"),
        dict(rating="&mdash;", event="Invasion 2001", opponent="Jeff Hardy",
             stip="WWF Hardcore Championship, his first WWF title"),
        dict(rating="&mdash;", event="WrestleMania X8", opponent="William Regal",
             stip="First Intercontinental Championship"),
        dict(rating="&mdash;", event="Raw, July 22, 2002", opponent="Jeff Hardy",
             stip="Ladder match unifying the European and Intercontinental titles"),
        dict(rating="&mdash;", event="ECW One Night Stand 2006", opponent="John Cena",
             stip="WWE Championship, extreme rules, the Money in the Bank cash-in"),
    ],
    signature_count_word="five",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",        "World titles"),
            ("700",      "Day TV reign"),
            ("6&times;", "IC reigns"),
            ("21",       "Championships, per Wikipedia"),
        ],
        lead=("Three world titles in three companies, a TV title reign nobody in ECW came close to, "
              "and a long WWE midcard resume. The ECW Championship row is the 2006 WWE-brand belt, "
              "flagged as such."),
        rows=[
            dict(ic="W", name="WWE Championship", count="1",
                 sub="June 11, 2006, ECW One Night Stand, Hammerstein Ballroom, over John Cena with "
                     "the Money in the Bank contract &middot; retained over Edge at Vengeance on June "
                     "25 &middot; lost to Edge in a triple threat with Cena on Raw, July 3, 2006"),
            dict(ic="E", name="ECW Championship (WWE's ECW brand)", count="1",
                 sub="Awarded by Paul Heyman on June 13, 2006, the first champion of the revived "
                     "brand &middot; lost to Big Show on ECW on Sci Fi, July 4, 2006, when Heyman "
                     "turned on him &middot; this is the 2006&ndash;2010 WWE brand title, which WWE "
                     "treats as the old lineage brought back; he never held the original 1992&ndash;2001 belt"),
            dict(ic="T", name="TNA World Heavyweight Championship", count="1",
                 sub="April 19, 2010, Impact, beating Jeff Hardy and then AJ Styles &middot; "
                     "vacated August 10, 2010 after a storyline injury angle with Abyss and Fourtune"),
            dict(ic="TV", name="ECW World Television Championship", count="1",
                 sub="April 4, 1998, Hardcore TV, Buffalo, over Bam Bam Bigelow &middot; <b>700 "
                     "days</b>, the title record, vacated through injury March 4, 2000 &middot; "
                     "WWE.com says 699 days"),
            dict(ic="ET", name="ECW World Tag Team Championship, with Sabu", count="2",
                 sub="June 29, 1998 over Lance Storm and Chris Candido &middot; lost to the Dudley "
                     "Boyz October 24, 1998 &middot; regained December 13, 1998 in Tokyo &middot; "
                     "lost April 17, 1999 when D-Von Dudley beat him in singles &middot; 244 days combined"),
            dict(ic="IC", name="WWE Intercontinental Championship", count="6",
                 sub="WrestleMania X8, March 17, 2002, over William Regal &middot; Raw ladder match "
                     "over Eddie Guerrero, May 27, 2002 &middot; SummerSlam, August 25, 2002, over "
                     "Chris Benoit &middot; Raw ladder match over Christian, September 29, 2003 "
                     "&middot; a cage rematch with Chris Jericho, October 2003 &middot; Backlash, "
                     "April 30, 2006"),
            dict(ic="H", name="WWF/WWE Hardcore Championship", count="4",
                 sub="Invasion, July 22, 2001, over Jeff Hardy &middot; SummerSlam ladder match "
                     "over Hardy, August 19, 2001 &middot; a third reign &middot; the last on "
                     "August 26, 2002, unifying it with Tommy Dreamer's title"),
            dict(ic="EU", name="WWE European Championship", count="1",
                 sub="July 22, 2002, Raw, ladder match over Jeff Hardy &middot; unified into the "
                     "Intercontinental title and retired"),
            dict(ic="WT", name="World Tag Team Championship", count="2",
                 sub="With Kane, March 31, 2003 to June 15, 2003, lost to La R&eacute;sistance at "
                     "Bad Blood &middot; with Booker T, February 16, 2004 over Ric Flair and "
                     "Batista, to March 22, 2004"),
            dict(ic="TT", name="WWE Tag Team Championship", count="1",
                 sub="With Rey Mysterio, December 9, 2004 over Ren&eacute; Dupr&eacute;e and Kenzo "
                     "Suzuki &middot; lost to the Basham Brothers January 13, 2005"),
            dict(ic="X", name="TNA X Division Championship", count="1",
                 sub="October 14, 2012 over Zema Ion &middot; lost to Kenny King February 28, 2013 "
                     "after 137 days"),
            dict(ic="M", name="Money in the Bank", count="1",
                 sub="WrestleMania 22, April 2, 2006, a six-man ladder match &middot; cashed in at "
                     "One Night Stand"),
            dict(ic="HF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2021 &middot; also the ECW Hardcore Hall of Fame (2022) and the "
                     "Cauliflower Alley Club's Lou Thesz/Art Abrams Lifetime Achievement Award (2020)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="Mostly a singles act, with a few partnerships that defined each era.",
        cards=[
            dict(era="ECW &middot; 1998&ndash;1999",
                 name="Sabu and Rob Van Dam",
                 members="Sabu, Rob Van Dam; Bill Alfonso in the corner",
                 desc="Rivals first, then partners. They won the ECW tag titles from Lance Storm "
                      "and Chris Candido on June 29, 1998, lost them to the Dudley Boyz in "
                      "October, and took them back in Tokyo on December 13. The second reign "
                      "ended when D-Von Dudley pinned RVD in singles on April 17, 1999."),
            dict(era="ECW &middot; 1996&ndash;2001",
                 name="Bill Alfonso",
                 members="Rob Van Dam, manager Bill Alfonso",
                 desc="RVD turned heel under Alfonso after A Matter of Respect in 1996. Alfonso "
                      "stayed with him through the TV title reign and the Jerry Lynn series."),
            dict(era="WWF &middot; 2001",
                 name="The Alliance",
                 members="ECW and WCW talent under Shane and Stephanie McMahon",
                 desc="The storyline merger of ECW and WCW against the WWF. RVD debuted as an "
                      "invader on Raw on July 9, 2001 and won the Hardcore title at the Invasion "
                      "pay-per-view. The WWF beat The Alliance at Survivor Series 2001."),
            dict(era="WWE &middot; 2003",
                 name="Kane and Rob Van Dam",
                 members="Kane, Rob Van Dam",
                 desc="World Tag Team Champions from a three-way on March 31, 2003 until La "
                      "Resistance beat them at Bad Blood on June 15. They held off the Legion of "
                      "Doom's last title shot together on Raw on May 12."),
            dict(era="Impact &middot; 2020",
                 name="Cancel Culture",
                 members="Rob Van Dam, Joey Ryan, Jake Crist",
                 desc="A short-lived heel group in early 2020. It ended when Impact terminated "
                      "Joey Ryan's contract."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for most of the run, with a few labels that stuck.",
        cards=[
            dict(mono="RV", era="WCW &middot; 1993", name="Robbie V",
                 desc="His WCW name. He debuted on the January 23, 1993 Saturday Night, beat Pat "
                      "Rose, and was gone by May."),
            dict(mono="EC", era="ECW &middot; 1996&ndash;2001", name="The ECW Arena star",
                 desc="The chair surf, the roundhouse kick and the Van Terminator, a corner-to-"
                      "corner missile dropkick he first used on July 16, 2000. A heel under Bill "
                      "Alfonso from 1996 and the 700-day TV champion."),
            dict(mono="MN", era="WWF &middot; 1997 and 2001&ndash;", name="Mr. Monday Night",
                 desc="Jerry Lawler coined it during RVD's 1997 Raw appearances. The name came "
                      "with him when he returned for the 2001 Invasion and stayed for the rest of "
                      "his WWE run."),
            dict(mono="LG", era="2013&ndash;present", name="The legend on short deals",
                 desc="WWE in 2013 and 2014, Impact in 2019 and 2020, AEW in 2023 and 2024, MLW in "
                      "2025 and independent dates in 2026. Hall of Famer since 2021, still taking "
                      "bookings at 55."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="ECW cult hero to WWE Champion, then a long run as a legend who keeps wrestling.",
        rows=[
            dict(year="1990", title="Debut",
                 desc="Trained by The Sheik from 1989 and debuted in 1990, beating Dango Nguyen."),
            dict(year="1993", title="Robbie V in WCW",
                 desc="Debuts January 23 and leaves in May. Ten All Japan tours follow through 1997."),
            dict(year="1996", title="ECW",
                 desc="Debuts at House Party, beating Axl Rotten. Draws with 2 Cold Scorpio for "
                      "the TV title on March 30. Turns heel under Bill Alfonso."),
            dict(year="1997", title="Mr. Monday Night",
                 desc="Beats Lance Storm at Barely Legal on April 13. Appears on Raw, where Jerry "
                      "Lawler names him."),
            dict(year="1998", title="TV champion and tag champion",
                 desc="Beats Bam Bam Bigelow for the TV title on April 4. Wins the tag titles with "
                      "Sabu on June 29 and again in Tokyo on December 13."),
            dict(year="1999", title="The Jerry Lynn match",
                 desc="Loses the tag titles to D-Von Dudley on April 17. Beats Lynn in 26:57 at "
                      "Hardcore Heaven on May 16."),
            dict(year="2000", title="The reign ends",
                 desc="An ankle injury forces him to vacate the TV title after 700 days, on March 4 "
                      "per the title history."),
            dict(year="2001", title="End of ECW, start of WWF",
                 desc="Beats Lynn at Guilty as Charged on January 7. ECW closes in April. Debuts "
                      "on Raw July 9 and wins the Hardcore title at Invasion July 22."),
            dict(year="2002", title="Intercontinental champion",
                 desc="Wins the IC title at WrestleMania X8, unifies the European title in July, "
                      "loses to Triple H at Unforgiven and works the first Elimination Chamber."),
            dict(year="2003", title="Tag champion with Kane",
                 desc="World Tag champions March 31 to June 15. Wins the IC title from Christian "
                      "in a ladder match September 29."),
            dict(year="2004", title="Two more tag titles",
                 desc="World Tag with Booker T in February. WWE Tag with Rey Mysterio in December."),
            dict(year="2005", title="Knee surgery",
                 desc="Tears his ACL and meniscus. Surgery January 27 costs him most of the year."),
            dict(year="2006", title="WWE Champion",
                 desc="Wins Money in the Bank April 2 and beats John Cena at ECW One Night Stand "
                      "June 11. Gets the ECW title June 13. Loses both titles July 3 and 4."),
            dict(year="2007", title="Leaves WWE",
                 desc="Loses a stretcher match to Randy Orton at One Night Stand June 3 and leaves, "
                      "citing burnout."),
            dict(year="2010", title="TNA World Champion",
                 desc="Debuts by beating Sting March 8. Wins the title from AJ Styles April 19. "
                      "Vacated August 10. Wins Monster's Ball at Bound for Glory October 10."),
            dict(year="2012", title="X Division champion",
                 desc="Beats Zema Ion October 14 and holds the title 137 days."),
            dict(year="2013", title="WWE return",
                 desc="Back for Money in the Bank, then loses to Alberto Del Rio at Battleground "
                      "October 6. His last WWE match comes August 29, 2014 against Seth Rollins."),
            dict(year="2019", title="Impact",
                 desc="Returns to the renamed TNA. His last Impact match airs September 22, 2020."),
            dict(year="2021", title="Hall of Fame",
                 desc="Inducted into the WWE Hall of Fame with the Class of 2021."),
            dict(year="2023", title="AEW",
                 desc="Debuts on Dynamite August 2 to Pantera's Walk and faces Jack Perry. Wins a "
                      "four-way on Rampage in April 2024."),
            dict(year="2025", title="Broken heels",
                 desc="Breaks both heels at MLW Battle Riot VII on April 5."),
            dict(year="2026", title="Back in the ring",
                 desc="Returns in Australia in February. Wins a six-man tag at JCW Strangle-Mania "
                      "in Las Vegas on April 18."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents who got the most out of him.",
        cards=[
            dict(name="Jerry Lynn",
                 desc="The series that defined the TV title reign. RVD beat him in a 26:57 "
                      "no-time-limit match at Hardcore Heaven 1999 and again at Guilty as Charged "
                      "2001, ECW's last pay-per-view. When RVD arrived in AEW in 2023, he came to "
                      "challenge Jack Perry on Lynn's behalf."),
            dict(name="Sabu",
                 desc="An early ECW feud that turned into a partnership: two tag title reigns, "
                      "244 days combined."),
            dict(name="Jeff Hardy",
                 desc="Three title matches in WWE: the Hardcore title at Invasion and SummerSlam "
                      "2001, and the ladder match on Raw on July 22, 2002 that folded the "
                      "European title into the Intercontinental title. RVD beat Hardy again on "
                      "the night he won the TNA World title in 2010."),
            dict(name="John Cena",
                 desc="One match carried the whole story. Cena walked into the Hammerstein "
                      "Ballroom as WWE Champion on June 11, 2006 and walked out without the title, "
                      "after Edge's spear and a pin counted by Paul Heyman."),
            dict(name="Edge",
                 desc="RVD beat him at Vengeance 2006. Edge took the WWE Championship back eight "
                      "days later in a triple threat on Raw."),
            dict(name="Randy Orton",
                 desc="The stretcher match at One Night Stand 2007 ended RVD's first WWE run. Orton "
                      "also won the 2013 Money in the Bank ladder match RVD came back for."),
            dict(name="AJ Styles",
                 desc="RVD took the TNA World Heavyweight Championship from Styles on Impact on "
                      "April 19, 2010."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Gaming",
        lead="Small film parts, a long podcast habit and a voice role in a hit game series.",
        rows=[
            dict(when="1995&ndash;", title="Film and television", kind="Screen",
                 desc="Superfights (1995), Bloodmoon (1997), The X-Files and V.I.P. (2000), Black "
                      "Mask 2: City of Masks (2002), Wrong Side of Town (2010) and The Realtor "
                      "(2024), among others."),
            dict(when="2002", title="One of a Kind", kind="Music",
                 desc="Breaking Point wrote his WWE entrance theme on commission and he appears in "
                      "the 2002 music video. A WWE DVD with the same title followed in 2005."),
            dict(when="2008&ndash;", title="RVD Radio and 1 Of A Kind With RVD", kind="Podcast",
                 desc="RVD Radio launched October 8, 2008. His YouTube show, 1 Of A Kind With RVD, "
                      "has run since 2023 and is where he gives most of his career updates."),
            dict(when="2011&ndash;13", title="Saints Row", kind="Game",
                 desc="Voices Bobby in Saints Row: The Third (2011) and Saints Row IV (2013)."),
            dict(when="2000&ndash;", title="WWE and ECW games", kind="Game",
                 desc="A playable character across WWE and ECW games, most recently WWE 2K26."),
        ],
    ),

    # ---------------------------------------------------------------- walk-out theme
    theme=dict(
        kicker="Entrance theme",
        since="WWE &middot; Breaking Point",
        track="One of a Kind",
        artist="Breaking Point",
        meta="Coming of Age &middot; 2001",
        note=("Breaking Point was commissioned to write One of a Kind as his entrance music, and "
              "the song introduced the band to wrestling fans. RVD appears in its 2002 music video. "
              "For his AEW debut on August 2, 2023 he walked out to Pantera's Walk, which WrestleTalk "
              "calls his previous theme. AEW confirmed the rights only that day."),
        source_label="Links only &middot; no player",
        links=[
            dict(svc="Wikipedia", sub="Coming of Age, Breaking Point",
                 href="https://en.wikipedia.org/wiki/Coming_of_Age_(Breaking_Point_album)"),
            dict(svc="WrestleTalk", sub="Walk at the AEW debut",
                 href="https://wrestletalk.com/news/rob-van-dam-late-change-aew-debut/"),
            dict(svc="YouTube", sub="Search the track",
                 href="https://www.youtube.com/results?search_query=Rob+Van+Dam+One+of+a+Kind+Breaking+Point"),
        ],
        lineage=[
            dict(date="2001", title="One of a Kind", who="Breaking Point &middot; WWE"),
            dict(date="2023", title="Walk", who="Pantera &middot; AEW debut", now=True),
        ],
        foot=("Sources: Wikipedia (Coming of Age; the album date is listed as both January 16 and "
              "September 25, 2001) and WrestleTalk, August 5, 2023. No Spotify id was verified, so "
              "the band ships links only."),
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records, with the counting rules that make them true.",
        stats=[
            ("700",  "Days as ECW TV champion"),
            ("3",    "Companies' world titles"),
            ("1",    "PWI 500 rank, 2002"),
        ],
        rows=[
            dict(name="The longest ECW World Television Championship reign",
                 sub="700 days, April 4, 1998 to March 4, 2000, per the published title history. "
                     "WWE.com's Hall of Fame article says 699 days. Either way it is the record "
                     "for the title."),
            dict(name="WWE Champion and ECW Champion at the same time",
                 sub="From June 13 to July 3, 2006 he held both titles. He won the WWE title at "
                     "ECW One Night Stand and was handed the ECW title two nights later."),
            dict(name="World titles in WWE, ECW and TNA",
                 sub="Wikipedia names him one of two wrestlers to hold all three, with Bobby "
                     "Lashley. The ECW title in that count is the 2006 WWE-brand belt."),
            dict(name="WWE Triple Crown and Grand Slam",
                 sub="Wikipedia lists him as the 15th Triple Crown and 7th Grand Slam champion."),
            dict(name="Six Intercontinental Championships",
                 sub="Between WrestleMania X8 in 2002 and Backlash in 2006, plus four Hardcore "
                     "titles and the last European title before it was retired."),
            dict(name="No. 1 in the 2002 PWI 500",
                 sub="Pro Wrestling Illustrated also voted him Most Popular Wrestler in 2001 and "
                     "2002 and Comeback of the Year in 2001 and 2010."),
            dict(name="Halls of Fame",
                 sub="WWE Hall of Fame, Class of 2021, and the ECW Hardcore Hall of Fame, 2022."),
        ],
        footnote=("No career win-loss total appears on this page because none was verified. The "
                  "TV title reign is printed as 700 days with WWE.com's 699 noted beside it."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Official site", v="robvandam.com", href="https://www.robvandam.com/"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Rob_Van_Dam"),
        dict(k="WWE.com", v="Hall of Fame, Class of 2021",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2021/article/rob-van-dam-wwe-hall-of-fame-class-2021"),
        dict(k="Wikipedia", v="ECW One Night Stand 2006",
             href="https://en.wikipedia.org/wiki/ECW_One_Night_Stand_(2006)"),
        dict(k="Wikipedia", v="Hardcore Heaven 1999",
             href="https://en.wikipedia.org/wiki/Hardcore_Heaven_(1999)"),
        dict(k="Wrestling Inc", v="TNA World title win, April 2010",
             href="https://www.wrestlinginc.com/news/2010/04/rob-van-dam-wins-tna-world-title-on-impact-527588"),
        dict(k="Wrestling Headlines", v="Status update, September 22, 2026",
             href="https://wrestlingheadlines.com/rvd-gives-update-on-wrestling-future-potential-run-with-major-promotion/"),
        dict(k="WrestlingNewsSource", v="JCW Strangle-Mania results, April 18, 2026",
             href="https://www.wrestlingnewssource.com/news/98276/JCW-Strangle-Mania-Viva-Las-Violence-Full-Results-And/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/rob-van-dam.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Rob Van Dam still wrestling?",
            a="Yes, part-time. He broke both heels at MLW Battle Riot VII on April 5, 2025, came "
              "back in Australia in February 2026, and teamed with 2 Tuff Tony and Willie Mack to "
              "beat KENTA and The Good Brothers at JCW Strangle-Mania in Las Vegas on <b>April 18, "
              "2026</b>. In September he said he might have three or four more matches before the "
              "end of the year. As of November 9, 2026 nothing is announced.",
            q_ld="Is Rob Van Dam still wrestling in 2026?",
            a_ld="Rob Van Dam wrestles part-time on the independent circuit as of November 9, 2026. "
                 "After breaking both heels at MLW Battle Riot VII in April 2025, he returned in "
                 "Australia in February 2026 and won a six-man tag match at JCW Strangle-Mania in "
                 "Las Vegas on April 18, 2026. In September 2026 he said he might have three or "
                 "four more matches before the end of the year."),
        dict(
            q="How long was Rob Van Dam's ECW Television Championship reign?",
            a="<b>700 days</b> by the published title history: he beat Bam Bam Bigelow on April 4, "
              "1998 in Buffalo and vacated the title on March 4, 2000 after an ankle injury. "
              "WWE.com's Hall of Fame article says 699 days. Both counts make it the longest reign "
              "in the title's history.",
            q_ld="How long was Rob Van Dam's ECW Television Championship reign?",
            a_ld="Rob Van Dam held the ECW World Television Championship for 700 days according to "
                 "the published title history, from April 4, 1998, when he beat Bam Bam Bigelow, "
                 "until he vacated it through injury on March 4, 2000. WWE.com gives the length as "
                 "699 days. It is the longest reign in the title's history."),
        dict(
            q="How did Rob Van Dam win the WWE Championship?",
            a="He won the Money in the Bank ladder match at WrestleMania 22 on April 2, 2006 and "
              "cashed it in against John Cena at ECW One Night Stand on <b>June 11, 2006</b> in the "
              "Hammerstein Ballroom. It was an extreme rules match. Edge speared Cena through a "
              "table, RVD hit the Five-Star Frog Splash, and with the referee down, Paul Heyman ran "
              "in and counted the pin. The match went 20:40.",
            q_ld="How did Rob Van Dam win the WWE Championship?",
            a_ld="Rob Van Dam won the WWE Championship from John Cena at ECW One Night Stand on June "
                 "11, 2006, cashing in the Money in the Bank contract he won at WrestleMania 22. "
                 "Edge speared Cena through a table, Van Dam hit the Five-Star Frog Splash, and Paul "
                 "Heyman counted the pinfall after the referee was knocked out."),
        dict(
            q="Did Rob Van Dam ever hold the original ECW World Heavyweight Championship?",
            a="No. His ECW world title came on <b>June 13, 2006</b>, when Paul Heyman awarded him "
              "the ECW Championship on WWE's revived ECW brand. WWE treats that as the old title "
              "brought back, which is why he is often counted as an ECW world champion. In the "
              "original company he held the TV title and the tag titles with Sabu.",
            q_ld="Did Rob Van Dam ever hold the original ECW World Heavyweight Championship?",
            a_ld="No. Rob Van Dam never held the ECW World Heavyweight Championship in the original "
                 "ECW, which closed in 2001. Paul Heyman awarded him the ECW Championship on June "
                 "13, 2006 on WWE's revived ECW brand, which WWE treats as the same lineage brought "
                 "back. In the original ECW he held the World Television and World Tag Team titles."),
        dict(
            q="Why did Rob Van Dam lose both titles so quickly in 2006?",
            a="He lost the WWE Championship to Edge in a triple threat with John Cena on Raw on "
              "July 3, 2006 and the ECW title to Big Show on July 4, when Paul Heyman turned on "
              "him. WWE suspended him for 30 days that summer. Wikipedia ties the suspension to a "
              "drug possession arrest.",
            q_ld="Why did Rob Van Dam lose the WWE and ECW Championships in July 2006?",
            a_ld="Rob Van Dam lost the WWE Championship to Edge on Raw on July 3, 2006 and the ECW "
                 "Championship to Big Show on July 4, 2006. WWE suspended him for 30 days that "
                 "summer, a suspension Wikipedia links to a drug possession arrest."),
        dict(
            q="Why is Rob Van Dam called Mr. Monday Night?",
            a="Jerry Lawler gave him the name in <b>1997</b>, during the ECW wrestlers' "
              "appearances on Raw. The name followed him back to the WWF in 2001.",
            q_ld="Why is Rob Van Dam called Mr. Monday Night?",
            a_ld="Jerry Lawler coined the nickname Mr. Monday Night for Rob Van Dam in 1997, when "
                 "Van Dam appeared on WWF Raw as part of the ECW crossover. He kept the name after "
                 "joining the WWF in 2001."),
        dict(
            q="When did Rob Van Dam win the TNA World Heavyweight Championship?",
            a="On <b>April 19, 2010</b>, on Impact. He beat Jeff Hardy for the title shot and then "
              "beat AJ Styles for the belt on the same show. The title was vacated on August 10, "
              "2010.",
            q_ld="When did Rob Van Dam win the TNA World Heavyweight Championship?",
            a_ld="Rob Van Dam won the TNA World Heavyweight Championship on April 19, 2010 on TNA "
                 "Impact, beating Jeff Hardy and then AJ Styles. The title was vacated on August "
                 "10, 2010."),
        dict(
            q="Is Rob Van Dam in the WWE Hall of Fame?",
            a="Yes, with the <b>Class of 2021</b>, alongside Kane, Molly Holly, The Great Khali "
              "and Eric Bischoff. He also went into the ECW Hardcore Hall of Fame in 2022.",
            q_ld="Is Rob Van Dam in the WWE Hall of Fame?",
            a_ld="Yes. Rob Van Dam was inducted into the WWE Hall of Fame with the Class of 2021, "
                 "alongside Kane, Molly Holly, The Great Khali and Eric Bischoff. He was also "
                 "inducted into the ECW Hardcore Hall of Fame in 2022."),
        dict(
            q="How many Intercontinental Championships did Rob Van Dam win?",
            a="Six, between WrestleMania X8 in March 2002 and Backlash in April 2006. Three of the "
              "wins came in ladder or cage matches.",
            q_ld="How many Intercontinental Championships did Rob Van Dam win?",
            a_ld="Rob Van Dam won the WWE Intercontinental Championship six times, the first at "
                 "WrestleMania X8 on March 17, 2002 against William Regal and the last at "
                 "Backlash on April 30, 2006."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Robert Szatkowski"),
        dict(label="Born", value="December 18, 1970", sub="Battle Creek, Michigan &middot; age 55"),
        dict(label="Billed from", value="Battle Creek, Michigan",
             sub="also billed from Los Angeles, California"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm &middot; as billed"),
        dict(label="Weight", value="235 lb", sub="107 kg &middot; as billed"),
        dict(label="Trained by", value="The Sheik", sub="from 1989"),
        dict(label="Debut", value="1990", sub="beat Dango Nguyen"),
        dict(label="Last match", value="April 18, 2026",
             sub="W, six-man tag, JCW Strangle-Mania, Las Vegas"),
        dict(label="Finishers", value="Five-Star Frog Splash &middot; Van Terminator",
             sub="plus the chair surf and the roundhouse kick"),
        dict(label="World titles", value="3",
             sub="WWE + ECW (WWE brand, 2006) + TNA"),
        dict(label="Hall of Fame", value="Class of 2021"),
        dict(label="Also known as", value="RVD &middot; Mr. Monday Night &middot; Robbie V"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1970-12-18",
    bornplace="Battle Creek, Michigan, USA",
    nationality="United States",
    height_cm=183,
    weight_kg=107,
    ld=dict(
        alternateName=["RVD", "Robert Szatkowski", "Mr. Monday Night", "Robbie V"],
        award=["WWE Championship (1 reign, 2006)",
               "ECW Championship on WWE's ECW brand (1 reign, 2006)",
               "TNA World Heavyweight Championship (1 reign, 2010)",
               "ECW World Television Championship (1 reign, 700 days, 1998-2000)",
               "ECW World Tag Team Championship (2 reigns, with Sabu)",
               "WWE Intercontinental Championship (6 reigns)",
               "WWF/WWE Hardcore Championship (4 reigns)",
               "WWE European Championship (1 reign)",
               "World Tag Team Championship (2 reigns, with Kane and Booker T)",
               "WWE Tag Team Championship (1 reign, with Rey Mysterio)",
               "TNA X Division Championship (1 reign)",
               "Money in the Bank (2006)",
               "WWE Hall of Fame (Class of 2021)"],
        knowsAbout=["Professional wrestling", "Extreme Championship Wrestling", "WWE",
                    "TNA Wrestling"],
        description="Rob Van Dam is an American professional wrestler and WWE Hall of Famer "
                    "(Class of 2021). He held the ECW World Television Championship for 700 days "
                    "from 1998 to 2000, won the WWE Championship from John Cena at ECW One Night "
                    "Stand in 2006 and was awarded the ECW Championship on WWE's revived ECW brand "
                    "two days later, and won the TNA World Heavyweight Championship in 2010. As of "
                    "November 2026 he wrestles part-time on the independent circuit.",
        sameAs=["https://en.wikipedia.org/wiki/Rob_Van_Dam",
                "https://www.robvandam.com/"],
    ),
)
