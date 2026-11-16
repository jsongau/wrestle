# -*- coding: utf-8 -*-
"""Brutus "The Barber" Beefcake - dossier data.

Compiled November 16, 2026, from data/brutus-beefcake.md (every fact there carries a
URL). New page: no old Wrestle Lore page existed to harvest. He is living and
retired; his last match was November 28, 2015. The "now" fields describe that
standing, the 2019 Hall of Fame and his BRCW commissioner role, never invented
activity.

Deliberate omissions:
  * No Signature section. No star rating for any Beefcake match was verified.
  * No walk-out band. His entrance theme was not confirmed in an opened source.
  * No career win-loss total. Cagematch is JS-gated and none was verified.
  * No social links. No official account was verified.
  * The undated Sescoops health report and the 2004 MBTA cocaine incident are in
    the .md only. Neither is printed: the first is undated, the second adds
    nothing to the wrestling record.
  * Bouts with no exact day in the sources (the 1977 debut, SNME VII, the 1990 IC
    tournament, Clash XXIX, Slamboree '95 and '96, World War 3 1995) and the
    2013 AWF title win (opponents not named) are in the prose, not the table.
  * "Hogan-era class" (from the brief) is not a real label. The page says Class
    of 2019.
"""

ROWS = [
    # ---- WWF 1984-1993
    dict(result="W", date="1984-08-25", promo="WWF",
         event="WWF", opponent="Jose Luis Rivera",
         stip="His first WWF match as Brutus Beefcake", title=""),
    dict(result="D", date="1985-03-31", promo="WWF", landmark=True,
         event="WrestleMania I", opponent="David Sammartino",
         stip="Double disqualification; Bruno Sammartino goes after Johnny Valiant", title=""),
    dict(result="L", date="1985-04-21", promo="WWF", type="tag",
         event="Maple Leaf Gardens, Toronto", opponent="Tito Santana & Ricky Steamboat",
         stip="With Greg Valentine, about 15 minutes", title=""),
    dict(result="L", date="1985-08-10", promo="WWF", type="tag",
         event="WWF", opponent="The U.S. Express (Barry Windham & Mike Rotunda)",
         stip="With Valentine, 24:02", title="WWF Tag Team Championship"),
    dict(result="W", date="1985-08-24", promo="WWF", type="tag", landmark=True,
         event="The Spectrum, Philadelphia", opponent="The U.S. Express (Barry Windham & Mike Rotunda)",
         stip="The Dream Team with Valentine; Beefcake rubs Valiant's lit cigar in Windham's eye",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1985-09-11", promo="WWF", type="tag",
         event="WWF", opponent="The British Bulldogs",
         stip="With Valentine; lost by disqualification, kept the titles", title="WWF Tag Team Championship"),
    dict(result="W", date="1985-09-17", promo="WWF", type="tag",
         event="WWF", opponent="B. Brian Blair & Jim Brunzell",
         stip="With Valentine; title defense", title="WWF Tag Team Championship"),
    dict(result="L", date="1986-04-07", promo="WWF", type="tag", landmark=True,
         event="WrestleMania 2, Rosemont", opponent="The British Bulldogs",
         stip="With Valentine, 13:03; Davey Boy Smith pins Valentine, Ozzy Osbourne in the Bulldogs' corner",
         title="WWF Tag Team Championship"),
    dict(result="L", date="1986-07-14", promo="WWF", type="tag",
         event="King of the Ring 1986", opponent="The British Bulldogs",
         stip="Steel cage, with Valentine", title=""),
    dict(result="W", date="1987-03-29", promo="WWF", type="tag", landmark=True,
         event="WrestleMania III", opponent="The Fabulous Rougeaus",
         stip="With Valentine, 4:03; Dino Bravo interferes, then Valentine, Bravo and Valiant leave without him",
         title=""),
    dict(result="W", date="1988-03-27", promo="WWF", landmark=True,
         event="WrestleMania IV", opponent="The Honky Tonk Man",
         stip="Disqualification, 6:30; Jimmy Hart's megaphone hits the referee, Honky keeps the belt",
         title="WWF Intercontinental"),
    dict(result="W", date="1988-12-07", promo="WWF",
         event="Saturday Night's Main Event XIX, Tampa", opponent="Ron Bass",
         stip="Hair vs hair, after Bass's spurs cut him", title=""),
    dict(result="D", date="1989-04-02", promo="WWF",
         event="WrestleMania V", opponent="Ted DiBiase",
         stip="Double countout, 10:01", title=""),
    dict(result="W", date="1989-08-28", promo="WWF", type="tag", landmark=True,
         event="SummerSlam", opponent="Randy Savage & Zeus",
         stip="With Hulk Hogan, 15:04; Hogan pins Zeus after Sherri's loaded purse", title=""),
    dict(result="W", date="1989-11-23", promo="WWF", type="tag",
         event="Survivor Series", opponent="Elimination tag field",
         stip="Dusty Rhodes's Dream Team; Rhodes and Beefcake survive", title=""),
    dict(result="W", date="1989-12-27", promo="WWF", type="tag",
         event="No Holds Barred pay-per-view", opponent="Randy Savage & Zeus",
         stip="With Hogan, steel cage", title=""),
    dict(result="W", date="1990-04-01", promo="WWF", landmark=True,
         event="WrestleMania VI", opponent="Mr. Perfect",
         stip="Billed as the first pin of Perfect on national TV", title=""),
    dict(result="W", date="1993-02-01", promo="WWF",
         event="Monday Night Raw", opponent="Ted DiBiase",
         stip="Disqualification in his comeback match; IRS hits him with the briefcase", title=""),
    dict(result="L", date="1993-04-04", promo="WWF", type="tag", landmark=True,
         event="WrestleMania IX", opponent="Money Inc. (Ted DiBiase & IRS)",
         stip="Mega-Maniacs with Hogan, 18:27; disqualified for Hogan's use of Beefcake's face guard",
         title="WWF Tag Team Championship"),
    dict(result="W", date="1993-05-03", promo="WWF",
         event="WWF tour, Fukuoka, Japan", opponent="Masa Saito", stip="Singles", title=""),
    # ---- independents / Japan 1994
    dict(result="W", date="1994-04-16", promo="IND",
         event="Japan", opponent="Nailz", stip="Title change", title="WWWA Heavyweight"),
    # ---- WCW 1994-1999
    dict(result="W", date="1994-11-09", promo="WCW",
         event="WCW", opponent="Larry Santo",
         stip="His first WCW match, as The Butcher", title=""),
    dict(result="L", date="1994-12-27", promo="WCW", landmark=True,
         event="Starrcade '94", opponent="Hulk Hogan",
         stip="As The Butcher", title="WCW World Heavyweight Championship"),
    dict(result="L", date="1995-01-25", promo="WCW", type="tag",
         event="Clash of the Champions XXX", opponent="Hulk Hogan & Randy Savage",
         stip="With Kevin Sullivan", title=""),
    dict(result="W", date="1995-05-13", promo="WCW",
         event="WCW", opponent="Kevin Sullivan",
         stip="As The Man With No Name, after Avalanche attacks", title=""),
    dict(result="L", date="1995-09-17", promo="WCW", type="multi",
         event="Fall Brawl '95", opponent="Hulk Hogan's team",
         stip="WarGames, as The Zodiac with the Dungeon of Doom", title=""),
    dict(result="W", date="1996-03-24", promo="WCW", landmark=True,
         event="Uncensored 1996", opponent="Diamond Dallas Page",
         stip="Loser leaves town, as The Booty Man", title=""),
    dict(result="L", date="1998-11-22", promo="WCW", type="multi",
         event="World War 3 1998", opponent="Battle royal field",
         stip="His last WCW pay-per-view match", title=""),
    dict(result="L", date="1999-11-06", promo="WCW",
         event="WCW Worldwide", opponent="Jim Duggan",
         stip="His final televised match", title=""),
    # ---- independents
    dict(result="L", date="2000-06-30", promo="IND",
         event="i-Generation Superstars of Wrestling, Australia", opponent="The Barbarian",
         stip="Hardcore match", title=""),
    dict(result="W", date="2003-11-01", promo="IND", type="tag", landmark=True,
         event="Road Warrior Hawk Memorial Show", opponent="The Powers of Pain",
         stip="With Valentine, the first Dream Team match in 16 years", title=""),
    dict(result="L", date="2005-11-11", promo="IND", type="tag",
         event="Power Wrestling Alliance, Dix Hills, NY", opponent="Jim Duggan & Tito Santana",
         stip="With Valentine", title=""),
    dict(result="W", date="2007-11-09", promo="IND", type="tag",
         event="BCW", opponent="Brandon Tatum & Dinn T. Moore",
         stip="With Valentine; title change", title="BCW Tag Team"),
    dict(result="L", date="2008-01-12", promo="IND", type="tag",
         event="BCW", opponent="Hardcore Craig & Steve Stone",
         stip="With Valentine; title change", title="BCW Tag Team"),
    dict(result="L", date="2015-11-28", promo="IND", landmark=True,
         event="Independent show", opponent="Not named in the source",
         stip="No. 1 contender match; his last match", title="AML title"),
]

DATA = dict(
    slug="brutus-beefcake",
    name="Brutus Beefcake",
    realname="Edward Harrison Leslie",
    epithet="The Barber",
    hook="Record, Titles & the Dream Team",
    art="brutus-beefcake",

    meta_desc=("Brutus \"The Barber\" Beefcake: Hulk Hogan's oldest friend, WWF Tag Team champion "
               "with Greg Valentine as The Dream Team, the WrestleMania III haircut, the 1990 "
               "parasailing accident, The Butcher and The Booty Man in WCW, 2019 Hall of Famer. "
               "Full sourced record."),
    og_desc=("The Barber: the Dream Team's tag titles, Adonis's haircut, the shears, the accident "
             "and the comeback, all sourced."),
    tw_desc="Brutus Beefcake: one tag title reign, one famous pair of shears, and six WCW names.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1977",
    height_imp="6&#8242;4&#8243;",
    weight_lb="272",
    vitals_tagline="The Barber",
    support_note="Merch &middot; Hall of Fame &middot; Profile",
    sp_items=[
        dict(ic="$", title="Legends Merch", sub="WWE Shop", tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="HOF", title="Hall of Fame 2019", sub="WWE.com recap", tag="Read",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2019/article/brutus-the-barber-beefcake-recap"),
        dict(ic="W", title="Full biography", sub="Wikipedia", tag="Visit", charity=True,
             href="https://en.wikipedia.org/wiki/Brutus_Beefcake"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2019 &middot; WWF Tag Team Champion 1985&ndash;86 &middot; the shears",
    hero_tag="Tampa, Florida &middot; <em>WWF &middot; WCW &middot; 1977&ndash;2015 in the ring</em>",
    now_label="NOW",
    now_bold="Retired, Hall of Famer",
    now_tail=(" &middot; last match November 28, 2015; a Boca Raton Championship Wrestling "
              "commissioner since 2023"),
    hstats=[
        dict(value="1",    x=True,  label="WWF Tag Title Reign"),
        dict(value="8",    x=False, label="Months as Champions"),
        dict(value="38",   x=False, label="Years in the Ring"),
        dict(value="2019", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From Hogan's billed brother to the man with the shears",
    vlabel="Est. 1977 &middot; Tampa, Florida",
    mono="BB",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Brutus Beefcake</b> is Ed Leslie, a Tampa kid who grew up a grade-school friend of "
        "Terry Bollea. He was born Edward Harrison Leslie on April 21, 1957. Hulk Hogan and Ivan "
        "Koloff trained him, and he started in 1977 as Hogan's billed brother, first as Ed Boulder "
        "and then as Dizzy Hogan. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1&times;</span>'
        '<span class="pull-cap">WWF Tag Team Championship with Greg Valentine, August 24, 1985 to April 7, 1986</span></span>'
        "He came back to the WWF as a heel in August 1984, and &ldquo;Luscious&rdquo; Johnny "
        "Valiant became his manager that October. At the first WrestleMania he fought David "
        "Sammartino to a double disqualification.",

        "In 1985 Valiant paired him with Greg Valentine as The Dream Team. On August 24, 1985 at "
        "the Spectrum in Philadelphia, they took the WWF Tag Team Championship from the U.S. "
        "Express after Beefcake rubbed Valiant's lit cigar in Barry Windham's eye. They held it "
        "about eight months. At WrestleMania 2 on April 7, 1986, Valentine knocked heads with "
        "Dynamite Kid, and Davey Boy Smith pinned Valentine in 13:03. The British Bulldogs were "
        "the new champions, with Ozzy Osbourne in their corner. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">13:03</span>'
        '<span class="pull-cap">The WrestleMania 2 tag title loss to the British Bulldogs, Rosemont, April 7, 1986</span></span>'
        "The team ended at WrestleMania III. They beat the Rougeaus in 4:03, then Valentine, Dino "
        "Bravo and Valiant walked off without him.",

        "Later that night Adrian Adonis put Roddy Piper in a sleeper and let go too early. "
        "Beefcake ran in to revive Piper, Piper won with a sleeper of his own, and Beefcake cut "
        "Adonis's hair. That made him The Barber: garden shears taped like a barber pole, a "
        "finger-snipping taunt and a sleeper hold. He chased The Honky Tonk Man's "
        "Intercontinental title and won by disqualification at WrestleMania IV. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">15:04</span>'
        '<span class="pull-cap">SummerSlam 1989, with Hulk Hogan over Randy Savage and Zeus</span></span>'
        "In 1989 he and Hogan beat Randy Savage and Zeus at SummerSlam and again in a cage. At "
        "WrestleMania VI he pinned Mr. Perfect.",

        "Two details get repeated wrong. At WrestleMania 2 it was Valentine, not Beefcake, who "
        "was pinned. And Beefcake never held the Intercontinental title. He won the WrestleMania "
        "IV match by disqualification, so Honky kept the belt. One more: his 2019 Hall of Fame "
        "class is sometimes called a Hogan-era class. It was the Class of 2019, and it also "
        "included The Hart Foundation, D-Generation X, Harlem Heat and Torrie Wilson.",

        "In July 1990 a parasailing accident crushed the bones of his face. A boat driver pulled "
        "a friend's knees into it, and he was out almost two years. He missed his SummerSlam "
        "1990 title shot at Mr. Perfect. He came back to host The Barber Shop in 1991 and teamed "
        "with Hogan as the Mega-Maniacs at WrestleMania IX. In WCW he worked under six "
        "names: Brother Bruti, The Butcher, The Man With No Name, The Zodiac, The Booty Man and "
        "The Disciple. He wrestled his last match on November 28, 2015. Hogan inducted him into "
        "the WWE Hall of Fame on April 6, 2019. As of November 16, 2026 he is retired.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["WWF", "WCW", "IND"],
        promo_labels={"WWF": "WWF", "WCW": "WCW", "IND": "Independents & Japan"},
        stats=[
            ("1&times;", "WWF Tag title"),
            ("8",        "Months as champs"),
            ("7",        "WrestleManias"),
            ("6",        "WCW names"),
            ("1977",     "Debut"),
            ("2015",     "Last match"),
        ],
        lead=("Thirty-five documented bouts and title changes from 1984 to 2015, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none was "
              "verified. Matches with no exact day in the sources are in the prose instead. Filter "
              "by promotion or match type, tap a column header to sort, and turn spoilers on to "
              "see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("0",        "World title reigns"),
            ("1&times;", "WWF Tag Team"),
            ("3&times;", "NWA Southeastern Tag"),
            ("2019",     "Hall of Fame"),
        ],
        lead=("One major belt, won with a partner. Counts follow Wikipedia&rsquo;s championship "
              "list and the Dream Team article."),
        rows=[
            dict(ic="T", name="WWF Tag Team Championship", count="1",
                 sub="With Greg Valentine as The Dream Team &middot; August 24, 1985, the Spectrum, "
                     "from the U.S. Express &middot; lost to the British Bulldogs at WrestleMania 2, "
                     "April 7, 1986"),
            dict(ic="SE", name="NWA Southeastern Tag Team Championship", count="3",
                 sub="Twice with Ken Lucas, once with Robert Fuller, before the WWF"),
            dict(ic="WA", name="WWWA Heavyweight Championship", count="1",
                 sub="From Nailz, April 16, 1994"),
            dict(ic="BC", name="BCW Tag Team Championship", count="1",
                 sub="With Valentine &middot; November 9, 2007 to January 12, 2008"),
            dict(ic="AW", name="AWF Tag Team Championship", count="1",
                 sub="With Valentine &middot; July 20, 2013"),
            dict(ic="IN", name="Independent singles titles", count="4",
                 sub="NEWA Heavyweight, CWI Heavyweight, IWA Television; plus the MSW/SAW Tag "
                     "Team title with Shane Williams"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2019 &middot; April 6, 2019, Barclays Center, inducted by Hulk Hogan"),
            dict(ic="XH", name="XWF and LPW Halls of Fame", count="2",
                 sub="XWF, January 26, 2008 &middot; LPW, March 26, 2010, Wheeling, West Virginia"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="Almost every team he joined had Hulk Hogan or Greg Valentine in it.",
        cards=[
            dict(era="1977&ndash;1984",
                 name="The Boulder and Hogan Brothers",
                 members="Ed Boulder / Dizzy Hogan, Terry Boulder / Hulk Hogan",
                 desc="Billed as brothers from the start of his career."),
            dict(era="WWF &middot; 1985&ndash;1987",
                 name="The Dream Team",
                 members="Brutus Beefcake, Greg Valentine; managed by Johnny Valiant",
                 desc="WWF Tag Team champions from August 24, 1985 to WrestleMania 2. Dropped him at "
                      "WrestleMania III. Reunited from 2003 and won the BCW and AWF tag titles."),
            dict(era="WWF &middot; 1993",
                 name="The Mega-Maniacs",
                 members="Hulk Hogan, Brutus Beefcake; managed by Jimmy Hart",
                 desc="Challenged Money Inc. for the tag titles at WrestleMania IX and lost by "
                      "disqualification."),
            dict(era="WCW &middot; 1994&ndash;1995",
                 name="The Three Faces of Fear",
                 members="The Butcher, Kevin Sullivan, Avalanche",
                 desc="Built to end Hogan. Sullivan turned on him in April 1995."),
            dict(era="WCW &middot; 1995",
                 name="The Dungeon of Doom",
                 members="The Zodiac, Kevin Sullivan, The Shark and others",
                 desc="Lost WarGames to Hogan's team at Fall Brawl '95. He was later revealed as a "
                      "mole."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="Twenty listed ring names. These are the ones that mattered.",
        cards=[
            dict(mono="DH", era="1977&ndash;1984", name="Ed Boulder &middot; Dizzy Hogan",
                 desc="Hogan's billed brother."),
            dict(mono="BB", era="WWF &middot; 1984&ndash;1987", name="Brutus Beefcake",
                 desc="The heel with Johnny Valiant and Greg Valentine. WWE.com says the first "
                      "pitch was a butler called Baron Beefcake."),
            dict(mono="TB", era="WWF &middot; 1987&ndash;1993", name="The Barber",
                 desc="Shears, a snipping taunt, hair thrown to the crowd and a sleeper he called "
                      "the Barber's Chair. Host of The Barber Shop from 1991."),
            dict(mono="BU", era="WCW &middot; 1994&ndash;1995", name="The Butcher",
                 desc="Unmasked at Halloween Havoc 1994 as Hogan's attacker. Hogan had called him "
                      "Brother Bruti."),
            dict(mono="Z", era="WCW &middot; 1995", name="The Man With No Name &middot; The Zodiac",
                 desc="Renamed by Kevin Sullivan, then masked in the Dungeon of Doom, saying only "
                      "&ldquo;Yes, no, yes, no!&rdquo;"),
            dict(mono="BM", era="WCW &middot; 1996", name="The Booty Man",
                 desc="From February 1996. The high knee was the finish."),
            dict(mono="DI", era="WCW &middot; 1998&ndash;1999", name="The Disciple",
                 desc="Hogan's bearded bodyguard from February 23, 1998. Finisher: The Apocalypse."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="Tampa to Brooklyn, with a lot of names in between.",
        rows=[
            dict(year="1977", title="Debut",
                 desc="A tag match with Ron Slinker against Ox Baker and Eric the Red, as Hogan's "
                      "billed brother."),
            dict(year="1984", title="Brutus Beefcake",
                 desc="Works the CWA in Germany and Austria in July. First WWF match August 25; "
                      "Johnny Valiant manages him from October 13."),
            dict(year="1985", title="The Dream Team",
                 desc="Double DQ with David Sammartino at WrestleMania I. Wins the tag titles with "
                      "Valentine on August 24."),
            dict(year="1986", title="WrestleMania 2",
                 desc="Loses the titles to the British Bulldogs on April 7, then a cage match to "
                      "them at King of the Ring."),
            dict(year="1987", title="The Barber",
                 desc="Dropped by Valentine at WrestleMania III, then cuts Adrian Adonis's hair the "
                      "same night."),
            dict(year="1988", title="Honky and the spurs",
                 desc="Wins by DQ over The Honky Tonk Man at WrestleMania IV. Ron Bass's spurs cost "
                      "him the SummerSlam title shot. Beats Bass in a hair match on December 7."),
            dict(year="1989", title="With Hogan",
                 desc="Beats Randy Savage and Zeus with Hogan at SummerSlam on August 28, and again "
                      "in a cage."),
            dict(year="1990", title="Perfect, then the accident",
                 desc="Pins Mr. Perfect at WrestleMania VI. A July parasailing accident crushes his "
                      "face and keeps him out almost two years."),
            dict(year="1991", title="The Barber Shop",
                 desc="Returns April 14 as an interview host. The Rockers split on his set."),
            dict(year="1993", title="The Mega-Maniacs",
                 desc="Comeback win over Ted DiBiase on Raw, February 1. Loses by DQ at WrestleMania "
                      "IX on April 4, his last WWF TV appearance."),
            dict(year="1994", title="The Butcher",
                 desc="Unmasked at Halloween Havoc, then loses to Hogan for the WCW title at "
                      "Starrcade on December 27."),
            dict(year="1995", title="The Zodiac",
                 desc="Sullivan turns on him in April. He joins the Dungeon of Doom by the fall."),
            dict(year="1996", title="The Booty Man",
                 desc="Beats Diamond Dallas Page in a loser-leaves-town match at Uncensored on March "
                      "24. Leaves WCW in December."),
            dict(year="1998", title="The Disciple",
                 desc="Returns on Nitro February 23 as Hogan's bodyguard."),
            dict(year="1999", title="Last WCW match",
                 desc="Loses to Jim Duggan on WCW Worldwide, November 6."),
            dict(year="2003", title="Dream Team reunion",
                 desc="Beats the Powers of Pain with Valentine on November 1."),
            dict(year="2015", title="Last match",
                 desc="Loses a No. 1 contender match on November 28 and retires."),
            dict(year="2019", title="Hall of Fame",
                 desc="Hulk Hogan inducts him on April 6 at the Barclays Center."),
            dict(year="2023", title="Commissioner",
                 desc="Takes a commissioner role with Boca Raton Championship Wrestling."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men on the other side of the shears.",
        cards=[
            dict(name="Hulk Hogan", slug="hulk-hogan",
                 desc="His friend from grade school and his trainer. Also his 1985 WWF target, and "
                      "his Starrcade '94 opponent as The Butcher. They were estranged by 2019, and "
                      "the Hall of Fame night was the last time they spoke."),
            dict(name="The Honky Tonk Man", slug="honky-tonk-man",
                 desc="The 1987&ndash;88 chase for the Intercontinental title. Beefcake won by DQ at "
                      "WrestleMania IV, and Ron Bass's spurs cost him the SummerSlam rematch."),
            dict(name="Randy Savage", slug="randy-savage",
                 desc="Savage and Zeus against Beefcake and Hogan, at SummerSlam 1989 and in the No "
                      "Holds Barred cage."),
            dict(name="Mr. Perfect", slug="mr-perfect",
                 desc="Beefcake pinned him at WrestleMania VI. The SummerSlam 1990 title rematch "
                      "never happened because of the accident."),
            dict(name="The British Bulldogs", slug="british-bulldog",
                 desc="Took the Dream Team's tag titles at WrestleMania 2 and beat them in a cage at "
                      "King of the Ring 1986."),
            dict(name="Kevin Sullivan",
                 desc="His Three Faces of Fear partner, who turned on him in April 1995 and named "
                      "him The Man With No Name."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media &amp; Life",
        lead="Television, a few films, and a long friendship that ended badly.",
        rows=[
            dict(when="1994", title="Thunder in Paradise", kind="TV",
                 desc="Played Brutus in 14 episodes."),
            dict(when="1996", title="Santa with Muscles", kind="Film",
                 desc="A film role."),
            dict(when="1998", title="McCinsey's Island &middot; The Ultimate Weapon", kind="Film",
                 desc="Two more film credits."),
            dict(when="2000", title="Starhunter", kind="TV", desc="Played Dr. Slade."),
            dict(when="1990&ndash;2020", title="Video games", kind="Games",
                 desc="Debuted in WWF WrestleMania Challenge in 1990; in WCW Nitro and WWE games "
                      "through 2020."),
            dict(when="TV", title="Hulk Hogan's Celebrity Championship Wrestling", kind="TV",
                 desc="A coach on the series."),
            dict(when="2019", title="WWE Hall of Fame speech", kind="Event",
                 desc="Called Hogan &ldquo;my friend to the end,&rdquo; though Hogan had already left "
                      "the building."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1", "WWF tag title reign"),
            ("38", "Years, 1977 to 2015"),
            ("6", "WCW identities"),
        ],
        rows=[
            dict(name="WWF Tag Team champion with Greg Valentine",
                 sub="August 24, 1985 to April 7, 1986, about eight months."),
            dict(name="Cut Adrian Adonis's hair at WrestleMania III",
                 sub="March 29, 1987, after Roddy Piper's hair vs hair win. It started The Barber."),
            dict(name="Billed as the first man to pin Mr. Perfect on national TV",
                 sub="WrestleMania VI, April 1, 1990. Perfect had lost by pinfall before, so read "
                     "this as a billing, not a fact."),
            dict(name="Came back from a crushed face",
                 sub="Out almost two years after the July 1990 parasailing accident, then back on "
                     "WWF TV in April 1991."),
            dict(name="Hogan's partner, then his opponent",
                 sub="SummerSlam 1989, the No Holds Barred cage, the Mega-Maniacs, then opponent at "
                     "Starrcade '94 and Clash XXX."),
            dict(name="Six WCW identities",
                 sub="Brother Bruti, The Butcher, The Man With No Name, The Zodiac, The Booty Man and "
                     "The Disciple."),
            dict(name="Three halls of fame",
                 sub="XWF (2008), LPW (2010) and WWE (2019)."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. The "
                  "&ldquo;100 feet of wire and 32 screws&rdquo; figure for his facial surgery is "
                  "unsourced on Wikipedia and is not used here."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Brutus_Beefcake"),
        dict(k="Wikipedia", v="The Dream Team", href="https://en.wikipedia.org/wiki/The_Dream_Team_(professional_wrestling)"),
        dict(k="Wikipedia", v="WrestleMania 2", href="https://en.wikipedia.org/wiki/WrestleMania_2"),
        dict(k="Wikipedia", v="WrestleMania III", href="https://en.wikipedia.org/wiki/WrestleMania_III"),
        dict(k="Wikipedia", v="WWE Hall of Fame (2019)", href="https://en.wikipedia.org/wiki/WWE_Hall_of_Fame_(2019)"),
        dict(k="WWE.com", v="Hall of Fame 2019 recap",
             href="https://www.wwe.com/shows/wwe-hall-of-fame/wwe-hall-of-fame-2019/article/brutus-the-barber-beefcake-recap"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/brutus-beefcake.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Who was in The Dream Team?",
            a="Brutus Beefcake and Greg Valentine, managed by &ldquo;Luscious&rdquo; Johnny Valiant. "
              "They won the WWF Tag Team Championship from the U.S. Express on August 24, 1985 and "
              "lost it to the British Bulldogs at WrestleMania 2 on April 7, 1986.",
            q_ld="Who were the members of The Dream Team in the WWF?",
            a_ld="The Dream Team was Brutus Beefcake and Greg Valentine, managed by Johnny Valiant. "
                 "They held the WWF Tag Team Championship from August 24, 1985 to April 7, 1986."),
        dict(
            q="How did The Dream Team win the tag titles?",
            a="At the Spectrum in Philadelphia on August 24, 1985, Beefcake rubbed Valiant's lit "
              "cigar in Barry Windham's eye, and they beat the U.S. Express, Windham and Mike "
              "Rotunda.",
            q_ld="How did Brutus Beefcake and Greg Valentine win the WWF Tag Team Championship?",
            a_ld="Brutus Beefcake and Greg Valentine beat the U.S. Express (Barry Windham and Mike "
                 "Rotunda) on August 24, 1985 at the Spectrum in Philadelphia after Beefcake rubbed "
                 "Johnny Valiant's lit cigar in Windham's eye."),
        dict(
            q="What happened at WrestleMania 2?",
            a="The British Bulldogs took the tag titles in 13:03 at the Rosemont Horizon. Valentine "
              "knocked heads with Dynamite Kid, and Davey Boy Smith pinned Valentine. Ozzy Osbourne "
              "and Lou Albano were in the Bulldogs' corner.",
            q_ld="Who won the tag team title match at WrestleMania 2 between the Dream Team and the British Bulldogs?",
            a_ld="The British Bulldogs beat Brutus Beefcake and Greg Valentine for the WWF Tag Team "
                 "Championship at WrestleMania 2 on April 7, 1986 in Rosemont, Illinois. Davey Boy "
                 "Smith pinned Valentine in 13:03."),
        dict(
            q="Why is he called The Barber?",
            a="At WrestleMania III he helped Roddy Piper beat Adrian Adonis in a hair vs hair match, "
              "then cut Adonis's hair. He kept the shears. WWE.com says the name itself came about "
              "by chance during a match.",
            q_ld="Why is Brutus Beefcake called The Barber?",
            a_ld="Brutus Beefcake became The Barber after cutting Adrian Adonis's hair at "
                 "WrestleMania III on March 29, 1987, following Roddy Piper's win in their hair vs "
                 "hair match. He then used garden shears as his trademark."),
        dict(
            q="What happened in Brutus Beefcake's parasailing accident?",
            a="In July 1990, as he got ready to parasail, a boat driver pulled a friend's knees into "
              "his face. The bones of his face were crushed. He was out almost two years and missed "
              "his SummerSlam 1990 title shot at Mr. Perfect.",
            q_ld="What happened to Brutus Beefcake in his 1990 parasailing accident?",
            a_ld="In July 1990 Brutus Beefcake suffered crushing injuries to his facial bones when a "
                 "friend's knees struck his face during a parasailing launch. He was out of wrestling "
                 "for almost two years."),
        dict(
            q="Did Brutus Beefcake ever win the Intercontinental Championship?",
            a="No. He beat The Honky Tonk Man by disqualification at WrestleMania IV, so Honky kept "
              "the belt. His SummerSlam 1988 shot was lost when Ron Bass cut him with his spurs.",
            q_ld="Did Brutus Beefcake ever hold the WWF Intercontinental Championship?",
            a_ld="No. Brutus Beefcake beat The Honky Tonk Man by disqualification at WrestleMania IV "
                 "on March 27, 1988, but a title cannot change hands on a disqualification."),
        dict(
            q="What names did Brutus Beefcake use in WCW?",
            a="Brother Bruti, The Butcher, The Man With No Name, The Zodiac, The Booty Man and The "
              "Disciple, between 1994 and 1999. As The Butcher he lost to Hulk Hogan for the WCW "
              "title at Starrcade '94.",
            q_ld="What ring names did Brutus Beefcake use in WCW?",
            a_ld="In WCW from 1994 to 1999, Ed Leslie worked as Brother Bruti, The Butcher, The Man "
                 "With No Name, The Zodiac, The Booty Man and The Disciple."),
        dict(
            q="Were Brutus Beefcake and Hulk Hogan really friends?",
            a="Yes, from grade school in Tampa. Hogan trained him and they were billed as brothers. "
              "They were estranged by 2019. Hogan inducted him into the Hall of Fame but left before "
              "his speech, and it was the last time they spoke. Hogan died on July 24, 2025.",
            q_ld="Were Brutus Beefcake and Hulk Hogan friends?",
            a_ld="Brutus Beefcake and Hulk Hogan were friends from grade school in Tampa, and Hogan "
                 "trained him. They were estranged by 2019, and Hogan's induction of Beefcake into "
                 "the WWE Hall of Fame on April 6, 2019 was the last time they spoke."),
        dict(
            q="When was Brutus Beefcake inducted into the WWE Hall of Fame?",
            a="April 6, 2019, at the Barclays Center in Brooklyn, the night before WrestleMania 35. "
              "Hulk Hogan inducted him. He was in the Class of 2019 with The Honky Tonk Man, the "
              "Hart Foundation, D-Generation X, Harlem Heat and Torrie Wilson.",
            q_ld="When was Brutus Beefcake inducted into the WWE Hall of Fame?",
            a_ld="Brutus Beefcake was inducted into the WWE Hall of Fame on April 6, 2019, as part "
                 "of the Class of 2019. Hulk Hogan inducted him."),
        dict(
            q="Who were the Mega-Maniacs?",
            a="Hulk Hogan and Brutus Beefcake, managed by Jimmy Hart, in 1993. They lost to Money "
              "Inc. by disqualification at WrestleMania IX after Hogan used Beefcake's face guard.",
            q_ld="Who were the Mega-Maniacs in the WWF?",
            a_ld="The Mega-Maniacs were Hulk Hogan and Brutus Beefcake, managed by Jimmy Hart. They "
                 "challenged Money Inc. for the WWF Tag Team Championship at WrestleMania IX on "
                 "April 4, 1993 and lost by disqualification."),
        dict(
            q="What is Brutus Beefcake doing in 2026?",
            a="He is retired; his last match was November 28, 2015. He has been a commissioner for "
              "Boca Raton Championship Wrestling since 2023.",
            q_ld="What is Brutus Beefcake doing in 2026?",
            a_ld="As of November 16, 2026, Brutus Beefcake is retired from wrestling; his last match "
                 "was on November 28, 2015. He became a commissioner for Boca Raton Championship "
                 "Wrestling in 2023."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Edward Harrison Leslie"),
        dict(label="Born", value="April 21, 1957", sub="Tampa, Florida &middot; age 69"),
        dict(label="Billed from", value="San Francisco, California"),
        dict(label="Height", value="6&#8242;4&#8243;", sub="193 cm, as billed"),
        dict(label="Weight", value="272 lb", sub="123 kg &middot; as billed"),
        dict(label="Trained by", value="Hulk Hogan &middot; Ivan Koloff"),
        dict(label="Debut", value="1977", sub="with Ron Slinker vs Ox Baker and Eric the Red"),
        dict(label="Last match", value="November 28, 2015", sub="No. 1 contender match, AML title"),
        dict(label="Finisher", value="Sleeper hold", sub="the Barber's Chair"),
        dict(label="Hall of Fame", value="Class of 2019", sub="inducted by Hulk Hogan"),
        dict(label="Also known as", value="The Barber &middot; The Butcher &middot; The Zodiac &middot; The Booty Man"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1957-04-21",
    bornplace="Tampa, Florida, United States",
    nationality="United States",
    height_cm=193,
    weight_kg=123,
    ld=dict(
        alternateName=["The Barber", "Ed Leslie", "Edward Harrison Leslie", "Ed Boulder",
                       "Dizzy Hogan", "Brother Bruti", "The Butcher", "The Man With No Name",
                       "The Zodiac", "The Booty Man", "The Disciple"],
        award=["WWF Tag Team Championship (1 reign, with Greg Valentine, 1985-1986)",
               "NWA Southeastern Tag Team Championship (3 reigns)",
               "WWWA Heavyweight Championship (1 reign)",
               "BCW Tag Team Championship (1 reign, with Greg Valentine)",
               "AWF Tag Team Championship (1 reign, with Greg Valentine)",
               "WWE Hall of Fame (Class of 2019)"],
        knowsAbout=["Professional wrestling", "WWE", "WCW", "Tag team wrestling"],
        description="Brutus Beefcake (Ed Leslie) is an American retired professional wrestler "
                    "known as The Barber. A childhood friend of Hulk Hogan, he won the WWF Tag "
                    "Team Championship with Greg Valentine as The Dream Team in 1985, became The "
                    "Barber after cutting Adrian Adonis's hair at WrestleMania III, and survived a "
                    "1990 parasailing accident that crushed his facial bones. In WCW he worked as "
                    "The Butcher, The Zodiac and The Booty Man. He was inducted into the WWE Hall of "
                    "Fame in 2019.",
        sameAs=["https://en.wikipedia.org/wiki/Brutus_Beefcake"],
    ),
)
