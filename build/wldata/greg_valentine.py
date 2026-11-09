# -*- coding: utf-8 -*-
"""Greg "The Hammer" Valentine - dossier data.

Compiled November 9, 2026, from data/greg-valentine.md (every fact there carries a
URL). New page: no old Wrestle Lore page existed to harvest. He is living and
retired; his last match was November 15, 2019. The "now" fields describe that
standing plus the 2026 autobiography, never invented activity.

Deliberate omissions:
  * No Signature section. No star rating for any Valentine match was verified,
    including the Starrcade '83 dog collar match.
  * No walk-out band. His entrance theme was not confirmed in an opened source.
  * No career win-loss total. Cagematch is JS-gated and none was verified.
  * No social links. No official account was verified.
  * Bouts with no exact day in the sources (the 1970 Angelo Mosca debut, the
    February 1979 Backlund draw, the January 1982 Spectrum cage match, the April
    1989 Garvin retirement match) and bouts with no stated result (WrestleMania
    VI, Survivor Series 1993 as The Blue Knight, the 1996 Nitro match with Randy
    Savage) are in the prose, not the record table.
"""

ROWS = [
    # ---- NWA / Mid-Atlantic
    dict(result="W", date="1976-12-26", promo="NWA", type="tag", landmark=True,
         event="Mid-Atlantic, Greensboro", opponent="Gene Anderson & Ole Anderson",
         stip="With Ric Flair; first NWA World Tag Team title reign", title="NWA World Tag Team (Mid-Atlantic)"),
    dict(result="L", date="1978-04-09", promo="NWA",
         event="Mid-Atlantic Championship Wrestling", opponent="Ken Patera",
         stip="Title change", title="NWA Mid-Atlantic Heavyweight"),
    dict(result="W", date="1980-07-26", promo="NWA", landmark=True,
         event="House show, Charlotte", opponent="Ric Flair",
         stip="Turned on his partner; reign not recognized by WWE", title="NWA United States Heavyweight"),
    dict(result="L", date="1980-11-24", promo="NWA",
         event="House show, Greenville, SC", opponent="Ric Flair",
         stip="Ends a 121-day reign", title="NWA United States Heavyweight"),
    # ---- WWF 1981
    dict(result="L", date="1981-10-19", promo="WWF",
         event="New York City", opponent="Bob Backlund",
         stip="Backlund's pin, but a dazed referee hands Valentine the belt; title held up",
         title="WWF Championship"),
    dict(result="L", date="1981-11-23", promo="WWF",
         event="New York City", opponent="Bob Backlund",
         stip="Rematch for the held-up title, Backlund wins clean", title="WWF Championship"),
    # ---- NWA 1982-83
    dict(result="W", date="1982-11-04", promo="NWA",
         event="House show, Norfolk, VA", opponent="Wahoo McDaniel",
         stip="Sir Oliver Humperdink helps; 163-day reign", title="NWA United States Heavyweight"),
    dict(result="L", date="1983-04-16", promo="NWA",
         event="House show, Greensboro", opponent="Roddy Piper",
         stip="Title change", title="NWA United States Heavyweight"),
    dict(result="W", date="1983-05-01", promo="NWA",
         event="House show, Greensboro", opponent="Roddy Piper",
         stip="Referee stops it over a cut above Piper's left ear", title="NWA United States Heavyweight"),
    dict(result="L", date="1983-11-24", promo="NWA", landmark=True,
         event="Starrcade '83, Greensboro", opponent="Roddy Piper",
         stip="Dog collar match, 16:08, non-title; Piper pins him after the chain", title=""),
    dict(result="L", date="1983-12-14", promo="NWA",
         event="House show, Shelby, NC", opponent="Dick Slater",
         stip="Ends a 228-day reign, just before the WWF", title="NWA United States Heavyweight"),
    # ---- WWF 1984-1992
    dict(result="W", date="1984-09-24", promo="WWF", landmark=True,
         event="Maple Leaf Wrestling, London, Ontario", opponent="Tito Santana",
         stip="Title change, 2:52; the start of a 285-day reign", title="WWF Intercontinental"),
    dict(result="L", date="1985-03-31", promo="WWF", landmark=True,
         event="WrestleMania I", opponent="Junkyard Dog",
         stip="Countout; walked out and kept the belt", title="WWF Intercontinental"),
    dict(result="L", date="1985-07-06", promo="WWF", landmark=True,
         event="Civic Center, Baltimore", opponent="Tito Santana",
         stip="Steel cage, 10:25; Valentine smashes the belt afterward", title="WWF Intercontinental"),
    dict(result="W", date="1985-08-24", promo="WWF", type="tag", landmark=True,
         event="The Spectrum, Philadelphia", opponent="The U.S. Express (Barry Windham & Mike Rotunda)",
         stip="With Brutus Beefcake as The Dream Team; Valiant's cigar in Windham's eye",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1986-04-07", promo="WWF", type="tag", landmark=True,
         event="WrestleMania 2, Rosemont", opponent="The British Bulldogs",
         stip="With Beefcake, 13:03; Ozzy Osbourne in the Bulldogs' corner", title="WWF Tag Team Championship"),
    dict(result="L", date="1986-07-14", promo="WWF", type="tag",
         event="King of the Ring 1986", opponent="The British Bulldogs",
         stip="Steel cage, with Beefcake", title=""),
    dict(result="W", date="1987-01-06", promo="WWF", type="tag",
         event="WWF", opponent="Tito Santana, Pedro Morales & Hillbilly Jim",
         stip="With Beefcake and Dino Bravo; countout, 4:35", title=""),
    dict(result="W", date="1987-03-29", promo="WWF", type="tag", landmark=True,
         event="WrestleMania III", opponent="The Fabulous Rougeaus",
         stip="With Beefcake; Bravo interferes, then he and Valentine drop Beefcake", title=""),
    dict(result="L", date="1987-11-26", promo="WWF", type="tag",
         event="Survivor Series", opponent="Ten-team elimination field",
         stip="New Dream Team with Bravo; Paul Roma pins Valentine", title=""),
    dict(result="W", date="1988-03-27", promo="WWF",
         event="WrestleMania IV", opponent="Ricky Steamboat",
         stip="Tournament first round, 9:12", title="WWF Championship (vacant)"),
    dict(result="L", date="1988-03-27", promo="WWF",
         event="WrestleMania IV", opponent="Randy Savage",
         stip="Tournament quarterfinal, pinfall, 6:06", title="WWF Championship (vacant)"),
    dict(result="L", date="1989-04-02", promo="WWF", type="tag",
         event="WrestleMania V", opponent="The Hart Foundation",
         stip="With The Honky Tonk Man", title=""),
    dict(result="L", date="1989-08-28", promo="WWF",
         event="SummerSlam", opponent="Hercules",
         stip="Ring announcer Ronnie Garvin reverses the decision after Valentine cheats", title=""),
    dict(result="L", date="1990-01-21", promo="WWF", landmark=True,
         event="Royal Rumble 1990", opponent="Ronnie Garvin",
         stip="Submission match; Garvin uses the Heartbreaker, then a sharpshooter", title=""),
    dict(result="W", date="1990-11-22", promo="WWF", type="tag",
         event="Survivor Series", opponent="Dusty Rhodes's Dream Team",
         stip="Million Dollar Team with DiBiase, The Undertaker, Honky Tonk Man; Undertaker's debut",
         title=""),
    dict(result="L", date="1990-12-01", promo="WWF", type="tag",
         event="WWF", opponent="The Hart Foundation",
         stip="Rhythm and Blues tag title challenge", title="WWF Tag Team Championship"),
    dict(result="L", date="1990-12-28", promo="WWF",
         event="WWF", opponent="Saba Simba",
         stip="Disqualification, 8:29", title=""),
    dict(result="L", date="1991-01-19", promo="WWF", type="tag",
         event="Royal Rumble 1991", opponent="The 1991 Rumble field",
         stip="About 44 minutes in the match", title=""),
    dict(result="L", date="1991-03-24", promo="WWF",
         event="WrestleMania VII", opponent="Earthquake", stip="Singles", title=""),
    dict(result="L", date="1991-08-26", promo="WWF",
         event="SummerSlam", opponent="Irwin R. Schyster", stip="Singles", title=""),
    dict(result="L", date="1992-01-19", promo="WWF", type="tag",
         event="Royal Rumble 1992", opponent="The 1992 Rumble field",
         stip="Attacks Ric Flair, then Repo Man eliminates him", title="WWF Championship (vacant)"),
    dict(result="W", date="1992-01-25", promo="WWF",
         event="House show, Chicago", opponent="Skinner",
         stip="His last match of the WWF run", title=""),
    # ---- WCW 1992
    dict(result="L", date="1992-05-17", promo="WCW", type="tag",
         event="WrestleWar 92", opponent="The Freebirds",
         stip="With Terry Taylor; titles change hands", title="WCW United States Tag Team"),
    dict(result="W", date="1992-06-20", promo="WCW",
         event="Beach Blast", opponent="Marcus Bagwell", stip="Pinfall", title=""),
    dict(result="L", date="1992-09-02", promo="WCW", type="tag",
         event="Clash of the Champions XX", opponent="Arn Anderson & Bobby Eaton",
         stip="With Dick Slater, a heel vs heel match", title=""),
    # ---- WWF 1994
    dict(result="L", date="1994-01-22", promo="WWF", type="tag",
         event="Royal Rumble 1994", opponent="The 1994 Rumble field",
         stip="More than 20 minutes, eliminated by Rick Martel", title=""),
    # ---- WCW 1998
    dict(result="W", date="1998-02-17", promo="WCW",
         event="WCW", opponent="Pat Tanaka",
         stip="His last WCW match", title=""),
    # ---- independents
    dict(result="W", date="1998-06-26", promo="IND", type="tag",
         event="National Wrestling Conference, Sacramento", opponent="Jake Roberts & Koko B. Ware",
         stip="Rhythm and Blues reunion with The Honky Tonk Man", title=""),
    dict(result="W", date="1999-10-10", promo="IND",
         event="Heroes of Wrestling", opponent="George Steele", stip="Pinfall", title=""),
    dict(result="W", date="2000-10-17", promo="IND", type="tag",
         event="All Star Wrestling, London", opponent="Spinner McKenzie & Drew McDonald",
         stip="With Yokozuna, in Yokozuna's last match", title=""),
    dict(result="W", date="2003-11-01", promo="IND", type="tag",
         event="Road Warrior Hawk Memorial Show", opponent="The Powers of Pain",
         stip="With Beefcake, the first Dream Team match in 16 years", title=""),
    dict(result="W", date="2005-01-29", promo="IND",
         event="IWA", opponent="Battle royal field",
         stip="Wins the title in a battle royal", title="IWA Heavyweight"),
    dict(result="L", date="2005-08-27", promo="IND",
         event="WrestleReunion 2", opponent="Tito Santana",
         stip="Title change, 21 years after their IC feud", title="IWA Heavyweight"),
    dict(result="L", date="2005-11-11", promo="IND", type="tag",
         event="Power Wrestling Alliance, Dix Hills, NY", opponent="Jim Duggan & Tito Santana",
         stip="With Beefcake", title=""),
    dict(result="W", date="2007-11-09", promo="IND", type="tag",
         event="BCW", opponent="Brandon Tatum & Dinn T. Moore",
         stip="With Beefcake; title change", title="BCW Tag Team"),
    dict(result="L", date="2008-01-12", promo="IND", type="tag",
         event="BCW", opponent="Hardcore Craig & Steve Stone",
         stip="With Beefcake; title change", title="BCW Tag Team"),
    dict(result="W", date="2019-11-15", promo="IND", type="tag", landmark=True,
         event="East Coast Pro Wrestling, Franklin, NJ", opponent="Pete Nixon & The Executioner",
         stip="With Andrew Anderson; his last match, 49 years after his debut", title=""),
]

DATA = dict(
    slug="greg-valentine",
    name="Greg Valentine",
    realname="Jonathan Anthony Wisniski",
    epithet="The Hammer",
    hook="Record, Titles & the Figure-Four",
    art="greg-valentine",

    meta_desc=("Greg \"The Hammer\" Valentine: Johnny Valentine's son, three-time NWA United States "
               "champion, the Starrcade '83 dog collar match with Roddy Piper, WWF Intercontinental "
               "champion for 285 days, Dream Team tag champion with Brutus Beefcake, 2004 Hall of "
               "Famer. Full sourced record."),
    og_desc=("The Hammer: Flair's partner, Piper's dog collar opponent, Santana's IC rival, the Dream "
             "Team and Rhythm and Blues, all sourced."),
    tw_desc="Greg Valentine: 49 years in the ring, one figure-four, and the man who smashed the old Intercontinental belt.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1970",
    height_imp="6&#8242;0&#8243;",
    weight_lb="243",
    vitals_tagline="The Hammer",
    support_note="Merch &middot; Book &middot; Profile",
    sp_items=[
        dict(ic="$", title="Legends Merch", sub="WWE Shop", tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="FV", title="Forever Valentine", sub="His 2026 autobiography", tag="Read",
             href="https://pwinsider.com/article/209052/greg-valentine-autobiography-released.html?p=1"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/gregvalentine"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2004 &middot; Intercontinental Champion 1984&ndash;85 &middot; the figure-four",
    hero_tag="Seattle, Washington &middot; <em>Mid-Atlantic &middot; WWF &middot; WCW &middot; "
             "1970&ndash;2019 in the ring</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer, author",
    now_tail=(" &middot; last match November 15, 2019; his autobiography Forever Valentine, "
              "written with Kenny Casanova, was released in June 2026"),
    hstats=[
        dict(value="285",  x=False, label="Day IC Title Reign"),
        dict(value="3",    x=True,  label="NWA U.S. Title Reigns"),
        dict(value="49",   x=False, label="Years in the Ring"),
        dict(value="2004", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From Johnny Valentine's son to the man who broke the belt",
    vlabel="Est. 1970 &middot; Seattle, Washington",
    mono="GV",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Greg Valentine</b> was the second-generation heel who made the figure-four leglock a "
        "weapon for 49 years. He was born Jonathan Anthony Wisniski in Seattle on September 20, "
        "1951, the son of the wrestler Johnny Valentine. Stu Hart trained him in Calgary and The "
        "Sheik in Detroit, and he debuted in 1970 with a five-minute loss to Angelo Mosca. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">285</span>'
        '<span class="pull-cap">days as WWF Intercontinental Champion, September 24, 1984 to July 6, 1985</span></span>'
        "He worked as Johnny Fargo and as Johnny Valentine Jr. before he became Greg &ldquo;The "
        "Hammer&rdquo; Valentine in Florida. In August 1976 he took his father's place in Jim "
        "Crockett's Mid-Atlantic territory. Johnny Valentine had broken his back in a 1975 plane "
        "crash and could not wrestle again.",

        "The Mid-Atlantic made him. He and Ric Flair won the NWA World Tag Team Championship on "
        "December 26, 1976. He broke Wahoo McDaniel's leg in Raleigh on June 11, 1977, then wore a "
        "T-shirt that said so. In 1980 he turned on Flair with a hickory cane and took his United "
        "States title. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3&times;</span>'
        '<span class="pull-cap">NWA United States Championship reigns, 1980&ndash;1983; WWE recognizes two</span></span>'
        "His 1983 feud with Roddy Piper went after Piper's damaged left ear. They traded the U.S. "
        "title in April and May, and at the first Starrcade on November 24, 1983, Piper beat him "
        "in a dog collar match with a steel chain between them.",

        "In the WWF he beat Tito Santana for the Intercontinental Championship on September 24, "
        "1984 and held it for 285 days. He kept it at WrestleMania I by walking out on Junkyard "
        "Dog. Santana won it back in a Baltimore cage on July 6, 1985, and Valentine smashed the "
        "old belt in the ring. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1&times;</span>'
        '<span class="pull-cap">WWF Tag Team Championship with Brutus Beefcake as The Dream Team, August 1985 to April 1986</span></span>'
        "Seven weeks later he and Brutus Beefcake, The Dream Team, won the WWF Tag Team "
        "Championship from the U.S. Express. The British Bulldogs took it at WrestleMania 2. "
        "After WrestleMania III he and Dino Bravo dropped Beefcake. In 1988 he beat Ricky "
        "Steamboat in the WrestleMania IV tournament. Later he dyed his hair black, picked up a "
        "guitar and joined The Honky Tonk Man as Rhythm and Blues.",

        "A few points get garbled. Piper won the Starrcade '83 match, and it was not for the "
        "title. Valentine never held the WWF Championship. On October 19, 1981, a dazed referee "
        "handed him Bob Backlund's belt after Backlund had pinned him, and the title was held up "
        "until Backlund won the rematch. Wikipedia counts three U.S. title reigns. WWE counts two, "
        "because it does not recognize the July 1980 reign.",

        "He left the WWF in January 1992 and worked two stints in WCW, winning the U.S. Tag Team "
        "title with Terry Taylor. He came back once more as the masked Blue Knight at Survivor "
        "Series 1993. Jimmy Hart inducted him into the WWE Hall of Fame on March 13, 2004, and he "
        "dedicated it to his father. He wrestled his last match on November 15, 2019 in Franklin, "
        "New Jersey. As of November 9, 2026 he is retired, and his autobiography, Forever "
        "Valentine, came out in June 2026.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["NWA", "WWF", "WCW", "IND"],
        promo_labels={"NWA": "NWA / Mid-Atlantic", "WWF": "WWF", "WCW": "WCW", "IND": "Independents"},
        stats=[
            ("285",      "Day IC reign"),
            ("3&times;", "U.S. titles"),
            ("1&times;", "WWF Tag title"),
            ("4&times;", "NWA World Tag"),
            ("1970",     "Debut"),
            ("2019",     "Last match"),
        ],
        lead=("Forty-eight documented bouts and title changes from 1976 to 2019, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none was "
              "verified. Matches with no exact day in the sources, and matches whose result the "
              "sources do not state, are in the prose instead. Filter by promotion or match type, "
              "tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "World title reigns"),
            ("1&times;", "Intercontinental"),
            ("3&times;", "NWA United States"),
            ("2004",     "Hall of Fame"),
        ],
        lead=("No world title, and a long list of the belts just below it. Counts follow "
              "Wikipedia&rsquo;s championship list. Where WWE&rsquo;s count differs, both are given."),
        rows=[
            dict(ic="IC", name="WWF Intercontinental Heavyweight Championship", count="1",
                 sub="September 24, 1984, London, Ontario, from Tito Santana &middot; <b>285 days</b> "
                     "&middot; lost to Santana in a steel cage, July 6, 1985, Baltimore"),
            dict(ic="T", name="WWF World Tag Team Championship", count="1",
                 sub="With Brutus Beefcake as The Dream Team &middot; August 24, 1985, the Spectrum, "
                     "from the U.S. Express &middot; lost to the British Bulldogs at WrestleMania 2, "
                     "April 7, 1986"),
            dict(ic="US", name="NWA United States Heavyweight Championship", count="3",
                 sub="July 26, 1980 from Ric Flair, 121 days, not recognized by WWE &middot; November "
                     "4, 1982 from Wahoo McDaniel, 163 days &middot; May 1, 1983 from Roddy Piper, 228 "
                     "days, lost to Dick Slater December 14, 1983 &middot; WWE counts two"),
            dict(ic="WT", name="NWA World Tag Team Championship (Mid-Atlantic)", count="4",
                 sub="With Ric Flair twice, from December 26, 1976 and again October 30, 1977, "
                     "stripped April 1978 &middot; with Baron von Raschke &middot; with Ray Stevens, 1980"),
            dict(ic="MA", name="NWA Mid-Atlantic Heavyweight Championship", count="2",
                 sub="Lost one reign to Ken Patera, April 9, 1978"),
            dict(ic="MT", name="NWA Mid-Atlantic Tag Team Championship", count="1",
                 sub="With Ric Flair, June 30 to August 22, 1977"),
            dict(ic="TV", name="NWA Mid-Atlantic / NWA Television Championship", count="4",
                 sub="Two Mid-Atlantic TV and two NWA TV reigns, per Wikipedia&rsquo;s list, undated"),
            dict(ic="UT", name="WCW United States Tag Team Championship", count="1",
                 sub="With Terry Taylor, February 1992 &middot; lost to the Freebirds at WrestleWar, "
                     "May 17, 1992"),
            dict(ic="NF", name="NWF World Tag Team Championship", count="4",
                 sub="With Don Fargo as the Fargo Brothers, early 1970s"),
            dict(ic="IW", name="IWA Heavyweight Championship", count="1",
                 sub="Battle royal, January 29, 2005 &middot; lost to Tito Santana, August 27, 2005"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2004 &middot; March 13, 2004, inducted by Jimmy Hart"),
            dict(ic="PH", name="Professional Wrestling Hall of Fame", count="1", sub="Class of 2016"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He did his best work beside someone, and then he usually turned on them.",
        cards=[
            dict(era="Early 1970s",
                 name="The Fargo Brothers",
                 members="Johnny Fargo (Valentine), Don Fargo",
                 desc="Four NWF World Tag Team title reigns and a Western States tag title, in "
                      "Buffalo, Cleveland and Texas."),
            dict(era="Mid-Atlantic &middot; 1976&ndash;1978",
                 name="With Ric Flair",
                 members="Ric Flair, Greg Valentine",
                 desc="Two NWA World Tag Team reigns and a Mid-Atlantic tag title. Eddie Graham "
                      "stripped them in April 1978. Valentine turned on Flair in 1980."),
            dict(era="WWF &middot; 1985&ndash;1987",
                 name="The Dream Team",
                 members="Greg Valentine, Brutus Beefcake; managed by Johnny Valiant",
                 desc="WWF Tag Team champions from August 24, 1985 to WrestleMania 2. The team ended "
                      "at WrestleMania III when Valentine and Dino Bravo dropped Beefcake. They "
                      "reunited on independents from 2003."),
            dict(era="WWF &middot; 1987",
                 name="The New Dream Team",
                 members="Greg Valentine, Dino Bravo; managed by Johnny Valiant",
                 desc="Valentine was pinned by Paul Roma at the first Survivor Series, and the team "
                      "split quietly."),
            dict(era="WWF &middot; 1988&ndash;1990",
                 name="Rhythm and Blues",
                 members="Greg Valentine, The Honky Tonk Man; managed by Jimmy Hart",
                 desc="Black hair, shades and guitars. Diamond Dallas Page drove them to the ring in a "
                      "pink Cadillac at WrestleMania VI. They lost to the Hart Foundation at "
                      "WrestleMania V and in several title tries in late 1990."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Five names before the one that stuck, and a mask near the end.",
        cards=[
            dict(mono="JF", era="1971&ndash;1974", name="Johnny Fargo",
                 desc="Half of the Fargo Brothers with Don Fargo."),
            dict(mono="JV", era="Florida &middot; 1974&ndash;1976", name="Johnny Valentine Jr.",
                 desc="His father's name, used in Florida before he became Greg Valentine."),
            dict(mono="H", era="1976&ndash;2019", name="The Hammer",
                 desc="The leg breaker of the Mid-Atlantic and the WWF. The figure-four, the elbow "
                      "drop and the shin guard he called the Heartbreaker."),
            dict(mono="RB", era="WWF &middot; 1988&ndash;1990", name="Rhythm and Blues",
                 desc="The Roy Orbison look with The Honky Tonk Man: dyed hair, white jacket, guitar."),
            dict(mono="BK", era="WWF &middot; 1993", name="The Blue Knight",
                 desc="Masked, on Shawn Michaels' team at Survivor Series 1993."),
            dict(mono="BN", era="Other names", name="Baby Face Nelson &middot; Boxcar Willie",
                 desc="Other ring names Wikipedia lists for him."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Calgary to the Hall of Fame, with the leg breaks in between.",
        rows=[
            dict(year="1970", title="Debut",
                 desc="Trained by Stu Hart and The Sheik; loses his first match to Angelo Mosca."),
            dict(year="1971", title="The Fargo Brothers",
                 desc="Teams with Don Fargo as Johnny Fargo until 1974."),
            dict(year="1974", title="The Hammer",
                 desc="Works Florida as Johnny Valentine Jr., then as Greg &ldquo;The Hammer&rdquo; "
                      "Valentine. Tours Japan for Antonio Inoki in 1975."),
            dict(year="1976", title="Mid-Atlantic, in his father's place",
                 desc="Debuts for Jim Crockett in August and wins the NWA World Tag Team title with Ric "
                      "Flair on December 26."),
            dict(year="1977", title="Breaks Wahoo's leg",
                 desc="The June 11 angle in Raleigh. He regains the tag title with Flair on October 30."),
            dict(year="1979", title="An hour with Backlund",
                 desc="A one-hour draw with Bob Backlund at Madison Square Garden in February."),
            dict(year="1980", title="Turns on Flair",
                 desc="Breaks Flair's nose with a cane and takes the U.S. title on July 26."),
            dict(year="1981", title="The held-up title",
                 desc="A dazed referee hands him Backlund's belt on October 19. Backlund wins the "
                      "rematch on November 23."),
            dict(year="1983", title="Piper and the dog collar",
                 desc="Trades the U.S. title with Roddy Piper in April and May, then loses the dog "
                      "collar match at Starrcade '83 on November 24."),
            dict(year="1984", title="Intercontinental Champion",
                 desc="Beats Tito Santana on September 24 in London, Ontario."),
            dict(year="1985", title="The cage, then The Dream Team",
                 desc="Loses the belt to Santana in a cage on July 6 and smashes it. Wins the tag "
                      "titles with Beefcake on August 24."),
            dict(year="1987", title="Drops Beefcake",
                 desc="Wins at WrestleMania III, then walks off with Dino Bravo."),
            dict(year="1988", title="WrestleMania IV tournament",
                 desc="Beats Ricky Steamboat in 9:12 and loses to Randy Savage in the quarterfinal."),
            dict(year="1990", title="Rhythm and Blues",
                 desc="Loses a submission match to Ronnie Garvin at the Royal Rumble and rides to "
                      "WrestleMania VI in a pink Cadillac with The Honky Tonk Man."),
            dict(year="1992", title="WCW",
                 desc="Leaves the WWF in January, wins the WCW U.S. Tag title with Terry Taylor, and "
                      "resigns in October."),
            dict(year="1993", title="The Blue Knight",
                 desc="Returns masked at Survivor Series, then as himself at the 1994 Royal Rumble."),
            dict(year="1996", title="Back to WCW",
                 desc="Pay-per-appearance work from July 1, 1996 to a win over Pat Tanaka on February "
                      "17, 1998."),
            dict(year="2004", title="Hall of Fame",
                 desc="Inducted by Jimmy Hart on March 13."),
            dict(year="2016", title="Professional Wrestling Hall of Fame",
                 desc="Another induction. The Cauliflower Alley Club honors him in 2018."),
            dict(year="2019", title="Last match",
                 desc="Wins a tag match with Andrew Anderson on November 15 in Franklin, New Jersey."),
            dict(year="2026", title="Forever Valentine",
                 desc="His autobiography, written with Kenny Casanova, is released in June."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who got the figure-four, and the ones who gave it back.",
        cards=[
            dict(name="Roddy Piper", slug="roddy-piper",
                 desc="The 1983 Mid-Atlantic blood feud. Piper took the U.S. title on April 16, "
                      "Valentine took it back on May 1 when the referee stopped the match for Piper's "
                      "cut, and Piper won the Starrcade '83 dog collar match."),
            dict(name="Tito Santana", slug="tito-santana",
                 desc="Valentine took the Intercontinental title from him in 1984 and hurt his leg "
                      "with the figure-four. Santana won it back in the Baltimore cage in 1985, and "
                      "took the IWA title from him in 2005."),
            dict(name="Ric Flair", slug="ric-flair",
                 desc="His tag partner in 1976 and 1977. In 1980 Valentine broke his nose with a "
                      "cane and took his U.S. title, and Flair took it back on November 24."),
            dict(name="Wahoo McDaniel",
                 desc="The leg-break angle of June 11, 1977. Valentine took the U.S. title from him "
                      "on November 4, 1982."),
            dict(name="Bob Backlund", slug="bob-backlund",
                 desc="A one-hour draw at MSG in 1979, the held-up title of October 1981, and a steel "
                      "cage loss at the Spectrum in January 1982."),
            dict(name="Ronnie Garvin",
                 desc="Valentine beat him in a 1989 retirement match. Garvin came back as a ring "
                      "announcer, cost him at SummerSlam 1989, and made him submit at the 1990 Royal "
                      "Rumble."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Life",
        lead="Retired from the ring, still telling the story.",
        rows=[
            dict(when="2026", title="Forever Valentine", kind="Book",
                 desc="His autobiography with Kenny Casanova. PWInsider reported it released on June "
                      "22, 2026."),
            dict(when="TV", title="Hogan Knows Best", kind="TV",
                 desc="A guest appearance on Hulk Hogan's reality series."),
            dict(when="TV", title="Insane Clown Posse Theater", kind="TV",
                 desc="Another listed appearance."),
            dict(when="2005", title="WWE Homecoming", kind="TV",
                 desc="Back on Raw in October 2005, 35 years after his debut."),
            dict(when="2000s", title="Real estate", kind="Work",
                 desc="He pursued a real estate career outside wrestling."),
            dict(when="Ongoing", title="Faith speaking", kind="Ministry",
                 desc="Speaks at high schools and colleges with Ted DiBiase."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("285", "Day IC reign"),
            ("49",  "Years, 1970 to 2019"),
            ("3",   "PWI Most Hated awards"),
        ],
        rows=[
            dict(name="285 days as Intercontinental Champion",
                 sub="September 24, 1984 to July 6, 1985."),
            dict(name="Smashed the original Intercontinental belt",
                 sub="After the Baltimore cage loss, July 6, 1985. It was a planned angle to bring in "
                     "a new belt, and Santana was first to wear it."),
            dict(name="A one-hour draw with Bob Backlund",
                 sub="Madison Square Garden, February 1979."),
            dict(name="PWI Most Hated Wrestler of the Year, three times",
                 sub="1975, 1979 and 1983."),
            dict(name="49 years between first and last match",
                 sub="Debut in 1970 against Angelo Mosca; last match November 15, 2019."),
            dict(name="Six halls of fame",
                 sub="WWE (2004), Legends Pro Wrestling (2011), NEWA (2013), Professional Wrestling "
                     "(2016), St. Louis (2025), plus the 2018 Cauliflower Alley Club Men's award."),
            dict(name="Partner in Yokozuna's final match",
                 sub="All Star Wrestling, London, October 17, 2000."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Wikipedia lists "
                  "more than 30 championships across promotions, which this page does not adopt as "
                  "a count."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/gregvalentine"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Greg_Valentine"),
        dict(k="Wikipedia", v="The Dream Team", href="https://en.wikipedia.org/wiki/The_Dream_Team_(professional_wrestling)"),
        dict(k="Wikipedia", v="Rhythm and Blues", href="https://en.wikipedia.org/wiki/Rhythm_and_Blues_(professional_wrestling)"),
        dict(k="Wikipedia", v="U.S. Champions list", href="https://en.wikipedia.org/wiki/List_of_WWE_United_States_Champions"),
        dict(k="PWInsider", v="Autobiography released, June 22, 2026",
             href="https://pwinsider.com/article/209052/greg-valentine-autobiography-released.html?p=1"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/greg-valentine.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who won the Starrcade '83 dog collar match?",
            a="Roddy Piper. At the first Starrcade, November 24, 1983 in Greensboro, Piper pinned "
              "Valentine after whipping him with the chain, in 16:08. It was not a title match.",
            q_ld="Who won the dog collar match between Greg Valentine and Roddy Piper at Starrcade 1983?",
            a_ld="Roddy Piper beat Greg Valentine in a non-title dog collar match at Starrcade '83 on "
                 "November 24, 1983 in Greensboro, North Carolina, pinning him after whipping him with "
                 "the chain."),
        dict(
            q="Was Greg Valentine related to Johnny Valentine?",
            a="Yes. Johnny Valentine was his father. Greg first worked as Johnny Valentine Jr. and "
              "took his father's place in the Mid-Atlantic in 1976, after a 1975 plane crash broke "
              "Johnny's back and ended his career.",
            q_ld="Is Greg Valentine the son of Johnny Valentine?",
            a_ld="Yes. Greg Valentine, born Jonathan Anthony Wisniski, is the son of the wrestler "
                 "Johnny Valentine, whose career ended after he broke his back in a 1975 plane crash."),
        dict(
            q="How long was Greg Valentine Intercontinental Champion?",
            a="285 days. He beat Tito Santana on September 24, 1984 in London, Ontario, and lost the "
              "title back to Santana in a steel cage in Baltimore on July 6, 1985.",
            q_ld="How long did Greg Valentine hold the WWF Intercontinental Championship?",
            a_ld="Greg Valentine held the WWF Intercontinental Championship for 285 days, from "
                 "September 24, 1984, when he beat Tito Santana, to July 6, 1985, when Santana beat "
                 "him in a steel cage match in Baltimore."),
        dict(
            q="Why did Greg Valentine smash the Intercontinental belt?",
            a="After losing the cage match to Santana on July 6, 1985, he destroyed the belt in the "
              "ring. It was a planned angle so the WWF could introduce a new belt.",
            q_ld="Why did Greg Valentine destroy the Intercontinental Championship belt?",
            a_ld="Greg Valentine destroyed the Intercontinental Championship belt after losing it to "
                 "Tito Santana on July 6, 1985. The destruction was a planned storyline that let the "
                 "WWF introduce a new belt design."),
        dict(
            q="Who was in The Dream Team?",
            a="Greg Valentine and Brutus Beefcake, managed by &ldquo;Luscious&rdquo; Johnny Valiant. "
              "They won the WWF Tag Team Championship from the U.S. Express on August 24, 1985 and "
              "lost it to the British Bulldogs at WrestleMania 2 on April 7, 1986.",
            q_ld="Who were the members of The Dream Team in the WWF?",
            a_ld="The Dream Team was Greg Valentine and Brutus Beefcake, managed by Johnny Valiant. "
                 "They held the WWF Tag Team Championship from August 24, 1985 to April 7, 1986."),
        dict(
            q="Did Greg Valentine ever win the WWF Championship?",
            a="No. On October 19, 1981 a dazed referee handed him the belt after Bob Backlund had "
              "pinned him, and the title was held up. Backlund won the rematch on November 23, 1981. "
              "Valentine also lost in the WrestleMania IV tournament quarterfinal to Randy Savage.",
            q_ld="Did Greg Valentine ever hold the WWF Championship?",
            a_ld="No. Greg Valentine was handed the WWF Championship by a dazed referee on October "
                 "19, 1981 after Bob Backlund pinned him, but the title was held up and Backlund won "
                 "the rematch on November 23, 1981."),
        dict(
            q="What was Rhythm and Blues?",
            a="Valentine's team with The Honky Tonk Man, managed by Jimmy Hart, formed in 1988. "
              "Valentine dyed his hair black and carried a guitar. They lost to the Hart Foundation "
              "at WrestleMania V, and Diamond Dallas Page drove them to WrestleMania VI in a pink "
              "Cadillac.",
            q_ld="What was the WWF tag team Rhythm and Blues?",
            a_ld="Rhythm and Blues was a WWF tag team of Greg Valentine and The Honky Tonk Man, "
                 "managed by Jimmy Hart, active from 1988 until The Honky Tonk Man left the company "
                 "around the start of 1991."),
        dict(
            q="How many times was Greg Valentine U.S. Champion?",
            a="Three times by Wikipedia's count, twice by WWE's. WWE does not recognize his first "
              "reign, which began with a win over Ric Flair on July 26, 1980.",
            q_ld="How many times did Greg Valentine win the NWA United States Championship?",
            a_ld="Greg Valentine held the NWA United States Heavyweight Championship three times, in "
                 "1980, 1982 and 1983. WWE recognizes two reigns because it does not count the 1980 "
                 "reign."),
        dict(
            q="When was Greg Valentine inducted into the WWE Hall of Fame?",
            a="March 13, 2004, as part of the Class of 2004. Jimmy Hart inducted him, and he "
              "dedicated the honor to his late father.",
            q_ld="When was Greg Valentine inducted into the WWE Hall of Fame?",
            a_ld="Greg Valentine was inducted into the WWE Hall of Fame on March 13, 2004, as a "
                 "member of the Class of 2004. Jimmy Hart inducted him."),
        dict(
            q="What was Greg Valentine's finishing move?",
            a="The figure-four leglock. WWE credits him, Ric Flair and Buddy Rogers with making it a "
              "staple. He also used a diving elbow drop.",
            q_ld="What was Greg Valentine's finishing move?",
            a_ld="Greg Valentine's finishing move was the figure-four leglock."),
        dict(
            q="What is Greg Valentine doing in 2026?",
            a="He is retired; his last match was November 15, 2019 in Franklin, New Jersey. His "
              "autobiography, Forever Valentine, written with Kenny Casanova, was released in June "
              "2026, and he joined the St. Louis Wrestling Hall of Fame in 2025.",
            q_ld="What is Greg Valentine doing in 2026?",
            a_ld="As of November 9, 2026, Greg Valentine is retired from wrestling; his last match was "
                 "on November 15, 2019. His autobiography Forever Valentine, co-written with Kenny "
                 "Casanova, was released in June 2026."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Jonathan Anthony Wisniski"),
        dict(label="Born", value="September 20, 1951", sub="Seattle, Washington &middot; age 75"),
        dict(label="Billed from", value="Seattle, Washington", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm, as billed"),
        dict(label="Weight", value="243 lb", sub="110 kg &middot; as billed"),
        dict(label="Father", value="Johnny Valentine"),
        dict(label="Trained by", value="Stu Hart &middot; The Sheik"),
        dict(label="Debut", value="1970", sub="vs Angelo Mosca; sources differ on the day"),
        dict(label="Last match", value="November 15, 2019",
             sub="W with Andrew Anderson, East Coast Pro Wrestling"),
        dict(label="Finisher", value="Figure-four leglock"),
        dict(label="Hall of Fame", value="Class of 2004", sub="inducted by Jimmy Hart"),
        dict(label="Also known as", value="The Hammer &middot; Johnny Fargo &middot; The Blue Knight"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1951-09-20",
    bornplace="Seattle, Washington, United States",
    nationality="United States",
    height_cm=183,
    weight_kg=110,
    ld=dict(
        alternateName=["The Hammer", "Jonathan Anthony Wisniski", "Johnny Fargo",
                       "Johnny Valentine Jr.", "The Blue Knight"],
        award=["WWF Intercontinental Heavyweight Championship (1 reign, 1984-1985)",
               "WWF World Tag Team Championship (1 reign, with Brutus Beefcake, 1985-1986)",
               "NWA United States Heavyweight Championship (3 reigns; 2 recognized by WWE)",
               "NWA World Tag Team Championship, Mid-Atlantic version (4 reigns)",
               "NWA Mid-Atlantic Heavyweight Championship (2 reigns)",
               "WCW United States Tag Team Championship (1 reign, with Terry Taylor)",
               "WWE Hall of Fame (Class of 2004)",
               "Professional Wrestling Hall of Fame (Class of 2016)",
               "St. Louis Wrestling Hall of Fame (Class of 2025)",
               "PWI Most Hated Wrestler of the Year (1975, 1979, 1983)"],
        knowsAbout=["Professional wrestling", "WWE", "Jim Crockett Promotions", "WCW",
                    "Figure-four leglock"],
        description="Greg Valentine is an American retired professional wrestler known as The "
                    "Hammer, the son of Johnny Valentine. He held the NWA World Tag Team "
                    "Championship with Ric Flair and three NWA United States Championships, lost "
                    "the Starrcade 1983 dog collar match to Roddy Piper, was WWF Intercontinental "
                    "Champion for 285 days in 1984 and 1985, and won the WWF Tag Team Championship "
                    "with Brutus Beefcake as The Dream Team. He later teamed with The Honky Tonk Man "
                    "as Rhythm and Blues, was inducted into the WWE Hall of Fame in 2004, and "
                    "wrestled his last match in 2019.",
        sameAs=["https://en.wikipedia.org/wiki/Greg_Valentine",
                "https://www.wwe.com/superstars/gregvalentine"],
    ),
)
