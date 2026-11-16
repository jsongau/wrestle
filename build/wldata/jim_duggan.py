# -*- coding: utf-8 -*-
"""Hacksaw Jim Duggan - dossier data.

Compiled November 16, 2026, from data/jim-duggan.md (every fact there carries a
URL). New page: no older Wrestle Lore page existed to harvest. He is alive and
retired from the ring; his last match was May 12, 2019 in Ontario. The "now"
fields describe his WWE Legends contract (announced February 2025) and his May
2026 fan Q&A released as a podcast episode.

Deliberate omissions:
  * No career win-loss total. None was verified; record.total is the row count.
  * No Signature section. No reference star rating was found.
  * No walk-out band. No entrance-theme title or credit was verified.
  * No social links. No official account was verified in an opened source.
  * King of the Ring 1988: checked and NOT his. Ted DiBiase won that tournament
    on October 16, 1988, and Duggan is not listed. His "King" crown came from
    beating Haku on Superstars, May 13, 1989.
  * The Fabulous Freebirds: no Duggan program with the team was found. The only
    verified Freebird link is the 1986 UWF title final he lost to Terry Gordy,
    so Michael Hayes is not linked.
  * The 1987 arrest gets one neutral line that matches the Iron Sheik page.
  * Undated bouts (UWF title final, Halloween Havoc and Clash XXIX 1994 against
    Austin, the 1987 Survivor Series, the TV title "win," the career-vs-career
    win over Regal) stay in prose, not the record table.
"""

ROWS = [
    # ---- Mid-South
    dict(result="W", date="1983-07-24", promo="MS", type="tag",
         event="Mid-South, Tulsa, Oklahoma", opponent="Ted DiBiase & Mr. Olympia",
         stip="With Magnum T.A.; title change (opponents implied by the lineage)",
         title="Mid-South Tag Team Championship"),
    dict(result="L", date="1983-10-12", promo="MS", type="tag",
         event="Mid-South, Shreveport, Louisiana", opponent="Butch Reed & Jim Neidhart",
         stip="With Magnum T.A.; reign ends after 80 days", title="Mid-South Tag Team Championship"),
    # ---- WWF
    dict(result="W", date="1988-01-24", promo="WWF", landmark=True, type="tag",
         event="Royal Rumble", opponent="The first Royal Rumble field",
         stip="Entered No. 13 of 20, last eliminated One Man Gang; 33:00", title=""),
    dict(result="L", date="1988-03-27", promo="WWF", landmark=True,
         event="WrestleMania IV", opponent="Ted DiBiase",
         stip="Tournament first round, 5:02, after Andr&eacute; the Giant interfered",
         title="WWF Championship (vacant)"),
    dict(result="L", date="1988-11-24", promo="WWF", type="tag",
         event="Survivor Series", opponent="Rick Rude's team",
         stip="Disqualified for the 2x4 on Dino Bravo; his team won", title=""),
    dict(result="W", date="1988-11-26", promo="WWF",
         event="Saturday Night's Main Event", opponent="Boris Zhukov",
         stip="Flag match", title=""),
    dict(result="W", date="1989-01-15", promo="WWF", type="tag",
         event="Royal Rumble", opponent="Dino Bravo & The Rougeau Brothers",
         stip="With the Hart Foundation, two out of three falls", title=""),
    dict(result="NC", date="1989-04-02", promo="WWF",
         event="WrestleMania V", opponent="Bad News Brown",
         stip="No contest", title=""),
    dict(result="W", date="1989-05-13", promo="WWF", landmark=True,
         event="Superstars", opponent="Haku",
         stip="Becomes King of the WWF", title=""),
    dict(result="W", date="1989-05-27", promo="WWF",
         event="WWF", opponent="Rick Rude",
         stip="Countout; title stays with Rude", title="Intercontinental Championship"),
    dict(result="W", date="1989-08-28", promo="WWF", type="tag",
         event="SummerSlam", opponent="Andr&eacute; the Giant, Akeem & Big Boss Man",
         stip="Six-man, with Demolition", title=""),
    dict(result="L", date="1989-11-23", promo="WWF", type="tag",
         event="Survivor Series", opponent="The King's Court",
         stip="Captain of the 4x4s against Randy Savage's team", title=""),
    dict(result="W", date="1990-04-01", promo="WWF",
         event="WrestleMania VI", opponent="Dino Bravo",
         stip="Singles", title=""),
    dict(result="W", date="1990-08-27", promo="WWF", type="tag",
         event="SummerSlam", opponent="The Orient Express",
         stip="With Nikolai Volkoff", title=""),
    dict(result="W", date="1991-02-01", promo="WWF",
         event="WWF", opponent="Sgt. Slaughter",
         stip="Disqualification; title stays with Slaughter", title="WWF Championship"),
    dict(result="L", date="1991-06-03", promo="WWF",
         event="Madison Square Garden", opponent="The Iron Sheik",
         stip="Countout", title=""),
    dict(result="W", date="1991-11-27", promo="WWF", type="tag",
         event="Survivor Series", opponent="The Iron Sheik's team",
         stip="With Sgt. Slaughter, El Matador and Texas Tornado", title=""),
    dict(result="W", date="1992-04-05", promo="WWF", type="tag",
         event="WrestleMania VIII", opponent="The Nasty Boys, The Mountie & Repo Man",
         stip="Eight-man, with Sgt. Slaughter, Big Boss Man and Virgil", title=""),
    dict(result="W", date="1993-02-06", promo="WWF",
         event="Superstars", opponent="Yokozuna",
         stip="Knocked him down; four Banzai Drops followed", title=""),
    dict(result="L", date="1993-06-13", promo="WWF",
         event="King of the Ring", opponent="Bam Bam Bigelow",
         stip="Tournament quarterfinal", title=""),
    # ---- WCW
    dict(result="W", date="1994-09-18", promo="WCW", landmark=True,
         event="Fall Brawl", opponent="Steve Austin",
         stip="About 35 seconds, his first WCW night", title="WCW United States Championship"),
    dict(result="L", date="1994-12-27", promo="WCW", landmark=True,
         event="Starrcade, Nashville", opponent="Vader",
         stip="Title change; reign ends at 100 days", title="WCW United States Championship"),
    dict(result="W", date="1995-08-05", promo="WCW",
         event="WCW TV", opponent="Terry Richards",
         stip="Singles; Richards later wrestled as Rhyno", title=""),
    dict(result="L", date="1996-09-23", promo="WCW",
         event="Nitro", opponent="Syxx",
         stip="Syxx's first WCW match", title=""),
    dict(result="L", date="2000-10-29", promo="WCW", type="tag",
         event="Halloween Havoc", opponent="General Rection",
         stip="Handicap, with Lance Storm; Storm loses the title", title="WCW United States Championship"),
    # ---- Independents / TNA
    dict(result="W", date="2003-01-17", promo="IND",
         event="Ottawa", opponent="Jim Neidhart",
         stip="Singles", title=""),
    dict(result="L", date="2003-10-29", promo="TNA",
         event="TNA", opponent="Jeff Jarrett",
         stip="His final TNA match", title=""),
    dict(result="W", date="2005-11-11", promo="IND", type="tag",
         event="Power Wrestling Alliance, Dix Hills, NY", opponent="Greg Valentine & Brutus Beefcake",
         stip="With Tito Santana", title=""),
    # ---- WWE
    dict(result="L", date="2006-11-27", promo="WWE",
         event="Raw", opponent="Eugene",
         stip="Singles, after Eugene turned on him", title=""),
    dict(result="L", date="2007-12-31", promo="WWE",
         event="Raw", opponent="Umaga",
         stip="Royal Rumble qualifier", title=""),
    dict(result="L", date="2012-01-29", promo="WWE", type="tag",
         event="Royal Rumble", opponent="The 2012 Rumble field",
         stip="Entered No. 19, eliminated by Cody Rhodes", title=""),
    dict(result="L", date="2012-02-03", promo="WWE", type="tag",
         event="SmackDown", opponent="Primo & Epico",
         stip="With Santino Marella", title=""),
    dict(result="W", date="2012-07-03", promo="WWE", type="tag",
         event="SmackDown", opponent="Hunico, Camacho & Drew McIntyre",
         stip="Six-man, with Sgt. Slaughter and Santino Marella", title=""),
    dict(result="L", date="2019-05-12", promo="IND", landmark=True,
         event="Destiny Sunday Night Power Slam, Ontario", opponent="Gursinder Singh",
         stip="His final match", title=""),
]

DATA = dict(
    slug="jim-duggan",
    name="Hacksaw Jim Duggan",
    realname="James Edward Duggan Jr.",
    epithet="Hacksaw",
    hook="Record, Titles &amp; the 2x4",
    art="jim-duggan",

    meta_desc=("Hacksaw Jim Duggan: SMU football, Mid-South and the Rat Pack, the 2x4, winner of the "
               "first Royal Rumble on January 24, 1988, King of the WWF, WCW United States and "
               "Television champion, 2011 WWE Hall of Famer. Full sourced record."),
    og_desc=("A Glens Falls state wrestling champ and SMU captain who carried a 2x4, won the first "
             "Royal Rumble, beat Steve Austin in 35 seconds and beat cancer more than once. All sourced."),
    tw_desc="Hacksaw Jim Duggan: winner of the first Royal Rumble, King of the WWF, and the last WCW TV champion.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1979",
    height_imp="6&#8242;3&#8243;",
    weight_lb="270",
    vitals_tagline="Three Point Stance Clothesline, 2x4 in hand",
    support_note="Merch &middot; Watch",
    sp_items=[
        dict(ic="HD", title="Legends Merch", sub="WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="RR", title="Royal Rumble 1988", sub="Event record",
             tag="Read", href="https://en.wikipedia.org/wiki/Royal_Rumble_(1988)"),
        dict(ic="GR", title="Going Ringside Q&amp;A", sub="News4JAX, May 2026",
             tag="Listen", href="https://www.news4jax.com/entertainment/2026/05/27/going-ringside-ep-192-hacksaw-jim-duggan/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/hacksawjimduggan"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2011 &middot; first Royal Rumble winner, 1988 &middot; WCW U.S. and TV champion",
    hero_tag="Glens Falls, New York &middot; <em>Mid-South &middot; WWF &middot; WCW &middot; "
             "1979&ndash;2019 in the ring</em>",
    now_label="NOW",
    now_bold="Retired, WWE Legend",
    now_tail=(" &middot; last match May 12, 2019; WWE Legends deal announced February 2025; fan "
              "Q&amp;A released May 2026"),
    hstats=[
        dict(value="1988", x=False, label="First Royal Rumble"),
        dict(value="1",    x=True,  label="WCW U.S. Title Reign"),
        dict(value="1",    x=True,  label="WCW TV Title Reign"),
        dict(value="2011", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From the SMU locker room to the last man in the first Royal Rumble",
    vlabel="Est. 1979 &middot; Glens Falls, New York",
    mono="HD",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Hacksaw Jim Duggan</b> won the first Royal Rumble. On January 24, 1988, at Copps "
        "Coliseum in Hamilton, Ontario, he entered 13th of 20 and threw out One Man Gang last. The "
        "match ran 33 minutes, and Duggan was in it for 14:43. USA Network aired it live the same "
        "night as Jim Crockett Promotions' Bunkhouse Stampede pay-per-view. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">No. 13</span>'
        '<span class="pull-cap">his entry number in the first Royal Rumble, January 24, 1988</span></span>'
        "The 2x4, the thumbs up and the &ldquo;U.S.A.!&rdquo; chants did the rest of the work for "
        "the next 30 years.",

        "He was born James Edward Duggan Jr. in Glens Falls, New York, on January 14, 1954, the son "
        "of a police officer. In 1973 he won the New York State unlimited-weight wrestling title, "
        "the first Glens Falls wrestler to do it. He turned down Ohio State for Southern Methodist "
        "University, where he was football captain and earned a degree in applied plant biology. "
        "He signed with the Atlanta Falcons, and knee injuries ended that. Fritz Von Erich met him "
        "on a recruiting trip to SMU and brought him into wrestling. His first match, in 1979, was "
        "against Gino Hernandez.",

        "Mid-South made him. Bill Watts' territory brought him in during 1982 as a heel bounty "
        "hunter for Skandor Akbar. He joined the Rat Pack with Ted DiBiase, Matt Borne and Mr. "
        "Olympia against Junkyard Dog, Magnum T.A. and Butch Reed. In a gorilla suit he cost JYD a "
        "loser-leaves-town match in Shreveport. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1985</span>'
        '<span class="pull-cap">Wrestling Observer Feud of the Year, Duggan vs. Ted DiBiase</span></span>'
        "When DiBiase sided with Akbar, Duggan refused, turned face and started carrying the 2x4. "
        "He won the Mid-South tag title with Magnum T.A. on July 24, 1983. In 1986 he lost the "
        "final for the first UWF title to Terry Gordy.",

        "Two stories about his name need a note. Wikipedia says he took the &ldquo;Hacksaw&rdquo; "
        "nickname in San Antonio's Southwest Championship Wrestling. WWE.com says Butch Reed gave it "
        "to him in Mid-South. Wikipedia says he signed with the Falcons, and WWE.com says he was "
        "drafted. He did not compete in the 1988 King of the Ring tournament, which Ted DiBiase won. "
        "His crown came on May 13, 1989, when he beat Haku on Superstars to become King of the WWF.",

        "He reached the WWF in January 1987. In May 1987 he and the Iron Sheik were arrested "
        "together in New Jersey. He stayed and won the Rumble the next January. In WCW he beat Steve "
        "Austin in about 35 seconds for the United States title on September 18, 1994, and lost it "
        "to Vader at Starrcade. In 1998 he was diagnosed with kidney cancer and came back. In early "
        "2000 he found the Television title in a trash can and was its last champion. Ted DiBiase "
        "inducted him into the WWE Hall of Fame on April 2, 2011. He had prostate cancer in 2021 "
        "and treatment again in 2022, wrestled his last match on May 12, 2019, and signed a WWE "
        "Legends deal in 2025.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["MS", "WWF", "WCW", "TNA", "WWE", "IND"],
        promo_labels={"MS": "Mid-South", "WWF": "WWF", "WCW": "WCW", "TNA": "TNA",
                      "WWE": "WWE", "IND": "Independents"},
        stats=[
            ("1988", "First Rumble win"),
            ("1&times;", "WCW U.S. title"),
            ("100", "Day U.S. reign"),
            ("1&times;", "WCW TV title"),
            ("1989", "King of the WWF"),
            ("2019", "Last match"),
        ],
        lead=("Thirty-four documented bouts and title changes from 1983 to 2019, a highlight subset "
              "and not a career count. No career win&ndash;loss total is published because none was "
              "verified. Undated matches stay in the career story. Filter by promotion or match type, "
              "tap a column header to sort, and turn spoilers on to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1&times;", "WCW United States"),
            ("1&times;", "WCW Television"),
            ("2&times;", "Mid-South tag"),
            ("2011", "Hall of Fame"),
        ],
        lead=("No world title, but the first Royal Rumble, two WCW belts and the last reign of the "
              "Mid-South singles titles."),
        rows=[
            dict(ic="RR", name="Royal Rumble winner", count="1",
                 sub="January 24, 1988, Copps Coliseum, Hamilton, Ontario &middot; No. 13 of 20, last "
                     "eliminated One Man Gang"),
            dict(ic="US", name="WCW United States Heavyweight Championship", count="1",
                 sub="September 18, 1994, Fall Brawl, from Steve Austin &middot; lost to Vader at "
                     "Starrcade, December 27, 1994 &middot; <b>100 days</b> (computed)"),
            dict(ic="TV", name="WCW World Television Championship", count="1",
                 sub="Found in a trash can in early 2000 after Scott Hall threw it away &middot; final "
                     "champion; the title was retired April 10, 2000"),
            dict(ic="T", name="Mid-South / UWF World Tag Team Championship", count="2",
                 sub="With Magnum T.A., July 24 to October 12, 1983 (80 days) &middot; with Terry Taylor"),
            dict(ic="NA", name="Mid-South North American Heavyweight Championship", count="1",
                 sub="The final champion before the UWF retired the title in 1986"),
            dict(ic="LA", name="Mid-South Louisiana Heavyweight Championship", count="1",
                 sub="The final champion"),
            dict(ic="IW", name="IWA World Heavyweight Championship", count="1",
                 sub="2004, Tokyo; won and vacated"),
            dict(ic="K", name="King of the WWF", count="1",
                 sub="May 13, 1989, Superstars, from Haku &middot; later taken by Randy Savage"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Class of 2011 &middot; April 2, 2011, inducted by Ted DiBiase"),
            dict(ic="HF", name="Other halls of fame", count="2",
                 sub="CNY Wrestling Hall of Fame (2015) &middot; Professional Wrestling Hall of Fame (2018)"),
        ],
    ),

    # ---------------------------------------------------------------- 05 factions
    slot5=dict(
        id="factions",
        lead="He ran with a gang, then with the flag, then with Canada for a month.",
        cards=[
            dict(era="Mid-South &middot; 1982&ndash;1983",
                 name="The Rat Pack",
                 members="Ted DiBiase, Jim Duggan, Matt Borne, Mr. Olympia",
                 desc="The heel group that warred with Junkyard Dog, Magnum T.A. and Butch Reed. "
                      "Duggan's gorilla-suit run-in cost JYD a loser-leaves-town match."),
            dict(era="Mid-South &middot; 1983",
                 name="Magnum T.A. and Hacksaw Jim Duggan",
                 members="Magnum T.A., Jim Duggan",
                 desc="Mid-South tag champions for 80 days from July 24, 1983, until Butch Reed and "
                      "Jim Neidhart took the belts in Shreveport."),
            dict(era="WWF &middot; 1991&ndash;1992",
                 name="Duggan &amp; Sgt. Slaughter",
                 members="Jim Duggan, Sgt. Slaughter",
                 desc="Former opponents who teamed after Slaughter's face turn. They won at Survivor "
                      "Series 1991 and in an eight-man tag at WrestleMania VIII."),
            dict(era="WCW &middot; 2000",
                 name="Team Canada",
                 members="Lance Storm, Mike Awesome, Elix Skipper, Major Gunns; later Jim Duggan",
                 desc="He sang &ldquo;O Canada&rdquo; and joined Lance Storm at Fall Brawl 2000. The "
                      "group turned on him after Starrcade 2000."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="A mask in Hawaii, a crown in 1989 and a mop in 1999.",
        cards=[
            dict(mono="BJ", era="Georgia &middot; c. 1980", name="&ldquo;Big&rdquo; Jim Duggan",
                 desc="His name in Georgia Championship Wrestling."),
            dict(mono="CV", era="Hawaii &middot; c. 1980", name="The Convict",
                 desc="A masked act during the same period."),
            dict(mono="HB", era="Mid-South &middot; 1982", name="The bounty hunter",
                 desc="A heel hired by Skandor Akbar, then a member of the Rat Pack."),
            dict(mono="HD", era="1983&ndash;2019", name="Hacksaw, the 2x4 patriot",
                 desc="The face turn in Mid-South, the board on his shoulder and the &ldquo;U.S.A.!&rdquo; "
                      "chants. WWE.com credits Bruiser Brody with the weapon idea."),
            dict(mono="KD", era="WWF &middot; 1989", name="King Duggan",
                 desc="King of the WWF after beating Haku on May 13, 1989, until Randy Savage took the crown."),
            dict(mono="JN", era="WCW &middot; 1999&ndash;2000", name="The janitor",
                 desc="Pushing a mop, he pulled the Television title out of a trash can."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="A state champion wrestler, a football captain and a man with a board.",
        rows=[
            dict(year="1973", title="State champion",
                 desc="Wins the New York State unlimited-weight high school title for Glens Falls."),
            dict(year="1970s", title="SMU and the Falcons",
                 desc="Captains Southern Methodist's football team, then signs with the Atlanta Falcons. "
                      "Knee injuries end it."),
            dict(year="1979", title="Debut",
                 desc="Fritz Von Erich brings him in. His first match is against Gino Hernandez."),
            dict(year="1982", title="Mid-South bounty hunter",
                 desc="Debuts for Bill Watts as Skandor Akbar's hired heel and joins the Rat Pack."),
            dict(year="1983", title="Turn and tag gold",
                 desc="Refuses to follow DiBiase to Akbar, turns face with a 2x4, and wins the Mid-South "
                      "tag title with Magnum T.A. on July 24."),
            dict(year="1985", title="Feud of the Year",
                 desc="His war with Ted DiBiase wins the Wrestling Observer award."),
            dict(year="1986", title="UWF title final",
                 desc="Loses the final for the first UWF title to Terry Gordy."),
            dict(year="1987", title="WWF arrival",
                 desc="Signs in January and confronts Nikolai Volkoff and the Iron Sheik at WrestleMania "
                      "III. In May he and the Sheik are arrested together in New Jersey."),
            dict(year="1988", title="The first Royal Rumble",
                 desc="Wins it on January 24 in Hamilton, Ontario, then loses to Ted DiBiase at "
                      "WrestleMania IV."),
            dict(year="1989", title="King of the WWF",
                 desc="Beats Haku on Superstars on May 13. Randy Savage later takes the crown."),
            dict(year="1990", title="WrestleMania VI",
                 desc="Beats Dino Bravo on April 1."),
            dict(year="1992", title="WrestleMania VIII",
                 desc="Wins an eight-man tag with Sgt. Slaughter, Big Boss Man and Virgil."),
            dict(year="1993", title="Yokozuna, then out",
                 desc="Beats Yokozuna on February 6, takes four Banzai Drops, and leaves that summer."),
            dict(year="1994", title="WCW United States Champion",
                 desc="Beats Steve Austin in about 35 seconds at Fall Brawl on September 18. Loses to "
                      "Vader at Starrcade on December 27."),
            dict(year="1998", title="Kidney cancer",
                 desc="Leaves TV after the diagnosis and returns after treatment."),
            dict(year="2000", title="Last TV champion, then Team Canada",
                 desc="Holds the Television title until it is retired on April 10. Joins Team Canada "
                      "at Fall Brawl in September."),
            dict(year="2005", title="Homecoming",
                 desc="Returns to Raw on October 3 after 12 years away."),
            dict(year="2011", title="Hall of Fame",
                 desc="Inducted by Ted DiBiase on April 2."),
            dict(year="2012", title="Rumble No. 19",
                 desc="Enters the Royal Rumble on January 29 and publishes his autobiography."),
            dict(year="2019", title="Last match",
                 desc="Loses to Gursinder Singh in Ontario on May 12 and retires."),
            dict(year="2021", title="Prostate cancer",
                 desc="Announces the diagnosis on October 28 and has surgery the next day."),
            dict(year="2025", title="WWE Legends deal",
                 desc="Announces a Legends contract in February and appears in the Hulk Hogan tribute "
                      "on SmackDown on July 25."),
            dict(year="2026", title="Fan Q&amp;A",
                 desc="A long-form fan Q&amp;A from River City Wrestling Con airs as Going Ringside "
                      "Episode 192 in May."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="The men who got the 2x4.",
        cards=[
            dict(name="Ted DiBiase", slug="ted-dibiase",
                 desc="Rat Pack partner, then the 1985 Feud of the Year. Beat Duggan at WrestleMania IV "
                      "and inducted him into the Hall of Fame in 2011."),
            dict(name="Junkyard Dog", slug="junkyard-dog",
                 desc="The Rat Pack's main target in Mid-South. Duggan's gorilla-suit run-in cost him a "
                      "loser-leaves-town match in Shreveport."),
            dict(name="The Iron Sheik", slug="the-iron-sheik",
                 desc="Took the 2x4 at WrestleMania III, beat Duggan by countout at the Garden in 1991, "
                      "and lost to his Survivor Series team that November."),
            dict(name="Andr&eacute; the Giant", slug="andre-the-giant",
                 desc="Cost him the WrestleMania IV match with DiBiase. Duggan knocked him out with the "
                      "board, and beat him with Demolition at SummerSlam 1989."),
            dict(name="Randy Savage", slug="randy-savage",
                 desc="Took the King crown and beat Duggan's 4x4s with the King's Court at Survivor "
                      "Series 1989."),
            dict(name="Steve Austin", slug="stone-cold-steve-austin",
                 desc="Lost the WCW United States title to him in about 35 seconds on September 18, 1994."),
            dict(name="Vader", slug="vader",
                 desc="Took the United States title from him at Starrcade on December 27, 1994."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Games, Screens &amp; Pages",
        lead="He was in the game cartridges and the living rooms.",
        rows=[
            dict(when="1987&ndash;1993", title="WWF video games", kind="Game",
                 desc="MicroLeague Wrestling, WWF Superstars, WWF WrestleMania Challenge and WWF Royal Rumble."),
            dict(when="2002&ndash;2014", title="Legends games", kind="Game",
                 desc="Legends of Wrestling II, Showdown: Legends of Wrestling, WWE Legends of "
                      "WrestleMania and WWE SuperCard."),
            dict(when="1991", title="Harry and the Hendersons", kind="TV",
                 desc="A guest appearance on the sitcom."),
            dict(when="Later", title="TV guest spots", kind="TV",
                 desc="Figure It Out (1999), GamesMaster and the Duck Dynasty season five finale."),
            dict(when="2012", title="Hacksaw: The Jim Duggan Story", kind="Book",
                 desc="His autobiography."),
            dict(when="2014", title="Pro Wrestlers vs Zombies &amp; WWE Legends House", kind="Film",
                 desc="A horror film and the WWE Network reality series."),
            dict(when="2017&ndash;2022", title="Comics and an album", kind="Other",
                 desc="A Squared Circle Comics series in 2017 and a 2022 Estee Nack album named for him."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("1988", "First Royal Rumble"),
            ("35s",  "U.S. title win over Austin"),
            ("1973", "N.Y. state champion"),
        ],
        rows=[
            dict(name="Winner of the first Royal Rumble",
                 sub="January 24, 1988, Hamilton, Ontario; No. 13 of 20, in the ring 14:43."),
            dict(name="WCW United States Champion on his first night",
                 sub="Beat Steve Austin in about 35 seconds at Fall Brawl, September 18, 1994."),
            dict(name="The last WCW Television Champion",
                 sub="The title was retired on April 10, 2000 with Duggan holding it."),
            dict(name="Wrestling Observer Feud of the Year",
                 sub="1985, against Ted DiBiase in Mid-South."),
            dict(name="New York State high school champion",
                 sub="Unlimited weight, 1973, the first from Glens Falls."),
            dict(name="Three cancer battles, as he stated them",
                 sub="Kidney cancer in 1998, prostate cancer in 2021, and a return in 2022 treated with "
                     "hormone shots and radiation."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Health details "
                  "are limited to what he announced."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/hacksawjimduggan"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Jim_Duggan"),
        dict(k="Wikipedia", v="Royal Rumble 1988", href="https://en.wikipedia.org/wiki/Royal_Rumble_(1988)"),
        dict(k="Wikipedia", v="WCW World Television Championship", href="https://en.wikipedia.org/wiki/WCW_World_Television_Championship"),
        dict(k="Wikipedia", v="Starrcade 1994", href="https://en.wikipedia.org/wiki/Starrcade_(1994)"),
        dict(k="F4W", v="1988 King of the Ring (DiBiase)", href="https://www.f4wonline.com/news/other-wrestling/daily-pro-wrestling-history-10-16-ted-dibiase-wins-1988-wwe-king-of-the-ring-tournament"),
        dict(k="Wrestling-Online", v="Cancer returns, May 2022", href="https://www.wrestling-online.com/general/hacksaw-jim-duggan-battling-cancer-again-for-the-third-time/"),
        dict(k="News4JAX", v="Going Ringside Ep. 192, May 2026", href="https://www.news4jax.com/entertainment/2026/05/27/going-ringside-ep-192-hacksaw-jim-duggan/"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/jim-duggan.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Jim Duggan win the first Royal Rumble?",
            a="Yes. On January 24, 1988, at Copps Coliseum in Hamilton, Ontario, he entered at No. 13 "
              "of 20 and eliminated One Man Gang last. The match aired live on USA Network.",
            q_ld="Who won the first Royal Rumble?",
            a_ld="Hacksaw Jim Duggan won the first Royal Rumble on January 24, 1988 in Hamilton, Ontario, "
                 "entering 13th of 20 and eliminating One Man Gang last."),
        dict(
            q="Did Jim Duggan win King of the Ring in 1988?",
            a="No. Ted DiBiase won the 1988 tournament in Providence on October 16, 1988. Duggan became "
              "King of the WWF on May 13, 1989, by beating Haku on Superstars.",
            q_ld="Did Hacksaw Jim Duggan win the 1988 King of the Ring?",
            a_ld="No. Ted DiBiase won the 1988 King of the Ring tournament. Jim Duggan became King of the "
                 "WWF by beating Haku on May 13, 1989."),
        dict(
            q="How did Jim Duggan win the WCW United States title?",
            a="He beat Steve Austin in about 35 seconds at Fall Brawl on September 18, 1994, his first "
              "night in WCW. He lost it to Vader at Starrcade on December 27, 1994.",
            q_ld="When did Jim Duggan win the WCW United States Championship?",
            a_ld="Jim Duggan won the WCW United States Heavyweight Championship from Steve Austin at Fall "
                 "Brawl on September 18, 1994, and lost it to Vader at Starrcade on December 27, 1994."),
        dict(
            q="Was Jim Duggan the last WCW Television Champion?",
            a="Yes. Scott Hall threw the belt in a trash can in late 1999, and Duggan, playing a janitor, "
              "found it and named himself champion in early 2000. The title was retired on April 10, 2000.",
            q_ld="Who was the last WCW Television Champion?",
            a_ld="Hacksaw Jim Duggan was the final WCW World Television Champion. The title was retired "
                 "on April 10, 2000."),
        dict(
            q="Why does Jim Duggan carry a 2x4?",
            a="He started carrying it in Mid-South after his face turn in the early 1980s. WWE.com says "
              "Bruiser Brody suggested a weapon because fans could be dangerous.",
            q_ld="Why did Hacksaw Jim Duggan carry a 2x4?",
            a_ld="Jim Duggan began carrying a 2x4 in Mid-South Wrestling in the early 1980s. WWE.com says "
                 "Bruiser Brody suggested a weapon for protection from dangerous fans."),
        dict(
            q="Did Jim Duggan play college football?",
            a="Yes. He chose Southern Methodist University over Ohio State, was voted team captain, and "
              "later signed with the Atlanta Falcons before knee injuries ended his football career.",
            q_ld="Where did Hacksaw Jim Duggan play college football?",
            a_ld="Jim Duggan played football at Southern Methodist University (SMU), where he was team "
                 "captain, and then signed with the Atlanta Falcons."),
        dict(
            q="When was Jim Duggan inducted into the WWE Hall of Fame?",
            a="Class of 2011. Ted DiBiase, his old Mid-South partner and rival, inducted him on April 2, 2011.",
            q_ld="When was Hacksaw Jim Duggan inducted into the WWE Hall of Fame?",
            a_ld="Jim Duggan was inducted into the WWE Hall of Fame on April 2, 2011, by Ted DiBiase."),
        dict(
            q="Has Jim Duggan had cancer?",
            a="Yes, by his own announcements. He was diagnosed with kidney cancer in 1998. He announced "
              "prostate cancer on October 28, 2021 and had surgery the next day. In May 2022 he said it "
              "had returned and began hormone shots and radiation.",
            q_ld="Did Hacksaw Jim Duggan have cancer?",
            a_ld="Yes. Jim Duggan had kidney cancer in 1998 and prostate cancer diagnosed in October 2021, "
                 "with further treatment in 2022 when the cancer returned."),
        dict(
            q="What was Jim Duggan's finishing move?",
            a="WWE.com lists the Three Point Stance Clothesline as his signature move. The 2x4 was the "
              "prop, not the finish.",
            q_ld="What was Hacksaw Jim Duggan's finishing move?",
            a_ld="Hacksaw Jim Duggan's signature move was the Three Point Stance Clothesline."),
        dict(
            q="What is Jim Duggan doing in 2026?",
            a="He is retired from the ring; his last match was May 12, 2019. He announced a WWE Legends "
              "contract in February 2025. In May 2026 a long-form fan Q&amp;A he did at River City "
              "Wrestling Con was released as Going Ringside Episode 192.",
            q_ld="What is Hacksaw Jim Duggan doing in 2026?",
            a_ld="As of November 16, 2026, Jim Duggan is retired from wrestling, with his last match on "
                 "May 12, 2019. He has a WWE Legends contract announced in February 2025."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="James Edward Duggan Jr."),
        dict(label="Born", value="January 14, 1954", sub="Glens Falls, New York &middot; age 72"),
        dict(label="Billed from", value="Glens Falls, N.Y.", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;3&#8243;", sub="as billed"),
        dict(label="Weight", value="270 lb", sub="as billed"),
        dict(label="College", value="Southern Methodist University", sub="football captain"),
        dict(label="Trained by", value="Fritz Von Erich"),
        dict(label="Debut", value="1979", sub="vs. Gino Hernandez"),
        dict(label="Last match", value="May 12, 2019", sub="L to Gursinder Singh, Ontario"),
        dict(label="Signature", value="Three Point Stance Clothesline", sub="and the 2x4"),
        dict(label="Hall of Fame", value="Class of 2011", sub="inducted by Ted DiBiase"),
        dict(label="Also known as", value="Big Jim Duggan &middot; The Convict &middot; King Duggan"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1954-01-14",
    bornplace="Glens Falls, New York, United States",
    nationality="United States",
    height_cm=191,
    weight_kg=122,
    ld=dict(
        alternateName=["James Edward Duggan Jr.", "Hacksaw Duggan", "Big Jim Duggan", "The Convict",
                       "Hacksaw Higgins", "Derek Wood", "King Duggan"],
        award=["Royal Rumble winner (1988)",
               "WCW United States Heavyweight Championship (1 reign, 1994)",
               "WCW World Television Championship (1 reign, final champion)",
               "Mid-South / UWF World Tag Team Championship (2 reigns)",
               "WWE Hall of Fame (Class of 2011)",
               "Professional Wrestling Hall of Fame (2018)"],
        knowsAbout=["Professional wrestling", "WWE", "World Championship Wrestling",
                    "Mid-South Wrestling", "American football"],
        description="Hacksaw Jim Duggan is an American retired professional wrestler, born James Edward "
                    "Duggan Jr. in Glens Falls, New York. A former SMU football captain, he starred in "
                    "Mid-South Wrestling, won the first Royal Rumble in 1988, held the WCW United States "
                    "and Television championships, and was inducted into the WWE Hall of Fame in 2011.",
        sameAs=["https://en.wikipedia.org/wiki/Jim_Duggan",
                "https://www.wwe.com/superstars/hacksawjimduggan"],
    ),
)
