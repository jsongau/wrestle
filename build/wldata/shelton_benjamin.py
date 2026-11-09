# -*- coding: utf-8 -*-
"""Shelton Benjamin - dossier data.

Compiled November 9, 2026, FROM data/shelton-benjamin.md (every claim is sourced
there). New page: there was no old page to harvest. Status was searched, not
recalled: as of 2026-11-09 he is an active AEW wrestler in The Hurt Syndicate.
His most recent documented match was a tag win with Bobby Lashley, taped
October 28, 2026 in St. Louis and aired on Collision on October 31 (PWTorch,
Wrazzlin).

Sections and deliberate omissions:
  * Slot 10 is "feats": the THQ Superstar Challenge record, the 244-day IC
    reign, five Money in the Bank ladder matches, the Observer and PWI honors.
  * No Signature section: no sourced star ratings exist for his matches.
  * No walk-out theme band: no entrance-theme credit was verified this pass.
  * No x_url / ig_url: handles not verified, omitted rather than guessed.
  * No ROH World Championship match: the brief asked for one, but Wikipedia
    names none, a 2012 ROH results list shows only tag matches, and searches
    found none. It is left out rather than invented.
  * No career win-loss total: none verified. record.total is the honest row count.
  * Chris Benoit appears only as a plain-text name in the WrestleMania 21 Money
    in the Bank row (the generator never links him). That match is the
    career-defining moment of Benjamin's singles run.
  * NOAH matches are filed under IND (no NOAH promo chip exists in dossier.css).
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    # ---- WWE, first run (2002-2010). ECW-brand matches are WWE matches.
    dict(result="W", date="2002-07-29", promo="WWE", landmark=True,
         event="Sunday Night Heat", opponent="Justin Credible",
         stip="Singles. WWE television debut", title=""),
    dict(result="W", date="2003-02-06", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Los Guerreros",
         stip="Tag, with Charlie Haas as Team Angle. First WWE title",
         title="WWE Tag Team Championship"),
    dict(result="W", date="2003-03-30", promo="WWE", type="tag", landmark=True,
         event="WrestleMania XIX", opponent="Los Guerreros and a third team",
         stip="Triple threat tag, with Charlie Haas. Retained at his first WrestleMania",
         title="WWE Tag Team Championship"),
    dict(result="L", date="2003-05-18", promo="WWE", type="tag",
         event="Judgment Day", opponent="Eddie Guerrero & Tajiri",
         stip="Ladder match, with Charlie Haas", title="WWE Tag Team Championship"),
    dict(result="W", date="2003-07-03", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="Eddie Guerrero & Tajiri",
         stip="Tag, with Charlie Haas, now The World's Greatest Tag Team. Second reign",
         title="WWE Tag Team Championship"),
    dict(result="L", date="2003-09-18", promo="WWE", type="tag",
         event="SmackDown", opponent="Los Guerreros",
         stip="Tag, with Charlie Haas. Benjamin had a legitimate knee injury",
         title="WWE Tag Team Championship"),
    dict(result="L", date="2004-03-14", promo="WWE", type="tag",
         event="WrestleMania XX", opponent="The fatal four-way field",
         stip="Fatal four-way tag, with Charlie Haas", title="WWE Tag Team Championship"),
    dict(result="W", date="2004-04-18", promo="WWE", landmark=True,
         event="Backlash", opponent="Ric Flair",
         stip="Singles. Weeks after the draft to Raw", title=""),
    dict(result="L", date="2004-06-13", promo="WWE",
         event="Bad Blood", opponent="Randy Orton",
         stip="Singles", title=""),
    dict(result="W", date="2004-10-19", promo="WWE", landmark=True,
         event="Taboo Tuesday", opponent="Chris Jericho",
         stip="Singles. First Intercontinental title", title="WWE Intercontinental Championship"),
    dict(result="L", date="2005-04-03", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 21", opponent="Edge, Chris Jericho, Christian, Kane & Chris Benoit",
         stip="The first Money in the Bank ladder match. The ladder-run clothesline on Jericho. Edge won",
         title="Money in the Bank"),
    dict(result="L", date="2005-06-20", promo="WWE",
         event="Raw", opponent="Carlito",
         stip="Singles. Ended a 244-day reign", title="WWE Intercontinental Championship"),
    dict(result="W", date="2006-02-20", promo="WWE", landmark=True,
         event="Raw", opponent="Ric Flair",
         stip="Singles, with Momma in his corner. Second reign", title="WWE Intercontinental Championship"),
    dict(result="L", date="2006-04-02", promo="WWE", type="tag",
         event="WrestleMania 22", opponent="Rob Van Dam, Ric Flair, Finlay, Matt Hardy, Bobby Lashley & others",
         stip="Money in the Bank ladder match. Rob Van Dam won", title="Money in the Bank"),
    dict(result="W", date="2006-05-15", promo="WWE", type="tag", landmark=True,
         event="Raw", opponent="Rob Van Dam",
         stip="Tornado tag. Pinned Van Dam for his third reign", title="WWE Intercontinental Championship"),
    dict(result="L", date="2006-06-25", promo="WWE", type="tag",
         event="Vengeance", opponent="Johnny Nitro and a third man",
         stip="Triple threat", title="WWE Intercontinental Championship"),
    dict(result="L", date="2008-03-30", promo="WWE", type="tag",
         event="WrestleMania XXIV", opponent="CM Punk, Chris Jericho, Mr. Kennedy, Carlito, MVP & John Morrison",
         stip="Money in the Bank ladder match. CM Punk won", title="Money in the Bank"),
    dict(result="W", date="2008-07-20", promo="WWE", landmark=True,
         event="The Great American Bash", opponent="Matt Hardy",
         stip="Singles. Only US title reign", title="WWE United States Championship"),
    dict(result="L", date="2009-03-20", promo="WWE",
         event="SmackDown", opponent="MVP",
         stip="Singles. Ended a 240-day reign", title="WWE United States Championship"),
    dict(result="L", date="2009-04-05", promo="WWE", type="tag",
         event="WrestleMania 25", opponent="CM Punk, Kane, Mark Henry, MVP, Kofi Kingston, Christian & Finlay",
         stip="Money in the Bank ladder match. CM Punk won again", title="Money in the Bank"),
    dict(result="L", date="2009-12-13", promo="WWE", landmark=True,
         event="TLC", opponent="Christian",
         stip="Ladder match on WWE's ECW brand", title="ECW Championship"),
    dict(result="L", date="2010-03-28", promo="WWE", type="tag",
         event="WrestleMania XXVI", opponent="Jack Swagger, Christian, Dolph Ziggler, Kane, MVP, Matt Hardy, Evan Bourne, Drew McIntyre & Kofi Kingston",
         stip="Money in the Bank ladder match, his fifth. Jack Swagger won", title="Money in the Bank"),
    # ---- Independents, ROH, NJPW, NOAH (2010-2016)
    dict(result="W", date="2010-07-31", promo="IND", landmark=True,
         event="WWC, Puerto Rico", opponent="Ray Gonzalez",
         stip="Singles. First singles title outside WWE", title="WWC Universal Heavyweight Championship"),
    dict(result="L", date="2010-09-11", promo="ROH", type="tag",
         event="Glory By Honor IX", opponent="Kings of Wrestling",
         stip="Tag, with Charlie Haas. ROH debut", title=""),
    dict(result="W", date="2011-04-01", promo="ROH", type="tag", landmark=True,
         event="Honor Takes Center Stage", opponent="Kings of Wrestling",
         stip="Tag, with Charlie Haas. Ended the Kings' 363-day reign",
         title="ROH World Tag Team Championship"),
    dict(result="L", date="2011-12-23", promo="ROH", type="tag",
         event="Final Battle 2011", opponent="The Briscoe Brothers",
         stip="Tag, with Charlie Haas", title="ROH World Tag Team Championship"),
    dict(result="W", date="2012-01-04", promo="NJPW", type="tag", landmark=True,
         event="Wrestle Kingdom VI", opponent="Masato Tanaka & Yujiro Takahashi",
         stip="Tag, with MVP. NJPW debut", title=""),
    dict(result="W", date="2012-01-20", promo="ROH", type="tag",
         event="The Homecoming 2012", opponent="Adam Cole & Kyle O'Reilly",
         stip="Tag, with Charlie Haas", title=""),
    dict(result="L", date="2012-03-04", promo="ROH", type="tag",
         event="10th Anniversary Show", opponent="Kenny King & Rhett Titus",
         stip="Tag, with Charlie Haas", title=""),
    dict(result="L", date="2012-03-31", promo="ROH", type="tag",
         event="Showdown in the Sun, Night 2", opponent="The Briscoe Brothers",
         stip="Tag, with Charlie Haas", title="ROH World Tag Team Championship"),
    dict(result="W", date="2012-05-12", promo="ROH", type="tag", landmark=True,
         event="Border Wars", opponent="The Briscoe Brothers",
         stip="Fight Without Honor, with Charlie Haas. Second reign",
         title="ROH World Tag Team Championship"),
    dict(result="L", date="2012-06-24", promo="ROH", type="tag",
         event="Best in the World 2012", opponent="Kenny King & Rhett Titus",
         stip="Tag, with Charlie Haas", title="ROH World Tag Team Championship"),
    dict(result="L", date="2013-01-04", promo="NJPW",
         event="Wrestle Kingdom 7", opponent="Masato Tanaka",
         stip="Singles", title="NEVER Openweight Championship"),
    dict(result="L", date="2013-05-03", promo="NJPW", landmark=True,
         event="Wrestling Dontaku 2013", opponent="Shinsuke Nakamura",
         stip="Singles", title="IWGP Intercontinental Championship"),
    dict(result="L", date="2013-09-29", promo="NJPW",
         event="Destruction", opponent="Shinsuke Nakamura",
         stip="Singles. Second shot", title="IWGP Intercontinental Championship"),
    dict(result="L", date="2014-03-23", promo="NJPW",
         event="New Japan Cup", opponent="Bad Luck Fale",
         stip="Semifinal", title="New Japan Cup"),
    dict(result="L", date="2015-07-18", promo="IND",
         event="Pro Wrestling NOAH", opponent="Takashi Sugiura",
         stip="Grudge match", title=""),
    dict(result="L", date="2016-06-12", promo="IND",
         event="Pro Wrestling NOAH", opponent="Go Shiozaki",
         stip="Singles", title="GHC Heavyweight Championship"),
    # ---- WWE, return (2017-2023)
    dict(result="W", date="2020-07-20", promo="WWE", landmark=True,
         event="Raw", opponent="R-Truth",
         stip="MVP and Bobby Lashley helped. Joined The Hurt Business", title="WWE 24/7 Championship"),
    dict(result="W", date="2020-08-17", promo="WWE",
         event="Raw", opponent="24/7 scramble",
         stip="Two more reigns on the same night", title="WWE 24/7 Championship"),
    dict(result="W", date="2020-12-20", promo="WWE", type="tag", landmark=True,
         event="TLC", opponent="The New Day",
         stip="Tag, with Cedric Alexander", title="WWE Raw Tag Team Championship"),
    dict(result="L", date="2021-03-15", promo="WWE", type="tag",
         event="Raw", opponent="The New Day",
         stip="Tag, with Cedric Alexander. Ended an 85-day reign", title="WWE Raw Tag Team Championship"),
    dict(result="L", date="2022-08-08", promo="WWE",
         event="Main Event (taping)", opponent="Cedric Alexander",
         stip="Singles. Ended The Hurt Business partnership", title=""),
    # ---- Independents and AEW (2024-present)
    dict(result="W", date="2024-05-16", promo="IND",
         event="Prestige Wrestling", opponent="Tom Lawlor",
         stip="Singles. First match after the WWE release", title=""),
    dict(result="W", date="2024-10-16", promo="AEW", landmark=True,
         event="Dynamite", opponent="Lio Rush",
         stip="Singles. AEW in-ring debut", title=""),
    dict(result="W", date="2024-10-23", promo="AEW",
         event="Dynamite", opponent="Sammy Guevara", stip="Singles", title=""),
    dict(result="L", date="2024-10-30", promo="AEW",
         event="Dynamite", opponent="Swerve Strickland",
         stip="Singles. First AEW loss", title=""),
    dict(result="W", date="2024-11-16", promo="AEW",
         event="Collision", opponent="Komander", stip="Singles", title=""),
    dict(result="W", date="2024-11-27", promo="AEW",
         event="Dynamite", opponent="Mark Briscoe", stip="Singles", title=""),
    dict(result="L", date="2024-12-04", promo="AEW",
         event="Dynamite", opponent="Kyle Fletcher", stip="Singles", title=""),
    dict(result="W", date="2024-12-18", promo="AEW",
         event="Dynamite", opponent="The Beast Mortos", stip="Singles", title=""),
    dict(result="L", date="2024-12-21", promo="AEW",
         event="Collision", opponent="Daniel Garcia", stip="Singles", title=""),
    dict(result="L", date="2024-12-25", promo="AEW",
         event="Dynamite", opponent="Kazuchika Okada", stip="Singles", title=""),
    dict(result="W", date="2025-01-01", promo="AEW", type="tag",
         event="Dynamite", opponent="Max Caster & Anthony Bowens",
         stip="Tag, with Bobby Lashley", title=""),
    dict(result="W", date="2025-01-22", promo="AEW", type="tag", landmark=True,
         event="Dynamite", opponent="Private Party",
         stip="Tag, with Bobby Lashley", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-02-12", promo="AEW", type="tag",
         event="Dynamite", opponent="The Gunns",
         stip="Tag, with Bobby Lashley", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-03-09", promo="AEW", type="tag",
         event="Revolution", opponent="The Outrunners",
         stip="Tag, with Bobby Lashley", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-04-06", promo="AEW", type="tag",
         event="Dynasty", opponent="Big Bill & Bryan Keith",
         stip="Tag, with Bobby Lashley", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-05-25", promo="AEW", type="tag",
         event="Double or Nothing", opponent="Sons of Texas (Dustin Rhodes & Sammy Guevara)",
         stip="Tag, with Bobby Lashley", title="AEW World Tag Team Championship"),
    dict(result="W", date="2025-07-12", promo="AEW", type="tag",
         event="All In", opponent="JetSpeed & The Patriarchy",
         stip="Three-way tag, with Bobby Lashley", title="AEW World Tag Team Championship"),
    dict(result="L", date="2025-08-24", promo="AEW", type="tag", landmark=True,
         event="Forbidden Door", opponent="Brodido & FTR",
         stip="Three-way tag, with Bobby Lashley. Ended a 214-day reign",
         title="AEW World Tag Team Championship"),
    dict(result="L", date="2025-09-10", promo="AEW",
         event="Dynamite", opponent="Ricochet", stip="Singles", title=""),
    dict(result="L", date="2025-09-20", promo="AEW", type="tag",
         event="All Out", opponent="The Demand",
         stip="Trios, with Bobby Lashley & MVP. The group's first babyface match", title=""),
    dict(result="W", date="2025-10-07", promo="AEW", type="tag",
         event="Dynamite", opponent="The Demand",
         stip="Trios Street Fight, with Bobby Lashley & MVP", title=""),
    dict(result="W", date="2025-10-18", promo="AEW", type="tag",
         event="WrestleDream", opponent="The Demand",
         stip="Tornado trios, with Bobby Lashley & MVP. Earned a trios title shot", title=""),
    dict(result="L", date="2025-10-22", promo="AEW", type="tag",
         event="Dynamite", opponent="The Opps",
         stip="Trios, with Bobby Lashley & MVP", title="AEW World Trios Championship"),
    dict(result="W", date="2025-11-19", promo="AEW",
         event="Dynamite", opponent="Mike Bailey", stip="Singles", title=""),
    dict(result="L", date="2026-01-07", promo="AEW",
         event="Dynamite", opponent="Jon Moxley",
         stip="Continental Championship Eliminator", title=""),
    dict(result="W", date="2026-05-24", promo="AEW", type="tag",
         event="Double or Nothing", opponent="Ricochet's team",
         stip="Stadium Stampede, on Chris Jericho's team", title=""),
    dict(result="W", date="2026-06-20", promo="AEW", type="tag",
         event="Collision", opponent="Warren Johnson & Zack Mason",
         stip="Tag, with Bobby Lashley", title=""),
    dict(result="W", date="2026-08-30", promo="AEW", type="tag",
         event="All In, Buy In", opponent="Shane Taylor Promotions",
         stip="Eight-man tag, with Bobby Lashley and Boom & Doom", title=""),
    dict(result="W", date="2026-10-28", promo="AEW", type="tag",
         event="Collision, St. Louis", opponent="Aaron Solo & Nick Comoroto",
         stip="Tag, with Bobby Lashley. Taped October 28, aired October 31; most recent documented match",
         title=""),
]

DATA = dict(
    slug="shelton-benjamin",
    name="Shelton Benjamin",
    realname="Shelton James Benjamin",
    epithet="The Gold Standard",
    hook="Record, Titles & Ladders",
    art="shelton-benjamin",

    meta_desc=("Shelton Benjamin: two-time NCAA All-American at Minnesota, Brock Lesnar's training "
               "partner, three-time Intercontinental Champion, five Money in the Bank ladder "
               "matches, ROH and AEW tag champion. The full sourced record."),
    og_desc=("From the Minnesota wrestling room to the World's Greatest Tag Team, three IC titles, "
             "five Money in the Bank ladders and AEW gold with Bobby Lashley."),
    tw_desc="Shelton Benjamin: 3 IC titles, 5 MITB ladders, tag gold in WWE, ROH and AEW. The sourced record.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="2000",
    height_imp="6&#8242;2&#8243;",
    weight_lb="248",
    vitals_tagline="The Gold Standard",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="AEW", title="AEW", sub="Official site", tag="Visit",
             href="https://www.allelitewrestling.com/"),
        dict(ic="WWE", title="WWE Alumni Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/shelton-benjamin"),
        dict(ic="MITB", title="The First Money in the Bank", sub="ESPN oral history", tag="Read",
             href="https://africa.espn.com/wwe/story/_/id/34167429/wwe-money-bank-making-first-wwe-money-bank-match"),
        dict(ic="2K", title="WWE 2K", sub="In WWE games since 2003", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Two-time NCAA All-American &middot; Team Angle &middot; three IC titles &middot; tag gold in WWE, ROH and AEW",
    hero_tag="Orangeburg, South Carolina &middot; <em>University of Minnesota &middot; WWE "
             "2000&ndash;2010, ROH, NJPW, NOAH, WWE 2017&ndash;2023, AEW 2024&ndash;present</em>",
    now_label="NOW",
    now_bold="AEW, The Hurt Syndicate",
    now_tail=(" &middot; teams with Bobby Lashley under MVP; signed an AEW extension in early "
              "2026 and most recently beat Aaron Solo &amp; Nick Comoroto on the October 31, 2026 Collision"),
    hstats=[
        dict(value="3",   x=True,  label="Intercontinental Titles"),
        dict(value="5",   x=False, label="Money in the Bank Ladders"),
        dict(value="244", x=False, label="Day IC Title Reign"),
        dict(value="2",   x=True,  label="NCAA All-American"),
    ],
    ghost_link="From Lesnar's training partner to the ladder-run clothesline",
    vlabel="Est. 2000 &middot; Orangeburg, South Carolina",
    mono="SB",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Shelton Benjamin</b> was a decorated amateur long before WWE knew his name. At "
        "Orangeburg-Wilkinson High School in South Carolina he went 122&ndash;10 and won two state "
        "heavyweight titles. He won the NJCAA heavyweight title for Lassen Community College in "
        "1996, then transferred to the University of Minnesota. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">NCAA All-American at Minnesota: 5th in 1997, 3rd in 1998</span></span>'
        "He was an All-American twice there, fifth at the 1997 NCAA tournament and third in 1998. "
        "After graduating he stayed on as an assistant coach. His roommate and training partner "
        "in that room was Brock Lesnar.",

        "WWE signed him on January 10, 2000 and sent him to Ohio Valley Wrestling. Jim Cornette "
        "paired him with Lesnar as the Minnesota Stretching Crew, and they held the OVW Southern "
        "Tag Team title three times in 2001. His main-roster break came on December 26, 2002, "
        "when Kurt Angle put him with Charlie Haas as Team Angle. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Feb 6, 2003</span>'
        '<span class="pull-cap">Benjamin and Haas beat Los Guerreros for the WWE Tag Team title</span></span>'
        "Six weeks later, on February 6, 2003, they beat Los Guerreros for the WWE Tag Team "
        "Championship. They lost it, won it back as The World's Greatest Tag Team, and lost it "
        "again in September 2003 after Benjamin hurt his knee.",

        "The 2004 draft sent him to Raw, where he beat Ric Flair at Backlash and Chris Jericho for "
        "the Intercontinental title at Taboo Tuesday on October 19, 2004. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">244</span>'
        '<span class="pull-cap">days as Intercontinental Champion, October 2004 to June 2005</span></span>'
        "That reign lasted 244 days, the longest IC reign of the century until Gunther passed it in "
        "2023. In the middle of it came WrestleMania 21 and the first Money in the Bank ladder "
        "match. He ran up a ladder set up as a ramp and clotheslined Jericho "
        "off another one. He won the IC title twice more in 2006 and the United States title from "
        "Matt Hardy at The Great American Bash on July 20, 2008.",

        "One point needs care. Benjamin is remembered for Money in the Bank, but he never won it. "
        "He was in five of the six ladder matches held at WrestleMania from 2005 to 2010, every one "
        "but 2007, when Jeff Hardy beat him in the qualifier. Edge, Rob Van Dam, CM Punk twice and "
        "Jack Swagger took the briefcases. His only ladder match for a title, against Christian for "
        "the ECW Championship at TLC in December 2009, was a loss too.",

        "WWE released him on April 22, 2010. Over the next six years he won the ROH World Tag Team "
        "Championship twice with Haas, debuted in New Japan at Wrestle Kingdom VI with MVP, joined "
        "Suzuki-gun, and twice challenged Shinsuke Nakamura for the IWGP Intercontinental title. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">WWE 24/7 Championship reigns, all in summer 2020</span></span>'
        "He came back to WWE in August 2017. In July 2020 MVP and Bobby Lashley brought him into "
        "The Hurt Business by helping him win the 24/7 title, which he held three times. He and "
        "Cedric Alexander won the Raw Tag Team title from The New Day at TLC 2020. WWE let him go "
        "again on September 21, 2023.",

        "He signed with AEW in 2024 and rejoined MVP and Lashley as The Hurt Syndicate. Benjamin "
        "and Lashley won the AEW World Tag Team Championship from Private Party on January 22, "
        "2025 and held it 214 days. As of November 9, 2026 he is active on AEW television, mostly "
        "on Collision, where he and Lashley beat Aaron Solo and Nick Comoroto on the October 31 "
        "episode.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Verified ledger",
        promo_order=["WWE", "ROH", "NJPW", "AEW", "IND"],
        promo_labels={"WWE": "WWE", "ROH": "ROH", "NJPW": "NJPW", "AEW": "AEW",
                      "IND": "Indies &amp; NOAH"},
        stats=[
            ("3&times;", "IC titles"),
            ("2&times;", "WWE tag titles"),
            ("2&times;", "ROH tag titles"),
            ("5",        "MITB ladder matches"),
            ("214",      "Day AEW tag reign"),
            ("2026",     "Most recent match"),
        ],
        lead=("Every row here is sourced in the research file, from the 2002 Heat debut to a "
              "Collision tag win taped October 28, 2026. It is a documented subset, not a career "
              "count, and no career win&ndash;loss total is printed because none was verified. "
              "ECW-brand matches are filed under WWE, and his NOAH matches sit with the indies. "
              "Money in the Bank ladder matches are tagged as multi-person. Turn spoilers on to "
              "see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",   "Intercontinental reigns"),
            ("244", "Longest IC reign (days)"),
            ("4",   "Promotions with tag gold"),
            ("4",   "OVW tag reigns"),
        ],
        lead=("Tag gold in OVW, WWE, ROH and AEW, three Intercontinental reigns and a United "
              "States title. No world title, and no Money in the Bank briefcase."),
        rows=[
            dict(ic="IC", name="WWE Intercontinental Championship", count="3",
                 sub="October 19, 2004, beat Chris Jericho at Taboo Tuesday &middot; <b>244 days</b>, "
                     "lost to Carlito on June 20, 2005 &middot; February 20, 2006, beat Ric Flair, "
                     "lost to Rob Van Dam at Backlash &middot; May 15, 2006, pinned Van Dam in a "
                     "tornado tag, lost to Johnny Nitro at Vengeance on June 25, 2006"),
            dict(ic="TT", name="WWE Tag Team Championship", count="2",
                 sub="With Charlie Haas &middot; February 6, 2003, beat Los Guerreros, lost a ladder "
                     "match to Eddie Guerrero &amp; Tajiri at Judgment Day &middot; July 3, 2003, "
                     "beat Guerrero &amp; Tajiri, lost to Los Guerreros on September 18, 2003. WWE "
                     "now folds this SmackDown title into the Raw tag lineage, so some lists count "
                     "three Raw tag reigns"),
            dict(ic="US", name="WWE United States Championship", count="1",
                 sub="July 20, 2008, beat Matt Hardy at The Great American Bash &middot; "
                     "<b>240 days</b>, lost to MVP on March 20, 2009"),
            dict(ic="RT", name="WWE Raw Tag Team Championship", count="1",
                 sub="With Cedric Alexander &middot; December 20, 2020, beat The New Day at TLC "
                     "&middot; 85 days, lost back to The New Day on March 15, 2021"),
            dict(ic="24", name="WWE 24/7 Championship", count="3",
                 sub="July 20, 2020, from R-Truth with MVP and Lashley's help &middot; two more "
                     "reigns on Raw on August 17, 2020"),
            dict(ic="R", name="ROH World Tag Team Championship", count="2",
                 sub="With Charlie Haas &middot; April 1, 2011, beat the Kings of Wrestling at "
                     "Honor Takes Center Stage, lost to the Briscoe Brothers at Final Battle 2011 "
                     "&middot; May 12, 2012, beat the Briscoes at Border Wars, lost to Kenny King "
                     "&amp; Rhett Titus at Best in the World on June 24, 2012"),
            dict(ic="A", name="AEW World Tag Team Championship", count="1",
                 sub="With Bobby Lashley &middot; January 22, 2025, beat Private Party &middot; "
                     "<b>214 days</b>, five defenses, lost to Brodido at Forbidden Door on "
                     "August 24, 2025"),
            dict(ic="O", name="OVW Southern Tag Team Championship", count="4",
                 sub="Three with Brock Lesnar in 2001, one with Redd Dogg Begnaud on July 17, 2002"),
            dict(ic="P", name="WWC Universal and MWF Heavyweight Championships", count="2",
                 sub="WWC: July 31, 2010, beat Ray Gonz&aacute;lez, lost to Carlito on November 27 "
                     "&middot; MWF: March 9 to June 4, 2011"),
            dict(ic="&#9733;", name="Tournaments and awards", count="4",
                 sub="2015 Danny Davis Invitational with Haas &middot; PWI Tag Team of the Year "
                     "2003 with Haas &middot; Observer Most Underrated 2005&ndash;2007 &middot; "
                     "2020 Slammy, Trash Talker of the Year"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Five groups and teams, two of them built by MVP.",
        cards=[
            dict(era="OVW &middot; 2000&ndash;2002",
                 name="The Minnesota Stretching Crew",
                 members="Shelton Benjamin, Brock Lesnar",
                 desc="Jim Cornette's name for the two Minnesota wrestlers. Three OVW Southern Tag "
                      "Team reigns in 2001."),
            dict(era="WWE &middot; 2002&ndash;2004, 2006&ndash;2007",
                 name="Team Angle / The World's Greatest Tag Team",
                 members="Shelton Benjamin, Charlie Haas; Kurt Angle as mentor until June 2003",
                 desc="Two WWE Tag Team title reigns in 2003 and PWI's Tag Team of the Year. Renamed "
                      "after Angle cut them loose, and reunited in December 2006."),
            dict(era="ROH &middot; 2010&ndash;2013",
                 name="Haas and Benjamin in ROH",
                 members="Shelton Benjamin, Charlie Haas",
                 desc="The same team, two ROH World Tag Team title reigns and a long series with "
                      "the Briscoe Brothers."),
            dict(era="WWE &middot; 2020&ndash;2022",
                 name="The Hurt Business",
                 members="MVP, Bobby Lashley, Shelton Benjamin, Cedric Alexander",
                 desc="Benjamin joined on July 20, 2020 with a 24/7 title win. He and Alexander held "
                      "the Raw Tag Team title for 85 days."),
            dict(era="AEW &middot; 2024&ndash;present",
                 name="The Hurt Syndicate",
                 members="Shelton Benjamin, Bobby Lashley, MVP; MJF in 2025",
                 desc="The Hurt Business rebuilt in AEW. Benjamin and Lashley held the AEW World Tag "
                      "Team Championship for 214 days in 2025."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name the whole way, with four presentations.",
        cards=[
            dict(mono="AM", era="1991&ndash;1999", name="The amateur",
                 desc="Two South Carolina state titles, an NJCAA title, and two NCAA All-American "
                      "finishes at Minnesota, where he trained Brock Lesnar."),
            dict(mono="TA", era="WWE &middot; 2002&ndash;2006", name="Team Angle's athlete",
                 desc="The tag specialist who became an Intercontinental Champion and the "
                      "Money in the Bank highlight reel."),
            dict(mono="GS", era="WWE &middot; 2007&ndash;2010", name="The Gold Standard",
                 desc="The ECW and SmackDown heel who won the United States title "
                      "from Matt Hardy."),
            dict(mono="SX", era="NJPW &middot; 2012&ndash;2015", name="Shelton X Benjamin",
                 desc="The Suzuki-gun name in New Japan and NOAH, with MVP as Black Dynamite in "
                      "2012."),
            dict(mono="HB", era="WWE and AEW &middot; 2020&ndash;present", name="The Hurt Business veteran",
                 desc="The quiet enforcer next to MVP and Bobby Lashley, a 2025 AEW tag champion."
                      ""),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Wrestling room, OVW, two WWE runs, Japan, ROH and AEW.",
        rows=[
            dict(year="1993&ndash;94", title="State champion",
                 desc="Wins two 4A heavyweight titles for Orangeburg-Wilkinson High School and "
                      "finishes 122-10."),
            dict(year="1996", title="NJCAA champion",
                 desc="Wins the heavyweight title for Lassen Community College after a bronze in "
                      "1995."),
            dict(year="1997&ndash;98", title="Minnesota All-American",
                 desc="Places fifth and third at the NCAA tournament, then coaches at Minnesota "
                      "and trains Brock Lesnar."),
            dict(year="2000&ndash;02", title="OVW",
                 desc="Signs on January 10, 2000, wins the OVW Southern Tag title four times, and "
                      "debuts on Heat on July 29, 2002."),
            dict(year="2003", title="Team Angle",
                 desc="Wins the WWE Tag Team title twice with Charlie Haas and keeps it at "
                      "WrestleMania XIX."),
            dict(year="2004", title="Intercontinental Champion",
                 desc="Moves to Raw, beats Ric Flair at Backlash and wins the IC title from Chris "
                      "Jericho on October 19."),
            dict(year="2005", title="The first Money in the Bank",
                 desc="Runs up a ladder to clothesline Chris Jericho at WrestleMania 21 and loses the IC "
                      "title to Carlito after 244 days."),
            dict(year="2006", title="Two more IC reigns",
                 desc="Beats Ric Flair in February and pins Rob Van Dam in May, then loses the "
                      "belt to Johnny Nitro at Vengeance."),
            dict(year="2007&ndash;08", title="The Gold Standard",
                 desc="Moves to ECW in November 2007 and beats Matt Hardy for the US title on "
                      "July 20, 2008."),
            dict(year="2009", title="ECW title ladder match",
                 desc="Loses the US title to MVP in March and the TLC ladder match to Christian in "
                      "December."),
            dict(year="2010", title="Fifth MITB, then released",
                 desc="Competes in his fifth Money in the Bank ladder match and is released on "
                      "April 22."),
            dict(year="2011&ndash;12", title="ROH tag champion",
                 desc="Wins the ROH World Tag Team title twice with Haas and debuts in NJPW at "
                      "Wrestle Kingdom VI."),
            dict(year="2013&ndash;14", title="Suzuki-gun",
                 desc="Joins Suzuki-gun and challenges Shinsuke Nakamura twice for the IWGP "
                      "Intercontinental title."),
            dict(year="2015&ndash;16", title="NOAH",
                 desc="Reaches the Global League final and challenges Go Shiozaki for the GHC "
                      "Heavyweight title, then tears a rotator cuff."),
            dict(year="2017", title="WWE return",
                 desc="Re-signs in August and teams with Chad Gable on SmackDown."),
            dict(year="2020", title="The Hurt Business",
                 desc="Joins MVP and Lashley on July 20 with a 24/7 title win and wins the Raw Tag "
                      "title with Cedric Alexander at TLC."),
            dict(year="2022&ndash;23", title="End of the second run",
                 desc="Loses to Alexander on August 8, 2022 and is released on September 21, 2023."),
            dict(year="2024", title="AEW",
                 desc="Rejoins MVP as The Hurt Syndicate and wins his first AEW match over Lio Rush "
                      "on October 16."),
            dict(year="2025", title="AEW tag champion",
                 desc="Holds the AEW World Tag Team title with Lashley from January 22 to "
                      "August 24."),
            dict(year="2026", title="Still on Collision",
                 desc="Signs an extension, wins the Stadium Stampede on May 24 and the All In Buy "
                      "In on August 30, and is active as of November."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The opponents his record keeps returning to.",
        cards=[
            dict(name="Los Guerreros",
                 desc="Four tag title changes in 2003. Team Angle took the belts from Eddie and "
                      "Chavo Guerrero in February, and Los Guerreros took them back in September."),
            dict(name="Ric Flair",
                 desc="Benjamin beat him at Backlash 2004 and again on Raw on February 20, 2006, "
                      "that time for his second Intercontinental title."),
            dict(name="Rob Van Dam",
                 desc="Van Dam won the WrestleMania 22 ladder match and took Benjamin's IC title "
                      "at Backlash 2006. Benjamin pinned him in a tornado tag on May 15 to win it "
                      "back."),
            dict(name="Chris Jericho",
                 desc="Benjamin won his first IC title from Jericho at Taboo Tuesday 2004. Months "
                      "later he clotheslined him off a ladder at WrestleMania 21."),
            dict(name="The Briscoe Brothers",
                 desc="The ROH tag titles changed hands between the two teams at Final Battle 2011 "
                      "and Border Wars 2012."),
            dict(name="Shinsuke Nakamura",
                 desc="Two IWGP Intercontinental title shots in 2013, at Wrestling Dontaku and "
                      "Destruction. Nakamura won both."),
            dict(name="The Demand",
                 desc="Ricochet and Gates of Agony, over and over from September 2025 to May "
                      "2026. The Hurt Syndicate won the WrestleDream tornado trios and the 2026 "
                      "Stadium Stampede."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Two decades of video games, and a record nobody else holds.",
        rows=[
            dict(when="2003&ndash;", title="WWE games", kind="Game",
                 desc="Playable from SmackDown! Here Comes the Pain onward."),
            dict(when="to 2007", title="THQ Superstar Challenge", kind="Game",
                 desc="Won WWE's video game tournament four years in a row before retiring from it in 2007. Guinness lists him "
                      "for the most wins."),
            dict(when="2004", title="Reading week, Birmingham", kind="Community",
                 desc="Visited Four Dwellings Primary Academy during a UK tour."),
            dict(when="2008", title="Democratic National Convention", kind="Event",
                 desc="Represented WWE with Candice Michelle, Dave Bautista and Josh Mathews."),
            dict(when="2022", title="ESPN oral history", kind="Press",
                 desc="Told the story of the first Money in the Bank match with Edge, Jericho "
                      "and Kane."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record books and the voters say.",
        stats=[
            ("5",   "MITB ladder matches"),
            ("244", "Day IC reign"),
            ("4",   "THQ Challenge wins"),
            ("3",   "Most Underrated awards"),
        ],
        rows=[
            dict(name="Longest IC reign of the century, until 2023",
                 sub="244 days, October 19, 2004 to June 20, 2005. Gunther passed it in 2023."),
            dict(name="Five WrestleMania Money in the Bank matches",
                 sub="2005, 2006, 2008, 2009 and 2010. He missed only the 2007 match, after a "
                     "qualifier loss to Jeff Hardy."),
            dict(name="Guinness World Record",
                 sub="Most WWE THQ Superstar Challenge wins, four in a row through 2007."),
            dict(name="Wrestling Observer Most Underrated",
                 sub="Three straight years, 2005, 2006 and 2007."),
            dict(name="PWI 500 No. 9",
                 sub="His highest PWI ranking, in 2005."),
            dict(name="Tag gold in four promotions",
                 sub="OVW, WWE, ROH and AEW."),
        ],
        footnote="No career win-loss total is printed. None was verified.",
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Shelton_Benjamin"),
        dict(k="WWE.com", v="Alumni profile", href="https://www.wwe.com/superstars/shelton-benjamin"),
        dict(k="Wikipedia", v="The Hurt Syndicate", href="https://en.wikipedia.org/wiki/The_Hurt_Syndicate"),
        dict(k="ESPN", v="Making the first Money in the Bank",
             href="https://africa.espn.com/wwe/story/_/id/34167429/wwe-money-bank-making-first-wwe-money-bank-match"),
        dict(k="Wikipedia", v="Money in the Bank ladder match",
             href="https://en.wikipedia.org/wiki/Money_in_the_Bank_ladder_match"),
        dict(k="Wrazzlin", v="AEW match list",
             href="https://d1ppoy4pjmghru.cloudfront.net/wrestlers/aew/371/shelton-benjamin/matches"),
        dict(k="PWTorch", v="Collision results, October 31, 2026",
             href="https://www.pwtorch.com/site/2026/10/31/aew-collision-results-10-31-the-cut-vs-the-conglomeration-triangle-of-madness-defend-stardom-titles-hurt-syndicate-takeshita-speedball-and-dragunov-in-action/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/shelton-benjamin.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Is Shelton Benjamin still wrestling in 2026?",
            a="Yes. As of November 9, 2026 he is an active AEW wrestler with The Hurt Syndicate. "
              "MVP said in March 2026 that both of them had signed extensions. Benjamin won the "
              "All In Buy In on August 30, and his most recent documented match was a tag win "
              "with Bobby Lashley over Aaron Solo and Nick Comoroto, aired on Collision on "
              "<b>October 31, 2026</b>.",
            q_ld="Is Shelton Benjamin still wrestling in 2026?",
            a_ld="Yes. As of November 9, 2026, Shelton Benjamin is an active AEW wrestler in The "
                 "Hurt Syndicate with Bobby Lashley and MVP. He signed an AEW contract extension "
                 "in early 2026, and he and Lashley beat Aaron Solo and Nick Comoroto on the "
                 "October 31, 2026 episode of AEW Collision."),
        dict(
            q="Did Shelton Benjamin train with Brock Lesnar?",
            a="Yes. They were roommates at the University of Minnesota, and Benjamin trained "
              "Lesnar there. WWE later paired them in Ohio Valley Wrestling as the Minnesota "
              "Stretching Crew, and they won the OVW Southern Tag Team title three times in 2001.",
            q_ld="Did Shelton Benjamin train with Brock Lesnar?",
            a_ld="Yes. Shelton Benjamin and Brock Lesnar were roommates at the University of "
                 "Minnesota, where Benjamin trained Lesnar. In Ohio Valley Wrestling they teamed "
                 "as the Minnesota Stretching Crew and held the OVW Southern Tag Team "
                 "Championship three times in 2001."),
        dict(
            q="What was Shelton Benjamin's amateur record?",
            a="He went 122&ndash;10 in high school with two South Carolina state titles, won the "
              "NJCAA heavyweight title for Lassen Community College in 1996, and was a two-time "
              "NCAA All-American at Minnesota, <b>fifth in 1997 and third in 1998</b>.",
            q_ld="What was Shelton Benjamin's amateur wrestling record?",
            a_ld="Shelton Benjamin went 122-10 at Orangeburg-Wilkinson High School with two state "
                 "titles, won the 1996 NJCAA heavyweight title for Lassen Community College, and "
                 "was a two-time NCAA All-American at the University of Minnesota, placing fifth "
                 "in 1997 and third in 1998."),
        dict(
            q="Did Shelton Benjamin ever win Money in the Bank?",
            a="No. He was in <b>five</b> WrestleMania Money in the Bank ladder matches, in 2005, "
              "2006, 2008, 2009 and 2010, and lost them all. Edge, Rob Van Dam, CM Punk twice and "
              "Jack Swagger won. His run up a ladder to clothesline Chris Jericho at WrestleMania "
              "21 is still one of the match's best-known moments.",
            q_ld="Did Shelton Benjamin ever win Money in the Bank?",
            a_ld="No. Shelton Benjamin competed in five WrestleMania Money in the Bank ladder "
                 "matches, in 2005, 2006, 2008, 2009 and 2010, without winning one. The winners "
                 "were Edge, Rob Van Dam, CM Punk twice and Jack Swagger."),
        dict(
            q="How many times was Shelton Benjamin Intercontinental Champion?",
            a="Three. He beat Chris Jericho at Taboo Tuesday on October 19, 2004 and held the "
              "title <b>244 days</b>. He won it from Ric Flair on February 20, 2006 and from Rob "
              "Van Dam on May 15, 2006, and lost it to Johnny Nitro at Vengeance on June 25, 2006.",
            q_ld="How many times was Shelton Benjamin Intercontinental Champion?",
            a_ld="Shelton Benjamin was Intercontinental Champion three times: from October 19, "
                 "2004 to June 20, 2005 (244 days), from February 20, 2006, and from May 15 to "
                 "June 25, 2006."),
        dict(
            q="What was Team Angle?",
            a="Kurt Angle's tag team of Shelton Benjamin and Charlie Haas, introduced on SmackDown "
              "on December 26, 2002. They won the WWE Tag Team title from Los Guerreros on "
              "February 6, 2003. After Angle dropped them in June 2003 they called themselves "
              "The World's Greatest Tag Team and won the title a second time.",
            q_ld="What was Team Angle?",
            a_ld="Team Angle was Kurt Angle's tag team of Shelton Benjamin and Charlie Haas, "
                 "introduced on SmackDown on December 26, 2002. They won the WWE Tag Team "
                 "Championship twice in 2003, the second time as The World's Greatest Tag Team."),
        dict(
            q="Did Shelton Benjamin win titles in ROH?",
            a="Yes. He and Charlie Haas won the ROH World Tag Team Championship twice: from the "
              "Kings of Wrestling on April 1, 2011, and from the Briscoe Brothers at Border Wars on "
              "May 12, 2012. No singles ROH World title match was found in the sources checked.",
            q_ld="Did Shelton Benjamin win titles in Ring of Honor?",
            a_ld="Yes. Shelton Benjamin and Charlie Haas won the ROH World Tag Team Championship "
                 "twice, on April 1, 2011 from the Kings of Wrestling and on May 12, 2012 from the "
                 "Briscoe Brothers."),
        dict(
            q="Did Shelton Benjamin wrestle in Japan?",
            a="Yes. He debuted for New Japan at Wrestle Kingdom VI on January 4, 2012, teaming "
              "with MVP. He wrestled in three G1 Climax tournaments, joined Suzuki-gun in 2013, "
              "challenged Shinsuke Nakamura twice for the IWGP Intercontinental title, and "
              "challenged Go Shiozaki for NOAH's GHC Heavyweight title in 2016.",
            q_ld="Did Shelton Benjamin wrestle in Japan?",
            a_ld="Yes. Shelton Benjamin wrestled for New Japan Pro-Wrestling from 2012 to 2015, "
                 "including three G1 Climax tournaments and two IWGP Intercontinental title "
                 "matches against Shinsuke Nakamura, and for Pro Wrestling NOAH in 2015 and 2016."),
        dict(
            q="What titles did Shelton Benjamin win with The Hurt Business?",
            a="The WWE 24/7 Championship three times in summer 2020 and the Raw Tag Team "
              "Championship with Cedric Alexander, won from The New Day at TLC on December 20, "
              "2020 and held 85 days.",
            q_ld="What titles did Shelton Benjamin win with The Hurt Business?",
            a_ld="With The Hurt Business, Shelton Benjamin won the WWE 24/7 Championship three "
                 "times in 2020 and the Raw Tag Team Championship with Cedric Alexander, which "
                 "they held for 85 days from December 20, 2020."),
        dict(
            q="When did Shelton Benjamin win the AEW tag titles?",
            a="He and Bobby Lashley beat Private Party on Dynamite on January 22, 2025. They "
              "defended five times, including at Revolution, Dynasty, Double or Nothing and All "
              "In, and lost to Brodido at Forbidden Door on August 24, 2025 after <b>214 days</b>.",
            q_ld="When did Shelton Benjamin win the AEW World Tag Team Championship?",
            a_ld="Shelton Benjamin and Bobby Lashley won the AEW World Tag Team Championship from "
                 "Private Party on January 22, 2025 and held it for 214 days, losing to Brodido at "
                 "Forbidden Door on August 24, 2025."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Shelton James Benjamin"),
        dict(label="Born", value="July 9, 1975", sub="Orangeburg, South Carolina &middot; age 51"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="188 cm &middot; WWE.com billing"),
        dict(label="Weight", value="248 lb", sub="112 kg &middot; WWE.com billing"),
        dict(label="College", value="University of Minnesota",
             sub="NCAA All-American 1997, 1998 &middot; earlier Lassen CC, NJCAA champion 1996"),
        dict(label="Signed", value="January 10, 2000", sub="WWF, assigned to OVW"),
        dict(label="TV debut", value="July 29, 2002", sub="Sunday Night Heat, beat Justin Credible"),
        dict(label="Last match", value="October 28, 2026",
             sub="W with Bobby Lashley, AEW Collision, aired October 31"),
        dict(label="Finishers", value="Paydirt &middot; T-Bone Suplex", sub="WWE.com"),
        dict(label="Also known as", value="The Gold Standard &middot; Shelton X Benjamin"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1975-07-09",
    bornplace="Orangeburg, South Carolina, USA",
    nationality="United States",
    alumni="University of Minnesota",
    height_cm=188,
    weight_kg=112,
    ld=dict(
        alternateName=["Shelton James Benjamin", "The Gold Standard", "Shelton X Benjamin"],
        award=["WWE Intercontinental Championship (3 reigns, 2004-2006)",
               "WWE Tag Team Championship (2 reigns, with Charlie Haas, 2003)",
               "WWE United States Championship (1 reign, 2008-2009)",
               "WWE Raw Tag Team Championship (1 reign, with Cedric Alexander, 2020-2021)",
               "WWE 24/7 Championship (3 reigns, 2020)",
               "ROH World Tag Team Championship (2 reigns, with Charlie Haas, 2011-2012)",
               "AEW World Tag Team Championship (1 reign, with Bobby Lashley, 2025)",
               "OVW Southern Tag Team Championship (4 reigns)",
               "NCAA All-American (1997, 1998)"],
        knowsAbout=["Professional wrestling", "Amateur wrestling", "WWE",
                    "Ring of Honor", "New Japan Pro-Wrestling", "All Elite Wrestling"],
        description="Shelton Benjamin is an American professional wrestler and former two-time "
                    "NCAA All-American at the University of Minnesota. He is a three-time WWE "
                    "Intercontinental Champion, a former United States Champion, a WWE, ROH and "
                    "AEW tag team champion, and competed in five WrestleMania Money in the Bank "
                    "ladder matches. As of November 2026 he wrestles for AEW in The Hurt Syndicate.",
        sameAs=["https://en.wikipedia.org/wiki/Shelton_Benjamin",
                "https://www.wwe.com/superstars/shelton-benjamin"],
    ),
)
