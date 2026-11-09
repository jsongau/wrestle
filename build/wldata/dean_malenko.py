# -*- coding: utf-8 -*-
"""Dean Malenko - dossier data.

Compiled November 9, 2026, from data/dean-malenko.md (every fact there carries a
URL). New page. He is retired from the ring (last match December 2001). The "now"
fields describe his standing as last reported: AEW senior producer and coach
since May 2019, seen backstage at Dynamite on December 20, 2023. No 2026 source
on his role was found, so the page says "as last reported." Health is stated only
as publicly reported (2010 heart attack, 2019 Parkinson's disclosure, the brain
surgery Jim Ross described in December 2023).

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. Only one star rating was verified (Backlash 2000 vs
    Scotty 2 Hotty, four stars). One card does not make a section.
  * No walk-out band. His entrance theme was not confirmed in an opened source.
  * No finisher row in the tape. The Texas Cloverleaf is widely cited, but no
    opened source stated it, and the web budget ran out before one could be found.
  * No correction paragraph. No single widely repeated error was confirmed.
  * Chris Benoit is named in plain text only where the fact is career-defining
    (his ECW and WCW tag partner, faction membership). Never linked (site rule;
    the generator's _LINK_SKIP also blocks it).
  * Undated bouts (the January 2000 Souled Out loss to Billy Kidman, the 1999 WCW
    tag title loss to Rey Mysterio Jr. and Billy Kidman) are prose, not rows.
"""

BENOIT = "Chris Benoit"

ROWS = [
    # ---- Florida indies
    dict(result="W", date="1992-03-12", promo="IND",
         event="ICWA, Tampa", opponent="Jimmy Backlund",
         stip="Title change", title="ICWA Light Heavyweight"),
    # ---- ECW
    dict(result="W", date="1994-08-27", promo="ECW",
         event="NWA World title tournament, ECW Arena", opponent="Osamu Nishimura",
         stip="Quarterfinal", title="NWA World Heavyweight (vacant)"),
    dict(result="L", date="1994-08-27", promo="ECW", landmark=True,
         event="NWA World title tournament, ECW Arena", opponent="Shane Douglas",
         stip="Semifinal; his ECW debut night", title="NWA World Heavyweight (vacant)"),
    dict(result="W", date="1994-11-04", promo="ECW", landmark=True,
         event="Hardcore TV, Hamburg, PA", opponent="2 Cold Scorpio",
         stip="First reign", title="ECW World Television"),
    dict(result="W", date="1995-02-25", promo="ECW", type="tag", landmark=True,
         event="Return of the Funker, Philadelphia", opponent="Sabu & The Tazmaniac",
         stip="Tag, with %s as the Triple Threat" % BENOIT, title="ECW World Tag Team"),
    dict(result="L", date="1995-03-18", promo="ECW",
         event="Extreme Warfare, Philadelphia", opponent="2 Cold Scorpio",
         stip="Title change", title="ECW World Television"),
    dict(result="L", date="1995-04-08", promo="ECW", type="tag",
         event="Three Way Dance", opponent="The Public Enemy",
         stip="Tag, with %s" % BENOIT, title="ECW World Tag Team"),
    dict(result="W", date="1995-07-21", promo="ECW",
         event="ECW", opponent="Eddie Guerrero",
         stip="Second reign", title="ECW World Television"),
    dict(result="L", date="1995-07-28", promo="ECW",
         event="ECW", opponent="Eddie Guerrero",
         stip="Guerrero takes it back a week later", title="ECW World Television"),
    dict(result="D", date="1995-08-26", promo="ECW", landmark=True,
         event="ECW Arena farewell", opponent="Eddie Guerrero",
         stip="2-out-of-3 falls draw; his last ECW match, both men sent off with a farewell",
         title=""),
    # ---- WCW
    dict(result="W", date="1996-05-02", promo="WCW", landmark=True,
         event="WorldWide taping, Lake Buena Vista", opponent="Shinjiro Otani",
         stip="First reign; aired May 18", title="WCW Cruiserweight"),
    dict(result="L", date="1996-07-08", promo="WCW",
         event="Monday Nitro, Lake Buena Vista", opponent="Rey Mysterio Jr.",
         stip="Title change", title="WCW Cruiserweight"),
    dict(result="W", date="1996-07-22", promo="WCW",
         event="Monday Nitro", opponent="Chavo Guerrero",
         stip="Chavo's Nitro debut", title=""),
    dict(result="W", date="1996-10-27", promo="WCW", landmark=True,
         event="Halloween Havoc, Paradise, NV", opponent="Rey Mysterio Jr.",
         stip="Pinfall, 18:32; second reign", title="WCW Cruiserweight"),
    dict(result="L", date="1996-12-29", promo="WCW",
         event="Starrcade, Nashville", opponent="Ultimo Dragon",
         stip="Pinfall, 18:30; also for Dragon's J-Crown", title="WCW Cruiserweight"),
    dict(result="W", date="1997-01-21", promo="WCW",
         event="Clash of the Champions XXXIV, Milwaukee", opponent="Ultimo Dragon",
         stip="Submission; third reign", title="WCW Cruiserweight"),
    dict(result="L", date="1997-02-23", promo="WCW",
         event="SuperBrawl VII, Daly City", opponent="Syxx",
         stip="Pinfall, 11:57", title="WCW Cruiserweight"),
    dict(result="W", date="1997-03-16", promo="WCW", landmark=True,
         event="Uncensored, North Charleston", opponent="Eddie Guerrero",
         stip="No DQ; pinned him after a camcorder shot", title="WCW United States"),
    dict(result="W", date="1997-05-18", promo="WCW",
         event="Slamboree", opponent="Jeff Jarrett",
         stip="Title retained", title="WCW United States"),
    dict(result="L", date="1997-06-09", promo="WCW",
         event="Monday Nitro, Boston", opponent="Jeff Jarrett",
         stip="Ends an 85-day reign", title="WCW United States"),
    dict(result="L", date="1997-12-28", promo="WCW",
         event="Starrcade, Washington, D.C.", opponent="Eddie Guerrero",
         stip="Opening match, 14:57", title="WCW Cruiserweight"),
    dict(result="L", date="1998-03-15", promo="WCW", landmark=True,
         event="Uncensored, Mobile", opponent="Chris Jericho",
         stip="Liontamer submission, 14:42; told Gene Okerlund he was going home",
         title="WCW Cruiserweight"),
    dict(result="W", date="1998-05-17", promo="WCW",
         event="Slamboree, Worcester", opponent="Cruiserweight battle royal",
         stip="Won it wearing a mask as Ciclope to earn the title shot", title=""),
    dict(result="W", date="1998-05-17", promo="WCW", landmark=True,
         event="Slamboree, Worcester", opponent="Chris Jericho",
         stip="Submission; fourth reign, a WCW record; vacated June 11", title="WCW Cruiserweight"),
    dict(result="L", date="1998-06-14", promo="WCW",
         event="The Great American Bash, Baltimore", opponent="Chris Jericho",
         stip="Disqualification; for the vacant title", title="WCW Cruiserweight"),
    dict(result="W", date="1998-09-13", promo="WCW",
         event="Fall Brawl, Winston-Salem", opponent="Curt Hennig",
         stip="Singles", title=""),
    dict(result="L", date="1999-02-21", promo="WCW", type="tag",
         event="SuperBrawl IX, Oakland", opponent="Curt Hennig & Barry Windham",
         stip="Tournament final, with %s" % BENOIT, title="WCW World Tag Team (vacant)"),
    dict(result="W", date="1999-03-14", promo="WCW", type="tag", landmark=True,
         event="Uncensored, Louisville", opponent="Curt Hennig & Barry Windham",
         stip="Lumberjack match, with %s" % BENOIT, title="WCW World Tag Team"),
    # ---- WWF
    dict(result="L", date="2000-02-27", promo="WWF", type="tag",
         event="No Way Out", opponent="Too Cool & Rikishi",
         stip="Six-man, Radicalz side with Perry Saturn and %s" % BENOIT, title=""),
    dict(result="W", date="2000-03-13", promo="WWF", landmark=True,
         event="Raw, East Rutherford", opponent="Essa Rios",
         stip="First reign", title="WWF Light Heavyweight"),
    dict(result="L", date="2000-04-02", promo="WWF", type="tag",
         event="WrestleMania 2000", opponent="Chyna & Too Cool",
         stip="Six-man, with Eddie Guerrero and Perry Saturn; Chyna pinned Guerrero", title=""),
    dict(result="L", date="2000-04-17", promo="WWF",
         event="Raw, State College", opponent="Scotty 2 Hotty",
         stip="Title change", title="WWF Light Heavyweight"),
    dict(result="W", date="2000-04-25", promo="WWF",
         event="SmackDown taping, Charlotte", opponent="Scotty 2 Hotty",
         stip="Second reign; aired April 27", title="WWF Light Heavyweight"),
    dict(result="W", date="2000-04-30", promo="WWF", landmark=True,
         event="Backlash, Washington, D.C.", opponent="Scotty 2 Hotty",
         stip="Title retained; Dave Meltzer, four stars", title="WWF Light Heavyweight"),
    dict(result="L", date="2001-02-19", promo="WWF",
         event="Raw", opponent="Lita",
         stip="After Matt Hardy interfered", title=""),
    dict(result="L", date="2001-03-13", promo="WWF",
         event="Heat, Anaheim", opponent="Crash Holly",
         stip="Ends a 322-day reign", title="WWF Light Heavyweight"),
    # ---- last match
    dict(result="W", date="2001-12-11", promo="IND", landmark=True,
         event="Heartland Wrestling Association", opponent="Chad Collyer",
         stip="Disqualification, over his student; his last match", title=""),
]

DATA = dict(
    slug="dean-malenko",
    name="Dean Malenko",
    realname="Dean Shelly Simon",
    epithet="The Man of 1,000 Holds",
    hook="Record, Titles & the Holds",
    art="dean-malenko",

    meta_desc=("Dean Malenko, the Man of 1,000 Holds: Boris Malenko's son, ECW TV and tag "
               "champion, the 1995 Eddie Guerrero series, a record four WCW Cruiserweight "
               "reigns, the US title, the 1998 Four Horsemen, the Radicalz, WWF Light "
               "Heavyweight champion, WWE and AEW producer. Full sourced record."),
    og_desc=("The Iceman: the ECW farewell with Eddie Guerrero, four WCW Cruiserweight reigns, "
             "the Ciclope trick, the Horsemen, the Radicalz jump and 18 years as a WWE producer, "
             "all sourced."),
    tw_desc="Dean Malenko: PWI's No. 1 wrestler of 1997, four-time WCW Cruiserweight champion, and the producer behind two companies' matches.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1985",
    height_imp="5&#8242;10&#8243;",
    weight_lb="212",
    vitals_tagline="The Man of 1,000 Holds",
    support_note="Read &middot; Verify",
    sp_items=[
        dict(ic="WWE", title="Where Are They Now", sub="WWE.com feature, 2011",
             tag="Read", href="https://www.wwe.com/classics/wherearetheynow/where-are-they-now-dean-malenko"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Dean_Malenko"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="PWI No. 1, 1997 &middot; four-time WCW Cruiserweight champion &middot; Boris Malenko&rsquo;s son",
    hero_tag="Irvington, New Jersey &middot; billed from Tampa, Florida &middot; <em>All Japan &middot; "
             "New Japan &middot; ECW &middot; WCW &middot; WWF &middot; 1985&ndash;2001 in the ring</em>",
    now_label="NOW",
    now_bold="Retired; AEW producer, as last reported",
    now_tail=(" &middot; last match December 2001; WWE producer 2001&ndash;2019; joined AEW as senior "
              "producer and coach in May 2019; Jim Ross saw him at work backstage in December 2023; "
              "Hardcore Hall of Fame 2015"),
    hstats=[
        dict(value="4",    x=True,  label="WCW Cruiserweight Reigns"),
        dict(value="11",   x=False, label="ECW, WCW &amp; WWF Title Reigns"),
        dict(value="322",  x=False, label="Day Light Heavyweight Reign"),
        dict(value="1997", x=False, label="PWI 500 No. 1"),
    ],
    ghost_link="From Boris Malenko's school in Tampa to the producer's chair",
    vlabel="Est. 1985 &middot; Tampa, Florida",
    mono="DM",

    # ---------------------------------------------------------------- 01 overview
    overview=[
        "<b>Dean Malenko</b> was the wrestler other wrestlers studied. WCW called him the "
        "<b>Man of 1,000 Holds</b> and the Iceman, and he held its Cruiserweight Championship "
        "four times, a WCW record. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4&times;</span>'
        '<span class="pull-cap">WCW Cruiserweight Championship reigns, 1996&ndash;1998, a WCW record</span></span>'
        "He also held the WCW United States title, the WCW World Tag Team title with Chris "
        "Benoit, two ECW Television titles and two WWF Light Heavyweight titles. Pro Wrestling "
        "Illustrated ranked him No. 1 in the PWI 500 in 1997. WWE.com called him the first "
        "technician to get that honor. The Wrestling Observer named him Best Technical "
        "Wrestler in 1996 and 1997.",

        "He was born Dean Shelly Simon on August 4, 1960, in Irvington, New Jersey. His father "
        "was Boris Malenko, one of Florida's most hated villains, and his brother Joe Malenko "
        "also wrestled. A car accident as a teenager ended his amateur hopes. He trained at his "
        "father's school in Tampa, where WWE.com says Karl Gotch also taught him, and debuted "
        "on February 18, 1985. From 1988 to 1992 he and Joe worked as a team in All Japan, "
        "Puerto Rico and Australia. In New Japan from 1992 he became a regular in the junior "
        "heavyweight tournaments, finishing joint second in the 1995 Best of the Super Juniors.",

        "ECW billed him as the Shooter. He debuted on August 27, 1994 in the tournament for the "
        "vacant NWA World title and lost the semifinal to Shane Douglas. He took the ECW "
        "Television title from 2 Cold Scorpio on November 4, 1994, and won the tag titles with "
        "Benoit on February 25, 1995. In July 1995 he and Eddie Guerrero traded the TV title "
        "a week apart. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">Aug 26, 1995</span>'
        '<span class="pull-cap">The 2-out-of-3 falls draw with Eddie Guerrero, his last ECW match</span></span>'
        "On August 26, 1995 they wrestled a 2-out-of-3 falls draw as their farewell to ECW, and "
        "the Observer named it Feud of the Year. Both men went to WCW.",

        "In WCW he beat Shinjiro Otani for the Cruiserweight title on May 2, 1996, and traded it "
        "with Rey Mysterio Jr., Ultimo Dragon and Syxx. He pinned Guerrero with a camcorder shot "
        "at Uncensored on March 16, 1997 to win the United States title. After losing to Chris "
        "Jericho at Uncensored 1998, he told Gene Okerlund he was going home. He came back on "
        "May 17, 1998 under a mask as Ciclope, won a battle royal, then unmasked and beat "
        "Jericho for the title. WCW stripped him on June 11 because he had not earned the shot "
        "as himself. That September Arn Anderson brought him into the last Four Horsemen with "
        "Ric Flair, Steve McMichael and Benoit. He and Benoit won the WCW tag titles in a "
        "lumberjack match on March 14, 1999.",

        "WCW released him the night after Souled Out in January 2000, his last WCW match. On "
        "January 31, 2000 he appeared on Raw Is War with Guerrero, Benoit and Perry Saturn as the "
        "Radicalz. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">322</span>'
        '<span class="pull-cap">days in his second WWF Light Heavyweight reign, April 2000 to March 2001</span></span>'
        "He won the WWF Light Heavyweight title from Essa Rios on March 13, 2000, lost it to "
        "Scotty 2 Hotty, won it back eight days later and kept it for 322 days. His Backlash "
        "defense against Scotty drew four stars from Dave Meltzer. He wrestled his last match "
        "in December 2001 against his student Chad Collyer, then spent about 18 years as a WWE "
        "producer. He left on April 26, 2019 and joined AEW as a senior producer and coach on "
        "May 24, 2019.",

        "His health has been in the news. He had a heart attack in late 2010; WWE.com reported a "
        "full blockage of his main artery. In 2019 he disclosed that he has Parkinson's disease. "
        "In December 2023 Jim Ross said Malenko had brain surgery to stop the tremors, and "
        "called him an MVP at AEW. He entered the Hardcore Hall of Fame in 2015. His daughter "
        "Marie, a third-generation Malenko, debuted for Pro Wrestling NOAH in February 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "ECW", "WCW", "WWF"],
        promo_labels={"IND": "Indies", "ECW": "ECW", "WCW": "WCW", "WWF": "WWF"},
        stats=[
            ("2&times;", "ECW TV titles"),
            ("4&times;", "WCW Cruiserweight"),
            ("1&times;", "WCW US title"),
            ("2&times;", "WWF Light Heavyweight"),
            ("1997",     "PWI 500 No. 1"),
            ("2001",     "Last match"),
        ],
        lead=("Thirty-seven documented bouts and title changes from 1992 to 2001, a highlight set "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. His Japan tours are in the career timeline, not here, because the "
              "opened sources gave no dated singles results. Filter by promotion or match type, "
              "tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("11",       "Reigns in ECW, WCW &amp; WWF"),
            ("4&times;", "WCW Cruiserweight"),
            ("322",      "Longest reign, days"),
            ("2015",     "Hardcore Hall of Fame"),
        ],
        lead=("No world title, and he never needed one. Eleven reigns across the three national "
              "companies of the 1990s, most of them in the divisions built for wrestlers his size."),
        rows=[
            dict(ic="CW", name="WCW Cruiserweight Championship", count="4",
                 sub="May 2, 1996, over Shinjiro Otani &middot; October 27, 1996, Halloween Havoc, "
                     "over Rey Mysterio Jr. &middot; January 21, 1997, Clash of the Champions XXXIV, "
                     "over Ultimo Dragon &middot; May 17, 1998, Slamboree, over Chris Jericho after "
                     "the Ciclope battle royal; vacated June 11, 1998"),
            dict(ic="US", name="WCW United States Heavyweight Championship", count="1",
                 sub="March 16, 1997, Uncensored, over Eddie Guerrero &middot; retained against Jeff "
                     "Jarrett at Slamboree &middot; lost to Jarrett June 9, 1997 &middot; 85 days"),
            dict(ic="T", name="WCW World Tag Team Championship", count="1",
                 sub="With Chris Benoit &middot; March 14, 1999, Uncensored, lumberjack match over "
                     "Curt Hennig and Barry Windham &middot; lost to Rey Mysterio Jr. and Billy "
                     "Kidman about two weeks later"),
            dict(ic="TV", name="ECW World Television Championship", count="2",
                 sub="November 4, 1994, from 2 Cold Scorpio, lost to him March 18, 1995 &middot; "
                     "July 21, 1995, from Eddie Guerrero, lost back to him July 28, 1995"),
            dict(ic="T", name="ECW World Tag Team Championship", count="1",
                 sub="With Chris Benoit &middot; February 25, 1995, over Sabu and The Tazmaniac "
                     "&middot; lost to The Public Enemy April 8, 1995"),
            dict(ic="LH", name="WWF Light Heavyweight Championship", count="2",
                 sub="March 13, 2000, from Essa Rios, 35 days &middot; April 25, 2000 (aired April "
                     "27), from Scotty 2 Hotty, <b>322 days</b>, lost to Crash Holly March 13, 2001"),
            dict(ic="IC", name="ICWA Light Heavyweight Championship", count="1",
                 sub="March 12, 1992, Tampa, from Jimmy Backlund"),
            dict(ic="SP", name="SPW Southern Heavyweight Championship", count="1",
                 sub="January 24, 1992, Palmetto, Florida"),
            dict(ic="GW", name="GWA Tag Team Championship", count="1",
                 sub="With his brother Joe Malenko"),
            dict(ic="HOF", name="Hardcore Hall of Fame", count="1",
                 sub="Class of 2015 &middot; inducted November 2015 at the 2300 Arena, Philadelphia"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He was never the mouthpiece. He was the one the group trusted to wrestle.",
        cards=[
            dict(era="ECW &middot; 1995",
                 name="The Triple Threat",
                 members="Shane Douglas, Dean Malenko, Chris Benoit",
                 desc="Douglas's group. Malenko and Benoit won the ECW tag titles from Sabu and "
                      "The Tazmaniac on February 25, 1995 and lost them to The Public Enemy on "
                      "April 8."),
            dict(era="WCW &middot; 1998&ndash;1999",
                 name="The Four Horsemen",
                 members="Ric Flair, Steve McMichael, Chris Benoit, Dean Malenko; Arn Anderson as manager",
                 desc="Reformed on Nitro in Greenville, South Carolina, on September 14, 1998. The "
                      "last version of the group. It produced Malenko's WCW tag title win and broke "
                      "up in May 1999."),
            dict(era="WCW &middot; 1999",
                 name="The Revolution",
                 members="Shane Douglas, Dean Malenko, Perry Saturn, Chris Benoit",
                 desc="Douglas's WCW stable, formed on Nitro on July 19, 1999 after the Horsemen "
                      "split."),
            dict(era="WWF &middot; 2000",
                 name="The Radicalz",
                 members="Eddie Guerrero, Chris Benoit, Dean Malenko, Perry Saturn",
                 desc="Four WCW wrestlers who appeared together on Raw Is War on January 31, 2000. "
                      "Malenko won the Light Heavyweight title six weeks later."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Very few gimmicks. The holds were the character.",
        cards=[
            dict(mono="JM", era="Japan &middot; Florida &middot; 1985&ndash;1994", name="Boris's son",
                 desc="Trained at his father's Tampa school, then a tag team with his brother Joe "
                      "in All Japan, Puerto Rico and Australia, and a junior heavyweight in New Japan."),
            dict(mono="SH", era="ECW &middot; 1994&ndash;1995", name="The Shooter",
                 desc="ECW's name for him. Two TV titles, the tag titles with Benoit, and the "
                      "farewell draw with Eddie Guerrero."),
            dict(mono="IM", era="WCW &middot; 1995&ndash;2000", name="The Iceman, the Man of 1,000 Holds",
                 desc="WCW's names for him. Four Cruiserweight reigns, the US title, "
                      "and PWI's No. 1 ranking in 1997."),
            dict(mono="CI", era="WCW &middot; May 17, 1998", name="Ciclope",
                 desc="A mask for one night. He won the Slamboree battle royal under it, unmasked, "
                      "and beat Chris Jericho for the title."),
            dict(mono="H7", era="WWF &middot; 2000&ndash;2001", name="Double Ho Seven",
                 desc="A short-lived James Bond spoof during his Light Heavyweight run. Lita beat "
                      "him twice in that stretch, once on Raw on February 19, 2001."),
            dict(mono="PR", era="WWE &middot; AEW &middot; 2001&ndash;present", name="The producer",
                 desc="About 18 years as a WWE road agent, then AEW's senior producer and coach "
                      "from May 2019."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A technician's career, in order.",
        rows=[
            dict(year="1985", title="Debut",
                 desc="Trained by his father Boris Malenko in Tampa, he debuts on February 18."),
            dict(year="1988", title="All Japan with Joe",
                 desc="Debuts in All Japan with his brother in February; they team there, in "
                      "Puerto Rico and in Australia until 1992."),
            dict(year="1992", title="Florida titles, then New Japan",
                 desc="Wins the SPW Southern title on January 24 and the ICWA Light Heavyweight "
                      "title on March 12; debuts in New Japan in October."),
            dict(year="1994", title="ECW",
                 desc="Debuts on August 27 in the NWA World title tournament and loses the "
                      "semifinal to Shane Douglas; wins the TV title from 2 Cold Scorpio on November 4."),
            dict(year="1995", title="The Guerrero series",
                 desc="Tag champion with Benoit from February 25. Trades the TV title with Eddie "
                      "Guerrero in July and draws with him over three falls on August 26. Joins WCW "
                      "in September."),
            dict(year="1996", title="Cruiserweight champion",
                 desc="Wins the title from Shinjiro Otani on May 2, loses it to Rey Mysterio Jr. in "
                      "July, wins it back at Halloween Havoc and loses it to Ultimo Dragon at Starrcade."),
            dict(year="1997", title="Two belts, and PWI's No. 1",
                 desc="Third Cruiserweight reign in January; US title from Eddie Guerrero at "
                      "Uncensored on March 16; loses it to Jeff Jarrett on June 9. PWI ranks him "
                      "first in the world."),
            dict(year="1998", title="Ciclope and the Horsemen",
                 desc="Loses to Jericho at Uncensored and says he is going home; returns as Ciclope "
                      "on May 17 for a fourth reign; stripped June 11; joins the Four Horsemen on "
                      "September 14."),
            dict(year="1999", title="WCW tag champion",
                 desc="Wins the tag titles with Benoit on March 14; joins Shane Douglas's Revolution "
                      "in July."),
            dict(year="2000", title="The Radicalz",
                 desc="Released after Souled Out in January, debuts on Raw Is War on January 31, and "
                      "wins the Light Heavyweight title on March 13 and again on April 25."),
            dict(year="2001", title="Last matches",
                 desc="Loses the title to Crash Holly on March 13 and wrestles his last match in "
                      "December, a DQ win over Chad Collyer. Becomes a WWE road agent."),
            dict(year="2010", title="Heart attack",
                 desc="Suffers a heart attack in late 2010 and returns to work."),
            dict(year="2015", title="Hardcore Hall of Fame",
                 desc="Inducted in November at the 2300 Arena in Philadelphia."),
            dict(year="2019", title="WWE to AEW",
                 desc="Leaves WWE on April 26; AEW names him senior producer and coach on May 24. "
                      "Discloses his Parkinson's diagnosis."),
            dict(year="2021", title="Honored in Philadelphia",
                 desc="Recognized after Rampage on October 8 with Tony Khan, Jerry Lynn, Taz and "
                      "Chris Jericho."),
            dict(year="2023", title="Surgery",
                 desc="Jim Ross reports in December that Malenko had brain surgery to stop "
                      "Parkinson's tremors."),
            dict(year="2026", title="A third generation",
                 desc="His daughter Marie debuts for Pro Wrestling NOAH in February."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who made him prove the holds worked.",
        cards=[
            dict(name="Eddie Guerrero", slug="eddie-guerrero",
                 desc="They traded the ECW TV title in July 1995 and drew over three falls on August "
                      "26 as their farewell, the Observer's Feud of the Year. In WCW Malenko took "
                      "Guerrero's US title with a camcorder at Uncensored 1997 and lost to him at "
                      "Starrcade 1997. Then they jumped to the WWF together."),
            dict(name="Chris Jericho", slug="chris-jericho",
                 desc="Jericho beat him with the Liontamer at Uncensored 1998. Malenko came back as "
                      "Ciclope, won the title at Slamboree, was stripped, then lost to Jericho by DQ "
                      "at the Great American Bash and refereed the match where Jericho lost the belt."),
            dict(name="Rey Mysterio", slug="rey-mysterio",
                 desc="Took the Cruiserweight title from Malenko on July 8, 1996 and lost it back at "
                      "Halloween Havoc. In 1999 he and Billy Kidman ended Malenko and Benoit's tag "
                      "title reign."),
            dict(name="2 Cold Scorpio",
                 desc="Malenko took the ECW TV title from him in November 1994 and lost it back in "
                      "March 1995."),
            dict(name="Scotty 2 Hotty",
                 desc="Took the Light Heavyweight title on April 17, 2000. Malenko won it back eight "
                      "days later and beat him again at Backlash in a four-star match."),
            dict(name="Jeff Jarrett",
                 desc="Malenko kept the US title against him at Slamboree 1997, then lost it to him on "
                      "Nitro on June 9."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Backstage &amp; Honors",
        lead="He has spent more years producing matches than wrestling them.",
        rows=[
            dict(when="1997", title="Trained Molly Holly", kind="Coach",
                 desc="Taught her in Tampa before her August 1997 debut."),
            dict(when="2001&ndash;19", title="WWE road agent", kind="Producer",
                 desc="About 18 years laying out matches. He left on April 26, 2019; PWInsider "
                      "reported it was part of a wider agent cycle-out, not misconduct."),
            dict(when="2011", title="Where Are They Now", kind="Feature",
                 desc="WWE.com's two-part profile, published March 22, 2011."),
            dict(when="2015", title="Hardcore Hall of Fame", kind="Honor",
                 desc="Inducted in Philadelphia in November 2015."),
            dict(when="2019&ndash;", title="AEW senior producer and coach", kind="Producer",
                 desc="Announced May 24, 2019, with occasional on-screen appearances."),
            dict(when="2021", title="Philadelphia tribute", kind="Honor",
                 desc="Honored after Rampage on October 8 with Tony Khan, Jerry Lynn, Taz and Chris Jericho."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("4",   "WCW Cruiserweight reigns, a record"),
            ("11",  "Big-three title reigns"),
            ("322", "Day Light Heavyweight reign"),
        ],
        rows=[
            dict(name="No. 1 in the 1997 PWI 500",
                 sub="WWE.com called him the first technician to top the list."),
            dict(name="Four WCW Cruiserweight reigns",
                 sub="A WCW record: 1996 (twice), 1997 and 1998."),
            dict(name="Wrestling Observer Best Technical Wrestler, 1996 and 1997",
                 sub="Back-to-back years."),
            dict(name="Wrestling Observer Feud of the Year, 1995",
                 sub="With Eddie Guerrero, built on the ECW TV title trade and the August 26 farewell draw."),
            dict(name="Champion in ECW, WCW and the WWF",
                 sub="Eleven reigns in the three national companies of the 1990s."),
            dict(name="A 322-day Light Heavyweight reign",
                 sub="April 25, 2000 to March 13, 2001 (321 days as WWE counts it)."),
            dict(name="Hardcore Hall of Fame, Class of 2015",
                 sub="Inducted at the 2300 Arena in Philadelphia."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. He is not "
                  "listed as a WWE Hall of Famer in the sources checked."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Dean_Malenko"),
        dict(k="WWE.com", v="Where Are They Now, 2011",
             href="https://www.wwe.com/classics/wherearetheynow/where-are-they-now-dean-malenko"),
        dict(k="Wikipedia", v="WCW Cruiserweight title history",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Cruiserweight_Champions_(1996%E2%80%932007)"),
        dict(k="Wikipedia", v="WWF Light Heavyweight title history",
             href="https://en.wikipedia.org/wiki/List_of_WWF_Light_Heavyweight_Champions"),
        dict(k="Wikipedia", v="WCW United States title history",
             href="https://en.wikipedia.org/wiki/List_of_WCW_United_States_Heavyweight_Champions"),
        dict(k="Fightful", v="Jim Ross on his surgery, December 2023",
             href="https://www.fightful.com/wrestling/jim-ross-says-dean-malenko-underwent-brain-surgery-combat-effects-parkinson-s-disease"),
        dict(k="Last Word on Sports", v="Marie Malenko's NOAH debut, 2026",
             href="https://lastwordonsports.com/prowrestling/2026/02/04/marie-malenko-debuts-with-pro-wrestling-noah-in-japan/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/dean-malenko.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who was Dean Malenko's father?",
            a="Boris Malenko, a wrestler WWE.com calls one of Florida's most hated villains. He "
              "trained Dean at his school in Tampa. Dean's brother Joe Malenko also wrestled, and "
              "Dean's daughter Marie debuted in 2026.",
            q_ld="Who was Dean Malenko's father?",
            a_ld="Dean Malenko's father was the wrestler Boris Malenko, who trained him at his "
                 "school in Tampa, Florida. Dean's brother Joe Malenko was also a wrestler."),
        dict(
            q="What is Dean Malenko's real name?",
            a="Dean Shelly Simon. He was born on August 4, 1960, in Irvington, New Jersey, and is "
              "billed from Tampa, Florida. A 2011 WWE.com feature says he was born in Tampa.",
            q_ld="What is Dean Malenko's real name?",
            a_ld="Dean Malenko's real name is Dean Shelly Simon. He was born on August 4, 1960, in "
                 "Irvington, New Jersey, and was billed from Tampa, Florida."),
        dict(
            q="How many times was Dean Malenko WCW Cruiserweight champion?",
            a="Four, a WCW record: May 2, 1996 over Shinjiro Otani; October 27, 1996 over Rey "
              "Mysterio Jr. at Halloween Havoc; January 21, 1997 over Ultimo Dragon; and May 17, "
              "1998 over Chris Jericho at Slamboree.",
            q_ld="How many times did Dean Malenko win the WCW Cruiserweight Championship?",
            a_ld="Dean Malenko won the WCW Cruiserweight Championship four times, a WCW record: in "
                 "May 1996, October 1996, January 1997 and May 1998."),
        dict(
            q="Who was Ciclope?",
            a="Malenko in a mask. At Slamboree on May 17, 1998 he won a cruiserweight battle royal "
              "as Ciclope, unmasked, and beat Chris Jericho for the title. WCW vacated it on June 11 "
              "because he had not earned the shot as himself.",
            q_ld="Who was Ciclope in WCW?",
            a_ld="Ciclope was Dean Malenko in a mask. He won a cruiserweight battle royal as Ciclope "
                 "at Slamboree on May 17, 1998, then unmasked and beat Chris Jericho for the WCW "
                 "Cruiserweight Championship. The title was vacated on June 11, 1998."),
        dict(
            q="What happened between Dean Malenko and Eddie Guerrero in ECW?",
            a="They traded the ECW Television title a week apart in July 1995, then wrestled a "
              "2-out-of-3 falls draw on August 26, 1995 as their farewell before both left for WCW. "
              "The Wrestling Observer named it the 1995 Feud of the Year.",
            q_ld="What was the Dean Malenko vs Eddie Guerrero feud in ECW?",
            a_ld="Dean Malenko and Eddie Guerrero traded the ECW World Television Championship in "
                 "July 1995 and wrestled a 2-out-of-3 falls draw on August 26, 1995, their last ECW "
                 "match. The Wrestling Observer named it the 1995 Feud of the Year."),
        dict(
            q="Was Dean Malenko in the Four Horsemen?",
            a="Yes. Arn Anderson reformed the Horsemen on Nitro on September 14, 1998 with Ric Flair, "
              "Steve McMichael, Chris Benoit and Malenko. The group broke up in May 1999.",
            q_ld="Was Dean Malenko a member of the Four Horsemen?",
            a_ld="Yes. Dean Malenko joined the Four Horsemen when Arn Anderson reformed the group on "
                 "WCW Monday Nitro on September 14, 1998, with Ric Flair and Steve McMichael. The "
                 "group disbanded in May 1999."),
        dict(
            q="Who were the Radicalz?",
            a="Eddie Guerrero, Chris Benoit, Perry Saturn and Malenko, four WCW wrestlers who "
              "appeared together on Raw Is War on January 31, 2000. Malenko won the WWF Light "
              "Heavyweight title on March 13, 2000.",
            q_ld="Who were the Radicalz in WWF?",
            a_ld="The Radicalz were Eddie Guerrero, Chris Benoit, Dean Malenko and Perry Saturn, "
                 "former WCW wrestlers who debuted together on WWF Raw Is War on January 31, 2000."),
        dict(
            q="Is Dean Malenko in the WWE Hall of Fame?",
            a="Not in the sources checked. He is in the Hardcore Hall of Fame, Class of 2015, "
              "inducted at the 2300 Arena in Philadelphia.",
            q_ld="Is Dean Malenko in the WWE Hall of Fame?",
            a_ld="Dean Malenko is not listed as a WWE Hall of Fame inductee in the sources checked "
                 "as of November 9, 2026. He was inducted into the Hardcore Hall of Fame in 2015."),
        dict(
            q="Does Dean Malenko have Parkinson's disease?",
            a="Yes. He disclosed the diagnosis in 2019. In December 2023 Jim Ross said Malenko had "
              "brain surgery to stop the tremors.",
            q_ld="Does Dean Malenko have Parkinson's disease?",
            a_ld="Yes. Dean Malenko disclosed a Parkinson's disease diagnosis in 2019. In December "
                 "2023 Jim Ross reported that Malenko had brain surgery to stop Parkinson's tremors."),
        dict(
            q="What is Dean Malenko doing now?",
            a="He has been retired from the ring since December 2001. He joined AEW as a senior "
              "producer and coach in May 2019, and Jim Ross saw him working backstage at Dynamite "
              "in December 2023. No change to that role had been reported as of November 9, 2026.",
            q_ld="What is Dean Malenko doing in 2026?",
            a_ld="As of November 9, 2026, Dean Malenko is retired from wrestling. He joined AEW as a "
                 "senior producer and coach in May 2019, and no departure had been reported."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Dean Shelly Simon"),
        dict(label="Born", value="August 4, 1960",
             sub="Irvington, New Jersey &middot; age 66 &middot; WWE.com says Tampa"),
        dict(label="Billed from", value="Tampa, Florida"),
        dict(label="Height", value="5&#8242;10&#8243;", sub="178 cm, as billed"),
        dict(label="Weight", value="212 lb", sub="96 kg, as billed"),
        dict(label="Trained by", value="Boris Malenko", sub="his father; WWE.com adds Karl Gotch"),
        dict(label="Debut", value="February 18, 1985"),
        dict(label="ECW debut", value="August 27, 1994", sub="NWA World title tournament"),
        dict(label="WWF debut", value="January 31, 2000", sub="Raw Is War, with the Radicalz"),
        dict(label="Last match", value="December 2001",
             sub="DQ win over Chad Collyer, Heartland Wrestling Association"),
        dict(label="Family", value="Boris (father) &middot; Joe (brother) &middot; Marie (daughter)"),
        dict(label="Also known as", value="The Iceman &middot; The Shooter &middot; Ciclope"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1960-08-04",
    bornplace="Irvington, New Jersey, United States",
    nationality="United States",
    height_cm=178,
    weight_kg=96,
    ld=dict(
        alternateName=["Dean Shelly Simon", "The Man of 1,000 Holds", "The Iceman", "The Shooter",
                       "Ciclope"],
        award=["WCW Cruiserweight Championship (4 reigns, 1996-1998)",
               "WCW United States Heavyweight Championship (1 reign, 1997)",
               "WCW World Tag Team Championship (1 reign, 1999)",
               "ECW World Television Championship (2 reigns, 1994-1995)",
               "ECW World Tag Team Championship (1 reign, 1995)",
               "WWF Light Heavyweight Championship (2 reigns, 2000-2001)",
               "Pro Wrestling Illustrated PWI 500 No. 1 (1997)",
               "Wrestling Observer Best Technical Wrestler (1996, 1997)",
               "Hardcore Hall of Fame (2015)"],
        knowsAbout=["Professional wrestling", "Catch wrestling", "WCW", "ECW", "WWE", "AEW",
                    "Wrestling production"],
        description="Dean Malenko is an American retired professional wrestler and producer, the "
                    "son of Boris Malenko. Known as the Man of 1,000 Holds, he was a two-time ECW "
                    "Television champion, a record four-time WCW Cruiserweight champion, WCW United "
                    "States champion and two-time WWF Light Heavyweight champion. Pro Wrestling "
                    "Illustrated ranked him No. 1 in 1997. He was a WWE producer from 2001 to 2019 "
                    "and joined AEW as a senior producer and coach in 2019.",
        sameAs=["https://en.wikipedia.org/wiki/Dean_Malenko"],
    ),
)
