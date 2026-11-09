# -*- coding: utf-8 -*-
"""Mr. Perfect (Curt Hennig) - dossier data.

Built from data/mr-perfect.md (web-verified November 9, 2026). Sources: Wikipedia (Curt Hennig;
the Intercontinental, AWA World Heavyweight, WCW United States and WCW World Tag Team title
lists; the event pages for Survivor Series 1988 and 1992, WrestleMania V, VI, VII, VIII, IX and X,
Royal Rumble 1990, 1993 and 2002, SummerSlam 1990, 1991 and 1993, King of the Ring 1993, Bash at
the Beach 1997 and 1998, Fall Brawl 1997 and 1998, Halloween Havoc 1997, World War 3 1997,
Starrcade 1997, Mayhem 1999, Insurrextion 2002; Larry Hennig; Curtis Axel), WWE.com (the Curt
Hennig profile, the Wade Boggs induction piece, the SummerSlam 1991 feature), Wrestling Inc,
F4W, TJR Wrestling, the Tampa Bay Times, Blog of Doom, PDR Wrestling and The SmackDown Hotel.

The page title is Mr. Perfect, but it covers Curt Hennig's whole career: AWA, WWF, WCW, TNA.

Memorial page. Curt Hennig died February 10, 2003, at 44, in a hotel room in Brandon, Florida.
The cause is given as the medical examiner's office reported it to the Tampa Bay Times (a cocaine
overdose). His father's opinion about other contributing drugs is not published; it is not the
ruling. The status line describes legacy only (WWE Hall of Fame 2007).

Harvest audit: the old page carried a fabricated 521-289 record and a method-breakdown chart
(both gone), said he "managed the Narcissist Lex Luger" in 1993 (he feuded with Luger and lost to
him at WrestleMania IX), and listed a WrestleMania X loss to Bret Hart (he refereed Yokozuna vs
Luger that night). An unverified "Raw 1993-07-27" Michaels match and the "Axe Bomber" move are
dropped.

Deliberate omissions:
  * No career win-loss total. None is published or verifiable.
  * No walk-out theme band. No entrance-theme track title and streaming link could be verified.
  * No social links. None existed in his lifetime.
  * No "Right Now" pulse. He died in 2003; legacy items live in career, media and FAQ.
  * No Wrestling Observer grade is claimed for SummerSlam 1991; none was found. Only the King of
    the Ring 1993 semifinal (4.25) carries one.
  * The Survivor Series 1988 elimination match is in the career timeline, not the record, because
    the opposing team was not verified.

Every signature card carries an explicit url so the resolver cannot pair a Bret Hart card with
the unrelated /matches/bret-hart-vs-austin-wm13/ page.
"""

ROWS = [
    dict(result="W", date="1982-04-27", promo="PNW", type="tag",
         event="Pacific Northwest Wrestling", opponent="Rip Oliver & Matt Borne",
         stip="With his father, Larry Hennig", title="NWA Pacific Northwest Tag Team Championship"),
    dict(result="W", date="1986-01-18", promo="AWA", landmark=True, type="tag",
         event="AWA, Albuquerque", opponent="Jimmy Garvin & Steve Regal",
         stip="With Scott Hall. First AWA title", title="AWA World Tag Team Championship"),
    dict(result="L", date="1986-05-17", promo="AWA", type="tag",
         event="AWA", opponent="Buddy Rose & Doug Somers",
         stip="With Scott Hall", title="AWA World Tag Team Championship"),
    dict(result="W", date="1987-05-02", promo="AWA", landmark=True,
         event="SuperClash II, Daly City", opponent="Nick Bockwinkel",
         stip="Singles. Larry Zbyszko helps; the heel turn. A 373-day reign follows",
         title="AWA World Heavyweight Championship"),
    dict(result="L", date="1988-05-09", promo="AWA", landmark=True,
         event="AWA house show, Memphis", opponent="Jerry Lawler",
         stip="Singles", title="AWA World Heavyweight Championship"),
    dict(result="W", date="1988-10-04", promo="WWF", landmark=True,
         event="Prime Time Wrestling", opponent="Jim Brunzell",
         stip="First match as Mr. Perfect", title=""),
    dict(result="W", date="1989-04-02", promo="WWF",
         event="WrestleMania V, Atlantic City", opponent="The Blue Blazer",
         stip="Singles, Perfectplex, 5:38. The Blazer was Owen Hart", title=""),
    dict(result="W", date="1990-01-15", promo="WWF",
         event="Madison Square Garden", opponent="Hulk Hogan",
         stip="Disqualification. Their first televised singles match", title=""),
    dict(result="L", date="1990-01-21", promo="WWF", landmark=True,
         event="Royal Rumble, Orlando", opponent="Hulk Hogan",
         stip="Royal Rumble match. Draws number 30 and finishes second", title=""),
    dict(result="L", date="1990-03-19", promo="WWF",
         event="Madison Square Garden", opponent="Ultimate Warrior",
         stip="Pinfall, aired on the MSG Network", title=""),
    dict(result="L", date="1990-04-01", promo="WWF",
         event="WrestleMania VI, Toronto", opponent="Brutus Beefcake",
         stip="Singles, 7:48. Billed as his first pinfall loss", title=""),
    dict(result="W", date="1990-04-23", promo="WWF", landmark=True,
         event="Superstars taping, Austin, Texas", opponent="Tito Santana",
         stip="Tournament final for the vacant title. Aired May 19, 1990",
         title="WWF Intercontinental Championship"),
    dict(result="W", date="1990-07-28", promo="WWF",
         event="Saturday Night's Main Event", opponent="Tito Santana",
         stip="Title defense", title="WWF Intercontinental Championship"),
    dict(result="L", date="1990-08-27", promo="WWF", landmark=True,
         event="SummerSlam, Philadelphia", opponent="Texas Tornado",
         stip="Singles, 5:15. The Tornado replaced the injured Brutus Beefcake",
         title="WWF Intercontinental Championship"),
    dict(result="W", date="1990-11-19", promo="WWF", landmark=True,
         event="Superstars taping, Rochester, New York", opponent="Texas Tornado",
         stip="Ted DiBiase helps. Aired December 15, 1990. A 280-day reign follows",
         title="WWF Intercontinental Championship"),
    dict(result="L", date="1991-03-24", promo="WWF",
         event="WrestleMania VII, Los Angeles", opponent="Big Boss Man",
         stip="Loses by disqualification, 10:46, and keeps the title",
         title="WWF Intercontinental Championship"),
    dict(result="L", date="1991-08-26", promo="WWF", landmark=True,
         event="SummerSlam, Madison Square Garden", opponent="Bret Hart",
         stip="Submission, 18:03. Wrestled with a badly injured back",
         title="WWF Intercontinental Championship"),
    dict(result="W", date="1992-11-25", promo="WWF", landmark=True, type="tag",
         event="Survivor Series, Richfield, Ohio", opponent="Ric Flair & Razor Ramon",
         stip="With Randy Savage. Won by disqualification, 16:38. First match since SummerSlam 1991",
         title=""),
    dict(result="L", date="1993-01-24", promo="WWF",
         event="Royal Rumble, Sacramento", opponent="Ted DiBiase, Koko B. Ware & Jerry Lawler",
         stip="Royal Rumble match. Eliminates Ric Flair, Skinner and Lawler", title=""),
    dict(result="W", date="1993-01-25", promo="WWF", landmark=True,
         event="Monday Night Raw", opponent="Ric Flair",
         stip="Loser leaves the WWF. Flair is gone until 2001", title=""),
    dict(result="L", date="1993-04-04", promo="WWF", landmark=True,
         event="WrestleMania IX, Las Vegas", opponent="Lex Luger",
         stip="Singles, 10:56. Pinned with his feet on the ropes", title=""),
    dict(result="W", date="1993-06-13", promo="WWF",
         event="King of the Ring, Fairborn, Ohio", opponent="Mr. Hughes",
         stip="Tournament quarterfinal, by disqualification", title=""),
    dict(result="L", date="1993-06-13", promo="WWF", landmark=True,
         event="King of the Ring, Fairborn, Ohio", opponent="Bret Hart",
         stip="Tournament semifinal, 18:56. 4.25 stars from the Wrestling Observer", title=""),
    dict(result="L", date="1993-08-30", promo="WWF", landmark=True,
         event="SummerSlam, Auburn Hills", opponent="Shawn Michaels",
         stip="Countout, 11:20, after Diesel throws him into the steps",
         title="WWF Intercontinental Championship"),
    dict(result="L", date="1997-07-13", promo="WCW", type="tag",
         event="Bash at the Beach, Daytona Beach", opponent="Randy Savage & Scott Hall",
         stip="With Diamond Dallas Page. First WCW match; he walks out on Page", title=""),
    dict(result="W", date="1997-09-14", promo="WCW", landmark=True, type="tag",
         event="Fall Brawl, Winston-Salem", opponent="The Four Horsemen",
         stip="WarGames. Enters for the Horsemen, then turns and joins the nWo", title=""),
    dict(result="W", date="1997-09-15", promo="WCW", landmark=True,
         event="Nitro, Charlotte", opponent="Steve McMichael",
         stip="Singles. A 104-day reign follows", title="WCW United States Heavyweight Championship"),
    dict(result="W", date="1997-10-26", promo="WCW",
         event="Halloween Havoc, Las Vegas", opponent="Ric Flair",
         stip="Wins by disqualification, 13:57", title="WCW United States Heavyweight Championship"),
    dict(result="W", date="1997-11-23", promo="WCW",
         event="World War 3, Auburn Hills", opponent="Ric Flair",
         stip="No disqualification, 17:57", title="WCW United States Heavyweight Championship"),
    dict(result="L", date="1997-12-28", promo="WCW", landmark=True,
         event="Starrcade, Washington, D.C.", opponent="Diamond Dallas Page",
         stip="Singles, 10:52. Page replaced the injured Flair", title="WCW United States Heavyweight Championship"),
    dict(result="L", date="1998-07-12", promo="WCW", landmark=True,
         event="Bash at the Beach, San Diego", opponent="Goldberg",
         stip="Singles, 3:50. Goldberg kicks out of the Hennig-Plex", title="WCW World Heavyweight Championship"),
    dict(result="L", date="1998-09-13", promo="WCW",
         event="Fall Brawl, Winston-Salem", opponent="Dean Malenko",
         stip="Singles", title=""),
    dict(result="W", date="1999-02-21", promo="WCW", landmark=True, type="tag",
         event="SuperBrawl IX, Oakland", opponent="Chris Benoit & Dean Malenko",
         stip="With Barry Windham. Double-elimination tournament final", title="WCW World Tag Team Championship"),
    dict(result="L", date="1999-03-14", promo="WCW", type="tag",
         event="Uncensored, Louisville", opponent="Chris Benoit & Dean Malenko",
         stip="With Barry Windham. Lumberjack match", title="WCW World Tag Team Championship"),
    dict(result="L", date="1999-06-13", promo="WCW", type="tag",
         event="The Great American Bash", opponent="Konnan & Rey Mysterio Jr.",
         stip="With Bobby Duncum Jr., for the West Texas Rednecks", title=""),
    dict(result="L", date="1999-07-11", promo="WCW", type="tag",
         event="Bash at the Beach", opponent="The No Limit Soldiers",
         stip="West Texas Rednecks elimination tag", title=""),
    dict(result="L", date="1999-11-21", promo="WCW", landmark=True,
         event="Mayhem, Toronto", opponent="Buff Bagwell",
         stip="Retirement match, 7:47. Reinstated a month later", title=""),
    dict(result="W", date="2000-05-20", promo="WCW",
         event="WCW Worldwide", opponent="Chris Harris",
         stip="His last televised WCW match", title=""),
    dict(result="L", date="2002-01-20", promo="WWF", landmark=True,
         event="Royal Rumble, Atlanta", opponent="Triple H",
         stip="Royal Rumble match. Enters at 25, finishes third", title=""),
    dict(result="W", date="2002-05-04", promo="WWF",
         event="Insurrextion, London", opponent="Goldust",
         stip="Dark match, four days before WWE fired him", title=""),
    dict(result="W", date="2002-10-09", promo="TNA", type="tag",
         event="NWA-TNA", opponent="Ron Killings, Jeff Jarrett & Brian Lawler",
         stip="With B.G. James and Syxx. Hennig pins Killings in his TNA debut", title=""),
    dict(result="L", date="2002-11-27", promo="TNA", type="tag",
         event="NWA-TNA", opponent="Disciples of the New Church",
         stip="With B.G. James", title="NWA World Tag Team Championship"),
    dict(result="W", date="2003-01-08", promo="TNA", landmark=True,
         event="NWA-TNA", opponent="David Flair",
         stip="Axehandle on a Pole match. His last match", title=""),
]

DATA = dict(
    slug="mr-perfect",
    name="Mr. Perfect",
    realname="Curtis Michael Hennig",
    epithet="Mr. Perfect",
    hook="Record & Legacy",
    art="mr-perfect",

    meta_desc=("Mr. Perfect, Curt Hennig, 1958-2003: AWA World Heavyweight Champion, two-time "
               "Intercontinental Champion, the SummerSlam 1991 classic with Bret Hart, the Perfect-Plex, "
               "WCW's Four Horsemen and nWo, and the WWE Hall of Fame class of 2007."),
    og_desc=("Curt Hennig's whole career: the AWA title in 1987, the perfect vignettes, two "
             "Intercontinental reigns, SummerSlam 1991 against Bret Hart, Flair's executive "
             "consultant, WCW's Horsemen and nWo, and the 2002 Royal Rumble. He died February 10, "
             "2003. He was 44."),
    tw_desc="Mr. Perfect, 1958-2003: AWA champion, two IC reigns, SummerSlam 1991, WWE Hall of Fame 2007.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1980",
    height_imp="6&#8242;3&#8243;",
    weight_lb="257",
    world_titles="1",
    vitals_tagline="Absolutely Perfect",
    support_note="Hall of Fame &middot; Play &middot; Read",
    sp_items=[
        dict(ic="HOF", title="WWE Hall of Fame", sub="Class of 2007, inducted by Wade Boggs",
             tag="Read", href="https://www.wwe.com/superstars/curthennig"),
        dict(ic="2K", title="WWE 2K26", sub="Playable legend, Ringside Pass Season 1",
             tag="Play", href="https://www.thesmackdownhotel.com/roster/wwe2k26/mr-perfect"),
        dict(ic="WB", title="Wade Boggs on Perfect", sub="WWE.com, WrestleMania 23 week",
             tag="Read", href="https://wwe.com/shows/wrestlemania/23/exclusives/boggsperfect"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="&ldquo;Cool&rdquo; Curt Hennig &middot; Mr. Perfect &middot; The Perfect-Plex",
    hero_tag="Robbinsdale, Minnesota &middot; <em>AWA &middot; WWF &middot; WCW &middot; TNA &middot; 1980&ndash;2003</em>",
    now_label="1958&ndash;2003",
    now_bold="Died February 10, 2003, at 44",
    now_tail=(" &middot; WWE Hall of Fame, class of 2007, inducted by Wade Boggs &middot; "
              "father of Curtis Axel, son of Larry &ldquo;The Axe&rdquo; Hennig"),
    hstats=[
        dict(value="2",    x=True,  label="Intercontinental reigns"),
        dict(value="1",    x=True,  label="AWA World Heavyweight reign"),
        dict(value="373",  x=False, label="Days as AWA champion"),
        dict(value="2007", x=False, label="WWE Hall of Fame"),
    ],
    ghost_link="From the AWA title to the Hall of Fame",
    vlabel="Est. 1980 &middot; Robbinsdale, Minnesota",
    mono="MP",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Mr. Perfect</b> was the WWF name of Curtis Michael Hennig, born March 28, 1958 in "
        "Robbinsdale, Minnesota, the son of the AWA tag team star Larry &ldquo;The Axe&rdquo; Hennig. "
        "Trained by Verne Gagne and his father, he debuted in the AWA on January 30, 1980. On "
        "January 18, 1986 he and Scott Hall won the AWA World Tag Team Championship. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">373</span>'
        '<span class="pull-cap">days as AWA World Heavyweight Champion, May 2, 1987 to May 9, '
        '1988</span></span>'
        "On May 2, 1987, at SuperClash II in Daly City, he beat Nick Bockwinkel for the AWA World "
        "Heavyweight Championship with help from Larry Zbyszko. The title was held up twice and "
        "returned to him both times, and the AWA counts one 373-day reign. Jerry Lawler took it in "
        "Memphis on May 9, 1988.",

        "The WWF introduced him with vignettes on Superstars from October 1, 1988. Each one showed "
        "him doing another sport perfectly. In one he takes batting practice beside the Red Sox "
        "third baseman Wade Boggs, his friend since 1983. He beat the Blue Blazer with the Perfectplex "
        "at WrestleMania V on April 2, 1989. The WWF called the finisher, a bridging fisherman "
        "suplex, nearly impossible to escape. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">#30</span>'
        '<span class="pull-cap">his Royal Rumble draw in 1990, which he called the perfect draw. '
        'He finished second to Hulk Hogan</span></span>'
        "He drew number 30 in the 1990 Royal Rumble and was the last man Hulk Hogan eliminated. "
        "He won the vacant Intercontinental Championship from Tito Santana in a tournament final "
        "taped April 23, 1990, lost it to the Texas Tornado at SummerSlam, and took it back on a "
        "Superstars taping on November 19, 1990.",

        "The second reign lasted 280 days. It ended at SummerSlam on August 26, 1991 in Madison "
        "Square Garden, when Bret Hart made him submit for his first singles title. Hennig wrestled "
        "with a badly injured back, and WWE says the match is often called one of the best in "
        "SummerSlam history. The injury kept him out of the ring for more than a year. He spent it at the "
        "commentary desk and in Ric Flair&rsquo;s corner as an &ldquo;executive consultant&rdquo; "
        "through both of Flair&rsquo;s 1992 WWF title reigns.",

        "He turned on Flair and Bobby Heenan on Prime Time Wrestling on November 16, 1992, teamed "
        "with Randy Savage at Survivor Series, and beat Flair in a loser-leaves-the-WWF match on "
        "Raw on January 25, 1993. Lex Luger pinned him at WrestleMania IX with Perfect&rsquo;s feet "
        "on the ropes, and Shawn Michaels attacked him backstage. He cost Michaels the "
        "Intercontinental title on Raw in May, then lost to him by countout at SummerSlam after "
        "Diesel threw him into the steel steps. His King of the Ring semifinal with Bret Hart that "
        "June drew 4.25 stars from the Wrestling Observer.",

        "Two corrections. The old version of this page said Hennig managed the Narcissist Lex Luger "
        "in 1993. He did not; Luger was his opponent at WrestleMania IX. It also listed a "
        "WrestleMania X loss to Bret Hart. Hennig did not wrestle that night. He was the special "
        "guest referee for Yokozuna against Luger and disqualified Luger for shoving him. The "
        "old page&rsquo;s 521&ndash;289 career record was invented, and it is gone.",

        "In WCW from June 1997, he walked out on Diamond Dallas Page in his first match. Arn "
        "Anderson, forced to retire by a neck injury, offered him &ldquo;my spot&rdquo; in the Four "
        "Horsemen on Nitro on August 25, 1997. Three weeks later, at Fall Brawl on September 14, he "
        "entered WarGames on the Horsemen&rsquo;s side and turned on them for the nWo. The next night "
        "he beat Steve McMichael for the United States title, and he held it until Starrcade. In "
        "1999 he won the WCW tag titles with Barry Windham and formed the West Texas Rednecks, "
        "whose song &ldquo;Rap Is Crap&rdquo; turned a heel act into a crowd favorite.",

        "He came back to the WWF as Mr. Perfect at the Royal Rumble on January 20, 2002, entered at "
        "number 25 and finished third behind Triple H and Kurt Angle. The company fired him on May "
        "8, 2002, after a scuffle with Brock Lesnar on the flight home from a show in London. His "
        "last match was for NWA-TNA on January 8, 2003. Curt Hennig died on February 10, 2003, in a "
        "hotel room in Brandon, Florida. He was 44. The medical examiner&rsquo;s office attributed "
        "his death to a cocaine overdose. Wade Boggs inducted him into the WWE Hall of Fame on "
        "March 31, 2007. In 2013 his son Joe, wrestling as Curtis Axel, won the Intercontinental "
        "title, and they became the first father and son to hold it.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["PNW", "AWA", "WWF", "WCW", "TNA"],
        promo_labels={"PNW": "Pacific NW", "AWA": "AWA", "WWF": "WWF", "WCW": "WCW", "TNA": "NWA-TNA"},
        stats=[
            ("1&times;",  "AWA World Heavyweight"),
            ("2&times;",  "Intercontinental Champion"),
            ("1&times;",  "WCW United States Champion"),
            ("1&times;",  "WCW World Tag Team Champion"),
            ("4.25",      "KOTR 1993, Observer"),
            ("3rd",       "Royal Rumble 2002"),
        ],
        lead=("Forty-three documented bouts, from the 1982 Pacific Northwest tag title with his father "
              "to his last match in January 2003. Every title change he was part of is here, with the "
              "pay-per-view nights that defined him. This is a selected ledger, not a career count. No "
              "verified win&ndash;loss total exists, and none is published. Two Intercontinental rows "
              "are dated to the taping, with the air date noted. Filter by match type, tap any column "
              "header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the reputation rests on. Only the 1993 King of the Ring semifinal "
                    "carries a verified Wrestling Observer grade. Where the rating shows a dash, no "
                    "grade was found, so none is claimed."),
    signature=[
        dict(rating="&mdash;", event="SummerSlam 1991, Madison Square Garden", opponent="Bret Hart",
             stip="Intercontinental title. Bret's first singles title", url="/wrestlers/bret-hart/"),
        dict(rating="4.25", event="King of the Ring 1993, Fairborn", opponent="Bret Hart",
             stip="Tournament semifinal, 18:56", url="/wrestlers/bret-hart/"),
        dict(rating="&mdash;", event="SummerSlam 1993, Auburn Hills", opponent="Shawn Michaels",
             stip="Intercontinental title, countout after Diesel interferes",
             url="/wrestlers/shawn-michaels/"),
        dict(rating="&mdash;", event="Royal Rumble 1990, Orlando", opponent="Hulk Hogan",
             stip="Number 30, the runner-up", url="/wrestlers/hulk-hogan/"),
    ],
    signature_count_word="four",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "AWA World Heavyweight"),
            ("2&times;", "WWF Intercontinental"),
            ("1&times;", "WCW United States"),
            ("1&times;", "WCW World Tag Team"),
        ],
        lead=("A world title in the AWA, two Intercontinental reigns, and gold in WCW in singles and "
              "tag teams. Dates come from the published title histories. Where a reign was won at a "
              "taping, the air date is given too."),
        rows=[
            dict(ic="W", name="AWA World Heavyweight Championship", count="1",
                 sub="May 2, 1987, def. Nick Bockwinkel at SuperClash II, Daly City; held up and "
                     "returned twice; lost to Jerry Lawler in Memphis, May 9, 1988 &middot; 373 days"),
            dict(ic="I", name="WWF Intercontinental Championship", count="2",
                 sub="Tournament final over Tito Santana, taped April 23, 1990 in Austin (aired May 19), "
                     "126 days; lost to the Texas Tornado at SummerSlam, August 27 &middot; Def. the "
                     "Tornado, taped November 19, 1990 in Rochester (aired December 15), 280 days; lost "
                     "to Bret Hart at SummerSlam, August 26, 1991"),
            dict(ic="U", name="WCW United States Heavyweight Championship", count="1",
                 sub="September 15, 1997, def. Steve McMichael on Nitro in Charlotte; lost to Diamond "
                     "Dallas Page at Starrcade, December 28, 1997 &middot; 104 days"),
            dict(ic="T", name="WCW World Tag Team Championship", count="1",
                 sub="With Barry Windham: February 21, 1999, SuperBrawl IX tournament final over Chris "
                     "Benoit and Dean Malenko; lost to them at Uncensored, March 14 &middot; 21 days"),
            dict(ic="A", name="AWA World Tag Team Championship", count="1",
                 sub="With Scott Hall: January 18, 1986 in Albuquerque, def. Jimmy Garvin and Steve "
                     "Regal; lost to Buddy Rose and Doug Somers, May 17, 1986"),
            dict(ic="P", name="NWA Pacific Northwest titles", count="4",
                 sub="Tag team champion three times, the first with his father on April 27, 1982; "
                     "heavyweight champion once, in 1983"),
            dict(ic="C", name="WWC Universal Heavyweight Championship", count="1",
                 sub="Won from Carlos Col&oacute;n in Puerto Rico, 2000&ndash;2001. Date not verified in "
                     "this pass"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Hennig ran with three of the famous groups of his era. Two have their own pages: '
              '<a class="opp-link" href="/factions/four-horsemen/">the Four Horsemen</a> and '
              '<a class="opp-link" href="/factions/nwo/">the nWo</a>.'),
        cards=[
            dict(era="AWA &middot; 1986",
                 name="Curt Hennig and Scott Hall",
                 members="Curt Hennig, Scott Hall",
                 desc=("AWA World Tag Team Champions from January 18 to May 17, 1986. Hall later "
                       "became Razor Ramon, and Hennig faced him across the ring at Survivor Series "
                       "1992.")),
            dict(era="WWF &middot; 1989&ndash;1992",
                 name="The Heenan Family",
                 members="Bobby Heenan, The Genius, Mr. Perfect, Ric Flair",
                 desc=("The Genius managed him into 1990 and Bobby Heenan through both "
                       "Intercontinental reigns. He then stood in Flair's corner as executive "
                       "consultant until he poured a pitcher of water over Heenan on November 16, 1992.")),
            dict(era="WCW &middot; 1997",
                 name="The Four Horsemen",
                 members="Ric Flair, Curt Hennig, Chris Benoit, Steve McMichael",
                 desc=("Arn Anderson gave Hennig his spot on Nitro on August 25, 1997, and he joined on "
                       "September 1. At Fall Brawl on September 14 he betrayed the group in WarGames. "
                       "Flair disbanded it on September 29.")),
            dict(era="WCW &middot; 1997&ndash;1999",
                 name="New World Order",
                 members="Kevin Nash, Scott Hall, Curt Hennig, Rick Rude and others",
                 desc=("Joined at Fall Brawl 1997 and won the US title the next night. Rick Rude, his "
                       "childhood best friend, followed him in. He later moved to the Wolfpac, then "
                       "nWo Hollywood, and was thrown out of the B-Team in January 1999.")),
            dict(era="WCW &middot; 1999",
                 name="Hennig and Windham",
                 members="Curt Hennig, Barry Windham",
                 desc=("Won the vacant WCW World Tag Team Championship at SuperBrawl IX on February 21, "
                       "1999 and lost it 21 days later in a lumberjack match at Uncensored.")),
            dict(era="WCW &middot; 1999",
                 name="The West Texas Rednecks",
                 members="Curt Hennig, Barry Windham, Kendall Windham, Bobby Duncum Jr.",
                 desc=("Southern country singers feuding with Master P's No Limit Soldiers. They were "
                       "meant to be heels, but their song Rap Is Crap made them fan favorites. Road "
                       "Wild on August 14, 1999 was their last pay-per-view.")),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Six looks across four companies, all of them the same man who did everything right.",
        cards=[
            dict(mono="CH", era="AWA &middot; 1980&ndash;1988", name="&ldquo;Cool&rdquo; Curt Hennig",
                 desc=("The second-generation babyface who won the AWA tag titles with Scott Hall, "
                       "then turned heel to take the world title from Nick Bockwinkel in 1987.")),
            dict(mono="MP", era="WWF &middot; 1988&ndash;1991", name="Mr. Perfect",
                 desc=("Introduced by vignettes of him excelling at other sports. Managed by the Genius "
                       "and Bobby Heenan, he challenged Hulk Hogan and held the Intercontinental title "
                       "twice.")),
            dict(mono="EC", era="WWF &middot; 1991&ndash;1992", name="The Executive Consultant",
                 desc=("Hurt and off the active roster, he called matches on Superstars and advised "
                       "Ric Flair through two WWF title reigns.")),
            dict(mono="PF", era="WWF &middot; 1992&ndash;1996", name="Perfect, the fan favorite",
                 desc=("Turned on Heenan in November 1992 and feuded with Flair, Luger and Michaels. He "
                       "turned heel again as referee at WrestleMania X, then returned to commentary in "
                       "1995.")),
            dict(mono="HN", era="WCW &middot; 1997&ndash;1999", name="Curt Hennig, nWo",
                 desc=("Joined the Four Horsemen and sold them out in three weeks. His finisher was "
                       "now the Hennig-Plex.")),
            dict(mono="WT", era="WCW &middot; 1999", name="West Texas Redneck",
                 desc=("Presented as a band of Southern country musicians, singing Rap Is Crap at the No "
                       "Limit Soldiers. The fans cheered it.")),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From the AWA to Madison Square Garden, WCW, TNA and the Hall of Fame.",
        rows=[
            dict(year="1980", title="AWA debut",
                 desc="Debuts January 30, trained by Verne Gagne and his father."),
            dict(year="1982", title="Tag champion with his father",
                 desc="Wins the NWA Pacific Northwest tag titles with Larry Hennig on April 27."),
            dict(year="1986", title="AWA tag champion",
                 desc="Wins the AWA World Tag Team Championship with Scott Hall on January 18 in Albuquerque."),
            dict(year="1987", title="AWA World Heavyweight Champion",
                 desc=("Beats Nick Bockwinkel at SuperClash II on May 2 and turns heel. PWI names him "
                       "Most Improved Wrestler.")),
            dict(year="1988", title="Mr. Perfect",
                 desc=("Loses the AWA title to Jerry Lawler on May 9. The perfect vignettes begin on "
                       "WWF Superstars on October 1. First match as Mr. Perfect on October 4. Survives "
                       "his Survivor Series elimination match on November 24 with Dino Bravo.")),
            dict(year="1989", title="WrestleMania V",
                 desc="Beats the Blue Blazer with the Perfectplex on April 2."),
            dict(year="1990", title="Rumble runner-up, Intercontinental Champion",
                 desc=("Second to Hulk Hogan in the Royal Rumble on January 21. Wins the vacant IC "
                       "title in April, loses it at SummerSlam on August 27, and regains it November 19.")),
            dict(year="1991", title="SummerSlam and the back injury",
                 desc=("Keeps the title at WrestleMania VII. Loses it to Bret Hart at SummerSlam on "
                       "August 26 while wrestling hurt. Moves to commentary and Ric Flair's corner.")),
            dict(year="1992", title="The turn",
                 desc=("In Flair's corner at WrestleMania VIII. Turns on Flair and Heenan on November "
                       "16 and wins with Randy Savage at Survivor Series on November 25.")),
            dict(year="1993", title="Flair, Luger, Michaels",
                 desc=("Sends Flair out of the WWF on Raw on January 25. Loses to Lex Luger at "
                       "WrestleMania IX, reaches the King of the Ring semifinal, and loses to Shawn "
                       "Michaels at SummerSlam.")),
            dict(year="1994", title="WrestleMania X referee",
                 desc=("Disqualifies Lex Luger in his title match with Yokozuna on March 20. Leaves the "
                       "WWF in the spring.")),
            dict(year="1995&ndash;1996", title="Back on commentary",
                 desc=("Returns at Survivor Series 1995 as a commentator. Referees Michaels vs the "
                       "British Bulldog at King of the Ring 1996 and helps Hunter Hearst Helmsley win "
                       "his first Intercontinental title.")),
            dict(year="1997", title="WCW: Horsemen, then nWo",
                 desc=("Debuts on Nitro June 30. Takes Arn Anderson's Horsemen spot, betrays the group at "
                       "Fall Brawl on September 14, and wins the US title the next night. Loses it at "
                       "Starrcade on December 28.")),
            dict(year="1998", title="Challenger to Goldberg",
                 desc="Loses to Goldberg for the WCW World Heavyweight title at Bash at the Beach on July 12."),
            dict(year="1999", title="Tag champion and Redneck",
                 desc=("WCW tag champion with Barry Windham from February 21. Forms the West Texas "
                       "Rednecks in May. Loses a retirement match to Buff Bagwell on November 21 and is "
                       "reinstated a month later.")),
            dict(year="2000", title="Out of WCW",
                 desc=("Last televised WCW match on May 20. Leaves that summer and wins titles in "
                       "Australia and Puerto Rico.")),
            dict(year="2002", title="The Rumble return",
                 desc=("Finishes third in the Royal Rumble on January 20. Fired on May 8. Debuts for "
                       "NWA-TNA on October 9.")),
            dict(year="2003", title="Last match, and February 10",
                 desc=("Beats David Flair in TNA on January 8. Dies February 10 in Brandon, Florida, at "
                       "44.")),
            dict(year="2007", title="WWE Hall of Fame",
                 desc=("Inducted by Wade Boggs on March 31. Enters the Tragos/Thesz Hall of Fame on July "
                       "4.")),
            dict(year="2013", title="Father and son",
                 desc=("Curtis Axel wins the Intercontinental title at Payback in June, dedicating it to "
                       "his father on Father's Day.")),
            dict(year="2015", title="Professional Wrestling Hall of Fame",
                 desc="Inducted by his son Joe."),
            dict(year="2026", title="WWE 2K26",
                 desc="Playable as a legend through the game's first Ringside Pass."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The man who took his title, the man he consulted for, and the men of 1993.",
        cards=[
            dict(name="Bret Hart",
                 desc=("Bret took the Intercontinental title from him at SummerSlam 1991 for his first "
                       "singles title. They met again in the 1993 King of the Ring semifinal, rated "
                       "4.25 stars by the Wrestling Observer.")),
            dict(name="Ric Flair",
                 desc=("Client in 1992, enemy by November. Hennig sent Flair out of the WWF on Raw in "
                       "January 1993, betrayed his Horsemen in 1997, and kept the US title against him "
                       "twice.")),
            dict(name="Lex Luger",
                 desc=("Luger beat him at WrestleMania IX with Perfect's feet on the ropes. A year "
                       "later, as referee at WrestleMania X, Perfect disqualified Luger in his WWF "
                       "title match.")),
            dict(name="Shawn Michaels",
                 desc=("Michaels jumped him after WrestleMania IX. Perfect cost him the IC title on Raw "
                       "in May 1993, and Michaels kept it at SummerSlam with Diesel's help.")),
            dict(name="Hulk Hogan",
                 desc=("The WWF champion he chased in 1989 and 1990. Perfect beat him by "
                       "disqualification at MSG, then finished second to him in the 1990 Rumble.")),
            dict(name="Diamond Dallas Page",
                 desc=("Hennig walked out on Page in his first WCW match in July 1997. Page took the US "
                       "title from him at Starrcade.")),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Memory",
        lead="Vignettes, a song, a DVD and the games. Verified entries only.",
        rows=[
            dict(when="1988", title="The perfect vignettes", kind="TV",
                 desc=("Shown on Superstars from October 1, 1988. Wade Boggs appears in the batting "
                       "practice segment.")),
            dict(when="1999", title="Rap Is Crap", kind="Song",
                 desc="The West Texas Rednecks' song, aimed at the No Limit Soldiers."),
            dict(when="2003", title="Tributes", kind="Tribute",
                 desc=("WWE aired a video tribute on Raw. TNA displayed his singlet and a framed photo. "
                       "Randy Savage's album Be a Man includes a song about him.")),
            dict(when="2008", title="The Life and Times of Mr. Perfect", kind="DVD",
                 desc="WWE home video release, September 9, 2008."),
            dict(when="2013&ndash;2023", title="WWE 2K14 to WWE 2K24", kind="Games",
                 desc="Playable in the WWE 2K series across that decade, in some editions as downloadable content."),
            dict(when="2026", title="WWE 2K26", kind="Game",
                 desc="A legend earned at tier 19 of the free Ringside Pass Season 1 track."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The honors and records the sources support.",
        stats=[
            ("406", "Days as IC champion"),
            ("373", "Days as AWA champion"),
            ("3",   "Halls of fame"),
        ],
        rows=[
            dict(name="AWA World Heavyweight Champion",
                 sub="May 2, 1987 to May 9, 1988. The AWA counts one 373-day reign through two hold-ups."),
            dict(name="Two Intercontinental reigns, 406 days",
                 sub="126 days in 1990 and 280 days from November 1990 to SummerSlam 1991."),
            dict(name="The first father-son Intercontinental Champions",
                 sub="With Curtis Axel, who won the title at Payback in June 2013."),
            dict(name="Royal Rumble runner-up and third place",
                 sub="Second in 1990 from the number 30 spot. Third in 2002 from number 25."),
            dict(name="Champion in the AWA, WWF and WCW",
                 sub="AWA world and tag titles, the WWF Intercontinental title, WCW United States and tag titles."),
            dict(name="WWE Hall of Fame, 2007",
                 sub="Inducted by Wade Boggs on March 31, 2007."),
            dict(name="Two more halls of fame",
                 sub="George Tragos/Lou Thesz (July 4, 2007) and the Professional Wrestling Hall of Fame (2015)."),
            dict(name="PWI Most Improved Wrestler, 1987",
                 sub="The year he won the AWA world title."),
        ],
        footnote=("No career win-loss total is published because none can be verified. The old page's "
                  "521-289 figure was invented."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Curt_Hennig"),
        dict(k="WWE.com", v="Hall of Fame profile", href="https://www.wwe.com/superstars/curthennig"),
        dict(k="WWE.com", v="SummerSlam 1991 feature", href="https://www.wwe.com/classics/five-star-match-bret-perfect"),
        dict(k="WWE.com", v="Wade Boggs, the inductor", href="https://wwe.com/shows/wrestlemania/23/exclusives/boggsperfect"),
        dict(k="Wikipedia", v="SummerSlam 1991", href="https://en.wikipedia.org/wiki/SummerSlam_(1991)"),
        dict(k="Wikipedia", v="Intercontinental title history", href="https://en.wikipedia.org/wiki/List_of_WWE_Intercontinental_Champions"),
        dict(k="Wikipedia", v="AWA World Heavyweight title", href="https://en.wikipedia.org/wiki/AWA_World_Heavyweight_Championship"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How did Mr. Perfect die?",
            a=("Curt Hennig died on <b>February 10, 2003</b>, in a hotel room in Brandon, Florida. He "
               "was 44. The medical examiner&rsquo;s office attributed his death to a cocaine overdose, "
               "the Tampa Bay Times reported in March 2003. His last match had been for NWA-TNA a "
               "month earlier."),
            q_ld="How did Mr. Perfect die?",
            a_ld=("Curt Hennig, Mr. Perfect, died on February 10, 2003, in a hotel room in Brandon, "
                  "Florida, at age 44. The medical examiner's office attributed his death to a cocaine "
                  "overdose, according to the Tampa Bay Times.")),
        dict(
            q="Is Mr. Perfect in the WWE Hall of Fame?",
            a=("Yes. He was inducted posthumously on March 31, 2007 by his friend Wade Boggs, the "
               "baseball Hall of Famer who appeared in his 1988 vignettes. He is also in the Tragos/Thesz "
               "Hall of Fame (2007) and the Professional Wrestling Hall of Fame (2015), where his son Joe "
               "inducted him."),
            q_ld="Is Mr. Perfect in the WWE Hall of Fame?",
            a_ld=("Yes. Curt Hennig was inducted into the WWE Hall of Fame on March 31, 2007, by Wade "
                  "Boggs. He was also inducted into the George Tragos/Lou Thesz Hall of Fame in 2007 and "
                  "the Professional Wrestling Hall of Fame in 2015.")),
        dict(
            q="What is the Perfect-Plex?",
            a=("His finisher: a fisherman suplex held in a bridge for the pin. WWE calls it the "
               "Perfect-Plex, and WWE.com describes it as nearly impossible to escape. In WCW, where he "
               "wrestled under his own name, it was called the Hennig-Plex."),
            q_ld="What is the Perfect-Plex?",
            a_ld=("The Perfect-Plex was Mr. Perfect's finishing move, a bridging fisherman suplex. In WCW "
                  "it was called the Hennig-Plex.")),
        dict(
            q="Was Mr. Perfect ever a world champion?",
            a=("Yes, in the AWA. He beat Nick Bockwinkel for the AWA World Heavyweight Championship at "
               "SuperClash II on May 2, 1987 and held it 373 days, until Jerry Lawler beat him on May 9, "
               "1988. He never held the WWF or WCW world title. He challenged Goldberg for the WCW title "
               "at Bash at the Beach 1998 and lost."),
            q_ld="Was Mr. Perfect ever a world champion?",
            a_ld=("Yes. Curt Hennig won the AWA World Heavyweight Championship from Nick Bockwinkel on May "
                  "2, 1987, and held it for 373 days until Jerry Lawler won it on May 9, 1988. He never "
                  "held the WWF or WCW world titles.")),
        dict(
            q="Who won Bret Hart vs Mr. Perfect at SummerSlam 1991?",
            a=("Bret Hart, by submission, on August 26, 1991 at Madison Square Garden. It was Bret&rsquo;s "
               "first singles title and ended Perfect&rsquo;s 280-day second Intercontinental reign. "
               "Perfect wrestled with a badly injured back and did not wrestle again until Survivor "
               "Series 1992."),
            q_ld="Who won Bret Hart vs Mr. Perfect at SummerSlam 1991?",
            a_ld=("Bret Hart beat Mr. Perfect by submission at SummerSlam on August 26, 1991, at Madison "
                  "Square Garden, to win the WWF Intercontinental Championship, his first singles title.")),
        dict(
            q="Was Mr. Perfect in the Four Horsemen?",
            a=("Briefly, in 1997. Arn Anderson, retiring with a neck injury, offered him &ldquo;my "
               "spot&rdquo; on Nitro on August 25, and he joined on September 1. At Fall Brawl on "
               "September 14 he entered WarGames on the Horsemen&rsquo;s side, then turned on them and "
               "joined the nWo."),
            q_ld="Was Curt Hennig in the Four Horsemen?",
            a_ld=("Yes, briefly. Arn Anderson gave Curt Hennig his spot in the Four Horsemen on WCW Nitro on "
                  "August 25, 1997. Hennig betrayed the group at Fall Brawl on September 14, 1997, and "
                  "joined the nWo.")),
        dict(
            q="Is Curtis Axel Mr. Perfect&rsquo;s son?",
            a=("Yes. Curtis Axel is Joe Hennig, Curt&rsquo;s son; the ring name honors his father and "
               "grandfather Larry &ldquo;The Axe&rdquo; Hennig. He won the Intercontinental title at "
               "Payback in June 2013, making them the first father and son to hold it. Curt&rsquo;s "
               "daughter Amy also wrestles."),
            q_ld="Is Curtis Axel Mr. Perfect's son?",
            a_ld=("Yes. Curtis Axel, born Joseph Curtis Hennig, is Curt Hennig's son and Larry Hennig's "
                  "grandson. He won the WWE Intercontinental Championship in June 2013, making him and his "
                  "father the first father-son pair to hold that title.")),
        dict(
            q="Who was Larry Hennig?",
            a=("Curt&rsquo;s father, Larry &ldquo;The Axe&rdquo; Hennig, a three-time AWA World Tag Team "
               "Champion with Harley Race in 1965&ndash;1967. He helped train Curt and teamed with him "
               "for the Pacific Northwest tag titles in 1982. He died on December 6, 2018, at 82."),
            q_ld="Who was Larry Hennig?",
            a_ld=("Larry 'The Axe' Hennig was Curt Hennig's father and a three-time AWA World Tag Team "
                  "Champion with Harley Race. He co-trained his son and died on December 6, 2018.")),
        dict(
            q="Why did WWE release Mr. Perfect in 2002?",
            a=("He was fired on May 8, 2002, after a scuffle with Brock Lesnar on the charter flight home "
               "from the Insurrextion show in London, the trip later called the Plane Ride from Hell. He "
               "had returned at the Royal Rumble that January and finished third."),
            q_ld="Why did WWE release Mr. Perfect in 2002?",
            a_ld=("WWE fired Curt Hennig on May 8, 2002, after a scuffle with Brock Lesnar on the flight "
                  "home from Insurrextion in London, known as the Plane Ride from Hell.")),
        dict(
            q="Did Mr. Perfect wrestle Bret Hart at WrestleMania X?",
            a=("No. The old version of this page said so. At WrestleMania X on March 20, 1994 he was the "
               "special guest referee for Yokozuna against Lex Luger, and he disqualified Luger for "
               "shoving him. Bret Hart wrestled his brother Owen that night."),
            q_ld="Did Mr. Perfect wrestle at WrestleMania X?",
            a_ld=("No. Mr. Perfect was the special guest referee for Yokozuna versus Lex Luger at "
                  "WrestleMania X on March 20, 1994, and disqualified Luger.")),
        dict(
            q="Was Mr. Perfect undefeated when he started in the WWF?",
            a=("Not quite. WWE says he went unbeaten for about a year, and WrestleMania VI billed his loss "
               "to Brutus Beefcake on April 1, 1990 as his first pinfall loss. But the Ultimate Warrior "
               "had pinned him at Madison Square Garden on March 19, 1990, on MSG Network TV."),
            q_ld="Was Mr. Perfect undefeated in the WWF?",
            a_ld=("WWE describes a roughly year-long unbeaten start, and his WrestleMania VI loss to Brutus "
                  "Beefcake on April 1, 1990 was billed as his first pinfall loss, but the Ultimate "
                  "Warrior had pinned him at Madison Square Garden on March 19, 1990.")),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Curtis Michael Hennig"),
        dict(label="Born", value="March 28, 1958", sub="Robbinsdale, Minnesota"),
        dict(label="Died", value="February 10, 2003",
             sub="Brandon, Florida &middot; age 44"),
        dict(label="Billed from", value="Robbinsdale, Minnesota"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="191 cm, billed"),
        dict(label="Weight", value="257 lb", sub="117 kg, billed"),
        dict(label="Debut", value="January 30, 1980", sub="AWA"),
        dict(label="Trained by", value="Verne Gagne &middot; Larry Hennig"),
        dict(label="Family", value="Son of Larry &ldquo;The Axe&rdquo; Hennig",
             sub="father of Joe Hennig (Curtis Axel) and Amy Hennig &middot; married Leonice Leonard, 1978"),
        dict(label="Ring names", value="Curt Hennig &middot; Mr. Perfect",
             sub="&ldquo;Cool&rdquo; Curt Hennig in the AWA"),
        dict(label="Finisher", value="Perfect-Plex", sub="the Hennig-Plex in WCW"),
        dict(label="Hall of Fame", value="WWE, 2007",
             sub="inducted by Wade Boggs &middot; Tragos/Thesz 2007 &middot; PWHF 2015"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1958-03-28",
    bornplace="Robbinsdale, Minnesota, United States",
    nationality="United States",
    height_cm=191,
    weight_kg=117,
    ld=dict(
        alternateName=["Curt Hennig", "Curtis Michael Hennig", "Cool Curt Hennig"],
        deathDate="2003-02-10",
        deathPlace="Brandon, Florida",
        award=["AWA World Heavyweight Championship (1 reign)",
               "AWA World Tag Team Championship (1 reign, with Scott Hall)",
               "WWF Intercontinental Championship (2 reigns)",
               "WCW United States Heavyweight Championship (1 reign)",
               "WCW World Tag Team Championship (1 reign, with Barry Windham)",
               "PWI Most Improved Wrestler of the Year (1987)",
               "WWE Hall of Fame (2007)",
               "Professional Wrestling Hall of Fame (2015)"],
        knowsAbout=["Professional wrestling", "American Wrestling Association", "WWF",
                    "World Championship Wrestling", "Four Horsemen", "nWo"],
        description=("Curt Hennig, known in the WWF as Mr. Perfect, was an American professional "
                     "wrestler from Robbinsdale, Minnesota, and the son of Larry Hennig. He won the AWA "
                     "World Heavyweight Championship in 1987, the WWF Intercontinental Championship twice, "
                     "the WCW United States Championship and the WCW World Tag Team Championship. His "
                     "SummerSlam 1991 match with Bret Hart is among the best known in the event's history. "
                     "He died on February 10, 2003, and was inducted into the WWE Hall of Fame in 2007."),
        sameAs=["https://en.wikipedia.org/wiki/Curt_Hennig", "https://www.wwe.com/superstars/curthennig"],
    ),
)
