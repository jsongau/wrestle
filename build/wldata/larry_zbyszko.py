# -*- coding: utf-8 -*-
"""Larry Zbyszko - dossier data.

Compiled November 30, 2026, FROM data/larry-zbyszko.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

Status was searched, not recalled: Zbyszko is living (Wikipedia, age 74) and
has been retired from the ring since April 25, 2015. A search on November 30,
2026 found no death or hospitalization report and no 2026 activity. His latest
credit found is the 2025 film The Unbreakable Bunch (single source).

Sections and deliberate omissions:
  * No Signature section: no star rating for a Zbyszko match was confirmed in
    an opened source. (WrestleWar 1992 WarGames is five stars per the Eaton and
    Anderson dossiers; it is in the record and feats instead.)
  * No walk-out band: no entrance theme verified.
  * No finisher line: WWE.com names only a signature shoulder breaker.
  * No x_url / ig_url: not verified.
  * Starrcade 1997: the event page fetch was blocked. Wikipedia and WWE.com say
    he beat Eric Bischoff with Bret Hart refereeing; the method and time are not
    printed.
  * Not rows (missing opponent, result or year): the November 21, 1978 WWWF Tag
    win, SuperClash IV (April 8, 1990), Bound for Glory 2006 (date conflict
    between site dossiers), the ROH win over Scotty 2 Hotty (year unclear).
  * Wikipedia's "citation needed" stabbing and iron-pole stories stay out.
  * The Dangerous Alliance faction page is being built in parallel; this page
    names the group in plain text and links Arn Anderson and Paul Heyman.
"""

ROWS = [
    # ---- WWWF / WWF
    dict(result="L", date="1979-03-06", promo="WWF", type="tag",
         event="WWF, Allentown, PA", opponent="The Valiant Brothers",
         stip="With Tony Garea; tag reign ends", title="WWWF World Tag Team Championship"),
    dict(result="L", date="1980-08-09", promo="WWF", landmark=True,
         event="Showdown at Shea, Shea Stadium", opponent="Bruno Sammartino",
         stip="Steel cage, 13:59, against his trainer", title=""),
    # ---- Georgia
    dict(result="W", date="1983-05-06", promo="GCW", landmark=True,
         event="Georgia Championship Wrestling, Atlanta", opponent="Mr. Wrestling II",
         stip="Tournament final for the title he had been stripped of", title="NWA National Heavyweight Championship"),
    dict(result="L", date="1983-09-25", promo="GCW",
         event="Georgia Championship Wrestling, Atlanta", opponent="Brett Wayne",
         stip="Title change", title="NWA National Heavyweight Championship"),
    # ---- AWA, first run
    dict(result="L", date="1985-06-21", promo="AWA",
         event="AWA, Chicago", opponent="Sgt. Slaughter",
         stip="Title change", title="AWA America's Championship"),
    dict(result="L", date="1986-04-20", promo="AWA",
         event="WrestleRock '86", opponent="Scott LeDoux",
         stip="Boxing match", title=""),
    dict(result="L", date="1986-04-28", promo="AWA",
         event="Rage in a Cage", opponent="Nick Bockwinkel",
         stip="Texas death match", title=""),
    dict(result="D", date="1986-06-28", promo="AWA",
         event="Battle by the Bay", opponent="Scott LeDoux",
         stip="Double countout", title=""),
    # ---- Crockett
    dict(result="W", date="1988-01-24", promo="NWA",
         event="Bunkhouse Stampede 1988", opponent="Barry Windham",
         stip="Title change", title="NWA Western States Heritage Championship"),
    # ---- AWA World champion
    dict(result="W", date="1989-02-07", promo="AWA", type="tag", landmark=True,
         event="AWA, St. Paul, MN", opponent="18-man battle royal",
         stip="Last eliminated Tom Zenk with a fallaway slam over the top rope", title="AWA World Heavyweight Championship"),
    dict(result="L", date="1990-02-10", promo="AWA",
         event="Tokyo Dome", opponent="Masa Saito",
         stip="First reign ends after about a year", title="AWA World Heavyweight Championship"),
    dict(result="W", date="1990-05-05", promo="AWA",
         event="Twin Wars '90", opponent="Nikita Koloff",
         stip="Title defense in his second reign", title="AWA World Heavyweight Championship"),
    # ---- WCW
    dict(result="W", date="1991-02-24", promo="WCW", type="tag",
         event="WrestleWar 1991, Phoenix", opponent="Sting, Brian Pillman & the Steiner Brothers",
         stip="WarGames, with Ric Flair, Barry Windham and Sid Vicious", title=""),
    dict(result="W", date="1991-09-05", promo="WCW", type="tag", landmark=True,
         event="Clash of the Champions XVI, Augusta, GA", opponent="Rick Steiner & Bill Kazmaier",
         stip="The Enforcers, with Arn Anderson; final for the vacant title", title="WCW World Tag Team Championship"),
    dict(result="L", date="1991-11-19", promo="WCW", type="tag",
         event="Clash of the Champions XVII, Savannah, GA", opponent="Ricky Steamboat & Dustin Rhodes",
         stip="With Arn Anderson; title change", title="WCW World Tag Team Championship"),
    dict(result="L", date="1992-05-17", promo="WCW", type="tag", landmark=True,
         event="WrestleWar 1992, Jacksonville", opponent="Sting's Squadron",
         stip="Double-ring WarGames for the Dangerous Alliance; he hit Bobby Eaton by mistake", title=""),
    dict(result="W", date="1994-05-02", promo="WCW", landmark=True,
         event="WCW, Atlanta", opponent="Lord Steven Regal",
         stip="Out of the broadcast booth to win a singles title", title="WCW World Television Championship"),
    dict(result="L", date="1994-06-23", promo="WCW",
         event="WCW, Charleston, SC", opponent="Lord Steven Regal",
         stip="Regal regains it", title="WCW World Television Championship"),
    dict(result="W", date="1997-12-28", promo="WCW", landmark=True,
         event="Starrcade 1997, Washington, D.C.", opponent="Eric Bischoff",
         stip="Control of Nitro; Bret Hart was the special referee", title=""),
    dict(result="W", date="1998-01-24", promo="WCW",
         event="Souled Out 1998", opponent="Scott Hall",
         stip="By disqualification; Dusty Rhodes turned on him", title=""),
    dict(result="L", date="1999-12-06", promo="WCW",
         event="WCW Monday Nitro", opponent="Curt Hennig",
         stip="Retirement match; lost by disqualification", title=""),
    # ---- independents and TNA
    dict(result="W", date="2002-03-02", promo="IND",
         event="USA Championship Wrestling", opponent="Chris Harris",
         stip="Title change", title="USA North American Heavyweight Championship"),
    dict(result="L", date="2002-03-30", promo="IND",
         event="USA Championship Wrestling", opponent="Chris Harris",
         stip="Harris regains it", title="USA North American Heavyweight Championship"),
    dict(result="L", date="2003-01-29", promo="TNA",
         event="TNA weekly pay-per-view", opponent="AJ Styles",
         stip="10-minute stipulation match", title=""),
    dict(result="L", date="2003-08-06", promo="TNA",
         event="TNA weekly pay-per-view", opponent="Kid Kash",
         stip="Singles", title=""),
    dict(result="W", date="2005-01-29", promo="IND", type="tag",
         event="WrestleReunion I", opponent="Barry Windham & Mike Rotunda",
         stip="With Ron Bass, over the U.S. Express", title=""),
    dict(result="L", date="2005-08-27", promo="IND",
         event="WrestleReunion", opponent="Diamond Dallas Page",
         stip="Diamond Cutter; Bruno Sammartino attacked him afterward", title=""),
    dict(result="L", date="2006-07-16", promo="TNA", landmark=True,
         event="Victory Road 2006", opponent="Raven",
         stip="Hair vs hair", title=""),
    dict(result="L", date="2008-04-18", promo="IND",
         event="AWA Superstars of Wrestling, Fayetteville, WV", opponent="Brian Logan",
         stip="Title change", title="AWA Superstars World Heavyweight Championship"),
    dict(result="W", date="2010-11-20", promo="IND",
         event="All Out Mayhem, South Portland, ME", opponent="Palmer Canon",
         stip="Title change", title="AOM Heavyweight Championship"),
    dict(result="W", date="2012-03-17", promo="IND",
         event="All Out Mayhem, Caribou, ME", opponent="Ryan Michaels",
         stip="Title defense", title="AOM Heavyweight Championship"),
    dict(result="L", date="2015-04-25", promo="IND", type="tag", landmark=True,
         event="Pro Wrestling Syndicate, Rahway, NJ", opponent="Beefcake Charlie & Damian Gibbs",
         stip="Final match, with CPA", title=""),
]

DATA = dict(
    slug="larry-zbyszko",
    name="Larry Zbyszko",
    realname="Lawrence Whistler",
    epithet="The Living Legend",
    hook="Bruno's student, Bruno's rival, last AWA World champion",
    art="larry-zbyszko",

    meta_desc=("Larry Zbyszko: trained by Bruno Sammartino, turned on him in 1980 and met him in a "
               "cage at Shea Stadium. Two AWA World title reigns, the Enforcers with Arn Anderson, "
               "the Dangerous Alliance, WCW commentary and the 2015 WWE Hall of Fame. Every reign "
               "dated and sourced."),
    og_desc=("He hit his own trainer with a chair, then met him in a cage at Shea Stadium. Larry "
             "Zbyszko's career, reign by reign, sourced."),
    tw_desc="Larry Zbyszko: Bruno's student, Bruno's rival, the last AWA World champion and a WWE Hall of Famer.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1972",
    height_imp="5&#8242;9&#8243;",
    weight_lb="233",
    world_titles="2",
    vitals_tagline="The Living Legend",
    support_note="Watch &middot; Read",
    sp_items=[
        dict(ic="WWE", title="Hall of Fame profile", sub="WWE.com", tag="Read",
             href="https://www.wwe.com/superstars/larryzbyszko"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Read",
             href="https://en.wikipedia.org/wiki/Larry_Zbyszko"),
        dict(ic="SS", title="Showdown at Shea", sub="Event history", tag="Read", charity=True,
             href="https://en.wikipedia.org/wiki/Showdown_at_Shea"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="2&times; AWA World Heavyweight Champion &middot; WCW World Tag &middot; WCW TV &middot; WWE Hall of Fame 2015",
    hero_tag="Chicago, Illinois &middot; billed from Pittsburgh, Pennsylvania &middot; <em>WWWF "
             "&middot; Georgia &middot; AWA &middot; NWA / WCW &middot; TNA &middot; 1972&ndash;2015</em>",
    now_label="NOW",
    now_bold="Retired, WWE Hall of Famer",
    now_tail=(" &middot; last match April 25, 2015, in Rahway, New Jersey; no 2026 public activity "
              "found"),
    hstats=[
        dict(value="2",    x=True,  label="AWA World Reigns"),
        dict(value="1",    x=True,  label="WCW World Tag Reign"),
        dict(value="1980", x=False, label="Showdown at Shea"),
        dict(value="2015", x=False, label="WWE Hall of Fame"),
    ],
    ghost_link="He hit his own trainer with a chair, and the payoff filled Shea Stadium",
    vlabel="Est. 1972 &middot; Chicago, Illinois",
    mono="LZ",

    # ---------------------------------------------------------------- 01 overview
    correction=4,
    overview=[
        "<b>Larry Zbyszko</b> was born Lawrence Whistler in Chicago in 1951. He wrestled at Penn "
        "State and then trained under Bruno Sammartino. He took his ring name from Stanislaus "
        "Zbyszko, a Polish American star of the 1920s. He debuted in 1972 on Pittsburgh&rsquo;s "
        "Studio Wrestling, and PWI named him Rookie of the Year in 1974.",

        "In the WWWF he won the World Tag Team title with Tony Garea on November 21, 1978. On "
        "January 22, 1980 in Allentown, he hit Sammartino with a wooden chair. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">36,295</span>'
        '<span class="pull-cap">fans at Shea Stadium for the cage match, per Wikipedia, August 9, 1980</span></span>'
        "He called himself the New Living Legend and turned down every manager offered to him. "
        "Sammartino beat him in a steel cage at Showdown at Shea on August 9, 1980, in 13:59. The "
        "feud swept the 1980 awards: PWI Match of the Year, Observer Feud of the Year and Observer "
        "Best Heel.",

        "In Georgia he bought the NWA National Heavyweight title from Killer Tim Brooks in March "
        "1983, was stripped, and won it back in a tournament over Mr. Wrestling II. In the AWA he "
        "fought Nick Bockwinkel and, on May 2, 1987, handed Curt Hennig the roll of coins that "
        "ended Bockwinkel&rsquo;s title reign. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">AWA World Heavyweight title reigns, February 1989 and April 1990</span></span>'
        "He won the AWA World title in a battle royal on February 7, 1989 and again at SuperClash "
        "IV on April 8, 1990. He left for WCW in December 1990, and the AWA closed in 1991 with "
        "him as its last world champion.",

        "In WCW he and Arn Anderson were the Enforcers, World Tag Team Champions from September "
        "1991. He joined Paul E. Dangerously&rsquo;s Dangerous Alliance and was thrown out after "
        "WrestleWar 1992. He moved to the broadcast booth, came back to win the WCW Television "
        "title from Lord Steven Regal in 1994, and beat Eric Bischoff at Starrcade 1997. After WCW "
        "he was TNA&rsquo;s Director of Authority. Sammartino, his old rival, inducted him into "
        "the WWE Hall of Fame on March 28, 2015. His last match came a month later.",

        "Some details differ by source. Clash of the Champions XVI is dated September 5, 1991 by "
        "the event article and September 2 by Arn Anderson&rsquo;s biography. WWE.com says he "
        "broke Barry Windham&rsquo;s arm in the car door at Halloween Havoc 1991; Wikipedia says "
        "hand. Wikipedia&rsquo;s stories of him being stabbed after a 1980 match carry a "
        "citation-needed tag, so they are left out.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "GCW", "AWA", "NWA", "WCW", "TNA", "IND"],
        promo_labels={"WWF": "WWWF / WWF", "GCW": "Georgia", "AWA": "AWA", "NWA": "Crockett",
                      "WCW": "WCW", "TNA": "TNA", "IND": "Independents"},
        stats=[
            ("2&times;", "AWA World"),
            ("1&times;", "WCW World Tag"),
            ("1&times;", "WCW TV"),
            ("1&times;", "WWWF Tag"),
            ("1980",     "Shea cage"),
            ("2015",     "Last match"),
        ],
        lead=("Thirty-two dated bouts and title changes from 1979 to 2015, a highlight set and not "
              "a career count. No career win&ndash;loss total is published because none was "
              "verified. Filter by promotion or match type, tap a column header to sort, and turn "
              "spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2",    "AWA World reigns"),
            ("1",    "WCW World Tag reign"),
            ("1",    "WCW TV reign"),
            ("2015", "WWE Hall of Fame"),
        ],
        lead="A world champion in Minnesota, a tag champion in New York and Atlanta.",
        rows=[
            dict(ic="AW", name="AWA World Heavyweight Championship", count="2",
                 sub="February 7, 1989, St. Paul, 18-man battle royal &middot; lost to Masa Saito February "
                     "10, 1990, Tokyo Dome &middot; April 8, 1990, SuperClash IV &middot; stripped December "
                     "1990 after leaving for WCW &middot; the last AWA World champion"),
            dict(ic="WT", name="WCW World Tag Team Championship", count="1",
                 sub="With Arn Anderson as the Enforcers &middot; September 5, 1991, Clash XVI, over Rick "
                     "Steiner and Bill Kazmaier &middot; lost to Ricky Steamboat and Dustin Rhodes November "
                     "19, 1991"),
            dict(ic="TV", name="WCW World Television Championship", count="1",
                 sub="May 2, 1994, Atlanta, from Lord Steven Regal &middot; Regal regained it June 23, 1994, "
                     "Charleston, SC"),
            dict(ic="WW", name="WWWF World Tag Team Championship", count="1",
                 sub="With Tony Garea &middot; November 21, 1978, Allentown &middot; lost to the Valiant "
                     "Brothers March 6, 1979"),
            dict(ic="AM", name="AWA America's Championship", count="1",
                 sub="Awarded January 1985 &middot; lost to Sgt. Slaughter June 21, 1985, Chicago"),
            dict(ic="NA", name="NWA National Heavyweight Championship", count="2",
                 sub="Bought from Killer Tim Brooks March 20, 1983, stripped April 30 &middot; tournament "
                     "win over Mr. Wrestling II May 6, 1983 &middot; lost to Brett Wayne September 25, 1983"),
            dict(ic="WS", name="NWA Western States Heritage Championship", count="1",
                 sub="From Barry Windham at the 1988 Bunkhouse Stampede"),
            dict(ic="+", name="Other titles", count="7",
                 sub="WWWA United States &middot; AWA World Six-Man Tag &middot; USA North American "
                     "Heavyweight, 2002 &middot; AOM Heavyweight, 2010 &middot; SCW Southern Tag and SCW "
                     "Florida Tag (2) with Mister Saint Laurent"),
            dict(ic="HOF", name="Halls of Fame", count="5",
                 sub="WWE, 2015, inducted by Bruno Sammartino &middot; Cauliflower Alley Club, 1996 "
                     "&middot; XWF/LPW, 2008 &middot; New England Pro Wrestling, 2010 &middot; NWA Hollywood"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('His tag partner in the Enforcers was <a class="opp-link" href="/wrestlers/arn-anderson/">'
              'Arn Anderson</a>. The Dangerous Alliance was run by '
              '<a class="opp-link" href="/wrestlers/paul-heyman/">Paul Heyman</a>, then Paul E. Dangerously.'),
        cards=[
            dict(era="WCW &middot; 1991",
                 name="The Enforcers",
                 members="Larry Zbyszko, Arn Anderson",
                 desc="Won the vacant WCW World Tag Team title at Clash XVI and held it until Clash XVII. "
                      "PWI Tag Team of the Year 1991. Broke Barry Windham&rsquo;s hand in a car door."),
            dict(era="WCW &middot; 1991&ndash;1992",
                 name="The Dangerous Alliance",
                 members="Paul E. Dangerously, Rick Rude, Arn Anderson, Bobby Eaton, Larry Zbyszko, Steve Austin, Madusa",
                 desc="Joined in December 1991. Lost the WrestleWar 1992 WarGames after he hit Bobby Eaton "
                      "by mistake, and was thrown out of the group."),
            dict(era="WCW &middot; 2000",
                 name="The Old Age Outlaws",
                 members="Larry Zbyszko, Terry Funk, Arn Anderson, Paul Orndorff",
                 desc="A January 2000 group of veterans against the nWo. He went back to commentary in "
                      "February."),
            dict(era="TNA &middot; 2005",
                 name="Planet Jarrett",
                 members="Jeff Jarrett's group",
                 desc="Joined in February 2005, months before TNA named him Director of Authority."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="A student, a traitor, a stalling champion, then the voice in the booth.",
        cards=[
            dict(mono="LZ", era="1972&ndash;1980", name="Bruno&rsquo;s student",
                 desc="A Pittsburgh babyface trained by Sammartino, and WWWF tag champion with Tony Garea."),
            dict(mono="NL", era="1980&ndash;1981", name="The New Living Legend",
                 desc="The heel who attacked his trainer and refused every manager."),
            dict(mono="CR", era="1991&ndash;1992", name="The Cruncher",
                 desc="A nickname earned in the Halloween Havoc 1991 car-door attack on Barry Windham."),
            dict(mono="LL", era="1992&ndash;2000", name="The Living Legend",
                 desc="The commentator&rsquo;s nickname, from Starrcade 1992 to Nitro and Thunder."),
            dict(mono="DA", era="TNA &middot; 2005&ndash;2006", name="Director of Authority",
                 desc="Named at Slammiversary on June 19, 2005. Fired after Bound for Glory 2006."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Pittsburgh, the WWWF, Georgia, the AWA, WCW and TNA.",
        rows=[
            dict(year="1972", title="Debut",
                 desc="Studio Wrestling in Pittsburgh, trained by Bruno Sammartino and Geeto Mongol."),
            dict(year="1974", title="WWWF and Rookie of the Year",
                 desc="Debuts in the WWWF; PWI Rookie of the Year."),
            dict(year="1978", title="WWWF Tag champion",
                 desc="Wins the title with Tony Garea on November 21; loses it March 6, 1979."),
            dict(year="1980", title="The turn and Shea",
                 desc="Attacks Sammartino January 22; loses the Shea Stadium cage match August 9."),
            dict(year="1983", title="Georgia",
                 desc="Buys, loses and wins back the NWA National title; loses it September 25."),
            dict(year="1985", title="AWA America's title",
                 desc="Awarded in January; loses it to Sgt. Slaughter June 21."),
            dict(year="1987", title="The roll of coins",
                 desc="Helps Curt Hennig beat Nick Bockwinkel at SuperClash II; suspended after July."),
            dict(year="1988", title="Crockett",
                 desc="Takes the Western States Heritage title from Barry Windham. Marries Kathleen Gagne."),
            dict(year="1989", title="AWA World champion",
                 desc="Wins an 18-man battle royal on February 7."),
            dict(year="1990", title="Second reign, last champion",
                 desc="Loses to Masa Saito February 10; wins it back April 8; leaves for WCW in December."),
            dict(year="1991", title="The Enforcers",
                 desc="WarGames win in February; WCW World Tag title September 5; Dangerous Alliance in "
                      "December."),
            dict(year="1992", title="Into the booth",
                 desc="Out of the Alliance after WrestleWar May 17; calls Starrcade 1992."),
            dict(year="1994", title="TV champion",
                 desc="Beats Lord Steven Regal May 2; loses the rematch June 23."),
            dict(year="1997", title="Starrcade",
                 desc="Beats Eric Bischoff for control of Nitro December 28."),
            dict(year="2003", title="TNA",
                 desc="Debuts January 15; faces AJ Styles and Kid Kash."),
            dict(year="2006", title="Hair vs hair",
                 desc="Loses to Raven at Victory Road July 16; fired after Bound for Glory."),
            dict(year="2015", title="Hall of Fame and last match",
                 desc="Inducted by Sammartino March 28; last match April 25 in Rahway, New Jersey."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="His best feud was with the man who taught him.",
        cards=[
            dict(name="Bruno Sammartino",
                 desc="Trainer turned enemy. The January 1980 chair attack, the Shea cage match, a "
                      "post-match attack at WrestleReunion in 2005, and the 2015 Hall of Fame induction."),
            dict(name="Nick Bockwinkel",
                 desc="The 1986 Texas death match at Rage in a Cage, the SuperClash II coins in 1987 and "
                      "the attack that got Zbyszko suspended."),
            dict(name="Barry Windham",
                 desc="Took his Western States Heritage title in 1988, broke his hand in a car door in "
                      "1991, and beat his U.S. Express reunion in 2005."),
            dict(name="Eric Bischoff",
                 desc="The WCW boss he beat at Starrcade 1997 for control of Nitro, with Bret Hart as "
                      "referee."),
            dict(name="William Regal",
                 desc="Traded the WCW Television title with him in May and June 1994."),
            dict(name="Curt Hennig",
                 desc="Zbyszko helped him win the AWA title in 1987. Hennig beat him in a 1999 Nitro "
                      "retirement match."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Broadcast, Books &amp; Games",
        lead="He talked for a living longer than he wrestled full time.",
        rows=[
            dict(when="1992", title="Starrcade 1992", kind="TV",
                 desc="His first major commentary job, beside Missy Hyatt."),
            dict(when="1994", title="WCW Pro", kind="TV",
                 desc="Hosted with Dusty Rhodes and Gordon Solie."),
            dict(when="1996", title="WCW Monday Nitro", kind="TV",
                 desc="Joins the Nitro booth with Tony Schiavone."),
            dict(when="1998", title="WCW Thunder", kind="TV",
                 desc="Moves to Thunder with Mike Tenay in April."),
            dict(when="2008", title="Adventures in Larryland", kind="Book",
                 desc="His autobiography, released June 1, 2008."),
            dict(when="2015&ndash;2017", title="WWE 2K16, 2K17, 2K18", kind="Game",
                 desc="DLC in 2K16, with Arn Anderson as the Enforcers in 2K17, solo in 2K18."),
            dict(when="2025", title="The Unbreakable Bunch", kind="Film",
                 desc="A film credit listed by Wikipedia."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("Last", "AWA World Champion"),
            ("1980", "Observer Feud of the Year"),
            ("1991", "PWI Tag Team of the Year"),
        ],
        rows=[
            dict(name="The last AWA World Heavyweight Champion",
                 sub="Stripped in December 1990; the AWA went bankrupt in 1991."),
            dict(name="Showdown at Shea main event",
                 sub="Against Bruno Sammartino, August 9, 1980. Wikipedia gives 36,295 fans."),
            dict(name="A sweep of the 1980 awards",
                 sub="PWI Match of the Year and Most Hated; Observer Best Heel, Feud of the Year and Most Improved."),
            dict(name="PWI Rookie of the Year, 1974",
                 sub="Two years after his debut."),
            dict(name="PWI Tag Team of the Year, 1991",
                 sub="With Arn Anderson as the Enforcers."),
            dict(name="WWE Hall of Fame, 2015",
                 sub="Inducted by Bruno Sammartino on March 28, 2015."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 1980 Shea "
                  "attendance is Wikipedia's figure; WWE.com says over 35,000."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Larry Zbyszko Hall of Fame profile", href="https://www.wwe.com/superstars/larryzbyszko"),
        dict(k="Wikipedia", v="Larry Zbyszko", href="https://en.wikipedia.org/wiki/Larry_Zbyszko"),
        dict(k="Wikipedia", v="Showdown at Shea", href="https://en.wikipedia.org/wiki/Showdown_at_Shea"),
        dict(k="Wikipedia", v="Clash of the Champions XVI",
             href="https://en.wikipedia.org/wiki/Clash_of_the_Champions_XVI:_Fall_Brawl"),
        dict(k="Wikipedia", v="WrestleWar 1992", href="https://en.wikipedia.org/wiki/WrestleWar_(1992)"),
        dict(k="Wikipedia", v="Dangerous Alliance", href="https://en.wikipedia.org/wiki/Dangerous_Alliance"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/larry-zbyszko.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who trained Larry Zbyszko?",
            a="Bruno Sammartino, a fellow Pittsburgh wrestler, and Geeto Mongol. Zbyszko debuted in 1972.",
            q_ld="Who trained Larry Zbyszko?",
            a_ld="Larry Zbyszko was trained by Bruno Sammartino and Geeto Mongol and debuted in 1972."),
        dict(
            q="Why did Larry Zbyszko turn on Bruno Sammartino?",
            a="On January 22, 1980 in Allentown, Zbyszko hit his trainer with a wooden chair and became a "
              "heel. He called himself the New Living Legend, a jab at Sammartino&rsquo;s nickname.",
            q_ld="When did Larry Zbyszko attack Bruno Sammartino?",
            a_ld="Larry Zbyszko attacked his trainer Bruno Sammartino with a wooden chair on January 22, "
                 "1980, in Allentown, Pennsylvania."),
        dict(
            q="Who won Sammartino vs. Zbyszko at Shea Stadium?",
            a="Sammartino. He won the steel cage match at Showdown at Shea on August 9, 1980, in 13:59. "
              "Wikipedia puts the crowd at 36,295.",
            q_ld="Who won the 1980 Shea Stadium cage match between Bruno Sammartino and Larry Zbyszko?",
            a_ld="Bruno Sammartino beat Larry Zbyszko in a steel cage match at Showdown at Shea on August "
                 "9, 1980, in 13:59."),
        dict(
            q="How many times was Larry Zbyszko AWA World Heavyweight Champion?",
            a="Twice. He won a battle royal on February 7, 1989, lost the title to Masa Saito at the "
              "Tokyo Dome on February 10, 1990, and won it back at SuperClash IV on April 8, 1990.",
            q_ld="How many times did Larry Zbyszko win the AWA World Heavyweight Championship?",
            a_ld="Larry Zbyszko won the AWA World Heavyweight Championship twice, on February 7, 1989 and "
                 "April 8, 1990."),
        dict(
            q="Was Larry Zbyszko the last AWA World Champion?",
            a="Yes. He was stripped after leaving for WCW in December 1990, and the AWA went bankrupt in "
              "1991 without crowning another champion.",
            q_ld="Who was the last AWA World Heavyweight Champion?",
            a_ld="Larry Zbyszko was the last AWA World Heavyweight Champion. He was stripped in December "
                 "1990, and the AWA closed in 1991."),
        dict(
            q="Who were the Enforcers?",
            a="Larry Zbyszko and Arn Anderson in WCW. They won the vacant WCW World Tag Team title at "
              "Clash of the Champions XVI in September 1991 and lost it to Ricky Steamboat and Dustin "
              "Rhodes on November 19, 1991.",
            q_ld="Who were the Enforcers in WCW?",
            a_ld="The Enforcers were Larry Zbyszko and Arn Anderson, WCW World Tag Team Champions from "
                 "September 1991 to November 19, 1991."),
        dict(
            q="Was Larry Zbyszko in the Dangerous Alliance?",
            a="Yes, from December 1991. He was thrown out after WrestleWar on May 17, 1992, when he hit "
              "Bobby Eaton with a turnbuckle piece by mistake in the WarGames match.",
            q_ld="Was Larry Zbyszko a member of the Dangerous Alliance?",
            a_ld="Larry Zbyszko joined Paul E. Dangerously's Dangerous Alliance in December 1991 and was "
                 "removed after WrestleWar 1992."),
        dict(
            q="Did Larry Zbyszko beat Eric Bischoff?",
            a="Yes. At Starrcade on December 28, 1997 in Washington, D.C., he beat Bischoff for control of "
              "WCW Monday Nitro, with Bret Hart as special referee.",
            q_ld="Who won Larry Zbyszko vs. Eric Bischoff at Starrcade 1997?",
            a_ld="Larry Zbyszko beat Eric Bischoff at Starrcade on December 28, 1997, with Bret Hart as "
                 "special referee."),
        dict(
            q="Is Larry Zbyszko in the WWE Hall of Fame?",
            a="Yes. Bruno Sammartino inducted him on March 28, 2015, as part of the 2015 class.",
            q_ld="When was Larry Zbyszko inducted into the WWE Hall of Fame?",
            a_ld="Larry Zbyszko was inducted into the WWE Hall of Fame on March 28, 2015, by Bruno "
                 "Sammartino."),
        dict(
            q="What is Larry Zbyszko doing now?",
            a="He is retired. His last match was on April 25, 2015 in Rahway, New Jersey. No 2026 public "
              "activity was found; his latest listed credit is the 2025 film The Unbreakable Bunch.",
            q_ld="Is Larry Zbyszko still alive?",
            a_ld="Yes. Larry Zbyszko, born December 5, 1951, is living and retired from wrestling. His last "
                 "match was on April 25, 2015."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Lawrence Whistler"),
        dict(label="Born", value="December 5, 1951", sub="Chicago, Illinois &middot; age 74"),
        dict(label="Billed from", value="Pittsburgh, Pennsylvania"),
        dict(label="Height", value="5&#8242;9&#8243;", sub="175 cm, as billed"),
        dict(label="Weight", value="233 lb", sub="106 kg &middot; as billed"),
        dict(label="Trained by", value="Bruno Sammartino", sub="and Geeto Mongol"),
        dict(label="Debut", value="1972", sub="Studio Wrestling, Pittsburgh"),
        dict(label="Signature", value="Shoulder breaker", sub="per WWE.com"),
        dict(label="Teams", value="The Enforcers &middot; Dangerous Alliance"),
        dict(label="Also known as", value="The Living Legend &middot; The Cruncher"),
        dict(label="Hall of Fame", value="WWE, 2015", sub="inducted by Bruno Sammartino"),
        dict(label="Last match", value="April 25, 2015", sub="Rahway, New Jersey"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1951-12-05",
    bornplace="Chicago, Illinois, United States",
    nationality="United States",
    height_cm=175,
    weight_kg=106,
    ld=dict(
        alternateName=["Lawrence Whistler", "The Living Legend", "The Cruncher", "The New Living Legend"],
        award=["AWA World Heavyweight Championship (2 reigns)",
               "WCW World Tag Team Championship (1 reign, with Arn Anderson)",
               "WCW World Television Championship (1 reign)",
               "WWWF World Tag Team Championship (1 reign, with Tony Garea)",
               "AWA America's Championship (1 reign)",
               "NWA National Heavyweight Championship (2 reigns)",
               "NWA Western States Heritage Championship (1 reign)",
               "PWI Rookie of the Year (1974)",
               "PWI Match of the Year (1980)",
               "PWI Tag Team of the Year (1991, with Arn Anderson)",
               "WWE Hall of Fame (2015)"],
        knowsAbout=["Professional wrestling", "American Wrestling Association",
                    "World Championship Wrestling", "Wrestling commentary"],
        description="Larry Zbyszko (Lawrence Whistler) is a retired American professional wrestler and "
                    "commentator. Trained by Bruno Sammartino, he turned on him in 1980 and lost to him "
                    "in a steel cage at Shea Stadium. He was a two-time AWA World Heavyweight Champion "
                    "and the last holder of that title, WCW World Tag Team Champion with Arn Anderson, "
                    "WCW Television Champion, and was inducted into the WWE Hall of Fame in 2015.",
        sameAs=["https://en.wikipedia.org/wiki/Larry_Zbyszko",
                "https://www.wwe.com/superstars/larryzbyszko"],
    ),
)
