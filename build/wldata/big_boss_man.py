# -*- coding: utf-8 -*-
"""Big Boss Man - dossier data.

Compiled November 30, 2026, from data/big-boss-man.md (every fact there carries a
URL). New page, nothing harvested. Ray Traylor died at his home in Dallas, Georgia,
on September 22, 2004, at 41, of a heart attack (Wikipedia and CBS Sports). The
"now" fields describe legacy only: the 2016 Hall of Fame induction.

Deliberate omissions:
  * No career win-loss total. The table is a highlight set of dated bouts whose
    result an opened source states.
  * No Signature section. No star rating for any Boss Man match was verified.
  * No walk-out band. Wikipedia names "Hard Times" (sung by Jimi Jamison, written
    by Jimmy Hart and others) but no listening link was verified. The theme is
    named in the personas and media.
  * Undated or result-less bouts stay in prose: the 1988 All Japan tour, the 1989
    Main Event II tag, the 1990 Tokyo Dome loss to Jake Roberts (no day), and the
    November 16, 1991 DQ win over The Undertaker (no event named).
  * No named finisher. The opened source names none.
  * No social links. None existed in his lifetime.
"""

ROWS = [
    # ---- Jim Crockett Promotions / UWF
    dict(result="L", date="1986-02-27", promo="NWA",
         event="Bunkhouse Stampede", opponent="Dusty Rhodes",
         stip="Tiebreaker steel cage match, as Big Bubba Rogers", title=""),
    dict(result="W", date="1987-04-19", promo="NWA", landmark=True,
         event="UWF", opponent="One Man Gang",
         stip="Title change, as Big Bubba Rogers", title="UWF Heavyweight Championship"),
    dict(result="L", date="1987-07-11", promo="NWA",
         event="Great American Bash tour", opponent="Steve Williams",
         stip="Title change", title="UWF Heavyweight Championship"),
    dict(result="L", date="1987-07-30", promo="NWA", type="tag",
         event="WarGames", opponent="Road Warriors, Nikita Koloff, Dusty Rhodes & Paul Ellering",
         stip="As War Machine, with the Four Horsemen; submitted to Animal", title=""),
    # ---- WWF, first run
    dict(result="W", date="1988-08-29", promo="WWF",
         event="SummerSlam", opponent="Koko B. Ware",
         stip="Singles, at the first SummerSlam", title=""),
    dict(result="L", date="1988-11-24", promo="WWF", type="tag",
         event="Survivor Series", opponent="The Mega Powers' team",
         stip="5-on-5 elimination, with Akeem, Ted DiBiase, Haku and Red Rooster", title=""),
    dict(result="W", date="1989-04-02", promo="WWF", type="tag", landmark=True,
         event="WrestleMania V", opponent="The Rockers (Shawn Michaels & Marty Jannetty)",
         stip="The Twin Towers, with Akeem", title=""),
    dict(result="L", date="1989-05-27", promo="WWF", landmark=True,
         event="Saturday Night's Main Event XXI", opponent="Hulk Hogan",
         stip="Steel cage; Hogan superplexed him off the top of the cage", title="WWF Championship"),
    dict(result="L", date="1989-08-28", promo="WWF", type="tag",
         event="SummerSlam", opponent="Demolition & Jim Duggan",
         stip="Six-man, with Andre the Giant and Akeem", title=""),
    dict(result="L", date="1989-11-23", promo="WWF", type="tag",
         event="Survivor Series", opponent="Dusty Rhodes, Brutus Beefcake, Red Rooster & Tito Santana",
         stip="4-on-4 elimination, with Bad News Brown, Rick Martel and Honky Tonk Man", title=""),
    dict(result="W", date="1990-04-01", promo="WWF", landmark=True,
         event="WrestleMania VI", opponent="Akeem",
         stip="Under two minutes, weeks after his face turn", title=""),
    dict(result="W", date="1990-11-22", promo="WWF", type="tag",
         event="Survivor Series", opponent="Earthquake, Haku, Dino Bravo & The Barbarian",
         stip="4-on-4 elimination, with Hulk Hogan, Jim Duggan and Tugboat", title=""),
    dict(result="W", date="1991-01-19", promo="WWF",
         event="Royal Rumble", opponent="The Barbarian", stip="Singles", title=""),
    dict(result="W", date="1991-03-24", promo="WWF", landmark=True,
         event="WrestleMania VII", opponent="Mr. Perfect",
         stip="Disqualification; Perfect kept the title", title="Intercontinental Championship"),
    dict(result="W", date="1991-08-26", promo="WWF", landmark=True,
         event="SummerSlam", opponent="The Mountie",
         stip="Jailhouse match, the only one the company held", title=""),
    dict(result="W", date="1991-10-28", promo="WWF",
         event="Madison Square Garden", opponent="The Iron Sheik", stip="Singles", title=""),
    dict(result="W", date="1991-11-27", promo="WWF", type="tag",
         event="Survivor Series", opponent="IRS & the Natural Disasters",
         stip="Elimination, with the Legion of Doom", title=""),
    dict(result="W", date="1992-04-05", promo="WWF", type="tag",
         event="WrestleMania VIII", opponent="The Nasty Boys, The Mountie & Repo Man",
         stip="Eight-man, with Virgil, Sgt. Slaughter and Jim Duggan", title=""),
    dict(result="W", date="1992-11-25", promo="WWF", landmark=True,
         event="Survivor Series", opponent="Nailz",
         stip="Nightstick on a Pole match", title=""),
    dict(result="L", date="1993-01-24", promo="WWF",
         event="Royal Rumble", opponent="Bam Bam Bigelow", stip="Singles", title=""),
    dict(result="W", date="1993-03-14", promo="WWF",
         event="House show, Gatineau, Quebec", opponent="Doink the Clown",
         stip="His last match of the first WWF run", title=""),
    # ---- WCW
    dict(result="W", date="1993-12-18", promo="WCW",
         event="WCW Saturday Night", opponent="Rick Rude",
         stip="Non-title, debut as The Boss", title=""),
    dict(result="L", date="1993-12-27", promo="WCW", landmark=True,
         event="Starrcade", opponent="Rick Rude",
         stip="Title match", title="WCW International World Heavyweight"),
    dict(result="L", date="1994-04-17", promo="WCW",
         event="Spring Stampede", opponent="Vader", stip="Singles", title=""),
    dict(result="L", date="1994-07-17", promo="WCW",
         event="Bash at the Beach", opponent="Vader", stip="As The Guardian Angel", title=""),
    dict(result="L", date="1994-09-18", promo="WCW",
         event="Fall Brawl", opponent="Vader", stip="As The Guardian Angel", title=""),
    dict(result="L", date="1994-10-23", promo="WCW",
         event="Halloween Havoc", opponent="Vader", stip="As The Guardian Angel", title=""),
    dict(result="W", date="1995-03-19", promo="WCW", landmark=True,
         event="Uncensored", opponent="Sting", stip="As Big Bubba Rogers, after his heel turn", title=""),
    dict(result="L", date="1995-05-21", promo="WCW",
         event="Slamboree", opponent="Sting", stip="Rematch", title=""),
    dict(result="L", date="1995-09-04", promo="WCW", landmark=True,
         event="Monday Nitro (first episode)", opponent="Hulk Hogan",
         stip="Title match; Hogan retained", title="WCW World Heavyweight Championship"),
    dict(result="L", date="1996-06-16", promo="WCW",
         event="The Great American Bash", opponent="John Tenta", stip="Singles", title=""),
    dict(result="L", date="1996-07-07", promo="WCW",
         event="Bash at the Beach", opponent="John Tenta", stip="Singles", title=""),
    dict(result="W", date="1997-01-25", promo="WCW",
         event="Souled Out", opponent="Hugh Morrus",
         stip="Mexican death match, nWo era", title=""),
    dict(result="L", date="1998-03-30", promo="WCW",
         event="Monday Nitro", opponent="Goldberg",
         stip="As Ray Traylor; he left WCW the next month", title=""),
    # ---- WWF, second run
    dict(result="W", date="1998-11-30", promo="WWF", landmark=True,
         event="Raw Is War", opponent="Mankind",
         stip="Title change, with The Rock's help", title="WWF Hardcore Championship"),
    dict(result="L", date="1998-12-13", promo="WWF", type="tag",
         event="Rock Bottom", opponent="New Age Outlaws",
         stip="Tag title match, with Ken Shamrock", title="WWF Tag Team Championship"),
    dict(result="W", date="1998-12-14", promo="WWF", type="tag", landmark=True,
         event="Raw Is War", opponent="New Age Outlaws",
         stip="Title change, with Ken Shamrock; a double champion", title="WWF Tag Team Championship"),
    dict(result="L", date="1998-12-15", promo="WWF",
         event="Raw Is War taping, Spokane", opponent="Road Dogg",
         stip="Title change, aired December 21", title="WWF Hardcore Championship"),
    dict(result="W", date="1999-01-24", promo="WWF",
         event="Royal Rumble", opponent="Road Dogg",
         stip="Non-title; later entered the Rumble at No. 22", title=""),
    dict(result="L", date="1999-01-25", promo="WWF", type="tag",
         event="Raw Is War", opponent="Jeff Jarrett & Owen Hart",
         stip="Title change, with Ken Shamrock", title="WWF Tag Team Championship"),
    dict(result="L", date="1999-03-28", promo="WWF", landmark=True,
         event="WrestleMania XV", opponent="The Undertaker",
         stip="Hell in a Cell; his only WrestleMania loss", title=""),
    dict(result="L", date="1999-05-23", promo="WWF", type="tag",
         event="Over the Edge", opponent="The Union",
         stip="Eight-man elimination, for the Corporate Ministry", title=""),
    dict(result="W", date="1999-07-25", promo="WWF",
         event="Fully Loaded", opponent="Al Snow",
         stip="Title change", title="WWF Hardcore Championship"),
    dict(result="L", date="1999-08-22", promo="WWF",
         event="SummerSlam", opponent="Al Snow",
         stip="Falls count anywhere, title change", title="WWF Hardcore Championship"),
    dict(result="W", date="1999-08-24", promo="WWF",
         event="SmackDown!", opponent="Al Snow",
         stip="Title change, third reign", title="WWF Hardcore Championship"),
    dict(result="L", date="1999-09-07", promo="WWF",
         event="SmackDown! taping", opponent="British Bulldog",
         stip="Title change; the Bulldog handed the belt to Al Snow", title="WWF Hardcore Championship"),
    dict(result="L", date="1999-09-26", promo="WWF",
         event="Unforgiven", opponent="Al Snow", stip="Kennel from Hell match", title=""),
    dict(result="W", date="1999-10-12", promo="WWF", type="tag",
         event="SmackDown!", opponent="Al Snow & Big Show",
         stip="Triple threat, fourth reign, 97 days", title="WWF Hardcore Championship"),
    dict(result="W", date="1999-11-15", promo="WWF",
         event="Raw Is War", opponent="The Rock",
         stip="With Prince Albert's help; earns a title shot", title=""),
    dict(result="L", date="1999-12-12", promo="WWF", landmark=True,
         event="Armageddon", opponent="Big Show",
         stip="Title match; later in WWE 2K18's Hall of Fame showcase", title="WWF Championship"),
    dict(result="L", date="2000-01-17", promo="WWF",
         event="Raw Is War", opponent="Test",
         stip="Title change", title="WWF Hardcore Championship"),
    dict(result="L", date="2000-01-23", promo="WWF", type="tag",
         event="Royal Rumble", opponent="The 2000 Rumble field",
         stip="Entered No. 9, eliminated by The Rock", title=""),
    dict(result="L", date="2000-02-27", promo="WWF",
         event="No Way Out", opponent="Taz", stip="Disqualification", title=""),
    dict(result="W", date="2000-04-02", promo="WWF", type="tag",
         event="WrestleMania 2000", opponent="The Godfather & D'Lo Brown",
         stip="Tag, with Bull Buchanan", title=""),
    dict(result="W", date="2000-04-30", promo="WWF", type="tag",
         event="Backlash", opponent="The APA",
         stip="Tag, with Bull Buchanan", title=""),
    dict(result="L", date="2002-05-26", promo="WWE",
         event="Heat", opponent="Tommy Dreamer",
         stip="His last WWE match", title=""),
    # ---- IWA Japan
    dict(result="L", date="2004-03-12", promo="IND", type="tag",
         event="IWA Japan", opponent="Mike Rotunda & Steve Williams",
         stip="Tag, with Keizo Matsuda", title=""),
    dict(result="L", date="2004-08-31", promo="IND", landmark=True,
         event="IWA Japan", opponent="Jim Duggan",
         stip="Tournament final; his last recorded match", title="IWA World Heavyweight (vacant)"),
]

DATA = dict(
    slug="big-boss-man",
    name="Big Boss Man",
    realname="Ray Washington Traylor Jr.",
    epithet="Hard Times",
    hook="Record, Titles & the Nightstick",
    art="big-boss-man",

    meta_desc=("Big Boss Man (Ray Traylor): Cobb County corrections officer turned Twin Tower, "
               "UWF Heavyweight Champion, four-time WWF Hardcore Champion, tag champion with Ken "
               "Shamrock, WrestleMania XV Hell in a Cell, WWE Hall of Fame 2016. Full sourced "
               "record and career."),
    og_desc=("The Big Boss Man: Big Bubba Rogers, the Twin Towers, the Jailhouse match, The "
             "Guardian Angel, the Corporation and four Hardcore titles, all sourced."),
    tw_desc="Big Boss Man: a real Cobb County corrections officer who became a Twin Tower, a Corporation enforcer and a four-time Hardcore Champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1984",
    height_imp="6&#8242;7&#8243;",
    weight_lb="330",
    vitals_tagline="Cobb County, Georgia",
    support_note="Legacy &middot; Hall of Fame &middot; Watch",
    sp_items=[
        dict(ic="HOF", title="Hall of Fame 2016", sub="CBS Sports report", tag="Read",
             href="https://www.cbssports.com/general/news/big-boss-man-to-be-inducted-with-wwe-hall-of-fames-2016-class"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Big_Boss_Man"),
        dict(ic="$", title="Legends merch", sub="WWE Shop", tag="Shop",
             href="https://shop.wwe.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2016 &middot; four-time Hardcore Champion &middot; one half of the Twin Towers",
    hero_tag="Marietta, Georgia &middot; billed from Cobb County, Georgia &middot; <em>Crockett &middot; "
             "UWF &middot; WWF &middot; WCW &middot; All Japan &middot; 1984&ndash;2004 in the ring</em>",
    now_label="LEGACY",
    now_bold="Died September 22, 2004, in Dallas, Georgia, age 41",
    now_tail=(" &middot; WWE Hall of Fame 2016, inducted by Slick; his widow Angela and their "
              "daughters accepted"),
    hstats=[
        dict(value="4",    x=True,  label="WWF Hardcore Titles"),
        dict(value="97",   x=False, label="Day Hardcore Reign"),
        dict(value="5",    x=False, label="WrestleMania Wins"),
        dict(value="2016", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From the Cobb County jail to the Hall of Fame",
    vlabel="Est. 1984 &middot; Marietta, Georgia",
    mono="BBM",

    # ---------------------------------------------------------------- 01 overview
    overview=[
        "<b>Ray Traylor</b> worked as a corrections officer for the Cobb County, Georgia, "
        "Department of Corrections before he wrestled. The WWF turned that job into a character. "
        "From May 1988 the <b>Big Boss Man</b> walked out in a guard's uniform, handcuffed beaten "
        "opponents to the ropes and hit them with a nightstick. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">6&#8242;7&#8243;</span>'
        '<span class="pull-cap">billed height, at 330 pounds, from Cobb County, Georgia</span></span>'
        "Slick managed him, and he and Akeem became the Twin Towers. They beat the Rockers at "
        "WrestleMania V. On May 27, 1989 he lost a steel cage match to Hulk Hogan for the WWF "
        "Championship on Saturday Night's Main Event, when Hogan superplexed him off the top of "
        "the cage.",

        "He started in 1984 as a preliminary wrestler in Jim Crockett Promotions. Dusty Rhodes "
        "took him off TV for three months and brought him back as Big Bubba Rogers, the silent "
        "bodyguard for Jim Cornette. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1987</span>'
        '<span class="pull-cap">UWF Heavyweight Champion, April 19 to July 11, after beating One Man Gang</span></span>'
        "As Rogers he won the UWF Heavyweight Championship from One Man Gang on April 19, 1987, "
        "and lost it to Steve Williams that July. He also worked the second WarGames match as "
        "War Machine, beside the Four Horsemen.",

        "In February 1990 he refused Ted DiBiase's money and turned face. He beat Akeem at "
        "WrestleMania VI in under two minutes and beat Mr. Perfect by disqualification at "
        "WrestleMania VII. At SummerSlam 1991 he beat The Mountie in a Jailhouse match, and the "
        "Mountie spent a night in jail. The company never held another one. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">5&ndash;1</span>'
        '<span class="pull-cap">at WrestleMania, counted from the record below; the loss was Hell in a Cell in 1999</span></span>'
        "In WCW from December 1993 he was The Boss, then The Guardian Angel after the WWF "
        "objected to the name, then Big Bubba Rogers again. He lost to Hogan for the WCW title on "
        "the first Monday Nitro, September 4, 1995, and later joined the Dungeon of Doom and the "
        "nWo.",

        "He came back to the WWF on October 12, 1998, in black SWAT gear, as Vince McMahon's "
        "bodyguard in the Corporation. Within ten weeks he was a double champion: Hardcore "
        "Champion from November 30 and tag champion with Ken Shamrock from December 14. He held "
        "the Hardcore title four times. The last reign lasted 97 days. He lost to The Undertaker "
        "in Hell in a Cell at WrestleMania XV and challenged Big Show for the WWF Championship "
        "at Armageddon 1999. His last WWE match was on Heat on May 26, 2002. He then trained "
        "wrestlers at Ohio Valley Wrestling until his contract ended in 2003.",

        "Ray Traylor died of a heart attack at his home in Dallas, Georgia, on September 22, "
        "2004. He was 41. He left his wife, Angela, and two daughters. WWE inducted him into its "
        "Hall of Fame on April 2, 2016, in Dallas, the night before WrestleMania 32. Slick "
        "inducted him, and his family accepted. Three weeks before his death he had wrestled "
        "his last recorded match, a tournament final loss to Jim Duggan in IWA Japan.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NWA", "WWF", "WCW", "WWE", "IND"],
        promo_labels={"NWA": "Crockett &amp; UWF", "WWF": "WWF", "WCW": "WCW", "WWE": "WWE",
                      "IND": "IWA Japan"},
        stats=[
            ("4&times;", "Hardcore titles"),
            ("1&times;", "WWF Tag title"),
            ("1&times;", "UWF Heavyweight"),
            ("5&ndash;1", "At WrestleMania"),
            ("1991",     "Jailhouse match"),
            ("2004",     "Last match"),
        ],
        lead=("Fifty-eight documented bouts and title changes from 1986 to 2004, a highlight "
              "subset and not a career count. No career win&ndash;loss total is published "
              "because none was verified. Matches without a stated result or day, like the 1990 "
              "Tokyo Dome loss to Jake Roberts, are in the prose instead. Filter by promotion or "
              "match type, tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "World title reigns"),
            ("4&times;", "WWF Hardcore"),
            ("1&times;", "WWF Tag Team"),
            ("2016",     "Hall of Fame"),
        ],
        lead=("He challenged Hogan for the WWF title in 1989, Hogan for the WCW title in 1995 and "
              "Big Show for the WWF title in 1999, and never won a world championship. His belts "
              "came in the UWF and in the Attitude Era."),
        rows=[
            dict(ic="HC", name="WWF Hardcore Championship", count="4",
                 sub="November 30, 1998 from Mankind, lost to Road Dogg December 15 &middot; July 25, 1999 "
                     "from Al Snow at Fully Loaded, lost to Snow at SummerSlam August 22 &middot; August 24, "
                     "1999 from Snow, lost to the British Bulldog in early September &middot; October 12, "
                     "1999 in a triple threat with Snow and Big Show, lost to Test January 17, 2000 "
                     "(<b>97 days</b>)"),
            dict(ic="T", name="WWF Tag Team Championship", count="1",
                 sub="With Ken Shamrock &middot; December 14, 1998, Raw Is War, from the New Age Outlaws "
                     "&middot; lost January 25, 1999 to Jeff Jarrett and Owen Hart"),
            dict(ic="UW", name="UWF Heavyweight Championship", count="1",
                 sub="As Big Bubba Rogers &middot; April 19, 1987 from One Man Gang &middot; lost to Steve "
                     "Williams July 11, 1987"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2016 &middot; April 2, 2016, Dallas &middot; inducted by Slick; accepted by "
                     "his widow and daughters"),
            dict(ic="WO", name="Wrestling Observer Most Improved", count="1",
                 sub="1987"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He was usually somebody's muscle.",
        cards=[
            dict(era="UWF &middot; 1987",
                 name="Devastation Inc.",
                 members="Skandor Akbar's stable; Big Bubba Rogers",
                 desc="His group in the UWF during the run with the UWF Heavyweight title."),
            dict(era="WWF &middot; 1988&ndash;1990",
                 name="The Twin Towers",
                 members="Big Boss Man, Akeem; managed by Slick",
                 desc="Beat the Rockers at WrestleMania V and chased Hulk Hogan and Randy Savage. "
                      "The team ended when Boss Man turned face in February 1990, and he beat Akeem at "
                      "WrestleMania VI."),
            dict(era="WCW &middot; 1996&ndash;1997",
                 name="Dungeon of Doom, then the nWo",
                 members="Big Bubba Rogers",
                 desc="He left the Dungeon for the nWo on December 16, 1996. In February 1997 a "
                      "storyline attack ended the run, and he said Eric Bischoff fired him from the group."),
            dict(era="WWF &middot; 1998&ndash;1999",
                 name="The Corporation",
                 members="Vince McMahon's group, later the Corporate Ministry",
                 desc="He was McMahon's bodyguard and an early member, and won the tag titles with "
                      "Ken Shamrock in December 1998."),
            dict(era="WWF &middot; 2000&ndash;2002",
                 name="Later partners",
                 members="Bull Buchanan &middot; Booker T &middot; Mr. Perfect",
                 desc="He introduced Buchanan as his protege in March 2000 and won at WrestleMania "
                      "2000 and Backlash with him. Short teams with Booker T (2001&ndash;2002) and Mr. "
                      "Perfect (2002) followed."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Ten ring names, one uniform at the center.",
        cards=[
            dict(mono="BR", era="Crockett &middot; UWF &middot; 1985&ndash;1987", name="Big Bubba Rogers",
                 desc="Jim Cornette's silent bodyguard, created by Dusty Rhodes. UWF Heavyweight "
                      "Champion in 1987, and War Machine for one WarGames night."),
            dict(mono="BB", era="All Japan &middot; 1988, 1993", name="Big Bubba",
                 desc="Champion Carnival tour partner of Bruiser Brody in 1988; World Tag League with "
                      "Steve Williams in 1993."),
            dict(mono="BBM", era="WWF &middot; 1988&ndash;1993", name="The Big Boss Man",
                 desc="The corrections officer with the nightstick and the handcuffs. Heel with Slick "
                      "and Akeem, face from February 1990. Theme: Hard Times, sung by Jimi Jamison."),
            dict(mono="GA", era="WCW &middot; 1993&ndash;1994", name="The Boss, The Guardian Angel",
                 desc="The same officer under new names after WWF legal complaints. He lost a run of "
                      "1994 pay-per-view matches to Vader."),
            dict(mono="RT", era="WCW &middot; 1995&ndash;1998", name="Big Bubba Rogers, then Ray Traylor",
                 desc="Heel again in 1995, then Dungeon of Doom, nWo, and a 1997 alliance with the "
                      "Steiner Brothers under his own name."),
            dict(mono="BM", era="WWF/WWE &middot; 1998&ndash;2002", name="The Corporate Boss Man",
                 desc="Black SWAT gear and a mask at first, as McMahon's bodyguard. Four Hardcore "
                      "titles, a tag title and Hell in a Cell."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Corrections officer to Hall of Famer.",
        rows=[
            dict(year="1984", title="Debut",
                 desc="Trained by Ted Allen; starts in Jim Crockett Promotions as a preliminary wrestler."),
            dict(year="1986", title="Big Bubba Rogers",
                 desc="Cornette's bodyguard; loses the Bunkhouse Stampede tiebreaker cage match to Dusty "
                      "Rhodes on February 27."),
            dict(year="1987", title="UWF champion",
                 desc="Wins the UWF Heavyweight title from One Man Gang on April 19, loses it to Steve "
                      "Williams July 11, and works WarGames as War Machine on July 30."),
            dict(year="1988", title="The Big Boss Man",
                 desc="All Japan tour with Bruiser Brody in the spring; WWF debut in May; beats Koko B. "
                      "Ware at the first SummerSlam; forms the Twin Towers."),
            dict(year="1989", title="Hogan in the cage",
                 desc="Beats the Rockers at WrestleMania V; loses the cage match to Hulk Hogan for the "
                      "WWF title on May 27."),
            dict(year="1990", title="Face turn",
                 desc="Refuses DiBiase's money on February 24 and beats Akeem at WrestleMania VI."),
            dict(year="1991", title="The Jailhouse match",
                 desc="Beats Mr. Perfect by DQ at WrestleMania VII and the Mountie in the Jailhouse match "
                      "at SummerSlam."),
            dict(year="1992", title="Nailz",
                 desc="Nailz attacks him on May 30. He wins the Nightstick on a Pole match at Survivor "
                      "Series on November 25."),
            dict(year="1993", title="WWF exit, WCW debut",
                 desc="Last WWF match March 14 in Gatineau; WCW debut as The Boss on December 18; loses "
                      "to Rick Rude at Starrcade."),
            dict(year="1994", title="The Guardian Angel",
                 desc="Renamed after WWF objections; four pay-per-view losses to Vader."),
            dict(year="1995", title="The first Nitro",
                 desc="Beats Sting at Uncensored; challenges Hulk Hogan for the WCW title on the first "
                      "Monday Nitro, September 4."),
            dict(year="1996", title="Dungeon, then nWo",
                 desc="Losses to John Tenta in June and July; joins the nWo December 16."),
            dict(year="1998", title="Back to the WWF",
                 desc="Leaves WCW in April; returns as McMahon's bodyguard October 12; Hardcore champion "
                      "November 30; tag champion with Shamrock December 14."),
            dict(year="1999", title="Hell in a Cell",
                 desc="Loses to The Undertaker at WrestleMania XV; trades the Hardcore title with Al Snow; "
                      "challenges Big Show at Armageddon December 12."),
            dict(year="2000", title="With Bull Buchanan",
                 desc="Loses the Hardcore title to Test January 17; wins at WrestleMania 2000 and Backlash "
                      "with Buchanan."),
            dict(year="2002", title="Last WWE match",
                 desc="Loses to Tommy Dreamer on Heat May 26, then trains wrestlers at OVW. Released when "
                      "his contract ends in 2003."),
            dict(year="2004", title="IWA Japan, and his death",
                 desc="Loses the IWA World Heavyweight tournament final to Jim Duggan on August 31. Dies "
                      "of a heart attack at home in Dallas, Georgia, on September 22, at 41."),
            dict(year="2016", title="Hall of Fame",
                 desc="Inducted posthumously April 2 in Dallas by Slick; his widow and daughters accept."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he chased and the men who chased him.",
        cards=[
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="The Twin Towers feud of 1988&ndash;1989 ended with the May 27, 1989 cage match. "
                      "Six years later Boss Man, as Big Bubba Rogers, challenged him on the first "
                      "Monday Nitro."),
            dict(name="Bobby Heenan", slug="bobby-heenan",
                 desc="Heenan insulted Boss Man's mother in 1990, which started a feud with the whole "
                      "Heenan Family. It peaked with a DQ win over Mr. Perfect at WrestleMania VII."),
            dict(name="The Mountie",
                 desc="The 1991 feud ended at SummerSlam with the only Jailhouse match the company "
                      "ever held."),
            dict(name="Nailz",
                 desc="Handcuffed him to the top rope on May 30, 1992. Boss Man won the Nightstick on a "
                      "Pole match at Survivor Series that November."),
            dict(name="Vader", slug="vader",
                 desc="Beat him at Spring Stampede, Bash at the Beach, Fall Brawl and Halloween Havoc "
                      "in 1994."),
            dict(name="Al Snow", slug="al-snow",
                 desc="They traded the Hardcore title in July and August 1999, and Snow won the Kennel "
                      "from Hell match at Unforgiven."),
            dict(name="The Undertaker", slug="the-undertaker",
                 desc="Hell in a Cell at WrestleMania XV, his only WrestleMania loss."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        lead="Playable from the arcade era to WWE 2K24.",
        rows=[
            dict(when="1988&ndash;", title="Hard Times", kind="Theme",
                 desc="His WWF entrance theme, sung by Jimi Jamison and written by Jimmy Hart, JJ Maguire, "
                      "Mike Stock and Pete Waterman."),
            dict(when="Active", title="WWF video games", kind="Game",
                 desc="WWF Superstars, WrestleMania Challenge, WrestleFest, Rage in the Cage, Attitude, "
                      "WrestleMania 2000, SmackDown!, SmackDown! 2 and No Mercy."),
            dict(when="Posthumous", title="WWE video games", kind="Game",
                 desc="Legends of WrestleMania, WWE '13, and WWE 2K16 through 2K24. WWE 2K18's Hall of "
                      "Fame showcase includes his 1999 Armageddon match."),
            dict(when="Season 7", title="Dark Side of the Ring", kind="TV",
                 desc="The fifth episode of the season covers his life and carries his name."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("4",   "Hardcore title reigns"),
            ("97",  "Day reign, 1999&ndash;2000"),
            ("1",   "Jailhouse match ever held"),
        ],
        rows=[
            dict(name="The only Jailhouse match in company history",
                 sub="SummerSlam, August 26, 1991: beat The Mountie, who spent a night in jail."),
            dict(name="Four WWF Hardcore Championships",
                 sub="November 1998 to January 2000. The fourth reign ran 97 days; Wikipedia calls it "
                     "the longest Hardcore reign."),
            dict(name="Double champion in December 1998",
                 sub="Hardcore Champion and WWF Tag Team Champion with Ken Shamrock at the same time."),
            dict(name="5&ndash;1 at WrestleMania",
                 sub="Wins at V, VI, VII, VIII and 2000. The only loss was Hell in a Cell at XV."),
            dict(name="A title match on the first Monday Nitro",
                 sub="September 4, 1995, against Hulk Hogan for the WCW World Heavyweight Championship."),
            dict(name="Wrestling Observer Most Improved, 1987",
                 sub="The year he won the UWF Heavyweight title as Big Bubba Rogers."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The WrestleMania "
                  "count comes from the six dated WrestleMania rows in the record."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Big_Boss_Man"),
        dict(k="CBS Sports", v="Hall of Fame 2016 announcement, March 7, 2016",
             href="https://www.cbssports.com/general/news/big-boss-man-to-be-inducted-with-wwe-hall-of-fames-2016-class"),
        dict(k="Wikipedia", v="List of WWE Hardcore Champions",
             href="https://en.wikipedia.org/wiki/List_of_WWE_Hardcore_Champions"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/big-boss-man.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Was the Big Boss Man a real prison guard?",
            a="Yes. Before he wrestled, Ray Traylor was a corrections officer with the Cobb County, "
              "Georgia, Department of Corrections. That job inspired the character.",
            q_ld="Was the Big Boss Man a real prison guard?",
            a_ld="Yes. Ray Traylor, who wrestled as the Big Boss Man, worked as a corrections officer "
                 "for the Cobb County, Georgia, Department of Corrections before his wrestling career, "
                 "and the job inspired the character."),
        dict(
            q="How did the Big Boss Man die?",
            a="He died of a heart attack at his home in Dallas, Georgia, on September 22, 2004. He "
              "was 41.",
            q_ld="How did the Big Boss Man die?",
            a_ld="Ray Traylor, the Big Boss Man, died of a heart attack at his home in Dallas, Georgia, "
                 "on September 22, 2004, at the age of 41."),
        dict(
            q="When was the Big Boss Man inducted into the WWE Hall of Fame?",
            a="Class of 2016. He was inducted posthumously on April 2, 2016, in Dallas, the night "
              "before WrestleMania 32. Slick inducted him, and his widow and daughters accepted.",
            q_ld="When was the Big Boss Man inducted into the WWE Hall of Fame?",
            a_ld="The Big Boss Man was inducted into the WWE Hall of Fame posthumously on April 2, "
                 "2016, in Dallas, as part of the Class of 2016. His former manager Slick inducted him."),
        dict(
            q="Who were the Twin Towers?",
            a="The Big Boss Man and Akeem, managed by Slick, in the WWF from 1988. They beat the "
              "Rockers at WrestleMania V. Boss Man turned on the group in 1990 and beat Akeem at "
              "WrestleMania VI.",
            q_ld="Who were the Twin Towers in the WWF?",
            a_ld="The Twin Towers were the Big Boss Man and Akeem, managed by Slick, in the WWF from "
                 "1988. They beat the Rockers at WrestleMania V in 1989."),
        dict(
            q="What names did the Big Boss Man use in WCW?",
            a="The Boss from December 1993, The Guardian Angel after WWF legal complaints, Big Bubba "
              "Rogers from early 1995, and his real name, Ray Traylor, from September 1997.",
            q_ld="What names did the Big Boss Man use in WCW?",
            a_ld="In WCW Ray Traylor wrestled as The Boss, The Guardian Angel, Big Bubba Rogers and "
                 "under his own name, Ray Traylor, between 1993 and 1998."),
        dict(
            q="How many times was the Big Boss Man Hardcore Champion?",
            a="Four. He won it from Mankind on November 30, 1998, twice from Al Snow in the summer of "
              "1999, and in a triple threat on October 12, 1999. That last reign lasted 97 days, until "
              "Test beat him.",
            q_ld="How many times did the Big Boss Man win the WWF Hardcore Championship?",
            a_ld="The Big Boss Man won the WWF Hardcore Championship four times between November 1998 "
                 "and October 1999. His last reign lasted 97 days, ending on January 17, 2000."),
        dict(
            q="What was the Jailhouse match?",
            a="Boss Man's SummerSlam 1991 match with The Mountie, on August 26. The loser had to spend "
              "a night in jail. Boss Man won, and it is the only Jailhouse match the company held.",
            q_ld="What was the Jailhouse match at SummerSlam 1991?",
            a_ld="At SummerSlam on August 26, 1991, the Big Boss Man beat The Mountie in a Jailhouse "
                 "match, which required the loser to spend a night in jail. It is the only match of its "
                 "kind the company has held."),
        dict(
            q="Who did the Big Boss Man win the tag titles with?",
            a="Ken Shamrock. They beat the New Age Outlaws on Raw Is War on December 14, 1998, and lost "
              "to Jeff Jarrett and Owen Hart on January 25, 1999.",
            q_ld="Who did the Big Boss Man win the WWF Tag Team Championship with?",
            a_ld="The Big Boss Man won the WWF Tag Team Championship with Ken Shamrock on December 14, "
                 "1998, and they lost it to Jeff Jarrett and Owen Hart on January 25, 1999."),
        dict(
            q="Did the Big Boss Man ever lose at WrestleMania?",
            a="Once. The Undertaker beat him in Hell in a Cell at WrestleMania XV on March 28, 1999. He "
              "won his matches at WrestleMania V, VI, VII, VIII and 2000.",
            q_ld="Did the Big Boss Man ever lose at WrestleMania?",
            a_ld="The Big Boss Man's only WrestleMania loss was to The Undertaker in a Hell in a Cell "
                 "match at WrestleMania XV on March 28, 1999."),
        dict(
            q="What was the Big Boss Man's entrance theme?",
            a="Hard Times, sung by Jimi Jamison of Survivor and written by Jimmy Hart, JJ Maguire, Mike "
              "Stock and Pete Waterman.",
            q_ld="What was the Big Boss Man's entrance theme?",
            a_ld="The Big Boss Man's WWF entrance theme was Hard Times, sung by Jimi Jamison and written "
                 "by Jimmy Hart, JJ Maguire, Mike Stock and Pete Waterman."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Ray Washington Traylor Jr."),
        dict(label="Born", value="May 2, 1963", sub="Marietta, Georgia"),
        dict(label="Died", value="September 22, 2004", sub="Dallas, Georgia &middot; age 41"),
        dict(label="Billed from", value="Cobb County, Georgia"),
        dict(label="Height", value="6&#8242;7&#8243;", sub="201 cm &middot; as billed"),
        dict(label="Weight", value="330 lb", sub="150 kg &middot; as billed"),
        dict(label="Trained by", value="Ted Allen"),
        dict(label="Debut", value="1984", sub="Jim Crockett Promotions"),
        dict(label="Last match", value="August 31, 2004",
             sub="L to Jim Duggan, IWA Japan tournament final"),
        dict(label="Manager", value="Slick", sub="WWF, 1988&ndash;1990"),
        dict(label="Hall of Fame", value="Class of 2016", sub="inducted by Slick"),
        dict(label="Also known as", value="Big Bubba Rogers &middot; The Guardian Angel &middot; The Boss"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1963-05-02",
    bornplace="Marietta, Georgia, United States",
    nationality="United States",
    height_cm=201,
    weight_kg=150,
    ld=dict(
        alternateName=["Ray Traylor", "Big Bubba Rogers", "The Guardian Angel", "The Boss",
                       "Boss Man", "Big Bossman", "War Machine"],
        award=["WWF Hardcore Championship (4 reigns, 1998-2000)",
               "WWF Tag Team Championship (1 reign, with Ken Shamrock, 1998-1999)",
               "UWF Heavyweight Championship (1 reign, 1987)",
               "WWE Hall of Fame (Class of 2016)",
               "Wrestling Observer Newsletter Most Improved (1987)"],
        knowsAbout=["Professional wrestling", "WWE", "WCW", "Jim Crockett Promotions"],
        description="Big Boss Man (Ray Traylor) was an American professional wrestler and former "
                    "Cobb County, Georgia, corrections officer. As Big Bubba Rogers he won the UWF "
                    "Heavyweight Championship in 1987. In the WWF he formed the Twin Towers with Akeem, "
                    "won the only Jailhouse match in company history, won the WWF Hardcore "
                    "Championship four times and the WWF Tag Team Championship with Ken Shamrock. He "
                    "also wrestled in WCW from 1993 to 1998. He died of a heart attack on September 22, "
                    "2004, and was inducted into the WWE Hall of Fame in 2016.",
        deathDate="2004-09-22",
        sameAs=["https://en.wikipedia.org/wiki/Big_Boss_Man"],
    ),
)
