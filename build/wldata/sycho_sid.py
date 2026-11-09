# -*- coding: utf-8 -*-
"""Sycho Sid (Sid Eudy) - dossier data.

Compiled November 9, 2026 from data/sycho-sid.md (every fact there carries a URL).
Sources: Wikipedia (biography, the WWE and WCW World title lists, the USWA title list, and
the event page for every dated PPV row), the Encyclopedia of Arkansas, WWE.com's Hall of
Fame profile, TheHistoryofWWE's 1999 ECW results, WhatCulture (2012 Raw, 2017 last match),
ABC7 and POST Wrestling (death), POST Wrestling, Bleacher Report and F4W (2026 Hall of Fame),
Fightful (Raw tribute), Cultaholic (Arn Anderson's statement), ddtdigest.

He died on August 26, 2024. The death is stated with the cause his family gave (cancer;
stage 4 non-Hodgkin's lymphoma diagnosed in April 2021). Status lines describe legacy only:
the WWE Hall of Fame Legacy induction of April 17, 2026. Nothing later was found.

The October 1993 Blackburn hotel fight with Arn Anderson is stated factually: what each man
used, that both were stabbed, that charges were declined, and that WCW fired Sid. Wikipedia's
per-man wound counts come from one source and are kept in the .md, not printed here.

Deliberate omissions:
  * No walk-out theme band. No source checked names his entrance themes reliably.
  * No social links. He had no verified account, and he has died.
  * No career win-loss total. The old page's "48-38, 55%" and its finish-method
    percentages were invented and are gone. Cagematch is JS-gated.
  * No match before June 1989 in the record. The 1987-88 territory title wins have no
    verified opponent.
  * Signature cards carry no star ratings. No Meltzer grade was verified for any of his
    matches, so every card shows a dash.
  * slot5 is "factions": the Skyscrapers, the Four Horsemen (linked), Masters of the
    Powerbomb, the Million Dollar Corporation and Team Madness.
  * Chris Benoit is named where he was the opponent (fact) and is never linked, per the
    generator's skip list.
"""

# ----------------------------------------------------------------- record rows
ROWS = [
    dict(result="W", date="1989-06-17", promo="WCW", landmark=True,
         event="WCW Pro", opponent="DeWayne Bruce",
         stip="His WCW television debut, as Sid Vicious", title=""),
    dict(result="L", date="1989-11-15", promo="WCW", type="tag",
         event="Clash of the Champions IX, Troy, New York", opponent="The Steiner Brothers",
         stip="The Skyscrapers with Dan Spivey. Lost by DQ when Doom ran in. Sid punctured a lung",
         title=""),
    dict(result="L", date="1990-06-13", promo="WCW",
         event="Clash of the Champions XI", opponent="Lex Luger",
         stip="Over in 26 seconds, a month after he joined the Four Horsemen", title=""),
    dict(result="L", date="1990-10-27", promo="WCW", landmark=True,
         event="Halloween Havoc, UIC Pavilion, Chicago", opponent="Sting",
         stip="He pinned Barry Windham dressed as Sting. The real Sting came out and won, 12:38",
         title="NWA World Heavyweight Championship"),
    dict(result="W", date="1990-11-20", promo="WCW",
         event="Clash of the Champions XIII", opponent="The Nightstalker",
         stip="Start of a short run as a fan favorite", title=""),
    dict(result="W", date="1990-12-16", promo="WCW", type="tag",
         event="Starrcade '90", opponent="Big Cat & Motor City Madman",
         stip="The Skyscrapers reunited with Dan Spivey", title=""),
    dict(result="W", date="1991-02-24", promo="WCW", type="tag", landmark=True,
         event="WrestleWar, Phoenix", opponent="Sting, Brian Pillman & the Steiner Brothers",
         stip="WarGames for the Four Horsemen. El Gigante surrendered for Pillman after repeated powerbombs",
         title=""),
    dict(result="L", date="1991-05-19", promo="WCW",
         event="SuperBrawl I, St. Petersburg", opponent="El Gigante",
         stip="Stretcher match, 2:13. His last WCW match before the WWF", title=""),
    dict(result="W", date="1991-09-21", promo="WWF", landmark=True,
         event="Superstars", opponent="Kato",
         stip="His first televised WWF match, as Sid Justice", title=""),
    dict(result="L", date="1992-01-19", promo="WWF", landmark=True,
         event="Royal Rumble, Albany", opponent="Ric Flair",
         stip="Royal Rumble match. Entered 29th, eliminated six including Hulk Hogan, and was the runner-up",
         title="WWF Championship"),
    dict(result="W", date="1992-02-08", promo="WWF", type="tag",
         event="Saturday Night's Main Event XXX", opponent="The Undertaker & Ric Flair",
         stip="With Hulk Hogan, by DQ. Sid refused a tag and walked out on him", title=""),
    dict(result="L", date="1992-04-05", promo="WWF", landmark=True,
         event="WrestleMania VIII, Hoosier Dome, Indianapolis", opponent="Hulk Hogan",
         stip="The closing match before 62,167. DQ after Harvey Wippleman interfered, 12:28", title=""),
    dict(result="L", date="1993-09-19", promo="WCW", type="tag",
         event="Fall Brawl, Houston", opponent="Sting, Davey Boy Smith, Dustin Rhodes & the Shockmaster",
         stip="WarGames with Vader and Harlem Heat. Kole submitted to the Shockmaster", title=""),
    dict(result="L", date="1993-10-24", promo="WCW",
         event="Halloween Havoc, New Orleans", opponent="Sting",
         stip="Roll-up, 10:41", title=""),
    dict(result="W", date="1994-07-16", promo="IND",
         event="USWA, Memphis", opponent="Jerry Lawler",
         stip="Won by forfeit. A 205-day reign", title="USWA Unified World Heavyweight title"),
    dict(result="L", date="1995-05-14", promo="WWF", landmark=True,
         event="In Your House 1, Syracuse", opponent="Diesel",
         stip="DQ when Tatanka ran in, 11:31. His first WWF title match", title="WWF Championship"),
    dict(result="L", date="1995-06-25", promo="WWF", type="tag",
         event="King of the Ring, Philadelphia", opponent="Diesel & Bam Bam Bigelow",
         stip="With Tatanka, for the Million Dollar Corporation, 17:35", title=""),
    dict(result="L", date="1995-07-23", promo="WWF",
         event="In Your House 2, Nashville", opponent="Diesel",
         stip="Lumberjack match. Diesel pinned him with a big boot", title="WWF Championship"),
    dict(result="W", date="1995-09-24", promo="WWF",
         event="In Your House 3", opponent="Henry Godwinn", stip="Singles", title=""),
    dict(result="W", date="1995-11-13", promo="WWF",
         event="Raw", opponent="Razor Ramon",
         stip="Non-title, over the Intercontinental Champion. The 1-2-3 Kid made the fast count as referee",
         title=""),
    dict(result="W", date="1995-11-19", promo="WWF", type="tag",
         event="Survivor Series, Landover", opponent="Yokozuna, Owen Hart, Razor Ramon & Dean Douglas",
         stip="Wild Card elimination match. His team won, but Ramon pinned him at 16:18 after Michaels's superkick hit Sid",
         title=""),
    dict(result="L", date="1995-12-17", promo="WWF", type="tag",
         event="In Your House 5", opponent="Razor Ramon & Marty Jannetty",
         stip="With the 1-2-3 Kid. He left soon after, citing a neck injury", title=""),
    dict(result="W", date="1996-08-18", promo="WWF",
         event="SummerSlam, Gund Arena, Cleveland", opponent="The British Bulldog",
         stip="Chokeslam and powerbomb, 6:24", title=""),
    dict(result="W", date="1996-10-20", promo="WWF",
         event="In Your House 11: Buried Alive, Indianapolis", opponent="Vader",
         stip="For the Survivor Series title shot, 8:00", title=""),
    dict(result="W", date="1996-11-17", promo="WWF", landmark=True,
         event="Survivor Series, Madison Square Garden", opponent="Shawn Michaels",
         stip="Camera shot, then the powerbomb, 20:02. The crowd cheered the heel",
         title="WWF Championship"),
    dict(result="W", date="1996-12-15", promo="WWF",
         event="In Your House 12: It's Time, West Palm Beach", opponent="Bret Hart",
         stip="Hart collided with Michaels on the apron, 17:04", title="WWF Championship"),
    dict(result="L", date="1997-01-19", promo="WWF", landmark=True,
         event="Royal Rumble, Alamodome, San Antonio", opponent="Shawn Michaels",
         stip="Camera shot and superkick, 13:49, before 60,477. A 63-day reign ends",
         title="WWF Championship"),
    dict(result="W", date="1997-02-17", promo="WWF", landmark=True,
         event="Raw, Nashville", opponent="Bret Hart",
         stip="The night after Hart won the vacant title. Steve Austin's chair shot set up the powerbomb",
         title="WWF Championship"),
    dict(result="W", date="1997-03-17", promo="WWF",
         event="Raw", opponent="Bret Hart",
         stip="Steel cage. The Undertaker and Austin both interfered", title="WWF Championship"),
    dict(result="L", date="1997-03-23", promo="WWF", landmark=True,
         event="WrestleMania 13, Rosemont Horizon", opponent="The Undertaker",
         stip="No disqualification main event. Bret Hart interfered twice, then the Tombstone, 21:20",
         title="WWF Championship"),
    dict(result="L", date="1997-06-08", promo="WWF", type="tag",
         event="King of the Ring", opponent="The Hart Foundation",
         stip="Six-man with the Legion of Doom. Owen Hart pinned him with a roll-up", title=""),
    dict(result="W", date="1999-01-10", promo="ECW", landmark=True,
         event="Guilty as Charged, Kissimmee", opponent="John Kronus",
         stip="His ECW debut. Powerbomb, 1:32", title=""),
    dict(result="NC", date="1999-05-16", promo="ECW",
         event="Hardcore Heaven, Poughkeepsie", opponent="Justin Credible",
         stip="No contest, 2:01. He left ECW that month", title=""),
    dict(result="W", date="1999-09-12", promo="WCW", landmark=True,
         event="Fall Brawl, Winston-Salem", opponent="Chris Benoit",
         stip="11:48. His only United States title", title="WCW United States Heavyweight Championship"),
    dict(result="L", date="1999-10-24", promo="WCW",
         event="Halloween Havoc, MGM Grand, Paradise, Nevada", opponent="Goldberg",
         stip="Referee stoppage, 7:11. He was bleeding and could not answer the count",
         title="WCW United States Heavyweight Championship"),
    dict(result="L", date="1999-11-21", promo="WCW",
         event="Mayhem, Air Canada Centre, Toronto", opponent="Goldberg",
         stip="I Quit match. He passed out in a cobra clutch, 5:30. His streak ended", title=""),
    dict(result="L", date="2000-01-16", promo="WCW",
         event="Souled Out, Cincinnati", opponent="Chris Benoit",
         stip="Submission, 14:53, with Sid's foot under the rope. Benoit left WCW the next day",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="2000-01-24", promo="WCW", landmark=True,
         event="Nitro, Los Angeles", opponent="Kevin Nash",
         stip="For the vacant title. Commissioner Nash stripped him two nights later",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="2000-01-26", promo="WCW", landmark=True,
         event="Thunder, Las Vegas", opponent="Kevin Nash & Ron Harris",
         stip="Triangle cage match. Nash submitted. A 76-day reign by WCW's count",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="2000-02-20", promo="WCW",
         event="SuperBrawl 2000, Cow Palace, Daly City", opponent="Scott Hall & Jeff Jarrett",
         stip="Three-way. Roddy Piper took over as referee, 7:40",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="2000-03-19", promo="WCW",
         event="Uncensored, Miami", opponent="Jeff Jarrett",
         stip="Hulk Hogan stopped the count after Jarrett's guitar shot, 7:37",
         title="WCW World Heavyweight Championship"),
    dict(result="L", date="2000-12-17", promo="WCW",
         event="Starrcade, MCI Center, Washington", opponent="Scott Steiner",
         stip="Passed out in the Steiner Recliner, 10:12", title="WCW World Heavyweight Championship"),
    dict(result="L", date="2001-01-14", promo="WCW", landmark=True,
         event="Sin, Conseco Fieldhouse, Indianapolis",
         opponent="Scott Steiner, Jeff Jarrett & Road Warrior Animal",
         stip="Four Corners. He broke his lower left leg landing a big boot from the second rope",
         title="WCW World Heavyweight Championship"),
    dict(result="L", date="2008-11-07", promo="IND",
         event="Memphis, Lawler's 35th anniversary show", opponent="Jerry Lawler",
         stip="Main event", title=""),
    dict(result="W", date="2009-02-28", promo="IND",
         event="Memphis Wrestling", opponent="Jerry Lawler",
         stip="Rematch, after he won a battle royal that night", title=""),
    dict(result="W", date="2012-06-25", promo="WWE", landmark=True,
         event="Raw, Fort Wayne", opponent="Heath Slater",
         stip="Powerbomb. His first WWE match in 15 years", title=""),
    dict(result="W", date="2017-08-05", promo="IND", landmark=True,
         event="Great North Wrestling 10th Anniversary, Ottawa", opponent="Paul Rosenberg",
         stip="His last match", title=""),
]

DATA = dict(
    slug="sycho-sid",
    name="Sycho Sid",
    realname="Sidney Raymond Eudy",
    epithet="The Master and Ruler of the World",
    hook="Record & Titles",
    art="sycho-sid",

    meta_desc=("Sycho Sid (Sid Eudy, Sid Vicious, Sid Justice): two WWF Championships, two WCW "
               "World titles, the WrestleMania VIII and 13 main events, the 2001 leg break, and "
               "the 2026 WWE Hall of Fame. Full record, titles and career."),
    og_desc=("Sid Eudy: Four Horseman, Sid Justice against Hogan at WrestleMania VIII, two-time WWF "
             "Champion, two-time WCW World Champion, Hall of Fame 2026."),
    tw_desc="Sycho Sid: 2x WWF Champion, 2x WCW World Champion, two WrestleMania main events, Hall of Fame 2026.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1987",
    height_imp="6&#8242;9&#8243;",
    weight_lb="317",
    world_titles="4",
    vitals_tagline="Master and Ruler of the World",
    support_note="Watch &middot; Merch &middot; Games",
    sp_items=[
        dict(ic="HOF", title="Hall of Fame profile", sub="WWE.com · Class of 2026",
             tag="Visit", href="https://www.wwe.com/superstars/sid"),
        dict(ic="SS", title="WWE Shop", sub="Legends merchandise · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="2K", title="WWE 2K", sub="Playable in WWE 2K17 through 2K26", tag="Play",
             href="https://wwe.2k.com/"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Sid Vicious &middot; Sid Justice &middot; Sycho Sid &middot; the powerbomb",
    hero_tag="West Memphis, Arkansas (billed) &middot; <em>WCW &middot; WWF &middot; ECW &middot; USWA &middot; 1987&ndash;2017</em>",
    now_label="1960&ndash;2024",
    now_bold="Died August 26, 2024, at 63",
    now_tail=(" &middot; of cancer, his family said &middot; inducted into the WWE Hall of Fame "
              "Legacy class on April 17, 2026"),
    hstats=[
        dict(value="4",    x=True,  label="World Title Reigns"),
        dict(value="2",    x=True,  label="WWF Championships"),
        dict(value="2",    x=False, label="WrestleMania Main Events"),
        dict(value="2026", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From Lord Humongous in Memphis to the main event of WrestleMania",
    vlabel="Est. 1987 &middot; West Memphis, Arkansas",
    mono="SID",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Sid Eudy</b> wrestled under four names and won a world title under two of them. As "
        "Sycho Sid he beat Shawn Michaels for the WWF Championship at Madison Square Garden in "
        "1996, and he won it again from Bret Hart in February 1997. As Sid Vicious he won the WCW "
        "World Heavyweight Championship twice in January 2000. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">4</span>'
        '<span class="pull-cap">world title reigns: two in the WWF, two in WCW</span></span>'
        "He main-evented WrestleMania VIII against Hulk Hogan and WrestleMania 13 against The "
        "Undertaker. He stood 6&#8242;9&#8243;, finished people with a powerbomb, and called "
        "himself the master and ruler of the world.",

        "The old version of this page had his birth date wrong and invented a 48&ndash;38 career "
        "record that exists nowhere. Here is the corrected version. He was born December 16, "
        "1960, not July 1, 1963. He held the WCW World title twice, not once. He never beat Hulk "
        "Hogan for it at SuperBrawl 1999; he was in ECW that winter. He lost the WWF title at "
        "WrestleMania 13 to The Undertaker, not to Michaels. He joined the Four Horsemen in 1990, "
        "not 1993. And the 2001 injury broke one leg, his left, not both.",

        "Wikipedia gives his birthplace as Moses Lake, Washington. Some sources say West Memphis, "
        "Arkansas, where he was billed from and where he lived. He debuted in 1987 in Continental "
        "Championship Wrestling as Lord Humongous, a hockey-masked monster, and took the name Sid "
        "Vicious in World Class in 1988. WCW signed him in 1989. With Dan Spivey he was half of "
        "the Skyscrapers until a punctured lung at Clash of the Champions IX put him out. In May "
        "1990 he became the Four Horsemen&rsquo;s muscle. At WrestleWar 1991 he powerbombed Brian "
        "Pillman so many times that El Gigante surrendered the WarGames match for him.",

        "The WWF brought him in as Sid Justice in 1991. He was the runner-up in the 1992 Royal "
        "Rumble, walked out on Hogan on Saturday Night&rsquo;s Main Event, and lost to him by "
        "disqualification in the last match of WrestleMania VIII. He quit that April. Back in WCW "
        "in 1993, he was booked to face Vader for the world title at Starrcade. That October, on a "
        "UK tour, he and Arn Anderson fought in a Blackburn hotel. Sid had a broken chair leg and "
        "Anderson a pair of scissors. Both men were stabbed. British prosecutors brought no "
        "charges, WCW fired Sid, and Ric Flair took his Starrcade spot.",

        "He returned to the WWF in 1995 as Shawn Michaels&rsquo; bodyguard, turned on him, and "
        "challenged Diesel twice for the title as Ted DiBiase&rsquo;s &ldquo;crown jewel.&rdquo; "
        "In 1996 he beat Vader for a title shot and took the belt from Michaels at Survivor "
        "Series. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">97</span>'
        '<span class="pull-cap">days as WWF Champion across two reigns, 1996 and 1997</span></span>'
        "After ECW in early 1999, he came back to WCW as the Millennium Man, won the United "
        "States title from Chris Benoit, and won the world title twice. On January 14, 2001, at "
        "Sin, he jumped from the second rope for a big boot and broke his lower left leg on "
        "landing. He wrestled rarely after that: a win over Heath Slater on Raw in 2012, and a "
        "last match in Ottawa on August 5, 2017. He died of cancer on August 26, 2024, at 63. "
        "WWE inducted him into its Hall of Fame as a Legacy member on April 17, 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WCW", "WWF", "ECW", "IND", "WWE"],
        promo_labels={"WCW": "WCW", "WWF": "WWF", "ECW": "ECW", "IND": "USWA &amp; indies",
                      "WWE": "WWE"},
        stats=[
            ("2&times;", "WWF Championship"),
            ("2&times;", "WCW World title"),
            ("1&times;", "WCW US title"),
            ("97",       "Days as WWF Champion"),
            ("1987",     "Debut"),
            ("2017",     "Last match"),
        ],
        lead=("%d documented bouts from 1989 to 2017. This is a highlight set, not a career "
              "count, and no win&ndash;loss total is published because none could be verified. "
              "Every world and United States title change he was part of is here, with his WCW "
              "and WWF pay-per-view matches from event records, his two verified ECW bouts, the "
              "2012 Raw return and his last match. Filter by promotion or match type, sort any "
              "column, and turn spoilers on to reveal results." % len(ROWS)),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The nights the reputation rests on. No Dave Meltzer star rating was verified "
                    "for any of them, so every card shows a dash instead of an invented number."),
    signature=[
        dict(rating="&mdash;", event="Survivor Series 1996", opponent="Shawn Michaels",
             stip="WWF Championship at Madison Square Garden, November 17, 1996"),
        dict(rating="&mdash;", event="WrestleMania VIII", opponent="Hulk Hogan",
             stip="The closing match in the Hoosier Dome, April 5, 1992"),
        dict(rating="&mdash;", event="WrestleMania 13", opponent="The Undertaker",
             stip="No disqualification, WWF Championship, March 23, 1997"),
        dict(rating="&mdash;", event="In Your House 12: It's Time", opponent="Bret Hart",
             stip="His first title defense, December 15, 1996"),
        dict(rating="&mdash;", event="WrestleWar 1991", opponent="Sting, Brian Pillman & the Steiner Brothers",
             stip="WarGames for the Four Horsemen"),
        dict(rating="&mdash;", event="Royal Rumble 1992", opponent="Ric Flair",
             stip="Runner-up for the vacant WWF Championship"),
    ],
    signature_count_word="six",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "WWF Championship"),
            ("97",       "Days as WWF Champion"),
            ("2&times;", "WCW World title"),
            ("2026",     "WWE Hall of Fame"),
        ],
        lead=("World titles in both major American promotions of the 1990s. The counts follow "
              "Wikipedia&rsquo;s title lists. Where WCW and WWE count a reign&rsquo;s days "
              "differently, both figures are given."),
        rows=[
            dict(ic="WWF", name="WWF Championship", count="2",
                 sub="November 17, 1996, Survivor Series, from Shawn Michaels, 63 days, lost to "
                     "Michaels at the Royal Rumble &middot; February 17, 1997, Raw in Nashville, "
                     "from Bret Hart, 34 days, lost to The Undertaker at WrestleMania 13"),
            dict(ic="W", name="WCW World Heavyweight Championship", count="2",
                 sub="January 24, 2000, Nitro, over Kevin Nash for the vacant title, stripped two "
                     "nights later (WCW counts 1 day, WWE 2) &middot; January 26, 2000, Thunder, "
                     "triangle cage over Nash and Ron Harris, 76 days by WCW&rsquo;s count and 75 "
                     "by WWE&rsquo;s, ended when every WCW title was vacated April 10"),
            dict(ic="US", name="WCW United States Heavyweight Championship", count="1",
                 sub="September 12, 1999, Fall Brawl, from Chris Benoit &middot; lost to Goldberg "
                     "at Halloween Havoc, October 24, 1999"),
            dict(ic="USWA", name="USWA Unified World Heavyweight Championship", count="2",
                 sub="July 16, 1994, by forfeit from Jerry Lawler, 205 days &middot; August 30, "
                     "1996, from Lawler, 3 days"),
            dict(ic="SE", name="NWA Southeastern Championships", count="2",
                 sub="Heavyweight (Northern Division), December 25, 1987 &middot; Tag Team, with "
                     "Shane Douglas"),
            dict(ic="AWF", name="AWF Super Heavyweight Championship", count="1",
                 sub="One reign, date not given in the sources checked"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Legacy class of 2026, announced March 24 and inducted April 17, 2026, at "
                     "Dolby Live in Las Vegas, with Bad News Brown"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        h2="Factions",
        lead="He was usually the biggest man in any group he joined, and he was hired to be.",
        cards=[
            dict(era="WCW &middot; 1989&ndash;1990",
                 name="The Skyscrapers",
                 members="Sid Vicious, Dan Spivey, with Teddy Long",
                 desc="Two giants who feuded with the Road Warriors and the Steiner Brothers. Sid "
                      "punctured a lung against the Steiners at Clash of the Champions IX, and Mean "
                      "Mark Callous replaced him. They reunited for one win at Starrcade 1990."),
            dict(era="WCW &middot; 1990&ndash;1991",
                 name="The Four Horsemen",
                 members="Ric Flair, Arn Anderson, Barry Windham, Sid Vicious, with Ole Anderson",
                 desc="Introduced as the group's muscle on May 11, 1990. He won WarGames for them "
                      "at WrestleWar 1991, and left for the WWF when the group split that spring."),
            dict(era="WCW &middot; 1993",
                 name="Masters of the Powerbomb",
                 members="Sid Vicious, Vader",
                 desc="Teamed with Vader against Sting's side. They lost the 1993 Fall Brawl "
                      "WarGames match with Harlem Heat as partners."),
            dict(era="WWF &middot; 1995",
                 name="The Million Dollar Corporation",
                 members="Ted DiBiase, Sycho Sid, Tatanka, King Kong Bundy, Irwin R. Schyster and others",
                 desc="DiBiase called him the crown jewel on April 17, 1995. He got two WWF title "
                      "matches with Diesel out of it and lost both."),
            dict(era="WCW &middot; 1999",
                 name="Team Madness",
                 members="Randy Savage, Sid Vicious, and Savage's valets",
                 desc="Sid returned at the 1999 Great American Bash by powerbombing Kevin Nash in "
                      "Savage's title match and stayed on as Savage's enforcer."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Four names over thirty years, all of them the same idea: the "
             "<b>biggest, angriest man</b> on the card.",
        cards=[
            dict(mono="LH", era="CCW &middot; Southeastern &middot; 1987&ndash;1988",
                 name="Lord Humongous",
                 desc="A hockey-masked monster in Continental Championship Wrestling. He won the "
                      "NWA Southeastern (Northern) title on Christmas Day 1987, then turned fan "
                      "favorite and won tag gold with Shane Douglas."),
            dict(mono="SV", era="WCCW &middot; WCW &middot; 1988&ndash;1993 &middot; 1999&ndash;2001",
                 name="Sid Vicious",
                 desc="The name he took in World Class in 1988 and kept in WCW: Skyscraper, "
                      "Horseman, then the Millennium Man of 1999. His two WCW World title reigns "
                      "came under it."),
            dict(mono="SJ", era="WWF &middot; 1991&ndash;1992",
                 name="Sid Justice",
                 desc="A fan favorite who refereed at SummerSlam 1991 and turned on Hulk Hogan "
                      "early in 1992. Managed by Harvey Wippleman for WrestleMania VIII."),
            dict(mono="SS", era="WWF &middot; 1995&ndash;1997 &middot; WWE 2012",
                 name="Sycho Sid",
                 desc="First spelled Psycho Sid. Michaels's bodyguard, DiBiase's crown jewel, then "
                      "the two-time WWF Champion who ruled the world in his promos. He used the name "
                      "again on Raw in 2012."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Memphis, 1987, to the WWE Hall of Fame stage in Las Vegas, 2026.",
        rows=[
            dict(year="1987", title="Lord Humongous",
                 desc="Debuts in Continental Championship Wrestling. Wins the NWA Southeastern (Northern) title on December 25."),
            dict(year="1989", title="WCW and the Skyscrapers",
                 desc="Debuts on WCW Pro June 17. Punctures a lung at Clash of the Champions IX on November 15."),
            dict(year="1990", title="A Four Horseman",
                 desc="Joins the group May 11. Pins a fake Sting at Halloween Havoc and loses to the real one."),
            dict(year="1991", title="Sid Justice",
                 desc="Wins WarGames in February, leaves WCW in May, and debuts on WWF television July 20."),
            dict(year="1992", title="WrestleMania VIII",
                 desc="Runner-up in the Royal Rumble. Loses to Hulk Hogan by DQ in the closing match April 5. Quits April 26."),
            dict(year="1993", title="Back to WCW, and out",
                 desc="Returns at Slamboree. After the October hotel fight with Arn Anderson in Blackburn, WCW fires him."),
            dict(year="1994", title="USWA champion",
                 desc="Wins the USWA Unified World title by forfeit from Jerry Lawler on July 16."),
            dict(year="1995", title="Psycho Sid",
                 desc="Returns February 20 as Shawn Michaels's bodyguard, turns on him, and challenges Diesel twice."),
            dict(year="1996", title="WWF Champion",
                 desc="Returns in July, beats Vader, and wins the title from Michaels at Survivor Series, November 17."),
            dict(year="1997", title="Second reign, WrestleMania 13",
                 desc="Loses to Michaels January 19, beats Bret Hart February 17, loses to The Undertaker March 23."),
            dict(year="1999", title="ECW, then the Millennium Man",
                 desc="ECW from January to May. Back in WCW June 13. US title from Chris Benoit September 12."),
            dict(year="2000", title="WCW World Champion",
                 desc="Wins the title January 24 and again January 26. Holds it until the April 10 reboot."),
            dict(year="2001", title="The leg",
                 desc="Breaks his lower left leg at Sin on January 14. A rod repairs it. He is gone before WCW closes."),
            dict(year="2007", title="Memphis",
                 desc="Returns to the ring in Memphis Wrestling and feuds with Jerry Lawler into 2009."),
            dict(year="2012", title="One more night on Raw",
                 desc="Beats Heath Slater June 25. Appears at Raw 1000 on July 23."),
            dict(year="2017", title="Last match",
                 desc="Beats Paul Rosenberg at Great North Wrestling's 10th anniversary show in Ottawa, August 5."),
            dict(year="2024", title="Death",
                 desc="Dies August 26 at 63, of cancer, his family said. WWE airs a tribute on Raw that night."),
            dict(year="2026", title="Hall of Fame",
                 desc="Inducted into the WWE Hall of Fame Legacy class April 17 in Las Vegas."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he chased titles from, and one fight that was not a story.",
        cards=[
            dict(name="Hulk Hogan",
                 desc="Sid eliminated him from the 1992 Royal Rumble, walked out on him in February "
                      "and lost to him by DQ at WrestleMania VIII. In 2000 Hogan helped him keep "
                      "the WCW title at Uncensored, and Sid chokeslammed him the next night."),
            dict(name="Shawn Michaels",
                 desc="Bodyguard, then attacker, in 1995. Sid took the WWF title from him at "
                      "Survivor Series 1996 and lost it back at the 1997 Royal Rumble."),
            dict(name="Bret Hart",
                 desc="Sid beat him at In Your House 12 and took the title from him on Raw on "
                      "February 17, 1997. Hart cost him the belt at WrestleMania 13."),
            dict(name="The Undertaker",
                 desc="Beat Sid for the WWF Championship in the WrestleMania 13 main event, and "
                      "kept it in a June 1997 Raw rematch."),
            dict(name="Kevin Nash",
                 desc="As Diesel he beat Sid in two WWF title matches in 1995. As Kevin Nash in WCW "
                      "he lost the vacant world title to Sid, stripped him, and lost to him again "
                      "in a cage, all in January 2000."),
            dict(name="Goldberg",
                 desc="Ended Sid's 1999 run: took the United States title at Halloween Havoc and "
                      "won an I Quit match at Mayhem."),
            dict(name="Sting",
                 desc="The 1990 Halloween Havoc world title match with the fake Sting, two WarGames "
                      "on opposite sides, and a 1993 Halloween Havoc loss."),
            dict(name="Arn Anderson",
                 desc="A Horsemen teammate in 1990. In October 1993 they fought for real in a hotel "
                      "in Blackburn, England, and both were stabbed. The two later reconciled, and "
                      "Anderson called him a giant when he died."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Film, TV &amp; Games",
        lead="A few films, a game-show appearance, and thirty years of video games.",
        rows=[
            dict(when="1990", title="Family Feud", kind="TV",
                 desc="Appeared as himself, credited as Sid Vicious."),
            dict(when="2000", title="Ready to Rumble", kind="Film",
                 desc="The WCW comedy. He plays himself."),
            dict(when="2011", title="River of Darkness", kind="Film",
                 desc="Played Jonah Jacobs, credited as Sycho Sid. He also appeared in Death from Above that year."),
            dict(when="1992&ndash;2026", title="Video games", kind="Game",
                 desc="From WWF Super WrestleMania and WCW Backstage Assault to WWE 2K17 through WWE 2K26."),
            dict(when="2026", title="WWE Hall of Fame video package", kind="TV",
                 desc="Shown at the April 17 ceremony. His family was in the audience and no one spoke for him on stage."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records, each with its source.",
        stats=[
            ("2",  "WrestleMania main events"),
            ("4",  "World title reigns"),
            ("97", "Days as WWF Champion"),
        ],
        rows=[
            dict(name="Main-evented two WrestleManias",
                 sub="Against Hulk Hogan at WrestleMania VIII in 1992 and The Undertaker at WrestleMania 13 in 1997."),
            dict(name="World champion in the WWF and WCW",
                 sub="Two WWF Championship reigns in 1996 and 1997, two WCW World title reigns in 2000."),
            dict(name="Won the WWF title at Madison Square Garden",
                 sub="Survivor Series, November 17, 1996, over Shawn Michaels, with the crowd behind the heel."),
            dict(name="1992 Royal Rumble runner-up",
                 sub="Entered 29th, eliminated six including Hulk Hogan, and was last out before Ric Flair won."),
            dict(name="PWI honors",
                 sub="Comeback of the Year 1996. No. 16 in the 1991 PWI 500."),
        ],
        footnote=("No career win-loss total is published. The territory, house show and independent "
                  "records needed to build one are incomplete, and the old figure on this page was invented."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Sid_Eudy"),
        dict(k="WWE.com", v="Hall of Fame profile", href="https://www.wwe.com/superstars/sid"),
        dict(k="Encyclopedia of Arkansas", v="Sid Eudy entry", href="https://encyclopediaofarkansas.net/?p=5289"),
        dict(k="Wikipedia", v="List of WWE Champions", href="https://en.wikipedia.org/wiki/List_of_WWE_Champions"),
        dict(k="Wikipedia", v="List of WCW World Heavyweight Champions",
             href="https://en.wikipedia.org/wiki/List_of_WCW_World_Heavyweight_Champions"),
        dict(k="POST Wrestling", v="2026 Hall of Fame announcement", href="https://www.postwrestling.com/?p=131949"),
        dict(k="POST Wrestling", v="The family on his passing", href="https://www.postwrestling.com/?p=100933"),
        dict(k="TheHistoryofWWE", v="ECW 1999 results", href="https://www.thehistoryofwwe.com/ecw99.htm"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="What was Sycho Sid&rsquo;s real name?",
            a="Sidney Raymond Eudy, born December 16, 1960. He also wrestled as Lord Humongous, Sid "
              "Vicious and Sid Justice. Wikipedia gives his birthplace as Moses Lake, Washington; "
              "some sources say West Memphis, Arkansas, where he was billed from.",
            q_ld="What was Sycho Sid's real name?",
            a_ld="Sycho Sid's real name was Sidney Raymond Eudy. He was born on December 16, 1960, "
                 "and also wrestled as Lord Humongous, Sid Vicious and Sid Justice."),
        dict(
            q="How many world titles did Sid win?",
            a="Four. He won the WWF Championship twice, from Shawn Michaels at Survivor Series 1996 "
              "and from Bret Hart on Raw on February 17, 1997. He won the WCW World Heavyweight "
              "Championship twice, on January 24 and January 26, 2000, both times over Kevin Nash. "
              "He also held the WCW United States title once.",
            q_ld="How many world titles did Sid Eudy win?",
            a_ld="Sid Eudy won four world championships: the WWF Championship twice, in November "
                 "1996 and February 1997, and the WCW World Heavyweight Championship twice, both in "
                 "January 2000. He also held the WCW United States Heavyweight Championship once, in 1999."),
        dict(
            q="Did Sid main-event WrestleMania?",
            a="Twice. He lost to Hulk Hogan by disqualification in the closing match of WrestleMania "
              "VIII on April 5, 1992. He lost the WWF Championship to The Undertaker in the main event "
              "of WrestleMania 13 on March 23, 1997, after Bret Hart interfered.",
            q_ld="Did Sycho Sid main-event WrestleMania?",
            a_ld="Yes. Sid Justice faced Hulk Hogan in the main event of WrestleMania VIII on April 5, "
                 "1992, and Sycho Sid defended the WWF Championship against The Undertaker in the main "
                 "event of WrestleMania 13 on March 23, 1997."),
        dict(
            q="What happened between Sid and Arn Anderson in 1993?",
            a="On a WCW tour of the UK in October 1993, an argument in a hotel bar in Blackburn, "
              "England, became a fight in Anderson&rsquo;s room. Sid had a broken chair leg and "
              "Anderson a pair of scissors, and both men were stabbed. 2 Cold Scorpio broke it up. "
              "British prosecutors brought no charges. WCW fired Sid, who had been booked to face "
              "Vader at Starrcade. Sources disagree on whether it was October 27 or 28.",
            q_ld="What happened between Sid Vicious and Arn Anderson in 1993?",
            a_ld="In October 1993, during a WCW tour of the United Kingdom, Sid Vicious and Arn "
                 "Anderson fought in a hotel in Blackburn, England. Sid used a broken chair leg and "
                 "Anderson used scissors, and both were stabbed. Prosecutors declined to bring "
                 "charges, and WCW fired Sid. The two men later reconciled."),
        dict(
            q="How did Sid break his leg?",
            a="At WCW Sin on January 14, 2001, in a four-way title match, he jumped from the second "
              "turnbuckle for a big boot on Scott Steiner and landed badly. It was a compound fracture "
              "of his lower left leg, repaired with a rod. One leg, not both. He later sued WCW&rsquo;s "
              "parent company and lost.",
            q_ld="How did Sid Vicious break his leg?",
            a_ld="Sid Vicious suffered a compound fracture of his lower left leg at WCW Sin on January "
                 "14, 2001, when he landed badly after jumping from the second turnbuckle for a big "
                 "boot during a four-way WCW World Heavyweight Championship match."),
        dict(
            q="Did Sid wrestle in ECW?",
            a="Yes, from January to May 1999. He debuted at Guilty as Charged on January 10, pinning "
              "John Kronus with the powerbomb in 1:32. His last ECW pay-per-view bout was a no contest "
              "with Justin Credible at Hardcore Heaven on May 16. He left over ECW&rsquo;s money "
              "problems and returned to WCW in June.",
            q_ld="Did Sid Vicious wrestle in ECW?",
            a_ld="Yes. Sid Vicious wrestled for Extreme Championship Wrestling from January to May "
                 "1999, debuting at Guilty as Charged on January 10, 1999, with a win over John Kronus."),
        dict(
            q="When and how did Sid die?",
            a="He died on August 26, 2024, at 63, at home in Marion, Arkansas. His son Gunnar said he "
              "had fought cancer for several years; the family said he was diagnosed with stage 4 "
              "non-Hodgkin&rsquo;s lymphoma in April 2021. WWE aired a tribute on Raw that night.",
            q_ld="When did Sid Eudy die?",
            a_ld="Sid Eudy died on August 26, 2024, at age 63. His family said he had been diagnosed "
                 "with stage 4 non-Hodgkin's lymphoma in April 2021."),
        dict(
            q="Is Sid in the WWE Hall of Fame?",
            a="Yes. Triple H announced him for the 2026 Legacy class on March 24, 2026, and he was "
              "inducted on April 17 at Dolby Live in Las Vegas during WrestleMania 42 weekend. His "
              "family watched from the audience. His son Gunnar later called the ceremony "
              "disrespectful.",
            q_ld="Is Sycho Sid in the WWE Hall of Fame?",
            a_ld="Yes. Sid Eudy was inducted into the WWE Hall of Fame posthumously as part of the 2026 "
                 "Legacy class on April 17, 2026, in Las Vegas."),
        dict(
            q="What was Sid&rsquo;s last match?",
            a="August 5, 2017, at Great North Wrestling&rsquo;s 10th anniversary show in Ottawa, where "
              "he beat Paul Rosenberg. His last WWE match was a win over Heath Slater on Raw on June "
              "25, 2012.",
            q_ld="What was Sid Eudy's last match?",
            a_ld="Sid Eudy's last match was on August 5, 2017, for Great North Wrestling in Ottawa, a "
                 "win over Paul Rosenberg. His final WWE match was on Raw on June 25, 2012, against "
                 "Heath Slater."),
        dict(
            q="Was Sid in the Four Horsemen?",
            a="Yes, from May 1990 into the spring of 1991, as the group&rsquo;s muscle beside Ric "
              "Flair, Arn Anderson and Barry Windham. He won the WarGames match at WrestleWar 1991 "
              "for them, then left WCW for the WWF.",
            q_ld="Was Sid Vicious in the Four Horsemen?",
            a_ld="Yes. Sid Vicious joined the Four Horsemen in WCW in May 1990 and stayed until the "
                 "group split in the spring of 1991, when he left for the WWF."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Sidney Raymond Eudy"),
        dict(label="Born", value="December 16, 1960",
             sub="Moses Lake, Washington, per Wikipedia; some sources say West Memphis"),
        dict(label="Died", value="August 26, 2024", sub="Marion, Arkansas &middot; age 63"),
        dict(label="Billed from", value="West Memphis, Arkansas"),
        dict(label="Height", value="6&#8242;9&#8243;", sub="206 cm (billed)"),
        dict(label="Weight", value="317 lb", sub="144 kg (billed)"),
        dict(label="Debut", value="1987", sub="Continental Championship Wrestling, as Lord Humongous"),
        dict(label="Last match", value="August 5, 2017", sub="Great North Wrestling, Ottawa"),
        dict(label="Trained by", value="Tojo Yamamoto"),
        dict(label="Finisher", value="Powerbomb", sub="plus the chokeslam"),
        dict(label="Family", value="Wife Sabrina, sons Frank and Gunnar", sub="married December 30, 1983"),
        dict(label="Hall of Fame", value="WWE Class of 2026", sub="Legacy inductee, April 17, 2026"),
        dict(label="Also known as", value="Sid Vicious &middot; Sid Justice &middot; Lord Humongous &middot; the Millennium Man"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1960-12-16",
    bornplace="Moses Lake, Washington",
    nationality="United States",
    height_cm=206,
    weight_kg=144,
    ld=dict(
        alternateName=["Sid Eudy", "Sidney Raymond Eudy", "Sid Vicious", "Sid Justice", "Psycho Sid",
                       "Lord Humongous", "Vicious Warrior", "The Millennium Man"],
        award=["WWF Championship (2 reigns, 1996 and 1997)",
               "WCW World Heavyweight Championship (2 reigns, 2000)",
               "WCW United States Heavyweight Championship (1 reign, 1999)",
               "USWA Unified World Heavyweight Championship (2 reigns)",
               "WWE Hall of Fame (Class of 2026, Legacy inductee)",
               "PWI Comeback of the Year (1996)"],
        knowsAbout=["Professional wrestling", "WCW", "WWF", "The Four Horsemen", "ECW", "USWA"],
        description="Sycho Sid, born Sidney Raymond Eudy (December 16, 1960 - August 26, 2024), was "
                    "an American professional wrestler who also performed as Sid Vicious and Sid "
                    "Justice. He was a two-time WWF Champion, a two-time WCW World Heavyweight "
                    "Champion and a one-time WCW United States Champion, and he main-evented "
                    "WrestleMania VIII and WrestleMania 13. He was a member of the Four Horsemen in "
                    "1990 and 1991. He died of cancer at 63 and was inducted into the WWE Hall of "
                    "Fame as a Legacy member in 2026.",
        sameAs=["https://en.wikipedia.org/wiki/Sid_Eudy", "https://www.wwe.com/superstars/sid"],
    ),
)
