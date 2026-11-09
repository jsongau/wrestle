# -*- coding: utf-8 -*-
"""Dusty Rhodes - dossier data.

Built from data/dusty-rhodes.md (web-verified November 9, 2026). Sources: Wikipedia (Dusty Rhodes;
the NWA World Heavyweight, World Television and United States title lists; Starrcade 1984, 1985,
1986, 1987, 1988; Great American Bash 1986 and 2007; Bunkhouse Stampede 1988; SummerSlam 1989 and
1990; Survivor Series 1989; WrestleMania VI; Royal Rumble 1991; Guilty as Charged and Living
Dangerously 2000; WarGames match; Championship Wrestling from Florida; Dusty Rhodes Tag Team
Classic), WWE.com (profile, Bash all-time results, 2006 DVD notice, 2016 statue, NXT November 4,
2026 results), Grantland, Slam Wrestling, Fox Sports, CBS Sports, F4W, Wrestling Inc, Wrestling
News Source, TJR Wrestling, Uproxx and OklaFan. Every record row carries a day-precision date from
those sources.

Memorial page. Dusty Rhodes died June 11, 2015, in Orlando, at 69. WWE declined to give a cause,
citing the family's wishes, so no cause is printed. Reports of a fall and kidney failure are
recorded in the .md with a flag, not on the page. The status line describes legacy only.

Harvest audit: the old page's "689-412, 61%" record and its finish-method percentages were
invented and are gone. It claimed five US title reigns (he had one), a 1985 Mid-South/WWF
crossover (no source), a Starrcade 1986 title loss to Flair (Starrcade '86 was a first blood TV
title loss to Tully Blanchard), and a GAB 1985 US title I Quit match (it was a steel cage TV
title win). All corrected.

Deliberate omissions:
  * No career win-loss total. None is published or verifiable.
  * No walk-out theme band. No entrance-theme title and streaming link could be verified.
  * No social links and no "Right Now" pulse. He died in 2015; the 2026 Dusty Classic sits in the
    career timeline instead.
  * No star ratings. Signature cards carry a dash where no Observer grade was verified.
  * Florida, Georgia, Texas and tag title reigns are listed by count only; individual dates
    were not verified.

Flags carried from the .md: birth date (October 11 per Wikipedia, October 12 per Slam
Wrestling), debut year (1967 vs 1968), Hard Times air date (October 29 vs November 9, 1985),
last match (GAB 2007 vs a reported FCW tag on July 9, 2010), Midnight Rider undated.
"""

ROWS = [
    dict(result="W", date="1979-08-21", promo="NWA", landmark=True,
         event="Fort Homer W. Hesterly Armory, Tampa", opponent="Harley Race",
         stip="Singles. First world title, held five days", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1981-06-21", promo="NWA", landmark=True,
         event="House show, Atlanta", opponent="Harley Race",
         stip="Singles. Second world title, held 88 days", title="NWA World Heavyweight Championship"),
    dict(result="L", date="1981-09-17", promo="NWA", landmark=True,
         event="House show, Kansas City", opponent="Ric Flair",
         stip="Singles. Lou Thesz as special referee; Flair's first world title", title="NWA World Heavyweight Championship"),
    dict(result="L", date="1984-11-22", promo="NWA",
         event="Starrcade '84, Greensboro", opponent="Ric Flair",
         stip="Joe Frazier as referee, stopped on a cut", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1985-03-16", promo="NWA",
         event="House show, Greensboro", opponent="Tully Blanchard",
         stip="Singles. First TV title reign", title="NWA World Television Championship"),
    dict(result="W", date="1985-07-06", promo="NWA", landmark=True,
         event="Great American Bash, Charlotte", opponent="Tully Blanchard",
         stip="Steel cage", title="NWA World Television Championship"),
    dict(result="W", date="1985-11-28", promo="NWA", landmark=True,
         event="Starrcade '85, Greensboro and Atlanta", opponent="Ric Flair",
         stip="Pinned Flair, decision reversed to a DQ win. Flair kept the title", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1986-07-26", promo="NWA", landmark=True,
         event="Great American Bash, Greensboro", opponent="Ric Flair",
         stip="Steel cage. Third world title", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1986-08-02", promo="NWA",
         event="Great American Bash, Atlanta", opponent="Ric Flair",
         stip="Steel cage. Retains", title="NWA World Heavyweight Championship"),
    dict(result="L", date="1986-08-09", promo="NWA",
         event="House show, St. Louis", opponent="Ric Flair",
         stip="Singles. Reign ends at 14 days", title="NWA World Heavyweight Championship"),
    dict(result="W", date="1986-09-09", promo="NWA",
         event="House show, Columbia, South Carolina", opponent="Arn Anderson",
         stip="Singles. Third TV title reign", title="NWA World Television Championship"),
    dict(result="L", date="1986-11-27", promo="NWA",
         event="Starrcade '86, Greensboro", opponent="Tully Blanchard",
         stip="First blood", title="NWA World Television Championship"),
    dict(result="W", date="1987-07-04", promo="NWA", landmark=True, type="tag",
         event="Great American Bash, the Omni, Atlanta", opponent="The Four Horsemen &amp; J.J. Dillon",
         stip="The first WarGames, with The Road Warriors, Nikita Koloff and Paul Ellering", title=""),
    dict(result="W", date="1987-07-18", promo="NWA",
         event="Great American Bash, Charlotte", opponent="Tully Blanchard",
         stip="$100,000 Anything Goes match", title=""),
    dict(result="W", date="1987-11-26", promo="NWA", landmark=True,
         event="Starrcade '87, Chicago", opponent="Lex Luger",
         stip="Steel cage. DDT onto a chair", title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1988-01-24", promo="NWA", type="tag",
         event="Bunkhouse Stampede, Uniondale", opponent="Seven-man Bunkhouse field",
         stip="Steel cage battle royal. Third straight Stampede win", title=""),
    dict(result="L", date="1988-07-10", promo="NWA",
         event="Great American Bash, Baltimore", opponent="Barry Windham",
         stip="Singles", title="NWA United States Heavyweight Championship"),
    dict(result="W", date="1988-12-26", promo="NWA", type="tag",
         event="Starrcade '88, Norfolk", opponent="The Road Warriors",
         stip="With Sting. DQ win, so the titles did not change hands", title="NWA World Tag Team Championship"),
    dict(result="W", date="1989-08-28", promo="WWE", landmark=True,
         event="SummerSlam, East Rutherford", opponent="The Honky Tonk Man",
         stip="Singles. Bionic Elbow. First WWF pay-per-view match", title=""),
    dict(result="W", date="1989-11-23", promo="WWE", type="tag",
         event="Survivor Series, Rosemont", opponent="The Enforcers",
         stip="Captained the Dream Team; survived with Brutus Beefcake", title=""),
    dict(result="W", date="1990-04-01", promo="WWE", landmark=True, type="tag",
         event="WrestleMania VI, Toronto", opponent="Randy Savage &amp; Sherri",
         stip="Mixed tag with Sapphire, Miss Elizabeth in their corner", title=""),
    dict(result="L", date="1990-08-27", promo="WWE",
         event="SummerSlam, Philadelphia", opponent="Randy Savage",
         stip="Singles. The night Ted DiBiase bought Sapphire", title=""),
    dict(result="L", date="1991-01-19", promo="WWE", landmark=True, type="tag",
         event="Royal Rumble, Miami", opponent="Ted DiBiase &amp; Virgil",
         stip="Tag with his son Dustin. End of his full-time ring career", title=""),
    dict(result="W", date="2000-03-12", promo="ECW",
         event="Living Dangerously, Danbury", opponent="Steve Corino",
         stip="Texas Bullrope match", title=""),
    dict(result="L", date="2007-07-22", promo="WWE", landmark=True,
         event="The Great American Bash, San Jose", opponent="Randy Orton",
         stip="Texas Bullrope match. His last WWE pay-per-view match, at 61", title=""),
]

DATA = dict(
    slug="dusty-rhodes",
    name="Dusty Rhodes",
    realname="Virgil Riley Runnels Jr.",
    epithet="The American Dream",
    hook="Record, Titles & Legacy",
    art="dusty-rhodes",

    meta_desc=("Dusty Rhodes, the American Dream: three NWA World Heavyweight titles, the 1985 Hard "
               "Times promo, Starrcade and WarGames as Jim Crockett's booker, the WWF polka dots, the "
               "NXT promo class, and the Dusty Rhodes Tag Team Classic. Sourced record and career."),
    og_desc=("The son of a plumber from Austin who won the NWA World title three times, booked "
             "Starrcade, invented WarGames, cut the Hard Times promo and taught a generation in NXT. "
             "He died June 11, 2015, at 69."),
    tw_desc="Dusty Rhodes: three NWA World titles, Hard Times, WarGames, and the NXT promo class.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1967",
    height_imp="6&#8242;2&#8243;",
    weight_lb="275",
    world_titles="3",
    vitals_tagline="Hard times",
    support_note="Watch &middot; Read &middot; Visit",
    sp_items=[
        dict(ic="WWE", title="Hall of Fame Profile", sub="WWE.com · Class of 2007", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/dustyrhodes"),
        dict(ic="AD", title="WWE Shop", sub="Legends merchandise · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="NXT", title="Dusty Rhodes Tag Team Classic", sub="2026 winners · WWE.com",
             tag="Watch", href="https://www.wwe.com/shows/wwenxt/2026-11-4/results"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="The American Dream &middot; The Son of a Plumber &middot; The Common Man",
    hero_tag="Austin, Texas &middot; <em>Texas &middot; Florida &middot; JCP/NWA &middot; WWF &middot; WCW &middot; ECW &middot; TNA &middot; WWE &middot; 1967&ndash;2015</em>",
    now_label="1945&ndash;2015",
    now_bold="Died June 11, 2015, at 69",
    now_tail=(" &middot; WWE Hall of Fame, 2007 &middot; remembered through NXT&rsquo;s Dusty Rhodes "
              "Tag Team Classic and a bronze statue unveiled at WrestleMania 32 Axxess"),
    hstats=[
        dict(value="3",    x=True,  label="NWA World Heavyweight reigns"),
        dict(value="12",   x=True,  label="Florida Heavyweight reigns"),
        dict(value="3",    x=True,  label="World Television reigns"),
        dict(value="2007", x=False, label="WWE Hall of Fame"),
    ],
    ghost_link="From the Texas Outlaws to the NXT promo class",
    vlabel="Est. 1967 &middot; Austin, Texas",
    mono="DR",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Dusty Rhodes</b> sold himself as what he was: the son of a plumber from a poor part of "
        "Austin, Texas, who did not look like a champion and talked better than anyone who did. Born "
        "Virgil Riley Runnels Jr. in 1945, he started as Dusty Runnels in 1967 and spent his first "
        "years as a heel. In Texas, Gary Hart managed him. In Kansas City from 1968 he teamed with "
        "Dick Murdoch as the Texas Outlaws, two 22-year-old brawlers from the same state. The turn "
        "that made him came in Florida on May 14, 1974, when he broke from his partner Pak Song and "
        "Hart and became the American Dream. Championship Wrestling from Florida was his base for a "
        "decade after that, and its record book shows it: twelve Florida Heavyweight reigns and ten "
        "Southern Heavyweight reigns.",

        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">NWA World Heavyweight reigns: 1979, 1981 and 1986</span></span>'
        "He won the NWA World Heavyweight Championship three times. The first came from Harley Race "
        "on August 21, 1979, at the armory in Tampa, and lasted five days. The second came from Race "
        "again on June 21, 1981, in Atlanta and ended on September 17 in Kansas City, where Ric Flair "
        "beat him for Flair's first world title with Lou Thesz refereeing. The third came from Flair "
        "inside a steel cage at the Great American Bash in Greensboro on July 26, 1986. Flair took it "
        "back in St. Louis fourteen days later. He also held the World Television title three times "
        "and the United States title once, won from Lex Luger in a cage at Starrcade on November 26, "
        "1987.",

        "From 1985 he was also the booker for Jim Crockett Promotions, and the Wrestling Observer "
        "named him Best Booker in 1986. He had helped originate Starrcade in 1983. The feud he "
        "booked for himself against Flair and the Four Horsemen carried the company. On September "
        "29, 1985, at an Omni taping, Flair turned on him and the Andersons broke his ankle. That "
        "October he answered with the Hard Times promo, setting Flair's attack against laid-off "
        "textile workers and families out of work. It is still the most quoted interview in the "
        "business. At Starrcade on November 28 he pinned Flair, and the referee reversed the decision "
        "to a disqualification, so the belt stayed put. In 1987 he created WarGames, inspired by Mad "
        "Max Beyond Thunderdome, and won the first one on July 4 at the Omni beside The Road Warriors "
        "and Nikita Koloff. He was fired after Starrcade 1988 over a bloody angle that Turner "
        "management had banned.",

        "One correction. The &ldquo;Dusty finish,&rdquo; a babyface title win overturned on a "
        "referee's reversal, carries his name because he used it so often as booker, and Starrcade "
        "1985 is the famous example. He did not invent the device. Grantland's obituary calls it an "
        "often misunderstood tactic and points to an earlier version at a Mid-Atlantic title match in "
        "Richmond, Virginia, in 1976. The pattern is real. The idea that it began and ended with him "
        "is not.",

        "In the WWF from 1989 to 1991 he was the Common Man, in black tights with yellow polka dots "
        "and with Sapphire as his valet. He beat The Honky Tonk Man at SummerSlam 1989, won a mixed "
        "tag with Sapphire at WrestleMania VI, and lost her to Ted DiBiase's money at SummerSlam "
        "1990. His full-time ring career ended at the 1991 Royal Rumble in a tag match beside his son "
        "Dustin. He went back to WCW to book and then to call matches next to Jim Ross, worked ECW "
        "in 2000 and TNA from 2003 to 2005, and came home to WWE on a legends deal in 2005. Dustin "
        "and Cody Rhodes inducted him into the WWE Hall of Fame in 2007. His last WWE pay-per-view "
        "match was a Texas Bullrope loss to Randy Orton that July.",

        "The last chapter was teaching. By 2009 he was the creative mind behind WWE's developmental "
        "territory, Florida Championship Wrestling, and from 2012 he ran creative for NXT and taught "
        "its promo class. Finn Balor credited him with helping him stop trying to sound cool. He was "
        "still working at the Performance Center when he died on June 11, 2015, in Orlando. He was "
        "69. WWE declined to give a cause, citing the family's wishes. Two months later NXT announced "
        "the Dusty Rhodes Tag Team Classic. In 2016 WWE unveiled a bronze statue of him at "
        "WrestleMania 32 Axxess in Dallas, with Dustin and Cody in the ring. On November 4, 2026, "
        "Cody presented the Dusty Trophy to that year's winners.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Full record",
        promo_order=["NWA", "WWE", "ECW"],
        promo_labels={"NWA": "JCP/NWA", "WWE": "WWF/WWE", "ECW": "ECW"},
        stats=[
            ("3",    "NWA World title wins"),
            ("3",    "World TV title wins"),
            ("1",    "US title win"),
            ("1987", "Created WarGames"),
            ("40",   "Years, debut to last WWE PPV"),
            ("25",   "Documented bouts"),
        ],
        lead=("Twenty-five documented bouts across forty years: all three NWA World title wins and the "
              "losses that ended them, the Starrcade nights against Ric Flair and Tully Blanchard, the "
              "first WarGames, the WWF run, ECW, and the 2007 bullrope match. This is a selected ledger, "
              "not a career count. No verifiable win&ndash;loss total exists for a man who worked "
              "nightly in territories whose records are incomplete, and none is invented here. The "
              "Starrcade 1985 row is scored as a win because the referee reversed it to a "
              "disqualification. Filter by match type, tap a column header to sort, and turn spoilers "
              "on to reveal results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 03 signature
    signature_lead=("The matches the legend rests on. PWI named the 1979 Race match and a 1986 Flair "
                    "match its Matches of the Year. No star rating is shown, because none could be "
                    "verified for these bouts."),
    signature=[
        dict(rating="&mdash;", event="Tampa 1979", opponent="Harley Race",
             stip="NWA World title. The first reign; PWI Match of the Year"),
        dict(rating="&mdash;", event="Starrcade 1985", opponent="Ric Flair",
             stip="NWA World title. The pin that was reversed"),
        dict(rating="&mdash;", event="Great American Bash 1986", opponent="Ric Flair",
             stip="NWA World title, steel cage. The third reign"),
        dict(rating="&mdash;", event="Great American Bash 1987", opponent="The Four Horsemen",
             stip="The first WarGames, his own creation"),
        dict(rating="&mdash;", event="Starrcade 1987", opponent="Lex Luger",
             stip="United States title, steel cage"),
    ],
    signature_count_word="five",

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("3",  "NWA World Heavyweight"),
            ("3",  "World Television"),
            ("12", "Florida Heavyweight"),
            ("6",  "Halls of fame"),
        ],
        lead=("Three world titles, a decade of Florida gold, and six halls of fame. Reign dates are "
              "given where the title lists verify them. The Florida, Georgia, Texas and tag reigns are "
              "listed by count only, because their dates were not verified in this pass."),
        rows=[
            dict(ic="N", name="NWA World Heavyweight Championship", count="3",
                 sub="August 21, 1979 from Harley Race in Tampa, five days &middot; June 21, 1981 from "
                     "Race in Atlanta, 88 days, lost to Ric Flair in Kansas City &middot; July 26, 1986 "
                     "from Flair in a Great American Bash cage in Greensboro, 14 days"),
            dict(ic="T", name="NWA World Television Championship", count="3",
                 sub="March 16, 1985 from Tully Blanchard &middot; July 6, 1985 from Blanchard in a "
                     "Charlotte cage, stripped that October through injury &middot; September 9, 1986 "
                     "from Arn Anderson, lost to Blanchard at Starrcade &rsquo;86"),
            dict(ic="U", name="NWA United States Heavyweight Championship", count="1",
                 sub="November 26, 1987 from Lex Luger in the Starrcade cage &middot; stripped April 9, "
                     "1988 in a storyline suspension &middot; 141 days (WWE counts 140)"),
            dict(ic="6", name="NWA World Six-Man Tag Team Championship", count="2",
                 sub="Both with The Road Warriors"),
            dict(ic="W", name="NWA World Tag Team Championship (Mid-Atlantic)", count="2",
                 sub="With Manny Fernandez and with Dick Slater"),
            dict(ic="F", name="NWA Florida Heavyweight Championship", count="12",
                 sub="Plus ten NWA Southern Heavyweight (Florida) reigns, four Florida Tag Team, two "
                     "Florida Television, two Florida Brass Knuckles and a Global Tag reign with Magnum "
                     "T.A."),
            dict(ic="O", name="Other titles", count="&mdash;",
                 sub="NWA Georgia Heavyweight &middot; NWA American Tag Team (2) &middot; NWA Texas "
                     "Brass Knuckles (3) &middot; NWF and IWA (Australia) World Tag Team titles with Dick "
                     "Murdoch &middot; first PWF Heavyweight Champion, 1989"),
            dict(ic="H", name="Halls of fame", count="6",
                 sub="WCW 1995 &middot; Wrestling Observer 1996 &middot; WWE 2007 &middot; NWA 2011 "
                     "&middot; Professional Wrestling Hall of Fame 2017 &middot; International "
                     "Professional Wrestling Hall of Fame 2024"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He was a singles star first, but four partnerships define the career.",
        cards=[
            dict(era="Kansas City &middot; from 1968",
                 name="The Texas Outlaws",
                 members="Dusty Rhodes, Dick Murdoch",
                 desc="Two 22-year-old Texans working as heel brawlers. They held the NWF World Tag "
                      "Team title and the IWA World Tag Team title in Australia, and Murdoch later "
                      "turned up on the list of Dusty's Florida rivals."),
            dict(era="JCP/NWA &middot; 1986&ndash;1988",
                 name="With The Road Warriors",
                 members="Dusty Rhodes, Hawk, Animal, Paul Ellering, Nikita Koloff",
                 desc="Two NWA World Six-Man Tag Team title reigns, and the winning side of the first "
                      "WarGames on July 4, 1987. The alliance turned at Starrcade 1988, where he and "
                      "Sting beat the Road Warriors by disqualification."),
            dict(era="WWF &middot; 1989&ndash;1990",
                 name="The Dream Team",
                 members="Dusty Rhodes, Brutus Beefcake, The Red Rooster, Tito Santana",
                 desc="His Survivor Series team on November 23, 1989. They beat the Enforcers, and "
                      "Rhodes and Beefcake were the survivors. Sapphire, his valet, was in his corner "
                      "through the WWF run."),
            dict(era="WWF, WWE &amp; NXT &middot; 1991&ndash;2026",
                 name="The Rhodes family",
                 members="Dusty Rhodes, Dustin Rhodes, Cody Rhodes",
                 desc="He brought Dustin into the WWF and teamed with him at the 1991 Royal Rumble. "
                      "Dustin and Cody inducted him into the Hall of Fame in 2007 and stood with the "
                      "statue in 2016. Dustin later wrestled as Goldust."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One character carried the career. The <b>American Dream</b> was the son of a plumber "
             "who said so on television.",
        cards=[
            dict(mono="DR", era="Texas &amp; Kansas City &middot; 1967&ndash;1974", name="Dusty Runnels, heel",
                 desc="Debuted under his own surname and worked Fritz Von Erich's Texas territory with "
                      "Gary Hart as his manager. Hart suggested the name Lonesome Rhodes; he turned it "
                      "down. The Texas Outlaws run with Dick Murdoch came out of these years."),
            dict(mono="AD", era="Florida onward &middot; 1974&ndash;2015", name="The American Dream",
                 desc="Born in a face turn against Pak Song in Florida on May 14, 1974. The blue-collar "
                      "voice, the jive and the line about wining and dining with kings and queens and "
                      "sleeping in alleys on pork and beans all belong to this character."),
            dict(mono="MR", era="NWA &middot; undated", name="The Midnight Rider",
                 desc="A masked friend of Dusty who, in storyline, carried his fight while Dusty was "
                      "suspended for attacking the Horsemen. Everyone knew. Grantland notes he had run "
                      "the same disguise in Florida years earlier as Uvalde Slim."),
            dict(mono="CM", era="WWF &middot; 1989&ndash;1991", name="The Common Man",
                 desc="Yellow polka dots on black tights, Sapphire dancing beside him, and a gimmick "
                      "the WWF assigned him. Grantland's verdict: the polka dots were silly, and he "
                      "overcame them."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Boston, 1967, to the Performance Center, 2015, and a trophy still handed out in his name.",
        rows=[
            dict(year="1967", title="Debut as Dusty Runnels",
                 desc="Starts in Boston, then works Texas with Gary Hart as his manager."),
            dict(year="1968", title="The Texas Outlaws",
                 desc="Teams with Dick Murdoch in Kansas City as a heel brawling tag team."),
            dict(year="1974", title="The American Dream is born",
                 desc="Turns face in Florida on May 14 against former partner Pak Song. Florida becomes "
                      "home for a decade."),
            dict(year="1979", title="First NWA World title",
                 desc="Beats Harley Race in Tampa on August 21 and holds the title five days."),
            dict(year="1981", title="Second NWA World title",
                 desc="Beats Race in Atlanta on June 21. Loses to Ric Flair in Kansas City on September "
                      "17."),
            dict(year="1984", title="Starrcade against Flair",
                 desc="Joe Frazier, the special referee, stops their November 22 title match on a cut."),
            dict(year="1985", title="Hard Times",
                 desc="Becomes Jim Crockett's booker. The Horsemen break his ankle on September 29; he "
                      "answers with the Hard Times promo in October, then pins Flair at Starrcade on "
                      "November 28 and loses it to a reversed decision."),
            dict(year="1986", title="Third NWA World title",
                 desc="Takes the title from Flair in a Great American Bash cage on July 26 in "
                      "Greensboro. Flair wins it back on August 9."),
            dict(year="1987", title="WarGames",
                 desc="Creates WarGames and wins the first one at the Omni on July 4. Beats Lex Luger "
                      "for the United States title at Starrcade on November 26."),
            dict(year="1988", title="Fired by WCW",
                 desc="Wins his third straight Bunkhouse Stampede in January. Fired after Starrcade over "
                      "a bloody angle Turner management had banned."),
            dict(year="1989", title="The Common Man",
                 desc="Leaves his own PWF promotion in Florida for the WWF. Beats The Honky Tonk Man at "
                      "SummerSlam on August 28."),
            dict(year="1990", title="WrestleMania and Sapphire",
                 desc="Wins a mixed tag with Sapphire at WrestleMania VI. Loses her to Ted DiBiase at "
                      "SummerSlam."),
            dict(year="1991", title="Back to WCW",
                 desc="Loses with Dustin at the Royal Rumble, ending his full-time ring career, then "
                      "returns to WCW to book and to call matches."),
            dict(year="2000", title="ECW",
                 desc="Debuts from the crowd at Guilty as Charged on January 9 and beats Steve Corino "
                      "in a Texas Bullrope match at Living Dangerously on March 12."),
            dict(year="2004", title="TNA authority figure",
                 desc="Named TNA's Director of Authority on November 7, 2004. Steps down as booker in "
                      "May 2005."),
            dict(year="2007", title="Hall of Fame",
                 desc="Dustin and Cody induct him on March 31. Loses a Texas Bullrope match to Randy "
                      "Orton at the Great American Bash on July 22."),
            dict(year="2012", title="NXT creative and the promo class",
                 desc="After running creative at Florida Championship Wrestling, he leads NXT's writing "
                      "and teaches its promo class at the Performance Center."),
            dict(year="2015", title="Dies at 69",
                 desc="Dies June 11 in Orlando. NXT announces the Dusty Rhodes Tag Team Classic in "
                      "August; Finn Balor and Samoa Joe win the first final on October 7."),
            dict(year="2016", title="The statue",
                 desc="WWE unveils a bronze, life-size statue at WrestleMania 32 Axxess in Dallas on "
                      "March 31."),
            dict(year="2026", title="The Dusty Trophy",
                 desc="Cody Rhodes presents the trophy to Noam Dar and Romeo Moreno after the November 4 "
                      "final."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men he went to war with, most of them for the same ten pounds of gold.",
        cards=[
            dict(name="Ric Flair",
                 desc="The defining feud of the NWA in the 1980s. Flair took the title from him in "
                      "1981, survived him at two Starrcades, lost the belt to him in a 1986 cage and "
                      "took it back fourteen days later. Flair's 1985 attack produced Hard Times."),
            dict(name="Harley Race",
                 desc="Both of his first two NWA World titles came from Race, in Tampa in 1979 and in "
                      "Atlanta in 1981. PWI named the 1979 match its Match of the Year."),
            dict(name="Tully Blanchard",
                 desc="They traded the World Television title across 1985 and 1986, ending with "
                      "Blanchard's first blood win at Starrcade &rsquo;86. Dusty won their $100,000 "
                      "Anything Goes match in July 1987."),
            dict(name="Arn Anderson",
                 desc="One of the two Horsemen who helped break his ankle in September 1985. Dusty "
                      "took the TV title from him in September 1986 and faced the Horsemen in the "
                      "first WarGames."),
            dict(name="Lex Luger",
                 desc="A Horseman by 1987. Dusty beat him in a cage at Starrcade on November 26, 1987 "
                      "for the United States title, finishing him with a DDT onto a chair."),
            dict(name="Randy Savage",
                 desc="The WWF feud of 1990: a mixed tag win with Sapphire over Savage and Sherri at "
                      "WrestleMania VI, then a SummerSlam loss in Philadelphia."),
            dict(name="Ted DiBiase",
                 desc="Bought Sapphire away from him at SummerSlam 1990, then beat Dusty and Dustin "
                      "with Virgil at the 1991 Royal Rumble."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Legacy",
        lead="The words outlived the matches. So did the tournament.",
        rows=[
            dict(when="1985", title="Hard Times", kind="Promo",
                 desc="The October 1985 answer to the Horsemen attack. He sets Flair's assault against "
                      "textile workers out of work and closes on two words. Widely ranked as the best "
                      "promo ever cut."),
            dict(when="2005", title="Dusty: Reflections of an American Dream", kind="Book",
                 desc="His autobiography, written with Howard Brody. An expanded edition followed in "
                      "2013."),
            dict(when="2006", title="The American Dream: The Dusty Rhodes Story", kind="DVD",
                 desc="WWE Home Video's three-disc career set, released in June 2006."),
            dict(when="2015&ndash;", title="Dusty Rhodes Tag Team Classic", kind="Tournament",
                 desc="NXT's tribute tournament. The 2026 edition, with fourteen teams from NXT, AAA, "
                      "Evolve, Raw and SmackDown, ended on November 4 with Cody Rhodes handing over "
                      "the Dusty Trophy."),
            dict(when="2016", title="The Axxess statue", kind="Tribute",
                 desc="A bronze, life-size statue unveiled at WrestleMania 32 Axxess in Dallas on "
                      "March 31, 2016, with Triple H presenting."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What he built and what he held, with the numbers as the title lists record them.",
        stats=[
            ("3",  "NWA World reigns"),
            ("12", "Florida Heavyweight reigns"),
            ("6",  "Halls of fame"),
        ],
        rows=[
            dict(name="Three NWA World Heavyweight Championship reigns",
                 sub="1979 and 1981 from Harley Race, 1986 from Ric Flair. Together they add up to 107 "
                     "days; the longest was 88."),
            dict(name="Created WarGames",
                 sub="Built the two-ring cage match after watching Mad Max Beyond Thunderdome. The "
                     "first was held July 4, 1987 at the Omni, and his team won it."),
            dict(name="Wrestling Observer Best Booker, 1986",
                 sub="The award for the year after he took over Jim Crockett Promotions' booking."),
            dict(name="PWI Wrestler of the Year, 1977 and 1978",
                 sub="Plus PWI Most Popular in 1978, 1979 and 1987 and Matches of the Year in 1979 and "
                     "1986."),
            dict(name="Twelve Florida Heavyweight Championships",
                 sub="With ten Southern Heavyweight reigns in the same territory, the base of the "
                     "American Dream for a decade."),
            dict(name="Three straight Bunkhouse Stampede wins",
                 sub="The 1988 cage edition on January 24 at Nassau Coliseum was the third in a row."),
            dict(name="First PWF Heavyweight Champion",
                 sub="The Florida promotion he helped launch in 1989, months before the WWF signed "
                     "him."),
        ],
        footnote=("No career win-loss total is published here. The territory-era records needed to "
                  "build one do not exist, and the totals on his old page were invented."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Hall of Fame profile", href="https://www.wwe.com/superstars/dustyrhodes"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Dusty_Rhodes"),
        dict(k="Wikipedia", v="NWA World Heavyweight title history",
             href="https://en.wikipedia.org/wiki/List_of_NWA_World_Heavyweight_Champions"),
        dict(k="Grantland", v="Requiem for the Dream, 2015",
             href="https://grantland.com/the-triangle/requiem-for-the-dream-dusty-rhodes-rip-obituary-wwe-nwa-professional-wrestling-ric-flair-harvey-race/"),
        dict(k="Fox Sports", v="June 11, 2015 obituary",
             href="https://www.foxsports.com/stories/other/wwe-hall-of-famer-dusty-rhodes-aka-the-american-dream-dies-at-69"),
        dict(k="WWE.com", v="Great American Bash results, 1985&ndash;1988",
             href="https://www.wwe.com/shows/thebash/wcwera/results"),
        dict(k="WWE.com", v="2016 statue at WrestleMania Axxess",
             href="https://www.wwe.com/shows/wrestlemania/32/article/dusty-rhodes-statue-unveiled-wrestlemania-axxess"),
        dict(k="Wrestling Inc", v="2026 Dusty Rhodes Tag Team Classic winners",
             href="https://www.wrestlinginc.com/2307451/noam-dar-romeo-moreno-win-2026-wwe-nxt-dusty-rhodes-tag-team-classic/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/dusty-rhodes.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How many times was Dusty Rhodes NWA World Heavyweight Champion?",
            a="Three. He beat Harley Race on August 21, 1979, in Tampa and held it five days. He beat "
              "Race again on June 21, 1981, in Atlanta and lost it to Ric Flair on September 17. He "
              "beat Flair in a steel cage at the Great American Bash in Greensboro on July 26, 1986, "
              "and Flair won it back on August 9.",
            q_ld="How many times was Dusty Rhodes NWA World Heavyweight Champion?",
            a_ld="Dusty Rhodes won the NWA World Heavyweight Championship three times: from Harley Race "
                 "on August 21, 1979 in Tampa, from Harley Race on June 21, 1981 in Atlanta, and from "
                 "Ric Flair in a steel cage at the Great American Bash in Greensboro on July 26, 1986."),
        dict(
            q="When did Dusty Rhodes die?",
            a="He died on June 11, 2015, in Orlando, Florida, at 69. WWE announced his death that day "
              "and declined to give a cause, citing the family&rsquo;s wishes. He had been working at "
              "the WWE Performance Center, coaching NXT talent, until shortly before.",
            q_ld="When did Dusty Rhodes die?",
            a_ld="Dusty Rhodes died on June 11, 2015, in Orlando, Florida, at the age of 69. WWE "
                 "announced his death the same day and did not give a cause, citing his family's "
                 "wishes. He had been working at the WWE Performance Center with NXT talent."),
        dict(
            q="What is the &ldquo;Hard Times&rdquo; promo?",
            a="The interview he gave in October 1985 after Ric Flair and the Four Horsemen broke his "
              "ankle. He said the attack had put hard times on Dusty Rhodes and his family, then said "
              "real hard times were textile workers out of work and men losing jobs they had held for "
              "thirty years. It is regularly ranked the best promo in wrestling history. Sources differ "
              "on the air date: October 29 and November 9, 1985 are both cited.",
            q_ld="What is Dusty Rhodes' Hard Times promo?",
            a_ld="The Hard Times promo is an interview Dusty Rhodes delivered in October 1985 after Ric "
                 "Flair and the Four Horsemen injured his ankle. Rhodes contrasted his own injury with "
                 "the real hardship of laid-off textile workers and other working people. It is widely "
                 "regarded as one of the greatest promos in professional wrestling history."),
        dict(
            q="What is a &ldquo;Dusty finish&rdquo;?",
            a="A match ending where the babyface appears to win the title, then a referee reverses the "
              "decision, usually to a disqualification, so the champion keeps the belt. It is named "
              "for Rhodes because he used it often as Jim Crockett&rsquo;s booker. The best-known case "
              "is Starrcade 1985, when he pinned Flair and lost the win on a reversal. Earlier versions "
              "existed, including one in Richmond, Virginia, in 1976.",
            q_ld="What is a Dusty finish in wrestling?",
            a_ld="A Dusty finish is a match ending in which a challenger appears to win a championship "
                 "but the decision is reversed, usually to a disqualification, so the champion retains. "
                 "It is named after Dusty Rhodes, who used it frequently as booker for Jim Crockett "
                 "Promotions. The best-known example is Starrcade 1985, when Rhodes pinned Ric Flair and "
                 "the result was changed to a disqualification."),
        dict(
            q="Did Dusty Rhodes create WarGames?",
            a="Yes. He built the two-ring cage match in 1987 after watching Mad Max Beyond Thunderdome. "
              "The first was held July 4, 1987, at the Omni in Atlanta on the Great American Bash tour. "
              "He teamed with The Road Warriors, Nikita Koloff and Paul Ellering, and they beat the "
              "Four Horsemen and J.J. Dillon.",
            q_ld="Did Dusty Rhodes create the WarGames match?",
            a_ld="Yes. Dusty Rhodes created the WarGames match in 1987, inspired by the film Mad Max "
                 "Beyond Thunderdome. The first WarGames took place on July 4, 1987 at the Omni in "
                 "Atlanta, where Rhodes, the Road Warriors, Nikita Koloff and Paul Ellering defeated "
                 "the Four Horsemen and J.J. Dillon."),
        dict(
            q="Why did Dusty Rhodes wear polka dots in the WWF?",
            a="It was the Common Man gimmick the WWF gave him when he arrived in 1989: black tights with "
              "yellow polka dots and Sapphire as his valet. He beat The Honky Tonk Man at SummerSlam "
              "1989, won a mixed tag at WrestleMania VI, and lost Sapphire to Ted DiBiase at SummerSlam "
              "1990. He left after the 1991 Royal Rumble.",
            q_ld="Why did Dusty Rhodes wear polka dots in the WWF?",
            a_ld="When Dusty Rhodes joined the WWF in 1989 he was given a Common Man gimmick that "
                 "included black tights with yellow polka dots and a valet, Sapphire. He wrestled in "
                 "the WWF from 1989 until the 1991 Royal Rumble."),
        dict(
            q="Who are Dusty Rhodes&rsquo; sons?",
            a="Dustin Rhodes, who wrestled in WWE as Goldust, and Cody Rhodes. Both followed him into "
              "the business, both inducted him into the WWE Hall of Fame in 2007, and both stood in the "
              "ring when WWE unveiled his statue in 2016. He also had two daughters, Kristin and Teil.",
            q_ld="Who are Dusty Rhodes' sons?",
            a_ld="Dusty Rhodes' sons are Dustin Rhodes, known in WWE as Goldust, and Cody Rhodes. Both "
                 "became professional wrestlers and inducted their father into the WWE Hall of Fame in "
                 "2007. He also had two daughters, Kristin and Teil."),
        dict(
            q="When was Dusty Rhodes inducted into the WWE Hall of Fame?",
            a="March 31, 2007, the night before WrestleMania 23, at the Fox Theatre in Detroit. His sons "
              "Dustin and Cody inducted him. Some obituaries give 2009, which is wrong.",
            q_ld="When was Dusty Rhodes inducted into the WWE Hall of Fame?",
            a_ld="Dusty Rhodes was inducted into the WWE Hall of Fame on March 31, 2007, at the Fox "
                 "Theatre in Detroit, by his sons Dustin and Cody Rhodes."),
        dict(
            q="What is the Dusty Rhodes Tag Team Classic?",
            a="NXT&rsquo;s tag team tournament in his honor, announced in August 2015. Finn Balor and "
              "Samoa Joe won the first final at TakeOver: Respect on October 7, 2015. Bron Breakker "
              "and Baron Corbin won in 2024. The 2026 edition began September 22 with fourteen teams "
              "and ended on November 4, when Noam Dar and Romeo Moreno beat Hank and Tank and Cody "
              "Rhodes presented the Dusty Trophy.",
            q_ld="What is the Dusty Rhodes Tag Team Classic?",
            a_ld="The Dusty Rhodes Tag Team Classic is a WWE NXT tag team tournament created in 2015 in "
                 "honor of Dusty Rhodes. Finn Balor and Samoa Joe won the first edition on October 7, "
                 "2015. The 2026 tournament was won on November 4, 2026 by Noam Dar and Romeo Moreno, "
                 "who received the Dusty Trophy from Cody Rhodes."),
        dict(
            q="What was Dusty Rhodes&rsquo; last match?",
            a="His last WWE pay-per-view match was a Texas Bullrope loss to Randy Orton at the Great "
              "American Bash in San Jose on July 22, 2007. Wikipedia also lists a Florida Championship "
              "Wrestling tag match on July 9, 2010, beside Cody and Dustin, which this page could not "
              "confirm from a second source.",
            q_ld="What was Dusty Rhodes' last match?",
            a_ld="Dusty Rhodes' last WWE pay-per-view match was a Texas Bullrope match loss to Randy "
                 "Orton at The Great American Bash on July 22, 2007, in San Jose, California. A later "
                 "Florida Championship Wrestling appearance in July 2010 is also reported."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Virgil Riley Runnels Jr."),
        dict(label="Born", value="October 11, 1945",
             sub="Austin, Texas &middot; Slam Wrestling gives October 12"),
        dict(label="Died", value="June 11, 2015",
             sub="Orlando, Florida &middot; age 69"),
        dict(label="Billed from", value="Austin, Texas"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="188 cm (billed)"),
        dict(label="Weight", value="275 lb", sub="125 kg (billed)"),
        dict(label="Debut", value="1967", sub="Boston, as Dusty Runnels &middot; some sources say 1968"),
        dict(label="Trained by", value="Joe Blanchard"),
        dict(label="Signature", value="Bionic Elbow &middot; Figure-four leglock"),
        dict(label="Catchphrase", value="&ldquo;Hard times&rdquo;",
             sub="&ldquo;I have wined and dined with kings and queens, and I&rsquo;ve slept in alleys "
                 "and dined on pork and beans&rdquo;"),
        dict(label="Family", value="Father of Dustin and Cody Rhodes",
             sub="and daughters Kristin and Teil"),
        dict(label="Hall of Fame", value="WWE 2007",
             sub="inducted by Dustin and Cody &middot; plus WCW, Observer, NWA, PWHF and IPWHF"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1945-10-11",
    bornplace="Austin, Texas",
    nationality="United States",
    height_cm=188,
    weight_kg=125,
    ld=dict(
        alternateName=["Virgil Riley Runnels Jr.", "The American Dream", "Dusty Runnels",
                       "The Common Man"],
        award=["NWA World Heavyweight Championship (3 reigns)",
               "NWA World Television Championship (3 reigns)",
               "NWA United States Heavyweight Championship (1 reign)",
               "NWA Florida Heavyweight Championship (12 reigns)",
               "WWE Hall of Fame (2007)",
               "WCW Hall of Fame (1995)",
               "Wrestling Observer Newsletter Hall of Fame (1996)",
               "Professional Wrestling Hall of Fame (2017)"],
        knowsAbout=["Professional wrestling", "NWA", "Jim Crockett Promotions", "Starrcade",
                    "WarGames", "Championship Wrestling from Florida", "WWE NXT", "Wrestling booking"],
        description="Dusty Rhodes, born Virgil Riley Runnels Jr., was an American professional "
                    "wrestler, booker and trainer known as The American Dream. He won the NWA World "
                    "Heavyweight Championship three times (1979, 1981, 1986), booked Jim Crockett "
                    "Promotions in the mid-1980s, created the WarGames match, delivered the 1985 Hard "
                    "Times promo, and later led creative and promo training for WWE NXT. He was "
                    "inducted into the WWE Hall of Fame in 2007 and died on June 11, 2015, at 69. "
                    "He is the father of Dustin Rhodes and Cody Rhodes.",
        sameAs=["https://en.wikipedia.org/wiki/Dusty_Rhodes",
                "https://www.wwe.com/superstars/dustyrhodes"],
    ),
)
