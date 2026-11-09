# -*- coding: utf-8 -*-
"""Jerry "The King" Lawler - dossier data.

Compiled November 9, 2026, from data/jerry-lawler.md (every fact there carries a
URL or a pointer to a sibling data file that does). New page; no old page to
harvest. He is a living legend: out of the WWE booth since his broadcast deal was
not renewed in May 2024, still on a WWE Legends contract, recovering from a third
stroke (September 2025, as he and his caregiver reported it), and honored with
Jerry "The King" Lawler Street in Memphis on August 20, 2026. Health facts are
limited to what Lawler, his representatives or WWE said publicly.

Deliberate omissions:
  * No career win-loss total. None was verified.
  * No Signature section. No star rating for a Lawler match was verified.
  * No walk-out band. His entrance theme was not confirmed in an opened source.
  * No social links. No official account was verified.
  * Bouts without a day or a result are in the prose, not the record table: the
    April 5, 1982 Kaufman match (result not stated in the opened sources),
    Hardcore Heaven 1997 vs Tommy Dreamer, the 2015 Terry Funk match, the Andre
    the Giant wins of 1975 and 1977, the January 2011 Raw Rumble, and the 2001
    Stevie Richards match (dates conflict in the source).
  * The 1989 USWA title loss to the Master of Pain is not used; the repo's note
    for it carries no URL.
"""

ROWS = [
    # ---- Memphis: NWA Mid-America, CWA, AWA
    dict(result="W", date="1974-07-24", promo="IND", landmark=True,
         event="NWA Mid-America", opponent="Jackie Fargo",
         stip="Beats his trainer for the Southern title and becomes the King; title page dates it July 27, Chattanooga",
         title="Southern Heavyweight"),
    dict(result="W", date="1979-11-12", promo="IND",
         event="CWA, Memphis", opponent="Superstar Billy Graham",
         stip="His only CWA World title", title="CWA World Heavyweight"),
    dict(result="W", date="1986-09-08", promo="IND",
         event="CWA, Memphis", opponent="Bam Bam Bigelow",
         stip="Ends Bigelow's six-week reign", title="AWA Southern Heavyweight"),
    dict(result="W", date="1988-05-09", promo="AWA", landmark=True,
         event="AWA house show, Memphis", opponent="Curt Hennig",
         stip="Ends Hennig's 373-day reign", title="AWA World Heavyweight"),
    dict(result="W", date="1988-12-13", promo="AWA", landmark=True,
         event="SuperClash III", opponent="Kerry Von Erich",
         stip="Unifies the AWA and WCCW world titles", title="AWA World / WCCW World"),
    # ---- WWF
    dict(result="L", date="1993-01-24", promo="WWF", type="tag", landmark=True,
         event="Royal Rumble, Sacramento", opponent="The 1993 Rumble field",
         stip="WWF in-ring debut; eliminated by Mr. Perfect", title=""),
    dict(result="W", date="1993-08-30", promo="WWF", landmark=True,
         event="SummerSlam, Auburn Hills", opponent="Bret Hart",
         stip="Disqualification after Hart refuses to break the Sharpshooter; the crutches ruse", title=""),
    dict(result="L", date="1994-06-19", promo="WWF",
         event="King of the Ring, Baltimore", opponent="Roddy Piper",
         stip="Singles, 12:30", title=""),
    # ---- USWA, worked alongside the WWF
    dict(result="L", date="1994-07-16", promo="IND",
         event="USWA, Memphis", opponent="Sid",
         stip="Loses the title by forfeit", title="USWA Unified World Heavyweight"),
    dict(result="W", date="1995-02-06", promo="IND",
         event="USWA", opponent="Sid",
         stip="Regains the title after 205 days", title="USWA Unified World Heavyweight"),
    dict(result="W", date="1995-05-14", promo="WWF", landmark=True,
         event="In Your House 1, Syracuse", opponent="Bret Hart",
         stip="Hakushi and Shinja interfere", title=""),
    dict(result="L", date="1995-06-25", promo="WWF", landmark=True,
         event="King of the Ring, Philadelphia", opponent="Bret Hart",
         stip="Kiss My Foot match", title=""),
    dict(result="L", date="1995-11-19", promo="WWF", type="tag",
         event="Survivor Series, Landover", opponent="The Undertaker, Savio Vega, Fatu & Henry Godwinn",
         stip="The Royals, with Mabel, Isaac Yankem and Hunter Hearst Helmsley; all four opponents survive",
         title=""),
    dict(result="L", date="1996-08-30", promo="IND",
         event="USWA", opponent="Sid",
         stip="Title change", title="USWA Unified World Heavyweight"),
    dict(result="W", date="1996-09-02", promo="IND",
         event="USWA", opponent="Sid",
         stip="Regains it three days later", title="USWA Unified World Heavyweight"),
    dict(result="W", date="1996-08-18", promo="WWF",
         event="SummerSlam, Cleveland", opponent="Jake Roberts",
         stip="4:07; pours Jim Beam down Roberts' throat afterward", title=""),
    # ---- ECW, 1997
    dict(result="NC", date="1997-07-19", promo="ECW", type="tag", landmark=True,
         event="Heat Wave, ECW Arena", opponent="Tommy Dreamer, The Sandman & Rick Rude",
         stip="Steel cage, with Rob Van Dam and Sabu, 32:24; Rude turns on Dreamer", title=""),
    dict(result="L", date="1997-08-08", promo="IND",
         event="USWA", opponent="Dutch Mantel",
         stip="All Body Hair match; his last Unified title loss", title="USWA Unified World Heavyweight"),
    dict(result="L", date="1997-09-14", promo="IND",
         event="USWA", opponent="Dutch Mantel",
         stip="Bullwhip on a Pole match; his last USWA match before the promotion closed", title=""),
    # ---- WWE and Memphis, 2000s
    dict(result="L", date="2006-06-11", promo="WWE",
         event="ECW One Night Stand", opponent="Taz",
         stip="Taz's last match", title=""),
    dict(result="W", date="2008-11-07", promo="IND",
         event="Memphis, Lawler's 35th anniversary show", opponent="Sid",
         stip="Main event", title=""),
    dict(result="L", date="2009-02-28", promo="IND",
         event="Memphis Wrestling", opponent="Sid",
         stip="Rematch", title=""),
    dict(result="L", date="2010-11-29", promo="WWE", landmark=True,
         event="Raw", opponent="The Miz",
         stip="Tables, Ladders and Chairs; Michael Cole stops him on the ladder", title="WWE Championship"),
    dict(result="L", date="2011-02-20", promo="WWE", landmark=True,
         event="Elimination Chamber", opponent="The Miz",
         stip="Title shot at 61", title="WWE Championship"),
    dict(result="L", date="2011-04-03", promo="WWE", landmark=True,
         event="WrestleMania XXVII, Atlanta", opponent="Michael Cole",
         stip="Cole submits at 13:48, then the Raw GM reverses it to a DQ; Steve Austin refereed", title=""),
    dict(result="W", date="2011-05-22", promo="WWE",
         event="Over the Limit", opponent="Michael Cole",
         stip="Kiss My Foot match", title=""),
    dict(result="L", date="2012-07-09", promo="WWE",
         event="Raw", opponent="Michael Cole",
         stip="Disqualification", title=""),
    # ---- Late independents
    dict(result="L", date="2017-09-22", promo="IND", type="tag",
         event="Big Time Wrestling, Raleigh", opponent="Terry Funk & the Rock 'n' Roll Express",
         stip="Six-man, with Doug Gilbert and son Brian Christopher; DQ", title=""),
    dict(result="W", date="2019-03-23", promo="IND", type="tag",
         event="Grind City Wrestling, Memphis", opponent="The Steiner Brothers",
         stip="Tag, with Rikishi, at a Grizzlies halftime", title="GCW Tag Team (inaugural)"),
]

DATA = dict(
    slug="jerry-lawler",
    name="Jerry Lawler",
    realname="Jerry O'Neil Lawler",
    epithet="The King",
    hook="Record, Titles & the Crown",
    art="jerry-lawler",

    meta_desc=("Jerry \"The King\" Lawler: 50-plus Southern title reigns in Memphis, AWA World "
               "champion in 1988, 28 USWA Unified reigns, the Andy Kaufman feud, the Bret Hart "
               "feud, decades on WWE commentary, WrestleMania XXVII, 2007 Hall of Famer. Full "
               "sourced record and career."),
    og_desc=("The King of Memphis: Kaufman and the Letterman slap, the AWA title, the unified "
             "title, Bret Hart, the booth with Jim Ross, the 2012 heart attack on Raw, all sourced."),
    tw_desc="Jerry Lawler: the King of Memphis, Andy Kaufman's piledriver, Bret Hart's tormentor, and the voice in the booth for nearly three decades.",

    # ---------------------------------------------------------------- identity bar
    debut_label="EST.",
    debut_year="1970",
    height_imp="6&#8242;0&#8243;",
    weight_lb="243",
    world_titles="1",
    vitals_tagline="The King of Memphis",
    support_note="Merch &middot; Memphis &middot; Watch",
    sp_items=[
        dict(ic="K", title="The King Merch", sub="Legends gear · WWE Shop",
             tag="Shop", href="https://shop.wwe.com/"),
        dict(ic="MW", title="Memphis Wrestling", sub="Where he still appears",
             tag="Visit", href="https://memphiswrestling.tv/"),
        dict(ic="WWE", title="Official Profile", sub="WWE.com", tag="Visit", charity=True,
             href="https://www.wwe.com/superstars/jerry-lawler"),
    ],

    # ---------------------------------------------------------------- hero
    hero_kick="Hall of Fame 2007 &middot; AWA World Champion 1988 &middot; the King of Memphis",
    hero_tag="Memphis, Tennessee &middot; <em>NWA Mid-America &middot; CWA &middot; AWA &middot; "
             "USWA &middot; WWF/WWE &middot; 1970&ndash;2023 in the ring</em>",
    now_label="NOW",
    now_bold="Hall of Famer, honored by his city",
    now_tail=(" &middot; out of the WWE booth since 2024, on a Legends contract; recovering from a "
              "third stroke reported in September 2025; Memphis named Jerry &ldquo;The King&rdquo; "
              "Lawler Street for him on August 20, 2026"),
    hstats=[
        dict(value="50",   x=False, label="Plus Southern Title Reigns"),
        dict(value="28",   x=True,  label="USWA Unified Reigns"),
        dict(value="1988", x=False, label="AWA World Champion"),
        dict(value="2007", x=False, label="Hall of Fame Class"),
    ],
    ghost_link="From Jackie Fargo's student to the voice of the Attitude Era",
    vlabel="Est. 1970 &middot; Memphis, Tennessee",
    mono="K",

    # ---------------------------------------------------------------- 01 overview
    correction=3,
    overview=[
        "<b>Jerry Lawler</b> was the King of Memphis wrestling before he spent almost three "
        "decades as a WWF and WWE broadcaster. He was trained by Jackie "
        "Fargo, debuted in 1970, and beat Fargo for the Southern Heavyweight title in July 1974. "
        "That win made him the &ldquo;King of Wrestling,&rdquo; and the name stuck. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">58</span>'
        '<span class="pull-cap">Southern Heavyweight reigns across all versions of the title, the most of anyone, per its lineage</span></span>'
        "No one has held that title as often. The lineage counts 58 reigns across its versions, "
        "52 of them in the main NWA and AWA line; his biography lists 57. In Jerry Jarrett&rsquo;s "
        "Continental Wrestling Association he beat Superstar Billy Graham for the CWA World title "
        "on November 12, 1979.",

        "In 1988 he finally held a recognized world title. He beat Curt Hennig for the AWA World "
        "Heavyweight Championship at a Memphis house show on May 9, 1988, and on December 15 at "
        "SuperClash III he beat Kerry Von Erich to unify the AWA and WCCW world titles. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">28&times;</span>'
        '<span class="pull-cap">USWA Unified World Heavyweight Championship reigns, 1988&ndash;1997</span></span>'
        "The merged belt became the USWA Unified World Heavyweight Championship, and he held it "
        "28 times. His last loss with it came on August 8, 1997, to Dutch Mantel. He traded it "
        "four times with Sid between 1994 and 1996 and wrestled his last USWA match on September "
        "14, 1997, two months before the promotion closed.",

        "The national audience met him through a comedian. On April 5, 1982 in Memphis he gave "
        "Andy Kaufman two piledrivers, the second after the bell, and sent him to the hospital. "
        "On July 29, 1982 he slapped Kaufman out of his chair on Late Night with David Letterman, "
        "and Kaufman threw coffee at him. Years later Lawler said the feud was a work, and he "
        "recreated the slap with Jim Carrey for the film Man on the Moon. "
        '<span class="pull" aria-hidden="true"><span class="pull-fig">1993</span>'
        '<span class="pull-cap">PWI Feud of the Year: Lawler vs. Bret Hart</span></span>'
        "He joined the WWF on commentary in December 1992 and wrestled his first match there in "
        "the 1993 Royal Rumble. That June he attacked Bret Hart at the end of the King of the Ring, "
        "and the feud ran two years: the crutches ruse at SummerSlam 1993, a win at In Your House 1, "
        "and a Kiss My Foot loss at the 1995 King of the Ring. He insulted Hart&rsquo;s parents along "
        "the way. In 1997 he crossed into ECW and called it &ldquo;Extremely Crappy Wrestling.&rdquo;",

        "The booth is where most fans know him. He called the Attitude Era beside Jim Ross and later "
        "worked with Michael Cole. At 61 he challenged The Miz for the WWE Championship, in a Raw "
        "ladder match on November 29, 2010 and at Elimination Chamber on February 20, 2011. Then Cole "
        "mocked him and his late mother, and they met at WrestleMania XXVII on April 3, 2011. Lawler "
        "made Cole submit, and the Anonymous Raw General Manager reversed it to a disqualification. "
        "On September 10, 2012 he collapsed at the announce table during Raw in Montreal. WWE said "
        "he had suffered a heart attack while commentating. He was given CPR and had an angioplasty "
        "the next day, and he was back on Raw on November 12, 2012. WWE inducted him into its Hall of "
        "Fame on March 31, 2007, with William Shatner presenting.",

        "His later years have been about health and home. He had strokes in March 2018, February 2023 "
        "and early September 2025; after the third he said it left him colorblind, and he still "
        "talked about one more match. His WWE broadcast contract was not renewed in May 2024, and he "
        "remains on a Legends contract. His son Brian, who wrestled as Brian Christopher, died in "
        "July 2018. On August 20, 2026 Memphis renamed part of Homer Street, outside his old school, "
        "as Jerry &ldquo;The King&rdquo; Lawler Street. He ran for mayor of that city twice, in 1999 "
        "and 2009.",
    ],

    # ---------------------------------------------------------------- 02 record
    record=dict(
        total=len(ROWS),
        full_label="Highlight set",
        promo_order=["IND", "AWA", "WWF", "ECW", "WWE"],
        promo_labels={"IND": "Memphis &amp; indies", "AWA": "AWA", "WWF": "WWF",
                      "ECW": "ECW", "WWE": "WWE"},
        stats=[
            ("50+",      "Southern titles"),
            ("28&times;", "USWA Unified"),
            ("1988",     "AWA World title"),
            ("1993",     "WWF debut"),
            ("61",       "Age at WWE title shot"),
            ("2023",     "Last match"),
        ],
        lead=("Twenty-nine documented bouts and title changes from 1974 to 2019, a highlight subset "
              "of a career with thousands of Memphis matches. It is not a career count, and no "
              "win&ndash;loss total is published because none was verified. The 1982 Kaufman match "
              "is in the overview, not here, because the opened sources do not state its result. "
              "Filter by promotion or match type, tap a column header to sort, and turn spoilers on "
              "to see results."),
        rows=ROWS,
    ),

    # ---------------------------------------------------------------- 04 titles
    titles=dict(
        stats=[
            ("1",         "AWA World title"),
            ("28&times;", "USWA Unified"),
            ("50+",       "Southern Heavyweight"),
            ("2007",      "Hall of Fame"),
        ],
        lead=("One recognized world title and a territory record nobody has come near. He never held "
              "a WWF or WWE title, and WWE.com calls him one of the best never to win it."),
        rows=[
            dict(ic="AWA", name="AWA World Heavyweight Championship", count="1",
                 sub="May 9, 1988, Memphis house show, from Curt Hennig &middot; unified with the "
                     "WCCW title on December 13, 1988"),
            dict(ic="UN", name="USWA Unified World Heavyweight Championship", count="28",
                 sub="Created December 13, 1988 at SuperClash III over Kerry Von Erich &middot; traded "
                     "with Sid July 16, 1994 (forfeit), February 6, 1995, August 30 and September 2, 1996 "
                     "&middot; last lost August 8, 1997, to Dutch Mantel"),
            dict(ic="SH", name="AWA Southern Heavyweight Championship", count="52",
                 sub="52 reigns in the NWA/AWA line and 58 across all versions, per the title&rsquo;s "
                     "lineage; his biography lists 57 &#9873; &middot; first in July 1974 over Jackie "
                     "Fargo &middot; last in April 2008, Memphis Wrestling"),
            dict(ic="WC", name="WCWA World Heavyweight Championship", count="3",
                 sub="Reign dates not given in the opened sources"),
            dict(ic="CWA", name="CWA World Heavyweight Championship", count="1",
                 sub="November 12, 1979, from Superstar Billy Graham"),
            dict(ic="NS", name="NWA Southern Heavyweight Championship", count="17",
                 sub="7 in the Memphis version and 10 in the Mid-America version"),
            dict(ic="MA", name="NWA Mid-America Heavyweight Championship", count="3",
                 sub="Memphis territory title"),
            dict(ic="TT", name="USWA World Tag Team Championship", count="6",
                 sub="Partners and dates not listed in the opened sources"),
            dict(ic="GC", name="Grind City Wrestling Tag Team Championship", count="1",
                 sub="Inaugural champions with Rikishi, March 23, 2019, over the Steiner Brothers"),
            dict(ic="HOF", name="WWE Hall of Fame", count="1",
                 sub="Inducted March 31, 2007, by William Shatner &middot; also Wrestling Observer "
                     "(1996), Professional Wrestling (2011) and Memphis Wrestling (2017) halls of fame"),
        ],
    ),

    # ---------------------------------------------------------------- 05 before WWE
    slot5=dict(
        id="before",
        lead="Twenty-two years of Memphis before the crown went national, and five more alongside it.",
        cards=[
            dict(era="NWA Mid-America &middot; 1970&ndash;1977",
                 name="The apprentice who became King",
                 members="Trained by Jackie Fargo; promoter Aubrey Griffith",
                 desc="Debuted in 1970, won his first title in a September 1971 battle royal, and beat "
                      "Fargo for the Southern title in July 1974."),
            dict(era="CWA &middot; 1977&ndash;1989",
                 name="Continental Wrestling Association",
                 members="Promoter Jerry Jarrett; Lawler as top star and booker",
                 desc="Jarrett formed the CWA in 1977 after splitting from Nick Gulas. Lawler won its "
                      "world title from Superstar Billy Graham in 1979, fought Andy Kaufman in 1982, "
                      "and named the Rock 'n' Roll Express as booker in 1983."),
            dict(era="Florida &middot; 1981",
                 name="Championship Wrestling From Florida",
                 members="Feuds with Dory Funk Jr. and Terry Funk",
                 desc="A 1981 run away from home, a year after a broken leg from a touch football game "
                      "kept him out for months."),
            dict(era="AWA &middot; 1988&ndash;1989",
                 name="AWA World Champion",
                 members="Beat Curt Hennig; unified with Kerry Von Erich's WCCW title",
                 desc="The only recognized world title of his career, won in Memphis on May 9, 1988 "
                      "and merged at SuperClash III on December 15."),
            dict(era="USWA &middot; 1989&ndash;1997",
                 name="United States Wrestling Association",
                 members="28 Unified World title reigns; worked alongside his WWF run",
                 desc="He kept wrestling in Memphis while working for the WWF, trading the title with "
                      "Sid and losing it for the last time to Dutch Mantel in August 1997."),
            dict(era="WWF &middot; 1995",
                 name="The Royals",
                 members="Jerry Lawler, Mabel, Isaac Yankem, Hunter Hearst Helmsley",
                 desc="His Survivor Series 1995 team, beaten by The Undertaker's side. Yankem was his "
                      "storyline dentist from the Bret Hart feud, played by the man who became Kane."),
        ],
    ),

    # ---------------------------------------------------------------- 06 personas
    personas=dict(
        lead="One crown, worn three different ways.",
        cards=[
            dict(mono="KW", era="Memphis &middot; 1974&ndash;1992", name="The King of Wrestling",
                 desc="Memphis's top star from the 1974 Fargo win on. He headlined, booked, and cut "
                      "records on the side."),
            dict(mono="AK", era="Memphis &middot; 1982&ndash;1983", name="Kaufman's tormentor",
                 desc="The piledrivers of April 5, 1982 and the Letterman slap of July 29. He later "
                      "said it was all staged."),
            dict(mono="HK", era="WWF &middot; 1992&ndash;1997", name="The heel King",
                 desc="The crutches at SummerSlam 1993, insults for the Hart family, the Royals, and "
                      "ECW's loudest critic in 1997."),
            dict(mono="JR", era="WWF/WWE &middot; 1993&ndash;2020", name="The color commentator",
                 desc="First pay-per-view in the booth at WrestleMania X. He called the Attitude Era "
                      "with Jim Ross and later worked with Michael Cole."),
            dict(mono="61", era="WWE &middot; 2010&ndash;2012", name="The challenger at 61",
                 desc="Two shots at The Miz's WWE title, then WrestleMania XXVII and a Kiss My Foot "
                      "win over Michael Cole."),
            dict(mono="L", era="2024&ndash;present", name="The legend",
                 desc="Legends contract, Memphis appearances for charity, and a street in his name "
                      "outside his old school."),
        ],
    ),

    # ---------------------------------------------------------------- 07 career
    career=dict(
        lead="From a Memphis battle royal to a street with his name on it.",
        rows=[
            dict(year="1970", title="Debut",
                 desc="Trained by Jackie Fargo, he debuts in 1970 and wins his first title in a battle "
                      "royal in September 1971."),
            dict(year="1974", title="The King",
                 desc="Beats Fargo for the Southern Heavyweight title in July and is billed the King of "
                      "Wrestling."),
            dict(year="1977", title="The CWA",
                 desc="Jerry Jarrett forms the Continental Wrestling Association, with Lawler as its star."),
            dict(year="1979", title="CWA World champion",
                 desc="Beats Superstar Billy Graham on November 12."),
            dict(year="1982", title="Andy Kaufman",
                 desc="Piledrives Kaufman in Memphis on April 5 and slaps him on Late Night with David "
                      "Letterman on July 29."),
            dict(year="1988", title="AWA World champion",
                 desc="Beats Curt Hennig on May 9 and unifies the AWA and WCCW titles over Kerry Von "
                      "Erich at SuperClash III on December 15."),
            dict(year="1992", title="To the WWF",
                 desc="Begins commentary on Superstars in December. PWI's Feud of the Year goes to him "
                      "and Jeff Jarrett against The Moondogs."),
            dict(year="1993", title="Bret Hart",
                 desc="Debuts in the ring at the Royal Rumble, attacks Hart at the King of the Ring on "
                      "June 13, and wins by DQ at SummerSlam on August 30. Feud of the Year again."),
            dict(year="1995", title="Kiss My Foot",
                 desc="Beats Hart at In Your House 1 on May 14 and loses the Kiss My Foot match at the "
                      "King of the Ring on June 25."),
            dict(year="1997", title="ECW and the end of the USWA",
                 desc="Leads the WWF side in the Heat Wave cage match on July 19, loses the Unified title "
                      "for the last time on August 8, and wrestles his last USWA match on September 14."),
            dict(year="1999", title="First mayoral run",
                 desc="Takes 11.7 percent in the Memphis mayor's race, ahead of 12 of 15 candidates."),
            dict(year="2001", title="Walks out, comes back",
                 desc="Calls games for the XFL, quits the WWF in February after The Kat's release, and "
                      "returns on November 19."),
            dict(year="2007", title="Hall of Fame",
                 desc="Inducted on March 31 by William Shatner."),
            dict(year="2011", title="Title shots and WrestleMania",
                 desc="Loses to The Miz at Elimination Chamber on February 20, loses to Michael Cole by a "
                      "reversed decision at WrestleMania XXVII on April 3, and beats Cole at Over the Limit "
                      "on May 22."),
            dict(year="2012", title="Heart attack on Raw",
                 desc="Collapses at the announce table in Montreal on September 10, has an angioplasty "
                      "the next day, and returns to Raw on November 12."),
            dict(year="2015", title="Off Raw",
                 desc="Moves to SmackDown in January; Booker T takes his Raw seat."),
            dict(year="2018", title="First stroke; Brian's death",
                 desc="Has a stroke at home in Memphis on March 21 and regains his speech after three "
                      "days. His son Brian dies on July 29."),
            dict(year="2019", title="Back on Raw",
                 desc="Wins the inaugural GCW tag titles with Rikishi on March 23 and returns to full-time "
                      "Raw commentary on September 30, until April 2020."),
            dict(year="2023", title="Last match, second stroke",
                 desc="Wrestles in North Carolina in January and has a stroke at his Florida home in "
                      "February. His representatives said he was expected to recover fully."),
            dict(year="2024", title="Booth deal ends",
                 desc="WWE does not renew his broadcast contract in May; he stays on a Legends deal."),
            dict(year="2025", title="Third stroke",
                 desc="Cancels a September convention appearance after a third stroke, which he said "
                      "affected his right side and his color vision."),
            dict(year="2026", title="Jerry The King Lawler Street",
                 desc="Memphis renames part of Homer Street, outside Treadwell, for him on August 20."),
        ],
    ),

    # ---------------------------------------------------------------- 08 rivalries
    rivalries=dict(
        lead="He made his name by being hated, and he picked his targets well.",
        cards=[
            dict(name="Andy Kaufman",
                 desc="The comedian whose skits provoked Lawler. He "
                      "piledrove him twice on April 5, 1982, and slapped him on Letterman on July 29. "
                      "Lawler later said the feud was a work, and he played himself in Man on the Moon."),
            dict(name="Bret Hart", slug="bret-hart",
                 desc="Lawler attacked him at the 1993 King of the Ring, faked an injury at SummerSlam, "
                      "beat him at In Your House 1 and lost a Kiss My Foot match in 1995. PWI Feud of "
                      "the Year, 1993."),
            dict(name="Michael Cole",
                 desc="His broadcast partner, who mocked his title loss and his late mother in February "
                      "2011. Lawler made him submit at WrestleMania XXVII, lost on a reversal, then won "
                      "a Kiss My Foot match at Over the Limit."),
            dict(name="The Miz", slug="the-miz",
                 desc="Lawler challenged him for the WWE Championship in a Raw ladder match in November "
                      "2010 and at Elimination Chamber in 2011, and came close at 61."),
            dict(name="Tommy Dreamer", slug="tommy-dreamer",
                 desc="The face of ECW during Lawler's 1997 invasion. The Heat Wave cage match ended in a "
                      "no contest, and Dreamer beat him at Hardcore Heaven that August."),
            dict(name="Sid", slug="sycho-sid",
                 desc="Took the USWA Unified title from him twice, in 1994 and 1996, and lost it back both "
                      "times. They met again in Memphis in 2008 and 2009."),
            dict(name="Taz", slug="taz",
                 desc="A summer 2000 WWF feud, then Taz's last match, which he won over Lawler at ECW One "
                      "Night Stand in 2006."),
        ],
    ),

    # ---------------------------------------------------------------- 09 media
    media=dict(
        h2="Media, Music &amp; Memphis",
        lead="He was a broadcaster, a singer and a candidate for mayor.",
        rows=[
            dict(when="1970s", title="Cadillac Man and Bad News", kind="Music",
                 desc="Late-1970s singles, plus the CD Memphis' Other King."),
            dict(when="1993&ndash;2020", title="WWF and WWE commentary", kind="Broadcast",
                 desc="From Superstars in 1992 and WrestleMania X onward, beside Jim Ross through the "
                      "Attitude Era and later Michael Cole."),
            dict(when="1999", title="Man on the Moon", kind="Film",
                 desc="Plays himself in the Andy Kaufman biopic and recreates the Letterman slap with "
                      "Jim Carrey."),
            dict(when="2001", title="XFL", kind="Broadcast",
                 desc="Announcer for the XFL in 2001, the year he walked out on the WWF."),
            dict(when="2002", title="It's Good To Be The King... Sometimes", kind="Book",
                 desc="His autobiography, released December 17, 2002."),
            dict(when="1999 &amp; 2009", title="Mayor of Memphis campaigns", kind="Politics",
                 desc="11.7 percent in 1999; fifth with about 4 percent on October 15, 2009."),
            dict(when="2016&ndash;17", title="Restaurants", kind="Business",
                 desc="King Jerry Lawler's Hall of Fame Bar and Grille on Beale Street, then a barbecue "
                      "restaurant in Cordova."),
            dict(when="2017&ndash;20", title="Podcasts", kind="Podcast",
                 desc="Dinner with the King with Glenn Moore from March 2017, then The Jerry Lawler Show "
                      "with Scott Reedy."),
            dict(when="Games", title="WWE 2K series", kind="Game",
                 desc="Playable in WWE 2K20, 2K22, 2K23 and 2K24."),
        ],
    ),

    # ---------------------------------------------------------------- 10 feats
    slot10=dict(
        id="feats",
        lead="What the record actually supports.",
        stats=[
            ("58",  "Southern reigns, all versions"),
            ("28",  "USWA Unified reigns"),
            ("6",   "Decades in the ring"),
        ],
        rows=[
            dict(name="The most Southern Heavyweight Championship reigns",
                 sub="58 across the title's versions, 52 in its main NWA and AWA line, per the lineage. "
                     "His biography lists 57. Many early dates are approximate."),
            dict(name="28 USWA Unified World Heavyweight Championship reigns",
                 sub="From December 13, 1988 to August 8, 1997."),
            dict(name="Unified two world titles",
                 sub="Beat Kerry Von Erich at SuperClash III on December 13, 1988, joining the AWA and WCCW titles."),
            dict(name="WWE title shots at 61",
                 sub="Raw on November 29, 2010 and Elimination Chamber on February 20, 2011, both against The Miz."),
            dict(name="Wrestled in six decades",
                 sub="From his 1970 debut to a January 2023 independent match, computed from the dates on this page."),
            dict(name="Two PWI Feuds of the Year",
                 sub="1992, with Jeff Jarrett against The Moondogs, and 1993 against Bret Hart."),
            dict(name="Four halls of fame",
                 sub="Wrestling Observer (1996), WWE (2007), Professional Wrestling (2011), Memphis Wrestling (2017)."),
            dict(name="A street in his name",
                 sub="Jerry The King Lawler Street, Memphis, dedicated August 20, 2026."),
        ],
        footnote=("No career win-loss total appears on this page; none was verified. Reign counts "
                  "differ by source and are shown with both figures."),
    ),

    # ---------------------------------------------------------------- 11 reference
    reference=[
        dict(k="WWE.com", v="Official Hall of Fame profile", href="https://www.wwe.com/superstars/jerry-lawler"),
        dict(k="Wikipedia", v="Full biography", href="https://en.wikipedia.org/wiki/Jerry_Lawler"),
        dict(k="Wikipedia", v="AWA Southern Heavyweight lineage", href="https://en.wikipedia.org/wiki/AWA_Southern_Heavyweight_Championship"),
        dict(k="Wikipedia", v="WrestleMania XXVII", href="https://en.wikipedia.org/wiki/WrestleMania_XXVII"),
        dict(k="Fox News", v="WWE statement on the 2012 heart attack",
             href="https://www.foxnews.com/entertainment/jerry-the-king-lawler-suffers-heart-attack-during-live-wwe-raw"),
        dict(k="KAIT", v="Street renaming, August 20, 2026",
             href="https://www.kait8.com/2026/08/20/city-honors-jerry-king-lawler-with-memphis-street-renaming/"),
        dict(k="PWMania", v="Health update, December 2025", href="https://www.pwmania.com/?p=517685"),
        dict(k="Research Dossier", v="Full career data (.md)", href="/data/jerry-lawler.md"),
    ],

    # ---------------------------------------------------------------- 12 faq
    faq=[
        dict(
            q="Did Jerry Lawler ever win a world title?",
            a="Yes. He beat Curt Hennig for the AWA World Heavyweight Championship on May 9, 1988 in "
              "Memphis, and unified it with the WCCW title by beating Kerry Von Erich at SuperClash III "
              "on December 13, 1988. That became the USWA Unified World title, which he held 28 times. He "
              "never held the WWF or WWE Championship.",
            q_ld="Did Jerry Lawler ever win a world championship?",
            a_ld="Yes. Jerry Lawler won the AWA World Heavyweight Championship from Curt Hennig on May 9, "
                 "1988, and unified it with the WCCW World title by beating Kerry Von Erich at SuperClash "
                 "III on December 13, 1988. He held the resulting USWA Unified World Heavyweight "
                 "Championship 28 times. He never won the WWE Championship."),
        dict(
            q="How many times did Jerry Lawler win the Southern Heavyweight title?",
            a="More than anyone, but sources count differently. The title&rsquo;s lineage lists 58 reigns "
              "across its versions, 52 in the main NWA and AWA line. His Wikipedia biography lists 57. "
              "Many early title changes are undocumented, so treat any exact number with care.",
            q_ld="How many times did Jerry Lawler hold the AWA Southern Heavyweight Championship?",
            a_ld="Jerry Lawler holds the record for the most AWA Southern Heavyweight Championship reigns. "
                 "The title's lineage counts 58 reigns across all versions, including 52 in the NWA/AWA "
                 "version; his Wikipedia biography lists 57."),
        dict(
            q="Was the Jerry Lawler and Andy Kaufman feud real?",
            a="It was staged, Lawler later said. On April 5, 1982 he piledrove Kaufman twice in Memphis, "
              "and on July 29, 1982 he slapped him on Late Night with David Letterman. He played himself "
              "in Man on the Moon and recreated the slap with Jim Carrey.",
            q_ld="Was Jerry Lawler's feud with Andy Kaufman real?",
            a_ld="Jerry Lawler later said his feud with Andy Kaufman was staged. Lawler piledrove Kaufman "
                 "in Memphis on April 5, 1982 and slapped him on Late Night with David Letterman on July "
                 "29, 1982. Lawler appeared as himself in the film Man on the Moon."),
        dict(
            q="Why did Jerry Lawler feud with Bret Hart?",
            a="Lawler attacked Hart after Hart won the King of the Ring on June 13, 1993. At SummerSlam "
              "1993 he faked an injury, then attacked Hart and won by disqualification. Lawler beat Hart at "
              "In Your House 1 on May 14, 1995 and lost a Kiss My Foot match to him on June 25, 1995. PWI "
              "named it the 1993 Feud of the Year.",
            q_ld="What was the Jerry Lawler vs. Bret Hart feud?",
            a_ld="Jerry Lawler attacked Bret Hart at the 1993 King of the Ring, beat him by disqualification "
                 "at SummerSlam 1993, beat him at In Your House 1 in May 1995, and lost a Kiss My Foot "
                 "match to Hart at the 1995 King of the Ring. PWI named it Feud of the Year for 1993."),
        dict(
            q="What happened between Jerry Lawler and Michael Cole at WrestleMania XXVII?",
            a="On April 3, 2011 in Atlanta, with Steve Austin as referee, Lawler made Cole submit to an "
              "ankle lock at 13:48. The Anonymous Raw General Manager reversed the result to a Cole win by "
              "disqualification, citing Austin&rsquo;s bias. Lawler won the rematch, a Kiss My Foot match, "
              "at Over the Limit on May 22, 2011.",
            q_ld="Who won Jerry Lawler vs. Michael Cole at WrestleMania XXVII?",
            a_ld="Michael Cole was declared the winner by disqualification at WrestleMania XXVII on April 3, "
                 "2011, after the Anonymous Raw General Manager reversed Jerry Lawler's submission win. "
                 "Lawler beat Cole in a Kiss My Foot match at Over the Limit on May 22, 2011."),
        dict(
            q="What happened to Jerry Lawler on Raw in 2012?",
            a="He collapsed at the announce table during Raw at the Bell Centre in Montreal on September "
              "10, 2012. WWE said he suffered a heart attack while commentating. He was given CPR, had an "
              "angioplasty on September 11, and returned to Raw on November 12, 2012.",
            q_ld="What happened to Jerry Lawler on Raw in September 2012?",
            a_ld="Jerry Lawler suffered a heart attack and collapsed at the commentary table during Monday "
                 "Night Raw in Montreal on September 10, 2012. He received CPR, had an angioplasty the next "
                 "day, and returned to Raw on November 12, 2012."),
        dict(
            q="When was Jerry Lawler inducted into the WWE Hall of Fame?",
            a="March 31, 2007. William Shatner inducted him.",
            q_ld="When was Jerry Lawler inducted into the WWE Hall of Fame?",
            a_ld="Jerry Lawler was inducted into the WWE Hall of Fame on March 31, 2007, by William Shatner."),
        dict(
            q="Who did Jerry Lawler commentate with?",
            a="He called the Attitude Era beside Jim Ross and later worked with Michael Cole. He started on "
              "Superstars in December 1992 and did his first pay-per-view at WrestleMania X. His last full-time "
              "Raw run ended in April 2020, and WWE did not renew his broadcast contract in May 2024.",
            q_ld="Who were Jerry Lawler's commentary partners in WWE?",
            a_ld="Jerry Lawler's best-known WWE commentary partner was Jim Ross, with whom he called the "
                 "Attitude Era; he later worked alongside Michael Cole. He began on WWF Superstars in December "
                 "1992 and his broadcast contract was not renewed in May 2024."),
        dict(
            q="How is Jerry Lawler's health?",
            a="He has had a heart attack (2012) and three strokes: March 2018, February 2023 and early "
              "September 2025. After the 2025 stroke he said it affected his right side and left him "
              "colorblind. He has kept making appearances, including at his street dedication in Memphis on "
              "August 20, 2026.",
            q_ld="Has Jerry Lawler had a stroke?",
            a_ld="Yes. Jerry Lawler had strokes in March 2018, February 2023 and September 2025, as reported "
                 "publicly. He also suffered a heart attack on Raw in September 2012. He attended a street "
                 "renaming in his honor in Memphis on August 20, 2026."),
        dict(
            q="What is Jerry Lawler doing in 2026?",
            a="He is a WWE Legend under a Legends contract and makes appearances in Memphis. Memphis "
              "renamed part of Homer Street as Jerry &ldquo;The King&rdquo; Lawler Street on August 20, 2026, "
              "and he was billed to appear at a St. Jude fundraiser show in Tupelo the next night. He has "
              "said he would like one more match, but no return has been set.",
            q_ld="What is Jerry Lawler doing in 2026?",
            a_ld="As of November 9, 2026, Jerry Lawler is a retired WWE Hall of Famer under a WWE Legends "
                 "contract. Memphis renamed part of Homer Street as Jerry 'The King' Lawler Street on August "
                 "20, 2026, and he was billed for a Memphis Wrestling St. Jude fundraiser in Tupelo, "
                 "Mississippi on August 21, 2026."),
        dict(
            q="What was Jerry Lawler's finishing move?",
            a="The piledriver and the flying fistdrop. WWE.com lists both as his signature moves.",
            q_ld="What was Jerry Lawler's finishing move?",
            a_ld="Jerry Lawler's signature moves, per WWE.com, were the piledriver and the flying fistdrop."),
    ],

    # ---------------------------------------------------------------- rail
    tape=[
        dict(label="Real name", value="Jerry O'Neil Lawler"),
        dict(label="Born", value="November 29, 1949",
             sub="Memphis, Tennessee &middot; age 76"),
        dict(label="Billed from", value="Memphis, Tennessee", sub="per WWE.com"),
        dict(label="Height", value="6&#8242;0&#8243;", sub="183 cm, as billed"),
        dict(label="Weight", value="243 lb", sub="110 kg &middot; as billed"),
        dict(label="Trained by", value="Jackie Fargo"),
        dict(label="Debut", value="1970", sub="first title, September 1971 battle royal"),
        dict(label="WWF debut", value="December 1992", sub="commentary; first match, Royal Rumble 1993"),
        dict(label="Last match", value="January 2023", sub="independent event, North Carolina &#9873;"),
        dict(label="Signature moves", value="Piledriver &middot; flying fistdrop"),
        dict(label="Hall of Fame", value="WWE, 2007", sub="inducted by William Shatner"),
        dict(label="Also known as", value="The King &middot; King of Wrestling"),
    ],

    # ---------------------------------------------------------------- JSON-LD
    born_iso="1949-11-29",
    bornplace="Memphis, Tennessee, United States",
    nationality="United States",
    height_cm=183,
    weight_kg=110,
    ld=dict(
        alternateName=["The King", "Jerry O'Neil Lawler", "Jerry \"The King\" Lawler", "King of Wrestling"],
        award=["AWA World Heavyweight Championship (1 reign, 1988)",
               "USWA Unified World Heavyweight Championship (28 reigns)",
               "AWA Southern Heavyweight Championship (record reigns; 58 across all versions per the title lineage)",
               "WCWA World Heavyweight Championship (3 reigns)",
               "CWA World Heavyweight Championship (1 reign, 1979)",
               "USWA World Tag Team Championship (6 reigns)",
               "WWE Hall of Fame (2007)",
               "Wrestling Observer Newsletter Hall of Fame (1996)",
               "Professional Wrestling Hall of Fame (2011)",
               "Memphis Wrestling Hall of Fame (2017)",
               "PWI Feud of the Year (1992, 1993)"],
        knowsAbout=["Professional wrestling", "WWE", "Memphis wrestling", "Continental Wrestling Association",
                    "United States Wrestling Association", "Wrestling commentary"],
        description="Jerry \"The King\" Lawler is an American professional wrestler and commentator from "
                    "Memphis, Tennessee. He holds the record for Southern Heavyweight Championship reigns, "
                    "won the AWA World Heavyweight Championship in 1988, held the USWA Unified World "
                    "Heavyweight Championship 28 times, and feuded with comedian Andy Kaufman in 1982. He "
                    "joined the WWF in 1992, feuded with Bret Hart, and was a WWE color commentator for "
                    "nearly three decades. He was inducted into the WWE Hall of Fame in 2007.",
        sameAs=["https://en.wikipedia.org/wiki/Jerry_Lawler",
                "https://www.wwe.com/superstars/jerry-lawler"],
    ),
)
