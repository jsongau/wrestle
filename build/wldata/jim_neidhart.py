# -*- coding: utf-8 -*-
"""Jim "The Anvil" Neidhart - dossier data.

Compiled November 9, 2026, FROM data/jim-neidhart.md (every claim is sourced
there). New page: no old Wrestle Lore page existed to harvest.

He died on August 13, 2018, aged 63, at home in Wesley Chapel, Florida. The page
states the cause only as officially reported: the Pasco County Sheriff's Office
said he fell and hit his head, with no foul play suspected. The seizure detail
(911 dispatch audio) and the reported Alzheimer's suspicion are not official
findings and are kept out of the page copy. The "now" fields describe legacy only.

Deliberate omissions:
  * No Signature section: no star rating for any Neidhart match was verified.
  * No walk-out theme band: no entrance-theme credit was verified this pass.
  * No career win-loss total: none verified. record.total is the honest row count.
  * No social links (deceased; no official estate account verified).
  * Undated bouts (1992 G1 first-round loss to Kensuke Sasaki, the February 15,
    1992 last match of the first run, the December 1, 1997 Sultan house show that
    shares a date with the Raw loss) are in prose, not the record table.
  * Survivor Series 1994 has no row: the Teamsters' result was not verified.
  * The 2010 arrest and 2012 sentence appear once, in plain words, in the overview.
"""

ROWS = [
    # ---- WWF, Hart Foundation era
    dict(result="W", date="1985-01-21", promo="WWF", landmark=True,
         event="Madison Square Garden", opponent="Tony Garea",
         stip="WWF debut, managed by Mr. Fuji", title=""),
    dict(result="L", date="1986-04-07", promo="WWF", type="tag",
         event="WrestleMania 2", opponent="20-man battle royal",
         stip="He and Bret Hart are the last two eliminated, both by Andre the Giant", title=""),
    dict(result="W", date="1987-01-26", promo="WWF", type="tag", landmark=True,
         event="Superstars taping, Tampa", opponent="The British Bulldogs",
         stip="With Bret Hart; referee Danny Davis favors the Harts; aired February 7",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1987-03-29", promo="WWF", type="tag", landmark=True,
         event="WrestleMania III", opponent="British Bulldogs & Tito Santana",
         stip="Six-man, with Bret Hart and Danny Davis, 8:52", title=""),
    dict(result="L", date="1987-10-27", promo="WWF", type="tag",
         event="Prime Time Wrestling taping", opponent="Strike Force",
         stip="Neidhart submits to Rick Martel's Boston crab; aired November 7",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1988-03-27", promo="WWF", type="tag",
         event="WrestleMania IV", opponent="20-man battle royal",
         stip="Bad News Brown wins by eliminating Bret Hart", title=""),
    dict(result="L", date="1988-08-29", promo="WWF", type="tag",
         event="SummerSlam", opponent="Demolition",
         stip="Title match; Ax pins Bret with Jimmy Hart's megaphone",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1989-01-15", promo="WWF", type="tag",
         event="Royal Rumble", opponent="Dino Bravo & The Rougeau Brothers",
         stip="Six-man, two out of three falls, with Bret Hart and Jim Duggan", title=""),
    dict(result="W", date="1989-04-02", promo="WWF", type="tag",
         event="WrestleMania V", opponent="Honky Tonk Man & Greg Valentine",
         stip="With Bret Hart", title=""),
    dict(result="W", date="1990-04-01", promo="WWF", type="tag",
         event="WrestleMania VI", opponent="The Bolsheviks",
         stip="With Bret Hart, in 19 seconds, Toronto", title=""),
    dict(result="W", date="1990-08-27", promo="WWF", type="tag", landmark=True,
         event="SummerSlam", opponent="Demolition",
         stip="Two out of three falls, second title reign", title="WWF Tag Team Championship"),
    dict(result="L", date="1990-10-30", promo="WWF", type="tag",
         event="Fort Wayne taping", opponent="The Rockers",
         stip="Two out of three falls; never aired, change never recognized",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1990-11-22", promo="WWF", type="tag",
         event="Survivor Series", opponent="The Million Dollar Team",
         stip="Dream Team elimination match; Ted DiBiase eliminates him", title=""),
    dict(result="L", date="1991-03-24", promo="WWF", type="tag", landmark=True,
         event="WrestleMania VII", opponent="The Nasty Boys",
         stip="Hit with Jimmy Hart's motorcycle helmet behind the referee's back",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1991-11-09", promo="WWF",
         event="Superstars", opponent="Ric Flair",
         stip="Return in checkerboard parachute pants; Beverly Brothers attack after", title=""),
    dict(result="W", date="1991-12-01", promo="WWF", type="tag", landmark=True,
         event="Wrestling Challenge", opponent="The Executioners",
         stip="New Foundation debut, with Owen Hart", title=""),
    dict(result="W", date="1992-01-19", promo="WWF", type="tag",
         event="Royal Rumble", opponent="The Orient Express",
         stip="New Foundation, with Owen Hart", title=""),
    # ---- WCW / ECW, 1993
    dict(result="W", date="1993-05-15", promo="WCW",
         event="WCW Worldwide", opponent="Todd Zane",
         stip="WCW debut", title=""),
    dict(result="W", date="1993-06-05", promo="WCW", type="tag",
         event="WCW", opponent="Paul Orndorff & Dick Slater",
         stip="With Junkyard Dog, by disqualification", title=""),
    dict(result="L", date="1993-10-07", promo="WCW",
         event="House show, Kokomo", opponent="Maxx Payne",
         stip="His last WCW match of 1993", title=""),
    dict(result="NC", date="1993-11-13", promo="ECW",
         event="November to Remember", opponent="The Sandman",
         stip="No contest", title=""),
    # ---- WWF, 1996-1997
    dict(result="W", date="1996-09-12", promo="WWF",
         event="House show, Miami", opponent="Alex Porteau",
         stip="As the masked Who; last match of that run", title=""),
    dict(result="W", date="1997-07-06", promo="WWF", type="tag", landmark=True,
         event="Canadian Stampede", opponent="Austin, Shamrock, Goldust & Legion of Doom",
         stip="Ten-man, the 1997 Hart Foundation, Calgary", title=""),
    dict(result="W", date="1997-11-09", promo="WWF", type="tag",
         event="Survivor Series", opponent="Team USA",
         stip="Team Canada wins in Montreal; Vader pinned Neidhart", title=""),
    dict(result="L", date="1997-12-01", promo="WWF",
         event="Raw is War", opponent="Triple H",
         stip="Spray-painted WCW afterward; released the next day", title=""),
    # ---- WCW, 1998
    dict(result="W", date="1998-01-20", promo="WCW",
         event="WCW Saturday Night", opponent="Wayne Bloom",
         stip="Singles", title=""),
    dict(result="W", date="1998-09-13", promo="WCW", type="tag",
         event="Fall Brawl", opponent="The Dancing Fools",
         stip="With the British Bulldog", title=""),
    dict(result="L", date="1998-09-26", promo="WCW", type="tag",
         event="WCW", opponent="Stevie Ray & Vincent",
         stip="His last televised WCW match", title=""),
    # ---- independents and one-offs
    dict(result="L", date="2003-01-17", promo="IND",
         event="Ottawa", opponent="Jim Duggan",
         stip="Singles", title=""),
    dict(result="W", date="2006-09-23", promo="IND",
         event="UXW, Orlando", opponent="Norman Smiley",
         stip="UXW's Florida debut show", title=""),
    dict(result="L", date="2007-12-10", promo="WWF", type="tag",
         event="Raw 15th Anniversary", opponent="Legends battle royal",
         stip="Eliminated by Skinner in the final five; his last WWE ring appearance", title=""),
    dict(result="W", date="2009-11-12", promo="TNA",
         event="TNA Impact", opponent="Jay Lethal",
         stip="Open challenge", title=""),
    dict(result="W", date="2016-03-05", promo="IND", type="tag", landmark=True,
         event="BCW, Williamsport", opponent="Nikolai Volkoff, Clay Dasher & Shawn Andrews",
         stip="Six-man, with Koko B. Ware and Frankie the Pizza Guy; last known match", title=""),
]

DATA = dict(
    slug="jim-neidhart",
    name="Jim Neidhart",
    realname="James Henry Neidhart",
    epithet="The Anvil",
    hook="Record, Titles & the Hart Foundation",
    art="jim-neidhart",

    meta_desc=("Jim \"The Anvil\" Neidhart: California shot put record holder, Stampede Wrestling, "
               "two WWF Tag Team Championships with Bret Hart as the Hart Foundation, the New "
               "Foundation with Owen Hart, the 1997 stable, WCW, Natalya's father, 2019 Hall of "
               "Famer. Full sourced record and career."),
    og_desc=("The Anvil: the shot put record, the anvil toss, the pink and black tag titles of 1987 "
             "and 1990, WrestleMania VII, the New Foundation, 1997 and the Hall of Fame, all sourced."),
    tw_desc="Jim Neidhart: the power half of the Hart Foundation, two-time WWF tag champion, and Natalya's dad.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1978",
    height_imp="6&#8242;2&#8243;",
    weight_lb="281",
    vitals_tagline="The Pink and Black Attack",
    support_note="Watch &middot; Shop &middot; Family",
    sp_items=[
        dict(ic="HF", title="Hart Foundation Gear", sub="Legends merch · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="HOF", title="Hall of Fame 2019", sub="Induction recap · WWE.com",
             tag="Read", href="https://wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2019/article/the-hart-foundation-recap"),
        dict(ic="N", title="Natalya", sub="His daughter's dossier",
             tag="Visit", href="/wrestlers/natalya/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/jimneidhart"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2019 &middot; 2&times; WWF Tag Team Champion &middot; the power half of the Hart Foundation",
    hero_tag="Montebello, California &middot; billed from Reno, Nevada &middot; <em>Stampede &middot; "
             "WWF &middot; WCW &middot; 1978&ndash;2016</em>",
    now_label="LEGACY",
    now_bold="WWE Hall of Fame, Class of 2019",
    now_tail=(" &middot; died August 13, 2018, aged 63 &middot; inducted with Bret Hart as the Hart "
              "Foundation; his daughter Natalya accepted for him"),
    hstats=[
        dict(value="2",    x=True,  label="WWF Tag Titles"),
        dict(value="1973", x=False, label="State Shot Put Record"),
        dict(value="19",   x=False, label="Second WrestleMania VI Win"),
        dict(value="2019", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From the shot put ring to the pink and black",
    vlabel="Est. 1978 &middot; Montebello, California",
    mono="A",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Jim Neidhart</b> was the muscle in the most famous tag team the Hart family produced. "
        "With his brother-in-law Bret Hart he won the WWF Tag Team Championship twice, in 1987 and "
        "1990. Bret was the technician. Neidhart held opponents up for the Hart Attack, laughed "
        "into the camera, and wore pink. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">2&times;</span>'
        '<span class="pull-cap">WWF Tag Team Championship reigns with Bret Hart, January 1987 and August 1990</span></span>'
        "They took the belts from the British Bulldogs at a Tampa taping on January 26, 1987, "
        "with referee Danny Davis looking the other way, and lost them to Strike Force that "
        "October. They won them again from Demolition at SummerSlam on August 27, 1990, two falls "
        "to one, and lost them to the Nasty Boys at WrestleMania VII on March 24, 1991, after a "
        "shot with Jimmy Hart's motorcycle helmet.",

        "He was an athlete before he was a wrestler. At Newport Harbor High School he won the 1973 "
        "California shot put title with a state record of 69 feet 3&frac34; inches, a mark that "
        "stood until 1985. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">69&#8242;3&frac34;&#8243;</span>'
        '<span class="pull-cap">his 1973 California high school shot put record, 12-lb shot</span></span>'
        "He threw at UCLA, then went to preseason camps with the Oakland Raiders and the Dallas "
        "Cowboys, who released him. Stu Hart trained him in Calgary. In Stampede Wrestling he was "
        "&ldquo;The Animal&rdquo; until he won the anvil toss at the Calgary Stampede and kept the "
        "new name. He married Stu's daughter Ellie in 1979 and won the Stampede International Tag "
        "title twice before working Mid-South, Memphis, Florida and New Japan.",

        "After Bret went singles, Neidhart teamed with Owen Hart as the New Foundation and beat "
        "the Orient Express at the 1992 Royal Rumble. In 1994 he turned on Bret at King of the "
        "Ring to help Owen win the tournament. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1997</span>'
        '<span class="pull-cap">Observer Feud of the Year: the Hart Foundation against Stone Cold Steve Austin</span></span>'
        "In 1997 he came back to stand with Bret, Owen, the British Bulldog and Brian Pillman in "
        "the anti-American Hart Foundation. That group beat Austin's team in Calgary at Canadian "
        "Stampede. After Montreal he followed Bret to WCW, where he teamed with the Bulldog in "
        "1998. He worked independents into his sixties; his last known match was in Williamsport, "
        "Pennsylvania, on March 5, 2016.",

        "Jim Neidhart died on August 13, 2018, at his home in Wesley Chapel, Florida. He was 63. "
        "The Pasco County Sheriff's Office said he fell and hit his head, and that no foul play "
        "was suspected. Six days later his daughter Natalya wore his pink-and-black ring jacket "
        "at SummerSlam. On April 6, 2019 she accepted his WWE Hall of Fame induction beside Bret "
        "in Brooklyn. His life outside the ring had rough stretches, including a 2010 arrest in "
        "Florida and a 2012 jail sentence, and two WWE-paid rehab stints. Natalya, who brought him "
        "onto Total Divas, has said he loved the cameras.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "WCW", "ECW", "TNA", "IND"],
        promo_labels={"WWF": "WWF / WWE", "WCW": "WCW", "ECW": "ECW", "TNA": "TNA",
                      "IND": "Independents"},
        stats=[
            ("2&times;", "WWF Tag titles"),
            ("6",        "WrestleManias"),
            ("1985",     "WWF debut"),
            ("1997",     "Hart Foundation stable"),
            ("1998",     "WCW with the Bulldog"),
            ("2016",     "Last known match"),
        ],
        lead=("Thirty-three documented bouts and title changes from 1985 to 2016, a highlight "
              "subset and not a career count. Stampede and Florida title wins are not dated in "
              "any source opened, so they live in the Titles section. No career win&ndash;loss "
              "total is published because none was verified. Filter by promotion or match type, "
              "tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("2&times;", "WWF Tag Team"),
            ("2&times;", "Stampede Int'l Tag"),
            ("1984",     "Florida double"),
            ("2019",     "Hall of Fame"),
        ],
        lead=("A tag specialist with territory gold behind him. Every WWF title he held, he held "
              "with Bret Hart."),
        rows=[
            dict(ic="T", name="WWF World Tag Team Championship", count="2",
                 sub="With Bret Hart &middot; won January 26, 1987 from the British Bulldogs at a Tampa "
                     "taping (aired February 7), lost October 27, 1987 to Strike Force &middot; won "
                     "August 27, 1990 at SummerSlam from Demolition, lost March 24, 1991 at "
                     "WrestleMania VII to the Nasty Boys &middot; an October 30, 1990 loss to the "
                     "Rockers never aired and is not recognized"),
            dict(ic="SI", name="Stampede International Tag Team Championship", count="2",
                 sub="With Hercules Ayala (1980) and Mr. Hito (1983)"),
            dict(ic="MS", name="Mid-South Tag Team Championship", count="1",
                 sub="With Butch Reed, about two and a half months, 1983&ndash;1984"),
            dict(ic="FL", name="NWA Southern Heavyweight Championship (Florida)", count="1",
                 sub="1984, Championship Wrestling from Florida"),
            dict(ic="US", name="NWA United States Tag Team Championship (Florida)", count="1",
                 sub="1984, Championship Wrestling from Florida"),
            dict(ic="A", name="Calgary Stampede anvil toss", count="1",
                 sub="11 feet 2 inches; WWE.com calls it a $500 contest. The win gave him his name"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2019, with Bret Hart as the Hart Foundation &middot; April 6, 2019, "
                     "Barclays Center, Brooklyn &middot; accepted by Natalya"),
            dict(ic="HF", name="Other halls of fame", count="6",
                 sub="Stampede Wrestling (1995), Legends Pro Wrestling (2011), New England Pro "
                     "Wrestling (2014), Canadian Pro-Wrestling (2022, Hart Foundation), Memphis "
                     "Wrestling (2022), and the Canadian Wrestling Hall of Fame"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead=('Family business, three times over. The team has its own page: '
              '<a class="opp-link" href="/tag-teams/the-hart-foundation/">The Hart Foundation</a>.'),
        cards=[
            dict(era="WWF &middot; 1985&ndash;1991",
                 name="The Hart Foundation",
                 members="Jim Neidhart, Bret Hart; managed by Jimmy Hart; Danny Davis in 1987",
                 desc="Bret pitched the team after two draws with Neidhart. Two WWF Tag Team "
                      "Championships, the Hart Attack, and pink and black gear. The run ended at "
                      "WrestleMania VII."),
            dict(era="WWF &middot; 1991&ndash;1992, 1994",
                 name="The New Foundation",
                 members="Jim Neidhart, Owen Hart",
                 desc="Debuted December 1, 1991 on Wrestling Challenge and beat the Orient Express "
                      "at the 1992 Royal Rumble. It ended when Neidhart was fired in February 1992. "
                      "In 1994 he sided with Owen against Bret."),
            dict(era="WWF &middot; 1997",
                 name="The Hart Foundation stable",
                 members="Bret Hart, Owen Hart, British Bulldog, Jim Neidhart, Brian Pillman",
                 desc="Heroes in Canada, villains in the United States. Neidhart returned April 28, "
                      "1997 by attacking Stone Cold Steve Austin. The group beat Austin's team at "
                      "Canadian Stampede on July 6 and broke up after Montreal."),
            dict(era="WCW &middot; 1998",
                 name="Neidhart and the British Bulldog",
                 members="Jim Neidhart, Davey Boy Smith",
                 desc="A tag team formed in February 1998. They beat the Dancing Fools at Fall "
                      "Brawl, the night the Bulldog hurt his back. Both were gone from WCW by the "
                      "end of the year."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One body type, four costumes.",
        cards=[
            dict(mono="AN", era="Stampede &middot; 1978&ndash;1985", name="The Animal, then The Anvil",
                 desc="Stu Hart's pupil and son-in-law. The anvil toss at the Calgary Stampede "
                      "renamed him."),
            dict(mono="PB", era="WWF &middot; 1985&ndash;1992", name="The Pink and Black Anvil",
                 desc="The laughing, goateed powerhouse beside Bret Hart, then beside Owen."),
            dict(mono="?", era="WWF &middot; 1996", name="Who",
                 desc="A masked heel written for Who's on First jokes. He lost his televised "
                      "matches and the gimmick lasted about two months."),
            dict(mono="HF", era="WWF &middot; 1997", name="The Canadian loyalist",
                 desc="Back in pink and black as a member of Bret's anti-American Hart Foundation."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From the shot put circle to the Hall of Fame stage.",
        rows=[
            dict(year="1973", title="State shot put record",
                 desc="Wins the California title for Newport Harbor High with a record that lasts "
                      "until 1985."),
            dict(year="1978", title="Debut",
                 desc="Trained by Stu Hart after the Cowboys release him. SI dates the debut to 1979."),
            dict(year="1979", title="Joins the family",
                 desc="Marries Ellie Hart, Stu's daughter."),
            dict(year="1983", title="Territories",
                 desc="Second Stampede International Tag title, with Mr. Hito, then Mid-South, where "
                      "he wins the tag title with Butch Reed."),
            dict(year="1984", title="Florida gold",
                 desc="Wins the NWA Southern Heavyweight and NWA United States Tag titles."),
            dict(year="1985", title="WWF debut",
                 desc="Beats Tony Garea at Madison Square Garden on January 21 and soon teams with "
                      "Bret Hart under Jimmy Hart."),
            dict(year="1987", title="First tag title",
                 desc="Beats the British Bulldogs on January 26, wins at WrestleMania III, and loses "
                      "the belts to Strike Force on October 27."),
            dict(year="1990", title="Second tag title",
                 desc="Beats the Bolsheviks in 19 seconds at WrestleMania VI and beats Demolition at "
                      "SummerSlam on August 27."),
            dict(year="1991", title="WrestleMania VII and the New Foundation",
                 desc="Loses the belts to the Nasty Boys on March 24, calls Wrestling Challenge for "
                      "five months, and debuts the New Foundation with Owen Hart on December 1."),
            dict(year="1992", title="Fired, then Japan",
                 desc="Leaves the WWF in February. Works the G1 Climax and a tag league for New Japan."),
            dict(year="1993", title="WCW and ECW",
                 desc="Debuts in WCW on May 15 and leaves in October. Wrestles The Sandman to a no "
                      "contest at November to Remember."),
            dict(year="1994", title="Turns on Bret",
                 desc="Helps Owen win King of the Ring and locks Bret in the cage at SummerSlam."),
            dict(year="1996", title="Who",
                 desc="Returns July 6 under a mask. Last match of the run September 12."),
            dict(year="1997", title="The Hart Foundation stable",
                 desc="Attacks Stone Cold Steve Austin on April 28, wins at Canadian Stampede July 6, "
                      "and leaves after Montreal on December 2."),
            dict(year="1998", title="WCW with the Bulldog",
                 desc="Returns on Nitro January 12, teams with the British Bulldog, and is released "
                      "in October."),
            dict(year="2007", title="Raw 15th Anniversary",
                 desc="His last WWE ring appearance, a legends battle royal on December 10."),
            dict(year="2009", title="TNA one-off",
                 desc="Beats Jay Lethal in an open challenge on Impact, November 12."),
            dict(year="2016", title="Last known match",
                 desc="Six-man win with Koko B. Ware in Williamsport on March 5."),
            dict(year="2018", title="Death",
                 desc="Dies at home in Wesley Chapel, Florida, on August 13, aged 63."),
            dict(year="2019", title="Hall of Fame",
                 desc="Inducted with Bret Hart on April 6 in Brooklyn. Natalya accepts for him."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The teams that traded belts with the Harts.",
        cards=[
            dict(name="British Bulldog",
                 desc="Neidhart and Bret took the tag titles from the Bulldogs on January 26, 1987 "
                      "and beat them again at WrestleMania III. A decade later the Bulldog was his "
                      "stablemate and then his WCW partner."),
            dict(name="Demolition",
                 desc="Ax pinned Bret with a megaphone at SummerSlam 1988. The Harts won the belts "
                      "from Smash and Crush at SummerSlam 1990, two falls to one."),
            dict(name="Tito Santana",
                 desc="With Rick Martel as Strike Force, he ended the first Hart Foundation reign on "
                      "October 27, 1987, when Neidhart submitted to the Boston crab."),
            dict(name="The Nasty Boys",
                 desc="Took the belts at WrestleMania VII after Jimmy Hart, the Harts' old manager, "
                      "distracted the referee and the motorcycle helmet came out."),
            dict(name="Bret Hart",
                 desc="His partner, brother-in-law and, in 1994, his target. Neidhart sided with Owen "
                      "and locked Bret in the SummerSlam cage. They were back together by 1997."),
            dict(name="Stone Cold Steve Austin",
                 desc="Neidhart's 1997 return was an attack on Austin. The feud with the Hart "
                      "Foundation was the Observer's Feud of the Year."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Family",
        lead="On camera with the family.",
        rows=[
            dict(when="1991", title="Wrestling Challenge", kind="TV",
                 desc="Color commentary beside Gorilla Monsoon and Bobby Heenan, March to August 1991."),
            dict(when="2010", title="Hart and Soul: The Hart Family Anthology", kind="DVD",
                 desc="WWE's Hart family set, released April 6, 2010, which featured him."),
            dict(when="2013–19", title="Total Divas", kind="TV",
                 desc="Appeared with Natalya and his wife; the show ran 2013 to 2019. Natalya said in "
                      "2025 that he was a trip on that show and loved the cameras."),
            dict(when="2018", title="SummerSlam ring jacket", kind="Tribute",
                 desc="Six days after his death, Natalya wore his pink and black jacket at ringside."),
            dict(when="2019", title="Hall of Fame speech", kind="Ceremony",
                 desc="Natalya read the speech she said he would have given. Bret closed by saying he "
                      "prayed to be led straight to The Anvil."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("12", "Years his state record stood"),
            ("19", "Seconds at WrestleMania VI"),
            ("2",  "WWF Tag Team titles"),
        ],
        rows=[
            dict(name="California high school shot put record",
                 sub="69 feet 3 and three-quarter inches with the 12-lb shot, 1973; it stood until 1985."),
            dict(name="Preseason with two NFL teams",
                 sub="The Oakland Raiders and the Dallas Cowboys. No years were verified."),
            dict(name="Two WWF Tag Team Championships",
                 sub="With Bret Hart, won January 26, 1987 and August 27, 1990."),
            dict(name="A 19-second WrestleMania win",
                 sub="Over the Bolsheviks at WrestleMania VI, April 1, 1990, Toronto."),
            dict(name="1997 Observer Feud of the Year",
                 sub="The Hart Foundation against Stone Cold Steve Austin."),
            dict(name="WWE Hall of Fame, 2019",
                 sub="With Bret Hart. Natalya accepted for her father."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Wikipedia also "
                  "lists smaller titles (MEWF, PWF, PWO, TRCW, UWA) whose dates were not verified."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/jimneidhart"),
        dict(k="WWE.com", v="Jim \"The Anvil\" Neidhart passes away",
             href="https://www.wwe.com/article/jim-the-anvil-neidhart-passes-away"),
        dict(k="WWE.com", v="Hart Foundation Hall of Fame recap",
             href="https://wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2019/article/the-hart-foundation-recap"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Jim_Neidhart"),
        dict(k="Sports Illustrated", v="Obituary, August 13, 2018",
             href="https://www.si.com/wrestling/2018/08/13/jim-the-anvil-neidhart-death-wwe-legend"),
        dict(k="Prowrestling.net", v="Police say a fall led to his death",
             href="https://prowrestling.net/site/2018/08/13/police-say-a-fall-led-to-jim-neidharts-death/"),
        dict(k="The Sports Examiner", v="His shot put career",
             href="https://www.thesportsexaminer.com/athletics-jim-the-anvil-neidhart-passes-at-63/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/jim-neidhart.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="How did Jim Neidhart die?",
            a="He died at his home in Wesley Chapel, Florida, on August 13, 2018, aged 63. The Pasco "
              "County Sheriff's Office said he fell and hit his head, and that no foul play was "
              "suspected.",
            q_ld="How did Jim Neidhart die?",
            a_ld="Jim Neidhart died at his home in Wesley Chapel, Florida, on August 13, 2018, at age "
                 "63. The Pasco County Sheriff's Office said he fell and hit his head and that no foul "
                 "play was suspected."),
        dict(
            q="How many tag titles did the Hart Foundation win?",
            a="Two WWF Tag Team Championships. They beat the British Bulldogs on January 26, 1987 and "
              "Demolition at SummerSlam on August 27, 1990.",
            q_ld="How many times did the Hart Foundation win the WWF Tag Team Championship?",
            a_ld="Bret Hart and Jim Neidhart won the WWF Tag Team Championship twice as the Hart "
                 "Foundation: on January 26, 1987 over the British Bulldogs, and on August 27, 1990 "
                 "at SummerSlam over Demolition."),
        dict(
            q="Who beat the Hart Foundation at WrestleMania VII?",
            a="The Nasty Boys, on March 24, 1991. Jimmy Hart distracted the referee and Neidhart was "
              "hit with Jimmy Hart's motorcycle helmet. Sources differ on which Nasty Boy swung it.",
            q_ld="Who beat the Hart Foundation at WrestleMania VII?",
            a_ld="The Nasty Boys beat the Hart Foundation for the WWF Tag Team Championship at "
                 "WrestleMania VII on March 24, 1991, after Jim Neidhart was hit with Jimmy Hart's "
                 "motorcycle helmet."),
        dict(
            q="Did Jim Neidhart play in the NFL?",
            a="He went to preseason camps with the Oakland Raiders and the Dallas Cowboys and played "
              "preseason games. The Cowboys released him, and he went to Calgary to train with Stu Hart.",
            q_ld="Did Jim Neidhart play in the NFL?",
            a_ld="Jim Neidhart practiced and played preseason games with the Oakland Raiders and the "
                 "Dallas Cowboys. He was released by the Cowboys and then trained as a wrestler under "
                 "Stu Hart in Calgary."),
        dict(
            q="Why was he called The Anvil?",
            a="He won the anvil toss at the Calgary Stampede, throwing it 11 feet 2 inches. Before "
              "that he wrestled in Stampede as The Animal.",
            q_ld="Why was Jim Neidhart called The Anvil?",
            a_ld="Jim Neidhart won an anvil-throwing contest at the Calgary Stampede, which gave him "
                 "the nickname The Anvil. He had previously been called The Animal."),
        dict(
            q="Is Natalya Jim Neidhart's daughter?",
            a="Yes. Natalie Neidhart, who wrestles as Natalya, is one of his three daughters with "
              "Ellie Hart. That makes Bret Hart and Owen Hart her uncles.",
            q_ld="Is Natalya the daughter of Jim Neidhart?",
            a_ld="Yes. Natalya (Natalie Neidhart) is the daughter of Jim Neidhart and Ellie Hart, a "
                 "daughter of Stu Hart, which makes Bret Hart and Owen Hart her uncles."),
        dict(
            q="Was Jim Neidhart on Total Divas?",
            a="Yes. He appeared with Natalya and his wife. Natalya said in 2025 that he loved having "
              "the cameras on him.",
            q_ld="Was Jim Neidhart on Total Divas?",
            a_ld="Yes. Jim Neidhart appeared on the E! series Total Divas with his daughter Natalya."),
        dict(
            q="What was the New Foundation?",
            a="Neidhart's team with Owen Hart. It debuted on December 1, 1991 and beat the Orient "
              "Express at the 1992 Royal Rumble before Neidhart left the WWF that February.",
            q_ld="What was the New Foundation in WWF?",
            a_ld="The New Foundation was the WWF tag team of Jim Neidhart and Owen Hart. It debuted "
                 "on December 1, 1991 and beat the Orient Express at the 1992 Royal Rumble."),
        dict(
            q="Was Jim Neidhart in the 1997 Hart Foundation?",
            a="Yes. He returned on April 28, 1997 by attacking Stone Cold Steve Austin and joined "
              "Bret, Owen, the British Bulldog and Brian Pillman. They won at Canadian Stampede on "
              "July 6, 1997.",
            q_ld="Was Jim Neidhart part of the 1997 Hart Foundation?",
            a_ld="Yes. Jim Neidhart joined Bret Hart, Owen Hart, the British Bulldog and Brian Pillman "
                 "in the 1997 Hart Foundation. The group beat Stone Cold Steve Austin's team at Canadian "
                 "Stampede on July 6, 1997."),
        dict(
            q="Is Jim Neidhart in the WWE Hall of Fame?",
            a="Yes, Class of 2019, with Bret Hart as the Hart Foundation. The ceremony was April 6, "
              "2019 in Brooklyn, and Natalya accepted for him.",
            q_ld="Is Jim Neidhart in the WWE Hall of Fame?",
            a_ld="Yes. Jim Neidhart was inducted into the WWE Hall of Fame Class of 2019 with Bret "
                 "Hart as the Hart Foundation. His daughter Natalya accepted on his behalf."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="James Henry Neidhart"),
        dict(label="Born", value="February 8, 1955", sub="Montebello, California"),
        dict(label="Died", value="August 13, 2018", sub="Wesley Chapel, Florida &middot; aged 63"),
        dict(label="Billed from", value="Reno, Nevada", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;2&#8243;", sub="188 cm &middot; as billed"),
        dict(label="Weight", value="281 lb", sub="127 kg &middot; as billed"),
        dict(label="Trained by", value="Stu Hart"),
        dict(label="Debut", value="1978", sub="SI says 1979"),
        dict(label="WWF debut", value="January 21, 1985", sub="Madison Square Garden"),
        dict(label="Last known match", value="March 5, 2016", sub="BCW, Williamsport, Pennsylvania"),
        dict(label="Signature", value="Hart Attack", sub="with Bret Hart &middot; Anvil Flattener"),
        dict(label="Hall of Fame", value="Class of 2019", sub="with Bret Hart"),
        dict(label="Also known as", value="The Anvil &middot; The Animal &middot; Who"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1955-02-08",
    bornplace="Montebello, California, United States",
    nationality="United States",
    height_cm=188,
    weight_kg=127,
    ld=dict(
        alternateName=["The Anvil", "Jim \"The Anvil\" Neidhart", "James Henry Neidhart", "Who"],
        deathDate="2018-08-13",
        award=["WWF World Tag Team Championship (2 reigns, with Bret Hart, 1987 and 1990)",
               "Stampede International Tag Team Championship (2 reigns)",
               "Mid-South Tag Team Championship (1 reign, with Butch Reed)",
               "NWA Southern Heavyweight Championship, Florida (1984)",
               "NWA United States Tag Team Championship, Florida (1984)",
               "WWE Hall of Fame (Class of 2019, The Hart Foundation)",
               "Stampede Wrestling Hall of Fame (1995)",
               "Canadian Pro-Wrestling Hall of Fame (2022)"],
        knowsAbout=["Professional wrestling", "WWE", "Tag team wrestling", "Stampede Wrestling",
                    "Shot put"],
        description="Jim \"The Anvil\" Neidhart was an American professional wrestler and 2019 WWE "
                    "Hall of Fame inductee. A California high school shot put record holder who "
                    "went to Oakland Raiders and Dallas Cowboys preseason camps, he trained under "
                    "Stu Hart and won the WWF Tag Team Championship twice with Bret Hart as the Hart "
                    "Foundation, in 1987 and 1990. He later teamed with Owen Hart as the New "
                    "Foundation, joined the 1997 Hart Foundation stable, and wrestled in WCW. He is "
                    "the father of WWE wrestler Natalya. He died on August 13, 2018, aged 63.",
        sameAs=["https://www.wwe.com/superstars/jimneidhart",
                "https://en.wikipedia.org/wiki/Jim_Neidhart"],
    ),
)
