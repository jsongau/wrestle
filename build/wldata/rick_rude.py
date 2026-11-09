# -*- coding: utf-8 -*-
"""Rick Rude - dossier data.

Built from data/rick-rude.md (web-verified November 9, 2026). Sources: Wikipedia (Rick Rude; the
WCWA, WCW United States and WCW International World title lists; Dangerous Alliance; event pages
for WrestleMania IV, V and VI, SummerSlam 1988, 1989 and 1990, Survivor Series 1988 and 1989,
Royal Rumble 1989, Halloween Havoc 1991, 1992 and 1993, Clash of the Champions, SuperBrawl II and
IV, WrestleWar 1992, Beach Blast 1992 and 1993, Fall Brawl 1993, Starrcade 1993, Spring Stampede
1994, Slamboree 1994, House Party 1997, Heat Wave 1997; WWE Hall of Fame 2017; the Meltzer
five-star list), WWE.com, CBS Sports, Sports Illustrated, the AP obituary in the Las Vegas Sun,
the Post and Courier, Kayfabe Memories, World Class Memories, TJR Wrestling and The SmackDown
Hotel. Every record row carries a day-precision date from those sources.

Memorial page. Rick Rude died April 20, 1999. The status line describes legacy only. The death
is stated plainly with the cause the AP obituary gave (heart failure) and no further detail.

Harvest audit: the old page carried a fake 498-287 record and method breakdown, dated the US
title to 1993 (won 1991), listed a 1992 Beach Blast International title match against Sting (the
title did not exist until 1993; that night was the Iron Man match with Steamboat), listed a 1992
Raw IC match with Shawn Michaels (Rude was WCW's US champion), said the WrestleMania V feud was
about the Warrior's wife (it was the posedown; the wife angle was Cheryl Roberts), dated the
Raw/Nitro night September 22 (it was November 17, 1997), and said his son inducted him (Ricky
Steamboat did). All corrected.

Deliberate omissions:
  * No career win-loss total. None is published or verifiable.
  * No walk-out theme band. No entrance-theme track and streaming link could be verified.
  * No social links. None existed in his lifetime.
  * No "Right Now" pulse. He died in 1999; legacy items live in career, feats and FAQ.
  * Mid-South: one secondary source (World Class Memories) says he worked opening matches there.
    It is mentioned once in prose; no rows, because no dated result was found.
  * Signature ratings: only the WarGames five stars is published. A single blog gives the Beach
    Blast Iron Man ***1/2 from Meltzer; it is in the .md with a flag, not on the page.

Generator workarounds (remove when build_dossier.py is fixed):
  * "Steve Austin" carries a U+2060 word joiner after "Steve" in escaped text. Without it the
    autolinker sends the 1992-1994 Stunning Steve Austin to /wrestlers/stone-cold-steve-austin/.
    The persona page /wrestlers/stunning-steve-austin/ is hand-linked in the factions lead.
  * Title strings say "International World title", "NWA World Heavyweight title" and "WCWA
    World Heavyweight title" instead of "... World Heavyweight Championship", because the
    substring "World Heavyweight Championship" autolinks to the modern WWE title page.
"""

SA = "Steve⁠ Austin"   # see docstring: blocks the Stone Cold autolink

ROWS = [
    dict(result="W", date="1985-01-16", promo="NWA", landmark=True,
         event="Championship Wrestling from Florida", opponent="Mike Graham",
         stip="Singles. His first singles title", title="NWA Southern Heavyweight (Florida)"),
    dict(result="W", date="1985-07-20", promo="NWA",
         event="Championship Wrestling from Florida", opponent="Mike Graham",
         stip="Tournament final. Second reign", title="NWA Southern Heavyweight (Florida)"),
    dict(result="W", date="1985-11-04", promo="IND", landmark=True,
         event="World Class house show, Fort Worth", opponent="Iceman King Parsons",
         stip="Singles. The title becomes World Class's world title in February 1986",
         title="WCCW American Heavyweight"),
    dict(result="L", date="1986-07-04", promo="IND",
         event="Independence Day Star Wars, Dallas", opponent="Chris Adams",
         stip="Singles. The reign ends after 242 days", title="WCWA World Heavyweight title"),
    dict(result="W", date="1986-12-06", promo="NWA", landmark=True, type="tag",
         event="World Championship Wrestling (TV)", opponent="Rock 'n' Roll Express",
         stip="With Manny Fernandez, as the Awesome Twosome", title="NWA World Tag Team"),
    dict(result="W", date="1987-11-24", promo="WWF",
         event="Madison Square Garden", opponent="Paul Orndorff",
         stip="Singles, with Bobby Heenan", title=""),
    dict(result="L", date="1988-01-09", promo="WWF",
         event="Boston Garden", opponent="Hulk Hogan",
         stip="Singles. Title challenge", title="WWF Championship"),
    dict(result="D", date="1988-03-27", promo="WWF", landmark=True,
         event="WrestleMania IV, Atlantic City", opponent="Jake Roberts",
         stip="Tournament first round. Time-limit draw at 15:00; both eliminated",
         title="WWF Championship tournament"),
    dict(result="W", date="1988-08-29", promo="WWF",
         event="SummerSlam, Madison Square Garden", opponent="Junkyard Dog",
         stip="Won by DQ after Roberts attacked over the Cheryl Roberts tights", title=""),
    dict(result="L", date="1988-10-24", promo="WWF",
         event="Madison Square Garden", opponent="Jake Roberts",
         stip="Rude Awakening vs DDT match", title=""),
    dict(result="L", date="1988-11-24", promo="WWF", type="tag",
         event="Survivor Series, Richfield", opponent="Jim Duggan, Jake Roberts, Scott Casey, Ken Patera & Tito Santana",
         stip="Five-on-five elimination. Roberts pins him with a DDT", title=""),
    dict(result="W", date="1989-04-02", promo="WWF", landmark=True,
         event="WrestleMania V, Atlantic City", opponent="Ultimate Warrior",
         stip="Singles, 9:36. Heenan holds the leg; Warrior's first WWF pinfall loss",
         title="WWF Intercontinental Heavyweight"),
    dict(result="L", date="1989-08-28", promo="WWF", landmark=True,
         event="SummerSlam, East Rutherford", opponent="Ultimate Warrior",
         stip="Singles, 16:02. Roddy Piper distracts from ringside", title="WWF Intercontinental Heavyweight"),
    dict(result="D", date="1989-11-23", promo="WWF", type="tag",
         event="Survivor Series, Rosemont", opponent="Roddy's Rowdies",
         stip="Rude Brood captain. Double count-out with Roddy Piper; his team wins", title=""),
    dict(result="L", date="1989-12-28", promo="WWF",
         event="Madison Square Garden", opponent="Roddy Piper",
         stip="Steel cage", title=""),
    dict(result="W", date="1990-04-01", promo="WWF",
         event="WrestleMania VI, Toronto", opponent="Jimmy Snuka",
         stip="Singles, 3:59", title=""),
    dict(result="L", date="1990-08-27", promo="WWF", landmark=True,
         event="SummerSlam, Philadelphia", opponent="Ultimate Warrior",
         stip="Steel cage, 10:05. Warrior escapes the cage", title="WWF Championship"),
    dict(result="W", date="1991-10-27", promo="WCW", landmark=True,
         event="Halloween Havoc, Chattanooga", opponent="Tom Zenk",
         stip="As the Halloween Phantom, 1:27. Unmasked that night", title=""),
    dict(result="W", date="1991-11-19", promo="WCW", landmark=True,
         event="Clash of the Champions XVII, Savannah", opponent="Sting",
         stip="Singles, 4:50. Sting arrives late on an injured knee", title="WCW United States Heavyweight"),
    dict(result="W", date="1992-02-29", promo="WCW",
         event="SuperBrawl II, Milwaukee", opponent="Ricky Steamboat",
         stip="Singles, 20:02. Paul E. Dangerously, masked, hits Steamboat with a phone",
         title="WCW United States Heavyweight"),
    dict(result="L", date="1992-05-17", promo="WCW", landmark=True, type="tag",
         event="WrestleWar, Jacksonville", opponent="Sting's Squadron",
         stip="WarGames, Dangerous Alliance vs Sting, Windham, Rhodes, Steamboat, Koloff. Five stars from the Observer",
         title=""),
    dict(result="L", date="1992-06-20", promo="WCW", landmark=True,
         event="Beach Blast, Mobile", opponent="Ricky Steamboat",
         stip="30-minute Iron Man match. Steamboat wins 4 falls to 3", title=""),
    dict(result="W", date="1992-10-25", promo="WCW",
         event="Halloween Havoc, Philadelphia", opponent="Masahiro Chono",
         stip="Won by DQ, 22:23. Chono keeps the title", title="NWA World Heavyweight title"),
    dict(result="D", date="1993-07-18", promo="WCW",
         event="Beach Blast, Biloxi", opponent="Dustin Rhodes",
         stip="30-minute Iron Man match. 1 fall each", title="WCW United States Heavyweight"),
    dict(result="W", date="1993-09-19", promo="WCW", landmark=True,
         event="Fall Brawl, Houston", opponent="Ric Flair",
         stip="Singles. Brass knuckles as Flair goes for the figure four",
         title="WCW International World title"),
    dict(result="W", date="1993-10-24", promo="WCW",
         event="Halloween Havoc, New Orleans", opponent="Ric Flair",
         stip="Won by DQ, 19:22. Title retained", title="WCW International World title"),
    dict(result="W", date="1993-12-27", promo="WCW",
         event="Starrcade, Charlotte", opponent="The Boss",
         stip="Singles. Sunset flip. Title retained", title="WCW International World title"),
    dict(result="L", date="1994-02-20", promo="WCW", type="tag",
         event="SuperBrawl IV, Albany", opponent="Sting, Brian Pillman & Dustin Rhodes",
         stip="Thundercage, 14:36. With Stunning " + SA + " and Paul Orndorff", title=""),
    dict(result="L", date="1994-03-16", promo="NJPW",
         event="Tokyo", opponent="Hiroshi Hase",
         stip="Singles. First reign ends after 178 days", title="WCW International World title"),
    dict(result="W", date="1994-03-24", promo="NJPW",
         event="Kyoto", opponent="Hiroshi Hase",
         stip="Singles. Second reign, eight days later", title="WCW International World title"),
    dict(result="L", date="1994-04-17", promo="WCW", landmark=True,
         event="Spring Stampede, Rosemont", opponent="Sting",
         stip="Singles, 12:50. Harley Race's chair hits Rude by accident", title="WCW International World title"),
    dict(result="W", date="1994-05-01", promo="NJPW", landmark=True,
         event="Wrestling Dontaku, Fukuoka", opponent="Sting",
         stip="Belt used as a weapon; the win is voided May 22. The back injury that ends his career",
         title="WCW International World title"),
    dict(result="NC", date="1997-07-19", promo="ECW", type="tag",
         event="Heat Wave, ECW Arena, Philadelphia", opponent="Jerry Lawler, Rob Van Dam & Sabu",
         stip="Steel cage, 32:24. Turns on Tommy Dreamer and The Sandman", title=""),
]

DATA = dict(
    slug="rick-rude",
    name="Rick Rude",
    realname="Richard Erwin Rood",
    epithet="The Ravishing One",
    hook="Record & Legacy",
    art="rick-rude",

    meta_desc=("\"Ravishing\" Rick Rude, 1958-1999: the WrestleMania V Intercontinental title win, "
               "the Jake Roberts feud, WCW's Dangerous Alliance and International World title, DX, "
               "the Raw and Nitro night of 1997, and the 2017 WWE Hall of Fame."),
    og_desc=("Bobby Heenan's Ravishing One: Intercontinental champion at WrestleMania V, WCW US "
             "champion for 378 days, three WCW International World reigns, the Steamboat Iron Man "
             "match, and the man on Raw and Nitro the same night. He died April 20, 1999, at 40."),
    tw_desc="Rick Rude, 1958-1999: WrestleMania V, the Dangerous Alliance, DX, and the 2017 Hall of Fame.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1982",
    height_imp="6&#8242;3&#8243;",
    weight_lb="252",
    vitals_tagline="Ravishing",
    support_note="Hall of Fame &middot; Profile &middot; Read",
    sp_items=[
        dict(ic="HOF", title="WWE Hall of Fame 2017", sub="Inducted by Ricky Steamboat",
             tag="Read", href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2017/article/ravishing-rick-rude"),
        dict(ic="WWE", title="WWE.com profile", sub="The official Superstar page",
             tag="Read", href="https://www.wwe.com/superstars/rick-rude"),
        dict(ic="SI", title="Raw and Nitro, one night", sub="Sports Illustrated on November 17, 1997",
             tag="Read", href="https://www.si.com/fannation/wrestling/features/wwe-rewind-rick-rude-pulls-double-duty-and-bret-hart-screwed-bret-hart"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Ravishing &middot; The Halloween Phantom &middot; The Insurance Policy",
    hero_tag="Robbinsdale, Minnesota &middot; <em>World Class &middot; WWF &middot; WCW &middot; ECW &middot; 1982&ndash;1999</em>",
    now_label="1958&ndash;1999",
    now_bold="Died April 20, 1999, at 40",
    now_tail=(" &middot; WWE Hall of Fame, Class of 2017 &middot; inducted by Ricky Steamboat, "
              "his Iron Man opponent"),
    hstats=[
        dict(value="1",    x=True,  label="Intercontinental reign"),
        dict(value="3",    x=True,  label="WCW International World reigns"),
        dict(value="378",  x=False, label="Days as WCW US Champion"),
        dict(value="2017", x=False, label="WWE Hall of Fame"),
    ],
    ghost_link="From Robbinsdale to WrestleMania V",
    vlabel="Est. 1982 &middot; Robbinsdale, Minnesota",
    mono="RR",

    # ---------------------------------------------------------------- 01 overview
    correction=5,
    overview=[
        "<b>Rick Rude</b> was born Richard Erwin Rood on December 7, 1958, in St. Peter, Minnesota, "
        "and trained under Eddie Sharkey. He debuted in 1982 as Ricky Rood, a babyface who lost on "
        "television in Vancouver and Georgia. In Memphis in 1984, Jerry Jarrett renamed him "
        "&ldquo;Ravishing&rdquo; Rick Rude and Jimmy Hart managed him as a heel. He also worked "
        "opening matches for Bill Watts&rsquo; Mid-South. In Florida he won the NWA Southern "
        "Heavyweight title from Mike Graham on January 16, 1985. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1st</span>'
        '<span class="pull-cap">world champion in World Class history, when its American title '
        'became the WCWA world title in February 1986</span></span>'
        "World Class came next. He won its American Heavyweight title in Fort Worth on November 4, "
        "1985, and held it when the promotion renamed it a world title, so he became World "
        "Class&rsquo;s first world champion. Chris Adams beat him on July 4, 1986. That December 6, "
        "with Manny Fernandez as the Awesome Twosome, he beat the Rock 'n' Roll Express for the NWA "
        "World Tag Team titles on Crockett TV.",

        "The WWF debuted him on July 15, 1987, as a member of the Heenan Family. The act was "
        "vanity: the robe, the hip swivel, the promo that called the crowd fat and out of shape. "
        "In 1988 Bobby Heenan picked Cheryl Roberts out of the audience. She slapped Rude, and her "
        "husband Jake Roberts came to the ring. Rude answered with tights printed with her face. "
        "They drew at WrestleMania IV on March 27, 1988, and Roberts beat him at Madison Square "
        "Garden on October 24 and again at Survivor Series. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">9:36</span>'
        '<span class="pull-cap">the WrestleMania V match that took the Intercontinental title from '
        'the Ultimate Warrior, April 2, 1989</span></span>'
        "At the Royal Rumble on January 15, 1989, he lost a posedown to the Ultimate Warrior and hit "
        "him with a metal bar. At WrestleMania V on April 2, Heenan held the Warrior&rsquo;s leg and "
        "Rude won the Intercontinental Championship. It was the Warrior&rsquo;s first pinfall loss "
        "in the WWF. The Warrior took it back at SummerSlam on August 28, with Roddy Piper "
        "distracting Rude from ringside. Rude lost a WWF title cage match to the Warrior at "
        "SummerSlam 1990, and left the company after a suspension on October 28, 1990.",

        "WCW brought him back masked. At Halloween Havoc on October 27, 1991, the Halloween Phantom "
        "beat Tom Zenk in 87 seconds and was unmasked as Rude. On November 19 at Clash of the "
        "Champions XVII he beat Sting for the WCW United States Championship, and Paul E. "
        "Dangerously built the Dangerous Alliance around him. He kept the belt 378 days. He beat "
        "Ricky Steamboat at SuperBrawl II, fought in the five-star WarGames match on May 17, 1992, "
        "and lost a 30-minute Iron Man match to Steamboat at Beach Blast on June 20, 1992, four "
        "falls to three. A neck injury cost him the title on December 1, 1992. PWI named him its "
        "Most Hated Wrestler of 1992, and the Wrestling Observer named him Best Heel.",

        "On September 19, 1993, at Fall Brawl in Houston, he beat Ric Flair with brass knuckles. WCW "
        "had booked it as an NWA title change. The NWA objected, WCW left the NWA, and the belt "
        "became the WCW International World Heavyweight title. He lost it to Hiroshi Hase in Tokyo "
        "on March 16, 1994, won it back in Kyoto eight days later, and lost it to Sting at Spring "
        "Stampede on April 17. On May 1 in Fukuoka he beat Sting for a third reign, but the win was "
        "voided for use of the belt as a weapon. He hurt his back in that match. He never wrestled "
        "full time again.",

        "Rude came back in 1997. In ECW he appeared masked at House Party on January 11, first "
        "targeted Shane Douglas, called matches on commentary, and turned on Tommy Dreamer and The "
        "Sandman at Heat Wave on July 19. On August 11 he joined the WWF as the &ldquo;insurance "
        "policy&rdquo; of D-Generation X, and never wrestled for them. He left after the Montreal "
        "Screwjob. On November 17, 1997 he opened WCW Monday Nitro in Cincinnati with the nWo, "
        "clean-shaven except for his mustache. About an hour later he appeared with a full beard on "
        "a Raw taped the week before in Ontario. Sports Illustrated calls him the first man to "
        "appear on WWE and WCW programming on the same night. In the nWo he managed Curt Hennig "
        "(Mr. Perfect).",

        "Some corrections. The old version of this page credited Rude with 498 wins and 287 losses. "
        "No such total is published, and it is gone. It dated his US title to 1993 (he won it in "
        "1991), listed a 1992 Beach Blast title match with Sting (that night was the Steamboat "
        "Iron Man match, and the International title did not exist until 1993), and listed a 1992 "
        "Raw win over Shawn Michaels that never happened. It also put the Raw and Nitro night in "
        "September 1997. It was November 17.",

        "Rick Rude died on April 20, 1999, in the Atlanta area. He was 40. The Associated Press "
        "reported the cause as heart failure. He had been training for a return to the ring. He "
        "was survived by his wife, Michelle, and three children. On March 31, 2017, in Orlando, "
        "Ricky Steamboat inducted him into the WWE Hall of Fame. Michelle, his daughter Merissa "
        "and his son Richard Jr. accepted.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["NWA", "IND", "WWF", "WCW", "NJPW", "ECW"],
        promo_labels={"NWA": "NWA", "IND": "World Class", "WWF": "WWF", "WCW": "WCW",
                      "NJPW": "Japan", "ECW": "ECW"},
        stats=[
            ("1&times;",  "Intercontinental Champion"),
            ("1&times;",  "WCW US Champion"),
            ("3&times;",  "International World reigns"),
            ("1&times;",  "WCWA World Champion"),
            ("5.0",       "WarGames 1992, Observer"),
            ("4&ndash;3", "Beach Blast Iron Man"),
        ],
        lead=("Thirty-three documented bouts, from the first Florida title in January 1985 to the "
              "ECW cage match in July 1997. Every title change he was part of is here, with the "
              "pay-per-view matches that defined him. This is a selected ledger, not a career "
              "count. No verified win&ndash;loss total exists, and none is published. Filter by "
              "promotion or match type, tap any column header to sort, and turn spoilers on to see "
              "results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the reputation rests on. Only the WarGames match carries a "
                    "verified Wrestling Observer grade. Where the rating shows a dash, no grade was "
                    "verified, so none is claimed."),
    signature=[
        dict(rating="5.0", event="WrestleWar 1992, Jacksonville", opponent="Sting's Squadron",
             stip="WarGames. The Dangerous Alliance loses when Bobby Eaton submits"),
        dict(rating="&mdash;", event="Beach Blast 1992, Mobile", opponent="Ricky Steamboat",
             stip="30-minute Iron Man match. Steamboat wins 4 falls to 3"),
        dict(rating="&mdash;", event="WrestleMania V, Atlantic City", opponent="Ultimate Warrior",
             stip="Intercontinental title. Heenan holds the leg"),
        dict(rating="&mdash;", event="Fall Brawl 1993, Houston", opponent="Ric Flair",
             stip="The title change WCW booked as an NWA title win"),
    ],
    signature_count_word="four",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3&times;", "WCW International World"),
            ("1&times;", "WCW United States"),
            ("1&times;", "WWF Intercontinental"),
            ("1&times;", "WCWA World"),
        ],
        lead=("Singles gold in Florida, World Class, the WWF and WCW, and a tag title in Crockett. "
              "He held the WCW United States Championship for more than a year. Dates come from "
              "the published title histories. Where sources disagree, the title list is used and "
              "the difference is noted."),
        rows=[
            dict(ic="W", name="WCW International World Heavyweight Championship", count="3",
                 sub="September 19, 1993, def. Ric Flair at Fall Brawl in Houston, 178 days &middot; "
                     "March 24, 1994, def. Hiroshi Hase in Kyoto, 24 days; lost to Sting at Spring "
                     "Stampede, April 17 &middot; May 1, 1994, def. Sting in Fukuoka. That win was "
                     "voided at Slamboree on May 22, so WCW recognized two reigns. WWE counts three"),
            dict(ic="U", name="WCW United States Heavyweight Championship", count="1",
                 sub="November 19, 1991, def. Sting at Clash of the Champions XVII in Savannah. "
                     "Vacated December 1, 1992, after a neck injury: 378 days, 377 by WWE&rsquo;s "
                     "count. One older source says January 1, 1993"),
            dict(ic="I", name="WWF Intercontinental Heavyweight Championship", count="1",
                 sub="April 2, 1989, def. the Ultimate Warrior at WrestleMania V in Atlantic City; "
                     "lost to the Warrior at SummerSlam, August 28, 1989"),
            dict(ic="C", name="WCCW American / WCWA World Heavyweight Championship", count="1",
                 sub="November 4, 1985 in Fort Worth. The title became the WCWA world title in "
                     "February 1986 while he held it. Lost to Chris Adams in Dallas, July 4, 1986: "
                     "242 days"),
            dict(ic="T", name="NWA World Tag Team Championship (Mid-Atlantic)", count="1",
                 sub="With Manny Fernandez, December 6, 1986, def. the Rock 'n' Roll Express. The "
                     "reign ended after almost six months, when Rude left for the WWF in 1987"),
            dict(ic="S", name="NWA Southern Heavyweight Championship (Florida)", count="2",
                 sub="January 16, 1985, def. Mike Graham; lost to Brian Blair, April 10 &middot; "
                     "July 20, 1985, tournament final over Graham; lost to Wahoo McDaniel in October"),
            dict(ic="F", name="NWA Florida United States Tag Team Championship", count="1",
                 sub="With Jesse Barr, April to July 1985"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Rude always had a mouthpiece or a crew behind him. Two of his groups have their own '
              'pages: <a class="opp-link" href="/factions/d-generation-x/">D-Generation X</a> and '
              'the <a class="opp-link" href="/factions/nwo/">nWo</a>. His 1997 run also took him '
              'through <a class="opp-link" href="/promotions/ecw/">ECW</a>. In the Dangerous '
              'Alliance he stood beside a young '
              '<a class="opp-link" href="/wrestlers/stunning-steve-austin/">Stunning Steve Austin</a>.'),
        cards=[
            dict(era="Crockett &middot; 1986&ndash;1987",
                 name="The Awesome Twosome",
                 members="Rick Rude, Manny Fernandez, with Paul Jones",
                 desc=("They beat the Rock 'n' Roll Express for the NWA World Tag Team titles on "
                       "December 6, 1986, and defended against them and the Road Warriors. The "
                       "reign ended when Rude left for the WWF.")),
            dict(era="WWF &middot; 1987&ndash;1990",
                 name="The Heenan Family",
                 members="Bobby Heenan's stable",
                 desc=("Rude debuted under Bobby Heenan on July 15, 1987. Heenan chose Cheryl Roberts "
                       "from the crowd in 1988 and held the Warrior's leg at WrestleMania V.")),
            dict(era="WCW &middot; 1991&ndash;1992",
                 name="The Dangerous Alliance",
                 members="Paul E. Dangerously with Rick Rude, Arn Anderson, Bobby Eaton, Larry Zbyszko, Madusa and Stunning " + SA,
                 desc=("Announced after Clash of the Champions XVII in November 1991. Rude was its US "
                       "champion. It lost WarGames on May 17, 1992, and broke up by late 1992 when "
                       "Dangerously left WCW.")),
            dict(era="WWF &middot; 1997",
                 name="D-Generation X",
                 members="Shawn Michaels, Triple H, Chyna, with Rick Rude",
                 desc=("He joined on August 11, 1997 as the group's insurance policy and stayed at "
                       "ringside. He never wrestled for DX and left after Montreal.")),
            dict(era="WCW &middot; 1997&ndash;1998",
                 name="New World Order",
                 members="Rick Rude as manager of Curt Hennig",
                 desc=("He arrived on November 17, 1997, sided briefly with the Wolfpac in May 1998, "
                       "and turned on Konnan at the Great American Bash to join nWo Hollywood. He "
                       "was the first man in both DX and the nWo.")),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Five looks across fifteen years, from a TV jobber to the man on two networks in one night.",
        cards=[
            dict(mono="RR", era="1982&ndash;1984", name="Ricky Rood",
                 desc=("His own name, as a babyface who lost on TV in Vancouver, Georgia and "
                       "Memphis. He debuted on WCW Saturday Night on May 28, 1983, beating Pat Rose.")),
            dict(mono="RV", era="1984&ndash;1997", name="Ravishing Rick Rude",
                 desc=("Named by Jerry Jarrett in Memphis. The robe, the hip swivel, the airbrushed "
                       "tights, and the Rude Awakening neckbreaker. It carried him through World "
                       "Class, the WWF and WCW.")),
            dict(mono="HP", era="WCW &middot; 1991", name="The Halloween Phantom",
                 desc=("A masked man who beat Tom Zenk at Halloween Havoc on October 27, 1991, and "
                       "was unmasked as Rude by Paul E. Dangerously.")),
            dict(mono="IP", era="WWF &middot; 1997", name="The Insurance Policy",
                 desc=("Bearded and in a suit, the hired muscle at DX's side from August 1997. He "
                       "did not wrestle.")),
            dict(mono="NW", era="WCW &middot; 1997&ndash;1999", name="nWo Rude",
                 desc=("Clean-shaven except the mustache, managing Curt Hennig. His last appearance "
                       "for WCW was in April 1999.")),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From St. Peter, Minnesota, to WrestleMania V, to Raw and Nitro in one night.",
        rows=[
            dict(year="1982", title="Debut as Ricky Rood",
                 desc="Trained by Eddie Sharkey. Starts on the Vancouver NWA circuit."),
            dict(year="1984", title="Ravishing in Memphis",
                 desc="Becomes Ravishing Rick Rude under Jimmy Hart. Moves to Florida in December."),
            dict(year="1985", title="Florida and World Class",
                 desc=("Wins the Southern title on January 16 and again on July 20. Debuts in World "
                       "Class on October 18 and wins its American title on November 4.")),
            dict(year="1986", title="World champion, then tag champion",
                 desc=("World Class's first world champion. Loses to Chris Adams on July 4. Wins the "
                       "NWA World Tag Team titles with Manny Fernandez on December 6.")),
            dict(year="1987", title="WWF debut",
                 desc=("Debuts on July 15 with Bobby Heenan. Beats Paul Orndorff at Madison Square "
                       "Garden on November 24. Wins a Slammy Award.")),
            dict(year="1988", title="Jake Roberts",
                 desc=("Challenges Hulk Hogan in Boston on January 9. Draws Roberts at WrestleMania "
                       "IV, wears the Cheryl Roberts tights at SummerSlam, and loses to Roberts twice.")),
            dict(year="1989", title="Intercontinental Champion",
                 desc=("Wins the title from the Ultimate Warrior at WrestleMania V on April 2 and "
                       "loses it at SummerSlam on August 28. Feuds with Roddy Piper.")),
            dict(year="1990", title="The cage, then the exit",
                 desc=("Beats Jimmy Snuka at WrestleMania VI. Loses a WWF title cage match to the "
                       "Warrior at SummerSlam on August 27. Suspended on October 28 and leaves.")),
            dict(year="1991", title="The Phantom and the US title",
                 desc=("Tours All Japan in July. Returns to WCW masked on October 27 and beats Sting "
                       "for the US title on November 19.")),
            dict(year="1992", title="The Dangerous Alliance",
                 desc=("Beats Steamboat at SuperBrawl II, loses WarGames on May 17 and the Iron Man "
                       "match on June 20. Vacates the US title on December 1 with a neck injury.")),
            dict(year="1993", title="Fall Brawl",
                 desc=("Draws Dustin Rhodes in an Iron Man match on July 18. Beats Ric Flair on "
                       "September 19 for the title that becomes the International World title.")),
            dict(year="1994", title="Three reigns and the injury",
                 desc=("Trades the title with Hiroshi Hase in Japan, loses it to Sting on April 17, "
                       "and beats Sting in Fukuoka on May 1. The back injury from that match ends "
                       "his career.")),
            dict(year="1997", title="ECW, DX, and November 17",
                 desc=("Appears in ECW from January 11. Joins DX on August 11. On November 17 he is "
                       "live on Nitro and on a taped Raw.")),
            dict(year="1998", title="The nWo",
                 desc="Manages Curt Hennig and joins nWo Hollywood after the Great American Bash."),
            dict(year="1999", title="April 20",
                 desc="Dies at 40, of heart failure according to the AP. He was training for a ring return."),
            dict(year="2017", title="WWE Hall of Fame",
                 desc="Inducted by Ricky Steamboat in Orlando on March 31. His family accepts."),
            dict(year="2022", title="Memphis Wrestling Hall of Fame",
                 desc="Inducted in the Class of 2022."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he made look like heroes, and the ones who got even.",
        cards=[
            dict(name="Jake Roberts",
                 desc=("The Cheryl Roberts angle of 1988. A draw at WrestleMania IV, the tights at "
                       "SummerSlam, a loss at Madison Square Garden on October 24, and a DDT pin at "
                       "Survivor Series.")),
            dict(name="Ultimate Warrior",
                 desc=("The posedown at the Royal Rumble 1989, the Intercontinental title won at "
                       "WrestleMania V and lost at SummerSlam, and the WWF title cage match at "
                       "SummerSlam 1990.")),
            dict(name="Ricky Steamboat",
                 desc=("Rude beat him at SuperBrawl II and lost the 30-minute Iron Man match at Beach "
                       "Blast 1992, 4 falls to 3. In 2017 Steamboat inducted him into the Hall of "
                       "Fame.")),
            dict(name="Sting",
                 desc=("Rude took the US title from him in 1991. They traded the International World "
                       "title in 1994, and the Fukuoka match on May 1 ended Rude's career.")),
            dict(name="Ric Flair",
                 desc=("Rude beat him with brass knuckles at Fall Brawl 1993 and kept the title "
                       "against him by DQ at Halloween Havoc.")),
            dict(name="Roddy Piper",
                 desc=("Piper cost him the Intercontinental title at SummerSlam 1989. They were both "
                       "counted out at Survivor Series, and Piper won their cage match at the "
                       "Garden on December 28.")),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Memory",
        lead="Games and the Hall of Fame night. Verified entries only.",
        rows=[
            dict(when="Late 1980s", title="MicroLeague Wrestling and WrestleMania Challenge", kind="Games",
                 desc=("The SmackDown Hotel lists MicroLeague Wrestling as his first video game and "
                       "WrestleMania Challenge on the NES among his early ones.")),
            dict(when="1990s", title="WCW games", kind="Games",
                 desc="Playable in WCW SuperBrawl Wrestling, WCW Main Event, WCW Nitro and WCW/nWo Thunder."),
            dict(when="2007", title="SmackDown vs. Raw 2008", kind="Game",
                 desc="His first game in the WWE main series."),
            dict(when="2013", title="WWE 2K14", kind="Game",
                 desc="Downloadable in the WWE Legends and Creations Pack."),
            dict(when="2017", title="WWE Hall of Fame", kind="Ceremony",
                 desc=("March 31, 2017, Amway Center, Orlando. Ricky Steamboat inducted him; "
                       "Michelle, Merissa and Richard Jr. accepted.")),
            dict(when="2026", title="WWE 2K26", kind="Game",
                 desc="A Legend, earned at Tier 8 of the free track of Ringside Pass 1."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The honors and firsts the sources support.",
        stats=[
            ("378", "Days as US Champion"),
            ("5.0", "WarGames 1992"),
            ("2",   "Halls of fame"),
        ],
        rows=[
            dict(name="Raw and Nitro on the same night",
                 sub=("November 17, 1997: live on Nitro, then on a Raw taped the week before. Sports "
                      "Illustrated calls him the first to appear on both on one night.")),
            dict(name="First man in DX and the nWo",
                 sub="DX's insurance policy in 1997, then the nWo's from November 1997."),
            dict(name="World Class's first world champion",
                 sub="He held the American title when it became the WCWA world title in February 1986."),
            dict(name="Ended the Warrior's pinfall streak",
                 sub="WrestleMania V was the Ultimate Warrior's first pinfall loss in the WWF."),
            dict(name="Five-star WarGames",
                 sub="Dave Meltzer rated the WrestleWar 1992 WarGames match five stars."),
            dict(name="Most hated, best heel",
                 sub=("PWI Most Hated Wrestler of 1992 and No. 4 in the 1992 PWI 500. Wrestling "
                      "Observer Best Heel, 1992.")),
            dict(name="Halls of fame",
                 sub="WWE Hall of Fame (2017). Memphis Wrestling Hall of Fame (2022)."),
        ],
        footnote=("No career win-loss total is published because none can be verified. WCW "
                  "recognized two International World reigns; WWE recognizes three."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Rick_Rude"),
        dict(k="WWE.com", v="Superstar profile", href="https://www.wwe.com/superstars/rick-rude"),
        dict(k="WWE.com", v="Hall of Fame 2017", href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2017/article/ravishing-rick-rude"),
        dict(k="Wikipedia", v="WrestleMania V", href="https://en.wikipedia.org/wiki/WrestleMania_V"),
        dict(k="Wikipedia", v="Beach Blast 1992", href="https://en.wikipedia.org/wiki/Beach_Blast_(1992)"),
        dict(k="Wikipedia", v="WCW International World title", href="https://en.wikipedia.org/wiki/WCW_International_World_Heavyweight_Championship"),
        dict(k="Sports Illustrated", v="Raw and Nitro, November 17, 1997",
             href="https://www.si.com/fannation/wrestling/features/wwe-rewind-rick-rude-pulls-double-duty-and-bret-hart-screwed-bret-hart"),
        dict(k="CBS Sports", v="Hall of Fame announcement, 2017",
             href="https://www.cbssports.com/general/news/rick-rude-announced-as-sixth-inductee-into-wwe-hall-of-fames-2017-class"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How did Rick Rude die?",
            a=("He died on <b>April 20, 1999</b>, in the Atlanta area. He was 40. The Associated Press "
               "reported the cause as heart failure. He had been in poor health since his 1994 back "
               "injury and was training for a return to the ring."),
            q_ld="How did Rick Rude die?",
            a_ld=("Rick Rude died on April 20, 1999, in the Atlanta area, at the age of 40. The "
                  "Associated Press reported the cause as heart failure.")),
        dict(
            q="How did Rick Rude win the Intercontinental Championship?",
            a=("At WrestleMania V on April 2, 1989, in Atlantic City. As the Ultimate Warrior was "
               "suplexed back into the ring, Bobby Heenan held his leg from outside, and Rude pinned "
               "him at 9:36. It was the Warrior&rsquo;s first pinfall loss in the WWF. The Warrior won "
               "it back at SummerSlam on August 28, 1989."),
            q_ld="How did Rick Rude win the Intercontinental Championship?",
            a_ld=("Rick Rude beat the Ultimate Warrior for the WWF Intercontinental Championship at "
                  "WrestleMania V on April 2, 1989, after Bobby Heenan held the Warrior's leg. The "
                  "Warrior regained it at SummerSlam on August 28, 1989.")),
        dict(
            q="Did Rick Rude really appear on Raw and Nitro on the same night?",
            a=("Yes, on November 17, 1997. He opened Nitro in Cincinnati with the nWo, clean-shaven "
               "except for his mustache. About an hour later Raw aired an episode taped the week "
               "before, and there he stood with a full beard beside D-Generation X. He also appeared "
               "on ECW television that weekend."),
            q_ld="Did Rick Rude appear on Raw and Nitro on the same night?",
            a_ld=("Yes. On November 17, 1997, Rick Rude appeared live on WCW Monday Nitro with the "
                  "nWo and, about an hour later, on a WWF Raw episode taped the week before, where he "
                  "wore a full beard.")),
        dict(
            q="Was Rick Rude in D-Generation X?",
            a=("Yes, as its &ldquo;insurance policy&rdquo; from August 11, 1997. He stood at ringside "
               "with Shawn Michaels and Triple H and never wrestled for the group. He left after the "
               "Montreal Screwjob in November 1997 and joined the nWo, the first man to be in both."),
            q_ld="Was Rick Rude in D-Generation X?",
            a_ld=("Yes. Rick Rude joined D-Generation X as its insurance policy on August 11, 1997, "
                  "did not wrestle for the group, and left after the Montreal Screwjob to join the "
                  "nWo in WCW.")),
        dict(
            q="Who inducted Rick Rude into the WWE Hall of Fame?",
            a=("Ricky Steamboat, on March 31, 2017, at the Amway Center in Orlando. His widow Michelle, "
               "daughter Merissa and son Richard Jr. accepted. The old version of this page said his "
               "son inducted him. That was wrong."),
            q_ld="Who inducted Rick Rude into the WWE Hall of Fame?",
            a_ld=("Ricky Steamboat inducted Rick Rude into the WWE Hall of Fame on March 31, 2017, in "
                  "Orlando. His widow Michelle and his children Merissa and Richard Jr. accepted.")),
        dict(
            q="What was the Rick Rude and Ricky Steamboat Iron Man match?",
            a=("A 30-minute Iron Man match at Beach Blast on June 20, 1992, in Mobile, Alabama, with "
               "Paul E. Dangerously and Madusa banned from ringside. Steamboat won four falls to "
               "three. A year later Rude had another Iron Man match at Beach Blast, a 1&ndash;1 draw "
               "with Dustin Rhodes."),
            q_ld="What was the Rick Rude vs Ricky Steamboat Iron Man match?",
            a_ld=("At WCW Beach Blast on June 20, 1992, Ricky Steamboat beat Rick Rude four falls to "
                  "three in a 30-minute Iron Man match.")),
        dict(
            q="What happened between Rick Rude and Jake Roberts?",
            a=("In 1988 Bobby Heenan picked Cheryl Roberts out of the crowd for Rude. She slapped him. "
               "Rude then wore tights printed with her image, including at SummerSlam 1988. Rude and "
               "Roberts drew at WrestleMania IV, and Roberts beat him at Madison Square Garden and at "
               "Survivor Series 1988."),
            q_ld="What happened between Rick Rude and Jake Roberts?",
            a_ld=("In 1988 Rick Rude targeted Jake Roberts' wife Cheryl and wore tights with her image. "
                  "They drew at WrestleMania IV, and Roberts beat him at Madison Square Garden and at "
                  "Survivor Series 1988.")),
        dict(
            q="Was Rick Rude ever a world champion?",
            a=("Yes, outside the WWF. He was World Class&rsquo;s first world champion in 1986, and in "
               "WCW he held the International World Heavyweight title three times in 1993 and 1994. "
               "WCW recognized two of those reigns. He also beat NWA champion Masahiro Chono by DQ at "
               "Halloween Havoc 1992, which did not change the title."),
            q_ld="Was Rick Rude ever a world champion?",
            a_ld=("Yes. Rick Rude was the first WCWA World Heavyweight Champion in World Class in "
                  "1986 and held the WCW International World Heavyweight title three times in 1993 "
                  "and 1994, two of them recognized by WCW.")),
        dict(
            q="How did Rick Rude&rsquo;s career end?",
            a=("With a back injury in his May 1, 1994 match against Sting in Fukuoka, Japan. He was "
               "replaced at Slamboree on May 22 and never returned to full-time wrestling. He "
               "collected on a Lloyd&rsquo;s of London insurance policy, then returned in 1997 in "
               "non-wrestling roles, plus one ECW cage match."),
            q_ld="How did Rick Rude's career end?",
            a_ld=("Rick Rude suffered a career-ending back injury in a match against Sting in "
                  "Fukuoka, Japan, on May 1, 1994.")),
        dict(
            q="What was Rick Rude&rsquo;s finishing move?",
            a=("The Rude Awakening, a neckbreaker. His 1988 match with Jake Roberts at Madison Square "
               "Garden was billed as Rude Awakening vs DDT."),
            q_ld="What was Rick Rude's finishing move?",
            a_ld="Rick Rude's finishing move was the Rude Awakening, a neckbreaker."),
        dict(
            q="Did Rick Rude wrestle in ECW?",
            a=("Yes, in 1997. He appeared masked at House Party on January 11, feuded with Shane "
               "Douglas, did commentary, and wrestled the Heat Wave cage main event on July 19, where "
               "he turned on Tommy Dreamer and The Sandman."),
            q_ld="Did Rick Rude wrestle in ECW?",
            a_ld=("Yes. Rick Rude appeared in ECW in 1997, debuting masked at House Party on January "
                  "11 and turning on Tommy Dreamer and The Sandman in the Heat Wave cage match on "
                  "July 19, 1997.")),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Richard Erwin Rood"),
        dict(label="Born", value="December 7, 1958", sub="St. Peter, Minnesota"),
        dict(label="Died", value="April 20, 1999",
             sub="Atlanta area, Georgia &middot; age 40 &middot; heart failure, per the AP"),
        dict(label="Billed from", value="Robbinsdale, Minnesota"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="billed"),
        dict(label="Weight", value="252 lb", sub="billed"),
        dict(label="Debut", value="1982", sub="as Ricky Rood, Vancouver"),
        dict(label="Trained by", value="Eddie Sharkey"),
        dict(label="Managers", value="Jimmy Hart &middot; Bobby Heenan",
             sub="also Percy Pringle, Paul Jones and Paul E. Dangerously"),
        dict(label="Finisher", value="Rude Awakening", sub="neckbreaker"),
        dict(label="Family", value="Wife Michelle, married 1988",
             sub="children Richard Jr., Merissa and Colton"),
        dict(label="Hall of Fame", value="WWE, 2017", sub="inducted by Ricky Steamboat &middot; Memphis, 2022"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1958-12-07",
    bornplace="St. Peter, Minnesota, U.S.",
    nationality="United States",
    height_cm=191,
    weight_kg=114,
    ld=dict(
        alternateName=["Richard Erwin Rood", "Ravishing Rick Rude", "Ricky Rood",
                       "The Halloween Phantom"],
        deathDate="1999-04-20",
        deathPlace="Atlanta area, Georgia",
        award=["WCW International World Heavyweight Championship (3 reigns)",
               "WCW United States Heavyweight Championship (1 reign)",
               "WWF Intercontinental Heavyweight Championship (1 reign)",
               "WCWA World Heavyweight Championship (1 reign)",
               "NWA World Tag Team Championship, Mid-Atlantic (1 reign, with Manny Fernandez)",
               "PWI Most Hated Wrestler of the Year (1992)",
               "Wrestling Observer Best Heel (1992)",
               "WWE Hall of Fame (2017)"],
        knowsAbout=["Professional wrestling", "WWF", "World Championship Wrestling",
                    "World Class Championship Wrestling", "The Dangerous Alliance",
                    "D-Generation X"],
        description=("Rick Rude, born Richard Erwin Rood in St. Peter, Minnesota, was an American "
                     "professional wrestler. He was World Class's first world champion, won the WWF "
                     "Intercontinental Championship from the Ultimate Warrior at WrestleMania V in "
                     "1989, held the WCW United States title for 378 days and the WCW International "
                     "World Heavyweight title three times, and on November 17, 1997 appeared on both "
                     "WWF Raw and WCW Nitro. He died on April 20, 1999, at 40, and was inducted into "
                     "the WWE Hall of Fame in 2017."),
        sameAs=["https://en.wikipedia.org/wiki/Rick_Rude",
                "https://www.wwe.com/superstars/rick-rude"],
    ),
)
