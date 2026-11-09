# -*- coding: utf-8 -*-
"""Minoru Suzuki - dossier data.

Compiled November 9, 2026, FROM data/minoru-suzuki.md (every claim is sourced
there). New page: no old page existed to harvest. Status was searched, not
recalled: as of 2026-11-09 he is an active freelancer at 58. His last finished
title reign was the DDT Universal Championship (March 20 to November 3, 2025).
His most recent documented booking is the TAKAYAMANIA EMPIRE V main event at
Korakuen Hall on September 7, 2026, announced by POST Wrestling on July 2, 2026;
no result was found, so it is printed as a booking, not a record row.

Sections and deliberate omissions:
  * He NEVER held the IWGP Heavyweight Championship. The research brief listed
    "IWGP Heavyweight (2006)"; no source supports it. His 2006 title was All
    Japan's Triple Crown. The five failed IWGP Heavyweight challenges are rows.
  * Slot 10 is "mma": the full Sherdog ledger, 49 bouts, 29-19-1. Wikipedia's
    infobox says 30-20; the lead says so. slot10["h2"] overrides the hard-coded
    "MMA Record - UFC" heading (he never fought in the UFC).
  * No Signature section: no externally sourced star ratings were verified.
  * No walk-out theme band: "Kaze ni Nare" is supported by headlines only; the
    artist was not confirmed in an opened source.
  * No x_url / ig_url: handles not verified this pass.
  * No career win-loss total. record.total is the honest row count.
  * Undated or result-unknown items (the 2023 bullet-train match, the July 6,
    2024 Tenryu Project stoppage, the 2026 TAKAYAMANIA booking) are in prose only.
  * Chris Benoit is not mentioned anywhere on this page.
"""

ROWS = [
    # ---- NJPW, first stint
    dict(result="L", date="1988-06-23", promo="NJPW", landmark=True,
         event="NJPW", opponent="Takayuki Iizuka",
         stip="Pro debut, as a dojo trainee", title=""),
    # ---- back in pro wrestling: NJPW and NOAH tag titles
    dict(result="W", date="2004-02-01", promo="NJPW", type="tag", landmark=True,
         event="NJPW", opponent="Hiroyoshi Tenzan & Osamu Nishimura",
         stip="With Yoshihiro Takayama; stripped later in 2004", title="IWGP Tag Team Championship"),
    dict(result="W", date="2005-06-18", promo="NOAH", type="tag",
         event="Pro Wrestling NOAH", opponent="2 Cold Scorpio & Doug Williams",
         stip="With Naomichi Marufuji", title="GHC Tag Team Championship"),
    # ---- All Japan
    dict(result="W", date="2006-09-03", promo="AJPW", landmark=True,
         event="All Japan", opponent="Taiyo Kea",
         stip="First Triple Crown reign", title="Triple Crown Heavyweight Championship"),
    dict(result="L", date="2007-08-26", promo="AJPW",
         event="Pro Wrestling Love, Ryogoku", opponent="Kensuke Sasaki",
         stip="First reign ends", title="Triple Crown Heavyweight Championship"),
    dict(result="W", date="2008-06-28", promo="AJPW", type="tag",
         event="All Japan", opponent="Joe Doering & Keiji Mutoh",
         stip="With Taiyo Kea", title="World Tag Team Championship"),
    dict(result="W", date="2009-04-12", promo="AJPW", landmark=True,
         event="Champion Carnival 2009", opponent="Kaz Hayashi",
         stip="Tournament final, first Carnival win", title=""),
    dict(result="L", date="2009-09-23", promo="AJPW", type="tag",
         event="All Japan", opponent="Akebono & Ryota Hama",
         stip="With Nosawa Rongai", title="All Asia Tag Team Championship"),
    dict(result="W", date="2010-04-11", promo="AJPW",
         event="Champion Carnival 2010", opponent="Masakatsu Funaki",
         stip="Tournament final against his Pancrase co-founder", title=""),
    dict(result="W", date="2010-05-02", promo="AJPW",
         event="All Japan", opponent="Ryota Hama",
         stip="Second Triple Crown reign", title="Triple Crown Heavyweight Championship"),
    dict(result="L", date="2010-08-29", promo="AJPW",
         event="All Japan", opponent="Suwama",
         stip="Second reign ends", title="Triple Crown Heavyweight Championship"),
    # ---- NJPW, Suzuki-gun era
    dict(result="L", date="2012-01-04", promo="NJPW", landmark=True,
         event="Wrestle Kingdom VI, Tokyo Dome", opponent="Hiroshi Tanahashi",
         stip="First IWGP Heavyweight challenge", title="IWGP Heavyweight Championship"),
    dict(result="L", date="2012-10-08", promo="NJPW",
         event="NJPW", opponent="Hiroshi Tanahashi",
         stip="Second challenge; Observer Match of the Year 2012 went to a Suzuki vs. Tanahashi bout",
         title="IWGP Heavyweight Championship"),
    dict(result="L", date="2013-05-03", promo="NJPW",
         event="NJPW", opponent="Kazuchika Okada",
         stip="Third challenge", title="IWGP Heavyweight Championship"),
    dict(result="L", date="2014-08-01", promo="NJPW",
         event="G1 Climax 24, Korakuen Hall", opponent="AJ Styles",
         stip="Tournament bout; Observer Match of the Year 2014", title=""),
    # ---- NOAH
    dict(result="W", date="2015-03-15", promo="NOAH", landmark=True,
         event="Pro Wrestling NOAH", opponent="Naomichi Marufuji",
         stip="Takes NOAH's top title", title="GHC Heavyweight Championship"),
    dict(result="L", date="2015-12-23", promo="NOAH",
         event="Pro Wrestling NOAH", opponent="Naomichi Marufuji",
         stip="Reign ends", title="GHC Heavyweight Championship"),
    dict(result="W", date="2016-11-23", promo="NOAH",
         event="Global League 2016", opponent="Masa Kitamiya",
         stip="Tournament final", title=""),
    dict(result="L", date="2016-12-02", promo="NOAH",
         event="Pro Wrestling NOAH", opponent="Katsuhiko Nakajima",
         stip="Title challenge", title="GHC Heavyweight Championship"),
    # ---- NJPW titles
    dict(result="L", date="2017-02-05", promo="NJPW",
         event="The New Beginning in Sapporo", opponent="Kazuchika Okada",
         stip="Fourth challenge", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2017-04-27", promo="NJPW", landmark=True,
         event="NJPW", opponent="Hirooki Goto",
         stip="First NEVER reign, 252 days, four defenses", title="NEVER Openweight Championship"),
    dict(result="L", date="2017-09-22", promo="ROH",
         event="ROH", opponent="Cody Rhodes",
         stip="Title challenge", title="ROH World Championship"),
    dict(result="L", date="2018-01-04", promo="NJPW",
         event="Wrestle Kingdom 12", opponent="Hirooki Goto",
         stip="Hair vs. hair; reign ends", title="NEVER Openweight Championship"),
    dict(result="W", date="2018-01-27", promo="NJPW", landmark=True,
         event="NJPW, Sapporo", opponent="Hiroshi Tanahashi",
         stip="Title change", title="IWGP Intercontinental title"),
    dict(result="L", date="2018-04-29", promo="NJPW",
         event="NJPW, Kumamoto", opponent="Tetsuya Naito",
         stip="Reign ends", title="IWGP Intercontinental title"),
    dict(result="L", date="2019-08-31", promo="NJPW", landmark=True,
         event="Royal Quest, Copper Box Arena, London", opponent="Kazuchika Okada",
         stip="Fifth and last challenge, 33:25", title="IWGP Heavyweight Championship"),
    dict(result="W", date="2020-08-29", promo="NJPW",
         event="Summer Struggle in Jingu", opponent="Shingo Takagi",
         stip="Second NEVER reign", title="NEVER Openweight Championship"),
    dict(result="L", date="2020-11-07", promo="NJPW",
         event="Power Struggle", opponent="Shingo Takagi",
         stip="Reign ends", title="NEVER Openweight Championship"),
    # ---- AEW, Impact, ROH
    dict(result="L", date="2021-09-08", promo="AEW", landmark=True,
         event="AEW Dynamite", opponent="Jon Moxley",
         stip="First AEW match, three days after his All Out debut angle", title=""),
    dict(result="L", date="2021-10-15", promo="AEW",
         event="AEW Rampage Buy-In", opponent="Bryan Danielson",
         stip="Singles", title=""),
    dict(result="L", date="2021-11-18", promo="TNA",
         event="Impact Wrestling", opponent="Josh Alexander",
         stip="His last Impact match", title=""),
    dict(result="W", date="2022-04-01", promo="ROH", landmark=True,
         event="Supercard of Honor XV", opponent="Rhett Titus",
         stip="Title win", title="ROH World Television Championship"),
    dict(result="L", date="2022-04-13", promo="AEW",
         event="AEW Dynamite", opponent="Samoa Joe",
         stip="Reign ends after 12 days", title="ROH World Television Championship"),
    # ---- MLW, DDT, AEW
    dict(result="W", date="2023-10-14", promo="MLW", landmark=True,
         event="MLW Slaughterhouse", opponent="Jacob Fatu",
         stip="MLW debut", title=""),
    dict(result="L", date="2024-02-29", promo="MLW",
         event="MLW Intimidation Games", opponent="Satoshi Kojima",
         stip="Title challenge", title="MLW World Heavyweight Championship"),
    dict(result="W", date="2024-06-29", promo="DDT",
         event="DDT", opponent="Sanshiro Takagi",
         stip="Streetcar match; Jushin Thunder Liger and the Tokyo governor appeared", title=""),
    dict(result="W", date="2024-08-29", promo="MLW", type="tag",
         event="MLW Summer of the Beasts", opponent="CozyMax",
         stip="With Ikuro Kwon", title="MLW World Tag Team Championship"),
    dict(result="L", date="2024-09-25", promo="AEW",
         event="Taped for AEW Collision: Grand Slam", opponent="Jack Perry",
         stip="Open challenge; Katsuyori Shibata made the save after (result per headlines)",
         title="TNT Championship"),
    dict(result="W", date="2025-03-20", promo="DDT", landmark=True,
         event="Judgement 2025, Tokyo", opponent="Yuki Ueno",
         stip="Title win at 56; 228 days, five defenses", title="DDT Universal Championship"),
    dict(result="L", date="2025-11-03", promo="DDT",
         event="Ultimate Party 2025, Tokyo", opponent="Yuki Ueno",
         stip="Reign ends", title="DDT Universal Championship"),
]

MMA = [
    # Sherdog, newest last. (result, date, event, opponent, method, notes)
    ("W", "1993-09-21", "Pancrase: Yes, We Are Hybrid Wrestlers 1", "Katsuomi Inagaki", "Submission (rear-naked choke), R1 3:25", "MMA debut"),
    ("W", "1993-10-14", "Pancrase: Yes, We Are Hybrid Wrestlers 2", "Vernon White", "Submission (leg scissor choke), R1 2:36", ""),
    ("W", "1993-12-08", "Pancrase: Yes, We Are Hybrid Wrestlers 4", "James Mathews", "Submission (straight armbar), R1 0:58", ""),
    ("W", "1994-01-19", "Pancrase: Pancrash! 1", "Ken Shamrock", "Submission (kneebar), R1 7:37", ""),
    ("W", "1994-03-12", "Pancrase: Pancrash! 2", "Takaku Fuke", "Submission (rear-naked choke), R1 6:31", ""),
    ("W", "1994-04-21", "Pancrase: Pancrash! 3", "Thomas Puckett", "Submission (armbar), R1 1:43", ""),
    ("W", "1994-05-31", "Pancrase: Road to the Championship 1", "Maurice Smith", "Submission (armbar), R3 0:36", ""),
    ("L", "1994-07-06", "Pancrase: Road to the Championship 2", "Bas Rutten", "KO (knee to the body), R1 3:43", ""),
    ("W", "1994-07-26", "Pancrase: Road to the Championship 3", "Remco Pardoel", "KO (palm strike), R1 7:16", ""),
    ("W", "1994-09-01", "Pancrase: Road to the Championship 4", "Todd Bjornethun", "Submission (armbar), R1 3:11", ""),
    ("L", "1994-10-15", "Pancrase: Road to the Championship 5", "Masakatsu Funaki", "Technical submission (rear-naked choke), R1 1:51", ""),
    ("W", "1994-12-16", "King of Pancrase Tournament, opening round", "Matt Hume", "Decision (lost points), R1 10:00", ""),
    ("W", "1994-12-16", "King of Pancrase Tournament, opening round", "Jason DeLucia", "Submission (heel hook), R1 2:04", ""),
    ("L", "1994-12-17", "King of Pancrase Tournament, second round", "Manabu Yamada", "Submission (armbar), R1 14:46", ""),
    ("W", "1995-03-10", "Pancrase: Eyes of Beast 2", "Gregory Smit", "Submission (rear-naked choke), R1 9:10", ""),
    ("W", "1995-04-02", "BMSWP: Dome Spring Full Bloom", "Christopher DeWeaver", "Submission (heel hook), R1 1:50", ""),
    ("L", "1995-04-08", "Pancrase: Eyes of Beast 3", "Frank Shamrock", "Submission (rear-naked choke), R1 3:23", ""),
    ("W", "1995-05-13", "Pancrase: Eyes of Beast 4", "Ken Shamrock", "Submission (kneebar), R1 2:14", "Wins King of Pancrase"),
    ("W", "1995-06-13", "Pancrase: Eyes of Beast 5", "Larry Papadopoulos", "Submission (rear-naked choke), R1 8:34", ""),
    ("W", "1995-07-22", "Pancrase: 1995 Neo-Blood Tournament", "Jason DeLucia", "Submission (guillotine choke), R1 9:03", ""),
    ("L", "1995-09-01", "Pancrase: 1995 Anniversary Show", "Bas Rutten", "Submission (guillotine choke), R1 15:35", "Loses King of Pancrase; Wikipedia's prose says a liver-shot KO"),
    ("W", "1995-11-04", "Pancrase: Eyes of Beast 6", "Todd Medina", "Submission (armbar), R1 1:39", ""),
    ("NC", "1995-12-14", "Pancrase: Eyes of Beast 7", "Guy Mezger", "No contest (accidental groin kick), R1 7:15", ""),
    ("L", "1996-01-28", "Pancrase: Truth 1", "Frank Shamrock", "Submission (kneebar), R1 22:53", "Interim openweight title"),
    ("W", "1996-03-02", "Pancrase: Truth 2", "Takaku Fuke", "Submission (armbar), R1 4:15", ""),
    ("L", "1996-05-16", "Pancrase: Truth 5", "Guy Mezger", "KO (slam), R1 7:59", ""),
    ("L", "1996-06-25", "Pancrase: Truth 6", "Yuki Kondo", "Decision (lost points), R1 15:00", ""),
    ("L", "1996-07-23", "Pancrase: 1996 Neo-Blood Tournament", "Vernon White", "Decision (majority), R1 15:00", ""),
    ("L", "1996-09-07", "Pancrase: 1996 Anniversary Show", "Jason DeLucia", "KO (palm strike), R1 4:58", ""),
    ("W", "1996-10-08", "Pancrase: Truth 7", "Takafumi Ito", "Decision (majority), R1 10:00", ""),
    ("W", "1997-05-24", "Pancrase: Alive 5", "Joel Sutton", "Submission (keylock), R1 0:48", ""),
    ("W", "1997-06-18", "Pancrase: Alive 6", "Jagjit Singh", "KO (head kick), R1 0:21", ""),
    ("L", "1997-09-06", "Pancrase: 1997 Anniversary Show", "Keiichiro Yamamiya", "Decision (lost points), R1 20:00", ""),
    ("L", "1998-01-16", "Pancrase: Advance 1", "Semmy Schilt", "KO (knee), R1 9:52", ""),
    ("L", "1998-03-01", "Pancrase: Advance 3", "Keiichiro Yamamiya", "Decision (majority), R1 20:00", ""),
    ("W", "1998-03-18", "Pancrase: Advance 4", "Kosei Kubota", "Submission (rear-naked choke), R1 3:38", ""),
    ("W", "1998-04-26", "Pancrase: Advance 5", "Tony Rojo", "Decision (unanimous), R2 3:00", ""),
    ("W", "1998-06-02", "Pancrase: Advance 7", "John Lober", "Decision (lost points), R1 15:00", ""),
    ("L", "1998-06-21", "Pancrase: Advance 8", "Takaku Fuke", "Decision (lost points), R1 10:00", ""),
    ("L", "1998-09-14", "Pancrase: 1998 Anniversary Show", "Kazuo Takahashi", "TKO (palm strikes), R1 8:06", ""),
    ("L", "1998-10-26", "Pancrase: Advance 10", "Omar Bouiche", "Submission (rear-naked choke), R1 0:45", ""),
    ("L", "1998-12-19", "Pancrase: Advance 12", "Osami Shibuya", "TKO (hip injury), R1 2:31", ""),
    ("L", "1999-12-18", "Pancrase: Breakthrough 11", "Sanae Kikuta", "Technical submission (arm-triangle choke), R1 2:39", ""),
    ("W", "2000-04-30", "Pancrase: Trans 3", "Sean Daugherty", "Submission (kimura), R1 1:01", ""),
    ("L", "2000-09-24", "Pancrase: 2000 Anniversary Show", "Denis Kang", "TKO (back injury), R1 3:43", ""),
    ("W", "2001-09-30", "Pancrase: 2001 Anniversary Show", "Takaku Fuke", "Submission (kneebar), R1 5:09", ""),
    ("W", "2002-03-30", "Deep: 4th Impact", "El Solar", "Disqualification (knee to groin), R1 2:26", ""),
    ("W", "2002-11-30", "Pancrase: Spirit 8", "Jushin Liger", "Submission (rear-naked choke), R1 1:48", ""),
    ("W", "2013-03-09", "U-Spirits: Again", "Hans Nijman", "Submission (kneebar), R2 1:52", "Last listed fight"),
]

DATA = dict(
    slug="minoru-suzuki",
    name="Minoru Suzuki",
    realname="Minoru Suzuki",
    epithet="Pancrase Founder, Suzuki-gun Boss",
    hook="Record, Titles &amp; the Fights",
    art="minoru-suzuki",

    meta_desc=("Minoru Suzuki: Pancrase co-founder and 1995 King of Pancrase, two-time Triple Crown "
               "champion, GHC Heavyweight champion, two-time NEVER Openweight champion, IWGP "
               "Intercontinental champion, Suzuki-gun boss, and DDT Universal champion at 56. "
               "Full sourced record, MMA ledger and career."),
    og_desc=("From the NJPW dojo to co-founding Pancrase, then back to pro wrestling: Triple Crown, "
             "GHC, NEVER, Suzuki-gun, AEW and ROH, all sourced."),
    tw_desc="Minoru Suzuki: co-founded Pancrase, beat Ken Shamrock twice, then spent two decades as the meanest man in Japanese wrestling.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1988",
    height_imp="5&#8242;10&#8243;",
    weight_lb="225",
    vitals_tagline="Co-founder of Pancrase",
    support_note="Watch &middot; Sherdog &middot; Reference",
    sp_items=[
        dict(ic="NJ", title="NJPW World", sub="Archive of his New Japan matches",
             tag="Watch", href="https://watch.njpw1972.com/"),
        dict(ic="SD", title="Sherdog record", sub="Full MMA ledger",
             tag="Visit", href="https://sherdog.com/fighter/Minoru-Suzuki-666"),
        dict(ic="W", title="Wikipedia", sub="Full biography", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Minoru_Suzuki"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="King of Pancrase 1995 &middot; 2&times; Triple Crown &middot; Observer Hall of Fame 2017",
    hero_tag="Yokohama, Kanagawa, Japan &middot; <em>NJPW &middot; UWF &middot; Pancrase &middot; "
             "AJPW &middot; NOAH &middot; AEW &middot; ROH &middot; MLW &middot; DDT &middot; 1988&ndash;present</em>",
    now_label="NOW",
    now_bold="Active freelancer at 58",
    now_tail=(" &middot; DDT Universal champion from March to November 2025; booked to headline "
              "TAKAYAMANIA EMPIRE V at Korakuen Hall on September 7, 2026"),
    hstats=[
        dict(value="2",    x=True,  label="Triple Crown Reigns"),
        dict(value="2",    x=True,  label="NEVER Openweight Reigns"),
        dict(value="1995", x=False, label="King of Pancrase"),
        dict(value="29",   x=False, label="MMA Wins per Sherdog"),
    ],
    ghost_link="From the NJPW dojo to Pancrase and back again",
    vlabel="Est. 1988 &middot; Yokohama, Japan",
    mono="MS",

    # ---------------------------------------------------------------- 01 overview
    correction=2,
    overview=[
        "<b>Minoru Suzuki</b> left pro wrestling to help invent a real fighting promotion, then came "
        "back and won nearly everything Japanese wrestling had to offer. He debuted in the NJPW dojo "
        "on June 23, 1988, losing to Takayuki Iizuka. He followed Yoshiaki Fujiwara to the UWF and "
        "Fujiwara Gumi, and in 1993 he and Masakatsu Funaki founded Pancrase. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1995</span>'
        '<span class="pull-cap">King of Pancrase, won from Ken Shamrock by kneebar on May 13</span></span>'
        "He beat Ken Shamrock twice by kneebar, the second time for the King of Pancrase title on "
        "May 13, 1995. Bas Rutten took it from him on September 1, 1995. Sherdog lists 49 pro "
        "fights from 1993 to 2013, 29 of them wins.",

        "He returned to pro wrestling in 2003 under the Pancrase Mission name and became a freelance "
        "heavyweight who held belts in three companies at once. He won the IWGP Tag Team "
        "Championship with Yoshihiro Takayama in 2004 and the GHC Tag Team Championship with "
        "Naomichi Marufuji in 2005. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">Triple Crown Heavyweight Championship reigns in All Japan, 2006 and 2010</span></span>'
        "In All Japan he won the Triple Crown from Taiyo Kea on September 3, 2006, and again from "
        "Ryota Hama in 2010. He won the Champion Carnival in 2009 and 2010. On May 3, 2011 he took "
        "over Kojima-gun in New Japan and renamed it Suzuki-gun. The group ran for eleven years "
        "and held its last match on December 23, 2022.",

        "One title is often credited to him by mistake. Suzuki never held the IWGP Heavyweight "
        "Championship. He challenged for it five times and lost all five: to Hiroshi Tanahashi "
        "twice in 2012 and to Kazuchika Okada in 2013, 2017 and 2019. His 2006 title was All "
        "Japan's Triple Crown. What he did take in New Japan was the NEVER Openweight "
        "Championship twice and the IWGP Intercontinental title once, from Tanahashi in January "
        "2018.",

        "He also won NOAH's GHC Heavyweight Championship from Marufuji on March 15, 2015. The "
        "Wrestling Observer named a Suzuki match its Match of the Year in 2012, against Tanahashi, "
        "and in 2014, against AJ Styles, and put him in its Hall of Fame in 2017. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">53</span>'
        '<span class="pull-cap">his age at his first AEW match, against Jon Moxley, September 8, 2021</span></span>'
        "In September 2021 he arrived in AEW by attacking Jon Moxley at All Out, then lost to "
        "Moxley on Dynamite and to Bryan Danielson on Rampage. He wrestled Josh Alexander in "
        "Impact. On April 1, 2022 he won the ROH World Television Championship from Rhett Titus "
        "and lost it to Samoa Joe 12 days later.",

        "Since Suzuki-gun ended he has worked everywhere. He beat Jacob Fatu in his MLW debut on "
        "October 14, 2023, won the MLW World Tag Team Championship with Ikuro Kwon, and wrestled "
        "Sanshiro Takagi in DDT on a bullet train and a streetcar. On July 6, 2024 a Tenryu "
        "Project main event was stopped after he collapsed; he was diagnosed with a concussion "
        "and released from hospital. At 56 he beat Yuki Ueno for the DDT Universal Championship "
        "on March 20, 2025 and held it 228 days. As of November 9, 2026 he is still active, "
        "booked to headline TAKAYAMANIA EMPIRE V with El Desperado on September 7, 2026. No "
        "result for that match was found.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NJPW", "NOAH", "AJPW", "ROH", "AEW", "TNA", "MLW", "DDT"],
        promo_labels={"NJPW": "New Japan", "NOAH": "NOAH", "AJPW": "All Japan", "ROH": "ROH",
                      "AEW": "AEW", "TNA": "Impact", "MLW": "MLW", "DDT": "DDT"},
        stats=[
            ("2&times;", "Triple Crown"),
            ("2&times;", "NEVER Openweight"),
            ("1&times;", "GHC Heavyweight"),
            ("0",        "IWGP Heavyweight"),
            ("2",        "Champion Carnivals"),
            ("2025",     "DDT Universal"),
        ],
        lead=("Forty documented pro wrestling bouts from 1988 to 2025, a highlight subset of "
              "title changes, title challenges and debuts, not a career count. No career "
              "win&ndash;loss total is published because none was verified. His MMA fights are "
              "in their own table below. Filter by promotion or match type, tap a column header "
              "to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "Triple Crown"),
            ("1&times;", "GHC Heavyweight"),
            ("2&times;", "NEVER Openweight"),
            ("2017",     "Observer Hall of Fame"),
        ],
        lead=("Top singles titles in All Japan, NOAH and DDT, two New Japan midcard belts, tag "
              "titles in four companies, and one real fighting championship. The IWGP Heavyweight "
              "Championship is the gap."),
        rows=[
            dict(ic="KP", name="King of Pancrase (Openweight)", count="1",
                 sub="May 13, 1995, def. Ken Shamrock by kneebar &middot; lost to Bas Rutten "
                     "September 1, 1995"),
            dict(ic="TC", name="Triple Crown Heavyweight Championship (AJPW)", count="2",
                 sub="September 3, 2006, def. Taiyo Kea; lost to Kensuke Sasaki August 26, 2007 "
                     "&middot; May 2, 2010, def. Ryota Hama; lost to Suwama August 29, 2010"),
            dict(ic="CC", name="Champion Carnival", count="2",
                 sub="2009, final over Kaz Hayashi &middot; 2010, final over Masakatsu Funaki"),
            dict(ic="GH", name="GHC Heavyweight Championship (NOAH)", count="1",
                 sub="March 15, 2015, def. Naomichi Marufuji; lost to Marufuji December 23, 2015"),
            dict(ic="NV", name="NEVER Openweight Championship", count="2",
                 sub="April 27, 2017, def. Hirooki Goto; lost to Goto in a hair vs. hair match at "
                     "Wrestle Kingdom 12, <b>252 days</b> &middot; August 29, 2020, def. Shingo "
                     "Takagi; lost to Takagi November 7, 2020"),
            dict(ic="IC", name="IWGP Intercontinental Championship", count="1",
                 sub="January 27, 2018, def. Hiroshi Tanahashi in Sapporo; lost to Tetsuya Naito "
                     "April 29, 2018 in Kumamoto"),
            dict(ic="IT", name="IWGP Tag Team Championship", count="1",
                 sub="With Yoshihiro Takayama &middot; February 1, 2004, def. Hiroyoshi Tenzan and "
                     "Osamu Nishimura; stripped later in 2004"),
            dict(ic="GT", name="GHC Tag Team Championship (NOAH)", count="1",
                 sub="With Naomichi Marufuji &middot; June 18, 2005, def. 2 Cold Scorpio and Doug Williams"),
            dict(ic="WT", name="World Tag Team Championship (AJPW)", count="1",
                 sub="With Taiyo Kea &middot; June 28, 2008, def. Joe Doering and Keiji Mutoh"),
            dict(ic="AA", name="All Asia Tag Team Championship", count="1",
                 sub="With Nosawa Rongai &middot; won January 3, 2009; lost to Akebono and Ryota "
                     "Hama September 23, 2009"),
            dict(ic="TV", name="ROH World Television Championship", count="1",
                 sub="April 1, 2022, def. Rhett Titus at Supercard of Honor XV; lost to Samoa Joe "
                     "April 13, 2022"),
            dict(ic="ML", name="MLW World Tag Team Championship", count="1",
                 sub="With Ikuro Kwon &middot; August 29, 2024, def. CozyMax; lost at One Shot in "
                     "December 2024"),
            dict(ic="DU", name="DDT Universal Championship", count="1",
                 sub="March 20, 2025, def. Yuki Ueno at Judgement 2025; lost to Ueno November 3, "
                     "2025 &middot; <b>228 days</b>, five defenses"),
            dict(ic="+", name="Other titles listed by Wikipedia",
                 count="",
                 sub="G1 Tag League 2011 with Lance Archer &middot; NOAH Global League 2016 &middot; "
                     "NEVER Openweight 6-Man Tag with El Desperado and Ren Narita &middot; KOPW "
                     "Provisional &middot; RevPro British Heavyweight and Undisputed British Tag "
                     "Team (2018) &middot; DDT Iron Man Heavy Metal &middot; JTO Tag Team &middot; "
                     "inaugural Up Town Championship"),
            dict(ic="HOF", name="Wrestling Observer Hall of Fame", count="1",
                 sub="Class of 2017 &middot; Observer Match of the Year 2012 (vs. Tanahashi) and "
                     "2014 (vs. AJ Styles) &middot; Tokyo Sports MVP 2006"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He ran one group for eleven years and joined a few others.",
        cards=[
            dict(era="Pancrase &middot; 1993",
                 name="Pancrase",
                 members="Founded by Masakatsu Funaki and Minoru Suzuki",
                 desc="Not a stable but a promotion. Its first show was September 21, 1993, and "
                      "Suzuki won his debut fight that night with a rear-naked choke."),
            dict(era="Pro wrestling &middot; 2003",
                 name="Pancrase Mission",
                 members="Minoru Suzuki, Yusuke Fuke",
                 desc="The banner he came back to pro wrestling under in 2003."),
            dict(era="NJPW &middot; 2011&ndash;2022",
                 name="Suzuki-gun",
                 members="Minoru Suzuki, Lance Archer, Taichi, Taka Michinoku, Yoshihiro Takayama, "
                         "Shelton X Benjamin, Takashi Iizuka, Zack Sabre Jr., El Desperado and others",
                 desc="Formed on May 3, 2011, when he took over Kojima-gun. He and Archer won the "
                      "2011 G1 Tag League. Suzuki announced the end at the 2022 World Tag League "
                      "finals, and the last match was December 23, 2022."),
            dict(era="MLW &middot; 2024",
                 name="Contra Unit",
                 members="Joined June 1, 2024 at Battle Riot VI",
                 desc="His MLW faction. He won the MLW World Tag Team Championship with Ikuro Kwon "
                      "that August."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for 38 years. The job changed around it.",
        cards=[
            dict(mono="YL", era="NJPW &middot; UWF &middot; 1988&ndash;1993", name="The shoot-style apprentice",
                 desc="NJPW dojo trainee under Karl Gotch's influence, then Yoshiaki Fujiwara's "
                      "student in the UWF, Fujiwara Gumi and SWS."),
            dict(mono="KP", era="Pancrase &middot; 1993&ndash;2003", name="The Pancrase fighter",
                 desc="Co-founder, King of Pancrase in 1995, and the man who beat Ken Shamrock "
                      "twice by kneebar."),
            dict(mono="PM", era="2003&ndash;2010", name="The freelance heavyweight",
                 desc="Back under the Pancrase Mission name, then tag champion in New Japan and "
                      "NOAH and twice Triple Crown champion in All Japan."),
            dict(mono="SG", era="NJPW &middot; 2011&ndash;2022", name="The Suzuki-gun boss",
                 desc="Leader of New Japan's longest-running heel unit of his era, with the Gotch-"
                      "style piledriver as his finish."),
            dict(mono="GL", era="2021&ndash;present", name="The traveling veteran",
                 desc="AEW, ROH, Impact, GCW, MLW, DDT and more, past 50. ROH TV champion at 53 "
                      "and DDT Universal champion at 56."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Dojo trainee, fighter, promoter, champion, and still working at 58.",
        rows=[
            dict(year="1988", title="Debut",
                 desc="Loses to Takayuki Iizuka on June 23 as an NJPW dojo trainee. He soon leaves "
                      "with Yoshiaki Fujiwara for the UWF."),
            dict(year="1993", title="Pancrase",
                 desc="Co-founds Pancrase with Masakatsu Funaki and wins his first fight on "
                      "September 21."),
            dict(year="1994", title="Beats Ken Shamrock",
                 desc="Kneebar win on January 19, then a run to the second round of the King of "
                      "Pancrase tournament in December."),
            dict(year="1995", title="King of Pancrase",
                 desc="Beats Shamrock again on May 13 for the title and loses it to Bas Rutten on "
                      "September 1."),
            dict(year="2003", title="Back to pro wrestling",
                 desc="Returns with Yusuke Fuke as Pancrase Mission."),
            dict(year="2004", title="IWGP tag champion",
                 desc="Wins the IWGP Tag Team Championship with Yoshihiro Takayama on February 1."),
            dict(year="2005", title="GHC tag champion",
                 desc="Wins the GHC Tag Team Championship with Naomichi Marufuji on June 18."),
            dict(year="2006", title="Triple Crown",
                 desc="Beats Taiyo Kea on September 3 for All Japan's top title. Tokyo Sports names "
                      "him MVP."),
            dict(year="2009", title="Champion Carnival",
                 desc="Wins the tournament over Kaz Hayashi and holds the All Asia tag belts with "
                      "Nosawa Rongai."),
            dict(year="2010", title="Second Carnival, second Triple Crown",
                 desc="Beats Funaki in the Carnival final on April 11 and Ryota Hama for the Triple "
                      "Crown on May 2."),
            dict(year="2011", title="Suzuki-gun",
                 desc="Takes over Kojima-gun on May 3 and wins the G1 Tag League with Lance Archer."),
            dict(year="2012", title="Tanahashi",
                 desc="Loses two IWGP Heavyweight title matches to Hiroshi Tanahashi. One wins "
                      "Observer Match of the Year."),
            dict(year="2015", title="GHC Heavyweight champion",
                 desc="Beats Marufuji on March 15 and loses the title back to him on December 23."),
            dict(year="2017", title="NEVER champion, Hall of Famer",
                 desc="Takes the NEVER Openweight title from Hirooki Goto on April 27 and enters "
                      "the Wrestling Observer Hall of Fame."),
            dict(year="2018", title="Intercontinental champion",
                 desc="Loses his hair to Goto at Wrestle Kingdom 12, then beats Tanahashi for the "
                      "IWGP Intercontinental title on January 27."),
            dict(year="2019", title="Last IWGP Heavyweight shot",
                 desc="Loses to Kazuchika Okada at Royal Quest in London on August 31 after 33:25."),
            dict(year="2020", title="NEVER again",
                 desc="Beats Shingo Takagi on August 29 and loses to him on November 7."),
            dict(year="2021", title="United States tour",
                 desc="Debuts in AEW at All Out on September 5 and wrestles Jon Moxley, Bryan "
                      "Danielson and, in Impact, Josh Alexander."),
            dict(year="2022", title="ROH TV champion; Suzuki-gun ends",
                 desc="Wins the ROH World Television Championship on April 1. Suzuki-gun holds its "
                      "last match on December 23."),
            dict(year="2023", title="MLW and the bullet train",
                 desc="Wrestles Sanshiro Takagi on a bullet train for DDT and beats Jacob Fatu in "
                      "his MLW debut on October 14."),
            dict(year="2024", title="Concussion and a tag title",
                 desc="A Tenryu Project match on July 6 is stopped and he is diagnosed with a "
                      "concussion. He wins the MLW tag title with Ikuro Kwon on August 29."),
            dict(year="2025", title="DDT Universal champion",
                 desc="Beats Yuki Ueno on March 20 and holds the title until Ueno wins it back on "
                      "November 3."),
            dict(year="2026", title="Still booked at the top",
                 desc="Announced on July 2 for the TAKAYAMANIA EMPIRE V main event on September 7, "
                      "teaming with El Desperado against Marufuji and Harashima."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who kept coming back across the ring.",
        cards=[
            dict(name="Ken Shamrock",
                 desc="Two kneebar wins in Pancrase, on January 19, 1994 and on May 13, 1995 for the "
                      "King of Pancrase title."),
            dict(name="Hiroshi Tanahashi",
                 desc="Beat Suzuki twice in IWGP Heavyweight Championship matches in 2012, one of "
                      "them the Observer Match of the Year. Suzuki took the IWGP Intercontinental title "
                      "from him on January 27, 2018."),
            dict(name="Kazuchika Okada",
                 desc="Three IWGP Heavyweight title wins over Suzuki, in 2013, 2017 and 2019. The "
                      "last went 33:25 in London."),
            dict(name="Naomichi Marufuji",
                 desc="His GHC tag partner in 2005. Suzuki took the GHC Heavyweight title from him "
                      "in March 2015 and lost it back in December. Booked against him again in "
                      "September 2026."),
            dict(name="Hirooki Goto",
                 desc="Lost the NEVER title to Suzuki on April 27, 2017 and took it back at Wrestle "
                      "Kingdom 12 in a hair vs. hair match."),
            dict(name="Shingo Takagi",
                 desc="They traded the NEVER Openweight title in 2020, August to November."),
            dict(name="Jon Moxley",
                 desc="Suzuki's AEW arrival was an attack on Moxley at All Out 2021. Moxley won "
                      "their Dynamite match three days later."),
            dict(name="Yuki Ueno",
                 desc="Lost the DDT Universal title to Suzuki in March 2025 and won it back in "
                      "November."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Spectacle &amp; Media",
        lead="Some of his most-shared matches were not in a ring at all.",
        rows=[
            dict(when="2021", title="AEW's Become the Wind", kind="TV",
                 desc="AEW promoted his first Dynamite match against Jon Moxley under that "
                      "headline, a nod to his entrance song."),
            dict(when="2023", title="The bullet-train match", kind="DDT",
                 desc="A match with Sanshiro Takagi inside a bullet train. Takagi later said he did "
                      "not expect the buzz it drew."),
            dict(when="2024", title="The streetcar match", kind="DDT",
                 desc="He beat Takagi on a streetcar on June 29. Jushin Thunder Liger and the Tokyo "
                      "governor appeared."),
            dict(when="2024", title="TJPW Grand Princess", kind="Event",
                 desc="Booked against Maki Itoh at Tokyo Joshi Pro's biggest show of the year."),
        ],
    ),

    # ---------------------------------------------------------------- 10 mma
    slot10=dict(
        id="mma",
        h2="MMA Record",
        lead=("Forty-nine professional fights, 1993&ndash;2013, per Sherdog: 29 wins (22 by "
              "submission), 19 losses and one no contest. Wikipedia's infobox gives 30&ndash;20; "
              "this page uses the Sherdog ledger. He never fought in the UFC. Nearly all of it "
              "was in Pancrase, the promotion he co-founded."),
        stats=[
            ("29&ndash;19&ndash;1", "Pro record"),
            ("22", "Submission wins"),
            ("2&ndash;0", "vs. Ken Shamrock"),
            ("1995", "King of Pancrase"),
        ],
        cards=[
            dict(era="Per Sherdog", name="PANCRASEism",
                 members="Team affiliation per Sherdog",
                 desc="The Bas Rutten loss on September 1, 1995 is a guillotine choke per Sherdog. "
                      "Wikipedia's prose calls it a liver-shot KO."),
        ],
        rows=[dict(result=r, date=d, event=e, opponent=o, method=m, notes=n)
              for (r, d, e, o, m, n) in MMA],
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Minoru_Suzuki"),
        dict(k="Sherdog", v="MMA record, 29-19-1", href="https://sherdog.com/fighter/Minoru-Suzuki-666"),
        dict(k="Wikipedia", v="DDT Universal Championship", href="https://en.wikipedia.org/wiki/DDT_Universal_Championship"),
        dict(k="Wikipedia", v="Royal Quest (2019)", href="https://en.wikipedia.org/wiki/Royal_Quest_(2019)"),
        dict(k="POST Wrestling", v="TAKAYAMANIA EMPIRE V main event, July 2, 2026",
             href="https://www.postwrestling.com/2026/07/02/minoru-suzuki-el-desperado-vs-naomichi-marufuji-harashima-to-main-event-takayamania-empire-v/"),
        dict(k="POST Wrestling", v="DDT Universal title win, March 20, 2025",
             href="https://www.postwrestling.com/2025/03/20/minoru-suzuki-captures-ddt-universal-championship/"),
        dict(k="Fightful", v="Concussion report, July 6, 2024",
             href="https://fightful.com/wrestling/minoru-suzuki-released-hospital-diagnosed-concussion-after-collapsing-during-76-tenryu-project-main"),
        dict(k="MLW", v="MLW debut announcement",
             href="https://mlw.com/2023/09/06/minoru-suzuki-debuts-oct-14-in-philly/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/minoru-suzuki.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Minoru Suzuki ever win the IWGP Heavyweight Championship?",
            a="No. He challenged five times and lost every time: to Hiroshi Tanahashi on January 4 "
              "and October 8, 2012, and to Kazuchika Okada on May 3, 2013, February 5, 2017 and "
              "August 31, 2019. His 2006 title was All Japan's Triple Crown.",
            q_ld="Did Minoru Suzuki ever hold the IWGP Heavyweight Championship?",
            a_ld="No. Minoru Suzuki challenged for the IWGP Heavyweight Championship five times, "
                 "losing twice to Hiroshi Tanahashi in 2012 and three times to Kazuchika Okada in "
                 "2013, 2017 and 2019. He did win the IWGP Intercontinental Championship, the "
                 "NEVER Openweight Championship and the IWGP Tag Team Championship."),
        dict(
            q="Did Minoru Suzuki found Pancrase?",
            a="Yes. He co-founded Pancrase with Masakatsu Funaki in 1993 and won his first fight on "
              "its first show, September 21, 1993. He became King of Pancrase on May 13, 1995 by "
              "beating Ken Shamrock with a kneebar.",
            q_ld="Who founded Pancrase?",
            a_ld="Pancrase was co-founded in 1993 by Japanese wrestlers Masakatsu Funaki and Minoru "
                 "Suzuki. Suzuki won the King of Pancrase title from Ken Shamrock on May 13, 1995."),
        dict(
            q="What is Minoru Suzuki's MMA record?",
            a="Sherdog lists 29 wins, 19 losses and one no contest from 1993 to 2013, with 22 wins "
              "by submission. Wikipedia's infobox says 30&ndash;20. Almost every fight was in "
              "Pancrase.",
            q_ld="What is Minoru Suzuki's MMA record?",
            a_ld="According to Sherdog, Minoru Suzuki's professional MMA record is 29 wins, 19 "
                 "losses and 1 no contest, with 22 wins by submission, from 1993 to 2013. "
                 "Wikipedia lists 30 wins and 20 losses."),
        dict(
            q="How many times did Minoru Suzuki beat Ken Shamrock?",
            a="Twice, both by kneebar: January 19, 1994 at Pancrash! 1, and May 13, 1995 at Eyes "
              "of Beast 4, where he won the King of Pancrase title.",
            q_ld="Did Minoru Suzuki beat Ken Shamrock?",
            a_ld="Yes. Minoru Suzuki beat Ken Shamrock twice in Pancrase, both by kneebar, on "
                 "January 19, 1994 and May 13, 1995. The second win made him King of Pancrase."),
        dict(
            q="What was Suzuki-gun?",
            a="Suzuki's New Japan faction, formed on May 3, 2011 when he took over Kojima-gun. "
              "Members included Lance Archer, Taichi, Taka Michinoku, Takashi Iizuka, Zack Sabre "
              "Jr. and El Desperado. It disbanded at the end of 2022, with a last match on "
              "December 23.",
            q_ld="What was Suzuki-gun in NJPW?",
            a_ld="Suzuki-gun was a New Japan Pro-Wrestling faction led by Minoru Suzuki from May 3, "
                 "2011 until it disbanded at the end of 2022. Its final match was on December 23, "
                 "2022."),
        dict(
            q="How many times was Minoru Suzuki Triple Crown champion?",
            a="Twice. He beat Taiyo Kea on September 3, 2006 and lost to Kensuke Sasaki on August "
              "26, 2007. He beat Ryota Hama on May 2, 2010 and lost to Suwama on August 29, 2010.",
            q_ld="How many times did Minoru Suzuki win the Triple Crown Heavyweight Championship?",
            a_ld="Minoru Suzuki won All Japan Pro Wrestling's Triple Crown Heavyweight Championship "
                 "twice, on September 3, 2006 and May 2, 2010."),
        dict(
            q="Has Minoru Suzuki wrestled in AEW and ROH?",
            a="Yes. He debuted in AEW at All Out on September 5, 2021, lost to Jon Moxley on "
              "Dynamite and Bryan Danielson on Rampage, and won the ROH World Television "
              "Championship from Rhett Titus on April 1, 2022. Samoa Joe beat him for it on "
              "April 13, 2022.",
            q_ld="Did Minoru Suzuki wrestle in AEW?",
            a_ld="Yes. Minoru Suzuki debuted in AEW at All Out on September 5, 2021 and wrestled Jon "
                 "Moxley and Bryan Danielson. He held the ROH World Television Championship from "
                 "April 1 to April 13, 2022, losing it to Samoa Joe on AEW Dynamite."),
        dict(
            q="What happened to Minoru Suzuki in July 2024?",
            a="He collapsed during a Tenryu Project main event on July 6, 2024. The match was "
              "stopped, he was taken to hospital and released, and he was diagnosed with a "
              "concussion. Tenryu Project said no bleeding was found.",
            q_ld="Was Minoru Suzuki injured in 2024?",
            a_ld="Yes. On July 6, 2024 Minoru Suzuki collapsed during a Tenryu Project main event. "
                 "The match was stopped and he was hospitalized, diagnosed with a concussion and "
                 "released the same day, according to Fightful and POST Wrestling."),
        dict(
            q="Is Minoru Suzuki still wrestling in 2026?",
            a="Yes, as of November 9, 2026. He held the DDT Universal Championship from March 20 "
              "to November 3, 2025, and was announced for the TAKAYAMANIA EMPIRE V main event at "
              "Korakuen Hall on September 7, 2026, teaming with El Desperado. No result for that "
              "match was found.",
            q_ld="Is Minoru Suzuki still active in 2026?",
            a_ld="Yes. As of November 9, 2026, Minoru Suzuki, age 58, is an active freelance "
                 "wrestler. He was booked to main event TAKAYAMANIA EMPIRE V on September 7, 2026 "
                 "and held the DDT Universal Championship in 2025."),
        dict(
            q="What is Minoru Suzuki's finishing move?",
            a="The Gotch-style piledriver, named for his trainer Karl Gotch.",
            q_ld="What is Minoru Suzuki's finisher?",
            a_ld="Minoru Suzuki's finishing move is the Gotch-style piledriver."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Minoru Suzuki", sub="鈴木 実; ring name written 鈴木 みのる"),
        dict(label="Born", value="June 17, 1968", sub="Yokohama, Kanagawa, Japan &middot; age 58"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="1.78 m, per Wikipedia"),
        dict(label="Weight", value="225 lb", sub="102 kg, per Wikipedia"),
        dict(label="Trained by", value="Karl Gotch &middot; Yoshiaki Fujiwara",
             sub="also Kotetsu Yamamoto and the NJPW Dojo"),
        dict(label="Debut", value="June 23, 1988", sub="L to Takayuki Iizuka, NJPW"),
        dict(label="MMA", value="29&ndash;19&ndash;1", sub="per Sherdog; Wikipedia says 30&ndash;20"),
        dict(label="Finisher", value="Gotch-style piledriver"),
        dict(label="Faction", value="Suzuki-gun", sub="2011&ndash;2022, leader"),
        dict(label="Hall of Fame", value="Wrestling Observer, 2017"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1968-06-17",
    bornplace="Yokohama, Kanagawa, Japan",
    nationality="Japan",
    height_cm=178,
    weight_kg=102,
    ld=dict(
        alternateName=["鈴木みのる", "Suzuki Minoru"],
        award=["King of Pancrase (1995)",
               "Triple Crown Heavyweight Championship (2 reigns, 2006, 2010)",
               "Champion Carnival (2009, 2010)",
               "GHC Heavyweight Championship (1 reign, 2015)",
               "NEVER Openweight Championship (2 reigns, 2017, 2020)",
               "IWGP Intercontinental Championship (1 reign, 2018)",
               "IWGP Tag Team Championship (1 reign, with Yoshihiro Takayama, 2004)",
               "GHC Tag Team Championship (1 reign, with Naomichi Marufuji, 2005)",
               "ROH World Television Championship (1 reign, 2022)",
               "DDT Universal Championship (1 reign, 2025)",
               "Wrestling Observer Newsletter Hall of Fame (2017)"],
        knowsAbout=["Professional wrestling", "Mixed martial arts", "Pancrase",
                    "New Japan Pro-Wrestling", "All Japan Pro Wrestling", "Catch wrestling"],
        description="Minoru Suzuki is a Japanese professional wrestler and former mixed martial "
                    "artist. He co-founded Pancrase with Masakatsu Funaki in 1993 and won the King "
                    "of Pancrase title in 1995. Back in pro wrestling from 2003, he won the AJPW "
                    "Triple Crown twice, the GHC Heavyweight Championship, the NEVER Openweight "
                    "Championship twice and the IWGP Intercontinental Championship, led Suzuki-gun "
                    "in NJPW from 2011 to 2022, held the ROH World Television Championship in 2022 "
                    "and the DDT Universal Championship in 2025.",
        sameAs=["https://en.wikipedia.org/wiki/Minoru_Suzuki",
                "https://sherdog.com/fighter/Minoru-Suzuki-666"],
    ),
)
