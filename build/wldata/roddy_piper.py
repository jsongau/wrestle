# -*- coding: utf-8 -*-
"""Roddy Piper - dossier data.

Built from data/roddy-piper.md (web-verified November 9, 2026). Sources: Wikipedia (Roddy Piper;
List of WWE United States Champions; WWE Hall of Fame; They Live; the event pages for Starrcade
'83, The War to Settle the Score, WrestleMania I, 2, III, VI, VIII, XII and 25, Royal Rumble 1992,
King of the Ring 1994, Cyber Sunday 2006, Halloween Havoc 1996 and 1997, Starrcade 1996,
SuperBrawl VII and IX, Bash at the Beach 1997, The Great American Bash 1999), Online World of
Wrestling (territorial title dates), the Manitoba Historical Society, PWTorch, Ring the Damn
Bell, WWE.com, Wrestleview, Wrestling Inc, Sports Illustrated, ABC/ESPN, Bangor Daily News and
SEScoops.

Memorial page. Piper died July 31, 2015, at 61. The death is stated plainly with the cause his
death certificate listed (as reported); the status line describes legacy only.

Harvest audit: the old ~625-word page carried a fabricated 489-312 record and method breakdown,
a wrong birth date (January 17; it is April 17), WrestleMania II "vs Hogan" (it was Mr. T),
WrestleMania VIII as a Piper win (he lost the IC title to Bret Hart), a nonexistent WrestleMania
IX match, a "WCW Television Championship" (it was the WCW United States title), They Live dated
1989 (1988), Piper "managing" Orndorff at WrestleMania I (he wrestled), and a claim that Randy
Savage died months before him (Savage died in 2011). All corrected or removed.

Disputes carried in the copy (see the .md for the flags):
  * Height: billed 6'2" (Wikipedia) vs 6'0" (Online World of Wrestling). Both printed.
  * Debut year: 1969 (Wikipedia infobox) vs "around age 20" (Manitoba Historical Society).
    Printed as "early 1970s".
  * Coconut segment date: taped March 28, 1984, aired June 1984 (Ring the Damn Bell); WWE.com
    says "spring 1984".
  * Date of death: first reports said Thursday night (July 30); records say July 31.
  * Championship total: "34" (Wikipedia lead) is not independently counted and is not printed.
  * NWA Americas Tag Team: 5 reigns (Wikipedia) vs 6 listed wins (OWW). Printed as 5.
  * Mid-Atlantic Heavyweight and Television reigns rest on one source (OWW).

Deliberate omissions:
  * No career win-loss total. None is published or verifiable.
  * No walk-out theme band. No entrance-theme track and streaming link could be verified.
  * No social links or pulse. He died in 2015.
  * No Meltzer star ratings. None verified; the signature cards show a dash.
"""

ROWS = [
    # ----------------------------------------------------------- territories (NWA)
    dict(result="W", date="1976-03-12", promo="NWA", landmark=True,
         event="NWA Hollywood, Los Angeles", opponent="Chavo Guerrero",
         stip="Singles. First of five Americas title reigns", title="NWA Americas Heavyweight Championship"),
    dict(result="W", date="1977-04-13", promo="NWA",
         event="NWA Hollywood", opponent="Chavo Guerrero",
         stip="Singles", title="NWA World Light Heavyweight Championship"),
    dict(result="W", date="1978-09-29", promo="NWA",
         event="NWA Hollywood, Los Angeles", opponent="Chavo Guerrero",
         stip="Singles. Fifth and final Americas reign", title="NWA Americas Heavyweight Championship"),
    dict(result="W", date="1979-02-17", promo="NWA",
         event="Pacific Northwest Wrestling, Portland", opponent="Jonathan Boyd",
         stip="Singles. First Pacific Northwest reign", title="NWA Pacific Northwest Heavyweight Championship"),
    dict(result="W", date="1980-03-01", promo="NWA",
         event="Pacific Northwest Wrestling, Portland", opponent="Luke Williams",
         stip="Hair vs hair", title=""),
    dict(result="W", date="1980-09-04", promo="NWA",
         event="Pacific Northwest Wrestling, Portland", opponent="Buddy Rose",
         stip="Singles. Second Pacific Northwest reign", title="NWA Pacific Northwest Heavyweight Championship"),
    dict(result="W", date="1980-11-01", promo="NWA",
         event="Mid-Atlantic Championship Wrestling", opponent="Paul Jones",
         stip="Tournament final", title="NWA Mid-Atlantic Television Championship"),
    dict(result="W", date="1981-01-27", promo="NWA", landmark=True,
         event="Mid-Atlantic house show, Raleigh", opponent="Ric Flair",
         stip="Singles. First U.S. title reign, 193 days", title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1982-07-07", promo="NWA",
         event="Mid-Atlantic Championship Wrestling", opponent="Jack Brisco",
         stip="Singles", title="NWA Mid-Atlantic Heavyweight Championship"),
    dict(result="W", date="1983-04-16", promo="NWA",
         event="Mid-Atlantic house show, Greensboro", opponent="Greg Valentine",
         stip="Singles. Second U.S. title reign, 14 days", title="NWA United States Heavyweight Championship"),
    dict(result="L", date="1983-05-01", promo="NWA",
         event="Mid-Atlantic Championship Wrestling", opponent="Greg Valentine",
         stip="Referee stopped it over a cut near Piper's left ear", title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1983-11-24", promo="NWA", landmark=True,
         event="Starrcade '83, Greensboro", opponent="Greg Valentine",
         stip="Dog collar match, 16:08. Non-title, before 15,447", title=""),
    # ------------------------------------------------------------------- WWF / WWE
    dict(result="W", date="1979-01-22", promo="WWE",
         event="Madison Square Garden", opponent="Frankie Williams",
         stip="Singles. First WWF match", title=""),
    dict(result="L", date="1985-02-18", promo="WWE", landmark=True,
         event="The War to Settle the Score, MTV", opponent="Hulk Hogan",
         stip="Singles. Lost by DQ after Orndorff and Orton interfered", title="WWF Championship"),
    dict(result="L", date="1985-03-31", promo="WWE", type="tag", landmark=True,
         event="WrestleMania I, Madison Square Garden", opponent="Hulk Hogan & Mr. T",
         stip="Tag with Paul Orndorff, 13:34. Orndorff pinned; Muhammad Ali refereed outside", title=""),
    dict(result="L", date="1986-02-08", promo="WWE",
         event="Boston Garden", opponent="Bruno Sammartino",
         stip="Steel cage", title=""),
    dict(result="L", date="1986-04-07", promo="WWE",
         event="WrestleMania 2, Uniondale", opponent="Mr. T",
         stip="Boxing match. DQ in round four for a bodyslam", title=""),
    dict(result="W", date="1987-03-29", promo="WWE", landmark=True,
         event="WrestleMania III, Pontiac Silverdome", opponent="Adrian Adonis",
         stip="Hair vs hair, submission, 6:33. Billed as his retirement match", title=""),
    dict(result="D", date="1990-04-01", promo="WWE",
         event="WrestleMania VI, SkyDome", opponent="Bad News Brown",
         stip="Double count-out, 6:48", title=""),
    dict(result="W", date="1992-01-19", promo="WWE", landmark=True,
         event="Royal Rumble, Albany", opponent="The Mountie",
         stip="Submission, 5:21. His only WWF singles title", title="WWF Intercontinental Championship"),
    dict(result="L", date="1992-04-05", promo="WWE", landmark=True,
         event="WrestleMania VIII, Hoosier Dome", opponent="Bret Hart",
         stip="13:51. Hart reversed the sleeper into a pin", title="WWF Intercontinental Championship"),
    dict(result="W", date="1994-06-19", promo="WWE",
         event="King of the Ring, Baltimore", opponent="Jerry Lawler",
         stip="Singles, 12:30", title=""),
    dict(result="W", date="1996-03-31", promo="WWE",
         event="WrestleMania XII, Anaheim", opponent="Goldust",
         stip="Hollywood Backlot Brawl, 16:47", title=""),
    dict(result="W", date="2006-11-05", promo="WWE", type="tag", landmark=True,
         event="Cyber Sunday, Cincinnati", opponent="Spirit Squad (Kenny & Mikey)",
         stip="Tag with Ric Flair, 6:55. Fans voted Piper in as Flair's partner", title="World Tag Team Championship"),
    dict(result="L", date="2006-11-13", promo="WWE", type="tag",
         event="Raw, Manchester, England", opponent="Edge & Randy Orton",
         stip="Piper was attacked before the bell; Flair defended alone", title="World Tag Team Championship"),
    dict(result="L", date="2009-04-05", promo="WWE", type="tag", landmark=True,
         event="WrestleMania 25, Houston", opponent="Chris Jericho",
         stip="3-on-1 handicap elimination with Jimmy Snuka and Ricky Steamboat, 8:33", title=""),
    dict(result="W", date="2011-06-13", promo="WWE",
         event="Raw", opponent="The Miz",
         stip="Piper's Pit match, Alex Riley refereeing. His last WWE match", title=""),
    # ------------------------------------------------------------------------- WCW
    dict(result="W", date="1996-12-29", promo="WCW", landmark=True,
         event="Starrcade, Nashville", opponent="Hollywood Hogan",
         stip="Non-title main event, 15:27. Sleeper", title=""),
    dict(result="L", date="1997-02-23", promo="WCW", landmark=True,
         event="SuperBrawl VII, Cow Palace", opponent="Hollywood Hogan",
         stip="10:59. Restarted after a sleeper; Randy Savage passed Hogan brass knuckles",
         title="WCW World Heavyweight Championship"),
    dict(result="W", date="1997-07-13", promo="WCW",
         event="Bash at the Beach, Daytona Beach", opponent="Ric Flair",
         stip="Sleeper, 13:26", title=""),
    dict(result="W", date="1997-10-26", promo="WCW",
         event="Halloween Havoc, Las Vegas", opponent="Hollywood Hogan",
         stip="Steel cage, sleeper, 13:37. Non-title", title=""),
    dict(result="W", date="1999-02-08", promo="WCW", landmark=True,
         event="Nitro, Buffalo", opponent="Bret Hart",
         stip="Singles. Third U.S. title reign, eighteen years after his first",
         title="WCW United States Heavyweight Championship"),
    dict(result="L", date="1999-02-21", promo="WCW",
         event="SuperBrawl IX, Oakland", opponent="Scott Hall",
         stip="Singles, 8:21", title="WCW United States Heavyweight Championship"),
    dict(result="L", date="1999-06-13", promo="WCW",
         event="The Great American Bash, Baltimore", opponent="Ric Flair",
         stip="DQ, 8:16. The WCW presidency went back to Flair", title=""),
]

DATA = dict(
    slug="roddy-piper",
    name="Roddy Piper",
    realname="Roderick George Toombs",
    epithet="Hot Rod",
    hook="Piper's Pit, WrestleMania I & the Record",
    art="roddy-piper",

    meta_desc=("Roddy Piper headlined the first WrestleMania, built Piper's Pit, won the 1992 "
               "Intercontinental title and three U.S. titles, beat Hogan at Starrcade 1996 and starred in "
               "They Live. Sourced record, titles, territories and career."),
    og_desc=("Rowdy Roddy Piper: the Olympic Auditorium, the Starrcade '83 dog collar match, Piper's Pit, "
             "the first WrestleMania main event, They Live and the 2005 Hall of Fame."),
    tw_desc="Roddy Piper: Piper's Pit, WrestleMania I, the 1992 IC title and They Live. 1954-2015.",

    # ---------------------------------------------------------------- identity bar
    debut_label="BORN",
    debut_year="1954",
    height_imp="6&#8242;2&#8243;",
    weight_lb="230",
    vitals_tagline="Just when they think they have the answers",
    support_note="Merch &middot; Games &middot; Watch",
    sp_items=[
        dict(ic="RP", title="WWE Shop", sub="Legacy merchandise · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="2K", title="WWE 2K", sub="Playable legend in the 2K series",
             tag="Play", href="https://wwe.2k.com/"),
        dict(ic="TL", title="They Live (1988)", sub="John Carpenter's film, Piper as Nada",
             tag="Read", href="https://en.wikipedia.org/wiki/They_Live"),
        dict(ic="W", title="Biography", sub="Wikipedia", tag="Visit", charity=True,
             href="https://en.wikipedia.org/wiki/Roddy_Piper"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Rowdy &middot; Piper's Pit &middot; Hall of Fame 2005 &middot; the first WrestleMania main event",
    hero_tag="Saskatoon, Saskatchewan &middot; billed from Glasgow &middot; <em>Los Angeles &middot; Portland "
             "&middot; Georgia &middot; Mid-Atlantic &middot; WWF &middot; WCW &middot; 1970s&ndash;2011</em>",
    now_label="1954&ndash;2015",
    now_bold="Died July 31, 2015, at 61",
    now_tail=(" &middot; in his sleep at home in Hollywood &middot; WWE Hall of Fame 2005, inducted by Ric "
              "Flair &middot; a bronze statue at WrestleMania Axxess in 2019"),
    hstats=[
        dict(value="1985", x=False, label="First WrestleMania Main Event"),
        dict(value="3",    x=True,  label="U.S. Title Reigns"),
        dict(value="5",    x=True,  label="Americas Titles"),
        dict(value="2005", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From the Olympic Auditorium to the first WrestleMania",
    vlabel="Born 1954 &middot; Saskatoon, Saskatchewan",
    mono="RP",

    # ---------------------------------------------------------------- 01 overview
    correction=1,
    overview=[
        "<b>Roddy Piper</b> was the villain the 1980s wrestling boom was built around. Hulk Hogan "
        "was the hero, but it was Piper's Pit, Piper's attack on Cyndi Lauper and Piper's mouth that "
        "gave the WWF's Rock 'n' Wrestling era its conflict. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">1985</span>'
        '<span class="pull-cap">the first WrestleMania, Madison Square Garden. Piper and Paul Orndorff in the main event</span></span>'
        "He main-evented The War to Settle the Score on MTV on February 18, 1985, and then the first "
        "WrestleMania on March 31, 1985, teaming with Paul Orndorff against Hogan and Mr. T at "
        "Madison Square Garden. Orndorff took the pin. Piper never did. He was born Roderick George "
        "Toombs in Saskatoon, Saskatchewan on April 17, 1954, grew up in Winnipeg, and died in his "
        "sleep at his home in Hollywood on July 31, 2015, at 61.",

        "He was billed from Glasgow, with a kilt and bagpipes, but Piper was Canadian. And for all "
        "the main events, he never held the WWF Championship. His only WWF singles title was the "
        "Intercontinental Championship, won from The Mountie at the Royal Rumble on January 19, "
        "1992, and lost to Bret Hart at WrestleMania VIII on April 5, 1992. The old line that he "
        "beat Hart that night is wrong. Hart reversed the sleeper into a pin, and Hart has said the "
        "match made his career. Piper's one other WWE title was the World Tag Team Championship, won "
        "with Ric Flair in 2006.",

        "The reputation was built in the territories. In Los Angeles he was a top villain by "
        "1975&ndash;76, the man who promised the Olympic Auditorium crowd their anthem on bagpipes "
        "and played &ldquo;La Cucaracha&rdquo; instead. He won the NWA Americas Heavyweight "
        "Championship five times, four of them from Chavo Guerrero. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">United States Heavyweight title reigns: 1981 and 1983 in the Mid-Atlantic, 1999 in WCW</span></span>'
        "Then came Portland, a run as a heel commentator in Georgia that turned him into a hero, "
        "and the Mid-Atlantic, where he took the United States Championship from Ric Flair on "
        "January 27, 1981. At Starrcade '83 on November 24, 1983, he beat Greg Valentine in a dog "
        "collar match. The feud cost him much of the hearing in his left ear.",

        "In the WWF from 1984 he made Piper's Pit the most dangerous set on television, cracking a "
        "coconut over Jimmy Snuka's head. He won a hair match over Adrian Adonis at WrestleMania III "
        "in 1987, billed as his retirement, then made They Live with John Carpenter (1988) and "
        "improvised its most quoted line. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig pull-fig--sm">1996</span>'
        '<span class="pull-cap">Starrcade, Nashville. Piper beats Hollywood Hogan with the sleeper in the main event</span></span>'
        "In WCW he beat Hollywood Hogan in the Starrcade 1996 main event and won a third U.S. title "
        "from Bret Hart in 1999. He went into the WWE Hall of Fame in 2005, inducted by Ric Flair, "
        "who called him the most gifted entertainer in the history of the business. He fought "
        "Hodgkin's lymphoma in 2006 and wrestled his last WWE match in 2011.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NWA", "WWE", "WCW"],
        promo_labels={"NWA": "Territories", "WWE": "WWF/WWE", "WCW": "WCW"},
        stats=[
            ("1&times;", "Intercontinental title"),
            ("3&times;", "U.S. titles"),
            ("1&times;", "World tag title"),
            ("5&times;", "Americas titles"),
            ("1985", "First WrestleMania"),
            ("2011", "Last WWE match"),
        ],
        lead=("Thirty-four documented bouts across thirty-five years, from the Los Angeles title wins of "
              "1976 to a Piper's Pit match on Raw in 2011. This is a highlight set, not a career count. "
              "No career win&ndash;loss total is published because none was verified. Territorial rows "
              "carry the NWA chip. Filter by match type, tap any column header to sort, and turn "
              "spoilers on to reveal results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the reputation rests on. No Dave Meltzer star rating was verified for "
                    "any of them in this pass. Where the rating column shows a dash, none is claimed."),
    signature=[
        dict(rating="&mdash;", event="Starrcade '83, Greensboro", opponent="Greg Valentine",
             stip="Dog collar match, the Mid-Atlantic blood feud"),
        dict(rating="&mdash;", event="WrestleMania I, Madison Square Garden", opponent="Hulk Hogan & Mr. T",
             stip="Tag with Paul Orndorff, the first WrestleMania main event"),
        dict(rating="&mdash;", event="WrestleMania VIII, Hoosier Dome", opponent="Bret Hart",
             stip="Intercontinental Championship, the match Hart says made his career"),
        dict(rating="&mdash;", event="Starrcade 1996, Nashville", opponent="Hollywood Hogan",
             stip="Non-title main event, a win eleven years in the making"),
    ],
    signature_count_word="four",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",  "WWF singles title"),
            ("3",  "U.S. title reigns"),
            ("5",  "Americas reigns"),
            ("0",  "World titles"),
        ],
        lead=("One WWF singles title, three U.S. titles across two promotions and eighteen years, and a "
              "territorial ledger that dwarfs both. Wikipedia's lead counts 34 championships. That total "
              "was not independently counted, so it is not printed as a stat."),
        rows=[
            dict(ic="IC", name="WWF Intercontinental Championship", count="1",
                 sub="January 19, 1992, Royal Rumble, Albany, over The Mountie by submission &middot; lost "
                     "to Bret Hart at WrestleMania VIII on April 5, 1992. His only WWF singles title"),
            dict(ic="TT", name="World Tag Team Championship (with Ric Flair)", count="1",
                 sub="November 5, 2006, Cyber Sunday, over the Spirit Squad, after fans voted him Flair's "
                     "partner &middot; lost to Edge and Randy Orton on Raw, November 13, 2006"),
            dict(ic="US", name="NWA / WCW United States Heavyweight Championship", count="3",
                 sub="January 27, 1981 over Ric Flair, 193 days &middot; April 16, 1983 over Greg "
                     "Valentine, 14 days &middot; February 8, 1999 on Nitro over Bret Hart, lost to "
                     "Scott Hall at SuperBrawl IX"),
            dict(ic="AM", name="NWA Americas Heavyweight Championship", count="5",
                 sub="Los Angeles, 1976&ndash;78 &middot; four reigns won from Chavo Guerrero, one from "
                     "Mando Guerrero"),
            dict(ic="AT", name="NWA Americas Tag Team Championship", count="5",
                 sub="With Crusher Verdu, Keith Franks, Pak Choo, Ron Bass and The Hangman &middot; one "
                     "listing counts a sixth reign, with Chavo Guerrero, so the count is disputed"),
            dict(ic="LH", name="NWA World Light Heavyweight Championship", count="1",
                 sub="April 13, 1977, over Chavo Guerrero"),
            dict(ic="PN", name="NWA Pacific Northwest Heavyweight Championship", count="2",
                 sub="February 17, 1979 over Jonathan Boyd &middot; September 4, 1980 over Buddy Rose"),
            dict(ic="PT", name="NWA Pacific Northwest Tag Team Championship", count="5",
                 sub="With Killer Tim Brooks, Rick Martel three times, and Mike Popovich"),
            dict(ic="MA", name="NWA Mid-Atlantic Heavyweight Championship", count="2",
                 sub="Wins over Ricky Steamboat (November 1, 1981) and Jack Brisco (July 7, 1982), dates "
                     "from a single title-history source"),
            dict(ic="TV", name="NWA Mid-Atlantic Television Championship", count="2",
                 sub="A November 1, 1980 tournament final over Paul Jones and a March 27, 1983 win over "
                     "Dick Slater, from a single title-history source"),
            dict(ic="AT", name="NWA American Tag Team Championship", count="1",
                 sub="World Class Championship Wrestling, Dallas, with Bulldog Brower"),
        ],
    ),

    # ---------------------------------------------------------------- 05 before WWE
    slot5=dict(
        id="before",
        lead="Ten years of territories before the WWF made him famous.",
        cards=[
            dict(era="Canada &amp; the circuit &middot; early 1970s",
                 name="Winnipeg to the undercard",
                 members="Trained by Gene LeBell, Leo Garibaldi, Tony Condello, Joe Fiorino, Stu Hart",
                 desc="He started for promoter Al Tomko in Manitoba as Roddy the Piper, in a kilt with "
                      "bagpipes, then lost matches for a living across the AWA, Central States, the "
                      "Maritimes, Houston and Dallas through 1975."),
            dict(era="Los Angeles &middot; 1975&ndash;78",
                 name="NWA Hollywood Wrestling",
                 members="Olympic Auditorium; feud with Chavo Guerrero",
                 desc="His first run as a top villain. He played La Cucaracha on the bagpipes for the "
                      "Olympic Auditorium crowd and won the Americas Heavyweight title five times, plus "
                      "five Americas tag reigns and an NWA World Light Heavyweight title."),
            dict(era="San Francisco &amp; Portland &middot; 1977&ndash;80",
                 name="Becoming Rowdy",
                 members="Feuds with the Guerreros, Buddy Rose, Jonathan Boyd; tag partner Rick Martel",
                 desc="San Francisco is where the Rowdy character took shape. In Don Owen's Portland "
                      "territory he won the Pacific Northwest Heavyweight title twice and the tag "
                      "titles five times, and took Luke Williams's hair on March 1, 1980."),
            dict(era="Georgia &middot; 1981&ndash;82",
                 name="The commentator who turned",
                 members="Georgia Championship Wrestling, alongside Gordon Solie",
                 desc="Hired as a heel color commentator, he ran in to protect Gordon Solie from Don "
                      "Muraco and Ole Anderson, and the audience turned him into a hero. PWI named him "
                      "Inspirational Wrestler of the Year in 1982."),
            dict(era="Mid-Atlantic &middot; 1980&ndash;83",
                 name="Jim Crockett Promotions",
                 members="Ric Flair, Greg Valentine, Jack Brisco, Ricky Steamboat",
                 desc="Two U.S. title reigns, the first taken from Ric Flair in 1981, Mid-Atlantic "
                      "heavyweight and TV titles, and the Starrcade '83 dog collar match with Greg "
                      "Valentine. Then the WWF called."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One name for most of it. The man under the kilt changed sides and jobs.",
        cards=[
            dict(mono="RP", era="Early 1970s", name="Roddy the Piper",
                 desc="The bagpipe gimmick that gave him his name. A ring announcer's line about "
                      "\"Roddy the piper\" stuck, and so did the kilt."),
            dict(mono="MC", era="1978", name="The Masked Canadian",
                 desc="A masked run in California and on New Japan's 1978 tour."),
            dict(mono="RR", era="1977&ndash;86", name="Rowdy Roddy Piper",
                 desc="The heel. Piper's Pit, the coconut, the Lauper attack, the first WrestleMania "
                      "main event. PWI's Most Hated Wrestler in 1984 and 1985, the Observer's Best Heel "
                      "both years."),
            dict(mono="HR", era="1986&ndash;2011", name="Hot Rod",
                 desc="The fan favorite. PWI's Most Popular Wrestler in 1986, the WrestleMania III "
                      "farewell, the 1992 Intercontinental title, the Starrcade 1996 win over Hogan."),
            dict(mono="CO", era="1996&ndash;99", name="The authority figure",
                 desc="Interim WWF President in January 1996, WCW Commissioner from September 8, "
                      "1997, and WCW president after beating Ric Flair for the job in 1999, until he "
                      "lost it back and became Flair's vice president."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Undercard jobber to WrestleMania headliner, then two decades as a legend who kept "
             "showing up.",
        rows=[
            dict(year="1954", title="Born in Saskatoon",
                 desc="Roderick George Toombs is born April 17, 1954. The family settles in Winnipeg, "
                      "where he wins an amateur wrestling tournament at Windsor Park Collegiate in 1971."),
            dict(year="1976", title="Champion in Los Angeles",
                 desc="Wins the NWA Americas Heavyweight Championship from Chavo Guerrero on March 12, "
                      "the first of five reigns in the Olympic Auditorium territory."),
            dict(year="1979", title="First WWF match",
                 desc="Beats Frankie Williams at Madison Square Garden on January 22, one of five Garden "
                      "matches that year, then wins the Pacific Northwest title in Portland."),
            dict(year="1981", title="United States Champion",
                 desc="Takes the U.S. title from Ric Flair on January 27 in Raleigh and holds it 193 "
                      "days. In Georgia, the commentator act turns him into a fan favorite."),
            dict(year="1983", title="The dog collar match",
                 desc="Regains the U.S. title from Greg Valentine on April 16, loses it back on May 1, "
                      "and beats him in a dog collar match at Starrcade '83 on November 24."),
            dict(year="1984", title="Piper's Pit",
                 desc="Arrives in the WWF full time. The interview set becomes his weapon, and the "
                      "coconut shot to Jimmy Snuka airs nationally that June."),
            dict(year="1985", title="The first WrestleMania",
                 desc="Loses to Hogan by DQ at The War to Settle the Score on MTV on February 18, then "
                      "headlines WrestleMania I with Paul Orndorff on March 31."),
            dict(year="1987", title="The farewell that wasn't",
                 desc="Beats Adrian Adonis in a hair match at WrestleMania III on March 29, billed as "
                      "his retirement, and leaves to act."),
            dict(year="1988", title="They Live",
                 desc="John Carpenter's film opens No. 1 on November 4 with Piper as Nada and Keith "
                      "David in a five-and-a-half-minute alley fight."),
            dict(year="1992", title="Intercontinental Champion",
                 desc="Wins the title from The Mountie at the Royal Rumble on January 19, then loses it "
                      "to Bret Hart at WrestleMania VIII on April 5."),
            dict(year="1996", title="WrestleMania XII, then WCW",
                 desc="Beats Goldust in the Hollywood Backlot Brawl on March 31, jumps to WCW, debuts at "
                      "Halloween Havoc on October 27, and beats Hollywood Hogan at Starrcade on "
                      "December 29."),
            dict(year="1999", title="Third U.S. title",
                 desc="Beats Bret Hart on Nitro on February 8 and loses the belt to Scott Hall at "
                      "SuperBrawl IX on February 21."),
            dict(year="2005", title="Hall of Fame",
                 desc="Inducted on April 2 at the Universal Amphitheatre in Los Angeles by Ric Flair."),
            dict(year="2006", title="Tag champion, then cancer",
                 desc="Wins the World Tag Team Championship with Flair at Cyber Sunday on November 5, "
                      "loses it on November 13, and announces a Hodgkin's lymphoma diagnosis on "
                      "November 27. Radiation ends January 15, 2007."),
            dict(year="2009", title="WrestleMania 25",
                 desc="Teams with Jimmy Snuka and Ricky Steamboat against Chris Jericho in a handicap "
                      "elimination match on April 5 in Houston. Jericho wins."),
            dict(year="2011", title="Last WWE match",
                 desc="Beats The Miz in a Piper's Pit match on Raw on June 13."),
            dict(year="2015", title="Death",
                 desc="Dies in his sleep at home in Hollywood on July 31, at 61. His death certificate, "
                      "as reported, listed cardiopulmonary arrest caused by hypertension. WWE holds a "
                      "ten-bell salute on Raw on August 3."),
            dict(year="2019", title="The statue",
                 desc="WWE unveils a bronze statue of Piper at WrestleMania Axxess."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="Who he went to war with.",
        cards=[
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="The rivalry that launched WrestleMania. Hogan beat him by DQ at The War to Settle "
                      "the Score and again in the WrestleMania I tag. Eleven years later in WCW, Piper "
                      "beat Hollywood Hogan in the Starrcade 1996 main event and again in a cage at "
                      "Halloween Havoc 1997, though Hogan kept the title at SuperBrawl VII."),
            dict(name="Greg Valentine",
                 desc="The Mid-Atlantic blood feud of 1983. They traded the U.S. title in April and May, "
                      "and Piper won the dog collar match at Starrcade '83. Piper lost much of the "
                      "hearing in his left ear in the feud."),
            dict(name="Jimmy Snuka",
                 desc="The coconut. Piper smashed one over Snuka's head on Piper's Pit in 1984, and "
                      "Snuka worked Hogan's corner at WrestleMania I. Twenty-five years later they were "
                      "partners against Chris Jericho at WrestleMania 25."),
            dict(name="Ric Flair", slug="ric-flair",
                 desc="Piper took the U.S. title from him in 1981, beat him at Bash at the Beach 1997, "
                      "and traded the WCW presidency with him in 1999. Flair inducted him into the Hall "
                      "of Fame in 2005, and they won the World Tag Team titles together in 2006."),
            dict(name="Bret Hart", slug="bret-hart",
                 desc="Hart took the Intercontinental title from him at WrestleMania VIII in 1992, a "
                      "match Hart says made his career. Piper refereed Hart's matches at WrestleMania "
                      "X and XI, and beat Hart for the WCW U.S. title on Nitro in 1999."),
            dict(name="Mr. T",
                 desc="The celebrity foil of the Rock 'n' Wrestling era. Mr. T was Hogan's partner at "
                      "WrestleMania I, and he beat Piper by DQ in the WrestleMania 2 boxing match."),
            dict(name="Chavo Guerrero",
                 desc="The Los Angeles rivalry. Piper took the Americas Heavyweight title from him four "
                      "times between 1976 and 1978, plus a World Light Heavyweight title in 1977."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Film, TV &amp; Media",
        lead="The wrestler John Carpenter called an underrated actor.",
        rows=[
            dict(when="1984&ndash;87", title="Piper's Pit", kind="TV",
                 desc="His WWF interview segment, the setting for the Jimmy Snuka coconut and the "
                      "template for the wrestling talk-show segment. He revived it into the 2010s."),
            dict(when="1985", title="The Wrestling Album", kind="Music",
                 desc="Recorded \"For Everybody\" for the WWF's album, and appeared in a Cyndi Lauper "
                      "music video during the Rock 'n' Wrestling crossover."),
            dict(when="1986&ndash;88", title="Body Slam and Hell Comes to Frogtown", kind="Film",
                 desc="Early film roles before and alongside his best-known one."),
            dict(when="1988", title="They Live", kind="Film",
                 desc="Lead role as Nada for John Carpenter. Piper improvised \"I have come here to "
                      "chew bubble gum and kick ass,\" and the alley fight with Keith David runs about "
                      "five and a half minutes. It opened No. 1 and earned $13.4 million in North "
                      "America."),
            dict(when="2002", title="In the Pit with Piper", kind="Book",
                 desc="His autobiography, subtitled Roddy Gets Rowdy."),
            dict(when="2009 &amp; 2013", title="It's Always Sunny in Philadelphia", kind="TV",
                 desc="A recurring role as Da' Maniac in seasons 5 and 9."),
            dict(when="2014&ndash;15", title="Piper's Pit podcast", kind="Audio",
                 desc="A PodcastOne show under the old segment's name, running until his death."),
            dict(when="Games", title="Video games", kind="Game",
                 desc="Playable in about fourteen wrestling games, and voiced himself in Saints Row IV."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="The records and honors, with the boundaries that keep them true.",
        stats=[
            ("5",    "Halls of Fame"),
            ("1985", "First WrestleMania"),
            ("3",    "Observer interview awards"),
        ],
        rows=[
            dict(name="Main event of the first WrestleMania",
                 sub="March 31, 1985, Madison Square Garden, with Paul Orndorff against Hulk Hogan and Mr. "
                     "T. PWI's 1985 Match of the Year. Orndorff took the fall."),
            dict(name="The MTV main event that set it up",
                 sub="The War to Settle the Score, February 18, 1985: Hogan vs Piper for the WWF title, the "
                     "only match MTV aired from that Garden card."),
            dict(name="Five halls of fame",
                 sub="Wrestling Observer (1996), WWE (2005), Professional Wrestling Hall of Fame (2007), "
                     "Cauliflower Alley Club (2008) and the Canadian Pro-Wrestling Hall of Fame (2022)."),
            dict(name="Most Hated, then Most Popular",
                 sub="PWI's Most Hated Wrestler in 1984 and 1985, then its Most Popular Wrestler in 1986. "
                     "The Observer's Best Heel in 1984 and 1985."),
            dict(name="Best on Interviews three years running",
                 sub="Wrestling Observer Newsletter, 1981 to 1983, before Piper's Pit existed."),
            dict(name="U.S. Champion eighteen years apart",
                 sub="January 27, 1981 in the Mid-Atlantic and February 8, 1999 in WCW, in the same title "
                     "lineage WWE recognizes today."),
            dict(name="World tag champion at 52",
                 sub="Cyber Sunday, November 5, 2006, with Ric Flair, three weeks before announcing his "
                     "Hodgkin's lymphoma diagnosis."),
            dict(name="A bronze statue",
                 sub="Unveiled at WrestleMania Axxess in 2019."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The 34-championship "
                  "total in Wikipedia's lead is not printed because it was not independently counted."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Roddy_Piper"),
        dict(k="Wikipedia", v="U.S. title lineage, all three reigns",
             href="https://en.wikipedia.org/wiki/List_of_WWE_United_States_Champions"),
        dict(k="Wikipedia", v="Starrcade '83, the dog collar match",
             href="https://en.wikipedia.org/wiki/Starrcade_%2783:_A_Flare_for_the_Gold"),
        dict(k="Wikipedia", v="WrestleMania I", href="https://en.wikipedia.org/wiki/WrestleMania_I"),
        dict(k="Wikipedia", v="WrestleMania VIII, the Bret Hart match",
             href="https://en.wikipedia.org/wiki/WrestleMania_VIII"),
        dict(k="Wikipedia", v="Starrcade 1996, the Hogan win",
             href="https://en.wikipedia.org/wiki/Starrcade_(1996)"),
        dict(k="Wikipedia", v="They Live (1988)", href="https://en.wikipedia.org/wiki/They_Live"),
        dict(k="PWTorch", v="Top ten moments of Piper's career",
             href="https://pwtorch.com/artman2/publish/The_Specialists_34/article_86661.shtml"),
        dict(k="Online World of Wrestling", v="Title history",
             href="https://onlineworldofwrestling.com/?p=35669"),
        dict(k="Sports Illustrated", v="Obituary, July 31, 2015",
             href="https://www.si.com/more-sports/2015/07/31/rowdy-roddy-piper-wwe-dies"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/roddy-piper.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Roddy Piper ever win the WWF Championship?",
            a="No. He challenged Hulk Hogan for it at The War to Settle the Score on February 18, 1985 "
              "and lost by DQ, and he never held it. He never held the WCW World Heavyweight "
              "Championship either; Hogan beat him for it at SuperBrawl VII in 1997.",
            q_ld="Did Roddy Piper ever win the WWF Championship?",
            a_ld="No. Roddy Piper never held the WWF Championship. He challenged Hulk Hogan for it at The "
                 "War to Settle the Score on February 18, 1985 and lost by disqualification. He also "
                 "never held the WCW World Heavyweight Championship, losing to Hogan for it at "
                 "SuperBrawl VII in 1997."),
        dict(
            q="Was the Intercontinental title Piper's only WWF singles title?",
            a="Yes. He won it from The Mountie at the Royal Rumble on <b>January 19, 1992</b> and lost it "
              "to Bret Hart at WrestleMania VIII on April 5, 1992. His only other WWE title was the "
              "World Tag Team Championship, won with Ric Flair at Cyber Sunday on November 5, 2006.",
            q_ld="Was the Intercontinental Championship Roddy Piper's only WWF singles title?",
            a_ld="Yes. Roddy Piper's only WWF singles title was the Intercontinental Championship, won "
                 "from The Mountie at the Royal Rumble on January 19, 1992 and lost to Bret Hart at "
                 "WrestleMania VIII on April 5, 1992. His only other WWE title was the World Tag Team "
                 "Championship, won with Ric Flair on November 5, 2006."),
        dict(
            q="Did Roddy Piper beat Bret Hart at WrestleMania VIII?",
            a="No. Piper came in as Intercontinental Champion and Hart won the title in 13:51, reversing "
              "Piper's sleeper into a pin. Piper did beat Hart seven years later, for the WCW United "
              "States title on Nitro on February 8, 1999.",
            q_ld="Did Roddy Piper beat Bret Hart at WrestleMania VIII?",
            a_ld="No. Bret Hart defeated Roddy Piper for the Intercontinental Championship at "
                 "WrestleMania VIII on April 5, 1992, reversing Piper's sleeper hold into a pin. Piper "
                 "later beat Hart for the WCW United States Championship on Nitro on February 8, 1999."),
        dict(
            q="Did Roddy Piper wrestle in the main event of the first WrestleMania?",
            a="Yes. He teamed with Paul Orndorff against Hulk Hogan and Mr. T at Madison Square Garden "
              "on <b>March 31, 1985</b>. Hogan pinned Orndorff after an accidental hit from Piper's "
              "bodyguard Bob Orton. Piper wrestled; he was not a manager that night.",
            q_ld="Did Roddy Piper wrestle in the first WrestleMania main event?",
            a_ld="Yes. Roddy Piper teamed with Paul Orndorff against Hulk Hogan and Mr. T in the main "
                 "event of the first WrestleMania at Madison Square Garden on March 31, 1985. Hogan "
                 "pinned Orndorff to win the match."),
        dict(
            q="What happened in the Piper's Pit coconut segment?",
            a="Piper laid out tropical fruit for Jimmy Snuka, then broke a coconut over his head and "
              "sent him through the backdrop. One account dates the taping to March 28, 1984 in "
              "Hamburg, Pennsylvania, with a national airing that June. WWE.com says spring 1984.",
            q_ld="What happened in the Roddy Piper and Jimmy Snuka coconut segment?",
            a_ld="On a 1984 Piper's Pit segment, Roddy Piper broke a coconut over Jimmy Snuka's head and "
                 "knocked him through the set. One account dates the taping to March 28, 1984 with a "
                 "national airing in June 1984; WWE.com dates it to spring 1984."),
        dict(
            q="Did Roddy Piper retire at WrestleMania III?",
            a="That was the billing. He beat Adrian Adonis in a hair vs hair match on March 29, 1987 "
              "and left to act full time. He was back at WrestleMania V in 1989 and wrestled on and off "
              "until a Piper's Pit match with The Miz on Raw on June 13, 2011.",
            q_ld="Did Roddy Piper retire at WrestleMania III?",
            a_ld="WrestleMania III on March 29, 1987, where Roddy Piper beat Adrian Adonis in a hair "
                 "versus hair match, was billed as his retirement match. He returned at WrestleMania V "
                 "in 1989 and wrestled his last WWE match on Raw on June 13, 2011."),
        dict(
            q="Did Roddy Piper beat Hulk Hogan in WCW?",
            a="Yes, twice in non-title matches: the Starrcade main event on <b>December 29, 1996</b> and "
              "a steel cage match at Halloween Havoc on October 26, 1997, both with the sleeper. When "
              "the WCW World title was on the line at SuperBrawl VII, Hogan won.",
            q_ld="Did Roddy Piper beat Hulk Hogan in WCW?",
            a_ld="Yes. Roddy Piper beat Hollywood Hogan in non-title matches at Starrcade on December 29, "
                 "1996 and in a steel cage at Halloween Havoc on October 26, 1997. Hogan retained the "
                 "WCW World Heavyweight Championship against Piper at SuperBrawl VII on February 23, 1997."),
        dict(
            q="Was Roddy Piper Scottish?",
            a="No. He was billed from Glasgow and wore a kilt, but he was born in Saskatoon, "
              "Saskatchewan on April 17, 1954 and raised in Winnipeg.",
            q_ld="Was Roddy Piper Scottish?",
            a_ld="No. Roddy Piper was billed from Glasgow, Scotland, but he was Canadian, born in "
                 "Saskatoon, Saskatchewan on April 17, 1954 and raised in Winnipeg, Manitoba."),
        dict(
            q="What is Roddy Piper's famous line from They Live?",
            a="&ldquo;I have come here to chew bubble gum and kick ass. And I'm all out of bubble "
              "gum.&rdquo; Piper improvised it. John Carpenter's film opened No. 1 on November 4, "
              "1988.",
            q_ld="What is Roddy Piper's famous line from They Live?",
            a_ld="In They Live (1988), Roddy Piper's character Nada says \"I have come here to chew bubble "
                 "gum and kick ass. And I'm all out of bubble gum.\" Piper improvised the line."),
        dict(
            q="When was Roddy Piper inducted into the WWE Hall of Fame?",
            a="On <b>April 2, 2005</b>, at the Universal Amphitheatre in Los Angeles, inducted by Ric "
              "Flair in a class that included Hulk Hogan and Paul Orndorff.",
            q_ld="When was Roddy Piper inducted into the WWE Hall of Fame?",
            a_ld="Roddy Piper was inducted into the WWE Hall of Fame on April 2, 2005 at the Universal "
                 "Amphitheatre in Los Angeles, by Ric Flair."),
        dict(
            q="How did Roddy Piper die?",
            a="He died in his sleep at his home in Hollywood on <b>July 31, 2015</b>, at 61. His death "
              "certificate, as reported, listed cardiopulmonary arrest caused by hypertension, with a "
              "pulmonary embolism contributing. WWE held a ten-bell salute on Raw on August 3.",
            q_ld="How did Roddy Piper die?",
            a_ld="Roddy Piper died in his sleep at his home in Hollywood, California on July 31, 2015, at "
                 "age 61. His death certificate, as reported, listed cardiopulmonary arrest caused by "
                 "hypertension, with a pulmonary embolism as a contributing factor."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Roderick George Toombs"),
        dict(label="Born", value="April 17, 1954", sub="Saskatoon, Saskatchewan &middot; raised in Winnipeg"),
        dict(label="Died", value="July 31, 2015",
             sub="Hollywood, Los Angeles &middot; age 61 &middot; first reports said the night of July 30"),
        dict(label="Billed from", value="Glasgow, Scotland", sub="kayfabe &middot; he was Canadian"),
        dict(label="Height", value="6&#8242;2&#8243;",
             sub="188 cm, as billed &middot; one title-history site lists 6&#8242;0&#8243;"),
        dict(label="Weight", value="230 lb", sub="104 kg &middot; as billed"),
        dict(label="Debut", value="Early 1970s",
             sub="Wikipedia's infobox says 1969; the Manitoba Historical Society says around age 20"),
        dict(label="Trained by", value="Gene LeBell &middot; Stu Hart",
             sub="also Leo Garibaldi, Tony Condello, Joe Fiorino"),
        dict(label="Finisher", value="Sleeper hold"),
        dict(label="First WWF match", value="January 22, 1979", sub="W over Frankie Williams, Madison Square Garden"),
        dict(label="Last WWE match", value="June 13, 2011",
             sub="W over The Miz, Raw &middot; a later independent appearance is recorded in August 2011"),
        dict(label="Hall of Fame", value="Class of 2005", sub="inducted by Ric Flair"),
        dict(label="Also known as", value="Rowdy &middot; Hot Rod &middot; The Masked Canadian"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1954-04-17",
    bornplace="Saskatoon, Saskatchewan, Canada",
    nationality="Canada",
    height_cm=188,
    weight_kg=104,
    ld=dict(
        alternateName=["Rowdy Roddy Piper", "Roderick George Toombs", "Hot Rod", "The Masked Canadian"],
        award=["WWF Intercontinental Heavyweight Championship (1 reign, 1992)",
               "WWE World Tag Team Championship (1 reign, with Ric Flair, 2006)",
               "NWA/WCW United States Heavyweight Championship (3 reigns, 1981, 1983, 1999)",
               "NWA Americas Heavyweight Championship (5 reigns)",
               "WWE Hall of Fame (Class of 2005)",
               "Professional Wrestling Hall of Fame (2007)",
               "Wrestling Observer Newsletter Hall of Fame (1996)",
               "Pro Wrestling Illustrated Match of the Year (1985)"],
        knowsAbout=["Professional wrestling", "WWE", "WCW", "National Wrestling Alliance",
                    "Acting", "Wrestling interviews"],
        description="Roddy Piper (1954-2015) was a Canadian professional wrestler and actor, billed as "
                    "\"Rowdy\" Roddy Piper from Glasgow. A territorial star in Los Angeles, Portland and "
                    "the Mid-Atlantic, he hosted Piper's Pit in the WWF, wrestled in the main event of "
                    "the first WrestleMania in 1985, held the WWF Intercontinental Championship in 1992 "
                    "and three United States titles, beat Hollywood Hogan at Starrcade 1996, starred in "
                    "They Live (1988) and entered the WWE Hall of Fame in 2005. He died on July 31, 2015.",
        sameAs=["https://en.wikipedia.org/wiki/Roddy_Piper"],
    ),
)
