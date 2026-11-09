# -*- coding: utf-8 -*-
"""Shane Douglas - dossier data.

Compiled November 9, 2026, from data/shane-douglas.md (every fact there carries a
URL). New page; there was no old page to harvest. He is alive and semi-active:
PWInsider wrote on May 13, 2026 that he "still occasionally wrestles," and he
entered the Beaver County (Pennsylvania) Sports Hall of Fame on June 13, 2026.

Deliberate omissions:
  * No career win-loss total. None was verified; Cagematch is JS-gated.
  * No Signature section. No star rating for any Douglas match was verified.
  * No walk-out band. His entrance themes were not confirmed in an opened source.
  * No Right Now pulse and no social links. No official account was verified.
  * Undated bouts (Slamboree 2000 over Ric Flair, the Great American Bash 2000
    tables match with The Wall, Mayhem 2000, Slammiversary 2009) are in prose,
    not the record table, because no opened source gave their dates.
  * Chris Benoit is named in plain text as a Triple Threat and Revolution member
    (site rule: never linked, no card).
"""

ROWS = [
    # ---- UWF / early
    dict(result="W", date="1987-08-03", promo="IND",
         event="UWF", opponent="Eddie Gilbert",
         stip="Title change, his first singles title", title="UWF Television Championship"),
    dict(result="L", date="1987-09-02", promo="IND",
         event="UWF, Cajundome", opponent="Terry Taylor",
         stip="Title change", title="UWF Television Championship"),
    # ---- WWF 1990-1991
    dict(result="W", date="1990-06-18", promo="WWF",
         event="Prime Time Wrestling", opponent="Bob Bradley",
         stip="WWF debut of the 1990 run", title=""),
    dict(result="W", date="1991-01-03", promo="WWF",
         event="House show, Scranton", opponent="Dino Bravo",
         stip="Upset win", title=""),
    dict(result="L", date="1991-01-19", promo="WWF", type="tag",
         event="Royal Rumble", opponent="The 1991 Rumble field",
         stip="Entered No. 17, lasted 26:23, eliminated by Brian Knobbs", title=""),
    dict(result="L", date="1991-06-15", promo="WWF",
         event="WWF television", opponent="Dino Bravo",
         stip="His last televised WWF match of the run", title=""),
    dict(result="W", date="1991-08-02", promo="WWF", type="tag",
         event="House show, Pittsburgh", opponent="The Orient Express",
         stip="Tag, with Marty Jannetty; his last match before leaving to care for his father",
         title=""),
    # ---- WCW 1992-1993
    dict(result="W", date="1992-09-12", promo="WCW",
         event="WCW Saturday Night", opponent="Super Invader",
         stip="WCW return as a babyface", title=""),
    dict(result="W", date="1992-11-18", promo="WCW", type="tag", landmark=True,
         event="Clash of the Champions XXI", opponent="Barry Windham & Dustin Rhodes",
         stip="Tag, with Ricky Steamboat, Macon, Georgia",
         title="NWA & WCW World Tag Team Championship"),
    dict(result="L", date="1993-03-02", promo="WCW", type="tag",
         event="WorldWide taping, Macon", opponent="The Hollywood Blonds",
         stip="Steve Austin and Brian Pillman end a 104-day reign; aired March 27",
         title="NWA & WCW World Tag Team Championship"),
    dict(result="L", date="1993-05-01", promo="WCW",
         event="WCW", opponent="Paul Orndorff",
         stip="Computer Contenders Challenge", title=""),
    # ---- ECW 1993-1995
    dict(result="W", date="1993-09-09", promo="ECW",
         event="Hardcore TV, Roanoke", opponent="Tito Santana",
         stip="Awarded by forfeit; first ECW title reign (date per the title list)",
         title="ECW Heavyweight Championship"),
    dict(result="L", date="1993-10-02", promo="ECW",
         event="NWA Bloodfest", opponent="Sabu",
         stip="Ends a 23-day reign in Sabu's second ECW match", title="ECW Heavyweight Championship"),
    dict(result="W", date="1993-12-26", promo="ECW",
         event="Holiday Hell", opponent="Tommy Dreamer",
         stip="Peak of their late-1993 feud", title=""),
    dict(result="D", date="1994-02-05", promo="ECW", type="tag",
         event="The Night the Line Was Crossed", opponent="Terry Funk & Sabu",
         stip="Three Way Dance, one-hour draw; Funk retained", title="ECW Heavyweight Championship"),
    dict(result="W", date="1994-03-26", promo="ECW", landmark=True,
         event="Ultimate Jeopardy", opponent="Terry Funk",
         stip="Steel cage, Devon, Pennsylvania; begins a 385-day reign",
         title="ECW Heavyweight Championship"),
    dict(result="W", date="1994-08-27", promo="ECW",
         event="NWA World Title Tournament", opponent="The Tazmaniac",
         stip="Quarterfinal, ECW Arena", title="NWA World Heavyweight Championship (vacant)"),
    dict(result="W", date="1994-08-27", promo="ECW",
         event="NWA World Title Tournament", opponent="Dean Malenko",
         stip="Semifinal, ECW Arena", title="NWA World Heavyweight Championship (vacant)"),
    dict(result="W", date="1994-08-27", promo="ECW", landmark=True,
         event="NWA World Title Tournament", opponent="2 Cold Scorpio",
         stip="Final, 12:52; he throws the NWA belt down and declares the ECW world title",
         title="NWA World Heavyweight Championship"),
    dict(result="L", date="1995-04-15", promo="ECW", landmark=True,
         event="Hostile City Showdown", opponent="The Sandman",
         stip="Woman turns on him; ends the 385-day reign", title="ECW World Heavyweight Championship"),
    # ---- WWF 1995
    dict(result="W", date="1995-09-24", promo="WWF",
         event="In Your House 3", opponent="Razor Ramon",
         stip="As Dean Douglas, after interference by the 1-2-3 Kid", title=""),
    dict(result="W", date="1995-10-22", promo="WWF",
         event="In Your House 4", opponent="Shawn Michaels",
         stip="Awarded the title by forfeit, Winnipeg", title="WWF Intercontinental Championship"),
    dict(result="L", date="1995-10-22", promo="WWF", landmark=True,
         event="In Your House 4", opponent="Razor Ramon",
         stip="Surprise defense the same night, 11:01; the shortest Intercontinental reign",
         title="WWF Intercontinental Championship"),
    # ---- ECW 1996-1999
    dict(result="W", date="1997-04-13", promo="ECW",
         event="Barely Legal", opponent="Pitbull #2",
         stip="ECW's first pay-per-view; Rick Rude unmasked as the mystery man",
         title="ECW World Television Championship"),
    dict(result="L", date="1997-06-07", promo="ECW",
         event="Wrestlepalooza", opponent="Taz",
         stip="Ends a 329-day TV title reign", title="ECW World Television Championship"),
    dict(result="W", date="1997-08-17", promo="ECW", type="tag", landmark=True,
         event="Hardcore Heaven", opponent="Sabu & Terry Funk",
         stip="Three-way, Fort Lauderdale; third world title reign",
         title="ECW World Heavyweight Championship"),
    dict(result="L", date="1997-10-16", promo="ECW",
         event="Hardcore TV taping, New York", opponent="Bam Bam Bigelow",
         stip="Title change after 60 days", title="ECW World Heavyweight Championship"),
    dict(result="W", date="1997-11-30", promo="ECW", landmark=True,
         event="November to Remember", opponent="Bam Bam Bigelow",
         stip="25:02, belly-to-belly through a table, Monaca, Pennsylvania; begins a 406-day reign",
         title="ECW World Heavyweight Championship"),
    dict(result="L", date="1999-01-10", promo="ECW", landmark=True,
         event="Guilty as Charged", opponent="Taz",
         stip="Kissimmee, Florida; ends the longest reign in the title's history",
         title="ECW World Heavyweight Championship"),
    dict(result="W", date="1999-04-15", promo="ECW",
         event="ECW", opponent="Justin Credible",
         stip="Pittsburgh Plunge; his last ECW match", title=""),
    # ---- WCW 2000-2001
    dict(result="W", date="2000-04-16", promo="WCW", type="tag", landmark=True,
         event="Spring Stampede", opponent="Lex Luger & Ric Flair",
         stip="Tag, with Buff Bagwell; tournament final, Chicago",
         title="WCW World Tag Team Championship (vacant)"),
    dict(result="L", date="2000-05-15", promo="WCW", type="tag",
         event="Nitro, Biloxi", opponent="KroniK",
         stip="Ends a 29-day reign", title="WCW World Tag Team Championship"),
    dict(result="W", date="2000-05-22", promo="WCW",
         event="Nitro, Grand Rapids", opponent="Terry Funk",
         stip="Chris Candido as guest referee", title="WCW Hardcore Championship"),
    dict(result="L", date="2000-05-23", promo="WCW", type="tag",
         event="Thunder, Saginaw", opponent="Terry Funk & Norman Smiley",
         stip="Handicap match, Funk dressed as Ralphus; a one-day reign",
         title="WCW Hardcore Championship"),
    dict(result="W", date="2001-01-14", promo="WCW", landmark=True,
         event="Sin", opponent="General Rection",
         stip="First Blood Chain match, 11:36, Indianapolis",
         title="WCW United States Heavyweight Championship"),
    dict(result="L", date="2001-02-05", promo="WCW",
         event="WCW", opponent="Rick Steiner",
         stip="Title change", title="WCW United States Heavyweight Championship"),
    # ---- TNA
    dict(result="W", date="2003-09-17", promo="TNA", landmark=True,
         event="TNA", opponent="Raven",
         stip="Hair vs hair", title=""),
]

DATA = dict(
    slug="shane-douglas",
    name="Shane Douglas",
    realname="Troy Allan Martin",
    epithet="The Franchise",
    hook="Record, Titles & the Throwdown",
    art="shane-douglas",

    meta_desc=("Shane Douglas, The Franchise: the Dynamic Dudes, the August 27, 1994 NWA title "
               "throwdown that made ECW a world title, four ECW World Heavyweight reigns including "
               "the 406-day record, Dean Douglas and the 1995 Intercontinental title, WCW and TNA. "
               "Full sourced record and career."),
    og_desc=("The Franchise: the night he threw down the NWA belt, four ECW World title reigns, "
             "the Triple Threat, Dean Douglas, The Revolution in WCW, TNA and Extreme Rising, all sourced."),
    tw_desc="Shane Douglas won the NWA title on August 27, 1994, threw it on the mat, and turned ECW into a world promotion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1982",
    height_imp="6&#8242;0&#8243;",
    weight_lb="240",
    vitals_tagline="The Franchise of ECW",
    support_note="Official &middot; Read",
    sp_items=[
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit",
             href="https://www.wwe.com/superstars/shane-douglas"),
        dict(ic="ECW", title="ECW on Wrestle Lore", sub="The promotion he named a world title for",
             tag="Read", href="/promotions/ecw/"),
        dict(ic="NWA", title="NWA on Wrestle Lore", sub="The belt he threw down",
             tag="Read", href="/promotions/nwa/"),
        dict(ic="ECW", title="ECW World Championship", sub="Title lineage", tag="Read", charity=True,
             href="/titles/ecw-world-championship/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="ECW World Champion &times;4 &middot; the 1994 NWA throwdown &middot; 406-day reign",
    hero_tag="New Brighton, Pennsylvania &middot; billed from Pittsburgh &middot; <em>UWF &middot; WCW "
             "&middot; WWF &middot; ECW &middot; TNA &middot; 1982&ndash;present</em>",
    now_label="NOW",
    now_bold="Semi-active, Beaver County Hall of Famer",
    now_tail=(" &middot; still wrestles now and then, per PWInsider in May 2026; inducted into the "
              "Beaver County Sports Hall of Fame on June 13, 2026"),
    hstats=[
        dict(value="4",    x=True,  label="ECW World Title Reigns"),
        dict(value="406",  x=False, label="Day Reign, ECW Record"),
        dict(value="2",    x=True,  label="ECW TV Title Reigns"),
        dict(value="1994", x=False, label="The NWA Throwdown"),
    ],
    ghost_link="From a Dynamic Dude to the man who threw down the NWA title",
    vlabel="Est. 1982 &middot; New Brighton, Pennsylvania",
    mono="F",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Shane Douglas</b> is the reason the original "
        '<a href="/promotions/ecw/">ECW</a> had a world title. On August 27, 1994, in the ECW '
        "Arena, he beat The Tazmaniac, Dean Malenko and 2 Cold Scorpio to win a tournament for the "
        'vacant world title of the <a href="/promotions/nwa/">NWA</a>. Then he threw the '
        "belt on the mat, picked up the ECW title and called himself the ECW Heavyweight Champion "
        "of the world. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">8/27/94</span>'
        '<span class="pull-cap">the night Eastern Championship Wrestling broke from the NWA and became Extreme</span></span>'
        "&ldquo;I am not the man who accepts a torch to be handed down to me from an organization "
        "that died,&rdquo; he said, in a speech Paul Heyman had pitched to Tod Gordon first. "
        'Eastern Championship Wrestling left the NWA and became Extreme. WWE counts the '
        '<a href="/titles/ecw-world-championship/">ECW World Heavyweight Championship</a> from that '
        "night.",

        "He was born Troy Allan Martin in New Brighton, Pennsylvania, on November 21, 1964, and "
        "trained with Dominic DeNucci alongside Mick Foley. He graduated cum laude from Bethany "
        "College in 1986 and turned down medical school to keep wrestling. Eddie Gilbert and Missy "
        "Hyatt gave him the Shane Douglas name in the UWF in 1987, where he took the Television "
        "title from Gilbert. In WCW in 1989 he and Johnny Ace were the Dynamic Dudes, managed by "
        "Jim Cornette. The act never caught on and split in 1990. His first real WCW success came "
        "later: the NWA and WCW World Tag Team titles with Ricky Steamboat, won on November 18, "
        "1992 and held for 104 days.",

        "ECW made him The Franchise. He held its top title four times. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">406</span>'
        '<span class="pull-cap">days as ECW World Heavyweight Champion, November 30, 1997 to January 10, 1999, the longest reign in the title&rsquo;s history</span></span>'
        "The second reign began in a cage against Terry Funk on March 26, 1994 and ran 385 days "
        "until Woman turned on him and The Sandman took the belt. He left for the WWF in July 1995 "
        "as Dean Douglas, a college dean. At In Your House 4 on October 22, 1995 he was handed the "
        "Intercontinental title when Shawn Michaels could not compete, then lost it to Razor Ramon "
        "in 11 minutes. Back in ECW with Francine he held the TV title for 329 days, led the Triple "
        "Threat with Bam Bam Bigelow and Chris Candido, and beat Bigelow at November to Remember "
        "1997 for the reign that lasted 406 days. Taz ended it on January 10, 1999.",

        "Two claims about him need care. His first ECW title came by forfeit from Tito Santana in "
        "September 1993; the title list dates it September 9 and his Wikipedia biography says "
        "September 14. This page uses the title list. Wikipedia also counts his August 27, 1994 "
        "NWA reign, which he discarded within minutes. The WCW tag title list shows one reign with "
        "Buff Bagwell, not the two his biography's prose suggests, so this page counts two WCW tag "
        "reigns in all: one with Steamboat and one with Bagwell. MLW does not recognize the "
        "inaugural title he won at its 2001 Genesis tournament and threw away.",

        "In WCW from July 1999 he captained The Revolution with Dean Malenko, Perry Saturn and "
        "Chris Benoit, won the tag titles with Buff Bagwell at Spring Stampede 2000, held the "
        "Hardcore title for a day, and took the United States title from General Rection at Sin in "
        "January 2001. He was XPW's last world champion, joined "
        '<a href="/promotions/tna/">TNA</a> in June 2003, beat Raven in a hair match, and later '
        "managed The Naturals. In 2012 he founded Extreme Reunion, soon renamed Extreme Rising; it "
        "closed in April 2014. He has taught high school, wrestles now and then, and in June 2026 "
        "entered the Beaver County Sports Hall of Fame in his home county.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "WWF", "WCW", "ECW", "TNA"],
        promo_labels={"IND": "UWF", "WWF": "WWF", "WCW": "WCW", "ECW": "ECW", "TNA": "TNA"},
        stats=[
            ("4&times;", "ECW World titles"),
            ("406",      "Day reign"),
            ("2&times;", "ECW TV titles"),
            ("1994",     "NWA throwdown"),
            ("1995",     "IC champion"),
            ("2001",     "WCW US champion"),
        ],
        lead=("Thirty-seven documented bouts and title changes from 1987 to 2003, a highlight set "
              "and not a career count. No career win&ndash;loss total is published because none "
              "was verified. Two rows are forfeits, scored as wins because he left with the belt. "
              "Matches with no date in an opened source, like Slamboree 2000 against Ric Flair, "
              "are in the prose instead. Filter by promotion or match type, tap a column header "
              "to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("4&times;", "ECW World"),
            ("2&times;", "ECW Television"),
            ("2&times;", "WCW World Tag"),
            ("1&times;", "Intercontinental"),
        ],
        lead=("Four ECW world titles and the belt he refused. He also won tag gold in WCW twice, "
              "the United States title once, and the shortest Intercontinental reign on record."),
        rows=[
            dict(ic="ECW", name="ECW World Heavyweight Championship", count="4",
                 sub="September 9, 1993, by forfeit from Tito Santana, lost to Sabu October 2 "
                     "&middot; March 26, 1994, cage win over Terry Funk, <b>385 days</b>, lost to The "
                     "Sandman April 15, 1995 &middot; August 17, 1997, three-way at Hardcore Heaven, lost "
                     "to Bam Bam Bigelow October 16 &middot; November 30, 1997 over Bigelow, <b>406 "
                     "days</b>, lost to Taz January 10, 1999"),
            dict(ic="TV", name="ECW World Television Championship", count="2",
                 sub="May 11, 1996, A Matter of Respect &middot; July 13, 1996, Heat Wave, ending "
                     "Chris Jericho&rsquo;s 21-day reign; <b>329 days</b>, lost to Taz at Wrestlepalooza, "
                     "June 7, 1997"),
            dict(ic="NWA", name="NWA World Heavyweight Championship", count="1",
                 sub="Won the tournament final over 2 Cold Scorpio, August 27, 1994, then threw it "
                     "down the same night"),
            dict(ic="T", name="NWA &amp; WCW World Tag Team Championship", count="1",
                 sub="With Ricky Steamboat &middot; November 18, 1992, Clash of the Champions XXI, "
                     "over Barry Windham and Dustin Rhodes &middot; 104 days, lost to the Hollywood "
                     "Blonds (taped March 2, aired March 27, 1993)"),
            dict(ic="T", name="WCW World Tag Team Championship", count="2",
                 sub="The Steamboat reign above &middot; with Buff Bagwell, April 16, 2000, Spring "
                     "Stampede tournament final over Lex Luger and Ric Flair; 29 days, lost to KroniK "
                     "May 15, 2000"),
            dict(ic="IC", name="WWF Intercontinental Championship", count="1",
                 sub="October 22, 1995, In Your House 4, Winnipeg &middot; awarded by forfeit from "
                     "Shawn Michaels, lost to Razor Ramon the same night in 11:01"),
            dict(ic="US", name="WCW United States Heavyweight Championship", count="1",
                 sub="January 14, 2001, Sin, First Blood Chain match over General Rection &middot; "
                     "lost to Rick Steiner February 5, 2001"),
            dict(ic="HC", name="WCW Hardcore Championship", count="1",
                 sub="May 22, 2000, Nitro, from Terry Funk &middot; one day"),
            dict(ic="TV", name="UWF Television Championship", count="1",
                 sub="August 3, 1987, from Eddie Gilbert &middot; lost to Terry Taylor September 2, 1987"),
            dict(ic="X", name="XPW World Heavyweight Championship", count="1",
                 sub="July 2002, from Johnny Webb &middot; the last champion before XPW closed on "
                     "March 8, 2003"),
            dict(ic="IN", name="Independent titles, 2017&ndash;2018", count="3",
                 sub="Pro Wrestling All-Stars Detroit Heavyweight (March 24, 2017) &middot; XICW "
                     "Xtreme Intense (May 13, 2017) &middot; WBW Heavyweight (March 3, 2018)"),
            dict(ic="HOF", name="Beaver County Sports Hall of Fame", count="1",
                 sub="Class of 2026 &middot; banquet June 13, 2026, The Club at Shadow Lakes"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He was usually the one doing the talking.",
        cards=[
            dict(era="WCW &middot; 1989&ndash;1990",
                 name="The Dynamic Dudes",
                 members="Shane Douglas, Johnny Ace; managed by Jim Cornette",
                 desc="A babyface team that never caught on. They toured All "
                      "Japan in August and September 1989 and split in 1990 over booking."),
            dict(era="ECW &middot; 1993",
                 name="Hotstuff International",
                 members="Joined at his ECW heel debut",
                 desc="His first ECW home, from his debut on August 24, 1993."),
            dict(era="ECW &middot; 1995",
                 name="The Triple Threat",
                 members="Shane Douglas, Chris Benoit, Dean Malenko",
                 desc="The first version, formed in early 1995 around his world title reign."),
            dict(era="ECW &middot; 1996&ndash;1998",
                 name="The Triple Threat, revived",
                 members="Shane Douglas with Bam Bam Bigelow, Chris Candido and Brian Lee at different times; Francine",
                 desc="WWE.com lists those three as members at different points. Bigelow later "
                      "became his opponent and took the world title from him."),
            dict(era="WCW &middot; 1999",
                 name="The Revolution",
                 members="Shane Douglas, Dean Malenko, Perry Saturn, Chris Benoit",
                 desc="Formed on Nitro on July 19, 1999, with Douglas as captain."),
            dict(era="TNA &middot; 2004&ndash;2007",
                 name="The New Franchise, then The Naturals",
                 members="Michael Shane and Tracy; later manager of The Naturals",
                 desc="Michael Shane turned on him on May 5, 2004. He managed The Naturals from "
                      "2006 and released Chase Stevens in storyline on October 10, 2007."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Six names. Only one of them stuck.",
        cards=[
            dict(mono="TO", era="Independents &middot; WWF &middot; 1982&ndash;1986", name="Troy Orndorff, Troy Martin, Mike Kelly",
                 desc="A debut as Paul Orndorff's storyline nephew, then WWF enhancement work as "
                      "Martin and four matches as Mike Kelly in autumn 1986."),
            dict(mono="SD", era="UWF &middot; WCW &middot; WWF &middot; 1987&ndash;1993", name="Shane Douglas",
                 desc="The babyface name from Eddie Gilbert and Missy Hyatt. UWF TV champion, "
                      "Dynamic Dude, and Ricky Steamboat's tag partner."),
            dict(mono="F", era="ECW &middot; 1993&ndash;1999", name="The Franchise",
                 desc="The heel who killed the NWA on the microphone. Four world titles, two TV "
                      "titles, and Francine at ringside."),
            dict(mono="DD", era="WWF &middot; 1995", name="Dean Douglas",
                 desc="A college dean character, drawn from his teaching career. WWE.com "
                      "says fans saw it as a retread of The Genius."),
            dict(mono="RV", era="WCW &middot; 1999&ndash;2001", name="The Franchise in WCW",
                 desc="Captain of The Revolution, Buff Bagwell's tag partner, and United States "
                      "champion after beating General Rection at Sin."),
            dict(mono="ER", era="2001&ndash;present", name="Promoter and teacher",
                 desc="XPW champion and booker, TNA manager, Extreme Rising founder, high school "
                      "teacher, and an occasional wrestler into his sixties."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A history graduate who rewrote a title history.",
        rows=[
            dict(year="1982", title="Debut",
                 desc="Trained by Dominic DeNucci with Mick Foley; starts as Troy Orndorff."),
            dict(year="1987", title="UWF Television champion",
                 desc="Becomes Shane Douglas in June and takes the TV title from Eddie Gilbert on "
                      "August 3. Loses it to Terry Taylor on September 2."),
            dict(year="1989", title="The Dynamic Dudes",
                 desc="Teams with Johnny Ace in WCW under Jim Cornette and tours All Japan."),
            dict(year="1990", title="WWF",
                 desc="The Dudes split. He debuts on Prime Time Wrestling on June 18 and subs for "
                      "Shawn Michaels in The Rockers in August."),
            dict(year="1991", title="Royal Rumble, then home",
                 desc="Lasts 26:23 in the Rumble and leaves the WWF in August to care for his father."),
            dict(year="1992", title="Tag champion with Steamboat",
                 desc="Returns to WCW on September 12 and wins the NWA and WCW tag titles with Ricky "
                      "Steamboat on November 18."),
            dict(year="1993", title="ECW",
                 desc="Loses the tag titles to the Hollywood Blonds, debuts in ECW on August 24, "
                      "and holds its title for 23 days before Sabu takes it."),
            dict(year="1994", title="The throwdown",
                 desc="Beats Terry Funk in a cage on March 26, then wins the NWA tournament on "
                      "August 27 and throws the belt down."),
            dict(year="1995", title="Dean Douglas",
                 desc="Loses the ECW title to The Sandman on April 15, joins the WWF in July, and "
                      "holds the Intercontinental title for one match on October 22."),
            dict(year="1996", title="Back to ECW",
                 desc="Returns with Francine and wins the TV title on May 11 and again on July 13."),
            dict(year="1997", title="Third and fourth reigns",
                 desc="Wins the world title at Hardcore Heaven on August 17, loses it to Bam Bam "
                      "Bigelow on October 16, and wins it back on November 30."),
            dict(year="1999", title="406 days, then WCW",
                 desc="Taz ends the reign on January 10. He quits ECW in May and forms The "
                      "Revolution on Nitro on July 19."),
            dict(year="2000", title="WCW titles",
                 desc="Tag champion with Buff Bagwell on April 16, beats Ric Flair at Slamboree, "
                      "and holds the Hardcore title for a day in May."),
            dict(year="2001", title="United States champion",
                 desc="Wins the title at Sin on January 14 and loses it to Rick Steiner on "
                      "February 5."),
            dict(year="2002", title="XPW champion",
                 desc="Takes the XPW title from Johnny Webb in July and holds it until XPW closes "
                      "on March 8, 2003."),
            dict(year="2003", title="TNA",
                 desc="Debuts on June 11 and beats Raven in a hair match on September 17."),
            dict(year="2009", title="Last TNA run",
                 desc="Loses to Christopher Daniels at Slammiversary and leaves the company again."),
            dict(year="2012", title="Extreme Reunion",
                 desc="Founds the promotion, is escorted out of a Raw taping on March 19 for a "
                      "publicity stunt, and runs the first show on April 28. It becomes Extreme Rising."),
            dict(year="2014", title="Extreme Rising closes",
                 desc="The company cancels all events on April 22."),
            dict(year="2017", title="Independent titles",
                 desc="Wins belts in Detroit in 2017 and the WBW title in 2018."),
            dict(year="2026", title="Hall of Fame at home",
                 desc="Inducted into the Beaver County Sports Hall of Fame on June 13. He still "
                      "wrestles occasionally."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he traded the ECW title with.",
        cards=[
            dict(name="Terry Funk", slug="terry-funk",
                 desc="A one-hour draw in a three-way with Sabu in February 1994, then the cage "
                      "match on March 26, 1994 that gave Douglas the title he would throw the NWA "
                      "belt down for. Douglas beat him again at Hardcore Heaven 1997 and traded the "
                      "WCW Hardcore title with him in May 2000."),
            dict(name="Sabu", slug="sabu",
                 desc="Took Douglas's first ECW title at NWA Bloodfest on October 2, 1993. Douglas "
                      "took the world title from him in a three-way at Hardcore Heaven on August 17, "
                      "1997."),
            dict(name="Taz", slug="taz",
                 desc="Douglas beat the Tazmaniac in the 1994 tournament quarterfinal. Taz answered "
                      "by taking his TV title on June 7, 1997 and ending the 406-day reign on "
                      "January 10, 1999."),
            dict(name="Bam Bam Bigelow", slug="bam-bam-bigelow",
                 desc="A Triple Threat partner who turned on him and won the world title on October "
                      "16, 1997. Douglas won it back at November to Remember on November 30 with a "
                      "belly-to-belly through a table."),
            dict(name="Razor Ramon", slug="razor-ramon",
                 desc="Dean Douglas beat him at In Your House 3 with help from the 1-2-3 Kid. Four "
                      "weeks later Ramon took the Intercontinental title from him in 11:01."),
            dict(name="Tommy Dreamer", slug="tommy-dreamer",
                 desc="His first ECW feud, late in 1993. Douglas beat Dreamer at Holiday Hell, weeks "
                      "after filling in as his tag partner on December 4."),
            dict(name="Raven", slug="raven",
                 desc="Lost his hair to Douglas in TNA on September 17, 2003."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Teaching",
        lead="The classroom came before the dean.",
        rows=[
            dict(when="1986", title="Bethany College", kind="School",
                 desc="Graduated cum laude in history and political science."),
            dict(when="Teacher", title="Beaver Area High School", kind="Work",
                 desc="Taught there and works as a motivational speaker. The Dean Douglas character "
                      "came from this."),
            dict(when="2005", title="Hardcore Homecoming", kind="Producer",
                 desc="Co-produced the ECW alumni show. He also booked XPW."),
            dict(when="2013", title="Pro Wrestlers vs Zombies", kind="Film",
                 desc="Producer and cast member. Wikipedia dates it 2013; its IMDb entry is titled 2014."),
            dict(when="Podcast", title="Franchised with Shane Douglas", kind="Podcast",
                 desc="His podcast, confirmed here from listings only."),
            dict(when="2026", title="Going Ringside, episode 183", kind="Interview",
                 desc="A News4Jax podcast episode with Douglas, posted March 25, 2026."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("406", "Day ECW World reign"),
            ("329", "Day ECW TV reign"),
            ("11:01", "IC title lasted"),
        ],
        rows=[
            dict(name="Longest ECW World Heavyweight reign",
                 sub="406 days, November 30, 1997 to January 10, 1999."),
            dict(name="First ECW World Heavyweight Champion as WWE counts it",
                 sub="WWE starts the title's history on August 27, 1994, the night of the throwdown."),
            dict(name="Won the 1994 NWA World Title Tournament",
                 sub="Three wins in one night: The Tazmaniac, Dean Malenko, 2 Cold Scorpio."),
            dict(name="The shortest Intercontinental reign",
                 sub="Awarded the title at In Your House 4 and lost it in an 11:01 match the same night."),
            dict(name="Champion in four national promotions",
                 sub="Titles in the UWF, WCW, the WWF and ECW, then XPW and MLW."),
            dict(name="XPW's last world champion",
                 sub="From July 2002 until the company closed on March 8, 2003."),
            dict(name="Beaver County Sports Hall of Fame",
                 sub="Class of 2026, one of ten inductees."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. His MLW title "
                  "is not recognized by MLW, and Wikipedia's long list of independent titles is not "
                  "adopted as a count."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official profile", href="https://www.wwe.com/superstars/shane-douglas"),
        dict(k="WWE.com", v="Birth of Extreme", href="https://www.wwe.com/classics/ecw/birth-of-extreme"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Shane_Douglas"),
        dict(k="Wikipedia", v="1994 NWA World Title Tournament", href="https://en.wikipedia.org/wiki/NWA_World_Title_Tournament"),
        dict(k="Wikipedia", v="ECW World Heavyweight Champions", href="https://en.wikipedia.org/wiki/List_of_ECW_World_Heavyweight_Champions"),
        dict(k="Wikipedia", v="In Your House 4", href="https://en.wikipedia.org/wiki/In_Your_House_4"),
        dict(k="F4W", v="August 27 in wrestling history", href="https://www.f4wonline.com/news/other-wrestling/daily-pro-wrestling-history-shane-douglas-wins-throws-down-nwa-title"),
        dict(k="PWInsider", v="Beaver County Hall of Fame, May 2026", href="https://pwinsider.com/article/207854/shane-douglas-to-enter-beaver-county-pa-sports-hall-of-fame-next-month.html?p=1"),
        dict(k="Wrestle Lore", v="ECW World Championship lineage", href="/titles/ecw-world-championship/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/shane-douglas.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Why did Shane Douglas throw down the NWA title?",
            a="To break ECW away from the NWA. After winning the NWA World Title Tournament on August "
              "27, 1994 at the ECW Arena, he threw the belt down and declared himself the ECW "
              "Heavyweight Champion of the world. Paul Heyman planned it with Tod Gordon, and "
              "Douglas had permission to back out mid-speech. Eastern Championship Wrestling then "
              "became Extreme Championship Wrestling.",
            q_ld="Why did Shane Douglas throw down the NWA World Heavyweight Championship?",
            a_ld="Shane Douglas threw down the NWA World Heavyweight Championship on August 27, 1994, "
                 "minutes after winning a tournament for it at the ECW Arena, to break Eastern "
                 "Championship Wrestling away from the NWA. He declared himself ECW Heavyweight "
                 "Champion of the world, and the promotion became Extreme Championship Wrestling. "
                 "Paul Heyman planned the angle."),
        dict(
            q="How many times was Shane Douglas ECW World Champion?",
            a="Four: from September 1993 (by forfeit from Tito Santana), from March 26, 1994 (385 "
              "days), from August 17, 1997 (60 days), and from November 30, 1997 (406 days, the "
              "longest reign in the title's history). WWE counts reigns only from August 27, 1994.",
            q_ld="How many times was Shane Douglas ECW World Heavyweight Champion?",
            a_ld="Shane Douglas held the ECW World Heavyweight Championship four times, in 1993, "
                 "1994 to 1995, 1997, and 1997 to 1999. His fourth reign, 406 days from November 30, "
                 "1997 to January 10, 1999, is the longest in the title's history."),
        dict(
            q="Who were the Dynamic Dudes?",
            a="Shane Douglas and Johnny Ace (John Laurinaitis), a WCW babyface tag team in 1989 "
              "managed by Jim Cornette. They toured All Japan that summer, never caught on with "
              "fans, and split in 1990.",
            q_ld="Who were the Dynamic Dudes in WCW?",
            a_ld="The Dynamic Dudes were Shane Douglas and Johnny Ace (John Laurinaitis), a WCW tag "
                 "team formed in 1989 and managed by Jim Cornette. The team broke up in 1990."),
        dict(
            q="How long was Dean Douglas Intercontinental Champion?",
            a="One match. At In Your House 4 in Winnipeg on October 22, 1995, Shawn Michaels "
              "forfeited the title to him. Gorilla Monsoon ordered an immediate defense against "
              "Razor Ramon, who won in 11:01. It is the shortest Intercontinental reign.",
            q_ld="How long did Dean Douglas hold the WWF Intercontinental Championship?",
            a_ld="Dean Douglas, played by Shane Douglas, was awarded the WWF Intercontinental "
                 "Championship by forfeit at In Your House 4 on October 22, 1995 and lost it to "
                 "Razor Ramon in an 11:01 match the same night, the shortest reign in the title's "
                 "history."),
        dict(
            q="What was the Triple Threat in ECW?",
            a="Douglas's stable. The first version in 1995 had Chris Benoit and Dean Malenko. "
              "After his WWF stint WWE.com lists Bam Bam Bigelow, Chris Candido and Brian Lee as "
              "members at different times, with Francine as valet.",
            q_ld="What was the Triple Threat in ECW?",
            a_ld="The Triple Threat was Shane Douglas's ECW stable. In 1995 it included Chris "
                 "Benoit and Dean Malenko; later versions included Bam Bam Bigelow, Chris Candido "
                 "and Brian Lee, with Francine as valet."),
        dict(
            q="What titles did Shane Douglas win in WCW?",
            a="The NWA and WCW World Tag Team titles with Ricky Steamboat (November 18, 1992), the "
              "WCW World Tag Team title with Buff Bagwell (April 16, 2000), the WCW Hardcore title "
              "for one day (May 22, 2000), and the United States title at Sin (January 14, 2001).",
            q_ld="What championships did Shane Douglas win in WCW?",
            a_ld="In WCW Shane Douglas won the NWA and WCW World Tag Team Championships with Ricky "
                 "Steamboat in 1992, the WCW World Tag Team Championship with Buff Bagwell in 2000, "
                 "the WCW Hardcore Championship in 2000, and the WCW United States Heavyweight "
                 "Championship at Sin on January 14, 2001."),
        dict(
            q="What was The Revolution in WCW?",
            a="A stable Douglas formed on Nitro on July 19, 1999 with Dean Malenko, Perry Saturn and "
              "Chris Benoit, with Douglas as captain.",
            q_ld="What was The Revolution in WCW?",
            a_ld="The Revolution was a WCW stable formed on July 19, 1999, captained by Shane "
                 "Douglas, with Dean Malenko, Perry Saturn and Chris Benoit."),
        dict(
            q="Did Shane Douglas wrestle in TNA?",
            a="Yes. He debuted on June 11, 2003, beat Raven in a hair match on September 17, 2003, "
              "led The New Franchise in 2004, managed The Naturals from 2006, and lost to "
              "Christopher Daniels at Slammiversary 2009 before leaving.",
            q_ld="Did Shane Douglas wrestle in TNA?",
            a_ld="Yes. Shane Douglas debuted in TNA on June 11, 2003 and beat Raven in a hair vs hair "
                 "match on September 17, 2003. He later managed The Naturals and returned briefly "
                 "in 2009."),
        dict(
            q="What was Extreme Rising?",
            a="An ECW-flavored promotion Douglas co-founded as Extreme Reunion in 2012. Its first "
              "show was April 28, 2012. It ran internet pay-per-views that year, reorganized under "
              "Steve O'Neill in 2013, and cancelled all events on April 22, 2014.",
            q_ld="What was Extreme Rising?",
            a_ld="Extreme Rising, first called Extreme Reunion, was a wrestling promotion co-founded "
                 "by Shane Douglas in 2012. It held its first show on April 28, 2012 and cancelled "
                 "all events on April 22, 2014."),
        dict(
            q="What is Shane Douglas doing in 2026?",
            a="He still wrestles occasionally, per PWInsider in May 2026. On June 13, 2026 he was "
              "inducted into the Beaver County Sports Hall of Fame in his home county in "
              "Pennsylvania.",
            q_ld="What is Shane Douglas doing in 2026?",
            a_ld="As of November 2026, Shane Douglas still wrestles occasionally on the independent "
                 "scene. He was inducted into the Beaver County Sports Hall of Fame in Pennsylvania "
                 "on June 13, 2026."),
        dict(
            q="What is Shane Douglas's real name?",
            a="Troy Allan Martin. He was born November 21, 1964 in New Brighton, Pennsylvania.",
            q_ld="What is Shane Douglas's real name?",
            a_ld="Shane Douglas's real name is Troy Allan Martin. He was born on November 21, 1964 in "
                 "New Brighton, Pennsylvania."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Troy Allan Martin"),
        dict(label="Born", value="November 21, 1964",
             sub="New Brighton, Pennsylvania &middot; age 61"),
        dict(label="Billed from", value="Pittsburgh, Pennsylvania", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm &middot; as billed"),
        dict(label="Weight", value="240 lb", sub="109 kg &middot; as billed"),
        dict(label="Trained by", value="Dominic DeNucci", sub="alongside Mick Foley"),
        dict(label="Debut", value="1982", sub="as Troy Orndorff"),
        dict(label="Education", value="Bethany College, 1986", sub="cum laude, history and political science"),
        dict(label="Latest match found", value="June 28, 2025",
             sub="tag win, Tighten The Turnbuckle Wrestling, Johnson City, Tennessee"),
        dict(label="Finisher", value="Pittsburgh Plunge", sub="also the belly-to-belly and the Franchiser"),
        dict(label="Hall of Fame", value="Beaver County, 2026"),
        dict(label="Also known as", value="The Franchise &middot; Dean Douglas &middot; Troy Martin"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1964-11-21",
    bornplace="New Brighton, Pennsylvania, United States",
    nationality="United States",
    height_cm=183,
    weight_kg=109,
    ld=dict(
        alternateName=["The Franchise", "Troy Allan Martin", "Dean Douglas", "Troy Martin",
                       "Troy Orndorff", "Mike Kelly"],
        award=["ECW World Heavyweight Championship (4 reigns)",
               "ECW World Television Championship (2 reigns)",
               "NWA World Heavyweight Championship (1 reign, 1994)",
               "NWA World Tag Team Championship (1 reign, with Ricky Steamboat)",
               "WCW World Tag Team Championship (2 reigns, with Ricky Steamboat and Buff Bagwell)",
               "WWF Intercontinental Championship (1 reign, 1995)",
               "WCW United States Heavyweight Championship (1 reign, 2001)",
               "WCW Hardcore Championship (1 reign, 2000)",
               "UWF Television Championship (1 reign, 1987)",
               "XPW World Heavyweight Championship (1 reign)",
               "Beaver County Sports Hall of Fame (Class of 2026)"],
        knowsAbout=["Professional wrestling", "Extreme Championship Wrestling", "WCW", "WWE",
                    "TNA Wrestling", "Wrestling promotion"],
        description="Shane Douglas, born Troy Allan Martin, is an American professional wrestler "
                    "known as The Franchise. He won the NWA World Heavyweight Championship on "
                    "August 27, 1994 and threw it down to declare the ECW title a world "
                    "championship, held the ECW World Heavyweight Championship four times including "
                    "a record 406-day reign, was briefly WWF Intercontinental Champion as Dean "
                    "Douglas in 1995, and won tag team, Hardcore and United States titles in WCW. "
                    "He later worked for TNA and founded Extreme Rising.",
        sameAs=["https://en.wikipedia.org/wiki/Shane_Douglas",
                "https://www.wwe.com/superstars/shane-douglas"],
    ),
)
