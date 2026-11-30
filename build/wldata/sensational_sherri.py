# -*- coding: utf-8 -*-
"""Sensational Sherri - dossier data.

Compiled November 30, 2026, from data/sensational-sherri.md (every fact there
carries a URL). New page, nothing harvested. Sherri Martel died at her mother's
home near Birmingham, Alabama, on June 15, 2007, at 49. Wikipedia reports that a
toxicology report released by investigators that September ruled the death an
accidental overdose; the page states that finding in one plain sentence, with no
drug names, and the .md flags it as single-source. The "now" fields describe
legacy only.

She was a wrestler and a manager, so the record follows the bobby_heenan.py
convention: rows whose stip starts "Wrestled" are her own matches; rows that start
"Managed" are landmark matches of her clients, and the W/L is the client's result.
The record lead says so.

Deliberate omissions:
  * No career win-loss total. None is published or verifiable.
  * No Signature section. No star rating was verified.
  * No walk-out band. No entrance theme of her own was verified. (She sang
    Shawn Michaels' theme on SmackDown! in 2005; that is in the prose.)
  * Rows left out for lack of a day or a result: the second AWA title reign, the
    November 13, 1993 ECW match with Malia Hosaka, the 1994 Halloween Havoc cage
    match, the 1996 Nitro win over Madusa, the 1999 AWF mixed tag, her last WCW
    match against Mona.
  * The reason for her 1993 WWF release is reported in conflicting ways and is
    not printed.
  * Billed weight is listed as a range (132 to 138 lb), so the identity bar shows
    no weight.
"""

ROWS = [
    # ---- AWA
    dict(result="W", date="1985-09-28", promo="AWA", landmark=True,
         event="SuperClash, Chicago", opponent="Candi Devine",
         stip="Wrestled: title change, her first reign", title="AWA World Women's Championship"),
    dict(result="W", date="1986-06-28", promo="AWA",
         event="Battle by the Bay", opponent="Candi Devine",
         stip="Wrestled: title change, her third and final reign", title="AWA World Women's Championship"),
    dict(result="L", date="1987-01-27", promo="AWA", type="tag",
         event="St. Paul, Minnesota", opponent="The Midnight Rockers (Shawn Michaels & Marty Jannetty)",
         stip="Managed: Buddy Rose and Doug Somers lose the titles", title="AWA World Tag Team Championship"),
    # ---- WWF
    dict(result="W", date="1987-07-24", promo="WWF", landmark=True,
         event="WWF debut", opponent="The Fabulous Moolah",
         stip="Wrestled: pinfall, title change; a 442-day reign followed",
         title="WWF Women's Championship"),
    dict(result="L", date="1987-11-26", promo="WWF", type="tag",
         event="Survivor Series", opponent="The Fabulous Moolah's team",
         stip="Wrestled: women's elimination match", title=""),
    dict(result="L", date="1988-10-08", promo="WWF", landmark=True,
         event="Paris", opponent="Rockin' Robin",
         stip="Wrestled: title change after about 15 months", title="WWF Women's Championship"),
    dict(result="L", date="1989-08-28", promo="WWF", type="tag",
         event="SummerSlam", opponent="Hulk Hogan & Brutus Beefcake",
         stip="Managed: Randy Savage and Zeus; Hogan used her loaded purse on Zeus", title=""),
    dict(result="L", date="1990-04-01", promo="WWF", type="tag", landmark=True,
         event="WrestleMania VI", opponent="Dusty Rhodes & Sapphire",
         stip="Wrestled: mixed tag, with Randy Savage", title=""),
    dict(result="W", date="1991-01-21", promo="WWF",
         event="Madison Square Garden", opponent="Ultimate Warrior",
         stip="Managed: Randy Savage escapes the cage after her interference", title=""),
    dict(result="L", date="1991-03-24", promo="WWF", landmark=True,
         event="WrestleMania VII", opponent="Ultimate Warrior",
         stip="Managed: Randy Savage loses a career-ending match, 20:47", title=""),
    dict(result="W", date="1992-04-05", promo="WWF",
         event="WrestleMania VIII", opponent="Tito Santana",
         stip="Managed: Shawn Michaels wins the opener", title=""),
    # ---- WCW
    dict(result="W", date="1994-06-24", promo="WCW", landmark=True,
         event="Clash of the Champions XXVII", opponent="Sting",
         stip="Managed: she double-crossed Sting and Ric Flair unified the titles",
         title="WCW World Heavyweight Championship"),
    dict(result="L", date="1994-07-17", promo="WCW",
         event="Bash at the Beach", opponent="Hulk Hogan",
         stip="Managed: Ric Flair; her brass knuckles plan failed",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="1994-12-08", promo="WCW", type="tag", landmark=True,
         event="WCW Saturday Night (aired Jan. 14, 1995)", opponent="Stars and Stripes",
         stip="Managed: Harlem Heat's first title reign", title="WCW World Tag Team Championship"),
    dict(result="L", date="1995-05-21", promo="WCW", type="tag",
         event="Slamboree", opponent="The Nasty Boys",
         stip="Managed: Harlem Heat lose the titles", title="WCW World Tag Team Championship"),
    dict(result="L", date="1996-01-22", promo="WCW", type="tag",
         event="Monday Nitro", opponent="Sting & Lex Luger",
         stip="Managed: Harlem Heat lose the titles", title="WCW World Tag Team Championship"),
    dict(result="W", date="1996-06-24", promo="WCW", type="tag",
         event="Monday Nitro", opponent="Sting & Lex Luger and the Steiner Brothers",
         stip="Managed: Harlem Heat win a three-way", title="WCW World Tag Team Championship"),
    dict(result="L", date="1996-10-27", promo="WCW", type="tag",
         event="Halloween Havoc", opponent="The Outsiders",
         stip="Managed: the end of Harlem Heat's seventh reign with her",
         title="WCW World Tag Team Championship"),
    # ---- independents, later
    dict(result="W", date="1997-08-28", promo="IND",
         event="IWA Mid-South", opponent="Debbie Combs",
         stip="Wrestled: title change", title="IWA Mid-South Women's Championship"),
    dict(result="L", date="2000-01-19", promo="WCW",
         event="WCW Thunder", opponent="Madusa",
         stip="Wrestled: singles", title=""),
    dict(result="L", date="2005-01-29", promo="IND", type="tag", landmark=True,
         event="WrestleReunion", opponent="Wendi Richter's team",
         stip="Wrestled: her last match", title=""),
]

DATA = dict(
    slug="sensational-sherri",
    name="Sensational Sherri",
    realname="Sherry Lynn Russell",
    epithet="Queen Sherri",
    hook="Record, Titles & the Clients",
    art="sensational-sherri",

    meta_desc=("Sensational Sherri Martel: three-time AWA Women's Champion, WWF Women's Champion "
               "for 15 months, manager of Randy Savage, Ted DiBiase, Shawn Michaels, Ric Flair and "
               "Harlem Heat, WWE Hall of Fame 2006. Full sourced record and career."),
    og_desc=("Sensational Sherri: the AWA and WWF Women's titles, Queen Sherri and the Macho King, "
             "Shawn Michaels, Sensuous Sherri and Sister Sherri, all sourced."),
    tw_desc="Sensational Sherri: a champion wrestler who became the manager every top heel of her era wanted in his corner.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1980",
    height_imp="5&#8242;7&#8243;",
    vitals_tagline="Sensational",
    support_note="Legacy &middot; Hall of Fame &middot; Watch",
    sp_items=[
        dict(ic="WWE", title="WWE remembers her", sub="WWE.com, June 15, 2007", tag="Read",
             href="https://www.wwe.com/inside/news/sherripasses"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Sherri_Martel"),
        dict(ic="$", title="Legends merch", sub="WWE Shop", tag="Shop",
             href="https://shop.wwe.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2006 &middot; WWF Women&rsquo;s Champion 1987&ndash;1988 &middot; inducted by Ted DiBiase",
    hero_tag="Birmingham, Alabama &middot; billed from New Orleans, Louisiana &middot; <em>Memphis "
             "&middot; AWA &middot; WWF &middot; ECW &middot; WCW &middot; 1980&ndash;2005 in the ring</em>",
    now_label="LEGACY",
    now_bold="Died June 15, 2007, near Birmingham, age 49",
    now_tail=(" &middot; WWE Hall of Fame 2006, inducted by Ted DiBiase; Wrestling Observer Manager "
              "of the Year 1991; Women's Wrestling Hall of Fame 2024"),
    hstats=[
        dict(value="3",    x=True,  label="AWA Women's Titles"),
        dict(value="442",  x=False, label="Day WWF Women's Reign"),
        dict(value="7",    x=False, label="Harlem Heat Tag Reigns Managed"),
        dict(value="2006", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From Memphis to the Macho King's corner",
    vlabel="Est. 1980 &middot; Birmingham, Alabama",
    mono="SS",

    # ---------------------------------------------------------------- 01 overview
    overview=[
        "<b>Sherri Martel</b> was a champion before she was a manager. She won the AWA World "
        "Women's Championship three times, the first from Candi Devine at SuperClash in Chicago "
        "on September 28, 1985. On July 24, 1987 she debuted in the WWF by pinning The Fabulous "
        "Moolah for the Women's Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">442</span>'
        '<span class="pull-cap">days as WWF Women&rsquo;s Champion, July 24, 1987 to October 8, 1988</span></span>'
        "She held it for about 15 months and lost it to Rockin' Robin in Paris on October 8, "
        "1988. She is one of four women to hold that title for a continuous year or more.",

        "She was born Sherry Lynn Russell in Birmingham, Alabama, on February 8, 1958. Her mother "
        "and sister took her to wrestling shows in Mississippi as a child. She trained in "
        "Memphis and then with Moolah, who gave her the name Sherri Martel and sent her to Japan "
        "in 1981. In the AWA she also managed Buddy Rose and Doug Somers to the tag titles, and "
        "lost them to the Midnight Rockers, Shawn Michaels and Marty Jannetty, in January 1987.",

        "From 1989 she managed <b>Randy Savage</b>. When he became the Macho King, she became "
        "Sensational Queen Sherri. Her loaded purse ended up in Hulk Hogan's hands at SummerSlam "
        "1989. She wrestled beside Savage at WrestleMania VI, and at the 1991 Royal Rumble she "
        "distracted the referee while Savage cost the Ultimate Warrior the WWF title. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1991</span>'
        '<span class="pull-cap">Wrestling Observer Manager of the Year</span></span>'
        "After Savage lost a career-ending match to the Warrior at WrestleMania VII, she turned on "
        "him, and Miss Elizabeth threw her out of the ring. Ted DiBiase was next, then Shawn "
        "Michaels after he turned on Jannetty. She walked Michaels to a win over Tito Santana at "
        "WrestleMania VIII.",

        "WCW could not use the name Sensational Sherri, so she debuted there on April 23, 1994 as "
        "Sensuous Sherri, beside Ric Flair. She double-crossed Sting at Clash of the Champions "
        "XXVII. In late 1994 she took over Harlem Heat, Booker T and Stevie Ray, and was renamed "
        "Sister Sherri on December 3. She managed them to seven WCW World Tag Team Championship "
        "reigns before they fired her on July 7, 1997. Her last match was a tag loss at "
        "WrestleReunion on January 29, 2005.",

        "WWE inducted her into its Hall of Fame in 2006. Ted DiBiase, her old client, inducted "
        "her. Her last televised appearance was a TNA vignette that aired September 21, 2006. "
        "Sherri Martel died on June 15, 2007, at her mother's home near Birmingham. She was 49. "
        "A toxicology report released by investigators that September ruled her death an "
        "accidental overdose. She left a son, Jared.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["AWA", "WWF", "WCW", "IND"],
        promo_labels={"AWA": "AWA", "WWF": "WWF", "WCW": "WCW", "IND": "Independents"},
        stats=[
            ("3&times;", "AWA Women's titles"),
            ("1&times;", "WWF Women's title"),
            ("442",      "Day WWF reign"),
            ("7&times;", "Tag reigns managed"),
            ("1991",     "Manager of the Year"),
            ("2005",     "Last match"),
        ],
        lead=("Twenty-one dated matches from 1985 to 2005, a highlight subset and not a career "
              "count. She wrestled and managed, so the table holds both: rows marked Wrestled are "
              "her own matches, and rows marked Managed are landmark matches of her clients, with "
              "the client's result. No career win&ndash;loss total is published because none was "
              "verified. Filter by promotion or match type, tap a column header to sort, and turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "WWF Women's"),
            ("3&times;", "AWA World Women's"),
            ("7&times;", "WCW tag reigns managed"),
            ("2006",     "Hall of Fame"),
        ],
        lead=("Her own belts came in the AWA and the WWF. As a manager she walked clients to the "
              "AWA and WCW tag titles and to Ric Flair's 1994 unification win."),
        rows=[
            dict(ic="W", name="WWF Women's Championship", count="1",
                 sub="July 24, 1987, her debut, over The Fabulous Moolah &middot; lost to Rockin' Robin in "
                     "Paris, October 8, 1988 &middot; <b>442 days</b>, computed"),
            dict(ic="AW", name="AWA World Women's Championship", count="3",
                 sub="September 28, 1985 from Candi Devine at SuperClash, Chicago &middot; third reign June "
                     "28, 1986 from Devine at Battle by the Bay, vacated soon after"),
            dict(ic="IW", name="IWA Mid-South Women's Championship", count="1",
                 sub="August 28, 1997 from Debbie Combs; lost back to Combs weeks later"),
            dict(ic="AS", name="AWA Superstars Women's Championship", count="1",
                 sub="Awarded in 1999"),
            dict(ic="HH", name="WCW World Tag Team Championship (as manager)", count="7",
                 sub="Harlem Heat, December 8, 1994 to October 27, 1996 &middot; she was fired July 7, 1997"),
            dict(ic="AT", name="AWA World Tag Team Championship (as manager)", count="1",
                 sub="Buddy Rose and Doug Somers &middot; lost to the Midnight Rockers, January 27, 1987"),
            dict(ic="MY", name="Wrestling Observer Manager of the Year", count="1",
                 sub="1991"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="2006 &middot; inducted by Ted DiBiase"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="She did not join stables. She ran the corner.",
        cards=[
            dict(era="AWA &middot; 1986&ndash;1987",
                 name="Buddy Rose and Doug Somers",
                 members="AWA World Tag Team Champions",
                 desc="Her first tag champions, until the Midnight Rockers beat them in St. Paul on "
                      "January 27, 1987."),
            dict(era="WWF &middot; 1989&ndash;1991",
                 name="The Macho King",
                 members="Randy Savage, Sensational Queen Sherri",
                 desc="SummerSlam 1989, the WrestleMania VI mixed tag, the 1991 Royal Rumble and the "
                      "WrestleMania VII career match."),
            dict(era="WWF &middot; 1991&ndash;1993",
                 name="Ted DiBiase, then Shawn Michaels",
                 members="The Million Dollar Man &middot; The Heartbreak Kid",
                 desc="DiBiase enlisted her in 1991. She then managed Michaels in his first singles "
                      "run, until Jannetty's mirror split them in January 1993."),
            dict(era="ECW &middot; 1993&ndash;1994",
                 name="Shane Douglas",
                 members="Later also Brian Pillman",
                 desc="She managed Douglas in ECW into spring 1994 and came back late that year with "
                      "Douglas and Pillman."),
            dict(era="WCW &middot; 1994&ndash;1997",
                 name="Ric Flair, then Harlem Heat",
                 members="Ric Flair &middot; Booker T, Stevie Ray",
                 desc="Sensuous Sherri with Flair in 1994, then Sister Sherri with Harlem Heat for seven "
                      "WCW World Tag Team Championship reigns."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Eight names, most of them dictated by trademarks and clients.",
        cards=[
            dict(mono="SM", era="Memphis &middot; AWA &middot; 1980&ndash;1987", name="Sherri Martel",
                 desc="Moolah's name for her. Three AWA World Women's titles and a tag team to manage."),
            dict(mono="SS", era="WWF &middot; 1987&ndash;1993", name="Sensational Sherri",
                 desc="Women's Champion from her first night, then the manager of Savage, DiBiase "
                      "and Michaels."),
            dict(mono="PS", era="WWF", name="Peggy Sue",
                 desc="A costumed role as the Honky Tonk Man's girlfriend."),
            dict(mono="QS", era="WWF &middot; 1989&ndash;1991", name="Sensational Queen Sherri",
                 desc="The Macho King's queen. Scary Sherri was a later variation."),
            dict(mono="SN", era="WCW &middot; 1994", name="Sensuous Sherri",
                 desc="The WCW name, because the WWF owned the old one. Ric Flair's manager."),
            dict(mono="SI", era="WCW &middot; 1994&ndash;1997", name="Sister Sherri",
                 desc="From December 3, 1994, the manager of Harlem Heat."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Champion, manager, Hall of Famer.",
        rows=[
            dict(year="1980", title="Debut",
                 desc="Trained in Memphis and by The Fabulous Moolah, who sends her to Japan in 1981."),
            dict(year="1985", title="AWA Women's Champion",
                 desc="Beats Candi Devine at SuperClash in Chicago on September 28."),
            dict(year="1986", title="Third reign",
                 desc="Beats Devine again June 28 at Battle by the Bay; manages Rose and Somers to the "
                      "AWA tag titles."),
            dict(year="1987", title="WWF Women's Champion",
                 desc="Pins Moolah in her WWF debut on July 24."),
            dict(year="1988", title="Title lost in Paris",
                 desc="Rockin' Robin beats her on October 8 after about 15 months."),
            dict(year="1989", title="With Randy Savage",
                 desc="Joins Savage after WrestleMania V; SummerSlam against Hogan and Beefcake."),
            dict(year="1990", title="WrestleMania VI",
                 desc="Loses a mixed tag with Savage to Dusty Rhodes and Sapphire on April 1."),
            dict(year="1991", title="Queen Sherri's year",
                 desc="The Royal Rumble distraction, the WrestleMania VII career match, then Ted "
                      "DiBiase. Observer Manager of the Year."),
            dict(year="1992", title="Shawn Michaels",
                 desc="Manages Michaels; he beats Tito Santana at WrestleMania VIII."),
            dict(year="1993", title="Out of the WWF",
                 desc="The Jannetty mirror and a face turn in January; released that summer; ECW with "
                      "Shane Douglas."),
            dict(year="1994", title="Sensuous, then Sister Sherri",
                 desc="WCW debut April 23 with Flair; double-crosses Sting June 24; takes over Harlem "
                      "Heat, who win the tag titles December 8."),
            dict(year="1997", title="Fired by Harlem Heat",
                 desc="July 7, after seven title reigns. Wins the IWA Mid-South Women's title August 28."),
            dict(year="2000", title="Last WCW run",
                 desc="Loses to Madusa on Thunder January 19, and to Mona in her last WCW match."),
            dict(year="2005", title="Last match, and a song",
                 desc="Loses a tag at WrestleReunion January 29; sings Shawn Michaels' theme on SmackDown! "
                      "before WrestleMania 21."),
            dict(year="2006", title="Hall of Fame",
                 desc="Inducted by Ted DiBiase in April; a TNA vignette airs September 21."),
            dict(year="2007", title="Her death",
                 desc="Dies June 15 at her mother's home near Birmingham, at 49."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The women she fought and the people she fought for.",
        cards=[
            dict(name="The Fabulous Moolah",
                 desc="Her trainer, then her opponent. Sherri took the Women's title from her on July "
                      "24, 1987, and Moolah's team beat hers at Survivor Series that November."),
            dict(name="Candi Devine",
                 desc="Sherri beat her for the AWA Women's title at SuperClash in 1985 and again at "
                      "Battle by the Bay in 1986."),
            dict(name="Miss Elizabeth",
                 desc="The 1989 feud began with a chair attack after WrestleMania V and ended at "
                      "WrestleMania VII, when Elizabeth threw her out of the ring."),
            dict(name="Ultimate Warrior", slug="ultimate-warrior",
                 desc="The 1991 Royal Rumble distraction, the MSG cage match two nights later and the "
                      "career-ending match with Savage at WrestleMania VII."),
            dict(name="Madusa",
                 desc="An AWA feud from 1986. In WCW Madusa attacked her at her wedding in 1996, and "
                      "beat her on Thunder on January 19, 2000."),
            dict(name="Sting", slug="sting",
                 desc="She double-crossed him at Clash of the Champions XXVII on June 24, 1994, and Ric "
                      "Flair unified the titles."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="First a manager in the games, then a playable character.",
        rows=[
            dict(when="Classic", title="MicroLeague Wrestling", kind="Game",
                 desc="Appears as a manager."),
            dict(when="Manager", title="WWE 2K15 and 2K16", kind="Game",
                 desc="Downloadable manager in 2K15, manager in 2K16."),
            dict(when="Playable", title="WWE 2K24, 2K25, 2K26", kind="Game",
                 desc="Playable: downloadable in 2K24, on the roster in 2K25 and 2K26."),
            dict(when="2005", title="SmackDown!", kind="TV",
                 desc="Sang Shawn Michaels' theme during his storyline with Kurt Angle."),
            dict(when="2024", title="Dark Side of the Ring", kind="TV",
                 desc="The Season 5 episode Sensational Sherri aired April 23, 2024 on Viceland."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("442", "Day WWF Women's reign"),
            ("3",   "AWA Women's reigns"),
            ("7",   "Tag reigns as manager"),
        ],
        rows=[
            dict(name="Won the WWF Women's Championship in her debut",
                 sub="July 24, 1987, over The Fabulous Moolah."),
            dict(name="One of four women with a year-plus reign",
                 sub="With Moolah, Rockin' Robin and Trish Stratus, a continuous 365 days or more with the "
                     "original Women's title."),
            dict(name="Three AWA World Women's Championships",
                 sub="1985 and 1986, two of them won from Candi Devine."),
            dict(name="Managed a world champion, a Hall of Fame tag team and HBK",
                 sub="Randy Savage, Ric Flair, Harlem Heat, Ted DiBiase and Shawn Michaels."),
            dict(name="Seven WCW tag title reigns in her corner",
                 sub="Harlem Heat, December 1994 to October 1996."),
            dict(name="Wrestling Observer Manager of the Year, 1991",
                 sub="The Savage and DiBiase year."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 442-day "
                  "reign is computed from the start and end dates."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Sherri_Martel"),
        dict(k="WWE.com", v="Sensational Sherri passes away, June 15, 2007",
             href="https://www.wwe.com/inside/news/sherripasses"),
        dict(k="Wikipedia", v="List of WCW World Tag Team Champions",
             href="https://en.wikipedia.org/wiki/List_of_WCW_World_Tag_Team_Champions"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/sensational-sherri.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What was Sensational Sherri's real name?",
            a="Sherry Lynn Russell. The Fabulous Moolah gave her the ring name Sherri Martel.",
            q_ld="What was Sensational Sherri's real name?",
            a_ld="Sensational Sherri was born Sherry Lynn Russell. The Fabulous Moolah gave her the ring "
                 "name Sherri Martel."),
        dict(
            q="When did Sensational Sherri win the WWF Women's Championship?",
            a="In her WWF debut on July 24, 1987, by pinning The Fabulous Moolah. She held it until "
              "Rockin' Robin beat her in Paris on October 8, 1988.",
            q_ld="When did Sensational Sherri win the WWF Women's Championship?",
            a_ld="Sensational Sherri won the WWF Women's Championship in her debut on July 24, 1987, by "
                 "pinning The Fabulous Moolah, and held it until October 8, 1988."),
        dict(
            q="Who did Sensational Sherri manage?",
            a="Buddy Rose and Doug Somers in the AWA; Randy Savage, Ted DiBiase and Shawn Michaels in "
              "the WWF; Shane Douglas in ECW; Ric Flair and Harlem Heat in WCW.",
            q_ld="Who did Sensational Sherri manage?",
            a_ld="Sensational Sherri managed Randy Savage, Ted DiBiase and Shawn Michaels in the WWF, "
                 "Shane Douglas in ECW, and Ric Flair and Harlem Heat in WCW."),
        dict(
            q="Why was she called Sensuous Sherri in WCW?",
            a="The WWF owned the trademark on Sensational Sherri, so WCW used Sensuous Sherri when she "
              "debuted on April 23, 1994. With Harlem Heat she became Sister Sherri.",
            q_ld="Why was Sherri Martel called Sensuous Sherri in WCW?",
            a_ld="Sherri Martel wrestled as Sensuous Sherri in WCW because the WWF owned the trademark "
                 "on the name Sensational Sherri."),
        dict(
            q="How many tag titles did Harlem Heat win with Sister Sherri?",
            a="Seven WCW World Tag Team Championship reigns, from December 8, 1994 to October 1996. "
              "They fired her on July 7, 1997.",
            q_ld="How many tag titles did Harlem Heat win with Sister Sherri?",
            a_ld="Harlem Heat won the WCW World Tag Team Championship seven times with Sister Sherri as "
                 "their manager, between December 1994 and October 1996."),
        dict(
            q="When did Sensational Sherri die?",
            a="June 15, 2007, at her mother's home near Birmingham, Alabama. She was 49. A toxicology "
              "report released by investigators that September ruled the death an accidental "
              "overdose.",
            q_ld="When did Sensational Sherri die?",
            a_ld="Sherri Martel died on June 15, 2007, at age 49, at her mother's home near Birmingham, "
                 "Alabama. A toxicology report released that September ruled her death an accidental "
                 "overdose."),
        dict(
            q="When was Sensational Sherri inducted into the WWE Hall of Fame?",
            a="In 2006. Ted DiBiase, whom she managed in 1991 and 1992, inducted her.",
            q_ld="When was Sensational Sherri inducted into the WWE Hall of Fame?",
            a_ld="Sensational Sherri was inducted into the WWE Hall of Fame in 2006 by Ted DiBiase."),
        dict(
            q="What happened between Sherri and Randy Savage at WrestleMania VII?",
            a="Savage lost a career-ending match to the Ultimate Warrior. Sherri attacked him "
              "afterward, and Miss Elizabeth came to the ring and threw her out.",
            q_ld="What happened between Sensational Sherri and Randy Savage at WrestleMania VII?",
            a_ld="At WrestleMania VII on March 24, 1991, after Randy Savage lost a career-ending match "
                 "to the Ultimate Warrior, Sensational Sherri attacked him and Miss Elizabeth threw her "
                 "out of the ring."),
        dict(
            q="Did Sensational Sherri win the AWA Women's Championship?",
            a="Three times. The first was September 28, 1985 at SuperClash in Chicago, and the third "
              "was June 28, 1986 at Battle by the Bay, both over Candi Devine.",
            q_ld="How many times did Sensational Sherri win the AWA World Women's Championship?",
            a_ld="Sensational Sherri won the AWA World Women's Championship three times, including "
                 "September 28, 1985 and June 28, 1986, both against Candi Devine."),
        dict(
            q="When was Sensational Sherri's last match?",
            a="January 29, 2005, at WrestleReunion, a tag loss to Wendi Richter's team.",
            q_ld="When was Sensational Sherri's last match?",
            a_ld="Sensational Sherri's last match was on January 29, 2005, at WrestleReunion, where her "
                 "team lost to Wendi Richter's team."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Sherry Lynn Russell", sub="ring name Sherri Martel"),
        dict(label="Born", value="February 8, 1958", sub="Birmingham, Alabama"),
        dict(label="Died", value="June 15, 2007", sub="near Birmingham, Alabama &middot; age 49"),
        dict(label="Billed from", value="New Orleans, Louisiana"),
        dict(label="Height", value="5&#8242;7&#8243;", sub="170 cm &middot; as billed"),
        dict(label="Weight", value="132&ndash;138 lb", sub="listed as a range"),
        dict(label="Trained by", value="Donna Christanello &middot; The Fabulous Moolah"),
        dict(label="Debut", value="1980"),
        dict(label="Last match", value="January 29, 2005", sub="WrestleReunion, tag loss"),
        dict(label="Hall of Fame", value="2006", sub="inducted by Ted DiBiase"),
        dict(label="Also known as", value="Sherri Martel &middot; Queen Sherri &middot; Sensuous Sherri &middot; Sister Sherri"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1958-02-08",
    bornplace="Birmingham, Alabama, United States",
    nationality="United States",
    height_cm=170,
    ld=dict(
        alternateName=["Sherri Martel", "Sherry Lynn Russell", "Sensational Queen Sherri",
                       "Sensuous Sherri", "Sister Sherri", "Peggy Sue"],
        award=["WWF Women's Championship (1 reign, 1987-1988)",
               "AWA World Women's Championship (3 reigns, 1985-1986)",
               "IWA Mid-South Women's Championship (1 reign, 1997)",
               "WWE Hall of Fame (Class of 2006)",
               "Wrestling Observer Newsletter Manager of the Year (1991)",
               "Women's Wrestling Hall of Fame (2024)"],
        knowsAbout=["Professional wrestling", "WWE", "WCW", "AWA", "Wrestling management"],
        description="Sensational Sherri (Sherri Martel, born Sherry Lynn Russell) was an American "
                    "professional wrestler and manager. She won the AWA World Women's Championship "
                    "three times and the WWF Women's Championship in her 1987 debut, then managed Randy "
                    "Savage, Ted DiBiase, Shawn Michaels, Ric Flair and Harlem Heat. She was inducted "
                    "into the WWE Hall of Fame in 2006 and died on June 15, 2007.",
        deathDate="2007-06-15",
        sameAs=["https://en.wikipedia.org/wiki/Sherri_Martel",
                "https://www.wwe.com/superstars/sherrimartel/"],
    ),
)
