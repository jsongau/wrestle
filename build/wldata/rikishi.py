# -*- coding: utf-8 -*-
"""Rikishi - dossier data.

Compiled November 9, 2026, from data/rikishi.md (every fact there carries a URL).
New page; no earlier Wrestle Lore page existed to harvest. He is a living legend,
not an active full-time wrestler: Hall of Famer (2015), host of the Off the Top
podcast, and as of May 3, 2026 no longer with the KnokX Pro academy he co-owned.

Deliberate omissions:
  * No career win-loss total. None is verifiable (Cagematch is JS-gated).
  * No Signature section. No star rating for any Rikishi match was verified.
  * No walk-out band. His entrance theme was not confirmed in an opened source.
  * No social links. No official handle was verified in an opened page.
  * No tag title "with Haku". The two teamed in early 2001 but held no title
    together in any source opened; the 2002 World Tag reign was with Rico.
  * Undated or result-less bouts (Fully Loaded 2000 cage match, Judgment Day 2001
    vs William Regal, the 2007 All Japan debut) are in the prose, not the table.
  * Chris Benoit is named in plain text only, for the Intercontinental title win
    (career-defining) per the standing site rule. The generator never links him.
"""

ROWS = [
    # ---- territories and international
    dict(result="W", date="1987-11-07", promo="IND", type="tag",
         event="WWC, Guaynabo, Puerto Rico", opponent="Invader I & Invader III",
         stip="Tag, with Samu as the Samoan SWAT Team", title="WWC Caribbean Tag Team"),
    dict(result="W", date="1988-08-12", promo="IND", type="tag", landmark=True,
         event="World Class Championship Wrestling", opponent="Kerry & Kevin Von Erich",
         stip="Tag, with Samu; first of three reigns", title="WCWA World Tag Team"),
    dict(result="W", date="1988-09-12", promo="IND", type="tag",
         event="World Class Championship Wrestling", opponent="John Tatum & Jimmy Jack Funk",
         stip="Tag, with Samu", title="WCWA Texas Tag Team"),
    # ---- WWF, The Headshrinkers and after
    dict(result="L", date="1993-03-01", promo="WWF",
         event="Monday Night Raw", opponent="Bret Hart",
         stip="Title match, despite Samu's interference", title="WWF Championship"),
    dict(result="W", date="1994-04-26", promo="WWF", type="tag", landmark=True,
         event="Monday Night Raw (aired May 2)", opponent="The Quebecers",
         stip="Tag, with Samu; Lou Albano in the corner", title="WWF World Tag Team Championship"),
    dict(result="W", date="1994-06-19", promo="WWF", type="tag",
         event="King of the Ring", opponent="Yokozuna & Crush",
         stip="Tag, with Samu; titles retained", title="WWF World Tag Team Championship"),
    dict(result="L", date="1994-08-28", promo="WWF", type="tag",
         event="House show, Indianapolis", opponent="Shawn Michaels & Diesel",
         stip="Tag, with Samu; titles lost", title="WWF World Tag Team Championship"),
    dict(result="L", date="1995-06-22", promo="WWF", type="tag",
         event="House show, London", opponent="Men on a Mission",
         stip="The Headshrinkers' final match", title=""),
    dict(result="W", date="1995-07-29", promo="WWF",
         event="WWF Superstars", opponent="Rad Radford",
         stip="Debut of \"Make a Difference\" Fatu", title=""),
    dict(result="L", date="1997-03-23", promo="WWF", landmark=True,
         event="WrestleMania 13", opponent="Rocky Maivia",
         stip="As The Sultan", title="Intercontinental Championship"),
    # ---- the rebuild
    dict(result="L", date="1999-07-24", promo="IND",
         event="Power Pro Wrestling", opponent="Kurt Angle",
         stip="As J.R. Smooth; title lost", title="PPW Heavyweight"),
    dict(result="W", date="1999-10-05", promo="WWF",
         event="Sunday Night Heat (dark match)", opponent="Crash Holly",
         stip="Tryout return", title=""),
    dict(result="W", date="1999-11-13", promo="WWF", landmark=True,
         event="WWF Metal", opponent="Julio Fantastico",
         stip="First match as Rikishi", title=""),
    dict(result="L", date="2000-01-23", promo="WWF", type="tag",
         event="Royal Rumble", opponent="The 2000 Rumble field",
         stip="Seven eliminations, Too Cool included after the dance; six men threw him out", title=""),
    dict(result="W", date="2000-06-22", promo="WWF", landmark=True,
         event="SmackDown", opponent="Chris Benoit",
         stip="Singles; taped June 20", title="Intercontinental Championship"),
    dict(result="W", date="2000-06-25", promo="WWF",
         event="King of the Ring", opponent="Val Venis",
         stip="Tournament semifinal", title=""),
    dict(result="L", date="2000-06-25", promo="WWF", landmark=True,
         event="King of the Ring", opponent="Kurt Angle",
         stip="Tournament final, after chair shots from both semifinal and final opponents", title=""),
    dict(result="L", date="2000-07-06", promo="WWF",
         event="SmackDown", opponent="Val Venis",
         stip="Tazz hits him with a camera; title lost", title="Intercontinental Championship"),
    dict(result="NC", date="2000-10-22", promo="WWF", landmark=True,
         event="No Mercy", opponent="Steve Austin",
         stip="No Holds Barred; Austin tries to run him over in the parking lot", title=""),
    dict(result="L", date="2000-11-19", promo="WWF",
         event="Survivor Series", opponent="The Rock",
         stip="Singles", title=""),
    dict(result="L", date="2000-12-10", promo="WWF", type="tag", landmark=True,
         event="Armageddon", opponent="Kurt Angle, Steve Austin, Triple H, The Rock, The Undertaker",
         stip="Six-man Hell in a Cell; chokeslammed off the cell by The Undertaker", title="WWF Championship"),
    dict(result="L", date="2001-01-21", promo="WWF", type="tag",
         event="Royal Rumble", opponent="The 2001 Rumble field",
         stip="Entered No. 30; eliminated The Undertaker; eliminated by The Rock", title=""),
    dict(result="W", date="2002-05-19", promo="WWF", type="tag", landmark=True,
         event="Judgment Day", opponent="Billy & Chuck",
         stip="Tag, Rico revealed as his secret partner", title="WWF World Tag Team Championship"),
    dict(result="L", date="2002-06-06", promo="WWF", type="tag",
         event="SmackDown", opponent="Billy & Chuck",
         stip="Rico turns on him; titles lost", title="WWF World Tag Team Championship"),
    dict(result="L", date="2003-04-27", promo="WWE",
         event="Backlash", opponent="Sean O'Haire",
         stip="Singles, after Rikishi hits Roddy Piper with a coconut", title=""),
    dict(result="W", date="2004-02-05", promo="WWE", type="tag", landmark=True,
         event="SmackDown", opponent="The Basham Brothers",
         stip="Tag, with Scotty 2 Hotty", title="WWE Tag Team Championship"),
    dict(result="L", date="2004-04-22", promo="WWE", type="tag",
         event="SmackDown", opponent="Charlie Haas & Rico",
         stip="Tag, with Scotty 2 Hotty; titles lost; his last WWE run ends", title="WWE Tag Team Championship"),
    # ---- legend appearances
    dict(result="W", date="2012-07-16", promo="WWE", landmark=True,
         event="Monday Night Raw", opponent="Heath Slater",
         stip="Samoan Spike and Banzai Drop as tributes to Umaga and Yokozuna", title=""),
    dict(result="W", date="2014-01-06", promo="WWE", type="tag",
         event="Old School Raw", opponent="3MB",
         stip="Six-man, with Too Cool", title=""),
    dict(result="W", date="2019-03-23", promo="IND", type="tag",
         event="Grind City Wrestling, Memphis", opponent="The Steiner Brothers",
         stip="Tag, with Jerry Lawler, at a Grizzlies halftime", title="GCW Tag Team (inaugural)"),
]

DATA = dict(
    slug="rikishi",
    name="Rikishi",
    realname="Solofa Fatu Jr.",
    epithet="The Stink Face",
    hook="Record, Titles & the Hit-and-Run",
    art="rikishi",

    meta_desc=("Rikishi (Solofa Fatu Jr.): Headshrinkers tag champion in 1994, The Sultan, Too "
               "Cool's dancer, 2000 Intercontinental champion, the driver in the Stone Cold "
               "hit-and-run, 2015 Hall of Famer and father of The Usos and Solo Sikoa. Full "
               "sourced record and career."),
    og_desc=("The Anoa'i heavyweight who danced with Too Cool, invented the Stink Face, ran down "
             "Steve Austin in the storyline, and raised The Usos and Solo Sikoa. All sourced."),
    tw_desc="Rikishi: three gimmicks that missed, one that changed everything, and three sons who run a division.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1985",
    height_imp="6&#8242;1&#8243;",
    weight_lb="425",
    vitals_tagline="Stink Face &middot; Rump Shaker &middot; Rikishi Driver",
    support_note="Merch &middot; Podcast &middot; Watch",
    sp_items=[
        dict(ic="RK", title="Rikishi Legends Merch", sub="WWE Shop", tag="Shop",
             href="https://shop.wwe.com/"),
        dict(ic="OT", title="Off the Top", sub="His podcast", tag="Listen",
             href="https://podcasts.apple.com/podcast/id1725848404"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/rikishi"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2015 &middot; Intercontinental champion 2000 &middot; father of The Usos",
    hero_tag="San Francisco, California &middot; billed from the Isle of Samoa &middot; <em>WWC &middot; "
             "World Class &middot; WCW &middot; WWF/WWE &middot; All Japan &middot; TNA &middot; 1985&ndash;2019</em>",
    now_label="NOW",
    now_bold="Hall of Famer, podcast host",
    now_tail=(" &middot; hosts Off the Top; left the KnokX Pro academy on May 3, 2026 to rest; "
              "had emergency surgery in October 2025 and said he came out of it feeling great"),
    hstats=[
        dict(value="3",    x=True,  label="WWF/WWE Tag Titles"),
        dict(value="1",    x=True,  label="Intercontinental Title"),
        dict(value="7",    x=False, label="Eliminations, Rumble 2000"),
        dict(value="2015", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From the Headshrinkers to the father of the Bloodline's core",
    vlabel="Est. 1985 &middot; San Francisco, California",
    mono="RK",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Rikishi</b> needed four tries to find the character that made him famous. Solofa "
        "Fatu Jr. was a tag champion as Fatu of The Headshrinkers, then a stay-in-school "
        "preacher, then a masked man who never spoke. In November 1999 he came back as a 425-pound "
        "dancer in a thong who ran in to save Too Cool and stayed for the party. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">7</span>'
        '<span class="pull-cap">eliminations in the 2000 Royal Rumble, Too Cool included</span></span>'
        "Within two months he eliminated seven men in the 2000 Royal Rumble, including both of his "
        "dancing partners. The Stink Face, in which he slapped his backside and sat on an opponent's face, became "
        "the move every crowd waited for. In June 2000 he won the Intercontinental Championship "
        "from Chris Benoit and reached the King of the Ring final against Kurt Angle.",

        "He comes from wrestling's biggest family. His uncles are Afa and Sika, The Wild Samoans, "
        "who trained him. His brothers are Sam Fatu, the Tonga Kid, and Eddie Fatu, who wrestled "
        "as Umaga. Yokozuna, Samu and Roman Reigns are cousins, and Jacob Fatu is his nephew. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">3</span>'
        '<span class="pull-cap">sons in WWE: Jimmy Uso, Jey Uso and Solo Sikoa</span></span>'
        "Three of his sons became WWE stars: the twins Jimmy and Jey Uso, and Solo Sikoa. They are "
        "the blood core of The Bloodline. The Usos inducted him into the WWE Hall of Fame on "
        "March 28, 2015, in San Jose, the night before WrestleMania 31.",

        "The tag work came first. With Samu he won titles in Puerto Rico and Texas in 1987 and "
        "1988, then joined the WWF in 1992 as The Headshrinkers. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1994</span>'
        '<span class="pull-cap">WWF World Tag Team Championship, with Samu, from The Quebecers</span></span>'
        "They beat The Quebecers for the WWF World Tag Team Championship in 1994 and lost it to "
        "Shawn Michaels and Diesel that August. As Rikishi he won the title again with Rico in "
        "2002 and the WWE Tag Team Championship with Scotty 2 Hotty in 2004. WWE released him on "
        "July 16, 2004, after an injury he had not been cleared from.",

        "Rikishi was the driver in the hit-and-run on Steve Austin, but not the man who planned "
        "it. Austin was run down in the parking garage at Survivor Series on November 14, 1999. "
        "When Commissioner Mick Foley confronted Rikishi on Raw on October 9, 2000, he confessed "
        "and said he did it for The Rock, to help his cousin become the top star. Triple H was then "
        "revealed as the man who hired him. The confession turned Rikishi heel and put him in the "
        "main event: a no contest with Austin at No Mercy and a loss to The Rock at Survivor "
        "Series 2000. His first match as Rikishi was on WWF Metal, November 13, 1999.",

        "After WWE he worked in Italy as Kishi, in All Japan as Sumo Rikishi and briefly in TNA as "
        "Junior Fatu in 2007. He returned for a Raw win over Heath Slater in 2012 and a six-man "
        "with Too Cool in 2014. With Jerry Lawler he won Grind City Wrestling's first tag title in "
        "2019. He co-owned the KnokX Pro academy until May 3, 2026, when he stepped away to rest. "
        "He hosts the podcast Off the Top, where he talks about his family and the business.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "WWF", "WWE"],
        promo_labels={"IND": "Territories &amp; indies", "WWF": "WWF", "WWE": "WWE"},
        stats=[
            ("1&times;", "Intercontinental"),
            ("2&times;", "WWF World Tag"),
            ("1&times;", "WWE Tag Team"),
            ("3&times;", "WCWA World Tag"),
            ("7",        "Rumble 2000 eliminations"),
            ("2015",     "Hall of Fame"),
        ],
        lead=("Thirty documented bouts and title changes from 1987 to 2019, a highlight subset and "
              "not a career count. No career win&ndash;loss total is published because none was "
              "verified. The Survivor Series 1999 hit-and-run is not a row because Rikishi did "
              "not wrestle Austin that night. Filter by promotion or match type, tap a column "
              "header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- titles
    titles=dict(
        stats=[
            ("0",        "World title reigns"),
            ("1&times;", "Intercontinental"),
            ("3&times;", "WWF/WWE tag titles"),
            ("2015",     "Hall of Fame"),
        ],
        lead=("He never held a world title, though he was in the 2000 Hell in a Cell for one. "
              "His gold is tag gold with three different partners, plus one Intercontinental "
              "reign at his peak."),
        rows=[
            dict(ic="IC", name="WWF Intercontinental Championship", count="1",
                 sub="Won from Chris Benoit on SmackDown, June 22, 2000 (taped June 20) &middot; "
                     "lost to Val Venis on SmackDown, July 6, 2000, after Tazz hit him with a camera"),
            dict(ic="T", name="WWF World Tag Team Championship", count="2",
                 sub="With Samu as The Headshrinkers, from The Quebecers on Raw, April 26, 1994 "
                     "(aired May 2); lost to Shawn Michaels and Diesel, August 28, 1994 &middot; "
                     "with Rico, Judgment Day, May 19, 2002; lost to Billy and Chuck, June 6, 2002"),
            dict(ic="T", name="WWE Tag Team Championship", count="1",
                 sub="With Scotty 2 Hotty, from the Basham Brothers on SmackDown, February 5, 2004; "
                     "lost to Charlie Haas and Rico, April 22, 2004"),
            dict(ic="WC", name="WCWA World Tag Team Championship", count="3",
                 sub="With Samu in World Class &middot; first won August 12, 1988 from Kerry and "
                     "Kevin Von Erich"),
            dict(ic="TX", name="WCWA Texas Tag Team Championship", count="1",
                 sub="With Samu, September 12, 1988, from John Tatum and Jimmy Jack Funk"),
            dict(ic="PR", name="WWC Caribbean Tag Team Championship", count="1",
                 sub="With Samu, November 7, 1987, Guaynabo, from Invader I and Invader III"),
            dict(ic="UW", name="UWA World Trios Championship", count="1",
                 sub="1991, with Samu and Yokozuna, held about two months"),
            dict(ic="GC", name="GCW Tag Team Championship (Grind City)", count="1",
                 sub="Inaugural champions with Jerry Lawler, March 23, 2019, over the Steiner "
                     "Brothers at a Memphis Grizzlies halftime"),
            dict(ic="PP", name="PPW Heavyweight Championship", count="1",
                 sub="Power Pro Wrestling, 1999, as J.R. Smooth &middot; won from Michael Hayes, "
                     "lost to Kurt Angle July 24, 1999"),
            dict(ic="RL", name="Revolucion Lucha Libre Campeonato Internacional Absoluto", count="5",
                 sub="Per Wikipedia's championship list"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2015 &middot; March 28, 2015, San Jose, inducted by his sons Jimmy "
                     "and Jey Uso"),
        ],
    ),

    # ---------------------------------------------------------------- factions
    slot5=dict(
        id="factions",
        lead="Family first, then the dance floor.",
        cards=[
            dict(era="1986&ndash;1991",
                 name="The Samoan SWAT Team",
                 members="Fatu, Samu; later Sam Fatu as the New Wild Samoans",
                 desc="Formed in New Japan in 1986. They won tag titles in Puerto Rico and World "
                      "Class, joined WCW in 1989, and won UWA trios gold with Yokozuna in 1991."),
            dict(era="WWF &middot; 1992&ndash;1995",
                 name="The Headshrinkers",
                 members="Fatu, Samu, later Sione; managed by Afa, then Lou Albano",
                 desc="WWF World Tag Team champions in 1994 after a face turn. They lost the titles "
                      "to Shawn Michaels and Diesel and wrestled their last match on June 22, 1995."),
            dict(era="WWF &middot; 1999&ndash;2000, 2014",
                 name="Too Cool",
                 members="Rikishi, Scotty 2 Hotty, Grand Master Sexay",
                 desc="The trio that danced after every match. Rikishi joined in November 1999, "
                      "left after his October 2000 heel turn, and reunited with them on Old School "
                      "Raw in 2014. He won the WWE Tag Team Championship with Scotty in 2004."),
            dict(era="WWF &middot; early 2001",
                 name="Rikishi and Haku",
                 members="Rikishi, Haku",
                 desc="A heavyweight pairing against the Brothers of Destruction, the Dudley Boyz "
                      "and the Hardy Boyz. They held no title together."),
            dict(era="WWE &middot; family",
                 name="The Usos and The Bloodline",
                 members="Sons Jimmy Uso, Jey Uso and Solo Sikoa; nephew Jacob Fatu",
                 desc="He trained his sons and his nephew. The Usos became WWE's most decorated "
                      "modern tag team and, with Solo Sikoa and their cousin Roman Reigns, the "
                      "core of The Bloodline."),
        ],
    ),

    # ---------------------------------------------------------------- personas
    personas=dict(
        lead="Nine names. One of them stuck.",
        cards=[
            dict(mono="PA", era="Montreal &middot; 1985", name="Prince Alofa",
                 desc="His debut character, a high-flying babyface for Lutte Internationale."),
            dict(mono="F", era="1986&ndash;1995", name="Fatu",
                 desc="The Samoan SWAT Team and The Headshrinkers with Samu. Billed from the Isle "
                      "of Samoa."),
            dict(mono="MD", era="WWF &middot; 1995&ndash;1996", name="\"Make a Difference\" Fatu",
                 desc="Debuted July 29, 1995 with anti-drug, stay-in-school vignettes from San "
                      "Francisco. Dropped in April 1996."),
            dict(mono="S", era="WWF &middot; 1996&ndash;1998", name="The Sultan",
                 desc="Masked and silent, managed by The Iron Sheik and Bob Backlund. Lost to Rocky "
                      "Maivia for the Intercontinental title at WrestleMania 13."),
            dict(mono="JR", era="Power Pro &middot; 1999", name="J.R. Smooth",
                 desc="A rap gimmick in Power Pro Wrestling. He won its heavyweight title and lost "
                      "it to Kurt Angle."),
            dict(mono="RK", era="WWF/WWE &middot; 1999&ndash;2004", name="Rikishi",
                 desc="The dancer with Too Cool, the Stink Face, the Intercontinental title, then "
                      "the confessed driver of the hit-and-run."),
            dict(mono="K", era="Italy &middot; 2005", name="Kishi",
                 desc="The shortened name he used for Nu-Wrestling Evolution after a WWE trademark "
                      "notice."),
            dict(mono="SR", era="All Japan &middot; 2007", name="Sumo Rikishi",
                 desc="Brought in by Keiji Mutoh in February 2007 to feud with Akebono."),
            dict(mono="JF", era="TNA &middot; 2007", name="Junior Fatu",
                 desc="Debuted on Impact September 13, 2007; released October 30 after a pay dispute."),
        ],
    ),

    # ---------------------------------------------------------------- career
    career=dict(
        lead="Montreal to the Hall of Fame, by way of four reinventions.",
        rows=[
            dict(year="1985", title="Debut as Prince Alofa",
                 desc="Trained by his uncles Afa and Sika, he starts in Montreal and also works in "
                      "New York City."),
            dict(year="1987", title="First tag gold",
                 desc="With Samu as the Samoan SWAT Team, wins the WWC Caribbean Tag Team title in "
                      "Puerto Rico on November 7."),
            dict(year="1988", title="World Class",
                 desc="Beats Kerry and Kevin Von Erich for the WCWA World Tag Team title on August "
                      "12 and adds the Texas Tag Team title on September 12."),
            dict(year="1989", title="WCW",
                 desc="Joins WCW late in the year; with Sam Fatu the team becomes the New Wild "
                      "Samoans after Starrcade."),
            dict(year="1992", title="The Headshrinkers",
                 desc="Debuts in the WWF with Samu, managed by Afa."),
            dict(year="1994", title="WWF World Tag Team champions",
                 desc="Beat The Quebecers on Raw in April, retain at King of the Ring on June 19, "
                      "lose to Shawn Michaels and Diesel on August 28."),
            dict(year="1995", title="\"Make a Difference\"",
                 desc="The Headshrinkers end in June; Fatu returns as a singles act on July 29."),
            dict(year="1997", title="The Sultan at WrestleMania 13",
                 desc="Loses to Rocky Maivia for the Intercontinental title on March 23. The "
                      "gimmick ends in January 1998."),
            dict(year="1999", title="Rikishi",
                 desc="Trains at the Funking Conservatory, works Power Pro as J.R. Smooth, then "
                      "debuts as Rikishi on WWF Metal on November 13 and saves Too Cool on Raw "
                      "November 22. Steve Austin is run down at Survivor Series on November 14."),
            dict(year="2000", title="Peak year",
                 desc="Seven Rumble eliminations in January, the Intercontinental title in June, "
                      "the King of the Ring final, the October 9 confession, a no contest with "
                      "Austin, and the Armageddon Hell in a Cell. PWI's Comeback of the Year."),
            dict(year="2001", title="No. 30 and a shoulder injury",
                 desc="Draws No. 30 in the Royal Rumble and eliminates The Undertaker. Hurts his "
                      "shoulder against William Regal on May 20 and returns December 6 with a "
                      "Stink Face on Vince McMahon."),
            dict(year="2002", title="Tag champion with Rico",
                 desc="Wins the WWF World Tag Team title at Judgment Day on May 19; Rico turns on "
                      "him and they lose it on June 6. Feuds with John Cena late in the year."),
            dict(year="2004", title="Tag champion with Scotty, then released",
                 desc="Wins the WWE Tag Team title on February 5, loses it April 22, and is "
                      "released July 16."),
            dict(year="2007", title="Japan, Mexico, TNA",
                 desc="All Japan as Sumo Rikishi in February, AAA TripleMania in August, TNA as "
                      "Junior Fatu in September and October."),
            dict(year="2012", title="Back on Raw",
                 desc="Beats Heath Slater on July 16 and appears on Raw 1000 a week later. Represents "
                      "the family at Yokozuna's Hall of Fame induction."),
            dict(year="2015", title="Hall of Fame",
                 desc="Announced in February; inducted March 28 in San Jose by Jimmy and Jey Uso."),
            dict(year="2019", title="Grind City tag champion",
                 desc="Wins the inaugural GCW Tag Team title with Jerry Lawler on March 23."),
            dict(year="2025", title="Emergency surgery",
                 desc="A six-hour emergency procedure in October. He did not say what it was for."),
            dict(year="2026", title="Steps away from KnokX",
                 desc="Leaves the academy he co-owned on May 3 to rest. Keeps hosting Off the Top."),
        ],
    ),

    # ---------------------------------------------------------------- rivalries
    rivalries=dict(
        lead="The men on the other side of the confession.",
        cards=[
            dict(name="Steve Austin", slug="stone-cold-steve-austin",
                 desc="Run down at Survivor Series 1999. Rikishi confessed on October 9, 2000, and "
                      "their No Holds Barred match at No Mercy ended in a no contest when Austin "
                      "tried to run him over. They met again in the Armageddon Hell in a Cell."),
            dict(name="The Rock", slug="the-rock",
                 desc="The Sultan lost to Rocky Maivia at WrestleMania 13. Rikishi said he ran Austin "
                      "down for The Rock, then lost to him at Survivor Series 2000 and was eliminated "
                      "by him in the 2001 Royal Rumble."),
            dict(name="Triple H", slug="triple-h",
                 desc="Revealed as the man who hired Rikishi to drive the car, which closed the "
                      "hit-and-run mystery."),
            dict(name="Val Venis",
                 desc="Took the Intercontinental title on July 6, 2000 after Tazz's camera shot, then "
                      "beat Rikishi again in a steel cage at Fully Loaded, where Rikishi dove from "
                      "the top of the cage."),
            dict(name="Kurt Angle", slug="kurt-angle",
                 desc="Took the PPW title from J.R. Smooth in 1999, beat Rikishi in the King of the "
                      "Ring 2000 final, and kept the WWF title in the Armageddon cell."),
            dict(name="Billy and Chuck",
                 desc="Lost the WWF World Tag Team title to Rikishi and his secret partner Rico at "
                      "Judgment Day 2002, and won it back three weeks later when Rico turned."),
        ],
    ),

    # ---------------------------------------------------------------- media
    media=dict(
        h2="Media &amp; Gaming",
        lead="Off the Top, on screen and in the games.",
        rows=[
            dict(when="Now", title="Off the Top", kind="Podcast",
                 desc="His podcast. He covered the 2026 Royal Rumble and the advice he gave Royce "
                      "Keys, whom he trained, and gave a health update after his October 2025 surgery."),
            dict(when="Film", title="Natale a Miami &middot; Sandy Wexler", kind="Film",
                 desc="Also Kingdom of Gladiators: The Tournament."),
            dict(when="TV", title="Victorious &middot; The Big Show Show", kind="TV",
                 desc="Guest appearances on both series."),
            dict(when="2012&ndash;", title="WWE video games", kind="Game",
                 desc="Playable in WWE '13 and several WWE 2K titles, including the WWE 2K22 Banzai "
                      "Pack released April 26, 2022 with Umaga."),
            dict(when="2012&ndash;2020", title="WWE legend appearances", kind="TV",
                 desc="Raw 1000 (2012), Old School Raw (2014), Raw Reunion (2019) and The "
                      "Undertaker's farewell at Survivor Series (2020)."),
        ],
    ),

    # ---------------------------------------------------------------- feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("7",    "Rumble 2000 eliminations"),
            ("No. 27", "PWI 500, 2000"),
            ("3",    "Tag partners with WWF/WWE gold"),
        ],
        rows=[
            dict(name="Tag champion with three partners in WWF/WWE",
                 sub="Samu (1994), Rico (2002) and Scotty 2 Hotty (2004)."),
            dict(name="Seven eliminations in the 2000 Royal Rumble",
                 sub="Including his Too Cool partners after the dance; it took six wrestlers to throw him out."),
            dict(name="PWI Comeback of the Year, 2000",
                 sub="Ranked No. 27 in that year's PWI 500."),
            dict(name="Intercontinental champion and King of the Ring finalist in one week",
                 sub="Title won on SmackDown, June 22, 2000; final lost to Kurt Angle, June 25."),
            dict(name="In the six-man Hell in a Cell at Armageddon 2000",
                 sub="With Kurt Angle, Steve Austin, Triple H, The Rock and The Undertaker."),
            dict(name="Father of three WWE stars",
                 sub="Jimmy Uso, Jey Uso and Solo Sikoa. Son Thamiko debuted in 2023."),
            dict(name="Inaugural Grind City tag champion at 53",
                 sub="With Jerry Lawler, March 23, 2019, over the Steiner Brothers."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Tag titles with "
                  "Haku are sometimes claimed; no source opened lists one."),
    ),

    # ---------------------------------------------------------------- reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/rikishi"),
        dict(k="WWE.com", v="Hall of Fame 2015 announcement",
             href="https://wwe.com/classics/wwe-hall-of-fame/rikishi-announcement-2015"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Rikishi_(wrestler)"),
        dict(k="Wikipedia", v="Too Cool", href="https://en.wikipedia.org/wiki/Too_Cool"),
        dict(k="Ringside News", v="Leaves KnokX Pro, May 3, 2026",
             href="https://www.ringsidenews.com/rikishi-announces-leave-knokx-pro/"),
        dict(k="411mania", v="Update after emergency surgery, October 2025",
             href="https://411mania.com/wrestling/rikishi-update-emergency-surgery-october-2025/"),
        dict(k="PWMania", v="Off the Top on Royce Keys, February 2026", href="https://www.pwmania.com/?p=523487"),
        dict(k="Podcast", v="Off the Top", href="https://podcasts.apple.com/podcast/id1725848404"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/rikishi.md"),
    ],

    # ---------------------------------------------------------------- faq
    faq=[
        dict(
            q="Who ran over Stone Cold Steve Austin?",
            a="Rikishi was the driver. Austin was run down at Survivor Series on November 14, 1999. "
              "On Raw on October 9, 2000, Rikishi confessed when Mick Foley confronted him and said "
              "he did it for The Rock. Triple H was then revealed as the man who hired him.",
            q_ld="Who ran over Stone Cold Steve Austin at Survivor Series 1999?",
            a_ld="In the storyline, Rikishi was the driver who ran over Steve Austin at Survivor "
                 "Series on November 14, 1999. He confessed on Raw on October 9, 2000, saying he did "
                 "it for The Rock, and Triple H was later revealed as the mastermind who hired him."),
        dict(
            q="Is Rikishi the father of The Usos?",
            a="Yes. Jimmy and Jey Uso are his twin sons, and Solo Sikoa is his son too. He trained "
              "them, and The Usos inducted him into the WWE Hall of Fame in 2015.",
            q_ld="Is Rikishi the father of The Usos and Solo Sikoa?",
            a_ld="Yes. Rikishi, Solofa Fatu Jr., is the father of twins Jimmy Uso and Jey Uso and of "
                 "Solo Sikoa. The Usos inducted him into the WWE Hall of Fame on March 28, 2015."),
        dict(
            q="How is Rikishi related to Roman Reigns?",
            a="They are cousins in the Anoa'i family. Roman Reigns is the son of Sika, one of the "
              "Wild Samoans, and Sika and Afa are Rikishi's uncles.",
            q_ld="How is Rikishi related to Roman Reigns?",
            a_ld="Rikishi and Roman Reigns are cousins in the Anoa'i wrestling family. Reigns is the "
                 "son of Sika Anoa'i, who with his brother Afa formed The Wild Samoans; both are "
                 "Rikishi's uncles."),
        dict(
            q="Was Rikishi in The Headshrinkers?",
            a="Yes, as Fatu, with Samu. Managed by Afa and later Lou Albano, they won the WWF World "
              "Tag Team Championship from The Quebecers in 1994 and lost it to Shawn Michaels and "
              "Diesel on August 28, 1994.",
            q_ld="Was Rikishi a member of The Headshrinkers?",
            a_ld="Yes. Rikishi wrestled as Fatu in The Headshrinkers with his cousin Samu from 1992 "
                 "to 1995. They won the WWF World Tag Team Championship from The Quebecers in 1994 "
                 "and lost it to Shawn Michaels and Diesel on August 28, 1994."),
        dict(
            q="Was Rikishi The Sultan?",
            a="Yes. From August 1996 to January 1998 he wrestled masked and silent as The Sultan, "
              "managed by The Iron Sheik and Bob Backlund. He lost to Rocky Maivia for the "
              "Intercontinental Championship at WrestleMania 13.",
            q_ld="Was Rikishi The Sultan in WWF?",
            a_ld="Yes. Rikishi wrestled as the masked Sultan in the WWF from August 1996 to January "
                 "1998, managed by The Iron Sheik and Bob Backlund, and lost to Rocky Maivia for the "
                 "Intercontinental Championship at WrestleMania 13 on March 23, 1997."),
        dict(
            q="When did Rikishi win the Intercontinental Championship?",
            a="On SmackDown, June 22, 2000, over Chris Benoit. The match was taped June 20. He lost "
              "the title to Val Venis on July 6, 2000.",
            q_ld="When did Rikishi win the Intercontinental Championship?",
            a_ld="Rikishi won the WWF Intercontinental Championship on the June 22, 2000 episode of "
                 "SmackDown, taped June 20, and lost it to Val Venis on July 6, 2000."),
        dict(
            q="Did Rikishi win tag titles with Haku?",
            a="No source we opened lists one. Rikishi and Haku teamed in early 2001 against the "
              "Brothers of Destruction, the Dudley Boyz and the Hardy Boyz. His WWF and WWE tag "
              "reigns were with Samu (1994), Rico (2002) and Scotty 2 Hotty (2004).",
            q_ld="Did Rikishi and Haku win the WWF Tag Team Championship?",
            a_ld="No title reign for Rikishi and Haku is recorded. Rikishi held WWF or WWE tag team "
                 "titles with Samu in 1994, with Rico in 2002 and with Scotty 2 Hotty in 2004."),
        dict(
            q="What is the Stink Face?",
            a="Rikishi's signature move. He slapped his own backside as the signal and sat on the "
              "opponent's face. It sometimes "
              "served as a finisher. His other listed moves are the Rump Shaker and Rikishi Driver.",
            q_ld="What is Rikishi's Stink Face?",
            a_ld="The Stink Face is Rikishi's signature move, in which he slaps his backside as a "
                 "signal and sits on an opponent's face. WWE also lists "
                 "the Rump Shaker and the Rikishi Driver among his moves."),
        dict(
            q="When was Rikishi inducted into the WWE Hall of Fame?",
            a="March 28, 2015, in San Jose, the night before WrestleMania 31. His sons Jimmy and Jey "
              "Uso inducted him.",
            q_ld="When was Rikishi inducted into the WWE Hall of Fame?",
            a_ld="Rikishi was inducted into the WWE Hall of Fame on March 28, 2015 in San Jose, "
                 "California, the night before WrestleMania 31, by his sons Jimmy and Jey Uso."),
        dict(
            q="What is Rikishi doing in 2026?",
            a="He hosts the podcast Off the Top. On May 3, 2026 he left the KnokX Pro academy he "
              "co-owned, saying he wanted to rest. He had emergency surgery in October 2025 and said "
              "afterward that he felt like a new person.",
            q_ld="What is Rikishi doing in 2026?",
            a_ld="As of November 9, 2026, Rikishi hosts the podcast Off the Top. He left the KnokX "
                 "Pro Entertainment and Academy on May 3, 2026 to rest, after an emergency surgery in "
                 "October 2025 from which he said he recovered well."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Solofa Fatu Jr."),
        dict(label="Born", value="October 11, 1965", sub="San Francisco, California &middot; age 61"),
        dict(label="Billed from", value="The Isle of Samoa", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;1&#8243;", sub="185 cm, as billed"),
        dict(label="Weight", value="425 lb", sub="193 kg, as billed"),
        dict(label="Trained by", value="Afa &amp; Sika Anoa'i", sub="later the Funking Conservatory, 1998"),
        dict(label="Debut", value="1985", sub="as Prince Alofa, Montreal"),
        dict(label="Rikishi debut", value="November 13, 1999", sub="WWF Metal, over Julio Fantastico"),
        dict(label="Signature", value="Stink Face", sub="also Rump Shaker, Rikishi Driver"),
        dict(label="Hall of Fame", value="Class of 2015", sub="inducted by Jimmy and Jey Uso"),
        dict(label="Family", value="Anoa'i", sub="father of The Usos and Solo Sikoa"),
        dict(label="Also known as", value="Fatu &middot; The Sultan &middot; Kishi &middot; Junior Fatu"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1965-10-11",
    bornplace="San Francisco, California, United States",
    nationality="United States",
    height_cm=185,
    weight_kg=193,
    ld=dict(
        alternateName=["Solofa Fatu Jr.", "Fatu", "The Sultan", "Prince Alofa", "J.R. Smooth",
                       "Kishi", "Sumo Rikishi", "Junior Fatu"],
        award=["WWF Intercontinental Championship (1 reign, 2000)",
               "WWF World Tag Team Championship (2 reigns, with Samu in 1994 and Rico in 2002)",
               "WWE Tag Team Championship (1 reign, with Scotty 2 Hotty, 2004)",
               "WCWA World Tag Team Championship (3 reigns, with Samu)",
               "WCWA Texas Tag Team Championship (1 reign, with Samu)",
               "WWC Caribbean Tag Team Championship (1 reign, with Samu)",
               "PWI Comeback of the Year (2000)",
               "WWE Hall of Fame (Class of 2015)"],
        knowsAbout=["Professional wrestling", "WWE", "Tag team wrestling", "Wrestling training"],
        description="Rikishi, born Solofa Fatu Jr., is an American professional wrestler of the "
                    "Anoa'i family. He won the WWF World Tag Team Championship with Samu as The "
                    "Headshrinkers in 1994, wrestled as The Sultan, and became a star in 1999 as "
                    "Rikishi with Too Cool. He won the Intercontinental Championship in 2000, was "
                    "revealed as the driver in the Steve Austin hit-and-run storyline, and won tag "
                    "titles with Rico and Scotty 2 Hotty. He is the father of Jimmy Uso, Jey Uso and "
                    "Solo Sikoa and was inducted into the WWE Hall of Fame in 2015.",
        sameAs=["https://en.wikipedia.org/wiki/Rikishi_(wrestler)",
                "https://www.wwe.com/superstars/rikishi"],
    ),
)
